Horizontal error during the event window (median over 5 seeds).

| Scenario | Config | RMS [m] | Max [m] | Spoofed meas. accepted | First alarms [s] |
|---|---|---:|---:|---:|---|
| nominal | A: GPS L1 only + IMU (typical drone) | 2.2 | 3.4 | 0 | - |
| nominal | B: multi-GNSS multi-band + integrity | 0.7 | 1.3 | 0 | - |
| nominal | C: B + Starlink Doppler | 0.7 | 1.3 | 0 | - |
| nominal | D: C + visual odometry | 0.7 | 1.2 | 0 | - |
| l1_jam | A: GPS L1 only + IMU (typical drone) | 97.2 | 240.0 | 0 | JAM@150 |
| l1_jam | B: multi-GNSS multi-band + integrity | 0.6 | 0.9 | 0 | JAM@150 |
| l1_jam | C: B + Starlink Doppler | 0.6 | 0.9 | 0 | JAM@150 |
| l1_jam | D: C + visual odometry | 0.6 | 0.9 | 0 | JAM@150 |
| wideband_jam | A: GPS L1 only + IMU (typical drone) | 81.0 | 164.1 | 0 | JAM@150 |
| wideband_jam | B: multi-GNSS multi-band + integrity | 51.8 | 130.5 | 0 | JAM@150 |
| wideband_jam | E: B + visual odometry, no Starlink (small multirotor) | 26.2 | 43.3 | 0 | JAM@150 |
| wideband_jam | C: B + Starlink Doppler | 9.4 | 15.8 | 0 | JAM@150 |
| wideband_jam | C_raw: B + Starlink Doppler, raw TLE ephemeris | 258.0 | 442.2 | 0 | JAM@150 |
| wideband_jam | D: C + visual odometry | 8.9 | 15.3 | 0 | JAM@150 |
| spoof | A: GPS L1 only + IMU (typical drone) | 615.1 | 1107.0 | 4000 | - |
| spoof | B0: multi-GNSS multi-band, no spoof detectors | 1.0 | 2.3 | 678 | RAIM@234 |
| spoof | B: multi-GNSS multi-band + integrity | 0.7 | 1.1 | 0 | OSNMA@200, AOA@200 |
| spoof | C: B + Starlink Doppler | 0.7 | 1.1 | 0 | OSNMA@200, AOA@200 |
| spoof | D: C + visual odometry | 0.7 | 1.0 | 0 | OSNMA@200, AOA@200 |
| jam_and_spoof | A: GPS L1 only + IMU (typical drone) | 600.2 | 1106.9 | 4000 | - |
| jam_and_spoof | B0: multi-GNSS multi-band, no spoof detectors | 600.3 | 1107.1 | 11200 | JAM@180 |
| jam_and_spoof | B: multi-GNSS multi-band + integrity | 308.6 | 800.2 | 0 | JAM@180, AOA@200, OSNMA@200 |
| jam_and_spoof | E: B + visual odometry, no Starlink (small multirotor) | 39.0 | 57.6 | 0 | JAM@180, AOA@200, OSNMA@200 |
| jam_and_spoof | C: B + Starlink Doppler | 11.2 | 18.9 | 0 | JAM@180, AOA@200, OSNMA@200 |
| jam_and_spoof | D: C + visual odometry | 11.1 | 19.2 | 0 | JAM@180, AOA@200, OSNMA@200 |
