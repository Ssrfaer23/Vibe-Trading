# Meshtastic/MeshCore communities in mainland China outside Shanghai (Beijing, Shenzhen, Hangzhou, Guangzhou and nationwide): a comparison baseline

> How these notes were gathered (2026-12-03): every WebFetch in this session failed with a DNS/allowlist error. That included meshcn.net, meshtastic.org, blog.csdn.net and www.cnblogs.com. So the findings below come from **search-engine result summaries and snippets of the cited pages**. None of the pages were read in full. Treat the figures as "as reported in the page snippet". Re-verify them on the live page before quoting them in a final report. Dates are given where the snippet or URL shows one. "~N days ago" means the age the search engine reported, converted to an approximate calendar date counted back from 2026-12-03.

## 1. Which nationwide Chinese Meshtastic/MeshCore communities exist (groups, sites, vendors), and how big are they?

### Takeaway
The single identifiable nationwide hub is **MeshCN, the "Meshtastic 中国社区" (meshcn.net)**. It is listed on Meshtastic's official Local Groups page and runs a QQ group, a WeChat group and a blog/tutorial site. It also hosts a community MQTT server (MESS.HOST) and covers both Meshtastic and MeshCore. Every public size figure is small: a WeChat group of 40 to 70+ members (2024), a QQ group of about 80 (around mid-2025), and an English-language report of fewer than 100 Chinese users (around mid-2025). The Shenzhen-based vendors Seeed and M5Stack are the most visible corporate sponsors of community activity.

### Cited Findings
**MeshCN / Meshtastic 中国社区 (the nationwide hub)**
- Meshtastic's official "Local Groups" page lists one China entry: "China: Meshtastic 中国社区". — [Meshtastic Local Groups](https://meshtastic.org/docs/community/local-groups/)
- MeshCN's site is meshcn.net, with the tagline "MeshCN - Meshtastic 中国社区". An announcement titled "【公告】Meshtastic 中国社区正式成立" marks its formal founding and move to the meshcn.net domain. The URL slug is `announcement-migration-new-domain-meshcn-net`; an archive page for 2024/11 exists, so the founding is probably late 2024, but the exact date was not visible. — [MeshCN founding announcement](https://meshcn.net/announcement-migration-new-domain-meshcn-net/); [MeshCN archive 2024/11](https://meshcn.net/archives/2024/11/page/2/)
- According to a search summary of the founding announcement, the community had "突破 40 人" (passed 40 members). It said China's Meshtastic network was growing quickly, with the most users in **杭州、广州和深圳** (Hangzhou, Guangzhou, Shenzhen). — [MeshCN founding announcement](https://meshcn.net/announcement-migration-new-domain-meshcn-net/)
- A later weekly-news post, "Meshtastic 中国社区本周趣闻：厂家求饶？", reported that the WeChat group had passed **70 people** (the group size had doubled). It said Shenzhen and Hangzhou users had **each passed 12**. The URL slug `announcement-ebyte-out-stock-70-people-community` suggests the "vendor begging for mercy" joke refers to Ebyte (亿佰特) modules selling out. The post is probably from late 2024. — [MeshCN weekly post](https://meshcn.net/announcement-ebyte-out-stock-70-people-community/)
- MeshCN's contact page lists a **QQ group (群号 872140043), described as about 80 members**, plus a WeChat group that you apply to join by email. The search engine showed the page as last updated "约 493 天前", i.e. around late July 2025. — [MeshCN contact](https://meshcn.net/contact/index.html)
- MeshCN's "About" and "join" pages describe it as an open community exploring self-organizing networks built on low-power radio. They welcome **both Meshtastic and MeshCore** enthusiasts in China. The join page walks through getting a device, choosing power, installing the app, configuring the device, and joining or creating a network. — [MeshCN About](https://meshcn.net/about/index.html); [欢迎加入 MeshCN 中国社区](https://meshcn.net/intro-meshtastic-china/)
- MeshCN's 2024 year-end review ("2024 的 Meshtastic 中国社区：搞笑、有料、充满创意", probably dated 2024-12-31 from its slug `announcement-2024-last-day-annual`) named **广州、深圳、杭州、上海** (Guangzhou, Shenzhen, Hangzhou, Shanghai) as the hot cities, with user numbers still rising. — [MeshCN 2024 annual review](https://meshcn.net/announcement-2024-last-day-annual/)
- MeshCN's tools page lists node maps such as meshmap.net, which plots nodes that report positions through the official Meshtastic MQTT broker. It also lists **MESS.HOST, a community-maintained domestic MQTT server** whose mainland map uses 高德 (Amap) tiles. A separate tutorial covers connecting to it when the official MQTT server drops. — [Meshtastic 常用工具](https://meshcn.net/common-tools/); [国内第三方 MQTT 服务器](https://meshcn.net/how-to-connect-to-messhost-third-party-china-mqtt-server/)
- MeshCN posts technical content: MeshSense desktop client guides, a MeshMonitor Docker dashboard tutorial, custom Android map tiles, a role guide (CLIENT/ROUTER/REPEATER), and a DIY nRF52840+SX1262 node said to cost about ¥35 ("T114 杀手？焊武帝 35 块 DIY nRF52 Meshtastic 节点"). — [MeshMonitor tutorial](https://meshcn.net/meshmonitor-docker-tutorial/); [角色解析](https://meshcn.net/how-to-choose-roles/); [DIY nRF52 node](https://meshcn.net/meshtastic-diy-nrf52840-lora-sx1262-setup/); [MeshSense intro](https://meshcn.net/meshtastic-desktop-client-meshsense-introduction/)

**Other channels**
- A Meshtastic Discourse thread, "Meshtastic的中文电报群", points to an older Chinese Telegram group (@Meshtastic_cn). Whether it is still active is unknown. — [Meshtastic Discourse t/3195](https://meshtastic.discourse.group/t/meshtastic/3195)
- An English blog post titled "Chinese Meshtastic Community", about 500 days old (so around mid/late July 2025), said Chinese users then numbered **under 100**. It suggested new users temporarily turn on MQTT so they get replies sooner. — [keepteen.com "Chinese Meshtastic Community"](https://www.keepteen.com/blog-Solar-Lora/Chinese-Meshtastic-Community-11929429.html)
- On V2EX, a 2023 thread ("如果有一天没有网络信号了怎么办？") mentioned Meshtastic. Users said devices cost "一两百" RMB on Taobao and are easy to learn. One user said off-grid messaging "很好玩，但是没啥人玩" (fun, but hardly anyone plays) and that you need people to play with. — [V2EX t/999854](https://v2ex.com/t/999854)

**Chinese vendors and their community role**
- **Seeed Studio (Shenzhen)**, together with Meshtastic, held "China's inaugural official Meshtastic Workshop" at Chaihuo Makerspace (柴火创客空间) in Shenzhen on **2025-06-14**, with **50+ attendees**. — [Seeed blog, 2025-06-18](https://www.seeedstudio.com/blog/2025/06/18/meshtastic-x-seeed-official-workshop-in-china-hands-on-mesh-real-connections/); [柴火创客 event poster "Meshtastic 中国首场实战 Workshop"](https://www.chaihuo.org/activity/poster?id=550)
- Seeed also ran the "Meshtastic Device Design Challenge" (2025, built around the Wio Tracker L1). It offered travel support to Maker Faire Shenzhen 2025 (Nov 15–16), where winners would be shown. — [Hackster contest page](https://www.hackster.io/contests/SeeedMeshtasticDeviceDesign2025)
- Seeed's wiki has Chinese-language Meshtastic node-map tutorials. — [Seeed wiki CN node map (ESP32-S3)](https://wiki.seeedstudio.com/cn/meshtastic_node_map_esp32s3/); [Seeed wiki CN node map (L1)](https://wiki.seeedstudio.com/cn/meshtastic_node_map_l1/)
- **M5Stack (Shenzhen)** publishes a Chinese Meshtastic getting-started guide. A Smzdm (什么值得买) article mentions the M5Stack Cardputer Mesh Kit, which ships with Meshtastic firmware and works out of the box. — [M5Stack docs zh_CN](https://docs.m5stack.com/zh_CN/guide/lora/meshtastic/start); [什么值得买 article](https://post.smzdm.com/p/awwz8p2p/)
- A CSDN repost titled "抢先体验：第一款国内 LoRa 主流频段的开箱即用 Meshtastic 手持设备" ("first out-of-the-box Meshtastic handheld for the mainstream domestic LoRa band") shows a CN-band handheld being marketed. The CSDN article ID suggests around April 2025. The vendor was not visible in the snippet. — [CSDN 147565985](https://blog.csdn.net/quhyhao/article/details/147565985)
- A cnblogs post promotes a "MeshCN 太阳能 Mesh 网络" built on SX1262 ("无网无电也能畅联", i.e. works with no network and no mains power). This looks like a solar node product or build marketed under the MeshCN name; the details could not be read. — [cnblogs dnsj-liu 19032239](https://www.cnblogs.com/dnsj-liu/p/19032239)
- Ebyte (亿佰特, a LoRa module maker) publishes a 433/470/915 MHz band-selection guide for domestic use. — [Ebyte news 4898](https://www.ebyte.com/news/4898.html)

### Inferences
- The mainland community looks **centralized in one volunteer hub (MeshCN)** with membership in the tens to low hundreds as of 2024–mid-2025. That is orders of magnitude smaller than Taiwan: Taiwan's RTI broadcaster reported about 20,000 participants ([RTI](https://rti.org.tw/news?pid=212793&uid=3)). Shanghai should therefore be compared against a baseline of "dozens of active users per city", not hundreds.
- LILYGO, Heltec and RAK did not show up as community sponsors in China. Seeed (workshop, Maker Faire activity, design contest) and M5Stack (CN docs, kits) are the visible vendor-side community builders, and Seeed's activity is centered on Shenzhen.
- The size figures are probably stale by 2026-12-03. No 2026 figure was found.

### Gaps
- No 2026 membership counts were found for MeshCN's QQ or WeChat groups. The QQ number and "~80 members" come from a page roughly 16 months old.
- No Chinese GitHub organization or Chinese firmware fork was found in the available results.
- No Discord or Telegram size figures were found. Whether the Telegram group is still active is unknown.
- Bilibili, Xiaohongshu and WeChat official-account content could not be reached or surfaced. The Smzdm article title cites a video with "播放破万、收藏破400" (10k+ views, 400+ saves), but the platform and date were not visible.

## 2. City by city (Beijing, Shenzhen, Hangzhou, Guangzhou, others): fixed router/relay infrastructure, ranges, node counts

### Takeaway
The best-documented regional mesh is a **pure-LoRa (no MQTT/Internet) network in the Greater Bay Area**, linking nodes in Shenzhen, Guangzhou, Zhongshan and Dongguan. MeshCN calls it its most complete model network. Shenzhen and Hangzhou had the most users in 2024, with 12+ each. **No evidence was found** of named mountain or rooftop router sites (Wutongshan 梧桐山, the Western Hills/Fragrant Hills 西山/香山, or Hangzhou's hills), of Beijing-specific activity, or of published node counts or record ranges for any mainland city.

### Cited Findings
- **Greater Bay Area (Shenzhen/Guangzhou/Zhongshan/Dongguan):** MeshCN's MeshMonitor tutorial describes a **pure LoRa network of nodes in Shenzhen, Guangzhou, Zhongshan, Dongguan and other GBA cities that does not depend on MQTT or the Internet**, calling it "MeshCN 目前最完善的样板网" (MeshCN's most complete model network). It was a member-contributed post; publication date not visible. — [MeshCN MeshMonitor tutorial](https://meshcn.net/meshmonitor-docker-tutorial/)
- **Shenzhen and Hangzhou:** In the post where the WeChat group passed 70, Shenzhen and Hangzhou users had each passed 12 (probably late 2024). — [MeshCN weekly post](https://meshcn.net/announcement-ebyte-out-stock-70-people-community/)
- **Hangzhou, Guangzhou, Shenzhen** were named as the cities with the most users in the founding announcement. **Guangzhou, Shenzhen, Hangzhou and Shanghai** were named as the 2024 hot cities. — [MeshCN founding announcement](https://meshcn.net/announcement-migration-new-domain-meshcn-net/); [MeshCN 2024 review](https://meshcn.net/announcement-2024-last-day-annual/)
- **Shenzhen (events):** the Seeed/Meshtastic workshop at Chaihuo (2025-06-14, 50+ attendees). At Maker Faire Shenzhen 2025 (Nov 15–16) there was a workshop, "The Radio Game using Meshtastic", where teams talked over supplied Meshtastic radios to solve clues around the fair. — [Seeed blog](https://www.seeedstudio.com/blog/2025/06/18/meshtastic-x-seeed-official-workshop-in-china-hands-on-mesh-real-connections/); [Electromaker: Highlights from Maker Faire Shenzhen 2025](https://www.electromaker.io/blog/article/highlights-from-maker-faire-shenzhen-2025); [Make: preview of MFS 2025](https://makezine.com/article/maker-news/maker-faire/its-nearly-time-for-maker-faire-shenzhen-2025/)
- **Shenzhen, Wutongshan (梧桐山):** a targeted search found no evidence of a Meshtastic or MeshCore node on Wutongshan. — (negative result; search "Meshtastic 深圳 节点 梧桐山", 2026-12-03)
- **Beijing:** targeted searches (Chinese and V2EX) found **no Beijing-specific Meshtastic group, node map or relay-site report**. The only V2EX hits were generic discussion: a 2023 user said that in a big city one device per block could cover the whole city. — [V2EX t/999854](https://v2ex.com/t/999854)
- **Nanjing (other):** a personal blog post, "自己在家开运营商 Part.Ex - 在学校进行 Meshtastic LoRa 组网" ("running my own carrier at home, extra: Meshtastic LoRa networking at school"), documents a campus mesh experiment in which one node acted as a relay for another while the author walked around campus testing. The search summary called it a Nanjing University campus build, but this was not verified. — [blog.lyc8503.net](https://blog.lyc8503.net/post/meshtastic-networking/)
- **General siting advice in Chinese guides:** MeshCN's getting-started guide recommends putting nodes on high-rise rooftops or mountain summits and keeping nodes on 24/7 so relay chains don't break. Its role guide says ROUTER/REPEATER roles are usually placed on hilltops or tall buildings. — [MeshCN 入门指南](https://meshcn.net/introduction/); [MeshCN 角色解析](https://meshcn.net/how-to-choose-roles/)
- **Range figures in Chinese-language guides are generic, not measured in China:** e.g. "开阔地 2–15 公里，城市环境 1–5 公里" (open ground 2–15 km, urban 1–5 km). — [17you.com Meshtastic guide](https://ai.17you.com/tool/meshtastic-guide-lora-mesh-communication/)

### Inferences
- The GBA "model network" points to **at least some inter-city fixed infrastructure in the Pearl River Delta**, because linking Shenzhen, Dongguan, Guangzhou and Zhongshan without the Internet would need elevated or relay nodes. The sites, node counts and hop distances are not public in the sources found. This is an inference, not a documented fact.
- Shenzhen is the strongest comparison city: it has users, Seeed/Chaihuo events, and sits inside the GBA mesh. Hangzhou is second (user counts only). Beijing appears to be a quiet spot, or at least has no online footprint.

### Gaps
- No node counts per city, no named mountain or rooftop router sites, and no record-range claims for any mainland city were found.
- The GBA network's size, launch date and backbone sites are unknown; the MeshMonitor page could not be read in full.
- Wuhan, Chengdu and Suzhou turned up nothing in this session.
- Bilibili and Xiaohongshu field reports (where mountain-top tests would most likely appear) could not be reached.

## 3. Which bands and settings do Chinese users use, and is there a de facto national channel or preset?

### Takeaway
Community guidance nationwide is **Meshtastic region CN (470–510 MHz)**. For MeshCore, MeshCN reports a community-tested recommendation of **495.200 MHz / BW 125 kHz / SF9 / CR5**. 433 MHz is discussed as legal only for licensed amateurs (430–440 MHz amateur band). No explicit national common channel name or Meshtastic frequency slot was found. Legally, 470–510 MHz in China is a **micro-power band for civil metering** (MIIT Announcement No. 52 of 2019): 50 mW e.r.p., ≤200 kHz bandwidth, networking limited to buildings, residential compounds and villages. Meshtastic's CN region allows 19 dBm, which can exceed that limit.

### Cited Findings
- MeshCN's getting-started guide: in China, set the region to **CN (470–510 MHz)**. — [MeshCN 入门指南](https://meshcn.net/introduction/)
- Official Meshtastic LoRa docs (as summarized by search): region code CN covers 470.0–510.0 MHz, 100% duty cycle, **19 dBm** power limit. Nodes must share region and modem preset to hear each other. — [Meshtastic LoRa Configuration](https://meshtastic.org/docs/configuration/radio/lora/); [openelab guide](https://openelab.io/blogs/getting-started/meshtastic-guide-meshtastic-initial-configuration)
- **MeshCore in China:** MeshCN's MeshCore articles say MeshCore uses the same LoRa modules and that MeshCN recommends the **470 MHz band** in China. Experienced members, after tests in several places, recommend **495.200 MHz, 125 kHz bandwidth, SF9, CR5** as a balance of range and reliability. The article says the Czech community's 869.525 MHz is not the China setting. — [MeshCN "MeshCore 入门"](https://meshcn.net/meshcore-as-an-incompatible-alternative-to-meshtastic-how-to-set-it-up-for-messaging/); [MeshCN "MeshCore 是什么"](https://meshcn.net/what-is-meshcore-design-logic-and-communication-mechanism/)
- **433 MHz:** the Smzdm article says licensed HAMs have a legal 430–440 MHz band, while unlicensed users should be careful about compliance when using the 433 region setting. Its view is that mesh devices are not a substitute for walkie-talkies: they suit text and location messages as a redundancy layer. — [什么值得买 article](https://post.smzdm.com/p/awwz8p2p/)
- **Regulation (MIIT Announcement No. 52, 2019):** 470–510 MHz is allocated to micro-power devices for civil metering; it is not an ISM band. The limits are 50 mW e.r.p. (including antenna gain; 17 dBm) and ≤200 kHz occupied bandwidth. Networking is limited to small areas such as buildings, residential compounds and villages, with single-channel transmission. Commentators in 2019–2020 argued that LoRa use of the band was a poor fit with these rules ("LoRa 终归要凉凉"). — [iotworld: 论52号公告对LoRa的影响](https://mobile.iotworld.com.cn/View.aspx/news-bc8f46776cf91520); [iotworld: 小无线管制趋严](https://mobile.iotworld.com.cn/View.aspx/news-e95a20b1d3014b58); [知乎: Lora终归是要凉凉](https://zhuanlan.zhihu.com/p/95528532); [知乎: 警惕！LoRa设备疑似违法](https://zhuanlan.zhihu.com/p/147683668)
- Ebyte's band guide warns that choosing the wrong band can cause poor performance or, worse, violate radio regulations. — [Ebyte news 4898](https://www.ebyte.com/news/4898.html)
- Some hardware ships only in 915 MHz versions, which do not suit the mainland band. — [知乎 article on Meshtastic handhelds](https://zhuanlan.zhihu.com/p/1903469577444239060)

### Inferences
- The de facto Meshtastic setup is almost certainly **CN region + the default LongFast preset on the default primary channel**, because that is what the firmware does once CN is selected. No source found states this explicitly for China, so verify it against Shanghai findings.
- Meshtastic's CN default of 19 dBm (about 79 mW, before antenna gain) is above the 50 mW e.r.p. micro-power limit. With gain antennas on rooftop or mountain routers, city-wide networking also arguably goes beyond the "buildings/compounds/villages" scope. **Fixed high-site infrastructure in China therefore sits in a regulatory grey zone.** This may help explain the low-profile community and the lack of published router sites.

### Gaps
- No explicit national common channel name, PSK convention or `frequency slot` for Meshtastic was found.
- No 2025–2026 update to the MIIT micro-power rules was surfaced. The regulatory sources are from 2019–2020.

## 4. Has MeshCore gained traction in China relative to Meshtastic?

### Takeaway
MeshCore is **present but secondary**. MeshCN publishes MeshCore explainers and a China parameter recommendation (495.2 MHz/SF9), and its About page says it welcomes MeshCore users. No evidence was found of a separate Chinese MeshCore group, a MeshCore city network, or adoption numbers.

### Cited Findings
- MeshCN posts "MeshCore 是什么？一篇读懂它的设计逻辑与通信机制" ("What is MeshCore? Its design logic and communication mechanism") and "MeshCore 入门：另一种离网消息网络的可能性" ("Getting started with MeshCore: another possibility for off-grid messaging"). The latter frames MeshCore as an incompatible alternative to Meshtastic and gives China settings (470 MHz band; 495.200 MHz/125 kHz/SF9/CR5). — [MeshCN MeshCore explainer](https://meshcn.net/what-is-meshcore-design-logic-and-communication-mechanism/); [MeshCN MeshCore 入门](https://meshcn.net/meshcore-as-an-incompatible-alternative-to-meshtastic-how-to-set-it-up-for-messaging/)
- MeshCN's About page welcomes "Meshtastic 和 MeshCore 爱好者" (Meshtastic and MeshCore enthusiasts). — [MeshCN About](https://meshcn.net/about/index.html)

### Inferences
- Because MeshCN recommends a specific MeshCore frequency (495.2 MHz) that differs from Meshtastic's CN default slot, a small MeshCore user base may be coordinating on that frequency. This is unconfirmed.

### Gaps
- No user counts, repeater counts or city deployments for MeshCore in China were found. Post dates were not visible.

## 5. Media coverage, events and incidents (including attention from authorities)

### Takeaway
The visible activity is **maker- and vendor-driven, centered on Shenzhen**: the Seeed × Meshtastic workshop (June 2025), Maker Faire Shenzhen 2025, and Seeed's design challenge. Consumer-tech coverage is light (Smzdm, Zhihu, CSDN, V2EX). **No reports of authorities' enforcement against Meshtastic/MeshCore users in mainland China** were found. Contrast this with Taiwan, where media frame Meshtastic as civil-defense resilience.

### Cited Findings
- 2025-06-14: "China's inaugural official Meshtastic Workshop", Seeed × Meshtastic, Chaihuo Makerspace, Shenzhen, 50+ attendees. — [Seeed blog](https://www.seeedstudio.com/blog/2025/06/18/meshtastic-x-seeed-official-workshop-in-china-hands-on-mesh-real-connections/); [Chaihuo poster](https://www.chaihuo.org/activity/poster?id=550); [Chaihuo past events recap, 2025-07-18](https://www.seeedstudio.com/blog/2025/07/18/chaihuo-makerspace-past-events/)
- 2025-11-15/16: Maker Faire Shenzhen 2025 included "The Radio Game using Meshtastic", where teams used supplied Meshtastic radios to solve clues around the fair. — [Electromaker](https://www.electromaker.io/blog/article/highlights-from-maker-faire-shenzhen-2025); [Make:](https://makezine.com/article/maker-news/maker-faire/its-nearly-time-for-maker-faire-shenzhen-2025/)
- 2025: Seeed's Meshtastic Device Design Challenge offered travel to Maker Faire Shenzhen 2025. — [Hackster](https://www.hackster.io/contests/SeeedMeshtasticDeviceDesign2025)
- Seeed's events page lists a Shenzhen entry for November 2026. The search results did not show whether it includes Meshtastic activity. — [Seeed Upcoming Events](https://www.seeedstudio.com/blog/upcomingevents/)
- Chinese-language media and blog coverage includes: a Smzdm feature on the "断联自救" (self-rescue when cut off) LoRa trend reaching HAMs ([什么值得买](https://post.smzdm.com/p/awwz8p2p/)); a Zhihu article on open-source Meshtastic handhelds, probably around May 2025 by article ID ([知乎](https://zhuanlan.zhihu.com/p/1903469577444239060)); CSDN posts such as "Lora meshtastic CN", around December 2024 by article ID ([CSDN 144145957](https://blog.csdn.net/weixin_52522953/article/details/144145957)); and a 17you.com "Meshtastic 完全指南" ([17you](https://ai.17you.com/tool/meshtastic-guide-lora-mesh-communication/)).
- Taiwan contrast (not mainland): Taiwan's RTI reported that about 20,000 Taiwanese have built an alternative network with Meshtastic, with civil groups appearing about two years earlier. — [RTI](https://rti.org.tw/news?pid=212793&uid=3)
- Regulatory commentary (2019–2020) warned that LoRa devices on 470 MHz may be non-compliant with micro-power rules and type approval. It was about LoRa/IoT in general, not about Meshtastic enforcement. — [知乎: 警惕！LoRa设备疑似违法](https://zhuanlan.zhihu.com/p/147683668); [iotworld](https://mobile.iotworld.com.cn/View.aspx/news-e95a20b1d3014b58)

### Inferences
- Mainland coverage frames Meshtastic as a **maker/outdoor/emergency-redundancy hobby**, not civil defense. This is the opposite of Taiwan's framing and probably keeps both the community and its media profile small.

### Gaps
- No mainland news coverage by mainstream outlets was found, and no incident or enforcement reports (e.g. radio-monitoring station 无线电监测站 interventions) involving Meshtastic were found.
- Whether any 2026 events happened (e.g. Maker Faire Shenzhen 2026 Meshtastic activities) could not be confirmed.
