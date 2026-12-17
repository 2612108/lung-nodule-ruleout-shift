"""Fetch reference metadata from Crossref by DOI and format in Vancouver style (British Journal of Radiology; Clinical Radiology before 17/12/2026). -> refs.json, refs_cache.json"""
import json, os, time, urllib.request, re
DOIS = {
 'nlst': '10.1056/NEJMoa1102873', 'nelson': '10.1056/NEJMoa1911793', 'lungrads': '10.1016/j.chest.2023.10.028', 'brock': '10.1056/NEJMoa1214726',
 'ardila': '10.1038/s41591-019-0447-x', 'venk21': '10.1148/radiol.2021204433', 'sybil': '10.1200/JCO.22.01345', 'fmcib': '10.1038/s42256-024-00807-9',
 'dlcs': '10.1148/ryai.240248', 'dlcsds': '10.5281/zenodo.13799069', 'luna25img': '10.5281/zenodo.14223624', 'luna25ann': '10.5281/zenodo.14673658',
 'angelopoulos': '10.1561/2200000101', 'saerens': '10.1162/089976602753284446', 'vancalster': '10.1016/j.jclinepi.2015.12.005', 'janssen': '10.1016/j.jclinepi.2007.04.018',
 'clopper': '10.1093/biomet/26.4.404', 'tripodai': '10.1136/bmj-2023-078378', 'claim': '10.1148/ryai.240300', 'finlayson': '10.1056/NEJMc2104626',
 'cr_ather': '10.1016/j.crad.2019.04.017', 'cr_chen': '10.1016/j.crad.2024.106788', 'cr_duerden': '10.1016/j.crad.2025.107135', 'cr_hare': '10.1016/j.crad.2026.107429',
 'cr_tolliday': '10.1016/j.crad.2022.09.006', 'cr_shelmerdine': '10.1016/j.crad.2024.05.018', 'efron': '10.1201/9780429246593', 'vovk': '10.1007/978-3-031-06649-8',
 'baldwin': '10.1136/thoraxjnl-2019-214104', 'macmahon': '10.1148/radiol.2017161659', 'ltt': '10.1214/24-aoas1998', 'barber': '10.1214/23-aos2276', 'lrv11': '10.1148/radiol.2021203704', 'lrv2026': '10.1186/s40644-026-01140-7', 'perikan': '10.3390/math14234407',
 'bjr_silva': '10.1259/bjr.20200260', 'bjr_morgan': '10.1259/bjr.20220489', 'bjr_mellothoms': '10.1259/bjr.20221031', 'bjr_agarwal': '10.1093/bjr/tqag277',
 'bjr_taib': '10.1093/bjr/tqae229', 'stard': '10.1136/bmj.h5527',
}
C = json.load(open('refs_cache.json')) if os.path.exists('refs_cache.json') else {}
for k, d in DOIS.items():
    if d in C: continue
    try:
        r = urllib.request.urlopen(urllib.request.Request(f'https://api.crossref.org/works/{d}', headers={'User-Agent': 'refcheck/1.0'}), timeout=30); C[d] = json.load(r)['message']
    except Exception as e:
        try:
            r = urllib.request.urlopen(urllib.request.Request(f'https://doi.org/{d}', headers={'Accept': 'application/vnd.citationstyles.csl+json'}), timeout=30); C[d] = json.load(r)
        except Exception as e2: C[d] = {'error': str(e2)}
    time.sleep(.3)
json.dump(C, open('refs_cache.json', 'w'))
def fmt(m, d):
    if 'error' in m: return f'UNRESOLVED {d}'
    au = m.get('author', [])
    def nm(a):
        if 'family' not in a: return a.get('name', '')
        g = ''.join(x[0] for x in re.split(r'[\s\-.]+', a.get('given', '')) if x); return f"{a['family']} {g}".strip()
    A = (', '.join(nm(a) for a in au[:6]) + ', et al' if len(au) > 6 else ', '.join(nm(a) for a in au)) if au else (m.get('publisher', '') or '')  # Vancouver: <=6 all, >6 first six + et al
    t = (m.get('title') or [''])[0] if isinstance(m.get('title'), list) else m.get('title', ''); t = ' '.join(re.sub(r'<[^>]+>', '', t).split()).rstrip('.')
    j = (m.get('short-container-title') or m.get('container-title') or [''])
    j = j[0] if isinstance(j, list) and j else (j if isinstance(j, str) else '')
    y = (m.get('issued') or m.get('published') or {}).get('date-parts', [[None]])[0][0]
    v = m.get('volume', ''); p = m.get('page', '') or m.get('article-number', '')
    if '-' in p:
        a_, b_ = p.split('-', 1); i = 0
        while i < min(len(a_), len(b_)) and len(a_) == len(b_) and a_[i] == b_[i]: i += 1
        p = f'{a_}-{b_[i:]}' if len(a_) == len(b_) else p
    typ = m.get('type', '')
    if typ in ('dataset',) or 'zenodo' in d: return f"{A}. {t} [dataset]. {m.get('publisher', 'Zenodo')}; {y}. https://doi.org/{d}"
    if typ in ('book', 'monograph'): return f"{A}. {t}. {m.get('publisher', '')}; {y}. https://doi.org/{d}"
    if not v: return f"{A}. {t}. {j} {y}. https://doi.org/{d}"  # advance article
    return f"{A}. {t}. {j} {y};{v}{(':' + p) if p else ''}. https://doi.org/{d}"
R = {k: fmt(C[d], d) for k, d in DOIS.items()}
R = {k: v.replace('W. Wille MM', 'Wille MMW') for k, v in R.items()}  # Crossref puts a given-name initial in the family field
json.dump(R, open('refs.json', 'w'), indent=1)
for k, v in R.items(): print(k, '|', v[:150])
