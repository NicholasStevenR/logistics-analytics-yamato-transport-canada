"""
Yamato Transport Canada -- Incoterms & Modal Split Analytics
Chart Type: E -- Incoterms & Modal Split
Seed: 1215 | Run: 36 | Application #: 348
"""

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

NAVY="#1B3A5C"; TEAL="#00897B"; AMBER="#FF8F00"; RED="#C62828"; LGREY="#F5F5F5"; SLATE="#546E7A"

rng = np.random.default_rng(1215)
months = np.arange(1, 25)
incoterms = ["DAP","FCA","FOB","CPT","EXW","CIP"]
shares = [34, 26, 22, 10, 5, 3]
colors_pie = [TEAL, NAVY, AMBER, SLATE, RED, "#78909C"]

fca_start = 12; fca_end = 22
fca_trend = fca_start + (fca_end - fca_start) / 23 * (months - 1) + rng.normal(0, 0.53, 24)
fca_trend = np.clip(fca_trend, 8, 26)

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.5, 4))
fig.patch.set_facecolor(LGREY)
ax1.set_facecolor("white"); ax2.set_facecolor("white")

wedges, texts, autotexts = ax1.pie(shares, labels=incoterms, colors=colors_pie,
    autopct="%1.0f%%", startangle=90, textprops={"fontsize": 8})
for at in autotexts: at.set_fontsize(7)
ax1.set_title("Incoterms Distribution -- Yamato Transport Canada", fontsize=10, color=NAVY, fontweight="bold")

xlabels = [f"M{i}" for i in range(1, 25)]
ax2.plot(months, fca_trend, color=NAVY, linewidth=2, marker='o', markersize=3, label="FCA Share (%)")
ax2.axhline(fca_start, color=SLATE, linestyle='--', linewidth=1, label=f"Start {fca_start}%")
ax2.set_title("FCA Modal Share Growth Trend -- 24 Months", fontsize=10, color=NAVY, fontweight="bold")
ax2.set_xlabel("Month", fontsize=8); ax2.set_ylabel("FCA Share (%)", fontsize=8)
ax2.set_xticks(months[::2]); ax2.set_xticklabels(xlabels[::2], fontsize=7)
ax2.legend(fontsize=7)
ax2.annotate(f"M24: {fca_trend[23]:.1f}%",
    xy=(24, fca_trend[23]), xytext=(21, fca_trend[23]-2),
    fontsize=7, color=AMBER, arrowprops=dict(arrowstyle="-", color=AMBER))

fig.tight_layout(pad=1.5)
fig.savefig("chart_p2.png", dpi=150, bbox_inches='tight')
plt.close(fig)
print(f"chart_p2.png saved | DAP={shares[0]}% FCA={shares[1]}% FOB={shares[2]}% CPT={shares[3]}% EXW={shares[4]}% CIP={shares[5]}%")
print(f"FCA trend: start={fca_trend[0]:.1f}% end={fca_trend[23]:.1f}%")
