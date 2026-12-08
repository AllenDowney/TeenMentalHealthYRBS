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

# Did teen mental health turn around?

The analysis in [`planning/plan.md`](../planning/plan.md): five measures of mental health and suicide risk among US high school students, from CDC's national YRBS, read through pdt-yrbss. The measures and their checks against CDC's published figures are in `reproduce.md`. Intervals are 95%, design-based (Taylor linearization, each year's design on its own; `yrbs/design.py`).

```python
import sys, subprocess
sys.path.insert(0, "..")
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from yrbs.measures import MEASURES, REPO, load_measures, by_year
from yrbs.design import difference

RELEASES = "current"     # sadc-2025: 1991-2025
commit = subprocess.run(["git", "-C", REPO, "rev-parse", "--short", "HEAD"], capture_output=True, text=True).stdout.strip()
dirty = subprocess.run(["git", "-C", REPO, "status", "--porcelain", "data", "metadata"], capture_output=True, text=True).stdout.strip()
assert not dirty, "pdt-yrbss has uncommitted data or metadata"
d, result = load_measures(releases=RELEASES)
assert d.year.max() == 2025, "needs sadc-2025"
print("pdt-yrbss", commit, "(uncommitted changes)" if dirty else "", "| releases:", sorted(d.release.unique()),
      "| years:", d.year.min(), "-", d.year.max())
LABEL = {m: lab for m, (_, _, lab) in MEASURES.items()}
```

## Estimates by year and sex

```python
est = pd.concat([by_year(d, m, g) for m in MEASURES for g in (None, "sex")], ignore_index=True)
est.to_csv("../data/estimates.csv", index=False)
wide = est.pivot_table(index="year", columns=["measure", "group"], values="pct").round(1)
wide
```

## Figure 1: persistent sadness or hopelessness, 1999–2025

```python
COLORS = {"all": "#444444", "female": "#c0392b", "male": "#2471a3"}

def series(ax, m, groups=("female", "all", "male")):
    for g in groups:
        s = est[(est.measure == m) & (est.group == g)]
        ax.fill_between(s.year, s.lo, s.hi, color=COLORS[g], alpha=0.15, lw=0)
        ax.plot(s.year, s.pct, "o-", color=COLORS[g], ms=3.5, lw=1.5, label={"all": "All students"}.get(g, g.capitalize()))
    ax.set_xlim(s.year.min() - 1, 2026)
    ax.grid(axis="y", alpha=0.3)
    for side in ("top", "right"):
        ax.spines[side].set_visible(False)

fig, ax = plt.subplots(figsize=(7, 4.2))
series(ax, "sad")
for y in (2011, 2019):
    ax.axvline(y, color="0.6", lw=0.8, ls=":")
ax.set_ylabel("Percent of high school students")
ax.set_ylim(0, 60)
ax.set_title("Felt so sad or hopeless almost every day for two weeks\nthat they stopped usual activities (past 12 months)", fontsize=10, loc="left")
ax.legend(frameon=False, loc="upper left")
ax.text(2026, 1, "CDC national YRBS via pdt-yrbss; 95% CIs", ha="right", fontsize=7, color="0.4")
fig.tight_layout()
fig.savefig("../figures/f1_sadness.png", dpi=150)
```

## Figure 2: suicide risk and poor mental health

```python
fig, axes = plt.subplots(2, 2, figsize=(9, 6.5), sharex=False)
for ax, m in zip(axes.flat, ["considered", "plan", "attempt", "poor_mh"]):
    series(ax, m)
    ax.set_title(LABEL[m], fontsize=10, loc="left")
    ax.set_ylim(0, None)
axes[0, 0].legend(frameon=False, fontsize=8)
axes[1, 1].set_xticks([2021, 2023, 2025])
fig.text(0.99, 0.005, "Each panel starts at its measure's first year. CDC national YRBS via pdt-yrbss; 95% CIs",
         ha="right", fontsize=7, color="0.4")
fig.tight_layout()
fig.savefig("../figures/f2_suicide_poor_mh.png", dpi=150)
```

## Table 1: changes, in percentage points

2025 against 2023 (CDC's comparison), 2021 (the peak) and single reference years: 2019 (before the pandemic), 2015, and 2011 (before the rise). Each difference treats the two years as independent samples; df is the smaller of the two years'. The reading rule is from the plan: "turned around" needs a 2023→2025 drop beyond sampling error and 2021 > 2023 > 2025.

```python
def get(m, g, y):
    r = est[(est.measure == m) & (est.group == g) & (est.year == y)]
    return r.iloc[0]["_est"] if len(r) else None

rows = []
for m in MEASURES:
    for g in ("all", "female", "male"):
        e25 = get(m, g, 2025)
        row = {"measure": LABEL[m], "group": g, "2025": round(100 * e25.est, 1)}
        for y in (2023, 2021, 2019, 2015, 2011):
            ey = get(m, g, y)
            if ey is None:
                row[f"vs {y}"] = ""
                continue
            diff, se, df, p = difference(ey, e25)
            from scipy import stats
            t = stats.t.ppf(0.975, df)
            row[f"vs {y}"] = f"{100*diff:+.1f} ({100*(diff-t*se):+.1f}, {100*(diff+t*se):+.1f})" + ("" if p < 0.05 else " ns")
        e23, e21 = get(m, g, 2023), get(m, g, 2021)
        drop_sig = difference(e23, e25)[3] < 0.05 and e25.est < e23.est
        mono = e21 is not None and e21.est > e23.est > e25.est
        row["reading"] = "turned around" if drop_sig and mono else ("fell, not monotone" if drop_sig else "no clear change")
        rows.append(row)
t1 = pd.DataFrame(rows)
t1.to_csv("../figures/t1_changes.csv", index=False)
t1
```

## Figure 3: how often mental health was not good, 2021–2025

All five answers, not only "most of the time or always", to see whether the distribution shifted as a whole.

```python
q = d[d.q84.notna() & d.year.isin([2021, 2023, 2025])].copy()
labels = ["Never", "Rarely", "Sometimes", "Most of the time", "Always"]
shares = []
for (y, s), g in q.groupby(["year", "sex"]):
    w = g.groupby("q84").design_weight.sum()
    shares.append((w / w.sum() * 100).rename((y, {1: "Female", 2: "Male"}[s])))
sh = pd.DataFrame(shares).fillna(0)
sh.columns = labels
fig, ax = plt.subplots(figsize=(7, 3.6))
left = np.zeros(len(sh))
cols = ["#d6eaf8", "#aed6f1", "#f5cba7", "#e59866", "#c0392b"]
ylab = [f"{s} {y}" for y, s in sh.index]
for c, col in zip(labels, cols):
    ax.barh(ylab, sh[c], left=left, color=col, label=c)
    left += sh[c].to_numpy()
ax.invert_yaxis()
ax.set_xlabel("Percent (weighted)")
ax.legend(ncol=5, fontsize=7, frameon=False, loc="lower center", bbox_to_anchor=(0.5, 1.0))
for side in ("top", "right"):
    ax.spines[side].set_visible(False)
fig.tight_layout()
fig.savefig("../figures/f3_poor_mh_distribution.png", dpi=150)
sh.round(1)
```

## Table 2: response rates, and how much nonresponse it would take

The weights adjust for school traits and the grade, sex and race margins, not for mental health. So the sample can't show whether the 2025 respondents were less sad than the 2025 nonrespondents. What it can say: if 2023's respondents represented their year, how much sadder than 2025's respondents would 2025's nonrespondents (by the overall rate) have to be for the drop to vanish? With overall response rate r, the population prevalence is p + (1 − r)·gap, so the gap needed is the drop divided by (1 − r).

```python
rr = pd.read_csv("../reference/cdc_response_rates.csv")
print(rr[["year", "school", "student", "overall", "usable"]].to_string(index=False))
r25 = rr.set_index("year").loc[2025, "overall"] / 100
bound = []
for m in MEASURES:
    a, b = get(m, "all", 2023), get(m, "all", 2025)
    drop = 100 * (a.est - b.est)
    bound.append({"measure": LABEL[m], "drop 2023-25": round(drop, 1),
                  "nonrespondent gap needed (points)": round(drop / (1 - r25), 1)})
pd.DataFrame(bound)
```

## Exploratory: by grade

Not used for any headline claim (plan, E6).

```python
gr = []
for m in ("sad", "considered"):
    for y in (2019, 2021, 2023, 2025):
        g = d[d.year == y]
        for k in (1, 2, 3, 4):
            from yrbs.design import proportion
            e = proportion(g, m, domain=g.grade == k)
            gr.append({"measure": m, "year": y, "grade": f"{k + 8}th", "pct": round(100 * e.est, 1)})
pd.DataFrame(gr).pivot_table(index=["measure", "grade"], columns="year", values="pct")
```
