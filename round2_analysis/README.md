# Supplementary analyses

Scripts that produce the participant counts, effect sizes, latency statistics and redrawn figures reported in the
current version of the manuscript. They read only files that are already in this repository (`coding_analysis/`,
`survey_analysis/`). Run them from the repository root:

    python round2_analysis/denominators.py          # children and coded occurrences per error; per-code counts
    python round2_analysis/survey_effect_sizes.py   # effect sizes and 95% bootstrap CIs for the questionnaire
    python round2_analysis/latency_analysis.py      # latency summary and Friedman test
    python round2_analysis/make_figures.py          # redrawn figures (results/figures_v2/)

Requirements: pandas, numpy, scipy, matplotlib. Outputs go to `round2_analysis/results/`; the files there are the ones
the manuscript tables and figures were generated from. The bootstrap is seeded, so the confidence intervals reproduce
exactly.

| Script | What it produces | Output |
|---|---|---|
| `denominators.py` | Number of children and of coded occurrences behind each error; category shares; per-code counts | `denominators.csv`, `category_shares.csv`, `per_code_counts.csv` |
| `survey_effect_sizes.py` | Questionnaire descriptives, between-condition and pre-post effect sizes with confidence intervals | `survey_descriptives.csv`, `survey_between_conditions.csv`, `survey_pre_post.csv` |
| `latency_analysis.py` | Response latency per error and the test of the difference between errors | `latency_summary.csv`, `latency_tests.txt` |
| `make_figures.py` | The behavioral figures of the paper | `figures_v2/` |
| `common.py` | Shared paths, codebook categories and episode definitions | |

## Notes on the data

- **Curated annotation file.** All counts and figures use `coding_analysis/reactions_between_errors.csv` (402
  annotations). `reactions_between_errors_noncurated.csv` (425 annotations) is the version before curation.
- **Latency definition.** Response latency is measured from the onset of the robot's error utterance to the onset of
  the child's first coded reaction.
- **Sessions that ended early.** An error episode is bounded by the robot's next utterance. For the four sessions that
  ended after the second error (P8, P27, P47, P59), the last episode is not bounded, so reactions after that final
  error are not included in the per-error counts. Two children (P2, P5) heard the error utterance four times.

## Coding reliability

All videos were annotated by a single coder, so no inter-rater statistic is reported. `reliability_check.py` is a
helper for computing agreement (Cohen's kappa per category, agreement on latency) if a second coding of a subset
becomes available, and `reliability_sample.csv` is a seeded random sample of 13 children drawn for that purpose. Neither
is used for any result in the paper.
