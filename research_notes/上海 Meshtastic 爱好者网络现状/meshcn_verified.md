# MeshCN (meshcn.net) and Meshtastic Local Groups: primary-source verification, with a Shanghai focus (checked 2026-12-03)

> **How these notes were gathered (2026-12-03, about 19:50–20:10 UTC).** Read this before using anything below.
> - **meshtastic.org was reachable** (HTTP 200). I read the Local Groups, LoRa config, region-by-country, radio-settings, MQTT module and MQTT integration pages directly. Everything tagged **[VERIFIED]** below was read in the raw HTML of those pages.
> - **meshcn.net could NOT be read.** The agent proxy now lets the connection through (CONNECT tunnel established). However, **Cloudflare's WAF on meshcn.net returns "403 – Attention Required! / Sorry, you have been blocked"** to this environment on every path tried: `/`, `/contact/index.html`, `/announcement-2024-last-day-annual/`, `/robots.txt`, `/sitemap.xml`, `/search.xml`, `/atom.xml`. It did so with a plain client and with a standard browser User-Agent, and it repeated after a delayed retry (Cloudflare edge BOS, first block at 19:53:37 GMT). `https://www.meshcn.net/` returns a 301 redirect to `https://meshcn.net/` and then the same block. I made no further attempt to get around the WAF. The WebFetch tool also kept failing with DNS `ENOTFOUND` for both `meshcn.net` and `www.meshcn.net` across three tries several minutes apart.
> - **Hosts still refused by the agent proxy (CONNECT 403). These need allowlisting:** `meshtastic-china-www.pages.dev`, `mess.host`, `map.mess.host`, `mqtt.mess.host` and `api.github.com`. A web search surfaced `meshtastic-china-www.pages.dev`, which appears to be the Cloudflare Pages deployment of the same MeshCN site; its name matches the `chinamesh/meshtastic-china-www` repo. Allowlisting meshcn.net alone will **not** help, because the block sits at Cloudflare, not at the proxy. Reading meshcn.net needs a different egress, a human with a browser, or an allowed mirror such as the pages.dev host.
> - **Consequence:** I could **not** verify any MeshCN-specific claim against a primary page: channels, member counts, the MESS.HOST hostname or status, blog posts naming Shanghai, the 2024 review, the 2026-01-30 roll call, "460 members", "<20 nodes per city", the Greater Bay Area network or the MeshCore 495.2 MHz setting. These claims keep their **"snippet-only / unverified"** status from the earlier notes. I list them below with the exact URLs to check once access works, so the report writer can see what is still unconfirmed.
> - Tags: **[VERIFIED]** means read on the primary page in this session. **[UNVERIFIED – snippet]** means it comes only from search summaries (earlier notes or this session). **[COMPUTED]** means derived by me from documented rules. Comparison with earlier notes is marked **↔ notes: CONFIRMS / CORRECTS / CONTRADICTS / STILL UNVERIFIED**.

## 1. What China, Shanghai, Hong Kong and Taiwan entries does Meshtastic's official Local Groups page list?

### Takeaway
The official page at `https://meshtastic.org/docs/community/local-groups/` lists exactly **one China entry, "Meshtastic 中国社区", linking to `https://meshcn.net`**. There is **no Shanghai entry, no Hong Kong entry and no Macau entry**. Taiwan has its own section with two links, a Facebook group and a Discord, both for "Meshtastic Taiwan Community 臺灣鏈網". [VERIFIED 2026-12-03]

### Cited Findings
- The Local Groups docs path is `/docs/community/local-groups/`. Its source file is `docs/community/local-groups.mdx` in the `meshtastic/meshtastic` GitHub repo (from the page's "Edit this page" link). The footer shows "Last updated by" a Meshtastic maintainer but **no date**. [VERIFIED] — [Meshtastic Local Groups](https://meshtastic.org/docs/community/local-groups/)
- **China section (`#china`):** a single list item, `<a href=https://meshcn.net>Meshtastic 中国社区</a>`. No other mainland link and no city-level entry. [VERIFIED] — [Meshtastic Local Groups #china](https://meshtastic.org/docs/community/local-groups/#china)
  - ↔ notes: **CONFIRMS** china_other_cities.md ("lists one China entry: 'China: Meshtastic 中国社区'"). It adds a verified detail: the link target is `https://meshcn.net` (no www).
  - ↔ This session's search-tool summary said the page "didn't include a Shanghai or China entry". That is **WRONG about China**: the entry exists. It is right only that there is no Shanghai entry.
- **No "Shanghai", "Hong Kong", "香港", "Macau" or "澳門" string appears anywhere on the page.** The country index runs "…Chile, China, Colombia…" and "…Sweden, Taiwan, Thailand…" with no HK or Macau heading. [VERIFIED, string search of the raw HTML] — [Meshtastic Local Groups](https://meshtastic.org/docs/community/local-groups/)
- **Taiwan section (`#taiwan`):** "Meshtastic Taiwan Community 臺灣鏈網 - Facebook" (`https://www.facebook.com/groups/413628121046386`) and "Meshtastic Taiwan Community 臺灣鏈網 - Discord" (`https://discord.gg/2vZkuckp8E`). [VERIFIED] — [Meshtastic Local Groups #taiwan](https://meshtastic.org/docs/community/local-groups/#taiwan)
- Other Asian entries on the page include Japan, India, Indonesia, Singapore ("Singapore LPWAN Group") and Thailand ("Meshtastic User Group Thailand", "Thai Mesh Telegram Group"). [VERIFIED] — [Meshtastic Local Groups](https://meshtastic.org/docs/community/local-groups/)
- A localized copy exists at `/zh-CN/docs/community/local-groups` (seen in search results; not fetched separately). — [Meshtastic Local Groups zh-CN](https://meshtastic.org/zh-CN/docs/community/local-groups)
- **Origin of the MeshCN website:** the original repo's README begins "⚠ 已经迁移到 repo chinamesh/meshtastic-china-www" and describes the site as "面向 Meshtastic 中国社区的官方网站", built on Next.js and Tailwind CSS and deployed via Netlify. [VERIFIED via raw.githubusercontent.com] — [hayschan/meshtastic-cn-website README](https://raw.githubusercontent.com/hayschan/meshtastic-cn-website/main/README.md)
  - ↔ notes: **CONFIRMS** the move to `chinamesh/meshtastic-china-www` in shanghai_community.md. The README does not show the 2024-12-04 archive date; that date comes only from the earlier note.

### Inferences
- On the official Meshtastic directory, Shanghai users are covered only by the national MeshCN entry. This matches the earlier conclusion that no standalone Shanghai group is publicly listed.
- Hong Kong has no separate official listing. That fits the earlier snippet-based claim that HK users join MeshCN (via its HK/Macau page), but the official page itself says nothing about HK.

### Gaps
- The Local Groups page shows no last-updated date, so I can't say when the China entry was added. The GitHub history of `local-groups.mdx` would answer this, but github.com and api.github.com are blocked.

## 2. What channels does meshcn.net list (QQ, WeChat, Telegram, forum), and what are the current member counts?

### Takeaway
**I could not verify this.** meshcn.net's contact page is behind a Cloudflare WAF block for this environment. All channel and member-count claims stay snippet-only. The snippet-based picture from the earlier notes is: QQ group 872140043 (about 80 people), WeChat group 1 full at 500 with new members sent to group 2, application by email with WeChat ID, city and device, and no MeshCN Telegram or Discord.

### Cited Findings
- `https://meshcn.net/contact/index.html` returned **Cloudflare 403 "Sorry, you have been blocked"** (curl, 2026-12-03). WebFetch returned DNS ENOTFOUND. `https://www.meshcn.net/contact/index.html` returned a 301 redirect to meshcn.net. — [meshcn.net 联系我们](https://meshcn.net/contact/index.html)
- **Status of earlier claims (all still [UNVERIFIED – snippet]):**
  - QQ group "Meshtastic 中国 MeshCN QQ 交流群", no. 872140043, about 80 members (page dated by search engine to about mid/late-July 2025). ↔ notes: **STILL UNVERIFIED** (shanghai_community.md, china_other_cities.md). — [meshcn.net 联系我们](https://meshcn.net/contact/index.html)
  - "微信 1 群已满（500人），新朋友将被邀请加入 2 群". Applicants email with WeChat ID, city and device. ↔ notes: **STILL UNVERIFIED**. — [meshcn.net 联系我们](https://meshcn.net/contact/index.html)
  - "670+ members / largest Chinese-language Meshtastic group" (HK/Macau and MeshCore pages). ↔ notes: **STILL UNVERIFIED**. — [meshcn.net HK/Macau](https://meshcn.net/meshtastic-hongkong-macau-community/)
- A search summary from this session of the HK/Macau page, found on the pages.dev mirror, says MeshCN is the largest Meshtastic community with the most Chinese-speaking users and sends joiners to meshcn.net/contact with WeChat ID, current city and device. [UNVERIFIED – snippet; the mirror host is blocked by the proxy] — [meshtastic-china-www.pages.dev HK/Macau page](https://meshtastic-china-www.pages.dev/meshtastic-hongkong-macau-community)
- **Telegram:** the official Local Groups page lists **no** MeshCN Telegram, Discord or forum link, only the meshcn.net website. [VERIFIED for the official page] — [Meshtastic Local Groups](https://meshtastic.org/docs/community/local-groups/). An older, unofficial Chinese Telegram group (@Meshtastic_cn), referenced in a Discourse thread, appears only in the earlier notes. — [Meshtastic Discourse t/3195](https://meshtastic.discourse.group/t/meshtastic/3195) (not re-checked)

### Inferences
- Because the contact-page figures are at least about 16 months old (search-engine dating), the report should present them as "as of about mid-2025, unverified". It should not present them as current late-2026 counts.

### Gaps
- Current (December 2026) QQ and WeChat member counts, whether a WeChat group 3 or later exists, and whether any city or Shanghai sub-group exists all remain unknown. **Needed:** a readable copy of `https://meshcn.net/contact/index.html` (blocked by Cloudflare) or `https://meshtastic-china-www.pages.dev/contact/index.html` (blocked by the proxy; needs allowlisting).

## 3. The MESS.HOST community MQTT server: hostname, is it still running, root topic, map URL?

### Takeaway
I verified only the **root-topic convention**, and only from official Meshtastic docs. When no root topic is configured, Meshtastic firmware defaults to **`msh/REGION`**, so a node set to region CN publishes under **`msh/CN`** by default. MeshCN's reported "use msh/CN" advice therefore matches the firmware default. The MESS.HOST hostname (`mqtt.mess.host`), the map (`map.mess.host`) and whether the service is still running in December 2026 **could not be verified**. Every `mess.host` host I tried is refused by the agent proxy.

### Cited Findings
- "If no specific root topic is configured, the default root topic will be **msh/REGION**." Gateway topics take the form `msh/REGION/2/e/CHANNELNAME/USERID`; the docs example is `msh/US/2/e/LongFast/!abcd1234`, and firmware before 2.3.0 used `/c/` instead of `/e/`. JSON goes to `msh/REGION/2/json/CHANNELNAME/USERID`. [VERIFIED] — [Meshtastic MQTT integration docs](https://meshtastic.org/docs/software/integrations/mqtt/)
- The MQTT module config fields are: Enabled, Server Address, Username, Password, Encryption Enabled, JSON Enabled, TLS Enabled, Root Topic, Client Proxy Enabled, Map Reporting Enabled (with Position Precision and Publish Interval), and Okay to MQTT. Root Topic is described as useful for running one MQTT server for multiple meshes, separated via ACLs. [VERIFIED] — [Meshtastic MQTT module config](https://meshtastic.org/docs/configuration/module/mqtt/)
  - ↔ notes: node_maps.md says "MeshCN recommends a nationwide root topic, msh/CN". The official docs show this is the **default** for region CN, so the claim is consistent and low-risk. MeshCN's actual wording is **STILL UNVERIFIED**. — [meshcn.net 如何设置 MQTT](https://meshcn.net/how-to-connect-meshtastic-mqtt/)
- **Hostnames tried for MESS.HOST (all refused by the agent proxy with CONNECT 403 on 2026-12-03):** `https://mess.host/`, `https://map.mess.host/`, `https://mqtt.mess.host/`. These names come from the earlier snippet-based notes (`mqtt.mess.host` broker, `map.mess.host` AMap-based map), not from a primary page. [UNVERIFIED – snippet] — [meshcn.net 国内第三方 MQTT 服务器](https://meshcn.net/how-to-connect-to-messhost-third-party-china-mqtt-server/)
- A web search this session for "MESS.HOST Meshtastic MQTT 地图 msh/CN" returned **no** page that mentions MESS.HOST. Results were limited to official MQTT docs, meshmap.net and Seeed wiki map guides. That is a weak signal: either the service has little search-indexed presence or the search tool covers it poorly. — (negative search result, 2026-12-03)

### Inferences
- Since `msh/CN` is the firmware default for region CN, any Chinese node that enables MQTT without changing the root topic publishes to `msh/CN/...` on whichever broker it uses, official or MESS.HOST. On the official broker, these nodes appear on meshmap.net and similar maps under the `msh/CN` prefix. That is a usable filter for a future live count. [inference from VERIFIED docs]

### Gaps
- MESS.HOST's exact broker hostname and port, credentials policy, map URL, any JSON API, and whether it still operates as of December 2026 are all **unverified**. **To allow next:** `mess.host`, `map.mess.host`, `mqtt.mess.host` (proxy), plus a readable copy of the MeshCN MESS.HOST article (Cloudflare-blocked at meshcn.net; also try `meshtastic-china-www.pages.dev/how-to-connect-to-messhost-third-party-china-mqtt-server/` once allowed). The exact hostname on the primary page may differ; confirm it there before allowlisting further variants.

## 4. Recommended region, preset and frequency settings for China (Meshtastic and MeshCore)

### Takeaway
The official Meshtastic docs confirm that region **CN = 470.0–510.0 MHz, 100% duty cycle, 19 dBm power limit**, and that the default preset is **LONG_FAST** (250 kHz, SF11, CR 4/5). The **frequency slot** is chosen from a hash of the primary channel name when it is left at 0. Applying that documented rule, the CN default LongFast channel works out to **slot 36 of 160, about 478.875 MHz** [COMPUTED, not stated on any page I read]. MeshCN's China-specific recommendations could **not** be re-verified: "LongFast still preferred in China" and MeshCore 495.200 MHz / 125 kHz / SF9 / CR5.

### Cited Findings
- **Official region table row:** `CN | China | 470.0 - 510.0 | Duty Cycle 100 % | Power Limit 19 dBm`. For comparison: `TW | Taiwan | 920.0 - 925.0 | 100 | 27`, and `US | 902.0 - 928.0 | 100 | 30`. [VERIFIED] — [Meshtastic LoRa config](https://meshtastic.org/docs/configuration/radio/lora/)
  - ↔ notes: **CONFIRMS** the third-party (openelab) CN figures that shanghai_community.md flagged as "verify against official docs" (470.0–510.0 MHz, 100%, 19 dBm).
  - ↔ notes: the TW band (920–925 MHz) is **CONSISTENT** with the snippet claim that HK users pick region TW because they share 920–925 MHz. The HK practice itself is still unverified; meshtastic.org has no HK entry.
- **Region-by-country page:** China maps to region **CN**, and the regulatory document cited is "LoRaWAN Regional Parameters". Taiwan maps to **TW** ("Taiwan Regulations"). **Hong Kong and Macau are not listed.** [VERIFIED] — [Meshtastic region by country](https://meshtastic.org/docs/configuration/region-by-country/)
- **Default preset:** "Default is unset which equates to LONG_FAST." Nodes only hear each other when they share a preset, and with an unchanged primary channel name the preset also determines the frequency slot. [VERIFIED] — [Meshtastic LoRa config](https://meshtastic.org/docs/configuration/radio/lora/)
- **LONG_FAST parameters:** "Long Range / Fast – Long Fast – 1.07 kbps – SF 11 / 2048 chips – CR 4/5 – 250 kHz – link budget 153 dB". The link budget assumes 22 dBm TX and a 0 dBi antenna. [VERIFIED] — [Meshtastic radio settings](https://meshtastic.org/docs/overview/radio-settings/)
- **Frequency slot rule:** "The numbered frequency within a region's band that a node transmits on. Nodes must use the same frequency slot to hear each other. When it's left at 0, most regions pick the slot from a hash of the primary channel's name." [VERIFIED] — [Meshtastic LoRa config](https://meshtastic.org/docs/configuration/radio/lora/)
- **MeshCN-specific settings (all [UNVERIFIED – snippet], meshcn.net blocked):**
  - "If in China set region CN (470–510 MHz); default channel LongFast, key AQ==". ↔ notes: **STILL UNVERIFIED**, but consistent with the official defaults above. — [meshcn.net 入门指南](https://meshcn.net/introduction/)
  - "在当前国内的网络环境下，我们依然推荐优先使用默认的 LongFast 预设" (July 2025). ↔ notes: **STILL UNVERIFIED**. — [meshcn.net 更佳 LoRa 预设](https://meshcn.net/why-your-mesh-should-switch-from-longfast/)
  - MeshCore in China: 470 MHz band, **495.200 MHz / BW 125 kHz / SF9 / CR5**. ↔ notes: **STILL UNVERIFIED**. — [meshcn.net MeshCore 入门](https://meshcn.net/meshcore-as-an-incompatible-alternative-to-meshtastic-how-to-set-it-up-for-messaging/)

### Inferences
- **[COMPUTED] CN LongFast default slot is 36 of 160, about 478.875 MHz.** Method: number of slots = (510.0 − 470.0 MHz) / 0.250 MHz = 160. Slot index = djb2 hash of the primary channel name "LongFast" mod 160 = 35 (0-based), so slot 36 (1-based). Centre frequency = 470.0 + 0.125 + 35 × 0.25 = **478.875 MHz**. To validate the method, I applied the same computation to US (104 slots), which gives slot 20 at 906.875 MHz, the widely known US LongFast default. The djb2 detail comes from Meshtastic firmware, which I did not fetch this session; the radio-settings page offers a slot calculator but its result is rendered in JavaScript. **This is not a quoted source.** Present it as "computed per Meshtastic's documented slot rule" or confirm it with the calculator at [Meshtastic radio settings](https://meshtastic.org/docs/overview/radio-settings/).
  - ↔ notes: china_other_cities.md says "No explicit national common channel name or Meshtastic frequency slot was found". This **SUPPLEMENTS** that note: the default CN LongFast slot is implied by the firmware rule. It is still true that no MeshCN page confirming a slot was read.
- If MeshCN's MeshCore recommendation of 495.200 MHz is accurate, MeshCore traffic sits about 16 MHz above the default Meshtastic CN LongFast channel (about 478.875 MHz). The two would not overlap in a city like Shanghai. This is an inference that combines an unverified claim with a computed value.

### Gaps
- MeshCN's own published recommendations (preset, slot, MeshCore parameters) could not be read. A MeshCN-recommended frequency slot or a 2026 change of preset cannot be ruled out.

## 5. MeshCN blog posts mentioning Shanghai, plus group sizes, the 2024 review, the 2026-01-30 roll call and the GBA LoRa-only network

### Takeaway
**None of these could be verified from the primary pages** (Cloudflare 403). All Shanghai-specific claims in shanghai_community.md, china_other_cities.md and node_maps.md that cite meshcn.net remain **snippet-only**. I found no new Shanghai-specific MeshCN page in this session's searches. Below is the verification status of each claim and the exact URL to re-check.

### Cited Findings (all [UNVERIFIED – snippet]; every URL below returned the Cloudflare block or was not attempted because the whole domain was blocked)
- **2024 year review**, "2024 的 Meshtastic 中国社区：搞笑、有料、充满创意", probably 2024-12-31 judging by its slug. Reported content: 70 → 140+ members during 2024; 广州、深圳、杭州、**上海** "依旧是热点城市"; 武汉 rising. ↔ notes: **STILL UNVERIFIED**. A direct fetch on 2026-12-03 returned 403 after 2 retries. — [meshcn.net 2024 年度回顾](https://meshcn.net/announcement-2024-last-day-annual/)
- **2026-01-30 Friday roll call**: reported 24 check-ins, including "上海 Sickle" (Femtofox) and "上海闵行 C9F0" (ADV), run over 0 LongFast with MQTT uplink and downlink at 20:00 Fridays. ↔ notes: **STILL UNVERIFIED**. — [meshcn.net 2026-01-30 点名](https://meshcn.net/2026-01-30-weekly-friday-meshcn-meshtastic-roll-call-check-in/)
- **"WeChat group passed 460 members" / "平均下来还不到 20 个节点，很多城市甚至是个位数"**: the source article was never isolated, and the earlier notes attribute it to two different URLs: node_maps.md cites the "70 people" post, while shanghai_community.md cites the 2024 review or the migration notice. ↔ notes: **STILL UNVERIFIED, and the source URL is uncertain.** The report should not tie this quote to a specific post or date. — candidates: [meshcn.net 70 人](https://meshcn.net/announcement-ebyte-out-stock-70-people-community/), [meshcn.net 2024 回顾](https://meshcn.net/announcement-2024-last-day-annual/)
- **Founding and early sizes:** "突破 40 人", with most users in 杭州、广州、深圳; then 70+, with Shenzhen and Hangzhou at 12+ each and Guangzhou at 8+. Neither post gives a Shanghai figure in the snippets. ↔ notes: **STILL UNVERIFIED**. — [meshcn.net 正式成立公告](https://meshcn.net/announcement-migration-new-domain-meshcn-net/); [meshcn.net 本周趣闻](https://meshcn.net/announcement-ebyte-out-stock-70-people-community/)
- **Shanghai-member posts** (claimed handles and dates as in shanghai_community.md):
  - CJK display firmware by 上海-农药 (about 2025). — [meshcn.net CJK](https://meshcn.net/meshtastic-cjk-display-breakthrough/)
  - MeshCore pinyin input (undated). — [meshcn.net 联想输入](https://meshcn.net/predictive-pinyin-input-experience/)
  - "Mario 来自上海" pocket PCB (2025-04-26). — [meshcn.net Mario](https://meshcn.net/pocket-sized-meshtastic-node-by-mario/)
  - 上海-cx ADV 470 MHz module indoor RSSI test (March 2026). — [meshcn.net ADV 470 实测](https://meshcn.net/adv-cap-lora-480mhz-cn470-first-field-reports/)
  - ↔ notes: **ALL STILL UNVERIFIED**.
- **Greater Bay Area LoRa-only network**: reported as a pure LoRa network across Shenzhen, Guangzhou, Zhongshan and Dongguan that does not depend on MQTT or the Internet, described as "MeshCN 目前最完善的样板网". ↔ notes: **STILL UNVERIFIED**. — [meshcn.net MeshMonitor 教程](https://meshcn.net/meshmonitor-docker-tutorial/)
- **This session's searches** ("meshcn.net 上海 Meshtastic") returned no new Shanghai-specific MeshCN page. The search tool's own summary said it found nothing describing MeshCN's Shanghai activity: no local group, meetups or nodes. It did surface a LinkedIn post about the Shenzhen Seeed workshop crediting a MeshCN organizer, which is already in the notes. — [LinkedIn post](https://cn.linkedin.com/in/aoxuan-guo); [Seeed wiki Meshtastic intro (CN)](https://wiki.seeedstudio.com/cn/meshtastic_introduction/)

### Inferences
- No primary page contradicted any earlier claim. Equally, none could be confirmed, so the earlier notes' status is unchanged. The one internal inconsistency found in the notes is the **uncertain attribution of the "460 members / <20 nodes per city" quote**. The report writer should cite it as "a MeshCN article (2025, unverified)" and not name a specific URL.

### Gaps
- Every Shanghai-specific MeshCN item depends on reading meshcn.net: Shanghai members, Shanghai relay or router nodes, Shanghai ranges, Shanghai meetups, the 2024 review wording, and the roll-call roster. **Unblock path:** read `https://meshcn.net/…` from a non-blocked egress or browser, or allowlist `meshtastic-china-www.pages.dev` in the proxy and fetch the same slugs there.
- No evidence was found, verified or otherwise, of Shanghai meetups, a Shanghai rooftop Router or Repeater, or Shanghai outdoor range figures.

## 6. Is the MESS.HOST map publicly reachable, and does it show a Shanghai node count?

### Takeaway
**No.** All candidate MESS.HOST hosts are refused at the agent proxy, so no Shanghai node count could be read. The exact map hostname is itself unconfirmed, because the meshcn.net article that names it is Cloudflare-blocked.

### Cited Findings
- `https://mess.host/`, `https://map.mess.host/` and `https://mqtt.mess.host/` each returned `curl: (56) CONNECT tunnel failed, response 403` (agent proxy, 2026-12-03). — (direct test; hostnames from [meshcn.net MESS.HOST 文章](https://meshcn.net/how-to-connect-to-messhost-third-party-china-mqtt-server/) via earlier snippet-based notes)
- `https://meshtastic-china-www.pages.dev/…` was also refused with CONNECT 403. — (direct test)

### Inferences
- Because nodes on region CN default to root topic `msh/CN` [VERIFIED docs, section 3], a later count could filter official-broker maps (meshmap.net, Liam Cottle's map) to `msh/CN` and then to the Shanghai bounding box. This would undercount nodes that use only MESS.HOST or no MQTT at all, as node_maps.md already notes.

### Gaps
- **Hostnames to allowlist for the next pass:** `mess.host`, `map.mess.host`, `mqtt.mess.host` (unconfirmed names; confirm against the primary article), `meshtastic-china-www.pages.dev` (MeshCN site mirror), and, already noted in node_maps.md, `meshmap.net` and `meshtastic.liamcottle.net`. `meshcn.net` / `www.meshcn.net` are already passed by the proxy but **blocked by Cloudflare's WAF**, so allowlisting will not fix them. The WebFetch tool also still failed DNS resolution for both.
- No Shanghai node count, from MESS.HOST or any other map, was obtained.
