"""Fetch abstracts for verification (OpenAlex inverted index; arXiv API; Europe PMC fallback).
usage: python3 fetch_abstracts.py OUT.json id1 id2 ...  (DOI or arXiv:XXXX.XXXXX)"""
import json, sys, urllib.parse, xml.etree.ElementTree as ET
sys.path.insert(0, __import__("os").path.dirname(__file__))
from novelty_search import get

def oa(doi):
    w = json.loads(get("https://api.openalex.org/works/doi:" + urllib.parse.quote(doi)))
    inv = w.get("abstract_inverted_index") or {}
    pos = sorted((p, t) for t, ps in inv.items() for p in ps)
    au = ", ".join(a["author"]["display_name"] for a in w.get("authorships", [])[:6])
    return {"title": w.get("title"), "year": w.get("publication_year"), "venue": ((w.get("primary_location") or {}).get("source") or {}).get("display_name"),
            "authors": au, "abstract": " ".join(t for _, t in pos), "cited_by": w.get("cited_by_count")}

def ax(aid):
    root = ET.fromstring(get("http://export.arxiv.org/api/query?id_list=" + aid)); ns = {"a": "http://www.w3.org/2005/Atom"}
    e = root.find("a:entry", ns)
    return {"title": " ".join(e.find("a:title", ns).text.split()), "year": e.find("a:published", ns).text[:10], "venue": "arXiv",
            "authors": ", ".join(a.find("a:name", ns).text for a in e.findall("a:author", ns)[:6]),
            "abstract": " ".join(e.find("a:summary", ns).text.split())}

def epmc(doi):
    js = json.loads(get("https://www.ebi.ac.uk/europepmc/webservices/rest/search?" + urllib.parse.urlencode({"query": f'DOI:"{doi}"', "format": "json", "resultType": "core"})))
    r = js["resultList"]["result"]
    return {"abstract": r[0].get("abstractText", "")} if r else {}

out = {}
for i in sys.argv[2:]:
    try:
        if i.startswith("arXiv:"): d = ax(i[6:])
        else:
            d = oa(i)
            if not d["abstract"]:
                d["abstract"] = epmc(i).get("abstract", "")
                d["abstract_src"] = "europepmc"
        out[i] = d
    except Exception as e:
        out[i] = {"error": repr(e)}
    print(f"== {i}\n{json.dumps(out[i], ensure_ascii=False)[:3000]}\n", flush=True)
json.dump(out, open(sys.argv[1], "w"), indent=1, ensure_ascii=False)
