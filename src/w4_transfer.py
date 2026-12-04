"""W4: calibration on DLCS before repair + R0 / R0-PAC / R1a threshold transfer (Protocol_v1 §6-7). Patient level."""
import json, numpy as np, pandas as pd
from scipy.stats import beta, binom
from sklearn.linear_model import LogisticRegression
L = pd.read_csv('data/luna25_patient.csv'); D = pd.read_csv('data/dlcs_patient.csv')
eps = 1e-6; lg = lambda p: np.log(np.clip(p, eps, 1-eps)/(1-np.clip(p, eps, 1-eps)))
def cp(k, n): return [float(beta.ppf(.025, k, n-k+1)) if k else 0.0, float(beta.ppf(.975, k+1, n-k)) if k < n else 1.0]
def calib(p, y):
    o_e = y.mean()/p.mean(); z = lg(p)
    slope = LogisticRegression(C=1e9).fit(z[:, None], y).coef_[0, 0]
    # intercept with slope fixed at 1 (offset model): solve by Newton
    a = 0.0
    for _ in range(50):
        q = 1/(1+np.exp(-(z+a))); a -= (q-y).sum()/(q*(1-q)).sum()
    bins = np.array_split(np.argsort(p), 10)
    ece = sum(len(b)/len(p)*abs(p[b].mean()-y[b].mean()) for b in bins)
    return dict(O_E=float(o_e), cal_intercept=float(a), cal_slope=float(slope), ECE=float(ece), brier=float(((p-y)**2).mean()))
def r0(s1, a): n = len(s1); k = int(np.floor(a*(n+1))); return -np.inf if k < 1 else float(np.sort(s1)[k-1])
def ltt(s1, a, d=.10):
    s = np.sort(s1); n = len(s); best = -np.inf
    for k in range(n+1):  # threshold just above k smallest cancer scores -> k misses
        if k < n and beta.ppf(1-d, k+1, n-k) <= a: best = s[k]  # rule out s < s[k] -> k misses on calibration set
        else: break
    return float(best)
def evalt(t, s, y, ben):
    miss = int(((s < t) & (y == 1)).sum()); n1 = int((y == 1).sum())
    ro = float((s[ben] < t).mean()); npv_n = int((s < t).sum())
    return dict(t=t, misses=miss, n_cancer=n1, miss_rate=miss/n1, miss_ci=cp(miss, n1),
                p_exceed_5=float(binom.sf(miss-1, n1, .05)), benign_ruleout=ro, n_ruledout=npv_n,
                npv=float(((s < t) & (y == 0)).sum()/npv_n) if npv_n else None)
ben = (D.y == 0) & (D.fu1y == 'Yes'); out = {}
piS, piT = L.y.mean(), D.y.mean()
for m in ['cnn', 'fmcib']:
    sL, yL, sD, yD = L[m].values, L.y.values, D[m].values, D.y.values
    res = dict(calib_luna25=calib(sL, yL), calib_dlcs=calib(sD, yD))
    # prior-shift corrected (R1b) calibration
    pb = 1/(1+np.exp(-(lg(sD)+lg(np.array(piT))-lg(np.array(piS)))))
    res['calib_dlcs_priorshift'] = calib(pb, yD)
    for a in [.02, .05, .10]:
        t0 = r0(sL[yL == 1], a); tp = ltt(sL[yL == 1], a)
        res[f'R0_a{a}'] = evalt(t0, sD, yD, ben.values); res[f'R0PAC_a{a}'] = evalt(tp, sD, yD, ben.values)
        res[f'R0_a{a}']['luna25_ruleout'] = float((sL[yL == 0] < t0).mean())
        # oracle: threshold fit on all DLCS cancers
        res[f'oracle_a{a}'] = evalt(r0(sD[yD == 1], a), sD, yD, ben.values)
    out[m] = res
out['meta'] = dict(n_luna25=len(L), cancers_luna25=int(L.y.sum()), n_dlcs=len(D), cancers_dlcs=int(D.y.sum()),
                   benign_fu1y=int(ben.sum()), prev_luna25=float(piS), prev_dlcs=float(piT))
json.dump(out, open('results/w4_transfer.json', 'w'), indent=1)
for m in ['cnn', 'fmcib']:
    r = out[m]; print(m, 'calib DLCS', {k: round(v, 3) for k, v in r['calib_dlcs'].items()})
    for a in [.02, .05, .10]:
        for k in ['R0', 'R0PAC', 'oracle']:
            e = r[f'{k}_a{a}']; print(f"  {k:6s} a={a}: miss {e['misses']}/{e['n_cancer']}={e['miss_rate']:.3f} CI {e['miss_ci'][0]:.3f}-{e['miss_ci'][1]:.3f} p>5%={e['p_exceed_5']:.3f} benign_RO {e['benign_ruleout']:.3f}")
