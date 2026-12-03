# Live Meshtastic node counts for Shanghai and comparison areas (meshmap.net and Liam Cottle's map, 2026-12-03)

> **Snapshot timestamps and method.** Both hosts were reachable on the first try, with no proxy 403s. Three back-to-back snapshots were taken of each source. All gave the same city counts, except that Taiwan on meshmap moved by one node (275 to 274).
> - **meshmap.net `nodes.json`.** Snapshot 1 was fetched at 2026-12-03T19:53:37Z. The file's `Last-Modified` was 19:53:12Z. It held 10,023 nodes worldwide, last seen between 11:53:15Z and 19:53:12Z, an 8.0-hour window. Snapshot 2 was fetched at 19:57:05Z (`Last-Modified` 19:56:12Z). Snapshot 3 was fetched at 19:58:31Z (`Last-Modified` 19:58:13Z) and held 10,028 nodes. — [meshmap.net/nodes.json](https://meshmap.net/nodes.json)
> - **meshtastic.liamcottle.net `/api/v1/nodes`.** This endpoint has no paging or geographic filter; its only parameters are `role` and `hardware_model`. The full JSON was about 21 MB. Snapshot 1 was fetched at 19:53:46–50Z (server `Date` 19:53:48Z). It held 22,874 nodes, of which 13,233 had a position and 15,087 had been updated within 24 hours, with `updated_at` running from 2026-11-26T19:53:57Z to 2026-12-03T19:53:45Z. Snapshot 3 was fetched at 19:58:31–36Z. It held 22,877 nodes, of which 13,233 had a position, 15,092 had been updated within 24 hours and 6,849 within 1 hour. — [meshtastic.liamcottle.net/api/v1/nodes](https://meshtastic.liamcottle.net/api/v1/nodes); [API definition in src/index.js](https://raw.githubusercontent.com/liamcottle/meshtastic-map/master/src/index.js)
> - **Processing.** Coordinates are int32 × 1e-7. The city boxes are the approximate ones from `filter_meshmap.py`: Shanghai is lat 30.67–31.88, lon 120.85–122.20. Two corrections were made for overlapping boxes. (1) Where the Shenzhen and Hong Kong boxes overlap, nodes are split along an approximate Shenzhen River / Sha Tau Kok border line. (2) Where the Guangzhou box overlaps the Shenzhen box (lat 22.56–22.86, lon 113.75–114.05), nodes go to Shenzhen, because that corner is Shenzhen or Dongguan, not Guangzhou. The Taiwan box (lon ≥ 119.90) leaves out Penghu, Kinmen and Matsu, so these are counted separately. Nodes were cross-matched across the two maps by numeric node ID. Scripts: `/tmp/claude-0/-home-user-Vibe-Trading/e20c442b-a1c7-5604-a3f4-2d260cae799d/scratchpad/scripts/analyze_live.py`, which adapts `filter_meshmap.py`. Raw snapshots and outputs are in `/tmp/claude-0/-home-user-Vibe-Trading/e20c442b-a1c7-5604-a3f4-2d260cae799d/scratchpad/data_live/` (`analysis_snap1.txt`, `analysis_snap2.txt`, `analysis_snap3.txt`). The scratchpad is temporary.
> - **Headline numbers (snapshot 1, 19:53Z):**
>
> | Area | meshmap.net (last 8 h) | Liam Cottle map (last 7 d, with position) | In both | Union |
> |---|---|---|---|---|
> | Shanghai box | **1** | **0** | 0 | **1** |
> | Beijing | 0 | 0 | 0 | 0 |
> | Hangzhou | 0 | 0 | 0 | 0 |
> | Guangzhou | 0 | 0 | 0 | 0 |
> | Shenzhen | 0 | 1 | 0 | 1 |
> | Hong Kong | 7 | 12 | 6 | 13 |
> | Taiwan (main box) | 275 (274 at 19:58Z) | 481 | 275 | 481 |
> | Penghu/Kinmen/Matsu | 0 | 5 | 0 | 5 |

## meshmap.net nodes.json: counts and breakdowns per city box

### Takeaway
At 2026-12-03T19:53:12Z, meshmap.net showed **exactly 1 node in the Shanghai box**, and the same single node was there in all three snapshots up to 19:58:13Z. It was a CLIENT, HELTEC_V3, region CN, LONG_FAST, firmware 2.7.26, and it was seen only through map reports on `msh/CN/2/map/`. Beijing, Hangzhou, Guangzhou and Shenzhen each had **0**. Hong Kong had 7, mostly on `msh/TW` with region TW, and Taiwan had 275, all on `msh/TW` and mostly on the MediumFast channel. meshmap.net keeps nodes for only 8 hours, so its 24h/7d/30d buckets cannot be measured. Every node it lists was seen within the last 8.0 hours.

### Cited Findings
- **Retention.** meshmap.net removes nodes whose position has not been updated for 8 hours. The snapshot matches this: across the whole file, last-seen times span exactly 8.0 hours (11:53:15Z to 19:53:12Z). So for every box, "≤24h", "≤7d" and "≤30d" all equal the total. — [meshmap.net README](https://raw.githubusercontent.com/brianshea2/meshmap.net/main/README.md); [meshmap.net/nodes.json](https://meshmap.net/nodes.json)
- **Shanghai box: 1 node**, last seen ≤1 hour and ≤8 hours ago: 1. — [meshmap.net/nodes.json](https://meshmap.net/nodes.json), snapshots at 19:53:12Z, 19:56:12Z and 19:58:13Z
  - Role: CLIENT 1. hwModel: HELTEC_V3 1. Region: CN 1. modemPreset: LONG_FAST 1. fwVersion: 2.7.26.54e0d8d 1. hasDefaultCh: true. Position precision: 13 bits. onlineLocalNodes: 1, which suggests it heard no other node locally.
  - MQTT topic: only `msh/CN/2/map/`, the map-report topic. It never appeared on an encrypted channel topic such as `msh/CN/2/e/LongFast/!gateway`. So the node uplinks its own map reports and no other MQTT gateway heard it over LoRa. It reported no device or environment telemetry.
  - Short name "4d88" is the last 4 hex digits of its node ID, and its long name follows the firmware default pattern. In other words, the owner left the factory names unchanged.
  - Map-report timestamps were about 19:53:12Z, 19:55:33Z and 19:58:12Z, roughly every 2–3 minutes.
- **Beijing 0, Hangzhou 0, Guangzhou 0, Shenzhen 0.** No nodes fell in the SZ/HK overlap strip. — [meshmap.net/nodes.json](https://meshmap.net/nodes.json)
- **Hong Kong box: 7 nodes.** Last seen ≤1 hour: 4. Last seen ≤8 hours: 7. — [meshmap.net/nodes.json](https://meshmap.net/nodes.json)
  - Role: CLIENT_BASE 4, CLIENT 2, CLIENT_MUTE 1. There were no ROUTER or ROUTER_LATE nodes.
  - hwModel: HELTEC_V4 3, RAK4631 1, HELTEC_MESH_POCKET 1, HELTEC_V3 1, SEEED_XIAO_S3 1.
  - Region: TW 5, not reported 2. modemPreset: LONG_FAST 3, MEDIUM_FAST 2, not reported 2. fwVersion: 2.7.26.54e0d8d 4, 2.8.3.65961e2 1, not reported 2.
  - MQTT root topic: `msh/TW` 6 nodes, `msh/US` 1 node. Channel segment: MediumFast 3, LongFast 2, map-report topic 5.
  - Precision: 14 bits ×5, 15 ×1, 12 ×1. There were 5 distinct uplink gateways. 5 of the 7 nodes are themselves MQTT-connected, and 3 were heard by more than one gateway.
- **Taiwan box: 275 nodes** at 19:53Z and 274 at 19:58Z. Last seen ≤1 hour: 150 at 19:53Z, 152 at 19:58Z. — [meshmap.net/nodes.json](https://meshmap.net/nodes.json)
  - Role: CLIENT 140, CLIENT_BASE 97, CLIENT_MUTE 27, ROUTER_LATE 8, ROUTER 3.
  - hwModel (top): HELTEC_V3 60, HELTEC_MESH_NODE_T114 42, XIAO_NRF52_KIT 36, HELTEC_V4 27, NRF52_PROMICRO_DIY 21, SEEED_XIAO_S3 19, M5STACK_RESERVED 12, SEEED_SOLAR_NODE 11, RAK4631 9, HELTEC_WSL_V3 5.
  - Only the 45 nodes that send map reports carry region, preset and firmware fields. Of these, region was TW 45. modemPreset was MEDIUM_FAST 41 and LONG_FAST 4. Top firmware: 2.7.26.54e0d8d 18, 2.7.15.567b8ea 15, 2.6.11.60ec05e 4.
  - MQTT root topic: `msh/TW` for all 275 nodes. Channel segment: MediumFast 232, the custom channel "CasaMag" 18, map-report 45.
  - There were 86 distinct uplink gateways; 180 nodes were heard by more than one gateway, and 55 nodes are themselves MQTT-connected. The highest onlineLocalNodes values reported were 204, 197 and 134.
  - Penghu, Kinmen and Matsu had 0 nodes on meshmap.
- **The `msh/CN` topic does not mean China.** 18 meshmap nodes either report region CN or were seen on an `msh/CN` topic. 16 of them are in Germany, around lat 49.7–51.4 and lon 8.4–9.5 in the Hesse area. Only 2 are in mainland China: the Shanghai node and one in **Nanjing**. Only one node worldwide reports region CN, the Shanghai node. — [meshmap.net/nodes.json](https://meshmap.net/nodes.json)
  - The Nanjing node is a CLIENT, PRIVATE_HW, region **EU_433**, LONG_SLOW, precision 12 bits, also seen only via `msh/CN/2/map/`, with a default short name. It is outside all the comparison boxes.
- **Other mainland positions.** Outside the boxes, a screen of lat 18–45, lon 97–123.5 (excluding the HK and TW boxes) found only one more meshmap node in mainland China: a CLIENT_BASE THINKNODE_M7 near 36.2N 115.3E, on the Hebei–Shandong border. It was heard only via `msh/US` topics. — [meshmap.net/nodes.json](https://meshmap.net/nodes.json)

### Inferences
- The Shanghai node behaves like a recently set-up device that follows MeshCN's MQTT tutorial: root topic `msh/CN`, region CN, map reporting on, and default names. It is probably connected to the broker over Wi-Fi or a phone. It has no LoRa neighbours that uplink, so in practice meshmap shows *no mesh* in Shanghai, only one internet-connected node announcing itself.
- The Shanghai and Nanjing nodes each sent map reports every few minutes. In snapshot 1 both had the same last-report second, 19:53:12Z. But that was also the file's generation second, and a third, unrelated node shared it, so it is probably a meshmap batching artefact and not evidence of a shared bridge.
- Hong Kong users appear to run the **TW region setting** and publish to `msh/TW`. So on the public broker, Hong Kong forms part of the Taiwan topic community, not the mainland `msh/CN` one.

### Gaps
- The 24h, 7d and 30d last-seen buckets cannot be measured from meshmap.net, because it drops nodes after 8 hours. Only ≤1h and ≤8h are meaningful.
- Role, hwModel and short name are always present. Region, modemPreset and firmware appear only for nodes that send MapReports: 1 of 1 in Shanghai, 5 of 7 in Hong Kong, 45 of 275 in Taiwan.

## Liam Cottle map (/api/v1/nodes): counts, roles, regions and recency

### Takeaway
At 19:53:48Z, Liam Cottle's map held **0 nodes with a position in the Shanghai box**. Beijing, Hangzhou and Guangzhou also had 0. Shenzhen had 1 (a T1000-E tracker last updated 2026-11-29), Hong Kong 12, Taiwan 481, and Penghu 5. The hosted instance deletes nodes not heard for 7 days, so the API holds at most 7 days of history. The 30-day and 1-year buckets are therefore the same as the 7-day count and say nothing about older activity. The Shanghai node seen on meshmap is **not in** Liam's database: a direct lookup returned 404.

### Cited Findings
- **Retention.** The hosted map's info panel says "Nodes that have not been heard for 7 days are automatically removed." The oldest `updated_at` in the snapshot was 2026-11-26T19:53:57Z, exactly 7 days before the fetch. Older `position_updated_at` values (back to 2024-09-28) exist only for nodes still heard in the last 7 days. — [meshtastic.liamcottle.net](https://meshtastic.liamcottle.net/); [meshtastic.liamcottle.net/api/v1/nodes](https://meshtastic.liamcottle.net/api/v1/nodes)
- **API parameters.** `/api/v1/nodes` accepts only `role` and `hardware_model` filters. It runs `prisma.node.findMany` over the whole table, with no bounding box and no paging. The collector subscribes to `msh/#` and inserts or updates a node on MAP_REPORT packets. — [liamcottle/meshtastic-map src/index.js](https://raw.githubusercontent.com/liamcottle/meshtastic-map/master/src/index.js); [src/mqtt.js](https://raw.githubusercontent.com/liamcottle/meshtastic-map/master/src/mqtt.js)
- **Shanghai box: 0 nodes** in all buckets (≤1h, ≤24h, ≤7d). No node in the API reports region CN; the count with `region_name` = CN is 0. `GET /api/v1/nodes/2236108168` (the meshmap Shanghai node) and `/api/v1/nodes/2188738490` (the Nanjing node) both returned **404 Not Found** at about 19:57Z. — [meshtastic.liamcottle.net/api/v1/nodes](https://meshtastic.liamcottle.net/api/v1/nodes)
- **Beijing 0, Hangzhou 0, Guangzhou 0.** — [meshtastic.liamcottle.net/api/v1/nodes](https://meshtastic.liamcottle.net/api/v1/nodes)
- **Shenzhen: 1 node.** Before the overlap correction this node was counted in the Guangzhou box. It sits at about 22.66N 114.04E, in northwestern Shenzhen. — [meshtastic.liamcottle.net/api/v1/nodes](https://meshtastic.liamcottle.net/api/v1/nodes)
  - It is a CLIENT, TRACKER_T1000_E. Region, preset and firmware were not reported. Precision is 16 bits (about 364 m). It has default names and has never acted as an MQTT gateway.
  - It was first seen 2026-11-26. Its position was updated 2026-11-27T15:11Z and the node was last updated 2026-11-29T13:38Z. So it counts in ≤7d but not in ≤24h.
- **Hong Kong: 12 nodes.** Two of them sat in the SZ/HK overlap strip and were assigned to Hong Kong, as both lie south of the Shenzhen River border line. — [meshtastic.liamcottle.net/api/v1/nodes](https://meshtastic.liamcottle.net/api/v1/nodes)
  - updated_at: ≤1h 4, ≤24h 9, ≤7d 12.
  - Role: CLIENT_BASE 6, CLIENT 5, CLIENT_MUTE 1.
  - hwModel: HELTEC_V4 3, HELTEC_V3 2, HELTEC_MESH_POCKET 1, HELTEC_MESH_NODE_T114 1, RAK4631 1, GAT562_MESH_TRIAL_TRACKER 1, PRIVATE_HW 1, unknown 2.
  - Region: TW 8, null 4. Preset: LONG_FAST 5, MEDIUM_FAST 3, null 4. Firmware: 2.7.26.54e0d8d 7, 2.8.3.65961e2 1, null 4.
  - 9 have acted as MQTT gateways.
  - First seen: 2025-05 ×2, 2026-05 ×1, 2026-09 ×1, 2026-10 ×5, 2026-11 ×3.
- **Taiwan box: 481 nodes.** — [meshtastic.liamcottle.net/api/v1/nodes](https://meshtastic.liamcottle.net/api/v1/nodes)
  - updated_at: ≤1h 292, ≤24h 431, ≤7d 481.
  - Role: CLIENT 248, CLIENT_BASE 168, CLIENT_MUTE 43, ROUTER_LATE 13, ROUTER 5, TAK 2, LOST_AND_FOUND 1, TRACKER 1.
  - hwModel (top): HELTEC_V3 83, HELTEC_MESH_NODE_T114 70, XIAO_NRF52_KIT 65, HELTEC_V4 51, NRF52_PROMICRO_DIY 37, RAK4631 29, SEEED_SOLAR_NODE 21, SEEED_XIAO_S3 20, TRACKER_T1000_E 20, GAT562_MESH_TRIAL_TRACKER 15.
  - Region: TW 143, NZ_865 95, US 59, EU_868 37, ANZ 3, null 144. Preset: MEDIUM_FAST 332, LONG_FAST 5, null 144.
  - 362 have acted as MQTT gateways at least once.
  - First seen, by month: 2026-11 73, 2026-09 68, 2026-08 52, 2026-10 42, 2026-07 27, 2026-03 25.
- **Penghu: 5 nodes** (CLIENT 3, CLIENT_BASE 2). Kinmen and Matsu had none. — [meshtastic.liamcottle.net/api/v1/nodes](https://meshtastic.liamcottle.net/api/v1/nodes)
- **Other mainland positions.** Liam's data adds one more mainland node besides the Hebei–Shandong one also on meshmap: a CLIENT NOMADSTAR_METEOR_PRO near 35.3N 119.2E on the southern Shandong coast, last updated 2026-12-01. — [meshtastic.liamcottle.net/api/v1/nodes](https://meshtastic.liamcottle.net/api/v1/nodes)
- **Field meaning.** `mqtt_connection_state_updated_at` is set whenever a node shows up as the `gatewayId` of an MQTT envelope, which makes it a "has uplinked" flag. — [src/mqtt.js](https://raw.githubusercontent.com/liamcottle/meshtastic-map/master/src/mqtt.js)

### Inferences
- Over a full 7-day window, Liam's map found **no** Shanghai node, and it also missed the one meshmap node. So the official broker has seen at most one node with a position in Shanghai over the past week. The upper bound depends on how long that node has been active, which is unknown.
- One possible reason Liam's map misses the map-report-only CN nodes is that its collector can drop packets whose "OK to MQTT" bit is not set (`dropPacketsNotOkToMqtt`). That option exists in the code, but whether the hosted instance enables it, and what bit those packets carry, could not be checked. The two maps clearly apply different acceptance rules.
- Some Taiwan-box nodes report region NZ_865 (95), US (59) or EU_868 (37). This probably reflects stale MapReport fields or misconfigured devices. For nodes present in both datasets, the region values agree.

### Gaps
- There is no way to get 30-day or 1-year history from this API, because nodes are purged after 7 days. Recovering it would need an archive such as web.archive.org snapshots of `nodes.json`, which was not attempted here, or MESS.HOST data.
- Liam has 9,641 nodes (22,874 − 13,233) with no position. Some may be in Shanghai, but they cannot be placed. None report region CN.

## Geographic spread within Shanghai

### Takeaway
There is nothing to spread. The single visible node is in **northern Pudong New Area**, east of the Huangpu. Central Puxi, Minhang, Baoshan, Jiading, Songjiang, Qingpu, Fengxian, Jinshan and Chongming all have 0. So do the parts of Jiangsu and Zhejiang inside the box (Kunshan, Taicang, Jiashan/Pinghu, Qidong/Haimen).

### Cited Findings
- District tally from meshmap, using nearest reference points; both maps combined give the same result:

  | Area | Nodes |
  |---|---|
  | Pudong | 1 |
  | Central Puxi (Huangpu, Jing'an, Xuhui, Changning, Putuo, Hongkou, Yangpu) | 0 |
  | Minhang | 0 |
  | Baoshan | 0 |
  | Jiading | 0 |
  | Songjiang | 0 |
  | Qingpu | 0 |
  | Fengxian | 0 |
  | Jinshan | 0 |
  | Chongming | 0 |
  | Out-of-Shanghai parts of the box | 0 |

  — [meshmap.net/nodes.json](https://meshmap.net/nodes.json); [meshtastic.liamcottle.net/api/v1/nodes](https://meshtastic.liamcottle.net/api/v1/nodes)
- The node's position precision is 13 bits. Computed the way meshmap's own front end draws the precision rectangle, the cell covers roughly lat 31.25–31.30 and lon 121.58–121.64, about 5.8 × 5.0 km, shown as "±3.8 km". The whole cell lies east of the Huangpu River, inside Pudong. — [meshmap.net front-end precision code](https://meshmap.net/); [meshmap.net/nodes.json](https://meshmap.net/nodes.json)

### Inferences
- With one node, nothing can be said about clustering in any district. The Pudong placement is reliable only to about ±4 km, by design: the public broker requires imprecise location.

### Gaps
- District assignment uses approximate reference points, not official boundary polygons. With one node, whose cell lies wholly in Pudong, this does not change the result.

## Caveats: what these maps cannot see (and why the Shanghai count is a floor)

### Takeaway
These counts cover only nodes whose packets reach **mqtt.meshtastic.org**, either by uplinking themselves or by being heard by a node that uplinks. They must also use the default primary channel and key, allow "OK to MQTT", and report an *imprecise* position. Chinese users often use the domestic MESS.HOST broker or no MQTT at all, so "1 node in Shanghai" is a lower bound on internet-visible nodes, not a measure of on-air activity.

### Cited Findings
- meshmap.net shows only position-reporting nodes heard by the official public MQTT server. Nodes must use the default primary channel and key, enable "OK to MQTT", and set location precision between 23.3 km and 364 m. — [meshmap.net README](https://raw.githubusercontent.com/brianshea2/meshmap.net/main/README.md)
- Liam Cottle's map subscribes to `msh/#` on the official broker and decrypts only packets on the default key. — [liamcottle/meshtastic-map README](https://raw.githubusercontent.com/liamcottle/meshtastic-map/master/README.md)
- MeshCN promotes the third-party domestic broker **MESS.HOST**, which has an AMap-based map, because the official broker is slow, drops connections, or is unreachable from China. Nodes on it are invisible to both global maps. — [MeshCN: 国内第三方 Meshtastic MQTT 服务器 (MESS.HOST)](https://meshcn.net/how-to-connect-to-messhost-third-party-china-mqtt-server/)
- MeshCN's tutorial recommends root topic `msh/CN` with region CN and map reporting on. Both mainland nodes on meshmap match this pattern. — [MeshCN: 如何设置 Meshtastic MQTT 功能](https://meshcn.net/how-to-connect-meshtastic-mqtt/); [meshmap.net/nodes.json](https://meshmap.net/nodes.json)
- Community sources describe Shanghai as a MeshCN "hot city", with fewer than 20 nodes per city on average. That is far more than the 1 node visible here. — [MeshCN 2024 年终回顾](https://meshcn.net/announcement-2024-last-day-annual/); see also `node_maps.md` in this folder.

### Inferences
- In the same dataset, Taiwan shows 275 nodes over 8 hours and 481 over 7 days, against 0–1 for every mainland city box. The gap of more than two orders of magnitude mostly measures **MQTT visibility**: access to the overseas broker, the `msh/TW` community norm of uplinking, and MediumFast map reporting. It does not measure the true ratio of radios on air. Taiwan's population and hobbyist base are also very different, so the ratio should not be read as a measure of adoption.
- To estimate Shanghai's real footprint, the next data source would be the MESS.HOST map, which this session could not reach or check. A second option is repeated meshmap snapshots over several days to catch nodes that uplink only intermittently.

### Gaps
- The MESS.HOST map or API was not queried; its host was not on the allowlist and its URL is unconfirmed. So no domestic-broker count is available.
- Only about 5 minutes of meshmap snapshots (three snapshots, 19:53–19:58Z) were collected. Nodes that uplink only at other times of day would be missed by meshmap, though not by Liam's 7-day window.
