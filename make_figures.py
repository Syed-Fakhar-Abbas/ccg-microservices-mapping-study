"""Regenerate Figs 4-7 as vector PDFs from the per-study table.

Figs 1, 2, 3 and 8 are the author's own artwork and are never touched here.
"""
import sys
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Rectangle
from dataset import ROWS, summary, pct, N

OUT = sys.argv[1]
o = summary()

NAVY, BLUE, LBLUE = "#1F3864", "#2F5597", "#DCE6F4"
GREEN, LGREEN = "#3B7D4F", "#DDEEDD"
GREY, LGREY, INK = "#6B7280", "#E5E7EB", "#1F2933"
ORANGE = "#B45309"

plt.rcParams.update({
    "font.family": "Liberation Sans", "font.size": 9, "pdf.fonttype": 42, "ps.fonttype": 42,
    "axes.edgecolor": INK, "axes.linewidth": 0.8, "axes.labelcolor": INK,
    "xtick.color": INK, "ytick.color": INK, "text.color": INK,
    "axes.spines.top": False, "axes.spines.right": False,
})


def save(fig, name):
    fig.savefig(f"{OUT}/{name}.pdf", bbox_inches="tight", pad_inches=0.03)
    fig.savefig(f"{OUT}/{name}.png", dpi=110, bbox_inches="tight", pad_inches=0.03)
    plt.close(fig)


# ---------------------------------------------------------------- Fig 4
years = list(range(2016, 2027))
conf = [sum(1 for r in ROWS if r["year"] == y and r["kind"] == "C") for y in years]
jour = [sum(1 for r in ROWS if r["year"] == y and r["kind"] == "J") for y in years]
fig, ax = plt.subplots(figsize=(6.4, 2.9))
waves = [(2015.5, 2019.5, "Period 1"), (2019.5, 2022.5, "Period 2"), (2022.5, 2026.5, "Period 3")]
for i, (a, b, lab) in enumerate(waves):
    n = sum(1 for r in ROWS if a < r["year"] < b)
    ax.axvspan(a, b, color=LGREY if i % 2 == 0 else "#F3F4F6", zorder=0, lw=0)
    ax.text((a + b) / 2, 16.3, f"{lab} (n = {n})", ha="center", va="center", fontsize=8.5, color=NAVY,
            fontweight="bold")
ax.bar(years, conf, width=0.62, color=BLUE, edgecolor=NAVY, linewidth=0.6, label="Conference or workshop",
       zorder=2)
ax.bar(years, jour, width=0.62, bottom=conf, color=LGREEN, edgecolor=GREEN, linewidth=0.6, hatch="////",
       label="Journal", zorder=2)
for y, c, j in zip(years, conf, jour):
    ax.text(y, c + j + 0.35, str(c + j), ha="center", va="bottom", fontsize=8.5)
ax.set_xticks(years)
ax.set_xlim(2015.5, 2026.5)
ax.set_ylim(0, 17.5)
ax.set_yticks(range(0, 16, 5))
ax.set_xlabel("Publication year")
ax.set_ylabel("Number of studies")
ax.legend(loc="upper left", bbox_to_anchor=(0.0, 0.88), frameon=False, fontsize=8, handlelength=1.6)
save(fig, "Fig4")

# ---------------------------------------------------------------- Fig 5
phases = [("D", "Design"), ("V", "Development\nand evolution"), ("O", "Operation")]
prins = [("C", "Coupling"), ("H", "Cohesion"), ("G", "Granularity")]
fig, ax = plt.subplots(figsize=(6.4, 3.7))
mx = max(o["phase_x_prin"].values())
for yi, (ph, phl) in enumerate(phases[::-1]):
    for xi, (p, pl) in enumerate(prins):
        n = o["phase_x_prin"][(ph, p)]
        if n:
            rad = 0.24 + 0.21 * (n / mx) ** 0.5
            ax.add_patch(Circle((xi, yi), rad, facecolor=LBLUE if p != "H" else LGREEN,
                                edgecolor=BLUE if p != "H" else GREEN, linewidth=1.0, zorder=2))
            ax.text(xi, yi, f"{n}\n({pct(n):.1f}%)", ha="center", va="center", fontsize=8, zorder=3,
                    linespacing=1.05)
        else:
            ax.add_patch(Circle((xi, yi), 0.11, facecolor="white", edgecolor=GREY, linewidth=0.9,
                                linestyle=(0, (2, 2)), zorder=2))
            ax.text(xi, yi, "0", ha="center", va="center", fontsize=8.5, color=GREY, zorder=3)
    ax.text(3.0, yi, f"{o['phase'][ph]} ({pct(o['phase'][ph]):.1f}%)", ha="center", va="center", fontsize=9,
            fontweight="bold", color=NAVY)
for xi, (p, pl) in enumerate(prins):
    ax.text(xi, -0.78, f"{o['prin'][p]} ({pct(o['prin'][p]):.1f}%)", ha="center", va="center", fontsize=9,
            fontweight="bold", color=NAVY)
ax.text(3.0, -0.78, f"n = {N}", ha="center", va="center", fontsize=9, color=GREY)
ax.text(3.0, 2.62, "Studies\nper phase", ha="center", va="center", fontsize=8.5, color=GREY, linespacing=1.0)
ax.text(-0.72, -0.78, "Studies per principle", ha="right", va="center", fontsize=8.5, color=GREY)
ax.set_xticks(range(3))
ax.set_xticklabels([pl for _, pl in prins])
ax.set_yticks(range(3))
ax.set_yticklabels([phl for _, phl in phases[::-1]])
ax.xaxis.tick_top()
ax.tick_params(length=0, pad=6)
for s in ax.spines.values():
    s.set_visible(False)
for g in (0.5, 1.5):
    ax.axhline(g, color=LGREY, lw=0.8, zorder=1, xmin=0.02, xmax=0.98)
    ax.axvline(g, color=LGREY, lw=0.8, zorder=1, ymin=0.16, ymax=0.98)
ax.axvline(2.5, color=GREY, lw=0.8, zorder=1, ymin=0.02, ymax=0.98)
ax.axhline(-0.5, color=GREY, lw=0.8, zorder=1, xmin=0.02, xmax=0.98)
ax.set_xlim(-0.6, 3.6)
ax.set_ylim(-1.05, 2.9)
ax.set_aspect("equal")
save(fig, "Fig5")

# ---------------------------------------------------------------- Fig 6
ACT = {"A1": "Service identification and decomposition", "A3": "Measurement and assessment",
       "A5": "Design guidance and decision support", "A4": "Evolution and degradation analysis",
       "A2": "Granularity sizing and adaptation", "A6": "Socio-technical analysis",
       "A7": "Runtime performance and energy evaluation"}
items = sorted(o["act"].items(), key=lambda kv: kv[1])
fig, ax = plt.subplots(figsize=(6.4, 2.7))
ys = range(len(items))
ax.barh(list(ys), [n for _, n in items], height=0.62, color=BLUE, edgecolor=NAVY, linewidth=0.6, zorder=2)
for y, (k, n) in zip(ys, items):
    ax.text(n + 0.4, y, f"{n} ({pct(n):.1f}%)", va="center", ha="left", fontsize=8.5)
ax.set_yticks(list(ys))
ax.set_yticklabels([ACT[k] for k, _ in items])
ax.set_xlabel("Number of studies")
ax.set_xlim(0, 31)
ax.xaxis.grid(True, color=LGREY, lw=0.7, zorder=0)
ax.set_axisbelow(True)
ax.tick_params(axis="y", length=0)
save(fig, "Fig6")

# ---------------------------------------------------------------- Fig 7
fig, ax = plt.subplots(figsize=(5.2, 3.5))
cen = {"C": (-0.62, 0.38), "H": (0.62, 0.38), "G": (0.0, -0.70)}
col = {"C": (BLUE, LBLUE), "H": (GREEN, LGREEN), "G": (ORANGE, "#FBE8D3")}
for p, (x, y) in cen.items():
    ax.add_patch(Circle((x, y), 1.0, facecolor=col[p][1], edgecolor=col[p][0], linewidth=1.3, alpha=0.55))
    ax.add_patch(Circle((x, y), 1.0, facecolor="none", edgecolor=col[p][0], linewidth=1.3))
po, pr, a3 = o["prin_only"], o["pair_only"], o["all3"]


def lab(x, y, n, bold=False):
    ax.text(x, y, f"{n}\n({pct(n):.1f}%)", ha="center", va="center", fontsize=9, linespacing=1.05,
            fontweight="bold" if bold else "normal")


lab(-1.08, 0.62, po["C"]); lab(1.08, 0.62, po["H"]); lab(0.0, -1.22, po["G"])
lab(0.0, 0.72, pr["CH"]); lab(-0.62, -0.38, pr["CG"]); lab(0.62, -0.38, pr["HG"])
lab(0.0, 0.02, a3, bold=True)
ax.text(-1.42, 1.38, f"Coupling (n = {o['prin']['C']})", ha="center", fontsize=9.5, fontweight="bold", color=BLUE)
ax.text(1.42, 1.38, f"Cohesion (n = {o['prin']['H']})", ha="center", fontsize=9.5, fontweight="bold",
        color=GREEN)
ax.text(0.0, -1.95, f"Granularity (n = {o['prin']['G']})", ha="center", fontsize=9.5, fontweight="bold",
        color=ORANGE)
ax.set_xlim(-2.35, 2.35)
ax.set_ylim(-2.1, 1.6)
ax.set_aspect("equal")
ax.axis("off")
save(fig, "Fig7")
print("figures written to", OUT)
