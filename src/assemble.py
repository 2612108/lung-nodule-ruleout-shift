"""W3: patient-level score tables (LUNA25 earliest exam; DLCS) + sanity AUCs. Outputs in data/ (git-ignored)."""
import json, numpy as np, pandas as pd
from sklearn.metrics import roc_auc_score
P = '/home/smart/paper_pathology/exp'; F = '/home/smart/paper_fm/feats'
m = np.load(f'{P}/luna25_meta.npz', allow_pickle=True)
cnn = np.mean([np.load(f'{P}/preds/luna25_{k}_oof.npy') for k in ('cvck', 'cv_s1', 'cv_s2')], axis=0)
fm = np.load(f'{F}/fmcib_oof_nested.npy'); vol = np.load(f'{F}/auto_vol.npy')
assert len(fm) == len(cnn) == len(vol) == len(m['pid'])
N = pd.DataFrame(dict(pid=m['pid'], date=m['date'], y=m['label'], age=m['age'], sex=m['sex'], cnn=cnn, fmcib=fm,
                      diam=np.cbrt(6 * np.clip(vol, 0, None) / np.pi)))
first = N.groupby('pid').date.transform('min'); E = N[N.date == first]
L = E.groupby('pid').agg(y=('y', 'max'), cnn=('cnn', 'max'), fmcib=('fmcib', 'max'), dmax=('diam', 'max'),
                         age=('age', 'first'), sex=('sex', 'first'), n_nod=('y', 'size')).reset_index()
L.to_csv('/home/smart/paper8/data/luna25_patient.csv', index=False)
D = '/media/smart/USB_SSD/duke'
M = pd.read_csv(f'{D}/DLCSD24_metadata_v1.1.csv'); A = pd.read_csv(f'{D}/DLCSD24_Annotations.csv')
M.columns = ['pid', 'age', 'sex', 'race', 'smoke', 'lungrads', 'dx', 'screen_det', 'lr_ver', 'fu1y', 'group']
A['diam'] = A[['w', 'h']].max(axis=1)
Q = A.groupby('patient-id').agg(y=('Malignant_lbl', 'max'), dmax=('diam', 'max'), n_nod=('diam', 'size')).reset_index()
Q = Q.merge(M, left_on='patient-id', right_on='pid').drop(columns='pid')
S = pd.read_csv('/home/smart/paper4/data/scores_cnn_fmcib.csv'); Q = Q.merge(S, on='patient-id', how='left')
Q['dx'] = Q.dx.fillna('none'); Q['y1'] = np.where((Q.y == 1) & (Q.dx == 'Cancer DX within 1 year of screening'), 1, np.where((Q.y == 0) & (Q.fu1y == 'Yes'), 0, -1))
Q.to_csv('/home/smart/paper8/data/dlcs_patient.csv', index=False)
r = {'luna25': {'patients': len(L), 'cancers': int(L.y.sum()), 'nodules_total': len(N), 'auc_cnn': roc_auc_score(L.y, L.cnn),
                'auc_fmcib': roc_auc_score(L.y, L.fmcib), 'auc_size': roc_auc_score(L.y, L.dmax), 'nodule_auc_cnn': roc_auc_score(N.y, N.cnn)},
     'dlcs': {'patients': len(Q), 'cancers': int(Q.y.sum()), 'missing_scores': int(Q.cnn.isna().sum()),
              'benign_fu1y': int(((Q.y == 0) & (Q.fu1y == 'Yes')).sum()), 'cancer_1y': int((Q.y1 == 1).sum())}}
k = Q.cnn.notna(); r['dlcs'].update(auc_cnn=roc_auc_score(Q.y[k], Q.cnn[k]), auc_fmcib=roc_auc_score(Q.y[k], Q.fmcib[k]), auc_size=roc_auc_score(Q.y, Q.dmax))
json.dump(r, open('/home/smart/paper8/results/assemble.json', 'w'), indent=1); print(json.dumps(r, indent=1))
