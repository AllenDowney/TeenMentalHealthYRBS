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
import sys
sys.path.insert(0, "..")
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from yrbs.measures import MEASURES, REPO, VERSION, load_measures, by_year
from yrbs.design import difference

d, result = load_measures(extra=["sexid2", "current_mental_health"])
assert d.year.nunique() == 18 and d.year.max() == 2025, "needs all 18 surveys, 1991-2025"
print(REPO, VERSION, "| releases:", d.release.nunique(),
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
        ax.plot(s.year, s.pct, "o-", color=COLORS[g], ms=3.5, lw=1.5, label={"all": "All students", "female": "Girls", "male": "Boys"}[g])
    ax.set_xlim(s.year.min() - 1, 2026)
    ax.grid(axis="y", alpha=0.3)
    for side in ("top", "right"):
        ax.spines[side].set_visible(False)

fig, ax = plt.subplots(figsize=(7, 4.2))
series(ax, "sad")
ax.set_ylabel("Percent of high school students")
ax.set_ylim(0, 60)
ax.set_title("Felt so sad or hopeless almost every day for two weeks\nthat they stopped usual activities (past 12 months)", fontsize=10, loc="left")
ax.legend(frameon=False, loc="upper left")
ax.text(2026, 1, "Source: CDC Youth Risk Behavior Survey, high school students. Bands: 95% intervals", ha="right", fontsize=7, color="0.4")
fig.tight_layout()
fig.savefig("../figures/f1_sadness.png", dpi=150)
```

## Figure 2: suicide risk

```python
fig, axes = plt.subplots(1, 3, figsize=(10, 3.7))
for ax, m in zip(axes, ["considered", "plan", "attempt"]):
    series(ax, m)
    ax.set_title(LABEL[m] + ",\npast 12 months", fontsize=9, loc="left")
    ax.set_ylim(0, None)
axes[0].set_ylabel("Percent of high school students")
axes[0].legend(frameon=False, fontsize=8)
fig.text(0.99, 0.01, "Vertical scales differ. Source: CDC Youth Risk Behavior Survey. Bands: 95% intervals",
         ha="right", fontsize=7, color="0.4")
fig.tight_layout(rect=(0, 0.03, 1, 1))
fig.savefig("../figures/f2_suicide.png", dpi=150)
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
q = d[d.current_mental_health.notna() & d.year.isin([2021, 2023, 2025])].copy()
labels = ["Never", "Rarely", "Sometimes", "Most of the time", "Always"]
shares = []
for (y, s), g in q.groupby(["year", "sex"]):
    w = g.groupby("current_mental_health").design_weight.sum()
    shares.append((w / w.sum() * 100).rename((y, {1: "Girls", 2: "Boys"}[s])))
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
ax.set_xlabel("Percent of students")
ax.set_title("How often was your mental health not good in the past 30 days?", fontsize=10, loc="left", pad=22)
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

## By sexual identity, 2015–2025

The national survey has asked about sexual identity since 2015. In 2021 CDC added two answers, "I describe my sexual identity some other way" and "I do not know what this question is asking", and reworded "Not sure". So the groups in 2015–2019 aren't quite the same as in 2021–2025, and a change from 2019 to 2021 mixes a change in students with a change in the question. Groups follow CDC: heterosexual, and LGBQ+ (gay, lesbian, bisexual, questioning, or another identity; `sexid2` 2 or 3; "Not sure" in 2015–2019 counts as questioning). The reproduce notebook checks this grouping against CDC's 2021 and 2023 figures. Transgender identity is in its own section below, for 2023 only.

```python
ID = ("heterosexual", "LGBQ+")
eid = pd.concat([by_year(d[d.year >= 2015], m, "identity") for m in MEASURES], ignore_index=True)
eid.pivot_table(index=["measure", "group"], columns="year", values="pct").round(1)
```

Changes to 2025, in percentage points with 95% intervals:

```python
from scipy import stats
rows = []
for m in MEASURES:
    for g in ID:
        e = {y: eid[(eid.measure == m) & (eid.group == g) & (eid.year == y)].iloc[0]["_est"] for y in (2021, 2023, 2025)
             if len(eid[(eid.measure == m) & (eid.group == g) & (eid.year == y)])}
        row = {"measure": LABEL[m], "group": g, "2023": round(100 * e[2023].est, 1), "2025": round(100 * e[2025].est, 1)}
        for y in (2023, 2021):
            if y in e:
                diff, se, df, p = difference(e[y], e[2025])
                t = stats.t.ppf(0.975, df)
                row[f"vs {y}"] = f"{100*diff:+.1f} ({100*(diff-t*se):+.1f}, {100*(diff+t*se):+.1f})" + ("" if p < 0.05 else " ns")
        rows.append(row)
t3 = pd.DataFrame(rows)
t3.to_csv("../figures/t3_identity_changes.csv", index=False)
t3
```

### Did the mix change?

If fewer students identify as LGBQ+ in 2025, the overall rate could fall with no change within either group. The weighted LGBQ+ share by year, and the 2025 overall rate recomputed with 2023's shares:

```python
from yrbs.design import proportion
d["_lgbq"] = (d.identity == 2).astype("boolean").where(d.identity.notna())
share = {y: proportion(d[d.year == y], "_lgbq") for y in (2015, 2017, 2019, 2021, 2023, 2025)}
for y, e in share.items():
    lo, hi = e.ci()
    print(f"{y}: LGBQ+ {100*e.est:.1f}% ({100*lo:.1f}-{100*hi:.1f}); identity missing {100*d[d.year == y].identity.isna().mean():.1f}% (unweighted)")
diff, se, df, p = difference(share[2023], share[2025])
print(f"change 2023-25: {100*diff:+.1f} points, p = {p:.3f}")

def pct(m, g, y):
    return eid[(eid.measure == m) & (eid.group == g) & (eid.year == y)].iloc[0].pct

mix = []
for m in MEASURES:
    s23, s25 = share[2023].est, share[2025].est
    actual = (1 - s25) * pct(m, "heterosexual", 2025) + s25 * pct(m, "LGBQ+", 2025)
    fixed = (1 - s23) * pct(m, "heterosexual", 2025) + s23 * pct(m, "LGBQ+", 2025)
    base = (1 - s23) * pct(m, "heterosexual", 2023) + s23 * pct(m, "LGBQ+", 2023)
    mix.append({"measure": LABEL[m], "drop 2023-25": round(base - actual, 1),
                "from the shift in mix": round(fixed - actual, 1), "within groups": round(base - fixed, 1)})
pd.DataFrame(mix)
```

These use students who answered the identity question; the rows can differ a little from the overall figures in T1.

### Figure 4: sadness and considering suicide by sexual identity

```python
fig, axes = plt.subplots(1, 2, figsize=(8, 3.6), sharey=True)
IDC = {"heterosexual": "#7f7f7f", "LGBQ+": "#8e44ad"}
for ax, m in zip(axes, ["sad", "considered"]):
    for g in ID:
        s = eid[(eid.measure == m) & (eid.group == g)]
        # No line from 2019 to 2021, when the answer options changed
        for part, label in ((s[s.year <= 2019], g), (s[s.year >= 2021], None)):
            ax.errorbar(part.year, part.pct, yerr=[part.pct - part.lo, part.hi - part.pct], fmt="o-", color=IDC[g], capsize=3, ms=4, label=label)
    ax.set_title(LABEL[m], fontsize=10, loc="left")
    ax.set_xticks([2015, 2017, 2019, 2021, 2023, 2025]); ax.set_ylim(0, 80); ax.grid(axis="y", alpha=0.3)
    for side in ("top", "right"):
        ax.spines[side].set_visible(False)
axes[0].set_ylabel("Percent of students in each group")
axes[0].legend(frameon=False, fontsize=8)
fig.text(0.99, 0.01, "LGBQ+: gay, lesbian, bisexual, questioning or another identity. Source: CDC Youth Risk Behavior Survey. Bars: 95% intervals",
         ha="right", fontsize=7, color="0.4")
fig.tight_layout(rect=(0, 0.03, 1, 1))
fig.savefig("../figures/f4_identity.png", dpi=150)
```

### Transgender identity, 2023

The national survey first asked whether students are transgender in 2023 (Q65). These are the estimates for students who answered yes and no; the other answers are "not sure" and "don't know what this question is asking".

```python
d23, _ = load_measures(extra=["transgender"], waves=[2023])
print(f"answered: {d23.transgender.notna().sum()} of {len(d23)}")
rows = []
for m in MEASURES:
    for code, group in ((2, "transgender"), (1, "not transgender")):
        e = proportion(d23, m, domain=d23.transgender == code)
        lo, hi = e.ci()
        rows.append({"measure": LABEL[m], "group": group, "pct": round(100 * e.est, 1),
                     "lo": round(100 * lo, 1), "hi": round(100 * hi, 1), "n": e.n})
pd.DataFrame(rows)
```

### Transgender identity in 2025: not used

CDC's 2025 combined file has answers to the transgender question (`transgender` in `load`; Q63 in 2025) for 3,370 of 10,710 students. The 2025 single-year file leaves the question out, so `load` reads this table from the combined file. Who answered is set by cluster, not by student: in 41 of 2025's 55 PSUs no one answered, and answering doesn't differ much by grade or sex. That looks like the question was left off in many schools' questionnaires. CDC's [FAQ](https://www.cdc.gov/yrbs/faq/index.html) says it "was removed in the 2025 cycle", without saying when or why. In February 2025, CDC told [STAT](https://www.statnews.com/2025/02/25/cdc-will-no-longer-process-transgender-data/) that it would no longer process transgender identity data, to comply with an executive order, and that the survey was being modified. The [2025 questionnaire](https://www.cdc.gov/yrbs/media/pdf/2025/2025-YRBS-national-HS-questionnaire508.pdf) CDC published still has the question. Removal partway through data collection would fit this pattern, but we haven't found a source that says so. So the 2025 answers can't be treated as a national sample, and this analysis doesn't compare 2025 with 2023.

```python
from pdt import load
t = load(REPO, ["transgender", "sex", "grade"], table="national", waves=[2025], design=True,
         version=VERSION).data
t["answered"] = t.transgender.notna()
by_psu = t.groupby(["design_strata", "design_psu"]).answered.mean()
print(f"answered: {t.answered.sum()} of {len(t)}; PSUs: {len(by_psu)}, none answered in {(by_psu == 0).sum()}, all in {(by_psu == 1).sum()}")
print(t.groupby("grade").answered.mean().round(3).to_dict(), t.groupby("sex").answered.mean().round(3).to_dict())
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
