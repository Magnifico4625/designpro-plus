# Generic static adapter

## Purpose

Provide a deterministic, non-executing boundary between a DesignPro+ direction and a static or explicitly commanded web repository. The adapter inventories routes, validates safe relative paths, inspects built HTML, reports missing local assets, and returns the exact command plan. It never executes project commands by itself.

## Manifest

Store the project manifest at `.designpro/adapter-manifest.json`.

- `static-directory`: `output_dir` already contains the served files and build may be `null`.
- `explicit-command`: the manifest records build, preview, and stop argv arrays. The implementation agent executes authorized commands directly and records them in the Build Receipt.
- All paths are forward-slash, project-relative, and unable to escape the project root.
- Every route maps to an HTML entry relative to `output_dir`.

## Procedure

1. Run inspection before build to validate the manifest and command plan.
2. Execute the recorded build command through the normal repository workflow.
3. Run inspection with `--require-output`.
4. Start and stop the preview through the explicit recorded commands.
5. Record command outcomes, output inventory, preview health, and stop evidence in the Build Receipt.

## Inspection

```powershell
python adapters/generic-static/inspect_adapter.py ./web-project
python adapters/generic-static/inspect_adapter.py ./web-project --require-output
```

The report checks route files, doctype, document language, title, main landmark, H1, and unresolved local `src`/`href` targets. It does not replace browser, accessibility, visual, or runtime QA.

## Safety

- Inspection does not invoke a shell or any manifest command.
- Missing output before build is `planned`, not a fabricated pass.
- Missing output under `--require-output` fails.
- A path escaping the project root fails closed.
- Server process ownership and cleanup remain explicit in the Build Receipt.
