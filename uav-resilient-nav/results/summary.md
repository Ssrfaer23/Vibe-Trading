Horizontal error during the event window (median over 5 seeds).

| Scenario | Config | RMS [m] | Max [m] | Spoofed meas. accepted | First alarms [s] |
|---|---|---:|---:|---:|---|
| nominal | A: GPS L1 only + IMU (typical drone) | 1.6 | 2.7 | 0 | - |
| nominal | B: multi-GNSS multi-band + integrity | 0.7 | 1.1 | 0 | - |
| nominal | F: B + Iridium PNT (10 m) | 0.7 | 1.1 | 0 | - |
| nominal | C: B + Starlink Doppler | 0.7 | 1.1 | 0 | - |
| nominal | H: B + Iridium + Starlink + VO (full stack) | 0.7 | 1.1 | 0 | - |
| l1_jam | A: GPS L1 only + IMU (typical drone) | 90.9 | 235.1 | 0 | JAM@150 |
| l1_jam | B: multi-GNSS multi-band + integrity | 0.7 | 1.1 | 0 | JAM@150 |
| l1_jam | F: B + Iridium PNT (10 m) | 0.7 | 1.1 | 0 | JAM@150 |
| l1_jam | C: B + Starlink Doppler | 0.7 | 1.1 | 0 | JAM@150 |
| wideband_jam | A: GPS L1 only + IMU (typical drone) | 72.6 | 152.8 | 0 | JAM@150 |
| wideband_jam | B: multi-GNSS multi-band + integrity | 67.7 | 186.7 | 0 | JAM@150 |
| wideband_jam | E: B + visual odometry | 24.9 | 41.1 | 0 | JAM@150 |
| wideband_jam | F: B + Iridium PNT (10 m) | 6.6 | 12.5 | 0 | JAM@150 |
| wideband_jam | F30: B + Iridium PNT (30 m, pessimistic) | 14.1 | 28.8 | 0 | JAM@150 |
| wideband_jam | G: B + Iridium + VO (small multirotor) | 5.6 | 11.2 | 0 | JAM@150 |
| wideband_jam | C: B + Starlink Doppler | 8.5 | 15.3 | 0 | JAM@150 |
| wideband_jam | C_raw: B + Starlink Doppler, raw TLE ephemeris | 236.9 | 440.3 | 0 | JAM@150 |
| wideband_jam | D: C + visual odometry | 7.2 | 13.2 | 0 | JAM@150 |
| wideband_jam | H: B + Iridium + Starlink + VO (full stack) | 5.1 | 10.2 | 0 | JAM@150 |
| spoof | A: GPS L1 only + IMU (typical drone) | 615.1 | 1107.0 | 4000 | - |
| spoof | B0: multi-GNSS multi-band, no spoof detectors | 1.2 | 2.6 | 688 | RAIM@233 |
| spoof | B: multi-GNSS multi-band + integrity | 0.7 | 1.3 | 0 | OSNMA@200, AOA@200 |
| spoof | F: B + Iridium PNT (10 m) | 0.7 | 1.3 | 0 | OSNMA@200, AOA@200 |
| spoof | H: B + Iridium + Starlink + VO (full stack) | 0.7 | 1.3 | 0 | OSNMA@200, AOA@200 |
| jam_and_spoof | A: GPS L1 only + IMU (typical drone) | 600.3 | 1107.2 | 4000 | - |
| jam_and_spoof | B0: multi-GNSS multi-band, no spoof detectors | 600.4 | 1107.1 | 11200 | JAM@180 |
| jam_and_spoof | B: multi-GNSS multi-band + integrity | 261.6 | 665.1 | 0 | JAM@180, AOA@200, OSNMA@200 |
| jam_and_spoof | E: B + visual odometry | 32.4 | 65.8 | 0 | JAM@180, AOA@200, OSNMA@200 |
| jam_and_spoof | F: B + Iridium PNT (10 m) | 7.1 | 16.6 | 0 | JAM@180, AOA@200, OSNMA@200 |
| jam_and_spoof | G: B + Iridium + VO (small multirotor) | 6.7 | 15.4 | 0 | JAM@180, AOA@200, OSNMA@200 |
| jam_and_spoof | C: B + Starlink Doppler | 10.4 | 17.6 | 0 | JAM@180, AOA@200, OSNMA@200 |
| jam_and_spoof | D: C + visual odometry | 10.2 | 17.2 | 0 | JAM@180, AOA@200, OSNMA@200 |
| jam_and_spoof | H: B + Iridium + Starlink + VO (full stack) | 5.9 | 11.2 | 0 | JAM@180, AOA@200, OSNMA@200 |
| wideband_jam_iridium | B: multi-GNSS multi-band + integrity | 165.3 | 370.0 | 0 | JAM@150 |
| wideband_jam_iridium | E: B + visual odometry | 15.0 | 32.0 | 0 | JAM@150 |
| wideband_jam_iridium | F: B + Iridium PNT (10 m) | 37.5 | 88.6 | 0 | JAM@150 |
| wideband_jam_iridium | G: B + Iridium + VO (small multirotor) | 16.5 | 27.0 | 0 | JAM@150 |
| wideband_jam_iridium | C: B + Starlink Doppler | 15.9 | 24.7 | 0 | JAM@150 |
| wideband_jam_iridium | H: B + Iridium + Starlink + VO (full stack) | 11.2 | 19.3 | 0 | JAM@150 |
