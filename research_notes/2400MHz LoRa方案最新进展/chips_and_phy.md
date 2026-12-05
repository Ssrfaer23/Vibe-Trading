# 2.4 GHz LoRa: Silicon and Physical Layer (status as of December 2026)

> Method note: in this session, WebFetch could not reach semtech.com, mouser.com or files.seeedstudio.com (DNS blocked by the sandbox network policy). Every number below therefore comes from search-engine extraction of the cited pages (datasheet PDFs, press releases, papers), not from a direct read of the full PDFs. Datasheet values that differ between revisions are flagged. "DS" = datasheet claim, "FIELD" = field measurement, "SIM" = model/simulation, "VENDOR" = module-maker marketing claim. Where I did my own arithmetic it is labelled "computed".

## 1. Semtech SX1280 / SX1281 / SX1282 (first-generation 2.4 GHz LoRa, ~2017)

### Takeaway
The SX128x family is still the main 2.4 GHz LoRa silicon. It offers LoRa SF5–SF12 at 203/406/812/1625 kHz (0.476–202 kbps), plus FLRC (up to 1.3 Mbps), GFSK and BLE, with +12.5 dBm TX and a best sensitivity of −132 dBm (SF12/203 kHz, high-sensitivity mode). The SX1280 adds a time-of-flight ranging engine, which the SX1281 drops. Distributors still list the SX1280 as Active in 2026. I found no NRND or EOL notice, and Semtech has not named a direct 2.4 GHz-only successor.

### Cited Findings
**Family and positioning**
- The SX1280 is Semtech's 2.4 GHz transceiver with ranging, aimed at uses such as two-way remote control with relay-attack security. The SX1281 is the same transceiver without ranging. Both cover 2400–2500 MHz with GFSK, LoRa, FLRC and BLE PHYs (DS) — [Semtech wireless selector guide](https://www.semtech.com/uploads/common/SG-SEMTECH-WSP.pdf); [Semtech SX1281 page](https://www.semtech.com/products/wireless-rf/lora-connect/sx1281)
- **SX1282 exists.** The combined "SX1280/SX1281/SX1282 Data Sheet Rev 3.0 (DS.SX1280-1-2.W.APP)" revision history says the SX1282 was added to the family together with "Advanced Ranging" functionality. Its exact feature delta (power, package, ranging modes) was not visible in the search extracts — [TME-hosted SX128x DS Rev 3.0](https://www.tme.eu/Document/1042f35a88b6ee421559d19923804032/SX128x.pdf); [Octopart mirror](https://datasheet.octopart.com/SX1280IMLTRT-Semtech-datasheet-138819596.pdf)
- Datasheet lineage: Rev 1.1 (May 2017), Rev 2.2 (May 2018), Rev 3.2 (March 2020), Rev 3.3 (re-hosted by distributors in 2025) — [Rev 1.1](https://co.mouser.com/datasheet/2/761/sx1280_81-1278114.pdf); [Rev 2.2](https://www.mouser.com/datasheet/2/761/DS_SX1280-1_V2.2-1511144.pdf); [Rev 3.2](https://mm.digikey.com/Volume0/opasdata/d220001/medias/docus/483/SX1280-81_Rev3.2_Mar2020.pdf); [Rev 3.3](https://shop.richardsonrfpd.com/docs/rfpd/DS_SX1280-1_V3_3.pdf)

**LoRa modem (DS)**
- Spreading factors SF5–SF12. Bandwidths 203.125 / 406.25 / 812.5 / 1625 kHz. Raw bitrate at CR 4/5 runs from 0.476 kbps (SF12, 203 kHz) to 202 kbps (SF5, 1625 kHz) — [SX128x DS via search extract](https://www.tme.eu/Document/1042f35a88b6ee421559d19923804032/SX128x.pdf); [Rev 2.2](https://www.mouser.com/datasheet/2/761/DS_SX1280-1_V2.2-1511144.pdf)
- Sensitivity, low-power RX mode: at 203 kHz it runs from −109 dBm (SF5) to −130 dBm (SF12); at 1625 kHz from −99 dBm (SF5) to −120 dBm (SF12) — [SX128x DS](https://www.tme.eu/Document/1042f35a88b6ee421559d19923804032/SX128x.pdf)
- Sensitivity, high-sensitivity (LNA-boost) mode: −132 dBm at SF12/203 kHz, the headline figure. SF7/1625 kHz is −108 dBm. The revision history records a change for "RFSHS_L, SF7, BW=1625 kHz" from −109 to −108 dBm, and other revisions list LP-mode SF7/1625 kHz as −106 or −108 dBm. **Revisions disagree by 1–2 dB**, so check the revision you design against — [SX1280 DS Rev 2.2](https://www.mouser.com/datasheet/2/761/DS_SX1280-1_V2.2-1511144.pdf); [SX128x DS](https://www.tme.eu/Document/1042f35a88b6ee421559d19923804032/SX128x.pdf)
- LoRa co-channel rejection is quoted as 19.5 dB (DS) — [SX128x DS via search extract](https://www.tme.eu/Document/1042f35a88b6ee421559d19923804032/SX128x.pdf)
- SF5 and SF6 were introduced with the SX1280. They use different sync-word values and an added fine-sync field compared with SF7+. Open-source PHY work measured SNR losses in line with the higher SFs (FIELD/academic) — [TU Berlin, Rösler et al. 2026 (open-source)](https://www.tkn.tu-berlin.de/bib/roesler2026open-source/roesler2026open-source.pdf)

**FLRC / GFSK / BLE (DS + academic)**
- FLRC 1.3 Mbps: −97 dBm sensitivity at 2.4 MHz bandwidth (Rev 2.2). Rev 3.2 (2020) corrected the FLRC sensitivity specification to the 1.2 MHz bandwidth value — [Rev 2.2](https://www.mouser.com/datasheet/2/761/DS_SX1280-1_V2.2-1511144.pdf); [Rev 3.2](https://media.digikey.com/pdf/Data%20Sheets/Semtech%20PDFs/SX1280-81_Rev3.2_Mar2020.pdf)
- FLRC bitrates span 260 kbps to 1.3 Mbps, and GFSK runs up to 2 Mbps. An open-source OpenFLRC paper (PMC, 2025/26) measured GFSK at 2 Mbps around −89 dBm, an ~8 dB penalty against FLRC (academic, not DS). Its 500 mW PA build draws ~700 mA in TX, a board figure rather than a chip figure — [OpenFLRC, PMC13693079](https://pmc.ncbi.nlm.nih.gov/articles/PMC13693079)
- The GFSK modem supports both generic GFSK packets and BLE packets (DS) — [Rev 2.2](https://www.mouser.com/datasheet/2/761/DS_SX1280-1_V2.2-1511144.pdf)

**Power and current (DS)**
- TX: up to +12.5 dBm from the integrated high-efficiency PA — [Rev 2.2](https://www.mouser.com/datasheet/2/761/DS_SX1280-1_V2.2-1511144.pdf)
- RX current in low-power mode: 5.5 mA at 203 kHz, 7.5 mA at 1625 kHz. In high-sensitivity mode: 6.2 mA at 203 kHz, 7.7 mA at 812 kHz, 8.2 mA at 1625 kHz — [SX128x DS](https://www.tme.eu/Document/1042f35a88b6ee421559d19923804032/SX128x.pdf)
- TX current at 12.5 dBm: I did not get a chip-level figure. Ebyte's E28-2G4M12S module manual lists **45 mA** at its 12.5 dBm setting (module-level, includes the module's own losses) — [E28-2G4M12S manual](https://static.maritex.eu/file/display/3gqA_fcrfkQaTnwj2iZuSgqUPoiRKk9v/E28-2G4M12S.pdf)

**Ranging engine**
- The SX1280 carries a hardware time-of-flight ranging engine. Semtech documents it in AN1200.29 ("Introduction to Ranging with the SX1280") and AN1200.50 ("SX1280 Ranging Protocol"). The SX1282 adds "Advanced Ranging" — [Rev 2.2 TOC](https://www.mouser.com/datasheet/2/761/DS_SX1280-1_V2.2-1511144.pdf); [SX128x DS Rev 3.0](https://www.tme.eu/Document/1042f35a88b6ee421559d19923804032/SX128x.pdf)
- Ebyte sells a UART ranging module, the E280-2G4T12S (SX1280, LoRa/FLRC/GFSK, 12 dBm, 3 km test distance, 1–2 Mbps air rate) (VENDOR) — [Ebyte E280-2G4T12S](https://www.ebyte.com/product/1510.html); [Ebyte ranging app note](https://www.ebyte.com/news/4997.html)

**Application notes on coexistence (DS)**
- AN1200.30 "Wi-Fi Immunity of LoRa at 2.4 GHz" (December 2018) and AN1200.44 (Bluetooth immunity) are listed on the SX1280 product page — [Semtech SX1280 page](https://www.semtech.com/products/wireless-rf/lora-connect/sx1280)

**Lifecycle (late 2026)**
- Future Electronics lists the SX1280IMLTRT as "Part Status: Active". Lisle Apex lists it as Active with 8,599 units in stock. Octopart shows "Production", with data about 6 months old — [Future Electronics](https://www.futureelectronics.com/p/semiconductors--wireless-rf--transceiver-ics/sx1280imltrt-semtech-4082902); [Lisle Apex](https://www.lisleapex.com/series-sx1280); [Octopart](https://octopart.com/sx1280imltrt-semtech-81226188)
- Semtech product pages give no lifecycle status. The SX1280 dev-kit page carries a document dated 2026-02-10, which shows ongoing support activity — [IoT Field Guide](https://www.theiotfieldguide.com/platforms/semtech/); [Semtech SX1280ED1ZHP](https://www.semtech.com/products/wireless-rf/lora-connect/sx1280ed1zhp)

### Inferences
- Link budget, bare SX1280 at best settings (computed): +12.5 dBm − (−132 dBm) = **144.5 dB**. At SF12/1625 kHz in LP mode: 12.5 + 120 = 132.5 dB.
- Sensitivity loses ~3.3 dB per bandwidth doubling (10 dB from 203 to 1625 kHz). By interpolation, SF12/812 kHz in LP mode is about −123 to −124 dBm. This is my interpolation, not a datasheet value.
- The roughly 9-year-old SX1280 is still the default 2.4 GHz LoRa die in ExpressLRS and in Ebyte/NiceRF modules (see §4–5). Strong supply looks likely through 2027, but that is inference without a Semtech lifecycle statement.

### Gaps
- Exact SX1282 feature differences, its availability, and whether it ever reached broad distribution.
- Chip-level SX1280 TX current at +12.5 dBm and at 0 dBm, and sleep current. The full electrical table was not retrievable.
- The SX1280 per-SF demodulator SNR-limit table. By analogy with SX127x/SX126x the usual values are −7.5 dB at SF7 stepping −2.5 dB per SF to −20 dB at SF12 ([Mobilefish](https://www.mobilefish.com/download/lora/lora_part16.pdf); SX1262 SF12 −20 dB per [arXiv 2605.17063](https://arxiv.org/pdf/2605.17063)). The SX1280's own figures, especially for SF5/SF6, were not confirmed.
- Ranging accuracy figures (metres, 1σ) from AN1200.29 / AN1200.50.
- Unit pricing.

## 2. Semtech LR1110 / LR1120 / LR1121 (third-generation "LoRa Connect" multi-band)

### Takeaway
The LR1121 (and the LR1120 before it) puts sub-GHz (150–960 MHz, up to +22 dBm), 2.4 GHz ISM (2400–2500 MHz, about +11.5–13 dBm) and licensed S-band (about 1.9–2.1/2.2 GHz, for LoRa-to-satellite) on one die. That is what most "dual-band LoRa" modules from 2023–2026 are built on. Its 2.4 GHz performance is roughly SX1280-class or slightly weaker, and it does not offer the SX1280's FLRC/BLE/ranging features as far as I found. The LR1110 is the older sub-GHz-only part.

### Cited Findings
- Semtech calls the LR1121 its "third generation ultra-low power LoRa transceiver" covering sub-GHz, 2.4 GHz and satellite bands. The product table lists 150–960 MHz, 1525–1660 MHz (L-band), 1900–2100 MHz (S-band) and 2400–2500 MHz (DS) — [Semtech LR1121 page](https://www.semtech.com/products/wireless-rf/lora-connect/lr1121); [Hackster](https://www.hackster.io/news/semtech-unveils-the-lr1121-lora-transceiver-with-sub-ghz-2-4ghz-and-s-band-satellite-connectivity-48a8fc5505e2)
- The LR1121 datasheet lists S-band LoRa as 1900–2200 MHz. Seeed's Wio-LR1121 article gives S-band as 2.1–2.3 GHz. **Sources conflict on the S-band edge** — [LR1121 DS Rev 1.2](https://shop.richardsonrfpd.com/docs/rfpd/LR1121_DS_H1_V1_2.pdf); [LR1121 DS Rev 2.0](https://www.hy-line-group.com/products/hcp/datasheet/semtech/lr1121-datasheet.pdf); [CNX on Wio-LR1121](https://www.cnx-software.com/2025/07/15/wio-lr1121-tiny-lora-module-supports-for-sub-ghz-s-band-and-2-4ghz-frequency-bands/)
- 2.4 GHz TX power: Semtech's product page says "+11.5 dBm in the 2.4 GHz band". A datasheet-derived LCSC listing says "+13 dBm (pin RFIO_HF) for 2.4 GHz ISM band and S-band". Waveshare's Core1121 lists −18 to +13 dBm, and Seeed's Wio-LR1121 module lists 11 dBm max at 2.4 GHz. Sub-GHz is +22 dBm — [Semtech LR1121](https://www.semtech.com/products/wireless-rf/lora-connect/lr1121); [LCSC LR1121IMLTRT](https://www.lcsc.com/product-detail/C7498014.html); [Waveshare Core1121](https://www.waveshare.com/product/core1121-xf.htm); [CNX Wio-LR1121](https://www.cnx-software.com/2025/07/15/wio-lr1121-tiny-lora-module-supports-for-sub-ghz-s-band-and-2-4ghz-frequency-bands/)
- 2.4 GHz sensitivity (module-level): Waveshare gives −111 dBm at SF7 / CR4/5 / 800 kHz. One NiceRF piece claims "up to −129 dBm @ BW=406 kHz, SF=7", which is **implausibly good** against the SX1280's SF7 grid and should be treated as suspect (VENDOR) — [Waveshare Core1121](https://www.waveshare.com/product/core1121-xf.htm); [NiceRF LoRa1121](https://www.nicerf.com/news/lora1121-multi-band-wireless-communication-module.html)
- S-band sensitivity is quoted at about −132 dBm at SF12/125 kHz by module vendors. NiceRF's high-power LoRa1121F33-1G9 claims 0.8 W in the 1900–2000 MHz S-band (VENDOR) — [NiceRF LoRa1121F33-1G9](https://www.nicerf.com/news/lora1121f33-1g9-module.html); [Sekorm on NiceRF LoRa1121](https://en.sekorm.com/news/528583475.html)
- LR-FHSS on the LR1121 is transmit-only (VENDOR/secondary) — [CNX Wio-LR1121](https://www.cnx-software.com/2025/07/15/wio-lr1121-tiny-lora-module-supports-for-sub-ghz-s-band-and-2-4ghz-frequency-bands/)
- Murata's Type 2GT module (April 2024) describes the LR1121 as the successor to the LR1120 — [CNX on Murata Type 2GT](https://www.cnx-software.com/2024/04/03/murata-type-2gt-tiny-lora-module-semtech-lr1121-with-sub-ghz-ism-2-4ghz-satellite-s-band/)
- A Semtech product summary says 2.4 GHz support enables "higher data rates and common channel plans across the globe" — [Semtech LR1121](https://semtech.com/products/wireless-rf/lora-connect/LR1121)

### Inferences
- "Dual-band" in 2024–2026 marketing (Murata 2GT, Seeed Wio-LR1121, Waveshare Core1121, NiceRF LoRa1121) almost always means LR1121 silicon with **two separate RF ports**: an LF/HP port for sub-GHz at +22 dBm and an HF port shared by 2.4 GHz and S-band at about +11.5–13 dBm. It does not mean simultaneous two-band operation.
- The 2.4 GHz link budget of an LR1121 is about the same as an SX1280's, or 1 dB lower on TX power. The main reason to use the LR1121 at 2.4 GHz is one global SKU and satellite (S-band) fallback, not better 2.4 GHz range.
- The S-band path is for licensed LoRa-to-satellite services (e.g., S-band LEO IoT operators). It is not ISM and needs operator authorization.

### Gaps
- Exact LR1121 launch date. The Hackster article's date was unreliable; the Murata April 2024 article sets an upper bound.
- Official LR1121 2.4 GHz LoRa sensitivity table and its supported 2.4 GHz LoRa bandwidths (whether it supports 203–812 kHz like the SX1280, and whether 1625 kHz is included).
- Details of the LR1110 and LR1120 (GNSS/Wi-Fi-scan geolocation features, band coverage) were not confirmed in this session. Widely known but unverified here: LR1110 = sub-GHz + GNSS + Wi-Fi sniffing; LR1120 = LR1110 plus 2.4 GHz and S-band.

## 3. Semtech Gen 4 "LoRa Plus" (LR2021, LR2022, LR2012) and other 2025–2026 2.4 GHz chips

### Takeaway
The LR2021, launched 10 March 2025, sampling in September 2025 and in production from about October 2025, is Semtech's first Gen 4 "LoRa Plus" transceiver. It covers sub-GHz, 2.4 GHz ISM and S-band on one die, adds FLRC up to 2.6 Mbps (on both sub-GHz and 2.4 GHz), and claims LoRa up to 200 kbps with −142 dBm best sensitivity (SF12/125 kHz, sub-GHz). It is backward compatible with deployed LoRa. Its 2.4 GHz TX is still only about +12 dBm. Cost-reduced siblings followed: the LR2022 (dual-band) and LR2012 (sub-GHz), announced September 2025 and reported "in production" by August 2026. I found no non-Semtech 2.4 GHz LoRa silicon.

### Cited Findings
**LR2021 launch and features**
- Launched 10 March 2025 as "the first chip in the LoRa Plus family", using fourth-generation LoRa IP. It supports terrestrial and SATCOM networks across sub-GHz, 2.4 GHz ISM and licensed S-band. Modulations: FLRC up to 2.6 Mbps, LoRa up to 200 kbps, FSK, OOK, O-QPSK (802.15.4) and LR-FHSS. Best LoRa sensitivity is −142 dBm at SF12/125 kHz. Semtech says it is "backward compatible with previous LoRa devices, ensuring seamless LoRaWAN compatibility" — [Semtech press release](https://www.semtech.com/company/press/semtech-launches-lora-plus-lr2021-transceiver-with-lora-gen-4-technology); [Business Wire](https://www.businesswire.com/news/home/20250310696498/en/Semtech-Launches-LoRa-Plus-LR2021-Transceiver-with-LoRa-Gen-4-Technology); [Nasdaq](https://www.nasdaq.com/press-release/semtech-launches-lora-plustm-lr2021-transceiver-lorar-gen-4-technology-2025-03-10)
- Semtech's blog says FLRC reaches up to 2.6 Mbps on both the sub-GHz and 2.4 GHz bands, and positions it for image transfer — [Semtech blog](https://blog.semtech.com/fast-long-range-communication-semtech-lr2021-enables-high-speed-image-transfer-without-compromise)
- The September 2025 Gen 4 release says the LR2021 is sampling with production "scheduled for October 2025". Gen 4 devices remain backward compatible with more than 450 million deployed LoRa devices — [Semtech Gen 4 release](https://www.semtech.com/company/press/semtech-lora-gen-4-addresses-low-power-wireless-range-and-speed-limitations); [Business Wire 22 Sep 2025](https://www.businesswire.com/news/home/20250922563009/en/Semtech-LoRa-Gen-4-Addresses-Low-Power-Wireless-Range-and-Speed-Limitations)
- The LR2021 won a 2026 EDGE Award for Design Innovation (Semtech release, 22 September 2026) — [Nasdaq](https://www.nasdaq.com/press-release/semtechs-lora-plus-lr2021-transceiver-wins-2026-edge-award-2026-09-22)

**LR2021 datasheet numbers (DS: final datasheet Rev 1.1, 236 pages; a v2.2 dated 8 August 2026 is referenced)**
- 2.4 GHz sensitivity is specified **only for FLRC**: from −100 dBm (FLRC_2080) to −108 dBm (FLRC_325) at 1% PER. A footnote says LoRa sensitivity figures apply only in the sub-GHz range, so **no official LoRa-at-2.4 GHz sensitivity was found** — [LR2021 DS Rev 1.1](https://files.seeedstudio.com/products/100025096/LR2021_V1_1_datasheet.pdf); [IoT Field Guide (v2.2 date)](https://www.theiotfieldguide.com/platforms/semtech/)
- 2.4 GHz TX current is 10 mA at −15 dBm and 24 mA at +12 dBm. Sub-GHz RX current is 5.7 mA, and sub-GHz TX at +22 dBm draws 105 mA (DS) — [LR2021 DS Rev 1.1](https://files.seeedstudio.com/products/100025096/LR2021_V1_1_datasheet.pdf)
- Seeed's EVK wiki lists 2.4 GHz output of +12 dBm, "27 mA @ +14 dBm" at 2.4 GHz, and FLRC sensitivity of −111 dBm at 260 kbps. This **conflicts** with the datasheet's +12 dBm / 24 mA and its −108 dBm best 2.4 GHz FLRC figure; the −111 dBm may be a sub-GHz number. A product summary gives −103 dBm at 250 kbps O-QPSK at 2.4 GHz (not DS) — [Seeed LR2021 EVK wiki](https://wiki.seeedstudio.com/semtech_lr2021_evk_getting_started/); [Mouser EVK datasheet](https://www.mouser.com/datasheet/3/1361/1/100039980.pdf)
- A preliminary datasheet (Rev 0.1) is also hosted by Arrow — [Arrow LR2021 prelim DS](https://static6.arrow.com/aropdfconversion/8c4c56f96ce73446dfb7d5351c178fb7af851e88/lr2021_datasheet_prelim0_1.pdf)

**LR2021 ecosystem in 2026**
- Seeed sells an "LR2021 LoRa Plus Evaluation kit 868 MHz EU V2.0" (dual-band, 2.6 Mbps FLRC) and a Wio-LR2021 module — [Seeed store](https://www.seeedstudio.com/LR2021-LoRa-Plus-Evaluation-kit-868Mhz-EU-V2-0-p-6697.html); [Wio-LR2021 DS](https://files.seeedstudio.com/products/100058045/Wio-LR2021%20Module%20Datasheet.pdf)
- An LR2021 + Nordic nRF54L15 board appeared in February 2026 — [CNX Software](https://www.cnx-software.com/2026/02/16/lr2021-lora-plus-board-combines-semtech-lr2021-and-nordic-nrf54l15-for-high-speed-flrc-and-lora-connectivity/)
- NiceRF's LoRa2021F33-2G4 is a "2 W" multi-band module (sub-GHz + 2.4 GHz). Vendor claims: 1.9–2.5 GHz band at 1 W, sensitivity "up to −136 dBm" (VENDOR) — [NiceRF LoRa2021F33-2G4](https://www.nicerf.com/lora-module/lora2021f33-2g4.html); [NiceRF PDF v1.3](https://www.nicerf.com/pdf/lora2021f33-2g4-2w-high-power-high-speed-multi-band-lr2021-wireless-communication-module-v1.3.pdf)
- Elecrow ships an LR2021 module spec, and a Tindie seller has a CE/FCC-certified dual-band LoRa2021 module (datasheet dated 2026-08-19). One of the LR2021 module datasheets lists "down to −133 dBm at 2.4 GHz" with TX at 116 mA (sub-GHz, +22 dBm) and 28.4 mA (2.4 GHz, +12 dBm). The search extract did not make clear which vendor this was (VENDOR) — [Elecrow](https://www.elecrow.com/download/product/LMM16121D/LR2021_Wireless_Communication_Module_Specifications.pdf); [Tindie LoRa2021](https://media.tindie.com/datasheets/41521/2026-08-19-09-32-23/LoRa2021_CE__FCC_Certified__Dual-Band_LoRa_Wireless_7qa38Hq.pdf)
- A Medium post claims integrated-board beta units in Q2 2026. **Unverified secondary source** — [Medium](https://medium.com/@ishakalkus/lora-was-for-tiny-packets-c5c51afa564b)

**LR2022 and LR2012 (Gen 4 cost-optimized)**
- Announced around 22–23 September 2025 (The Things Conference 2025). The LR2022 is dual-band; the LR2012 is sub-GHz only. Both were planned for Q1 and Q2 2026 respectively — [Semtech Gen 4 release](https://www.semtech.com/company/press/semtech-lora-gen-4-addresses-low-power-wireless-range-and-speed-limitations); [Hackster](https://www.hackster.io/news/semtech-unveils-new-gen-4-lora-transceiver-models-the-lr2022-and-lr2012-563a85d5736a); [Electronics360](https://electronics360.globalspec.com/article/22854/the-things-conference-2025-more-lora-gen-4-transceivers-launched)
- LR2022 specs: terrestrial sub-GHz, 2.4 GHz ISM and NTN L/S bands; LoRaWAN, Bluetooth LE and FSK legacy support; −141.5 dBm at SF12/125 kHz; LoRa up to 125 kbps; FSK up to 2 Mbps. TX is +12 to −15 dBm at 2.4 GHz and +22 to −10 dBm at sub-GHz. EDN (August 2026) reports the LR2022 and LR2012 are "now in production" — [EDN](https://www.edn.com/semtech-expands-lora-plus-transceiver-lineup/)
- Semtech's LR2022 page lists LoRa, FSK, OOK and LR-FHSS, and 2.4 GHz reference designs for the 490/868/915 MHz regions dated August 2026. FLRC is **not** listed, so FLRC appears to be an LR2021 differentiator (inference from the page list) — [Semtech LR2022](https://www.semtech.com/products/wireless-rf/lora-plus/lr2022); [The Component Club](https://www.thecomponentclub.com/news/2025-09-24-semtech-expands-lora-gen-4-with-lr2022-and-lr2012-transceivers)

### Inferences
- For a 2.4 GHz LoRa design in late 2026 the realistic silicon is: SX1280/SX1281 (mature, cheapest, FLRC + ranging), LR1121 (multi-band + S-band), LR2021 (multi-band + 2.6 Mbps FLRC, Gen 4), or LR2022 (cost-down dual-band, 125 kbps LoRa max). All four cap 2.4 GHz TX at about +11.5–12.5 dBm. Any +20 dBm or higher 2.4 GHz product needs an external PA/LNA FEM.
- Gen 4's headline range improvement (−142 dBm) is a **sub-GHz, 125 kHz** figure. Semtech publishes no improved LoRa-at-2.4 GHz sensitivity, so Gen 4 does not change 2.4 GHz LoRa link budgets in any documented way. Its 2.4 GHz gain is FLRC throughput.
- LR2021 FLRC at 2.6 Mbps likely uses a wider occupied bandwidth than SX1280 FLRC at 1.3 Mbps, so sensitivity at top rates (−100 dBm at FLRC_2080) is weak. It suits short-range high-rate bursts (images, firmware), not range.

### Gaps
- LR2021 / LR2022 unit pricing and late-2026 distributor stock levels.
- The LoRa bandwidth set the LR2021 supports at 2.4 GHz (whether it includes 812/1625 kHz like the SX1280), and whether it interoperates over the air with SX1280 2.4 GHz LoRa. Semtech only states generic backward compatibility.
- Whether the LR2021/LR2022 include a ranging engine like the SX1280's.
- Any other 2.4 GHz LoRa chip launched in 2025–2026. None was found beyond the LR2021, LR2022 and the existing SX128x and LR1121.

## 4. Non-Semtech, Chinese and module-level 2.4 GHz LoRa; external PA/LNA

### Takeaway
I found **no non-Semtech 2.4 GHz LoRa or CSS transceiver die**. Chinese "domestic" CSS silicon (Panchip PAN3029/PAN3060 "ChirpIoT", ASR6601) is sub-GHz only. The 2.4 GHz LoRa module market (Ebyte E28/E280, NiceRF LoRa1280/LoRa128X/LoRa1121/LoRa2021, Coral Radio, and others) is built on Semtech dies. High-power variants add PA+LNA front ends to reach 20–27 dBm, with some LR2021-based modules claiming 1–2 W.

### Cited Findings
**Domestic Chinese CSS silicon (sub-GHz only)**
- Panchip (磐启微) PAN3029/PAN3060 ChirpIoT™ chips operate at 408–565 MHz and 816–1080 MHz. An older press piece says 408–550 / 816–1110 MHz. They claim up to −143 dBm sensitivity and +20 dBm output. They are **not 2.4 GHz** — [PAN3029/PAN3060 product brief](http://doc.cloudpeaks.cn/module/spi/VG3060/PAN3029_PAN3060%E4%BA%A7%E5%93%81%E8%AF%B4%E6%98%8E%E4%B9%A6.pdf); [Sekorm brief](https://www.sekorm.com/doc/523308822.html)
- Ebyte's E290-400T30S (PAN3060) works at 410.125–493.125 MHz with −133 to −135 dBm sensitivity at 2.4 kbps air rate (VENDOR) — [Ebyte E290-400T30S](https://www.ebyte.com/product/2323.html)
- Ebyte's selection article recommends the PAN3060 ChirpIoT for "domestic, controllable" designs and notes that ASR6601 solutions are maturing in cost-sensitive markets. Both are sub-GHz — [Ebyte selection article](https://www.ebyte.com/news/4870.html)

**2.4 GHz modules (Semtech inside)**
- Ebyte E28-2G4M27S / 27SX: SX1280 with built-in PA+LNA, 27 dBm (500 mW). The manual recommends setting the SX1280 itself to 0 dBm, because higher drive only raises current. LoRa sensitivity is −130 to −132 dBm (SF12, 203 kHz, CR4/5, high-sensitivity mode). Ideal range is 8 km (clear LOS, 5 dBi antennas, 2.5 m height, 1 kbps) (VENDOR) — [E28-2G4M27SX manual](https://voltiq.ru/datasheets/ebyte/E28-2G4M27SX.pdf); [manuals.plus copy](https://manuals.plus/ebyte/e28-2g4m27sx-transceiver-module-manual.pdf)
- Ebyte gives E28 family range claims of 3 km for 12 dBm, 6 km for 20 dBm and 8 km for 27 dBm. Ebyte's blog describes the E28-2G4M series as SX1281-based while the manuals say SX1280, a **naming discrepancy** — [Ebyte blog E28-2G4M](https://www.cdebyte.com/news/1757)
- The E28-2G4M20S is the 100 mW (20 dBm) variant — [E28-2G4M20S manual](https://www.f1depo.com/class/INNOVAEditor/assets/E28-2G4M20S_Usermanual_EN_v1.30.pdf)
- NiceRF LoRa1280F27-TCXO (SX1280, 27 dBm, TCXO) and LoRa128X-C1. NiceRF also has SX1281 modules and FCC/CE-certified variants — [NiceRF LoRa1280F27-TCXO](https://www.nicerf.cn/product/show/id/74); [NiceRF LoRa128X-C1](https://www.nicerf.cn/product/show/id/297); [NiceRF SX1281 modules](https://www.nicerf.cn/product?category_id=58&pid=51)
- Coral Radio sells SX1280 SPI modules (N406AS, N409AS at 12 dBm) — [Coral N406AS](https://www.coralradio.com/cn/SX1280/N406AS.html); [Coral N409AS](https://m.coralradio.com/cn/N409AS-2400M.html)
- Field anecdotes (MySensors forum): users found E28-2G4M27S range "a quarter mile or more around a house" on default library settings, and others reported weaker SNR than 915 MHz SX1262 links (anecdotal FIELD) — [MySensors forum thread](https://forum.mysensors.org/topic/11917/anyone-using-tried-the-e28-2g4m27s-2-4ghz-lora-sx1280-27db-module)
- ExpressLRS 2.4 GHz hardware uses the SX1280. Long-range records at 2.4 GHz were set at up to 2000 mW TX (see §5) — [ExpressLRS Wikipedia](https://en.wikipedia.org/wiki/ExpressLRS); [Oscar Liang ELRS guide](https://oscarliang.com/setup-expresslrs-2-4ghz/)

### Inferences
- External PA + LNA modules raise the SX1280 link budget from about 144.5 dB to about 159 dB (+27 dBm TX, −132 dBm RX, computed), before antenna gain. That is +14.5 dB, roughly 5× free-space range. A 2 W (+33 dBm) ELRS-class TX adds another 6 dB on the uplink only.
- With the sub-GHz LR2021 at +22 dBm and −142 dBm, the link budget is 164 dB, plus ~9 dB lower FSPL. That is about 29 dB more "effective" budget than a bare SX1280 and still about 14 dB more than a 27 dBm SX1280 module (computed).
- Chinese modules claiming −133 to −136 dBm at 2.4 GHz are likely quoting SF12 at the narrowest bandwidth with an external LNA improving the noise figure. These are not datasheet-comparable numbers.

### Gaps
- Any Chinese-domestic 2.4 GHz CSS die (e.g., from Panchip, ASR, Xinyi or others). None found; this may simply not exist as of December 2026, or may not be indexed.
- Independent (non-vendor) measured ranges for Ebyte and NiceRF 27 dBm 2.4 GHz modules.
- Regulatory EIRP limits for 20–33 dBm 2.4 GHz modules (ETSI EN 300 328 ~20 dBm EIRP in the EU; FCC 15.247 up to 30 dBm conducted in the US; China SRRC ~20 dBm EIRP for 2400–2483.5 MHz) were **not verified in this session**. These are commonly cited values; the regulatory researcher should confirm them.

## 5. Physics and link budget: 2.4 GHz vs sub-GHz, sensitivity/bandwidth trade-off, interference, field records

### Takeaway
At equal antenna gain, 2.4 GHz LoRa loses about 9.0 dB of free-space path loss against 868 MHz (8.5 dB against 915 MHz). It also has 7–10 dB less TX power (+12.5 vs +22 dBm) and 10+ dB worse best-case sensitivity (−132 vs −142 dBm). Its higher penetration and foliage losses widen the gap further. Model studies put its range at about 1/7 of 868 MHz in free space. Measured coexistence studies show LoRa at 2.4 GHz survives Wi-Fi well at high SF / low bandwidth or off-centre channels, but degrades badly (6.5–47% delivery in worst cases) when co-channel with Wi-Fi at fast settings. The best documented 2.4 GHz LoRa range is the ExpressLRS community claim of 101.3 km (2 W, 50 Hz, directional antenna), which is unverified against the official leaderboard.

### Cited Findings
**Model-based range (SIM)**
- Janssen et al., *Sensors* 2020, as corrected: free-space LoRa 2.4 GHz range at highest SF / lowest bandwidth is **133 km** (originally misprinted 333 km). The same FSPL model gives **921 km at 868 MHz**, "almost seven times" the 2.4 GHz range. Simulated indoor office range is **74 m** (original 107 m) and outdoor urban **443 m** (some abstracts show 867 m) — [Janssen et al. 2020](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC7472251/); [Correction](https://pmc.ncbi.nlm.nih.gov/articles/PMC7696861/)
- "Range and Capacity of LoRa 2.4 GHz" (MobiQuitous 2022, simulation): maximum range 1.1 km and ~310 nodes for low traffic at 60% PDR. Under heavy load: 557 m and 880 nodes at 60% PDR, dropping to 265 m at 90% PDR. A later version reports 700 m at 90% PDR — [HAL hal-03868942](https://hal.science/hal-03868942/file/mobiquitous-22.pdf); [Springer chapter](https://link.springer.com/chapter/10.1007/978-3-031-34776-4_21)

**Measured comparisons (FIELD)**
- Hochet Derévianckine's PhD thesis ("Feasibility and performance of a LoRa 2.4 GHz network", INSA Lyon/CITI, defended 17 December 2024) ran indoor and outdoor experiments. It concludes that 2.4 GHz LoRa outdoors gives reduced range compared with sub-GHz LoRa. It also studied Wi-Fi coexistence and frequency-hopping mitigations — [HAL tel-04858023](https://hal.science/tel-04858023v1/file/Manuscrit_these_HOCHET_DEREVIANCKINE_Gwendoline.pdf); [INSA listing](https://www.insa-lyon.fr/en/node/18271)
- An indoor Wi-Fi/BLE/LoRa comparison (*Ad Hoc Networks*-type ScienceDirect paper, 2026) reports full indoor coverage with no signal loss for LoRa at both 868 MHz and 2.4 GHz in its test building — [ScienceDirect S1570870526000971](https://www.sciencedirect.com/science/article/abs/pii/S1570870526000971)
- Eurecom (2024) ran a 2.4 GHz LoRa pressure/temperature sensor network on SX1280 dev kits successfully despite "strong ambient electromagnetic activity in the 2.4 GHz band" — [Eurecom publication 7949](https://www.eurecom.fr/publication/7949/download/sec-publi-7949.pdf)
- An IEEE 802.15 contribution cites lower attenuation at 868/915 MHz versus 2.4 GHz as a reason to prefer sub-GHz for indoor coverage — [IEEE 802.15-04-0327](https://mentor.ieee.org/802.15/dcn/04/15-04-0327-01-004b-oem-comments.pdf)

**ExpressLRS field records (FIELD, community-reported)**
- A guide states the top 2.4 GHz ExpressLRS entry is **101.3 km** on a fixed wing at 50 Hz packet rate and 2000 mW. A forum thread says this used a directional dish and that the video was taken down during a CASA (Australian regulator) investigation. **Not verified on the official leaderboard** — [UAVMODEL blog 2026](https://blog.uavmodel.com/6124-2/); [IntoFPV thread](https://intofpv.com/t-best-elrs-module-for-50km-lr-fixed-wing)
- Older leaderboard snapshots: 35 km and 33 km at 2.4 GHz, 250 Hz, 100 mW. The OpenIPC mirror's low-power table shows 40.6 km at 2.4 GHz, 50 Hz, **25 mW**, wing, no failsafe at max range — [ELRS wiki mirror](https://github-wiki-see.page/m/ExpressLRS/ExpressLRS/wiki/Range-Competition); [OpenIPC long-range page](https://portal.openipc.link/info/long-range/)
- A 2026 test reported "250 mW at 50 Hz: solid to 15 km". Other reviews quote 10–15 km with suitable antennas (FIELD, informal) — [UAVMODEL blog](https://blog.uavmodel.com/6124-2/); [Drongrif review](https://drongrif.com/en/expresslrs-elrs-full-review-and-comparison-with-other-protocols/)

**Wi-Fi / BLE coexistence (FIELD)**
- ACM paper "Hate or Love in the 2.4 GHz ISM Band: The Story of LoRa and IEEE 802.11g" (SX1280 on both LoRa ends, real apartments). With Wi-Fi centred between 2404 and 2412 MHz, LoRa frame delivery ratio averaged **47% in the worst-case topology and 84% with collocated transmitters**. LoRa can keep **100% FDR even at its highest data rate if it transmits well away from the Wi-Fi channel centre**. Wi-Fi has negligible impact at the longest-range LoRa configuration, while LoRa bandwidth strongly affects Wi-Fi delivery. Test timing: 802.11g 12 Mbps frames last ~1 ms every 100 ms; an SF9/BW1625 LoRa frame lasts 24 ms every 106 ms. SX1280 RSSI is in-band energy, not frame strength — [ACM DOI 10.1145/3743688](https://dl.acm.org/doi/10.1145/3743688)
- "LoRa and WiFi at 2.4 GHz: a Cross-Technology Interference Evaluation" (ESP32 + SX1280, 2025): LoRa packets are still received with Wi-Fi up to about **25 dB stronger** on average, but LoRa is vulnerable in high-data-rate modes — [ResearchGate 394382312](https://www.researchgate.net/publication/394382312_LoRa_and_WiFi_at_24_GHz_a_Cross-Technology_Interference_Evaluation)
- "Performance analysis of LoRa in the 2.4 GHz ISM band: coexistence issues with Wi-Fi" (~2020): robust overall, weaker against CCK (802.11b) Wi-Fi, and better with higher SF and lower bandwidth — [ResearchGate 339714225](https://www.researchgate.net/publication/339714225_Performance_analysis_of_LoRa_in_the_24_GHz_ISM_band_coexistence_issues_with_Wi-Fi)
- arXiv 2109.03488 (SX1280 + USRP B210): standard LoRa PRR is only **6.5% at SF7** under its interference setup. Partial symbol recovery raises reception under Wi-Fi interference from 45.2% to 82.2% — [arXiv 2109.03488](https://arxiv.org/pdf/2109.03488)
- INSA thesis: as long as LoRa does not transmit on BLE advertising channels, concurrent BLE has no impact on frame delivery ratio — [HAL tel-04858023](https://hal.science/tel-04858023v1/file/Manuscrit_these_HOCHET_DEREVIANCKINE_Gwendoline.pdf)
- Semtech's own coexistence app notes are AN1200.30 (Wi-Fi, December 2018) and AN1200.44 (Bluetooth) — [Semtech SX1280 page](https://www.semtech.com/products/wireless-rf/lora-connect/sx1280)

**Anecdotal field comparison**
- MySensors users contrast SX1262 (−148 dBm headline) at 915 MHz with SX1280 (−132 dBm) and report weaker SNR at 2.4 GHz (FIELD, anecdotal) — [MySensors forum](https://forum.mysensors.org/topic/11917/anyone-using-tried-the-e28-2g4m27s-2-4ghz-lora-sx1280-27db-module)

### Inferences (computed physics)
- **FSPL penalty (computed):** 20·log10(2440/868) = **8.98 dB**; against 915 MHz, **8.52 dB**; against 433 MHz, **15.0 dB**. FSPL at 1 km is 91.2 dB (868), 91.7 dB (915) and 100.2 dB (2440). The penalty comes from the antenna aperture: an isotropic antenna's effective aperture λ²/4π is 0.0095 m² at 868 MHz versus 0.0012 m² at 2440 MHz (about 8× smaller). It is **not** extra "air loss". At equal physical antenna size, 2.4 GHz can recover gain with directional or high-gain antennas, as the 101 km ELRS dish link did.
- **Free-space range from link budget (computed, 0 dBi):** 144.5 dB (bare SX1280, SF12/203 kHz) gives about 164 km theoretical LOS. This is the same order as Janssen's corrected 133 km and equally unrealisable on the ground, because Fresnel clearance and earth curvature dominate.
- **Fresnel zone (computed), first-zone radius at mid-path:** 1 km: 5.5 m (2.44 GHz) vs 9.3 m (868 MHz); 10 km: 17.5 m vs 29.4 m; 50 km: 39 m vs 66 m. 2.4 GHz needs ~40% smaller clearance, which slightly helps low-mast links. That is the one geometric advantage of 2.4 GHz.
- **Noise floor and bandwidth trade-off (computed):** thermal noise kTB is −120.9 dBm at 203 kHz, −117.9 dBm at 406 kHz, −114.9 dBm at 812.5 kHz and −111.9 dBm at 1625 kHz (compared with −123 dBm at sub-GHz's 125 kHz). Each bandwidth doubling costs 3 dB of sensitivity and doubles the bitrate. The SX1280 grid (−130 → −120 dBm from 203 → 1625 kHz at SF12, about −3.3 dB per doubling) matches this. Sensitivity = kTB + NF + SNR_limit, so the grid implies NF + SNR_limit ≈ −8 to −11 dB at SF12. If the SF12 limit is −20 dB, the implied NF is about 9–12 dB (inference; Semtech does not state the SX1280 NF in the extracts).
- **Below-noise demodulation:** with typical LoRa SNR limits (about −7.5 dB at SF7 to −20 dB at SF12; SX127x/SX126x values, not confirmed for SX1280), SX1280 SF12 demodulates about 20 dB below the receiver's own noise floor. In absolute terms −132 dBm is about 11 dB below thermal kTB at 203 kHz (−120.9 dBm). Gen 4 claims nothing new here at 2.4 GHz.
- **Total practical gap:** combining FSPL (~9 dB), TX power (~9.5 dB, +12.5 vs +22 dBm) and best sensitivity (~10 dB, −132 vs −142 dBm), a bare 2.4 GHz LoRa link is about **28–29 dB** short of a modern sub-GHz LoRa link at max settings. That is roughly 25× less free-space range. Higher wall and foliage loss at 2.4 GHz adds to this (magnitude not sourced in this session).
- **Coexistence takeaway:** Wi-Fi channel 1 spans roughly 2401–2423 MHz, channel 6 roughly 2426–2448 MHz and channel 11 roughly 2451–2473 MHz. Placing LoRa between or above those channels (e.g., 2475–2480 MHz) and using wider SF and narrower bandwidth is consistent with the "100% FDR away from Wi-Fi centre" finding.

### Gaps
- Quantified wall and foliage attenuation of 2.4 GHz versus 868 MHz specifically for LoRa. No numeric source was retrieved; the thesis has the data but numbers were not extracted.
- Microwave-oven interference measurements on 2.4 GHz LoRa. No source found.
- Balloon or HAB tests with 2.4 GHz LoRa. None found.
- ExpressLRS 2.4 GHz LoRa parameters per packet rate (SF/BW) and its published sensitivity per mode. Not retrieved; expresslrs.org was not fetched.
- The official expresslrs.org long-range leaderboard was not accessible to confirm the 101.3 km entry.

## 6. Throughput math for voice (Codec2 / Opus) over 2.4 GHz LoRa

### Takeaway
2.4 GHz LoRa's wide bandwidths give 0.48–203 kbps raw. That is enough to carry Codec2 (450–3200 bps) at roughly SF5–SF10 (SF11 for 700 bps modes). Opus at around 6 kbps fits only at SF≤9 with 812.5 kHz bandwidth, or SF≤10 with 1625 kHz. Voice is easy at 812/1625 kHz up to about SF10–SF11. But those wide-bandwidth, low-SF settings sit at −99 to −120 dBm sensitivity, so voice links run at a much smaller link budget than SF12/203 kHz telemetry. Real voice-over-LoRa projects remain experimental (Meshtastic audio module, lora_codec2, an ICOIN 2024 paper).

### Cited Findings
- Codec 2 modes run from 3200 bps down to 450 bps — [Codec 2 (Wikipedia)](https://en.wikipedia.org/wiki/Codec_2)
- Meshtastic's (experimental) audio module exposes Codec2 modes including 1600, 1400, 1300, 1200, 700B and 700 bps. It uses I2S mic/speaker on ESP32 hardware — [Meshtastic audio module docs](https://meshtastic.org/docs/configuration/module/audio/)
- Meshtastic forum: a user found Codec2 at 1600 bps "sounds very good" over ESP-NOW and planned to try the SX1280 next. The thread argues the SX1280's high-bandwidth options can easily carry compressed voice — [Meshtastic forum, PTT voice](https://meshtastic.discourse.group/t/ptt-voice-transmission/356?page=4)
- The lora_codec2 project (sub-GHz) streams Codec2 at 2400 bps with 500 kHz bandwidth and SF10. A 96-byte packet takes 237 ms, about 77% airtime. LoRa data rate is selectable only in factor-of-two steps — [dudmuck/lora_codec2 README](https://github.com/dudmuck/lora_codec2/blob/master/readme.md)
- SX1280 LoRa raw rates: 202 kbps (SF5/1625 kHz) down to 0.476 kbps (SF12/203 kHz) (DS) — [SX128x DS](https://www.tme.eu/Document/1042f35a88b6ee421559d19923804032/SX128x.pdf)
- Academic voice work exists: Kagai, Branch, But & Allen, "Voice Over LoRa™", ICOIN 2024. Results were not extracted — [ICOIN 2024 abstract](https://d2j16w31g89z0j.cloudfront.net/site/icoin2024/abs/C-6-3.pdf); [ResearchGate](https://www.researchgate.net/publication/381972737_Voice_Over_LoRa)
- A 2024 ACM paper studies file transfer over 2.4 GHz LoRa (bulk-transfer throughput context). Details were not extracted — [ACM 10.1145/3677525.3678687](https://dl.acm.org/doi/fullHtml/10.1145/3677525.3678687)
- For higher-rate voice or images, SX1280 FLRC (260 kbps–1.3 Mbps) and LR2021 FLRC (up to 2.6 Mbps) are alternatives, at −97 to −108 dBm sensitivity (DS) — [OpenFLRC PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC13693079); [Semtech LR2021 blog](https://blog.semtech.com/fast-long-range-communication-semtech-lr2021-enables-high-speed-image-transfer-without-compromise)

### Inferences (computed)
**Raw LoRa bitrate, SX1280, CR 4/5** (Rb = SF·BW/2^SF·4/5; matches the DS endpoints of 0.476 and 202 kbps):

| SF | 203.1 kHz | 406.25 kHz | 812.5 kHz | 1625 kHz |
|---|---|---|---|---|
| 5 | 25.4 kbps | 50.8 | 101.6 | 203.1 |
| 6 | 15.2 | 30.5 | 60.9 | 121.9 |
| 7 | 8.9 | 17.8 | 35.5 | 71.1 |
| 8 | 5.1 | 10.2 | 20.3 | 40.6 |
| 9 | 2.86 | 5.71 | 11.4 | 22.9 |
| 10 | 1.59 | 3.17 | 6.35 | 12.7 |
| 11 | 0.87 | 1.75 | 3.49 | 6.98 |
| 12 | 0.48 | 0.95 | 1.90 | 3.81 |

**Airtime for one 400 ms voice bundle** (approximate Semtech ToA formula, 12-symbol preamble, explicit header, CRC on, CR4/5). It must be under 400 ms for real-time simplex PTT. The "fits" thresholds below use ≤ about 200 ms (≤50% channel occupancy), leaving room for ACKs, a second talker or relay:
- Codec2 700C (35 B + 4 B header = 39 B): fits at SF≤11 at 812.5 kHz (162 ms), SF≤10 at 406 kHz (162 ms), SF≤9 at 203 kHz (175 ms). SF12/1625 kHz takes 149 ms.
- Codec2 1600 (80 B + 4 B = 84 B): SF≤10 at 812.5 kHz (138 ms), SF≤11 at 1625 kHz (131 ms), SF≤9 at 406 kHz (150 ms), SF≤8 at 203 kHz (169 ms). SF11/812.5 kHz is marginal at 263 ms.
- Codec2 3200 (160 B + 4 B = 164 B): SF≤9 at 812.5 kHz (132 ms), SF≤10 at 1625 kHz (119 ms), SF≤7 at 203 kHz (167 ms).
- **Range implication:** interpolating the LP grid (about −3 dB per SF step, −3.3 dB per bandwidth doubling; not DS values), SF10/812.5 kHz is about −118 dBm. Codec2 1600 there gives a link budget of about 130 dB bare (+12.5 dBm) or about 145 dB with a 27 dBm PA. That is about 14 dB less than SF12/203 kHz telemetry (144.5 dB bare), or about 1/5 of the free-space range.
- **Opus:** its nominal minimum of ~6 kbps (not verified this session) fits only at SF≤9 at 812.5 kHz (11.4 kbps raw) or SF≤10 at 1625 kHz (12.7 kbps raw), once packet overhead is included. That puts Opus at a sensitivity of roughly −115 dBm or worse, so Codec2 is far better suited to long-range 2.4 GHz voice.
- Half-duplex SX1280 radios plus 20–40 ms codec frames favour bundling 5–10 frames per packet (200–400 ms latency). The fixed preamble and header costs about 5–25 ms per packet at SF7–SF10 at 812.5 kHz, so very small packets waste airtime.

### Gaps
- Measured end-to-end voice quality, latency and range for Codec2 over SX1280 (no peer-reviewed 2.4 GHz voice measurement retrieved; ICOIN 2024 results not extracted).
- Opus low-bitrate figures (6 kbps floor; Opus 1.5 ML-enhanced low-rate modes) were not verified this session.
- Exact SX1280 time-on-air formula for SF5/SF6 (the computation uses an approximation; Semtech's SX1280 ToA formula differs slightly from SX127x).
