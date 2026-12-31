# TeenMentalHealthYRBS

Has the mental health of US high school students improved since 2021? This repository has the analysis behind a [blog post](blog/teen_mental_health_2025.md), using the CDC's national Youth Risk Behavior Survey, 1991 to 2025.

- [`notebooks/trends.ipynb`](notebooks/trends.ipynb): the estimates, figures and tables.
- [`notebooks/reproduce.ipynb`](notebooks/reproduce.ipynb): a comparison with the CDC's published figures.
- [`yrbs/`](yrbs/): the measures, and the code that computes estimates and intervals from the survey design.
- [`reference/`](reference/): the published figures used for the comparison, with sources.
- [`planning/`](planning/): the analysis plan, written before the 2025 data were loaded, and the reviews.

The data come from [pdt-yrbss](https://allendowney.github.io/pdt-yrbss/), a documented version of the survey built with [PublicDataToolkit](https://allendowney.github.io/PublicDataToolkit/). The notebooks download it with `pdt.load`, from the data release named in [`yrbs/measures.py`](yrbs/measures.py). There are no data files in this repository.

This project was also a test of pdt-yrbss and the toolkit; the problems it turned up are listed in [`planning/issues.md`](planning/issues.md).

Source: CDC. Use of the CDC's data does not imply endorsement by the CDC, ATSDR, HHS or the United States Government.
