# DesignPro+ 1.3.0

Version `1.3.0`, 2026-12-05. Builds directly on the verified `v1.2.1` blind
arena turnaround (`10 wins - 0 losses - 2 ties` overall, `11-0-1` craft across
12 pairs, `100.0` automated technical score, `3/3` hard gates, `0` critical/serious
axe issues, `0` truthfulness flags), adding a legal stock-media pipeline,
structural hero composition variety, and a fast `2–3` `--render` lint budget.

## Added & Changed

- **Legal Stock Media Downloader ([scripts/fetch_media.mjs](scripts/fetch_media.mjs))
  & Guide ([references/media-sourcing.md](references/media-sourcing.md)):**
  - Zero-dependency Node 18+ ESM CLI with `search`, `download`, and `fetch`.
  - Keyless Wikimedia Commons commercial-license search (`CC0`, `Public Domain`,
    `CC BY`, `CC BY-SA`, rejecting `NC`/`ND`/`Fair use`/`Copyrighted`), plus
    optional `UNSPLASH_ACCESS_KEY` (`Unsplash`) and `PEXELS_API_KEY` (`Pexels`).
  - Strict domain allowlisting (explicitly blocking `pinterest.com`,
    `pinimg.com`, `instagram.com`, `cdninstagram.com`, `fbcdn.net`, watermarked
    agencies), magic-byte validation (`JPEG`/`PNG`/`WebP`), 15 MB size cap, and
    automatic local `media-manifest.json` (SHA-256) + `ATTRIBUTION.md`.
- **Media-Origin Lint Guardrails ([scripts/design_lint.mjs](scripts/design_lint.mjs)):**
  - Added blocking `floor-blocked-media-origin` across HTML `<img>`, `<source>`,
    inline styles, and CSS `url(...)`.
  - Added advisory `reflex-external-hotlink-image` urging local asset storage.
- **Anti-Convergence Hero Composition Geometry ([references/direct-build-craft.md](references/direct-build-craft.md)):**
  - Breaks cross-domain convergence onto one shared `50/50 split` by routing
    first-screen architecture across five explicit geometries (`Full-Bleed
    Editorial Canvas`, `Centered Sculptural Stage`, `Typographic Manifesto +
    Asymmetric Visual`, `Data / Developer Workbench`, or intentional `Split`).
- **Render-Lint Budget (`2–3` `--render` runs):**
  - Encourages instant static `design_lint.mjs ./site` checks during edits and
    bounds Playwright `--render` executions to hero slice, full build, and
    optional batch-fix verification (`v1.2.1` averaged 5–8 render calls / 609.7s).

## Verification (`v1.3.0` / `v1.3.1`)

- `scripts/validate_plugin_knowledge.py`: valid structure across `11` skills, `18` schemas, `16` admitted capabilities, shader catalog, and open reference corpus.
- Full standalone unit suite (`py -3.12 -X utf8 -m unittest discover -s tests -v`): **154/154 OK**, including `test_fetch_media.py` (`6/6` offline HTTP tests) and `test_design_lint.py` (`6/6` Playwright/`axe-core`/blocked-host/SVG-restraint tests).
- Host CLI validation (`agy plugin validate .`): `[ok]`.
- Live Wikimedia Commons smoke test (`search` + end-to-end JPEG `fetch` for `"sourdough bread"`).

## 1.3.1 patch (2026-12-06)

Following the **`v1.3.0`** English NYC Full-Media Blind Arena benchmark (`5–1–3` overall, `83.33%` decisive win rate, `6–1–2` visual craft & hierarchy, `3–0–6` distinctiveness, `100.0` automated tech score, `3/3` hard gates, `0` critical/serious axe issues, and **`635.33s`** fastest average build time in the cohort):

- **First-Frame Hero LCP Paint (`decoding="sync"`):** updated [references/media-sourcing.md](references/media-sourcing.md),
  [references/direct-build-craft.md](references/direct-build-craft.md), and added
  `reflex-hero-async-decode` in [scripts/design_lint.mjs](scripts/design_lint.mjs)
  so hero LCP images paint synchronously on initial render with `fetchpriority="high" decoding="sync"`.
- **Anti-Full-Bleed Convergence:** expanded Section 3 of [references/direct-build-craft.md](references/direct-build-craft.md)
  to alternate light/paper and dark registers (`Framed Poster / Ledge Banner`,
  `Typographic Manifesto + Asymmetric Visual`, selective `Full-Bleed`, `Sculptural Stage`, `Data Workbench`) across domains.
- **SVG Restraint on Photo-Backed Pages (`reflex-large-inline-svg-with-photos`):**
  reserves inline SVG on photo-backed pages for crisp UI icons, logo marks, and genuine `data-chart` plots while keeping UI-diagram / no-raster builds unrestricted.

### 1.3.1 Automated QA Verification (Not Yet Blind-Arena Scored)

- **Antigravity (`Hydrogen xHigh`, 3 NYC briefs):** `3/3` hard gates passed, `100.0` tech score, `0` Axe Crit+Ser, `0` truth flags, `642.0s` avg build time.
- **Codex (`gpt-6.2-sol high`, 3 NYC briefs):** `3/3` hard gates passed, `100.0` tech score, `0` Axe Crit+Ser, `0` truth flags, `60.2` cohort diversity score.
- **Antigravity (`Neon High`, Harbor & Spire NYC showcase):** `1/1` hard gate passed, `100.0` tech score, `0` Axe Crit+Ser, `0` truth flags, `0 FAIL / 0 WARN` rendered lint.

## 1.3.2 patch (2026-12-06)

- **Cross-OS SHA-256 Preservation ([.gitattributes](.gitattributes)):** preserves exact raw bytes (`-text`) on `knowledge/sources/**`, `knowledge/capabilities/**`, `knowledge/external/**`, and `tests/fixtures/valid/.designpro/**` so fresh clones on both Linux (`core.autocrlf=false`) and Windows (`core.autocrlf=true`) pass `scripts/validate_plugin_knowledge.py` without altering or disabling hash verification.
- **Synchronized Host Manifests (`1.3.2`):** aligned `"version": "1.3.2"` across [plugin.json](plugin.json) (Antigravity), [.codex-plugin/plugin.json](.codex-plugin/plugin.json) (Codex), and [.claude-plugin/plugin.json](.claude-plugin/plugin.json) (Claude Code), enforced by `tests/test_plugin_structure.py`.
- **Installation Clarity ([README.md](README.md)):** kept `One-Prompt Universal Install` as the primary path and renamed manual setup to `Clone & Validate` so local file validation is clearly distinguished from host plugin registration.
- **POSIX Loopback Port-Release Fix ([scripts/studio_preview.py](scripts/studio_preview.py)):** set `LocalThreadingHTTPServer.allow_reuse_address = os.name != "nt"` and added `is_loopback_port_released()` using POSIX-only `SO_REUSEADDR` (keeping Windows `allow_reuse_address = False` and strict non-reuse behavior intact) so residual `TIME_WAIT` sockets after teardown health probes do not trigger false `EADDRINUSE` failures while active listeners remain strictly rejected, covered by regression checks in [tests/test_studio_preview.py](tests/test_studio_preview.py).
- **Linux Chromium Discovery & Explicit Sandbox Control ([scripts/design_lint.mjs](scripts/design_lint.mjs)):** respects `PLAYWRIGHT_BROWSERS_PATH`, adds `chrome-headless-shell-linux64` / `chrome-linux64` / `/usr/bin/chromium-browser` lookup paths, explicitly passes `chromiumSandbox: true` by default (preventing Playwright's default `--no-sandbox` and never silently falling back on launch errors), and supports explicit `DESIGNPRO_CHROMIUM_NO_SANDBOX=1` on Linux only (`chromiumSandbox: false` + `--disable-setuid-sandbox`) when restricted containers require it (covered by [tests/test_design_lint.py](tests/test_design_lint.py), bringing the full suite to `157/157`).
- **Node Package & CI Isolation ([scripts/validate_plugin_knowledge.py](scripts/validate_plugin_knowledge.py), [.github/workflows/ci.yml](.github/workflows/ci.yml)):** excludes local `.git`, `node_modules`, and `__pycache__` trees during source/whitespace scanning so standalone `npm install` setups validate cleanly alongside an `ubuntu-latest` PR CI pipeline testing clean clones, extracted archives, Studio Preview port release, and real Chromium/axe-core tests.
