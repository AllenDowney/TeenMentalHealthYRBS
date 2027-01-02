# Issues for pdt-yrbss

Each entry: date, what was asked, what came back, what was expected, evidence, workaround, status (open / filed as #N / fixed in data release ...).

All entries were found against pdt-yrbss 6a32163 (sadc-2023), with toolkit v0.5.0, loading from the local clone. The full text of each is in its GitHub issue.

| # | Filed | Problem | Workaround in the code | Status |
|---|---|---|---|---|
| [#1](https://github.com/AllenDowney/pdt-yrbss/issues/1) | 2026-12-08 | CDC's `qn` recodes for a suicide plan, an attempt and poor mental health (`qn28`, `qn29`, the `q84` recode) aren't in the slice; only `qn26` and `qn27` are | `q28 == "1"`; `q29 >= "2"`; `q84 in {"4","5"}`. These reproduce CDC's 2023 figures (16.4, 9.5, 28.5 against 16, 9, 29) | fixed in pdt-yrbss 69aa361 (`suicide_plan_qn`, `attempted_suicide_qn`, `current_mental_health_qn`); workaround removed 2026-12-08 |
| [#2](https://github.com/AllenDowney/pdt-yrbss/issues/2) | 2026-12-08 | Missing items: injury from an attempt (`qn30`), sexual identity, bullying at school and electronic bullying | none needed now | added by orange, local commits 4780552 and 4edba86 (not pushed); used here. The transgender item came with a caution: blank for 2023 in sadc-2025, and in 2025 answered only in some PSUs (41 of 55 have none), so it's left out |
| [#3](https://github.com/AllenDowney/pdt-yrbss/issues/3) | 2026-12-08 | `q26`, `q28`, `q29` and `q84` load as text (`'1'`, `'2'`); the `qn` recodes load as `Int64` | compare with string codes; `pd.to_numeric` where order matters | fixed in toolkit v0.6.0 (`text_to_number`); workaround removed 2026-12-08; issue still open |
| [#4](https://github.com/AllenDowney/pdt-yrbss/issues/4) | 2026-12-08 | `load` cautions "labels_changed" for `q28` and `q29`, then says the wording and options are the same; `q26` and `q27`, renumbered the same way, get no caution | none needed | open |
| [#5](https://github.com/AllenDowney/pdt-yrbss/issues/5) | 2026-12-08 | The labels of `age`, `sex` and `grade` are code keys ("1=female, 2=male") | none needed | open |
| [#6](https://github.com/AllenDowney/pdt-yrbss/issues/6) | 2026-12-08 | `agent/index.md` lists ten `sadc-2021` group shards with 0 variables each | none needed | open |
| [#7](https://github.com/AllenDowney/pdt-yrbss/issues/7) | 2026-12-08 | No group or subject gathers the mental-health items: sadness and suicide are under "Unintentional Injuries and Violence", poor mental health under "Other Topics" | read the release shard | open |
| [#8](https://github.com/AllenDowney/pdt-yrbss/issues/8) | 2026-12-08 | The design caution doesn't say PSU codes repeat across strata within a year: 4 codes in 1991 and 7 in 2023 appear in more than one stratum. Code that keys clusters by `design_psu` alone merges clusters and understates the variance. Found by checking a reviewer's point | cluster = (year, stratum, PSU) in `yrbs/design.py` | open |
| [#9](https://github.com/AllenDowney/pdt-yrbss/issues/9) | 2027-01-01 | Sexual identity for 2015, 2017 and 2019: the national survey asked it, but CDC's combined file has it only from 2021. The single-year national files have it | none needed | fixed in `data-2027-01-01`, built on CDC's single-year files; used here since 2027-01-01, so the comparison by identity starts in 2015 |

Not filed on pdt-yrbss, for main to triage as a toolkit issue:

| Found | Problem | Workaround in the code | Status |
|---|---|---|---|
| 2026-12-08 | **Load during a rebuild.** A default `load` (no `releases`), run while orange was writing sadc-2025 into the clone, returned the rows with every outcome null and no error or caution. The notebook failed later with a `KeyError`, far from the cause. Red saw something similar on pdt-brfss. Expected: `load` refuses, or warns, when a release's files are incomplete or don't match its manifest | the notebooks assert that `git status` shows no uncommitted changes under `data/` and `metadata/` in the clone before loading | logged for main |

2025: sadc-2025 landed in pdt-yrbss at a34fe68 (views feb8b7f). The notebooks use it; gate G2 (1991–2023 identical to sadc-2023's) passes.

## What worked

Notes for the round, not issues:

- `load` with no `waves` took only sadc-2023, not the superseded sadc-2021, so no year came back twice.
- The report's design caution explained the scaled weights and the recurring stratum codes. That's what a pooled model needs.
- The 2023 figures reproduce CDC's from the loaded data on the first try.
