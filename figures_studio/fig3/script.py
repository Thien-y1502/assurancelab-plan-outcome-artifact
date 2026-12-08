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
from q1_figure_kit import OI, apply_style, style_axes, ortho_callout, export_figure

apply_style(preset="ieee_journal", base_font=9.5, title_font=10.5, tick_font=9.0, legend_font=9.0)

csv_path = OUT / "plot_data.csv"
rows = list(csv.DictReader(csv_path.open(encoding="utf-8")))
pa = [r for r in rows if r["panel"] == "a"]
pb = [r for r in rows if r["panel"] == "b"]

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(7.16, 3.15), gridspec_kw={"width_ratios": [1.0, 1.38]})

# Panel (a): Paired decision coverage (n=360)
cats_a = [r["category"] for r in pa]
pos_a = np.array([int(r["verified_positive"]) for r in pa])
ind_a = np.array([int(r["indeterminate"]) for r in pa])
x_a = np.arange(len(cats_a))

ax1.bar(x_a, pos_a, width=0.50, color=OI["blue"], edgecolor=OI["black"], linewidth=0.6, label="Verified Positive")
ax1.bar(x_a, ind_a, bottom=pos_a, width=0.50, color=OI["gold"], edgecolor=OI["black"], linewidth=0.6, label="Indeterminate")

ax1.text(0, 180, "360\n(100%)", ha="center", va="center", color="white", fontsize=9.0, fontweight="bold")
ax1.text(1, 90, "180\n(50%)", ha="center", va="center", color="white", fontsize=9.0, fontweight="bold")
ax1.text(1, 270, "180\n(50%)", ha="center", va="center", color=OI["black"], fontsize=9.0, fontweight="bold")

ax1.set_xticks(x_a)
ax1.set_xticklabels(cats_a, fontsize=9.0)
ax1.set_ylabel("Count of paired records (n = 360)", fontsize=9.5)
ax1.set_ylim(0, 445)
ax1.set_yticks([0, 100, 200, 300, 360])
ax1.legend(loc="upper center", ncol=2, fontsize=9.0)
ax1.set_title("(a) Paired Decision Distribution", fontsize=10.0, pad=6)
style_axes(ax1, grid="major")
ax1.xaxis.grid(False)

# Panel (b): Constant 25-min configured RTO vs 60-min target across 6 faults
cats_b = [r["category"].replace(" ", "\n") for r in pb]
rto_val = np.array([float(r["rto_recorded"]) for r in pb])
x_b = np.arange(len(cats_b))

ax2.axhline(60, color=OI["vermilion"], linestyle="--", linewidth=1.4, label="Configured target (60 min)")
ax2.scatter(x_b, rto_val, marker="D", s=65, color=OI["blue"], edgecolor=OI["black"], linewidth=0.6, zorder=4, label="Recorded RTO state (25 min)")
ortho_callout(
    ax2,
    "Constant fixture state\n(-35 min gap; 30 reps/fault)",
    xy=(2.0, 25.6),
    xytext=(2.5, 42.0),
    color=OI["slate"],
    mode="vh",
    fontsize=9.0,
    bold=False,
)

ax2.set_xticks(x_b)
ax2.set_xticklabels(cats_b, fontsize=9.0)
ax2.set_ylabel("Configured RTO field (min)", fontsize=9.5)
ax2.set_ylim(18, 70)
ax2.set_yticks([20, 25, 35, 45, 55, 60])
ax2.legend(loc="upper right", fontsize=9.0)
ax2.set_title("(b) Executed-Arm Scenario RTO Field", fontsize=10.0, pad=6)
style_axes(ax2, grid="major")
ax2.xaxis.grid(False)

fig.tight_layout(w_pad=1.8)
export_figure(
    fig,
    OUT,
    "fig3",
    overleaf_pdf=PAPER_DIR / "overleaf_package" / "fig3.pdf",
    source_csvs=[csv_path],
    preset="ieee_journal",
    notes="P4 Docker paired decision coverage and constant scenario RTO field",
)
