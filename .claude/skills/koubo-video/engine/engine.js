/* koubo-video 引擎。所有画面都是时间 t 的纯函数：seek(t) 画出第 t 秒，没有计时器和随机数，每次渲染一致。 */
(async () => {
  const D = await (await fetch("/project/build/data.json")).json();
  const W = D.width, H = D.height, tall = H / W, wide = W > H;
  const stage = document.getElementById("stage");

  // ---------- 主题与版心 ----------
  const SANS = '"Noto Sans SC Variable", sans-serif', SERIF = '"Noto Serif SC Variable", serif';
  const THEMES = {
    night: { bg: "#13203a", fg: "#f4f1e8", soft: "#9fb0cc", accent: "#ffb52e", second: "#6cc7f5", panel: "#1e2f50", rule: "#34486d", display: SANS, capaccent: "#ffc34d", backdrop: "orbit" },
    paper: { bg: "#e6ebee", fg: "#17232e", soft: "#586a78", accent: "#d3263a", second: "#1c6aa6", panel: "#ffffff", rule: "#c0ccd4", display: SERIF, capaccent: "#ffd34d", backdrop: "rule" },
    chalk: { bg: "#14443a", fg: "#f3f4e6", soft: "#a3c4b5", accent: "#ffd84a", second: "#ff9aa8", panel: "#1c574b", rule: "#33715f", display: SANS, capaccent: "#ffd84a", backdrop: "chalk" },
  };
  const T = { ...(THEMES[D.theme] || THEMES.night), ...D.theme_tokens };
  // 竖屏安全区：顶部 210 给状态栏，底部 480 给文案区，左右各 96 防全面屏裁切。
  const G = wide ? { x0: 130, x1: 1790, y0: 150, y1: 850, capb: 76, cap: 62, u: 44, prog: 56, src: 868 }
    : tall > 1.5 ? { x0: 96, x1: 984, y0: 330, y1: 1240, capb: 500, cap: 70, u: 54, prog: 222, src: 1262 }
    : { x0: 90, x1: 990, y0: 170, y1: 1120, capb: 120, cap: 66, u: 50, prog: 64, src: 1142 };
  const hostOn = !!D.presenter;
  if (hostOn) G.y1 -= wide ? 120 : 250; // 给人像圆窗让位
  const vars = { "--w": W + "px", "--h": H + "px", "--x0": G.x0 + "px", "--x1": G.x1 + "px", "--y0": G.y0 + "px", "--y1": G.y1 + "px", "--u": G.u + "px", "--small": G.u * .56 + "px",
    "--capb": G.capb + "px", "--capsize": G.cap + "px", "--progy": G.prog + "px", "--aiy": G.prog + G.u * .5 + "px", "--srcy": G.src + "px", "--body": SANS };
  for (const k of ["bg", "fg", "soft", "accent", "second", "panel", "rule", "display", "capaccent"]) vars["--" + k] = T[k];
  for (const k in vars) stage.style.setProperty(k, vars[k]);
  stage.style.width = W + "px"; stage.style.height = H + "px";

  // ---------- 工具 ----------
  const clamp = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x));
  const E = { out: (x) => 1 - (1 - x) ** 4, in: (x) => x ** 3, inOut: (x) => (x < .5 ? 4 * x ** 3 : 1 - (-2 * x + 2) ** 3 / 2), back: (x) => 1 + 2.2 * (x - 1) ** 3 + 1.2 * (x - 1) ** 2 };
  const prog = (t, t0, d = .45, e = E.out) => e(clamp((t - t0) / d));
  const LEAD = .1; // 提前约 3 帧起动，说到这个词时画面已到位
  const h = (tag, attrs = {}, ...kids) => {
    const svg = ["svg", "path", "line", "circle", "g", "rect"].includes(tag);
    const e = svg ? document.createElementNS("http://www.w3.org/2000/svg", tag) : document.createElement(tag);
    for (const [k, v] of Object.entries(attrs)) k === "style" && typeof v === "object" ? Object.assign(e.style, v) : e.setAttribute(k, v);
    for (const c of kids.flat()) c != null && e.append(c);
    return e;
  };
  // 入场靠位移，不靠长淡入；未到点完全不可见
  const reveal = (el, t, t0, { y = .9, x = 0, d = .42, scale = 1 } = {}) => {
    const p = prog(t, t0 - LEAD, d, E.back);
    el.style.opacity = t < t0 - LEAD ? 0 : clamp((t - t0 + LEAD) / .1);
    el.style.transform = `translate(${x * G.u * (1 - p)}px, ${y * G.u * (1 - p)}px) scale(${scale + (1 - scale) * p})`;
  };
  const rich = (s) => String(s).split(/\*\*(.+?)\*\*/).map((x, i) => (i % 2 ? h("span", { class: "acc" }, x) : x));
  // 按可用宽度定字号，避免溢出
  const meter = document.createElement("canvas").getContext("2d");
  const fit = (text, max, width, font = T.display, weight = 900) => {
    meter.font = `${weight} 100px ${font}`;
    return Math.min(max, (width / Math.max(...String(text).replace(/\*\*/g, "").split("\n").map((l) => meter.measureText(l).width))) * 97);
  };
  const BW = G.x1 - G.x0, BH = G.y1 - G.y0;
  const fmt = (v, dec) => v.toLocaleString("en-US", { minimumFractionDigits: dec, maximumFractionDigits: dec });
  const decimals = (v) => (String(v).split(".")[1] || "").length;
  const base = (s) => (s.start ? s.start + .1 : -1); // 首镜的常驻元素在第 0 帧就在，信息流里第一帧就是封面
  const at = (x, s) => x.t ?? base(s);

  // ---------- 媒体：图片，或已拆帧的视频 ----------
  const cache = new Map();
  const image = (url) => {
    if (!cache.has(url)) { const i = new Image(); i.src = url; cache.set(url, i.decode().then(() => i, () => { throw new Error("图片打不开：" + url); })); }
    return cache.get(url);
  };
  const waits = [];
  const media = (src) => {
    const el = h("img", { class: "fill" }), v = D.videos[src];
    if (!v) { if (!D.missing.includes(src)) { el.src = "/project/" + src; waits.push(el.decode()); } return { el, set() {} }; }
    let shown = -1;
    return { el, still: false, set(t) { // 播完停在最后一帧
      const n = clamp(Math.floor(t * D.fps + 1e-4), 0, v.count - 1) + 1;
      if (n === shown) return; shown = n;
      const url = `/project/${v.dir}/${String(n).padStart(6, "0")}.jpg`;
      pending.push(image(url).then((i) => { if (shown === n) el.src = i.src; return el.decode(); }));
      if (cache.size > 90) cache.delete(cache.keys().next().value);
    } };
  };
  let pending = [];

  // ---------- 版式：mount(box, props, scene) 返回 update(t) ----------
  const L = {
    title(box, p, s) {
      const lines = p.lines.map((l) => ({ ...l, el: h("div", { class: "head", "data-t": "", style: { fontSize: fit(l.text, G.u * (l.small ? 1.5 : wide ? 3.6 : 3.1), BW) + "px", whiteSpace: "pre", marginTop: G.u * .35 + "px", color: l.small ? T.soft : "" } }, rich(l.text)) }));
      box.append(...lines.map((l) => l.el));
      return (t) => lines.forEach((l) => reveal(l.el, t, at(l, s), { y: 1.3 }));
    },
    number(box, p, s) {
      const v = +p.value, dec = decimals(p.value), full = `${p.prefix || ""}${fmt(v, dec)}`;
      meter.font = `900 100px ${SANS}`;
      const size = Math.min(wide ? 420 : 460, (BW - G.u * .3) / ((meter.measureText(full).width + meter.measureText(p.unit || "").width * .24) / 100) * .97);
      const n = h("span", { class: "num acc", style: { fontSize: size + "px" } }), unit = h("span", { class: "head", style: { fontSize: size * .24 + "px", marginLeft: G.u * .3 + "px" } }, p.unit || "");
      const row = h("div", { "data-t": "", style: { whiteSpace: "nowrap" } }, n, unit);
      const label = h("div", { class: "head", "data-t": "", style: { fontSize: fit(p.label || " ", G.u * 1.5, BW) + "px", marginBottom: G.u * .5 + "px" } }, p.label || "");
      const note = p.note && h("div", { class: "mute", "data-t": "", style: { fontSize: G.u * .9 + "px", marginTop: G.u * .7 + "px" } }, rich(p.note.text ?? p.note));
      box.append(label, row, note || "");
      const t0 = at(p, s);
      return (t) => {
        reveal(label, t, base(s));
        n.textContent = (p.prefix || "") + fmt((p.start || 0) + (v - (p.start || 0)) * prog(t, t0 - LEAD, .7), dec);
        reveal(row, t, t0, { y: 0, scale: .82, d: .5 });
        if (note) reveal(note, t, p.note.t ?? t0 + .7);
      };
    },
    list(box, p, s) {
      const k = p.items.length, fs = Math.min(G.u * (wide ? 1.5 : 1.45), BH / (k * 2.1 + 2)), title = p.title && h("div", { class: "head", "data-t": "", style: { fontSize: fit(p.title, G.u * 2, BW) + "px", marginBottom: fs * .9 + "px" } }, rich(p.title));
      const rows = p.items.map((it, i) => {
        const no = h("div", { class: "num acc", style: { fontSize: fs * 1.5 + "px", width: fs * 1.7 + "px", flex: "none" } }, p.numbered === false ? "·" : String(i + 1));
        const body = h("div", {}, h("div", { class: "head", "data-t": "", style: { fontSize: fit(it.text, fs, BW - fs * 1.8) + "px", whiteSpace: "nowrap" } }, rich(it.text)), it.sub && h("div", { class: "mute", "data-t": "", style: { fontSize: fs * .58 + "px", marginTop: fs * .15 + "px" } }, it.sub));
        return { it, el: h("div", { style: { display: "flex", alignItems: "center", padding: `${fs * .45}px 0`, borderTop: `3px solid ${T.rule}` } }, no, body) };
      });
      box.append(title || "", ...rows.map((r) => r.el));
      return (t) => {
        if (title) reveal(title, t, base(s));
        rows.forEach((r, i) => { // 说完的让位，正在说的最亮
          reveal(r.el, t, at(r.it, s), { y: 0, x: 1.4 });
          const next = rows[i + 1] && at(rows[i + 1].it, s);
          if (next && t > next - LEAD) r.el.style.opacity = 1 - .5 * prog(t, next - LEAD, .3);
        });
      };
    },
    compare(box, p, s) {
      box.style.flexDirection = wide ? "row" : "column"; box.style.gap = G.u * .6 + "px"; box.style.alignItems = "stretch";
      const w = wide ? (BW - G.u * .6) / 2 : BW;
      const side = (x, good) => {
        const fs = G.u * 1.05, c = good ? T.accent : T.soft;
        const items = (x.items || []).map((it) => ({ it, el: h("div", { "data-t": "", style: { fontSize: fit(it.text, fs, w - G.u * 2, SANS, 700) + "px", fontWeight: 700, marginTop: G.u * .45 + "px", whiteSpace: "nowrap" } }, rich(it.text)) }));
        const el = h("div", { class: "panel", style: { flex: "1 1 0", padding: `${G.u * .9}px`, borderLeft: `${G.u * .2}px solid ${c}`, display: "flex", flexDirection: "column", justifyContent: "center" } },
          h("div", { class: "head", "data-t": "", style: { fontSize: fit(x.title, G.u * 1.9, w - G.u * 2) + "px", color: good ? T.accent : T.soft, whiteSpace: "nowrap" } }, x.title), items.map((i) => i.el));
        return { x, el, items };
      };
      const sides = [side(p.left, p.good === "left"), side(p.right, p.good !== "left")];
      box.append(...sides.map((a) => a.el));
      return (t) => sides.forEach((a, i) => { reveal(a.el, t, at(a.x, s), wide ? { x: i ? 2 : -2, y: 0 } : { y: 1.6 }); a.items.forEach((it) => reveal(it.el, t, it.it.t ?? at(a.x, s) + .25)); });
    },
    flow(box, p, s) {
      const title = p.title && h("div", { class: "head", "data-t": "", style: { position: "absolute", left: 0, top: 0, fontSize: fit(p.title, G.u * 1.8, BW) + "px", whiteSpace: "nowrap" } }, rich(p.title)), TH = title ? G.u * 3.2 : 0, BH = G.y1 - G.y0 - TH;
      if (title) box.append(title);
      const n = p.nodes.length, cols = wide ? n : n > 5 ? 2 : 1, rows = Math.ceil(n / cols), gx = G.u * (wide ? 1.1 : 1), gy = G.u * .85;
      const cw = (BW - gx * (cols - 1)) / cols, ch = Math.min((BH - gy * (rows - 1)) / rows, G.u * (wide ? 5 : 3.4)), top = TH + (BH - (ch * rows + gy * (rows - 1))) / 2;
      const svg = h("svg", { width: BW, height: BH + TH, style: "position:absolute;inset:0;overflow:visible" });
      box.append(svg);
      // 两列时蛇形排布，连线始终接相邻格
      const pos = p.nodes.map((_, i) => { const r = Math.floor(i / cols), c = cols > 1 && !wide && r % 2 ? cols - 1 - (i % cols) : i % cols; return { r, x: c * (cw + gx), y: top + r * (ch + gy) }; });
      const nodes = p.nodes.map((nd, i) => {
        const fs = Math.min(fit(nd.text, G.u * 1.25, cw - G.u * 1.2), ch * .42);
        const el = h("div", { class: "panel", style: { position: "absolute", left: pos[i].x + "px", top: pos[i].y + "px", width: cw + "px", height: ch + "px", display: "flex", flexDirection: "column", justifyContent: "center", alignItems: "center" } },
          h("div", { class: "head", "data-t": "", style: { fontSize: fs + "px", whiteSpace: "nowrap" } }, nd.text), nd.sub && h("div", { "data-t": "", style: { fontSize: fs * .52 + "px", opacity: .75, marginTop: fs * .12 + "px", whiteSpace: "nowrap" } }, nd.sub));
        let line;
        if (i) {
          const a = pos[i - 1], b = pos[i], same = a.r === b.r, dir = Math.sign(b.x - a.x);
          const d = same ? [a.x + (dir > 0 ? cw : 0), a.y + ch / 2, b.x + (dir > 0 ? 0 : cw), b.y + ch / 2] : [a.x + cw / 2, a.y + ch, b.x + cw / 2, b.y];
          line = h("line", { x1: d[0], y1: d[1], x2: d[2], y2: d[3], stroke: T.accent, "stroke-width": G.u * .15, pathLength: 1, "stroke-dasharray": 1 });
          svg.append(line);
        }
        box.append(el);
        return { nd, el, line };
      });
      return (t) => { if (title) reveal(title, t, base(s)); nodes.forEach((x, i) => {
        const t0 = at(x.nd, s), nx = nodes[i + 1] && at(nodes[i + 1].nd, s), on = t >= t0 - LEAD && (!nx || t < nx - LEAD);
        reveal(x.el, t, t0, { y: 0, scale: .86 });
        x.el.style.background = on ? T.accent : T.panel; x.el.style.color = on ? T.bg : T.fg;
        if (x.line) { x.line.style.strokeDashoffset = 1 - prog(t, t0 - LEAD - .15, .25); x.line.style.opacity = t < t0 - LEAD - .15 ? 0 : 1; }
      }); };
    },
    bars(box, p, s) {
      const n = p.items.length, title = p.title && h("div", { class: "head", "data-t": "", style: { fontSize: fit(p.title, G.u * 1.6, BW) + "px", marginBottom: G.u * .9 + "px" } }, rich(p.title));
      const max = Math.max(...p.items.map((i) => +i.value)), bh = Math.min(G.u * 1.7, (BH - G.u * 3) / n - G.u * 1.5), vs = Math.min(G.u * 1.5, bh);
      const rows = p.items.map((it) => {
        const bar = h("div", { style: { height: bh + "px", background: it.hot ? T.accent : T.second, width: Math.max(.012, it.value / max) * (BW * .68) + "px", transformOrigin: "0 50%", borderRadius: `0 ${bh * .18}px ${bh * .18}px 0` } });
        const val = h("div", { class: "num", "data-t": "", style: { fontSize: vs + "px", marginLeft: G.u * .35 + "px", whiteSpace: "nowrap", color: it.hot ? T.accent : T.fg } });
        const el = h("div", { style: { marginBottom: G.u * .65 + "px" } }, h("div", { "data-t": "", style: { fontSize: G.u * .95 + "px", fontWeight: 700, marginBottom: G.u * .25 + "px", whiteSpace: "nowrap" } }, it.label), h("div", { style: { display: "flex", alignItems: "center" } }, bar, val));
        return { it, el, bar, val };
      });
      box.append(title || "", ...rows.map((r) => r.el));
      return (t) => { if (title) reveal(title, t, base(s)); rows.forEach((r) => {
        const t0 = at(r.it, s), g = prog(t, t0 - LEAD, .8), dec = decimals(r.it.value);
        reveal(r.el, t, t0, { y: 0, x: -.8 }); r.bar.style.transform = `scaleX(${g})`;
        const w = parseFloat(r.bar.style.width); r.val.style.transform = `translateX(${-w * (1 - g)}px)`;
        r.val.textContent = fmt(r.it.value * g, dec) + (p.unit || "");
      }); };
    },
    quote(box, p, s) {
      const mark = h("div", { class: "head acc", style: { fontSize: G.u * 5 + "px", lineHeight: .7, height: G.u * 2 + "px" } }, "“");
      const lines = String(p.text).split("\n").map((l) => h("div", { class: "head", "data-t": "", style: { fontSize: fit(p.text, G.u * 2.1, BW) + "px", whiteSpace: "nowrap", lineHeight: 1.45 } }, rich(l)));
      const by = p.by && h("div", { class: "mute", "data-t": "", style: { fontSize: G.u * .85 + "px", marginTop: G.u + "px" } }, p.by);
      box.append(mark, ...lines, by || "");
      const t0 = at(p, s);
      return (t) => { reveal(mark, t, t0, { scale: .6 }); lines.forEach((l, i) => reveal(l, t, t0 + i * .18)); if (by) reveal(by, t, t0 + .6); };
    },
    media(box, p, s) {
      const m = media(p.src), full = p.fit !== "frame", miss = D.missing.includes(p.src);
      const wrap = h("div", { style: full ? { position: "absolute", inset: 0, overflow: "hidden" } : { position: "relative", width: "100%", aspectRatio: p.ratio || "16/10", overflow: "hidden", borderRadius: G.u * .4 + "px", border: `4px solid ${T.rule}` } });
      const inner = h("div", { style: { position: "absolute", inset: 0, transformOrigin: p.origin || "50% 40%" } }, miss ? h("div", { style: { ...{ width: "100%", height: "100%", display: "grid", placeItems: "center", textAlign: "center", padding: "12%", fontSize: G.u + "px" }, background: T.panel } }, "待补素材\n" + p.src) : m.el);
      m.el.style.objectPosition = p.origin || "50% 40%";
      // 标注框坐标是素材上的百分比 [x, y, w, h]
      const boxes = (p.marks || []).map((k) => ({ k, el: h("div", { style: { position: "absolute", left: k.box[0] + "%", top: k.box[1] + "%", width: k.box[2] + "%", height: k.box[3] + "%", border: `${G.u * .14}px solid ${T.accent}`, borderRadius: G.u * .2 + "px" } }) }));
      inner.append(...boxes.map((b) => b.el)); wrap.append(inner);
      const cap = p.caption && h("div", { class: "head", "data-t": "", style: { fontSize: fit(p.caption.text, G.u * 1.7, BW) + "px", whiteSpace: "nowrap", ...(full ? { position: "absolute", left: G.x0 + "px", top: G.y1 - G.u * 2.4 + "px", color: "#fff", textShadow: "0 3px 18px #000c, 0 0 4px #000" } : { marginTop: G.u * .8 + "px" }) } }, rich(p.caption.text));
      if (full) { box.parentNode.insertBefore(wrap, box); wrap.append(h("div", { style: { position: "absolute", inset: 0, background: "linear-gradient(#0006, #0000 25%, #0000 50%, #000a 80%)" } })); if (cap) box.parentNode.append(cap); } else box.append(wrap, cap || "");
      const z = p.zoom || 1.1, len = s.end - s.start;
      return (t) => {
        m.set(t - s.start + (p.offset || 0));
        inner.style.transform = `scale(${1 + (z - 1) * clamp((t - s.start) / len)})`;
        boxes.forEach((b) => reveal(b.el, t, at(b.k, s), { y: 0, scale: 1.25 }));
        if (cap) reveal(cap, t, at(p.caption, s));
      };
    },
    presenter(box, p, s) {
      const m = media(D.presenter.src), wrap = h("div", { style: { position: "absolute", inset: 0 } }, m.el);
      m.el.style.objectPosition = D.presenter.face || "50% 30%";
      box.parentNode.insertBefore(wrap, box);
      const cap = p.caption && h("div", { class: "head", "data-t": "", style: { position: "absolute", left: G.x0 + "px", top: H * .62 + "px", fontSize: fit(p.caption.text, G.u * 1.8, BW) + "px", whiteSpace: "nowrap", color: "#fff", textShadow: "0 3px 18px #000c, 0 0 4px #000" } }, rich(p.caption.text));
      if (cap) box.parentNode.append(cap);
      return (t) => { m.set(t); wrap.style.transform = `scale(${1 + .05 * clamp((t - s.start) / (s.end - s.start))})`; if (cap) reveal(cap, t, at(p.caption, s)); };
    },
  };

  // ---------- 自定义镜头：scenes/<module>.js 里 KOUBO.scene("<module>", (box, props, scene, kit) => (t) => {...}) ----------
  const custom = {}, kit = { h, prog, reveal, clamp, E, fit, G, T, W, H, BW, BH, LEAD, at, rich, media, wave: D.wave, sentences: D.sentences };
  window.KOUBO = { scene: (name, fn) => (custom[name] = fn) };
  for (const m of new Set(D.scenes.filter((s) => s.layout === "custom").map((s) => s.props.module)))
    await new Promise((ok, no) => { const e = h("script", { src: `/project/scenes/${m}.js` }); e.onload = ok; e.onerror = () => no(new Error("加载失败 " + m)); document.body.append(e); });

  // ---------- 搭台 ----------
  const back = h("canvas", { id: "backdrop", width: Math.round(W * .62), height: Math.round(H * .62), style: { width: "124%", height: "124%" } });
  stage.append(back);
  const bg = back.getContext("2d");
  const drawBack = (t) => { // 背景只做缓慢漂移，给画面一点活气
    const w = back.width, hh = back.height; bg.clearRect(0, 0, w, hh);
    bg.strokeStyle = T.rule; bg.lineWidth = 1.5;
    if (T.backdrop === "orbit") { bg.globalAlpha = .55; for (let i = 0; i < 7; i++) { bg.beginPath(); bg.ellipse(w * .82, hh * .2, 90 + i * 95, (90 + i * 95) * .92, t * .03 + i * .12, .3 + t * .05 * (i % 2 ? 1 : -1), 5.4 + t * .05 * (i % 2 ? 1 : -1)); bg.stroke(); } }
    else if (T.backdrop === "rule") { bg.globalAlpha = .5; const g = 46; for (let y = (t * 7) % g; y < hh; y += g) { bg.beginPath(); bg.moveTo(0, y); bg.lineTo(w, y); bg.stroke(); } }
    else { bg.globalAlpha = .45; bg.setLineDash([3, 26]); bg.lineWidth = 3; for (let i = -2; i < 26; i++) { bg.beginPath(); bg.moveTo(i * 52 + t * 6, 0); bg.lineTo(i * 52 + t * 6 - 160, hh); bg.stroke(); } bg.setLineDash([]); }
    bg.globalAlpha = 1;
  };
  const scenes = D.scenes.map((s) => {
    const box = h("div", { class: "box" }), cam = h("div", { class: "cam" }, box), el = h("div", { class: "scene" + (s.layout === "presenter" || (s.layout === "media" && (s.props || {}).fit !== "frame") ? " bleed" : "") }, cam), p = s.props || {};
    if (p.source) el.append(h("div", { class: "src", "data-t": "" }, "来源：" + p.source));
    stage.append(el);
    const fn = s.layout === "custom" ? custom[p.module] : L[s.layout];
    if (!fn) throw new Error(`[${s.id}] 没有找到镜头 ${p.module || s.layout}`);
    const update = fn(box, p, s, kit);
    if (typeof update !== "function") throw new Error(`[${s.id}] 镜头函数必须返回 update(t)`);
    return { s, el, cam, update, bleed: s.layout === "presenter" || (s.layout === "media" && p.fit !== "frame") };
  });
  let host;
  if (hostOn) {
    const m = media(D.presenter.src), size = wide ? 230 : 240;
    m.el.style.objectPosition = D.presenter.face || "50% 20%";
    host = { m, el: h("div", { id: "host", style: { width: size + "px", height: size + "px", left: G.x0 + "px", bottom: (wide ? 60 : G.capb + 130) + "px" } }, m.el) };
    stage.append(host.el);
  }
  const bar = h("div", { id: "prog" }, D.scenes.map((s) => h("i", { style: { flex: s.end - s.start } }, h("u")))), cap = h("div", { id: "cap", "data-cap": "" });
  if (D.show_progress) stage.append(bar);
  if (D.ai_label) stage.append(h("div", { id: "ai", "data-t": "" }, D.ai_label));
  stage.append(cap);

  const X = .32; // 转场时长：旧镜上推离场，新镜从下方接入
  let shown = null;
  window.seek = async (t) => {
    pending = [];
    drawBack(t);
    let live;
    scenes.forEach(({ s, el, cam, update, bleed }, i) => {
      const next = scenes[i + 1], on = t >= s.start && t < s.end + (next ? X * .6 : 1);
      el.style.visibility = on ? "visible" : "hidden";
      if (!on) return;
      if (t < s.end || !next) live = scenes[i];
      update(t);
      cam.style.transform = `scale(${1 + .03 * clamp((t - s.start) / (s.end - s.start))})`;
      const a = i ? prog(t, s.start, X * 1.3) : 1, z = next ? prog(t, s.end, X * .6, E.in) : 0, cut = bleed || (next && next.bleed);
      el.style.zIndex = i + 1;
      el.style.transform = cut ? "" : `translateY(${((1 - a) * .16 - z * .3) * H}px)`;
      el.style.opacity = cut ? (z ? 0 : 1) : clamp(a * 1.6) * (1 - z);
    });
    for (const e of [host && host.el, bar, cap, document.getElementById("ai")]) if (e) e.style.zIndex = 999;
    if (host) { host.el.style.visibility = live && live.s.layout === "presenter" ? "hidden" : "visible"; host.m.set(t); }
    D.scenes.forEach((s, i) => (bar.children[i].firstChild.style.transform = `scaleX(${clamp((t - s.start) / (s.end - s.start))})`));
    const c = D.captions.find((c) => t >= c.t0 - .03 && t < c.t1);
    if (c !== shown) {
      shown = c; cap.replaceChildren();
      if (c) { let k = 0; for (const [a, b] of c.marks) { cap.append(c.text.slice(k, a), h("b", {}, c.text.slice(a, b))); k = b; } cap.append(c.text.slice(k)); }
    }
    await Promise.all(pending);
  };

  // ---------- 版面审计：出界、压字幕、文字互压 ----------
  window.audit = () => {
    const out = [], sc = stage.getBoundingClientRect(), seen = (e) => { let o = 1; for (let n = e; n && n !== stage; n = n.parentElement) { const c = getComputedStyle(n); if (c.visibility === "hidden") return 0; o *= +c.opacity; } return o; };
    const items = [...document.querySelectorAll("[data-t]")].filter((e) => e.textContent.trim() && seen(e) > .3).map((e) => { const r = document.createRange(); r.selectNodeContents(e); const b = r.getBoundingClientRect(), k = parseFloat(getComputedStyle(e.firstElementChild || e).fontSize) * .22; return { e, txt: e.textContent.slice(0, 12), l: b.left, r: b.right, t: b.top + k, b: b.bottom - k }; });
    const cr = cap.textContent && cap.getBoundingClientRect(), pad = 14;
    if (cr && (cr.left < sc.left + 40 || cr.right > sc.right - 40)) out.push(`字幕过宽「${cap.textContent}」`);
    const m = wide ? 60 : 60;
    for (const i of items) {
      if (i.l < m || i.r > W - m || i.t < 40 || i.b > H - 40) out.push(`出安全区「${i.txt}」`);
      if (cr && i.b > cr.top + pad && i.t < cr.bottom - pad && i.r > cr.left && i.l < cr.right) out.push(`压住字幕「${i.txt}」`);
    }
    if (host && host.el.style.visibility !== "hidden") { const hr = host.el.getBoundingClientRect(); for (const i of items) if (i.b > hr.top && i.t < hr.bottom && i.r > hr.left && i.l < hr.right) out.push(`被人像挡住「${i.txt}」`); }
    items.forEach((a, i) => items.slice(i + 1).forEach((b) => { if (!a.e.contains(b.e) && !b.e.contains(a.e) && Math.min(a.r, b.r) - Math.max(a.l, b.l) > pad && Math.min(a.b, b.b) - Math.max(a.t, b.t) > pad) out.push(`文字互压「${a.txt}」×「${b.txt}」`); }));
    return out;
  };

  // ---------- 就绪 ----------
  const all = [...new Set(stage.textContent + D.captions.map((c) => c.text).join("") + "0123456789.,%“待补素材来源：")].join("");
  await Promise.all([SANS, SERIF].flatMap((f) => [500, 700, 900].map((w) => document.fonts.load(`${w} 40px ${f}`, all))));
  await Promise.all(waits);
  await window.seek(0);
  window.READY = true;

  if (new URLSearchParams(location.search).get("play")) {
    const a = new Audio("/project/build/mix.wav"), k = Math.min(innerWidth / W, innerHeight / H);
    stage.style.transform = `scale(${k})`;
    addEventListener("keydown", (e) => { if (e.code === "Space") a.paused ? a.play() : a.pause(); if (e.code === "ArrowRight") a.currentTime += 1; if (e.code === "ArrowLeft") a.currentTime -= 1; });
    addEventListener("click", () => (a.paused ? a.play() : a.pause()));
    const loop = async () => { await window.seek(a.currentTime); requestAnimationFrame(loop); };
    loop();
  }
})().catch((e) => { window.FAILED = e.message; console.error(e); });
