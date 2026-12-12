"""Main analysis, as frozen in FREEZE.txt (with DEVIATIONS.md). Usage: python src/analysis.py [deriveddir] [outdir]"""
import json, re, sys, os
import numpy as np, pandas as pd
from scipy.optimize import curve_fit
sys.path.insert(0, os.path.dirname(__file__))
from estimators import ace, ace1, chao1, chao1_ci, bootstrap

DER = sys.argv[1] if len(sys.argv) > 1 else "data/derived"   # author-free tables from src/derive.py
OUT = sys.argv[2] if len(sys.argv) > 2 else "results"
os.makedirs(OUT, exist_ok=True)

# ---------- genus sets ----------
taxa = pd.read_csv(os.path.join(DER, "taxa_genera.csv"), keep_default_na=False, na_values={"year": [""]})
taxa = taxa[taxa["rnk"] == 5].copy()
taxa["ichno_form"] = taxa["flg"].str.contains("I") | taxa["flg"].str.contains("F")
taxa["valid"] = taxa["tdf"] == ""
n_noyear = int(taxa["year"].isna().sum())
base = taxa[~taxa["ichno_form"] & taxa["year"].notna()].copy()
base["year"] = base["year"].astype(int)
base = base.sort_values("year")
V = base[base["valid"] & ~base["in_avialae"] & ~base["in_aves"]].drop_duplicates("nam")  # D1 birds = Avialae U Aves; D4 dedupe
V_aves = base[base["valid"] & ~base["in_aves"]].drop_duplicates("nam")
N_all = base[~base["in_avialae"] & ~base["in_aves"]].drop_duplicates("nam")
sets = {"V": V, "V_aves": V_aves, "N_all": N_all}
YEARS = np.arange(1824, 2026)
cum = {k: np.array([(s["year"] <= y).sum() for y in YEARS]) for k, s in sets.items()}
per_year = pd.DataFrame({"year": YEARS, **{f"named_{k}": np.diff(np.r_[0, c]) for k, c in cum.items()},
                         **{f"cum_{k}": c for k, c in cum.items()}})
# 2026 to date descriptively
extra2026 = {k: int((s["year"] == 2026).sum()) for k, s in sets.items()}
per_year.to_csv(f"{OUT}/genera_per_year.csv", index=False)
V[["oid", "nam", "year"]].sort_values(["year", "nam"]).to_csv(f"{OUT}/genera_V.csv", index=False)
N = lambda k, y: int(cum[k][YEARS == y][0])

# ---------- abundances ----------
occ = pd.read_csv(os.path.join(DER, "occurrences.csv"))
occ["pby"] = pd.to_numeric(occ["pby"], errors="coerce")
vnames = set(V["nam"])
occV = occ[occ["genus"].isin(vnames)]
n_occ_unmatched_pby = int(occV["pby"].isna().sum())
vyear = dict(zip(V["nam"], V["year"]))

UNITCOL = {"occ": None, "coll": "cid", "ref": "rid"}   # "ref" (distinct references) is post-hoc, from referee R1

def abund(Y, unit="occ", floor=True):
    names = [g for g, y in vyear.items() if y <= Y]
    o = occV[occV["pby"] <= Y]
    c = o.groupby("genus").size() if unit == "occ" else o.groupby("genus")[UNITCOL[unit]].nunique()
    a = np.array([int(c.get(g, 0)) for g in names])
    return np.maximum(a, 1) if floor else a[a > 0]

def estimate(Y, unit="occ", boot=True, floor=True):
    a = abund(Y, unit, floor)
    f1, f2 = int((a == 1).sum()), int((a == 2).sum())
    c1, lo, hi = chao1_ci(a)
    r = dict(Y=int(Y), unit=unit, floor=floor, S_obs=int(len(a)), n=int(a.sum()), f1=f1, f2=f2,
             WD=ace1(a), WD_estimates_form=ace1(a, form="estimates"), ACE=ace(a), Chao1=c1, Chao1_lo=lo, Chao1_hi=hi)
    if boot:
        b = bootstrap(a)
        for k in ("WD", "ACE"):
            se = b[k]["se"]
            r.update({f"{k}_se": se, f"{k}_lo": r[k] - 1.96 * se, f"{k}_hi": r[k] + 1.96 * se,
                      f"{k}_pct_lo": b[k]["pct"][0], f"{k}_pct_hi": b[k]["pct"][1]})
    return r

# ---------- WD06 curves ----------
def wd_curve(x, b0, b1, b2, K=1844.0):
    return K / (1 + np.exp(-(b0 + b1 * (x - b2))))
CURVES = {"W": (-1.05, 0.034, 2006), "U": (0.23, 0.024, 2066)}

def logistic_fit(K, Ylast, weighted):
    x = YEARS[YEARS <= Ylast].astype(float); y = cum["V"][YEARS <= Ylast].astype(float)
    f = lambda x, a, b: K / (1 + np.exp(-(a + b * (x - 2000))))
    sigma = 1 / np.sqrt(x - 1823) if weighted else None
    (a, b), _ = curve_fit(f, x, y, p0=(-1, 0.03), sigma=sigma, maxfev=20000)
    yr = lambda p: 2000 + (np.log(p / (1 - p)) - a) / b
    return dict(K=K, a=float(a), b=float(b), f=lambda xx: f(np.asarray(xx, float), a, b),
                y50=float(yr(.5)), y75=float(yr(.75)), y90=float(yr(.9)))

res = {"n_names_no_year": n_noyear, "n_occ_V_no_pby": n_occ_unmatched_pby, "named_2026_to_date": extra2026,
       "set_sizes_2025": {k: N(k, 2025) for k in sets}}

# ---------- C1 reproduce 2006 ----------
e05 = estimate(2005)
rate_9005 = (N("V", 2005) - N("V", 1989)) / 16
fit05 = {w: logistic_fit(1844.0, 2005, w == "weighted") for w in ("unweighted", "weighted")}
res["C1"] = dict(
    a_N_V_2005=N("V", 2005), a_N_V_2006=N("V", 2006), a_N_all_2005=N("N_all", 2005),
    a_PASS=bool(448 <= N("V", 2005) <= 606),
    b_rate_1990_2005=rate_9005, b_PASS=bool(14.8 * 0.75 <= rate_9005 <= 14.8 * 1.25),
    c_estimates_2005=e05, c_PASS=bool(1229 <= e05["WD"] <= 2766),
    d_fit_K1844={w: {k: v for k, v in d.items() if k != "f"} for w, d in fit05.items()})

# ---------- C2 hindcast 1990 ----------
e89 = estimate(1989)
actual_9005 = N("V", 2005) - N("V", 1989)
c2 = dict(estimates_1989=e89, actual_named_1990_2005=actual_9005, N_V_1989=N("V", 1989))
for w in ("unweighted", "weighted"):
    ft = logistic_fit(e89["WD"], 1989, w == "weighted")
    pred = float(ft["f"](2005) - ft["f"](1989))
    c2[w] = dict(**{k: v for k, v in ft.items() if k != "f"}, pred_1990_2005=pred, ratio=actual_9005 / pred)
naive = (N("V", 1989) - N("V", 1979)) / 10 * 16
c2["naive"] = dict(rate=naive / 16, pred_1990_2005=naive, ratio=actual_9005 / naive)
c2["skill_weighted"] = bool(0.75 <= c2["weighted"]["ratio"] <= 1.25)
res["C2"] = c2

# ---------- T1 forecast vs actual ----------
def verdict(r):
    return "on track" if 0.75 <= r <= 1.25 else ("discovery outran the forecast" if r > 1.25 else "discovery fell behind")
t1 = {}
for k in ("V", "N_all", "V_aves"):
    A = N(k, 2025) - N(k, 2005)
    row = {"actual_2006_2025": A, "actual_cum_2025": N(k, 2025)}
    for c, p in CURVES.items():
        ip = float(wd_curve(2025, *p) - wd_curve(2005, *p))
        row[c] = dict(pred_increment=ip, pred_level_2025=float(wd_curve(2025, *p)), ratio=A / ip, verdict=verdict(A / ip))
    row["R"] = dict(pred_increment=240.0, ratio=A / 240, verdict=verdict(A / 240))
    t1[k] = row
# post-hoc (referee R1): strict set without known junk, silesaurids and borderline paravians
siles = set(taxa.loc[taxa["in_silesauridae"], "oid"])
BORDER = ["Anchiornis", "Xiaotingia", "Eosinopteryx", "Serikornis", "Caihong", "Yi", "Ambopteryx",
          "Scansoriopteryx", "Epidexipteryx", "Rahonavis", "Balaur",
          "Zhongornis", "Pedopenna", "Overoraptor"]   # last three added after referee R2
JUNK = ["Himeoolithus", "Sauropus"]   # an oogenus and an ichnogenus lacking PBDB's F/I flags
Vs = V[~V["oid"].isin(siles) & ~V["nam"].isin(BORDER + JUNK)]
cum["V_strict"] = np.array([(Vs["year"] <= y).sum() for y in YEARS])
A = N("V_strict", 2025) - N("V_strict", 2005)
t1["V_strict_posthoc"] = dict(n_removed=int(len(V) - len(Vs)), actual_2006_2025=A,
                              W_ratio=A / float(wd_curve(2025, *CURVES["W"]) - wd_curve(2005, *CURVES["W"])))
yW = float(wd_curve(2025, *CURVES["W"])); iW = yW - float(wd_curve(2005, *CURVES["W"]))
t1["robustness_W"] = dict(
    increments_frozen=t1["V"]["W"]["ratio"],
    increments_scaled_to_WD06_criteria=(N("V", 2025) - N("V", 2005)) * 527 / N("V", 2005) / iW,
    levels_2025_PBDB_vs_curve=N("V", 2025) / yW,
    levels_2025_in_WD06_units=(N("V", 2025) * 527 / N("V", 2005)) / (527 + iW))
res["T1"] = t1
res["T1"]["annual_rate_V_2006_2025"] = (N("V", 2025) - N("V", 2005)) / 20

# ---------- T2 / T3 ----------
e25 = estimate(2025); e25c = estimate(2025, "coll")
rng = []
for unit in ("occ", "coll", "ref"):
    for fl in (True, False):
        e = estimate(2025, unit, boot=False, floor=fl)
        for k in ("Chao1", "ACE", "WD", "WD_estimates_form"):
            rng.append(dict(unit=unit, floor=fl, estimator=k, value=e[k]))
pd.DataFrame(rng).to_csv(f"{OUT}/total_2025_sensitivity.csv", index=False)
res["T2_range_2025"] = dict(min=min(r["value"] for r in rng), max=max(r["value"] for r in rng),
                            occ_floor_min=min(r["value"] for r in rng if r["unit"] == "occ"),
                            occ_floor_max=max(r["value"] for r in rng if r["unit"] == "occ"))
res["T2"] = dict(occ=e25, coll=e25c,
                 rejected_too_low=bool(e25["WD_lo"] > 1844 or N("V", 2025) > 1844),
                 rejected_too_high=bool(e25["WD_hi"] < 1844),
                 frac_known_2025=N("V", 2025) / e25["WD"])
cuts = sorted(set(list(range(1950, 2026, 5)) + [1989, 2005]))
t3 = [estimate(Y, boot=False) for Y in cuts] + [dict(estimate(Y, "coll", boot=False)) for Y in cuts]
pd.DataFrame(t3).to_csv(f"{OUT}/estimates_by_cut.csv", index=False)
def singleton_mix(Y):   # post-hoc (referee R1): who are the singletons at each cut?
    names = [g for g, y in vyear.items() if y <= Y]
    a = abund(Y); yr = np.array([vyear[g] for g in names]); old = yr <= Y - 15
    return dict(Y=Y, share_f1_from_young=float(((a == 1) & ~old).sum() / (a == 1).sum()),
                singleton_share_old=float(((a == 1) & old).sum() / old.sum()),
                singleton_share_young=float(((a == 1) & ~old).sum() / (~old).sum()))
def matured(Ycut, Ylit):   # post-hoc (referee R2): genera known at Ycut, abundances from literature to Ylit
    names = [g for g, y in vyear.items() if y <= Ycut]
    c = occV[occV["pby"] <= Ylit].groupby("genus").size()
    a = np.maximum(np.array([int(c.get(g, 0)) for g in names]), 1)
    return dict(genera_known_at=Ycut, literature_to=Ylit, S_obs=int(len(a)), WD=ace1(a), ACE=ace(a), Chao1=chao1(a))
res["T3_matured_posthoc"] = [matured(c, l) for c, l in ((1989, 1989), (1989, 2005), (1989, 2025),
                                                       (2005, 2005), (2005, 2015), (2005, 2025))]
res["T3_singletons_posthoc"] = [singleton_mix(Y) for Y in (1989, 2005, 2025)]
res["T3"] = dict(WD_ratio_2025_2005=e25["WD"] / e05["WD"], ACE_ratio=e25["ACE"] / e05["ACE"],
                 Chao1_ratio=e25["Chao1"] / e05["Chao1"])

# ---------- T4 re-forecast ----------
t4 = {}
for w in ("unweighted", "weighted"):
    ft = logistic_fit(e25["WD"], 2025, w == "weighted")
    t4[w] = {k: v for k, v in ft.items() if k != "f"}
    t4[w]["pred_2026_2035"] = float(ft["f"](2035) - ft["f"](2025))
    for nm in ("ACE", "Chao1"):
        f2 = logistic_fit(e25[nm], 2025, w == "weighted")
        t4[w][f"y50_K{nm}"] = f2["y50"]; t4[w][f"y90_K{nm}"] = f2["y90"]
rate = (N("V", 2025) - N("V", 2015)) / 10
t4["baseline_rate_2016_2025"] = rate
t4["baseline_year_reach_WD"] = 2025 + (e25["WD"] - N("V", 2025)) / rate
t4["baseline_year_reach_1844"] = 2025 + (1844 - N("V", 2025)) / rate
res["T4"] = t4

json.dump(res, open(f"{OUT}/results.json", "w"), indent=1, default=float)
print(json.dumps(res, indent=1, default=float))
