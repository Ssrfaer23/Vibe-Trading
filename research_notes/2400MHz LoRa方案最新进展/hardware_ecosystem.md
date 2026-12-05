# 2.4 GHz and Dual-Band (Sub-GHz + 2.4 GHz) LoRa Hardware Ecosystem, as of December 2026

Research date: 2026-12-05. Prices are in the currency shown and dated to the source snapshot (most are retailer pages that were live in 2025–2026; exact capture dates are often unknown). Method note: in this session, direct fetches of muzi.works and linuxgizmos.com failed at the network level, so facts about those pages come from search-engine extracts of them plus the official Meshtastic docs (meshtastic.org), which could be fetched. Facts marked "vendor claim" have not been independently tested.

Chip background used throughout:
- Semtech **SX1280/SX1281**: 2.4 GHz-only LoRa/FLRC/GFSK transceiver with ranging, about +12.5 dBm at chip level — [Semtech SX1280](https://www.semtech.com/products/wireless-rf/lora-connect/sx1280); [CNX 2022](https://cnx-software.com/2022/08/30/esp32-board-supports-2-4ghz-lora-with-sx1280-rf-transceiver/?amp=1)
- Semtech **LR1121**: "third generation" multi-band LoRa and LR-FHSS transceiver covering 150–960 MHz sub-GHz, the 1.9–2.1 GHz S-band (satellite), 2.4 GHz ISM and 1.55 GHz L-band. Its 2.4 GHz PA is about +11.5 dBm — [Semtech LR1121](https://www.semtech.com/products/wireless-rf/lora-connect/lr1121); [Embit EMB-LR1121-e](https://embit.eu/?p=7832)
- LR1121 can switch bands but **cannot transmit and receive on both bands at the same time** — [LilyGO wiki T3-S3 LR1121](https://wiki.lilygo.cc/get_started/en/LoRa_GPS/T3-S3-LR1121/T3-S3-LR1121.html)
- Semtech **LR2021** ("LoRa Plus", 4th gen): dual-band sub-GHz + 2.4 GHz with high-speed FLRC. In 2026 it was appearing in eval kits — [CNX Feb 2026](https://www.cnx-software.com/2026/02/16/lr2021-lora-plus-board-combines-semtech-lr2021-and-nordic-nrf54l15-for-high-speed-flrc-and-lora-connectivity/)

---

## Q1. Muzi Works (spelled "muzi ᴡᴏʀᴋꜱ", muzi.works; not "Muzy"): company, BASE platform, chips, power, price, openness, Data Slayer video

### Takeaway
Muzi Works is an Atlanta-based Meshtastic hardware maker linked to Simon Li. With Elecrow it launched the BASE system in December 2025. Base Uno is nRF52840 + SX1262, $25. Base Duo is nRF52840 + LR1121, sub-GHz + 2.4 GHz, $35. Super IO is an add-on with OLED, ceramic-antenna GPS, IMU, RTC, nav pad and buzzer, $32. Both base boards use TI's BQ25185 1 A solar-capable charger, which handles Li-ion/LiPo and LiFePO4. Meshtastic officially supports them through its Backer Program. The company publishes schematics/STEP files for the Base Duo and a CC BY-SA case. I found no crowdfunding; boards are sold directly and on Etsy. Data Slayer's video "This is a New Kind of Wireless" (25 Jan 2026) demonstrates dual-band Meshtastic on Base Duo.

### Cited Findings
**Company / people**
- A TABConf talk listing, "Muzi Works: off-grid mesh radios with Meshtastic", names the speaker as **Simon Li, Muzi Works (Atlanta)**. His title is not given — [TABConf GitHub issue #94](https://github.com/TABConf/8.tabconf.com/issues/94)
- Jeff Geerling writes that "Simon from Muzi Works" offered him units of the **R1 and H1**, the company's pre-built Meshtastic nodes — [Jeff Geerling, 2024](https://www.jeffgeerling.com/blog/2024/getting-started-meshtastic/)
- Other Muzi products include the R1 Neo (YouTube "First Look: Muzi Works R1 Neo"). The muzi.works shop also resells Elecrow's ThinkNode M5 — [YouTube](https://m.youtube.com/watch?v=tLpbhBh6BlI); [muzi.works ThinkNode M5](https://muzi.works/products/elecrow-thinknode-m5)
- Muzi Works and **Elecrow** jointly announced the Meshtastic BASE board system. LinuxGizmos posted the announcement on **11 Dec 2025** — [LinuxGizmos](https://linuxgizmos.com/muzi-unveils-launches-modular-base-board-system-for-meshtastic-mesh-networking/) (via search extract); [electronics-lab](https://www.electronics-lab.com/news/meshtastic-base-board-adds-super-io-and-dual-band-mesh-support/)

**Base Uno (single-band)**
- nRF52840 MCU (BLE 5), Elecrow **nRFLR1262** module with **Semtech SX1262**, 868 or 915 MHz, 2 MB QSPI flash. Connectors: USB-C, QWIIC/STEMMA QT, 25 header pins at 0.1", and a 3-pin Molex PicoBlade (1.25 mm) battery connector. User and reset buttons. 42 × 32 mm, 10 g — [Meshtastic docs: muzi BASE](https://meshtastic.org/docs/hardware/devices/muziworks/muzi-base/)
- Price **$25**. One muzi.works collection page showed a temporary sale price of $20 — [electronics-lab](https://www.electronics-lab.com/meshtastic-base-board-adds-super-io-and-dual-band-mesh-support/); [muzi.works collection](https://muzi.works/collections/meshtastic-boards) (via search extract)

**Base Duo (dual-band, 2.4 GHz)**
- nRF52840. Uses the Elecrow **nRFLR1121** module with the **Semtech LR1121** (sub-GHz and 2.4 GHz); band options are 868, 915 MHz or 2.4 GHz (worldwide). **8 MB QSPI flash**. Same connectors, size (42 × 32 mm) and weight (10 g) as the Uno — [Meshtastic docs](https://meshtastic.org/docs/hardware/devices/muziworks/muzi-base/)
- Vendor specs: **U.FL connector for 2.4 GHz and SMA for sub-GHz**. **Max TX power 20 dBm sub-GHz / 11.5 dBm at 2.4 GHz** — [muzi.works Base Duo](https://muzi.works/products/base-duo) (via search extract)
- Vendor claim: at short range, 2.4 GHz gives "50–100 kbps at 200–400 meters", up to 12× faster than Meshtastic's Short Turbo preset. The vendor also notes "SF5 and GFSK are not supported by Meshtastic... yet!" — [muzi.works Base page](https://muzi.works/pages/base); [muzi.works Base Duo](https://muzi.works/products/base-duo) (via search extracts)
- Price **$35 USD** — [muzi.works Base Duo](https://muzi.works/products/base-duo); [electronics-lab](https://www.electronics-lab.com/meshtastic-base-board-adds-super-io-and-dual-band-mesh-support/). Also sold pre-flashed with Meshtastic on Etsy — [Etsy listing](https://www.etsy.com/listing/4527420257/base-duo-pre-flashed-with-official)
- The Elecrow nRFLR1121 module sells on its own for about **$14.90–$22.99**. Max TX listings vary between +20, +21 and +22 dBm. Elecrow's catalogue only confirms 868/915 MHz for the module — [Elecrow nRFLR1121 datasheet](https://elecrow.com/download/product/CIL13621X/nRFLR1121_Datasheet_V1.0.pdf); [RobotShop](https://www.robotshop.com/products/elecrow-nrflr1121-wireless-transceiver-module-integrates-nordic-nrf52840-semtech-lr1121); [Elecrow wiki](https://elecrow.com/wiki/Elecrow_NRFLR1121_Wireless_Transceiver_Module.html)

**Power / solar / battery (both boards)**
- Power can come from solar, USB or battery. Charger IC with **Li-ion/LiPo and LFP (LiFePO4)** support, PowerPath with VDPM, and voltage/thermal protection. I/O: 8 GPIO, 2 PWR IO, UART, I2C — [Meshtastic docs](https://meshtastic.org/docs/hardware/devices/muziworks/muzi-base/)
- The Meshtastic page and LinuxGizmos write the charger as "BQ28185". Other coverage names the **TI BQ25185**, so "BQ28185" looks like a typo — [Meshtastic docs](https://meshtastic.org/docs/hardware/devices/muziworks/muzi-base/); [embedsbc](https://www.embedsbc.com/muzi-meshtastic-base-modular-lora-mesh-board/) (via search extract)
- TI BQ25185 specs: **1 A linear charger**, **3.0–18 V input operating range, 25 V tolerant**, input-voltage dynamic power management (VINDPM, which suits solar), and **Li-ion or LiFePO4** charge profiles (precharge/CC/CV). Datasheet SLUSF65, Oct 2023, revision A Jan 2026 — [TI BQ25185 product page](https://ti.com/product/BQ25185); [TI datasheet](https://www.ti.com/document-viewer/lit/html/SLUSF65)
- Field report: a small solar panel on PV+/GND brought a Base Uno's reported battery to about 96%. A separate build guide warns that a working mesh link does not prove a small panel can sustain the node — [LoRaMeshDevices first look](https://hub.lorameshdevices.com/blog/muzi-base-uno-a-first-look-at-a-tiny-solar-ready-meshtastic-node); [LoRaMeshDevices build guide](https://www.lorameshdevices.com/blog/meshtastic/diy-meshtastic-solar-node-muziworks-uno-full-build-guide.html)

**Super IO carrier/expansion board**
- Stacks on any Base board. Adds a **1.12-inch 128×128 OLED**, **GPS module with ceramic antenna**, Seiko RTC, 9-axis IMU, navigation pad and buzzer. Basic soldering is required. Price **$32** (sale $25 seen) — [electronics-lab](https://www.electronics-lab.com/meshtastic-base-board-adds-super-io-and-dual-band-mesh-support/); [muzi.works Super IO](https://muzi.works/products/super-io) (via search extract)
- The Meshtastic docs only say it has "built-in GPS", display connectivity and extended IO headers, and is compatible with Uno/Duo — [Meshtastic Super IO](https://meshtastic.org/docs/hardware/devices/muziworks/muzi-base/super-io/)

**Firmware / openness / sales channel**
- "Both Base Uno and Base Duo are fully supported by Meshtastic through the Backer Program". The firmware file is `firmware-muzi-base-X.X.X.uf2`. The docs list an "open source case design" — [Meshtastic docs](https://meshtastic.org/docs/hardware/devices/muziworks/muzi-base/)
- The muzi.works "BASE System – Downloads and Source Code" page lists a **Base Duo schematic (PDF), KiCad footprint, mechanical drawing (PDF) and Base board 3D CAD (STEP)**. The SuperBase case STEP files are licensed **CC BY-SA 4.0** — [muzi.works downloads](https://muzi.works/pages/base-system-downloads); [SuperBase Case](https://muzi.works/pages/superbase-case) (via search extracts)
- The Dec 2025 launch report said schematics and STEP files would be released to help with enclosure design (M2 mounting pattern) — [LinuxGizmos](https://linuxgizmos.com/muzi-unveils-launches-modular-base-board-system-for-meshtastic-mesh-networking/) (via search extract)
- Community enclosures exist, e.g. a Printables "Muzi Works Base Duo + Super IO Enclosure" — [Printables](https://www.printables.com/model/1608581-muzi-works-base-duo-super-io-enclosure?lang=it)
- MeshCore Ninja lists the Base Duo as a device — [meshcore.ninja](https://meshcore.ninja/device/muziworks-base-duo/)

**Data Slayer video**
- Data Slayer's video **"This is a New Kind of Wireless"** was uploaded **25 Jan 2026**. Its description covers dual-band LoRa (traditional sub-GHz plus a new 2.4 GHz band) tested on Muzi Works Base Duo boards, including setup, Meshtastic flashing and real-world testing. Data Slayer's storefront features the Base Duo — [YouTube](https://www.youtube.com/watch?v=u6qKu_PbNIY); [vigyata channel summary](https://vigyata.ai/@DataSlayerMedia)
- Other Muzi videos: "New Muzi Works Base for Meshtastic: Uno, Duo, & Super IO" and "Unboxing: muzi WORKS Uno & Duo" — [YouTube](https://www.youtube.com/watch?v=QTvI89N2a7o); [YouTube](https://www.youtube.com/watch?v=Fv6UqdXuaoQ)

### Inferences
- The details in the brief largely check out: nRF52840; SX1262 on the Uno and LR1121 on the Duo (**no SX1280 and no ESP32**); a wide-input, up to 1 A solar charger (BQ25185: 3–18 V, 1 A, VINDPM); LiFePO4 support; and Super IO with display, ceramic GPS antenna and buttons (nav pad).
- Base Duo's 2.4 GHz output (11.5 dBm) is chip-limited by the LR1121 with no external PA. Its 2.4 GHz range will therefore be much shorter than PA-equipped SX1280 boards (about 20 dBm). The vendor pitches it as a short-range, high-throughput tier, not a long-range one.
- "Open source" here is partial. Schematic PDF, footprint and STEP files are published, but I found no evidence of full KiCad source or a stated hardware license for the boards themselves; only the case is CC BY-SA.

### Gaps
- Simon Li's exact role (founder/CEO?) is not stated in any source I found. The Atlanta location comes from the TABConf listing only.
- I could not watch or transcribe the Data Slayer video, so its specific test results (range, throughput) are unverified.
- I found no Crowd Supply, Kickstarter or Tindie campaign for the BASE system; it appears to be sold directly (muzi.works, msh.to links, Etsy). Absence of evidence is not proof.
- I could not confirm stock levels as of Dec 2026, or whether Meshtastic has since added SF5/GFSK support.
- The exact Super IO GPS module part number and the solar input connector rating are unknown.

---

## Q2. LilyGO: SX1280 and LR1121 products

### Takeaway
LilyGO has the broadest 2.4 GHz LoRa catalogue among maker brands. It offers SX1280 boards with and without a PA (T3-S3, and the older T3 V1.8 from 2022) and several LR1121 dual-band products: T3-S3 LR1121, T-Lora Dual LR, T-Display S3 Pro LR1121, the T-Lora Pager LR1121 variant, and a LoRa-Shield for T-ETH-Elite. I found no LR1121/SX1280 variant of the T-Beam, T-Deck or T-Echo; those use the SX1262.

### Cited Findings
- **T3 V1.8 SX1280 (2022)**: ESP32 + SX1280 board, **$27.18** plus shipping on AliExpress in Aug 2022, power output listed as +12.5 dBm (chip level) — [CNX 30 Aug 2022](https://cnx-software.com/2022/08/30/esp32-board-supports-2-4ghz-lora-with-sx1280-rf-transceiver/?amp=1)
- **T3-S3 SX1280 PA**: ESP32-S3 + SX1280 with PA (FEM) and 0.96" OLED. Set the chip to 2–5 dBm for about **20 dBm output**; above 5 dBm at the chip can damage the FEM. Price **€28.75** incl. VAT (€23.76 ex), falling to €26.75 at 100 units, at Tinytronics. Tinytronics notes the Netherlands allows only 10 dBm EIRP at 2.4 GHz for this use — [Tinytronics](https://www.tinytronics.nl/en/development-boards/microcontroller-boards/with-lora/lilygo-t3-s3-lora-2.4ghz-esp32-s3-sx1280-with-pa-0.96-inch-oled-display); [Bot'n Roll H658](https://botnroll.com/en/esp32/5061-t3-s3-esp32-s3-lora-sx1280-2-4g-with-pa-w-oled-0-96-lilygo-h658.html)
- **T3-S3 V1.0 SX1280 (non-PA)** is listed on Tindie by LilyGO — [Tindie](https://www.tindie.com/products/lilygo/t3-s3-v10-esp32-s3-lora-sx1280-24g)
- **T3-S3 LR1121**: ESP32-S3, dual-band LoRa (2.4 GHz plus 830–945 MHz on this SKU). Hardware revisions **V1.3 (Mar 2024)** and **V1.4 (Jun 2024)**. Arduino board "LilyGo T3-S3" with Radio-LR1121, RadioLib examples — [LilyGO wiki](https://wiki.lilygo.cc/get_started/en/LoRa_GPS/T3-S3-LR1121/T3-S3-LR1121.html)
- T3-S3 LR1121 price: **$23.98** at the LILYGO store (Hackster, "sub-$25"); Tindie $23.53 for 1–29 units. 0.96" SSD1306 128×64 OLED (LinuxGizmos, Sep 2024) — [Hackster](https://www.hackster.io/news/lilygo-launches-the-sub-25-t3-s3-lr1121-esp32-s3-lora-development-board-064e1a68f7b4); [Tindie](https://www.tindie.com/products/lilygo/lilygo-t3-s3-t-lr1121-esp32-development-board/); [LinuxGizmos](https://linuxgizmos.com/lilygo-t3-s3-lr1121-low-power-lora-transceiver-for-iot-applications/)
- A GitHub issue asks how the T3-S3 LR1121 routes its two antennas and whether both ports can be used at once — [LilyGo-LoRa-Series #235](https://github.com/Xinyuan-LilyGO/LilyGo-LoRa-Series/issues/235)
- **T-Lora Dual LR**: ESP32-S3R8 with **two LR1121 transceivers**. Launch price **$19.04**, including two 915 MHz and two 2.4 GHz antennas (LinuxGizmos). OpenELab sells it at €28.44 incl. VAT — [LinuxGizmos](https://linuxgizmos.com/dual-radio-t-lora-dual-supports-lora-at-150-960-mhz-and-2-4-ghz/) (via search extract); [OpenELab](https://openelab.io/de/products/lilygo-t-lora-dual-lr-915mhz)
- **T-Display S3 Pro LR1121** (CNX, **21 Jan 2026**): ESP32-S3R8 dev kit with sub-GHz + 2.4 GHz LoRa/(G)FSK plus an audio/voice kit. **$65.29** LilyGO store, $75 Amazon, $85.98 AliExpress. LilyGO's wiki says the LR1121 version has a 1.91" RM67162 AMOLED, while CNX's 2.33" figure applies to the earlier non-LoRa Pro — [CNX](https://www.cnx-software.com/2026/01/21/lilygo-t-display-s3-pro-lr1121-devkit-adds-sub-ghz-and-2-4ghz-lora-with-audio-support-to-esp32-s3-dev-board/); [LilyGO wiki](https://wiki.lilygo.cc/get_started/en/Display/T-Display-S3-Pro-LR1121/T-Display-S3-Pro-LR1121.html); [LilyGO store](https://lilygo.cc/products/t-display-s3-pro-lr1121)
- **T-Lora Pager**: ESP32-S3 handheld (CNX, Aug 2025). The **LR1121 variant [K257-04]** covers 868 + 915 MHz + 2.4 GHz. Other variants cost $87.35 (MeshCore-preloaded, LilyGO) and $108.97 (US 915 MHz at Rokland, including 27.5% tariff). The Meshtastic docs list only 915/868/433 MHz for the Pager — [CNX](https://www.cnx-software.com/2025/08/12/lilygo-t-lora-pager-is-an-esp32-s3-handheld-with-support-for-text-messaging-ai-motion-detection-and-nfc/); [OpenELab review](https://openelab.io/blogs/learn/lilygo-t-lora-pager-review-packed-with-features-you-cant-use-yet); [LilyGO MeshCore Pager](https://lilygo.cc/en-bg/products/t-lora-pager-meshcore); [Rokland](https://store.rokland.com/collections/meshtastic-all-in-one-handheld-units/products/lilygo-t-lora-pager-us-915-mhz-lora-esp32-s3-handheld-aiot-programmable-development-device-k257-01); [Meshtastic T-Pager](https://meshtastic.org/docs/hardware/devices/lilygo/tpager/)
- **LoRa-Shield for T-ETH-Elite**: offered with GPS and an LR1121, SX1262, SX1276 or SX1280 radio (433/868/915 MHz/2.4 GHz) — [AliExpress](https://www.aliexpress.us/item/3256807861662429.html)
- Meshtastic's LILYGO page lists the SX1280/LR1121 radio only for the **LoRa32 T3-S3** and the **T-Lora Pager (LR1121)**. T-Beam S3-Core/Supreme, T-Deck/Plus/Pro, T-Echo/T-Echo Plus, T-Watch S3 and the T5 e-paper boards all use the SX1262 — [Meshtastic LILYGO devices](https://meshtastic.org/docs/hardware/devices/lilygo/)

### Inferences
- LilyGO's 2.4 GHz entry point is about $20–30 per board (T3-S3 LR1121, T-Lora Dual LR, T3-S3 SX1280 PA). LR1121 boards give dual-band flexibility at about 11.5 dBm on 2.4 GHz. The SX1280 PA board gives about 20 dBm but is 2.4 GHz-only.
- T-Lora Dual LR, with two LR1121s, is the only off-the-shelf maker board I found that can run sub-GHz and 2.4 GHz at the same time, e.g. as a bridge.

### Gaps
- I found no LR1121/SX1280 T-Beam, T-Deck or T-Echo, nor any announced one.
- I found no 2026 price for the T-Lora Pager K257-04 (LR1121) SKU, and no LilyGO-stated 2.4 GHz TX power for its LR1121 boards beyond the chip limit.

---

## Q3. Heltec: any 2.4 GHz or LR1121 boards?

### Takeaway
As of Dec 2026 I found no Heltec product with an SX1280 or LR1121. Heltec's Meshtastic/MeshCore lineup (WiFi LoRa 32 V3/V4, Wireless Paper, Vision Master, RadioCore) uses the SX1262/SX127x.

### Cited Findings
- A Meshtastic board comparison table lists Heltec WiFi LoRa 32 V3.2, Wireless Paper and Vision Master with SX1262 or SX1276/78 radios; none has an SX1280/LR1121 — [Haruki's comparison table](https://harukitoreda.github.io/Meshtastic-Experiments/LoRa-Boards-Comparison-Table)
- Heltec's new RadioCore RC32 hardware (Meshtastic/MeshCore/Home Assistant) shows an **SX1262** module — [Ameridroid blog](https://ameridroid.com/blogs/ameriblogs/new-heltec-hardware-radiocore-mesh-nodes-and-lora-accessories)
- Data Slayer reviewed a Heltec V4, calling it "the most powerful Meshtastic board yet" (sub-GHz) — [vigyata channel summary](https://vigyata.ai/@DataSlayerMedia)

### Inferences
- Heltec appears to be sitting out 2.4 GHz LoRa for now, while LilyGO, Waveshare, Elecrow/Muzi and Seeed (modules) have moved.

### Gaps
- Several searches, including a site:heltec.org query, returned no Heltec 2.4 GHz product. I could not browse heltec.org directly to confirm.

---

## Q4. RAKwireless: WisBlock SX1280/LR1121 modules, WisMesh, 2.4 GHz gateways

### Takeaway
RAK's only clearly documented 2.4 GHz LoRa product is the **RAK5148** mini-PCIe 2.4 GHz concentrator: four SX1280s, 27 dBm, about $69. I found no current WisBlock node module with an SX1280 or LR1121. RAK4631, RAK13300 and RAK13302 are all SX1262 parts, and the WisMesh line is sub-GHz.

### Cited Findings
- **RAK5148 WisLink LPWAN 2.4 GHz Concentrator**: mini-PCIe card with **4× SX1280** (3 Rx, 1 Tx) controlled over SPI by an **STM32F446**. Optional u-blox ZOE-M8Q GPS. Up to **27 dBm** Tx and Rx sensitivity of **−132 dBm** at SF12/203 kHz. 3.3 V supply. Ships with a 2.4 GHz antenna — [RAK docs overview](https://docs.rakwireless.com/product-categories/wislink/rak5148/overview/); [RAK datasheet](https://docs.rakwireless.com/product-categories/wislink/rak5148/datasheet/)
- RAK5148 price **$69** at the RAK store; European resellers charge about €80 — [RAK store](https://store.rakwireless.com/products/2-4-ghz-mini-pcie-concentrator-module-for-lora-based-on-sx1280-rak5148); [Rokland](https://store.rokland.com/products/rakwireless-rak5148-2-4-ghz-mini-pcie-concentrator-module-for-lora-based-on-sx1280-510045)
- A RAK category page wrongly labels the RAK5148 "SX1301/SX1308 LoRa Core", conflicting with all other RAK pages — [RAK concentrator page](https://www.rakwireless.com/en-us/products/lora-concentrator-modules-for-lorawan-gateways)
- RAK's own article pitches the RAK5148 as using "the worldwide free 2.4 GHz band" — [RAK news](https://news.rakwireless.com/utilize-the-worldwide-free-2-4-ghz-band-for-your-lora-iot-projects-with-rak5148/amp/)
- RAK4631 = nRF52840 + **SX1262** — [RAK4631 datasheet](https://docs.rakwireless.com/product-categories/wisblock/rak4631/datasheet/). RAK13302 is a WisBlock LPWAN (SX1262-class) module — [RAK13302 datasheet](https://docs.rakwireless.com/product-categories/wisblock/rak13302/datasheet/)
- The RNode Firmware CE changelog mentions an updated "WisBlock SX1280 module PA curve", which suggests some WisBlock-format SX1280 hardware existed or was supported. The CE README itself lists the RAK4631 (SX1262) — [RNode CE v1.74](https://git.hackliberty.org/Git-Mirrors/RNode_Firmware_CE/src/tag/v1.74); [RNode CE README](https://git.hackliberty.org/Git-Mirrors/RNode_Firmware_CE/raw/branch/master/README.md)
- RAK's Meshtastic store collection (WisMesh nodes, gateways, antennas) shows no 2.4 GHz LoRa product in search results — [RAK Meshtastic collection](https://store.rakwireless.com/collections/meshtastic)

### Inferences
- RAK treats 2.4 GHz LoRa as a gateway/concentrator niche (RAK5148) rather than a maker or mesh node line. The proposed part numbers "RAK11160 / RAK3401 / RAK13300 variant" were not confirmed as 2.4 GHz products.

### Gaps
- I could not identify the specific "WisBlock SX1280 module" that RNode CE refers to, or confirm whether it is a RAK product. RAK5148 stock status in Dec 2026 is unconfirmed; one RAK doc page was about two years old.
- I found no RAK LR1121 module.

---

## Q5. Seeed Studio: Wio-LR1121, Wio-SX1262, XIAO, SenseCAP trackers, LR2021

### Takeaway
Seeed's 2.4 GHz-relevant parts are the **Wio-LR1121** module (Jul 2025; $6.99; sub-GHz, S-band and 2.4 GHz; about 11 dBm at 2.4 GHz) and the 2026 **Semtech LR2021 LoRa Plus evaluation kit** built on a XIAO nRF54L15 (about $105–153). Its SenseCAP T1000-E and Wio Tracker 1110 use the LR1110. I found no official Seeed XIAO + LR1121 product.

### Cited Findings
- **Wio-LR1121**: LR1121-based SMT module, **17 × 12 × 2.6 mm**, 24 pins. Covers sub-GHz (150–960 MHz), S-band (1.9–2.1 GHz) and 2.4 GHz ISM. IPEX version **$6.99**. A Wio-LR1121-N with on-board antenna was not yet on sale at the time of CNX's article (15 Jul 2025) — [CNX](https://www.cnx-software.com/2025/07/15/wio-lr1121-tiny-lora-module-supports-for-sub-ghz-s-band-and-2-4ghz-frequency-bands/); [Seeed product page](https://www.seeedstudio.com/Wio-LR1121-with-IPEX-antenna-connector-p-6479.html)
- Seeed datasheet output power: **20.33 dBm (862–930 MHz)** and **11.23 dBm (2.4–2.5 GHz)**. Electronics-Lab also lists the L-band (1.55 GHz) — [Seeed datasheet PDF](https://files.seeedstudio.com/Bazaar/product_pdf/113991415.pdf); [Electronics-Lab](https://www.electronics-lab.com/seeed-studio-wio-lr1121-iot-multi-band-lora-module-with-sub-ghz-2-4ghz-s-band-and-l-band-support/)
- A community (Flux.ai) design is a XIAO-compatible 915 MHz shield with the Wio-LR1121. It is not a Seeed product — [CNX/search summary of Flux project](https://www.flux.ai/drewscreations/seeed-studio-xiao-nrf54l15-sense.md)
- **Semtech LR2021 LoRa Evaluation Kit** (Wio-LR2021 + XIAO nRF54L15 + LoRa Plus expansion board + sub-GHz and 2.4 GHz antennas). Seeed price **$119** (US915). RobotShop $104.55 (EU868/US915) and $126.75 (CN490), including US tariffs. DigiKey (Semtech-branded LR2021EVK2X…) **$152.62**, about 11-week lead time — [RobotShop](https://www.robotshop.com/products/seeedstudio-semtech-lr2021-lora-evaluation-kit-us915-xiao-nrf54l15); [DigiKey](https://www.digikey.com/en/products/detail/semtech-corporation/LR2021EVK2XGS1/29746783); [CNX Feb 2026](https://www.cnx-software.com/2026/02/16/lr2021-lora-plus-board-combines-semtech-lr2021-and-nordic-nrf54l15-for-high-speed-flrc-and-lora-connectivity/)
- The Meshware directory marks the LR2021 kit **unsupported** by both Meshtastic and MeshCore — [meshware.net](https://meshware.net/)
- **SenseCAP Card Tracker T1000-E** (LR1110 + nRF52840): launch price **$39.90** (CNX, Sep 2024). Later £38.40 (The Pi Hut), $48.92 including tariffs (RobotShop) and ¥8,254 (Switch Science) — [CNX](https://www.cnx-software.com/2024/09/02/t1000-e-card-tracker-is-a-thin-credit-card-sized-gps-tracker-with-meshtastic-support/?amp=1); [The Pi Hut](https://thepihut.com/products/sensecap-card-tracker-t1000-e-for-meshtastic); [RobotShop](https://www.robotshop.com/products/sensecap-card-tracker-t1000-e-for-meshtastic)
- **Wio Tracker 1110** dev board: £29.70 (The Pi Hut); €25.60 ex VAT (DigiKey IE, 42-week lead time) — [The Pi Hut / DigiKey via search](https://www.digikey.ie/en/products/detail/seeed-technology-co-ltd/114993370/24814469)

### Inferences
- The T1000-E and Wio Tracker 1110 use the LR1110. From background knowledge (not verified in this session), the LR1110 does sub-GHz LoRa plus GNSS/Wi-Fi scanning but has no 2.4 GHz LoRa radio. These trackers should not be counted as 2.4 GHz LoRa devices.
- Seeed's $6.99 Wio-LR1121 is the cheapest certified-style dual-band module found. It lowers the bill-of-materials barrier for third-party dual-band boards.

### Gaps
- "Wio Tracker L1" with LR1121: I found no evidence of such a product.
- I found no SenseCAP product with an LR1121.

---

## Q6. Other board makers: Waveshare, Elecrow, Embit, RF Solutions

### Takeaway
Waveshare has become a significant LR1121 supplier: Core1121 modules and ESP32-S3-LR1121 boards, including a 1.54" OLED version at about $39. MeshCore has a pull request adding a Waveshare ESP32-S3-LR1121 variant. Elecrow sells the nRF52840 + LR1121 module used in Base Duo.

### Cited Findings
- **Waveshare Core1121 / Core1121-XF**: LR1121 module with through-holes and castellated edges (CNX, 22 Jul 2025). HF version 850–930 MHz, LF version 410–510 MHz, both plus 2.4 GHz and S-band; SPI host interface — [CNX](https://www.cnx-software.com/2025/07/22/core1121-sub-ghz-s-band-and-2-4ghz-lora-module-features-through-holes-and-castellated-edges/); [Waveshare](https://www.waveshare.com/product/core1121-xf.htm)
- **Waveshare ESP32-S3-LR1121 / -XF** boards; Waveshare publishes a Meshtastic tutorial for them — [Waveshare](https://www.waveshare.com/esp32-s3-lr1121.htm); [Waveshare Meshtastic tutorial](https://docs.waveshare.com/ESP32-S3-LR1121-XF/Meshtastic)
- **Waveshare ESP32-S3-LR1121-OLED-1.54**: **$38.99–39.99** at Waveshare; A$65.21 ex GST at Core Electronics (out of stock in the snapshot) — [Waveshare](https://www.waveshare.com/product/esp32-related/esp32-s3-lr1121-oled-1.54.htm); [Core Electronics](https://core-electronics.com.au/esp32-s3-lr1121-lora-development-board-with-1-54inch-oled-hf-with-battery.html)
- MeshCore PR #3574: "feat(variants): add Waveshare ESP32-S3-LR1121" — [GitHub PR](https://github.com/meshcore-dev/MeshCore/pull/3574)
- **Elecrow nRFLR1121** module, about $14.90–22.99 (see Q1) — [RobotShop](https://www.robotshop.com/products/elecrow-nrflr1121-wireless-transceiver-module-integrates-nordic-nrf52840-semtech-lr1121)
- **Embit EMB-LR1121-e**: up to +11.5 dBm at 2.4 GHz; U.FL or GSG pads for the 2.4 GHz antenna — [Embit](https://embit.eu/?p=7832)
- **RF Solutions LAMBDA80-24S**: SX1280 2.4 GHz module, −132 dBm sensitivity — [DigiKey](https://www.digikey.com/en/products/detail/rf-solutions/LAMBDA80-24S/9749701); [RS](https://se.rs-online.com/web/p/lpwan/1812483)

### Inferences
- In 2025–26 several mid-tier vendors (Waveshare, Seeed, Elecrow, NiceRF, Embit) released LR1121 modules. The LR1121 is becoming the default "dual-band" building block, replacing separate SX1262 + SX1280 designs.

### Gaps
- Whether MeshCore PR #3574 has been merged is unknown.

---

## Q7. Chinese module makers: Ebyte, NiceRF, Ai-Thinker and others

### Takeaway
Bare 2.4 GHz SX1280/SX1281 modules are cheap: about $6–10 for 20–27 dBm parts at LCSC/RobotShop. LR1121 dual-band modules cost about $11–21 depending on PA. Ebyte's E28 and NiceRF's LoRa1280/LoRa1281/LoRa1121 families dominate.

### Cited Findings
- **Ebyte E28-2G4M27S**: SX1280, **27 dBm (500 mW)**, SPI. LCSC about **$9.66 (1 pc) to $8.74 (100+)**; RobotShop $9.56; eBay about $19.59 — [LCSC C411312](https://lcsc.com/product-detail/Wireless-Modules_Chengdu-Ebyte-Elec-Tech-E28-2G4M27S_C411312.html); [eBay](https://ebay.com/itm/255039592013)
- **Ebyte E28-2G4M27SX**: SX1281, 500 mW. LCSC about **$6.17–6.81**; RobotShop $6.93 — [LCSC C5333988](https://www.lcsc.com/product-detail/C5333988.html); [RobotShop](https://www.robotshop.com/products/ebyte-e28-2g4m27sx-24ghz-sx1281-rf-transceiver-moduleextremely-low-current-consumption-in-low-power-mode)
- **Ebyte E28-2G4M20S**: 20 dBm (sources say SX1280 or SX1281). RobotShop **$5.83**; LCSC out of stock — [RobotShop](https://robotshop.com/products/ebyte-e28-2g4m20s-ebyte-20dbm-sx1281-long-range-8km-lora-transceiver); [LCSC C411311](https://www.lcsc.com/product-detail/C411311.html)
- Ebyte **E28-2G4T12S / E28-2G4T27SX**: UART (AT-command) versions — [eBay](https://www.ebay.de/itm/385508235854); [RobotShop](https://www.robotshop.com/products/botstore-e28-2g4t27sx-ebyte-semtech-sx1281-uart-7km-range-24ghz-27dbm-smd-25405mm-ce-rohs-fcc-lora-wireless-transmitter-rf-module-1)
- **NiceRF LoRa1280F27 / LoRa1281F27 / LoRa1280F27-TCXO**: SX1280/SX1281, **500 mW**, SPI; reseller range **$8.95–11.30** — [NiceRF](https://nicerf.com/lora-module/2-4ghz-lora-module-lora1281f27.html); [Tindie](https://www.tindie.com/products/nicerf/2pcs-lora1280f27-500mw-24g-lora-rf-module/); [reseller](https://china.org.ru/product/60825357830)
- **NiceRF LoRa1121**: LR1121, 160 mW, dual-band (433/470/868/915 MHz + 2.4 GHz); LCSC sub-GHz SKU about **$11.09–11.37** — [Tindie](https://www.tindie.com/products/nicerf/lora1121-160mw-lr1121-24ghz-s-ism-band-module); [LCSC](https://www.lcsc.com/product-image/C53243814.html)
- **NiceRF LoRa1121F33-2G4** (labelled "2W high-power"; 433/868/915 MHz SKUs): LCSC about **$20.66 (1 pc) / $20.14 (10+)**. There is also a LoRa1121F33-1G9 (S-band) SKU — [LCSC C53243929](https://www.lcsc.com/product-detail/C53243929.html); [Tindie](https://www.tindie.com/products/nicerf/lora1121f33-2g4-2w-semtechs-lr1121-lora-module/); [LCSC C53243923](https://www.lcsc.com/product-detail/C53243923.html)

### Inferences
- In "F33-2G4", "2W/33 dBm" most likely refers to the sub-GHz PA path. Whether 2.4 GHz is boosted is unverified, so check the datasheet before assuming 33 dBm at 2.4 GHz.
- Module costs ($6–10 for SX1280 with PA) are well below finished-board prices ($20–40), so the board premium is the MCU, display, battery and charging.

### Gaps
- Ai-Thinker: I found no Ai-Thinker 2.4 GHz LoRa module in this session.
- I could not confirm Ebyte's own list prices or any new 2026 Ebyte LR1121 module (e.g., an "E80" series).

---

## Q8. ExpressLRS and RC receivers as mass-market SX1280/LR1121 hardware

### Takeaway
FPV/RC is by far the largest-volume 2.4 GHz LoRa market. ExpressLRS 2.4 GHz receivers with the SX1280/SX1281 sell for about $12–25. LR1121-based multi-frequency and dual-band "Gemini Xrossband" receivers have brought sub-GHz + 2.4 GHz to RC at $12–46.

### Cited Findings
- **RadioMaster RP1 V2**: ExpressLRS 2.4 GHz, ESP8285 + **SX1281**. **$18.99** at the RadioMaster store, $24.99 at Pyrodrone — [RadioMaster](https://www.radiomasterrc.com/products/rp1-expresslrs-2-4ghz-nano-receiver); [GetFPV](https://www.getfpv.com/radios/radio-accessories/radiomaster-rp1-v2-expresslrs-2-4ghz-nano-receiver-w-65mm-ufl-t-antenna.html)
- **BetaFPV ELRS Micro Receiver**: ESP8285 + SX1280/SX1281, **$12.99** — [BetaFPV](https://betafpv.com/collections/all/products/elrs-micro-receiver)
- **RadioMaster XR1 Nano Multi-Frequency**: single **LR1121**, runs on 2.4 GHz or sub-GHz 900 MHz. **$11.99** official; $15.99 at GetFPV and RaceDayQuads — [RadioMaster](https://radiomasterrc.com/collections/all/products/xr1-nano-multi-frequency-expresslrs-receiver); [GetFPV](https://www.getfpv.com/radios/receivers/radiomaster-xr1-nano-multi-frequency-elrs-2-4ghz-sub-g-900mhz-dual-band-receiver.html)
- **RadioMaster XR4 Gemini Xrossband**: **twin LR1121**, simultaneous dual-band. **$39.99** (Progressive RC), $42.69 (NewBeeDrone), $45.99 (Pyrodrone) — [Progressive RC](https://www.progressiverc.com/products/radiomaster-xr4-gemini-elrs-receiver); [Pyrodrone](https://pyrodrone.com/collections/receivers/products/pre-order-radiomaster-xr4-gemini-xrossband-dual-band-expresslrs-receiver)
- **GEPRC Gemini Xrossband** (ELRS 2.4 GHz/915 MHz), about $59.99 at FPVFaster (AU) — [GetFPV](https://www.getfpv.com/geprc-gemini-xrossband-receiver-elrs-2-4ghz-915mhz.html); [FPVFaster](https://www.fpvfaster.com.au/products/geprc-gemini-xrossband-elrs-915m-expresslrs-2-4g-receiver)
- **iFlight ELRS Dualband** receiver, $20.45 — [iFlight](https://shop.iflight.com/ExpressLRS-ELRS-Dualband-Diversity-Receiver-Pro2300)

### Inferences
- ELRS receivers are the cheapest complete SX1280/LR1121 radios available, with an MCU included. They show that LR1121 dual-band hardware is now commodity at under $15. That volume probably helps LR1121 pricing and availability for mesh/IoT boards.
- "Gemini" in ELRS means dual-radio diversity/Xrossband (two radios at once), the same architecture as LilyGO's T-Lora Dual LR.

### Gaps
- I found no unit-volume figures for ELRS hardware, and no source on mesh firmware being ported to ELRS receivers.

---

## Q9. 2.4 GHz LoRaWAN / LoRa gateway hardware availability

### Takeaway
2.4 GHz gateway hardware is still niche and mostly from 2020–2022: the Semtech SX1280 3-channel reference design, RAK's RAK5148 mini-PCIe concentrator and Multitech's MTAC-LORA-2G4-3 card. ChirpStack Concentratord supports all three. LoRa 2.4 GHz is not a LoRa Alliance LoRaWAN-standard band. I found no MikroTik 2.4 GHz LoRa gateway.

### Cited Findings
- **Semtech SX1280ZXXXXGW1 / order code SX1280Z3DSFGW1**: "LoRa 2.4 GHz 3 Channels Single SF Reference Design". Receives three LoRa channels at once on one programmable SF, with **4× SX1280** (3 Rx, 1 Tx) and a USB interface. User guide Rev 1.0 dated **Apr 2020**; ETSI/FCC certification reports dated **2021-06-21**. The Semtech document list includes an item dated 2026-02-10 — [Semtech](https://www.semtech.com/products/wireless-rf/lora-core/sx1280zxxxxgw1); [Mouser user guide PDF](https://www.mouser.lt/pdfDocs/LoRa2G4_3ChannelsSingleSF_User_Guide_V1_0.pdf); [DigiKey](https://www.digikey.co.uk/en/products/detail/semtech-corporation/SX1280Z3DSFGW1/12508881)
- Reference design specs (distributor): sensitivity −116 dBm at SF7 and −129 dBm at SF12 (812.5 kHz bandwidth), **12 dBm max Tx** — [Mouser](https://gr.mouser.com/new/semtech/semtech-sx1280Z3dsfgw1-development-kit/)
- **RAK5148**: 4× SX1280, 27 dBm, $69 (see Q4) — [RAK store](https://store.rakwireless.com/products/2-4-ghz-mini-pcie-concentrator-module-for-lora-based-on-sx1280-rak5148)
- **Multitech MTAC-LORA-2G4-3**: mCard for the Conduit gateway. Usable in Network Server and Packet Forwarder modes since mPower 5.2.1; packet forwarder update 1.0.1. Marketing page says "now supporting LoRa 2.4 GHz. Samples available upon request." — [Multitech developer](https://www.multitech.net/developer/software/lora/mtac-lora-2g4-3/); [Multitech accessory cards](https://multitech.com/all-products/mcard-gateway-accessory-cards)
- ChirpStack Concentratord hardware support lists RAK5148, the Semtech 2.4 GHz reference design and Multitech MTAC-LORA-2G4 — [ChirpStack docs](https://www.chirpstack.io/docs/chirpstack-concentratord/hardware-support.html)
- Semtech: "LoRa at 2.4GHz is not a project supported by the LoRa Alliance® or any LoRaWAN protocol projects". Semtech's draft PHY proposes a three-channel plan (TTN-cited 2403/2425/2479 MHz) — [Semtech PHY 2G4 PDF](https://semtech.com/uploads/technology/LoRa/phy-layer-2g4.pdf); [Semtech physical layer proposal](https://lora-developers.semtech.com/library/tech-papers-and-guides/physical-layer-proposal-2.4ghz); [TTN forum](https://thethingsnetwork.org/forum/t/sx1280-2-4ghz-lora/45163)

### Inferences
- I found no new 2.4 GHz concentrator silicon (e.g., an SX1303-class part for 2.4 GHz) or new commercial 2.4 GHz gateway product in 2025–2026. Gateway-side progress has stalled while node-side dual-band (LR1121) has grown. Mesh firmware (Meshtastic, MeshCore) does not need LoRaWAN gateways, which explains why mesh is driving 2.4 GHz adoption rather than LoRaWAN.

### Gaps
- MikroTik: I found no 2.4 GHz LoRa product. Multitech MTAC-LORA-2G4-3 lifecycle and price are unknown; related 915 MHz MTAC cards are EOL or obsolete. RAK5148 stock in Dec 2026 is unconfirmed.

---

## Q10. Price ranges and trends; official 2.4 GHz support in Meshtastic, MeshCore and RNode

### Takeaway
Typical 2026 prices: bare SX1280 modules $6–10, LR1121 modules $7–21, dual-band dev boards $19–40, handheld/display devices $65–110, 2.4 GHz concentrators about $69. **Meshtastic** officially supports 2.4 GHz through the `LORA_24` region (2400–2483.5 MHz, 100% duty cycle, 10 dBm firmware cap). Supported boards: LilyGO LoRa32 T3-S3 (SX1280/LR1121), the T-Lora Pager (LR1121; 2.4 GHz not listed in its device docs) and Muzi Base Duo (LR1121). **Upstream MeshCore** had no 2.4 GHz support as of the latest evidence; it exists in forks and pending feature work. **RNode firmware** supports SX1280 boards (LilyGO T3S3 SX1280, openCom XL), but I found no LR1121 support.

### Cited Findings
**Meshtastic**
- `LORA_24`: "2.4 GHz band worldwide", 2400.0–2483.5 MHz, duty cycle 100%, power limit **10 dBm**, which is "the ceiling the firmware applies, not your national limit". No 2.4 GHz-specific presets are documented — [Meshtastic LoRa config](https://meshtastic.org/docs/configuration/radio/lora)
- Officially listed boards with SX1280/LR1121: **LoRa32 T3-S3** (SX1262/SX1276/SX1280/LR1121 options) and **T-Lora Pager** (LR1121) — [Meshtastic LILYGO](https://meshtastic.org/docs/hardware/devices/lilygo/)
- The older LILYGO TTGO LoRa community page lists an SX1280 radio "(Region LORA_24 worldwide use)" — [Meshtastic community LILYGO LoRa](https://meshtastic.org/docs/hardware/devices/community-supported/lilygo/lora/)
- **Muzi Base Uno/Duo** are "fully supported by Meshtastic through the Backer Program" — [Meshtastic muzi BASE](https://meshtastic.org/docs/hardware/devices/muziworks/muzi-base/)
- Forum: flash "T-LoRa T3-S3" and select LORA_24 for the SX1280 T3-S3 (user report) — [Meshtastic discourse](https://meshtastic.discourse.group/t/anyone-using-the-lilygo-sx1280-2-4g-lora/8674)
- LR11xx nodes cannot receive packets from legacy SX127x devices (unofficial doc) — [AU-Meshtastic](https://andrewsuggs465.github.io/AU-Meshtastic/documentation/microcontrollers)

**MeshCore**
- Feature request #2678 asks for LilyGO T-Watch S3 + T3S3 (LR1121/SX1280) support and a 2.4 GHz frequency plan. The author reports it verified on hardware with a three-node mesh at 2.4 GHz, and notes the **SX128x driver is currently excluded in the upstream repo** — [MeshCore #2678](https://github.com/meshcore-dev/MeshCore/issues/2678)
- A blog post (3 Jun 2026) reports a fork whose v0.2 showed **SX1280 to LR1121 cross-chip messaging at 2450 MHz**, with v0.3 in beta and a feature branch awaiting maintainer approval of #2678. It describes sub-GHz to 2.4 GHz "mesh bridges" (SX1262 plus LR1121) — [gaggl.com](https://gaggl.com/blogs/2026-06-03-lpwan-meshes-2-4ghz-and-the-rise-of-mesh-bridges/)
- The same developer's RFC calls anything with LR1121/SX1280 "WIP" — [MeshCore discussion #1736](https://github.com/meshcore-dev/MeshCore/discussions/1736)
- The ZephCore fork added 2.4 GHz for **LR2021** boards; both ends must be on the same band — [ZephCore 1.17.5b release](https://newreleases.io/project/github/liquidraver/ZephCore/release/1.17.5b-zephcore)
- MeshCore PR #3574 adds a Waveshare ESP32-S3-LR1121 variant — [GitHub](https://github.com/meshcore-dev/MeshCore/pull/3574)

**RNode / Reticulum**
- RNode firmware "supports all transceiver modules based on Semtech SX1276, SX1278, SX1262, SX1268 and SX1280". The LilyGO T3S3 v1.0 is listed with SX1262, SX1276 or **SX1280** — [RNode firmware mirror](https://git.hackliberty.org/Git-Mirrors/RNode_Firmware); [unsigned.io RNode firmware](https://unsigned.io/rnode_firmware)
- RNode CE lists the **openCom XL** (nRF52 with SX1262 + SX1280 running both modems at once) and LilyGO T3S3 SX1280 boards — [RNode CE v1.74](https://git.hackliberty.org/Git-Mirrors/RNode_Firmware_CE/src/tag/v1.74)
- I found no mention of LR1121 support in RNode or RNode CE sources — [RNode CE README](https://git.hackliberty.org/Git-Mirrors/RNode_Firmware_CE/raw/branch/master/README.md)

**Regulatory/market driver context (2026)**
- Hackaday (17 Sep 2026): FCC ISM rule concerns "may shatter LoRa mesh communities". MeshCore issue #945 notes US default 915 MHz settings may conflict with FCC §15.247 — [Hackaday](https://hackaday.com/2026/09/17/fcc-ism-rules-may-shatter-lora-mesh-communities/)

### Consolidated product landscape (Dec 2026)

| Product | Maker | MCU | LoRa radio(s) | Bands | 2.4 GHz TX (approx.) | Price (source date) | Status / release |
|---|---|---|---|---|---|---|---|
| Base Duo | Muzi Works + Elecrow | nRF52840 | LR1121 (Elecrow nRFLR1121) | 868/915 + 2.4 GHz | 11.5 dBm | $35 (muzi.works, 2026) | Shipping; launched Dec 2025; Meshtastic official |
| Base Uno | Muzi Works + Elecrow | nRF52840 | SX1262 | 868/915 | n/a | $25 (sale $20) | Shipping; Dec 2025 |
| Super IO | Muzi Works | (carrier) | none | n/a | n/a | $32 (sale $25) | Shipping; 1.12" OLED, ceramic GPS, IMU, RTC, nav pad |
| T3-S3 SX1280 PA | LilyGO | ESP32-S3 | SX1280 + PA | 2.4 GHz | ~20 dBm | €28.75 (Tinytronics) | Shipping |
| T3 V1.8 SX1280 | LilyGO | ESP32 | SX1280 | 2.4 GHz | 12.5 dBm | $27.18 (Aug 2022) | Legacy |
| T3-S3 LR1121 | LilyGO | ESP32-S3 | LR1121 | sub-GHz + 2.4 | ~11.5 dBm (chip) | $23.98 (LilyGO) | Shipping; V1.3 Mar 2024, V1.4 Jun 2024 |
| T-Lora Dual LR | LilyGO | ESP32-S3R8 | 2× LR1121 | sub-GHz + 2.4 at once | ~11.5 dBm | $19.04 launch; €28.44 (OpenELab) | Shipping |
| T-Display S3 Pro LR1121 | LilyGO | ESP32-S3R8 | LR1121 | sub-GHz + 2.4 | chip | $65.29 (Jan 2026) | Shipping; Jan 2026 |
| T-Lora Pager K257-04 | LilyGO | ESP32-S3 | LR1121 | 868/915 + 2.4 | chip | n/a (other SKUs $87–109) | Shipping (Aug 2025 launch) |
| ESP32-S3-LR1121-OLED-1.54 | Waveshare | ESP32-S3 | LR1121 | HF/LF + 2.4 | chip | $38.99–39.99 | Shipping |
| Core1121 / -XF | Waveshare | none (module) | LR1121 | HF or LF + 2.4 | chip | n/a | Shipping (Jul 2025) |
| Wio-LR1121 | Seeed | none (module) | LR1121 | sub-GHz, S, 2.4 | 11.23 dBm | $6.99 | Shipping (Jul 2025) |
| LR2021 LoRa Eval Kit | Seeed/Semtech | XIAO nRF54L15 | LR2021 | sub-GHz + 2.4 | n/a | $104–153 | Eval kit (2026); no mesh firmware support |
| nRFLR1121 module | Elecrow | nRF52840 | LR1121 | 868/915 (+2.4 chip-capable) | n/a | $14.90–22.99 | Shipping |
| E28-2G4M27S | Ebyte | none (module) | SX1280 | 2.4 | 27 dBm | $9.66 (LCSC) | Shipping |
| E28-2G4M20S | Ebyte | none (module) | SX1280/1 | 2.4 | 20 dBm | $5.83 (RobotShop) | Mixed stock |
| LoRa1281F27 | NiceRF | none (module) | SX1281 | 2.4 | 27 dBm | $8.95–11.30 | Shipping |
| LoRa1121 / F33-2G4 | NiceRF | none (module) | LR1121 (+PA) | sub-GHz + 2.4 | chip (PA likely sub-GHz) | $11.09 / $20.66 (LCSC) | Shipping |
| RAK5148 | RAKwireless | STM32F446 | 4× SX1280 | 2.4 | 27 dBm | $69 | Listed; stock unverified |
| SX1280Z3DSFGW1 | Semtech | (ref design) | 4× SX1280 | 2.4 | 12 dBm | n/a | Reference design (2020–21) |
| MTAC-LORA-2G4-3 | Multitech | (mCard) | SX1280-based | 2.4 | n/a | n/a | "Samples on request"; lifecycle unknown |
| RP1 V2 (ELRS) | RadioMaster | ESP8285 | SX1281 | 2.4 | n/a | $18.99 | Shipping |
| XR1 Nano | RadioMaster | ESP32-class | LR1121 | 2.4 or 900 | n/a | $11.99 | Shipping |
| XR4 Gemini Xrossband | RadioMaster | n/a | 2× LR1121 | 2.4 + 900 at once | n/a | $39.99–45.99 | Shipping |

### Inferences
- **Price trend:** LR1121 dual-band hardware fell from "premium" to parity with SX1262 boards. A T3-S3 LR1121 at $24 or a T-Lora Dual LR at $19 compares with typical SX1262 nodes, and Base Duo costs $10 more than Base Uno. The cost gap is now small, so firmware support is the main remaining barrier to adoption.
- **Tech trend:** Mesh hardware is shifting from SX1280-only boards (2.4 GHz-only, with PA) to LR1121 dual-band boards (lower 2.4 GHz power, about 11.5 dBm, but one radio covers both bands). LR2021 eval kits signal the next step.
- **Firmware cap:** Meshtastic's 10 dBm LORA_24 ceiling means the 20 dBm PA on SX1280 boards gives no advantage under stock Meshtastic settings. That favors LR1121 boards for Meshtastic 2.4 GHz use.
- **Regulation:** The 2026 FCC §15.247 concerns around US 915 MHz mesh defaults may push US communities toward 2.4 GHz LoRa as a worldwide, license-free alternative. This is an inference from the Hackaday report, not a documented outcome.

### Gaps
- I could not confirm whether MeshCore merged 2.4 GHz support upstream after mid-2026; the latest evidence shows it pending in issue #2678 and in forks.
- I found no official RNode LR1121 support, and no Meshtastic statement of which modem presets apply to LORA_24.
- Most prices are retailer snapshots with unknown capture dates and may not reflect Dec 2026 pricing or tariffs.
