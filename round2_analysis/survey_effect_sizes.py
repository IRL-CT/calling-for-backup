"""Effect sizes and bootstrap confidence intervals for the robot-perception questionnaire (R1 comment 3, AE2).
Reproduces the Mann-Whitney / Wilcoxon results of the Supplementary Material and adds rank-biserial correlations with
95% percentile bootstrap CIs. Outputs: results/survey_between_conditions.csv, results/survey_pre_post.csv, results/survey_descriptives.csv"""
import numpy as np, pandas as pd
from scipy import stats
from common import *

SEED, B = 20261215, 10000
rng = np.random.default_rng(SEED)
Q = ["Q1", "Q2", "Q3", "Q4", "Q5"]
NAMES = ["Willingness to interact", "Competence", "Trust", "Social acceptance", "Likeability"]
df = pd.read_csv(SURVEY)
pre = df[df["round"] == 1].set_index("participant"); post = df[df["round"] == 2].set_index("participant").loc[pre.index]
d = post[Q] - pre[Q]; cond = pre.condition          # 'error' = Interruption, 'control' = Control

def cronbach(x):
    k = x.shape[1]; return k / (k - 1) * (1 - x.var(ddof=1).sum() / x.sum(axis=1).var(ddof=1))

def rb_independent(x, y):      # >0: larger pre-post change in x (Interruption)
    return 2 * stats.mannwhitneyu(x, y, alternative="two-sided").statistic / (len(x) * len(y)) - 1

def rb_paired(v):              # matched-pairs rank-biserial; >0: ratings went up
    v = v[v != 0]
    if len(v) == 0: return 0.0
    r = stats.rankdata(np.abs(v)); return (r[v > 0].sum() - r[v < 0].sum()) / r.sum()

def boot(fn, *arrays):
    est = [fn(*[a[rng.integers(0, len(a), len(a))] for a in arrays]) for _ in range(B)]
    return np.percentile(est, [2.5, 97.5])

print(f"n = {len(pre)}; Interruption {int((cond == 'error').sum())}, Control {int((cond == 'control').sum())}")
print(f"Cronbach alpha pre {cronbach(pre[Q]):.3f}, post {cronbach(post[Q]):.3f}")
rows = []
for q, name in zip(Q, NAMES):
    x, y = d[q][cond == "error"].to_numpy(float), d[q][cond == "control"].to_numpy(float)
    mw = stats.mannwhitneyu(x, y, alternative="two-sided"); lo, hi = boot(rb_independent, x, y)
    rows.append(dict(dimension=name, n_interruption=len(x), n_control=len(y), U=mw.statistic, p=mw.pvalue,
                     p_bonferroni=min(1, mw.pvalue * 5), r_rb=rb_independent(x, y), ci_low=lo, ci_high=hi))
between = pd.DataFrame(rows); between.to_csv(os.path.join(OUT, "survey_between_conditions.csv"), index=False)
print(between.round(3).to_string(index=False))
rows = []
for q, name in zip(Q, NAMES):
    v = d[q].to_numpy(float); w = stats.wilcoxon(v); lo, hi = boot(rb_paired, v)
    mlo, mhi = np.percentile([v[rng.integers(0, len(v), len(v))].mean() for _ in range(B)], [2.5, 97.5])
    rows.append(dict(dimension=name, n=len(v), n_changed=int((v != 0).sum()), mean_diff=v.mean(), mean_ci_low=mlo, mean_ci_high=mhi,
                     W=w.statistic, p=w.pvalue, p_bonferroni=min(1, w.pvalue * 5), r_rb=rb_paired(v), ci_low=lo, ci_high=hi))
prepost = pd.DataFrame(rows); prepost.to_csv(os.path.join(OUT, "survey_pre_post.csv"), index=False)
print(prepost.round(3).to_string(index=False))
desc = pd.DataFrame(dict(dimension=NAMES, mean_pre=pre[Q].mean().values, mean_post=post[Q].mean().values,
                         share_max_pre=(pre[Q] == 5).mean().values, share_max_post=(post[Q] == 5).mean().values,
                         n_unchanged=(d == 0).sum().values))
desc.to_csv(os.path.join(OUT, "survey_descriptives.csv"), index=False); print(desc.round(3).to_string(index=False))
