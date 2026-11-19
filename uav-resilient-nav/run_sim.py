"""Run every threat scenario against every receiver configuration and write a report.

    python run_sim.py                  # all scenarios, plots + results/summary.md
    python run_sim.py --only spoof     # one scenario
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path

import numpy as np

from rnav.filter import run_filter
from rnav.scenarios import CONFIGS, SCENARIO_CONFIGS, build_scenarios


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
    out = {"t": [], "L1 band": [], "L5/L2 band": [], "spoofed": [], "LEO": [], "Iridium fix (0/1)": []}
    for ep in data.epochs:
        g = ep.gnss
        sp = g["spoofed"]
        out["t"].append(ep.t)
        out["L1 band"].append(int(((g["band"] == "L1") & ~sp).sum()))
        out["L5/L2 band"].append(int(((g["band"] != "L1") & ~sp).sum()))
        out["spoofed"].append(int(sp.sum()))
        out["LEO"].append(len(ep.leo["rr"]))
        out["Iridium fix (0/1)"].append(int(ep.iridium.get("ok", False)))
    return out


def plot_scenario(data, results, mets, out_dir: Path):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    counts = signal_counts(data)
    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(10, 7.5), sharex=True,
                                   gridspec_kw={"height_ratios": [2.2, 1]})
    for name, res in results.items():
        line, = ax1.semilogy(res["t"], np.maximum(mets[name]["err_h"], 1e-2), lw=1.4, label=res["cfg"].label)
        ax1.semilogy(res["t"], 3 * res["sigma_h"], lw=0.8, ls=":", color=line.get_color())
    if data.window[1] - data.window[0] < data.truth.t[-1]:
        for ax in (ax1, ax2):
            ax.axvspan(*data.window, color="tab:red", alpha=0.08)
    ax1.set_ylabel("horizontal error [m]  (dotted: filter 3σ)")
    ax1.set_title(data.title)
    ax1.grid(True, which="both", alpha=0.3)
    ax1.legend(fontsize=8, loc="upper left")
    for key in ("L1 band", "L5/L2 band", "spoofed", "LEO", "Iridium fix (0/1)"):
        ax2.plot(counts["t"], counts[key], lw=1.2, label=key)
    ax2.set_ylabel("signals tracked")
    ax2.set_xlabel("time [s]")
    ax2.grid(True, alpha=0.3)
    ax2.legend(fontsize=8, ncol=5, loc="upper left")
    fig.tight_layout()
    fig.savefig(out_dir / f"{data.name}.png", dpi=110)
    plt.close(fig)


def plot_tracks(data, results, out_dir: Path):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    fig, ax = plt.subplots(figsize=(7, 7))
    ax.plot(data.truth.p[:, 0], data.truth.p[:, 1], "k-", lw=2, label="truth")
    for res in results.values():
        ax.plot(res["p"][:, 0], res["p"][:, 1], lw=1, label=res["cfg"].label)
    for jm in data.jammers:
        ax.plot(*jm.pos[:2], "rx", ms=12, mew=3, label="jammer")
    for sp in data.spoofers:
        ax.plot(*sp.pos[:2], "m^", ms=10, label="spoofer")
    ax.set_aspect("equal")
    ax.set_xlabel("East [m]")
    ax.set_ylabel("North [m]")
    ax.set_title(f"Tracks: {data.title}", fontsize=9)
    ax.grid(True, alpha=0.3)
    ax.legend(fontsize=7)
    fig.tight_layout()
    fig.savefig(out_dir / f"{data.name}_tracks.png", dpi=110)
    plt.close(fig)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--only", nargs="*", default=None, help="scenario names to run")
    ap.add_argument("--out", default="results")
    ap.add_argument("--seeds", nargs="*", type=int, default=[7],
                    help="several seeds -> Monte Carlo; the table reports medians")
    ap.add_argument("--no-plots", action="store_true")
    args = ap.parse_args()

    out_dir = Path(args.out)
    out_dir.mkdir(parents=True, exist_ok=True)
    agg: dict = {}
    titles: dict = {}
    for n_seed, seed in enumerate(args.seeds):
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
                print(f"seed {seed} | {sname:13s} | {cname:5s} | rms {m['rms_h_win']:8.1f} | "
                      f"max {m['max_h_win']:8.1f} | alarms {m['first_alarms']}", flush=True)
            if n_seed == 0 and not args.no_plots:
                plot_scenario(data, results, mets, out_dir)
                if data.jammers or data.spoofers:
                    plot_tracks(data, results, out_dir)

    n = len(args.seeds)
    hdr = "median over %d seeds" % n if n > 1 else "seed %d" % args.seeds[0]
    lines = [f"Horizontal error during the event window ({hdr}).", "",
             "| Scenario | Config | RMS [m] | Max [m] | Spoofed meas. accepted | First alarms [s] |",
             "|---|---|---:|---:|---:|---|"]
    summary = {}
    for (sname, cname), ms in agg.items():
        rms = float(np.median([m["rms_h_win"] for m in ms]))
        mx = float(np.median([m["max_h_win"] for m in ms]))
        sp = int(np.median([m["spoofed_meas_used"] for m in ms]))
        first = ms[0]["first_alarms"]
        alarms = ", ".join(f"{k}@{v:.0f}" for k, v in first.items()) or "-"
        lines.append(f"| {sname} | {CONFIGS[cname].label} | {rms:.1f} | {mx:.1f} | {sp} | {alarms} |")
        summary.setdefault(sname, {"title": titles[sname]})[cname] = {
            "rms_h_win_median": rms, "max_h_win_median": mx,
            "rms_h_win_all_seeds": [m["rms_h_win"] for m in ms],
            "spoofed_meas_used_median": sp, "first_alarms_seed0": first}
    (out_dir / "summary.md").write_text("\n".join(lines) + "\n")
    (out_dir / "summary.json").write_text(json.dumps(summary, indent=2))
    print("\n" + "\n".join(lines))
    print(f"\nwrote {out_dir}/summary.md, summary.json and plots")


if __name__ == "__main__":
    main()
