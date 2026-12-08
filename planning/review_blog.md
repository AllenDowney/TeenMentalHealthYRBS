# Review of the blog draft, triaged

One cold review of `blog/teen_mental_health_2025.md` (commit c0eb4c0), 2026-12-08, by an agent on Sonnet, read-only. It checked every number against `data/estimates.csv`, `figures/t1_changes.csv`, `figures/t3_identity_changes.csv`, the trends notebook's outputs, the response rates and `g1_questionnaire.md`. Below are the points and what I did with each.

| # | Finding (condensed) | Decision |
|---|---|---|
| 1 | "Back to about where they were in 2019" is wrong: sadness is 3.4 below 2019, beyond chance, and between 2015 and 2019. The suicide measures are below 2019 too | **Fixed.** The lede and the long-view section now say that sadness is between its 2015 and 2019 levels, the suicide measures are at or below 2011, and girls' sadness is about at 2019. The brief had the same error and is corrected |
| 2 | "Undone about half of the rise": 9.1 of 13.8 points is two-thirds | **Fixed.** Now "about two-thirds" |
| 3 | "Part of the drop is a change in who answered" is stated as established. It could be a real change in identification. The 1.4 has no interval, and the missing-identity share changed (12.3% to 7.3%) | **Fixed.** The text says the share change could reflect who took part or how students describe themselves. It calls the 1.4 points a rough estimate, and it mentions that more students skipped the question in 2023 |
| 4 | The suicide measures being at or below 2011 isn't set against sadness, which is still above 2011 | **Fixed.** The contrast is now in the lede and in its own sentence |
| 5 | The group comparisons (girls vs boys, LGBQ+ vs heterosexual) weren't tested; "girls where they were in 2019 / boys a little below" is a difference in precision, not size | **Fixed.** Now "larger for girls (about 9 points against 4)", and both sexes are described as about 3 points below 2019. The headings are softened. The size of the gap between groups isn't tested, and the post doesn't claim it is |
| 6 | The nonresponse caveat covers only 2023–25, but the long comparisons are with years of 60–71% response. "Sadness barely changed 2021–23" is weak reassurance | **Fixed.** The 2011 and 2019 response rates are given, and the text says the worry applies to the long comparisons too. The 2021–23 sentence now says sadness fell slightly while response fell by 22 points, and it's offered as a hint, not reassurance |
| 7a | The "encouraging progress" quote has no source | **Fixed.** The press release is named with its date and a link placeholder |
| 7b | "Fall 2021" isn't in the sources | **Kept.** `reference/cdc_response_rates.csv` gives September–December 2021, from MMWR Suppl 72(1) |
| 7c | "Transgender students are among those who report the most distress" has no source here | **Cut** |
| 7d | Confirm "every figure" matches CDC | **Kept.** `notebooks/reproduce.ipynb`: 33 of 33 rows |
| 7e | "Every grade" is exploratory, with no intervals | **Fixed.** Now "the rate fell in each grade" |
| 8 | Rounding mixes whole numbers and tenths, so some apparent drops are wrong | **Fixed.** One decimal throughout the lists |
| 9 | "Everything moved the same way" skips the exceptions: injury from an attempt (not beyond chance), boys' plan, heterosexual plan | **Fixed.** The exceptions are named in one sentence. Poor mental health is said to start in 2021 |
| 10 | Identity has no baseline before 2021 | **Fixed.** One sentence |
| 11 | Define "beyond chance" and "percentage points" at first use; give the headline an interval; "questioning"; the confusing dentist sentence; inconsistent baselines (2021 vs 2023) | **Fixed.** Definitions at first use. 33.3% (31.2–35.5). The baseline is 2023, with 2021 only where the peak is the point. The sentence is rewritten |
| 11b | The suggested interval wording ("contains the true figure 95 times in 100") | **Partly.** The wording keeps "if sampling were the only source of error", which is the honest version |
| 12 | Figures: unlabeled reference lines and no 2015 line in F1; the F2 poor-mental-health title; F4's blue means heterosexual where it meant boys elsewhere; F4's y-axis label | **Fixed** in the notebook and re-run: F1 lines labeled 2011, 2015 and 2019; F2 panel titles give each question's period; F4 heterosexual is gray, and its axis says "Percent of students in each group" |
| 12b | Alt text and captions | **Fixed.** Each figure has a one-line caption saying what to look at |
| 13a | The smaller 2025 sample (10,710 against 20,103) | **Fixed.** One clause |
| 13b | Transgender paragraph overweighted | **Fixed.** Shortened to three sentences |
| 13c | Mention the 2025 race/ethnicity question merge | **Declined.** It changes no outcome, and the weights are adjusted to race totals each year. The post has no race breakdown |
| 13d | Poor mental health's smaller drop bounds an order effect at about 1 point | **Declined.** The two items measure different things, so the gap between their drops isn't an estimate of the order effect. The post says only that the drop isn't confined to the item next to the new question |
| 14 | The lede packs three claims, and the caveats come late. Trim "How this was done" | **Fixed.** A one-line caution is in the lede, and the method section is shorter. The link placeholders stay, as asked |
