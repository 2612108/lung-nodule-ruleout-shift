"""Second pass: precise OpenAlex title/abstract filters, Europe PMC full-text, and citing works of seed papers.
Usage: python3 novelty_search2.py OUT.json"""
import json, sys, time, urllib.parse
sys.path.insert(0, __import__("os").path.dirname(__file__))
from novelty_search import get, europepmc, arxiv, pubmed

def oa(filt, n=100, search=None):
    p = {"filter": filt, "per-page": n}
    if search: p["search"] = search
    js = json.loads(get("https://api.openalex.org/works?" + urllib.parse.urlencode(p)))
    recs = [{"id": w["id"].split("/")[-1], "title": w.get("title") or "", "year": w.get("publication_year"),
             "venue": ((w.get("primary_location") or {}).get("source") or {}).get("display_name", ""),
             "doi": (w.get("doi") or "").replace("https://doi.org/", "")} for w in js["results"]]
    return js["meta"]["count"], recs

def oa_id(doi):
    js = json.loads(get("https://api.openalex.org/works/doi:" + doi))
    return js["id"].split("/")[-1], js.get("title"), js.get("cited_by_count")

SEEDS = {"arXiv 2412.20167": "10.48550/arxiv.2412.20167", "EurRad 2024 uncertainty": "10.1007/s00330-024-10714-7",
         "EurRad 2025 NLST overestimates": "10.1007/s00330-025-11829-1", "LUNA25 RYAI": "10.1148/ryai.260179",
         "RYCT safety-net": "10.1148/ryct.260087", "arXiv 2608.07857": "10.48550/arxiv.2608.07857",
         "arXiv 2512.00281": "10.48550/arxiv.2512.00281", "DLCS RYAI": "10.1148/ryai.240248",
         "Brock recal Thorax 2019": "10.1136/thoraxjnl-2018-212413"}

Q = [
 ("A", "openalex-filter", "title_and_abstract.search:conformal,title_and_abstract.search:nodule"),
 ("A", "openalex-filter", "title_and_abstract.search:conformal,title_and_abstract.search:lung cancer screening"),
 ("A", "openalex-filter", "title_and_abstract.search:conformal,title_and_abstract.search:pulmonary nodule"),
 ("A", "openalex-filter", "title_and_abstract.search:risk control,title_and_abstract.search:nodule,title_and_abstract.search:malignancy"),
 ("B", "openalex-filter", "title_and_abstract.search:abstention,title_and_abstract.search:pulmonary nodule"),
 ("B", "openalex-filter", "title_and_abstract.search:selective prediction,title_and_abstract.search:lung"),
 ("C", "openalex-filter", "title_and_abstract.search:label shift,title_and_abstract.search:lung"),
 ("C", "openalex-filter", "title_and_abstract.search:prevalence shift,title_and_abstract.search:lung"),
 ("C", "openalex-filter", "title_and_abstract.search:recalibration,title_and_abstract.search:pulmonary nodule"),
 ("C", "openalex-filter", "title_and_abstract.search:recalibration,title_and_abstract.search:lung cancer screening"),
 ("D", "openalex-filter", "title_and_abstract.search:rule-out,title_and_abstract.search:pulmonary nodule,title_and_abstract.search:negative predictive value"),
 ("D", "openalex-filter", "title_and_abstract.search:rule out,title_and_abstract.search:lung cancer screening,title_and_abstract.search:artificial intelligence"),
 ("E", "openalex-filter", "title_and_abstract.search:LUNA25"),
 ("E", "openalex-filter", "title_and_abstract.search:Duke Lung Cancer Screening"),
]
EPMC = [
 ("A", '(ABSTRACT:"conformal prediction" OR ABSTRACT:"conformal risk control" OR ABSTRACT:"split conformal") AND (ABSTRACT:"nodule" OR ABSTRACT:"lung cancer screening")'),
 ("A", '"conformal prediction" AND "pulmonary nodule" AND "malignancy"'),
 ("C", '("label shift" OR "prior shift" OR "prevalence shift") AND ("lung cancer" OR "pulmonary nodule")'),
 ("D", '"rule-out" AND "pulmonary nodule" AND "artificial intelligence" AND ("external validation" OR "external testing")'),
 ("E", '"DLCS" AND "calibration"'),
 ("E", '"LUNA25" AND ("calibration" OR "conformal")'),
]
PM = [
 ("A", '"conformal prediction"[tiab] AND (CT[tiab] OR "computed tomography"[tiab]) AND (cancer[tiab] OR malignan*[tiab])'),
 ("C", '("lung cancer"[tiab] OR nodule*[tiab]) AND ("deep learning"[tiab] OR "artificial intelligence"[tiab]) AND recalibrat*[tiab]'),
 ("D", '"lung cancer screening"[tiab] AND ("artificial intelligence"[tiab] OR "deep learning"[tiab]) AND ("rule out"[tiab] OR "rule-out"[tiab] OR "negative"[ti])'),
]
AX = [
 ("A", 'abs:conformal AND (abs:"pulmonary nodule" OR abs:"lung nodule" OR abs:"lung cancer screening")'),
 ("C", '(abs:"label shift" OR abs:"prevalence shift" OR abs:"prior shift") AND abs:"medical imaging"'),
 ("A", 'abs:"conformal" AND abs:"distribution shift" AND (abs:radiology OR abs:"medical imaging" OR abs:CT)'),
]

if __name__ == "__main__":
    out = []
    def run(fam, eng, q, fn):
        try:
            c, r = fn(); out.append({"family": fam, "engine": eng, "query": q, "count": c, "records": r, "date": time.strftime("%Y-%m-%d")})
            print(f"[{fam}] {eng:16s} {c:>7} | {q}", flush=True)
        except Exception as e:
            out.append({"family": fam, "engine": eng, "query": q, "count": None, "error": repr(e)}); print("ERR", eng, q, e, flush=True)
    for fam, eng, f in Q: run(fam, eng, f, lambda f=f: oa(f))
    for fam, q in EPMC: run(fam, "europepmc", q, lambda q=q: europepmc(q, 100))
    for fam, q in PM: run(fam, "pubmed", q, lambda q=q: pubmed(q, 100))
    for fam, q in AX: run(fam, "arxiv", q, lambda q=q: arxiv(q, 50))
    for name, doi in SEEDS.items():
        try:
            wid, t, cb = oa_id(doi); print("seed", name, wid, cb, t, flush=True)
            run("CIT", "openalex-cites", f"cites:{wid} ({name}; cited_by_count={cb})", lambda wid=wid: oa(f"cites:{wid}", 200))
        except Exception as e:
            out.append({"family": "CIT", "engine": "openalex-cites", "query": name, "count": None, "error": repr(e)}); print("seed ERR", name, e)
    json.dump(out, open(sys.argv[1], "w"), indent=1)
