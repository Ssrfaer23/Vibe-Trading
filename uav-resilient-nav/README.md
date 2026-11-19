# 无人机多源抗干扰导航：设计 + 仿真原型

把 GPS、GLONASS、Galileo、北斗（多频）、Iridium PNT、Starlink 低轨多普勒、IMU、气压计、视觉里程计融合到一个滤波器里，并加上干扰/欺骗检测。
本目录是**纯软件原型**：用仿真验证架构和算法，不需要任何硬件。所有数字都来自仿真，不是实测。

---

## 一、无人机版设计要点

### 平台分级（决定能挂什么）

| 平台 | 可用载荷 / 计算功耗 | Starlink Ku 接收 | GNSS 拒止时的主力 |
|---|---|---|---|
| 小型多旋翼（< 5 kg） | 几百克 / 10–20 W | 不现实（天线、SDR、功耗） | 多频多系统 GNSS + Iridium PNT（L 波段贴片天线）+ 视觉 + 双天线 |
| 中大型固定翼 / 垂起（5–50 kg） | 1–3 kg / 30 W+ | 可选：机背朝上的小馈源或平板 + 锁相 LNB | Iridium + Starlink + 视觉 + IMU |

### 和车/船版的关键区别
1. **天线朝上、干扰在下面。** 无人机通常在干扰源和欺骗源上方。机背最高处的 GNSS 天线加地平面后，对下方来的信号天然衰减（仿真里地平线 −4 dBi、正下方 −20 dBi）。实际工程中最大的坑往往是**机载自干扰**：电调、图传、USB3、计算板。要屏蔽、加滤波，天线远离这些源。
2. **双天线一举两得。** 多旋翼可以做 30–50 cm 基线，固定翼翼展可到 1 m 以上。双天线同时提供航向（替代容易被电机电流干扰的磁罗盘），以及到达角欺骗检测（欺骗信号都从同一个方向来）。
3. **视觉是小平台的主力备份。** 下视相机做视觉里程计或光流，有相对漂移；与卫星正射影像做地图匹配，能给出绝对位置（本原型未建模）。夜间用热成像。高度和地表纹理会限制效果。
4. **飞控集成。** 融合跑在伴飞计算机上（Jetson Orin NX 或树莓派 5 级别）。位置、速度和协方差通过 MAVLink 送给飞控：ArduPilot EKF3 支持多源切换，PX4 EKF2 支持外部视觉/外部定位输入。飞控自己的 EKF 保留作兜底。完整性告警触发切源、悬停或返航。
5. **低轨信号按平台选。** Iridium PNT 有商用芯片（2026 年 7 月开始供货），L 波段贴片天线体积小，信号带认证，小平台也挂得上，是首选。中大型平台再加 Ku 接收链（锁相 LNB 接外部参考，加 SDR）接 Starlink，它和 Iridium 不在同一个频段，攻击者很难同时压制。
6. **时钟**：TCXO 起步，有条件换小型 OCXO。芯片原子钟对小平台太重、太贵。

### 粗略重量 / 功耗预算（量级）

| 部件 | 重量 | 功耗 |
|---|---|---|
| 多频 GNSS 模块 ×2（支持 OSNMA、输出原始观测） | 每块 10–20 g | 每块 < 1 W |
| 多频天线 ×2 | 每个 50–150 g | — |
| 工业级 MEMS IMU | 10–50 g | < 1 W |
| 伴飞计算机 | 30–100 g | 7–25 W |
| 下视相机 | 20–80 g | 1–3 W |
| Iridium PNT 模块 + L 波段天线 | 模块数十克 + 天线 50–100 g（以厂商规格为准） | 以厂商规格为准 |
| Ku 接收链（仅中大型平台） | 300–800 g | 5–10 W |

---

## 二、仿真原型

```
rnav/
  geo.py            坐标系、常数、SO(3) 工具
  constellations.py 简化 Walker 星座：GPS / GLONASS / Galileo / 北斗 MEO，Starlink 类三层低轨壳（3888 颗）
  trajectory.py     固定翼巡逻航迹（10 分钟、约 12 km）+ 工业级 MEMS IMU 误差模型
  measurements.py   8 种 GNSS 信号（L1/L5/L2 三个频段）、相关测距误差、干扰器（抬高噪声底 → 有效载噪比）、
                    拉偏式欺骗器、Iridium PNT 定位输出（10 m / 30 m 两档）、
                    Starlink 多普勒（差分修正 / 原始 TLE 两种星历）、气压计、视觉里程计
  filter.py         27 维误差状态卡尔曼融合 + 完整性层（OSNMA / 到达角 / 载噪比 / RAIM / 干扰监测）
  scenarios.py      6 种威胁场景 × 11 种接收机配置
run_sim.py          批量运行、蒙特卡洛、出表出图
tests/              8 个测试（几何、零误差 IMU 回放、精度与不确定度、欺骗检测、低轨抑制漂移、
                    Iridium 抗 GNSS 干扰、Iridium 频段被压时的退化、复合攻击）
```

### 融合滤波器
- **状态（27 维）**：位置、速度、姿态、加计和陀螺零偏、接收机钟差和钟漂、3 个系统间偏差、低轨频偏、视觉里程计尺度误差、视觉里程计速度偏差、Iridium 定位误差（后两者为一阶高斯-马尔可夫）。
- **观测逐条融合**（伪距、伪距率、Starlink 多普勒、Iridium 定位、气压高度、视觉速度），每条先过卡方门限。
- **GNSS 和 Starlink 紧耦合（用原始观测），Iridium 松耦合（用芯片输出的位置）。** 商用 Iridium PNT 芯片对外给的是定位结果，不是原始测距。它的慢变误差作为状态估计：GNSS 正常时估得准，GNSS 一丢，这个估计还能继续用一段时间。
- **Starlink 多普勒降权。** 它的误差主要来自星历，一整个过境期间几乎不变，按白噪声处理会过度信任它。早期版本里，给 Iridium 再加上 Starlink 反而变差。现按扫参结果把多普勒噪声设为 1.5 m/s；更好的做法是给每颗卫星设偏差状态。
- **观测排序**：可信度高的先融合。通过 OSNMA 认证的 Galileo 最先，其次 L5/L2 频段，L1 频段（最常被欺骗）最后。这样先用可信观测把状态钉住，后面的可疑观测更容易被门限拒掉。
- **欺骗与干扰检测（按"系统 × 信号"分组）**：
  - **OSNMA**：Galileo 导航电文认证失败的观测剔除，并告警。
  - **AOA**：双天线测得的相位方向和星历预测方向不符；一组里多数不符时，整组排除 60 秒。
  - **CN0**：一组信号载噪比异常地高且一致，是欺骗器的典型特征。
  - **RAIM**：一组观测连续多数过不了门限，整组排除。
  - **JAM**：某频段跟踪数骤降或平均载噪比下跌 6 dB 以上，告警。
- **不确定度诚实化**：测距误差是分钟级相关的，滤波器按白噪声处理会过度自信。因此做两件事：伪距噪声乘 2.5 的膨胀系数；对外报告的 σ 再叠加一个由当前几何算出的"相关误差下限"，思路同 ARAIM 保护级里的标称偏差项。测试会检查名义场景下 3σ 是否真的包住误差。

### 场景

| 场景 | 威胁 |
|---|---|
| nominal | 无干扰 |
| l1_jam | 1565–1585 MHz 廉价干扰器，10 W，150–400 s。GLONASS G1（1602 MHz）和 L5 频段不受影响 |
| wideband_jam | 全 GNSS 频段干扰（1164–1260 + 1559–1610 MHz），100 W，150–400 s。Iridium（1616–1626.5 MHz）不在其频段内 |
| wideband_jam_iridium | 同上，但把干扰频段扩到 1627 MHz，连 Iridium 一起压，100 W，150–400 s |
| spoof | GPS L1 + Galileo E1 拉偏式欺骗：200 s 起无缝接管，0.05 m/s² 加速拉偏，最高 3 m/s |
| jam_and_spoof | 180 s 起压制 L5/L2/G1，200 s 起欺骗 1575.42 MHz 上的全部信号（GPS L1、Galileo E1、北斗 B1C），迫使接收机只能锁欺骗信号 |

干扰器模型：功率平均铺在它覆盖的全部频段上，抬高接收机噪声底，有效载噪比 = C / (N0 + J0)。距离、频率、机载天线对下方的衰减都计入。Iridium 设定比自身跟踪门限高 32 dB 的余量（GNSS 约 20 dB）。这是依据厂商"比 GPS 强约 1000 倍、可在室内工作"的说法做的假设。

### 配置

| 配置 | 内容 |
|---|---|
| A | 只有 GPS L1 + IMU + 气压计（典型消费级无人机） |
| B0 | 多系统多频，只有门限和 RAIM，没有欺骗检测器 |
| B | 多系统多频 + 完整整性层 |
| E | B + 视觉里程计 |
| F | B + Iridium PNT（10 m 档） |
| F30 | B + Iridium PNT（30 m 悲观档） |
| G | B + Iridium + 视觉（**小型多旋翼方案**） |
| C | B + Starlink 多普勒（星历经差分修正） |
| C_raw | B + Starlink 多普勒，直接用原始 TLE 星历 |
| D | C + 视觉里程计 |
| H | B + Iridium + Starlink + 视觉（**中大型平台全栈方案**） |

---

## 三、结果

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

**结论（5 个随机种子的中位数，仿真结果，不是实测）**

1. **只用 GPS L1 的无人机一碰就倒。** 一个 10 W 的廉价 L1 干扰器就让它退化成纯惯导，250 秒最大漂移约 235 m。被拉偏式欺骗时，它会被平滑地拖离 1.1 km，同时滤波器自报的 3σ 只有几米，而且全程没有任何告警。"错了还很自信"是最危险的失效方式。
2. **多系统多频是最便宜的防护。** 廉价 L1 干扰器对配置 B 几乎没影响（0.7 m），因为 L5 频段和 GLONASS G1（1602 MHz，在干扰频段之外）还在工作。只骗 GPS L1 和 Galileo E1 时，即使不开欺骗检测器（B0），位置也被其余可信观测钉住（最大 2.6 m）。
3. **复合攻击能打穿单纯的多样性。** 先压制其他频段、再欺骗 1575.42 MHz 上的全部信号，B0 照样被拖走 1.1 km。开启 OSNMA 和到达角检测后，攻击开始的当秒就告警，被接受的欺骗观测为 0。但只剩 IMU 时误差会到数百米：**检测只能保证不被骗，保证不了位置准。**
4. **Iridium 是 GNSS 全拒止时最实用的补充。**
   - 普通的全 GNSS 频段干扰器压不到 Iridium 频段。加 Iridium（10 m 档）后误差约 6.6 m（RMS，复合攻击下 7.1 m），比 Starlink 多普勒（8.5 / 10.4 m）还好，而且小平台挂得上。
   - 按悲观的 30 m 档，误差约 14 m，仍比纯惯导好 5 倍左右。
5. **但 Iridium 不是免疫的。** 攻击者把干扰频段扩到 Iridium（100 W）时，飞机离干扰源约 2 km 以内 Iridium 就丢失。只靠 Iridium 的配置 F 误差升到 37.5 m（最大 89 m）。此时 Ku 波段的 Starlink 不受影响（15.9 m）。**L 波段和 Ku 波段的频率分集很有价值。**
6. **全栈方案 H（Iridium + Starlink + 视觉）在三种 GNSS 拒止场景下都是最好的**：全 GNSS 干扰 5.1 m，复合攻击 5.9 m，连 Iridium 一起压时 11.2 m。
7. **小型多旋翼的现实方案是 G（Iridium + 视觉）**：GNSS 被压时 5.6–6.7 m；Iridium 也被压时退到 16.5 m，此时基本靠视觉。
8. **星历质量和误差建模决定成败。** 直接用原始 TLE 星历的 Starlink（C_raw）比不用还差（237 m）。视觉和 Starlink 的相关误差如果按白噪声处理，加了反而变差；改成状态估计或降权后才正常。

图在 `results/` 目录：每个场景一张误差曲线加信号跟踪数的图（`<场景>.png`），干扰/欺骗场景另有一张航迹图（`<场景>_tracks.png`）。

---

## 四、局限（读结果前请看）
- 星座是简化的 Walker 几何，不是真实星历。可见星数和多普勒动态接近真实，但具体几何不同。
- 电离层、对流层、轨道钟差的残差用"每颗卫星的相关误差"代替，没有用物理模型。L1/L5 无电离层组合没有做。
- 欺骗检测是理想化建模：OSNMA 只建成通过/失败；双天线是一维相位差，没有处理整周模糊度。**转发式欺骗（meaconing）没有模拟**，这种攻击 OSNMA 防不住，要靠到达角和一致性检测。
- 假设 Starlink 信号可以稳定接收。实际取决于波束覆盖，以及小天线能不能收到旁瓣。信号结构随时可能被 SpaceX 修改。Starlink 多普勒的权重是扫参选的，没有按卫星建偏差状态。
- **Iridium 是黑盒模型**：只模拟芯片输出的定位结果，误差是慢变偏差加白噪声，精度用厂商静态指标（10 m / 30 m）。无人机动态下的真实精度、输出频率、干扰余量都没有公开数据，32 dB 余量是假设，需要实测确认。没有模拟针对 Iridium 的欺骗（它的信号带认证）。
- 干扰器按噪声型建模，功率平均铺在覆盖频段上。窄带或脉冲干扰器的效果会不同。
- 视觉里程计误差模型简化（白噪声 + 相关偏差 + 尺度漂移），没有建模地图匹配。
- 没有模拟接收机跟踪环路，所以深耦合带来的抗干扰增益不在结果里。
- 只有一条航迹、一种 IMU 等级。

## 五、运行

```bash
pip install -r requirements.txt
python run_sim.py                          # 全部场景，单个种子，约 3 分钟
python run_sim.py --seeds 7 8 9 10 11      # 5 个种子蒙特卡洛，表中为中位数，约 15 分钟
python run_sim.py --only spoof jam_and_spoof
python -m pytest -q tests
```

## 六、下一步
1. 用 SGP4 加真实 TLE/星历替换 Walker 星座；接入 CelesTrak / Space-Track 数据。
2. 采一套真实数据（双 GNSS 接收机原始观测 + IMU + 相机），做录制-回放验证。
3. 把融合核心移植到 C++ / ROS 2，通过 MAVLink 接入 ArduPilot / PX4 做软件在环和硬件在环测试。
4. 在屏蔽箱里或有线注入，用 GNSS 模拟器做欺骗测试；带样机参加挪威 Jammertest 这类合法实测活动。
5. 拿 Iridium PNT 评估板做地面和车载实测，标定动态精度、输出频率和干扰余量，再替换仿真里的假设参数。
6. 先在地面做 Starlink 多普勒实测，确认可用性，再上机；滤波器里给每颗 Starlink 卫星加偏差状态，取代现在的降权。

> 法规提醒：在空中发射干扰或欺骗信号做测试，几乎在所有国家都违法。只能在屏蔽、有线环境或获批的活动中测试。调零天线阵等抗干扰组件受出口管制。
