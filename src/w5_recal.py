"""W5 (Protocol_v1 §6-7): R1 a-f probability-threshold rules on DLCS, R4 local conformal / LTT learning curves
(m in {50..800}, 1000 patient-level draws, no stratification), oracle threshold, and Aim-3 comparators
(Lung-RADS <=2, largest box < 6 mm) with matched-miss comparison and paired bootstrap. Patient level, CPU.
-> results/w5_recal.json (aggregate only)."""
import json, numpy as np, pandas as pd
from scipy.stats import beta, binom
from sklearn.linear_model import LogisticRegression
L = pd.read_csv('data/luna25_patient.csv'); D = pd.read_csv('data/dlcs_patient.csv')
eps = 1e-6; lg = lambda p: np.log(np.clip(p, eps, 1 - eps) / (1 - np.clip(p, eps, 1 - eps))); sig = lambda z: 1 / (1 + np.exp(-z))
MS = [50, 100, 200, 300, 400, 600, 800]; NREP = 1000; ALPHAS = [.02, .05, .10]
yD = D.y.values.astype(int); BEN = ((D.y == 0) & (D.fu1y == 'Yes')).values; piS = L.y.mean(); piT = yD.mean()
def cp(k, n): return [float(beta.ppf(.025, k, n - k + 1)) if k else 0.0, float(beta.ppf(.975, k + 1, n - k)) if k < n else 1.0]
def r0(s1, a): n = len(s1); k = int(np.floor(a * (n + 1))); return -np.inf if k < 1 else float(np.sort(s1)[k - 1])
def ltt(s1, a, d=.10):
    s = np.sort(s1); n = len(s); best = -np.inf
    for k in range(n):
        if beta.ppf(1 - d, k + 1, n - k) <= a: best = s[k]
        else: break
    return float(best)
def ev(t, s, y, ben):
    miss = int(((s < t) & (y == 1)).sum()); n1 = int((y == 1).sum())
    return dict(t=float(t), misses=miss, n_cancer=n1, miss_rate=miss / n1, miss_ci=cp(miss, n1), p_exceed_5=float(binom.sf(miss - 1, n1, .05)),
                benign_ruleout=float((s[ben] < t).mean()))
def em_prior(p, piS_, it=200):  # Saerens et al. 2002
    pi = piS_
    for _ in range(it):
        q = pi / piS_ * p; r = (1 - pi) / (1 - piS_) * (1 - p); post = q / (q + r); pi = post.mean()
    return float(pi)
def fit_recal(z, y, kind):
    if kind == 'int':  # intercept only, slope fixed 1
        a = 0.0
        for _ in range(50): q = sig(z + a); a -= (q - y).sum() / max((q * (1 - q)).sum(), 1e-9)
        return lambda zz: sig(zz + a)
    if kind == 'logit':
        m = LogisticRegression(C=1e6, max_iter=1000).fit(z[:, None], y); return lambda zz: m.predict_proba(zz[:, None])[:, 1]
    if kind == 'temp':  # slope only (temperature), no intercept
        b = 1.0
        for _ in range(50):
            q = sig(b * z); g = ((q - y) * z).sum(); h = max((q * (1 - q) * z * z).sum(), 1e-9); b -= g / h
        return lambda zz: sig(b * zz)
out = dict(n_dlcs=int(len(D)), n_cancer=int(yD.sum()), n_benign_fu=int(BEN.sum()), piS=float(piS), piT=float(piT))
rng0 = np.random.RandomState(2026); DRAWS = {m: [rng0.permutation(len(D))[:m] for _ in range(NREP)] for m in MS}
for mod in ['cnn', 'fmcib']:
    sL, yL, sD = L[mod].values, L.y.values, D[mod].values; zL, zD = lg(sL), lg(sD); R = {}
    for a in ALPHAS:
        A = {}
        tau = r0(sL[yL == 1], a)  # probability threshold giving miss <= a on LUNA25 (R1 tau, same order statistic)
        A['R1a'] = ev(tau, sD, yD, BEN)
        A['R1b'] = ev(tau, sig(zD + lg(np.array(piT)) - lg(np.array(piS))), yD, BEN)
        pe = em_prior(sD, piS); A['R1c'] = ev(tau, sig(zD + lg(np.array(pe)) - lg(np.array(piS))), yD, BEN); A['R1c']['pi_em'] = pe
        to = r0(sD[yD == 1], a); A['oracle'] = ev(to, sD, yD, BEN)
        # learning curves: R1d/e/f (recalibrate on m, apply LUNA25 tau), R4 local CRC / LTT, R4 pooled
        LC = {}
        for m in MS:
            acc = {k: [] for k in ('R1d', 'R1e', 'R1f', 'R4_local', 'R4_ltt', 'R4_pooled')}
            for idx in DRAWS[m]:
                mask = np.zeros(len(D), bool); mask[idx] = True; ho = ~mask; yy = yD[mask]
                for k, kind in (('R1d', 'int'), ('R1e', 'logit'), ('R1f', 'temp')):
                    if yy.min() == yy.max(): p_ho = sD[ho]
                    else: p_ho = fit_recal(zD[mask], yy, kind)(zD[ho])
                    acc[k].append((p_ho, tau))
                s1 = sD[mask][yy == 1]
                acc['R4_local'].append((sD[ho], r0(s1, a))); acc['R4_ltt'].append((sD[ho], ltt(s1, a)))
                acc['R4_pooled'].append((sD[ho], r0(np.concatenate([sL[yL == 1], s1]), a)))
            res = {}
            for k, lst in acc.items():
                mr, ro = [], []
                for (j, (p_ho, t)) in enumerate(lst):
                    idx = DRAWS[m][j]; ho = np.ones(len(D), bool); ho[idx] = False; yh = yD[ho]; bh = BEN[ho]
                    n1 = max(int(yh.sum()), 1); mr.append(((p_ho < t) & (yh == 1)).sum() / n1); ro.append(float((p_ho[bh] < t).mean()))
                mr, ro = np.array(mr), np.array(ro)
                res[k] = dict(miss_mean=float(mr.mean()), miss_p025=float(np.percentile(mr, 2.5)), miss_p975=float(np.percentile(mr, 97.5)),
                              frac_ok=float((mr <= a + .025).mean()), ruleout_mean=float(ro.mean()), ruleout_vs_oracle=float(ro.mean() / max(A['oracle']['benign_ruleout'], 1e-9)))
            LC[str(m)] = res
        A['learning_curves'] = LC
        A['local_budget'] = {k: next((m for m in MS if LC[str(m)][k]['miss_mean'] <= a and LC[str(m)][k]['ruleout_vs_oracle'] >= .9), None) for k in LC[str(MS[0])]}
        R[str(a)] = A
    out[mod] = R
# Aim 3 comparators
lr = D.lungrads.astype(str).isin(['1', '2']).values; sz = (D.dmax < 6).values
def rule_ev(ro_mask):
    miss = int((ro_mask & (yD == 1)).sum()); return dict(misses=miss, miss_rate=miss / int(yD.sum()), miss_ci=cp(miss, int(yD.sum())), benign_ruleout=float(ro_mask[BEN].mean()))
out['comparators'] = {'lungrads_le2': rule_ev(lr), 'size_lt6': rule_ev(sz)}
rng = np.random.RandomState(7)
for mod in ['cnn', 'fmcib']:
    sD = D[mod].values
    for cname, cm in (('lungrads_le2', lr), ('size_lt6', sz)):
        k = int((cm & (yD == 1)).sum()); t = np.sort(sD[yD == 1])[k] if k < yD.sum() else np.inf  # matched misses (k), oracle on DLCS
        mo = sD < t; d = float(mo[BEN].mean() - cm[BEN].mean()); B = []
        for _ in range(2000):
            i = rng.randint(0, len(D), len(D)); bi = BEN[i]
            if bi.sum(): B.append(mo[i][bi].mean() - cm[i][bi].mean())
        out['comparators'][f'{mod}_matched_{cname}'] = dict(model_misses=int((mo & (yD == 1)).sum()), model_ruleout=float(mo[BEN].mean()), diff_ruleout=d, diff_ci=[float(np.percentile(B, 2.5)), float(np.percentile(B, 97.5))])
        t5 = r0(L[mod].values[L.y.values == 1], .05); m5 = sD < t5
        out['comparators'][f'{mod}_R0a5_vs_{cname}'] = dict(model=rule_ev(m5), comparator=rule_ev(cm))
json.dump(out, open('results/w5_recal.json', 'w'), indent=1)
for mod in ['cnn', 'fmcib']:
    A = out[mod]['0.05']; print(mod, {k: (A[k]['misses'], round(A[k]['benign_ruleout'], 3)) for k in ('R1a', 'R1b', 'R1c', 'oracle')}, 'pi_em', round(A['R1c']['pi_em'], 3))
    print('  budget', A['local_budget'])
    for m in ('100', '300', '800'): print('  m', m, {k: (round(v['miss_mean'], 3), round(v['ruleout_vs_oracle'], 2)) for k, v in A['learning_curves'][m].items()})
print(json.dumps(out['comparators'], indent=0)[:1500])
