"""Agreement between two codings of the same children (R1 comment 1, R3, both AEs).

    python round2_analysis/reliability_check.py --second path/to/second_coding.csv
    python round2_analysis/reliability_check.py --draw-sample 13        # writes reliability_sample.csv

--second : ELAN export of the second pass, same columns as coding_analysis/processed_codes.csv
           (participant_id, start, end, code_group, subcode), for the re-coded children only. The second pass may come from
           a second coder (inter-rater) or from the same coder working blind to the first pass (intra-rater).
Error episodes are taken from the robot-speech annotations of the first file, so both codings are compared on identical
windows. For every child x error episode and every code, a code is 'present' if at least one annotation with that code
overlaps the episode. Outputs: Cohen's kappa and percent agreement per code and per category; for response latency,
ICC(2,1) (two-way random, absolute agreement, single measures) and the median absolute difference."""
import argparse, numpy as np, pandas as pd
from common import *

def behaviour(codes):
    d = codes[codes.code_group.isin(BEHAVIOUR_GROUPS)].copy()
    d["code"] = d.subcode.map(CONVERSION).fillna(d.subcode); d["s"], d["e"] = d.start.map(t2s), d.end.map(t2s)
    return d

def presence(beh, episodes):
    rows = []
    for ep in episodes.itertuples():
        d = beh[(beh.participant_id == ep.participant_id) & (beh.s < ep.ep_end) & (beh.e > ep.ep_start)]
        row = dict(participant_id=ep.participant_id, error=ep.error)
        for cat, codes in CATEGORIES.items():
            for c in codes: row[c] = int((d.code == c).any())
            row["[" + cat + "]"] = int(d.code.isin(codes).any())
        d2 = beh[(beh.participant_id == ep.participant_id) & (~beh.code.isin(AUXILIARY)) & (beh.s >= ep.utt_start) & (beh.s < ep.ep_end)]
        row["latency"] = d2.s.min() - ep.utt_start if len(d2) else np.nan
        rows.append(row)
    return pd.DataFrame(rows).set_index(["participant_id", "error"])

def kappa(a, b):
    po = (a == b).mean(); pe = a.mean() * b.mean() + (1 - a.mean()) * (1 - b.mean())
    return np.nan if pe == 1 else (po - pe) / (1 - pe)

def icc21(x, y):
    m = np.column_stack([x, y]); n, k = m.shape; grand = m.mean()
    msr = k * ((m.mean(1) - grand) ** 2).sum() / (n - 1); msc = n * ((m.mean(0) - grand) ** 2).sum() / (k - 1)
    mse = ((m - m.mean(1, keepdims=True) - m.mean(0, keepdims=True) + grand) ** 2).sum() / ((n - 1) * (k - 1))
    return (msr - mse) / (msr + (k - 1) * mse + k * (msc - mse) / n)

ap = argparse.ArgumentParser(); ap.add_argument("--first", default=CODES); ap.add_argument("--second"); ap.add_argument("--draw-sample", type=int)
args = ap.parse_args(); first = pd.read_csv(args.first)
episodes = error_episodes(first).merge(error_utterances(first), on=["participant_id", "error"])
if args.draw_sample:
    annotated = sorted(pd.read_csv(REACTIONS).participant_id.unique(), key=pid_key)
    n_utt = error_utterances(first).groupby("participant_id").size().reindex(annotated)
    rng = np.random.default_rng(20261215); short = sorted(n_utt[n_utt < 3].index, key=pid_key); rest = [p for p in annotated if p not in short]
    pick = sorted(list(rng.choice(short, 2, replace=False)) + list(rng.choice(rest, args.draw_sample - 2, replace=False)), key=pid_key)
    pd.DataFrame(dict(participant_id=pick, robot_error_utterances=n_utt[pick].values)).to_csv(os.path.join(os.path.dirname(OUT), "reliability_sample.csv"), index=False)
    print(f"{len(pick)} of {len(annotated)} children ({len(pick) / len(annotated):.0%}):", ", ".join(pick)); raise SystemExit
second = pd.read_csv(args.second); kids = sorted(second.participant_id.unique(), key=pid_key)
ep = episodes[episodes.participant_id.isin(kids)]
A, B = presence(behaviour(first), ep), presence(behaviour(second), ep)
rows = []
for col in [c for c in A.columns if c != "latency"]:
    a, b = A[col].to_numpy(), B[col].to_numpy()
    rows.append(dict(code=col, present_first=int(a.sum()), present_second=int(b.sum()), agreement=(a == b).mean(), kappa=kappa(a, b)))
res = pd.DataFrame(rows); res.to_csv(os.path.join(OUT, "reliability_codes.csv"), index=False)
cats = res[res.code.str.startswith("[")]
print(f"{len(kids)} children, {len(ep)} error episodes re-coded"); print(res.round(2).to_string(index=False))
print(f"\nCategory level: kappa {cats.kappa.min():.2f} to {cats.kappa.max():.2f} (lowest: {cats.loc[cats.kappa.idxmin(), 'code']}); "
      f"agreement {cats.agreement.min():.0%} to {cats.agreement.max():.0%}")
both = pd.concat([A.latency.rename("a"), B.latency.rename("b")], axis=1).dropna()
print(f"Latency: n = {len(both)} episodes, ICC(2,1) = {icc21(both.a.to_numpy(), both.b.to_numpy()):.2f}, "
      f"median absolute difference = {np.median(np.abs(both.a - both.b)):.2f} s, within 0.5 s: {(np.abs(both.a - both.b) <= 0.5).mean():.0%}")
