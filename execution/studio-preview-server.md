# Studio preview server

## Purpose

Provide a deterministic, local-only comparison surface for four design
directions before a project commits to implementation. The pack is a bounded
prototype of the preview transport and neutral comparison shell; it does not
select a direction, generate assets, or write user decisions.

## Boundary

- Python standard library only.
- The server binds to `127.0.0.1`; remote and wildcard binds are not exposed.
- Port `0` requests an ephemeral operating-system-assigned port.
- HTTP is read-only. The only API routes are `GET /healthz` and
  `GET /api/manifest`.
- Static paths are resolved inside one built preview root. Encoded traversal,
  backslashes, NUL bytes, parent segments, and symlink escapes are rejected.
- The comparison UI is product-neutral and adds no design direction to the
  option pages.
- A no-JavaScript visit still exposes four named, keyboard-reachable links.
- User choice, agent orchestration, image generation, iteration receipts, and
  4 -> 2 -> 1 state transitions belong to later capability layers.
- Option payloads remain single self-contained HTML files. Arbitrary framework
  bundles, dependency servers, and multi-file candidate asset namespaces are
  outside this pack.

## Source manifest v1 (migration compatibility)

The source JSON object has:

```json
{
  "schema_version": "1.0.0",
  "session_id": "fixture-session",
  "title": "Direction review",
  "options": [
    {
      "id": "option-a",
      "title": "Option A",
      "summary": "Short observable distinction.",
      "preview_path": "options/option-a/index.html"
    }
  ]
}
```

Exactly four options are required. IDs use lowercase kebab-case and must be
unique. Every `preview_path` is a relative forward-slash path to a regular file
contained by the manifest directory. Existing `1.0.0` manifests and
`/options/<id>/` routes remain accepted.

## Source manifest v2 (revision-bound)

New callers should use `schema_version: 2.0.0`. In addition to the v1 display
fields, the top level requires `preview_id`, `plan_id`, `plan_revision`,
`project_id`, `project_revision`, and preview `revision`. Every option requires
its own immutable binding:

```json
{
  "id": "route-led",
  "project_id": "fixture-project",
  "project_revision": "project-r7",
  "direction_id": "route-led",
  "direction_revision": "direction-r1",
  "title": "Route led",
  "summary": "Observable structural distinction.",
  "preview_path": "options/route-led/index.html"
}
```

The option project binding must equal the top-level project binding. Direction
ID/revision pairs must be unique. V2 builds use
`/directions/<direction-id>/`; the built manifest preserves every project,
plan, preview, and direction revision rather than reducing the option to a
display label.

## Deterministic build

`build_preview()` validates the complete source manifest before creating the
target, assembles the tree in a sibling staging directory, and exposes it only
after every copy and manifest write succeeds. V1 uses the canonical
`options/<id>/index.html` route; v2 uses
`directions/<direction-id>/index.html`. The build copies the neutral UI bytes,
renders the four fallback cards into `index.html`, and writes canonical UTF-8
JSON.
There are no timestamps, random IDs, absolute paths, or host-specific values in
the build output. Building the same inputs twice must produce byte-identical
trees.

## Runtime API

| Route | Result |
|---|---|
| `/healthz` | JSON health response |
| `/api/manifest` | Canonical built manifest |
| `/` | Neutral comparison UI |
| `/options/<id>/` | Direction preview |
| `/directions/<direction-id>/` | Revision-bound v2 direction preview |

`PreviewServer.start()` returns only after the listening socket is active.
`stop()` shuts down, closes the socket, joins the worker thread, and is
idempotent. An optional lifecycle receipt is rewritten as canonical JSON after
start/health and stop. It records the loopback host, actual port, base URL,
complete route inventory, route status checks, stop reason, and a fresh bind
probe proving whether the port was released.

An occupied requested port fails with `PreviewError` and a `start-failed`
receipt whose error code is `occupied-port`. `run_server()` owns one start/wait/
stop cycle and writes an `interrupted` stop event when its wait boundary raises
`KeyboardInterrupt`.

CLI:

```powershell
python studio_preview.py build manifest.json preview
python studio_preview.py serve preview --port 0 --receipt lifecycle.json
```

## Prototype acceptance

- deterministic build across two independent target directories;
- exactly four visible fallback option links;
- desktop/mobile frame toggle when JavaScript is enabled;
- bind address is exactly `127.0.0.1`;
- ephemeral port is nonzero and healthy;
- API and static GET/HEAD work;
- POST, PUT, PATCH, and DELETE return `405`;
- plain, encoded, mixed-separator, and symlink traversal cannot escape root;
- stop releases the port;
- v2 options retain immutable project and Direction Contract bindings;
- start, health, occupied-port, interruption, and confirmed stop are
  machine-readable;
- an invalid partial-build fixture leaves no output tree;
- no Node, browser automation, network download, or generated asset is needed.

## Remaining limits

- A normal `KeyboardInterrupt` is recoverable; an operating-system hard kill
  cannot execute Python cleanup or append a stop receipt.
- Lifecycle serving is in-process. Detached-process discovery and recovery are
  not claimed.
- Self-contained HTML is the deliberate containment boundary. This pack does
  not claim arbitrary framework-bundle isolation.
