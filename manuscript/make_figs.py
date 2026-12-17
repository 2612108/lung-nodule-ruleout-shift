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
# Fig 1 forest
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
save(f, "Figure_1.png")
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
save(f, "Figure_2.png")
# Fig 3 learning curves CNN
LC = W5["cnn"]["0.05"]["learning_curves"]; ms = sorted(LC, key=int); mx = [int(k) for k in ms]
f, (a, b) = plt.subplots(1, 2, figsize=(8, 3.4))
for r, lab, st in (("R4_local", "R4 local conformal", "-o"), ("R4_pooled", "R4 pooled", "-s"), ("R1d", "R1d intercept", "--^"), ("R1e", "R1e intercept+slope", "--v"), ("R1f", "R1f Platt", "--d")):
    a.plot(mx, [100 * LC[k][r]["miss_mean"] for k in ms], st, ms=4, label=lab); b.plot(mx, [100 * LC[k][r]["ruleout_mean"] for k in ms], st, ms=4)
a.fill_between(mx, [100 * LC[k]["R4_local"]["miss_p025"] for k in ms], [100 * LC[k]["R4_local"]["miss_p975"] for k in ms], color="C0", alpha=.15, lw=0, label="R4 local, 2.5–97.5th percentile")
a.axhline(5, ls="--", color="k", lw=.8); b.axhline(100 * W4["cnn"]["oracle_a0.05"]["benign_ruleout"], ls=":", color="k", lw=.8); b.text(mx[-1], 100 * W4["cnn"]["oracle_a0.05"]["benign_ruleout"] + 2, "oracle", ha="right", fontsize=8)
a.set_xlabel("Local labelled patients (m)"); b.set_xlabel("Local labelled patients (m)"); a.set_ylabel("Mean held-out miss rate (%)"); b.set_ylabel("Mean benign rule-out (%)")
a.set_title("A", loc="left", fontweight="bold"); b.set_title("B", loc="left", fontweight="bold"); f.legend(*a.get_legend_handles_labels(), frameon=False, fontsize=8, ncol=3, loc="lower center", bbox_to_anchor=(0.5, -0.14))
save(f, "Figure_3.png"); print(sorted(os.listdir(O)))
