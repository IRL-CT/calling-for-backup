"""Response latency across Errors I-III (R1 comment 2: is the increase reliable?).
Uses coding_analysis/time_to_first_reaction.csv (the data behind the latency figure). Latency there is measured from the
ONSET of the robot's error utterance to the onset of the child's first coded reaction (gaze annotations excluded).
Outputs: results/latency_summary.csv, results/latency_tests.txt"""
import numpy as np, pandas as pd
from scipy import stats
from common import *

t = pd.read_csv(LATENCY); t = t[t.error.isin([1, 2, 3])]
g = t.groupby("error").time_to_reaction
summ = pd.DataFrame(dict(n=g.size(), median=g.median(), q1=g.quantile(.25), q3=g.quantile(.75), min=g.min(), max=g.max()))
summ["iqr"] = summ.q3 - summ.q1; summ.round(2).to_csv(os.path.join(OUT, "latency_summary.csv")); print(summ.round(2).to_string())
w = t.pivot_table(index="participant_id", columns="error", values="time_to_reaction"); cc = w.dropna()
fr = stats.friedmanchisquare(cc[1], cc[2], cc[3]); kendall_w = fr.statistic / (len(cc) * 2)
lines = [f"Friedman test, complete cases n = {len(cc)}: chi2(2) = {fr.statistic:.2f}, p = {fr.pvalue:.3f}, Kendall W = {kendall_w:.3f}"]
for a, b in [(1, 2), (2, 3), (1, 3)]:
    x = w[[a, b]].dropna(); r = stats.wilcoxon(x[a], x[b])
    lines.append(f"Wilcoxon Error {a} vs {b}: n = {len(x)}, W = {r.statistic:.1f}, p = {r.pvalue:.3f} (Bonferroni x3: {min(1, r.pvalue * 3):.3f}), median difference = {np.median(x[b] - x[a]):.2f} s")
groups = [t[t.error == e].time_to_reaction for e in (1, 2, 3)]
lines.append(f"Spread: Fligner-Killeen p = {stats.fligner(*groups).pvalue:.3f}; Brown-Forsythe p = {stats.levene(*groups, center='median').pvalue:.3f}")
# what the latency would be if measured from the END of the robot utterance (the definition in the previous manuscript)
codes = pd.read_csv(CODES); utt = error_utterances(codes)
m = t.merge(utt, on=["participant_id", "error"]); m["from_end"] = m.time_to_reaction - (m.utt_end - m.utt_start)
lines.append(f"Median duration of the robot error utterance: {np.median(m.utt_end - m.utt_start):.2f} s")
lines.append("If measured from the END of the utterance: medians " + ", ".join(f"{v:.2f}" for v in m.groupby('error').from_end.median())
             + f" s; negative values: {(m.from_end < 0).sum()} of {len(m)}")
open(os.path.join(OUT, "latency_tests.txt"), "w").write("\n".join(lines) + "\n"); print("\n".join(lines))
