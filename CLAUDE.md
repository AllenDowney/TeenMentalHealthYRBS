# Working in this repo

An analysis: Did US high school students' mental health turn around between 2023 and 2025? YRBS. `PROJECT_BOARD.md` holds the numbered tasks and findings; `planning/` holds the designs. It is also an alpha test of pdt-yrbss (PublicDataToolkit Task 94, `~/PublicDataToolkit/planning/alpha_round_2.md`).

## Data

- No microdata in this repo. `data/` is gitignored; it holds caches and derived extracts only.
- Read the survey only through `pdt.load`, as the dataset repo's `USING.md` says. Learn the interface from `USING.md`, `agent/index.md` and `agent/SKILL.md` in the dataset repo, not from the toolkit's source or its planning notes: this project tests whether those are enough.
- Load from pdt-yrbss's data release, pinned with `version=` in `yrbs/measures.py`, and install the toolkit from its GitHub tag. Moving to a newer data release or toolkit is a deliberate step: rerun, compare the estimates, then commit.
- Never read the publisher's files directly, and don't modify the dataset repo from here.

## When the data is wrong or missing

File an issue on the dataset repo's GitHub (`gh issue create -R AllenDowney/<site>`), one per problem or feature request: what you asked for, what came back, what you expected, and the evidence from the publisher's documentation. Name this project and its question in the issue, and link to the [repository](https://github.com/AllenDowney/TeenMentalHealthYRBS). Log each issue in `planning/issues.md` with its number and status, and keep a commented workaround in the code until it's fixed. Main (the PublicDataToolkit coordinator) triages the issues into site fixes and toolkit fixes.

## Decisions

For a choice of method or scope, write the options and a recommendation in `planning/`, have an agent review it, then decide and record the decision. Ask Allen only what needs his judgment.

## Notebooks

`notebooks/*.md` (jupytext) is the source; the `.ipynb` is generated and committed with its outputs.

## Writing markdown

Plain, specific sentences. Tables for comparisons, short lists for steps. Relative links.
