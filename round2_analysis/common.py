"""Shared definitions for the round-2 analyses of 'Calling for Backup'.
All scripts read the files already in the repository and are run from the repository root, e.g.
    python round2_analysis/denominators.py
"""
import os
import pandas as pd

REPO = os.environ.get("CFB_REPO", ".")
OUT = os.environ.get("CFB_OUT", os.path.join(os.path.dirname(os.path.abspath(__file__)), "results"))
os.makedirs(OUT, exist_ok=True)

CODES = os.path.join(REPO, "coding_analysis", "processed_codes.csv")            # raw ELAN export
REACTIONS = os.path.join(REPO, "coding_analysis", "reactions_between_errors.csv")  # curated file used for all figures
LATENCY = os.path.join(REPO, "coding_analysis", "time_to_first_reaction.csv")
ENGAGEMENT = os.path.join(REPO, "coding_analysis", "engagement_by_error_results.csv")
SURVEY = os.path.join(REPO, "survey_analysis", "answers_rounds.csv")

# Codebook categories exactly as in the Supplementary Material (Codebook table)
CATEGORIES = {
    "Reprompting": ["repeats prompt", "more specific/longer prompt", "swaps terms", "simpler prompt",
                    "makes new prompt", "'please'"],
    "Verbal tone & cadence": ["slower speech", "demanding tone", "interrogative tone", "filler words",
                              "assertive tone", "moves closer to robot"],
    "Emotional displays": ["amusement/humor", "frustration", "confusion"],
    "Disengagement": ["stands up", "leaves room", "quitting", "looks for researcher", "no prompt"],
}
AUXILIARY = ["looks at robot", "looks at PC", "changes position"]   # recorded for context, not analysed
CODE2CAT = {c: k for k, v in CATEGORIES.items() for c in v}
CODE2CAT.update({c: "Auxiliary" for c in AUXILIARY})

# raw ELAN labels -> readable labels (copied from coding_analysis/plot.ipynb)
CONVERSION = {
    "repeatprompt": "repeats prompt", "longerprompt": "more specific/longer prompt", "swappingterms": "swaps terms",
    "simplerprompt": "simpler prompt", "demanding": "demanding tone", "interrogative": "interrogative tone",
    "filler": "filler words", "humor": "amusement/humor", "slower": "slower speech", "assertive": "assertive tone",
    "noprompt": "no prompt", "prompt2researcher": "looks for researcher", "newprompt": "makes new prompt",
    "lookingatPC": "looks at PC", "moves": "changes position", "standups": "stands up", "standsup": "stands up",
    "leaveroom": "leaves room", "try2look2researcher": "looks for researcher", "look2researcher": "looks for researcher",
    "look2robot": "looks at robot", "movecloser2robot": "moves closer to robot", "pf": "'please'",
    "closer": "moves closer to robot", "lookingrobot": "looks at robot", "lookingatrobot": "looks at robot",
    "closerrobot": "moves closer to robot", "closer2robot": "moves closer to robot", "fillerprompt": "filler words",
}
BEHAVIOUR_GROUPS = ["childprompt", "childtone", "childprompttone", "childreaction2failure"]
ERROR_UTTERANCE = "8nounderstanding3x"
FINAL_UTTERANCE = "9callresearcher"


def t2s(t):
    h, m, s = str(t).split(":")
    return int(h) * 3600 + int(m) * 60 + float(s)


def pid_key(p):
    return int(str(p)[1:])


def error_utterances(codes):
    """One row per robot error utterance: participant, error number, start and end in seconds."""
    rows = []
    for p, d in codes.groupby("participant_id"):
        u = d[d.subcode.astype(str).str.contains("nounderstanding")].copy()
        u["s"], u["e"] = u.start.map(t2s), u.end.map(t2s)
        for i, (_, r) in enumerate(u.sort_values("s").iterrows(), 1):
            rows.append(dict(participant_id=p, error=i, utt_start=r.s, utt_end=r.e))
    return pd.DataFrame(rows)


def error_episodes(codes):
    """Bounded error episodes, as in plot.ipynb: end of error utterance k -> start of the next robot utterance."""
    rows = []
    for p, d in codes.groupby("participant_id"):
        d = d.copy(); d["s"], d["e"] = d.start.map(t2s), d.end.map(t2s)
        u = d[d.subcode == ERROR_UTTERANCE].sort_values("s"); fin = d[d.subcode == FINAL_UTTERANCE].sort_values("s")
        if len(u) >= 2: rows.append(dict(participant_id=p, error=1, ep_start=u.iloc[0].e, ep_end=u.iloc[1].s))
        if len(u) >= 3: rows.append(dict(participant_id=p, error=2, ep_start=u.iloc[1].e, ep_end=u.iloc[2].s))
        if len(u) >= 3 and len(fin) >= 1: rows.append(dict(participant_id=p, error=3, ep_start=u.iloc[2].e, ep_end=fin.iloc[0].s))
    return pd.DataFrame(rows)
