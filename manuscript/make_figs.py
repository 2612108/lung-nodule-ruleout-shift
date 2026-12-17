"""Bài 8 figures (British Journal of Radiology): 600 dpi RGB TIFF + PNG, from results/*.json only."""
import json, os, matplotlib
matplotlib.use("Agg"); import matplotlib.pyplot as plt, numpy as np
H = os.path.dirname(os.path.abspath(__file__)); R = f"{H}/../results"; O = f"{H}/figures"; os.makedirs(O, exist_ok=True)
W4 = json.load(open(f"{R}/w4_transfer.json")); W5 = json.load(open(f"{R}/w5_recal.json")); W8 = json.load(open(f"{R}/w678.json"))
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 10, "axes.spines.top": False, "axes.spines.right": False})
C = {"cnn": "#1f5aa6", "fmcib": "#c2571a"}; MK = {"cnn": "o", "fmcib": "s"}; HT = {"cnn": "", "fmcib": "///"}; LAB = {"cnn": "CNN", "fmcib": "FMCIB"}
def save(f, n):
    f.savefig(f"{O}/{n}", dpi=300, facecolor="white", bbox_inches="tight")  # preview PNG
    f.savefig(f"{O}/fig{n.split('_')[1].split('.')[0]}.tiff", dpi=600, facecolor="white", bbox_inches="tight", pil_kwargs={"compression": "tiff_lzw"}); plt.close(f)  # BJR file

# Fig 1 study workflow (real LUNA25 CT crops, CC BY 4.0; DLCS images are not shown: licence)
def fig_workflow():
    import pandas as pd
    from matplotlib.patches import FancyBboxPatch, FancyArrowPatch
    FM = os.path.expanduser("~/paper_fm"); import sys; sys.path.insert(0, FM)
    from fm_pilot import CSV
    X = np.load(f"{FM}/feats/raw64_1mm_luna25.npy", mmap_mode="r"); lab = pd.read_csv(CSV).label.values
    L = pd.read_csv(f"{H}/../data/luna25_patient.csv"); D = pd.read_csv(f"{H}/../data/dlcs_patient.csv"); t = W4["cnn"]["R0_a0.05"]["t"]
    assert int((D.cnn[D.y == 1] < t).sum()) == W4["cnn"]["R0_a0.05"]["misses"]
    PAL = ["#e3edf8", "#e6f2e1", "#fdf0d9", "#f6e3e3"]; f = plt.figure(figsize=(9.6, 4.3)); bg = f.add_axes([0, 0, 1, 1]); bg.axis("off"); bg.set_xlim(0, 1); bg.set_ylim(0, 1)
    xs = [0.015, 0.265, 0.515, 0.765]; w = 0.22; y0 = 0.33; h = 0.62
    ttl = ["Development cohort", "Two models", "Rule-out threshold", "External test"]
    for i, x in enumerate(xs):
        bg.add_patch(FancyBboxPatch((x, y0), w, h, boxstyle="round,pad=0.004,rounding_size=0.015", fc=PAL[i], ec="0.45", lw=0.8))
        bg.text(x + 0.024, y0 + h - 0.052, str(i + 1), color="w", ha="center", va="center", fontsize=9, fontweight="bold", bbox=dict(boxstyle="circle,pad=0.25", fc="0.25", ec="none"))
        bg.text(x + 0.045, y0 + h - 0.052, ttl[i], ha="left", va="center", fontsize=10, fontweight="bold")
        if i < 3: bg.add_patch(FancyArrowPatch((x + w + 0.004, y0 + h / 2), (xs[i + 1] - 0.004, y0 + h / 2), arrowstyle="-|>", mutation_scale=14, color="0.2", lw=1.4))
    # panel 1: four real LUNA25 nodules (axial, 32-mm field, -1000 to 400 HU)
    rng = np.random.RandomState(8); sel = list(rng.choice(np.where(lab == 1)[0], 2, replace=False)) + list(rng.choice(np.where(lab == 0)[0], 2, replace=False))
    for k, idx in enumerate(sel):
        a = f.add_axes([xs[0] + 0.012 + (k % 2) * 0.1, y0 + 0.315 - (k // 2) * 0.2, 0.095, 0.16]); a.imshow(np.clip(np.asarray(X[idx][32, 16:48, 16:48], float), -1000, 400), cmap="gray", vmin=-1000, vmax=400); a.set_xticks([]); a.set_yticks([]); [sp.set_visible(False) for sp in a.spines.values()]
        a.set_title("cancer" if k < 2 else "benign", fontsize=7, pad=1.5)
    bg.text(xs[0] + w / 2, y0 + 0.055, "LUNA25 (NLST)\n2,120 patients, 333 with cancer", ha="center", va="center", fontsize=8)
    # panel 2: models
    for k, (nm, sub) in enumerate((("CNN", "3D residual network\n(primary)"), ("FMCIB", "foundation-model probe\n(secondary)"))):
        yy = y0 + 0.36 - k * 0.17
        bg.add_patch(FancyBboxPatch((xs[1] + 0.02, yy), w - 0.04, 0.13, boxstyle="round,pad=0.003,rounding_size=0.01", fc="w", ec=C[nm.lower()], lw=1.4))
        bg.text(xs[1] + w / 2, yy + 0.065, f"{nm}\n{sub}", ha="center", va="center", fontsize=8)
    bg.text(xs[1] + w / 2, y0 + 0.085, "Patient score =\nmaximum over nodules", ha="center", va="center", fontsize=8)
    # panels 3 and 4: real score distributions of cancer patients with the R0 threshold
    bins = np.linspace(-3, 0, 25)
    for i, (S, lbl, cap) in enumerate(((L.cnn[L.y == 1], "LUNA25 cancers", "5% of cancers below\nthe threshold (R0)"), (D.cnn[D.y == 1], "DLCS cancers", "DLCS (Duke)\n1,613 patients, 144 with cancer\nsame threshold: misses counted"))):
        x = xs[2 + i]; a = f.add_axes([x + 0.03, y0 + 0.2, w - 0.045, 0.3]); v = np.log10(np.clip(S, 1e-3, 1))
        a.hist(v[v >= np.log10(t)], bins=bins, color="0.6", ec="w", lw=0.3); a.hist(v[v < np.log10(t)], bins=bins, color="#b3261e", ec="w", lw=0.3, hatch="////")
        a.axvline(np.log10(t), color="k", ls="--", lw=1); a.set_xticks([-3, -2, -1, 0]); a.set_xticklabels(["0.001", "0.01", "0.1", "1"], fontsize=6.5); a.set_yticks([]); a.spines["left"].set_visible(False)
        a.set_xlabel(f"CNN score, {lbl}", fontsize=7, labelpad=1); a.patch.set_alpha(0)
        a.text(np.log10(t) - 0.08, a.get_ylim()[1] * 0.9, "missed", color="#b3261e", ha="right", fontsize=7)
        bg.text(x + w / 2, y0 + (0.07 if i == 0 else 0.065), cap, ha="center", va="center", fontsize=7.5 if i else 8)
    # evaluation and repair boxes (dashed), both fed by panel 4
    for (x, ww, txt) in ((0.265, 0.47, "Repair strategies\nR1 probability recalibration, R2 size bands, R3 covariate weighting,\nR4 local threshold from m labelled patients, R5a probe retraining"),
                         (0.765, 0.22, "Evaluation: miss rate (primary),\nbenign rule-out; comparators\nLung-RADS ≤2 and size <6 mm")):
        bg.add_patch(FancyBboxPatch((x, 0.04), ww, 0.2, boxstyle="round,pad=0.004,rounding_size=0.015", fc="w", ec="0.3", lw=1, ls="--")); bg.text(x + ww / 2, 0.14, txt, ha="center", va="center", fontsize=7.5)
    bg.add_patch(FancyArrowPatch((xs[3] + w / 2, y0 - 0.006), (xs[3] + w / 2, 0.25), arrowstyle="-|>", mutation_scale=14, color="0.2", lw=1.4))
    bg.add_patch(FancyArrowPatch((0.739, 0.14), (0.761, 0.14), arrowstyle="-|>", mutation_scale=14, color="0.2", lw=1.4))
    save(f, "Figure_1.png")
fig_workflow()
# Fig 2 forest
rows = [("R0 conformal (primary)", lambda m: W4[m]["R0_a0.05"]), ("R0-PAC", lambda m: W4[m]["R0PAC_a0.05"]),
        ("R1b known prevalence", lambda m: W5[m]["0.05"]["R1b"]), ("R1c estimated prevalence", lambda m: W5[m]["0.05"]["R1c"]),
        ("R2 size bands (invalid by design)", lambda m: W8[m]["R2_a0.05"]["overall"]), ("R3 covariate weighted (invalid by design)", lambda m: W8[m]["R3_a0.05"]["overall"]), ("Oracle (set on DLCS)", lambda m: W4[m]["oracle_a0.05"]),
        ("Lung-RADS ≤2", lambda m: W5["comparators"]["lungrads_le2"]), ("Largest nodule <6 mm", lambda m: W5["comparators"]["size_lt6"])]
f, ax = plt.subplots(figsize=(7, 4.6))
for i, (lab, g) in enumerate(rows):
    for j, m in enumerate(("cnn", "fmcib")):
        if i >= 7 and j == 1: continue
        d = g(m); y = -i + (0.15 if j == 0 else -0.15) * (i < 7); e = 100 * np.array(d["miss_ci"]); x = 100 * d["miss_rate"]
        col = C[m] if i < 7 else "0.35"
        ax.errorbar(x, y, xerr=[[x - e[0]], [e[1] - x]], fmt=(MK[m] if i < 7 else "D"), color=col, ms=5, capsize=2, lw=1.2, label=LAB[m] if i == 0 else None)
ax.axvline(5, ls="--", color="k", lw=1); ax.set_yticks([-i for i in range(len(rows))]); ax.set_yticklabels([r[0] for r in rows])
ax.set_xlabel("Realised miss rate on DLCS (%)"); ax.errorbar([], [], xerr=[], fmt="D", color="0.35", label="Comparator"); ax.legend(frameon=False, loc="lower right"); ax.set_xlim(-1, 40)
save(f, "Figure_2.png")
# Fig 2 misses by size band and timing
f, (a, b) = plt.subplots(1, 2, figsize=(9, 3.6)); bands = ["<6", "6–<8", "8–<15", "≥15"]; x = np.arange(4)
for j, m in enumerate(("cnn", "fmcib")):
    S = W8[m]["R0_a0.05_subgroups"]["size_band"]; r = [100 * S[k]["misses"] / S[k]["n_cancer"] for k in "0123"]
    a.bar(x + (j - .5) * .38, r, .36, color=C[m], hatch=HT[m], edgecolor="white", label=LAB[m])
    for xi, k in zip(x, "0123"): a.text(xi + (j - .5) * .38, r[int(k)] + 1.5, f"{S[k]['misses']}/{S[k]['n_cancer']}", ha="center", va="bottom", fontsize=8, rotation=90, bbox=dict(facecolor="white", edgecolor="none", pad=0.5))
a.set_ylim(0, 95); a.axhline(5, ls="--", color="k", lw=.8, zorder=0); a.set_xticks(x); a.set_xticklabels(bands); a.set_xlabel("Largest nodule (mm)"); a.set_ylabel("Missed cancer patients (%)"); a.set_title("A", loc="left", fontweight="bold"); a.legend(frameon=False)
cats = ["≤1 year", ">1 year", "No date"]; x = np.arange(3)
for j, m in enumerate(("cnn", "fmcib")):
    s = W8[m]["R0_a0.05_sensitivity"]; o, t = s["one_year_cancers"], s["excl_no_timing"]; al = W4[m]["R0_a0.05"]
    mis = [o["misses"], t["misses"] - o["misses"], al["misses"] - t["misses"]]; n = [o["n_cancer"], t["n_cancer"] - o["n_cancer"], al["n_cancer"] - t["n_cancer"]]
    r = [100 * p / q for p, q in zip(mis, n)]; b.bar(x + (j - .5) * .38, r, .36, color=C[m], hatch=HT[m], edgecolor="white")
    for xi in range(3): b.text(xi + (j - .5) * .38, r[xi] + 1.5, f"{mis[xi]}/{n[xi]}", ha="center", va="bottom", fontsize=8, rotation=90, bbox=dict(facecolor="white", edgecolor="none", pad=0.5))
b.set_ylim(0, 95); b.set_ylabel("Missed cancer patients (%)"); b.set_xticks(x); b.set_xticklabels(cats); b.set_xlabel("Time from scan to diagnosis"); b.set_title("B", loc="left", fontweight="bold")
b.axhline(5, ls="--", color="k", lw=.8, zorder=0)
save(f, "Figure_3.png")
# Fig 3 learning curves CNN
LC = W5["cnn"]["0.05"]["learning_curves"]; ms = sorted(LC, key=int); mx = [int(k) for k in ms]
f, (a, b) = plt.subplots(1, 2, figsize=(8, 3.4))
for r, lab, st in (("R4_local", "R4 local conformal", "-o"), ("R4_pooled", "R4 pooled", "-s"), ("R1d", "R1d intercept", "--^"), ("R1e", "R1e intercept+slope", "--v"), ("R1f", "R1f Platt", "--d")):
    a.plot(mx, [100 * LC[k][r]["miss_mean"] for k in ms], st, ms=4, label=lab); b.plot(mx, [100 * LC[k][r]["ruleout_mean"] for k in ms], st, ms=4)
a.fill_between(mx, [100 * LC[k]["R4_local"]["miss_p025"] for k in ms], [100 * LC[k]["R4_local"]["miss_p975"] for k in ms], color="C0", alpha=.15, lw=0, label="R4 local, 2.5–97.5th percentile")
a.axhline(5, ls="--", color="k", lw=.8); b.axhline(100 * W4["cnn"]["oracle_a0.05"]["benign_ruleout"], ls=":", color="k", lw=.8); b.text(mx[-1], 100 * W4["cnn"]["oracle_a0.05"]["benign_ruleout"] + 2, "oracle", ha="right", fontsize=8)
a.set_xlabel("Local labelled patients (m)"); b.set_xlabel("Local labelled patients (m)"); a.set_ylabel("Mean held-out miss rate (%)"); b.set_ylabel("Mean benign rule-out (%)")
a.set_title("A", loc="left", fontweight="bold"); b.set_title("B", loc="left", fontweight="bold"); f.legend(*a.get_legend_handles_labels(), frameon=False, fontsize=8, ncol=3, loc="lower center", bbox_to_anchor=(0.5, -0.14))
save(f, "Figure_4.png"); print(sorted(os.listdir(O)))
