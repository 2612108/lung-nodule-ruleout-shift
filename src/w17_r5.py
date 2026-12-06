"""W17 (mock review r5, post hoc): (1) largest-nodule aggregation instead of max over nodules (CNN, FMCIB) with the LUNA25
threshold re-derived the same way; (2) simulated thick slices: DLCS 1-mm CNN patches averaged over 2 adjacent z voxels and
re-expanded (approximating ~2 mm slice spacing as in LUNA25), re-scored with the 15 checkpoints (GPU); R0 misses.
Output results/w17_r5.json."""
import sys, os, glob, json, numpy as np, pandas as pd, torch
sys.path.insert(0, os.path.expanduser("~/paper_fm")); import nlst_eval as NE
from scipy.stats import beta
def cp(k, n): return [float(beta.ppf(.025, k, n - k + 1)) if k else 0.0, float(beta.ppf(.975, k + 1, n - k)) if k < n else 1.0]
def r0(s1, a): n = len(s1); k = int(np.floor(a * (n + 1))); return float(np.sort(s1)[k - 1])
D = pd.read_csv("data/dlcs_patient.csv"); y = D.y.values; ben = ((D.y == 0) & (D.fu1y == "Yes")).values
W4 = json.load(open("results/w4_transfer.json")); out = {}
# (1) largest nodule
N = pd.read_csv("/home/smart/paper4/data/scores_cnn_fmcib_nodules.csv"); A = pd.read_csv("/media/smart/LUNG_HDD1/duke/DLCSD24_Annotations.csv")
A["diam"] = A[["w", "h"]].max(axis=1); N = N.merge(A[["nodule_id", "diam"]], on="nodule_id")
big = N.sort_values("diam").groupby("patient-id").tail(1).set_index("patient-id").reindex(D["patient-id"])
mt = np.load("/home/smart/paper_pathology/exp/luna25_meta.npz", allow_pickle=True)
vol = np.load("/home/smart/paper_fm/feats/auto_vol.npy"); cnn = np.mean([np.load(f"/home/smart/paper_pathology/exp/preds/luna25_{k}_oof.npy") for k in ("cvck", "cv_s1", "cv_s2")], 0)
fm = np.load("/home/smart/paper_fm/feats/fmcib_oof_nested.npy")
LN = pd.DataFrame(dict(pid=mt["pid"], date=mt["date"], y=mt["label"], vol=vol, cnn=cnn, fmcib=fm)); LN = LN[LN.date == LN.groupby("pid").date.transform("min")]
LB = LN.sort_values("vol").groupby("pid").tail(1); LY = LN.groupby("pid").y.max().reindex(LB.pid).values
for m in ("cnn", "fmcib"):
    t = r0(LB[m].values[LY == 1], .05); s = big[m].values; ro = s < t; k = int((ro & (y == 1)).sum())
    out[f"largest_{m}"] = dict(misses=k, ci=cp(k, 144), benign_ruleout=float(ro[ben].mean()))
# (2) thick-slice simulation (CNN)
P = "/home/smart/paper4/data/patches"; ids = []; X = []
for f in sorted(glob.glob(f"{P}/*_ids.csv")): ids.append(pd.read_csv(f)); X.append(np.load(f"{f[:-8]}_cnn.npy"))
I = pd.concat(ids, ignore_index=True); X = np.concatenate(X).astype(np.float32)
Xt = X.reshape(len(X), 32, 2, 64, 64).mean(2).repeat(2, axis=1)  # z is axis 1 (LPS volume order z,y,x)
ps = []
for tag in ("cvck", "cv_s1", "cv_s2"):
    for k in range(5):
        m_, fwd0 = NE.R.build("resclf"); m_.bin_head = torch.nn.Linear(3, 2); m_.load_state_dict(torch.load(f"{NE.EXP}/ckpt_luna25/{tag}_fold{k}.pt", map_location="cpu")); m_.to(NE.R.dev).eval(); p = []
        with torch.no_grad():
            for i in range(0, len(Xt), 128):
                xb = NE.R.crop(torch.tensor(Xt[i:i + 128], device=NE.R.dev).unsqueeze(1), 32, False); p.append(torch.softmax(m_.bin_head(fwd0(m_, xb)).float(), 1)[:, 1].cpu().numpy())
        ps.append(np.concatenate(p))
s = I.assign(s=np.mean(ps, 0)).groupby("patient-id").s.max().reindex(D["patient-id"]).values; ro = s < W4["cnn"]["R0_a0.05"]["t"]; k = int((ro & (y == 1)).sum())
from sklearn.metrics import roc_auc_score
out["thick2mm_cnn"] = dict(misses=k, ci=cp(k, 144), benign_ruleout=float(ro[ben].mean()), auc=float(roc_auc_score(y, s)))
print(json.dumps(out, indent=0)); json.dump(out, open("results/w17_r5.json", "w"), indent=1)
