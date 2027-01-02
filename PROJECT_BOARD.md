# TeenMentalHealthYRBS Project Board

Numbered tasks; add new ones at the end.

### Task 1 — Set up and plan

`DONE`. Environment pinned to PublicDataToolkit v0.5.0. The plan is in `planning/plan.md`, reviewed cold and revised (`planning/review_1.md`). `yrbs/design.py` gives Taylor-linearized proportions and differences, with simulation tests. The reproduction and gates are in Task 2.

### Task 2 — Did teen mental health turn around?

`DONE`. Run on pdt-yrbss 4edba86 (sadc-2025, 1991–2025, with the #2 items added locally by orange). Notebooks: `notebooks/reproduce.md`, `notebooks/trends.md`. Figures and T1: `figures/`.

Checks:
- All 33 rows of CDC's Table 56 (2015–2025, six measures, including injury from an attempt) match in rounded prevalence, 95% CI and unweighted N. Sadness in 2025 is 33.29% (CDC: 33.3).
- G2 passes: sadc-2025's 1991–2023 estimates equal sadc-2023's (249 estimates, Ns identical).
- G1 (`planning/g1_questionnaire.md`): the outcomes' wording, options and recodes are unchanged. But 2025 adds a self-harm item (Q25), new to the national survey, directly before the sadness item. Poor mental health keeps its context and fell by a similar amount, so the drop isn't confined to items next to the new one.

Findings (2025 against 2023, percentage points, 95% CI):
- Sadness 39.7 → 33.3, −6.4 (−9.4, −3.5). Below 2019 (−3.4), still above 2015 (+3.4) and 2011 (+4.8).
- Considered suicide 20.4 → 14.5 (−6.0); a plan 16.4 → 12.5 (−3.9); an attempt 9.5 → 6.4 (−3.1); poor mental health 28.5 → 23.3 (−5.3). The suicide measures are back to about their 2011 levels; attempts are below it.
- By the reading rule set in the plan (a significant 2023–2025 drop, with 2021 > 2023 > 2025), every measure "turned around" overall and for girls. For boys, a plan shows no clear change, and poor mental health fell but not monotonically.
- Girls drive it: sadness 52.6 → 43.4 (−9.2), not different from 2019 but still 7.5 above 2011. Boys 27.7 → 23.9.
- The drop holds in every grade (exploratory).
- Nonresponse: 2025's overall response rate is 30.6%, the lowest yet. To erase the sadness drop, 2025's nonrespondents would have to be 9.3 points sadder than its respondents. When the rate fell from 57.5% to 35.4% (2021 to 2023), sadness barely moved.

By sexual identity (2021 on; CDC's grouping, checked: 10 of 10 published 2021 and 2023 figures match):
- Both groups fell. Sadness: LGBQ+ 65.7 → 56.9 (−8.8), heterosexual 31.4 → 27.6 (−3.7). Considered suicide: LGBQ+ 41.0 → 30.5 (−10.5). LGBQ+ students still report sadness at about twice the heterosexual rate.
- The mix changed: the weighted LGBQ+ share fell from 24.8% to 19.9% (p = 0.001). That accounts for about 1.4 of the 6.4-point drop in sadness; 5.0 is within groups. Whether the share fell because fewer students identify as LGBQ+ or because of who responded, the data can't say.
- Transgender identity is left out: in 2025 only 3,370 of 10,710 students answered, and in 41 of 55 PSUs no one did, so the item was apparently not given in many schools. 2023's answers are blank in sadc-2025.
- Figure: `figures/f4_identity.png`; changes: `figures/t3_identity_changes.csv`.

Issues: pdt-yrbss #1–#8, plus "load during a rebuild" for main (`planning/issues.md`).

### Task 3 — Move to the single-year data, and extend the comparison by sexual identity to 2015

`DONE` (2027-01-01). Now on pdt-yrbss `data-2027-01-01.1` (CDC's single-year national files, one release per survey) with PublicDataToolkit v0.8.2; before, `data-2026-12-08.1` (the combined file) with v0.6.0.

- Before and after: 303 estimates (by year, by sex, and by identity from 2021) agree to within 0.00003 points, with the same Ns. All 33 rows of CDC's Table 56 and all 10 published identity figures still match.
- Sexual identity now covers 2015–2019. Sadness, 2015 to 2019: heterosexual 26.4 → 32.2; LGBQ+ 56.5 → 60.9 (p = 0.14). The LGBQ+ share was 11.2, 14.6 and 15.6%.
- CDC added answer options in 2021, and the LGBQ+ share went from 15.6% to 24.5% that year. `figures/f4_identity.png` has no line from 2019 to 2021, and the post doesn't compare across the change.
- The transgender check reads 2025 from the combined file (`sadc-2025` in the same data release), because CDC's single-year file leaves the question out. `data-2027-01-01` had no grade or sex beside those answers; reported to main and fixed in `data-2027-01-01.1`.
- The post and the trends notebook now give 2023 estimates for transgender students (sadness 71.0% against 37.7% for students who aren't; considered suicide 53.8 against 17.9; an attempt 25.7 against 8.1). There's no comparison with 2025, for the reason in Task 2.
