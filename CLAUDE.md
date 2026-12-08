# Working in this repo

An analysis: Did US high school students' mental health turn around between 2023 and 2025? YRBS. `PROJECT_BOARD.md` holds the numbered tasks and findings; `planning/` holds the designs. It is also an alpha test of pdt-yrbss (PublicDataToolkit Task 94, `~/PublicDataToolkit/planning/alpha_round_2.md`).

## Data

- No microdata in this repo. `data/` is gitignored; it holds caches and derived extracts only.
- Read the survey only through `pdt.load`, as the dataset repo's `USING.md` says. Learn the interface from `USING.md`, `agent/index.md` and `agent/SKILL.md` in the dataset repo, not from the toolkit's source or its planning notes: this project tests whether those are enough.
- Until a data release includes the new release, load from the local clone (`~/pdt-yrbss`). Pin the toolkit to its tag.
- Never read the publisher's files directly, and don't modify the dataset repo from here.

## When the data is wrong or missing

Write it down in `planning/issues.md`: what you asked for, what you got, what you expected, and the evidence from the publisher's documentation. Keep a commented workaround in the code until it's fixed. Main (the PublicDataToolkit coordinator) turns these into issues on the dataset repo.

## Decisions

For a choice of method or scope, write the options and a recommendation in `planning/`, have an agent review it, then decide and record the decision. Ask Allen only what needs his judgment.

## Notebooks

`notebooks/*.md` (jupytext) is the source; the `.ipynb` is generated and committed with its outputs.

## Writing markdown

Plain, specific sentences. Tables for comparisons, short lists for steps. Relative links.
