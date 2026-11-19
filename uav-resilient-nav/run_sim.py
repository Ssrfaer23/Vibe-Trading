"""运行全部威胁场景 × 接收机配置，输出中文结果表和图。

    python run_sim.py                          # 全部场景，单个种子
    python run_sim.py --seeds 7 8 9 10 11      # 蒙特卡洛，表中为中位数
    python run_sim.py --only spoof             # 只跑一个场景
    python run_sim.py --plots-only             # 只重画图，不覆盖结果表
    python run_sim.py --rebuild-table          # 用 results/summary.json 重建中文表格
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path

import numpy as np

from rnav.filter import run_filter
from rnav.scenarios import CONFIGS, SCENARIO_CONFIGS, build_scenarios

SCENARIO_NAMES = {
    "nominal": "无干扰",
    "l1_jam": "L1 干扰",
    "wideband_jam": "全 GNSS 干扰",
    "spoof": "欺骗",
    "jam_and_spoof": "干扰 + 欺骗",
    "wideband_jam_iridium": "GNSS + Iridium 干扰",
}
ALARM_NAMES = {"OSNMA": "OSNMA", "AOA": "到达角", "CN0": "载噪比", "RAIM": "一致性", "JAM": "干扰"}
CJK_FONTS = ["WenQuanYi Zen Hei", "Noto Sans CJK SC", "Source Han Sans SC", "Microsoft YaHei",
             "PingFang SC", "SimHei", "DejaVu Sans"]


def metrics(res: dict, window: tuple) -> dict:
    err_h = np.linalg.norm(res["p"][:, :2] - res["p_true"][:, :2], axis=1)
    err_v = np.abs(res["p"][:, 2] - res["p_true"][:, 2])
    t = res["t"]
    w = (t >= window[0]) & (t < window[1])
    first = {}
    for ta, kind, _ in res["alarms"]:
        first.setdefault(kind, ta)
    spoof_used = sum(s["spoof_used"] for s in res["stats"])
    return {
        "rms_h_all": float(np.sqrt(np.mean(err_h ** 2))),
        "rms_h_win": float(np.sqrt(np.mean(err_h[w] ** 2))),
        "max_h_win": float(err_h[w].max()),
        "end_h_win": float(err_h[w][-1]),
        "rms_v_all": float(np.sqrt(np.mean(err_v ** 2))),
        "first_alarms": {k: float(v) for k, v in sorted(first.items(), key=lambda kv: kv[1])},
        "spoofed_meas_used": int(spoof_used),
        "err_h": err_h,
    }


def signal_counts(data) -> dict:
    keys = ("L1 频段", "L5/L2 频段", "被欺骗", "Starlink", "Iridium 可用（0/1）")
    out = {"t": [], **{k: [] for k in keys}}
    for ep in data.epochs:
        g = ep.gnss
        sp = g["spoofed"]
        out["t"].append(ep.t)
        out["L1 频段"].append(int(((g["band"] == "L1") & ~sp).sum()))
        out["L5/L2 频段"].append(int(((g["band"] != "L1") & ~sp).sum()))
        out["被欺骗"].append(int(sp.sum()))
        out["Starlink"].append(len(ep.leo["rr"]))
        out["Iridium 可用（0/1）"].append(int(ep.iridium.get("ok", False)))
    return out


def _plt():
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    plt.rcParams["font.sans-serif"] = CJK_FONTS
    plt.rcParams["axes.unicode_minus"] = False
    return plt


def plot_scenario(data, results, mets, out_dir: Path):
    plt = _plt()
    counts = signal_counts(data)
    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(10, 7.5), sharex=True,
                                   gridspec_kw={"height_ratios": [2.2, 1]})
    for name, res in results.items():
        line, = ax1.semilogy(res["t"], np.maximum(mets[name]["err_h"], 1e-2), lw=1.4, label=res["cfg"].label)
        ax1.semilogy(res["t"], 3 * res["sigma_h"], lw=0.8, ls=":", color=line.get_color())
    if data.window[1] - data.window[0] < data.truth.t[-1]:
        for ax in (ax1, ax2):
            ax.axvspan(*data.window, color="tab:red", alpha=0.08)
    ax1.set_ylabel("水平误差 [m]（虚线：滤波器自报 3σ）")
    ax1.set_title(data.title)
    ax1.grid(True, which="both", alpha=0.3)
    ax1.legend(fontsize=8, loc="upper left")
    for key in ("L1 频段", "L5/L2 频段", "被欺骗", "Starlink", "Iridium 可用（0/1）"):
        ax2.plot(counts["t"], counts[key], lw=1.2, label=key)
    ax2.set_ylabel("跟踪的信号数")
    ax2.set_xlabel("时间 [s]")
    ax2.grid(True, alpha=0.3)
    ax2.legend(fontsize=8, ncol=5, loc="upper left")
    fig.tight_layout()
    fig.savefig(out_dir / f"{data.name}.png", dpi=110)
    plt.close(fig)


def plot_tracks(data, results, out_dir: Path):
    plt = _plt()
    fig, ax = plt.subplots(figsize=(7, 7))
    ax.plot(data.truth.p[:, 0], data.truth.p[:, 1], "k-", lw=2, label="真实航迹")
    for res in results.values():
        ax.plot(res["p"][:, 0], res["p"][:, 1], lw=1, label=res["cfg"].label)
    for jm in data.jammers:
        ax.plot(*jm.pos[:2], "rx", ms=12, mew=3, label="干扰源")
    for sp in data.spoofers:
        ax.plot(*sp.pos[:2], "m^", ms=10, label="欺骗源")
    ax.set_aspect("equal")
    ax.set_xlabel("东 [m]")
    ax.set_ylabel("北 [m]")
    ax.set_title(f"航迹：{data.title}", fontsize=9)
    ax.grid(True, alpha=0.3)
    ax.legend(fontsize=7)
    fig.tight_layout()
    fig.savefig(out_dir / f"{data.name}_tracks.png", dpi=110)
    plt.close(fig)


def write_table(summary: dict, out_dir: Path) -> str:
    n = max(len(c["rms_h_win_all_seeds"]) for s in summary.values()
            for k, c in s.items() if k != "title")
    hdr = f"{n} 个随机种子的中位数" if n > 1 else "单个随机种子"
    lines = [f"事件窗口内的水平误差（{hdr}）。", "",
             "| 场景 | 配置 | RMS [m] | 最大 [m] | 被接受的欺骗观测 | 首次告警 [s] |",
             "|---|---|---:|---:|---:|---|"]
    for sname, entry in summary.items():
        for cname, c in entry.items():
            if cname == "title":
                continue
            alarms = "、".join(f"{ALARM_NAMES.get(k, k)}@{v:.0f}"
                              for k, v in c["first_alarms_seed0"].items()) or "无"
            lines.append(f"| {SCENARIO_NAMES.get(sname, sname)} | {CONFIGS[cname].label} | "
                         f"{c['rms_h_win_median']:.1f} | {c['max_h_win_median']:.1f} | "
                         f"{c['spoofed_meas_used_median']} | {alarms} |")
    text = "\n".join(lines) + "\n"
    (out_dir / "summary.md").write_text(text)
    return text


def main():
    ap = argparse.ArgumentParser(description="无人机多源抗干扰导航仿真")
    ap.add_argument("--only", nargs="*", default=None, help="只跑这些场景")
    ap.add_argument("--out", default="results")
    ap.add_argument("--seeds", nargs="*", type=int, default=[7], help="多个种子即蒙特卡洛，表中为中位数")
    ap.add_argument("--no-plots", action="store_true", help="不画图")
    ap.add_argument("--plots-only", action="store_true", help="只画图（用第一个种子），不覆盖结果表")
    ap.add_argument("--rebuild-table", action="store_true", help="用已有 summary.json 重建中文表格")
    args = ap.parse_args()

    out_dir = Path(args.out)
    out_dir.mkdir(parents=True, exist_ok=True)
    if args.rebuild_table:
        print(write_table(json.loads((out_dir / "summary.json").read_text()), out_dir))
        return

    seeds = args.seeds[:1] if args.plots_only else args.seeds
    agg: dict = {}
    titles: dict = {}
    for n_seed, seed in enumerate(seeds):
        scenarios = build_scenarios(seed=seed, only=args.only)
        for sname, data in scenarios.items():
            titles[sname] = data.title
            results, mets = {}, {}
            for cname in SCENARIO_CONFIGS[sname]:
                res = run_filter(CONFIGS[cname], data)
                results[cname] = res
                mets[cname] = metrics(res, data.window)
                m = mets[cname]
                agg.setdefault((sname, cname), []).append(m)
                print(f"种子 {seed} | {SCENARIO_NAMES.get(sname, sname)} | {cname} | "
                      f"RMS {m['rms_h_win']:.1f} m | 最大 {m['max_h_win']:.1f} m | "
                      f"告警 {m['first_alarms']}", flush=True)
            if n_seed == 0 and not args.no_plots:
                plot_scenario(data, results, mets, out_dir)
                if data.jammers or data.spoofers:
                    plot_tracks(data, results, out_dir)
    if args.plots_only:
        print(f"\n图已写入 {out_dir}/")
        return

    summary = {}
    for (sname, cname), ms in agg.items():
        summary.setdefault(sname, {"title": titles[sname]})[cname] = {
            "rms_h_win_median": float(np.median([m["rms_h_win"] for m in ms])),
            "max_h_win_median": float(np.median([m["max_h_win"] for m in ms])),
            "rms_h_win_all_seeds": [m["rms_h_win"] for m in ms],
            "spoofed_meas_used_median": int(np.median([m["spoofed_meas_used"] for m in ms])),
            "first_alarms_seed0": ms[0]["first_alarms"]}
    (out_dir / "summary.json").write_text(json.dumps(summary, indent=2, ensure_ascii=False))
    print("\n" + write_table(summary, out_dir))
    print(f"已写入 {out_dir}/summary.md、summary.json 和图")


if __name__ == "__main__":
    main()
