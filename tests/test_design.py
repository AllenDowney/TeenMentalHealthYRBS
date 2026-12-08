"""Checks of yrbs.design against a simulated stratified cluster design."""
import numpy as np
import pandas as pd

from yrbs.design import difference, proportion


def population(rng, strata=10, psus=40, per=200):
    """A population of PSUs in strata, with PSU-level variation in the outcome (clustering)."""
    rows = []
    for h in range(strata):
        for c in range(psus):
            p = np.clip(0.3 + 0.05 * h / strata + rng.normal(0, 0.08), 0.01, 0.99)
            rows.append(pd.DataFrame({"h": h, "c": c, "y": rng.random(per) < p,
                                      "girl": rng.random(per) < 0.5}))
    return pd.concat(rows, ignore_index=True)


def sample(pop, rng, take=4, frac=0.3):
    """Two-stage sample: `take` PSUs per stratum with equal probability, then a fraction of students."""
    parts = []
    for h, g in pop.groupby("h"):
        psus = g.c.unique()
        chosen = rng.choice(psus, take, replace=False)
        for c in chosen:
            s = g[g.c == c].sample(frac=frac, random_state=int(rng.integers(1 << 31)))
            parts.append(s.assign(design_weight=len(psus) / take / frac))
    out = pd.concat(parts, ignore_index=True)
    return out.rename(columns={"h": "design_strata", "c": "design_psu"})


def test_se_matches_sampling_variation():
    rng = np.random.default_rng(1)
    pop = population(rng)
    ests, ses, girls, gses = [], [], [], []
    for _ in range(300):
        s = sample(pop, rng)
        e = proportion(s, "y")
        ests.append(e.est); ses.append(e.se)
        g = proportion(s, "y", domain=s.girl)
        girls.append(g.est); gses.append(g.se)
    # With-replacement linearization overstates a little when 4 of 40 PSUs are drawn without
    # replacement (fpc 0.9); the mean SE should be within about 15% of the empirical SD.
    assert 0.85 < np.mean(ses) / np.std(ests) < 1.2
    assert 0.85 < np.mean(gses) / np.std(girls) < 1.2
    assert abs(np.mean(ests) - pop.y.mean()) < 0.01


def test_domain_keeps_rows_in_the_design():
    rng = np.random.default_rng(2)
    s = sample(population(rng), rng)
    whole = proportion(s, "y", domain=s.girl)
    dropped = proportion(s[s.girl].copy(), "y")
    assert abs(whole.est - dropped.est) < 1e-12
    assert whole.n == dropped.n


def test_difference_of_independent_estimates():
    rng = np.random.default_rng(3)
    pop = population(rng)
    a = proportion(sample(pop, rng), "y")
    b = proportion(sample(pop, rng), "y")
    d, se, df, p = difference(a, b)
    assert abs(se ** 2 - a.se ** 2 - b.se ** 2) < 1e-15
    assert 0 <= p <= 1


def test_missing_outcomes_are_left_out():
    rng = np.random.default_rng(4)
    s = sample(population(rng), rng)
    s["y2"] = s.y.astype("boolean")
    s.loc[s.index[::5], "y2"] = pd.NA
    e = proportion(s, "y2")
    assert e.n == s.y2.notna().sum()


def test_logit_interval_is_inside_zero_one_and_near_wald():
    from yrbs.design import Estimate
    e = Estimate(0.05, 0.02, 40, 1000)
    lo, hi = e.ci()
    assert 0 < lo < 0.05 < hi < 1
    e = Estimate(0.4, 0.01, 40, 10000)
    (a, b), (c, d) = e.ci(), e.ci(method="wald")
    assert abs(a - c) < 0.001 and abs(b - d) < 0.001
