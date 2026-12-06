"""W13 (mock review r3, post hoc): (1) marginal (beta-binomial) test of the conformal miss count: with the k-th order
statistic of n1 calibration cancer scores as threshold, the miss probability is Beta(k, n1-k+1) under exchangeability, so
misses among N test cancers ~ BetaBinomial(N, k, n1-k+1); (2) matched-miss comparison with the model threshold re-selected in
every bootstrap replicate; (3) Lung-RADS 3 and 4 separately for the R0 threshold. Output results/w13_r3.json."""
import json, numpy as np, pandas as pd
from scipy.stats import betabinom, beta
L = pd.read_csv('data/luna25_patient.csv'); D = pd.read_csv('data/dlcs_patient.csv')
def cp(k, n): return [float(beta.ppf(.025, k, n - k + 1)) if k else 0.0, float(beta.ppf(.975, k + 1, n - k)) if k < n else 1.0]
y = D.y.values; ben = ((D.y == 0) & (D.fu1y == 'Yes')).values; n1 = int(L.y.sum()); out = {}
W4 = json.load(open('results/w4_transfer.json'))
for m in ('cnn', 'fmcib'):
    R = {}
    for a in (.02, .05, .10):
        k = int(np.floor(a * (n1 + 1))); x = W4[m][f'R0_a{a if a != .1 else 0.1}']['misses']
        for sub, N in (('all', 144),): R[f'bb_{a}'] = dict(k=k, misses=x, p=float(betabinom.sf(x - 1, N, k, n1 - k + 1)))
    W12 = json.load(open('results/w12_combined.json'))
    t = W4[m]['R0_a0.05']['t']; ro = D[m].values < t; lr = D.lungrads.astype(str)
    for cat, sel in (('3', lr == '3'), ('4', lr.str.startswith('4'))):
        c = (sel & (y == 1)).values; b = (sel.values & ben); kc, kb = int((ro & c).sum()), int((ro & b).sum())
        R[f'lr{cat}'] = dict(cancers=int(c.sum()), misses=kc, miss_ci=cp(kc, int(c.sum())), benign=int(b.sum()), downgraded=kb, ben_ci=cp(kb, int(b.sum())))
    # matched comparison with threshold re-selected per replicate
    s = D[m].values; rng = np.random.RandomState(7); comps = {'lungrads_le2': lr.isin(['1', '2']).values, 'size_lt6': (D.dmax < 6).values}
    for cn, cm in comps.items():
        def diff(i):
            yi, si, ci, bi = y[i], s[i], cm[i], ben[i]; kk = int((ci & (yi == 1)).sum()); sc = np.sort(si[yi == 1])
            tt = sc[kk] if kk < len(sc) else np.inf; return (si < tt)[bi].mean() - ci[bi].mean()
        d0 = diff(np.arange(len(D))); B = [diff(rng.randint(0, len(D), len(D))) for _ in range(2000)]
        R[f'matched_resel_{cn}'] = dict(diff=float(d0), ci=[float(np.percentile(B, 2.5)), float(np.percentile(B, 97.5))])
    out[m] = R; print(m, json.dumps(R)[:900])
json.dump(out, open('results/w13_r3.json', 'w'), indent=1)
