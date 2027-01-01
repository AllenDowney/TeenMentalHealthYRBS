# Teen mental health got better

For most of the last decade, the news about teenagers' mental health has been bad. So it was a welcome change when the CDC announced "[encouraging progress in youth health](https://www.cdc.gov/media/releases/2026/cdc-data-show-encouraging-progress-in-youth-health.html)" in its 2025 survey results.

I have replicated their results.
Among high school students, the improvement is real; it shows up in nearly every measure of mental health and suicide risk. 
Since the peak in 2021, the share of students who felt persistently sad or hopeless has fallen from 42% to 33%.
Thoughts of suicide, plans, and attempts have fallen, too.
The drops are biggest among girls and among students who are gay, lesbian, bisexual or questioning.

However, there is a reason for caution: fewer of the students selected for recent surveys took part than in the past. If struggling students were less likely to take part, that could explain some of the improvement.

Since I'll be writing about suicide in this article, I'll include this notice: *If you or someone you know is struggling, in the US you can call or text 988, the Suicide and Crisis Lifeline, at any time.*

## The survey

Every two years since 1991, the CDC's Youth Risk Behavior Survey has asked a national sample of public and private high school students about their health. In 2025 about 10,700 students in grades 9 to 12 participated, about half as many as in 2023.

One question asks whether, in the past 12 months, the respondent felt "so sad or hopeless almost every day for two weeks or more in a row" that they stopped doing some usual activities. This question has been asked the same way since 1999, so we can compare across years.

The following figure shows the percentage of students who said they felt this persistent sadness in each survey since 1999, for girls, boys, and all students.

![Felt sad or hopeless, 1999–2025, for girls, boys and all students](../figures/f1_sadness.png)


Persistent sadness was nearly flat until about 2011, climbed to a peak in 2021, and has fallen in both surveys since. It dropped 9 percentage points, from 42% to 33%, between 2021 and 2025, with most of the decline in the last two years.

Girls report much more sadness than boys in every survey. During the rise, the gap grew, because rates climbed more among girls. Since the peak it has narrowed, because they have also fallen more: from 57% to 43% for girls, and from 29% to 24% for boys. The gap shrank from 28 points to about 20 between 2021 and 2025.

A second question, asked since 2021, is how often students' mental health was "not good" during the past 30 days. The share who answered "most of the time" or "always" barely changed between 2021 and 2023, then fell from 29% to 23% between 2023 and 2025. Again, the drop was larger for girls, from 39% to 31%, than for boys, from 19% to 16%.

## Suicide

The improvement also shows up in three questions about suicide. Asked since 1991, they are about the past 12 months: whether students seriously considered suicide, whether they made a plan, and whether they made an attempt.

The following figure shows the percentages of students who reported suicidal thoughts, plans, and attempts.

![Considered suicide, made a plan, and attempted suicide, by sex](../figures/f2_suicide.png)

From 2023 to 2025, all three declined:

- Seriously considered suicide: 20% to 14%.
- Made a plan for suicide: 16% to 12%.
- Attempted suicide: 9% to 6%.

Again, the drops were larger for girls. For example, the share who seriously considered suicide fell from 27% to 18% among girls, and from 14% to 11% among boys. One of the declines is small enough that it could be due to chance: making a plan among boys.

## Gay, lesbian, bisexual and questioning students

The survey asks students to describe their sexual identity. Following the CDC, I'll compare heterosexual students with everyone else: gay, lesbian, bisexual, not sure (questioning), or describing themselves another way -- that is, LGBQ+.

The survey has asked this question nationally since 2015, but the [CDC's combined data file](https://www.cdc.gov/yrbs/data/index.html) includes it only from 2021.

The following figure shows the percentages of students in each group who reported persistent sadness and suicidal thoughts.

![Sadness and considering suicide, by sexual identity, 2021–2025](../figures/f4_identity.png)

From 2023 to 2025, the percentages declined in both groups:

- Persistent sadness: 66% to 57% for LGBQ+ students; 31% to 28% for heterosexual students.
- Seriously considered suicide: 41% to 30% for LGBQ+ students; 13% to 11% for heterosexual students.

The percent reporting a suicide attempt (not shown) also declined: from 20% to 13% among LGBQ+ students and from 6% to 4% among heterosexual students.

The gap between LGBQ+ students and others has narrowed, but is still wide.
LGBQ+ students report persistent sadness about twice as often as their classmates, and suicidal thoughts almost three times as often.

## Methods

I used the survey's weights to estimate percentages, and computed intervals based on the way students were sampled, in groups of schools.
Percentages and differences are rounded separately, so they don't always match exactly. 

The error bars and shaded bands in the figures are 95% intervals, which quantify uncertainty due to random sampling, but not other sources of error. In particular, the participation rate fell from about 58% to 31% between 2021 and 2025, which could bias the results if the students who took part differ from those who didn't. 

The details of the analysis are in this [Jupyter notebook](https://github.com/AllenDowney/TeenMentalHealthYRBS/blob/main/notebooks/trends.ipynb).
The data come from [pdt-yrbss](https://allendowney.github.io/pdt-yrbss/), a documented version of the Youth Risk Behavior Survey that I built with [PublicDataToolkit](https://allendowney.github.io/PublicDataToolkit/).
