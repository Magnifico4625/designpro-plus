#!/usr/bin/env node
/**
 * fetch_media.mjs - Legal, attribution-tracked stock media search & local downloader for DesignPro+.
 * Zero external npm dependencies (Node 18+ built-ins). Supports Wikimedia Commons (keyless),
 * Pexels (PEXELS_API_KEY), and Unsplash (UNSPLASH_ACCESS_KEY). Explicitly blocks Pinterest & social CDNs.
 */

import crypto from "node:crypto";
import fs from "node:fs";
import path from "node:path";

const USER_AGENT = "DesignProPlusMediaFetcher/1.3 (+https://designpro-plus.local)";
const MAX_DOWNLOAD_BYTES = 15 * 1024 * 1024;
const ALLOWED_MIMES = new Set(["image/jpeg", "image/png", "image/webp"]);
const ALLOWED_HOSTS = new Set([
  "upload.wikimedia.org",
  "thumb.wikimedia.org",
  "commons.wikimedia.org",
  "images.pexels.com",
  "images.unsplash.com",
]);
const BLOCKED_HOST_SUFFIXES = [
  "pinterest.com",
  "pinimg.com",
  "instagram.com",
  "cdninstagram.com",
  "fbcdn.net",
  "facebook.com",
  "shutterstock.com",
  "gettyimages.com",
  "istockphoto.com",
  "alamy.com",
  "depositphotos.com",
  "123rf.com",
];

function printHelp() {
  console.log(`Usage:
  node fetch_media.mjs search <query> [options]
  node fetch_media.mjs download <url> --out <file> [options]
  node fetch_media.mjs fetch <query> --out <file> [options]

Options:
  --source <auto|wikimedia|pexels|unsplash>   Media source (default: auto)
  --orientation <landscape|portrait|square|any> Target orientation (default: landscape)
  --min-width <px>                            Minimum width in pixels (default: 900)
  --limit <n>                                 Max search results (default: 5)
  --index <n>                                 Candidate index for fetch (default: 0)
  --out <file>                                Local destination path for downloaded image
  --manifest <file.json>                      Upsert license/hash record into JSON manifest
  --attribution <file.md>                     Write/update Markdown attribution table
  --author <text>                             Author metadata (download override)
  --license <text>                            License metadata (download override)
  --license-url <url>                         License URL metadata (download override)
  --source-page <url>                         Source page URL metadata (download override)
  --title <text>                              Title metadata (download override)
  --query <text>                              Search query tag for manifest
  --json                                      Machine-readable JSON stdout
  -h, --help                                  Show this help`);
}

function parseArgs(argv) {
  const opts = {
    command: null,
    positional: null,
    source: "auto",
    orientation: "landscape",
    minWidth: 900,
    limit: 5,
    index: 0,
    out: null,
    manifest: null,
    attribution: null,
    author: null,
    license: null,
    licenseUrl: null,
    sourcePage: null,
    title: null,
    query: null,
    json: false,
    help: false,
  };
  for (let i = 0; i < argv.length; i += 1) {
    const a = argv[i];
    if (a === "-h" || a === "--help") opts.help = true;
    else if (a === "--json") opts.json = true;
    else if (a === "--source") opts.source = String(argv[++i] || "auto").toLowerCase();
    else if (a === "--orientation") opts.orientation = String(argv[++i] || "landscape").toLowerCase();
    else if (a === "--min-width") opts.minWidth = Number(argv[++i]);
    else if (a === "--limit") opts.limit = Number(argv[++i]);
    else if (a === "--index") opts.index = Number(argv[++i]);
    else if (a === "--out") opts.out = argv[++i] || null;
    else if (a === "--manifest") opts.manifest = argv[++i] || null;
    else if (a === "--attribution") opts.attribution = argv[++i] || null;
    else if (a === "--author") opts.author = argv[++i] || null;
    else if (a === "--license") opts.license = argv[++i] || null;
    else if (a === "--license-url") opts.licenseUrl = argv[++i] || null;
    else if (a === "--source-page") opts.sourcePage = argv[++i] || null;
    else if (a === "--title") opts.title = argv[++i] || null;
    else if (a === "--query") opts.query = argv[++i] || null;
    else if (a.startsWith("-")) throw new Error(`Unknown option: ${a}`);
    else if (!opts.command) opts.command = a.toLowerCase();
    else if (!opts.positional) opts.positional = a;
    else throw new Error(`Unexpected argument: ${a}`);
  }
  if (!["auto", "wikimedia", "pexels", "unsplash"].includes(opts.source)) {
    throw new Error(`Invalid --source '${opts.source}'`);
  }
  if (!["landscape", "portrait", "square", "any"].includes(opts.orientation)) {
    throw new Error(`Invalid --orientation '${opts.orientation}'`);
  }
  if (!Number.isFinite(opts.minWidth) || opts.minWidth < 1) {
    throw new Error("Invalid --min-width");
  }
  if (!Number.isFinite(opts.limit) || opts.limit < 1) {
    throw new Error("Invalid --limit");
  }
  if (!Number.isInteger(opts.index) || opts.index < 0) {
    throw new Error("Invalid --index");
  }
  return opts;
}

function getTestBaseUrl() {
  const raw = process.env.DESIGNPRO_MEDIA_TEST_BASE_URL;
  if (!raw) return null;
  let parsed;
  try {
    parsed = new URL(raw);
  } catch {
    throw new Error("Invalid DESIGNPRO_MEDIA_TEST_BASE_URL");
  }
  if (!["http:", "https:"].includes(parsed.protocol) || !["127.0.0.1", "localhost"].includes(parsed.hostname)) {
    throw new Error("DESIGNPRO_MEDIA_TEST_BASE_URL must target http(s)://127.0.0.1 or localhost");
  }
  return parsed.toString().replace(/\/+$/, "");
}

function assertAllowedMediaUrl(rawUrl, testBaseUrl) {
  let parsed;
  try {
    parsed = new URL(rawUrl);
  } catch {
    throw new Error(`Invalid URL: ${rawUrl}`);
  }
  if (!["http:", "https:"].includes(parsed.protocol)) {
    throw new Error(`Blocked non-HTTP(S) media URL: ${rawUrl}`);
  }
  const host = parsed.hostname.toLowerCase();
  for (const blocked of BLOCKED_HOST_SUFFIXES) {
    if (host === blocked || host.endsWith(`.${blocked}`)) {
      throw new Error(`Blocked unapproved media host '${host}' (Pinterest/social/watermarked CDNs are forbidden).`);
    }
  }
  if (ALLOWED_HOSTS.has(host)) return parsed;
  if (testBaseUrl) {
    const testParsed = new URL(testBaseUrl);
    if (parsed.origin === testParsed.origin) return parsed;
  }
  throw new Error(`Host '${host}' is not in the licensed media allowlist.`);
}

function stripHtml(raw) {
  return String(raw || "")
    .replace(/<[^>]+>/g, " ")
    .replace(/&nbsp;/gi, " ")
    .replace(/&amp;/gi, "&")
    .replace(/&quot;/gi, "\"")
    .replace(/&#039;|&apos;/gi, "'")
    .replace(/\s+/g, " ")
    .trim();
}

function isApprovedWikimediaLicense(shortName, usageTerms) {
  const text = stripHtml(`${shortName || ""} ${usageTerms || ""}`);
  if (!text) return false;
  if (/(non-?free|fair\s*use|copyrighted|all\s*rights\s*reserved|\bnc\b|\bnd\b|by-nc|by-nd)/i.test(text)) {
    return false;
  }
  return /(cc0|cc-zero|public\s*domain|^pd(?:$|[-\s])|\bcc[\s-]*by(?:[\s-]*sa)?(?:\s*\d+\.\d+)?\b)/i.test(stripHtml(shortName || text));
}

function matchesOrientation(width, height, orientation) {
  if (!width || !height) return false;
  if (orientation === "any") return true;
  if (orientation === "landscape") return width > height;
  if (orientation === "portrait") return height > width;
  if (orientation === "square") return Math.abs(width - height) / Math.max(width, height) <= 0.15;
  return true;
}

function detectImageFormat(buf) {
  if (buf.length >= 3 && buf[0] === 0xff && buf[1] === 0xd8 && buf[2] === 0xff) {
    return { mime: "image/jpeg", ext: ".jpg" };
  }
  if (
    buf.length >= 8 &&
    buf[0] === 0x89 && buf[1] === 0x50 && buf[2] === 0x4e && buf[3] === 0x47 &&
    buf[4] === 0x0d && buf[5] === 0x0a && buf[6] === 0x1a && buf[7] === 0x0a
  ) {
    return { mime: "image/png", ext: ".png" };
  }
  if (
    buf.length >= 12 &&
    buf.subarray(0, 4).toString("ascii") === "RIFF" &&
    buf.subarray(8, 12).toString("ascii") === "WEBP"
  ) {
    return { mime: "image/webp", ext: ".webp" };
  }
  return null;
}

async function fetchJson(url, headers = {}) {
  const res = await fetch(url, {
    headers: { "User-Agent": USER_AGENT, Accept: "application/json", ...headers },
    signal: AbortSignal.timeout(15000),
  });
  if (!res.ok) {
    throw new Error(`HTTP ${res.status} from ${new URL(url).hostname}`);
  }
  return res.json();
}

async function searchWikimedia(query, opts, testBaseUrl) {
  const endpoint = testBaseUrl ? `${testBaseUrl}/wikimedia/w/api.php` : "https://commons.wikimedia.org/w/api.php";
  const thumbTarget = Math.max(1600, opts.minWidth);
  const params = new URLSearchParams({
    action: "query",
    generator: "search",
    gsrsearch: query,
    gsrnamespace: "6",
    gsrlimit: String(Math.min(Math.max(opts.limit * 4, 15), 50)),
    prop: "imageinfo",
    iiprop: "url|size|mime|extmetadata",
    iiurlwidth: String(thumbTarget),
    format: "json",
    origin: "*",
  });
  const data = await fetchJson(`${endpoint}?${params.toString()}`);
  const pages = Object.values(data?.query?.pages || {}).sort((a, b) => (a.index ?? 9999) - (b.index ?? 9999));
  const results = [];
  for (const page of pages) {
    const info = page?.imageinfo?.[0];
    if (!info || !ALLOWED_MIMES.has(String(info.mime || "").toLowerCase())) continue;
    const meta = info.extmetadata || {};
    const licenseShort = stripHtml(meta.LicenseShortName?.value || meta.License?.value || "");
    const usageTerms = stripHtml(meta.UsageTerms?.value || "");
    if (!isApprovedWikimediaLicense(licenseShort, usageTerms)) continue;

    const origW = Number(info.width || 0);
    const origH = Number(info.height || 0);
    const chosenUrl = (opts.minWidth > 1600 || !info.thumburl) ? info.url : info.thumburl;
    const width = chosenUrl === info.thumburl ? Number(info.thumbwidth || origW) : origW;
    const height = chosenUrl === info.thumburl ? Number(info.thumbheight || origH) : origH;
    if (!chosenUrl || width < opts.minWidth || !matchesOrientation(width, height, opts.orientation)) continue;

    const title = stripHtml(meta.ObjectName?.value || String(page.title || "").replace(/^File:/i, ""));
    const author = stripHtml(meta.Artist?.value || meta.Credit?.value || "Wikimedia Commons contributor");
    results.push({
      source: "wikimedia",
      title: title || query,
      author,
      license_short: licenseShort || "Wikimedia Commons Open License",
      license_url: stripHtml(meta.LicenseUrl?.value || "") || null,
      source_page_url: info.descriptionurl || null,
      url: chosenUrl,
      width,
      height,
      mime: String(info.mime).toLowerCase(),
    });
    if (results.length >= opts.limit) break;
  }
  return results;
}

async function searchPexels(query, opts, testBaseUrl) {
  const apiKey = process.env.PEXELS_API_KEY;
  if (!apiKey) {
    throw new Error("PEXELS_API_KEY is not set. Set it or use --source wikimedia / --source auto.");
  }
  const endpoint = testBaseUrl ? `${testBaseUrl}/pexels/v1/search` : "https://api.pexels.com/v1/search";
  const params = new URLSearchParams({
    query,
    per_page: String(Math.min(Math.max(opts.limit * 2, 10), 40)),
  });
  if (opts.orientation !== "any") params.set("orientation", opts.orientation);
  const data = await fetchJson(`${endpoint}?${params.toString()}`, { Authorization: apiKey });
  const results = [];
  for (const photo of data?.photos || []) {
    const width = Number(photo.width || 0);
    const height = Number(photo.height || 0);
    const url = photo.src?.large2x || photo.src?.large || photo.src?.original;
    if (!url || width < opts.minWidth || !matchesOrientation(width, height, opts.orientation)) continue;
    results.push({
      source: "pexels",
      title: stripHtml(photo.alt || query),
      author: stripHtml(photo.photographer || "Pexels contributor"),
      license_short: "Pexels License",
      license_url: "https://www.pexels.com/license/",
      source_page_url: photo.url || null,
      url,
      width,
      height,
      mime: "image/jpeg",
    });
    if (results.length >= opts.limit) break;
  }
  return results;
}

async function searchUnsplash(query, opts, testBaseUrl) {
  const accessKey = process.env.UNSPLASH_ACCESS_KEY;
  if (!accessKey) {
    throw new Error("UNSPLASH_ACCESS_KEY is not set. Set it or use --source wikimedia / --source auto.");
  }
  const endpoint = testBaseUrl ? `${testBaseUrl}/unsplash/search/photos` : "https://api.unsplash.com/search/photos";
  const params = new URLSearchParams({
    query,
    per_page: String(Math.min(Math.max(opts.limit * 2, 10), 30)),
  });
  if (opts.orientation !== "any") {
    params.set("orientation", opts.orientation === "square" ? "squarish" : opts.orientation);
  }
  const data = await fetchJson(`${endpoint}?${params.toString()}`, { Authorization: `Client-ID ${accessKey}` });
  const results = [];
  for (const photo of data?.results || []) {
    const width = Number(photo.width || 0);
    const height = Number(photo.height || 0);
    const url = photo.urls?.regular || photo.urls?.full;
    if (!url || width < opts.minWidth || !matchesOrientation(width, height, opts.orientation)) continue;
    results.push({
      source: "unsplash",
      title: stripHtml(photo.alt_description || photo.description || query),
      author: stripHtml(photo.user?.name || photo.user?.username || "Unsplash contributor"),
      license_short: "Unsplash License",
      license_url: "https://unsplash.com/license",
      source_page_url: photo.links?.html || null,
      url,
      width,
      height,
      mime: "image/jpeg",
    });
    if (results.length >= opts.limit) break;
  }
  return results;
}

async function runSearch(query, opts, testBaseUrl) {
  if (!query) throw new Error("Missing search <query>.");
  if (opts.source === "wikimedia") return searchWikimedia(query, opts, testBaseUrl);
  if (opts.source === "pexels") return searchPexels(query, opts, testBaseUrl);
  if (opts.source === "unsplash") return searchUnsplash(query, opts, testBaseUrl);

  const providers = [];
  if (process.env.UNSPLASH_ACCESS_KEY) providers.push(() => searchUnsplash(query, opts, testBaseUrl));
  if (process.env.PEXELS_API_KEY) providers.push(() => searchPexels(query, opts, testBaseUrl));
  providers.push(() => searchWikimedia(query, opts, testBaseUrl));

  let lastErr = null;
  for (const provider of providers) {
    try {
      const items = await provider();
      if (items.length > 0) return items;
    } catch (err) {
      lastErr = err;
    }
  }
  if (lastErr) throw lastErr;
  return [];
}

async function downloadAndVerify(rawUrl, testBaseUrl) {
  let currentUrl = assertAllowedMediaUrl(rawUrl, testBaseUrl).toString();
  let res = null;
  for (let hop = 0; hop <= 3; hop += 1) {
    res = await fetch(currentUrl, {
      headers: { "User-Agent": USER_AGENT },
      redirect: "manual",
      signal: AbortSignal.timeout(20000),
    });
    if (res.status >= 300 && res.status < 400 && res.headers.get("location")) {
      const nextUrl = new URL(res.headers.get("location"), currentUrl).toString();
      currentUrl = assertAllowedMediaUrl(nextUrl, testBaseUrl).toString();
      continue;
    }
    break;
  }
  if (!res || !res.ok) {
    throw new Error(`Download failed with HTTP ${res ? res.status : "unknown"} from ${currentUrl}`);
  }
  const lenHeader = Number(res.headers.get("content-length") || 0);
  if (lenHeader > MAX_DOWNLOAD_BYTES) {
    throw new Error(`Remote asset exceeds ${MAX_DOWNLOAD_BYTES} bytes limit.`);
  }
  const buf = Buffer.from(await res.arrayBuffer());
  if (buf.length > MAX_DOWNLOAD_BYTES) {
    throw new Error(`Downloaded asset exceeds ${MAX_DOWNLOAD_BYTES} bytes limit.`);
  }
  const detected = detectImageFormat(buf);
  if (!detected) {
    throw new Error("Rejected downloaded payload: invalid or unsupported image magic bytes (expected JPEG, PNG, or WebP).");
  }
  return { buf, detected, resolvedUrl: currentUrl };
}

function escapeCell(val) {
  return String(val || "").replace(/\|/g, "\\|").replace(/\r?\n/g, " ").trim();
}

function writeManifestAndAttribution(record, opts) {
  if (!opts.manifest && !opts.attribution) return;
  const manifestAbs = opts.manifest ? path.resolve(opts.manifest) : null;
  const attrAbs = opts.attribution
    ? path.resolve(opts.attribution)
    : path.join(path.dirname(manifestAbs), "ATTRIBUTION.md");

  let items = [];
  if (manifestAbs) {
    if (fs.existsSync(manifestAbs)) {
      try {
        const existing = JSON.parse(fs.readFileSync(manifestAbs, "utf8"));
        if (Array.isArray(existing?.items)) items = existing.items;
      } catch {}
    }
    items = items.filter((item) => item.local_path !== record.local_path);
    items.push(record);
    fs.mkdirSync(path.dirname(manifestAbs), { recursive: true });
    fs.writeFileSync(
      manifestAbs,
      `${JSON.stringify({ schema_version: "1.0.0", updated_at: new Date().toISOString(), items }, null, 2)}\n`,
      "utf8"
    );
  } else {
    items = [record];
  }

  const lines = [
    "# Media Attribution",
    "",
    "| Local File | Source | Author | License | Source Page |",
    "|---|---|---|---|---|",
  ];
  for (const item of items) {
    const lic = item.license_url ? `[${escapeCell(item.license_short)}](${item.license_url})` : escapeCell(item.license_short);
    const srcPage = item.source_page_url ? `[Link](${item.source_page_url})` : "—";
    lines.push(
      `| \`${escapeCell(item.local_path)}\` | ${escapeCell(item.source)} | ${escapeCell(item.author)} | ${lic} | ${srcPage} |`
    );
  }
  fs.mkdirSync(path.dirname(attrAbs), { recursive: true });
  fs.writeFileSync(attrAbs, `${lines.join("\n")}\n`, "utf8");
}

function inferSourceFromUrl(urlStr, explicitSource) {
  if (explicitSource && explicitSource !== "auto") return explicitSource;
  const host = new URL(urlStr).hostname.toLowerCase();
  if (host.includes("wikimedia")) return "wikimedia";
  if (host.includes("pexels")) return "pexels";
  if (host.includes("unsplash")) return "unsplash";
  return "licensed-stock";
}

async function performSave(candidate, opts, testBaseUrl) {
  if (!opts.out) throw new Error("--out <file> is required.");
  const outAbs = path.resolve(opts.out);
  const { buf, detected, resolvedUrl } = await downloadAndVerify(candidate.url, testBaseUrl);
  fs.mkdirSync(path.dirname(outAbs), { recursive: true });
  fs.writeFileSync(outAbs, buf);

  const sha256 = crypto.createHash("sha256").update(buf).digest("hex");
  const baseForRel = opts.manifest ? path.dirname(path.resolve(opts.manifest)) : process.cwd();
  let relPath = path.relative(baseForRel, outAbs).replace(/\\/g, "/");
  if (!relPath || relPath.startsWith("..")) relPath = path.relative(process.cwd(), outAbs).replace(/\\/g, "/");

  const author = candidate.author || opts.author || "Unknown contributor";
  const licenseShort = candidate.license_short || opts.license || "Licensed Stock";
  const source = candidate.source || inferSourceFromUrl(resolvedUrl, opts.source);
  const record = {
    local_path: relPath,
    file_name: path.basename(outAbs),
    source,
    query: opts.query || candidate.query || null,
    title: candidate.title || opts.title || path.basename(outAbs),
    author,
    license_short: licenseShort,
    license_url: candidate.license_url || opts.licenseUrl || null,
    source_page_url: candidate.source_page_url || opts.sourcePage || null,
    remote_url: resolvedUrl,
    mime: detected.mime,
    width: candidate.width || null,
    height: candidate.height || null,
    bytes: buf.length,
    sha256,
    attribution_text: `${candidate.title || path.basename(outAbs)} by ${author} (${licenseShort}, ${source})`,
  };
  writeManifestAndAttribution(record, opts);
  return record;
}

async function main() {
  const opts = parseArgs(process.argv.slice(2));
  if (opts.help || !opts.command) {
    printHelp();
    process.exit(opts.help ? 0 : 1);
  }
  const testBaseUrl = getTestBaseUrl();

  if (opts.command === "search") {
    const items = await runSearch(opts.positional, opts, testBaseUrl);
    if (opts.json) {
      console.log(JSON.stringify({ query: opts.positional, source: opts.source, count: items.length, results: items }, null, 2));
    } else {
      console.log(`Found ${items.length} licensed candidate(s) for "${opts.positional}":`);
      items.forEach((item, idx) => {
        console.log(`[${idx}] ${item.source} | ${item.width}x${item.height} | ${item.license_short} | ${item.title}`);
        console.log(`    ${item.url}`);
      });
    }
    return;
  }

  if (opts.command === "download") {
    if (!opts.positional) throw new Error("Missing <url> for download.");
    const record = await performSave({ url: opts.positional }, opts, testBaseUrl);
    if (opts.json) console.log(JSON.stringify(record, null, 2));
    else console.log(`Saved ${record.local_path} (${record.bytes} bytes, sha256=${record.sha256.slice(0, 12)}...)`);
    return;
  }

  if (opts.command === "fetch") {
    const fetchOpts = { ...opts, limit: Math.max(opts.limit, opts.index + 1, 8) };
    const items = await runSearch(opts.positional, fetchOpts, testBaseUrl);
    if (!items[opts.index]) {
      throw new Error(`No licensed candidate at index ${opts.index} for query "${opts.positional}" (found ${items.length}).`);
    }
    const candidate = { ...items[opts.index], query: opts.query || opts.positional };
    const record = await performSave(candidate, opts, testBaseUrl);
    if (opts.json) console.log(JSON.stringify(record, null, 2));
    else console.log(`Fetched [${opts.index}] -> ${record.local_path} (${record.license_short} by ${record.author})`);
    return;
  }

  throw new Error(`Unknown command '${opts.command}'. Use search, download, or fetch.`);
}

main().catch((err) => {
  console.error(`fetch_media error: ${err.message}`);
  process.exit(1);
});
