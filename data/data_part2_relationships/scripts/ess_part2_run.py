"""Part 2 ESS analysis on ESS6 (2012) and ESS11 (2023) integrated files.
Ukraine vs 10 control countries; weighted shares (pspwght), difference in change (Europe = unweighted
mean of country estimates), pooled logit with Ukraine x round 11 and country fixed effects, and
Ukraine-only round x age-group interactions. Usage: python3 -I ess_part2_run.py <ess_rel.pkl> <out_dir>
"""
import sys, os, warnings
import numpy as np, pandas as pd
import statsmodels.api as sm
warnings.filterwarnings("ignore")

CONTROL = ["BE", "CH", "FI", "FR", "HU", "IE", "NL", "NO", "PT", "SI"]
src, out = sys.argv[1:-1], sys.argv[-1]   # either one .pkl, or the ESS6 and ESS11 .sav files
os.makedirs(out, exist_ok=True)
if src[0].endswith(".pkl"):
    d = pd.read_pickle(src[0])
else:
    import pyreadstat   # user-missing codes (refusal, don't know, not applicable) become NaN
    V = ["cntry", "essround", "pspwght", "agea", "gndr", "eduyrs", "domicil", "maritalb", "rshpsts",
         "lvgptnea", "dvrcdeva", "sclmeet", "inprdsc"]
    d = pd.concat([pyreadstat.read_sav(f, usecols=V)[0] for f in src], ignore_index=True)
    d = d[d.cntry.isin(CONTROL + ["UA"])]
d["essround"] = d.essround.astype(int)
d["w"] = d.pspwght
d["ageg"] = pd.cut(d.agea, [14, 29, 44, 59, 120], labels=["15-29", "30-44", "45-59", "60+"])
adult = d.agea >= 18

m = d.maritalb
rs = d.rshpsts                       # NaN = not living with a partner (or missing)
I = {}                               # name -> (series of 0/1/NaN, base description)
I["Legally married or in civil union"] = (m.isin([1, 2]).astype(float).where(m.notna() & adult), "adults 18+")
I["Legally divorced or separated (current status)"] = (m.isin([3, 4]).astype(float).where(m.notna() & adult), "adults 18+")
I["Never married"] = ((m == 6).astype(float).where(m.notna() & adult), "adults 18+")
I["Lives with a partner"] = (rs.notna().astype(float).where(m.notna() & adult), "adults 18+")
I["Lives with a partner without marriage"] = (rs.isin([3, 4, 5, 6]).astype(float).where(m.notna() & adult), "adults 18+")
I["Unmarried among those living with a partner"] = (rs.isin([3, 4, 5, 6]).astype(float).where(rs.notna() & adult), "adults living with a partner")
I["Married, not living with spouse"] = (rs.isna().astype(float).where(m.isin([1, 2]) & adult), "adults legally married")
I["Lives with a partner: women"] = (rs.notna().astype(float).where(m.notna() & adult & (d.gndr == 2)), "women 18+")
I["Lives with a partner: men"] = (rs.notna().astype(float).where(m.notna() & adult & (d.gndr == 1)), "men 18+")
I["Never married, ages 18-44"] = ((m == 6).astype(float).where(m.notna() & (d.agea >= 18) & (d.agea <= 44)), "adults 18-44")
I["Ever lived with a partner without being married"] = ((d.lvgptnea == 1).astype(float).where(d.lvgptnea.isin([1, 2]) & adult), "adults 18+")
I["Ever divorced (among the ever married)"] = ((d.dvrcdeva == 1).astype(float).where(d.dvrcdeva.isin([1, 2]) & m.isin([1, 2, 3, 4, 5]) & adult), "adults ever married")
I["Meets friends, relatives or colleagues weekly or more"] = ((d.sclmeet >= 5).astype(float).where(d.sclmeet.notna()), "all 15+")
I["No one to discuss intimate matters with"] = ((d.inprdsc == 0).astype(float).where(d.inprdsc.notna()), "all 15+")


def wmean(y, w):
    k = y.notna()
    return np.average(y[k], weights=w[k]) if k.any() else np.nan


def design(g):
    X = pd.get_dummies(g.cntry, prefix="c", drop_first=True, dtype=float)
    X = X.join(pd.get_dummies(g.ageg, prefix="age", drop_first=True, dtype=float))
    X["female"] = (g.gndr == 2).astype(float)
    X["eduyrs"] = g.eduyrs.clip(upper=25)
    X["city"] = g.domicil.isin([1, 2]).astype(float)
    return X


rows, agerows, interrows = [], [], []
for name, (y, base) in I.items():
    est = {(c, r): wmean(y[(d.cntry == c) & (d.essround == r)], d.w[(d.cntry == c) & (d.essround == r)]) * 100
           for c in CONTROL + ["UA"] for r in (6, 11)}
    eu6 = np.mean([est[(c, 6)] for c in CONTROL]); eu11 = np.mean([est[(c, 11)] for c in CONTROL])
    rec = dict(indicator=name, base=base, UA_2012=est[("UA", 6)], UA_2023=est[("UA", 11)], EU_2012=eu6, EU_2023=eu11,
               UA_change=est[("UA", 11)] - est[("UA", 6)], EU_change=eu11 - eu6)
    rec["diff_in_change_pp"] = rec["UA_change"] - rec["EU_change"]
    rec["n_UA_2012"] = int((y.notna() & (d.cntry == "UA") & (d.essround == 6)).sum())
    rec["n_UA_2023"] = int((y.notna() & (d.cntry == "UA") & (d.essround == 11)).sum())

    g = d[y.notna()].copy(); g["y"] = y[y.notna()]
    X = design(g)
    X["r11"] = (g.essround == 11).astype(float)
    X["ua_r11"] = ((g.cntry == "UA") & (g.essround == 11)).astype(float)
    X = sm.add_constant(X); k = X.notna().all(axis=1)
    f = sm.GLM(g.y[k], X[k], family=sm.families.Binomial(), freq_weights=g.w[k]).fit()
    b, se = f.params["ua_r11"], f.bse["ua_r11"]
    rec.update(OR_UAx2023=np.exp(b), CI_low=np.exp(b - 1.96 * se), CI_high=np.exp(b + 1.96 * se), p=f.pvalues["ua_r11"])
    rows.append(rec)

    # Ukraine and Europe by age group
    for area, sel in [("UA", d.cntry == "UA"), ("EU10", d.cntry.isin(CONTROL))]:
        for a in ["15-29", "30-44", "45-59", "60+"]:
            for r in (6, 11):
                s = sel & (d.essround == r) & (d.ageg == a)
                if area == "UA":
                    v = wmean(y[s], d.w[s]) * 100
                else:
                    v = np.mean([wmean(y[s & (d.cntry == c)], d.w[s & (d.cntry == c)]) * 100 for c in CONTROL])
                agerows.append(dict(indicator=name, area=area, age=a, year=2012 if r == 6 else 2023, pct=v,
                                    n=int((y[s]).notna().sum())))

    # Ukraine only: round 11 x age group (generational vs period effect)
    u = g[g.cntry == "UA"].copy()
    Xu = design(u).drop(columns=[c for c in design(u).columns if c.startswith("c_")])
    Xu["r11"] = (u.essround == 11).astype(float)
    for a in ["30-44", "45-59", "60+"]:
        Xu[f"r11_x_{a}"] = Xu["r11"] * Xu[f"age_{a}"]
    Xu = sm.add_constant(Xu); k = Xu.notna().all(axis=1)
    try:
        fu = sm.GLM(u.y[k], Xu[k], family=sm.families.Binomial(), freq_weights=u.w[k]).fit()
        ir = dict(indicator=name, OR_2023_age15_29=np.exp(fu.params["r11"]), p_2023_age15_29=fu.pvalues["r11"])
        for a in ["30-44", "45-59", "60+"]:
            ir[f"OR_x_{a}"] = np.exp(fu.params[f"r11_x_{a}"]); ir[f"p_x_{a}"] = fu.pvalues[f"r11_x_{a}"]
        interrows.append(ir)
    except Exception as e:
        interrows.append(dict(indicator=name, note=str(e)[:80]))

res = pd.DataFrame(rows)
res.round(3).to_csv(os.path.join(out, "ess_part2_results.csv"), index=False)
pd.DataFrame(agerows).round(1).to_csv(os.path.join(out, "ess_part2_by_age.csv"), index=False)
pd.DataFrame(interrows).round(3).to_csv(os.path.join(out, "ess_part2_age_interactions.csv"), index=False)
pd.set_option("display.width", 250)
print(res.drop(columns=["base"]).round(2).to_string(index=False))
print(pd.DataFrame(interrows).round(2).to_string(index=False))
