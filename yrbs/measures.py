"""The outcome measures, as CDC defines them (Youth Health in Focus 2025, Table 1e), from pdt-yrbss.

Three of CDC's recodes aren't in the slice (pdt-yrbss #1), so they're derived here from the
questions. Since toolkit v0.6.0 the questions load as numbers (pdt-yrbss #3; the load
report says text_to_number).
"""
import pandas as pd

from .design import proportion

REPO = "/home/downey/pdt-yrbss"


def _yes(col):          # yes/no question: 1 Yes, 2 No
    return lambda d: d[col].map({1: True, 2: False}).astype("boolean")


def _qn(col):           # CDC's recode: 1 = the response of interest, 2 = otherwise
    return lambda d: d[col].map({1: True, 2: False}).astype("boolean")


# name: (variables, rule, label). Workarounds for pdt-yrbss #1 are marked.
# Variables use pdt-yrbss's lineage names (v0.6.0); CDC's names are in the comments.
MEASURES = {
    "sad": (["sad_or_hopeless_qn"], _qn("sad_or_hopeless_qn"), "Persistent sadness or hopelessness"),
    "considered": (["considered_suicide_qn"], _qn("considered_suicide_qn"), "Seriously considered suicide"),
    # pdt-yrbss #1: no qn28 in the slice; CDC codes q28 (suicide_plan) yes versus no.
    "plan": (["suicide_plan"], _yes("suicide_plan"), "Made a suicide plan"),
    # pdt-yrbss #1: no qn29; CDC codes q29 (attempted_suicide) >=1 time versus 0 times. Code 1 is "0 times".
    "attempt": (["attempted_suicide"], lambda d: d["attempted_suicide"].map({1: False, 2: True, 3: True, 4: True, 5: True}),
                "Attempted suicide"),
    # pdt-yrbss #1: no recode; CDC codes q84 (current_mental_health) most of the time or always (4, 5) versus the rest.
    "poor_mh": (["current_mental_health"], lambda d: d["current_mental_health"].map({1: False, 2: False, 3: False, 4: True, 5: True}),
                "Poor mental health, most of the time or always"),
    # Added to pdt-yrbss for #2 (commit 4edba86). CDC's qn30 (injurious_suicide_attempt_qn): "yes" out of all who answered,
    # including "did not attempt".
    "injured": (["injurious_suicide_attempt_qn"], _qn("injurious_suicide_attempt_qn"), "Injured in a suicide attempt"),
}


# Breakdowns: column -> {code: label}. sexid2 is CDC's computed sexual identity (2021 on).
GROUPS = {
    "sex": {1: "female", 2: "male"},
    "sexid2": {1: "heterosexual", 2: "gay, lesbian or bisexual", 3: "other or questioning"},
    # CDC's grouping in MMWR Suppl 73(4) and the Data Summary & Trends reports: LGBQ+ = sexid2 2 or 3.
    "identity": {1: "heterosexual", 2: "LGBQ+"},
}


def load_measures(extra=(), **kwargs):
    """Load the measures' variables with the design, and add one boolean column per measure."""
    from pdt import load
    names = ["sex", "grade", *extra] + sorted({v for vs, _, _ in MEASURES.values() for v in vs})
    result = load(REPO, names, table="national", design=True, **kwargs)
    d = result.data
    for m, (_, rule, _) in MEASURES.items():
        d[m] = rule(d).astype("boolean")
    if "sexid2" in d:
        d["identity"] = pd.to_numeric(d.sexid2).map({1: 1, 2: 2, 3: 2}).astype("Int64")
    return d, result


def by_year(d, measure, group=None):
    """Prevalence by year (and sex if group='sex'), as a frame of pct, lo, hi, n, df."""
    rows = []
    for year, g in d.groupby("year"):
        if g[measure].notna().sum() == 0:
            continue
        if group is not None and g[group].notna().sum() == 0:
            continue
        doms = [("all", None)] if group is None else [
            (lab, pd.to_numeric(g[group]) == code) for code, lab in GROUPS[group].items()]
        for lab, dom in doms:
            e = proportion(g, measure, domain=dom)
            lo, hi = e.ci()
            rows.append({"measure": measure, "year": int(year), "group": lab, "pct": 100 * e.est,
                         "lo": 100 * lo, "hi": 100 * hi, "se": 100 * e.se, "n": e.n, "df": e.df,
                         "_est": e})
    return pd.DataFrame(rows)
