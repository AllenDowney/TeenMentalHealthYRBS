# Teen mental health got better

For most of the last decade, the news about teenagers' mental health has been bad. So it was a welcome change when the CDC announced "[encouraging progress in youth health](https://www.cdc.gov/media/releases/2026/cdc-data-show-encouraging-progress-in-youth-health.html)" in its 2025 survey results.

I have replicated their results.
Among high school students, the improvement shows up in every measure of mental health and suicide risk I looked at.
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

Girls report much more sadness than boys in every survey. During the rise, the gap grew, because rates climbed more among girls. Since the peak, the gap has narrowed from 28 points to about 20.

A second question, asked since 2021, is how often students' mental health was "not good" during the past 30 days. The share who answered "most of the time" or "always" barely changed between 2021 and 2023, then fell from 29% to 23% between 2023 and 2025.
Again, the drop was larger for girls, 8 percentage points, than for boys, 3 percentage points.

## Suicide

The improvement also shows up in three questions about suicide. Asked since 1991, they are about the past 12 months: whether the respondent seriously considered suicide, whether they made a plan, and whether they made an attempt.

The following figure shows the percentages of students who reported suicidal thoughts, plans, and attempts.

![Considered suicide, made a plan, and attempted suicide, by sex](../figures/f2_suicide.png)

From 2023 to 2025, all three declined:

- Seriously considered suicide: 20% to 14%.
- Made a plan for suicide: 16% to 12%.
- Attempted suicide: 9% to 6%.

Again, the drops were larger for girls. For example, the share who seriously considered suicide fell by 9 percentage points among girls and 3 percentage points among boys. One of the declines is small enough that it could be due to chance: making a plan among boys.

Although girls are more likely to report suicidal thoughts and attempts, boys are more likely to die by suicide. In 2025, the suicide rate among people ages 14 to 18 was about 12 per 100,000 for boys and 5 per 100,000 for girls, according to [CDC data](https://wonder.cdc.gov/). Unlike the survey responses, these rates have not changed much since 2021.

## LGBQ+ students

The survey asks students to describe their sexual identity. Following the CDC, I'll compare heterosexual students with students who are LGBQ+: gay, lesbian, bisexual, not sure (questioning), or describing themselves another way.

The national survey has asked this question since 2015. In 2021, the CDC added new answer options, so the results before and after that change are not directly comparable.

The following figure shows the percentages of students in each group who reported persistent sadness and suicidal thoughts. The gap in the lines marks the change in the question.

![Sadness and considering suicide, by sexual identity, 2015–2025](../figures/f4_identity.png)

Between 2015 and 2019, persistent sadness increased among heterosexual students, from 26% to 32%. The increase among LGBQ+ students, from 56% to 61%, is small enough that it could be due to chance.

From 2023 to 2025, the percentages declined in both groups:

- Persistent sadness fell by 9 percentage points among LGBQ+ students and 4 among heterosexual students.
- The share who seriously considered suicide fell by 11 percentage points among LGBQ+ students and 2 among heterosexual students.

The percentage who reported a suicide attempt (not shown) also declined, by 6 percentage points among LGBQ+ students and 2 among heterosexual students.

The gap between LGBQ+ students and others has narrowed since 2021, but is still wide.
LGBQ+ students report persistent sadness about twice as often as their classmates, and suicidal thoughts almost three times as often.

## Transgender students

In 2023, the survey also asked whether respondents are transgender. Among those who said yes, 71% reported persistent sadness, compared to 38% of students who said no.

Transgender students were also more likely to have seriously considered suicide, 54% compared to 18%, and to have attempted it, 26% compared to 8%. 

We can't say whether these numbers improved in 2025, because we don't have the data.

In February 2025, the CDC [told STAT](https://www.statnews.com/2025/02/25/cdc-will-no-longer-process-transgender-data/) that it would no longer process data on transgender identity, in order to comply with an executive order from President Trump, and that the survey was being modified.

The question is still in the [2025 questionnaire](https://www.cdc.gov/yrbs/media/pdf/2025/2025-YRBS-national-HS-questionnaire508.pdf) the CDC published, and about a third of the students surveyed that year responded. But the responses come from only 14 of the 55 areas in the sample, so they don't represent the whole country.

The CDC confirms that it [removed the question](https://www.cdc.gov/yrbs/faq/index.html) from the survey -- it seems likely they removed it after some areas had already administered the survey.

If a group of people report a life-threatening health condition at much higher rates than other groups, that is a public health crisis that calls for an immediate response. Barring that, the *least* we could do is to collect the data we need to monitor the situation. Failing to do even that is an utter failure of government and a national disgrace.

## Methods

I used the survey's weights to estimate percentages, and computed intervals based on the way students were sampled, in groups of schools.
Percentages and differences are rounded separately, so they don't always match exactly. 

The error bars and shaded bands in the figures are 95% intervals, which quantify uncertainty due to random sampling, but not other sources of error. In particular, the participation rate fell from about 58% to 31% between 2021 and 2025, which could bias the results if the students who took part differ from those who didn't. 

The details of the analysis are in this [Jupyter notebook](https://github.com/AllenDowney/TeenMentalHealthYRBS/blob/main/notebooks/trends.ipynb).
The data come from [pdt-yrbss](https://allendowney.github.io/pdt-yrbss/), a documented version of the Youth Risk Behavior Survey that I built with [PublicDataToolkit](https://allendowney.github.io/PublicDataToolkit/).
