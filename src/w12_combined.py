"""W12 (mock review r2, post hoc, descriptive): combined rule (Lung-RADS <=2 OR model score below the R0 threshold) and the
incremental effect among Lung-RADS >=3 examinations; consistent-cohort endpoints. Output results/w12_combined.json."""
import json, numpy as np, pandas as pd
from scipy.stats import beta
L = pd.read_csv('data/luna25_patient.csv'); D = pd.read_csv('data/dlcs_patient.csv')
def cp(k, n): return [float(beta.ppf(.025, k, n - k + 1)) if k else 0.0, float(beta.ppf(.975, k + 1, n - k)) if k < n else 1.0]
def r0(s1, a): n = len(s1); k = int(np.floor(a * (n + 1))); return float(np.sort(s1)[k - 1])
y = D.y.values; ben = ((D.y == 0) & (D.fu1y == 'Yes')).values; lr2 = D.lungrads.astype(str).isin(['1', '2']).values; hi = ~lr2
dated = (D.dx != 'none').values; out = {}
for m in ('cnn', 'fmcib'):
    t = r0(L[m].values[L.y == 1], .05); ro = D[m].values < t; comb = lr2 | ro; R = {}
    k = int((comb & (y == 1)).sum()); R['combined'] = dict(misses=k, ci=cp(k, 144), benign_ruleout=float(comb[ben].mean()))
    c3 = hi & (y == 1); b3 = hi & ben; k3 = int((ro & c3).sum()); kb = int((ro & b3).sum())
    R['within_lr3plus'] = dict(cancers=int(c3.sum()), added_misses=k3, miss_ci=cp(k3, int(c3.sum())), benign=int(b3.sum()), benign_downgraded=kb, benign_ci=cp(kb, int(b3.sum())))
    dc = dated & (y == 1); k = int((ro & dc).sum()); R['dated_cohort'] = dict(misses=k, n=int(dc.sum()), ci=cp(k, int(dc.sum())), benign_ruleout=float(ro[ben].mean()))
    out[m] = R; print(m, R)
out['n_lr2_benign'] = int((lr2 & ben).sum()); out['n_lr3plus_benign'] = int((hi & ben).sum())
json.dump(out, open('results/w12_combined.json', 'w'), indent=1)
