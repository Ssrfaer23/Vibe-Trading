// 招牌镜头：这条片子自己的配音波形从播放头下流过，说到哪个字，哪个字点亮。
KOUBO.scene("wave", (box, props, scene, { h, prog, fit, G, T, BW, wave, sentences, reveal, at }) => {
  const head = h("div", { class: "head", "data-t": "", style: { fontSize: fit(props.title.text, G.u * 2, BW) + "px", whiteSpace: "nowrap" } }, props.title.text);
  const cv = h("canvas", { width: BW, height: 380, style: { width: BW + "px", height: "380px", margin: `${G.u}px 0` } }), c = cv.getContext("2d");
  const s = sentences[props.sentence - 1];
  const chars = [...s.text].map((ch, i) => ({ t: s.chars[i], el: h("span", { style: { display: "inline-block", width: BW / 9 + "px", textAlign: "center" } }, ch) })).filter((x) => !"，。".includes(x.el.textContent));
  const text = h("div", { class: "head", "data-t": "", style: { fontSize: BW / 9 * .8 + "px", lineHeight: 1.45 } }, chars.map((x) => x.el));
  box.append(head, cv, text);
  return (t) => {
    reveal(head, t, at(props.title, scene));
    c.clearRect(0, 0, BW, 380);
    const step = 12, mid = BW / 2;
    for (let x = -mid; x < mid; x += step) {
      const k = Math.floor((t * 50 * step + x) / step), v = wave[k] || 0, px = mid + k * step - t * 50 * step;
      c.fillStyle = px < mid ? T.accent : T.rule;
      const hh = 8 + v * 330; c.fillRect(px, 190 - hh / 2, 7, hh);
    }
    c.fillStyle = T.fg; c.fillRect(mid - 2, 0, 4, 380);
    reveal(text, t, s.start - .25);
    chars.forEach((x) => { const on = t >= x.t - .04; x.el.style.color = on ? T.accent : T.rule; x.el.style.transform = `translateY(${on ? -10 * (1 - prog(t, x.t - .04, .35)) : 0}px)`; });
  };
});
