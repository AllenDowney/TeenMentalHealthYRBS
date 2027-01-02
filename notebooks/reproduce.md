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

Before any analysis: do the measures loaded from pdt-yrbss, with this repo's design-based intervals, give CDC's published prevalence, intervals and unweighted Ns? The reference is CDC's Youth Health in Focus 2025 technical notes, Table 56 (2015–2025; see `reference/README.md`). The data are CDC's single-year national files, 1991–2025, one release per survey. The last check compares them with CDC's combined file, which this analysis used before.

```python
import sys
sys.path.insert(0, "..")
import numpy as np
import pandas as pd
from yrbs.measures import MEASURES, REPO, VERSION, load_measures, by_year

d, result = load_measures(extra=["sexid2"])
assert d.year.nunique() == 18 and d.year.max() == 2025, "needs all 18 surveys, 1991-2025"
print(REPO, VERSION, "| releases:", d.release.nunique(), "| years:", d.year.min(), "-", d.year.max(), "| rows:", len(d))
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

## By sexual identity, against CDC's published figures

CDC's 2025 tables have no breakdown by sexual identity, so the check is against 2023 (MMWR Suppl 73(4), Table 2) and 2021 (Data Summary & Trends Report). CDC's "LGBQ+" is `sexid2` 2 or 3 (`identity` here).

```python
from yrbs.design import proportion
ref_id = pd.read_csv("../reference/cdc_sexual_identity.csv")
lab = {1: "heterosexual", 2: "LGBQ+"}
out = []
for _, r in ref_id.iterrows():
    g = d[d.year == r.year]
    code = {v: k for k, v in lab.items()}[r.group]
    e = proportion(g, r.measure, domain=g.identity == code)
    lo, hi = e.ci()
    nd = 0 if r.year == 2021 else 1
    ok = round(100 * e.est, nd) == r.pct and (pd.isna(r.lo) or (round(100 * lo, nd) == r.lo and round(100 * hi, nd) == r.hi))
    out.append({**r.to_dict(), "here": round(100 * e.est, 2), "here_lo": round(100 * lo, 2), "here_hi": round(100 * hi, 2), "match": ok})
out = pd.DataFrame(out)
print(f"{out.match.sum()} of {len(out)} match")
out
```

## The single-year files against the combined file

Estimates, intervals and Ns for the measures by year, overall and by sex, from the single-year files and from CDC's combined file (pdt-yrbss's earlier data release, `data-2026-12-08.1`). Weights in 1991–1995 differ in the last digits, so the comparison allows 0.001 points. Before this analysis moved to the single-year files, the same section compared the 2025 combined file with the 2023 one (gate G2 in the plan): the 1991–2023 estimates were equal.

```python
import yrbs.measures
yrbs.measures.VERSION = "data-2026-12-08.1"     # the combined file, for this check only
combined, _ = load_measures()
yrbs.measures.VERSION = VERSION

def table(frame):
    t = pd.concat([by_year(frame, m, g) for m in MEASURES for g in (None, "sex")]).drop(columns="_est")
    return t.set_index(["measure", "group", "year"]).sort_index()
a, b = table(d), table(combined)
assert a.index.equals(b.index)
gap = (a[["pct", "lo", "hi"]] - b[["pct", "lo", "hi"]]).abs().max().max()
assert gap < 1e-3 and (a.n == b.n).all(), f"max gap {gap}"
print(f"{len(a)} estimates agree (max abs difference {gap:.1e} points; Ns identical)")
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
