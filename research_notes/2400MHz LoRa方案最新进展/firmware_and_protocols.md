# Open-source firmware and protocol support for 2.4 GHz LoRa (as of 5 December 2026)

Method note: the primary evidence is GitHub data, pulled through the GitHub search API: PR and issue titles, bodies, dates and merge status for meshtastic/firmware, meshtastic/protobufs, meshtastic/Meshtastic-Android, meshcore-dev/MeshCore and markqvist/RNode_Firmware. I also read the Meshtastic firmware source on the `develop` branch (`RadioInterface.cpp`, `MeshRadio.h`, `AudioModule.h/.cpp`) as of 2026-12-05, plus the official docs. youtube.com, muzi.works, zeroretries.org and vigyata.ai could not be reached from this research session (DNS blocked), so I could only check the Data Slayer video claims indirectly. In these notes, "merged" means the PR was merged according to the GitHub API. "Closed" without a merge date means it was closed unmerged.

## 1. Meshtastic: SX128x / LR1121 support, the LORA_24 region, versions, presets, limitations

### Takeaway
Meshtastic has supported 2.4 GHz LoRa for years through a dedicated `LORA_24` region (2400–2483.5 MHz). It treats that region as "wide LoRa": every preset is mapped to the SX128x bandwidths (406.25, 812.5 or 1625 kHz). It works on SX1280 boards and, since 2024–2025, on a growing list of LR1121 (and now LR2021) boards. 2025–2026 brought mostly hardening: LR11xx reconfiguration fixes, long interleaving, bandwidth validation and live reconfiguration. Plus new hardware such as the T-Lora Pager, T-Beam Supreme/1W LR1121, Muzi Base Duo and ELRS receivers. FLRC/GFSK presets and dual-radio operation are still unmerged drafts or prototypes.

### Cited Findings
**Region definition and preset mapping (current `develop` source, Dec 2026)**
- `RDEF(LORA_24, 2400.0f, 2483.5f, 100, 10, false, true, PROFILE_STD, PRESET(LONG_FAST), 0)`: 2400–2483.5 MHz, 100% duty cycle, 10 dBm firmware power limit, `wide_lora = true`, standard profile, default preset LONG_FAST — [meshtastic/firmware RadioInterface.cpp (develop)](https://github.com/meshtastic/firmware/blob/develop/src/mesh/RadioInterface.cpp)
- The docs list LORA_24 as "2.4 GHz band worldwide", 2400.0–2483.5 MHz, duty cycle 100, power limit 10 dBm. They also note that the limit is a firmware ceiling, not a national legal limit — [Meshtastic LoRa config docs](https://meshtastic.org/docs/configuration/radio/lora/)
- Preset → bandwidth mapping when `wideLora` is true (sub-GHz value in brackets): SHORT_TURBO 1625 kHz (500), SF7. SHORT_FAST 812.5 (250), SF7. SHORT_SLOW 812.5 (250), SF8. MEDIUM_FAST 812.5 (250), SF9. MEDIUM_SLOW 812.5 (250), SF10. MEDIUM_TURBO 1625 (500), SF9. LONG_TURBO 1625 (500), SF11. LONG_FAST (default) 812.5 (250), SF11, CR 4/5. LONG_MODERATE 406.25 (125), SF11. LONG_SLOW 406.25 (125), SF12. LITE/NARROW/TINY presets do not scale — [meshtastic/firmware MeshRadio.h (develop)](https://github.com/meshtastic/firmware/blob/develop/src/mesh/MeshRadio.h)
- When the region is wide LoRa, the preamble is clamped to `wideLoraPreambleLengthDefault` ("12 is the default for operation above 2GHz"). CAD timing follows the SX1280 datasheet formula, and the code comment notes "SX1280, LR1120 and LR2021 all run here" — [RadioInterface.cpp (develop)](https://github.com/meshtastic/firmware/blob/develop/src/mesh/RadioInterface.cpp)
- PR #5112 "Wide_Lora uses 12 symbols to be compatible with SX1280" (caveman99), merged 2024-10-20 — [PR #5112](https://github.com/meshtastic/firmware/pull/5112)
- If the region is set to LORA_24 on a chip that cannot do wide LoRa, the firmware logs "LoRa chip does not support 2.4GHz. Revert to unset" and resets the region to UNSET — [RadioInterface.cpp (develop)](https://github.com/meshtastic/firmware/blob/develop/src/mesh/RadioInterface.cpp)
- The firmware includes driver interfaces for SX1280, LR1110, LR1120, LR1121 and LR2021 alongside the SX126x/SX127x families — [RadioInterface.cpp includes (develop)](https://github.com/meshtastic/firmware/blob/develop/src/mesh/RadioInterface.cpp)
- The docs' special bandwidth table maps `800` → 812.5 kHz and `1600` → 1625.0 kHz for manual (non-preset) settings. The CLI acceptable-values list omits them, so the docs are inconsistent here — [Meshtastic LoRa config docs](https://meshtastic.org/docs/configuration/radio/lora/)

**Timeline of 2.4 GHz-relevant firmware PRs (dates from GitHub)**
- 2022-12/2023-01: Initial board support for "BETAFPV ELRS Micro TX Module 2.4G with ESP32 CPU", merged 2023-01-07, which shows that ELRS 2.4 GHz hardware was an early Meshtastic SX1280 target — [PR #2108](https://github.com/meshtastic/firmware/pull/2108)
- 2023-12-18: SX1280 support added to the Linux-native (Portduino) build, merged — [PR #3023](https://github.com/meshtastic/firmware/pull/3023)
- 2024-10-24: "Update variant.h fix sx1280 power", merged — [PR #5140](https://github.com/meshtastic/firmware/pull/5140)
- 2024-12-17: "Added support for the LR1121 radio to the NRF52 Pro-Micro", merged — [PR #5515](https://github.com/meshtastic/firmware/pull/5515)
- 2025-09-13: "T-Lora Pager: Support LR1121 and SX1280 models", merged. The author tested only the LR1121 model and had no SX1280 unit to test — [PR #7956](https://github.com/meshtastic/firmware/pull/7956)
- 2025-09-25: "Fix 2.4GHz reconfiguration on LR11xx", merged — [PR #8102 (title/date from GitHub search)](https://github.com/meshtastic/firmware/pull/8102)
- 2025-10-31: "Add LR1121 support for T-Beam SUPREME ESP32-S3", merged — [PR #8349](https://github.com/meshtastic/firmware/pull/8349)
- 2026-01-29: "enable long interleaving mode for LR11x0 and SX128x", merged. The author notes it breaks compatibility only with SX127x, which "can't talk" to LR11x0 anyway because of a sync-word bug and cannot use 2.4 GHz at all — [PR #9399](https://github.com/meshtastic/firmware/pull/9399)
- 2026-03-22: "apply all LoRa config changes live without rebooting", merged — [PR #9962](https://github.com/meshtastic/firmware/pull/9962)
- 2026-05-08: LR2021 radio on nRF Pro-Micro, merged — [PR #10401](https://github.com/meshtastic/firmware/pull/10401)
- 2026-08-05: "Lr1121 tcxo optional tries xtal first", merged — [PR #11215](https://github.com/meshtastic/firmware/pull/11215)
- 2026-08-01, closed unmerged: "fix(radio): validate 2.4 GHz bandwidths". The PR documents a real bug. On a real Muzi Base/LR1121 running `2.8.0.d0e9d02`, and on a T3-S3/SX128x, a custom LORA_24 bandwidth of 125 kHz was accepted and persisted. RadioLib then raised critical error 7 (`INVALID_RADIO_SETTING`), and display nodes appeared frozen — [PR #11317](https://github.com/meshtastic/firmware/pull/11317)
- 2026-10-20: "T-Beam 1W: support the LR1121 and LR2021 radio modules", merged — [PR #12204](https://github.com/meshtastic/firmware/pull/12204)
- 2026-11-25: "ESP32: don't strand LoRa packets across light sleep, and wake on SX128X_DIO1", merged — [PR #11967](https://github.com/meshtastic/firmware/pull/11967)
- 2026-11-10, open draft: "mesh: FLRC and GFSK presets for SX128x, GFSK for SX126x (EU_868)". It adds 8 local presets to LORA_24: FLRC_TURBO/FAST/MEDIUM/LONG and GFSK_TURBO/FAST/MEDIUM/LONG. FLRC_TURBO is #64 at 1300 kb/s CR 1/1 (−96 dBm datasheet sensitivity) and FLRC_FAST is #65 at 1300 kb/s CR 1/2 (−99 dBm). Presets are set by number (e.g. `--set lora.modem_preset 66`). The apps and protobufs don't know about them, and each one derives its own channel name, so they don't interoperate with LoRa presets — [PR #12339](https://github.com/meshtastic/firmware/pull/12339)
- 2026-07-23, closed (prototype): "Prototype dual-radio channels on RadioMaster Nomad". Both LR1121s in the Nomad run as independent PHYs (tested on sub-GHz US MediumFast plus a ShortTurbo second radio), capped at 10 dBm. It does not bridge channels, and no external peer acknowledged the channel-1 test packet — [PR #11160](https://github.com/meshtastic/firmware/pull/11160)
- 2026-11-05, open: "add ExpressLRS ESP32-C3 + LR1121 RX modules as DIY targets". It was tested on hardware with the HGLRC C3 900/2400 dual-band RX. It notes that "ExpressLRS 3.6+ flashes the LR1121 with a non-public firmware image (device byte 0xF3)", so RadioLib fails with `CHIP_NOT_FOUND`. The PR re-flashes Semtech's official 1.4 transceiver image to recover — [PR #12312](https://github.com/meshtastic/firmware/pull/12312)
- Open since 2025-08-06: "Add base generic ELRS targets", a discussion PR about supporting all ELRS hardware — [PR #7565](https://github.com/meshtastic/firmware/pull/7565)

**Muzi Base Duo in Meshtastic**
- The Base Duo uses the Elecrow nRFLR1121 module (nRF52840 + Semtech LR1121, 8 MB QSPI flash, BLE 5) with frequency options of 868 MHz, 915 MHz and 2.4 GHz "worldwide". It claims hardware support for "increased data-rates up to 12 times faster compared with the current Short Turbo preset". The firmware file is `firmware-muzi-base-X.X.X.xxxxxxx.uf2` — [Meshtastic docs: muzi works BASE System](https://meshtastic.org/docs/hardware/devices/muziworks/muzi-base/)
- The vendor also states that "SF5 and GFSK are not supported by Meshtastic... yet!", and both Base Uno and Base Duo are "fully supported by Meshtastic through the Backer Program" — [search summary of Meshtastic docs/muzi.works](https://meshtastic.org/docs/hardware/devices/muziworks/muzi-base/) (muzi.works itself was unreachable from this session)
- Launch pricing: Base Uno $25, Base Duo $35, Super IO $32. The board ships pre-flashed with Meshtastic — [LinuxGizmos](https://linuxgizmos.com/muzi-unveils-launches-modular-base-board-system-for-meshtastic-mesh-networking/)
- Muzi-specific firmware PRs from 2026: "Alternate button handling for Muzi Base without screen", merged 2026-09-09 — [PR #11800](https://github.com/meshtastic/firmware/pull/11800). "fix(muzi-base): reduce idle power and correct DM-only buzzer", closed 2026-08-22 — [PR #11569](https://github.com/meshtastic/firmware/pull/11569)

### Inferences
- Raw LoRa PHY rates follow from the source mapping (rate = SF·BW/2^SF·CR; my calculation, not an official figure). LONG_FAST at 2.4 GHz (SF11/812.5 kHz/CR4/5) gives about 3.5 kbps, versus about 1.07 kbps at sub-GHz. SHORT_FAST gives about 35.5 kbps and SHORT_TURBO (SF7/1625 kHz) about 71 kbps. Every preset gets 3.25× the bitrate (and correspondingly roughly 5 dB less sensitivity), on top of the higher free-space path loss at 2.4 GHz.
- The three TURBO presets use 1625 kHz. As far as I know, the LR1121's 2.4 GHz LoRa path tops out at 812.5 kHz, and PR #11317 describes per-radio bandwidth validation. So LR1121 nodes probably cannot run the TURBO presets at 2.4 GHz that SX1280 nodes can, which would be an interop hazard in mixed SX1280/LR1121 meshes. This is unverified; see Gaps.
- The vendor's "12× faster than Short Turbo" claim for the Base Duo needs SF5 and/or GFSK. The vendor itself says Meshtastic doesn't support those, so stock Meshtastic does not deliver it today. PR #12339 (FLRC/GFSK, SX128x only, draft) is the closest upstream work.
- The LORA_24 region's 10 dBm cap and 100% duty cycle make 2.4 GHz attractive in duty-cycle-limited regions such as the EU. The trade-off is much shorter range than sub-GHz at the same preset name.

### Gaps
- I couldn't pin down the exact firmware version or date when LORA_24 and SX1280 support first appeared, likely around 2022 (1.3/2.0 era). Release notes and atom feeds couldn't be fetched (GitHub releases endpoints were blocked), and web search returned nothing reliable.
- No official confirmation of the maximum bandwidth the LR1121 accepts at 2.4 GHz inside Meshtastic, or of how TURBO presets behave on LR1121.
- Current stable release number as of Dec 2026: GitHub evidence shows a 2.8.x line (2.8.0 referenced in PR #11317; the Android app references protobufs v2.8.3, Nov 2026), but I couldn't read the release list directly.

## 2. Meshtastic voice (Codec2 / push-to-talk / audio messages): status in 2025–2026

### Takeaway
As of December 2026, the only voice feature in stock Meshtastic firmware is the long-standing, explicitly experimental Audio module. It is a push-to-talk, real-time Codec2 stream. It is compiled only for ESP32 + SX1280 builds and is meant for the LORA_24 (2.4 GHz) region, with an external I2S mic and amp; documented boards are the TLora 2.1-1.8 and T3-S3 SX1280. 2026 activity was maintenance. There was a security fix (Jul 2026), new Codec2 700C/450 modes added to the protobufs (Sep 2026), a firmware/library mismatch found in Nov 2026 (fix PR still open), and gating of the module to 2.4 GHz-capable radios. Every "voice message" attempt in clients or forks remained unmerged. I found no official alpha or beta release that adds voice for LR1121 or nRF52 devices such as the Muzi Base Duo.

### Cited Findings
**What exists in stock firmware**
- Docs (versioned for Meshtastic 2.8): the Audio module is **experimental**. It needs "an ESP32-based device with an SX128x radio operating on the 2.4 GHz ISM band", because "sub-1GHz bands are too narrow for continuous audio packets, even in Short and Fast modes". Only the LilyGo TLora 2.1-1.8 and TLora T3S3 are supported. It needs a MAX98357 I2S amp and an MSM261S4030H0 I2S MEMS mic. It is half-duplex, the PTT default is GPIO 39, it is "designed for channels with 2 kbit/s or more", and the bitrates are CODEC2 3200/2400/1600/1400/1300/1200/700B/700. Android and the Web UI expose it, Apple clients do not — [Meshtastic Audio Module docs](https://meshtastic.org/docs/configuration/module/audio/)
- Source compile guard: `#if defined(ARCH_ESP32) && defined(USE_SX1280) && !MESHTASTIC_EXCLUDE_AUDIO`, so there is no stock audio on nRF52 or LR1121 devices. The firmware default mode is `CODEC2_700`. Packets carry a 4-byte header (magic `0xC0 0xDE 0xC2` + mode) and as many Codec2 frames as fit in the max data payload ("max 233 bytes + 4 header bytes"). They are sent with `want_ack = false` ("Audio is shoot&forget") and `priority = MAX` on port `AUDIO_APP` — [AudioModule.h (develop)](https://github.com/meshtastic/firmware/blob/develop/src/modules/esp32/AudioModule.h), [AudioModule.cpp (develop)](https://github.com/meshtastic/firmware/blob/develop/src/modules/esp32/AudioModule.cpp)
- The module only starts if `myRegion->profile->audioPermitted` is true. `PROFILE_STD` (used by LORA_24 and US) permits audio, while `PROFILE_EU868`, `PROFILE_LITE` and the ham profiles do not — [RadioInterface.cpp (develop)](https://github.com/meshtastic/firmware/blob/develop/src/mesh/RadioInterface.cpp)
- The protobuf schema describes the audio port as carrying encapsulated Codec2 packets that work "only on 2.4 GHz bandwidths for now" — [Meshtastic protobufs docs (buf.build)](https://buf.build/meshtastic/protobufs/docs/5f00ad5691ae7d8a03fd92437b81e9a424e3483f:meshtastic)
- A `ChannelSettings.audio_permitted` protobuf field was added in 2024-07 — [protobufs PR #533](https://github.com/meshtastic/protobufs/pull/533)

**2026 activity (dates from GitHub)**
- 2026-03-31, closed unmerged: "Audio module dev" (aseiger), a "*significant* re-work of the audio module, explicitly to support the Lilygo T3S3 SX1280 + MVSR board". The author's "pie-in-the-sky hope is that this enables an off-the-shelf board to work as a neato mesh walkie-talkie". The author openly says much of it was LLM-assisted. It required protobuf changes — [firmware PR #10043](https://github.com/meshtastic/firmware/pull/10043). The companion protobuf PR is still open — [protobufs PR #881](https://github.com/meshtastic/protobufs/pull/881)
- 2026-05-21, open: issue "Audio module should be excluded from non-2.4GHz capable radios" (garthvh). The Apple client already gates the Audio config screen to region LORA_24 (code 13) — [issue #10522](https://github.com/meshtastic/firmware/issues/10522). Fix PRs that limit audio metadata to "ESP32 + SX1280, Audio compiled in, and region LORA_24" were closed 2026-07-01 without merge — [PR #10843](https://github.com/meshtastic/firmware/pull/10843), [PR #10844](https://github.com/meshtastic/firmware/pull/10844)
- 2026-07-17, merged: "AudioModule: validate codec2 header and bound the RX decode reads" (caveman99). It fixes a NULL dereference and an out-of-bounds read reachable from crafted `AUDIO_APP` payloads. It notes the module "is ESP32 + 2.4 GHz / wide-LoRa only" and has "no native build or existing test coverage". Frames with a different codec2 mode are now dropped, because "interoperable audio already requires both ends to run the same codec2 bitrate" — [PR #11036](https://github.com/meshtastic/firmware/pull/11036)
- 2026-09-07, merged: protobufs "Add CODEC2_700C and CODEC2_450, deprecate 700 and 700B". 700C becomes the "default for new configurations" and 450 targets "slower modem presets" — [protobufs PR #1064](https://github.com/meshtastic/protobufs/pull/1064)
- 2026-11-26, open: issue reporting that the protobufs offer 700C/450 but the linked `meshtastic/ESP32_Codec2` library has neither and `assert`s on them. The firmware default is still the deprecated `CODEC2_700`. Found by code reading, not reproduced on hardware — [issue #12520](https://github.com/meshtastic/firmware/issues/12520)
- 2026-11-27, open: "fix(audio): switch to meshtastic/codec2 for 700C and 450 support" (codec2 v1.1.0). It was compiled for `tlora-t3s3-v1` (Flash 94.6%), and the author states "no SX1280 audio hardware was available here to test on-device" — [PR #12522](https://github.com/meshtastic/firmware/pull/12522)
- 2026-12-03, merged (Android): hides Codec2 700C and 450 "until firmware supports them" (gated on firmware #12522 shipping) — [Meshtastic-Android PR #8405](https://github.com/meshtastic/Meshtastic-Android/pull/8405)

**Voice-message attempts in clients and forks (all unmerged or experimental)**
- 2025-06-29, closed unmerged: Android "feat: Add audio messaging". It used Codec2 at 1200 bps, with the libcodec2-android library copied from sh123/codec2_talkie, hold-to-record, and messages combined via replyId — [Meshtastic-Android PR #2297](https://github.com/meshtastic/Meshtastic-Android/pull/2297)
- 2026-04-04, closed unmerged: Android "Voice Burst". It used Codec2 700B, a maximum burst of 1 s (~88 bytes, a single MeshPacket), a minimum of 30 s between sends, DM-only, on provisional port PRIVATE_APP (256) — [Meshtastic-Android PR #4994](https://github.com/meshtastic/Meshtastic-Android/pull/4994)
- 2026-08-20, closed the next day: feature request for neural-codec-compressed (EnCodec-style) voice clips in chat — [issue #11555](https://github.com/meshtastic/firmware/issues/11555)
- Community fork "T-deck_Audio_message", based on Meshtastic v2.8.2. It records voice messages of up to 10 s, uses Codec2 (default 1300 bps; 700C–3200 selectable) and sends ordinary packets with no protobuf changes, so it is mesh-compatible with 2.8.x. A 10 s message is about 8 packets (about 2.8–3 s of airtime) on Short Slow. The author says LongFast is text-only (about 2.1 s of airtime per voice packet). It supports only the SX1262 T-Deck/T-Deck Plus, not the SX1280 variant, and is marked "experimental build — not tested on physical hardware" — [GitHub StrazPrzyszlosci/T-deck_Audio_message](https://github.com/StrazPrzyszlosci/T-deck_Audio_message)
- "Voicetastic" is a client-side voice-message protocol over Meshtastic PRIVATE_APP (protocol v3) with FEC and receiver-driven NACKs. Its reference codec is AMR-NB, and it is implemented as a Rust crate with CLI, GUI and Android front-ends — [voicetastic-core wiki](https://raw.githubusercontent.com/wiki/voicetastic/voicetastic-core/Home.md)
- The ATAK plugin sends Codec2 700C voice over Meshtastic — [DeepWiki: meshtastic/ATAK-Plugin voice](https://deepwiki.com/meshtastic/ATAK-Plugin/5.1-voice-communication)
- An academic paper (SLIIT, Sri Lanka) reports that even with Codec2, a 3-second voice message needs hundreds of packets and minutes to deliver under duty-cycle limits, and argues for "semantic communication" instead. I couldn't read the full paper; this comes from the search summary — [SLIIT paper PDF](https://rda.sliit.lk/bitstreams/54cca157-cce6-4a2a-92d4-806014bdfc38/download)
- The old forum thread "PTT Voice Transmission" (2020) is the origin of the community idea — [Meshtastic discourse](https://meshtastic.discourse.group/t/ptt-voice-transmission/356)

### Inferences
- "Voice over Meshtastic" in December 2026 is real but niche: experimental, ESP32 + SX1280 only, 2.4 GHz only, DIY audio wiring, no app UI for recording, and not yet working with the newer Codec2 modes. Maintainer framing ("experimental", "no test coverage", the decision to gate it to 2.4 GHz) shows it is tolerated rather than a flagship feature.
- 2.4 GHz is effectively required for real-time PTT. At 700 bps, the codec needs about 20% of LONG_FAST's raw 3.5 kbps at 2.4 GHz before mesh overhead and rebroadcasts, but more than 65% of sub-GHz LONG_FAST's 1.07 kbps. That matches the docs' "≥2 kbit/s" guidance (my calculation). Store-and-forward "voice messages" (T-Deck fork, Voicetastic, Android PRs) can run on sub-GHz but cost a lot of airtime.
- Upstream has nothing for LR1121 or nRF52 devices (the Base Duo is nRF52840 + LR1121 with no mic or speaker). So any voice shown on a Base Duo would have to come from unreleased or third-party code, or the voice talk was forward-looking.

### Gaps
- I couldn't access Meshtastic Discord or recent official blog posts on voice. No official Meshtastic blog announcement of a "voice alpha" was found.
- I couldn't confirm whether any Meshtastic alpha build (2.8.x/2.9.x) adds audio for LR1121 or nRF52.
- No community field-test reports (audio quality, latency, multi-hop behaviour) for the stock Audio module were found.

## 3. Earlier and adjacent voice-over-LoRa efforts (context)

### Takeaway
Codec2-over-LoRa predates Meshtastic voice. The best-known efforts are sh123's ESP32 projects (an LoRa DV handheld plus the Codec2 Talkie Android app with an ESP32 KISS modem) and dudmuck's lora_codec2. In 2025 LilyGO commercialised the idea with the T3-S3 MVSR voice kit, which is available with an SX1280. On the Reticulum side, LXST now provides working Codec2/Opus voice calls.

### Cited Findings
- sh123's esp32_loradv is an ESP32 Codec2/Opus digital-voice handheld targeting SX1268/SX1278 (sub-GHz), not SX1280. It "mimics an ordinary FM walkie-talkie", sending codec frames without a protocol, with Codec2 for low bitrates and Opus for medium/high — [awesome.ecosyste.ms: sh123/esp32_loradv](https://awesome.ecosyste.ms/projects/github.com%2Fsh123%2Fesp32_loradv)
- sh123's Codec2 Talkie (Android) is meant for amateur-radio digital-voice experiments with cheap LoRa + ESP32 boards via a KISS modem. Its libcodec2-android library was reused by the 2025 Meshtastic Android audio-messaging PR — [codec2_talkie wiki](https://www.github.com/sh123/codec2_talkie/wiki); [Meshtastic-Android PR #2297](https://github.com/meshtastic/Meshtastic-Android/pull/2297)
- LILYGO T3-S3 MVSR "LoRa voice communication kit" (CNX Software, 2025-03-28): it can use an SX1280 2.4 GHz module instead of an SX1262. The walkie-talkie sketch uses Codec2 at 3200 bps (8 kHz, 16-bit). The article cites link rates of "up to 2.6 Mbps with FLRC, 200 Kbps with LoRa"; treat the FLRC figure with caution, since the SX1280 datasheet's FLRC maximum is 1.3 Mb/s — [CNX Software](https://www.cnx-software.com/2025/03/28/a-lora-based-walkie-talkie-meet-lilygo-t3-s3-mvsr-lora-voice-communication-kit/)
- The T-Deck fork credits these predecessors: dudmuck/lora_codec2 (Codec2 fragmentation over SX1262), NadeeshaNJ/Ranger (Codec2 1300 + LoRa on ESP), deulis/ESP32_Codec2 (the library behind the original Meshtastic AudioModule), and varna9000/reticulum-tdeck (an ES7210 mic driver and Codec2 encoder fixes) — [T-deck_Audio_message README](https://github.com/StrazPrzyszlosci/T-deck_Audio_message)
- M17 is relevant mostly as Codec2-based open digital voice in amateur radio. The M17 project site shows up in Codec2 searches, but I found no M17-over-2.4 GHz-LoRa integration — [m17project.org](https://m17project.org/author/wkaczmarski/page/3/)
- Codec2 is an open-source low-bitrate speech codec (450–3200 bit/s family) — [Wikipedia: Codec 2](https://en.wikipedia.org/wiki/Codec_2)

### Inferences
- The MVSR kit (Mar 2025) appears to be what drove the 2026 Meshtastic Audio-module rework (PR #10043 explicitly targets "T3S3 SX1280 + MVSR"). Hardware for 2.4 GHz LoRa voice exists off the shelf; firmware integration is the bottleneck.

### Gaps
- I didn't verify the exact radio settings sh123 uses, or whether sh123 has an SX1280 build.
- I found no evidence of active M17-over-LoRa-2.4 work.

## 4. MeshCore: SX1280 / LR1121 / 2.4 GHz

### Takeaway
As of December 2026, upstream MeshCore has no SX1280 (SX128x) driver; a June 2026 issue says the SX128x driver is "excluded in-repo". It does support LR1121 boards, including the Muzi Base Duo (merged Sep 2026), and in Oct 2026 it merged a fix that keeps LR1121 TX power valid when tuned to 2.4 GHz. So 2.4 GHz operation is possible on LR1121 hardware. The PR enabling the SX128x-compatible bandwidths needed to talk to SX1280 nodes was closed unmerged. Full 2.4 GHz support with SX1280 exists only in community forks.

### Cited Findings
- 2026-06-03, open feature request: "MeshCore today has no support for… **2.4 GHz LoRa** (the SX128x driver is currently excluded in-repo)". The author published a fork release (v0.3, 20 binaries) verified on hardware: "2.4 GHz messaging on a 3-node mesh — public + cross-chip SX1280<->LR1121, private channels @ 2.4 GHz, companion client-repeat @ 2450" — [MeshCore issue #2678](https://github.com/meshcore-dev/MeshCore/issues/2678); [fork release v0.3](https://github.com/GrayHatGuy/MeshCore/releases/tag/v0.3)
- 2026-09-20, merged: "Add Muzi Base board support (Duo + Uno + SuperIO)". The Duo uses the LR1121 and the Uno the SX1262, with repeater/room server/companion builds. It supersedes #2054 — [MeshCore PR #3108](https://github.com/meshcore-dev/MeshCore/pull/3108)
- 2026-10-14, merged: "LR1121: keep TX power valid across sub-GHz and 2.4 GHz". The sub-GHz HP PA covers −9 to 22 dBm, while the 2.4 GHz PA "tops out at 13 dBm". Before the fix, a stored 22 dBm was rejected at 2.4 GHz and the node "transmits through the wrong PA while reporting no error". Tested: "Boot at 2450 MHz with tx 22: 13 dBm applied" — [MeshCore PR #3575](https://github.com/meshcore-dev/MeshCore/pull/3575)
- 2026-10-14, merged: "add Waveshare ESP32-S3-LR1121" variant — [MeshCore PR #3574](https://github.com/meshcore-dev/MeshCore/pull/3574)
- 2026-09-22, merged: "LR1121 DC-DC & Misc Updates" — [MeshCore PR #3464](https://github.com/meshcore-dev/MeshCore/pull/3464)
- 2026-10-19, closed unmerged: "LR1121: Allow for use of SX128x compatible bandwidths" (203.125, 406.25, 812.5 kHz above 1 GHz). The author says it was "successfully communicating with LR2021 and SX1281/0 devices" — [MeshCore PR #3502](https://github.com/meshcore-dev/MeshCore/pull/3502)
- 2026-10-20, open: "Add dual radio profiles and scheduled switching". It adds a second LoRa profile on one transceiver (SX1262, LR1110, LR1121, LR2021 etc.) with measured retune timings — [MeshCore PR #3638](https://github.com/meshcore-dev/MeshCore/pull/3638)
- 2026-09-23, open: "[Feature request] Dual radio support", which proposes 2.4 GHz for dense-area near-field and repeater backhaul with sub-GHz fallback — [MeshCore issue #3491](https://github.com/meshcore-dev/MeshCore/issues/3491)
- Earlier LR1121 attempts (T3S3 LR1121 2025-10, generic LR1121 2026-02) were closed unmerged. A T3S3 LR1121 PR (2026-06) and a separate "Lr1121 support" PR (2026-07) are still open — [PR #1016](https://github.com/meshcore-dev/MeshCore/pull/1016), [PR #1705](https://github.com/meshcore-dev/MeshCore/pull/1705), [PR #2696](https://github.com/meshcore-dev/MeshCore/pull/2696), [PR #2999](https://github.com/meshcore-dev/MeshCore/pull/2999)
- A third-party device page lists the Muzi Works Base Duo for MeshCore — [MeshCore Ninja](https://meshcore.ninja/device/muziworks-base-duo/)

### Inferences
- Upstream MeshCore LR1121 nodes tuned to 2.4 GHz can presumably use only the standard 125/250/500 kHz LoRa bandwidths, since the SX128x-compatible bandwidth PR was not merged. That means they cannot interoperate with SX1280 nodes (or with Meshtastic LORA_24, which uses 406.25/812.5/1625 kHz). MeshCore has no defined 2.4 GHz frequency plan or region preset. This is an inference from the PR set.
- MeshCore community interest in 2.4 GHz is about capacity (dense-city congestion, backhaul) rather than voice.

### Gaps
- No MeshCore release-note confirmation of which tagged firmware version first shipped Muzi Base or the LR1121 2.4 GHz power fix.
- No MeshCore voice feature found.

## 5. Reticulum / RNode firmware at 2.4 GHz, and LXST voice

### Takeaway
RNode firmware has had an SX1280 driver since February 2024 and full LilyGO T3-S3 SX1280 + PA support since upstream release 1.81. The Community Edition (CE, liberatedsystems) carries this forward and supports dual-modem hardware (the openCom XL, SX1262 + SX1280). LR1121 support for RNode was proposed in April 2026 but not merged upstream. For voice, Reticulum's LXST stack (v0.6.1, Nov 2026) provides real-time Codec2 (700–3200 bps) and Opus (about 4.5–96 kbps) calls in Sideband and rnphone. It is shipped software, though its APIs are still marked unstable.

### Cited Findings
- 2024-02-10, merged: "Add SX1280 driver and split LoRa driver in 3 parts" (jacobeva). It was tested on a NiceRF LoRa1280F27 turned into a WisBlock module. The author "not managed to get higher than 60 ish kbps" versus the datasheet's 203 kbps, and higher data rates were untested. Splitting the driver "opens the door to having dual modem functionality" — [RNode_Firmware PR #64](https://github.com/markqvist/RNode_Firmware/pull/64)
- 2024-10-10, merged: "Fix incorrect SX1280 preamble calculation" (backported from CE) — [RNode_Firmware PR #88](https://github.com/markqvist/RNode_Firmware/pull/88)
- Upstream RNode release 1.80 added initial LilyGO T3S3 SX1280 support. Release 1.81 "Added full support for LilyGO T3S3 SX1280 with PA" plus interference signalling to the host — [newreleases.io: RNode 1.81](https://newreleases.io/project/github/markqvist/RNode_Firmware/release/1.81); [RNode 1.80](https://newreleases.io/project/github/markqvist/RNode_Firmware/release/1.80)
- RNode CE v1.74 included all upstream changes up to v1.81, finished T3S3 SX1280 (with PA) support, and fixed SX1280 and LoRa1280F27 PA calculations. CE v1.75 incorporated upstream v1.82. The CE README lists the openCom XL (SX1262 & SX1280, nRF52) as supporting "utilisation of both modems at once" — [newreleases.io: RNode CE v1.74](https://newreleases.io/project/github/liberatedsystems/RNode_Firmware_CE/release/v1.74); [RNode CE v1.75](https://newreleases.io/project/github/liberatedsystems/RNode_Firmware_CE/release/v1.75); [RNode CE mirror](https://git.hackliberty.org/Git-Mirrors/RNode_Firmware_CE)
- 2026-04-03, closed unmerged: "Add LR1121 radio support for T-Beam Supreme" (new lr11xx driver, model codes for 433/868/2400 MHz) — [RNode_Firmware PR #135](https://github.com/markqvist/RNode_Firmware/pull/135)
- LXST is the "Lightweight Extensible Signal Transport" built on Reticulum. Version 0.6.1 was released 2026-11-18. It offers Codec2 "intelligible voice between 700 bps and 3200 bps", Opus profiles from about 4.5 to about 96 kbps, and raw/lossless audio, with "end-to-end latencies below 10 ms" (the transport's own latency, not over LoRa). Its APIs are "not stable", and the license is listed as CC BY-NC-ND 4.0 (PyPI metadata says "Other/Proprietary"). The page warns about "unofficial, LLM-generated copies" of LXST — [PyPI: lxst](https://pypi.org/project/lxst/)
- Sideband 1.5.0 added LXST voice calls on Linux/Windows/macOS, 1.8.1 added Android, and 2.3.0 bundles RNS 1.6.0, LXMF 1.3.0 and LXST 0.6.0, with smooth calls "down to Android 8.1" — [newreleases.io: Sideband 1.5.0](https://newreleases.io/project/github/markqvist/Sideband/release/1.5.0); [Sideband 1.8.1-pre](https://newreleases.io/project/github/markqvist/Sideband/release/1.8.1-pre); [Sideband 2.3.0](https://newreleases.io/project/github/markqvist/Sideband/release/2.3.0)
- Partyline is a group-voice server for Reticulum built on LXST. It accepts calls from rnphone, Sideband and MeshChatX, and a Spanish write-up describes it as encrypted group voice "at 6 kbps" — [codeberg rfnxdev/partyline](https://codeberg.org/rfnxdev/partyline); [ecosistemastartup.com](https://ecosistemastartup.com/partyline-voz-grupal-cifrada-sobre-reticulum-a-6-kbps/)
- Sideband user issues in 2026 include "Voice call doesn't work" (2026-02, closed) and a pycodec2 packaging issue (2026-03, closed) — [Sideband issue #98](https://github.com/markqvist/Sideband/issues/98); [issue #99](https://github.com/markqvist/Sideband/issues/99)

### Inferences
- Reticulum is the most mature open-source stack for voice over low-rate radio. Codec2 700–3200 bps calls should fit an SX1280 RNode at moderate bandwidth/SF, where SF7/812.5 kHz gives about 35 kbps raw. LXST is radio-agnostic and does not need 2.4 GHz specifically. Unlike Meshtastic, it treats voice as a point-to-point encrypted call over Reticulum links rather than broadcast mesh flooding.
- The new non-commercial/no-derivatives licensing of LXST (per PyPI) may limit commercial products embedding it.

### Gaps
- I found no published Reticulum/RNode 2.4 GHz range or throughput test results, and no documented LXST-over-SX1280 call-quality tests.
- No information on the Mark Qvist-hosted reticulum.network or unsigned.io pages for 2026 (not fetched).

## 6. Other 2.4 GHz LoRa projects: ExpressLRS, mLRS, Disaster.radio, LoRa APRS, amateur radio

### Takeaway
ExpressLRS (RC/FPV control links) is by far the largest real-world deployment of SX1280 and, since 3.4, LR1121 dual-band ("Gemini Xrossband") hardware. Its cheap receivers and TX modules are now being repurposed as Meshtastic nodes. mLRS (an open MAVLink link) also supports SX1280 at 2.4 GHz. I found no active 2.4 GHz LoRa APRS network. Amateur use of SX1280 modules at 13 cm includes non-LoRa hacks such as a QO-100 SSB uplink transmitter.

### Cited Findings
- ExpressLRS 3.4.0 added LR1121 support with Gemini Xrossband (GemX) dual-band, including new RF modes such as X150Hz and X100Hz "Full" that transmit on sub-GHz and 2.4 GHz at once — [ExpressLRS 3.4.0 release](https://github.com/ExpressLRS/ExpressLRS/releases/tag/3.4.0)
- Reviews cite 1000 Hz as the maximum 2.4 GHz packet rate on LR1121 receivers (500 Hz on 900 MHz). Retail listings disagree on whether 1000 Hz arrived in V3.4 or V3.5 — [Oscar Liang: RadioMaster XR1–XR4](https://oscarliang.com/radiomaster-xr1-xr2-xr3-xr4-elrs-receivers/); [RadioMaster Nomad listing](https://radiomasterrc.com/collections/popular-products/products/nomad-gemini-xrossband-expresslrs-module)
- An ExpressLRS 4.1.0 release candidate was announced on the IntoFPV forum, and a search summary says LR1121 gets "up to … 20 packet modes in 4.0". These are secondary sources and I didn't open them in detail — [IntoFPV: ExpressLRS 4.1.0 RC1](https://intofpv.com/printthread.php?tid=29993)
- The Gemini docs are at expresslrs.org — [ExpressLRS Gemini docs](https://www.expresslrs.org/software/gemini/)
- ExpressLRS 3.6+ ships the LR1121 with a non-public Semtech firmware image (device byte 0xF3), which breaks stock RadioLib until the chip is re-flashed — [Meshtastic PR #12312](https://github.com/meshtastic/firmware/pull/12312)
- mLRS forks list SX1280/1 at 2.4 GHz, with a 50 Hz 2.4 GHz mode (uplink serial rate about 3200 B/s). Only one Gitee mirror lists LR1121 support — [olliw42/mLRS](https://github.com/olliw42/mLRS); [Cedric0489/mLRS fork](https://github.com/Cedric0489/mLRS); [Gitee mirror](https://gitee.com/zhouyong_bing/mLRS); [ArduPilot mLRS docs](https://ardupilot.org/plane/docs/common-mlrs-rc.html)
- Amateur 13 cm / QO-100: SP8ESA built a cheap QO-100 SSB uplink transmitter around a LoRa1280F27-TCXO (SX1280) module tunable over 2300–2450 MHz and driven by a Raspberry Pi Pico 2. At −3 dBm module output plus a 30 dB amplifier and helix, it reached S9 on the WebSDR. This uses SSB/CW, not LoRa, because LoRa/FM isn't permitted on the transponder — [cq.sk article](https://cq.sk/en/najlacnejsi-qo-100-ssb-vysielac-riesenie-sp8esa-s-modulom-lora/)
- In 2021 the TTN community still saw no 2.4 GHz gateway infrastructure comparable to sub-GHz LoRaWAN; this may be outdated — [TTN forum: 2.4 GHz LoRa](https://www.thethingsnetwork.org/forum/t/2-4-ghz-lora/6045/19)

### Inferences
- The hardware overlap between ELRS and Meshtastic (ESP32/ESP32-C3 + SX1280/LR1121) is the most likely route to cheap 2.4 GHz mesh nodes. PRs #2108 (2023), #7565 (2025) and #12312 (2026) show steady interest. ELRS's proprietary LR1121 firmware image is a new obstacle.
- 2.4 GHz LoRa APRS doesn't appear to exist as a coordinated effort. LoRa APRS remains on 433/868 MHz.

### Gaps
- I didn't verify Disaster.radio's status. My background knowledge is that it used sub-GHz ESP32/SX127x hardware and has been dormant for years, which I couldn't confirm here.
- No primary ExpressLRS 4.x release notes were read. ELRS deployment numbers (units shipped) were not found.
- I couldn't confirm whether official olliw42/mLRS supports the LR1121.

## 7. Real-world range tests at 2.4 GHz

### Takeaway
I found no rigorous, published Meshtastic or Reticulum range test specific to 2.4 GHz. Generic SX1280 field tests show multi-km line-of-sight links: 4.4 km at 203 kbps with 12 mW, 12 km for a vendor module, and 25 km in an academic LoRaWAN-2.4 test. The Muzi Base Duo vendor claims 200–400 m at 50–100 kbps. Expect much shorter non-line-of-sight and indoor range than sub-GHz.

### Cited Findings
- Stuart Robinson's hobbyist test: a pair of SX1280 modules communicated at 4.4 km at 203 kbps using about 12 mW and simple antennas. SX1280 ranging over a roughly 40 km Cardiff–Mendips path measured within +0.2% (that was a ranging measurement, not a data link) — [stuartsprojects: SX1280 Fast LoRa](https://stuartsprojects.github.io/2019/10/07/sx1280-fast-LoRa.html); [SX1280 ranging](https://stuartsprojects.github.io/2019/04/26/Semtech-SX1280-2-4Ghz-LoRa-ranging-tranceivers.html)
- IMST iM282A (SX1280) vendor test: 12.13 km line of sight, Moers to Voerde — [wireless-solutions.de](https://wireless-solutions.de/news/high-range-with-lora®-on-worldwide-2.4-ghz-band.html)
- VSB Ostrava (Czech) LoRaWAN 2.4 GHz study: a 25 km LOS link with average RSSI −93 dBm, SNR 8 dB and PDR 96.7%, with the gateway on a lookout tower — [lora.vsb.cz](https://lora.vsb.cz/?p=9104)
- Academic evaluation of SX1280 2.4 GHz LoRa range and interference robustness — [Sensors 2020, 20(16):4366](https://mdpi.com/1424-8220/20/16/4366)
- Muzi Works vendor claim (via search summary; vendor site unreachable): 2.4 GHz gives "50–100 kbps at 200–400 meters when devices are close together". TX max on 2.4 GHz is 11.5 dBm via U.FL — [Base Duo product page](https://muzi.works/products/base-duo) (unverified, vendor claim)
- For comparison, Meshtastic's sub-GHz records are 331 km ground-to-ground and 206 km ground-to-air, with typical urban range of 1–3 km — [lorameshatlas range guide](https://lorameshatlas.com/guides/meshtastic-range/); [sdrstore.eu range guide](https://www.sdrstore.eu/meshtastic-range-guide-how-far-lora-mesh-nodes-reach/)
- The LR1121's 2.4 GHz PA maximum is +11.5 dBm (Semtech), or "13 dBm" per the MeshCore PR — [Semtech LR1121](https://www.semtech.com/products/wireless-rf/lora-connect/LR1121); [MeshCore PR #3575](https://github.com/meshcore-dev/MeshCore/pull/3575)

### Inferences
- With Meshtastic's 10 dBm LORA_24 cap, about 5 dB less sensitivity per preset (3.25× bandwidth) and about 8–9 dB more free-space loss than at 868/915 MHz, a 2.4 GHz LONG_FAST link should have roughly 20+ dB less link budget than a 22 dBm sub-GHz LONG_FAST link. A few hundred metres through buildings and a few km line-of-sight is plausible; tens of km is not, without high-gain antennas. This is my estimate, not a measurement.

### Gaps
- No Reddit, Discord or forum 2.4 GHz Meshtastic or Reticulum range reports with numbers were retrievable. Meshtastic forum range threads found were sub-GHz only.

## 8. Verifying the Data Slayer video claims (Muzi Works Base Duo, alpha firmware, voice, PIN 123456, ~400 m through concrete)

### Takeaway
The video exists. It is Data Slayer Media's "This Is a New Kind of Wireless" (YouTube ID u6qKu_PbNIY), covered in Zero Retries #0236. Per its description, it shows flashing Meshtastic (alpha) to a Muzi Works Base Duo (LR1121, sub-GHz + 2.4 GHz) and talks about Meshtastic "starting to experiment with higher-data features like voice". The PIN claim matches Meshtastic's documented default. The voice claim is not supported by upstream code: stock audio is ESP32 + SX1280 only, and the Base Duo is nRF52840 + LR1121 with no mic or speaker. The ~400 m through-concrete figure fits the vendor's 200–400 m claim but couldn't be checked independently.

### Cited Findings
- A search-indexed copy of the video page (vigyata.ai, unreachable for full fetch) describes Data Slayer's video on Muzi Works Base Duo boards. It covers setup, "flashing Meshtastic (alpha) with the web flasher and DFU drag-and-drop", and testing 2.4 GHz LoRa. The description says Meshtastic "has been quietly moving past basic text + GPS and starting to experiment with higher-data features like voice" — [vigyata.ai mirror of Data Slayer video](https://vigyata.ai/@DataSlayerMedia/video/this-is-a-new-kind-of-wireless--u6qKu_PbNIY)
- Zero Retries 0236 (Steve Stroh N8GNJ) covers the video. Per a search summary, it says the video explores dual-band LoRa with the Base Duo, focuses on voice-style features at 2.4 GHz, and that "range and penetration at 2.4 GHz look much like classic sub-GHz LoRa". This is paraphrased by the search tool, and the page itself was unreachable — [Zero Retries 0236](https://www.zeroretries.org/p/zero-retries-0236-e57)
- A separate YouTube video, "Meshtastic… WITH VOICE?!" (ID 8ZtCCIDZPMA), is about the Muzi Base system (unboxing, building, "what Meshtastic could do beyond text"). I couldn't confirm the channel — [YouTube 8ZtCCIDZPMA](https://www.youtube.com/watch?v=8ZtCCIDZPMA)
- **PIN 123456**: Meshtastic docs say a node with no screen at first boot defaults to `FIXED_PIN` pairing, and "the default value is **123456**". The docs "strongly recommend" changing it as a security risk. A Base Duo without the Super IO OLED is screenless, so this claim is consistent — [Meshtastic Bluetooth config docs (source)](https://github.com/meshtastic/meshtastic/blob/master/docs/configuration/radio/bluetooth.mdx)
- **2.4 GHz on Base Duo**: confirmed hardware and firmware support (LR1121, LORA_24). A real Muzi Base running `2.8.0.d0e9d02` was used in testing for PR #11317 — [Meshtastic muzi-base docs](https://meshtastic.org/docs/hardware/devices/muziworks/muzi-base/); [PR #11317](https://github.com/meshtastic/firmware/pull/11317)
- **Voice on Base Duo**: the stock AudioModule compiles only under `ARCH_ESP32 && USE_SX1280` — [AudioModule.h](https://github.com/meshtastic/firmware/blob/develop/src/modules/esp32/AudioModule.h). The Base Duo is nRF52840 + LR1121 — [Meshtastic docs](https://meshtastic.org/docs/hardware/devices/muziworks/muzi-base/). The only open 2026 audio rework targets the T3S3 SX1280 + MVSR — [PR #10043](https://github.com/meshtastic/firmware/pull/10043)
- **~400 m (¼ mile) through concrete**: the only related figure found is the vendor's "200–400 meters" at 50–100 kbps. That figure needs SF5/GFSK, which Meshtastic doesn't support yet per the vendor — [muzi.works Base Duo (via search summary)](https://muzi.works/products/base-duo); [Meshtastic muzi-base docs](https://meshtastic.org/docs/hardware/devices/muziworks/muzi-base/)

### Inferences
- The "voice" in the Data Slayer video was probably presented as the reason 2.4 GHz matters (higher data rate makes voice feasible) rather than as working voice on the Base Duo. If voice was demonstrated, it would have to be non-upstream code or a different device (e.g. an ESP32 + SX1280 board). It should be reported as "alpha/experimental, not on Base Duo in stock firmware".
- "Alpha firmware" probably refers to the Meshtastic web flasher's alpha channel (normal pre-release builds, e.g. 2.8.x alphas), not a special voice firmware. I found no voice-specific alpha.

### Gaps
- I couldn't watch the video or read its transcript or full description (youtube.com, vigyata.ai and zeroretries.org are blocked in this session). So I couldn't directly verify whether the video states PIN 123456, whether it shows a working voice demo, or the exact distance, building material and settings of the ~400 m test.
- I couldn't confirm the video's upload date. It is likely 2025–2026, given that Base Duo Meshtastic support and Zero Retries #0236 fall in that period.
