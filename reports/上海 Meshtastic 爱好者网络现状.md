# 上海 Meshtastic：社群已在线，网络未落地

截至 2026 年 12 月 3 日，上海**还没有一个看得见的、成形的 Meshtastic 或 MeshCore 网络**。当天直接抓取了两张全球公共节点地图：meshmap.net 在上海范围内只显示 **1 个节点**，是浦东北部一台保留出厂名称的 Heltec V3 普通客户端，本地一个邻居都没听到；Liam Cottle 地图过去 7 天为 **0**；两张图上都**没有任何 Router 或中继**。上海的爱好者确实存在，但他们不是一个独立的地方组织，而是全国性社群 **MeshCN（Meshtastic 中国社区）** 微信群和 QQ 群里的一批成员。他们主要通过 MQTT 参加每周五的全国点名，并贡献中文显示固件等开发工作。可查的活动记录止于 2026 年 3 月前后，上海本地没有查到任何线下聚会。需要注意的是，meshcn.net 对研究环境返回了 Cloudflare 拦截，所以 MeshCN 的群号、人数和上海相关细节大多只来自搜索摘要，未能在原始页面核实。对照城市同样冷清：北京、杭州、广州为 0，深圳 1，香港 13，台湾过去 7 天则有 **481** 个。这个差距首先反映的是能否连上海外 MQTT 服务器，所以"上海 1 个"只是下限。法规是更硬的约束。470–510 MHz 在工信部 2019 年第 52 号公告中只开放给**民用计量仪表**，并有四项限制：功率不超过 50 mW e.r.p.，只能在楼宇、小区、村庄范围内组网，单次发射不超过 1 秒，不得更换天线或加装功放。在高楼阳台架设固定 Router 覆盖全城，几乎每一条都会越界。对提问者的直接含义是：**上海没有现成的射频网络可以"加入"，能借助的只有线上社群；单个阳台节点覆盖不了全城，带语音的 SOS 设备也与 LoRa 的带宽和 1 秒限制正面冲突。**

## 公共地图只照见一个浦东节点，没有任何中继

本报告的节点数来自 2026-12-03 19:53–19:58（UTC）对两张地图的三次连续抓取，三次结果一致。meshmap.net 当时在全球列出 **10,023** 个节点，但只保留 8 小时内更新过位置的节点。Liam Cottle 地图保留 7 天，数据库里有 **22,874** 个节点，其中 13,233 个带位置 ([meshmap.net 节点数据](https://meshmap.net/nodes.json); [meshmap.net README](https://raw.githubusercontent.com/brianshea2/meshmap.net/main/README.md); [Liam Cottle 地图 API](https://meshtastic.liamcottle.net/api/v1/nodes))。研究划定的上海经纬度框是北纬 30.67–31.88°、东经 120.85–122.20°。框内 meshmap.net 只有 **1 个**节点，Liam Cottle 地图为 **0**。按节点 ID 直接查询这个上海节点，Liam 的接口返回 404。也就是说，官方公共 MQTT 服务器过去一周最多只"看见"过一个带位置的上海节点 ([Liam Cottle 地图 API](https://meshtastic.liamcottle.net/api/v1/nodes))。

这个唯一的节点本身也说明了问题。它的角色是 **CLIENT**（普通客户端，不是 ROUTER），硬件为 Heltec V3，区域 CN，预设 LONG_FAST，固件 2.7.26，长短名称都是固件默认值。它只出现在 `msh/CN/2/map/` 地图报告主题上，从未出现在加密频道主题上，也就是说没有任何其他网关通过 LoRa 听到过它。它报告的本地在线节点数为 **1**，也就是只有它自己 ([meshmap.net 节点数据](https://meshmap.net/nodes.json))。按 13 位位置精度推算，它落在浦东北部、黄浦江以东一个约 5.8 × 5.0 公里的格子里。框内其他地区全部为 0，包括浦西中心城区、闵行、宝山、嘉定、松江、青浦、奉贤、金山、崇明，以及框内的昆山、太仓、嘉善、启东等地。合理的解读是：这是一台刚按 MeshCN 的 MQTT 教程设置好的设备，通过 Wi-Fi 或手机向服务器播报自己，**并不构成一个网状网络**。

放大到整个大陆，结论同样冷峻。在本次筛查范围内，两张地图合计只在大陆找到约 5 个带位置的节点。一个是上海这台。一个在南京，区域设成了 EU_433、预设 LONG_SLOW，属于明显的误配。河北山东交界有一个，山东南部沿海有一个，深圳还有一台 T1000-E 追踪器 ([meshmap.net 节点数据](https://meshmap.net/nodes.json); [Liam Cottle 地图 API](https://meshtastic.liamcottle.net/api/v1/nodes))。还有一个容易误读的细节：meshmap 上带 `msh/CN` 主题或 CN 区域的 18 个节点中，**16 个在德国黑森州一带**，全世界真正报告区域为 CN 的只有上海这一台。所以不能把地图上的 "msh/CN" 直接等同于"中国"。

这个"1"必须当作**下限**来读。两张地图收录节点有四个条件：经 mqtt.meshtastic.org 上传、使用默认主频道和密钥、开启 "OK to MQTT"、上报模糊位置 ([meshmap.net README](https://raw.githubusercontent.com/brianshea2/meshmap.net/main/README.md); [Liam Cottle 地图 README](https://raw.githubusercontent.com/liamcottle/meshtastic-map/master/README.md))。据 MeshCN 文章的搜索摘要，国内用户常因官方服务器慢、掉线，改用社区成员维护的国内服务器 **MESS.HOST**，或者干脆不连 MQTT。摘要中的服务器地址为 mqtt.mess.host，配套地图为 map.mess.host，使用高德底图。这些节点在全球地图上都看不到 ([MeshCN：国内第三方 MQTT 服务器](https://meshcn.net/how-to-connect-to-messhost-third-party-china-mqtt-server/))。MESS.HOST 的域名以及它在 2026 年是否仍在运行均**未核实**，其地图本次也无法访问。

研究笔记之间有两处冲突，本报告均以实测数据为准。第一处：早先在没有实时数据时，有笔记推测上海在全球地图上应有"个位数到十几个"节点，实测只有 1 个。第二处：MeshCN 工具页称 meshmap 保留节点 24 小时，而 meshmap 官方 README 和实测数据都显示是 **8 小时**。能确定的是：**互联网上可见的上海节点至多 1 个。地图和社区文章中，都没有任何来源指出上海存在固定的 Router、Repeater 或楼顶太阳能中继。**

## 上海玩家嵌在全国 MeshCN 社群里，没有独立的上海群

官方层面能核实的只有一条。Meshtastic 官网 Local Groups 页面的 "China" 一栏只列了 **"Meshtastic 中国社区"一个条目，链接到 meshcn.net**，全页没有上海、香港或澳门条目。台湾则单独列出"臺灣鏈網"的 Facebook 群组和 Discord ([Meshtastic Local Groups](https://meshtastic.org/docs/community/local-groups/))。换言之，在官方目录里，上海用户只被全国性的 MeshCN 覆盖。据搜索摘要，MeshCN 的关于页称它同时欢迎 Meshtastic 和 MeshCore 爱好者（未核实）([MeshCN 关于](https://meshcn.net/about/index.html))。

下表按核实状态列出 MeshCN 的渠道和规模。由于 meshcn.net 被 Cloudflare 拦截，除第一行外，其余各项**都只来自搜索摘要**。

| 项目 | 内容（据报道） | 时间 | 核实状态 |
|---|---|---|---|
| 官方目录收录 | 中国仅"Meshtastic 中国社区"→ meshcn.net；无上海、香港、澳门条目 | 2026-12-03 查阅 | **已核实**（原始页面） |
| QQ 群 | "Meshtastic 中国 MeshCN QQ 交流群"，群号 872140043，约 80 人 | 约 2025 年中 | 未核实 |
| 微信群 | 1 群已满 500 人，新人进 2 群；通过联系页提交微信号、所在城市、设备申请 | 约 2025 年中 | 未核实 |
| 规模演变 | 40+ → 70+ → 2024 年底 140+ → 2025 年微信群 460+ → 670+ | 2024–2026 | 未核实 |
| 上海地位 | 2024 年终回顾把广州、深圳、杭州、上海列为"热点城市"，武汉为新兴城市 | 2024-12 | 未核实 |
| 每周点名 | 每周五 20:00 在 0 号 LongFast 频道开启 MQTT 上下行点名；2026-01-30 共 24 台签到，其中 2 台在上海（一台在闵行） | 2026-01、2026-02 | 未核实 |
| Telegram | 早年的中文电报群 @Meshtastic_cn | 较早 | 未复核，现状不明 |

来源：[Meshtastic Local Groups](https://meshtastic.org/docs/community/local-groups/)；[MeshCN 联系我们](https://meshcn.net/contact/index.html)；[MeshCN 2024 年度回顾](https://meshcn.net/announcement-2024-last-day-annual/)；[MeshCN 2026-01-30 点名](https://meshcn.net/2026-01-30-weekly-friday-meshcn-meshtastic-roll-call-check-in/)；[Meshtastic Discourse 中文电报群帖](https://meshtastic.discourse.group/t/meshtastic/3195)。

这些规模数字彼此并不完全吻合。2025 年中前后的一篇英文文章称中国用户"不到 100 人"([keepteen：Chinese Meshtastic Community](https://www.keepteen.com/blog-Solar-Lora/Chinese-Meshtastic-Community-11929429.html))，与同期"微信 1 群已满 500 人"明显矛盾。更可能的解释是，它转述了 MeshCN 更早的入门页，该页称国内用户"不到约 100 人"([MeshCN 欢迎加入](https://meshcn.net/intro-meshtastic-china/))，因此应视为过时数据。另有一句常被引用的话：微信群"突破 460 人"，但摊到各城市"平均下来还不到 20 个节点，很多城市甚至是个位数"。这句话的出处文章未能锁定，候选为 [MeshCN 70 人公告](https://meshcn.net/announcement-ebyte-out-stock-70-people-community/) 与 [MeshCN 2024 回顾](https://meshcn.net/announcement-2024-last-day-annual/)，内容也未核实。即便属实，群成员数也不等于在线电台数。按群规模推算，上海或许有数十名成员，但这一推测没有任何上海专属数字支撑。

从摘要看，上海成员的特点是**做开发多，建基础设施少**。一位上海成员为 Meshtastic 固件实现了中日韩字符显示，支持 Heltec V3、T114、GAT562 系列和 Seeed Wio Tracker L1 ([MeshCN CJK 适配](https://meshcn.net/meshtastic-cjk-display-breakthrough/))。同一位成员还为 nRF52 设备上的 MeshCore 做了拼音联想输入 ([MeshCN 联想输入](https://meshcn.net/predictive-pinyin-input-experience/))。另一位上海成员在 2026 年 3 月首测了社区为 M5Stack Cardputer ADV 设计的 470/480 MHz 模组。测试在室内进行，距离约 5 米、中间隔着家具，新模组的 RSSI 为 -30 dBm，原装 868 MHz 模组为 -80 dBm ([MeshCN ADV 470 实测](https://meshcn.net/adv-cap-lora-480mhz-cn470-first-field-reports/))。以上均未核实。所有来源里出现过的上海区县只有点名记录中的**闵行**。浦东到浦西的测试、楼顶到楼顶的链路、其他户外通联距离，都没有任何公开报告。

MeshCN 由志愿者运营。据摘要，每周点名由一名"主控"网控台主持，MESS.HOST 则由一名社区成员个人维护。活跃度方面，搜索引擎收录的 meshcn.net 月度归档一直到 **2026 年 3 月**，最晚一篇是 2026-03-28 发布的 TinyLora V3 太阳能节点 ([MeshCN 归档 2026/03](https://meshcn.net/archives/2026/03/))。点名记录有 2026-01-30 和 2026-02-13 两期。社区的 GitHub 组织 chinamesh 最近一次仓库更新是 2026 年 3 月 21–22 日 ([GitHub chinamesh](https://github.com/chinamesh))。2026 年 4–11 月没有找到任何收录内容。原因可能是索引滞后或访问受阻，也可能是社区真的沉寂了，目前无法判断。

线下活动方面，**上海没有找到任何聚会、工作坊或创客空间活动**，检索上海聚会时只找到台北的活动 ([Accupass 台北 Meshtastic 活动](https://www.accupass.com/event/2508021401531334107470))。中国首场官方 Meshtastic 工作坊于 2025-06-14 在**深圳**柴火创客空间举办，由 Seeed 与 Meshtastic 合办，50 余人参加，现场活跃节点一度超过 50 个 ([Seeed 博客](https://www.seeedstudio.com/blog/2025/06/18/meshtastic-x-seeed-official-workshop-in-china-hands-on-mesh-real-connections/); [柴火创客活动页](https://www.chaihuo.org/activity/poster?id=550))。2025 年 11 月的深圳 Maker Faire 还办了用 Meshtastic 电台解谜的 "Radio Game" ([Electromaker](https://www.electromaker.io/blog/article/highlights-from-maker-faire-shenzhen-2025))。MeshCore 方面，MeshCN 发布过入门和原理文章，但没有找到任何中国或上海的 MeshCore 独立群组、城市网络或中继数量 ([MeshCN MeshCore 入门](https://meshcn.net/meshcore-as-an-incompatible-alternative-to-meshtastic-how-to-set-it-up-for-messaging/))。

## 事实标准是 CN 470–510 MHz 加默认 LongFast

以下参数已在 Meshtastic 官方文档中核实。**CN 区域为 470.0–510.0 MHz，占空比 100%，功率上限 19 dBm**。未设置预设时默认 **LONG_FAST**，参数为 SF11、250 kHz 带宽、CR 4/5，速率约 1.07 kbps，链路预算 153 dB ([Meshtastic LoRa 配置](https://meshtastic.org/docs/configuration/radio/lora/); [Meshtastic 无线参数](https://meshtastic.org/docs/overview/radio-settings/))。节点之间要互通，预设和频率槽都必须相同；频率槽设为 0 时，由主频道名称的哈希值决定。

按这一规则可以算出 CN 区默认 LongFast 频道的位置（**本报告推算，并非任何页面的原文**）：落在 160 个槽中的第 36 槽，中心频率约 **478.875 MHz**。用同样方法算出的美国默认值为 906.875 MHz，与公认数值一致，说明算法可靠；也可以用官网的槽位计算器复核。如果没有设置根主题，固件默认的 MQTT 根主题是 `msh/REGION`，所以 CN 节点默认发往 `msh/CN` ([Meshtastic MQTT 集成](https://meshtastic.org/docs/software/integrations/mqtt/))。地图上唯一的上海节点正是 CN 加 LONG_FAST，与这套默认组合吻合。

MeshCN 的建议与官方默认一致（摘要，未核实）：在国内选 CN 区，默认频道为 LongFast、密钥为 AQ== ([MeshCN 入门指南](https://meshcn.net/introduction/))。2025 年 7 月，它翻译了 Meshtastic 官方"大型网络应弃用 LongFast"的文章，但给出的结论是"在当前国内的网络环境下，我们依然推荐优先使用默认的 LongFast 预设"，理由是国内节点密度太低 ([MeshCN 更佳 LoRa 预设](https://meshcn.net/why-your-mesh-should-switch-from-longfast/))。例外是采用 LLCC68 芯片的社区 TinyLora 模组，它不支持 LONG_FAST，需要改用 MediumSlow ([MeshCN TinyLora](https://meshcn.net/tinylora-open-source-lora-module/))。MeshCore 方面，MeshCN 推荐 **495.200 MHz、125 kHz、SF9、CR5**（未核实）([MeshCN MeshCore 入门](https://meshcn.net/meshcore-as-an-incompatible-alternative-to-meshtastic-how-to-set-it-up-for-messaging/))。如果属实，这个频点比 Meshtastic 默认频点高约 16 MHz，两者在同一城市不会互相占用。没有任何来源显示上海用户偏离这套设置。

硬件是新人最容易踩的坑。大量进口板子只有 868/915 MHz 版本，不适用于国内的 470–510 MHz ([知乎：Meshtastic 手持设备](https://zhuanlan.zhihu.com/p/1903469577444239060))。MeshCN 也提示，Heltec Mesh Node T1 只支持 863–928 MHz，"不适合"国内频段 ([MeshCN Heltec T1 介绍](https://meshcn.net/heltec-mesh-node-t1-introduction/))。社区之所以专门设计 470 MHz 模组，正是因为 Cardputer ADV 原装只有 868 MHz ([MeshCN 480MHz CAP 模组](https://meshcn.net/adv-cap-lora-480mhz-cn470/))。地图上南京那台设成 EU_433 的节点，就是误配的现实例子。

## 台湾 481 个、大陆主要城市 0–1 个：差距首先来自 MQTT 可见度

| 地区 | meshmap.net（近 8 小时） | Liam Cottle（近 7 天，带位置） | 两图并集 | ROUTER / ROUTER_LATE |
|---|---|---|---|---|
| 上海 | 1 | 0 | 1 | 0 |
| 北京 | 0 | 0 | 0 | 0 |
| 杭州 | 0 | 0 | 0 | 0 |
| 广州 | 0 | 0 | 0 | 0 |
| 深圳 | 0 | 1 | 1 | 0 |
| 香港 | 7 | 12 | 13 | 0 |
| 台湾本岛 | 275 | 481 | 481 | meshmap：3 + 8；Liam：5 + 13 |
| 澎湖、金门、马祖 | 0 | 5 | 5 | 0 |

数据来源：2026-12-03 19:53 UTC 抓取 ([meshmap.net 节点数据](https://meshmap.net/nodes.json); [Liam Cottle 地图 API](https://meshtastic.liamcottle.net/api/v1/nodes))。

台湾的数字不仅大，而且呈现出一张真正的"网"。meshmap 上台湾的 275 个节点全部走 `msh/TW` 主题，其中 232 个在 MediumFast 频道。共有 86 个不同的上传网关，180 个节点被多个网关同时听到。单个节点报告的本地在线节点数最高达 **204**，上海那台节点则是 1 ([meshmap.net 节点数据](https://meshmap.net/nodes.json))。即便在这样密集的网络里，ROUTER 和 ROUTER_LATE 也只占约 **4%**；覆盖靠的是数百个 CLIENT 和 CLIENT_BASE，而不是几座高塔。Liam 数据中，台湾节点的首次出现时间集中在 2026 年 8–11 月，说明网络仍在增长。台湾的 TW 区为 920–925 MHz，功率上限 27 dBm ([Meshtastic LoRa 配置](https://meshtastic.org/docs/configuration/radio/lora/))，官方目录也收录了它的 Facebook 和 Discord 社群。台湾国际广播电台报道称，约 2 万人参与了 Meshtastic 替代网络 ([RTI](https://rti.org.tw/news?pid=212793&uid=3))。这是媒体说法，远高于任何地图计数，无法用地图验证。

香港过去 7 天有 13 个节点，以 CLIENT_BASE 和 CLIENT 为主，没有 Router。能读到区域字段的节点全部设为 **TW**，主题也走 `msh/TW`。也就是说，在公共服务器上，香港属于台湾主题社群，而不是大陆的 `msh/CN` ([meshmap.net 节点数据](https://meshmap.net/nodes.json))。Meshtastic 官方的"按国家选区域"页面没有列出香港和澳门 ([Meshtastic 区域对照](https://meshtastic.org/docs/configuration/region-by-country/))。MeshCN 的港澳页称，香港约有 5 名活跃成员，分布在元朗、天水围和港岛，部分人运行多个节点（未核实）([MeshCN 港澳社区](https://meshcn.net/meshtastic-hongkong-macau-community/))。Liam 数据中，香港节点多为 2026 年 10–11 月首次出现，增长同样是近期的事。本研究没有覆盖香港本地的无线电法规。

大陆四城在地图上几乎为零。深圳唯一的节点是一台 T1000-E 追踪器，2026-11-29 之后再未更新；北京、杭州、广州均为 0。社区记录描绘的图景却不同。MeshCN 一篇会员投稿称，深圳、广州、中山、东莞等大湾区城市已经组成一个**不依赖 MQTT 和互联网的纯 LoRa 网络**，是"MeshCN 目前最完善的样板网"([MeshCN MeshMonitor 教程](https://meshcn.net/meshmonitor-docker-tutorial/))。这一说法未核实，网络的规模、站点和开通时间也都不明，但它正是全球地图天然看不见的那类网络。2024 年的社区公告称，深圳、杭州用户各超过 12 人，广州超过 8 人（未核实）([MeshCN 70 人公告](https://meshcn.net/announcement-ebyte-out-stock-70-people-community/))。深圳还有 Seeed 的工作坊、设计大赛和 Maker Faire 活动 ([Hackster：Seeed Meshtastic 设计大赛](https://www.hackster.io/contests/SeeedMeshtasticDeviceDesign2025))。北京则找不到任何本地群组、节点地图或中继站点报告，V2EX 上的讨论停留在"很好玩，但是没啥人玩" ([V2EX](https://v2ex.com/t/999854))。

综合来看，按社区证据，上海与杭州同属"热点城市"，基础设施落后于大湾区；按地图，所有大陆城市都接近零。台湾与大陆之间相差两个数量级以上，但这个差距主要反映三点：访问海外服务器是否便利、`msh/TW` 社群默认上传的习惯、MediumFast 下的地图报告。它不能代表两地真实的电台数量之比。

## 法规：高楼阳台的全城 Router 几乎在每一项上越界

先看总框架。《无线电管理条例》（2016）第 27 条规定，设置、使用无线电台须取得电台执照，例外之一是国家规定的微功率短距离无线电台；第 44 条规定，除微功率设备外，发射设备都须取得型号核准 ([无线电管理条例](https://www.gov.cn/gongbao/content/2016/content_5148745.htm))。对 LoRa 爱好者来说，**唯一的豁免通道是工信部 2019 年第 52 号公告**。列入其目录且符合技术要求的设备，免频率许可、免台站执照、免型号核准，但不得产生有害干扰，也不受干扰保护 ([工信部 2019 年第 52 号公告](https://wap.miit.gov.cn/jgsj/wgj/wjfb/art/2020/art_792ab84586c34b64bb391eb6496c0953.html); [中国政府网发布](https://www.gov.cn/xinwen/2019-11/28/content_5456765.htm))。至 2026 年，未查到该公告有任何修订或替代文件。

目录中唯一适合 LoRa 的 sub-GHz 类别，是 470–510 MHz 的**民用计量仪表**，条件有四：功率 50 mW e.r.p.；只限"建筑楼宇、住宅小区及村庄等小范围内组网应用"；任意时刻只能用单个信道；单次发射不超过 1 秒。LoRa 芯片厂商 Semtech 据此判断，LoRa 不会在这个频段上做运营商级的大范围覆盖 ([Semtech LoRa 问答](https://www.semtech.com/uploads/technology/LoRa/LoRa-QA-CN_A4_.pdf); [搜狐：论 52 号公告对 LoRa 的影响](https://www.sohu.com/a/365479016_472880))。公告还明确规定，不得擅自更改发射天线，不得加装功放提升功率 ([SRRC 公告转载](http://www.srrc.org.cn/article23977.aspx))。

其他频段都走不通。433.05–434.79 MHz 属于 10 mW e.r.p. 的通用无线遥控类别 ([搜狐：52 号微功率规范要求](https://www.sohu.com/a/601774043_120756845))。有中文指南称国内可用 920–925 MHz ([17you Meshtastic 指南](https://ai.17you.com/tool/meshtastic-guide-lora-mesh-communication/))，但该频段已在 2024 年的新规中专用于 RFID，且设备须经型号核准 ([湖南省工信厅解读](https://gxt.hunan.gov.cn/gxt/xxgk_71033/zcfg/zcjd/202405/t20240509_33296754.html))，应以新规为准。868 MHz 和 915 MHz 在可查资料中也没有可用于消息组网的豁免条目。

下表对照了 52 号公告的条件与一台典型高楼阳台 Router 的配置。

| 条件 | 52 号公告（470–510 MHz） | 典型高楼阳台 Meshtastic Router | 判断 |
|---|---|---|---|
| 用途 | 民用计量仪表 | 聊天消息、全网转发 | 不在类别内（解读） |
| 功率 | 50 mW e.r.p.（约 17 dBm ERP），含天线增益 | 固件默认 19 dBm 为传导功率，再加 3–6 dBi 外置天线 | 约超限 2–4 倍（估算） |
| 天线与功放 | 不得擅自更改发射天线，不得加装功放 | 通常换装高增益外置天线 | 不符 |
| 组网范围 | 楼宇、小区、村庄 | 目标覆盖全城 | 不符 |
| 单次发射 | ≤1 秒 | LongFast 下 120 字节约 1.13 秒，满载 237 字节约 2.0 秒 | 经常超限（估算） |

固件层面，Meshtastic 把 CN 区定义为 `RDEF(CN, 470.0f, 510.0f, 100, 0, 19, true, …)`，依据是 LoRaWAN 区域参数文件。19 dBm 的上限作用于芯片或功放的输出，代码中找不到任何天线增益参数；开启"持照"模式还会绕过这个上限 ([Meshtastic 固件 RadioInterface.cpp](https://raw.githubusercontent.com/meshtastic/firmware/master/src/mesh/RadioInterface.cpp))。所以"固件允许"不等于合法。另据摘要，MeshCN 关于页称 Meshtastic 在国内"完全合法"，理由是典型功率在 100 mW 以下（未核实）([MeshCN 关于](https://meshcn.net/about/index.html))。但 100 mW 本身就是 50 mW e.r.p. 上限的两倍，这一点应以公告原文为准。

业余无线电本是"合法提高功率"的一条路，但在上海基本被堵死。《业余无线电台管理办法》（工信部令第 67 号）自 2024 年 3 月 1 日起施行，规定业余电台只能用于业余目的的相互通信、技术研究和自我训练；中继台须纳入省级规划，并对覆盖范围内的所有业余爱好者平等服务 ([商务部法规库：67 号令](https://policy.mofcom.gov.cn/claw/clawContent.shtml?id=99931))。Meshtastic 的持照模式会关闭加密，并强制只转发本地包 ([Meshtastic 固件 NodeDB.cpp](https://raw.githubusercontent.com/meshtastic/firmware/master/src/mesh/NodeDB.cpp); [Meshtastic FAQ](https://meshtastic.org/docs/faq/))，与普通人的加密聊天网不兼容。何况 470–510 MHz 本就不是业余频段。

上海本地的规定更紧。上海市经信委 2024 年 11 月 29 日发布沪经信无〔2024〕824 号通知，将 **430–440 MHz 列入上海业余电台禁用频段**；含该频段的全国范围执照会加注"禁止在上海地区使用" ([上海市经信委 824 号通知](https://sheitc.sh.gov.cn/qtlb/20241203/457845ee1fd948c48a519f16fad06341.html))。2021 年，上海市经信委在一份留言答复中还表示，上海任何个人和组织均不得设立业余频段中继台，唯一获批的中继平台属于市科技体育中心下属的无线电测向协会。这份答复针对的是业余频段，现时效力未核实 ([上海市经信委留言答复](https://app.sheitc.sh.gov.cn/lxxd/690902.htm))。

处罚方面，修订后的《治安管理处罚法》自 2026 年 1 月 1 日起施行。其第 32 条对三类行为处 5–10 日拘留，情节较重的处 10–15 日：一是故意干扰无线电业务；二是产生有害干扰，经责令改正拒不改正；三是未经批准设置无线电台站，或非法使用、占用频率从事违法活动 ([三亚市公安局：治安管理处罚法全文](https://gaj.sanya.gov.cn/gajsite/fggwxx/202510/8403307dc12d4d1ebeaddf2dd7a9fe40.shtml))。第三类附有"从事违法活动"的要件，所以单纯的爱好用途，更现实的风险落在第二类，即被投诉干扰后不整改。如果自制设备是为了出售或分发，还涉及条例第 76 条：生产、进口应取得而未取得型号核准的设备，罚款 5 万至 20 万元。泉州就有一家企业因生产五台未核准对讲机被罚 5 万元 ([福建省工信厅以案释法](http://gxt.fujian.gov.cn/zwgk/ztjj/wxdgl/gzdt/202411/t20241107_6563059.htm))。

上海的执法态度也在收紧。上海市无线电管理部门在 2025 年春节和两会期间、以及 4 月的工作会议上，都表示要严查非法用频和擅自设台 ([上海市经信委 2025-01-21 通知](https://www.sheitc.sh.gov.cn/gg/20250121/4d96193f167d4da58d6446a2963987e9.html); [2025 上海市无线电管理工作会议](https://www.sheitc.sh.gov.cn/zxxx/20250410/05eed1748feb4b73a0a52ff34c9d26f4.html))。同年 6 月出台的干扰投诉规程，只受理持有有效频率执照或台站执照者的投诉 ([上海市经信委干扰投诉通知](https://www.sheitc.sh.gov.cn/cyfz/20250617/a2807eeb96f24a0386f014f90ddcb57e.html))，所以 LoRa mesh 用户受到干扰时既不受保护，也无处申诉。本研究**没有找到任何点名 LoRa、Meshtastic、MeshCore 或"无网通信"的执法案例或官方表态**。已公开的典型案例集中在未核准的对讲机，以及干扰 5G、航空、广播的设备。因此，现实的触发点是被持照用户投诉干扰，以及显眼的楼顶固定设施（解读）。

加密与跨境 MQTT 是另一层考量。《密码法》第 8 条允许公民使用商用密码保护非涉密信息，个人聊天加密本身并不违法 ([China Law Translate：密码法](https://www.chinalawtranslate.com/cryptography-law/))。但国家安全机关提醒，不要使用未经认证的境外加密通信工具，并通报过有人受境外指使私设电台、散布虚假信息而被抓获的案例 ([人民日报客户端](https://www.peopleapp.com/column/30050118814-500007061465))。把加密的网状网流量桥接到境外 MQTT 服务器，会在无线电问题之外再叠加一层安全敏感性（解读）。以上为信息梳理，不构成法律意见。

## 对你的计划：可以借助社群，但没有现成网络可加入

先说能不能"加入"。上海在射频层面没有可加入的网，最多只有浦东北部那一台孤立的 CLIENT；只有你恰好住在附近、并使用相同的频率和预设，才有机会听到它。真正可以借助的有四样。第一，通过 meshcn.net 的联系页申请加入 MeshCN 的微信群或 QQ 群；申请时要填所在城市，这正是打听上海同好的入口（流程未核实）。第二，每周五 20:00 经 MQTT 进行的全国点名，最近一次记录是 2026 年 2 月。第三，国内 MQTT 服务器 MESS.HOST，现状未核实。第四，MeshCN 的阳台、楼顶、山顶节点搭建指南。注意这份指南基于深圳的经验，并建议阳台和楼顶节点使用 **CLIENT_BASE** 角色而不是 ROUTER（均未核实）([MeshCN 节点搭建指南](https://meshcn.net/lora-mesh-node-deployment-balcony-rooftop-mountain/); [MeshCN CLIENT_BASE 角色](https://meshcn.net/meshtastic-client-base-role-guide/))。要和全国用户互通，设备应保持 CN 区和默认的 LongFast 主频道。

再说能不能覆盖全城。研究所用的上海经纬度框南北约 134 公里、东西约 128 公里（据经纬度推算）。中文指南给出的城市环境 LoRa 通信距离是 1–5 公里 ([17you Meshtastic 指南](https://ai.17you.com/tool/meshtastic-guide-lora-mesh-communication/))。一位国内博主的实测（所在城市不详）是：较空旷街道约 800 米，有遮挡的路径约 1 公里，借助山体绕开楼群约 2.6 公里；他还提到有群友报告过 10 公里以上 ([博客实测](https://blog.bobh0724.net/2025/08/09/exploring-meshtastic/))。哪怕高楼阳台视野更好，一个节点也只能覆盖一个片区。台湾的经验恰恰是数百个普通节点加约 4% 的 Router，共同撑起覆盖。在几乎没有其他节点的上海，一座高位 Router 主要是在向空荡的频道转发，而它恰好是整个计划里法律上最显眼、最容易被投诉的部分（解读）。

然后是带语音的 SOS。LongFast 的有效速率约 1.07 kbps，一个满载 237 字节的包空中时间约 2 秒，已经超过 52 号公告的 1 秒上限。连续语音需要接连发出多个包，在全网洪泛转发下，会把所有人共用的单一信道占满。固件确实给 CN 区标了"允许音频"，但那只是技术开关，不是法律许可 ([Meshtastic 固件 RadioInterface.cpp](https://raw.githubusercontent.com/meshtastic/firmware/master/src/mesh/RadioInterface.cpp))。什么值得买的一篇文章说得直白：mesh 设备不是对讲机的替代品，适合作为文字和位置消息的冗余通道 ([什么值得买](https://post.smzdm.com/p/awwz8p2p/))。比较现实的设计是：按下 SOS 键发送预设文字加 GPS 坐标，语音交给其他合规手段。另外，如果打算做多台送人或出售，就会碰到上面说的型号核准问题。

如果仍要在家里部署固定节点，有几种做法可以缩小与公告的差距，但**无法把聊天用途变成计量用途**，灰色地带依然存在（解读，非法律意见）。功率上，使用原装小天线、不加功放，并把发射功率调到 50 mW e.r.p. 以内；例如约 2 dBi 的天线配 17 dBm 左右的传导功率，大致正好落在上限上。时长上，控制消息长度，或改用 MediumFast 预设（满载也不超过约 0.65 秒）来守住 1 秒线；代价是与全国默认的 LongFast 不再互通。角色上，用放在室内或阳台内的 CLIENT_BASE，代替显眼的楼顶 ROUTER。此外，不要使用 433、868、915、920–925 MHz 的硬件，并谨慎对待向境外服务器桥接。

## 结论

上海的瓶颈不在硬件，也不在人：有人写固件、做模组，每周有人参加点名。真正的瓶颈是**节点密度低和法规限制两者叠加**。节点稀少，意味着第一座固定中继的价值最大；而 52 号公告的"小范围组网、50 mW、1 秒"，又恰好让这座"第一中继"成为最显眼、最站不住脚的那一个。美国或台湾那种"在高处架 Router 覆盖全城"的思路，搬到上海既缺少可以转发的对象，也缺少法律上的容身之处。更符合当地现实的路径，是在小区或楼宇尺度内做低功率、发送文字加定位的应急网，再靠线上社群把分散的上海同好串起来。

地图上的"1"衡量的是 MQTT 可见度，上海真实在空中工作的节点数仍是未知数，但弄清它的成本很低。第一，加入 MeshCN 群，直接询问上海成员。第二，用 CN 区默认 LongFast（推算约 478.875 MHz）在家监听一周；按条例第 27 条，只接收的电台不需要执照。第三，在可以访问的网络环境下查看 MESS.HOST 地图。本报告最大的几处盲区也只能通过这些本地渠道补齐：meshcn.net 原文、MESS.HOST 地图、微信群和小红书内容，以及 2026 年 4 月以后的社区动态。
