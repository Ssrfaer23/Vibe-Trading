// 逐帧渲染器：本地 http 服务 + Playwright 截帧 + ffmpeg 编码。
// 用法由 koubo.py 调用：check | stills <项目> <输出目录> <秒,秒> | video <项目> <输出> <并行数> <draft|final> | preview <项目> <端口>
const http = require("http"), fs = require("fs"), path = require("path"), os = require("os");
const { spawn, execSync } = require("child_process");

function playwright() {
  try { return require("playwright"); } catch {}
  try { return require(path.join(execSync("npm root -g").toString().trim(), "playwright")); } catch {}
  console.error("找不到 playwright：npm i -g playwright && npx playwright install chromium");
  process.exit(2);
}
const MIME = { ".html": "text/html", ".js": "text/javascript", ".css": "text/css", ".json": "application/json", ".jpg": "image/jpeg", ".jpeg": "image/jpeg",
  ".png": "image/png", ".webp": "image/webp", ".svg": "image/svg+xml", ".gif": "image/gif", ".woff2": "font/woff2", ".wav": "audio/wav" };

function serve(project, port = 0) {
  const roots = { engine: path.join(__dirname, "../engine"), project, fonts: process.env.KOUBO_FONTS };
  const srv = http.createServer((q, r) => {
    const [, root, ...rest] = decodeURIComponent(new URL(q.url, "http://x").pathname).split("/");
    const base = roots[root], file = base && path.resolve(base, rest.join("/"));
    if (!file || !file.startsWith(path.resolve(base) + path.sep) || !fs.existsSync(file) || !fs.statSync(file).isFile()) { r.writeHead(404); return r.end(); }
    const size = fs.statSync(file).size, m = /bytes=(\d+)-(\d*)/.exec(q.headers.range || "");
    const head = { "Content-Type": MIME[path.extname(file).toLowerCase()] || "application/octet-stream", "Accept-Ranges": "bytes", "Cache-Control": "no-cache" };
    const a = m ? +m[1] : 0, b = m && m[2] ? +m[2] : size - 1;
    r.writeHead(m ? 206 : 200, { ...head, "Content-Length": b - a + 1, ...(m && { "Content-Range": `bytes ${a}-${b}/${size}` }) });
    fs.createReadStream(file, { start: a, end: b }).pipe(r);
  });
  return new Promise((ok) => srv.listen(port, "127.0.0.1", () => ok(srv)));
}

async function open(browser, port, data, scale) {
  const page = await browser.newPage({ viewport: { width: data.width, height: data.height }, deviceScaleFactor: scale });
  const errors = [];
  page.on("pageerror", (e) => errors.push(e.message));
  page.on("console", (m) => m.type() === "error" && errors.push(m.text()));
  page.on("response", (r) => r.status() >= 400 && errors.push(`${r.status()} ${r.url()}`));
  await page.goto(`http://127.0.0.1:${port}/engine/index.html`);
  await page.waitForFunction(() => window.READY || window.FAILED, null, { timeout: 90000 }).catch(() => errors.push("页面加载超时"));
  const failed = await page.evaluate(() => window.FAILED);
  if (failed) errors.push(failed);
  if (errors.length) throw new Error([...new Set(errors)].join("\n"));
  return { page, errors };
}

async function main() {
  const [mode, project, out, a3, a4] = process.argv.slice(2);
  const { chromium } = playwright();
  if (mode === "check") { const b = await chromium.launch(); await b.close(); return; }
  const data = JSON.parse(fs.readFileSync(path.join(project, "build/data.json"), "utf8"));
  const srv = await serve(project, mode === "preview" ? +out : 0), port = srv.address().port;
  if (mode === "preview") { console.log(`预览：http://127.0.0.1:${port}/engine/index.html?play=1（空格播放，←→ 逐秒，Ctrl+C 退出）`); return; }

  const browser = await chromium.launch({ args: ["--font-render-hinting=none"] });
  try {
    if (mode === "stills") {
      fs.mkdirSync(out, { recursive: true });
      const { page, errors } = await open(browser, port, data, 1), audit = [];
      for (const t of a3.split(",").map(Number)) {
        await page.evaluate((t) => window.seek(t), t);
        await page.screenshot({ path: path.join(out, `${t.toFixed(2).padStart(7, "0")}.jpg`), type: "jpeg", quality: 92 });
        for (const m of await page.evaluate(() => window.audit())) audit.push(`${t.toFixed(2)}s ${m}`);
      }
      if (errors.length) throw new Error([...new Set(errors)].join("\n"));
      fs.writeFileSync(path.join(out, "audit.json"), JSON.stringify(audit));
    } else if (mode === "video") {
      const total = Math.round(data.duration * data.fps), n = Math.min(+a3, total), draft = a4 === "draft";
      const tmp = fs.mkdtempSync(path.join(os.tmpdir(), "koubo-")), t0 = Date.now();
      let done = 0;
      await Promise.all([...Array(n).keys()].map(async (k) => {
        const from = Math.floor((total * k) / n), to = Math.floor((total * (k + 1)) / n);
        const { page, errors } = await open(browser, port, data, draft ? 0.5 : 1);
        const cdp = await page.context().newCDPSession(page);
        const ff = spawn("ffmpeg", ["-y", "-v", "error", "-f", "image2pipe", "-c:v", "mjpeg", "-framerate", data.fps, "-i", "-", "-vf", "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p",
          "-c:v", "libx264", "-preset", draft ? "veryfast" : "medium", "-crf", draft ? 26 : 18, "-threads", 2, "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", path.join(tmp, `${k}.mp4`)].map(String), { stdio: ["pipe", "inherit", "inherit"] });
        const closed = new Promise((ok, no) => ff.on("close", (c) => (c ? no(new Error("ffmpeg 编码失败")) : ok())));
        closed.catch(() => {});
        ff.stdin.on("error", () => {});
        for (let f = from; f < to; f++) {
          await page.evaluate((t) => window.seek(t), f / data.fps);
          const { data: b64 } = await cdp.send("Page.captureScreenshot", { format: "jpeg", quality: 94, optimizeForSpeed: true });
          if (!ff.stdin.write(Buffer.from(b64, "base64"))) await Promise.race([new Promise((ok) => ff.stdin.once("drain", ok)), closed]);
          if (++done % 300 === 0) console.log(`  ${done}/${total} 帧，${((Date.now() - t0) / 1000).toFixed(0)}s`);
        }
        ff.stdin.end();
        await closed;
        if (errors.length) throw new Error([...new Set(errors)].join("\n"));
      }));
      fs.writeFileSync(path.join(tmp, "l.txt"), [...Array(n).keys()].map((k) => `file '${k}.mp4'`).join("\n"));
      execSync(`ffmpeg -y -v error -f concat -safe 0 -i "${tmp}/l.txt" -c copy "${out}"`);
      fs.rmSync(tmp, { recursive: true });
      console.log(`  ${total} 帧渲染完成，${((Date.now() - t0) / 1000).toFixed(0)}s`);
    }
  } finally { await browser.close(); srv.close(); }
}
main().catch((e) => { console.error("✗ " + e.message); process.exit(1); });
