"""Bài 8: fill {{key}} placeholders and [@key] citations in *_src.md from results/*.json and refs.json (Vancouver, numbered by first appearance)."""
import json, re, os
from scipy.stats import binomtest
H = os.path.dirname(os.path.abspath(__file__)); R = f"{H}/../results"
W4 = json.load(open(f"{R}/w4_transfer.json")); W5 = json.load(open(f"{R}/w5_recal.json")); W8 = json.load(open(f"{R}/w678.json"))
WB = json.load(open(f"{R}/w5b_r5a.json")); AS = json.load(open(f"{R}/assemble.json")); REFS = json.load(open(f"{H}/refs.json"))
FIX = {"Clinical Radiology": "Clin Radiol", "Foundations and Trends® in Machine Learning": "Found Trends Mach Learn", "CLOPPER CJ, PEARSON ES. THE USE OF CONFIDENCE OR FIDUCIAL LIMITS ILLUSTRATED IN THE CASE OF THE BINOMIAL": "Clopper CJ, Pearson ES. The use of confidence or fiducial limits illustrated in the case of the binomial", "TUSHAR FI": "Tushar FI", "W. Wille MM": "Wille MMW", "CHEST 2": "Chest 2"}
for _k in REFS:
    for _a, _b in FIX.items(): REFS[_k] = REFS[_k].replace(_a, _b)
def pc(x, nd=1): return f"{100 * x:.{nd}f}%"
def pcn(x, nd=1): return f"{100 * x:.{nd}f}"
def ci(c): return f"{pcn(c[0])}–{pcn(c[1])}%"
def mr(d): return f"{d['misses']}/{d.get('n_cancer', 144)} ({pc(d['miss_rate'])}; 95% CI: {ci(d['miss_ci'])})"
def mrs(d): return f"{d['misses']} ({pc(d['miss_rate'])})"
def P(p): return "< .001" if p < .001 else f"{p:.2f}" if p >= .01 else f"{p:.3f}"
def pp(x): return f"{100 * x:+.1f}".replace("-", "−")
V = {}
m = W4["meta"]; V.update(nL=f"{m['n_luna25']:,}", cL=m["cancers_luna25"], pL=pc(m["prev_luna25"]), nD=f"{m['n_dlcs']:,}", cD=m["cancers_dlcs"], pD=pc(m["prev_dlcs"]), bD=m["benign_fu1y"])
V.update(aucL_cnn=f"{AS['luna25']['auc_cnn']:.2f}", aucL_fm=f"{AS['luna25']['auc_fmcib']:.2f}", aucD_cnn=f"{AS['dlcs']['auc_cnn']:.2f}", aucD_fm=f"{AS['dlcs']['auc_fmcib']:.2f}", c1y=AS["dlcs"]["cancer_1y"])
for mo, k in (("cnn", "c"), ("fmcib", "f")):
    for a, ak in (("0.02", "2"), ("0.05", "5"), ("0.1", "10")):
        d = W4[mo][f"R0_a{a}"]; V[f"{k}R0_{ak}"] = mr(d); V[f"{k}R0_{ak}s"] = mrs(d); V[f"{k}R0_{ak}ro"] = pc(d["benign_ruleout"]); V[f"{k}R0_{ak}p"] = P(d["p_exceed_5"]); V[f"{k}R0_{ak}pa"] = P(binomtest(d["misses"], d["n_cancer"], float(a), alternative="greater").pvalue)
        V[f"{k}R0_{ak}roL"] = pc(d["luna25_ruleout"]); V[f"{k}R0_{ak}npv"] = pc(d["npv"]); V[f"{k}R0_{ak}t"] = f"{d['t']:.3f}"
        d = W4[mo][f"R0PAC_a{a}"]; V[f"{k}PAC_{ak}"] = mrs(d); V[f"{k}PAC_{ak}ro"] = pc(d["benign_ruleout"])
        d = W4[mo][f"oracle_a{a}"]; V[f"{k}OR_{ak}"] = mrs(d); V[f"{k}OR_{ak}ro"] = pc(d["benign_ruleout"])
        for r in ("R1b", "R1c"): d = W5[mo][a][r]; V[f"{k}{r}_{ak}"] = mrs(d); V[f"{k}{r}_{ak}ro"] = pc(d["benign_ruleout"])
        for r in ("R2", "R3"):
            d = W8[mo][f"{r}_a{a}"]["overall"]; V[f"{k}{r}_{ak}"] = mrs(d); V[f"{k}{r}_{ak}ro"] = pc(d["benign_ruleout"])
    S = W8[mo]["R0_a0.05_subgroups"]["size_band"]
    for b in "0123": V[f"{k}sz{b}"] = f"{S[b]['misses']}/{S[b]['n_cancer']}"
    V[f"{k}sz23"] = f"{S['2']['misses'] + S['3']['misses']}/{S['2']['n_cancer'] + S['3']['n_cancer']}"
    for g in ("sex", "race", "manufacturer", "n_nodules"):
        for kk, d in W8[mo]["R0_a0.05_subgroups"][g].items(): V[f"{k}sg_{g}_{kk[:5]}"] = f"{d['misses']}/{d['n_cancer']} ({pc(d['miss_rate'])})"
    for s in ("one_year_cancers", "excl_no_timing"): V[f"{k}sens_{s}"] = mr(W8[mo]["R0_a0.05_sensitivity"][s])
    LC = W5[mo]["0.05"]["learning_curves"]
    for mm in ("200", "400", "600", "800"):
        for r in ("R4_local", "R4_pooled", "R1d", "R1e", "R1f"):
            x = LC[mm][r]; V[f"{k}lc_{r}_{mm}"] = pc(x["miss_mean"]); V[f"{k}lc_{r}_{mm}ro"] = pc(x["ruleout_mean"]); V[f"{k}lc_{r}_{mm}ok"] = pc(x["frac_ok"], 0)
    for x, r in (("lrd", "lungrads_le2"), ("sz6", "size_lt6")):
        d = W5["comparators"][r]; V[f"{x}"] = mr(d); V[f"{x}ro"] = pc(d["benign_ruleout"])
        d = W5["comparators"][f"{mo}_matched_{r}"]; V[f"{k}m_{x}ro"] = pc(d["model_ruleout"]); V[f"{k}m_{x}d"] = f"{pp(d['diff_ruleout'])} percentage points (95% CI: {pp(d['diff_ci'][0])} to {pp(d['diff_ci'][1])})"
for mm in ("300", "400", "600", "800"):
    for r in ("R5a_pool1", "R5a_pool5", "R5a_warm", "R4_half_source"):
        x = WB["learning_curves_a05"][mm][r]; V[f"r5_{r}_{mm}"] = pc(x["miss_mean"]); V[f"r5_{r}_{mm}ro"] = pc(x["ruleout_mean"])
V.update(r5_auc_src=f"{WB['dlcs_auc_source_head']:.2f}", r5_auc_cv=f"{WB['luna25_cv_auc']:.2f}")
V.update(w_med=f"{W8['cnn']['R3_a0.05']['w_median_target']:.2f}", w_p95=f"{W8['cnn']['R3_a0.05']['w_p95_target']:.1f}")
def fill(t):
    def sub(mt):
        k = mt.group(1)
        if k not in V: raise KeyError(k)
        return str(V[k])
    return re.sub(r"\{\{([\w>=]+)\}\}", sub, t)
ORDER = []
def cite(t):
    def sub(mt):
        ks = [k.strip().lstrip("@") for k in mt.group(1).split(";")]
        for k in ks:
            if k not in REFS: raise KeyError("ref " + k)
            if k not in ORDER: ORDER.append(k)
        ns = sorted(ORDER.index(k) + 1 for k in ks); out = []; i = 0
        while i < len(ns):
            j = i
            while j + 1 < len(ns) and ns[j + 1] == ns[j] + 1: j += 1
            out.append(f"{ns[i]}–{ns[j]}" if j - i >= 2 else ",".join(map(str, ns[i:j + 1]))); i = j + 1
        return "[" + ",".join(out) + "]"
    return re.sub(r"\[(@[\w;@ ]+)\]", sub, t)
if __name__ == "__main__":
    src = open(f"{H}/manuscript_src.md").read(); body, _, _ = src.partition("<!--REFERENCES-->")
    body = cite(fill(body))
    refs = "\n".join(f"[{i + 1}] {REFS[k].replace(chr(10), ' ')}" for i, k in enumerate(ORDER))
    refs = re.sub(r"\s+", " ", refs.replace("\n", "@@")).replace("@@", "\n")
    open(f"{H}/manuscript_filled.md", "w").write(body + "<!--REFERENCES-->\n" + refs + "\n")
    for f in ("highlights", "cover_letter", "supplement"):
        if os.path.exists(f"{H}/{f}_src.md"): open(f"{H}/{f}_filled.md", "w").write(cite(fill(open(f"{H}/{f}_src.md").read())) if f == "supplement" else fill(open(f"{H}/{f}_src.md").read()))
    main = body.split("## Introduction")[1].split("## Declaration")[0] if "## Introduction" in body else ""
    words = len(re.findall(r"[A-Za-z0-9][\w\-–.%/]*", re.sub(r"<!--TABLES-->.*", "", main, flags=re.S)))
    ab = body.split("## Abstract")[1].split("Keywords")[0]
    print("refs", len(ORDER), "| main-text words", words, "| abstract words", len(ab.split()))
