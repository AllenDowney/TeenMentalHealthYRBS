---
jupyter:
  jupytext:
    text_representation:
      extension: .md
      format_name: markdown
  kernelspec:
    display_name: Python 3
    language: python
    name: python3
---

# Reproduce CDC's published figures

Before any analysis: do the measures loaded from pdt-yrbss, with this repo's design-based intervals, give CDC's published prevalence, intervals and unweighted Ns? The reference is CDC's Youth Health in Focus 2025 technical notes, Table 56 (2015–2025; see `reference/README.md`). It uses the current release, sadc-2025 (1991–2025), and checks gate G2: every 1991–2023 estimate from sadc-2025 equals sadc-2023's.

```python
import sys, subprocess
sys.path.insert(0, "..")
import numpy as np
import pandas as pd
from yrbs.measures import MEASURES, REPO, load_measures, by_year

commit = subprocess.run(["git", "-C", REPO, "rev-parse", "--short", "HEAD"], capture_output=True, text=True).stdout.strip()
dirty = subprocess.run(["git", "-C", REPO, "status", "--porcelain", "data", "metadata"], capture_output=True, text=True).stdout.strip()
assert not dirty, "pdt-yrbss has uncommitted data or metadata"
d, result = load_measures()
assert d.year.max() == 2025, "needs sadc-2025"
print("pdt-yrbss", commit, "| releases:", sorted(d.release.unique()), "| years:", d.year.min(), "-", d.year.max(), "| rows:", len(d))
```

The report, with its cautions, as `load` gives it:

```python
print(result.report)
```

## Prevalence, intervals and N, against CDC's Table 56

```python
ref = pd.read_csv("../reference/cdc_yhif_2025_table56.csv")
est = pd.concat([by_year(d, m) for m in MEASURES]).drop(columns="_est")
cmp_ = ref.merge(est, on=["measure", "year"], how="left", suffixes=("_cdc", ""))
cmp_["pct_round"] = cmp_.pct.round()
cmp_["lo_round"], cmp_["hi_round"] = cmp_.lo.round(), cmp_.hi.round()
cmp_["match"] = ((cmp_.pct_round == cmp_.pct_cdc) & (cmp_.lo_round == cmp_.lo_cdc)
                 & (cmp_.hi_round == cmp_.hi_cdc) & (cmp_.n == cmp_.n_cdc))
show = cmp_[["measure", "year", "pct_cdc", "pct", "lo_cdc", "lo", "hi_cdc", "hi", "n_cdc", "n", "match"]]
show.round(2)
```

```python
print(f"{show.match.sum()} of {len(show)} rows match CDC's rounded prevalence, interval and N exactly")
show[~show.match].round(2)
```

## Gate G2: sadc-2025 against sadc-2023 for 1991–2023

Estimates, intervals and Ns for every measure and year, overall and by sex, from each release. A difference would mean CDC re-weighted or re-coded earlier years.

```python
d23, _ = load_measures(releases="sadc-2023")
def table(frame):
    t = pd.concat([by_year(frame, m, g) for m in MEASURES for g in (None, "sex")]).drop(columns="_est")
    return t[t.year <= 2023].set_index(["measure", "group", "year"]).sort_index()
a, b = table(d), table(d23)
assert a.index.equals(b.index)
gap = (a[["pct", "lo", "hi"]] - b[["pct", "lo", "hi"]]).abs().max().max()
assert gap < 1e-9 and (a.n == b.n).all(), f"G2 fails: max gap {gap}"
print(f"G2 passes: {len(a)} estimates equal (max abs difference {gap:.1e} points; Ns identical)")
```

## Earlier years

Table 56 starts in 2015. For 1991–2013 there's nothing published here to check against, but the series should be continuous and the Ns plausible.

```python
early = est[est.year < 2015].pivot(index="year", columns="measure", values="pct").round(1)
early
```

## Item missingness by year

Unweighted share of students with no usable answer, by item. CDC's denominators leave them out.

```python
miss = d.groupby("year")[list(MEASURES)].apply(lambda g: g.isna().mean() * 100).round(1)
miss
```
