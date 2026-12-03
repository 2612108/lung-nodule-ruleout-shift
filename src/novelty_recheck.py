"""Re-check 2026-12-04 of the novelty gate. Usage: python3 novelty_recheck.py OUT.json
Flags records not seen in lit/search_raw/search*.json as NEW."""
import json, sys, time, glob, os
sys.path.insert(0, os.path.dirname(__file__))
from novelty_search import pubmed, europepmc, openalex, arxiv, crossref, get
from novelty_search2 import oa, oa_id

RAW = os.path.join(os.path.dirname(__file__), "..", "lit", "search_raw")
seen = set()
for f in glob.glob(os.path.join(RAW, "search*.json")):
    for q in json.load(open(f)):
        for r in q.get("records", []) or []:
            seen.add((r.get("doi") or "").lower()); seen.add((r.get("title") or "").lower()[:80])
seen.discard("")
REC = "from_publication_date:2026-11-01"
OAF = [
 ("A", "title_and_abstract.search:conformal,title_and_abstract.search:nodule"),
 ("A", "title_and_abstract.search:conformal,title_and_abstract.search:lung cancer"),
 ("A", "title_and_abstract.search:conformal,title_and_abstract.search:Lung-RADS"),
 ("A", "title_and_abstract.search:risk control,title_and_abstract.search:lung cancer screening"),
 ("A", "title_and_abstract.search:learn then test,title_and_abstract.search:medical"),
 ("A", "title_and_abstract.search:weighted conformal,title_and_abstract.search:medical imaging"),
 ("A", "title_and_abstract.search:conformal,title_and_abstract.search:label shift"),
 ("A", "title_and_abstract.search:conformal,title_and_abstract.search:false negative rate,title_and_abstract.search:medical"),
 ("D", "title_and_abstract.search:safety net,title_and_abstract.search:lung cancer screening"),
 ("D", "title_and_abstract.search:rule out,title_and_abstract.search:benign,title_and_abstract.search:nodule"),
 ("D", "title_and_abstract.search:negative predictive value,title_and_abstract.search:Lung-RADS,title_and_abstract.search:deep learning"),
 ("C", "title_and_abstract.search:recalibration,title_and_abstract.search:nodule"),
 ("C", "title_and_abstract.search:calibration,title_and_abstract.search:nodule malignancy,title_and_abstract.search:external"),
 ("C", "title_and_abstract.search:prevalence,title_and_abstract.search:nodule malignancy,title_and_abstract.search:shift"),
 ("G", "title_and_abstract.search:fine-tuning,title_and_abstract.search:nodule malignancy,title_and_abstract.search:local"),
 ("G", "title_and_abstract.search:transfer learning,title_and_abstract.search:nodule,title_and_abstract.search:site"),
 ("G", "title_and_abstract.search:sample size,title_and_abstract.search:recalibration,title_and_abstract.search:deep learning"),
 ("E", "title_and_abstract.search:LUNA25"),
 ("E", "title_and_abstract.search:Duke Lung Cancer Screening"),
 ("E", "title_and_abstract.search:DLCS,title_and_abstract.search:nodule"),
]
OAF_RECENT = [  # same topic, restricted to items dated >= 2026-11-01
 ("R", "title_and_abstract.search:lung nodule,title_and_abstract.search:malignancy"),
 ("R", "title_and_abstract.search:pulmonary nodule,title_and_abstract.search:malignancy"),
 ("R", "title_and_abstract.search:lung cancer screening,title_and_abstract.search:deep learning"),
 ("R", "title_and_abstract.search:conformal,title_and_abstract.search:medical"),
]
PM = [
 ("A", 'conformal[tiab] AND (nodule*[tiab] OR "lung cancer"[tiab] OR "Lung-RADS"[tiab]) AND ("2026/11/01"[dp] : "3000"[dp])'),
 ("A", '("conformal prediction"[tiab] OR "conformal risk control"[tiab] OR "learn then test"[tiab]) AND (lung[tiab] OR pulmonary[tiab] OR thoracic[tiab] OR chest[tiab])'),
 ("D", '("safety net"[tiab] OR "rule-out"[tiab] OR "rule out"[tiab]) AND ("lung cancer screening"[tiab] OR "Lung-RADS"[tiab]) AND ("artificial intelligence"[tiab] OR "deep learning"[tiab])'),
 ("C", '(recalibrat*[tiab] OR "label shift"[tiab] OR "prevalence shift"[tiab] OR miscalibrat*[tiab]) AND (nodule*[tiab] OR "lung cancer screening"[tiab]) AND ("deep learning"[tiab] OR "artificial intelligence"[tiab] OR "machine learning"[tiab])'),
 ("G", '("fine-tun*"[tiab] OR "transfer learning"[tiab] OR "local adaptation"[tiab] OR "site-specific"[tiab]) AND (nodule*[tiab]) AND malignan*[tiab] AND (external[tiab] OR institution*[tiab] OR site*[tiab]) AND ("number of"[tiab] OR "sample size"[tiab] OR "few"[tiab])'),
 ("E", '(LUNA25[tiab] OR "Duke Lung Cancer Screening"[tiab] OR DLCS[tiab]) AND (nodule*[tiab] OR "lung cancer"[tiab])'),
 ("R", '(nodule*[tiab] AND malignan*[tiab] AND ("deep learning"[tiab] OR "artificial intelligence"[tiab])) AND ("2026/11/15"[edat] : "3000"[edat])'),
]
EPMC = [
 ("A", '("conformal") AND ("pulmonary nodule" OR "lung nodule" OR "lung cancer screening" OR "Lung-RADS") AND (FIRST_PDATE:[2026-11-01 TO 2026-12-31])'),
 ("A", '"conformal risk control" AND ("lung" OR "CT")'),
 ("D", '("safety-net" OR "safety net" OR "rule-out" OR "rule out") AND ("Lung-RADS") AND ("artificial intelligence" OR "deep learning") AND (FIRST_PDATE:[2026-06-01 TO 2026-12-31])'),
 ("C", '("recalibration" OR "label shift" OR "prevalence shift") AND ("nodule") AND ("deep learning" OR "artificial intelligence") AND (FIRST_PDATE:[2026-01-01 TO 2026-12-31])'),
 ("G", '("fine-tuning" OR "transfer learning" OR "local data") AND "pulmonary nodule" AND "malignancy" AND ("external" ) AND ("number of" OR "sample size" OR "learning curve")'),
 ("E", '("LUNA25" OR "Duke Lung Cancer Screening" OR "DLCS24")'),
 ("R", '("pulmonary nodule" OR "lung nodule") AND "malignancy" AND ("deep learning" OR "artificial intelligence") AND (FIRST_PDATE:[2026-11-15 TO 2026-12-31])'),
]
AX = [
 ("A", 'abs:conformal AND (abs:nodule OR abs:"lung cancer" OR abs:"Lung-RADS")'),
 ("A", '(abs:"conformal risk control" OR abs:"learn then test") AND (abs:medical OR abs:clinical OR abs:radiology)'),
 ("A", 'abs:conformal AND (abs:"label shift" OR abs:"prior shift" OR abs:"prevalence shift") AND (abs:medical OR abs:clinical OR abs:diagnos*)'),
 ("C", '(abs:recalibration OR abs:"label shift" OR abs:"prevalence") AND (abs:nodule OR abs:"lung cancer screening")'),
 ("G", '(abs:"fine-tuning" OR abs:"transfer learning") AND abs:nodule AND abs:malignancy'),
 ("E", 'abs:LUNA25 OR abs:"Duke Lung Cancer Screening" OR abs:DLCS'),
 ("D", '(abs:"rule-out" OR abs:"rule out" OR abs:"safety net") AND (abs:"lung cancer" OR abs:nodule)'),
]
CR = [
 ("A", "conformal prediction rule-out lung nodule malignancy prevalence shift"),
 ("C", "recalibration deep learning lung nodule malignancy external screening cohort"),
 ("A", "conformal risk control false negative rate lung cancer screening"),
]
SEEDS = {"PeriKAN-Fusion": "10.3390/math14234407", "Hulsman arXiv 2412.20167": "10.48550/arxiv.2412.20167",
         "LUNA25 RYAI": "10.1148/ryai.260179", "DLCS RYAI": "10.1148/ryai.240248",
         "Heuvelmans 2021": "10.1016/j.lungcan.2021.01.027", "Peeters 2024 uncertainty": "10.1007/s00330-024-10714-7",
         "Mehrtens pitfalls": "10.48550/arxiv.2506.18162", "Reeves RYCT 2026": "10.1148/ryct.260087",
         "Dimas Asmara SR": "10.1148/ryai.250331", "Tushar 2608.07857": "10.48550/arxiv.2608.07857"}

def tag(recs):
    for r in recs:
        r["new"] = not ((r.get("doi") or "").lower() in seen or (r.get("title") or "").lower()[:80] in seen)
    return recs

out = []
def run(fam, eng, q, fn):
    try:
        c, r = fn(); tag(r)
        out.append({"family": fam, "engine": eng, "query": q, "count": c, "records": r, "date": "2026-12-03"})
        print(f"[{fam}] {eng:16s} {c:>7} new={sum(x['new'] for x in r):>3}/{len(r)} | {q}", flush=True)
    except Exception as e:
        out.append({"family": fam, "engine": eng, "query": q, "count": None, "error": repr(e)}); print("ERR", eng, q, e, flush=True)

for fam, f in OAF: run(fam, "openalex-filter", f, lambda f=f: oa(f, 100))
for fam, f in OAF_RECENT: run(fam, "openalex-filter", f + "," + REC, lambda f=f: oa(f + "," + REC, 200))
for fam, q in PM: run(fam, "pubmed", q, lambda q=q: pubmed(q, 200))
for fam, q in EPMC: run(fam, "europepmc", q, lambda q=q: europepmc(q, 200))
for fam, q in AX: run(fam, "arxiv", q, lambda q=q: arxiv(q, 100))
for fam, q in CR: run(fam, "crossref", q, lambda q=q: crossref(q, 40))
for name, doi in SEEDS.items():
    try:
        wid, t, cb = oa_id(doi)
        run("CIT", "openalex-cites", f"cites:{wid} ({name}; cited_by_count={cb})", lambda wid=wid: oa(f"cites:{wid}", 200))
    except Exception as e:
        out.append({"family": "CIT", "engine": "openalex-cites", "query": name, "count": None, "error": repr(e)}); print("seed ERR", name, e)
json.dump(out, open(sys.argv[1], "w"), indent=1, ensure_ascii=False)
