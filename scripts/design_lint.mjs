#!/usr/bin/env node
/**
 * design_lint.mjs - Deterministic three-tier (floor / reflex / finish) HTML/CSS & rendered QA linter for DesignPro+.
 * Zero required npm dependencies for static and redesign snapshot checks; loads Playwright/axe dynamically for --render.
 */

import fs from "node:fs";
import http from "node:http";
import os from "node:os";
import path from "node:path";
import { createRequire } from "node:module";
import { fileURLToPath, pathToFileURL } from "node:url";

const SCRIPT_DIR = path.dirname(fileURLToPath(import.meta.url));
const IGNORE_DIRS = new Set(["node_modules", ".git", ".designpro", "dist", "build", "coverage"]);
const BLOCKED_MEDIA_HOST_RE = /\b(?:https?:)?\/\/(?:[a-z0-9-]+\.)?(?:pinterest\.com|pinimg\.com|instagram\.com|cdninstagram\.com|fbcdn\.net)\b/i;
const MIME_TYPES = {
  ".html": "text/html; charset=utf-8",
  ".css": "text/css; charset=utf-8",
  ".js": "application/javascript; charset=utf-8",
  ".mjs": "application/javascript; charset=utf-8",
  ".json": "application/json; charset=utf-8",
  ".svg": "image/svg+xml",
  ".png": "image/png",
  ".jpg": "image/jpeg",
  ".jpeg": "image/jpeg",
  ".webp": "image/webp",
  ".woff2": "font/woff2",
  ".woff": "font/woff",
};

function printHelp() {
  console.log(`Usage: node design_lint.mjs <target-file-or-dir> [options]

Options:
  --render               Run headless Chromium & accessibility checks (optional Playwright)
  --stage <hero|page>    Check scope: hero slice or full page (default: page)
  --screenshots <dir>    Save rendered PNG screenshots into <dir>
  --before <file.json>   Save baseline structure/content snapshot for redesigns
  --kept <file.json>     Verify redesigned target preserves baseline snapshot
  --json                 Print machine-readable JSON output
  --out <file.json>      Also write JSON report to <file.json>
  -h, --help             Show this help`);
}

function parseArgs(argv) {
  const opts = {
    target: null,
    render: false,
    stage: "page",
    screenshots: null,
    before: null,
    kept: null,
    json: false,
    out: null,
    help: false,
  };
  for (let i = 0; i < argv.length; i += 1) {
    const a = argv[i];
    if (a === "-h" || a === "--help") opts.help = true;
    else if (a === "--render") opts.render = true;
    else if (a === "--json") opts.json = true;
    else if (a === "--stage") opts.stage = argv[++i] || "page";
    else if (a === "--screenshots") opts.screenshots = argv[++i] || null;
    else if (a === "--before") opts.before = argv[++i] || null;
    else if (a === "--kept") opts.kept = argv[++i] || null;
    else if (a === "--out") opts.out = argv[++i] || null;
    else if (a.startsWith("-")) throw new Error(`Unknown option: ${a}`);
    else if (!opts.target) opts.target = a;
    else throw new Error(`Unexpected argument: ${a}`);
  }
  if (!["hero", "page"].includes(opts.stage)) {
    throw new Error(`Invalid --stage '${opts.stage}' (expected 'hero' or 'page')`);
  }
  if (opts.before && opts.kept) {
    throw new Error("Pass either --before or --kept, not both");
  }
  return opts;
}

function resolveTarget(rawTarget) {
  const abs = path.resolve(rawTarget);
  if (!fs.existsSync(abs)) throw new Error(`Target does not exist: ${rawTarget}`);
  const stat = fs.statSync(abs);
  const rootDir = stat.isDirectory() ? abs : path.dirname(abs);
  const entryHtml = stat.isDirectory() ? path.join(abs, "index.html") : abs;
  if (!fs.existsSync(entryHtml)) {
    throw new Error(`Entry HTML file not found: ${entryHtml}`);
  }
  const files = [];
  function walk(dir, depth) {
    if (depth > 3) return;
    for (const ent of fs.readdirSync(dir, { withFileTypes: true })) {
      if (ent.name.startsWith(".")) continue;
      const full = path.join(dir, ent.name);
      if (ent.isDirectory()) {
        if (!IGNORE_DIRS.has(ent.name)) walk(full, depth + 1);
      } else if (/\.(html?|css|js|mjs)$/i.test(ent.name)) {
        files.push(full);
      }
    }
  }
  walk(rootDir, 0);
  if (!files.includes(entryHtml)) files.unshift(entryHtml);
  return { rootDir, entryHtml, files };
}

function stripCssComments(css) {
  return css.replace(/\/\*[\s\S]*?\*\//g, (m) => m.replace(/[^\n]/g, " "));
}

function stripHtmlComments(html) {
  return html.replace(/<!--[\s\S]*?-->/g, (m) => m.replace(/[^\n]/g, " "));
}

function addFinding(findings, { tier, rule, file, line = 1, message, fix }) {
  findings.push({
    tier,
    severity: tier === "floor" ? "FAIL" : tier === "reflex" ? "WARN" : "NOTE",
    rule,
    file,
    line,
    message,
    fix,
  });
}

function lineAt(text, index) {
  return text.slice(0, Math.max(0, index)).split("\n").length;
}

function extractInlineStyles(html) {
  const styles = [];
  const re = /<style\b[^>]*>([\s\S]*?)<\/style>/gi;
  let m;
  while ((m = re.exec(html)) !== null) {
    styles.push({ css: m[1], baseLine: lineAt(html, m.index) - 1 });
  }
  return styles;
}

function runStaticCssChecks(cssRaw, relFile, baseLine, findings) {
  const css = stripCssComments(cssRaw);
  const ruleCount = (css.match(/\{/g) || []).length;

  for (const m of css.matchAll(/\btransition(?:-property)?\s*:\s*([^;}\n]+)/gi)) {
    const val = m[1];
    const line = baseLine + lineAt(css, m.index);
    if (/\ball\b/i.test(val)) {
      addFinding(findings, {
        tier: "floor",
        rule: "floor-transition-all",
        file: relFile,
        line,
        message: `Found 'transition: ${val.trim()}'; explicit GPU properties are required.`,
        fix: "Replace 'all' with explicit properties like 'transform, opacity, background-color, border-color'.",
      });
    }
    if (/\b(?:width|height|top|left)\b/i.test(val) && !/\bmin-(?:width|height)|max-(?:width|height)/i.test(val)) {
      addFinding(findings, {
        tier: "floor",
        rule: "floor-layout-animation",
        file: relFile,
        line,
        message: `Animating layout property in transition (${val.trim()}).`,
        fix: "Animate 'transform' or 'opacity' instead of width/height/top/left.",
      });
    }
  }

  for (const m of css.matchAll(/@keyframes\s+([^{\s]+)\s*\{([\s\S]*?\})\s*\}/gi)) {
    const body = m[2];
    if (/(?:^|[;{]\s*)(?:width|height|top|left)\s*:/im.test(body)) {
      addFinding(findings, {
        tier: "floor",
        rule: "floor-layout-animation",
        file: relFile,
        line: baseLine + lineAt(css, m.index),
        message: `@keyframes ${m[1]} animates layout properties (width/height/top/left).`,
        fix: "Use transform/opacity inside keyframes to prevent layout thrashing.",
      });
    }
  }

  const rootOverflowMatch = /(?:^|[\s,}])(?:html|body)(?:\s*,\s*(?:html|body))*\s*\{[^}]*overflow-x\s*:\s*hidden\b/i.exec(css);
  if (rootOverflowMatch) {
    addFinding(findings, {
      tier: "floor",
      rule: "floor-overflow-hidden-root",
      file: relFile,
      line: baseLine + lineAt(css, rootOverflowMatch.index),
      message: "Root html/body uses 'overflow-x: hidden', which breaks sticky positioning.",
      fix: "Use 'overflow-x: clip' on html/body instead of hidden.",
    });
  }

  for (const m of css.matchAll(/\b(?:min-)?width\s*:\s*100vw\b/gi)) {
    addFinding(findings, {
      tier: "floor",
      rule: "floor-100vw-risk",
      file: relFile,
      line: baseLine + lineAt(css, m.index),
      message: "Found 'width: 100vw', which overflows horizontally when scrollbars are visible.",
      fix: "Use '100%' instead of '100vw'.",
    });
  }

  const outlineNone = /\boutline\s*:\s*(?:none|0)\b/i.exec(css);
  if (outlineNone && !/:focus-visible\b/i.test(css)) {
    addFinding(findings, {
      tier: "floor",
      rule: "floor-focus-suppression",
      file: relFile,
      line: baseLine + lineAt(css, outlineNone.index),
      message: "Focus outline removed without a :focus-visible replacement rule.",
      fix: "Provide a high-contrast :focus-visible outline or ring.",
    });
  }

  for (const m of css.matchAll(/\burl\(\s*["']?([^"')]+)["']?\s*\)/gi)) {
    const rawUrl = m[1].trim();
    if (BLOCKED_MEDIA_HOST_RE.test(rawUrl)) {
      addFinding(findings, {
        tier: "floor",
        rule: "floor-blocked-media-origin",
        file: relFile,
        line: baseLine + lineAt(css, m.index),
        message: `Blocked unapproved media host in CSS url(): '${rawUrl.slice(0, 80)}'.`,
        fix: "Download licensed stock media locally via scripts/fetch_media.mjs or generate original local assets.",
      });
    }
  }

  const hasMotion = /@keyframes\b|\b(?:animation|transition)\s*:/i.test(css);
  const hasReducedMotion = /prefers-reduced-motion\s*:\s*reduce/i.test(css);
  return { ruleCount, hasMotion, hasReducedMotion };
}

function runAggregateCssChecks(combinedCss, relFilesLabel, findings) {
  const cleanCss = stripCssComments(combinedCss);
  const totalRules = (cleanCss.match(/\{/g) || []).length;
  const hasRootTokens = /:root\b[\s\S]*?--[a-z0-9-]+\s*:/i.test(cleanCss);
  if (totalRules >= 6 && !hasRootTokens) {
    addFinding(findings, {
      tier: "floor",
      rule: "floor-missing-tokens",
      file: relFilesLabel,
      line: 1,
      message: "No ':root' CSS custom properties found in page stylesheets.",
      fix: "Declare color, typography, spacing, and surface tokens in ':root'.",
    });
  }

  const hasMotion = /@keyframes\b|\b(?:animation|transition)\s*:/i.test(cleanCss);
  const hasReducedMotion = /prefers-reduced-motion\s*:\s*reduce/i.test(cleanCss);
  if (hasMotion && !hasReducedMotion) {
    addFinding(findings, {
      tier: "floor",
      rule: "floor-reduced-motion-missing",
      file: relFilesLabel,
      line: 1,
      message: "Animations or transitions exist without a '@media (prefers-reduced-motion: reduce)' fallback.",
      fix: "Add '@media (prefers-reduced-motion: reduce)' disabling non-essential transitions and keyframe loops.",
    });
  }

  for (const m of cleanCss.matchAll(/([^{}@]+)\{([^{}]+)\}/g)) {
    const selector = m[1].trim();
    const decl = m[2];
    if (/^\d+%$|^from$|^to$/i.test(selector)) continue;
    const isHiddenOpacity = /(?:^|;)\s*opacity\s*:\s*0(?:\.0+)?\s*(?:;|$)/i.test(decl);
    const isHiddenVis = /(?:^|;)\s*visibility\s*:\s*hidden\s*(?:;|$)/i.test(decl);
    if (!isHiddenOpacity && !isHiddenVis) continue;
    const looksScrollReveal = /(?:reveal|fade|appear|animate|stagger|slide|section|hero|card)/i.test(selector);
    const hasSafeScope = /(?:\.js\b|data-js|:hover|:focus|\[hidden\]|\[aria-hidden|sr-only|visually-hidden|is-hidden|@starting-style)/i.test(selector);
    const hasCssSelfReveal = /\banimation\s*:/i.test(decl);
    if (looksScrollReveal && !hasSafeScope && !hasCssSelfReveal) {
      addFinding(findings, {
        tier: "floor",
        rule: "floor-hidden-at-rest",
        file: relFilesLabel,
        line: lineAt(cleanCss, m.index),
        message: `Selector '${selector}' starts hidden without '.js' scoping or CSS fallback.`,
        fix: "Keep content visible by default and apply initial hidden reveal states only under '.js'.",
      });
    }
  }
}

function runStaticHtmlChecks(htmlRaw, relFile, opts, findings) {
  const html = stripHtmlComments(htmlRaw);
  const htmlTag = /<html\b([^>]*)>/i.exec(html);
  if (!htmlTag || !/\blang\s*=\s*["'][a-z]{2,}/i.test(htmlTag[1])) {
    addFinding(findings, {
      tier: "floor",
      rule: "floor-missing-lang",
      file: relFile,
      line: htmlTag ? lineAt(html, htmlTag.index) : 1,
      message: "Missing valid 'lang' attribute on <html>.",
      fix: "Add e.g. <html lang=\"ru\"> or <html lang=\"en\">.",
    });
  }

  if (opts.stage !== "hero" && !/<main\b|\brole\s*=\s*["']main["']/i.test(html)) {
    addFinding(findings, {
      tier: "floor",
      rule: "floor-missing-main",
      file: relFile,
      line: 1,
      message: "Page lacks a '<main>' landmark.",
      fix: "Wrap primary page content inside '<main>'.",
    });
  }

  for (const m of html.matchAll(/<img\b([^>]*)>/gi)) {
    const attrs = m[1];
    const line = lineAt(html, m.index);
    if (!/\balt\s*=/i.test(attrs)) {
      addFinding(findings, {
        tier: "floor",
        rule: "floor-img-missing-alt",
        file: relFile,
        line,
        message: "<img> is missing an 'alt' attribute.",
        fix: "Provide descriptive alt text or alt=\"\" for purely decorative images.",
      });
    }
    const srcMatch = /\b(?:src|srcset)\s*=\s*["']([^"']+)["']/i.exec(attrs);
    if (srcMatch) {
      const srcVal = srcMatch[1].trim();
      if (BLOCKED_MEDIA_HOST_RE.test(srcVal)) {
        addFinding(findings, {
          tier: "floor",
          rule: "floor-blocked-media-origin",
          file: relFile,
          line,
          message: `Blocked unapproved media origin on <img>: '${srcVal.slice(0, 80)}'.`,
          fix: "Fetch licensed photography locally via scripts/fetch_media.mjs (Wikimedia/Unsplash/Pexels) or generate local assets.",
        });
      } else if (/^(?:https?:)?\/\//i.test(srcVal)) {
        addFinding(findings, {
          tier: "reflex",
          rule: "reflex-external-hotlink-image",
          file: relFile,
          line,
          message: `External image URL hotlinked instead of locally stored: '${srcVal.slice(0, 80)}'.`,
          fix: "Download licensed assets locally into the project via scripts/fetch_media.mjs with media-manifest.json.",
        });
      }
    }
  }

  for (const m of html.matchAll(/<source\b([^>]*)>/gi)) {
    const attrs = m[1];
    if (BLOCKED_MEDIA_HOST_RE.test(attrs)) {
      addFinding(findings, {
        tier: "floor",
        rule: "floor-blocked-media-origin",
        file: relFile,
        line: lineAt(html, m.index),
        message: "Blocked unapproved media origin inside <source> srcset/src.",
        fix: "Replace external social/Pinterest sources with local licensed files via scripts/fetch_media.mjs.",
      });
    }
  }

  const htmlWithoutStyleBlocks = html.replace(/<style\b[\s\S]*?<\/style>/gi, (m) => m.replace(/[^\n]/g, " "));
  for (const m of htmlWithoutStyleBlocks.matchAll(/\burl\(\s*["']?([^"')]+)["']?\s*\)/gi)) {
    const rawUrl = m[1].trim();
    if (BLOCKED_MEDIA_HOST_RE.test(rawUrl)) {
      addFinding(findings, {
        tier: "floor",
        rule: "floor-blocked-media-origin",
        file: relFile,
        line: lineAt(html, m.index),
        message: `Blocked unapproved media host in inline HTML url(): '${rawUrl.slice(0, 80)}'.`,
        fix: "Download licensed media locally via scripts/fetch_media.mjs or generate original local assets.",
      });
    }
  }

  for (const m of html.matchAll(/<(button|a)\b[^>]*>([\s\S]*?)<\/\1>/gi)) {
    const inner = m[2].replace(/<[^>]+>/g, " ").trim();
    if (inner && /\p{Extended_Pictographic}/u.test(inner)) {
      addFinding(findings, {
        tier: "floor",
        rule: "floor-emoji-ui-icon",
        file: relFile,
        line: lineAt(html, m.index),
        message: `Emoji used inside interactive <${m[1]}> control.`,
        fix: "Replace UI emojis with crisp inline SVG icons or typography.",
      });
    }
  }

  const eyebrowHits = html.match(/class\s*=\s*["'][^"']*\b(?:eyebrow|kicker|section-badge|pill-badge)\b[^"']*["']/gi) || [];
  if (eyebrowHits.length >= 3) {
    addFinding(findings, {
      tier: "reflex",
      rule: "reflex-eyebrow-stack",
      file: relFile,
      line: 1,
      message: `Found ${eyebrowHits.length} repeated eyebrow/kicker badges.`,
      fix: "Remove repetitive eyebrow tags above headings so hierarchy carries sections directly.",
    });
  }

  if (/#ff5f56|#ffbd2e|#27c93f|window-dots|traffic-lights|mac-dots/i.test(html)) {
    addFinding(findings, {
      tier: "reflex",
      rule: "reflex-fake-window-dots",
      file: relFile,
      line: 1,
      message: "Detected decorative macOS/browser traffic-light window chrome.",
      fix: "Replace mock window chrome with the real interface or domain diagram frame.",
    });
  }

  if (/<[^>]*\bclass\s*=\s*["'][^"']*\b(?:status-dot|pulse-dot|live-dot)\b[^"']*["'][^>]*>\s*<\/[^>]+>/i.test(html)) {
    addFinding(findings, {
      tier: "reflex",
      rule: "reflex-pulsing-status-dot",
      file: relFile,
      line: 1,
      message: "Decorative empty status dot span detected.",
      fix: "Drop decorative pulsing dots unless connected to genuine live telemetry state.",
    });
  }

  const bodyOnly = html.replace(/<footer\b[\s\S]*?<\/footer>/gi, "").replace(/<script[\s\S]*?<\/script>/gi, "").replace(/<style[\s\S]*?<\/style>/gi, "");
  for (const m of bodyOnly.matchAll(/>([^<>{}\n]{6,140})</g)) {
    const text = m[1].trim();
    if (!/\d/.test(text) && (text.match(/\s·\s/g) || []).length >= 2 && text.split(/\s+/).length <= 16) {
      addFinding(findings, {
        tier: "reflex",
        rule: "reflex-middle-dot-chain",
        file: relFile,
        line: lineAt(html, m.index),
        message: `Middle-dot chained tagline '${text.slice(0, 60)}'.`,
        fix: "Write a clean sentence or distinct data points instead of '·' buzzword chains.",
      });
      break;
    }
  }

  const defensiveMatch = /(?:что\s+честно\s+отсутствует|мы\s+не\s+заявляем\s+наличие|honestly\s+absent|we\s+do\s+not\s+claim|placeholder\s+reviews?\s+omitted)/i.exec(bodyOnly);
  if (defensiveMatch) {
    addFinding(findings, {
      tier: "reflex",
      rule: "reflex-defensive-disclaimer",
      file: relFile,
      line: lineAt(html, defensiveMatch.index),
      message: `Defensive self-disclaimer in page copy ('${defensiveMatch[0]}').`,
      fix: "Omit absent proof silently from HTML and place needed requests in the chat Material Ask.",
    });
  }

  if (/<div[^>]*\bclass\s*=\s*["'][^"']*\bcard\b[^"']*["'][^>]*>(?:(?!(<\/div>))[\s\S]){0,1200}?<div[^>]*\bclass\s*=\s*["'][^"']*\bcard\b/i.test(bodyOnly)) {
    addFinding(findings, {
      tier: "reflex",
      rule: "reflex-nested-cards",
      file: relFile,
      line: 1,
      message: "Nested '.card' inside another '.card'.",
      fix: "Flatten nested borders/cards using typography, whitespace, or a single cohesive surface.",
    });
  }

  const levels = [...html.matchAll(/<h([1-6])\b/gi)].map((m) => Number(m[1]));
  for (let i = 1; i < levels.length; i += 1) {
    if (levels[i] - levels[i - 1] > 1) {
      addFinding(findings, {
        tier: "finish",
        rule: "finish-heading-hierarchy",
        file: relFile,
        line: 1,
        message: `Skipped heading level h${levels[i - 1]} -> h${levels[i]}.`,
        fix: "Keep heading levels sequential (h1 -> h2 -> h3) and size visually with CSS.",
      });
      break;
    }
  }

  const firstHeroImg = /<(?:section|header|main)[^>]*>[\s\S]{0,2000}?<img\b([^>]*)>/i.exec(bodyOnly);
  if (firstHeroImg) {
    const heroAttrs = firstHeroImg[1];
    const heroLine = lineAt(html, firstHeroImg.index);
    if (/\bloading\s*=\s*["']lazy["']/i.test(heroAttrs)) {
      addFinding(findings, {
        tier: "finish",
        rule: "finish-hero-lazy-img",
        file: relFile,
        line: heroLine,
        message: "First hero-area image uses loading=\"lazy\", delaying LCP.",
        fix: "Remove loading=\"lazy\" on above-the-fold hero media and optionally add fetchpriority=\"high\".",
      });
    }
    if (/\bdecoding\s*=\s*["']async["']/i.test(heroAttrs)) {
      addFinding(findings, {
        tier: "reflex",
        rule: "reflex-hero-async-decode",
        file: relFile,
        line: heroLine,
        message: "First hero-area image uses decoding=\"async\", risking an unpainted/blank first fold frame on screenshot capture.",
        fix: "Set decoding=\"sync\" and fetchpriority=\"high\" on above-the-fold hero LCP images.",
      });
    }
  }

  const hasRasterPhotos = /<img\b[^>]*\bsrc\s*=\s*["'][^"']+\.(?:jpe?g|png|webp)(?:\?[^"']*)?["']/i.test(html);
  if (hasRasterPhotos) {
    for (const m of bodyOnly.matchAll(/<svg\b([^>]*)>/gi)) {
      const attrs = m[1];
      if (/\bdata-chart\b/i.test(attrs) || /\brole\s*=\s*["']graphics-document["']/i.test(attrs)) continue;
      const wMatch = /(?:^|\s)width\s*=\s*["']?\s*(\d+(?:\.\d+)?)\s*(?:px)?["']?/i.exec(attrs);
      const hMatch = /(?:^|\s)height\s*=\s*["']?\s*(\d+(?:\.\d+)?)\s*(?:px)?["']?/i.exec(attrs);
      const vbMatch = /\bviewBox\s*=\s*["']\s*[-\d.]+\s+[-\d.]+\s+(\d+(?:\.\d+)?)\s+(\d+(?:\.\d+)?)\s*["']/i.exec(attrs);
      const attrW = wMatch ? Number(wMatch[1]) : 0;
      const attrH = hMatch ? Number(hMatch[1]) : 0;
      const vbW = vbMatch ? Number(vbMatch[1]) : 0;
      const vbH = vbMatch ? Number(vbMatch[2]) : 0;
      const explicitlySmall = attrW > 0 && attrH > 0 && attrW <= 64 && attrH <= 64;
      if (!explicitlySmall && Math.max(attrW, attrH, vbW, vbH) >= 140) {
        addFinding(findings, {
          tier: "reflex",
          rule: "reflex-large-inline-svg-with-photos",
          file: relFile,
          line: lineAt(html, m.index),
          message: `Large inline <svg> (${Math.round(Math.max(attrW, attrH, vbW, vbH))}px) mixed onto a photo-backed page without data-chart.`,
          fix: "On photo-backed pages, keep SVG strictly to crisp UI icons (<=28px), logo marks, or genuine data-chart visualizations rather than hand-drawn maps, gauges, or toy illustrations.",
        });
        break;
      }
    }
  }
}

function stripTags(html) {
  return html
    .replace(/<script[\s\S]*?<\/script>/gi, " ")
    .replace(/<style[\s\S]*?<\/style>/gi, " ")
    .replace(/<svg[\s\S]*?<\/svg>/gi, " ")
    .replace(/<[^>]+>/g, " ")
    .replace(/&nbsp;/gi, " ")
    .replace(/&amp;/gi, "&")
    .replace(/\s+/g, " ")
    .trim();
}

function extractSnapshot(entryHtmlPath) {
  const html = stripHtmlComments(fs.readFileSync(entryHtmlPath, "utf8"));
  const forms = [];
  for (const m of html.matchAll(/<form\b([^>]*)>/gi)) {
    const attrs = m[1];
    const id = (/id\s*=\s*["']([^"']+)["']/i.exec(attrs) || [])[1] || null;
    const action = (/action\s*=\s*["']([^"']+)["']/i.exec(attrs) || [])[1] || null;
    forms.push({ id, action });
  }
  const fields = [];
  for (const m of html.matchAll(/<(input|select|textarea)\b([^>]*)>/gi)) {
    const attrs = m[2];
    const name = (/name\s*=\s*["']([^"']+)["']/i.exec(attrs) || [])[1] || null;
    const id = (/id\s*=\s*["']([^"']+)["']/i.exec(attrs) || [])[1] || null;
    const type = (/type\s*=\s*["']([^"']+)["']/i.exec(attrs) || [])[1] || m[1].toLowerCase();
    if (name || id) fields.push({ tag: m[1].toLowerCase(), type, name, id });
  }
  const links = new Set();
  for (const m of html.matchAll(/<a\b[^>]*\bhref\s*=\s*["']([^"']+)["']/gi)) {
    const href = m[1].trim();
    if (href && href !== "#" && !href.startsWith("javascript:")) links.add(href);
  }
  const headings = [];
  for (const m of html.matchAll(/<h[1-3]\b[^>]*>([\s\S]*?)<\/h[1-3]>/gi)) {
    const t = stripTags(m[1]);
    if (t) headings.push(t);
  }
  const plainText = stripTags(html);
  const preservedTokens = new Set();
  const tokenPatterns = [
    /\b\d{1,2}:\d{2}\s*[–—-]\s*\d{1,2}:\d{2}\b/g,
    /\b\d{2,5}\s*(?:₽|руб\.?|\$|€|%|ч|мин|ms|мс)\b/gi,
    /(?:\+?\d[\d\s()-]{8,}\d)/g,
  ];
  for (const pat of tokenPatterns) {
    for (const m of plainText.matchAll(pat)) {
      const normalized = m[0].replace(/\s+/g, " ").trim();
      if (normalized.length >= 3) preservedTokens.add(normalized);
    }
  }
  return {
    schema_version: "1.0.0",
    captured_at: new Date().toISOString(),
    entry_html: entryHtmlPath,
    forms,
    fields,
    links: [...links].sort(),
    headings,
    preserved_tokens: [...preservedTokens].sort(),
  };
}

function normDash(text) {
  return text.replace(/[–—]/g, "-").replace(/\s+/g, " ").trim().toLowerCase();
}

function compareKeptSnapshot(beforePath, currentSnapshot, relFile, findings) {
  const baseline = JSON.parse(fs.readFileSync(path.resolve(beforePath), "utf8"));
  if ((baseline.forms || []).length > (currentSnapshot.forms || []).length) {
    addFinding(findings, {
      tier: "floor",
      rule: "floor-kept-regression",
      file: relFile,
      line: 1,
      message: `Form count dropped during redesign (${currentSnapshot.forms.length} < ${baseline.forms.length}).`,
      fix: "Preserve baseline forms and submission controls during redesign.",
    });
  }
  const currentFieldKeys = new Set(
    (currentSnapshot.fields || []).flatMap((f) => [f.name ? `name:${f.name}` : null, f.id ? `id:${f.id}` : null].filter(Boolean))
  );
  for (const f of baseline.fields || []) {
    const key = f.name ? `name:${f.name}` : f.id ? `id:${f.id}` : null;
    if (key && !currentFieldKeys.has(key)) {
      addFinding(findings, {
        tier: "floor",
        rule: "floor-kept-regression",
        file: relFile,
        line: 1,
        message: `Baseline form field '${key}' missing after redesign.`,
        fix: "Preserve all baseline form field names/IDs across the redesign.",
      });
    }
  }
  const currentLinks = new Set(currentSnapshot.links || []);
  const droppedLinks = (baseline.links || []).filter((href) => !href.startsWith("#") && !currentLinks.has(href));
  if (droppedLinks.length > 0) {
    addFinding(findings, {
      tier: "floor",
      rule: "floor-kept-regression",
      file: relFile,
      line: 1,
      message: `Dropped ${droppedLinks.length} baseline external/page link(s): ${droppedLinks.slice(0, 3).join(", ")}.`,
      fix: "Keep functional navigation, contact, or action links from the original page.",
    });
  }
  const normalizedBody = normDash(stripTags(stripHtmlComments(fs.readFileSync(currentSnapshot.entry_html, "utf8"))));
  for (const tok of baseline.preserved_tokens || []) {
    if (!normalizedBody.includes(normDash(tok))) {
      addFinding(findings, {
        tier: "floor",
        rule: "floor-kept-regression",
        file: relFile,
        line: 1,
        message: `Preserved baseline value/schedule token missing: '${tok}'.`,
        fix: "Preserve exact hours, prices, and factual metrics from the baseline site.",
      });
    }
  }
}

function findNodeModulesPackage(pkgName, rootDir) {
  const candidates = [];
  if (process.env.DESIGNPRO_PLAYWRIGHT_PATH && pkgName === "playwright") {
    candidates.push(process.env.DESIGNPRO_PLAYWRIGHT_PATH);
  }
  const scanRoots = [rootDir, process.cwd(), SCRIPT_DIR];
  for (const base of scanRoots) {
    let cur = path.resolve(base);
    for (let i = 0; i < 6; i += 1) {
      candidates.push(path.join(cur, "node_modules", pkgName, "package.json"));
      candidates.push(path.join(cur, "benchmark", "evaluator", "node_modules", pkgName, "package.json"));
      const parent = path.dirname(cur);
      if (parent === cur) break;
      cur = parent;
    }
  }
  if (process.env.NODE_PATH) {
    for (const dir of process.env.NODE_PATH.split(path.delimiter)) {
      if (dir) candidates.push(path.join(dir, pkgName, "package.json"));
    }
  }
  const req = createRequire(import.meta.url);
  for (const cand of candidates) {
    try {
      if (cand.endsWith("package.json") && fs.existsSync(cand)) {
        const pkgDir = path.dirname(cand);
        const resolved = req.resolve(pkgDir);
        return resolved;
      }
      if (!cand.endsWith("package.json") && fs.existsSync(cand)) return cand;
    } catch {}
  }
  try {
    return req.resolve(pkgName);
  } catch {
    return null;
  }
}

function findChromiumExecutable() {
  const explicit = process.env.DESIGNPRO_CHROMIUM_PATH || process.env.CHROME_PATH;
  if (explicit && fs.existsSync(explicit)) return explicit;
  const cacheRoots = [
    process.env.PLAYWRIGHT_BROWSERS_PATH || null,
    process.env.LOCALAPPDATA ? path.join(process.env.LOCALAPPDATA, "ms-playwright") : null,
    path.join(os.homedir(), ".cache", "ms-playwright"),
  ].filter(Boolean);
  for (const root of cacheRoots) {
    if (!fs.existsSync(root)) continue;
    const dirs = fs.readdirSync(root, { withFileTypes: true })
      .filter((d) => d.isDirectory() && (d.name.startsWith("chromium_headless_shell-") || d.name.startsWith("chromium-")))
      .map((d) => d.name)
      .sort()
      .reverse();
    for (const d of dirs) {
      const base = path.join(root, d);
      for (const rel of [
        path.join("chrome-headless-shell-win64", "chrome-headless-shell.exe"),
        path.join("chrome-win64", "chrome.exe"),
        path.join("chrome-win", "chrome.exe"),
        path.join("chrome-headless-shell-linux64", "chrome-headless-shell"),
        path.join("chrome-headless-shell-linux", "chrome-headless-shell"),
        path.join("chrome-linux64", "chrome"),
        path.join("chrome-linux", "chrome"),
      ]) {
        const full = path.join(base, rel);
        if (fs.existsSync(full)) return full;
      }
    }
  }
  for (const sysPath of [
    "C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe",
    "C:\\Program Files (x86)\\Google\\Chrome\\Application\\chrome.exe",
    "/usr/bin/google-chrome",
    "/usr/bin/chromium",
    "/usr/bin/chromium-browser",
    "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
  ]) {
    if (fs.existsSync(sysPath)) return sysPath;
  }
  return null;
}

async function launchChromiumBrowser(chromium, exe) {
  const explicitNoSandbox =
    process.platform === "linux" &&
    process.env.DESIGNPRO_CHROMIUM_NO_SANDBOX === "1";
  const baseOpts = explicitNoSandbox
    ? {
        headless: true,
        chromiumSandbox: false,
        args: ["--disable-setuid-sandbox"],
      }
    : { headless: true, chromiumSandbox: true };
  const attempts = exe ? [{ ...baseOpts, executablePath: exe }, baseOpts] : [baseOpts];
  let lastErr;
  for (const opts of attempts) {
    try {
      return await chromium.launch(opts);
    } catch (err) {
      lastErr = err;
    }
  }
  throw lastErr;
}

function startStaticServer(rootDir, entryHtml) {
  const entryName = path.basename(entryHtml);
  return new Promise((resolve) => {
    const server = http.createServer((req, res) => {
      const reqPath = decodeURIComponent((req.url || "/").split("?")[0]);
      const relPath = reqPath === "/" ? entryName : reqPath.replace(/^\/+/, "");
      const safePath = path.resolve(rootDir, relPath);
      if (!safePath.startsWith(path.resolve(rootDir)) || !fs.existsSync(safePath) || fs.statSync(safePath).isDirectory()) {
        res.writeHead(404);
        res.end("Not found");
        return;
      }
      const ext = path.extname(safePath).toLowerCase();
      res.writeHead(200, { "Content-Type": MIME_TYPES[ext] || "application/octet-stream" });
      fs.createReadStream(safePath).pipe(res);
    });
    server.listen(0, "127.0.0.1", () => {
      const addr = server.address();
      resolve({
        url: `http://127.0.0.1:${addr.port}/`,
        close: () => new Promise((r) => server.close(r)),
      });
    });
  });
}

async function runRenderChecks(entryHtml, rootDir, relEntry, opts, findings) {
  const pwPkg = findNodeModulesPackage("playwright", rootDir);
  if (!pwPkg) {
    return { status: "skipped", reason: "playwright package not found in workspace or environment" };
  }
  let chromium;
  try {
    const pw = await import(pathToFileURL(pwPkg).href);
    chromium = pw.chromium || pw.default?.chromium;
  } catch (err) {
    return { status: "skipped", reason: `failed to import playwright: ${String(err.message || err)}` };
  }
  if (!chromium) {
    return { status: "skipped", reason: "playwright.chromium unavailable" };
  }

  let AxeBuilder = null;
  const axePkg = findNodeModulesPackage("@axe-core/playwright", rootDir);
  if (axePkg) {
    try {
      const axeMod = await import(pathToFileURL(axePkg).href);
      AxeBuilder = axeMod.default || axeMod.AxeBuilder || null;
    } catch {}
  }

  const exe = findChromiumExecutable();
  const browser = await launchChromiumBrowser(chromium, exe);
  const server = await startStaticServer(rootDir, entryHtml);
  const baseOrigin = new URL(server.url).origin;
  const summary = { status: "ran", axe_available: Boolean(AxeBuilder), screenshots: [] };

  try {
    if (opts.screenshots) fs.mkdirSync(path.resolve(opts.screenshots), { recursive: true });
    const ctx1440 = await browser.newContext({ viewport: { width: 1440, height: 900 }, deviceScaleFactor: 1 });
    const page = await ctx1440.newPage();

    const consoleErrors = [];
    const pageErrors = [];
    const failedLocal = [];
    page.on("console", (msg) => { if (msg.type() === "error") consoleErrors.push(msg.text().slice(0, 240)); });
    page.on("pageerror", (err) => pageErrors.push(String(err).slice(0, 240)));
    page.on("response", (res) => {
      if (res.status() >= 400 && res.url().startsWith(baseOrigin)) {
        failedLocal.push(`${res.status()} ${res.url()}`);
      }
    });
    page.on("requestfailed", (req) => {
      if (req.url().startsWith(baseOrigin)) failedLocal.push(`${req.failure()?.errorText || "failed"} ${req.url()}`);
    });

    await page.goto(server.url, { waitUntil: "load", timeout: 20000 });
    await page.waitForLoadState("networkidle", { timeout: 4000 }).catch(() => {});
    await page.waitForTimeout(250);

    for (const msg of consoleErrors) {
      addFinding(findings, { tier: "floor", rule: "floor-console-error", file: relEntry, message: `Console error: ${msg}`, fix: "Resolve runtime console errors on page load." });
    }
    for (const msg of pageErrors) {
      addFinding(findings, { tier: "floor", rule: "floor-page-error", file: relEntry, message: `Uncaught page error: ${msg}`, fix: "Fix uncaught JavaScript exception." });
    }
    for (const reqInfo of failedLocal) {
      addFinding(findings, { tier: "floor", rule: "floor-failed-local-request", file: relEntry, message: `Failed local asset request: ${reqInfo}`, fix: "Fix relative paths or missing local assets." });
    }

    const d1440 = await page.evaluate(() => {
      const overflowPx = Math.max(0, Math.round(document.documentElement.scrollWidth - window.innerWidth));
      const brokenImgs = Array.from(document.images).filter((i) => !i.complete || i.naturalWidth === 0).map((i) => i.getAttribute("src") || "(no-src)");
      const isVisible = (el) => {
        const st = getComputedStyle(el);
        return st.display !== "none" && st.visibility !== "hidden" && el.getClientRects().length > 0;
      };
      const occluded = [];
      for (const el of Array.from(document.querySelectorAll("h1, h2, h3, button, a.btn")).slice(0, 30)) {
        if (!isVisible(el)) continue;
        const r = el.getBoundingClientRect();
        if (r.width < 4 || r.height < 4 || r.bottom < 0 || r.top > window.innerHeight) continue;
        const cx = Math.min(window.innerWidth - 2, Math.max(2, r.left + r.width / 2));
        const cy = Math.min(window.innerHeight - 2, Math.max(2, r.top + r.height / 2));
        const hit = document.elementFromPoint(cx, cy);
        if (hit && hit !== el && !el.contains(hit) && !hit.contains(el)) {
          const hitPos = getComputedStyle(hit).position;
          if (hitPos !== "fixed" && hitPos !== "sticky") occluded.push(el.tagName.toLowerCase());
        }
      }
      const rootMain = document.querySelector("main") || document.body;
      let totalChars = 0;
      let hiddenChars = 0;
      for (const el of rootMain.querySelectorAll("p, h1, h2, h3, li, span")) {
        const txt = (el.textContent || "").trim();
        if (!txt || el.children.length > 0) continue;
        const st = getComputedStyle(el);
        if (st.display === "none") continue;
        totalChars += txt.length;
        if (Number(st.opacity) === 0 || st.visibility === "hidden") hiddenChars += txt.length;
      }
      const wrapped = [];
      for (const el of document.querySelectorAll("header nav a, button, a.btn, [role='button']")) {
        if (!isVisible(el)) continue;
        const label = (el.innerText || "").trim();
        if (!label || label.split(/\s+/).length > 4) continue;
        const st = getComputedStyle(el);
        const lh = parseFloat(st.lineHeight) || parseFloat(st.fontSize) * 1.3;
        const padV = parseFloat(st.paddingTop) + parseFloat(st.paddingBottom);
        const textH = el.getBoundingClientRect().height - padV;
        if (lh > 0 && textH > lh * 1.95) wrapped.push(label.slice(0, 32));
      }
      const visibleWords = (rootMain.innerText || "").trim().split(/\s+/).filter(Boolean).length;
      return { overflowPx, brokenImgs, occluded, totalChars, hiddenChars, wrapped, visibleWords };
    });

    if (d1440.overflowPx > 1) {
      addFinding(findings, { tier: "floor", rule: "floor-render-overflow", file: relEntry, message: `Desktop 1440px horizontal overflow of ${d1440.overflowPx}px.`, fix: "Eliminate elements exceeding container width; enforce min-width: 0 and overflow-x: clip." });
    }
    for (const src of d1440.brokenImgs) {
      addFinding(findings, { tier: "floor", rule: "floor-broken-image", file: relEntry, message: `Broken image at render: ${src}`, fix: "Ensure asset file exists and resolves cleanly." });
    }
    if (d1440.occluded.length > 0) {
      addFinding(findings, { tier: "floor", rule: "floor-text-occlusion", file: relEntry, message: `Text/control occluded by overlapping layer (${d1440.occluded[0]}).`, fix: "Give covered text explicit z-index or unoccluded layout flow." });
    }
    if (d1440.totalChars > 200 && d1440.hiddenChars / d1440.totalChars > 0.25) {
      addFinding(findings, { tier: "floor", rule: "floor-stuck-hidden-text", file: relEntry, message: `${Math.round((100 * d1440.hiddenChars) / d1440.totalChars)}% of copy remained hidden at opacity:0 after load.`, fix: "Remove blocking reveal delays or scope hidden initial states safely." });
    }
    if (d1440.wrapped.length > 0) {
      addFinding(findings, { tier: "floor", rule: "floor-control-wrap", file: relEntry, message: `Nav/button label wrapped onto multiple lines: '${d1440.wrapped[0]}'.`, fix: "Shorten label or apply white-space: nowrap with adequate room." });
    }

    const focusStats = await page.evaluate(async () => {
      const candidates = Array.from(document.querySelectorAll("a[href], button:not([disabled]), input:not([disabled]), select:not([disabled]), textarea:not([disabled]), [tabindex]:not([tabindex='-1'])")).filter((el) => el.getClientRects().length > 0);
      return candidates.length;
    });
    if (focusStats >= 2) {
      const visited = new Set();
      let visibleFocusCount = 0;
      for (let t = 0; t < 4; t += 1) {
        await page.keyboard.press("Tab");
        const st = await page.evaluate(() => {
          const el = document.activeElement;
          if (!el || el === document.body) return null;
          const cs = getComputedStyle(el);
          const hasRing = (parseFloat(cs.outlineWidth) > 0 && cs.outlineStyle !== "none") || (cs.boxShadow && cs.boxShadow !== "none");
          return { key: `${el.tagName}#${el.id}.${el.className}:${(el.textContent || "").trim().slice(0, 20)}`, hasRing };
        });
        if (st) {
          visited.add(st.key);
          if (st.hasRing) visibleFocusCount += 1;
        }
      }
      if (visited.size < 2 || visibleFocusCount === 0) {
        addFinding(findings, { tier: "floor", rule: "floor-keyboard-focus", file: relEntry, message: `Keyboard Tab audit found ${visited.size} focus target(s) and ${visibleFocusCount} visible focus rings.`, fix: "Restore visible :focus-visible outline and reachable tab order on interactive elements." });
      }
    }

    if (AxeBuilder) {
      const axeRes = await new AxeBuilder({ page }).analyze();
      for (const v of axeRes.violations || []) {
        if (v.impact === "critical" || v.impact === "serious") {
          addFinding(findings, { tier: "floor", rule: `floor-axe-${v.id}`, file: relEntry, message: `Axe ${v.impact}: ${v.help} (${(v.nodes || []).length} node(s)).`, fix: `Fix WCAG ${v.id} violation (e.g., color contrast, accessible name, ARIA structure).` });
        }
      }
    }

    if (opts.screenshots) {
      const dir = path.resolve(opts.screenshots);
      const foldName = opts.stage === "hero" ? "hero-1440x900.png" : "desktop-fold.png";
      await page.screenshot({ path: path.join(dir, foldName), fullPage: false });
      summary.screenshots.push(foldName);
      if (opts.stage !== "hero") {
        await page.screenshot({ path: path.join(dir, "desktop-full.png"), fullPage: true });
        summary.screenshots.push("desktop-full.png");
      }
    }
    await ctx1440.close();

    const ctx1280 = await browser.newContext({ viewport: { width: 1280, height: 800 }, deviceScaleFactor: 1 });
    const p1280 = await ctx1280.newPage();
    await p1280.goto(server.url, { waitUntil: "load", timeout: 20000 });
    await p1280.waitForTimeout(200);
    const d1280 = await p1280.evaluate(() => {
      const overflowPx = Math.max(0, Math.round(document.documentElement.scrollWidth - window.innerWidth));
      const h1 = document.querySelector("h1");
      const h1Rect = h1 ? h1.getBoundingClientRect() : null;
      const cta = document.querySelector("main a, main button, section a.btn, section button");
      const ctaRect = cta ? cta.getBoundingClientRect() : null;
      const heroSec = h1 ? h1.closest("section, header, main") : document.querySelector("main");
      const preCtaBlocks = heroSec ? Array.from(heroSec.querySelectorAll("p, ul, ol")).filter((el) => {
        if (!ctaRect) return false;
        const r = el.getBoundingClientRect();
        return r.bottom <= ctaRect.top + 4 && r.height > 4;
      }).length : 0;
      return {
        overflowPx,
        h1Visible: Boolean(h1Rect && h1Rect.bottom <= 800 && h1Rect.top >= 0),
        ctaVisible: Boolean(ctaRect && ctaRect.bottom <= 800 && ctaRect.top >= 0),
        preCtaBlocks,
      };
    });
    if (d1280.overflowPx > 1) {
      addFinding(findings, { tier: "floor", rule: "floor-render-overflow", file: relEntry, message: `Laptop 1280px horizontal overflow of ${d1280.overflowPx}px.`, fix: "Fix container width and responsive breakpoints at 1280px." });
    }
    if (!d1280.h1Visible || !d1280.ctaVisible) {
      addFinding(findings, { tier: "reflex", rule: "reflex-hero-above-fold", file: relEntry, message: "Primary headline and CTA do not both fit inside the 1280x800 first fold.", fix: "Tighten hero spacing and copy length so headline, lead, and CTA sit cleanly above the fold." });
    }
    if (d1280.preCtaBlocks > 3) {
      addFinding(findings, { tier: "reflex", rule: "reflex-hero-copy-stack", file: relEntry, message: `Hero stacks ${d1280.preCtaBlocks} text blocks above the primary CTA.`, fix: "Keep hero copy concise (headline + 1 short lead + primary action)." });
    }
    if (opts.screenshots && opts.stage === "hero") {
      await p1280.screenshot({ path: path.join(path.resolve(opts.screenshots), "hero-1280x800.png"), fullPage: false });
      summary.screenshots.push("hero-1280x800.png");
    }
    await ctx1280.close();

    const ctx390 = await browser.newContext({ viewport: { width: 390, height: 844 }, isMobile: true, hasTouch: true, deviceScaleFactor: 1 });
    const p390 = await ctx390.newPage();
    await p390.goto(server.url, { waitUntil: "load", timeout: 20000 });
    await p390.waitForTimeout(200);
    const d390 = await p390.evaluate(() => {
      const overflowPx = Math.max(0, Math.round(document.documentElement.scrollWidth - window.innerWidth));
      const rootMain = document.querySelector("main") || document.body;
      const visibleWords = (rootMain.innerText || "").trim().split(/\s+/).filter(Boolean).length;
      const smallTargets = [];
      for (const el of document.querySelectorAll("header a, main button, main a.btn, main input, main select")) {
        const r = el.getBoundingClientRect();
        if (r.width > 0 && r.height > 0 && r.height < 36) {
          smallTargets.push(`${el.tagName.toLowerCase()}(${Math.round(r.height)}px)`);
        }
      }
      return { overflowPx, visibleWords, smallTargets };
    });
    if (d390.overflowPx > 1) {
      addFinding(findings, { tier: "floor", rule: "floor-render-overflow", file: relEntry, message: `Mobile 390px horizontal overflow of ${d390.overflowPx}px.`, fix: "Use minmax(0, 1fr), wrap flex items cleanly, and clamp wide blocks at 390px." });
    }
    if (opts.stage !== "hero" && d1440.visibleWords - d390.visibleWords >= 40) {
      addFinding(findings, { tier: "floor", rule: "floor-mobile-hidden-copy", file: relEntry, message: `${d1440.visibleWords - d390.visibleWords} visible desktop words are hidden on mobile 390px.`, fix: "Preserve substantive content on mobile instead of hiding desktop blocks." });
    }
    if (d390.smallTargets.length > 0) {
      addFinding(findings, { tier: "finish", rule: "finish-small-tap-targets", file: relEntry, message: `Found ${d390.smallTargets.length} mobile interactive target(s) below 36px height (${d390.smallTargets[0]}).`, fix: "Target 40-48px tap height on primary mobile buttons and fields." });
    }
    if (opts.screenshots) {
      const mobileName = opts.stage === "hero" ? "hero-390x844.png" : "mobile-fold.png";
      await p390.screenshot({ path: path.join(path.resolve(opts.screenshots), mobileName), fullPage: false });
      summary.screenshots.push(mobileName);
    }
    await ctx390.close();

    const ctxRm = await browser.newContext({ viewport: { width: 1280, height: 800 }, reducedMotion: "reduce" });
    const pRm = await ctxRm.newPage();
    await pRm.goto(server.url, { waitUntil: "load", timeout: 20000 });
    const infiniteCount = await pRm.evaluate(() => {
      return document.getAnimations().filter((a) => a.playState === "running" && a.effect?.getComputedTiming?.().iterations === Infinity).length;
    });
    if (infiniteCount > 0) {
      addFinding(findings, { tier: "floor", rule: "floor-reduced-motion-active", file: relEntry, message: `${infiniteCount} infinite animation(s) kept running under prefers-reduced-motion: reduce.`, fix: "Pause or disable infinite animations inside '@media (prefers-reduced-motion: reduce)'." });
    }
    await ctxRm.close();
    return summary;
  } finally {
    await server.close();
    await browser.close();
  }
}

async function main() {
  let opts;
  try {
    opts = parseArgs(process.argv.slice(2));
  } catch (err) {
    console.error(`Error: ${err.message}`);
    process.exit(2);
  }
  if (opts.help || !opts.target) {
    printHelp();
    process.exit(opts.help ? 0 : 2);
  }

  const { rootDir, entryHtml, files } = resolveTarget(opts.target);
  const relEntry = path.relative(rootDir, entryHtml) || path.basename(entryHtml);
  const findings = [];

  if (opts.before) {
    const snap = extractSnapshot(entryHtml);
    fs.mkdirSync(path.dirname(path.resolve(opts.before)), { recursive: true });
    fs.writeFileSync(path.resolve(opts.before), JSON.stringify(snap, null, 2) + "\n", "utf8");
    const msg = { status: "snapshot-saved", path: path.resolve(opts.before), forms: snap.forms.length, fields: snap.fields.length, links: snap.links.length, tokens: snap.preserved_tokens.length };
    if (opts.json) console.log(JSON.stringify(msg, null, 2));
    else console.log(`Saved baseline snapshot to ${msg.path} (forms=${msg.forms}, fields=${msg.fields}, links=${msg.links}, tokens=${msg.tokens})`);
    return;
  }

  let combinedCss = "";
  for (const f of files) {
    const rel = path.relative(rootDir, f) || path.basename(f);
    const content = fs.readFileSync(f, "utf8");
    if (/\.css$/i.test(f)) {
      combinedCss += "\n" + content;
      runStaticCssChecks(content, rel, 0, findings);
    } else if (/\.html?$/i.test(f)) {
      runStaticHtmlChecks(content, rel, opts, findings);
      for (const blk of extractInlineStyles(content)) {
        combinedCss += "\n" + blk.css;
        runStaticCssChecks(blk.css, rel, blk.baseLine, findings);
      }
    }
  }
  if (combinedCss.trim()) {
    runAggregateCssChecks(combinedCss, relEntry, findings);
  }

  if (opts.kept) {
    const currentSnap = extractSnapshot(entryHtml);
    compareKeptSnapshot(opts.kept, currentSnap, relEntry, findings);
  }

  let renderResult = { status: "not-requested" };
  if (opts.render) {
    renderResult = await runRenderChecks(entryHtml, rootDir, relEntry, opts, findings);
  }

  const summary = {
    floor_fails: findings.filter((f) => f.tier === "floor").length,
    reflex_warns: findings.filter((f) => f.tier === "reflex").length,
    finish_notes: findings.filter((f) => f.tier === "finish").length,
    total_findings: findings.length,
    stage: opts.stage,
    render: renderResult,
  };
  const report = { schema_version: "1.0.0", target: entryHtml, summary, findings };

  if (opts.out) {
    fs.mkdirSync(path.dirname(path.resolve(opts.out)), { recursive: true });
    fs.writeFileSync(path.resolve(opts.out), JSON.stringify(report, null, 2) + "\n", "utf8");
  }

  if (opts.json) {
    console.log(JSON.stringify(report, null, 2));
  } else {
    console.log(`design_lint [${opts.stage}] ${entryHtml}: floor=${summary.floor_fails} FAIL, reflex=${summary.reflex_warns} WARN, finish=${summary.finish_notes} NOTE (render=${renderResult.status})`);
    for (const f of findings) {
      console.log(`  [${f.severity}] ${f.rule} (${f.file}:${f.line}) ${f.message} -> ${f.fix}`);
    }
  }

  process.exit(summary.floor_fails > 0 ? 1 : 0);
}

main().catch((err) => {
  console.error(err);
  process.exit(2);
});
