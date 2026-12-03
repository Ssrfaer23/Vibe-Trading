# Shanghai Meshtastic / MeshCore hobbyist community (as of 2026-12-03)

*Method note for the report writer: meshcn.net (the main Chinese community site), personal blogs (blog.lyc8503.net, blog.bobh0724.net), Reddit and its mirrors, and web.archive.org could NOT be fetched directly from this research environment (DNS/proxy blocks). Everything attributed to meshcn.net below comes from search-engine snippets/summaries of those pages, not from reading full articles. Treat exact wording and numbers as "as reported in snippets". Recency tags: [date] = publication date shown or reported; [undated] = no date seen.*

## 1. Are there named Shanghai Meshtastic/MeshCore communities or groups? Names, sizes, organizers?

### Takeaway
No separate Shanghai-only Meshtastic or MeshCore group was found in any public source. Shanghai hobbyists take part in the national **MeshCN (Meshtastic 中国社区)** community: its WeChat groups (group 1 full at 500, overflow into group 2), a QQ group, a weekly Friday roll call, and the meshcn.net blog. Several named Shanghai members show up there as developers and roll-call participants. MeshCN has listed Shanghai as a "hot city" since 2024.

### Cited Findings
- **MeshCN = national umbrella community.** The community website repo calls itself "Meshtastic 中国社区". It was archived (read-only) on 2024-12-04 and moved to the GitHub org `chinamesh` (repo `chinamesh/meshtastic-china-www`). Its only listed contact channel is GitHub Issues. [archived 2024-12-04] — [GitHub hayschan/meshtastic-cn-website](https://github.com/hayschan/meshtastic-cn-website)
- One search summary says MeshCN was founded on **2024-11-25** and aims to build a solar-powered Meshtastic network on **470–510 MHz**. I could not confirm the founding date on a primary page. — [keepteen blog "Chinese Meshtastic Community"](https://www.keepteen.com/blog-Solar-Lora-12710/Chinese-Meshtastic-Community-11929429.html) (via search summary; unverified)
- The `chinamesh` GitHub org shows 11 repos, mostly forks of Meshtastic firmware, apps, web flasher and API. The most recent updates are Mar 21–22, 2026, and an original `MeshCN-Variant` template is dated Feb 21, 2026. The website repo `chinamesh/meshtastic-china-www` now returns 404, so it may be private or removed. The org has no public members. [snapshot fetched 2026-12-03] — [GitHub chinamesh](https://github.com/chinamesh)
- **QQ group:** "Meshtastic 中国 MeshCN QQ 交流群", **group number 872140043**, about **80 people** per the contact page. [page undated; search engine described it as roughly 1.5 years old, i.e. circa mid-2025] — [meshcn.net 联系我们](https://meshcn.net/contact/index.html)
- **WeChat groups:** "微信 1 群已满（500人），新朋友将被邀请加入 2 群". New members apply by email (contact [at] meshcn.net) with their WeChat ID, **city** and device. [same page, circa mid-2025] — [meshcn.net 联系我们](https://meshcn.net/contact/index.html)
- **Telegram/Discord:** No MeshCN Telegram or Discord channel was found in search results. — (negative finding; see Gaps)
- **Size over time (national, not Shanghai-only):**
  - 2024 annual review: the community grew "从 70 人飞速增长到 140+". 广州、深圳、杭州、**上海** "依旧是热点城市", with 武汉 a rising city. [2024-12-31] — [meshcn.net 2024 年度回顾](https://meshcn.net/announcement-2024-last-day-annual/)
  - A 2025 article: the MeshCN WeChat group "最近成员数已经突破了 460 人", but spread across cities that is "平均下来还不到 20 个节点，很多城市甚至是个位数". [2025, exact date not seen] — snippet surfaced alongside [meshcn.net 2024 年度回顾](https://meshcn.net/announcement-2024-last-day-annual/) / [meshcn.net 公告](https://meshcn.net/announcement-migration-new-domain-meshcn-net/) (exact article not isolated)
  - MeshCN describes itself as the largest Chinese-language Meshtastic group, with **670+ members** (English HK/Macau intro page also cites 670+ active users, ~5 active in Hong Kong). [undated, likely 2025–2026] — [meshcn.net HK/Macau page](https://meshcn.net/meshtastic-hongkong-macau-community/); [meshcn.net MeshCore 入门](https://meshcn.net/meshcore-as-an-incompatible-alternative-to-meshtastic-how-to-set-it-up-for-messaging/)
  - An early announcement gave city headcounts of Shenzhen >12, Hangzhou >12 and Guangzhou >8. No Shanghai count was given in that snippet. [early 2024–25] — [meshcn.net 本周趣闻 (~70 人)](https://meshcn.net/announcement-ebyte-out-stock-70-people-community/)
- **Organizers (public handles only):** GitHub user `hayschan` owns the original site repo. "HAYS-MQTTastic (HAYM)" ran the 2026-01-30 Friday roll call as net controller (主控). A LinkedIn post about the Seeed workshop says "Hays Chan" helped grow MeshCN. [2024–2026] — [GitHub hayschan](https://github.com/hayschan/meshtastic-cn-website); [meshcn.net 2026-01-30 点名](https://meshcn.net/2026-01-30-weekly-friday-meshcn-meshtastic-roll-call-check-in/); [LinkedIn post (Seeed workshop)](https://cn.linkedin.com/in/aoxuan-guo)
- **Named Shanghai members (public community handles as printed on meshcn.net):**
  - **"上海-农药" (also "csrutil")** developed CJK (Chinese) character display for Meshtastic firmware. Supported devices include Heltec V3, Heltec T114, GAT562 series and Seeed Wio Tracker L1, with separate Simplified and Traditional builds. The same person built a **MeshCore predictive pinyin input** (联想输入) for nRF52 devices. [CJK article ≈ 2025-09/10, date not confirmed; pinyin article undated] — [meshcn.net CJK 适配](https://meshcn.net/meshtastic-cjk-display-breakthrough/); [meshcn.net MeshCore 联想输入](https://meshcn.net/predictive-pinyin-input-experience/)
  - **"Mario" ("来自上海的群友")** shared a tiny "pocket" Meshtastic PCB inspired by the FakeTec / nRF52 Pro Micro design, with Gerber files for the community. [2025-04-26] — [meshcn.net Mario 口袋版节点](https://meshcn.net/pocket-sized-meshtastic-node-by-mario/)
  - **"上海-cx"** did the first field comparison of a community-designed 470/480 MHz CAP module for the M5Stack Cardputer ADV against the stock 868 MHz module running CN470 parameters. [March 2026] — [meshcn.net ADV 470 实测](https://meshcn.net/adv-cap-lora-480mhz-cn470-first-field-reports/)
  - In the 2026-01-30 Friday roll call, **"上海 Sickle"** checked in on a **Femtofox** and **"上海闵行 C9F0"** on an **(M5Stack Cardputer) ADV**. [2026-01-30] — [meshcn.net 2026-01-30 点名](https://meshcn.net/2026-01-30-weekly-friday-meshcn-meshtastic-roll-call-check-in/)
- **MeshCore:** No Shanghai MeshCore group was found. The global MeshCore channels are the official Discord (about 6,300+ members per LetsMesh), Reddit and a community-list wiki, and no Shanghai entry was visible. [2025–2026] — [LetsMesh Forum: Other MeshCore Communities](https://forum.letsmesh.net/t/other-meshcore-communities/15); [meshcore.io](https://meshcore.io/)

### Inferences
- The "Shanghai community" is in practice a cluster of Shanghai-based members inside the national MeshCN WeChat/QQ groups, not a standalone local organization. Shanghai members punch above their weight in development: CJK firmware, pinyin input, PCB design and 470 MHz module testing.
- MeshCN's application form asks for the applicant's city. That suggests the organizers track members by city, and city sub-groups may exist inside WeChat, but no public evidence of a "上海群" was found.
- The national group was roughly 140 at end-2024, 460+ in 2025 and 670+ later. If Shanghai is one of 4–5 hot cities, it may have a few dozen members, but this is speculative and has no Shanghai-specific number behind it.

### Gaps
- No public Shanghai-only WeChat, QQ, Telegram or Discord group name or member count was found. Whether MeshCN has a Shanghai sub-group could not be verified.
- The current (late-2026) MeshCN WeChat/QQ member counts are unknown. The contact page figures (QQ ~80, WeChat 1 = 500) are circa mid-2025.
- meshcn.net pages could not be fetched in full, so the complete Shanghai roster in roll-call posts may hold more Shanghai call-signs than the two seen in snippets.
- Reddit could not be searched or fetched: the search tool blocks reddit.com and the mirrors would not resolve. A search summary mentioned an r/meshtastic post about a Shanghai/Suzhou member adding CJK OLED support, but I could not verify it or date it.

## 2. What posts/videos exist about building Meshtastic nodes in Shanghai? Ranges, rooftop/balcony routers, districts?

### Takeaway
Public Shanghai-specific build or range content is thin. The main items are MeshCN blog posts about Shanghai members' hardware and firmware work, plus the indoor RSSI test by 上海-cx. No Bilibili, 知乎, 小红书, V2EX, 恩山, CSDN or Discourse post was found that reports Shanghai outdoor ranges or Shanghai rooftop/balcony routers. The only district named in any source is **闵行 (Minhang)**, from a roll-call check-in.

### Cited Findings
- **ADV 470 module test by 上海-cx:** the sender was an M5Stack Cardputer ADV and the receiver a Heltec LoRa32 V3, both on CN470. At very close range the 470 module read RSSI **-10 dBm**, SNR 7.00 dB, against **-79 dBm**, SNR 6.00 dB for the stock module. At about 5 m with furniture in between, the stock module read -80 dBm / 5.50 dB and the 470 module -30 dBm / 6.25 dB. The stock ADV module is designed for 868 MHz, so the gap mostly reflects a band mismatch. Small sample, indoors, no outdoor range data. [March 2026] — [meshcn.net ADV 470 实测](https://meshcn.net/adv-cap-lora-480mhz-cn470-first-field-reports/); background: [meshcn.net 480MHz CAP 模组](https://meshcn.net/adv-cap-lora-480mhz-cn470/)
- **Mario's pocket node** is a hardware design post with no range data reported in the snippets. [2025-04-26] — [meshcn.net Mario](https://meshcn.net/pocket-sized-meshtastic-node-by-mario/)
- **CJK firmware by 上海-农药** is a firmware post, not a range report. [≈2025] — [meshcn.net CJK](https://meshcn.net/meshtastic-cjk-display-breakthrough/)
- **District evidence:** a "上海闵行 C9F0" check-in with an ADV device. [2026-01-30] — [meshcn.net 2026-01-30 点名](https://meshcn.net/2026-01-30-weekly-friday-meshcn-meshtastic-roll-call-check-in/)
- **MeshCN rooftop/balcony guide:** it covers balcony, rooftop and mountain node builds, but per the search summary it is based on **Shenzhen** experience, not Shanghai. A separate guide recommends the **CLIENT_BASE** role for balcony and rooftop nodes. [2025–2026, undated] — [meshcn.net 阳台、楼顶、山林 节点指南](https://meshcn.net/lora-mesh-node-deployment-balcony-rooftop-mountain/); [meshcn.net CLIENT_BASE](https://meshcn.net/meshtastic-client-base-role-guide/)
- **Generic Chinese urban range data (city not confirmed as Shanghai):** one blogger measured about 800 m (V2 hardware) on a fairly clear street, about 1 km (V3) on an obstructed path, and about 2.6 km by using a hill to get around buildings. The same blogger said domestic group members have reached more than 10 km. [2025-08-09] — [blog.bobh0724.net](https://blog.bobh0724.net/2025/08/09/exploring-meshtastic/) (via search snippet; city unknown)
- A school-campus Meshtastic networking write-up exists, but its city was not verifiable. [undated] — [blog.lyc8503.net](https://blog.lyc8503.net/post/meshtastic-networking/) (could not fetch)
- **Bilibili:** searches turned up only generic Meshtastic tutorials (for example a 芸庭樹工作室 ESP32 GPS-tracker series) and Shanghai **amateur-radio** videos: "上海10频道直频点名" and "原来上海还是有『模拟中继』的嘛". The latter two are analog ham radio, not LoRa or Meshtastic. — [Bilibili BV1L7421f7JM](https://www.bilibili.com/video/BV1L7421f7JM/); [Bilibili BV1AX4y137hP (ham roll call)](https://www.bilibili.com/video/BV1AX4y137hP/); [Bilibili BV1py4y187Wa (ham repeater)](https://www.bilibili.com/video/BV1py4y187Wa/)
- **知乎** has general Meshtastic explainers that mention the domestic 470–510 MHz band, with nothing Shanghai-specific. — [知乎 专栏 1903469577444239060](https://zhuanlan.zhihu.com/p/1903469577444239060)
- **V2EX:** no Meshtastic + Shanghai thread was found. — (negative finding; search results were unrelated V2EX Shanghai threads)

### Inferences
- Shanghai users' public footprint is mostly developer work and indoor testing, with no published outdoor range reports. This fits a dense high-rise city where hobbyists probably work at home and bridge to other cities via MQTT rather than build long RF links.
- The lack of Shanghai-specific Bilibili, 小红书 or 知乎 content in search results may partly reflect search-engine coverage. 小红书 and 抖音 are poorly indexed by Western search engines.

### Gaps
- No Shanghai-specific Bilibili, 小红书, 抖音, 微信公众号, CSDN, 恩山, 少数派, 什么值得买 or Meshtastic Discourse post was found. Sogou WeChat search and in-app 小红书/抖音 search were not reachable.
- No Shanghai outdoor range figures (for example Pudong to Puxi, or rooftop to rooftop) were found.
- Districts other than Minhang are not evidenced.

## 3. Which frequency band / region, preset and channel settings do Shanghai users use?

### Takeaway
Shanghai users follow the national MeshCN convention: Meshtastic region **CN (470–510 MHz)**, default **LongFast** preset, primary channel "LongFast" with the default key **AQ==**. MeshCN still recommends LongFast for China because nodes are sparse. For MeshCore, MeshCN recommends **495.200 MHz / BW 125 kHz / SF 9**. Shanghai members actively work on 470 MHz hardware, for example the ADV 470/480 MHz module.

### Cited Findings
- MeshCN getting-started guide: if you are in China, set the region to **CN (470–510 MHz)**. The default channel is "**LongFast**" with key **AQ==**. [undated, 2025] — [meshcn.net 入门指南](https://meshcn.net/introduction/); [meshcn.net Heltec Wireless Tracker 评测 (CN470 setting path)](https://meshcn.net/best-lora-device-for-beginners-heltec-wireless-tracker-review/)
- MeshCN batch-config example uses region CN and modem preset LONG_FAST. [2025] — [meshcn.net 批量配置](https://meshcn.net/batch-configuring-meshtastic-nodes/)
- MeshCN translated the Meshtastic blog post on moving off LongFast for large meshes (MediumFast/MediumSlow). Its own conclusion is "在当前国内的网络环境下，我们依然推荐优先使用默认的 LongFast 预设", because domestic node density is still low. [July 2025] — [meshcn.net 研讨：更佳 LoRa 预设](https://meshcn.net/why-your-mesh-should-switch-from-longfast/)
- Exception: the community TinyLora module uses an LLCC68 chip that does not support LONG_FAST, so MediumSlow is recommended for it. [2025] — [meshcn.net TinyLora](https://meshcn.net/tinylora-open-source-lora-module/)
- **MeshCore in China:** MeshCN recommends 470 MHz with **495.200 MHz, BW 125 kHz, SF 9**. [undated, 2025–2026] — [meshcn.net MeshCore 入门](https://meshcn.net/meshcore-as-an-incompatible-alternative-to-meshtastic-how-to-set-it-up-for-messaging/)
- The 480 MHz CAP module for the Cardputer ADV (stock 868 MHz only) was built so ADV owners could "接入 CN470… 加入大家已经在用的 Meshtastic 和 Meshcore 网络". Shanghai member 上海-cx tested it on CN470. [March 2026] — [meshcn.net 480MHz CAP 模组](https://meshcn.net/adv-cap-lora-480mhz-cn470/); [meshcn.net ADV 470 实测](https://meshcn.net/adv-cap-lora-480mhz-cn470-first-field-reports/)
- Hardware caveat noted by MeshCN: the Heltec Mesh Node T1 supports only 863–928 MHz and is "not suitable" for the domestic 470–510 MHz band. [2025–2026] — [meshcn.net Heltec Mesh Node T1](https://meshcn.net/heltec-mesh-node-t1-introduction/)
- Third-party region table for CN: 470.0–510.0 MHz, 100% duty cycle, 19 dBm power limit. Verify against official docs. — [openelab Meshtastic guide](https://openelab.io/es/blogs/getting-started/meshtastic-guide-meshtastic-initial-configuration); official region docs: [meshtastic.org LoRa config](https://meshtastic.org/zh-TW/docs/configuration/radio/lora)
- Contrast: Hong Kong users set region **TW**, because Hong Kong does not use the mainland 470–510 MHz ISM band. — [meshcn.net HK/Macau](https://meshcn.net/meshtastic-hongkong-macau-community/)
- One personal guide says China's ISM options are "470–510 MHz or 920–925 MHz". I found no official confirmation. — [17you.com Meshtastic 指南](https://ai.17you.com/tool/meshtastic-guide-lora-mesh-communication/)

### Inferences
- Nothing suggests Shanghai deviates from CN/LongFast. Shanghai members' 470 MHz module work implies CN470 is the local norm. No source mentions anyone in Shanghai using EU_433 or 868/915.
- Because many cheap imported boards are 868/915 MHz, Shanghai newcomers who buy them may end up off-band. That is why the 470 module and CN470 guidance matter (inference from the ADV/T1 notes).

### Gaps
- No Shanghai-specific private channel name or PSK is publicly shared, and none should be expected.
- I could not confirm whether any Shanghai sub-mesh has moved to MediumFast or another preset.

## 4. Evidence of fixed Router/repeater nodes in Shanghai, an MQTT server, or offline meetups?

### Takeaway
No public evidence was found of specific fixed Router/Repeater nodes in Shanghai, and no Shanghai meetup or event was found. The community depends heavily on MQTT for cross-city traffic: the official server `mqtt.meshtastic.org` plus a domestic third-party server, **mqtt.mess.host** with map **map.mess.host**, promoted by MeshCN. The weekly national **Friday 20:00 roll call** works over MQTT-bridged LongFast, and Shanghai members join it.

### Cited Findings
- **Domestic MQTT server:** MeshCN promotes **MESS.HOST** (`mqtt.mess.host`), a third-party China-optimized Meshtastic MQTT server maintained by a community member, with an AMap-based map at `map.mess.host`. Users switch from `mqtt.meshtastic.org` to `mqtt.mess.host` and keep the other credentials. If the map will not load, the article suggests DNS 119.29.29.29 or 223.5.5.5. [≈January 2025; current operating status unverified] — [meshcn.net 国内第三方 MQTT 服务器](https://meshcn.net/how-to-connect-to-messhost-third-party-china-mqtt-server/); [meshcn.net 如何设置 MQTT](https://meshcn.net/how-to-connect-meshtastic-mqtt/)
- MeshCN also has a quick guide for connecting to the **official** Meshtastic MQTT server: enable Uplink, Downlink and Position on channel 0 LongFast. [2025] — [meshcn.net 精简版 MQTT 官方服务器](https://meshcn.net/short-tutorial-mqtt-android/)
- **Weekly Friday roll call (周五点名):** every Friday at **20:00**, a net controller (主控/网控台) calls the roll. Participants send "地名 呼号/昵称 设备XXX 上台签到！" on 0 LongFast, with Uplink and Downlink enabled so messages cross MQTT. On 2026-01-30 the controller was HAYS-MQTTastic (HAYM), and **24 stations** checked in from Beijing, **Shanghai**, Hong Kong and South China, including 上海 Sickle (Femtofox) and 上海闵行 C9F0 (ADV). A 2026-02-13 (Chinese New Year) roll-call record also exists. [2026-01-30; 2026-02-13] — [meshcn.net 2026-01-30 点名](https://meshcn.net/2026-01-30-weekly-friday-meshcn-meshtastic-roll-call-check-in/); [meshcn.net Role 选择指南 (nav shows 2026-02-13 签到记录)](https://meshcn.net/choosing-the-right-device-role/)
- MeshCN publishes a tutorial on **MeshMonitor** (a Docker dashboard for watching a whole mesh). It is not Shanghai-specific. [undated] — [meshcn.net MeshMonitor](https://meshcn.net/meshmonitor-docker-tutorial/)
- **Meetups:** the first official "Meshtastic x Seeed" workshop in China ran in June 2025, held per a LinkedIn post in **Shenzhen**, not Shanghai. It was promoted by Chaihuo Makerspace as "Meshtastic 中国首场实战 Workshop". [June 2025] — [Seeed blog](https://www.seeedstudio.com/blog/2025/06/18/meshtastic-x-seeed-official-workshop-in-china-hands-on-mesh-real-connections/); [柴火创客 活动](https://www.chaihuo.org/activity/poster?id=550); [LinkedIn post](https://cn.linkedin.com/in/aoxuan-guo)
- Searches for Shanghai meetups returned only Taipei events (FabLab Taipei, Accupass) and generic Shanghai event platforms. — [Accupass Taipei Meshtastic](https://www.accupass.com/event/2508021401531334107470)
- **Router/repeater nodes:** no Shanghai rooftop Router, Repeater or solar node was identified in any source. The MeshCN rooftop/balcony deployment guide draws on Shenzhen. — [meshcn.net 节点搭建指南](https://meshcn.net/lora-mesh-node-deployment-balcony-rooftop-mountain/)

### Inferences
- Shanghai participation in national activities likely runs mostly through MQTT (a Shanghai node uplinks LongFast traffic to the server) rather than RF links to other cities, since a 24-station roll call spanning Beijing to Hong Kong is only possible via MQTT. Whether Shanghai participants were on RF locally as well is unknown.
- A national average of "<20 nodes per city" (2025) suggests Shanghai's local RF mesh, if one exists, is sparse.

### Gaps
- No node-map snapshot for Shanghai was obtained. meshmap.net, Liam Cottle's map and map.mess.host were not queried here; another researcher covers node maps in `node_maps.md`.
- No Shanghai offline meetup, workshop or maker-space event (for example at a Shanghai FabLab or 新车间) was found.
- The current operating status of mqtt.mess.host in late 2026 is unverified.

## 5. How active is the community (post frequency, recency)?

### Takeaway
The national MeshCN community was clearly active through at least **March 2026**: frequent blog posts, weekly roll calls in January and February 2026, and GitHub fork updates in March 2026. Shanghai members appear regularly in that activity. I found **no indexed evidence of activity after about March 2026**. That may reflect search-index lag or blocked access to meshcn.net rather than a real decline, and it cannot be resolved from here.

### Cited Findings
- Search-indexed meshcn.net monthly archives run from 2024/11 through 2025 (e.g. 2025/01, 02, 05, 06, 07, 09, 10) and **2026/03**. The latest dated post seen is a TinyLora V3 solar build on **2026-03-28**. March 2026 posts also include the ADV 480 MHz module (with 上海-cx's tests), Sakura-Pi "Pocket Namiji" going open-source on 2026-02-05 (supporting Meshtastic and MeshCore), and a piece on communities moving from Meshtastic to MeshCore. — [meshcn.net 归档 2026/3](https://meshcn.net/archives/2026/03/); [meshcn.net 归档](https://meshcn.net/archives/)
- Weekly roll-call records were published for 2026-01-30 (24 check-ins) and 2026-02-13. — [meshcn.net 2026-01-30](https://meshcn.net/2026-01-30-weekly-friday-meshcn-meshtastic-roll-call-check-in/)
- The `chinamesh` GitHub org's latest repo updates are 2026-03-21/22, and `MeshCN-Variant` is dated 2026-02-21. Nothing later was visible as of 2026-12-03. — [GitHub chinamesh](https://github.com/chinamesh)
- Shanghai-member activity timeline: Mario PCB (2025-04-26), then 上海-农药 CJK firmware (≈2025) and MeshCore pinyin input (undated), then roll-call check-ins (2026-01-30), then 上海-cx 470 module test (March 2026). — sources as in Q1/Q2
- Growth trajectory (national): 70 to 140+ during 2024, WeChat 460+ in 2025, 670+ members later. — [meshcn.net 2024 年度回顾](https://meshcn.net/announcement-2024-last-day-annual/); [meshcn.net HK/Macau](https://meshcn.net/meshtastic-hongkong-macau-community/)
- MeshCN covers MeshCore alongside Meshtastic. It reports overseas communities (Boston, SoCal, PNW) moving to MeshCore but gives no evidence of a Chinese or Shanghai migration. — [meshcn.net MeshCore 入门](https://meshcn.net/meshcore-as-an-incompatible-alternative-to-meshtastic-how-to-set-it-up-for-messaging/)

### Inferences
- From late 2024 to Q1 2026, Shanghai was one of the more active cities in MeshCN, especially for firmware, input-method and hardware development.
- The absence of any indexed April–November 2026 content means "current activity as of late 2026" is **unconfirmed**. The report should say that activity is evidenced through about March 2026 and is unverified after that.

### Gaps
- meshcn.net archives for 2026/04–2026/11 and any 2025 annual review could not be retrieved or found.
- No real-time signal was available (WeChat/QQ chat volume, node counts on maps for Shanghai in late 2026).
- Reddit r/meshtastic, the Meshtastic Discourse, 小红书 and 抖音 could not be checked directly for late-2026 Shanghai posts.
