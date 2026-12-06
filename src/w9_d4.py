"""W9 / D4 (Protocol_v1 decision D4): fold-matched DLCS re-scoring so that development and external scores come from the
same ensemble. CNN: each of the 15 LUNA25 checkpoints scored separately on DLCS (GPU); FMCIB: per-fold probe (C chosen in
the nested LUNA25 CV) instead of the 5-probe mean. Variants per model, alpha in {2,5,10}%:
  A  pooled LUNA25 OOF threshold (as R0) applied to DLCS scored by fold k's models only (k = 0..4)  [score-matched]
  B  fold-k LUNA25 OOF cancers only -> threshold, applied to DLCS scored by fold k's models   [score- and model-matched]
  C  single checkpoints (CNN, 15) with the pooled threshold
Patient score = max over nodules (as primary). Outputs results/w9_d4.json; per-checkpoint DLCS scores in data/ (git-ignored)."""
import sys, os, glob, json
import numpy as np, pandas as pd
sys.path.insert(0, os.path.expanduser("~/paper_fm"))
import nlst_eval as NE
from fm_pilot import folds
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline
from scipy.stats import beta, binomtest
P = os.path.expanduser("~/paper4/data/patches"); H = os.path.expanduser("~/paper_fm"); EXP = NE.EXP
L = pd.read_csv("data/luna25_patient.csv"); D = pd.read_csv("data/dlcs_patient.csv")
ben = ((D.y == 0) & (D.fu1y == "Yes")).values; yD = D.y.values
def cp(k, n): return [float(beta.ppf(.025, k, n - k + 1)) if k else 0.0, float(beta.ppf(.975, k + 1, n - k)) if k < n else 1.0]
def r0(s1, a): n = len(s1); k = int(np.floor(a * (n + 1))); return -np.inf if k < 1 else float(np.sort(s1)[k - 1])
def ev(t, s, a):
    m = int(((s < t) & (yD == 1)).sum()); n1 = int(yD.sum())
    return dict(t=t, misses=m, miss_rate=m / n1, miss_ci=cp(m, n1), p_vs_alpha=float(binomtest(m, n1, a, alternative="greater").pvalue), benign_ruleout=float((s[ben] < t).mean()))
# ---- DLCS per-checkpoint CNN scores (GPU) ----
cache = "data/dlcs_cnn_perckpt.npz"
ids = []; Xc = []
for f in sorted(glob.glob(f"{P}/*_ids.csv")): ids.append(pd.read_csv(f)); Xc.append(np.load(f"{f[:-8]}_cnn.npy"))
I = pd.concat(ids, ignore_index=True); Xc = np.concatenate(Xc)
if not os.path.exists(cache):
    S = {}
    for tag in ("cvck", "cv_s1", "cv_s2"):
        import torch
        for k in range(5):
            ck = f"{EXP}/ckpt_luna25/{tag}_fold{k}.pt"; m, fwd0 = NE.R.build("resclf"); m.bin_head = torch.nn.Linear(3, 2)
            m.load_state_dict(torch.load(ck, map_location="cpu")); m.to(NE.R.dev).eval(); p = []
            with torch.no_grad():
                for i in range(0, len(Xc), 128):
                    xb = NE.R.crop(torch.tensor(Xc[i:i + 128], device=NE.R.dev).float().unsqueeze(1), 32, False)
                    p.append(torch.softmax(m.bin_head(fwd0(m, xb)).float(), 1)[:, 1].cpu().numpy())
            S[f"{tag}_f{k}"] = np.concatenate(p); print(tag, k, flush=True)
    np.savez(cache, **S)
S = dict(np.load(cache))
I["cnn_all"] = np.mean([S[k] for k in S], 0)
chk = I.groupby("patient-id").cnn_all.max().reindex(D["patient-id"]).values
print("max |patient score - stored|", float(np.nanmax(np.abs(chk - D.cnn.values))), flush=True)
# ---- FMCIB per-fold probe ----
mt = np.load(f"{EXP}/luna25_meta.npz", allow_pickle=True); yN = mt["label"].astype(int); fo = folds(mt["pid"])
FL = np.load(f"{H}/feats/fmcib_luna25.npy"); Cs = json.load(open(f"{H}/check_results.json"))["chosen_C"]
z = np.load("data/dlcs_fmcib_feats.npz", allow_pickle=True)
fm = pd.DataFrame(dict(pid=z["pid"]))
for k, C in enumerate(Cs):
    fm[f"f{k}"] = make_pipeline(StandardScaler(), LogisticRegression(C=C, max_iter=3000, class_weight="balanced")).fit(FL[fo != k], yN[fo != k]).predict_proba(z["feats"])[:, 1]
fm["all"] = fm[[f"f{k}" for k in range(5)]].mean(1)
chk = fm.groupby("pid")["all"].max().reindex(D["patient-id"]).values
print("fmcib max |patient score - stored|", float(np.nanmax(np.abs(chk - D.fmcib.values))), flush=True)
# LUNA25 patient fold (fold of the patient's nodules)
pf = pd.Series(fo, index=mt["pid"].astype(int)).groupby(level=0).first(); Lf = pf.reindex(L.pid).values
out = {}
for mod in ("cnn", "fmcib"):
    if mod == "cnn":
        fold_s = {k: I.assign(s=np.mean([S[f"{t}_f{k}"] for t in ("cvck", "cv_s1", "cv_s2")], 0)).groupby("patient-id").s.max().reindex(D["patient-id"]).values for k in range(5)}
        single = {c: I.assign(s=S[c]).groupby("patient-id").s.max().reindex(D["patient-id"]).values for c in S}
    else:
        fold_s = {k: fm.groupby("pid")[f"f{k}"].max().reindex(D["patient-id"]).values for k in range(5)}; single = {}
    sL, yL = L[mod].values, L.y.values; R = {}; assert not np.isnan(Lf).any()
    for a in (.02, .05, .10):
        t = r0(sL[yL == 1], a)
        A = [ev(t, fold_s[k], a) for k in range(5)]
        B = [ev(r0(sL[(yL == 1) & (Lf == k)], a), fold_s[k], a) for k in range(5)]
        Cv = [ev(t, single[c], a) for c in single]
        R[str(a)] = dict(A_pooled_threshold_fold_scores=A, B_fold_threshold_fold_scores=B, C_single_ckpt=Cv,
                         summary=dict(A_misses=[x["misses"] for x in A], B_misses=[x["misses"] for x in B], C_misses_range=[min(x["misses"] for x in Cv), max(x["misses"] for x in Cv)] if Cv else None,
                                      A_ruleout=[round(x["benign_ruleout"], 3) for x in A], B_ruleout=[round(x["benign_ruleout"], 3) for x in B]))
        print(mod, a, R[str(a)]["summary"], flush=True)
    out[mod] = R
json.dump(out, open("results/w9_d4.json", "w"), indent=1)
