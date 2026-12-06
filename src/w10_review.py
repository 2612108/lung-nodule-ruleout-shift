"""W10 (mock-review r1 follow-up, post hoc, descriptive): outcome-definition sensitivity with symmetric denominators,
undated cancers, Lung-RADS category of missed cancers (R0, alpha 5%), nodule-count effect. Output results/w10_review.json."""
import json, numpy as np, pandas as pd
from scipy.stats import beta, binomtest
L = pd.read_csv('data/luna25_patient.csv'); D = pd.read_csv('data/dlcs_patient.csv')
def cp(k, n): return [float(beta.ppf(.025, k, n - k + 1)) if k else 0.0, float(beta.ppf(.975, k + 1, n - k)) if k < n else 1.0]
def r0(s1, a): n = len(s1); k = int(np.floor(a * (n + 1))); return float(np.sort(s1)[k - 1])
out = {}
dated1 = D.dx == 'Cancer DX within 1 year of screening'; late = D.dx.isin(['Cancer DX between 1 and 2 years of screening', 'Cancer DX 2 years after screening'])
undated = (D.y == 1) & (D.dx == 'none'); benfu = (D.y == 0) & (D.fu1y == 'Yes'); benall = D.y == 0
for m in ('cnn', 'fmcib'):
    t = r0(L[m].values[L.y == 1], .05); ro = D[m] < t; R = {'t': t}
    for name, c in (('all', D.y == 1), ('within_1y', (D.y == 1) & dated1), ('after_1y', (D.y == 1) & late), ('undated', undated)):
        k = int((ro & c).sum()); n = int(c.sum()); R[name] = dict(misses=k, n=n, rate=k / n, ci=cp(k, n), p_vs_5=float(binomtest(k, n, .05, alternative='greater').pvalue))
    R['benign_ruleout_fu1y'] = float(ro[benfu].mean()); R['benign_ruleout_all'] = float(ro[benall].mean())
    R['missed_by_lungrads'] = D.lungrads[ro & (D.y == 1)].value_counts().to_dict()
    R['cancers_by_lungrads'] = D.lungrads[D.y == 1].value_counts().to_dict()
    R['miss_by_nnod'] = {g: dict(misses=int((ro & (D.y == 1) & s).sum()), n=int(((D.y == 1) & s).sum()), median_dmax=float(D.dmax[(D.y == 1) & s].median())) for g, s in (('1', D.n_nod == 1), ('>=2', D.n_nod >= 2))}
    out[m] = R; print(m, {k: (v['misses'], v['n']) if isinstance(v, dict) and 'misses' in v else v for k, v in R.items()})
out['n_undated'] = int(undated.sum()); out['n_late'] = int(((D.y == 1) & late).sum())
out['dlcs_dmax_q'] = [float(x) for x in D.dmax.quantile([.25, .5, .75])]; out['luna_dmax_q'] = [float(x) for x in L.dmax.quantile([.25, .5, .75])]
out['luna_multi'] = float((L.n_nod > 1).mean()); out['dlcs_multi'] = float((D.n_nod > 1).mean())
json.dump(out, open('results/w10_review.json', 'w'), indent=1)
# patient-level AUC with 2000-sample bootstrap CIs (Table 1)
from sklearn.metrics import roc_auc_score
rng = np.random.RandomState(11); auc = {}
for nm, T in (('luna25', L), ('dlcs', D)):
    for m in ('cnn', 'fmcib'):
        y, s = T.y.values, T[m].values; B = []
        for _ in range(2000):
            i = rng.randint(0, len(y), len(y))
            if 0 < y[i].sum() < len(i): B.append(roc_auc_score(y[i], s[i]))
        auc[f'{nm}_{m}'] = [float(roc_auc_score(y, s)), float(np.percentile(B, 2.5)), float(np.percentile(B, 97.5))]
out['auc'] = auc; print(auc)
json.dump(out, open('results/w10_review.json', 'w'), indent=1)
