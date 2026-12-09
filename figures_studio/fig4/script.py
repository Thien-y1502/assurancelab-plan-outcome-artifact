from pathlib import Path
import csv
import sys
import matplotlib.pyplot as plt
import numpy as np

OUT = Path(__file__).resolve().parent
PAPER_DIR = OUT.parent.parent
for cand in [PAPER_DIR.parent / "_SHARED_Q1_STUDIO_V2", OUT.parent]:
    if (cand / "q1_figure_kit.py").exists():
        sys.path.insert(0, str(cand))
        break
from q1_figure_kit import OI, apply_style, style_axes, place_panel_top_legend, export_figure

apply_style(preset="ieee_journal", base_font=9.5, title_font=10.5, tick_font=9.0, legend_font=9.0)

csv_path = OUT / "plot_data.csv"
rows = list(csv.DictReader(csv_path.open(encoding="utf-8")))
groups = [r["archetype"] for r in rows]
c_h = np.array([float(r["c_h"]) for r in rows])
theta = np.array([float(r["theta_minus_h"]) for r in rows])
gaps = np.array([float(r["gap"]) for r in rows])

syn_static = np.array([float(r["syn_static"]) for r in rows])
syn_pooled = np.array([float(r["syn_pooled"]) for r in rows])
syn_contract = np.array([float(r["syn_contract"]) for r in rows])

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(7.65, 3.35), gridspec_kw={"width_ratios": [1.10, 1.32]}, constrained_layout=True)

# Panel (a): Target-threshold gaps (c_h vs theta_{-h})
y = np.arange(len(groups))
for i in range(len(groups)):
    col = OI["vermilion"] if gaps[i] > 0 else OI["sky"]
    ax1.plot([c_h[i], theta[i]], [y[i], y[i]], color=col, linewidth=4.8, alpha=0.72, solid_capstyle="round", zorder=2)
    hi = max(c_h[i], theta[i])
    sign_txt = f"{gaps[i]:+.4f}".replace("-", "\u2212")
    ax1.text(hi + 0.008, y[i], sign_txt, va="center", ha="left", fontsize=8.8, color=OI["black"])

ax1.scatter(theta, y, marker="o", s=65, color=OI["blue"], edgecolor=OI["black"], linewidth=0.6, zorder=4, label=r"Pooled $\theta_{-h}$")
ax1.scatter(c_h, y, marker="D", s=60, color=OI["gold"], edgecolor=OI["black"], linewidth=0.6, zorder=5, label=r"Declared $c_h$")

ax1.set_yticks(y)
ax1.set_yticklabels(groups, fontsize=9.0)
ax1.set_ylim(3.6, -0.6)
ax1.set_xlim(0.78, 1.055)
ax1.set_xticks([0.80, 0.85, 0.90, 0.95, 1.00])
ax1.set_xlabel(r"Capacity fraction (gap: $c_h - \theta_{-h}$)", fontsize=9.5)
ax1.set_title("(a) Archetype Threshold Discrepancies", fontsize=10.0, pad=6)
style_axes(ax1, grid="major")
ax1.yaxis.grid(False)
place_panel_top_legend(ax1, ncol=2, title_above=True, fontsize=8.6, columnspacing=0.8, handlelength=1.4)

# Panel (b): Generated synthetic archetype consistency (20/group)
x = np.arange(len(groups))
w = 0.25
b1 = ax2.bar(x - w, syn_static, width=w, color=OI["grey"], edgecolor=OI["black"], linewidth=0.5, label="Static")
b2 = ax2.bar(x, syn_pooled, width=w, color=OI["gold"], edgecolor=OI["black"], linewidth=0.5, label="Pooled")
b3 = ax2.bar(x + w, syn_contract, width=w, color=OI["green"], edgecolor=OI["black"], linewidth=0.5, label="Contract")

for bars in (b1, b2, b3):
    for bar in bars:
        h = bar.get_height()
        ax2.text(bar.get_x() + bar.get_width() / 2.0, h + 0.025, f"{h:.2f}", ha="center", va="bottom", fontsize=8.5, fontweight="bold", rotation=90)

ax2.set_xticks(x)
ax2.set_xticklabels(groups, fontsize=9.0)
ax2.set_ylim(0, 1.24)
ax2.set_yticks([0.0, 0.2, 0.4, 0.6, 0.8, 1.0])
ax2.set_ylabel("Accuracy (20 rows/group)", fontsize=9.5)
ax2.set_title("(b) Generated Archetype Consistency", fontsize=10.0, pad=6)
style_axes(ax2, grid="major")
ax2.xaxis.grid(False)
place_panel_top_legend(ax2, ncol=3, title_above=True, fontsize=8.6, columnspacing=0.8, handlelength=1.4)

export_figure(
    fig,
    OUT,
    "fig4",
    overleaf_pdf=PAPER_DIR / "overleaf_package" / "fig4.pdf",
    source_csvs=[csv_path],
    preset="ieee_journal",
    notes="Target-threshold gaps and single-seed synthetic archetype accuracies",
)
