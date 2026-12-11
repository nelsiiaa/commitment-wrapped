"""Figure 3.1 (Part 3): Google search interest, Ukraine vs Poland, 2019-2025, 2021 = 100.
Input: trends_annual.csv (annual means of monthly Google Trends indices, extracted 6 December 2026).
Usage: python make_figure_3_1.py  -> figure_3_1.png
"""
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

d = pd.read_csv("trends_annual.csv")
years = ["2019", "2020", "2021", "2022", "2023", "2024", "2025"]
panels = [("sport", "Sport and fitness"), ("courses", "Language and coding courses"), ("duolingo", "Duolingo")]

fig, axs = plt.subplots(1, 3, figsize=(12, 3.8))
for ax, (series, title) in zip(axs, panels):
    for geo, color, label in [("UA", "#1f5fa8", "Ukraine"), ("PL", "#c0392b", "Poland (control)")]:
        row = d[(d.series == series) & (d.geo == geo)].iloc[0]
        ax.plot([int(y) for y in years], [row[y] / row["2021"] * 100 for y in years], marker="o", color=color, label=label)
    ax.axvline(2022, color="grey", ls="--", lw=1)
    ax.axhline(100, color="grey", lw=0.5)
    ax.set_title(title, fontsize=11)
    ax.set_xticks([2019, 2021, 2023, 2025])
axs[0].set_ylabel("Search interest, 2021 = 100")
axs[0].legend(fontsize=8)
fig.suptitle("Figure 3.1. Google search interest in hobbies and learning, Ukraine vs Poland, 2019–2025", fontsize=11)
fig.tight_layout()
fig.savefig("figure_3_1.png", dpi=200)

# Table 3.1: change 2021 -> 2025, %
d["change_2021_2025_pct"] = ((d["2025"] / d["2021"] - 1) * 100).round(1)
print(d[["series", "geo", "2021", "2025", "change_2021_2025_pct"]].to_string(index=False))
