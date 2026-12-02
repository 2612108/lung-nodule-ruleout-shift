"""Novelty-gate literature search for bai 8 (CPU/web only).
Queries PubMed, Europe PMC, OpenAlex, arXiv, Crossref; writes a JSON log of
query -> hit count + top records. Usage: python3 novelty_search.py OUT.json
"""
import json, sys, time, urllib.parse, urllib.request, xml.etree.ElementTree as ET

UA = {"User-Agent": "lit-search-script/0.1"}

def get(url, tries=3):
    for i in range(tries):
        try:
            req = urllib.request.Request(url, headers=UA)
            with urllib.request.urlopen(req, timeout=60) as r:
                return r.read()
        except Exception as e:
            err = e; time.sleep(3 * (i + 1))
    raise err

def pubmed(q, n=40):
    u = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?" + urllib.parse.urlencode(
        {"db": "pubmed", "term": q, "retmax": n, "retmode": "json"})
    js = json.loads(get(u)); ids = js["esearchresult"]["idlist"]; cnt = int(js["esearchresult"]["count"])
    recs = []
    if ids:
        time.sleep(0.4)
        s = json.loads(get("https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=pubmed&retmode=json&id=" + ",".join(ids)))
        for i in ids:
            d = s["result"].get(i, {})
            doi = next((a["value"] for a in d.get("articleids", []) if a["idtype"] == "doi"), "")
            recs.append({"id": "PMID:" + i, "title": d.get("title", ""), "year": d.get("pubdate", "")[:4],
                         "venue": d.get("source", ""), "doi": doi})
    time.sleep(0.4)
    return cnt, recs

def europepmc(q, n=40):
    u = "https://www.ebi.ac.uk/europepmc/webservices/rest/search?" + urllib.parse.urlencode(
        {"query": q, "format": "json", "pageSize": n, "resultType": "lite"})
    js = json.loads(get(u))
    recs = [{"id": r.get("source", "") + ":" + r.get("id", ""), "title": r.get("title", ""), "year": r.get("pubYear", ""),
             "venue": r.get("journalTitle", r.get("bookOrReportDetails", {}).get("publisher", "")) if isinstance(r.get("journalTitle", ""), str) else "",
             "doi": r.get("doi", "")} for r in js.get("resultList", {}).get("result", [])]
    return int(js.get("hitCount", 0)), recs

def openalex(q, n=40, filt=None):
    p = {"search": q, "per-page": n, "mailto": ""}
    p.pop("mailto")
    if filt: p["filter"] = filt
    js = json.loads(get("https://api.openalex.org/works?" + urllib.parse.urlencode(p)))
    recs = [{"id": w["id"].split("/")[-1], "title": w.get("title") or "", "year": w.get("publication_year"),
             "venue": ((w.get("primary_location") or {}).get("source") or {}).get("display_name", ""),
             "doi": (w.get("doi") or "").replace("https://doi.org/", "")} for w in js["results"]]
    return js["meta"]["count"], recs

def arxiv(q, n=40):
    u = "http://export.arxiv.org/api/query?" + urllib.parse.urlencode({"search_query": q, "max_results": n})
    root = ET.fromstring(get(u)); ns = {"a": "http://www.w3.org/2005/Atom", "o": "http://a9.com/-/spec/opensearch/1.1/"}
    cnt = int(root.find("o:totalResults", ns).text)
    recs = [{"id": "arXiv:" + e.find("a:id", ns).text.split("/abs/")[-1], "title": " ".join(e.find("a:title", ns).text.split()),
             "year": e.find("a:published", ns).text[:4], "venue": "arXiv", "doi": ""} for e in root.findall("a:entry", ns)]
    time.sleep(3.5)
    return cnt, recs

def crossref(q, n=30):
    u = "https://api.crossref.org/works?" + urllib.parse.urlencode({"query.bibliographic": q, "rows": n, "select": "DOI,title,issued,container-title"})
    js = json.loads(get(u))["message"]
    recs = [{"id": "doi:" + it["DOI"], "title": (it.get("title") or [""])[0],
             "year": ((it.get("issued") or {}).get("date-parts") or [[None]])[0][0],
             "venue": (it.get("container-title") or [""])[0], "doi": it["DOI"]} for it in js["items"]]
    return js["total-results"], recs

ENGINES = {"pubmed": pubmed, "europepmc": europepmc, "openalex": openalex, "arxiv": arxiv, "crossref": crossref}

QUERIES = [
 # family A: conformal
 ("A", "pubmed", 'conformal[tiab] AND (nodule*[tiab] OR "lung cancer"[tiab] OR "lung cancer screening"[tiab])'),
 ("A", "pubmed", '("conformal prediction"[tiab] OR "conformal risk"[tiab] OR "risk control"[tiab]) AND (lung[tiab] OR pulmonary[tiab])'),
 ("A", "europepmc", '("conformal prediction" OR "conformal risk control" OR "conformal") AND ("pulmonary nodule" OR "lung nodule" OR "lung cancer screening")'),
 ("A", "europepmc", '"conformal" AND "nodule" AND "malignan*"'),
 ("A", "openalex", 'conformal prediction lung nodule malignancy'),
 ("A", "openalex", 'conformal prediction pulmonary nodule'),
 ("A", "openalex", 'conformal risk control lung cancer screening'),
 ("A", "openalex", 'learn then test lung nodule'),
 ("A", "arxiv", 'all:conformal AND (all:nodule OR all:"lung cancer")'),
 ("A", "arxiv", 'all:"conformal" AND all:"lung"'),
 ("A", "arxiv", 'all:"risk control" AND all:"lung"'),
 ("A", "crossref", 'conformal prediction lung nodule malignancy'),
 ("A", "crossref", 'conformal risk control lung cancer screening CT'),
 # family B: selective prediction / abstention
 ("B", "pubmed", '("selective prediction"[tiab] OR abstention[tiab] OR "reject option"[tiab] OR "selective classification"[tiab]) AND (nodule*[tiab] OR "lung cancer"[tiab])'),
 ("B", "europepmc", '("selective prediction" OR "abstention" OR "reject option" OR "uncertainty-aware triage") AND ("lung nodule" OR "pulmonary nodule")'),
 ("B", "openalex", 'selective prediction abstention lung nodule malignancy'),
 ("B", "arxiv", '(all:"selective prediction" OR all:abstention OR all:"selective classification") AND (all:nodule OR all:"lung cancer")'),
 # family C: recalibration / label shift
 ("C", "pubmed", '(recalibrat*[tiab] OR "label shift"[tiab] OR "prevalence shift"[tiab] OR "intercept"[tiab]) AND (nodule*[tiab]) AND (malignan*[tiab] OR cancer[tiab])'),
 ("C", "pubmed", '(recalibrat*[tiab] OR calibration[tiab]) AND (Brock[tiab] OR PanCan[tiab] OR Sybil[tiab] OR LUNA16[tiab] OR LUNA25[tiab] OR "Lung Cancer Prediction CNN"[tiab] OR LCP-CNN[tiab])'),
 ("C", "europepmc", '("recalibration" OR "label shift" OR "prevalence shift" OR "intercept recalibration") AND ("pulmonary nodule" OR "lung nodule") AND "malignancy"'),
 ("C", "openalex", 'recalibration lung nodule malignancy model external validation prevalence'),
 ("C", "openalex", 'label shift prevalence shift lung cancer screening deep learning calibration'),
 ("C", "arxiv", '(all:"label shift" OR all:"prevalence shift" OR all:recalibration) AND (all:nodule OR all:"lung cancer")'),
 ("C", "crossref", 'recalibration Brock model pulmonary nodule malignancy external validation'),
 # family D: rule-out / NPV
 ("D", "pubmed", '("rule-out"[tiab] OR "rule out"[tiab]) AND (nodule*[tiab]) AND ("deep learning"[tiab] OR "artificial intelligence"[tiab] OR AI[tiab]) AND ("negative predictive value"[tiab] OR threshold*[tiab] OR sensitivity[tiab])'),
 ("D", "europepmc", '("rule-out" OR "rule out") AND ("lung nodule" OR "pulmonary nodule" OR "lung cancer screening") AND ("artificial intelligence" OR "deep learning") AND "negative predictive value"'),
 ("D", "openalex", 'AI rule-out benign pulmonary nodules lung cancer screening negative predictive value threshold'),
 ("D", "openalex", 'safety net rule out lung cancer screening deep learning'),
 ("D", "arxiv", '(all:"rule-out" OR all:"rule out") AND (all:nodule OR all:"lung cancer")'),
 # family E: LUNA25 / DLCS
 ("E", "pubmed", '(LUNA25[tiab] OR "Duke Lung Cancer Screening"[tiab] OR DLCS[tiab]) AND (nodule*[tiab] OR "lung cancer"[tiab])'),
 ("E", "europepmc", '("LUNA25" OR "Duke Lung Cancer Screening")'),
 ("E", "openalex", 'LUNA25 challenge lung nodule malignancy'),
 ("E", "openalex", 'Duke Lung Cancer Screening dataset DLCS'),
 ("E", "arxiv", 'all:LUNA25 OR all:"Duke Lung Cancer Screening"'),
 # family F: uncertainty + calibration in nodule AI (generic)
 ("F", "pubmed", '(uncertainty[tiab] OR calibrat*[tiab]) AND (nodule*[tiab]) AND malignan*[tiab] AND ("deep learning"[tiab] OR "artificial intelligence"[tiab]) AND ("external"[tiab] OR "shift"[tiab])'),
 ("F", "openalex", 'calibration deep learning lung nodule malignancy external validation miscalibration'),
 ("F", "openalex", 'distribution shift coverage guarantee medical imaging conformal external site'),
]

if __name__ == "__main__":
    out = []
    for fam, eng, q in QUERIES:
        try:
            cnt, recs = ENGINES[eng](q)
            out.append({"family": fam, "engine": eng, "query": q, "count": cnt, "records": recs,
                        "date": time.strftime("%Y-%m-%d")})
            print(f"[{fam}] {eng:9s} {cnt:>8} | {q}", flush=True)
        except Exception as e:
            out.append({"family": fam, "engine": eng, "query": q, "count": None, "error": repr(e)})
            print(f"[{fam}] {eng:9s} ERROR {e!r} | {q}", flush=True)
    json.dump(out, open(sys.argv[1], "w"), indent=1)
