"""W5b step 1 (GPU, inference only): frozen FMCIB features for DLCS nodule patches (same extractor and inputs as
paper4/src/score_models.py; no training). Also checks that the LUNA25-probe scores reproduce the stored DLCS fmcib
scores. -> data/dlcs_fmcib_feats.npz (local only, git-ignored)."""
import sys, os, glob, json, numpy as np, pandas as pd
sys.path.insert(0, os.path.expanduser("~/paper_fm")); import nlst_eval as NE
P = "/home/smart/paper4/data/patches"; H = os.path.expanduser("~/paper_fm")
ids = []; Xf = []
for f in sorted(glob.glob(f"{P}/*_ids.csv")):
    b = f[:-8]; ids.append(pd.read_csv(f)); Xf.append(np.load(f"{b}_fmcib.npy"))
I = pd.concat(ids, ignore_index=True); Xf = np.concatenate(Xf); print("nodules", len(I), Xf.shape, flush=True)
Ff, _ = NE.fm_features("fmcib", Xf)
s = NE.probe(np.load(f"{H}/feats/fmcib_luna25.npy"), Ff, json.load(open(f"{H}/check_results.json"))["chosen_C"])
ref = pd.read_csv("/home/smart/paper4/data/scores_cnn_fmcib_nodules.csv").set_index("nodule_id").reindex(I.nodule_id)["fmcib"].values
print("max |score - stored|", float(np.nanmax(np.abs(s - ref))), flush=True)
np.savez("data/dlcs_fmcib_feats.npz", feats=Ff.astype(np.float32), nodule_id=I.nodule_id.values, pid=I["patient-id"].values)
