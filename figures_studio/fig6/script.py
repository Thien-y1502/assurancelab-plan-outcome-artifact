from pathlib import Path
import csv
import sys
import matplotlib.pyplot as plt
import matplotlib.patches as patches
import numpy as np

OUT = Path(__file__).resolve().parent
PAPER_DIR = OUT.parent.parent
for cand in [OUT.parent, PAPER_DIR.parent / "_SHARED_Q1_STUDIO_V2"]:
    if (cand / "q1_figure_kit.py").exists():
        sys.path.insert(0, str(cand))
        break
from q1_figure_kit import OI, apply_style, export_figure

apply_style(preset="ieee_journal", base_font=9.5, title_font=10.5, tick_font=9.0, legend_font=9.0)

csv_path = OUT / "plot_data.csv"
rows = list(csv.DictReader(csv_path.open(encoding="utf-8")))
faults = [r["fault"] for r in rows]
fields = [
    "Payment\navailable",
    "Payment\nintegrity",
    "Capacity\nfraction",
    "Privilege\nreviewed",
    "RPO age\n(min)",
    "RTO field\n(min)",
]
val_map = {"False": "No", "True": "Yes"}
labels_diag = [f"{val_map.get(r['before'], r['before'])}\n\u2192 {val_map.get(r['after'], r['after'])}" for r in rows]

fig, ax = plt.subplots(figsize=(7.16, 3.25))

n = len(faults)
# Draw off-diagonal gray cells first (zorder=2), then diagonal dark-bordered cells last (zorder=8)
for i in range(n):
    for j in range(n):
        if i == j:
            continue
        rect = patches.Rectangle((j, n - 1 - i), 1, 1, facecolor=OI["slate_bg"], edgecolor="#CBD5E1", linewidth=0.7, zorder=2)
        ax.add_patch(rect)
        ax.text(j + 0.5, n - 1 - i + 0.5, "\u2014", ha="center", va="center",
                color=OI["grey"], fontsize=9.5, zorder=3)

for i in range(n):
    rect = patches.Rectangle((i, n - 1 - i), 1, 1, facecolor=OI["blue"], edgecolor=OI["black"], linewidth=1.1, zorder=8)
    ax.add_patch(rect)
    ax.text(i + 0.5, n - 1 - i + 0.5, labels_diag[i], ha="center", va="center",
            color="white", fontsize=9.0, fontweight="bold", zorder=9)

ax.set_xlim(0, n)
ax.set_ylim(0, n)
ax.set_xticks(np.arange(n) + 0.5)
ax.set_xticklabels(fields, fontsize=9.0)
ax.set_yticks(np.arange(n) + 0.5)
ax.set_yticklabels(list(reversed(faults)), fontsize=9.0)
ax.tick_params(length=0)
for sp in ax.spines.values():
    sp.set_visible(True)
    sp.set_edgecolor(OI["slate"])
    sp.set_linewidth(0.9)

ax.set_title("Executed-Arm Field Transitions Across 30 Replicates per Fault (Before \u2192 After)", fontsize=10.2, pad=8)
fig.tight_layout()
export_figure(
    fig,
    OUT,
    "fig6",
    overleaf_pdf=PAPER_DIR / "overleaf_package" / "fig6.pdf",
    source_csvs=[csv_path],
    preset="ieee_journal",
    notes="Executed-arm field-level before/after transitions across six fault categories",
)
