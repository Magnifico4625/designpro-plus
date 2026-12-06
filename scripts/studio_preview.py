#!/usr/bin/env python3
"""Build and serve a deterministic, read-only four-option studio preview."""

from __future__ import annotations

import argparse
import errno
import html
import json
import os
import posixpath
import re
import shutil
import socket
import tempfile
import threading
import urllib.parse
import urllib.request
from functools import partial
from http import HTTPStatus
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from typing import Any, Callable


PACK_ROOT = Path(__file__).resolve().parent
UI_ROOT = PACK_ROOT / "ui"
ID_PATTERN = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
REVISION_PATTERN = re.compile(r"^[A-Za-z0-9._-]+$")
READ_ONLY_ERROR = b'{"error":"read-only preview"}\n'


class PreviewError(ValueError):
    """A public, deterministic validation error."""


def _load_json(path: Path) -> dict[str, Any]:
    try:
        value = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        raise PreviewError(f"invalid manifest: {exc}") from exc
    if not isinstance(value, dict):
        raise PreviewError("manifest root must be an object")
    return value


def _contained_file(root: Path, relative: str) -> Path:
    if not isinstance(relative, str) or not relative:
        raise PreviewError("preview_path must be a non-empty string")
    if "\\" in relative or "\x00" in relative:
        raise PreviewError("preview_path must use safe forward-slash segments")
    pure = Path(relative)
    if pure.is_absolute() or any(part in {"", ".", ".."} for part in pure.parts):
        raise PreviewError("preview_path must stay inside the manifest directory")
    root = root.resolve()
    candidate = (root / pure).resolve()
    try:
        candidate.relative_to(root)
    except ValueError as exc:
        raise PreviewError("preview_path escapes the manifest directory") from exc
    if not candidate.is_file():
        raise PreviewError(f"preview file does not exist: {relative}")
    return candidate


def validate_manifest(path: Path) -> dict[str, Any]:
    path = path.resolve()
    manifest = _load_json(path)
    version = manifest.get("schema_version")
    if version == "1.0.0":
        allowed = {"schema_version", "session_id", "title", "options"}
        required_option_fields = {"id", "title", "summary", "preview_path"}
    elif version == "2.0.0":
        allowed = {
            "schema_version",
            "preview_id",
            "plan_id",
            "plan_revision",
            "project_id",
            "project_revision",
            "revision",
            "session_id",
            "title",
            "options",
        }
        required_option_fields = {
            "id",
            "title",
            "summary",
            "preview_path",
            "project_id",
            "project_revision",
            "direction_id",
            "direction_revision",
        }
    else:
        raise PreviewError("schema_version must be 1.0.0 or 2.0.0")
    extra = sorted(set(manifest) - allowed)
    if extra:
        raise PreviewError(f"unknown manifest fields: {extra}")
    missing = sorted(allowed - set(manifest))
    if missing:
        raise PreviewError(f"missing manifest fields: {missing}")
    session_id = manifest.get("session_id")
    if not isinstance(session_id, str) or not ID_PATTERN.fullmatch(session_id):
        raise PreviewError("session_id must use lowercase kebab-case")
    title = manifest.get("title")
    if not isinstance(title, str) or not title.strip():
        raise PreviewError("title must be a non-empty string")
    options = manifest.get("options")
    if not isinstance(options, list) or len(options) != 4:
        raise PreviewError("studio preview requires exactly four options")

    seen: set[str] = set()
    normalized: list[dict[str, str]] = []
    seen_directions: set[tuple[str, str]] = set()
    for index, option in enumerate(options):
        if not isinstance(option, dict):
            raise PreviewError(f"option {index} must be an object")
        if set(option) != required_option_fields:
            raise PreviewError(f"option {index} has an invalid field set")
        option_id = option.get("id")
        if not isinstance(option_id, str) or not ID_PATTERN.fullmatch(option_id):
            raise PreviewError(f"option {index} id must use lowercase kebab-case")
        if option_id in seen:
            raise PreviewError(f"duplicate option id: {option_id}")
        seen.add(option_id)
        option_title = option.get("title")
        summary = option.get("summary")
        if not isinstance(option_title, str) or not option_title.strip():
            raise PreviewError(f"option {option_id} title must be non-empty")
        if not isinstance(summary, str) or not summary.strip():
            raise PreviewError(f"option {option_id} summary must be non-empty")
        source = _contained_file(path.parent, option.get("preview_path"))
        normalized_option = {
            "id": option_id,
            "title": option_title.strip(),
            "summary": summary.strip(),
            "source_path": source.as_posix(),
            "route": f"options/{option_id}/index.html",
        }
        if version == "2.0.0":
            for field in ("project_id", "direction_id"):
                value = option.get(field)
                if not isinstance(value, str) or not ID_PATTERN.fullmatch(value):
                    raise PreviewError(f"option {option_id} {field} is invalid")
            for field in ("project_revision", "direction_revision"):
                value = option.get(field)
                if not isinstance(value, str) or not REVISION_PATTERN.fullmatch(value):
                    raise PreviewError(f"option {option_id} {field} is invalid")
            if (
                option["project_id"] != manifest["project_id"]
                or option["project_revision"] != manifest["project_revision"]
            ):
                raise PreviewError(
                    f"option {option_id} project binding differs from manifest"
                )
            direction_binding = (
                option["direction_id"],
                option["direction_revision"],
            )
            if direction_binding in seen_directions:
                raise PreviewError(f"duplicate direction binding: {direction_binding}")
            seen_directions.add(direction_binding)
            normalized_option.update(
                {
                    "project_id": option["project_id"],
                    "project_revision": option["project_revision"],
                    "direction_id": option["direction_id"],
                    "direction_revision": option["direction_revision"],
                    "route": (
                        f"directions/{option['direction_id']}/index.html"
                    ),
                }
            )
        normalized.append(normalized_option)
    normalized_manifest = {
        "schema_version": version,
        "session_id": session_id,
        "title": title.strip(),
        "options": normalized,
    }
    if version == "2.0.0":
        for field in ("preview_id", "plan_id", "project_id"):
            value = manifest.get(field)
            if not isinstance(value, str) or not ID_PATTERN.fullmatch(value):
                raise PreviewError(f"{field} is invalid")
        for field in (
            "plan_revision",
            "project_revision",
            "revision",
        ):
            value = manifest.get(field)
            if not isinstance(value, str) or not REVISION_PATTERN.fullmatch(value):
                raise PreviewError(f"{field} is invalid")
        normalized_manifest.update(
            {
                field: manifest[field]
                for field in (
                    "preview_id",
                    "plan_id",
                    "plan_revision",
                    "project_id",
                    "project_revision",
                    "revision",
                )
            }
        )
    return normalized_manifest


def _fallback_cards(options: list[dict[str, str]]) -> str:
    cards: list[str] = []
    for index, option in enumerate(options, start=1):
        option_id = html.escape(option["id"], quote=True)
        title = html.escape(option["title"])
        summary = html.escape(option["summary"])
        route = html.escape(option["route"], quote=True)
        cards.append(
            f"""      <article class="option-card" data-option="{option_id}">
        <header><span>{index:02d}</span><h2>{title}</h2></header>
        <p>{summary}</p>
        <div class="preview-frame" data-frame>
          <iframe src="{route}" title="Preview: {title}" loading="lazy" sandbox="allow-scripts allow-forms" referrerpolicy="no-referrer"></iframe>
        </div>
        <a class="open-link" href="{route}">Open {title}</a>
      </article>"""
        )
    return "\n".join(cards)


def _canonical_manifest(validated: dict[str, Any]) -> dict[str, Any]:
    manifest = {
        "schema_version": validated["schema_version"],
        "session_id": validated["session_id"],
        "title": validated["title"],
        "options": [
            {
                "id": item["id"],
                "title": item["title"],
                "summary": item["summary"],
                "route": item["route"],
                **(
                    {
                        "project_id": item["project_id"],
                        "project_revision": item["project_revision"],
                        "direction_id": item["direction_id"],
                        "direction_revision": item["direction_revision"],
                    }
                    if validated["schema_version"] == "2.0.0"
                    else {}
                ),
            }
            for item in validated["options"]
        ],
    }
    if validated["schema_version"] == "2.0.0":
        manifest.update(
            {
                field: validated[field]
                for field in (
                    "preview_id",
                    "plan_id",
                    "plan_revision",
                    "project_id",
                    "project_revision",
                    "revision",
                )
            }
        )
    return manifest


def build_preview(manifest_path: Path, output_root: Path) -> dict[str, Any]:
    """Build a byte-deterministic preview tree from a validated manifest."""
    validated = validate_manifest(manifest_path)
    output_root = output_root.resolve()
    if output_root.exists():
        if not output_root.is_dir():
            raise PreviewError("output path exists and is not a directory")
        if any(output_root.iterdir()):
            raise PreviewError("refusing to overwrite non-empty output directory")
    output_root.parent.mkdir(parents=True, exist_ok=True)
    stage = Path(
        tempfile.mkdtemp(
            prefix=f".{output_root.name}-partial-",
            dir=output_root.parent,
        )
    )
    try:
        template = (UI_ROOT / "index.html").read_text(encoding="utf-8")
        marker = "<!--STUDIO_OPTIONS-->"
        if template.count(marker) != 1:
            raise PreviewError("UI template must contain one option marker")
        rendered = template.replace(marker, _fallback_cards(validated["options"]))
        (stage / "index.html").write_text(rendered, encoding="utf-8", newline="\n")
        shutil.copyfile(UI_ROOT / "styles.css", stage / "styles.css")
        shutil.copyfile(UI_ROOT / "app.js", stage / "app.js")

        for item in validated["options"]:
            destination = stage / item["route"]
            destination.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(Path(item["source_path"]), destination)

        built_manifest = _canonical_manifest(validated)
        (stage / "manifest.json").write_text(
            json.dumps(
                built_manifest,
                ensure_ascii=False,
                indent=2,
                sort_keys=True,
            )
            + "\n",
            encoding="utf-8",
            newline="\n",
        )
        if output_root.exists():
            output_root.rmdir()
        stage.replace(output_root)
    except Exception:
        shutil.rmtree(stage, ignore_errors=True)
        raise
    return built_manifest


def _resolve_static(root: Path, request_target: str) -> Path | None:
    parsed = urllib.parse.urlsplit(request_target)
    try:
        decoded = urllib.parse.unquote(parsed.path, errors="strict")
    except (UnicodeDecodeError, ValueError):
        return None
    if "\\" in decoded or "\x00" in decoded:
        return None
    parts = decoded.split("/")
    if any(part in {".", ".."} for part in parts):
        return None
    normalized = posixpath.normpath(decoded)
    if normalized.startswith("../") or normalized == "..":
        return None
    relative = normalized.lstrip("/")
    candidate = (root / relative).resolve()
    try:
        candidate.relative_to(root)
    except ValueError:
        return None
    if candidate.is_dir():
        candidate = (candidate / "index.html").resolve()
        try:
            candidate.relative_to(root)
        except ValueError:
            return None
    return candidate if candidate.is_file() else None


class PreviewRequestHandler(BaseHTTPRequestHandler):
    """Read-only handler with explicit containment checks."""

    server_version = "DesignProStudioPreview/0.1"
    root: Path
    manifest_bytes: bytes

    def __init__(
        self,
        *args: Any,
        root: Path,
        manifest_bytes: bytes,
        **kwargs: Any,
    ) -> None:
        self.root = root.resolve()
        self.manifest_bytes = manifest_bytes
        super().__init__(*args, **kwargs)

    def log_message(self, format: str, *args: Any) -> None:
        return

    def _write(
        self,
        status: HTTPStatus,
        body: bytes,
        content_type: str,
        *,
        send_body: bool = True,
    ) -> None:
        self.send_response(status)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.send_header("X-Content-Type-Options", "nosniff")
        self.send_header("Content-Security-Policy", "default-src 'self'; frame-src 'self'; style-src 'self' 'unsafe-inline'; script-src 'self' 'unsafe-inline'; img-src 'self' data:; connect-src 'self'; object-src 'none'; base-uri 'none'")
        self.end_headers()
        if send_body:
            self.wfile.write(body)

    def _serve(self, *, send_body: bool) -> None:
        path = urllib.parse.urlsplit(self.path).path
        if path == "/healthz":
            self._write(
                HTTPStatus.OK,
                b'{"status":"ok"}\n',
                "application/json; charset=utf-8",
                send_body=send_body,
            )
            return
        if path == "/api/manifest":
            self._write(
                HTTPStatus.OK,
                self.manifest_bytes,
                "application/json; charset=utf-8",
                send_body=send_body,
            )
            return
        target = _resolve_static(self.root, self.path)
        if target is None:
            self._write(
                HTTPStatus.NOT_FOUND,
                b"Not found\n",
                "text/plain; charset=utf-8",
                send_body=send_body,
            )
            return
        suffix = target.suffix.lower()
        content_type = {
            ".html": "text/html; charset=utf-8",
            ".css": "text/css; charset=utf-8",
            ".js": "text/javascript; charset=utf-8",
            ".json": "application/json; charset=utf-8",
            ".svg": "image/svg+xml",
            ".png": "image/png",
            ".jpg": "image/jpeg",
            ".jpeg": "image/jpeg",
            ".webp": "image/webp",
        }.get(suffix, "application/octet-stream")
        self._write(
            HTTPStatus.OK,
            target.read_bytes(),
            content_type,
            send_body=send_body,
        )

    def do_GET(self) -> None:
        self._serve(send_body=True)

    def do_HEAD(self) -> None:
        self._serve(send_body=False)

    def _read_only(self) -> None:
        self._write(
            HTTPStatus.METHOD_NOT_ALLOWED,
            READ_ONLY_ERROR,
            "application/json; charset=utf-8",
        )

    do_POST = _read_only
    do_PUT = _read_only
    do_PATCH = _read_only
    do_DELETE = _read_only


class LocalThreadingHTTPServer(ThreadingHTTPServer):
    daemon_threads = True
    # Allow POSIX rebind over TIME_WAIT sockets after shutdown while keeping
    # Windows strict (where SO_REUSEADDR permits hijacking active listeners).
    allow_reuse_address = os.name != "nt"


def is_loopback_port_released(port: int) -> bool:
    """Return True when ``127.0.0.1:port`` can be bound cleanly."""
    probe = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    try:
        if os.name != "nt":
            # Allow POSIX rebind over TIME_WAIT sockets while active listeners still raise EADDRINUSE.
            probe.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        probe.bind(("127.0.0.1", port))
        return True
    except OSError:
        return False
    finally:
        probe.close()


class PreviewServer:
    """In-process lifecycle wrapper used by the CLI and deterministic tests."""

    def __init__(
        self,
        root: Path,
        port: int = 0,
        *,
        receipt_path: Path | None = None,
    ) -> None:
        self.root = root.resolve()
        if not self.root.is_dir():
            raise PreviewError(f"preview root does not exist: {self.root}")
        manifest_path = self.root / "manifest.json"
        if not manifest_path.is_file():
            raise PreviewError("built preview is missing manifest.json")
        self._manifest_bytes = manifest_path.read_bytes()
        self._manifest = json.loads(self._manifest_bytes)
        self._requested_port = port
        self._receipt_path = receipt_path.resolve() if receipt_path else None
        self._httpd: LocalThreadingHTTPServer | None = None
        self._thread: threading.Thread | None = None
        self._lifecycle: dict[str, Any] | None = None

    @property
    def port(self) -> int:
        if self._httpd is None:
            raise PreviewError("server is not running")
        return int(self._httpd.server_address[1])

    @property
    def url(self) -> str:
        return f"http://127.0.0.1:{self.port}/"

    def _routes(self) -> list[str]:
        return [
            "/",
            "/healthz",
            "/api/manifest",
            *[
                f"/{option['route'].removesuffix('index.html')}"
                for option in self._manifest["options"]
            ],
        ]

    def _write_receipt(self) -> None:
        if self._receipt_path is None or self._lifecycle is None:
            return
        self._receipt_path.parent.mkdir(parents=True, exist_ok=True)
        self._receipt_path.write_text(
            json.dumps(self._lifecycle, indent=2, sort_keys=True) + "\n",
            encoding="utf-8",
            newline="\n",
        )

    def _start_failure(self, port: int, error_code: str, detail: str) -> None:
        self._lifecycle = {
            "schema_version": "1.0.0",
            "state": "start-failed",
            "address": {
                "host": "127.0.0.1",
                "port": port,
                "base_url": f"http://127.0.0.1:{port}/",
            },
            "routes": self._routes(),
            "events": [
                {
                    "event": "start",
                    "status": "failed",
                    "error_code": error_code,
                    "detail": detail,
                }
            ],
        }
        self._write_receipt()

    def _health_snapshot(self) -> tuple[list[dict[str, Any]], bool]:
        checks: list[dict[str, Any]] = []
        for route in self._routes():
            try:
                with urllib.request.urlopen(self.url.rstrip("/") + route, timeout=2) as response:
                    status = response.status
            except Exception:
                status = 0
            checks.append({"route": route, "status": status})
        return checks, all(check["status"] == 200 for check in checks)

    def start(self) -> "PreviewServer":
        if self._httpd is not None:
            return self
        handler = partial(
            PreviewRequestHandler,
            root=self.root,
            manifest_bytes=self._manifest_bytes,
        )
        try:
            self._httpd = LocalThreadingHTTPServer(
                ("127.0.0.1", self._requested_port),
                handler,
            )
        except OSError as exc:
            occupied_codes = {errno.EADDRINUSE, 10048}
            error_code = (
                "occupied-port"
                if exc.errno in occupied_codes or getattr(exc, "winerror", None) in occupied_codes
                else "bind-failed"
            )
            self._start_failure(self._requested_port, error_code, str(exc))
            if error_code == "occupied-port":
                raise PreviewError(
                    f"loopback port {self._requested_port} is occupied"
                ) from exc
            raise PreviewError(f"could not bind loopback preview: {exc}") from exc
        self._thread = threading.Thread(
            target=self._httpd.serve_forever,
            name="studio-preview-server",
            daemon=True,
        )
        self._thread.start()
        checks, healthy = self._health_snapshot()
        self._lifecycle = {
            "schema_version": "1.0.0",
            "state": "running",
            "address": {
                "host": "127.0.0.1",
                "port": self.port,
                "base_url": self.url,
            },
            "routes": self._routes(),
            "events": [
                {"event": "start", "status": "listening"},
                {
                    "event": "health",
                    "status": "healthy" if healthy else "failed",
                    "all_routes_responded": healthy,
                    "checks": checks,
                },
            ],
        }
        self._write_receipt()
        if not healthy:
            self.stop(reason="health-failed")
            raise PreviewError("preview health or route inventory check failed")
        return self

    def stop(self, *, reason: str = "requested") -> None:
        httpd, thread = self._httpd, self._thread
        if httpd is None:
            return
        httpd.shutdown()
        httpd.server_close()
        if thread is not None:
            thread.join(timeout=5)
            if thread.is_alive():
                raise PreviewError("server thread did not stop")
        self._httpd = None
        self._thread = None
        port_released = is_loopback_port_released(int(httpd.server_address[1]))
        if self._lifecycle is not None:
            self._lifecycle["state"] = "stopped"
            self._lifecycle["events"].append(
                {
                    "event": "stop",
                    "status": "stopped",
                    "reason": reason,
                    "port_released": port_released,
                }
            )
            self._write_receipt()
        if not port_released:
            raise PreviewError("server stopped but port release was not confirmed")

    def __enter__(self) -> "PreviewServer":
        return self.start()

    def __exit__(self, *_: object) -> None:
        self.stop()


def run_server(
    root: Path,
    port: int,
    receipt_path: Path,
    *,
    wait: Callable[[], None],
    on_started: Callable[[PreviewServer], None] | None = None,
) -> None:
    """Serve until ``wait`` returns or raises, always recording teardown."""
    server = PreviewServer(root, port, receipt_path=receipt_path).start()
    if on_started is not None:
        on_started(server)
    reason = "completed"
    try:
        wait()
    except KeyboardInterrupt:
        reason = "interrupted"
        raise
    except BaseException:
        reason = "failed"
        raise
    finally:
        server.stop(reason=reason)


def _parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    subparsers = parser.add_subparsers(dest="command", required=True)
    build = subparsers.add_parser("build", help="Build deterministic preview files")
    build.add_argument("manifest", type=Path)
    build.add_argument("output", type=Path)
    serve = subparsers.add_parser("serve", help="Serve a built preview locally")
    serve.add_argument("root", type=Path)
    serve.add_argument("--port", type=int, default=0)
    serve.add_argument("--receipt", type=Path)
    return parser.parse_args()


def main() -> int:
    args = _parse_args()
    if args.command == "build":
        manifest = build_preview(args.manifest, args.output)
        print(
            f"OK: built {len(manifest['options'])} options at "
            f"{args.output.resolve()}"
        )
        return 0
    receipt_path = args.receipt or (args.root / "lifecycle-receipt.json")
    try:
        run_server(
            args.root,
            args.port,
            receipt_path,
            wait=threading.Event().wait,
            on_started=lambda server: print(
                f"OK: studio preview listening at {server.url}",
                flush=True,
            ),
        )
    except KeyboardInterrupt:
        pass
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
