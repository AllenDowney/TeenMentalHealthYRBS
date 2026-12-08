"""Design-based estimates for YRBS: weighted proportions with Taylor-linearized variances.

The design is stratified and clustered: PSUs within strata, treated as sampled with
replacement (the first-stage approximation SUDAAN uses for YRBS). Each survey year is its
own design; a pooled estimate nests strata in year.
"""
from dataclasses import dataclass

import numpy as np
import pandas as pd
from scipy import stats


@dataclass
class Estimate:
    est: float      # proportion, 0-1
    se: float
    df: int         # PSUs minus strata
    n: int          # unweighted cases in the denominator

    def ci(self, level=0.95, method="logit"):
        """The interval: on the logit scale (SUDAAN's default for proportions), or Wald."""
        t = stats.t.ppf(0.5 + level / 2, self.df)
        if method == "wald":
            return self.est - t * self.se, self.est + t * self.se
        p = self.est
        if p <= 0 or p >= 1:
            return p, p
        half = t * self.se / (p * (1 - p))
        lo, hi = np.log(p / (1 - p)) - half, np.log(p / (1 - p)) + half
        return 1 / (1 + np.exp(-lo)), 1 / (1 + np.exp(-hi))


def _linearized_var(z, w, strata, psu):
    """Variance of a weighted total of z (already linearized), PSUs with replacement within strata."""
    df = pd.DataFrame({"zw": z * w, "h": strata, "c": psu})
    tot = df.groupby(["h", "c"], sort=False)["zw"].sum().reset_index()
    var = 0.0
    for _, g in tot.groupby("h", sort=False):
        nh = len(g)
        if nh < 2:
            raise ValueError(f"a stratum with {nh} PSU; collapse strata first")
        var += nh / (nh - 1) * ((g.zw - g.zw.mean()) ** 2).sum()
    return var


def proportion(frame, outcome, weight="design_weight", strata="design_strata", psu="design_psu",
               domain=None):
    """Weighted proportion of outcome == True among rows where outcome isn't null.

    `domain` is a boolean Series selecting a subpopulation (e.g. girls); rows outside it
    stay in the design with z = 0, which is what a domain estimate needs: subsetting the
    frame first would drop PSUs with no cases in the domain and misstate the variance.
    The denominator is the students in the domain who answered (CDC's; no imputation).
    A cluster is (stratum, PSU): in 1991 and 2023 PSU codes repeat across strata
    (pdt-yrbss #8). Pass one year's rows, or make strata unique across years.
    """
    y = frame[outcome]
    inside = y.notna()
    if domain is not None:
        inside &= domain.fillna(False).astype(bool)
    w = frame[weight].to_numpy(float)
    d = inside.to_numpy(bool)
    yv = np.where(d, y.fillna(False).astype(float).to_numpy(), 0.0)
    wd = (w * d).sum()
    p = (w * d * yv).sum() / wd
    z = d * (yv - p) / wd
    var = _linearized_var(z, w, frame[strata].to_numpy(), frame[psu].to_numpy())
    npsu = frame.groupby([strata, psu]).ngroups
    nstr = frame[strata].nunique()
    return Estimate(p, np.sqrt(var), npsu - nstr, int(d.sum()))


def difference(a, b):
    """b - a for estimates from independent samples (two survey years): CDC's design-adjusted t test.

    Returns (difference, se, df, p) with df the smaller of the two (a conservative choice).
    """
    diff = b.est - a.est
    se = np.sqrt(a.se ** 2 + b.se ** 2)
    df = min(a.df, b.df)
    p = 2 * stats.t.sf(abs(diff) / se, df)
    return diff, se, df, p
