"""Redraws the five data figures with colour-blind-safe, clearly distinct colours plus hatching and value labels
(R1 comment 5; R3 on Figs. 5, 6 and 9). Same data as the original figures: coding_analysis/reactions_between_errors.csv,
engagement_by_error_results.csv and time_to_first_reaction.csv. Outputs PDF + PNG into results/figures_v2/."""
import numpy as np, pandas as pd, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from common import *

FIG = os.path.join(OUT, "figures_v2"); os.makedirs(FIG, exist_ok=True)
INK, MUTED, GRID = "#191919", "#666666", "#e6e6e6"
SERIES = ["#257de0", "#f47230", "#00b894", "#f2a600", "#ee7fac"]        # fixed order, validated for adjacent marks
HATCH = ["", "////", "....", "xxxx", "\\\\\\\\"]
CAT_COLOR = {"Reprompting": "#257de0", "Verbal tone & cadence": "#008a17", "Emotional displays": "#ec4647", "Disengagement": "#6a4ce2"}
CAT_HATCH = {"Reprompting": "", "Verbal tone & cadence": "////", "Emotional displays": "", "Disengagement": "...."}
ERR = ["Error I", "Error II", "Error III"]
plt.rcParams.update({"font.family": "serif", "font.size": 12, "axes.edgecolor": MUTED, "axes.labelcolor": INK, "text.color": INK,
                     "xtick.color": INK, "ytick.color": MUTED, "hatch.linewidth": 0.7, "pdf.fonttype": 42, "axes.spines.top": False,
                     "axes.spines.right": False, "legend.frameon": False})

def save(fig, name):
    fig.savefig(os.path.join(FIG, name + ".pdf"), bbox_inches="tight"); fig.savefig(os.path.join(FIG, name + ".png"), dpi=200, bbox_inches="tight"); plt.close(fig)

def grouped(table, ylabel, name, ncol):
    """table: rows = series (in display order), columns = errors 1..3"""
    k = len(table); width = 0.8 / k; x = np.arange(3)
    fig, ax = plt.subplots(figsize=(5.4, 3.5))
    for i, (label, row) in enumerate(table.iterrows()):
        pos = x - 0.4 + width * (i + 0.5)
        ax.bar(pos, row.values, width * 0.92, color=SERIES[i], hatch=HATCH[i], edgecolor="white", linewidth=0.8, label=label, zorder=3)
        for xx, v in zip(pos, row.values):
            ax.text(xx, v + table.values.max() * 0.015, str(int(v)), ha="center", va="bottom", fontsize=10, color=INK)
    ax.set_xticks(x); ax.set_xticklabels(ERR); ax.set_ylabel(ylabel); ax.set_ylim(0, table.values.max() * 1.12)
    ax.yaxis.grid(True, color=GRID, zorder=0); ax.set_axisbelow(True); ax.tick_params(length=0)
    ax.legend(loc="upper center", bbox_to_anchor=(0.5, -0.12), ncol=ncol, fontsize=10.5, handlelength=1.6, columnspacing=1.2, handletextpad=0.5)
    save(fig, name)

rx = pd.read_csv(REACTIONS); rx["category"] = rx.subcode_readable.map(CODE2CAT)
count = lambda codes: (rx[rx.subcode_readable.isin(codes)].groupby(["subcode_readable", "error"]).size().unstack(fill_value=0)
                       .reindex(index=codes, columns=[1, 2, 3], fill_value=0))

# Fig. 5: share of coded reactions per codebook category
book = rx[rx.category != "Auxiliary"]
cat = book.groupby(["error", "category"]).size().unstack(fill_value=0)[list(CAT_COLOR)]
share = cat.div(cat.sum(axis=1), axis=0) * 100
fig, ax = plt.subplots(figsize=(5.4, 4.0)); bottom = np.zeros(3)
for c in CAT_COLOR:
    ax.bar(range(3), share[c].values, 0.62, bottom=bottom, color=CAT_COLOR[c], hatch=CAT_HATCH[c], edgecolor="white", linewidth=1.5, label=c, zorder=3)
    for i in range(3):
        ax.text(i, bottom[i] + share[c].values[i] / 2, f"{int(cat[c].values[i])} ({int(share[c].values[i] + 0.5)}%)", ha="center", va="center", fontsize=10,
                color="white", fontweight="bold", bbox=dict(boxstyle="round,pad=0.15", facecolor=CAT_COLOR[c], edgecolor="none"), zorder=4)
    bottom += share[c].values
n_child = book.groupby("error").participant_id.nunique()
ax.set_xticks(range(3)); ax.set_xticklabels([f"{e}\n{int(cat.loc[k].sum())} occurrences\n{int(n_child[k])} children" for e, k in zip(ERR, (1, 2, 3))], fontsize=10.5)
ax.set_ylabel("Share of coded reactions (%)"); ax.set_ylim(0, 100); ax.tick_params(length=0); ax.set_xlim(-0.55, 2.55)
h, l = ax.get_legend_handles_labels(); ax.legend(h[::-1], l[::-1], loc="center left", bbox_to_anchor=(1.0, 0.5), fontsize=10.5, handlelength=1.6)
save(fig, "percentage_annotations_stacked_v2")

# Fig. 6: emotional displays; Fig. 9: disengagement codes (coded occurrences)
grouped(count(["confusion", "frustration", "amusement/humor"]), "Coded occurrences", "emotional_reactions_annotations_histogram_v2", 3)
grouped(count(["no prompt", "looks for researcher", "quitting", "leaves room", "stands up"]), "Coded occurrences", "disengagement_annotations_histogram_v2", 3)

# Fig. 8: engagement pattern per child and error
eng = pd.read_csv(ENGAGEMENT); labels = {1: "Engages with robot", 2: "Disengages from robot", 4: "Disengages then engages", 5: "Mixed engagement"}
tab = pd.DataFrame({e: eng[f"error_{e}"].value_counts() for e in (1, 2, 3)}).reindex(labels).fillna(0).astype(int); tab.index = list(labels.values())
grouped(tab, "Number of children", "engagement_types_by_error_v2", 2)

# Fig. 7: response latency (one neutral colour: the three boxes are the same measure)
t = pd.read_csv(LATENCY); t = t[t.error.isin([1, 2, 3])]; data = [t[t.error == e].time_to_reaction.values for e in (1, 2, 3)]
fig, ax = plt.subplots(figsize=(5.4, 3.5)); rng = np.random.default_rng(1)
ax.boxplot(data, positions=range(3), widths=0.5, patch_artist=True, showfliers=False, zorder=3, boxprops=dict(facecolor="#d9e6f7", edgecolor=INK, linewidth=1),
           medianprops=dict(color=INK, linewidth=2), whiskerprops=dict(color=INK, linewidth=1), capprops=dict(color=INK, linewidth=1))
for i, v in enumerate(data):
    ax.scatter(i + rng.uniform(-0.16, 0.16, len(v)), v, s=14, color="#257de0", alpha=0.55, edgecolor="white", linewidth=0.4, zorder=4)
    ax.text(i, 17.4, f"n = {len(v)}\nmedian {np.median(v):.2f} s", ha="center", va="top", fontsize=10, color=INK)
ax.set_xticks(range(3)); ax.set_xticklabels(ERR); ax.set_ylabel("Response latency (s)"); ax.set_ylim(0, 17.6); ax.set_yticks(range(0, 15, 2))
ax.yaxis.grid(True, color=GRID, zorder=0); ax.set_axisbelow(True); ax.tick_params(length=0)
save(fig, "reaction_times_by_error_boxplot_all_v2")
print("figures written to", FIG)
