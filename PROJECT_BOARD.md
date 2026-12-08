# TeenMentalHealthYRBS Project Board

Numbered tasks; add new ones at the end.

### Task 1 — Set up and plan

`DOING`. Environment pinned to PublicDataToolkit v0.5.0. The analysis plan is in `planning/plan.md`; one cold review is triaged in `planning/review_1.md`, and the plan has been revised.

- 2023 reproduces CDC's figures from pdt-yrbss (sadc-2023):

  | Measure | Here | CDC |
  |---|---|---|
  | Sadness | 39.7% | 39.7% |
  | Sadness, girls | 52.6% | 53% |
  | Sadness, boys | 27.7% | 28% |
  | Considered suicide | 20.4% | 20% |
  | Plan | 16.4% | 16% |
  | Attempt | 9.5% | 9% |
  | Poor mental health | 28.5% | 29% |

- 2015–2023 against CDC's published Table 56 (Youth Health in Focus 2025): 22 of 22 rows match exactly for all five measures, in rounded prevalence, 95% CI and unweighted N (`notebooks/reproduce.md`, ede3801). This checks the hand recodes, the denominators and the design-based intervals together.
- 2025 (preliminary, 2026-12-08), from orange's uncommitted sadc-2025 in the pdt-yrbss clone: matches CDC's Tables 46 and 47 exactly for all five measures, overall and by sex. Sadness is 33.29% (CDC: 33.3).
- G2 passes: sadc-2025's 1991–2023 estimates and Ns equal sadc-2023's.
- G1, from the records: the 2025 wording and options of the sadness and suicide items are unchanged, and they keep numbers Q26–Q29. Poor mental health moved from Q84 to Q81. The sex question is unchanged. What lies between the demographics and the mental-health block needs CDC's 2025 questionnaire.
- The analysis notebooks will be run on sadc-2025 once orange commits it.
- `yrbs/design.py` gives Taylor-linearized proportions and differences, with simulation tests.
- Issues filed: pdt-yrbss #1–#8 (`planning/issues.md`).
