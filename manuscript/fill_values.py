"""Bài 8: fill {{key}} placeholders and [@key] citations in *_src.md from results/*.json and refs.json (Vancouver, numbered by first appearance)."""
import json, re, os
from scipy.stats import binomtest
H = os.path.dirname(os.path.abspath(__file__)); R = f"{H}/../results"
W4 = json.load(open(f"{R}/w4_transfer.json")); W5 = json.load(open(f"{R}/w5_recal.json")); W8 = json.load(open(f"{R}/w678.json"))
WB = json.load(open(f"{R}/w5b_r5a.json")); AS = json.load(open(f"{R}/assemble.json")); REFS = json.load(open(f"{H}/refs.json"))
FIX = {"BJR 2022": "Br J Radiol 2022", "British Journal of Radiology 2024;98:173-9": "Br J Radiol 2025;98:173-9", "BMJ 2015. https://doi.org/10.1136/bmj.h5527": "BMJ 2015;351:h5527. https://doi.org/10.1136/bmj.h5527", "Ann. Statist.": "Ann Stat", "Ann. Appl. Stat.": "Ann Appl Stat", "The British Journal of Radiology": "Br J Radiol", "British Journal of Radiology": "Br J Radiol", "Clinical Radiology": "Clin Radiol", "Foundations and Trends® in Machine Learning": "Found Trends Mach Learn", "CLOPPER CJ, PEARSON ES. THE USE OF CONFIDENCE OR FIDUCIAL LIMITS ILLUSTRATED IN THE CASE OF THE BINOMIAL": "Clopper CJ, Pearson ES. The use of confidence or fiducial limits illustrated in the case of the binomial", "TUSHAR FI": "Tushar FI", "W. Wille MM": "Wille MMW", "CHEST 2": "Chest 2", "Clin Radiol 2022;77:e2": "Clin Radiol 2022;77:e2 [abstract]", "Radiology: Artificial Intelligence": "Radiol Artif Intell", "Journal of Clinical Epidemiology": "J Clin Epidemiol", "Neural Computation": "Neural Comput", "The Clinician and Dataset Shift in Artificial Intelligence. N Engl J Med": "The clinician and dataset shift in artificial intelligence [letter]. N Engl J Med"}
FIX.update({'Reduced Lung-Cancer Mortality with Low-Dose Computed Tomographic Screening': 'Reduced lung-cancer mortality with low-dose computed tomographic screening', 'Reduced Lung-Cancer Mortality with Volume CT Screening in a Randomized Trial': 'Reduced lung-cancer mortality with volume CT screening in a randomized trial', 'ACR Lung-RADS v2022: Assessment Categories and Management Recommendations': 'ACR Lung-RADS v2022: assessment categories and management recommendations', 'Probability of Cancer in Pulmonary Nodules Detected on First Screening CT': 'Probability of cancer in pulmonary nodules detected on first screening CT', 'Deep Learning for Malignancy Risk Estimation of Pulmonary Nodules Detected at Low-Dose Screening CT': 'Deep learning for malignancy risk estimation of pulmonary nodules detected at low-dose screening CT', 'Conformal Prediction: A Gentle Introduction': 'Conformal prediction: a gentle introduction', 'PeriKAN-Fusion: An Interpretable Kolmogorov–Arnold Fusion with Size-Conditional Conformal Prediction for Pulmonary Nodule Malignancy': 'PeriKAN-Fusion: an interpretable Kolmogorov–Arnold fusion with size-conditional conformal prediction for pulmonary nodule malignancy', 'The Duke Lung Cancer Screening (DLCS) Dataset: A Reference Dataset of Annotated Low-Dose Screening Thoracic CT': 'The Duke Lung Cancer Screening (DLCS) dataset: a reference dataset of annotated low-dose screening thoracic CT', '(CLAIM): 2024 Update': '(CLAIM): 2024 update', 'Lung-RADS Version 1.0 versus Lung-RADS Version 1.1: Comparison of Categories Using Nodules from the National Lung Screening Trial': 'Lung-RADS version 1.0 versus Lung-RADS version 1.1: comparison of categories using nodules from the National Lung Screening Trial', 'Learn then test: Calibrating': 'Learn then test: calibrating', 'Adjusting the Outputs of a Classifier to New a Priori Probabilities: A Simple Procedure': 'Adjusting the outputs of a classifier to new a priori probabilities: a simple procedure'})
for _k in REFS:
    for _a, _b in FIX.items(): REFS[_k] = REFS[_k].replace(_a, _b)
from decimal import Decimal, ROUND_HALF_UP
def _r(v, nd): return str(Decimal(repr(v)).quantize(Decimal(1).scaleb(-nd), rounding=ROUND_HALF_UP))
def pc(x, nd=1): return f"{_r(100 * x, nd)}%"
def pcn(x, nd=1): return _r(100 * x, nd)
def ci(c): return f"{pcn(c[0])}–{pcn(c[1])}%"
def mr(d): return f"{d['misses']}/{d.get('n_cancer', 144)} ({pc(d['miss_rate'])}; 95% CI: {ci(d['miss_ci'])})"
def mrs(d): return f"{d['misses']} ({pc(d['miss_rate'])})"
def P(p): return "< .001" if p < .001 else ("= " + (f"{p:.2f}" if p >= .01 else f"{p:.3f}").lstrip("0"))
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
    for mm in ("200", "300", "400", "600", "800"):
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

W9 = json.load(open(f"{R}/w9_d4.json")); W10 = json.load(open(f"{R}/w10_review.json"))
for mo, k in (("cnn", "c"), ("fmcib", "f")):
    for a, ak in (("0.02", "2"), ("0.05", "5"), ("0.1", "10")):
        sm = W9[mo][a]["summary"]
        V[f"{k}d4A_{ak}"] = f"{min(sm['A_misses'])}–{max(sm['A_misses'])}"; V[f"{k}d4B_{ak}"] = f"{min(sm['B_misses'])}–{max(sm['B_misses'])}"
        V[f"{k}d4A_{ak}r"] = f"{pcn(min(sm['A_misses'])/144)}–{pc(max(sm['A_misses'])/144)}"; V[f"{k}d4B_{ak}r"] = f"{pcn(min(sm['B_misses'])/144)}–{pc(max(sm['B_misses'])/144)}"
        if sm["C_misses_range"]: V[f"{k}d4C_{ak}"] = f"{sm['C_misses_range'][0]}–{sm['C_misses_range'][1]}"
        for v in ("A", "B"):
            for i, x in enumerate(W9[mo][a][f"{v}_pooled_threshold_fold_scores" if v == "A" else f"{v}_fold_threshold_fold_scores"]):
                V[f"{k}d4{v}_{ak}_{i}"] = f"{x['misses']} ({pc(x['miss_rate'])})"; V[f"{k}d4{v}_{ak}_{i}ro"] = pc(x["benign_ruleout"])
    Q = W10[mo]
    for g in ("all", "within_1y", "after_1y", "undated"): V[f"{k}o_{g}"] = f"{Q[g]['misses']}/{Q[g]['n']} ({pc(Q[g]['rate'])}; 95% CI: {ci(Q[g]['ci'])})"; V[f"{k}o_{g}p"] = P(Q[g]["p_vs_5"])
    V[f"{k}ro_all"] = pc(Q["benign_ruleout_all"])
    ml = Q["missed_by_lungrads"]; V[f"{k}ml2"] = ml.get("2", 0); V[f"{k}ml3"] = ml.get("3", 0); V[f"{k}ml4"] = sum(v for kk, v in ml.items() if kk.startswith("4"))
    V[f"{k}nn1"] = f"{Q['miss_by_nnod']['1']['misses']}/{Q['miss_by_nnod']['1']['n']}"; V[f"{k}nn2"] = f"{Q['miss_by_nnod']['>=2']['misses']}/{Q['miss_by_nnod']['>=2']['n']}"
    for nm in ("luna25", "dlcs"):
        A_ = W10["auc"][f"{nm}_{mo}"]; V[f"{k}auc_{nm}"] = f"{A_[0]:.2f} ({A_[1]:.2f}–{A_[2]:.2f})"
    V[f"{k}piem"] = f"{W5[mo]['0.05']['R1c']['pi_em']:.2f}"
    for cal in ("calib_luna25", "calib_dlcs"):
        V[f"{k}{cal}_int"] = f"{W4[mo][cal]['cal_intercept']:.2f}".replace("-", "−"); V[f"{k}{cal}_sl"] = f"{W4[mo][cal]['cal_slope']:.2f}"
    for mm in ("200", "300", "400", "600", "800"):
        x = W5[mo]["0.05"]["learning_curves"][mm]["R4_local"]; V[f"{k}lc_{mm}_p975"] = pc(x["miss_p975"]); V[f"{k}lc_{mm}_vso"] = pc(x["ruleout_vs_oracle"], 0); V[f"{k}lc_{mm}_bad"] = pc(1 - x["frac_ok"], 0)
V["lrv10"] = 514; V["lrv11"] = f"{1099:,}"; V["n_late"] = W10["n_late"]; V["n_undated"] = W10["n_undated"]
q = W10["dlcs_dmax_q"]; V["dq"] = f"{q[1]:.1f} ({q[0]:.1f}–{q[2]:.1f})"; q = W10["luna_dmax_q"]; V["lq"] = f"{q[1]:.1f} ({q[0]:.1f}–{q[2]:.1f})"
V["lmulti"] = pc(W10["luna_multi"]); V["dmulti"] = pc(W10["dlcs_multi"])

W11 = json.load(open(f"{R}/w11_autosize.json")); W12 = json.load(open(f"{R}/w12_combined.json")); W8A = json.load(open(f"{R}/w678_autosize.json"))
x = W11["size_lt6_auto"]; V["sz6a"] = mr(dict(x, n_cancer=144)); V["sz6aro"] = pc(x["benign_ruleout"]); q = W11["dlcs_auto_q"]; V["daq"] = f"{q[1]:.1f} ({q[0]:.1f}–{q[2]:.1f})"; V["corr_ba"] = f"{W11['corr_box_auto']:.2f}"
for mo, k in (("cnn", "c"), ("fmcib", "f")):
    x = W11[f"{mo}_matched_size_auto"]; V[f"{k}m_sz6ad"] = f"{pp(x['diff'])} percentage points (95% CI: {pp(x['ci'][0])} to {pp(x['ci'][1])})"
    for r in ("R2", "R3"): o = W8A[mo][f"{r}_a0.05"]["overall"]; V[f"{k}{r}a_5"] = mrs(o); V[f"{k}{r}a_5ro"] = pc(o["benign_ruleout"])
    sb = W8A[mo]["R0_a0.05_subgroups"]["size_band"]; V[f"{k}sza0"] = f"{sb['0']['misses']}/{sb['0']['n_cancer']}"
    w = W12[mo]; V[f"{k}comb"] = f"{w['combined']['misses']} ({pc(w['combined']['misses']/144)})"; V[f"{k}combro"] = pc(w["combined"]["benign_ruleout"])
    z = w["within_lr3plus"]; V[f"{k}l3m"] = f"{z['added_misses']}/{z['cancers']} ({pc(z['added_misses']/z['cancers'])}; 95% CI: {ci(z['miss_ci'])})"; V[f"{k}l3b"] = f"{z['benign_downgraded']}/{z['benign']} ({pc(z['benign_downgraded']/z['benign'])}; 95% CI: {ci(z['benign_ci'])})"
    z = w["dated_cohort"]; V[f"{k}dat"] = f"{z['misses']}/{z['n']} ({pc(z['misses']/z['n'])}; 95% CI: {ci(z['ci'])})"
    for a, ak in (("0.05", "5"),):
        for v_ in ("A", "B"):
            mi = W9[mo][a]["summary"][f"{v_}_misses"]; V[f"{k}d4{v_}_{ak}r2"] = f"{min(mi)}–{max(mi)} ({pcn(min(mi)/144)}–{pc(max(mi)/144)})"
    for mm in ("50", "100", "200"):
        x = WB["learning_curves_a05"][mm]["R5a_pool1"]; V[f"r5_{mm}ro"] = pc(x["ruleout_mean"])
for r_, tm in (("box", "b"), ("auto", "a")):
    T = W11[f"timing_x_size_{r_}"]
    for b in "0123":
        for t_, tk in (("<=1y", "1"), (">1y", "l"), ("undated", "u")): V[f"tx{tm}{b}{tk}"] = T.get(b, {}).get(t_, 0)
for mm in ("50", "100", "200", "300", "400", "600", "800"):
    for r in ("R5a_pool1", "R5a_pool5", "R5a_warm", "R4_half_source"):
        x = WB["learning_curves_a05"][mm][r]; V[f"r5_{r}_{mm}"] = pc(x["miss_mean"]); V[f"r5_{r}_{mm}ro"] = pc(x["ruleout_mean"])
    x = W5["cnn"]["0.05"]["learning_curves"][mm]["R4_pooled"]; V[f"clc_pool_{mm}"] = pc(x["miss_mean"])
for mo, k in (("cnn", "c"), ("fmcib", "f")):
    for a, ak in (("0.05", "5"),):
        d = W4[mo][f"R0_a{a}"]; V[f"{k}R0_{ak}full"] = f"{d['misses']} ({pc(d['miss_rate'])}; {ci(d['miss_ci'])})"
        for nm_, src_ in (("R1b", W5[mo][a]["R1b"]), ("R1c", W5[mo][a]["R1c"]), ("OR", W4[mo]["oracle_a0.05"]), ("PAC", W4[mo]["R0PAC_a0.05"]), ("R2", W8[mo]["R2_a0.05"]["overall"]), ("R3", W8[mo]["R3_a0.05"]["overall"])):
            V[f"{k}{nm_}_5full"] = f"{src_['misses']} ({pc(src_['miss_rate'])}; {ci(src_['miss_ci'])})"
for x_, r_ in (("lrd", "lungrads_le2"), ("sz6", "size_lt6")):
    d = W5["comparators"][r_]; V[f"{x_}full"] = f"{d['misses']} ({pc(d['miss_rate'])}; {ci(d['miss_ci'])})"

W13 = json.load(open(f"{R}/w13_r3.json"))
for mo, k in (("cnn", "c"), ("fmcib", "f")):
    w = W13[mo]
    for a, ak in (("0.02", "2"), ("0.05", "5"), ("0.1", "10")): V[f"{k}bb_{ak}"] = P(w[f"bb_{a}"]["p"])
    for cat in ("3", "4"):
        z = w[f"lr{cat}"]; V[f"{k}lr{cat}m"] = f"{z['misses']}/{z['cancers']}"; V[f"{k}lr{cat}b"] = f"{z['downgraded']}/{z['benign']} ({pc(z['downgraded']/z['benign'])})"
    for cn, x_ in (("lungrads_le2", "lrd"), ("size_lt6", "sz6")):
        z = w[f"matched_resel_{cn}"]; V[f"{k}rs_{x_}"] = f"{pp(z['diff'])} percentage points (95% CI: {pp(z['ci'][0])} to {pp(z['ci'][1])})"

WJ = json.load(open(f"{R}/w15_jitter.json")); js = [v["misses"] for k, v in WJ.items() if k != "(0, 0, 0)"]; V["jit"] = f"{min(js)}–{max(js)}"
WS = json.load(open(f"{R}/w14_sizescore.json")); V["ss_box"] = WS["box"]["misses"]; V["ss_auto"] = WS["auto"]["misses"]; V["ss_t"] = f"{WS['box']['t_mm']:.1f}"

W17 = json.load(open(f"{R}/w17_r5.json"))
for mo, k in (("cnn", "c"), ("fmcib", "f")):
    x = W17[f"largest_{mo}"]; V[f"{k}big"] = f"{x['misses']} ({pc(x['misses']/144)})"
x = W17["thick2mm_cnn"]; V["thick"] = f"{x['misses']} ({pc(x['misses']/144)})"; V["thickauc"] = f"{x['auc']:.2f}"
for mo, k in (("cnn", "c"), ("fmcib", "f")):
    for v_, d in W8[mo]["R0_a0.05_subgroups"]["lungrads_version"].items(): V[f"{k}lrv{v_.replace('.', '')}"] = f"{d['misses']}/{d['n_cancer']} ({pc(d['miss_rate'])})"

W16 = json.load(open(f"{R}/w16_outcome_defs.json"))  # post hoc (mock review 17/12): three outcome definitions
for r_ in W16:
    for o_ in ("all", "dated", "within_1y"):
        q_ = W16[r_][o_]; V[f"od_{r_}_{o_}"] = f"{q_['misses']}/{q_['n']} ({pc(q_['rate'])}; {ci(q_['ci'])})"
    b_ = W16[r_]["benign_ruleout"]; V[f"od_{r_}_ben"] = f"{b_['k']}/{b_['n']} ({pc(b_['rate'])}; {ci(b_['ci'])})"
V["npv_c722"] = f"{pc(W16['cnn']['npv']['rate'])} ({ci(W16['cnn']['npv']['ci'])})"; V["npv_f722"] = f"{pc(W16['fmcib']['npv']['rate'])} ({ci(W16['fmcib']['npv']['ci'])})"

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
    a0, a1 = body.index("## Abstract"), body.index("## Introduction")  # BJR: no abbreviations in the abstract
    body = body[:a0] + body[a0:a1].replace("95% CI: ", "95% confidence interval ") + body[a1:]
    refs = "\n".join(f"[{i + 1}] {REFS[k].replace(chr(10), ' ')}" for i, k in enumerate(ORDER))
    refs = re.sub(r"\s+", " ", refs.replace("\n", "@@")).replace("@@", "\n")
    open(f"{H}/manuscript_filled.md", "w").write(body + "<!--REFERENCES-->\n" + refs + "\n")
    for f in ("highlights", "cover_letter", "supplement"):
        if os.path.exists(f"{H}/{f}_src.md"): open(f"{H}/{f}_filled.md", "w").write(cite(fill(open(f"{H}/{f}_src.md").read())) if f == "supplement" else fill(open(f"{H}/{f}_src.md").read()))
    main = body.split("## Introduction")[1].split("## Data availability")[0] if "## Introduction" in body else ""
    words = len(re.findall(r"[A-Za-z0-9][\w\-–.%/]*", re.sub(r"<!--TABLES-->.*", "", main, flags=re.S)))
    ab = body.split("## Abstract")[1].split("Keywords")[0]
    print("refs", len(ORDER), "| main-text words", words, "| abstract words", len(ab.split()))
