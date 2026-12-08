"""The outcome measures, as CDC defines them (Youth Health in Focus 2025, Table 1e), from pdt-yrbss.

Three of CDC's recodes aren't in the slice (pdt-yrbss #1), so they're derived here from the
questions. The questions load as text codes (pdt-yrbss #3).
"""
import pandas as pd

from .design import proportion

REPO = "/home/downey/pdt-yrbss"


def _yes(col):          # yes/no question: "1" Yes, "2" No
    return lambda d: d[col].map({"1": True, "2": False})


def _qn(col):           # CDC's recode: 1 = the response of interest, 2 = otherwise
    return lambda d: d[col].map({1: True, 2: False}).astype("boolean")


# name: (variables, rule, label). Workarounds for pdt-yrbss #1 are marked.
MEASURES = {
    "sad": (["qn26"], _qn("qn26"), "Persistent sadness or hopelessness"),
    "considered": (["qn27"], _qn("qn27"), "Seriously considered suicide"),
    # pdt-yrbss #1: no qn28 in the slice; CDC codes yes versus no.
    "plan": (["q28"], _yes("q28"), "Made a suicide plan"),
    # pdt-yrbss #1: no qn29; CDC codes >=1 time versus 0 times. Code "1" is "0 times".
    "attempt": (["q29"], lambda d: d["q29"].map({"1": False, "2": True, "3": True, "4": True, "5": True}),
                "Attempted suicide"),
    # pdt-yrbss #1: no recode; CDC codes most of the time or always (4, 5) versus the rest.
    "poor_mh": (["q84"], lambda d: d["q84"].map({"1": False, "2": False, "3": False, "4": True, "5": True}),
                "Poor mental health, most of the time or always"),
}


def load_measures(**kwargs):
    """Load the measures' variables with the design, and add one boolean column per measure."""
    from pdt import load
    names = ["sex", "grade"] + sorted({v for vs, _, _ in MEASURES.values() for v in vs})
    result = load(REPO, names, table="national", design=True, **kwargs)
    d = result.data
    for m, (_, rule, _) in MEASURES.items():
        d[m] = rule(d).astype("boolean")
    return d, result


def by_year(d, measure, group=None):
    """Prevalence by year (and sex if group='sex'), as a frame of pct, lo, hi, n, df."""
    rows = []
    for year, g in d.groupby("year"):
        if g[measure].notna().sum() == 0:
            continue
        doms = [("all", None)] if group is None else [
            (lab, g[group] == code) for code, lab in ((1, "female"), (2, "male"))]
        for lab, dom in doms:
            e = proportion(g, measure, domain=dom)
            lo, hi = e.ci()
            rows.append({"measure": measure, "year": int(year), "group": lab, "pct": 100 * e.est,
                         "lo": 100 * lo, "hi": 100 * hi, "se": 100 * e.se, "n": e.n, "df": e.df,
                         "_est": e})
    return pd.DataFrame(rows)
