# Plan: did teen mental health turn around?

Task 1 on [`PROJECT_BOARD.md`](../PROJECT_BOARD.md). Written 2026-12-08, before the 2025 data are in pdt-yrbss. Revised the same day after one cold review; [`review_1.md`](review_1.md) has its points and what was done with each.

## The question

From 1999 to 2011, 26–29% of US high school students said that in the past year they had felt "so sad or hopeless almost every day for two weeks or more in a row that [they] stopped doing some usual activities". From 2011 the share rose, to 42% in 2021. CDC's 2025 survey puts it at 33%. Is that a turnaround, and where does it leave students compared with before the rise?

The post would answer four things:

1. **Is the 2023–2025 drop beyond sampling error,** with the design accounted for? Probably yes: a 6-point drop against intervals of about ±2 points. So the honest uncertainty is in measurement and selection, not sampling, and the post says so instead of spreading doubt evenly.
2. **Is it broad?** Does it hold for girls and boys, and across the related measures (considering suicide, a plan, an attempt, poor mental health), or is it one item? What counts is a consistent direction across measures.
3. **Where is 2025, in levels?** Against 2019 (before the pandemic), 2015 and 2011 (before the rise), not only against 2023.
4. **What could make it look better than it is?** Falling response rates, changes in the questionnaire, and a 2021 peak measured in unusual conditions.

**Reading rule, set before seeing 2025.** For each measure, the post says "turned around" only if the 2023–2025 drop is beyond sampling error and the path is monotone (2021 > 2023 > 2025). Otherwise it says "fell from its peak" or "unchanged", and gives the level against the reference years.

**What the post won't claim.** It won't say why the change happened. YRBS is cross-sectional and descriptive, as CDC says. Social media gets at most one sentence, which claims nothing. The post won't imply the drop holds for every group either: the highest-prevalence groups, by sexual identity, aren't in the data here (pdt-yrbss #2). And it names the item wording; a "sad or hopeless" answer isn't a diagnosis.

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

2025 waits for sadc-2025, which orange is adding. The reproduce notebook does three things:
- checks the 2025 figures against the press release;
- checks each hand recode (`q28`, `q29`, `q84`) against CDC's published national figures for every year they're available, not only 2023;
- checks the intervals against CDC's published ones for 2019, 2021, 2023 and 2025.

## Estimates and figures

| # | Estimate | Figure |
|---|---|---|
| E1 | Prevalence by year and sex for each measure, with 95% design-based intervals. Sadness from 1999; considering suicide, a plan and an attempt from 1991; poor mental health from 2021 only | F1: sadness by sex, 1999–2025, with intervals, and 2011, 2015 and 2019 marked (the headline figure). F2: the suicide-related measures, small multiples by sex, each panel starting at its own first year |
| E2 | The 2023 → 2025 change, overall and by sex, with an interval and CDC's design-adjusted t test; also 2021 → 2025 | T1: changes for every measure, in percentage points |
| E3 | 2025 against single reference years: 2019 (before the pandemic), 2015, and 2011 (before the rise) | T1, extra columns |
| E4 | Whether the drop is spread across the distribution: poor mental health by its five categories, and attempts by count | F3: stacked shares of `q84`, 2021–2025, by sex. Three points; no long-trend statement |
| E5 | What the data can say about selection: school, student and overall response rates by year (from CDC's methods reports) beside the estimates, and a simple bound on how different nonrespondents would have to be to erase the drop | T2, and a paragraph |
| E6 | Exploratory: by grade, overall and by sex | F4, only if it says something. Not used for the headline |

Sexual identity would matter, since CDC reports large differences, but the slice doesn't have it (pdt-yrbss #2). Race/ethnicity isn't broken out: the 2025 race question changed (OMB 2024 standards), so a breakdown by race wouldn't compare with earlier years.

## Variables

Names from `agent/index.md` (sadc-2023). In sadc-2025 the question numbers will shift; `load` maps them by the lineages, and the notebook asserts on each variable's question text, not only its name.

| Need | Name | Years | Note |
|---|---|---|---|
| Sad or hopeless | `qn26` (CDC's recode of `q26`) | 1999– | |
| Considered suicide | `qn27` (of `q27`) | 1991– | |
| Made a plan | `q28`, yes/no | 1991– | no `qn28` in the slice; 1 → yes (pdt-yrbss #1) |
| Attempted | `q29`, count of attempts in 5 bands | 1991– | no `qn29`; CDC's recode is "1 or more times", so codes 2–5; code 1 is "0 times" |
| Poor mental health | `q84`, 5 levels | 2021– | CDC: "most of the time or always" (4–5); no recode in the slice |
| Sex | `sex` | 1991– | the 2025 question is checked at gate G1 |
| Grade | `grade` | 1991– | E6 |
| Design | `weight`, `stratum`, `PSU` (`design=True`) | 1991– | |
| Context, not outcomes | `q80` social media (2023 only), `q85` sleep | | descriptive only, if at all |

Wanted and missing from the slice (pdt-yrbss #1, #2; see [`issues.md`](issues.md)): the `qn` recodes for plan, attempt and poor mental health; injury from an attempt (`qn30`); sexual identity; bullying at school and electronic bullying, which CDC reports alongside these measures; and 2025.

The hand recodes are where a silent error would happen, so each is checked against CDC's published national figure for every year that has one.

## Gate before any 2025 figure

**G1, the questionnaire.** For each outcome, and for everything between the demographic block and the mental-health block, compare 2023 and 2025: wording, response options and position. Check the sex question too. The sources are the records' question text through pdt-yrbss and CDC's 2025 questionnaire. An item with a change is reported with the change named, or left out of the headline. MMWR Suppl 75(1) names the new 2025 items: receipt of mental health counseling or therapy, and binge eating. Where they sit matters. It also names the race question's change.

**G2, the releases.** Every 1991–2023 estimate from sadc-2025 must equal sadc-2023's (weights and estimates, to rounding), checked by an assertion. A difference means CDC re-weighted or re-coded earlier years, and it gets logged.

## Method

### Weights and design

- Options:
  - (a) Weighted point estimates with binomial intervals.
  - (b) Taylor-linearized intervals using `weight`, `stratum` and `PSU`, each year's design on its own, PSUs with replacement within strata, as CDC does in SUDAAN.
  - (c) Replicate methods: YRBS publishes no replicate weights.
- **Decision: (b),** in `yrbs/design.py` (built and tested; see Steps).
  - A cluster is (stratum, PSU). In 1991 and 2023 the same PSU code appears in more than one stratum (pdt-yrbss #8). Pooled models nest strata in year, since stratum codes recur across years.
  - No stratum has a single PSU in any year, so none are collapsed.
  - Subgroups (sex, grade) are domains. Every row stays in the design, with the outcome zeroed outside the domain; the frame is never subset first. Students with missing sex are in the overall estimate and in neither sex's.
  - The denominator is students in the domain who answered the item, with no imputation, as CDC does. A table gives each item's missing share by year, since a rise in skipped sensitive items could itself move prevalence.
  - Degrees of freedom: PSUs minus strata in each year (36 to 73).
  - Intervals: on the logit scale (SUDAAN's default for proportions), with t quantiles.
  - YRBS weights are adjusted to grade, sex and race/ethnicity totals, so the weighted margins match by construction. That limits what any composition check can show (E5).

### Testing a change between years

- Options:
  - (a) An independent-samples difference: separate samples, so the variance of the difference is the sum of the variances. This is CDC's design-adjusted t test.
  - (b) A pooled logistic model with a year indicator.
- **Decision: (a),** with df = min(df₁, df₂) for both the interval and the p-value.

### Adjustment for composition

- **Decision: none for the headline,** as in CDC's 2-year comparisons. An adjustment for grade, sex and race would show little, because the weights already match those margins, and race doesn't bridge to 2025. It can't speak to selection on unmeasured traits, which is the real worry. That worry gets its own section (E5).

### Long-term trend

- **Decision: year-by-year estimates with intervals,** and comparisons with single reference years (E3). The question is about a turn at the end of the series. A quadratic fitted to 1999–2025 says little about the last two points, and joinpoint models with 14 points are fragile.

### Uncertainty and multiplicity

About five measures × three groups (all, female, male) = 15 changes. They're correlated (the same students, related items), so a count of p < 0.05 results means little. What the post looks for is a consistent direction across related measures. T1 reports all 15 with intervals. There's no formal correction, since these are descriptive. E6 is exploratory and isn't used for any headline claim.

## What could make the answer misleading

1. **Nonresponse.**
   - The 2025 overall response rate was 30.6%, "the lowest in the survey's history" (MMWR Suppl 75(1)). School participation fell from 2023, and nonpublic and poorer schools were less likely to take part.
   - The weights correct school traits and the grade, sex and race margins, not mental health. So comparing weighted composition can't detect selection.
   - The post reports response rates by year beside the estimates. Rates were already falling while sadness rose, so falling response doesn't by itself predict lower prevalence.
   - It also gives a simple bound: the difference in prevalence between respondents and nonrespondents that would erase the drop.
   - This goes in the main text.
2. **The 2021 peak.** 2021 was measured in unusual conditions: the timing and setting of that survey as schools reopened (to be confirmed from CDC's 2021 methods report). The 2021 level may be inflated by them, and part of the later decline may be recovery. So the post frames 2025 against 2019, 2015 and 2011, not only 2021 and 2023.
3. **Question changes.** Gate G1.
4. **Mode.** Tablets in 2023 and 2025, paper earlier, with 2021 the transition. This doesn't affect 2023–2025, but it bears on the long trend. CDC reports no meaningful mode effect.
5. **Item nonresponse.** Denominators differ by item, and some students in the national file weren't asked every question (because of coordination with site surveys). Report the unweighted n and the missing share per item and year.
6. **One item doing the work.** If only sadness moves, the story is narrower than "mental health". E2 across measures guards against this.
7. **Sex as reported.** If the 2025 sex question or its universe changed, the by-sex series could break. Gate G1, plus the share missing sex by year (0–1.5% through 2023).

## Steps

1. This plan, reviewed ([`review_1.md`](review_1.md)) and revised. Done.
2. `yrbs/design.py`: the Taylor-linearized proportion (with domains) and difference, with simulation tests (`tests/test_design.py`; the SE is within the expected range of the empirical spread over repeated design samples). Done. No R here, so the check against SUDAAN is through CDC's published intervals, in step 3.
3. `notebooks/reproduce.md`: CDC's figures and intervals for 2019, 2021 and 2023 now, and the hand recodes for every year; 2025, G1 and G2 when sadc-2025 is loaded.
4. `notebooks/trends.md`: E1–E6, the figures, T1 and T2.
5. Findings on the board; issues filed on pdt-yrbss and logged in `issues.md` throughout.
