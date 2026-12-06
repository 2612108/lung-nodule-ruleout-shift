"""W6-W8 (Protocol_v1 §6-8), CPU, patient level, alpha = 5% primary (2%, 10% secondary for R2/R3).
R2 Mondrian by largest-nodule size band (<6, 6-<8, 8-<15, >=15 mm; LUNA25 thresholds per band; D3 size definitions).
R3 covariate-weighted conformal (exploratory): domain classifier on log size, age, sex (score not used); weighted
class-conditional quantile with the test-point weight bound (Tibshirani et al. 2019 style, conservative max weight).
W8: R0 (alpha 5%) miss / benign rule-out by subgroup (sex, race White/Black, manufacturer GE/Siemens, Lung-RADS version,
size band, 1 vs >=2 nodules) and sensitivity analyses (1-year cancers; excluding labelled patients without timing;
benign denominator = all benign). Descriptive. -> results/w678.json"""
import os
import json, numpy as np, pandas as pd
from scipy.stats import beta
from sklearn.linear_model import LogisticRegression
L = pd.read_csv('data/luna25_patient.csv'); D = pd.read_csv(os.environ.get('DLCS_CSV', 'data/dlcs_patient.csv'))
info = pd.read_csv('/media/smart/LUNG_HDD1/duke/DLCSD24_CT_ImageInfo_v1.csv', usecols=['patient-id', 'Manufacturer']).drop_duplicates('patient-id')
D = D.merge(info, on='patient-id', how='left'); D['mfr'] = D.Manufacturer.fillna('').str.upper().map(lambda s: 'GE' if 'GE' in s else ('Siemens' if 'SIEMENS' in s else 'Other'))
yD = D.y.values.astype(int); BEN = ((D.y == 0) & (D.fu1y == 'Yes')).values
def cp(k, n): return [float(beta.ppf(.025, k, n - k + 1)) if k else 0.0, float(beta.ppf(.975, k + 1, n - k)) if k < n else 1.0] if n else [None, None]
def r0(s1, a): n = len(s1); k = int(np.floor(a * (n + 1))); return -np.inf if k < 1 else float(np.sort(s1)[k - 1])
def ev(ro, y, ben):
    n1 = int((y == 1).sum()); miss = int((ro & (y == 1)).sum())
    return dict(n_cancer=n1, misses=miss, miss_rate=miss / n1 if n1 else None, miss_ci=cp(miss, n1), n_benign=int(ben.sum()), benign_ruleout=float(ro[ben].mean()) if ben.sum() else None)
BANDS = [0, 6, 8, 15, 1e9]; band = lambda d: np.digitize(d, BANDS[1:-1], right=False)
out = {}
for mod in ['cnn', 'fmcib']:
    sL, yL, sD = L[mod].values, L.y.values, D[mod].values; R = {}
    for a in [.02, .05, .10]:
        bL, bD = band(L.dmax.values), band(D.dmax.values); ro = np.zeros(len(D), bool); per = {}
        for b in range(4):
            t = r0(sL[(yL == 1) & (bL == b)], a); ro |= (bD == b) & (sD < t)
            per[str(b)] = dict(t=float(t), n_luna_cancer=int(((yL == 1) & (bL == b)).sum()), **ev((bD == b) & (sD < t), yD * (bD == b), BEN & (bD == b)))
        R[f'R2_a{a}'] = dict(overall=ev(ro, yD, BEN), bands=per)
        # R3 weighted conformal
        X = lambda T: np.c_[np.log(np.maximum(T.dmax.values, .5)), T.age.values, (T.sex.astype(str).str.lower().str.startswith('m')).astype(float)]
        XS, XT = X(L), X(D); dc = LogisticRegression(C=1.0, max_iter=2000).fit(np.r_[XS, XT], np.r_[np.zeros(len(XS)), np.ones(len(XT))])
        odds = lambda Xx: dc.predict_proba(Xx)[:, 1] / dc.predict_proba(Xx)[:, 0] * len(XS) / len(XT)
        wS = odds(XS[yL == 1]); wT = odds(XT); s1 = sL[yL == 1]; o = np.argsort(s1); s1, wS = s1[o], wS[o]
        cw = np.cumsum(wS); ro3 = np.zeros(len(D), bool)
        for i in range(len(D)):
            tot = cw[-1] + wT[i]; k = np.searchsorted(cw / tot, a, side='right')  # number of cancers with cumulative weight share <= a
            t = -np.inf if k < 1 else s1[k - 1]; ro3[i] = sD[i] < t
        R[f'R3_a{a}'] = dict(overall=ev(ro3, yD, BEN), w_median_target=float(np.median(wT)), w_p95_target=float(np.percentile(wT, 95)))
    t5 = r0(sL[yL == 1], .05); ro0 = sD < t5
    SG = {}
    for name, col, vals in (('sex', D.sex.astype(str), ['Male', 'Female']), ('race', D.race, ['Caucasian/White', 'Black or African American']), ('manufacturer', D.mfr, ['GE', 'Siemens']),
                            ('lungrads_version', D.lr_ver.astype(str), ['1.0', '1.1']), ('size_band', pd.Series(band(D.dmax.values)).astype(str), ['0', '1', '2', '3']),
                            ('n_nodules', pd.Series(np.where(D.n_nod.values > 1, '>=2', '1')), ['1', '>=2'])):
        SG[name] = {v: ev(ro0 & (col.values == v), yD * (col.values == v), BEN & (col.values == v)) for v in vals}
    SENS = {}
    m1 = (D.y1 >= 0).values; SENS['one_year_cancers'] = ev(ro0[m1], D.y1.values[m1].astype(int), BEN[m1])
    keep = ~((D.y == 1) & (D.dx == 'none')).values; SENS['excl_no_timing'] = ev(ro0[keep], yD[keep], BEN[keep])
    SENS['benign_all'] = ev(ro0, yD, (D.y == 0).values)
    R['R0_a0.05_subgroups'] = SG; R['R0_a0.05_sensitivity'] = SENS; out[mod] = R
json.dump(out, open(os.environ.get('W678_OUT', 'results/w678.json'), 'w'), indent=1)
for mod in out:
    print(mod, {k: (v['overall']['misses'], round(v['overall']['benign_ruleout'], 3)) for k, v in out[mod].items() if k.startswith(('R2', 'R3'))})
    print(' sens', {k: (v['misses'], v['n_cancer'], round(v['benign_ruleout'], 3)) for k, v in out[mod]['R0_a0.05_sensitivity'].items()})
    for g, d in out[mod]['R0_a0.05_subgroups'].items(): print(' ', g, {k: (v['misses'], v['n_cancer']) for k, v in d.items()})
