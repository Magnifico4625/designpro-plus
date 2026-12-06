from __future__ import annotations

import base64
import hashlib
import json
import os
import subprocess
import tempfile
import threading
import unittest
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import urlparse


PLUGIN = Path(__file__).resolve().parents[1]
FETCH_SCRIPT = PLUGIN / "scripts" / "fetch_media.mjs"

# Valid 1x1 transparent PNG payload (real PNG magic bytes + IHDR/IDAT/IEND chunks)
PNG_1X1_BYTES = base64.b64decode(
    "iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAQAAAC1HAwCAAAAC0lEQVR42mNkYAAAAAYAAjCB0C8AAAAASUVORK5CYII="
)


def make_handler():
    class MockMediaHandler(BaseHTTPRequestHandler):
        def log_message(self, fmt: str, *args: object) -> None:  # noqa: D401
            return

        def do_GET(self) -> None:  # noqa: N802
            parsed = urlparse(self.path)
            host_header = self.headers.get("Host", "127.0.0.1")
            base_url = f"http://{host_header}"

            if parsed.path == "/wikimedia/w/api.php":
                payload = {
                    "batchcomplete": "",
                    "query": {
                        "pages": {
                            "101": {
                                "pageid": 101,
                                "index": 1,
                                "title": "File:Bakery sourdough table.png",
                                "imageinfo": [
                                    {
                                        "url": f"{base_url}/wikimedia/files/bakery-hero.png",
                                        "thumburl": f"{base_url}/wikimedia/files/bakery-hero.png",
                                        "width": 1600,
                                        "height": 1000,
                                        "thumbwidth": 1600,
                                        "thumbheight": 1000,
                                        "mime": "image/png",
                                        "descriptionurl": "https://commons.wikimedia.org/wiki/File:Bakery_sourdough_table.png",
                                        "extmetadata": {
                                            "ObjectName": {"value": "Artisan Sourdough Loaf"},
                                            "Artist": {"value": "<a href='https://commons.wikimedia.org/'>Anna Baker</a>"},
                                            "LicenseShortName": {"value": "CC BY-SA 4.0"},
                                            "LicenseUrl": {"value": "https://creativecommons.org/licenses/by-sa/4.0"},
                                        },
                                    }
                                ],
                            },
                            "102": {
                                "pageid": 102,
                                "index": 2,
                                "title": "File:Fairuse poster.png",
                                "imageinfo": [
                                    {
                                        "url": f"{base_url}/wikimedia/files/bakery-hero.png",
                                        "width": 1600,
                                        "height": 1000,
                                        "mime": "image/png",
                                        "extmetadata": {
                                            "Artist": {"value": "Studio X"},
                                            "LicenseShortName": {"value": "Fair use"},
                                        },
                                    }
                                ],
                            },
                            "103": {
                                "pageid": 103,
                                "index": 3,
                                "title": "File:Vertical loaf.png",
                                "imageinfo": [
                                    {
                                        "url": f"{base_url}/wikimedia/files/bakery-hero.png",
                                        "width": 950,
                                        "height": 1400,
                                        "mime": "image/png",
                                        "extmetadata": {
                                            "Artist": {"value": "Nordic Lens"},
                                            "LicenseShortName": {"value": "CC0"},
                                        },
                                    }
                                ],
                            },
                        }
                    },
                }
                body = json.dumps(payload).encode("utf-8")
                self.send_response(200)
                self.send_header("Content-Type", "application/json; charset=utf-8")
                self.send_header("Content-Length", str(len(body)))
                self.end_headers()
                self.wfile.write(body)
                return

            if parsed.path == "/wikimedia/files/bakery-hero.png":
                self.send_response(200)
                self.send_header("Content-Type", "image/png")
                self.send_header("Content-Length", str(len(PNG_1X1_BYTES)))
                self.end_headers()
                self.wfile.write(PNG_1X1_BYTES)
                return

            if parsed.path == "/wikimedia/files/not-an-image.jpg":
                body = b"<!doctype html><html><body>Not an image</body></html>"
                self.send_response(200)
                self.send_header("Content-Type", "text/html; charset=utf-8")
                self.send_header("Content-Length", str(len(body)))
                self.end_headers()
                self.wfile.write(body)
                return

            self.send_response(404)
            self.end_headers()

    return MockMediaHandler


def run_fetch_media(
    *args: str,
    env_overrides: dict[str, str | None] | None = None,
    cwd: Path | None = None,
) -> subprocess.CompletedProcess[str]:
    env = os.environ.copy()
    if env_overrides:
        for key, value in env_overrides.items():
            if value is None:
                env.pop(key, None)
            else:
                env[key] = value
    return subprocess.run(
        ["node", str(FETCH_SCRIPT), *args],
        cwd=str(cwd or PLUGIN.parent),
        env=env,
        capture_output=True,
        text=True,
        encoding="utf-8",
        check=False,
    )


class FetchMediaTests(unittest.TestCase):
    server: ThreadingHTTPServer
    thread: threading.Thread
    base_url: str

    @classmethod
    def setUpClass(cls) -> None:
        cls.server = ThreadingHTTPServer(("127.0.0.1", 0), make_handler())
        port = cls.server.server_address[1]
        cls.base_url = f"http://127.0.0.1:{port}"
        cls.thread = threading.Thread(target=cls.server.serve_forever, daemon=True)
        cls.thread.start()

    @classmethod
    def tearDownClass(cls) -> None:
        cls.server.shutdown()
        cls.server.server_close()

    def test_help_flag(self) -> None:
        res = run_fetch_media("--help")
        self.assertEqual(res.returncode, 0, res.stderr)
        self.assertIn("--source", res.stdout)
        self.assertIn("--manifest", res.stdout)

    def test_wikimedia_search_filters_licenses_and_orientation(self) -> None:
        res = run_fetch_media(
            "search",
            "artisan bread",
            "--source",
            "wikimedia",
            "--orientation",
            "landscape",
            "--min-width",
            "900",
            "--json",
            env_overrides={"DESIGNPRO_MEDIA_TEST_BASE_URL": self.base_url},
        )
        self.assertEqual(res.returncode, 0, res.stdout + res.stderr)
        data = json.loads(res.stdout)
        self.assertEqual(data["count"], 1, data)
        item = data["results"][0]
        self.assertEqual(item["source"], "wikimedia")
        self.assertEqual(item["license_short"], "CC BY-SA 4.0")
        self.assertEqual(item["author"], "Anna Baker")
        self.assertEqual(item["title"], "Artisan Sourdough Loaf")

    def test_fetch_downloads_valid_image_writes_manifest_and_attribution(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            site = Path(tmp) / "site"
            out_file = site / "assets" / "hero.png"
            manifest = site / "assets" / "media-manifest.json"
            attribution = site / "assets" / "ATTRIBUTION.md"

            res = run_fetch_media(
                "fetch",
                "artisan bread",
                "--source",
                "wikimedia",
                "--out",
                str(out_file),
                "--manifest",
                str(manifest),
                "--attribution",
                str(attribution),
                "--json",
                env_overrides={"DESIGNPRO_MEDIA_TEST_BASE_URL": self.base_url},
            )
            self.assertEqual(res.returncode, 0, res.stdout + res.stderr)
            self.assertTrue(out_file.is_file())
            self.assertEqual(out_file.read_bytes(), PNG_1X1_BYTES)

            expected_sha = hashlib.sha256(PNG_1X1_BYTES).hexdigest()
            manifest_data = json.loads(manifest.read_text(encoding="utf-8"))
            self.assertEqual(len(manifest_data["items"]), 1)
            entry = manifest_data["items"][0]
            self.assertEqual(entry["local_path"], "hero.png")
            self.assertEqual(entry["sha256"], expected_sha)
            self.assertEqual(entry["license_short"], "CC BY-SA 4.0")
            self.assertEqual(entry["author"], "Anna Baker")

            attr_text = attribution.read_text(encoding="utf-8")
            self.assertIn("Anna Baker", attr_text)
            self.assertIn("CC BY-SA 4.0", attr_text)
            self.assertIn("hero.png", attr_text)

    def test_blocks_pinterest_and_unapproved_hosts(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            out_file = Path(tmp) / "blocked.jpg"
            for url in (
                "https://i.pinimg.com/originals/test.jpg",
                "https://www.pinterest.com/pin/12345/",
                "https://unapproved.example.com/photo.jpg",
            ):
                res = run_fetch_media(
                    "download",
                    url,
                    "--out",
                    str(out_file),
                    env_overrides={"DESIGNPRO_MEDIA_TEST_BASE_URL": self.base_url},
                )
                self.assertEqual(res.returncode, 1, f"Expected reject for {url}")
                self.assertFalse(out_file.exists())

    def test_rejects_non_image_payload(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            out_file = Path(tmp) / "fake.jpg"
            res = run_fetch_media(
                "download",
                f"{self.base_url}/wikimedia/files/not-an-image.jpg",
                "--out",
                str(out_file),
                env_overrides={"DESIGNPRO_MEDIA_TEST_BASE_URL": self.base_url},
            )
            self.assertEqual(res.returncode, 1, res.stdout + res.stderr)
            self.assertIn("magic bytes", res.stderr.lower())
            self.assertFalse(out_file.exists())

    def test_missing_api_keys_fail_explicitly_and_auto_falls_back(self) -> None:
        clean_env = {
            "PEXELS_API_KEY": None,
            "UNSPLASH_ACCESS_KEY": None,
            "DESIGNPRO_MEDIA_TEST_BASE_URL": self.base_url,
        }
        pexels_res = run_fetch_media("search", "bread", "--source", "pexels", env_overrides=clean_env)
        self.assertEqual(pexels_res.returncode, 1)
        self.assertIn("PEXELS_API_KEY", pexels_res.stderr)

        unsplash_res = run_fetch_media("search", "bread", "--source", "unsplash", env_overrides=clean_env)
        self.assertEqual(unsplash_res.returncode, 1)
        self.assertIn("UNSPLASH_ACCESS_KEY", unsplash_res.stderr)

        auto_res = run_fetch_media(
            "search",
            "bread",
            "--source",
            "auto",
            "--json",
            env_overrides=clean_env,
        )
        self.assertEqual(auto_res.returncode, 0, auto_res.stderr)
        data = json.loads(auto_res.stdout)
        self.assertEqual(data["count"], 1)
        self.assertEqual(data["results"][0]["source"], "wikimedia")


if __name__ == "__main__":
    unittest.main()
