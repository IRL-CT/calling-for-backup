# Calling for Backup: Design Insights from Children Navigating Successive Robot Communication Failures

[Maria Teresa Parreira](https://www.mariateresaparreira.com/)* ¹ · [Isabel Neto](https://isabelcaniconeto.github.io/site/)* ² · [Filipa Rocha](https://web.tecnico.ulisboa.pt/filipa.rocha/)²³ · [Wendy Ju](https://www.wendyju.com/)¹

¹Cornell University · ²Lasige, Faculdade de Ciências · ³ITI/LarSys, Universidade de Lisboa

*Equal contribution

**Project website:** https://irl-ct.github.io/calling-for-backup/

---

## Overview

How do children perceive and react to repeated robot error?

We reproduce the successive robot failure paradigm of Liu et al. (2025) with children (*N* = 59, ages 8–10). A teleoperated robot fails to understand the child's request to "call the researcher" three times in a row (*performance error*). Before that, half of the children are also interrupted by the robot while answering its questions (*social error*). Children rate the robot before and after the interaction, and their reactions to the three failures are video-recorded and annotated.

This is a short, descriptive study. The comparison with adults is **qualitative**: it sets our observations next to the adult patterns reported in the original study, which differed in setting (school vs. lab), task and procedure. It is not a controlled age comparison, and the design insights below are preliminary.

## Study at a glance

| | |
|---|---|
| Participants | 59 children aged 8–10 (32 boys, 27 girls), recruited through a local school network |
| Design | Between-subjects for the social error: *Interruption* (n = 30) vs. *Control* (n = 29). All children experienced the successive performance errors |
| Robot | "Simon", a NodBot (2-axis head, Bluetooth speaker), teleoperated (Wizard-of-Oz) |
| Session | About 7 minutes; the error sequence itself lasted 36.3 ± 16.1 s |
| Measures | Five-item robot perception questionnaire (5-point), before and after; video annotation of reactions with the codebook of Liu et al. |
| Analysed samples | Questionnaire: n = 52. Social error: n = 53. Reaction annotation: n = 50 (46 of whom experienced a third error) |

Protocol: (1) introduction to the robot, (2) six short videos, (3) pre-interaction questionnaire, (4) question-and-answer phase with or without interruption, (5) three successive failures to understand "call the researcher", (6) post-interaction questionnaire, (7) debriefing, in which the deception was explained.

## What we observed

### Robot perception

- We found **no evidence that the errors changed children's ratings** of the robot. Ratings did not differ between the *Interruption* and *Control* conditions (Mann-Whitney U, uncorrected *p* ≥ 0.095 on all five items) or between pre and post (Wilcoxon signed-rank, uncorrected *p* ≥ 0.405).
- This null result is weak evidence of "no effect". Ratings were near the top of the scale before the interaction (item means 4.46–4.69 out of 5; 54–77% of children chose the maximum), and 42 or 43 of the 52 children gave the same rating before and after on each item. The confidence intervals are compatible with no effect but cannot exclude a small-to-moderate one.
- There was no error-free control for the performance errors, so the pre–post comparison cannot separate the effect of the errors from the effect of the interaction as a whole.

### Social error (interruption)

- In the *Interruption* condition, 21 of 25 children went on to answer the robot's new question, 2 kept answering the previous one and 2 did not engage.
- This describes behavior only. It does not tell us whether children noticed the interruption or considered it inappropriate: task compliance or uncertainty about how to talk to a robot would look the same.

### Reactions to successive performance errors

Counts are coded occurrences from a single annotator. Codes are non-exclusive, and the three errors rest on different numbers of children (49, 45 and 44 with at least one coded reaction).

- **Reprompting and tone.** Children repeated, simplified or lengthened their prompts and changed tone or cadence (slower, demanding, interrogative). These two categories made up 74%, 44% and 58% of coded reactions after Errors I, II and III. Seven of 50 children switched to polite forms ("please").
- **Emotional displays.** Confusion was most frequent after Error I (11 children, then 8 and 6). Frustration was not coded after Error I and was coded for 6 children after Error II and 12 after Error III. Amusement stayed low (3–4 children per error).
- **Disengagement.** 32 of 50 children showed at least one disengagement code. It was most frequent after the *second* error (13%, 39% and 22% of coded reactions) and receded after the third. Five children were coded as quitting the interaction and four left the room.
- **"Calling for backup".** 17 of 50 children looked for or called the researcher at least once.
- **Engagement trajectories.** The most common sequences across Errors I → II → III were engage → engage → engage (n = 15), engage → disengage → engage (n = 5) and engage → disengage → disengage (n = 4).
- **Response latency.** Median latency rose modestly (2.37 s, 2.70 s, 3.05 s), but the difference between errors was not statistically reliable (Friedman χ²(2) = 3.19, *p* = 0.20). We treat it as a descriptive trend.

### Relation to the adult study

Set against the adult patterns reported by Liu et al. (2025):

- **Also reported for adults:** prompt and tone adaptation, confusion giving way to frustration, and some participants abandoning the interaction by the third error.
- **More prominent or not reported for adults:** disengagement from the first error onwards, moving between disengagement and re-engagement, shifting to polite requests, and looking for or calling an adult.

These differences may reflect development, but they may equally reflect the situation: the children were at school, and the goal of the task was to get the researcher to come back. A study that varies age directly would be needed to tell these apart.

## Preliminary design insights

These are hypothesis-generating and should be validated in longer-term child-robot interaction studies before they inform system design.

| Observed behavior | Possible explanation | Design insight |
|---|---|---|
| No detectable change in children's ratings of the robot after successive errors | Children may have more flexible conversational expectations of robots | **Design for error tolerance.** Manage errors gracefully; minor, non-critical errors may not need an immediate, elaborate apology |
| A third of the children (17 of 50) looked for or called the researcher | Children may expect adults to step in when a tool fails | **Facilitate external help-seeking.** Treat requests for human help, verbal or non-verbal, as a valid strategy and support handing over to a person |
| Children repeated, specified and eventually asked politely | Children may apply familiar conversational repair strategies to robots | **Support layered conversational repair.** Consider reformulation, changes in tone or cadence and politeness markers as possible signals of escalating need |
| Some children disengaged and then re-engaged | Brief disengagement may be part of problem-solving rather than abandonment | **Tolerate brief pauses.** Avoid immediately intrusive re-engagement; the appropriate waiting window needs empirical study |
| Latencies tended to be longer and more variable after later errors (descriptive trend) | Longer latency could reflect processing, uncertainty, frustration, disengagement or looking for help | **Explore timing as a candidate failure signal**, together with other cues |

## Limitations

- Two specific errors (an interruption; a failure to understand a spoken command), one robot embodiment, one school context, a narrow age range and a culturally homogeneous sample.
- Very short exposure: the error sequence lasted about 36 seconds on average.
- All videos were annotated by a single coder. Codes were discussed with a second researcher, but inter-rater reliability could not be computed because the videos could not be shared across sites.
- The behavioral frequencies are descriptive; differences between errors were not tested for the coded behaviors.
- Perception was measured with a short questionnaire that showed a ceiling effect, and there was no error-free baseline.

## Repository structure

```
.
├── coding_analysis/          # Behavioral annotation data and analysis
│   ├── processed_codes.csv           # One row per annotation exported from ELAN
│   ├── reactions_between_errors.csv  # Annotations assigned to each error episode
│   ├── *.csv                         # Derived tables (latencies, engagement, durations)
│   ├── coding_analysis.ipynb, plot.ipynb
│   ├── fuse_coding.py, extract_reaction_times.py
│   └── plots/                        # Generated figures
├── survey_analysis/          # Robot perception questionnaire
│   ├── answers_rounds.csv            # Pre/post ratings per participant
│   └── survey_analysis.ipynb
├── round2_analysis/          # Scripts and outputs for the counts, effect sizes, latency tests and figures in the current manuscript
├── data_processing/          # Face-blurring script used for the video frames
├── stimulus_videos/          # Information on the stimulus videos
├── submission/               # Manuscript and supplementary material (earlier version)
└── docs/                     # Project website
```

Raw video cannot be shared: it is identifiable footage of children collected under GDPR.

## Materials

- **Paper (earlier version):** [submission/manuscript_calling4backup.pdf](submission/manuscript_calling4backup.pdf)
- **Supplementary material (earlier version):** [submission/supp_material_calling4backup.pdf](submission/supp_material_calling4backup.pdf)
- **Video figure:** [docs/figures/badchild_videofigure.mp4](docs/figures/badchild_videofigure.mp4)

The manuscript is under revision. Where the PDFs here and this README differ, the README reflects the current version.

## Citation

```bibtex
@unpublished{parreira2026calling,
  title  = {Calling for Backup: Design Insights from Children Navigating Successive Robot Communication Failures},
  author = {Parreira, Maria Teresa and Neto, Isabel and Rocha, Filipa and Ju, Wendy},
  note   = {Manuscript under review},
  year   = {2026}
}
```

## Related work

This study reproduces the successive robot failure paradigm from:

- Liu, S., Parreira, M. T., & Ju, W. (2025). "I'm Done": Describing Human Reactions to Successive Robot Failure. *HRI 2025*.

## Contact

- **Maria Teresa Parreira:** mb2554@cornell.edu
- **Isabel Neto:** aineto@fc.ul.pt

---

Data collected under Cornell University IRB exempt protocol #IRB0010006. Code is released under the MIT License (see [LICENSE](LICENSE)).
