from __future__ import annotations

import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


PLUGIN = Path(__file__).resolve().parents[1]
LINT_SCRIPT = PLUGIN / "scripts" / "design_lint.mjs"


def run_lint(*args: str, cwd: Path | None = None) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        ["node", str(LINT_SCRIPT), *args],
        cwd=str(cwd or PLUGIN.parent),
        capture_output=True,
        text=True,
        encoding="utf-8",
        check=False,
    )


CLEAN_HTML = """<!doctype html>
<html lang="ru">
<head>
  <meta charset="utf-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1" />
  <title>Trace & Craft — Демо</title>
  <link rel="stylesheet" href="styles.css" />
</head>
<body>
  <header>
    <nav aria-label="Основная навигация">
      <a href="#overview">Обзор</a>
      <a href="#diagram">Схема</a>
      <a href="#booking">Запись</a>
    </nav>
  </header>
  <main id="overview">
    <section class="hero">
      <div class="hero-copy">
        <h1>Точный контроль <em>задержек</em></h1>
        <p>График работы цеха: Вт–Вс, 08:00–20:00, параметры R19 · 5×112 · ET35.</p>
        <a class="btn" href="#booking">Оставить заявку</a>
      </div>
      <div class="hero-visual" id="diagram">
        <svg viewBox="0 0 240 120" width="240" height="120" role="img" aria-label="Архитектурная схема узла">
          <rect x="8" y="20" width="90" height="80" rx="8" fill="#1e2430" stroke="#78aaff" />
          <line x1="98" y1="60" x2="142" y2="60" stroke="#78aaff" stroke-width="2" />
          <rect x="142" y="20" width="90" height="80" rx="8" fill="#1e2430" stroke="#f59e0b" />
        </svg>
      </div>
    </section>
    <section id="booking">
      <h2>Заявка на проверку</h2>
      <form id="lead-form" action="#submitted">
        <label for="client-name">Имя</label>
        <input id="client-name" name="client_name" type="text" required />
        <label for="client-time">Удобное окно</label>
        <input id="client-time" name="slot_window" type="text" />
        <button type="submit" class="btn">Отправить</button>
      </form>
    </section>
  </main>
</body>
</html>
"""

CLEAN_CSS = """
:root {
  --bg: #0f131a;
  --surface: #181f2a;
  --ink: #f3f6fc;
  --accent: #f59e0b;
  --accent-ink: #111419;
  --focus: #93c5fd;
}
html, body {
  margin: 0;
  padding: 0;
  overflow-x: clip;
  background: var(--bg);
  color: var(--ink);
  font-family: system-ui, -apple-system, sans-serif;
  line-height: 1.5;
}
header, main {
  max-width: 1120px;
  margin: 0 auto;
  padding: 16px 24px;
}
nav {
  display: flex;
  gap: 20px;
}
a, button, input {
  font: inherit;
}
a {
  color: var(--focus);
  text-decoration: underline;
}
.btn {
  display: inline-flex;
  align-items: center;
  min-height: 44px;
  padding: 0 18px;
  border-radius: 8px;
  background: var(--accent);
  color: var(--accent-ink);
  border: 0;
  text-decoration: none;
  font-weight: 600;
  transition: transform 150ms ease, opacity 150ms ease;
}
.btn:hover {
  transform: translateY(-1px);
}
input {
  min-height: 44px;
  padding: 0 12px;
  background: var(--surface);
  color: var(--ink);
  border: 1px solid #475569;
  border-radius: 6px;
}
a:focus-visible, button:focus-visible, input:focus-visible {
  outline: 3px solid var(--focus);
  outline-offset: 2px;
}
.hero {
  display: grid;
  grid-template-columns: minmax(0, 1.1fr) minmax(0, 0.9fr);
  gap: 24px;
  align-items: center;
  padding: 24px 0;
}
@media (max-width: 720px) {
  .hero {
    grid-template-columns: minmax(0, 1fr);
  }
}
@media (prefers-reduced-motion: reduce) {
  .btn {
    transition: none;
  }
}
"""

FLAWED_HTML = """<!doctype html>
<html>
<head>
  <meta charset="utf-8" />
  <title>Flawed Page</title>
  <style>
    body { margin: 0; background: #ffffff; color: #333333; overflow-x: hidden; }
    .wide-box { width: 1600px; height: 40px; }
    .low-contrast { color: #cccccc; background: #ffffff; }
    .reveal-box { opacity: 0; }
    .btn { transition: all 0.2s ease; outline: none; }
    @keyframes slideWidth { from { width: 10px; } to { width: 120px; } }
    .anim { animation: slideWidth 2s infinite; }
  </style>
</head>
<body>
  <section class="hero">
    <div class="eyebrow">Fast</div>
    <h1>Super <em>smart</em> workflow</h1>
    <p class="low-contrast">Что честно отсутствует на этой странице: реальные клиенты.</p>
    <p>Fast · Simple · Reliable</p>
    <div class="window-dots"><span style="background:#ff5f56"></span></div>
    <button class="btn">🔥 Launch</button>
    <img src="missing-hero.png" loading="lazy" />
    <div class="eyebrow">One</div>
    <div class="eyebrow">Two</div>
    <div class="wide-box">overflow</div>
    <h3>Skipped heading</h3>
  </section>
</body>
</html>
"""


class DesignLintTests(unittest.TestCase):
    def test_help_flag(self) -> None:
        res = run_lint("--help")
        self.assertEqual(res.returncode, 0, res.stderr)
        self.assertIn("--render", res.stdout)
        self.assertIn("--before", res.stdout)

    def test_clean_dark_page_with_dash_and_svg_passes_rendered_lint(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            site = Path(tmp) / "site"
            shots = Path(tmp) / "shots"
            site.mkdir()
            (site / "index.html").write_text(CLEAN_HTML, encoding="utf-8")
            (site / "styles.css").write_text(CLEAN_CSS, encoding="utf-8")

            res = run_lint(
                str(site),
                "--render",
                "--json",
                "--screenshots",
                str(shots),
            )
            self.assertEqual(res.returncode, 0, res.stdout + res.stderr)
            report = json.loads(res.stdout)
            self.assertEqual(report["summary"]["render"]["status"], "ran")
            self.assertEqual(report["summary"]["floor_fails"], 0, report["findings"])
            self.assertEqual(report["summary"]["reflex_warns"], 0, report["findings"])
            for fname in ("desktop-fold.png", "desktop-full.png", "mobile-fold.png"):
                self.assertTrue((shots / fname).is_file(), f"missing {fname}")

            hero_shots = Path(tmp) / "hero-shots"
            hero_res = run_lint(
                str(site),
                "--render",
                "--stage",
                "hero",
                "--json",
                "--screenshots",
                str(hero_shots),
            )
            self.assertEqual(hero_res.returncode, 0, hero_res.stdout + hero_res.stderr)
            for fname in ("hero-1280x800.png", "hero-1440x900.png", "hero-390x844.png"):
                self.assertTrue((hero_shots / fname).is_file(), f"missing {fname}")

    def test_flawed_page_catches_floor_and_reflex_violations(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            site = Path(tmp) / "flawed"
            site.mkdir()
            (site / "index.html").write_text(FLAWED_HTML, encoding="utf-8")

            res = run_lint(str(site), "--render", "--json")
            self.assertEqual(res.returncode, 1, res.stdout + res.stderr)
            report = json.loads(res.stdout)
            rules = {item["rule"] for item in report["findings"]}

            for expected_floor in (
                "floor-transition-all",
                "floor-layout-animation",
                "floor-overflow-hidden-root",
                "floor-focus-suppression",
                "floor-reduced-motion-missing",
                "floor-hidden-at-rest",
                "floor-missing-tokens",
                "floor-missing-lang",
                "floor-missing-main",
                "floor-img-missing-alt",
                "floor-emoji-ui-icon",
                "floor-render-overflow",
                "floor-broken-image",
                "floor-axe-color-contrast",
            ):
                self.assertIn(expected_floor, rules, f"missing {expected_floor} in {rules}")

            for expected_reflex in (
                "reflex-eyebrow-stack",
                "reflex-fake-window-dots",
                "reflex-middle-dot-chain",
                "reflex-defensive-disclaimer",
            ):
                self.assertIn(expected_reflex, rules, f"missing {expected_reflex} in {rules}")

            self.assertIn("finish-heading-hierarchy", rules)
            self.assertIn("finish-hero-lazy-img", rules)

    def test_redesign_before_and_kept_snapshot(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            site = Path(tmp) / "redesign"
            snap = Path(tmp) / "before.json"
            site.mkdir()
            (site / "index.html").write_text(CLEAN_HTML, encoding="utf-8")
            (site / "styles.css").write_text(CLEAN_CSS, encoding="utf-8")

            before_res = run_lint(str(site), "--before", str(snap), "--json")
            self.assertEqual(before_res.returncode, 0, before_res.stderr)
            self.assertTrue(snap.is_file())

            kept_ok = run_lint(str(site), "--kept", str(snap), "--json")
            self.assertEqual(kept_ok.returncode, 0, kept_ok.stdout)

            # Drop schedule token and a form field to simulate accidental redesign loss
            broken_html = CLEAN_HTML.replace("Вт–Вс, 08:00–20:00", "ежедневно").replace(
                'name="slot_window"', ""
            ).replace('id="client-time"', "")
            (site / "index.html").write_text(broken_html, encoding="utf-8")

            kept_fail = run_lint(str(site), "--kept", str(snap), "--json")
            self.assertEqual(kept_fail.returncode, 1, kept_fail.stdout)
            report = json.loads(kept_fail.stdout)
            kept_msgs = [
                f["message"] for f in report["findings"] if f["rule"] == "floor-kept-regression"
            ]
            self.assertGreaterEqual(len(kept_msgs), 2, kept_msgs)

    def test_blocked_media_origin_and_external_hotlink(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            site = Path(tmp) / "media-check"
            site.mkdir()
            (site / "styles.css").write_text(
                CLEAN_CSS + '\n.bg-bad { background-image: url("https://scontent.cdninstagram.com/v/sample.jpg"); }\n',
                encoding="utf-8",
            )
            (site / "index.html").write_text(
                CLEAN_HTML.replace(
                    "</section>\n    <section id=\"booking\">",
                    '  <img src="https://i.pinimg.com/originals/ab/cd/test.jpg" alt="Blocked pin" />\n'
                    '      <img src="https://cdn.example.com/photo.jpg" alt="Remote hotlink" />\n'
                    '    </section>\n    <section id="booking">',
                ),
                encoding="utf-8",
            )

            res = run_lint(str(site), "--json")
            self.assertEqual(res.returncode, 1, res.stdout + res.stderr)
            report = json.loads(res.stdout)
            blocked = [f for f in report["findings"] if f["rule"] == "floor-blocked-media-origin"]
            hotlinks = [f for f in report["findings"] if f["rule"] == "reflex-external-hotlink-image"]
            self.assertGreaterEqual(len(blocked), 2, report["findings"])
            self.assertEqual(len(hotlinks), 1, report["findings"])

    def test_v131_hero_async_decode_and_svg_restraint(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            bad = Path(tmp) / "bad-media-svg"
            bad.mkdir()
            (bad / "styles.css").write_text(CLEAN_CSS, encoding="utf-8")
            (bad / "index.html").write_text(
                CLEAN_HTML.replace(
                    '<div class="hero-visual" id="diagram">',
                    '<div class="hero-visual" id="diagram">\n'
                    '        <img src="assets/hero.jpg" alt="Street food counter" decoding="async" fetchpriority="high" />',
                ).replace(
                    'viewBox="0 0 240 120" width="240" height="120"',
                    'viewBox="0 0 420 260" width="420" height="260"',
                ),
                encoding="utf-8",
            )
            bad_res = run_lint(str(bad), "--json")
            self.assertEqual(bad_res.returncode, 0, bad_res.stdout + bad_res.stderr)
            bad_report = json.loads(bad_res.stdout)
            bad_rules = {f["rule"] for f in bad_report["findings"]}
            self.assertIn("reflex-hero-async-decode", bad_rules, bad_report["findings"])
            self.assertIn("reflex-large-inline-svg-with-photos", bad_rules, bad_report["findings"])

            good = Path(tmp) / "good-media-svg"
            good.mkdir()
            (good / "styles.css").write_text(CLEAN_CSS, encoding="utf-8")
            (good / "index.html").write_text(
                CLEAN_HTML.replace(
                    '<div class="hero-visual" id="diagram">',
                    '<div class="hero-visual" id="diagram">\n'
                    '        <img src="assets/hero.jpg" alt="Street food counter" decoding="sync" fetchpriority="high" />',
                )
                .replace(
                    'viewBox="0 0 240 120" width="240" height="120" role="img"',
                    'viewBox="0 0 24 24" width="20" height="20" role="img"',
                )
                .replace(
                    "</section>",
                    '  <svg data-chart="true" viewBox="0 0 400 200" width="400" height="200" role="img" aria-label="Chart"><rect x="10" y="10" width="40" height="180"/></svg>\n    </section>',
                ),
                encoding="utf-8",
            )
            good_res = run_lint(str(good), "--json")
            self.assertEqual(good_res.returncode, 0, good_res.stdout + good_res.stderr)
            good_report = json.loads(good_res.stdout)
            good_rules = {f["rule"] for f in good_report["findings"]}
            self.assertNotIn("reflex-hero-async-decode", good_rules, good_report["findings"])
            self.assertNotIn("reflex-large-inline-svg-with-photos", good_rules, good_report["findings"])

    def test_no_sandbox_requires_explicit_linux_opt_in(self) -> None:
        lint_src = LINT_SCRIPT.read_text(encoding="utf-8")
        self.assertIn("chromiumSandbox: true", lint_src)
        self.assertIn("chromiumSandbox: false", lint_src)
        self.assertIn('DESIGNPRO_CHROMIUM_NO_SANDBOX === "1"', lint_src)
        self.assertIn('process.platform === "linux"', lint_src)

        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            site = root / "site"
            site.mkdir()
            (site / "index.html").write_text(CLEAN_HTML, encoding="utf-8")
            (site / "styles.css").write_text(CLEAN_CSS, encoding="utf-8")
            log_path = root / "launch-log.json"
            fake_pw = root / "fake-pw.mjs"
            fake_pw.write_text(
                "import fs from 'node:fs';\n"
                "let calls = 0;\n"
                "export const chromium = {\n"
                "  async launch(opts) {\n"
                "    const log = fs.existsSync(process.env.FAKE_LAUNCH_LOG)\n"
                "      ? JSON.parse(fs.readFileSync(process.env.FAKE_LAUNCH_LOG, 'utf8')) : [];\n"
                "    log.push(opts);\n"
                "    fs.writeFileSync(process.env.FAKE_LAUNCH_LOG, JSON.stringify(log));\n"
                "    calls += 1;\n"
                "    throw new Error('simulated launch error #' + calls);\n"
                "  }\n"
                "};\n",
                encoding="utf-8",
            )

            base_env = {k: v for k, v in os.environ.items() if k != "DESIGNPRO_CHROMIUM_NO_SANDBOX"}
            base_env["DESIGNPRO_PLAYWRIGHT_PATH"] = str(fake_pw)
            base_env["FAKE_LAUNCH_LOG"] = str(log_path)
            res = subprocess.run(
                ["node", str(LINT_SCRIPT), str(site), "--render", "--json"],
                cwd=str(PLUGIN.parent),
                env=base_env,
                capture_output=True,
                text=True,
                encoding="utf-8",
                check=False,
            )
            self.assertNotEqual(res.returncode, 0)
            attempts = json.loads(log_path.read_text(encoding="utf-8"))
            self.assertGreaterEqual(len(attempts), 1)
            for opt in attempts:
                self.assertIs(opt.get("chromiumSandbox"), True, opt)
                self.assertNotIn("--no-sandbox", opt.get("args", []))
                self.assertNotIn("--disable-setuid-sandbox", opt.get("args", []))

            log_path.unlink()
            opt_env = dict(base_env)
            opt_env["DESIGNPRO_CHROMIUM_NO_SANDBOX"] = "1"
            opt_res = subprocess.run(
                ["node", str(LINT_SCRIPT), str(site), "--render", "--json"],
                cwd=str(PLUGIN.parent),
                env=opt_env,
                capture_output=True,
                text=True,
                encoding="utf-8",
                check=False,
            )
            self.assertNotEqual(opt_res.returncode, 0)
            opt_attempts = json.loads(log_path.read_text(encoding="utf-8"))
            self.assertGreaterEqual(len(opt_attempts), 1)
            if sys.platform.startswith("linux"):
                for opt in opt_attempts:
                    self.assertIs(opt.get("chromiumSandbox"), False, opt)
                    self.assertIn("--disable-setuid-sandbox", opt.get("args", []))
            else:
                for opt in opt_attempts:
                    self.assertIs(opt.get("chromiumSandbox"), True, opt)
                    self.assertNotIn("--no-sandbox", opt.get("args", []))
                    self.assertNotIn("--disable-setuid-sandbox", opt.get("args", []))


if __name__ == "__main__":
    unittest.main()
