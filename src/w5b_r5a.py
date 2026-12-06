"""W5b (Protocol_v1 §6 R5a, CPU): local transfer learning by head re-training on frozen FMCIB features.
Implementation detail (fixed before any R5a result): FMCIB 4096-d features -> StandardScaler + PCA(256) fitted on LUNA25
nodules only; the source head = L2 logistic on all LUNA25 nodules in that space (C chosen by 5-fold LUNA25
patient-level CV on a fixed grid, below). Variants per draw (same DRAWS as W5/R4: seed 2026, m in grid,
1000 draws): R5a_pool1 / R5a_pool5 = head re-fit on LUNA25 + fit-half DLCS nodules (DLCS weight 1 or 5);
R5a_warm = fit-half DLCS nodules only, L2 penalty towards the source weights. Nodule labels = patient label (copied).
Patient score = max over nodules. The m patients are split 50% fit / 50% calibrate (random); local conformal threshold
(k = floor(a (n1+1)) on the calibrate-half cancers) is applied to held-out patients. -> results/w5b_r5a.json."""
import json, numpy as np, pandas as pd
from scipy.optimize import minimize
from sklearn.decomposition import PCA
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import roc_auc_score
F = np.load('/home/smart/paper_fm/feats/fmcib_luna25.npy'); M = np.load('/home/smart/paper_pathology/exp/luna25_meta.npz', allow_pickle=True)
yN = M['label'].astype(int); pN = np.asarray(M['pid']).astype(str)
Z = np.load('data/dlcs_fmcib_feats.npz', allow_pickle=True); D = pd.read_csv('data/dlcs_patient.csv')
sc = StandardScaler().fit(F); pca = PCA(256, random_state=0).fit(sc.transform(F)); XL = pca.transform(sc.transform(F)); XD = pca.transform(sc.transform(Z['feats']))
pidD = Z['pid'].astype(str); P = D['patient-id'].astype(str).values; yD = D.y.values.astype(int); BEN = ((D.y == 0) & (D.fu1y == 'Yes')).values
pos = {p: i for i, p in enumerate(P)}; nod_pat = np.array([pos[p] for p in pidD]); yNodD = yD[nod_pat]
# source C by LUNA25 patient-level 5-fold CV (AUC), grid fixed
up = np.unique(pN); rng = np.random.RandomState(0); fold = dict(zip(up, rng.permutation(len(up)) % 5)); fo = np.array([fold[p] for p in pN])
best = None
for C in [1e-4, 3e-4, 1e-3, 3e-3, 1e-2]:
    o = np.zeros(len(yN))
    for k in range(5): o[fo == k] = LogisticRegression(C=C, max_iter=3000, class_weight='balanced').fit(XL[fo != k], yN[fo != k]).decision_function(XL[fo == k])
    a = roc_auc_score(yN, o); best = (a, C) if best is None or a > best[0] else best
C0 = best[1]; src = LogisticRegression(C=C0, max_iter=3000, class_weight='balanced').fit(XL, yN); w0 = np.r_[src.coef_[0], src.intercept_]
def pat_max(s): return pd.Series(s).groupby(nod_pat).max().reindex(range(len(P))).values
s_src = pat_max(src.decision_function(XD))
out = dict(C0=C0, luna25_cv_auc=best[0], dlcs_auc_source_head=float(roc_auc_score(yD, s_src)))
def warm(X, y, lam):
    Xa = np.c_[X, np.ones(len(X))]
    def f(w):
        z = Xa @ w; l = np.logaddexp(0, z) - y * z; r = w - w0
        g = Xa.T @ (1 / (1 + np.exp(-z)) - y) + 2 * lam * r; return l.sum() + lam * (r @ r), g
    return minimize(f, w0, jac=True, method='L-BFGS-B', options=dict(maxiter=200)).x
def r0(s1, a): n = len(s1); k = int(np.floor(a * (n + 1))); return -np.inf if k < 1 else float(np.sort(s1)[k - 1])
MS = [50, 100, 200, 300, 400, 600, 800]; NREP = 1000; A = .05
rng0 = np.random.RandomState(2026); DRAWS = {m: [rng0.permutation(len(D))[:m] for _ in range(NREP)] for m in MS}
res = {}
for m in MS:
    acc = {k: [] for k in ('R5a_pool1', 'R5a_pool5', 'R5a_warm', 'R4_half_source')}
    rs = np.random.RandomState(m)
    for idx in DRAWS[m]:
        perm = rs.permutation(idx); fit_p, cal_p = perm[: m // 2], perm[m // 2:]
        ho = np.ones(len(P), bool); ho[idx] = False
        fit_n = np.isin(nod_pat, fit_p)
        heads = {}
        Xf, yf = XD[fit_n], yNodD[fit_n]
        for k, wt in (('R5a_pool1', 1.), ('R5a_pool5', 5.)):
            if yf.size and yf.max() > 0:
                h = LogisticRegression(C=C0, max_iter=500, class_weight='balanced', warm_start=False).fit(np.r_[XL, Xf], np.r_[yN, yf], sample_weight=np.r_[np.ones(len(yN)), np.full(len(yf), wt)])
                heads[k] = pat_max(h.decision_function(XD))
            else: heads[k] = s_src
        heads['R5a_warm'] = pat_max(np.c_[XD, np.ones(len(XD))] @ warm(Xf, yf, 1 / (2 * C0))) if yf.size else s_src
        heads['R4_half_source'] = s_src  # same calibrate-half, no head change (pairs R5a with R4 on half the patients)
        for k, s in heads.items():
            t = r0(s[cal_p][yD[cal_p] == 1], A); yh = yD[ho]; n1 = max(int(yh.sum()), 1)
            acc[k].append((((s[ho] < t) & (yh == 1)).sum() / n1, float((s[ho][BEN[ho]] < t).mean())))
    res[str(m)] = {k: dict(miss_mean=float(np.mean([a for a, _ in v])), frac_ok=float(np.mean([a <= A + .025 for a, _ in v])), ruleout_mean=float(np.mean([b for _, b in v])),
                           miss_p975=float(np.percentile([a for a, _ in v], 97.5))) for k, v in acc.items()}
    print(m, {k: (round(v['miss_mean'], 3), round(v['ruleout_mean'], 3)) for k, v in res[str(m)].items()}, flush=True)
out['learning_curves_a05'] = res
json.dump(out, open('results/w5b_r5a.json', 'w'), indent=1); print(out['C0'], out['luna25_cv_auc'], out['dlcs_auc_source_head'])
