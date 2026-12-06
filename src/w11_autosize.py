"""W11 (mock review r2, post hoc): harmonized nodule size. The LUNA25 size (largest inscribed ball in the -400 HU mask
within 5 mm of the centre of the 1 mm 64^3 crop; paper_fm/size_baseline.py) is applied unchanged to the DLCS 1 mm 64^3
CNN patches (window [-1000,400] -> [0,1], inverted to HU). Writes data/dlcs_patient_auto.csv (dmax = automatic size,
dmax_box kept) and results/w11_autosize.json (size comparator with matched model comparison, timing x size table)."""
import glob, json, numpy as np, pandas as pd
from scipy import ndimage as ndi
from scipy.stats import beta
P = '/home/smart/paper4/data/patches'; D = pd.read_csv('data/dlcs_patient.csv'); L = pd.read_csv('data/luna25_patient.csv')
c = np.array([32, 32, 32]); dist = np.sqrt(((np.indices((64, 64, 64)).T - c) ** 2).sum(-1)).T
def diam(a):
    hu = a.astype(np.float32) * 1400 - 1000; e = ndi.distance_transform_edt(hu > -400); r = e[dist <= 5].max()
    return 2 * float(r)  # cbrt(6V/pi) of the ball = 2r
rows = []
for f in sorted(glob.glob(f'{P}/*_ids.csv')):
    I = pd.read_csv(f); X = np.load(f[:-8] + '_cnn.npy', mmap_mode='r'); I['auto'] = [diam(X[i]) for i in range(len(I))]; rows.append(I)
I = pd.concat(rows); A = I.groupby('patient-id').auto.max()
D['dmax_box'] = D.dmax; D['dmax'] = A.reindex(D['patient-id']).values
D.to_csv('data/dlcs_patient_auto.csv', index=False)
def cp(k, n): return [float(beta.ppf(.025, k, n - k + 1)) if k else 0.0, float(beta.ppf(.975, k + 1, n - k)) if k < n else 1.0]
y = D.y.values; ben = ((D.y == 0) & (D.fu1y == 'Yes')).values; sz = (D.dmax < 6).values; out = {'dlcs_auto_q': [float(x) for x in D.dmax.quantile([.25, .5, .75])],
     'corr_box_auto': float(np.corrcoef(D.dmax, D.dmax_box)[0, 1])}
k = int((sz & (y == 1)).sum()); out['size_lt6_auto'] = dict(misses=k, miss_rate=k / 144, miss_ci=cp(k, 144), benign_ruleout=float(sz[ben].mean()))
rng = np.random.RandomState(7)
for m in ('cnn', 'fmcib'):
    s = D[m].values; t = np.sort(s[y == 1])[k] if k < 144 else np.inf; mo = s < t; d = float(mo[ben].mean() - sz[ben].mean()); B = []
    for _ in range(2000):
        i = rng.randint(0, len(D), len(D)); bi = ben[i]
        if bi.sum(): B.append(mo[i][bi].mean() - sz[i][bi].mean())
    out[f'{m}_matched_size_auto'] = dict(model_ruleout=float(mo[ben].mean()), diff=d, ci=[float(np.percentile(B, 2.5)), float(np.percentile(B, 97.5))])
band = lambda v: np.digitize(v, [6, 8, 15])
tim = np.where(D.dx == 'Cancer DX within 1 year of screening', '<=1y', np.where(D.dx == 'none', 'undated', '>1y'))
for nm, v in (('box', D.dmax_box.values), ('auto', D.dmax.values)):
    T = pd.crosstab(band(v)[y == 1], tim[y == 1]); out[f'timing_x_size_{nm}'] = {str(r): T.loc[r].to_dict() for r in T.index}
json.dump(out, open('results/w11_autosize.json', 'w'), indent=1); print(json.dumps(out, indent=0)[:1500])
