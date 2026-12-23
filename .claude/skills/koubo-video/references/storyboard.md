# 分镜

## 先判断这句话在做什么，再选版式

| 这句话在… | 用 | 说明 |
|---|---|---|
| 报一个关键数 | `number` | 一屏一个数 |
| 比多少、看差距 | `bars` | 2–5 条，重点那条 `hot` |
| 二选一、对与错、前与后 | `compare` | 先说到的放 `left` |
| 讲步骤、因果、怎么运作 | `flow` | 3–8 个节点，说到哪个亮哪个 |
| 给证据、展示东西 | `media` | 截图、实拍、录屏；用 `marks` 圈出重点 |
| 列几条并列的事 | `list` | ≤5 条，每条 ≤10 字 |
| 引用原话、金句 | `quote` | 全片 ≤2 次 |
| 转折、提问、收尾 | `title` | 全片 ≤3 次 |
| 真人直接对观众说 | `presenter` | 需配置 `presenter` |
| 上面都像凑合 | `custom` | 自己写 |

## 判断标准
- 一个时刻一个主角，说完让位。
- 画面写的字不照搬口播：口播讲整句，画面只留锚点词。
- 连续三镜不用同一版式；纯文字版式不超过一半时长。
- 每 2–5 秒有一次变化。更快不等于更好，看不清就是太快。
- 全片 0%、25%、50%、75% 附近各放一个重一点的画面。
- 第一镜的主元素**不写 `at`**，这样第 0 帧就完整，能当封面。

## 格式
```json
{
 "concept": "一句话创意",
 "scenes": [
  {"id": "hook", "from": 1, "to": 2, "job": "观众要看懂什么", "layout": "number", "props": {}}
 ]
}
```
- `from` / `to` 是句子编号（`voice` 输出的 s1、s2…），必须首尾相接、覆盖全稿；`to` 省略等于 `from`。
- `at`：元素出现的时机。写稿子里的原词（取本镜内第一次出现）；`"s8:画面"` 指定第 8 句里的词；`"s8"` 指第 8 句开头。不写 `at` 则随本镜出现。
- 音效自动配，间隔 ≥0.9 秒。元素上写 `"sfx": false` 关掉，或指定 `pop` `tick` `hit` `ding` `whoosh`。同名 wav 放进项目 `sfx/` 可替换。

## 各版式的 props
带 `at` 的地方都可省略。文字里的 `**词**` 用强调色。

```json
title    {"lines": [{"text": "那技能", "at": "那"}, {"text": "**有什么用？**", "at": "到底", "small": false}]}
number   {"label": "上方小标题", "value": 23.5, "start": 0, "prefix": "", "unit": "分钟", "at": "二十三", "note": {"text": "补充", "at": "补充"}, "source": "出处"}
bars     {"title": "", "unit": " 分", "source": "出处", "items": [{"label": "甲", "value": 2, "at": "甲", "hot": true}]}
compare  {"good": "right", "left": {"title": "", "at": "", "items": [{"text": "", "at": ""}]}, "right": {}}
flow     {"title": "", "nodes": [{"text": "稿子", "sub": "可选", "at": "稿子"}]}
list     {"title": "", "numbered": true, "items": [{"text": "", "sub": "", "at": ""}]}
quote    {"text": "第一行\n第二行", "by": "出处", "at": ""}
media    {"src": "assets/x.mp4", "fit": "cover", "offset": 0, "zoom": 1.1, "origin": "50% 40%", "ratio": "16/10",
          "marks": [{"box": [左, 上, 宽, 高], "at": ""}], "caption": {"text": "", "at": ""}, "source": "", "gen": {"from": "", "prompt": ""}}
presenter {"caption": {"text": "", "at": ""}}
custom   {"module": "文件名", "...": "任意自定义字段，其中的 at 同样会被换算"}
```
- `media.fit`：`cover` 铺满全屏（实拍），`frame` 装进圆角框（截图、图表，不想被裁时用，并按素材比例设 `ratio`）。
- `marks.box` 是**显示区域**的百分比，不是原图的；`cover` 会裁切，圈注后用 `stills --at` 核对位置。
- 视频比镜头短时停在最后一帧，`offset` 是从素材第几秒开始。

## 自定义镜头
写 `scenes/<module>.js`：

```js
KOUBO.scene("wave", (box, props, scene, kit) => {
  const { h, reveal, prog, fit, G, T, BW, BH, at, media, wave, sentences } = kit;
  const el = h("div", { class: "head", "data-t": "", style: { fontSize: fit(props.title.text, 110, BW) + "px" } }, props.title.text);
  box.append(el);
  return (t) => reveal(el, t, at(props.title, scene)); // 每帧调用，t 是全片秒数
});
```
- 画面必须只由 `t` 决定：不用 `setTimeout`、CSS 动画、`Math.random()`、`Date.now()`，不联网。
- `T` 是主题色（bg fg soft accent second panel rule），`G` 是安全区，`BW × BH` 是版心大小；`fit(文字, 最大字号, 宽度)` 防溢出。
- `prog(t, 开始, 时长, 缓动)` 返回 0–1；`wave` 是配音每秒 50 个峰值；`sentences[i].chars[k]` 是逐字时间。
- 文字元素加 `data-t`，版面审计才会检查它。
- 可以用 canvas 或 SVG。例子：`examples/skills-race/scenes/wave.js`。
