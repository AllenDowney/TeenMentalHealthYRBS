# TeenMentalHealthYRBS Project Board

Numbered tasks; add new ones at the end.

### Task 1 — Set up and plan

`DONE`. Environment pinned to PublicDataToolkit v0.5.0. The plan is in `planning/plan.md`, reviewed cold and revised (`planning/review_1.md`). `yrbs/design.py` gives Taylor-linearized proportions and differences, with simulation tests. The reproduction and gates are in Task 2.

### Task 2 — Did teen mental health turn around?

`DOING`. Run on pdt-yrbss feb8b7f (sadc-2025, 1991–2025). Notebooks: `notebooks/reproduce.md`, `notebooks/trends.md`. Figures and T1: `figures/`.

Checks:
- All 27 rows of CDC's Table 56 (2015–2025, five measures) match in rounded prevalence, 95% CI and unweighted N. Sadness in 2025 is 33.29% (CDC: 33.3).
- G2 passes: sadc-2025's 1991–2023 estimates equal sadc-2023's (198 estimates, Ns identical).
- G1 (`planning/g1_questionnaire.md`): the outcomes' wording, options and recodes are unchanged. But 2025 adds a self-harm item (Q25), new to the national survey, directly before the sadness item. Poor mental health keeps its context and fell by a similar amount, so the drop isn't confined to items next to the new one.

Findings (2025 against 2023, percentage points, 95% CI):
- Sadness 39.7 → 33.3, −6.4 (−9.4, −3.5). Below 2019 (−3.4), still above 2015 (+3.4) and 2011 (+4.8).
- Considered suicide 20.4 → 14.5 (−6.0); a plan 16.4 → 12.5 (−3.9); an attempt 9.5 → 6.4 (−3.1); poor mental health 28.5 → 23.3 (−5.3). The suicide measures are back to about their 2011 levels; attempts are below it.
- By the reading rule set in the plan (a significant 2023–2025 drop, with 2021 > 2023 > 2025), every measure "turned around" overall and for girls. For boys, a plan shows no clear change, and poor mental health fell but not monotonically.
- Girls drive it: sadness 52.6 → 43.4 (−9.2), not different from 2019 but still 7.5 above 2011. Boys 27.7 → 23.9.
- The drop holds in every grade (exploratory).
- Nonresponse: 2025's overall response rate is 30.6%, the lowest yet. To erase the sadness drop, 2025's nonrespondents would have to be 9.3 points sadder than its respondents. When the rate fell from 57.5% to 35.4% (2021 to 2023), sadness barely moved.

Waiting on: the breakdown by sexual identity, if orange adds it to pdt-yrbss (2025 asks it as Q62). Issues: pdt-yrbss #1–#8, plus "load during a rebuild" for main (`planning/issues.md`).
