from pathlib import Path
import csv
import sys
import matplotlib.pyplot as plt
import numpy as np

OUT = Path(__file__).resolve().parent
PAPER_DIR = OUT.parent.parent
for cand in [OUT.parent, PAPER_DIR.parent / "_SHARED_Q1_STUDIO_V2"]:
    if (cand / "q1_figure_kit.py").exists():
        sys.path.insert(0, str(cand))
        break
from q1_figure_kit import OI, apply_style, style_axes, export_figure

apply_style(preset="ieee_journal", base_font=9.5, title_font=10.5, tick_font=9.0, legend_font=9.0)

csv_path = OUT / "plot_data.csv"
rows = list(csv.DictReader(csv_path.open(encoding="utf-8")))
pa = [r for r in rows if r["panel"] == "a"]
pb = [r for r in rows if r["panel"] == "b"]

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(7.40, 3.55), gridspec_kw={"width_ratios": [1.35, 1.0]})

# Panel (a): P5 Docker held-out accuracy (20/group; Refit* on 10-row subset)
groups = [r["group_or_regime"] for r in pa]
s_stat = np.array([float(r["val1"]) for r in pa])
s_pool = np.array([float(r["val2"]) for r in pa])
s_sem  = np.array([float(r["val3"]) for r in pa])
s_ref  = np.array([float(r["val4"]) for r in pa])

x = np.arange(len(groups))
ax1.plot(x, s_stat, marker="s", markersize=6, linewidth=1.6, color=OI["grey"], label="Static (20)")
ax1.plot(x, s_pool, marker="o", markersize=6, linewidth=1.8, color=OI["gold"], label="Pooled (20)")
ax1.plot(x, s_sem,  marker="^", markersize=7, linewidth=2.0, color=OI["green"], label="Semantic (20)")
ax1.plot(x, s_ref,  marker="D", markersize=6, linewidth=1.4, linestyle="--", color=OI["blue"], label="Refit* (10)")

for xi, v_stat in zip(x, s_stat):
    if xi == 1:
        ax1.text(xi, v_stat + 0.055, f"{v_stat:.2f}", ha="center", va="bottom", fontsize=9.0, color=OI["slate"])
    else:
        ax1.text(xi, v_stat - 0.055, f"{v_stat:.2f}", ha="center", va="top", fontsize=9.0, color=OI["slate"])

ax1.text(0.03, 0.04, "*Refit: 10-row calibration subset", transform=ax1.transAxes, fontsize=9.0, color=OI["slate"],
         bbox=dict(boxstyle="round,pad=0.22", facecolor=OI["slate_bg"], edgecolor="#CBD5E1", lw=0.6))

ax1.set_xticks(x)
ax1.set_xticklabels(groups, fontsize=9.0)
ax1.set_ylim(0.02, 1.15)
ax1.set_yticks([0.2, 0.4, 0.6, 0.8, 1.0])
ax1.set_ylabel("Accuracy across held-out groups", fontsize=9.5)
ax1.legend(loc="upper center", bbox_to_anchor=(0.5, 1.20), ncol=2, fontsize=9.0)
ax1.set_title("(a) Docker P5 Held-Out Accuracy", fontsize=10.0, pad=44)
style_axes(ax1, grid="major")
ax1.xaxis.grid(False)

# Panel (b): P5 80-record source reconciliation
regimes = [r["group_or_regime"] for r in pb]
c_pos = np.array([int(r["val1"]) for r in pb])
c_neg = np.array([int(r["val2"]) for r in pb])
c_ind = np.array([int(r["val3"]) for r in pb])
accs  = [float(r["val4"]) for r in pb]

xb = np.arange(len(regimes))
ax2.bar(xb, c_pos, width=0.50, color=OI["blue"], edgecolor=OI["black"], linewidth=0.6, label="Verified Positive")
ax2.bar(xb, c_neg, bottom=c_pos, width=0.50, color=OI["vermilion"], edgecolor=OI["black"], linewidth=0.6, label="Negative")
ax2.bar(xb, c_ind, bottom=c_pos + c_neg, width=0.50, color=OI["gold"], edgecolor=OI["black"], linewidth=0.6, label="Indeterminate")

ax2.text(0, 15.5, "31", ha="center", va="center", color="white", fontsize=9.0, fontweight="bold")
ax2.text(0, 31 + 24.5, "49", ha="center", va="center", color=OI["black"], fontsize=9.0, fontweight="bold")
ax2.text(1, 15.5, "31", ha="center", va="center", color="white", fontsize=9.0, fontweight="bold")
ax2.text(1, 31 + 18.5, "37", ha="center", va="center", color="white", fontsize=9.0, fontweight="bold")
ax2.text(1, 68 + 6, "12", ha="center", va="center", color=OI["black"], fontsize=9.0, fontweight="bold")

for xi, acc in zip(xb, accs):
    ax2.text(xi, 82.5, f"Acc={acc:.4f}", ha="center", va="bottom", fontsize=9.0, fontweight="bold", color=OI["black"])

ax2.set_xticks(xb)
ax2.set_xticklabels(["Stored\ndecision", "Re-evaluated\ncontract"], fontsize=9.0)
ax2.set_ylim(0, 96)
ax2.set_yticks([0, 20, 40, 60, 80])
ax2.set_ylabel("Decisions across 80 records", fontsize=9.5)
ax2.legend(loc="upper center", bbox_to_anchor=(0.5, 1.20), ncol=2, fontsize=9.0)
ax2.set_title("(b) 80-Record Reconciliation", fontsize=10.0, pad=44)
style_axes(ax2, grid="major")
ax2.xaxis.grid(False)

fig.tight_layout(w_pad=1.8)
export_figure(
    fig,
    OUT,
    "fig6",
    overleaf_pdf=PAPER_DIR / "overleaf_package" / "fig6.pdf",
    source_csvs=[csv_path],
    preset="ieee_journal",
    notes="P5 Docker-bounded archetype accuracy and 80-record decision reconciliation",
)
