# Plan: did teen mental health turn around?

Task 1 on [`PROJECT_BOARD.md`](../PROJECT_BOARD.md). Written 2026-12-08, before the 2025 data are in pdt-yrbss. Revised after review; see [`review_1.md`](review_1.md).

## The question

For about ten years, US high school students said more and more often that they felt persistently sad or hopeless. The share rose from 26–29% in 1999–2011 to 42% in 2021. CDC's 2025 survey says it fell to 33%. Is that the turnaround it looks like?

The post would answer four things:

1. Is the 2023–2025 drop real? That means bigger than sampling error, with the survey design accounted for.
2. Is it broad? Does it hold for girls and boys, and across related measures (considering suicide, a plan, an attempt, poor mental health)? Or is it one item?
3. How far back does it go? Is 2025 back to 2015, to 2019, or only below the 2021 peak?
4. What could make it look better than it is? Response rates, changes to questions, and a peak that may have been partly a pandemic effect.

What the post won't claim: why it changed. YRBS is cross-sectional and descriptive (CDC says so too). Phones and social media can be mentioned only as context. The data can show timing, not cause.

## Reproduce CDC first

CDC's press release ([link](https://www.cdc.gov/media/releases/2026/cdc-data-show-encouraging-progress-in-youth-health.html)) gives three national figures for 2023 → 2025: persistent sadness or hopelessness 40% → 33% (39.7 → 33.3), poor mental health 29% → 23%, and seriously considering suicide 20% → 14%.

Already reproduced for 2023 from pdt-yrbss (sadc-2023, commit 6a32163), weighted:

| Measure | Loaded | CDC 2023 |
|---|---|---|
| Sad or hopeless (`qn26`) | 39.7% | 39.7% |
| Sad or hopeless, female / male | 52.6% / 27.7% | 53% / 28% |
| Considered suicide (`qn27`) | 20.4% | 20% |
| Poor mental health, most of the time or always (`q84` 4–5) | 28.5% | 29% |
| Made a plan (`q28` = 1) | 16.4% | 16% |
| Attempted, one or more times (`q29` ≥ 2) | 9.5% | 9% |

2025 waits for sadc-2025, which orange is adding. The first notebook checks the 2025 figures against the press release, with CDC's intervals where they're published.

## Estimates and figures

| # | Estimate | Figure |
|---|---|---|
| E1 | Prevalence by year and sex for each measure below, with 95% design-based intervals: 1999–2025 for sadness; 1991–2025 for considering suicide, a plan and an attempt; 2021–2025 for poor mental health | F1: sadness by sex, 1999–2025, with intervals (the headline figure). F2: the four suicide-related measures, small multiples by sex |
| E2 | 2023 → 2025 change, overall and by sex, with an interval and CDC's design-adjusted t test | T1: a table of changes for every measure |
| E3 | 2025 against reference years: 2019 (before the pandemic), 2015, and the 1999–2011 average | T1, extra columns; F1 shades the reference band |
| E4 | Whether the drop is spread across the distribution: poor mental health by its five categories, and attempts by count | F3: stacked shares of `q84`, 2021–2025, by sex |
| E5 | Sensitivity: the same changes holding constant grade and race/ethnicity (below) | a line in T1 |
| E6 | By grade, overall and by sex: does the drop hold in every grade, or is it in one cohort? The 2025 9th graders were in 5th grade in spring 2021 | F4, if it says something |

Subgroups by sexual identity would matter (CDC reports large differences), but the slice doesn't have them (pdt-yrbss #2). Race/ethnicity is used as an adjustment, not as a breakdown. The 2025 change to the race question would make a breakdown by race hard to compare with earlier years.

## Variables

Names from `agent/index.md` (sadc-2023). In sadc-2025 the question numbers will shift; `load` maps them by the lineages.

| Need | Name | Years | Note |
|---|---|---|---|
| Sad or hopeless | `qn26` (CDC's recode of `q26`) | 1999– | |
| Considered suicide | `qn27` (of `q27`) | 1991– | |
| Made a plan | `q28`, yes/no | 1991– | no `qn28` in the slice; recode 1 → yes (pdt-yrbss #1) |
| Attempted | `q29`, count of attempts in 5 bands | 1991– | no `qn29`; CDC's recode is "1 or more times", so `q29` ≥ 2 |
| Poor mental health | `q84`, 5 levels | 2021– | CDC: "most of the time or always" (4–5); no `qn` recode in the slice |
| Sex | `sex` | 1991– | the 2025 sex question needs checking (Risks) |
| Grade, age, race | `grade`, `age`, `race4` | 1991– | adjustment and subgroups |
| Design | `weight`, `stratum`, `PSU` (`design=True`) | 1991– | |
| Context, not outcomes | `q80` social media (2023 only), `q85` sleep | | descriptive only |

Wanted and missing from the slice (pdt-yrbss #1, #2; see [`issues.md`](issues.md)): the `qn` recodes for plan, attempt and poor mental health; injury from an attempt (`qn30`); sexual identity; bullying (in school and electronic), which CDC reports alongside these measures; and 2025.

## Method options

### Weights and design

- Options:
  - (a) Weighted point estimates with naive binomial intervals.
  - (b) Taylor-linearized intervals using `weight`, `stratum` and `PSU`, with each year's design on its own (PSUs with replacement within strata), as CDC does in SUDAAN.
  - (c) Replicate methods: YRBS publishes no replicate weights.
- **Recommendation: (b).** Implement the linearized variance of a ratio mean for a stratified clustered design in a small module, `yrbs/design.py`. Test it against statsmodels where there's overlap, and against CDC's published 2023 intervals. For pooled models, strata are nested in year (`year × stratum`), because stratum codes recur across years (the report's design caution says so), and PSUs are nested in strata. Strata with a single PSU, if any, are collapsed into a neighbor, and the notebook says so.
- Degrees of freedom: #PSUs − #strata per year, for t-based intervals. With about 50–70 PSUs this matters a little.

### Testing the 2023 → 2025 change

- Options:
  - (a) Independent-samples difference: the two years are separate samples, so the variance of the difference is the sum of the variances. This is what CDC's design-adjusted t test does.
  - (b) A pooled logistic model with a year indicator.
- **Recommendation: (a)**, to match CDC, with (b) as the vehicle for the adjusted sensitivity (E5).

### Adjustment for composition

- Options:
  - (a) None: CDC's 2-year comparisons are unadjusted.
  - (b) Standardize to a fixed grade × sex distribution.
  - (c) CDC's trend method: logistic regression controlling for sex, grade and race/ethnicity, with linear and quadratic time terms.
- **Recommendation: (a) for the headline**, to match CDC and because the population of students changes slowly. Use (c)-style adjusted predicted marginals for E5, to show the drop isn't a shift in who answered. Race/ethnicity changed definition in 2025 (OMB 2024 standards, one combined question), so the adjustment uses `race4`. If sadc-2025's `race4` doesn't bridge, the adjustment uses grade and sex only.

### Long-term trend

- Options:
  - (a) Year-by-year estimates only.
  - (b) CDC's linear plus quadratic logistic trend, with joinpoints.
- **Recommendation: (a)** with intervals, plus comparisons with reference years (E3). The question is about a turn at the end of the series. A quadratic fitted to 1999–2025 says little about the last two points, and joinpoint models with 14 points are fragile.

### Changes between releases

- sadc-2025 supersedes sadc-2023 and remaps every year to 2025's question numbers. Load from the newest release only (`load` did this for sadc-2023), and check that 1999–2023 estimates from sadc-2025 equal those from sadc-2023. A difference would mean CDC re-weighted or re-coded earlier years, and that's an issue to log.
- Use only items CDC treats as identically worded across the years compared. The record's `questions` list shows wording by year; read the report's cautions for each variable.

### Uncertainty and multiplicity

About five measures × three groups (all, female, male) = 15 changes. Report all of them in T1 with intervals, rather than picking the significant ones. Say in the text that a few p < 0.05 results among 15 aren't strong evidence on their own. What would be strong is a consistent direction across related measures. No formal correction: these are descriptive.

## What could make the answer misleading

1. **Nonresponse.** The 2025 overall response rate was 30.6%, "the lowest in the survey's history" (MMWR Suppl 75(1)); school participation fell from 2023. Nonpublic and poorer schools were less likely to take part. Weighting adjusts for school traits, not for mental health. If schools under strain dropped out, the 2025 drop could be partly selection. The data can't settle this. The post should say so, and compare the 2025 sample's composition (grade, sex, race) with 2023's.
2. **Regression from a peak.** 2021 was measured in fall 2021, as schools reopened. Part of the 2021–2023 decline may be recovery from the pandemic, not a new trend. E3 frames 2025 against 2019 and 2015, not only 2023.
3. **Question changes.** The race question changed in 2025. If sex, gender identity or sexual identity items changed or moved, that could shift answers to later items (an order effect). The mental-health items should be checked for unchanged wording and position in 2025's questionnaire. MMWR describes new items (mental health counseling, binge eating). A new item placed near the mental-health block could shift responses.
4. **Mode.** Tablets in 2023 and 2025, paper earlier (2021 was the transition). Not a 2023–2025 issue, but relevant to the long trend. CDC reports no meaningful mode effect.
5. **Item nonresponse.** Denominators differ by item, and some students in the national file weren't asked every question (coordination with site surveys). Report the unweighted n per item and year.
6. **One item doing the work.** If only sadness moves, the story is narrower than "mental health". E2 across measures guards against this.
7. **Sex as reported.** If the 2025 sex question or its universe changed, the by-sex series could break. Check the record's question text and the share missing sex.

## Steps

1. This plan, reviewed (`review_1.md`), revised.
2. `yrbs/design.py`: the Taylor-linearized mean and difference, with tests (statsmodels where possible; CDC's published 2023 intervals).
3. `notebooks/reproduce.md`: CDC's 2023 figures now; 2025's when sadc-2025 is loaded.
4. `notebooks/trends.md`: E1–E6, the figures and T1.
5. Findings on the board; issues in `issues.md` throughout.
