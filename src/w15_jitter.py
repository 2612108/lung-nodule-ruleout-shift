"""W15 (mock review r4, post hoc): patch-centring robustness. DLCS CNN scores recomputed (15 checkpoints, GPU) with the 32^3
input cropped 2 voxels (2 mm) off-centre along each of the 6 axis directions; R0 (alpha 5%) misses per shift.
Training already used +-4 voxel random jitter. Output results/w15_jitter.json."""
import sys, os, glob, json, numpy as np, pandas as pd, torch
sys.path.insert(0, os.path.expanduser("~/paper_fm")); import nlst_eval as NE
P = os.path.expanduser("~/paper4/data/patches"); D = pd.read_csv("data/dlcs_patient.csv"); W4 = json.load(open("results/w4_transfer.json"))
ids = []; X = []
for f in sorted(glob.glob(f"{P}/*_ids.csv")): ids.append(pd.read_csv(f)); X.append(np.load(f"{f[:-8]}_cnn.npy"))
I = pd.concat(ids, ignore_index=True); X = np.concatenate(X)
shifts = [(0, 0, 0)] + [tuple(int(v) for v in s) for s in (2 * np.r_[np.eye(3), -np.eye(3)]).astype(int)]
models = []
for tag in ("cvck", "cv_s1", "cv_s2"):
    for k in range(5):
        m, fwd0 = NE.R.build("resclf"); m.bin_head = torch.nn.Linear(3, 2); m.load_state_dict(torch.load(f"{NE.EXP}/ckpt_luna25/{tag}_fold{k}.pt", map_location="cpu")); m.to(NE.R.dev).eval(); models.append((m, fwd0))
out = {}; y = D.y.values; ben = ((D.y == 0) & (D.fu1y == "Yes")).values
for sh in shifts:
    o = np.array([16, 16, 16]) + np.array(sh); ps = []
    with torch.no_grad():
        for m, fwd0 in models:
            p = []
            for i in range(0, len(X), 128):
                xb = torch.tensor(X[i:i + 128], device=NE.R.dev).float().unsqueeze(1)[:, :, o[0]:o[0] + 32, o[1]:o[1] + 32, o[2]:o[2] + 32]
                p.append(torch.softmax(m.bin_head(fwd0(m, xb)).float(), 1)[:, 1].cpu().numpy())
            ps.append(np.concatenate(p))
    s = I.assign(s=np.mean(ps, 0)).groupby("patient-id").s.max().reindex(D["patient-id"]).values
    t = W4["cnn"]["R0_a0.05"]["t"]; ro = s < t
    out[str(sh)] = dict(misses=int((ro & (y == 1)).sum()), benign_ruleout=float(ro[ben].mean())); print(sh, out[str(sh)], flush=True)
json.dump(out, open("results/w15_jitter.json", "w"), indent=1)
