# 方案出处（2026-12-23 调研）

下面是读过仓库文档后取用的**思路**。本 skill 的代码、文档和音效都是重新写的，没有复制任何仓库的文件。

| 项目 | 许可证 | 借鉴了什么 | 没采用什么 |
|---|---|---|---|
| Vincentwei1021/video-talkcraft | PolyForm 非商用 | 逐字时间作锚点、按语义切镜、未到点不显形、说完让位 | 108 张动效卡与多层机器闸：太重，且限非商用 |
| ATIpiu/remotion-voiceover-video | MIT | 每期先想一个独有创意；成片再做语音识别回听 | 依赖本机 GPU 与 Codex 出图 |
| jerryliurui/SayShow | MIT | 用浏览器实测文字互压、出画 | 小红书专用的固定流程 |
| joey-cgt/talk-cutter-skill | MIT | 抖音/小红书安全区、渲染前先审样图 | 模板复刻 |
| wcy4213/voiceover-motion-video | MIT | 先判断一句话的画面功能，再选手法 | 财经账号专属规则 |
| isabellagreco1997/script-to-video | MIT | 锚点写词不写秒；画面优先于文字；不覆盖已交付文件 | — |
| browser-use/video-use | MIT | 确认方案后再动手；自查有次数上限 | 多机位实拍剪辑 |
| zenstory-ai/drama-skills | MIT | 付费生成前单独确认 | 短剧专用文档体系 |
| harry0703/MoneyPrinterTurbo | MIT | 确认了"图库混剪"路线的边界：快，但画面和口播关联弱 | 图库自动匹配 |
| heygen-com/hyperframes | Apache-2.0 | 画面是时间的纯函数、逐帧定位渲染 | 整套 CLI；自写的小引擎已够用 |
| A-cat-with-carrots/OnlyShot | MIT | 先定分镜图再生视频，便宜得多 | — |

另外粗看过 jc-remotion-skills（CC BY-NC）、ai-video-edit-skill（MIT）、talking-head-video（MIT）、claude-code-video-toolkit（MIT）、OpenMontage（AGPL-3.0）、manju-laoli-skill（MIT）和 awesome-claude-video-skills（CC0，示例片的耗时数据来自它）。

## 为什么自己写渲染器
Remotion 对一定规模以上的公司需要付费授权；本 skill 只需要"第 t 秒长什么样"，用 Playwright 截帧加 ffmpeg 就够，也更好排错。需要复杂动效时，仍可用 Remotion、HyperFrames 或剪映做好一段，当 `media` 放进来。

## 运行时下载的第三方组件
Kokoro v1.1-zh 与 sherpa-onnx（Apache-2.0）、SenseVoice（FunASR 模型许可，只用于对齐和质检）、Noto Sans/Serif SC（OFL）、pypinyin 与 rjieba（MIT）。商用前请自行核对最新条款。
