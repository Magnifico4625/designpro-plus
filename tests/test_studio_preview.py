from __future__ import annotations

import hashlib
import json
import os
import socket
import sys
import tempfile
import unittest
from unittest import mock
import urllib.error
import urllib.request
from pathlib import Path


PACK = Path(__file__).resolve().parents[1]
FIXTURES = PACK / "tests" / "fixtures" / "studio-preview"
sys.path.insert(0, str(PACK / "scripts"))

from studio_preview import (  # noqa: E402
    LocalThreadingHTTPServer,
    PreviewError,
    PreviewServer,
    build_preview,
    is_loopback_port_released,
    run_server,
    validate_manifest,
)


def tree_hashes(root: Path) -> dict[str, str]:
    return {
        path.relative_to(root).as_posix(): hashlib.sha256(path.read_bytes()).hexdigest()
        for path in sorted(root.rglob("*"))
        if path.is_file()
    }


class StudioPreviewBuildTests(unittest.TestCase):
    def test_fixture_has_exactly_four_unique_options(self) -> None:
        manifest = validate_manifest(FIXTURES / "manifest.json")
        self.assertEqual(len(manifest["options"]), 4)
        self.assertEqual(
            len({option["id"] for option in manifest["options"]}),
            4,
        )

    def test_build_is_byte_deterministic_and_has_no_js_fallback_links(self) -> None:
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            first = root / "first"
            second = root / "second"
            build_preview(FIXTURES / "manifest.json", first)
            build_preview(FIXTURES / "manifest.json", second)
            self.assertEqual(tree_hashes(first), tree_hashes(second))
            page = (first / "index.html").read_text(encoding="utf-8")
            self.assertEqual(page.count('class="open-link"'), 4)
            self.assertEqual(page.count('sandbox="allow-scripts allow-forms"'), 4)
            self.assertIn("<noscript>", page)
            self.assertIn('data-viewport="desktop"', page)
            self.assertIn('data-viewport="mobile"', page)

    def test_manifest_rejects_three_options(self) -> None:
        with tempfile.TemporaryDirectory() as temp:
            temp_root = Path(temp)
            manifest = json.loads((FIXTURES / "manifest.json").read_text(encoding="utf-8"))
            manifest["options"].pop()
            path = temp_root / "manifest.json"
            path.write_text(json.dumps(manifest), encoding="utf-8")
            with self.assertRaisesRegex(PreviewError, "exactly four"):
                validate_manifest(path)

    def test_manifest_rejects_source_traversal(self) -> None:
        with tempfile.TemporaryDirectory() as temp:
            temp_root = Path(temp)
            manifest = json.loads((FIXTURES / "manifest.json").read_text(encoding="utf-8"))
            manifest["options"][0]["preview_path"] = "../outside.html"
            path = temp_root / "manifest.json"
            path.write_text(json.dumps(manifest), encoding="utf-8")
            with self.assertRaises(PreviewError):
                validate_manifest(path)

    def test_build_refuses_to_overwrite_non_empty_target(self) -> None:
        with tempfile.TemporaryDirectory() as temp:
            output = Path(temp) / "preview"
            output.mkdir()
            sentinel = output / "owned.txt"
            sentinel.write_text("keep", encoding="utf-8")
            with self.assertRaisesRegex(PreviewError, "refusing to overwrite"):
                build_preview(FIXTURES / "manifest.json", output)
            self.assertEqual(sentinel.read_text(encoding="utf-8"), "keep")

    def test_build_keeps_legacy_support_for_existing_empty_target(self) -> None:
        with tempfile.TemporaryDirectory() as temp:
            output = Path(temp) / "preview"
            output.mkdir()
            built = build_preview(FIXTURES / "manifest.json", output)
            self.assertEqual(len(built["options"]), 4)
            self.assertTrue((output / "manifest.json").is_file())

    def test_revision_bound_manifest_preserves_project_and_direction_bindings(self) -> None:
        with tempfile.TemporaryDirectory() as temp:
            output = Path(temp) / "preview"
            built = build_preview(FIXTURES / "revision-bound-manifest.json", output)
            self.assertEqual(built["schema_version"], "2.0.0")
            self.assertEqual(built["project_id"], "fixture-project")
            self.assertEqual(built["project_revision"], "project-r7")
            self.assertEqual(
                {
                    (
                        option["project_id"],
                        option["project_revision"],
                        option["direction_id"],
                        option["direction_revision"],
                    )
                    for option in built["options"]
                },
                {
                    ("fixture-project", "project-r7", "route-led", "direction-r1"),
                    ("fixture-project", "project-r7", "proof-led", "direction-r2"),
                    ("fixture-project", "project-r7", "editorial-led", "direction-r3"),
                    ("fixture-project", "project-r7", "spatial-led", "direction-r4"),
                },
            )

    def test_partial_build_fixture_fails_closed_without_output_tree(self) -> None:
        with tempfile.TemporaryDirectory() as temp:
            output = Path(temp) / "preview"
            with self.assertRaisesRegex(PreviewError, "preview file does not exist"):
                build_preview(FIXTURES / "partial-build-manifest.json", output)
            self.assertFalse(output.exists())


class StudioPreviewServerTests(unittest.TestCase):
    def setUp(self) -> None:
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name) / "preview"
        self.manifest = build_preview(FIXTURES / "manifest.json", self.root)
        self.server = PreviewServer(self.root, 0).start()

    def tearDown(self) -> None:
        self.server.stop()
        self.temp.cleanup()

    def request(
        self,
        path: str,
        *,
        method: str = "GET",
    ) -> tuple[int, bytes, dict[str, str]]:
        request = urllib.request.Request(
            f"http://127.0.0.1:{self.server.port}{path}",
            method=method,
        )
        try:
            with urllib.request.urlopen(request, timeout=3) as response:
                return response.status, response.read(), dict(response.headers)
        except urllib.error.HTTPError as exc:
            return exc.code, exc.read(), dict(exc.headers)

    def test_ephemeral_loopback_health_manifest_and_static_routes(self) -> None:
        self.assertGreater(self.server.port, 0)
        self.assertEqual(self.server._httpd.server_address[0], "127.0.0.1")
        status, body, _ = self.request("/healthz")
        self.assertEqual(status, 200)
        self.assertEqual(json.loads(body), {"status": "ok"})
        status, body, _ = self.request("/api/manifest")
        self.assertEqual(status, 200)
        self.assertEqual(json.loads(body), self.manifest)
        status, body, headers = self.request("/")
        self.assertEqual(status, 200)
        self.assertIn(b"DesignPro+ Studio Preview", body)
        self.assertIn("Content-Security-Policy", headers)
        status, body, _ = self.request("/options/route-led/")
        self.assertEqual(status, 200)
        self.assertIn(b"One visible route", body)
        status, body, _ = self.request("/", method="HEAD")
        self.assertEqual(status, 200)
        self.assertEqual(body, b"")

    def test_server_is_read_only(self) -> None:
        for method in ("POST", "PUT", "PATCH", "DELETE"):
            status, body, _ = self.request("/api/manifest", method=method)
            self.assertEqual(status, 405)
            self.assertIn(b"read-only", body)

    def test_traversal_and_mixed_separator_requests_are_rejected(self) -> None:
        for path in (
            "/../manifest.json",
            "/%2e%2e/manifest.json",
            "/options/%2e%2e/%2e%2e/manifest.json",
            "/options%5c..%5cmanifest.json",
            "/%00manifest.json",
        ):
            status, _, _ = self.request(path)
            self.assertEqual(status, 404, path)

    def test_symlink_escape_is_rejected_when_supported(self) -> None:
        outside = Path(self.temp.name) / "outside.txt"
        outside.write_text("secret", encoding="utf-8")
        link = self.root / "escape.txt"
        try:
            link.symlink_to(outside)
        except (OSError, NotImplementedError):
            self.skipTest("symlinks are unavailable")
        status, body, _ = self.request("/escape.txt")
        self.assertEqual(status, 404)
        self.assertNotIn(b"secret", body)

    def test_stop_is_idempotent_and_releases_port(self) -> None:
        port = self.server.port
        self.assertFalse(is_loopback_port_released(port))
        self.server.stop()
        self.server.stop()
        self.assertTrue(is_loopback_port_released(port))


class StudioPreviewLifecycleTests(unittest.TestCase):
    def setUp(self) -> None:
        self.temp = tempfile.TemporaryDirectory()
        self.temp_root = Path(self.temp.name)
        self.root = self.temp_root / "preview"
        build_preview(FIXTURES / "revision-bound-manifest.json", self.root)

    def tearDown(self) -> None:
        self.temp.cleanup()

    def test_lifecycle_receipt_records_health_routes_and_confirmed_release(self) -> None:
        receipt_path = self.temp_root / "lifecycle.json"
        server = PreviewServer(self.root, 0, receipt_path=receipt_path).start()
        port = server.port
        running = json.loads(receipt_path.read_text(encoding="utf-8"))
        self.assertEqual(running["state"], "running")
        self.assertEqual(running["address"]["host"], "127.0.0.1")
        self.assertEqual(running["address"]["port"], port)
        self.assertIn("/healthz", running["routes"])
        self.assertIn("/directions/route-led/", running["routes"])
        self.assertEqual(
            [event["event"] for event in running["events"]],
            ["start", "health"],
        )
        self.assertTrue(running["events"][1]["all_routes_responded"])

        server.stop()
        stopped = json.loads(receipt_path.read_text(encoding="utf-8"))
        self.assertEqual(stopped["state"], "stopped")
        self.assertEqual(stopped["events"][-1]["event"], "stop")
        self.assertTrue(stopped["events"][-1]["port_released"])

    def test_occupied_port_writes_explicit_start_failure_receipt(self) -> None:
        fixture = json.loads(
            (FIXTURES / "occupied-port-fixture.json").read_text(encoding="utf-8")
        )
        occupied = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        occupied.bind(("127.0.0.1", 0))
        occupied.listen()
        port = occupied.getsockname()[1]
        receipt_path = self.temp_root / "occupied.json"
        try:
            with self.assertRaisesRegex(PreviewError, "occupied"):
                PreviewServer(self.root, port, receipt_path=receipt_path).start()
        finally:
            occupied.close()
        receipt = json.loads(receipt_path.read_text(encoding="utf-8"))
        self.assertEqual(receipt["state"], "start-failed")
        self.assertEqual(
            receipt["events"][-1]["error_code"],
            fixture["expected_error_code"],
        )
        self.assertEqual(receipt["address"]["port"], port)

    def test_interrupted_run_still_writes_stop_and_release_receipt(self) -> None:
        fixture = json.loads(
            (FIXTURES / "interrupted-process-fixture.json").read_text(encoding="utf-8")
        )
        receipt_path = self.temp_root / "interrupted.json"
        started_urls = []

        def interrupt() -> None:
            raise KeyboardInterrupt

        with self.assertRaises(KeyboardInterrupt):
            run_server(
                self.root,
                0,
                receipt_path,
                wait=interrupt,
                on_started=lambda server: started_urls.append(server.url),
            )
        self.assertEqual(len(started_urls), 1)
        receipt = json.loads(receipt_path.read_text(encoding="utf-8"))
        self.assertEqual(receipt["state"], "stopped")
        self.assertEqual(receipt["events"][-1]["reason"], fixture["expected_reason"])
        self.assertTrue(receipt["events"][-1]["port_released"])

    def test_port_release_probe_rejects_active_listener_and_passes_after_close(self) -> None:
        listener = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        listener.bind(("127.0.0.1", 0))
        listener.listen()
        port = listener.getsockname()[1]
        try:
            self.assertFalse(is_loopback_port_released(port))
        finally:
            listener.close()
        self.assertTrue(is_loopback_port_released(port))

    def test_port_release_probe_sets_reuseaddr_only_on_posix(self) -> None:
        self.assertEqual(LocalThreadingHTTPServer.allow_reuse_address, os.name != "nt")
        with mock.patch("studio_preview.os.name", "posix"):
            posix_sock = mock.MagicMock()
            with mock.patch("studio_preview.socket.socket", return_value=posix_sock):
                self.assertTrue(is_loopback_port_released(45123))
            posix_sock.setsockopt.assert_called_once_with(
                socket.SOL_SOCKET,
                socket.SO_REUSEADDR,
                1,
            )
            posix_sock.bind.assert_called_once_with(("127.0.0.1", 45123))
            posix_sock.close.assert_called_once_with()

        with mock.patch("studio_preview.os.name", "nt"):
            nt_sock = mock.MagicMock()
            with mock.patch("studio_preview.socket.socket", return_value=nt_sock):
                self.assertTrue(is_loopback_port_released(45124))
            nt_sock.setsockopt.assert_not_called()
            nt_sock.bind.assert_called_once_with(("127.0.0.1", 45124))
            nt_sock.close.assert_called_once_with()


if __name__ == "__main__":
    unittest.main()
