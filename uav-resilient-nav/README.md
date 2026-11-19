# 无人机多源抗干扰导航：设计 + 仿真原型

把 GPS、GLONASS、Galileo、北斗（多频）、Starlink 低轨多普勒、IMU、气压计、视觉里程计融合到一个紧耦合滤波器里，并加上干扰/欺骗检测。
本目录是**纯软件原型**：用仿真验证架构和算法，不需要任何硬件。所有数字都来自仿真，不是实测。

---

## 一、无人机版设计要点

### 平台分级（决定能挂什么）

| 平台 | 可用载荷 / 计算功耗 | Starlink Ku 接收 | GNSS 拒止时的主力 |
|---|---|---|---|
| 小型多旋翼（< 5 kg） | 几百克 / 10–20 W | 不现实（天线、SDR、功耗） | 多频多系统 GNSS + 视觉 + 双天线 |
| 中大型固定翼 / 垂起（5–50 kg） | 1–3 kg / 30 W+ | 可选：机背朝上的小馈源或平板 + 锁相 LNB | 低轨机会信号 + 视觉 + IMU |

### 和车/船版的关键区别
1. **天线朝上、干扰在下面。** 无人机通常在干扰源和欺骗源上方。机背最高处的 GNSS 天线加地平面后，对下方来的信号天然衰减（仿真里地平线 −4 dBi、正下方 −20 dBi）。实际工程中最大的坑往往是**机载自干扰**：电调、图传、USB3、计算板。要屏蔽、加滤波，天线远离这些源。
2. **双天线一举两得。** 多旋翼可以做 30–50 cm 基线，固定翼翼展可到 1 m 以上。双天线同时提供航向（替代容易被电机电流干扰的磁罗盘），以及到达角欺骗检测（欺骗信号都从同一个方向来）。
3. **视觉是小平台的主力备份。** 下视相机做视觉里程计或光流，有相对漂移；与卫星正射影像做地图匹配，能给出绝对位置（本原型未建模）。夜间用热成像。高度和地表纹理会限制效果。
4. **飞控集成。** 融合跑在伴飞计算机上（Jetson Orin NX 或树莓派 5 级别）。位置、速度和协方差通过 MAVLink 送给飞控：ArduPilot EKF3 支持多源切换，PX4 EKF2 支持外部视觉/外部定位输入。飞控自己的 EKF 保留作兜底。完整性告警触发切源、悬停或返航。
5. **低轨信号按平台选。** 中大型平台加 Ku 接收链（锁相 LNB 接外部参考，加 SDR）。小平台可考虑 Iridium：L 波段，贴片天线体积小；付费的 Iridium PNT 带认证。
6. **时钟**：TCXO 起步，有条件换小型 OCXO。芯片原子钟对小平台太重、太贵。

### 粗略重量 / 功耗预算（量级）

| 部件 | 重量 | 功耗 |
|---|---|---|
| 多频 GNSS 模块 ×2（支持 OSNMA、输出原始观测） | 每块 10–20 g | 每块 < 1 W |
| 多频天线 ×2 | 每个 50–150 g | — |
| 工业级 MEMS IMU | 10–50 g | < 1 W |
| 伴飞计算机 | 30–100 g | 7–25 W |
| 下视相机 | 20–80 g | 1–3 W |
| Ku 接收链（仅中大型平台） | 300–800 g | 5–10 W |

---

## 二、仿真原型

```
rnav/
  geo.py            坐标系、常数、SO(3) 工具
  constellations.py 简化 Walker 星座：GPS / GLONASS / Galileo / 北斗 MEO，Starlink 类三层低轨壳（3888 颗）
  trajectory.py     固定翼巡逻航迹（10 分钟、约 12 km）+ 工业级 MEMS IMU 误差模型
  measurements.py   8 种 GNSS 信号（L1/L5/L2 三个频段）、相关测距误差、干扰器（J/S → 有效载噪比）、
                    拉偏式欺骗器、Starlink 多普勒（差分修正 / 原始 TLE 两种星历）、气压计、视觉里程计
  filter.py         24 维误差状态卡尔曼紧耦合融合 + 完整性层（OSNMA / 到达角 / 载噪比 / RAIM / 干扰监测）
  scenarios.py      5 种威胁场景 × 6 种接收机配置
run_sim.py          批量运行、蒙特卡洛、出表出图
tests/              6 个测试（几何、零误差 IMU 回放、精度、欺骗检测、低轨抑制漂移、复合攻击）
```

### 融合滤波器
- **状态（24 维）**：位置、速度、姿态、加计和陀螺零偏、接收机钟差和钟漂、3 个系统间偏差、低轨频偏、视觉里程计尺度误差、视觉里程计速度偏差（一阶高斯-马尔可夫）。
- **观测逐条融合**（伪距、伪距率、低轨多普勒、气压高度、视觉速度），每条先过卡方门限。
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
| l1_jam | 1565–1585 MHz 廉价干扰器，1 W，150–400 s。GLONASS G1（1602 MHz）和 L5 频段不受影响 |
| wideband_jam | 1160–1610 MHz 全 GNSS 频段干扰，20 W，150–400 s |
| spoof | GPS L1 + Galileo E1 拉偏式欺骗：200 s 起无缝接管，0.05 m/s² 加速拉偏，最高 3 m/s |
| jam_and_spoof | 180 s 起压制 L5/L2/G1，200 s 起欺骗 1575.42 MHz 上的全部信号（GPS L1、Galileo E1、北斗 B1C），迫使接收机只能锁欺骗信号 |

### 配置

| 配置 | 内容 |
|---|---|
| A | 只有 GPS L1 + IMU + 气压计（典型消费级无人机） |
| B0 | 多系统多频，只有门限和 RAIM，没有欺骗检测器 |
| B | 多系统多频 + 完整整性层 |
| E | B + 视觉里程计，不带 Starlink（小型多旋翼方案） |
| C | B + Starlink 多普勒（星历经差分修正） |
| C_raw | B + Starlink 多普勒，直接用原始 TLE 星历 |
| D | C + 视觉里程计（中大型平台方案） |

---

## 三、结果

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

**结论（5 个随机种子的中位数，仿真结果，不是实测）**

1. **只用 GPS L1 的无人机一碰就倒。** 一个 1 W 的廉价 L1 干扰器就让它退化成纯惯导，200 多秒漂移约 240 m。被拉偏式欺骗时，它会被平滑地拖离 1.1 km，同时滤波器自报的 3σ 只有几米，而且全程没有任何告警（见 `results/jam_and_spoof.png`）。"错了还很自信"是最危险的失效方式。
2. **多系统多频本身就是最便宜的抗干扰。** 面对廉价 L1 干扰器，配置 B 精度几乎不受影响（0.6 m），因为 L5 频段和 GLONASS G1（1602 MHz，在干扰频段之外）还在工作。面对只骗 GPS L1 + Galileo E1 的欺骗器，即使不开欺骗检测器（B0），多数可信观测也把位置钉住了（最大 2.3 m），RAIM 在 34 秒后把欺骗组排除。
3. **但复合攻击能打穿单纯的多样性。** 先压制 L5/L2/G1，再欺骗 1575.42 MHz 上的全部信号，没有检测器的 B0 照样被拖走 1.1 km。开启 OSNMA 和双天线到达角检测后，攻击开始的当秒就告警，**被接受的欺骗观测为 0**。但只剩 IMU 可用，420 秒漂移到数百米。**检测只能保证不被骗，保证不了位置准。**
4. **GNSS 全部拒止时，要靠非 GNSS 的绝对信息源。**
   - **Starlink 多普勒（C）**：在全频段干扰和复合攻击下，把误差压在约 10 m 量级（RMS 9–11 m，最大 16–19 m）。
   - **视觉里程计（E）**：误差是 26–39 m，随飞行距离增长（约 1%）。这是小型多旋翼不挂 Ku 天线时能做到的水平；加上地图匹配会好得多，本原型未建模。
   - **星历质量是关键**：直接用原始 TLE 星历的 Starlink 多普勒（C_raw）比不用还差（RMS 258 m）。必须做星历修正，比如地面基准站差分，或者把轨道误差放进状态里估计。
5. **视觉里程计的误差必须建模成状态。** 原型早期把视觉误差当白噪声处理，结果加了视觉反而让 Starlink 方案变差。改为把尺度误差和相关偏差放进状态估计后，D 不差于 C。


图在 `results/` 目录：每个场景一张误差曲线加信号跟踪数的图（`<场景>.png`），干扰/欺骗场景另有一张航迹图（`<场景>_tracks.png`）。

---

## 四、局限（读结果前请看）
- 星座是简化的 Walker 几何，不是真实星历。可见星数和多普勒动态接近真实，但具体几何不同。
- 电离层、对流层、轨道钟差的残差用"每颗卫星的相关误差"代替，没有用物理模型。L1/L5 无电离层组合没有做。
- 欺骗检测是理想化建模：OSNMA 只建成通过/失败；双天线是一维相位差，没有处理整周模糊度。**转发式欺骗（meaconing）没有模拟**，这种攻击 OSNMA 防不住，要靠到达角和一致性检测。
- 假设 Starlink 信号可以稳定接收。实际取决于波束覆盖，以及小天线能不能收到旁瓣。信号结构随时可能被 SpaceX 修改。
- 视觉里程计误差模型简化（白噪声 + 相关偏差 + 尺度漂移），没有建模地图匹配。
- 没有模拟接收机跟踪环路，所以深耦合带来的抗干扰增益不在结果里。
- 只有一条航迹、一种 IMU 等级。

## 五、运行

```bash
pip install -r requirements.txt
python run_sim.py                          # 全部场景，单个种子，约 1.5 分钟
python run_sim.py --seeds 7 8 9 10 11      # 5 个种子蒙特卡洛，表中为中位数
python run_sim.py --only spoof jam_and_spoof
python -m pytest -q tests
```

## 六、下一步
1. 用 SGP4 加真实 TLE/星历替换 Walker 星座；接入 CelesTrak / Space-Track 数据。
2. 采一套真实数据（双 GNSS 接收机原始观测 + IMU + 相机），做录制-回放验证。
3. 把融合核心移植到 C++ / ROS 2，通过 MAVLink 接入 ArduPilot / PX4 做软件在环和硬件在环测试。
4. 在屏蔽箱里或有线注入，用 GNSS 模拟器做欺骗测试；带样机参加挪威 Jammertest 这类合法实测活动。
5. 先在地面做 Starlink 多普勒实测，确认可用性，再上机。

> 法规提醒：在空中发射干扰或欺骗信号做测试，几乎在所有国家都违法。只能在屏蔽、有线环境或获批的活动中测试。调零天线阵等抗干扰组件受出口管制。
