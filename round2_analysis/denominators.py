"""Participant-level denominators and per-code counts for Errors I-III (R1, comment 2).
Outputs: results/denominators.csv, results/per_code_counts.csv, results/category_shares.csv"""
import pandas as pd
from common import *

codes = pd.read_csv(CODES); rx = pd.read_csv(REACTIONS)
rx["category"] = rx.subcode_readable.map(CODE2CAT)
assert rx.category.notna().all(), rx[rx.category.isna()].subcode_readable.unique()
annotated = sorted(rx.participant_id.unique(), key=pid_key)
utt = error_utterances(codes); utt = utt[utt.participant_id.isin(annotated)]
n_utt = utt.groupby("participant_id").size()
ep = error_episodes(codes); ep = ep[ep.participant_id.isin(annotated)]
book = rx[rx.category != "Auxiliary"]

rows = []
for e in (1, 2, 3):
    rows.append(dict(error=e,
                     children_experienced=int((n_utt >= e).sum()),
                     children_bounded_episode=int((ep.error == e).sum()),
                     children_with_coded_reaction=int(book[book.error == e].participant_id.nunique()),
                     occurrences_codebook=int((book.error == e).sum()),
                     occurrences_auxiliary=int(((rx.error == e) & (rx.category == "Auxiliary")).sum()),
                     occurrences_all=int((rx.error == e).sum())))
den = pd.DataFrame(rows); den.to_csv(os.path.join(OUT, "denominators.csv"), index=False)
print(f"annotated children: {len(annotated)}   total annotations: {len(rx)}   codebook: {len(book)}   auxiliary: {len(rx) - len(book)}")
print("error utterances per child:", n_utt.value_counts().sort_index().to_dict(),
      "| fewer than 3:", sorted(n_utt[n_utt < 3].index, key=pid_key), "| more than 3:", sorted(n_utt[n_utt > 3].index, key=pid_key))
print(den.to_string(index=False))

occ = rx.groupby(["category", "subcode_readable", "error"]).size().unstack(fill_value=0).reindex(columns=[1, 2, 3], fill_value=0)
chi = rx.groupby(["category", "subcode_readable", "error"]).participant_id.nunique().unstack(fill_value=0).reindex(columns=[1, 2, 3], fill_value=0)
ever = rx.groupby(["category", "subcode_readable"]).participant_id.nunique()
tab = occ.add_prefix("occ_E").join(chi.add_prefix("children_E")).join(ever.rename("children_any_error")).reset_index()
order = {c: i for i, c in enumerate([c for v in CATEGORIES.values() for c in v] + AUXILIARY)}
tab = tab.sort_values("subcode_readable", key=lambda s: s.map(order)).rename(columns={"subcode_readable": "code"})
tab.to_csv(os.path.join(OUT, "per_code_counts.csv"), index=False)
print(tab.to_string(index=False))

cat = book.groupby(["error", "category"]).size().unstack(fill_value=0)[list(CATEGORIES)]
share = (cat.div(cat.sum(axis=1), axis=0) * 100).round(1)
cat.join(share.add_suffix(" (%)")).to_csv(os.path.join(OUT, "category_shares.csv"))
print(cat.to_string()); print(share.to_string())
for label, sel in [("any disengagement code", CATEGORIES["Disengagement"]), ("looks for researcher", ["looks for researcher"]),
                   ("quitting", ["quitting"]), ("leaves room", ["leaves room"]), ("'please'", ["'please'"])]:
    x = rx[rx.subcode_readable.isin(sel)]
    print(f"children with {label}: {x.participant_id.nunique()} of {len(annotated)}; per error {x.groupby('error').participant_id.nunique().reindex([1,2,3], fill_value=0).tolist()}")
eng = pd.read_csv(ENGAGEMENT)
print("engagement classification (1 engages, 2 disengages, 4 disengages then engages, 5 mixed):")
for c in ["error_1", "error_2", "error_3"]: print("  ", c, "n =", int(eng[c].notna().sum()), eng[c].value_counts().sort_index().to_dict())
