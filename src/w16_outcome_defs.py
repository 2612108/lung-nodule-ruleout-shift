"""Post hoc (mock review 17/12/2026): misses of the R0 thresholds and both comparators under the three outcome definitions
(all labelled cancers, cancers with a recorded date, cancers diagnosed within 1 year), plus exact 95% CIs for benign rule-out and NPV.
CPU only; reuses the frozen R0 thresholds in results/w4_transfer.json. -> results/w16_outcome_defs.json"""
import json, pandas as pd, numpy as np
from scipy.stats import beta
D = pd.read_csv("data/dlcs_patient.csv"); W4 = json.load(open("results/w4_transfer.json"))
def cp(k, n): return [float(beta.ppf(.025, k, n - k + 1)) if k else 0.0, float(beta.ppf(.975, k + 1, n - k)) if k < n else 1.0]
lr = pd.to_numeric(D.lungrads.astype(str).str[0], errors="coerce")
RO = {"cnn": D.cnn < W4["cnn"]["R0_a0.05"]["t"], "fmcib": D.fmcib < W4["fmcib"]["R0_a0.05"]["t"], "lungrads_le2": lr <= 2, "size_lt6": D.dmax < 6}
OUT = {"all": D.y == 1, "dated": (D.y == 1) & (D.dx != "none"), "within_1y": D.y1 == 1}
BEN = (D.y == 0) & (D.fu1y == "Yes")
R = {}
for r, m in RO.items():
    R[r] = {}
    for o, c in OUT.items():
        k, n = int((m & c).sum()), int(c.sum()); R[r][o] = dict(misses=k, n=n, rate=k / n, ci=cp(k, n))
    kb, nb = int((m & BEN).sum()), int(BEN.sum()); R[r]["benign_ruleout"] = dict(k=kb, n=nb, rate=kb / nb, ci=cp(kb, nb))
    fn = R[r]["all"]["misses"]; R[r]["npv"] = dict(k=kb, n=kb + fn, rate=kb / (kb + fn), ci=cp(kb, kb + fn))
json.dump(R, open("results/w16_outcome_defs.json", "w"), indent=1)
for r in R: print(r, {o: f"{R[r][o]['misses']}/{R[r][o]['n']}" for o in OUT}, "benign", f"{R[r]['benign_ruleout']['k']}/{R[r]['benign_ruleout']['n']}", "npv", round(R[r]["npv"]["rate"], 3))
