# 2.4 GHz LoRa vs. Competing Low-Power Long-Range Wireless: Comparison, Research, Use Cases, Limitations and Outlook (as of December 2026)

How to read these notes:
- `[VENDOR]` = manufacturer marketing or self-reported figure. `[INDEP]` = academic or third-party measurement. `[COMMUNITY]` = hobbyist or open-source project claim, not peer reviewed. `[OLDER]` = published before 2023; still relevant but check it is current.
- `†` in the table = background engineering knowledge that I did **not** check against a source in this session. Treat these as approximate and confirm before publishing.
- How the research was done: WebSearch worked. WebFetch could not reach most primary hosts (semtech.com, arxiv.org, ncbi/PMC, dl.acm.org, hal.science, iris.polito.it, businesswire.com, mesh101.com, lora.vsb.cz). Many figures therefore come from search-engine extracts of those pages rather than full-text reads. These are flagged where it matters. github.com could be fetched, so the GitHub facts were read directly.

## 1. Head-to-head comparison: 2.4 GHz LoRa vs sub-GHz LoRa vs Wi-Fi HaLow vs BLE Coded PHY vs 802.15.4 (Zigbee/Thread) vs 2.4 GHz Wi-Fi

### Takeaway
On a chip-only basis, 2.4 GHz LoRa has a link budget of about 144 dB (SX1280: −132 dBm / +12.5 dBm). That is roughly 20 dB below sub-GHz LoRa, and it also pays about 9 dB more free-space path loss than 868/915 MHz. It still has about 20–35 dB more link budget than any other 2.4 GHz technology (BLE Coded, 802.15.4, Wi-Fi). So it is the longest-range option in the worldwide-legal 2.4 GHz band, but not the longest-range LPWAN overall. Wi-Fi HaLow is in a different class: it trades sensitivity for Mbps-class IP throughput at tens of mA RX current and hundreds of mA TX current.

### Cited Findings

#### Comparison table (chip/standard level; sources are in the bullets below)

| Metric | 2.4 GHz LoRa (SX1280; LR2021 HF path) | Sub-GHz LoRa (SX126x / LR2021 LF path) | Wi-Fi HaLow 802.11ah (Morse Micro MM8108, Newracom NRC7394) | BLE 5 LE Coded PHY (S=8) | IEEE 802.15.4 @2.4 GHz (Zigbee / Thread) | Wi-Fi 2.4 GHz (802.11b/g/n) |
|---|---|---|---|---|---|---|
| Frequency | 2400–2483.5 MHz, same band worldwide | Regional ISM: EU868, US915, CN490, etc. (LR2021 kits sold per region) | Sub-1 GHz, regional (US 902–928 MHz†); EU allocation too narrow for Morse's 802.11s mesh | 2.4 GHz† | 2.4 GHz | 2.4 GHz† |
| Channel bandwidth | 203 / 406 / 812 / 1625 kHz†; MeshCore dual-band build uses 500 kHz | 7.8–500 kHz†; MeshCore EU build uses 62.5 kHz | 1/2/4/8 MHz†; 43.33 Mbps peak needs 8 MHz | 2 MHz† | 2 MHz† (O-QPSK DSSS) | 20/40 MHz† |
| Data rate | LoRa: ≈1.2 kbps (SF12/812 kHz, "DR0") up to ≈200 kbps†; FLRC: SX1280 ≈1.3 Mbps†, LR2021 up to 2.6 Mbps `[VENDOR]`; OpenFLRC measured 884 kbps sustained `[INDEP-ish, authors' own lab]` | LoRa ≈0.3–62.5 kbps†; Meshtastic LongFast ≈1.07 kbps (calculated) | Up to 43.33 Mbps (MM8108, 8 MHz, 256-QAM) `[VENDOR]`; 1–11 Mbps in 3 km test; ≈2 Mbps at 15.9 km `[VENDOR]` | 125 kbps | 250 kbps | 11–150+ Mbps† |
| Rx sensitivity (best) | −132 dBm (SX1280) `[VENDOR]` | −142 dBm (LR2021 SF12/125 kHz) `[VENDOR]`; ≈−148 dBm SX1262† | −97 dBm at MCS0/8 MHz (≈3.3 Mbps); −73 dBm at MCS9 `[VENDOR]`; 1 MHz MCS10 modes are more sensitive† | ≈−103 dBm typical datasheet; TI link budget implies −105 dBm | ≈−100 dBm† (not verified) | ≈−90s dBm at low rates† |
| Max chip TX power | +12.5 dBm (SX1280); +12 dBm (LR2021 at 2.4 GHz). PA modules exist (20 dBm E28-2G4M20S; 27 dBm LoRa1280F27) | +22 dBm (LR2021) | +26 dBm (MM8108, 325 mA at 3.3 V) `[VENDOR]` | Chip-dependent, typically 0 to +10/+20 dBm† | Chip-dependent† | ≈+20 dBm† |
| Chip-only link budget (computed: TX − sensitivity) | ≈144.5 dB | ≈164 dB (LR2021) to ≈170 dB (SX1262†) | ≈123 dB at MCS0/8 MHz | ≈110–115 dB† | ≈105–110 dB† | ≈110 dB† |
| Measured / claimed range | ≈1–1.1 km (capacity study, 60–90 % PDR) `[INDEP]`; ToF ranging accurate to 1.7 km `[INDEP, OLDER]`; 24 km rural LOS to gateway `[INDEP]`; ELRS hobby record 101.3 km at 2 W `[COMMUNITY]` | 5–10 km typical at 868 MHz (as cited by Falanji et al.); Meshtastic distance records are all sub-GHz | 3 km urban seafront; 15.9 km Joshua Tree (≈ calculated max) `[VENDOR]` | ≈4× LE 1M range (TI); no independent km figure found | 10–100 m typical per hop, up to a few hundred m (secondary summaries); multihop mesh extends coverage | ≈50–100 m indoor† |
| Rx current | 5.5–8.6 mA (SX1280; 8.2 mA per LCSC); high-sensitivity mode +0.7 mA | ≈4–5 mA (SX1262)†; MeshCore LR2021 TDM repeater ≈17 mA board total `[COMMUNITY]` | 27 mA listen, 30–33 mA RX (MM8108) `[VENDOR]` | A few mA† | A few mA† | Tens to >100 mA† |
| Licensing / regulation | Licence-free ISM worldwide. FCC 15.247 allows up to +30 dBm if conditions are met. EU: ≈20 dBm EIRP per a secondary blog (unverified); Semtech's 2.4 GHz PHY uses +10 dBm EIRP as a device reference | Licence-free, regional channel plans; EU duty-cycle limits† | Licence-free sub-GHz, regional. EU spectrum narrow: Morse does not support 802.11s mesh in EU | Global 2.4 GHz | Global 2.4 GHz | Global 2.4 GHz |
| IP support | None natively. LoRaWAN-2.4 PHY is a Semtech proposal, "not a project supported by the LoRa Alliance". Reticulum provides a non-IP crypto network stack† | LoRaWAN (non-IP)†; Meshtastic/MeshCore (non-IP)† | Native 802.11/IP†; 802.11s mesh on HaLowLink/OpenWrt (with performance penalty); NRC7394 modules advertise 802.11s | IPv6 over BLE possible†; mostly GATT | Thread = IPv6/6LoWPAN†; Zigbee non-IP† | Native IP |
| Hardware cost (examples) | OpenFLRC SX1280 board ≈US$32.70; Seeed LR2021 EVK ≈US$50 (2 radios + 2 MCUs) | Very low (commodity)† | Not found (gap) | Very low† | Very low† | Very low† |
| Ecosystem maturity | Niche. Dominant only in FPV RC (ExpressLRS). TTN/TTS has a "LoRa 2.4 GHz 3-channel (Draft 2)" plan; 3-channel single-SF gateways (Semtech reference, MikroTik wAP LR2) | Very mature: >450 M LoRa devices deployed `[VENDOR]` | Growing. Wi-Fi CERTIFIED HaLow (Newracom among first 3; Morse first 8 MHz); ABI: 19 M → 124 M units 2025–2030 (via secondary) | Ubiquitous† | Large (Matter/Thread)† | Ubiquitous |

#### Sources for table cells and other comparison facts
- **2.4 GHz band is worldwide.** Meshtastic's `LORA_24` region spans 2400.0–2483.5 MHz. — [Meshtastic LoRa config](https://meshtastic.org/docs/configuration/radio/lora)
- **SX1280 sensitivity and power.** Sensitivity "down to −132 dBm", "+12.5 dBm high efficiency PA" `[VENDOR]`. — [Semtech SX1280 product page](https://www.semtech.com/products/wireless-rf/lora-connect/sx1280)
- **SX1280 Rx current.** Distributors give 8.2 mA (LCSC) and 5.5–8.6 mA (EverythingRF). The datasheet says high-sensitivity mode improves NF by up to 3 dB for about 700 µA extra. — [LCSC](https://www.lcsc.com/product-detail/C125969.html); [EverythingRF](https://everythingrf.com/products/rf-transceivers/semtech/531-690-sx1280); [SX1280 datasheet Rev 3.2](https://media.digikey.com/pdf/Data%20Sheets/Semtech%20PDFs/SX1280-81_Rev3.2_Mar2020.pdf)
- **Semtech 2.4 GHz LoRaWAN PHY proposal.** Default DR0 = SF12 / 812 kHz, about 1.2 kbit/s. If a device cannot reach +10 dBm EIRP it must report its max EIRP. "LoRa at 2.4GHz is not a project supported by the LoRa Alliance or any LoRaWAN protocol projects." — [Semtech LoRa Developers: Physical layer proposal 2.4 GHz](https://lora-developers.semtech.com/library/tech-papers-and-guides/physical-layer-proposal-2.4ghz)
- **LR2021 (LoRa Plus, Gen 4).** Covers sub-GHz, 2.4 GHz ISM and licensed S-band. +12 dBm at 2.4 GHz vs +22 dBm sub-GHz. LoRa sensitivity −142 dBm at SF12/125 kHz (another Semtech page says −141.5 dBm). FLRC up to 2.6 Mbps. LoRa up to 200 kbps at launch; a later EDGE Award entry says "LoRa up to 125 kbps, FSK up to 2 Mbps" (unexplained discrepancy) `[VENDOR]`. — [Semtech LR2021 page](https://www.semtech.com/products/wireless-rf/lora-plus/lr2021); [Semtech LR2021 launch PR, 10 Mar 2025](https://www.semtech.com/company/press/semtech-launches-lora-plus-lr2021-transceiver-with-lora-gen-4-technology); [CNX Software, 13 Mar 2025](https://www.cnx-software.com/2025/03/13/semtech-lr2021-lora-plus-transceiver-supports-lora-gen-4-amazon-sidewalk-meshtastic-wm-bus-wi-sun-fsk-and-z-wave/); [EDGE Awards entry](https://edgeawards.secure-platform.com/a/gallery/rounds/450/details/40470)
- **LR2021 regional kits.** EVKs pair 2.4 GHz with EU868, US915 or CN490. — [Semtech LR2021EVK1XBS1](https://www.semtech.com/products/wireless-rf/lora-plus/lr2021evk1xbs1); [CN490 kit](https://www.semtech.fr/products/wireless-rf/lora-plus/lr2021evk1xgs1)
- **RadioLib power clamps for LR2021.** −9 to 22 dBm sub-GHz and −19 to 12 dBm on the 2.4 GHz ("HF") path. — [meshtastic/firmware PR #11138](https://github.com/meshtastic/firmware/pull/11138)
- **PA-boosted SX1280 modules exist.** E28-2G4M20S is a 20 dBm listing. RNode CE v1.74 adds PA calculations for the LoRa1280F27 module. — [eBay E28-2G4M20S listing](https://www.ebay.de/itm/194430704722) (marketing listing); [RNode Firmware CE v1.74](https://git.hackliberty.org/Git-Mirrors/RNode_Firmware_CE/src/tag/v1.74)
- **FCC and EU power limits.** FCC 15.247 permits up to 1 W (+30 dBm) when its operational conditions are met. — [Silicon Labs FCC 15.247 note](https://docs.silabs.com/wireless-hardware/2.0.0/wh-rc-xg21-15-247-bluetooth-1m-10dbm/). A secondary blog says the EU 2.4 GHz limit is 20 dBm EIRP and that 10 dBm is a vendor certification ceiling, not the regulatory limit (I could not check this against EN 300 328). — [mbedded.ninja RF regulations](https://blog.mbedded.ninja/electronics/compliance/rf-spectrum-regulations/); [ETSI EN 300 328 V2.2.2](https://www.etsi.org/deliver/etsi_en\300300_300399\300328\02.02.02_60\en_300328v020202p.pdf)
- **Wi-Fi HaLow MM8108** `[VENDOR]`
  - 43.33 Mbps peak at 8 MHz with 256-QAM. — [CNX Software, 14 Jan 2025](https://www.cnx-software.com/2025/01/14/morse-micro-mm8108-wifi-halow-soc-supports-up-to-43-33-mbps-transfer-rate-improves-range-and-power-efficiency/); [Microwave Journal](https://microwavejournal.com/articles/43224-morse-micro-introduces-mm8108)
  - Current: 27 mA listen, 30 mA Rx MCS0, 33 mA Rx MCS9 (8 MHz, 3.3 V). — [MM8108 Product Brief](https://morsemicro.com/wp-content/uploads/2025/02/MM8108_Product-Brief-241223.pdf)
  - 325 mA at +26 dBm TX. — [CNX Software](https://www.cnx-software.com/2025/01/14/morse-micro-mm8108-wifi-halow-soc-supports-up-to-43-33-mbps-transfer-rate-improves-range-and-power-efficiency/)
  - Sensitivity at 8 MHz: −97 dBm MCS0, −73 dBm MCS9. — [MM8108-EKH05 brief](https://www.mouser.lt/pdfDocs/MM8108-EKH05-Product-Brief.pdf)
- **HaLow range tests** `[VENDOR]`
  - 3 km at Ocean Beach, San Francisco (Feb 2024): ≈11 Mbps at 500 m falling to ≈1 Mbps at max range. — [Tom's Hardware](https://www.tomshardware.com/networking/super-long-range-wi-fi-works-at-a-range-of-18-miles-halow-standard-aces-a-real-world-test-despite-high-interference); [ISPreview, Feb 2024](https://www.ispreview.co.uk/index.php/2024/02/long-range-halow-wifi-network-test-pushes-signal-to-3km.html)
  - 15.9 km (9.9 mi) at Joshua Tree with the MM6108-EKH01: ≈2 Mbps vs a projected 4 Mbps. 15.9 km was the calculated theoretical maximum that the test matched. — [Tom's Hardware](https://www.tomshardware.com/networking/halow-wi-fi-has-now-been-tested-at-99-miles-new-wi-fi-world-record-is-a-near-5x-increase-over-previous-best); [TechSpot](https://www.techspot.com/news/104732-halow-protocol-establishes-new-wi-fi-range-record.html)
- **HaLow mesh and certification.**
  - Morse Micro says HaLowLink and its OpenWrt fork support 802.11s, but "mesh will incur a significant performance penalty" and "we do not support it in EU (insufficient bandwidth)". — [Morse Micro Community forum](https://community.morsemicro.com/t/802-11s-support-on-halowlink-hardware/1859)
  - Newracom NRC7394 module WAH0070 advertises AP/STA plus 802.11s mesh (FCC/TELEC). — [802.11ah product portfolio 2024](https://www.twcloud.org.tw/files/file_pool/1/0p139410821714965410/802.11ah%20product%20portfolio_new.pdf)
  - Newracom was one of the first three vendors with Wi-Fi CERTIFIED HaLow; Morse Micro claims the first 8 MHz certification. — [Elecrow HaLow guide](https://www.elecrow.com/blog/wi-fi-halow-complete-guide-2.html) (secondary)
- **BLE LE Coded PHY (S=8).**
  - Datasheet figures are around −103 dBm vs about −96 dBm for 1M PHY. A Nordic engineer notes the SIG calculator shows only 7 dB between LE 125k and LE 1M, and that the gain comes from FEC rather than a more sensitive demodulator. — [Nordic DevZone thread](https://devzone.nordicsemi.com/f/nordic-q-a/68553/125-kbps-phy-rx-sensitivity-not-as-low-as-it-should-be) (older than 2 years)
  - TI uses −93 dBm as the LE 1M reference, which implies −105 dBm for Coded, and says range is "roughly quadrupled". — [TI BLE5-Stack: LE Coded PHY](https://software-dl.ti.com/lprf/ble5stack-docs-latest/docs/ble5stack/ble_user_guide/html/ble-stack-5.x/phy-coded.html)
- **802.15.4 (Zigbee/Thread).** 250 kbps at 2.4 GHz. Range figures in secondary summaries run from about 10–100 m per hop to "a few hundred metres", and conflict with each other. — [NYU ITP wireless protocol summary](https://itp.nyu.edu/networks/explanations/wireless-protocol-summary/); [Bluetooth SIG IoT technology comparison](https://bluetooth.com/blog/wireless-connectivity-options-for-iot-applications-technology-comparison); [DigiKey short-range guide](https://www.digikey.com/en/blog/a-brief-guide-to-what-matters-in-short-range-wireless-technologies)
- **Sub-GHz vs 2.4 GHz LoRa range.** Falanji et al. contrast their ≈1 km 2.4 GHz result with 5–10 km for 868 MHz LoRa. — [Range and Capacity of LoRa 2.4 GHz (HAL)](https://hal-cstb.archives-ouvertes.fr/LIG_SRCPR_DRAKKAR/hal-03868942v1)
- **LoRa outranges other 2.4 GHz technologies.** "LoRa outperforms other technologies in the 2.4 GHz band in terms of communication range" because of its configurable bandwidth and low data rates. Corrected free-space maximum is 133 km `[INDEP, OLDER 2020, simulation/model]`. — [Janssen et al., Sensors 2020](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC7472251/); [Correction](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC7696861/)
- **Installed base.** More than 450 million deployed LoRa devices `[VENDOR]`. — [Semtech LoRa Gen 4 PR, 22 Sep 2025](https://www.semtech.com/company/press/semtech-lora-gen-4-addresses-low-power-wireless-range-and-speed-limitations)
- **Hardware cost examples.** OpenFLRC SX1280 board about US$32.70. — [OpenFLRC, PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC13693079). Seeed LR2021 EVK about US$50. — [protozauras/meshcore-lr2021-dualband README](https://github.com/protozauras/meshcore-lr2021-dualband)

### Inferences
- **Path-loss arithmetic (calculated).** Free-space path loss rises by 20·log10(f2/f1): about 9.0 dB from 868 to 2440 MHz, about 8.5 dB from 915 MHz, and about 15 dB from 433 MHz. The last matches the "≈15 dB" in the OpenFLRC paper. Add the ≈20 dB chip link-budget gap (144.5 vs 164 dB). In equal free-space conditions, 2.4 GHz LoRa is then about 28–29 dB worse than LR2021 sub-GHz, i.e. roughly 25× less free-space distance. Real-world ratios are smaller (≈5–10×, consistent with the 1 km vs 5–10 km contrast) because terrain, Fresnel-zone and noise effects compress the gap. Directional, not a measurement.
- **Antenna gain claws some of this back.** At equal physical aperture, 2.4 GHz antennas give more gain (a ¼-wave whip is about 3 cm vs about 8 cm at 915 MHz†). Small-form-factor devices partly recover the path-loss penalty. Higher-gain directional antennas are a key reason ELRS 2.4 GHz long-range records exist.
- **Within 2.4 GHz.** LoRa's ≈144 dB chip budget is about 30 dB more than BLE Coded (≈110–115 dB†) and 802.15.4. So at equal power it should reach several times farther, at much lower data rates. This is consistent with Janssen et al. but not re-measured head to head in 2023–2026 literature that I could find.
- **HaLow is in a different power/throughput class.** At 8 MHz its chip link budget (≈123 dB) is below 2.4 GHz LoRa, but it runs at sub-GHz (≈9 dB less path loss) and carries 3+ Mbps. Battery life is limited to target-wake-time duty cycling, because its 27–33 mA Rx and 325 mA Tx currents are 4–40× LoRa's.

### Gaps
- **Missing primary specs.** I could not read the SX1280 and LR2021 datasheet sensitivity tables directly (semtech.com blocked). Not verified: LR2021 2.4 GHz LoRa sensitivity, SX1280 FLRC 1.3 Mbps sensitivity, and the exact max LoRa bitrate (≈202 kbps†).
- **EU limits unconfirmed.** EN 300 328 EIRP and PSD limits for wideband 2.4 GHz LoRa (whether 10 dBm or 20 dBm EIRP applies, and whether a duty-cycle or LBT requirement applies) were not confirmed from the standard text.
- **No independent HaLow range data.** I found no third-party HaLow range measurements; all km figures are Morse Micro's own. I also found no HaLow module price data.
- **No common-condition benchmark.** I found no 2023–2026 paper that measures 2.4 GHz LoRa, BLE Coded, 802.15.4 and HaLow side by side in identical conditions.
- **Wi-Fi 2.4 GHz and 802.15.4 cells** are background knowledge (†), not sourced in this session.

## 2. Recent academic research (2023–2026) on 2.4 GHz LoRa

### Takeaway
Peer-reviewed 2.4 GHz LoRa work has concentrated in a few groups: DTU (ranging), Univ. Grenoble Alpes/LIG Drakkar (range, capacity, mesh), INSA Lyon/INRIA (indoor, coexistence), Antwerp (link budget) and Politecnico di Torino (rural long range). Consistent findings: urban communication range is about 1–2 km, rural LOS reaches 18–24 km, and indoor coverage is building-wide with SF12 but needs several gateways across floors. LoRa is robust to Wi-Fi in low-rate modes but vulnerable in high-rate ones. SX1280 time-of-flight gives about 1 m outdoor 2D positioning. Voice-over-LoRa research converges on semantic compression (speech-to-text) rather than streaming audio.

### Cited Findings

**Range / indoor penetration**
- **Falanji, Heusse, Duda, "Range and Capacity of LoRa 2.4 GHz", MOBIQUITOUS 2023** (Springer LNICST) `[INDEP]`. Max range ≈1.1 km with ≈310 nodes at ≥60 % PDR under low traffic. Range drops to ≈1 km at 90 % PDR. — [HAL](https://hal-cstb.archives-ouvertes.fr/LIG_SRCPR_DRAKKAR/hal-03868942v1); [EUDL](https://eudl.eu/doi/10.1007/978-3-031-34776-4_21); [ResearchGate](https://www.researchgate.net/publication/371882717_Range_and_Capacity_of_LoRa_24_GHz)
- **"Indoor Performance Evaluation of LoRa® 2.4 GHz", IEEE (Xplore doc 10118662; HAL preprint 2022)** `[INDEP]`
  - Setup: all 128 SF/BW/CR combinations tested between floors 2–4 of the INRIA building, Villeurbanne.
  - LoRa "is capable of maintaining a good connectivity throughout the building, similar to what was observed in sub-GHz bands".
  - SF12 gave PDR = 1 at all positions; the highest-data-rate configuration reached the connectivity limit.
  - Search extracts of the companion thesis give a lowest frame delivery ratio of ≈70 %.
  - Sources: [IEEE Xplore](https://ieeexplore.ieee.org/document/10118662/); [HAL preprint](https://hal.science/hal-03896550/document); [Zenodo dataset](https://zenodo.org/records/7106074); [Hochet-Derevianckine thesis (HAL tel-04858023)](https://hal.science/tel-04858023v1/file/Manuscrit_these_HOCHET_DEREVIANCKINE_Gwendoline.pdf)
- **Same group, IEEE Communications Magazine 2023 ("LoRa 2.4 GHz opportunities").** The 2.4 GHz band has "higher attenuation when penetrating into buildings or passing through walls and floors". Multi-floor coverage needs "several indoor gateways". — [HAL hal-04020100](https://hal.science/hal-04020100/file/LoRa_2_4_Opportunities_IEEE_Comm_Mag_2023_HAL.pdf)
- **INSA Lyon PhD thesis, "Feasibility and performance of a LoRa 2.4 GHz network" (2024, 2024ISAL0127).** Experimental Wi-Fi coexistence evaluation, a proposed frequency-hopping algorithm, and a 2.4 GHz vs 868 MHz comparison. — [INSA Lyon thesis PDF](https://theses.insa-lyon.fr/publication/2024ISAL0127/these.pdf)
- **Politecnico di Torino, "Performance analysis of long range propagation above 1 GHz for LoRa applications in agriculture"** `[INDEP]`. SX1280-based 3-channel gateway in ISM2400. Reports "successful communication over 24 km in rural areas", including a 24.7 km LOS link. A companion version reports 18 km with zero packet loss and mentions a 67.4 km / 98 % PDR link that I could not verify in context. Publication year unclear; repository stamps are from 2026. — [IRIS PoliTo paper](https://iris.polito.it/retrieve/handle/11583/3002351/8df4329c-1aa7-4586-816d-76978970f95f/Performance_analysis_of_long_range_propagation_above_1_GHz_for_LoRa_applications_in_agriculture%2B%285%29_mini.pdf); [companion PDF](https://iris.polito.it/retrieve/handle/11583/3000440/7cec4d76-0d2c-4015-93c6-28c77dc58503/1575.pdf)
- **Background `[OLDER, 2020]`.** Janssen et al., Sensors 20(16):4366. Model-based range study: free-space maximum 133 km after correction; also indoor and urban path-loss model estimates. — [PMC](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC7472251/)

**Interference and coexistence with Wi-Fi/BLE**
- **"Hate or Love in the 2.4 GHz ISM Band: The Story of LoRa and IEEE 802.11g", ACM (DOI 10.1145/3743688, 2025).** Billed as the first real-life indoor study of the mutual effects of LoRa and Wi-Fi. Concludes that "interference mitigation mechanisms have to be implemented" for coexistence. Numeric results not obtained (ACM blocked). — [ACM DL](https://dl.acm.org/doi/10.1145/3743688)
- **"Performance analysis of LoRa in the 2.4 GHz ISM band: coexistence issues with Wi-Fi", Telecommunication Systems (Springer) `[OLDER, 2020]`.** LoRa's robustness "is highly depending" on LoRa parameters, interferer properties, and co-/in-/adjacent-channel scenario. High-data-rate modes are vulnerable. — [ACM/Springer abstract](https://dl.acm.org/doi/abs/10.1007/s11235-020-00658-w); [ResearchGate](https://www.researchgate.net/publication/339714225_Performance_analysis_of_LoRa_in_the_24_GHz_ISM_band_coexistence_issues_with_Wi-Fi)
- **LoFi (weak-signal detection to reserve spectrum).** LoRa PRR 98 % over an occupied 20 MHz Wi-Fi channel, and Wi-Fi throughput loss cut by up to 13 %. Year/venue not confirmed. — [Semantic Scholar: LoFi](https://www.semanticscholar.org/paper/LoFi:-Enabling-2.4GHz-LoRa-and-WiFi-Coexistence-by-Chen-Dong/7863083003fe6c83d7565367028a2fd8017151a6)
- **CoWiL.** A separate listing reports up to 96 % lower LoRa PER under Wi-Fi cross-technology interference vs prior solutions. Only seen in a search summary; no primary URL obtained.

**Ranging / localization with SX1280 time-of-flight**
- **Gottschalk, Ayub, Petersen, "Low-power distance ranging for 2D-positioning using LoRa 2.4 GHz", *Internet of Things* vol. 37, May 2026 (DOI 10.1016/j.iot.2026.101945)** `[INDEP]`
  - Sub-2 m outdoor 2D localization: 0.94 m DRMS (least squares), 1.27 m DRMS (direct linear solve).
  - A 6th-degree polynomial + LUT calibration removes bias over 0–150 m.
  - ≈0.7 mJ per ranging exchange; latency ≈200 ms for 20 exchanges and ≈600 ms for 100.
  - Sources: [ScienceDirect](https://www.sciencedirect.com/science/article/pii/S2542660526000752); [DTU Orbit](https://orbit.dtu.dk/en/publications/low-power-distance-ranging-for-2d-positioning-using-lora-24ghz/); [code repo](https://github.com/sadafayubb/LoRa-2.4-tracking-system)
- **"Impact of Environmental Factors on LoRa 2.4 GHz Time of Flight Ranging Outdoors", arXiv 2509.23125 (Sep 2025).** Studies temperature and humidity effects on SX1280 ToF. Numeric results not obtained (arXiv blocked). — [arXiv](https://arxiv.org/html/2509.23125)
- **Andersen, Ballal, Petersen, Ruepp, "Ranging Capabilities of LoRa 2.4 GHz", IEEE WF-IoT 2020 `[OLDER]`.** Accurate ranging up to 1.7 km with ≤0.6 % error. Reliable limit between 1.7 and 2.5 km. — [DTU Orbit](https://orbit.dtu.dk/en/publications/ranging-capabilities-of-lora-24-ghz/); [Semantic Scholar](https://www.semanticscholar.org/paper/Ranging-Capabilities-of-LoRa-2.4-GHz-Andersen-Ballal/edf2122dcadf7c4f46d4a60946ec6369eb42e062)

**High throughput (FLRC) and voice**
- **"Open-source SX1280 2.4 GHz FLRC transceiver: Overcoming sub-GHz LoRa bottlenecks…" (OpenFLRC v1.0, HardwareX/PMC, 2026)** — authors' lab benchmarks
  - 884.3 kbps sustained with PDR ≥ 99.9 % at a 1 ms packet interval. Sub-GHz 433/915 MHz CSS links saturate at 29.38 kbps below a 22 ms interval.
  - Trade-off: sub-GHz links hold to 130 dB attenuation, while the 2.4 GHz FLRC link hits a "sensitivity cliff at 125 dB". FSPL is ≈15 dB higher.
  - ≈US$32.70 per board; not LoRaWAN-compatible. Use case: volcano telemetry.
  - Sources: [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC13693079); [Zenodo](https://zenodo.org/records/21159006); [SSRN](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=7163851); [Bioengineer.org summary](https://bioengineer.org/open-source-2-4-ghz-radio-breaks-loras-data-bottleneck-for-volcano-telemetry/)
- **Uduwaka, Gunawardana et al., "Voice Communication over Meshtastic Networks" (SLIIT, ≈2026).** Compares waveform packetization with semantic STT/TTS. Concludes semantic communication "is the most viable solution" for LoRa mesh. With Codec2, short voice messages "require hundreds of packets and several minutes". (Sub-GHz Meshtastic context, not 2.4 GHz.) — [SLIIT repository PDF](https://rda.sliit.lk/server/api/core/bitstreams/54cca157-cce6-4a2a-92d4-806014bdfc38/content); [ResearchGate](https://www.researchgate.net/publication/413798019_Voice_Communication_over_Meshtastic_Networks)
- **"Voice over Low Data Rate Networks Using Speech-to-Text and Semantic Compression" (≈2025).** Codec2 cuts audio size by >99 %; text transcription cuts airtime further. — [ResearchGate](https://www.researchgate.net/publication/394380603_Voice_over_Low_Data_Rate_Networks_Using_Speech-to-Text_and_Semantic_Compression)
- **"Voice Over LoRa" (≈2024).** Adaptive quorum-based coordination using estimated LoRa airtime. — [ResearchGate](https://www.researchgate.net/publication/381972737_Voice_Over_LoRa). "Voice Messaging over LoRaWAN" (DTU, poster): asynchronous Codec2 voice with fragmentation. — [DTU Orbit](https://orbit.dtu.dk/en/publications/voice-messaging-over-lorawan/)
- **Older voice designs `[OLDER, 2020]`.** QMesh (synchronized flooded Codec2 voice mesh, TAPR DCC 2020) — [paper](https://cdn.hackaday.io/files/1614916909230944/TAPR%20DCC%202020%20Paper.pdf). Beartooth Relay Protocol: Codec2 at 700 bps over LoRa — [arXiv 2008.00021](https://arxiv.org/pdf/2008.00021).

**Mesh routing / multi-band**
- **"Next Generation LoRaWAN: Integrating Multi-Hop Communications at 2.4 GHz", arXiv 2504.00489 (Apr 2025).** Relays take 2.4 GHz end-device frames and forward them to sub-GHz (EU868) gateways. Simulation shows up to 97 % higher average throughput than baselines (simulation only). — [arXiv PDF](https://arxiv.org/pdf/2504.00489)
- **Self-healing mesh without global-time synchronization, arXiv 2401.15168 (Jan 2024).** Implemented on SX1280. Simulation shows fewer collisions and hidden-node handling, plus a hardware proof of concept. — [arXiv](https://arxiv.org/html/2401.15168v1)
- **Community multi-band practice (not peer reviewed).** A MeshCore LR2021 build time-slices one chip: continuous sub-GHz Rx, and a 70 ms 2.4 GHz Rx window about every 1.5 s, with a 1–2 ms band switch. 2.4 GHz runs SF8/BW500/+12 dBm as a repeater backbone (Aug 2026) `[COMMUNITY]`. — [protozauras/meshcore-lr2021-dualband](https://github.com/protozauras/meshcore-lr2021-dualband)

### Inferences
- **Two practical niches emerge from the literature.** (a) Precise low-energy ranging (about 1 m at ≤150 m; about 0.6 % error to 1.7 km). (b) High-rate short-to-medium links (FLRC at hundreds of kbps to Mbps). Neither is easily matched by sub-GHz LoRa. Raw communication range is not where 2.4 GHz LoRa wins.
- **Range figures are setup-dependent.** The 24 km rural figure is from an elevated gateway with LOS. The ≈1 km figure is an urban capacity simulation/measurement at a target PDR. They are not contradictory, but they should not be quoted without conditions.
- **Coexistence evidence is thin and concentrated.** Most of it comes from a small number of groups, mostly France and China. The "robust but high-rate modes vulnerable" conclusion is consistent across them but lacks independent replication.

### Gaps
- **Numbers not extracted** because full text was blocked: the 2025 ACM LoRa/802.11g study, arXiv 2509.23125, and the IEEE indoor paper (only snippets).
- **No field-measured 2.4 GHz LoRa mesh paper.** I found no peer-reviewed 2023–2026 paper measuring a physical 2.4 GHz LoRa multi-hop mesh in the field; the work is simulation or proof of concept.
- **No BLE-specific coexistence paper.** I found no 2023–2026 paper on BLE-vs-2.4 GHz-LoRa coexistence specifically; Wi-Fi dominates the literature.
- **Concurrent dual-band reception.** I found no peer-reviewed study of true concurrent dual-band reception (two radios), nor confirmation from Semtech of whether the LR2021 can receive on both bands simultaneously. The community implementation uses TDM.
- **No 2.4 GHz voice measurements.** Voice-over-LoRa papers mostly test sub-GHz or generic LoRa; I found no 2.4 GHz-specific voice measurement paper.

## 3. Use cases where 2.4 GHz LoRa is winning vs where sub-GHz LoRa or HaLow wins

### Takeaway
2.4 GHz LoRa clearly wins where one global SKU, high packet rate, small antennas or time-of-flight ranging matter more than maximum range. The flagship case is FPV RC control via ExpressLRS; the others are ranging/RTLS, high-rate telemetry (FLRC) and, emerging, mesh backbone links. Sub-GHz LoRa still wins rural and long-distance mesh and massive LoRaWAN deployments. HaLow wins when Mbps, native IP and video are needed and power and EU spectrum allow.

### Cited Findings
- **FPV drone control (ExpressLRS)** `[COMMUNITY]`
  - Guides recommend 2.4 GHz "for most new pilots because of its legality, features and cost". 900 MHz is reserved for very long distance or high noise. — [DroneTrader ELRS guide](https://blog.dronetrader.com/expresslrs/)
  - 2.4 GHz supports up to 1000 Hz packet rates. 900 MHz has more sensitive modes (about −123 dBm at 25 Hz) and better foliage penetration but longer antennas. — [DroneTrader](https://blog.dronetrader.com/expresslrs/); [Drongrif review](https://drongrif.com/en/expresslrs-elrs-full-review-and-comparison-with-other-protocols/)
  - Ranges reported: >100 km on both bands at slow packet rates; a 2.4 GHz entry of 101.3 km (wing, 50 Hz, 2000 mW); 5 km with a ceramic-antenna Rx at 250 Hz and 100 mW LOS. — [Wikipedia: ExpressLRS](https://en.wikipedia.org/wiki/ExpressLRS); [DroneTrader](https://blog.dronetrader.com/expresslrs/)
  - An older article cites 35 km on 2.4 GHz (250 Hz, 100 mW) and 40 km on 900 MHz (10 mW). — [fpv.bg](https://fpv.bg/article?eid=66)
  - ExpressLRS supports simultaneous dual-band 2.4 GHz + 900 MHz ("Gemini X"). — [Wikipedia](https://en.wikipedia.org/wiki/ExpressLRS)
- **Ranging / RTLS.** SX1280 ToF gives 0.94 m DRMS 2D positioning at ≈0.7 mJ per exchange (2026) — [ScienceDirect](https://www.sciencedirect.com/science/article/pii/S2542660526000752). Ranging accuracy holds to 1.7 km (2020) — [DTU Orbit](https://orbit.dtu.dk/en/publications/ranging-capabilities-of-lora-24-ghz/).
- **High-rate continuous telemetry.** About 30× sub-GHz LoRa throughput in lab tests for volcano monitoring (OpenFLRC). — [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC13693079)
- **Indoor / industrial.** Building-wide coverage similar to sub-GHz at SF12, with multiple gateways needed across floors. — [IEEE Xplore 10118662](https://ieeexplore.ieee.org/document/10118662/); [HAL Comm Mag](https://hal.science/hal-04020100/file/LoRa_2_4_Opportunities_IEEE_Comm_Mag_2023_HAL.pdf). Gen 4 is pitched to "match short-range protocol data rates while adding link budget and interference resilience for outdoor and industrial use" `[VENDOR]`. — [Semtech Gen 4 PR](https://www.semtech.com/company/press/semtech-lora-gen-4-addresses-low-power-wireless-range-and-speed-limitations)
- **Global-SKU products.** One 2400–2483.5 MHz plan works worldwide (Meshtastic `LORA_24`) — [Meshtastic docs](https://meshtastic.org/docs/configuration/radio/lora). LR1120 pairs sub-GHz, 2.4 GHz and S-band for "worldwide asset tracking" `[VENDOR, OLDER 2022]` — [CNX Software](https://www.cnx-software.com/2022/04/14/semtech-lr1120-enables-global-asset-tracking-with-multi-band-lora-wifi-and-gnss/).
- **Satellite.** LR1120's satellite path is S-band (1.9–2.2 GHz), not 2.4 GHz ISM, and its LR-FHSS satellite link is transmit-only `[VENDOR]`. — [LR1120 datasheet](https://www.mouser.com/pdfDocs/LR1120_data_sheet_V1_1.pdf); [EDN](https://www.edn.com/semtech-adds-multi-band-capabilities-to-lora-edge-platform/). LR2021/LR2022 add licensed S-band and "satellite links". — [Semtech LR2021 page](https://www.semtech.com/products/wireless-rf/lora-plus/lr2021); [IoT Tech News on Gen 4](https://iottechnews.com/news/semtechs-lora-gen-4-transceivers-improve-range-and-speed/)
- **Mesh backbone (emerging, community).** A MeshCore LR2021 build uses 2.4 GHz as an inter-repeater backbone while clients stay on 868 MHz. A 2.4 GHz-only companion reached the full mesh via a TDM repeater (72+ contacts) `[COMMUNITY]`. — [protozauras repo](https://github.com/protozauras/meshcore-lr2021-dualband)
- **Where sub-GHz wins.** 5–10 km typical at 868 MHz vs ≈1 km for 2.4 GHz in the same analysis — [HAL Falanji et al.](https://hal-cstb.archives-ouvertes.fr/LIG_SRCPR_DRAKKAR/hal-03868942v1). Meshtastic range-test records are on sub-GHz bands — [Meshtastic range tests](https://meshtastic.org/docs/overview/range-tests/). The same community MeshCore project reports 120–160 km multi-hop paths on 868 MHz `[COMMUNITY; internal figures inconsistent]` — [protozauras repo](https://github.com/protozauras/meshcore-lr2021-dualband).
- **Where HaLow wins.** Mbps at km distances (1–11 Mbps at up to 3 km; ≈2 Mbps at 15.9 km) `[VENDOR]` — [Tom's Hardware](https://www.tomshardware.com/networking/super-long-range-wi-fi-works-at-a-range-of-18-miles-halow-standard-aces-a-real-world-test-despite-high-interference). Omdia expects smart-home security cameras and doorbells from 2026 to be the first HaLow traction segment (79 % CAGR) — [Business Wire/Omdia](https://www.businesswire.com/news/home/20250829361026/en/Wi-Fi).

### Inferences
- **The common thread in 2.4 GHz LoRa wins is design for a global market**, not range. Examples: FPV radios sold worldwide, trackers that ship as one SKU, ranging tags. FPV is the only segment where 2.4 GHz LoRa is clearly the market default; elsewhere it remains a minority choice.
- **HaLow and 2.4 GHz LoRa rarely compete directly.** HaLow targets IP cameras, gateways and backhaul at tens to hundreds of mA. 2.4 GHz LoRa targets coin-cell-to-small-battery telemetry, ranging and control. The overlap is "km-scale IP-free sensor links", where sub-GHz LoRa usually beats both on power and range.
- **Satellite story is about S-band, not 2.4 GHz ISM.** Semtech's satellite capability is licensed S-band within the same multi-band chips. Claims that "2.4 GHz LoRa does satellite" should be read that way.

### Gaps
- **No official ELRS leaderboard data.** I could not access ExpressLRS's own documentation or a leaderboard; range records come from secondary guides and Wikipedia.
- **No adoption numbers** found for 2.4 GHz LoRa in RTLS or asset tracking (units, revenue, named customers).
- **No info on EchoStar Lacuna or Sateliot** use of 2.4 GHz or S-band LoRa in this session's searches.

## 4. Limitations of 2.4 GHz LoRa (incl. voice-over-LoRa constraints)

### Takeaway
The main limitations are physics plus regulation and ecosystem:
- About 9 dB more path loss than 868/915 MHz and about 20 dB less chip link budget (+12 dBm TX cap on SX1280/LR2021).
- Worse wall and floor penetration, and a crowded band where high-rate LoRa modes suffer Wi-Fi interference.
- LoRaWAN-2.4 has no LoRa Alliance status, and 3-channel single-SF gateways are scarce.

For voice, 2.4 GHz is actually *better* than sub-GHz LoRa thanks to 10–100× higher bitrates. Flooding-mesh airtime multiplication and lack of fairness are still the binding constraints, and research points to speech-to-text as the practical path.

### Cited Findings
- **Higher path loss and sensitivity cliff.** FSPL is ≈15 dB higher than at sub-GHz (vs 433 MHz). FLRC hits a sensitivity cliff at 125 dB attenuation vs 130 dB for sub-GHz CSS. — [OpenFLRC, PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC13693079)
- **Indoor attenuation.** Higher attenuation through walls and floors; several indoor gateways are needed for multi-floor coverage. — [HAL Comm Mag 2023](https://hal.science/hal-04020100/file/LoRa_2_4_Opportunities_IEEE_Comm_Mag_2023_HAL.pdf)
- **Urban range limited to about 1 km** at 60–90 % PDR targets. — [HAL Falanji et al.](https://hal-cstb.archives-ouvertes.fr/LIG_SRCPR_DRAKKAR/hal-03868942v1)
- **TX power caps.**
  - SX1280: +12.5 dBm; LR2021 at 2.4 GHz: +12 dBm vs +22 dBm sub-GHz `[VENDOR]`. — [SX1280 page](https://www.semtech.com/products/wireless-rf/lora-connect/sx1280); [LR2021 page](https://www.semtech.com/products/wireless-rf/lora-plus/lr2021)
  - The MeshCore dual-band project calls the +12 dBm 2.4 GHz clamp a "hardware limit". — [protozauras repo](https://github.com/protozauras/meshcore-lr2021-dualband)
  - Semtech's 2.4 GHz PHY proposal uses +10 dBm EIRP as its device reference. — [Semtech PHY proposal](https://lora-developers.semtech.com/library/tech-papers-and-guides/physical-layer-proposal-2.4ghz)
- **Crowded band.** LoRa robustness to Wi-Fi depends on parameters; high-data-rate modes are vulnerable `[OLDER 2020]` — [Springer/ACM abstract](https://dl.acm.org/doi/abs/10.1007/s11235-020-00658-w). The 2025 indoor study concludes mitigation "has to be implemented" — [ACM DL 10.1145/3743688](https://dl.acm.org/doi/10.1145/3743688).
- **Ecosystem and gateway scarcity**
  - "LoRa at 2.4GHz is not a project supported by the LoRa Alliance". — [Semtech PHY proposal](https://lora-developers.semtech.com/library/tech-papers-and-guides/physical-layer-proposal-2.4ghz)
  - TTI announced 2.4 GHz support in Feb 2021 `[OLDER]`. TTN forum posts conflict on gateway support. The reference gateway uses multiple SX1280s for 3 channels on one programmable SF. The MikroTik wAP LR2 is the commercial example; frequency plan "LoRa 2.4 GHz with 3 channels (Draft 2)". — [The Things Industries](https://thethingsindustries.com/news/the-things-industries-brings-lora-24ghz-to-the-things-network); [CNX 2021](https://www.cnx-software.com/2021/02/03/lora-2-4ghz-is-now-supported-by-the-things-network/); [TTN forum SX1280](https://www.thethingsnetwork.org/forum/t/sx1280-2-4ghz-lora/45163); [Semtech SX1280 gateway](https://semtech.com/products/wireless-rf/lora-24ghz/sx1280zxxxxgw1)
- **Single-band radios and TDM.** An older Meshtastic forum thread says an SX1280 runs either sub-GHz or 2.4 GHz, so a separate radio is needed for each. — [Meshtastic forum](https://meshtastic.discourse.group/t/sx1280-project-questions/15030). The LR2021 community dual-band firmware uses TDM, giving 2.4 GHz only a 70 ms window per ≈1.5 s. That implies limited 2.4 GHz receive opportunity. — [protozauras repo](https://github.com/protozauras/meshcore-lr2021-dualband)
- **Voice constraints**
  - Codec2 voice messages need "hundreds of packets and several minutes" on Meshtastic (sub-GHz); the semantic STT/TTS approach is judged the most viable. — [SLIIT paper](https://rda.sliit.lk/server/api/core/bitstreams/54cca157-cce6-4a2a-92d4-806014bdfc38/content)
  - Codec2 at 700 bps over LoRa demonstrated `[OLDER]`. — [Beartooth, arXiv 2008.00021](https://arxiv.org/pdf/2008.00021)
  - QMesh needed synchronized flooding to make voice workable `[OLDER]`. — [QMesh TAPR 2020](https://cdn.hackaday.io/files/1614916909230944/TAPR%20DCC%202020%20Paper.pdf)

### Inferences
- **Calculated bitrates** (standard LoRa formula Rb = SF·BW/2^SF·CR)
  - Meshtastic LongFast (SF11/250 kHz/CR4/5): ≈1.07 kbps. That is below Codec2 1200/1300 modes even before headers, so real-time voice is impossible on default sub-GHz presets.
  - 2.4 GHz SF7/812.5 kHz/CR4/5: ≈35.5 kbps. SF5/1625 kHz: ≈100+ kbps†.
  - So a single-hop Codec2 700–3200 bps stream would use only about 2–10 % airtime at 2.4 GHz SF7. **2.4 GHz is the only LoRa band where real-time push-to-talk is physically comfortable.**
- **Mesh flooding multiplies airtime.** Each relay retransmits, so airtime scales with roughly the number of rebroadcasting nodes. Half-duplex radios also cannot relay while receiving. A 3-hop flooded voice stream can saturate a channel that a 1-hop stream barely uses. Without TDMA/slotting (as in QMesh) or managed routing (MeshCore direct routes), voice will starve text and telemetry traffic, which raises fairness concerns.
- **Regulation differs by band.** EU sub-GHz bands are duty-cycle limited (commonly 1 % or 10 %†), which makes streaming voice non-compliant. 2.4 GHz has no comparable duty-cycle cap under EN 300 328† (unverified), but its lower link budget shrinks per-hop distance, so you need more hops (and more airtime) for the same area.
- **Antennas.** Smaller 2.4 GHz antennas help handhelds and drones. The flip side is that the effective aperture of a fixed-gain antenna shrinks with frequency. This is the physical root of the ≈9 dB penalty, which can only be recovered with directional or higher-gain antennas.

### Gaps
- **No measured 2.4 GHz voice latency or MOS.** I found no peer-reviewed measurement of end-to-end voice latency or MOS over 2.4 GHz LoRa or FLRC mesh.
- **EU regulatory text not verified.** EN 300 328 adaptivity (LBT/DAA) requirements, duty-cycle rules and medium-utilisation limits for non-adaptive wideband devices like LoRa are unverified (ETSI text not accessible in this session).
- **No 2.4 GHz gateway sales data.** I found no quantitative data on how many 2.4 GHz LoRa gateways are deployed, or on how many 2.4 GHz frequency plans are active on public networks.

## 5. Market and outlook (Semtech strategy, forecasts, off-grid mesh adoption, next steps through 2027)

### Takeaway
Semtech has moved 2.4 GHz from a standalone niche chip (SX1280, 2017-era) to a standard feature of its multi-band "LoRa Plus / Gen 4" line: LR2021 (Mar 2025), and LR2022 dual-band plus LR2012 sub-GHz (Sep 2025). LoRa revenue hit a record US$68 M in the quarter to Oct 2026 (+69 % YoY). In the off-grid mesh community, 2.4 GHz support exists in Meshtastic (SX1280; LR2021 merged Nov 2026), MeshCore (LR2021 variants) and Reticulum/RNode (SX1280), but adoption is early. The most promising pattern is dual-band: sub-GHz for access and reach, 2.4 GHz for backbone and throughput. No credible market forecast specific to 2.4 GHz LoRa was found.

### Cited Findings
- **LR2021 launch (Mar 10, 2025)** `[VENDOR]`. First LoRa Plus chip with 4th-generation LoRa IP. FLRC up to 2.6 Mbps. Supports LoRa/LoRaWAN at sub-GHz and 2.4 GHz plus Sidewalk, Sigfox, Wi-SUN FSK and wM-Bus; Z-Wave, BLE and 802.15.4 compatibility via third-party stacks. CNX's headline names Meshtastic among supported protocols. — [Semtech PR](https://www.semtech.com/company/press/semtech-launches-lora-plus-lr2021-transceiver-with-lora-gen-4-technology); [Business Wire](https://www.businesswire.com/news/home/20250310696498/en); [CNX Software](https://www.cnx-software.com/2025/03/13/semtech-lr2021-lora-plus-transceiver-supports-lora-gen-4-amazon-sidewalk-meshtastic-wm-bus-wi-sun-fsk-and-z-wave/)
- **Gen 4 expansion (Sep 22, 2025)** `[VENDOR]`. LR2022 (dual-band: sub-GHz, 2.4 GHz or satellite) and LR2012 (sub-GHz, −142 dBm), built on LR2021, and compatible with >450 M deployed LoRa devices. — [Semtech PR](https://www.semtech.com/company/press/semtech-lora-gen-4-addresses-low-power-wireless-range-and-speed-limitations); [Morningstar/Business Wire](https://www.morningstar.com/news/business-wire/20250922563009/semtech-lora-gen-4-addresses-low-power-wireless-range-and-speed-limitations); [IoT Tech News](https://iottechnews.com/news/semtechs-lora-gen-4-transceivers-improve-range-and-speed/)
- **Award and marketing.** LR2021 won a 2026 EDGE Award. — [Semtech PR](https://www.semtech.com/company/press/semtechs-lora-plus-lr2021-transceiver-wins-2026-edge-award). Semtech also markets LR2021 for "high-speed image transfer" (blog title only; content not read). — [Semtech blog](https://blog.semtech.com/fast-long-range-communication-semtech-lr2021-enables-high-speed-image-transfer-without-compromise)
- **Financials: Q3 FY2027 (quarter ended Oct 25, 2026; reported Nov 23, 2026)**
  - Record LoRa-enabled net sales of US$68 M, +18 % QoQ and +69 % YoY. Management expects similar LoRa growth in Q4.
  - Total revenue US$423.0 M (+58 % YoY). Industrial segment US$208 M, "driven by another record quarter for LoRa".
  - Figures preliminary pending the 10-Q. LoRa revenue is not broken out by 2.4 GHz vs sub-GHz.
  - Sources: [Semtech PR](https://www.semtech.com/company/press/semtech-announces-third-quarter-of-fiscal-year-2027-results); [SEC 8-K Ex. 99.1](https://www.sec.gov/Archives/edgar/data/88941/000008894126000045/smtc-10252026x8k991.htm); [eeNews Europe](https://www.eenewseurope.com/en/semtech-posts-record-q3-sales-as-revenue-surges-58); [Investing.com transcript](https://ca.investing.com/news/stock-market-news/earnings-call-transcript-semtech-tops-q3-2027-estimates-shares-swing-93CH-4976864)
- **Older multi-band platform (LR1120, 2022).** Already combined sub-GHz, 2.4 GHz and S-band `[OLDER]`. — [CNX Software 2022](https://www.cnx-software.com/2022/04/14/semtech-lr1120-enables-global-asset-tracking-with-multi-band-lora-wifi-and-gnss/)
- **Market forecasts (low quality, directional only)**
  - Syndicated estimates for the LoRa/LoRaWAN market in 2026 range from about US$5.9 B (24.7 % CAGR to 2035) to about US$11.4 B. Definitions differ, and the search summary's attribution between these pages is uncertain. — [GM Insights](https://www.gminsights.com/industry-analysis/lorawan-market); [360iResearch](https://www.360iresearch.com/library/intelligence/lora-lorawan-iot)
  - A trade blog predicts "wider adoption of 2.4 GHz spectrum integration" in 2026 as hybrid sub-GHz + 2.4 GHz designs. — [Atomsenses](https://atomsenses.com/company/news/2026-lorawan-iot-trends-whats-new-in-low-power-wide-area-networks)
  - HaLow: ABI Research (as quoted by Elecrow) forecasts 19 M units in 2025 rising to 124 M in 2030 (45 % CAGR). — [Elecrow](https://www.elecrow.com/blog/wi-fi-halow-complete-guide-2.html). Omdia forecasts a 79 % CAGR. — [Business Wire/Omdia](https://www.businesswire.com/news/home/20250829361026/en/Wi-Fi)
- **Meshtastic**
  - The firmware has an `SX1280Interface` and rejects the 2.4 GHz region on radios without wide-LoRa capability. — [RadioInterface.cpp](https://github.com/meshtastic/firmware/blob/master/src/mesh/RadioInterface.cpp)
  - LR2021 Linux-native PR #11138 (opened Jul 22, 2026) was closed Nov 26, 2026 because its content "already landed" via merged PRs #11215, #11252 and #11279. — [PR #11138](https://github.com/meshtastic/firmware/pull/11138)
  - Community-supported devices include SX1280 boards (e.g. a LILYGO LoRa32 SX1280 variant). — [Meshtastic community-supported devices](https://meshtastic.org/docs/hardware/devices/community-supported/)
- **MeshCore**
  - NiceRF LoRa2021 (LR2021 sub-GHz + 2.4 GHz) variant PR #2739. Shared LR2021 support is reported as landed through several merged changes. — [PR #2739](https://github.com/meshcore-dev/MeshCore/pull/2739); [Issue #2740](https://github.com/meshcore-dev/MeshCore/issues/2740)
  - Community dual-band TDM firmware dated Aug 2026, on MeshCore 1.16.7 + Zephyr. — [protozauras repo](https://github.com/protozauras/meshcore-lr2021-dualband)
  - The Seeed SenseCAP MeshTracker X1 uses LR2021 but is sold for 863–928 MHz; official MeshCore support was "in development" with a community port flashable. — [Seeed store](https://www.seeedstudio.com/SenseCAP-MeshTracker-X1-for-Meshcore-p-7047.html); [NodakMesh first look](https://nodakmesh.org/blog/seeed-sensecap-meshtracker-x1-first-look)
  - LilyGo T-Display P4 has an LR2021 variant adding 2.4 GHz LoRa. — [Mesh101 device page](https://mesh101.com/devices/lilygo-t-display-p4/)
- **Reticulum / RNode**
  - SX1280 driver upstream since early 2024. — [RNode Firmware 1.72](https://git.hackliberty.org/Git-Mirrors/RNode_Firmware/src/tag/1.72)
  - CE v1.74 brings SX1280 data-rate fixes and PA curves; the openCom XL runs SX1262 and SX1280 simultaneously (true concurrent dual-band with two radios). — [RNode CE v1.74](https://git.hackliberty.org/Git-Mirrors/RNode_Firmware_CE/src/tag/v1.74)
  - LilyGo T3S3 is available with SX1280. — [RNode CE README](https://git.hackliberty.org/Git-Mirrors/RNode_Firmware_CE/raw/commit/2046c8a962b131f1310db3eded4744c222138bc5/README.md); [707decoder RNode CE fork](https://github.com/707decoder/RNode_Firmware_CE)

### Inferences
- **Semtech's 2.4 GHz strategy is now "multi-band by default".** 2.4 GHz is bundled into Gen 4 parts alongside sub-GHz and S-band rather than sold as a separate product line. The bet is on global SKUs, higher-rate FLRC and the ability to negotiate one BOM for many regions. With LoRa revenue at record levels (+69 % YoY), Semtech has the resources to keep pushing Gen 4; how much of that revenue is 2.4 GHz is not disclosed.
- **Off-grid mesh adoption is likely to follow cheap LR2021 boards.** Three firmware ecosystems added or merged LR2021/SX1280 support during 2024–2026, but the default hardware and presets remain sub-GHz. 2.4 GHz is therefore likely to grow first as a backbone or high-rate overlay between repeaters, with roof-mounted dual-band nodes, rather than for handheld clients. Single-chip LR2021 nodes must time-slice, which limits 2.4 GHz capacity; two-radio designs (openCom XL style) avoid this.
- **Likely next steps through 2027** (speculative, based on the trends above)
  1. More LR2021/LR2022 modules and boards (Seeed, NiceRF, LilyGo, RAK) and official Meshtastic/MeshCore builds exposing 2.4 GHz presets.
  2. Dual-band repeaters as a mesh pattern.
  3. Voice and image features on 2.4 GHz or FLRC links, probably via semantic/STT compression rather than streaming.
  4. Continued ExpressLRS dominance in FPV, with dual-band (Gemini) hardware growing.
  5. Possible LoRa Alliance discussion of 2.4 GHz regional parameters. **No evidence found that this is under way.**
- **HaLow is gaining real momentum** (Wi-Fi Alliance certification, multiple chip vendors, ABI/Omdia growth forecasts). It competes more with sub-GHz LoRa in camera, gateway and IP use cases than with 2.4 GHz LoRa.

### Gaps
- **No 2.4 GHz-specific forecasts.** I found no analyst forecast (ABI, IoT Analytics, Berg Insight) specific to 2.4 GHz LoRa units or revenue. Generic LoRa market figures come from low-quality syndicated sources, and the ABI HaLow forecast was seen only via a secondary blog.
- **Semtech's own words not read.** Semtech investor-presentation language on 2.4 GHz/multi-band could not be read (semtech.com blocked). Q3 FY27 call commentary on Gen 4 or 2.4 GHz design wins was not extracted beyond headline LoRa figures.
- **Merged Meshtastic LR2021 PRs not inspected.** I did not open PRs #11215, #11252 and #11279, so whether ESP32/nRF52 LR2021 targets with 2.4 GHz are officially supported in a release is unconfirmed.
- **No mesh-community usage data.** I found no statistics on the share of Meshtastic, MeshCore or Reticulum nodes on 2.4 GHz.
- **Hosts to allow for full-text verification:** semtech.com, arxiv.org, ncbi.nlm.nih.gov, dl.acm.org, hal.science, iris.polito.it, businesswire.com, mesh101.com and lora.vsb.cz were unreachable from this session. Allowing them would let a follow-up verify the snippet-derived numbers above.
