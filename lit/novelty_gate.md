# Bài 8 – Novelty gate (week 1)

Date of searches: 2026-12-02 (all queries run the same day). Author of the search: agent run for Quang-Tuyen Lai.
Topic tested: guaranteed benign-nodule rule-out under population shift — conformal prediction / conformal risk control /
Learn-then-Test thresholds plus prevalence (label-shift) recalibration for frozen LUNA25-trained nodule malignancy
models, externally tested on DLCS.

## Verdict: **GO** (no direct duplicate found) — with one close partial overlap that must be cited

* No paper found that (a) sets a rule-out threshold with a finite-sample miss-rate guarantee for nodule/patient
  malignancy, (b) tests whether the guarantee holds after a population/prevalence shift to an external screening
  cohort, (c) measures how many local labelled cases restore it, and (d) compares the ruled-out benign fraction with
  Lung-RADS ≤2 and size alone.
* **Closest paper (partial overlap, high):** Guerrero-Osorio & Forero, *PeriKAN-Fusion … with Size-Conditional
  Conformal Prediction for Pulmonary Nodule Malignancy*, Mathematics 2026;14(23):4407, published 2026-12-01
  (doi:10.3390/math14234407). Abstract (Crossref) verified: LIDC-IDRI-trained classifier; "size-null framework"
  that "guarantees conformal coverage within each diameter band"; tested without retraining on LUNA25 (AUC 0.901) and
  LNDb; reports that size-conditional conformal sets give more correct decisions than a size-only model.
  **What it does not do (from the abstract; full text not read):** no rule-out / miss-rate (one-sided risk) control,
  no recalibration or local-sample-size analysis, no prevalence shift analysis, no DLCS, no Lung-RADS comparator,
  no patient-level evaluation; labels are LIDC radiologist ratings. Consequence: we can no longer say that
  "conformal prediction has not been applied to nodule malignancy" or that we are first to use Mondrian/size-band
  conformal for nodules. Our novelty claim must be the **shift + rule-out guarantee + recalibration budget** part.
* The report's earlier claim (conformal only for nodule *detection*) was true until 2026-12-01; it is now outdated.
* Risk to watch: the field moves fast (PeriKAN appeared one day before this search). Re-run the queries
  (src/novelty_search*.py) before the protocol freeze and again before submission.

## Method

* Engines: PubMed E-utilities (esearch/esummary), Europe PMC REST, OpenAlex (free-text `search` and
  `title_and_abstract.search` filters, plus `cites:` for citing works), arXiv API, Crossref (`query.bibliographic`),
  general web search (WebSearch tool, 6 queries; used as the Google-Scholar-like engine because Google Scholar has no
  API). Semantic Scholar: MCP server refused connection and the public API returned HTTP 429 for all 4 queries →
  **not searched** (limitation). Scopus, Web of Science and IEEE Xplore not searched (no access).
* Scripts: `src/novelty_search.py` (pass 1), `src/novelty_search2.py` (pass 2 + citing works),
  pass 3 run inline with the same functions; abstracts fetched with `src/fetch_abstracts.py`. Raw JSON (titles/DOIs
  only, public metadata) in `lit/search_raw/`.
* Screening: for each query the returned records (40 per query in pass 1, up to 100–200 in pass 2–3; column
  "screened") were title-screened, first with a keyword filter (conformal / selective / abstention / recalibr /
  label or prevalence shift / calibrat / rule-out / NPV / uncertainty / LUNA25 / DLCS, plus a lung/nodule term),
  then by eye. Every paper in the relevance table below was verified by reading its abstract (OpenAlex inverted
  index, arXiv API, Europe PMC or Crossref) unless marked otherwise.
* Caveat on counts: OpenAlex free-text and Crossref counts are relevance-ranked matches of any term (huge numbers);
  they are logged for completeness, but only the top records were screened. The precise filters
  (OpenAlex `title_and_abstract.search`, PubMed `[tiab]`, arXiv `abs:`) are the meaningful counts.

Query families: A = conformal prediction / risk control / LTT; B = selective prediction / abstention / deferral;
C = recalibration / label or prevalence shift; D = rule-out / NPV / threshold transfer; E = LUNA25 / DLCS;
F = uncertainty/calibration under external shift; CIT = works citing a seed paper (OpenAlex).

### Query log (database APIs)

| # | Fam | Engine | Query | Hits | Screened |
|---|---|---|---|---|---|
| 1 | A | pubmed | `conformal[tiab] AND (nodule*[tiab] OR "lung cancer"[tiab] OR "lung cancer screening"[tiab])` | 1073 | 40 |
| 2 | A | pubmed | `("conformal prediction"[tiab] OR "conformal risk"[tiab] OR "risk control"[tiab]) AND (lung[tiab] OR pulmonary[tiab])` | 59 | 40 |
| 3 | A | europepmc | `("conformal prediction" OR "conformal risk control" OR "conformal") AND ("pulmonary nodule" OR "lung nodule" OR "lung cancer screening")` | 265 | 40 |
| 4 | A | europepmc | `"conformal" AND "nodule" AND "malignan*"` | 26 | 26 |
| 5 | A | openalex | `conformal prediction lung nodule malignancy` | 1733 | 40 |
| 6 | A | openalex | `conformal prediction pulmonary nodule` | 2336 | 40 |
| 7 | A | openalex | `conformal risk control lung cancer screening` | 25457 | 40 |
| 8 | A | openalex | `learn then test lung nodule` | 24222 | 40 |
| 9 | A | arxiv | `all:conformal AND (all:nodule OR all:"lung cancer")` | 22 | 22 |
| 10 | A | arxiv | `all:"conformal" AND all:"lung"` | 47 | 40 |
| 11 | A | arxiv | `all:"risk control" AND all:"lung"` | 1 | 1 |
| 12 | A | crossref | `conformal prediction lung nodule malignancy` | 1547963 | 30 |
| 13 | A | crossref | `conformal risk control lung cancer screening CT` | 8606649 | 30 |
| 14 | B | pubmed | `("selective prediction"[tiab] OR abstention[tiab] OR "reject option"[tiab] OR "selective classification"[tiab]) AND (nodule*[tiab] OR "lung cancer"[tiab])` | 23 | 23 |
| 15 | B | europepmc | `("selective prediction" OR "abstention" OR "reject option" OR "uncertainty-aware triage") AND ("lung nodule" OR "pulmonary nodule")` | 32 | 32 |
| 16 | B | openalex | `selective prediction abstention lung nodule malignancy` | 23 | 23 |
| 17 | B | arxiv | `(all:"selective prediction" OR all:abstention OR all:"selective classification") AND (all:nodule OR all:"lung cancer")` | 4 | 4 |
| 18 | C | pubmed | `(recalibrat*[tiab] OR "label shift"[tiab] OR "prevalence shift"[tiab] OR "intercept"[tiab]) AND (nodule*[tiab]) AND (malignan*[tiab] OR cancer[tiab])` | 34 | 34 |
| 19 | C | pubmed | `(recalibrat*[tiab] OR calibration[tiab]) AND (Brock[tiab] OR PanCan[tiab] OR Sybil[tiab] OR LUNA16[tiab] OR LUNA25[tiab] OR "Lung Cancer Prediction CNN"[tiab] OR LCP-CNN[tiab])` | 26 | 26 |
| 20 | C | europepmc | `("recalibration" OR "label shift" OR "prevalence shift" OR "intercept recalibration") AND ("pulmonary nodule" OR "lung nodule") AND "malignancy"` | 83 | 40 |
| 21 | C | openalex | `recalibration lung nodule malignancy model external validation prevalence` | 162 | 40 |
| 22 | C | openalex | `label shift prevalence shift lung cancer screening deep learning calibration` | 4550 | 40 |
| 23 | C | arxiv | `(all:"label shift" OR all:"prevalence shift" OR all:recalibration) AND (all:nodule OR all:"lung cancer")` | 3 | 3 |
| 24 | C | crossref | `recalibration Brock model pulmonary nodule malignancy external validation` | 4243067 | 30 |
| 25 | D | pubmed | `("rule-out"[tiab] OR "rule out"[tiab]) AND (nodule*[tiab]) AND ("deep learning"[tiab] OR "artificial intelligence"[tiab] OR AI[tiab]) AND ("negative predictive value"[tiab] OR threshold*[tiab] OR sensitivity[tiab])` | 7 | 7 |
| 26 | D | europepmc | `("rule-out" OR "rule out") AND ("lung nodule" OR "pulmonary nodule" OR "lung cancer screening") AND ("artificial intelligence" OR "deep learning") AND "negative predictive value"` | 162 | 40 |
| 27 | D | openalex | `AI rule-out benign pulmonary nodules lung cancer screening negative predictive value threshold` | 1229 | 40 |
| 28 | D | openalex | `safety net rule out lung cancer screening deep learning` | 5503 | 40 |
| 29 | D | arxiv | `(all:"rule-out" OR all:"rule out") AND (all:nodule OR all:"lung cancer")` | 1 | 1 |
| 30 | E | pubmed | `(LUNA25[tiab] OR "Duke Lung Cancer Screening"[tiab] OR DLCS[tiab]) AND (nodule*[tiab] OR "lung cancer"[tiab])` | 12 | 12 |
| 31 | E | europepmc | `("LUNA25" OR "Duke Lung Cancer Screening")` | 21 | 21 |
| 32 | E | openalex | `LUNA25 challenge lung nodule malignancy` | 31 | 31 |
| 33 | E | openalex | `Duke Lung Cancer Screening dataset DLCS` | 37 | 37 |
| 34 | E | arxiv | `all:LUNA25 OR all:"Duke Lung Cancer Screening"` | 6 | 6 |
| 35 | F | pubmed | `(uncertainty[tiab] OR calibrat*[tiab]) AND (nodule*[tiab]) AND malignan*[tiab] AND ("deep learning"[tiab] OR "artificial intelligence"[tiab]) AND ("external"[tiab] OR "shift"[tiab])` | 19 | 19 |
| 36 | F | openalex | `calibration deep learning lung nodule malignancy external validation miscalibration` | 44 | 40 |
| 37 | F | openalex | `distribution shift coverage guarantee medical imaging conformal external site` | 8190 | 40 |
| 38 | A | openalex-filter | `title_and_abstract.search:conformal,title_and_abstract.search:nodule` | 416 | 100 |
| 39 | A | openalex-filter | `title_and_abstract.search:conformal,title_and_abstract.search:lung cancer screening` | 109 | 100 |
| 40 | A | openalex-filter | `title_and_abstract.search:conformal,title_and_abstract.search:pulmonary nodule` | 73 | 73 |
| 41 | A | openalex-filter | `title_and_abstract.search:risk control,title_and_abstract.search:nodule,title_and_abstract.search:malignancy` | 795 | 100 |
| 42 | B | openalex-filter | `title_and_abstract.search:abstention,title_and_abstract.search:pulmonary nodule` | 4 | 4 |
| 43 | B | openalex-filter | `title_and_abstract.search:selective prediction,title_and_abstract.search:lung` | 777 | 100 |
| 44 | C | openalex-filter | `title_and_abstract.search:label shift,title_and_abstract.search:lung` | 991 | 100 |
| 45 | C | openalex-filter | `title_and_abstract.search:prevalence shift,title_and_abstract.search:lung` | 1411 | 100 |
| 46 | C | openalex-filter | `title_and_abstract.search:recalibration,title_and_abstract.search:pulmonary nodule` | 15 | 15 |
| 47 | C | openalex-filter | `title_and_abstract.search:recalibration,title_and_abstract.search:lung cancer screening` | 20 | 20 |
| 48 | D | openalex-filter | `title_and_abstract.search:rule-out,title_and_abstract.search:pulmonary nodule,title_and_abstract.search:negative predictive value` | 37 | 37 |
| 49 | D | openalex-filter | `title_and_abstract.search:rule out,title_and_abstract.search:lung cancer screening,title_and_abstract.search:artificial intelligence` | 20 | 20 |
| 50 | E | openalex-filter | `title_and_abstract.search:LUNA25` | 96 | 96 |
| 51 | E | openalex-filter | `title_and_abstract.search:Duke Lung Cancer Screening` | 143 | 100 |
| 52 | A | europepmc | `(ABSTRACT:"conformal prediction" OR ABSTRACT:"conformal risk control" OR ABSTRACT:"split conformal") AND (ABSTRACT:"nodule" OR ABSTRACT:"lung cancer screening")` | 0 | 0 |
| 53 | A | europepmc | `"conformal prediction" AND "pulmonary nodule" AND "malignancy"` | 4 | 4 |
| 54 | C | europepmc | `("label shift" OR "prior shift" OR "prevalence shift") AND ("lung cancer" OR "pulmonary nodule")` | 13 | 13 |
| 55 | D | europepmc | `"rule-out" AND "pulmonary nodule" AND "artificial intelligence" AND ("external validation" OR "external testing")` | 67 | 67 |
| 56 | E | europepmc | `"DLCS" AND "calibration"` | 88 | 88 |
| 57 | E | europepmc | `"LUNA25" AND ("calibration" OR "conformal")` | 6 | 6 |
| 58 | A | pubmed | `"conformal prediction"[tiab] AND (CT[tiab] OR "computed tomography"[tiab]) AND (cancer[tiab] OR malignan*[tiab])` | 6 | 6 |
| 59 | C | pubmed | `("lung cancer"[tiab] OR nodule*[tiab]) AND ("deep learning"[tiab] OR "artificial intelligence"[tiab]) AND recalibrat*[tiab]` | 15 | 15 |
| 60 | D | pubmed | `"lung cancer screening"[tiab] AND ("artificial intelligence"[tiab] OR "deep learning"[tiab]) AND ("rule out"[tiab] OR "rule-out"[tiab] OR "negative"[ti])` | 7 | 7 |
| 61 | A | arxiv | `abs:conformal AND (abs:"pulmonary nodule" OR abs:"lung nodule" OR abs:"lung cancer screening")` | 4 | 4 |
| 62 | C | arxiv | `(abs:"label shift" OR abs:"prevalence shift" OR abs:"prior shift") AND abs:"medical imaging"` | 6 | 6 |
| 63 | A | arxiv | `abs:"conformal" AND abs:"distribution shift" AND (abs:radiology OR abs:"medical imaging" OR abs:CT)` | 4 | 4 |
| 64 | CIT | openalex-cites | `cites:W4405955664 (arXiv 2412.20167; cited_by_count=8)` | 7 | 7 |
| 65 | CIT | openalex-cites | `cites:W4393228100 (EurRad 2024 uncertainty; cited_by_count=13)` | 13 | 13 |
| 66 | CIT | openalex-cites | `cites:W4412429545 (EurRad 2025 NLST overestimates; cited_by_count=4)` | 4 | 4 |
| 67 | CIT | openalex-cites | `cites:W7165753726 (LUNA25 RYAI; cited_by_count=8)` | 8 | 8 |
| 68 | CIT | openalex-cites | `cites:W7225344464 (RYCT safety-net; cited_by_count=0)` | 0 | 0 |
| 69 | CIT | openalex-cites | `cites:W7202193611 (arXiv 2608.07857; cited_by_count=1)` | 1 | 1 |
| 70 | CIT | openalex-cites | `cites:W4416987105 (arXiv 2512.00281; cited_by_count=4)` | 4 | 4 |
| 71 | CIT | openalex-cites | `cites:W4409503832 (DLCS RYAI; cited_by_count=20)` | 22 | 22 |
| 72 | CIT | openalex-cites | `cites:W2924452986 (Brock recal Thorax 2019; cited_by_count=36)` | 34 | 34 |
| 73 | A | pubmed | `conformal[tiab] AND (LIDC[tiab] OR NLST[tiab] OR Sybil[tiab] OR "Lung-RADS"[tiab])` | 1 | 1 |
| 74 | A | pubmed | `(conformal[tiab] OR "coverage guarantee"[tiab]) AND (nodule*[tiab]) AND (malignan*[tiab])` | 4 | 4 |
| 75 | A | europepmc | `"Mondrian" AND ("nodule" OR "lung cancer")` | 15 | 15 |
| 76 | A | europepmc | `"conformal" AND ("Sybil" OR "Lung-RADS" OR "LIDC-IDRI")` | 20 | 20 |
| 77 | A | arxiv | `abs:conformal AND (abs:CT OR abs:"computed tomography") AND abs:cancer` | 6 | 6 |
| 78 | C | arxiv | `(abs:recalibration OR abs:"prior shift" OR abs:"label shift") AND (abs:"lung cancer" OR abs:nodule OR abs:screening)` | 35 | 35 |
| 79 | D | europepmc | `("negative predictive value" OR "rule-out") AND ("LUNA25" OR "Sybil" OR "LCP-CNN") AND "threshold"` | 116 | 40 |
| 80 | B | pubmed | `("learning to defer"[tiab] OR deferral[tiab] OR "triage"[ti]) AND (nodule*[tiab]) AND ("deep learning"[tiab] OR "artificial intelligence"[tiab]) AND malignan*[tiab]` | 1 | 1 |

### Query log (web search, Google-Scholar-like)

| # | Query | Relevant results |
|---|---|---|
| W1 | conformal prediction lung nodule malignancy rule-out external validation distribution shift | PeriKAN-Fusion (MDPI); Hulsman CRC detection; LCP-CNN rule-out papers; nothing combining all |
| W2 | "conformal" "pulmonary nodule" malignancy guarantee sensitivity "external" 2026 | Hulsman CRC; Peeters 2024 uncertainty; none new |
| W3 | prevalence shift recalibration deep learning lung nodule malignancy screening external cohort calibration intercept | Dinnessen 2025 (overestimation); Schroeder 2025 TLCR (local threshold calibration); none on label-shift recalibration |
| W4 | weighted conformal prediction OR "learn then test" lung cancer screening CT malignancy sensitivity guarantee | Hulsman CRC (also listed as PMLR v266, *seen in result list only*); Schroeder 2025; none |
| W5 | LUNA25 model external test Duke DLCS calibration threshold transfer negative predictive value benign nodules | Tri-Reader (arXiv 2601.19380); LUNA25 RYAI; none on DLCS calibration |
| W6 | "selective prediction" OR "abstention" deep learning lung nodule malignancy uncertainty deferral radiologist | none on abstention for nodule malignancy |
| S2 | Semantic Scholar: "conformal lung nodule malignancy", "conformal lung cancer screening", "label shift recalibration lung cancer screening deep learning", "rule-out benign lung nodules deep learning threshold" | **failed** (MCP connection refused; API HTTP 429) |

### Citing-works checks (OpenAlex `cites:`, 2026-12-02)

| Seed | OpenAlex ID | Citing works found | Relevant among them |
|---|---|---|---|
| arXiv 2412.20167 (Hulsman, CRC nodule detection) | W4405955664 | 7 | none on nodule malignancy (CT semantic UQ, industrial, parasite eggs, ICU, etc.) |
| 10.1007/s00330-024-10714-7 (Peeters 2024, uncertainty) | W4393228100 | 13 | Peeters 2024 OOD (CBM); "Uncertainty-Driven Training for 3D Calibrated Lung Nodule Classification" (ICANN 2026, abstract not available – **unverified**, title suggests training-time calibration); none on conformal/rule-out |
| 10.1007/s00330-025-11829-1 (Dinnessen 2025, overestimation) | W4412429545 | 4 | Dinnessen 2026 multicentre (Eur Radiol) – background |
| 10.1148/ryai.260179 (LUNA25 challenge) | W7165753726 | 8 | Tushar 2608.07857; LUCQUE dataset (arXiv 2611.12817) – background; none on calibration/conformal |
| 10.1148/ryct.260087 (Reeves 2026, composite/safety-net) | W7225344464 | 0 | – |
| arXiv 2608.07857 (Tushar, concept bottleneck LUNA25→DLCS) | W7202193611 | 1 | none |
| arXiv 2512.00281 (Bodard, eyonis LEM) | W4416987105 | 4 | none on rule-out guarantees |
| extra: 10.1148/ryai.240248 (DLCS dataset) | W4409503832 | 22 | none on calibration, conformal or rule-out (benchmarks, synthesis, FM papers, Tri-Reader) |
| extra: 10.1136/thoraxjnl-2018-212413 (Brock recalibration on NLST) | W2924452986 | 34 | none on DL label-shift recalibration or conformal |

Note: OpenAlex citation coverage of 2026 preprints is incomplete; Google Scholar "cited by" could not be checked.

## Relevant papers (abstract verified unless stated)

Classification: **DIRECT** = same question (would force SWITCH); **PARTIAL** = overlaps one main element;
**BACKGROUND** = cite for motivation/method.

| # | Paper | ID | Class | What overlaps / how we differ |
|---|---|---|---|---|
| 1 | Guerrero-Osorio, Forero. PeriKAN-Fusion: interpretable KAN fusion with size-conditional conformal prediction for pulmonary nodule malignancy. *Mathematics* 2026 (pub. 1 Dec) | 10.3390/math14234407 | **PARTIAL (high)** | Conformal (size-band Mondrian) for nodule malignancy, external LUNA25/LNDb. Not rule-out risk control, no recalibration / local budget, no screening-population shift, no DLCS, no Lung-RADS, LIDC rating labels. Must cite; position: "coverage sets within size bands vs. a one-sided miss-rate guarantee whose validity under prevalence shift we test and repair". |
| 2 | Hulsman et al. Conformal risk control for pulmonary nodule detection. arXiv 2412.20167 (2024; PMLR v266 per search result, not opened) | arXiv:2412.20167 | PARTIAL | CRC for **detection** sensitivity on LIDC; no malignancy, no external shift. States exchangeability caveat. Cite as the CRC precedent in lung screening. |
| 3 | Heuvelmans et al. Lung cancer prediction by deep learning to identify benign lung nodules. *Lung Cancer* 2021 | 10.1016/j.lungcan.2021.01.027 | PARTIAL | Pre-defined benign rule-out threshold (≥99% sensitivity on NLST) transferred to a European multicentre cohort: 22.1% nodules ruled out at 99.0% sensitivity. Empirical threshold transfer, no guarantee, no recalibration. Key clinical precedent. |
| 4 | Schroeder et al. Performance comparison of four published lung cancer prediction models applied to an NLST cohort. *Transl Lung Cancer Res* 2025 | 10.21037/tlcr-2025-439 | PARTIAL | Small local sub-cohort (n=270) to calibrate a 95%-sensitivity threshold, then applied to the rest (n=1083); specificity 16–55%. Clinical models only, same population, no guarantee or shift. Closest to our "local cases needed" question – cite. |
| 5 | Peeters et al. Enhancing a DL model for nodule malignancy risk estimation with uncertainty estimation. *Eur Radiol* 2024 | 10.1007/s00330-024-10714-7 | PARTIAL | Uncertainty thresholds (90th/95th percentile) flag unreliable cases, external clinical set. Abstention idea, no coverage guarantee. |
| 6 | Dinnessen et al. Performance of a screening-trained DL model … incidental clinical nodules. *Eur Radiol* 2025 | 10.1007/s00330-025-11829-1 | BACKGROUND (motivation) | NLST-trained model **overestimated** malignancy probability on incidental clinical nodules (visual calibration); sensitivity/specificity compared at alternative thresholds (e.g. 17%). Motivates recalibration. |
| 7 | Peeters et al. LUNA25 challenge. *Radiol Artif Intell* 2026 | 10.1148/ryai.260179 | BACKGROUND | Source data (555 malignant/5608 benign nodules, NLST); cancer-enriched size-matched external test (156:312) → probabilities not at screening prevalence. |
| 8 | Reeves et al. Comparison of two DL models and their combination for 1-year lung cancer detection in two screening cohorts. *Radiol Cardiothorac Imaging* 2026 | 10.1148/ryct.260087 | BACKGROUND | Composite with safety-net rule: 55.0% (2731/4965) non-cancer exams negative at 96.9% sensitivity; incidence and mean Sybil probabilities differ between cohorts (17.7 vs 8.7 per 1000 PY). Population shift in absolute risk; no guarantee. |
| 9 | Tushar et al. Distilling CT foundation models into editable concept bottlenecks. arXiv 2608.07857 | arXiv:2608.07857 | BACKGROUND | LUNA25→DLCS malignancy; external AUROC ≈0.72–0.73 vs 0.73 size alone. Discrimination only. |
| 10 | Wang et al. The DLCS dataset. *Radiol Artif Intell* 2025 | 10.1148/ryai.240248 | BACKGROUND | Dataset citation. |
| 11 | Massion et al. Assessing the accuracy of a DL method to risk-stratify indeterminate nodules. *AJRCCM* 2020 | 10.1164/rccm.201903-0505oc | BACKGROUND | Fixed 5%/65% thresholds; rule-out net reclassification at external sites. |
| 12 | Baldwin et al. External validation of a CNN tool to predict malignancy in nodules. *Thorax* 2020 | 10.1136/thoraxjnl-2019-214104 | BACKGROUND | 24.5% of nodules below the lowest cancer score; predefined thresholds; one false negative. |
| 13 | Landy et al. Recalibration of a DL model for LDCT to inform screening intervals. *JAMA Netw Open* 2023 | 10.1001/jamanetworkopen.2023.3273 | BACKGROUND | LCP-CNN recalibrated to a new endpoint within NLST (low-risk for biennial screening). Recalibration of a DL score, not shift-guarantee. |
| 14 | Winter et al. External validation and recalibration of the Brock model using NLST. *Thorax* 2019 | 10.1136/thoraxjnl-2018-212413 | BACKGROUND | Intercept/slope recalibration of Brock; overestimation. Method precedent for logistic recalibration. |
| 15 | Pena et al. Lung cancer probability models in high-prevalence settings. *CHEST Pulm* 2024 | 10.1016/j.chpulm.2024.100110 | BACKGROUND | Four clinical models (incl. Brock) evaluated for discrimination and calibration in a 72.3%-prevalence referral setting (calibration result not in the part of the abstract read). |
| 16 | Dimas Asmara et al. Externally tested AI models for nodule malignancy: systematic review. *Radiol Artif Intell* 2026 | 10.1148/ryai.250331 | BACKGROUND | External-test prevalence 5.7%–91.5%; only 8/21 studies predefined thresholds. Strong motivation. |
| 17 | Yan et al. GWDRO-Lung: distributionally robust, calibration-aware nodule malignancy across cohorts. *npj Digit Med* 2026 | 10.1038/s41746-026-03323-9 | PARTIAL (low) | Training-time method for calibration under cohort shift (LIDC→LNDb, ECE). Not post-hoc, no guarantee, not frozen models. |
| 18 | Islam et al. ConfTriage: calibration-aware LLM triage for nodule malignancy with selective specialist deferral. arXiv 2608.10885 | arXiv:2608.10885 | PARTIAL (low) | Finite-sample error bound + deferral on LIDC attributes; no imaging shift, no rule-out. |
| 19 | Peeters et al. OOD detection for nodule malignancy DL. *Comput Biol Med* 2024 | 10.1016/j.compbiomed.2024.109633 | BACKGROUND | Dataset shift detection (Mahalanobis); no coverage. |
| 20 | Dinnessen et al. Multicentre performance of two DL models for incidental nodules. *Eur Radiol* 2026 | 10.1007/s00330-026-12787-y | BACKGROUND | Calls for validation "with real-world prevalences". |
| 21 | Mehrtens et al. Pitfalls of conformal predictions for medical image classification. arXiv 2506.18162 | arXiv:2506.18162 | BACKGROUND (method) | Conformal unreliable under input/label shift and for subgroups – exactly the failure we quantify and repair for nodules. |
| 22 | Lu et al. Estimating test performance for AI medical devices under distribution shift with conformal prediction. arXiv 2207.05796 | arXiv:2207.05796 | BACKGROUND (method) | Conformal under shift in mammography/derm/histopathology; not lung. |
| 23 | Sadib et al. Calibrated selective prediction for thyroid nodule US under dataset shift. arXiv 2607.12075 | arXiv:2607.12075 | BACKGROUND (analog) | Same design idea in thyroid US (frozen ensemble to new dataset, NPV across assumed prevalences 5–70%). Shows the question is timely; different organ/modality. |
| 24 | Aditya. Conformal AI safety architecture for TB screening (Mondrian, external stress test). Research Square 2026 | 10.21203/rs.3.rs-11034929/v1 | BACKGROUND (analog) | Mondrian conformal + temperature scaling under external shift, chest radiographs. Preprint. |
| 25 | Tushar & Lo. Tri-Reader. arXiv 2601.19380 | arXiv:2601.19380 | BACKGROUND | Uses a LUNA25 CADx model with thresholds on DLCS/LUNA25 for annotation triage, not rule-out guarantee. |
| 26 | Bodard et al. Beyond size and growth (eyonis LEM). arXiv 2512.00281 | arXiv:2512.00281 | BACKGROUND | Commercial CADe/CADx vs Lung-RADS size triage; discrimination only. |
| 27 | Zhuang et al. VLM semantic-guided biomarker for nodule malignancy. *J Biomed Inform* 2025 | 10.1016/j.jbi.2025.104947 | BACKGROUND | NLST-trained model tested on DLCS (external). |
| – | Tripodi et al. Uncertainty-driven training for 3D calibrated lung nodule classification. ICANN 2026, LNCS | 10.1007/978-3-032-38407-2_21 | **unverified** (no abstract available) | Title suggests training-time calibration; check full text before protocol freeze. |

Not relevant despite matching keywords: "three-dimensional conformal" radiotherapy/ablation papers; split-conformal on
lung-cancer gene expression (PeerJ CS 2026, 10.7717/peerj-cs.3841, verified: gene expression, not CT);
conformal NSCLC treatment-response papers.

## Positioning (what we must cite and how)

1. **Must cite and position against:** PeriKAN-Fusion (#1), Hulsman CRC (#2), Heuvelmans 2021 (#3),
   Schroeder 2025 (#4), Peeters 2024 uncertainty (#5), Dinnessen 2025 (#6), LUNA25 (#7), DLCS (#10),
   Mehrtens pitfalls (#21). Reeves 2026 (#8) for the "55% of non-cancer exams negative" rule-out benchmark.
2. **Our distinct claim (to keep defensible):** "We test whether a rule-out threshold with a nominal finite-sample
   miss-rate guarantee, calibrated on the development population (LUNA25/NLST), keeps its guarantee in an external
   U.S. clinical screening cohort (DLCS) with a different cancer prevalence and case mix; we quantify the number of
   local labelled patients needed to restore it (recalibration budget), and the benign rule-out yield versus
   Lung-RADS ≤2 and size alone." Avoid "first conformal method for nodule malignancy".
3. Do **not** cite the group's unpublished bài 4 (AJR, Lung-RADS added value) or bài 7 (kernel pairs).
4. Limitations of this gate: Semantic Scholar, Scopus, WoS, IEEE Xplore and Google Scholar "cited by" were not
   searched; full texts were not read (abstracts only); OpenAlex citation coverage of 2026 preprints is incomplete.

---

## Re-check 2026-12-04 (pre-freeze)

Searches run 2026-12-03/04 by an agent; script `src/novelty_recheck.py` (pass R1) and an inline supplementary pass (R2,
`search_raw/recheck_search2.json`). Raw outputs: `lit/search_raw/recheck_search.json`, `recheck_search2.json`,
`recheck_abs1.json`, `recheck_abs2.json`, `recheck_epmc_*.json`. Every record was tagged `new` if its DOI/title was not
in the 2/12 raw files. Generic User-Agent, no personal data sent. Semantic Scholar MCP again refused connection
(**not searched**); Scopus/WoS/Google Scholar not searched.

### Query log (hits = engine count; "new" = records not seen on 2/12 among those returned)

| # | Fam | Engine | Query (abridged) | Hits | New/returned |
|---|---|---|---|---|---|
| R1 | A | openalex-filter | conformal + nodule | 417 | 0/100 |
| R2 | A | openalex-filter | conformal + lung cancer | 4621 | 99/100 (radiotherapy noise) |
| R3 | A | openalex-filter | conformal + Lung-RADS | 18 | 16/18 (none relevant) |
| R4 | A | openalex-filter | risk control + lung cancer screening | 4288 | 88/100 |
| R5 | A | openalex-filter | learn then test + medical | 14601 | 100/100 |
| R6 | A | openalex-filter | weighted conformal + medical imaging | 86 | 80/86 |
| R7 | A | openalex-filter | conformal + label shift | 776 | 96/100 |
| R8 | A | openalex-filter | conformal + false negative rate + medical | 49 | 44/49 |
| R9 | D | openalex-filter | safety net + lung cancer screening | 165 | 97/100 (safety-net hospitals) |
| R10 | D | openalex-filter | rule out + benign + nodule | 858 | 94/100 |
| R11 | D | openalex-filter | NPV + Lung-RADS + deep learning | 5 | 4/5 |
| R12 | C | openalex-filter | recalibration + nodule | 35 | 12/35 |
| R13 | C | openalex-filter | calibration + nodule malignancy + external | 62 | 38/62 |
| R14 | C | openalex-filter | prevalence + nodule malignancy + shift | 47 | 40/47 |
| R15 | G | openalex-filter | fine-tuning + nodule malignancy + local | 4 | 4/4 |
| R16 | G | openalex-filter | transfer learning + nodule + site | 21 | 21/21 |
| R17 | G | openalex-filter | sample size + recalibration + deep learning | 30 | 30/30 |
| R18 | E | openalex-filter | LUNA25 | 97 | 0/97 |
| R19 | E | openalex-filter | Duke Lung Cancer Screening | 143 | 0/100 |
| R20 | E | openalex-filter | DLCS + nodule | 27 | 18/27 (acronym noise) |
| R21 | R | openalex-filter | lung nodule + malignancy, pub ≥2026-11-01 | 66 | 56/66 |
| R22 | R | openalex-filter | pulmonary nodule + malignancy, pub ≥2026-11-01 | 79 | 71/79 |
| R23 | R | openalex-filter | lung cancer screening + deep learning, pub ≥2026-11-01 | 28 | 26/28 |
| R24 | R | openalex-filter | conformal + medical, pub ≥2026-11-01 | 70 | 67/70 |
| R25 | A | pubmed | conformal + (nodule/lung cancer/Lung-RADS), dp ≥2026/11/01 | 6 | 0/6 |
| R26 | A | pubmed | ("conformal prediction"/"conformal risk control"/"learn then test") + lung/pulmonary/thoracic/chest | 15 | 4/15 |
| R27 | D | pubmed | (safety net/rule-out) + (LCS/Lung-RADS) + AI/DL | 3 | 0/3 |
| R28 | C | pubmed | (recalibrat*/label shift/prevalence shift/miscalibrat*) + (nodule/LCS) + AI/DL/ML | 10 | 1/10 |
| R29 | G | pubmed | (fine-tun*/transfer learning/local adaptation) + nodule + malignan* + external/site + (number of/sample size/few) | 3 | 3/3 |
| R30 | E | pubmed | LUNA25 / Duke Lung Cancer Screening / DLCS + nodule | 12 | 0/12 |
| R31 | R | pubmed | nodule + malignan* + AI/DL, edat ≥2026/11/15 | 5 | 4/5 |
| R32 | A | europepmc | conformal + nodule/LCS/Lung-RADS, FIRST_PDATE 2026-11/12 | 2 | 1/2 (not relevant) |
| R33 | A | europepmc | "conformal risk control" + (lung or CT) | 8 | 8/8 |
| R34 | D | europepmc | (safety-net/rule-out) + Lung-RADS + AI/DL, 2026-06 to 12 | 18 | 11/18 |
| R35 | C | europepmc | (recalibration/label shift/prevalence shift) + nodule + AI/DL, 2026 | 152 | 115/152 |
| R36 | G | europepmc | (fine-tuning/transfer learning/local data) + pulmonary nodule + malignancy + external + (number of/sample size/learning curve) | 225 | 148/200 |
| R37 | E | europepmc | LUNA25 / Duke Lung Cancer Screening / DLCS24 | 21 | 0/21 |
| R38 | R | europepmc | (pulmonary/lung nodule) + malignancy + AI/DL, FIRST_PDATE ≥2026-11-15 | 6 | 6/6 |
| R39 | A | arxiv | abs:conformal + (nodule / "lung cancer" / Lung-RADS) | 22 | 0/22 |
| R40 | A | arxiv | ("conformal risk control" / "learn then test") + medical/clinical/radiology | 27 | 26/27 |
| R41 | A | arxiv | conformal + (label/prior/prevalence shift) + medical/clinical | 3 | 3/3 |
| R42 | C | arxiv | (recalibration/label shift/prevalence) + (nodule / LCS) | 17 | 13/17 |
| R43 | G | arxiv | (fine-tuning/transfer learning) + nodule + malignancy | 18 | 15/18 |
| R44 | E | arxiv | LUNA25 / "Duke Lung Cancer Screening" / DLCS | 149 | 95/100 (acronym noise; 0 relevant new) |
| R45 | D | arxiv | (rule-out/safety net) + (lung cancer / nodule) | 1 | 0/1 |
| R46 | A | crossref | conformal prediction rule-out lung nodule malignancy prevalence shift | 2.46M | 10/40 |
| R47 | C | crossref | recalibration deep learning lung nodule malignancy external screening cohort | 4.97M | 28/40 |
| R48 | A | crossref | conformal risk control false negative rate lung cancer screening | 9.24M | 39/40 |
| R49 | C | pubmed | (Sybil/LCP-CNN/Lung Cancer Prediction) + (calibrat*/threshold*) + external, dp ≥2026/06 | 1 | 1/1 (radiomics, not relevant) |
| R50 | G | arxiv | conformal + (local labels / re-certification / local calibration / calibration set size) | 27 | – |
| R51 | A | arxiv | conformal + (FNR / miss rate / rule-out / NPV) + (screening/triage) | 4 | – (none medical imaging) |
| R52 | A | europepmc | (conformal/risk control/LTT) + (rule-out/triage/autonomous) + (CT/radiology), 2026-09 to 12 | 85 | – (none relevant) |
| R53 | D | openalex-filter | Lung-RADS + artificial intelligence, pub ≥2026-10-01 | 5 | – |
| R54 | C | openalex-filter | Sybil + calibration, 2026 | 28 | – (Sybil-attack noise) |
| W7 | – | WebSearch | conformal risk control rule-out benign lung nodules miss rate guarantee external validation 2026 | – | Hulsman only |
| W8 | – | WebSearch | lung nodule DL recalibration prevalence shift local site number of cases fine-tuning 2026 | – | Cai 2023 (new, below) |

Citing-works checks (OpenAlex `cites:`): PeriKAN-Fusion W7242011639 → **0**; Hulsman 2412.20167 → 7 (0 new);
LUNA25 RYAI → 8 (0 new); DLCS RYAI → 22 (0 new); Reeves RYCT 2026 → 0; Tushar 2608.07857 → 1 (0 new);
Peeters 2024 → 14 (1 new, COPD review); Mehrtens pitfalls → 20 (19 new; relevant ones below);
Dimas Asmara SR → 4 (RYAI editorial 10.1148/ryai.260529, no abstract); Heuvelmans 2021 → 245 (title-screened,
nothing on guarantees/recalibration).

### New verified papers (abstract read)

| # | Paper | ID | Class | Note |
|---|---|---|---|---|
| N1 | Adhikary, Chabi, Mastmeyer. Bound-aware per-organ recall risk control for multi-organ CT segmentation under clinical domain shift. arXiv 2026-08 | arXiv:2608.18193 | **PARTIAL (method, high)** | Frozen nnU-Net; per-organ FNR thresholds (RCPS/CRC) calibrated on AMOS fail on RAOS (7/12 organs exceed α); estimates the **number of local cases to re-certify** (WSR ≈25, HB 30–40, CRC 10–15). Same "guarantee breaks after shift → local re-certification budget" design, but segmentation, not malignancy rule-out, no label shift. |
| N2 | Khanmohammadi, Thind, Ghassemi. Adapt or calibrate? How local labels buy certified coverage in medical VQA. arXiv 2026-06 | arXiv:2606.15910 | **PARTIAL (method, high)** | Learn-then-Test; compares spending local labels on **adapting a probe vs. only re-setting the threshold**, as a function of label budget. Same "local recalibration vs local adaptation vs m" question, but VLM/VQA. |
| N3 | Nowroozi et al. AI risk-stratifying lung cancer screenings for extending intervals. medRxiv 2026-11 | 10.64898/2026.11.03.26367146 | **PARTIAL (clinical, medium)** | Sybil and Brock thresholds **calibrated on an NLST subset** applied to a US safety-net hospital cohort (n=3120, 6-y incidence 2.3%) to find very-low-risk Lung-RADS 1/2 exams; 33.8% of negatives extended with no delayed cancers. Threshold transfer NLST→US clinical screening, exam-level, interval extension, no finite-sample guarantee, no recalibration budget. |
| N4 | Suri et al. LungAI: AI biomarker that refines Lung-RADS v2022 triage. medRxiv 2026-11 | 10.64898/2026.11.09.26367662 | BACKGROUND (comparator) | Nodule malignancy classifier on NLST test split (prevalence 3.2%); a-priori cutpoints move patients along the Lung-RADS ladder. Lung-RADS comparison precedent; no shift, no guarantee. |
| N5 | Kladny, Schölkopf, Koch et al. A critical perspective on finite-sample conformal prediction theory in medical applications. *Artif Intell Med* 2026 | 10.1016/j.artmed.2026.103462 | BACKGROUND (method) | Marginal guarantees hold for any n, but their practical value depends strongly on calibration-set size. Supports reporting calibration-conditional (high-probability) control for small m. |
| N6 | Shahid. Site-conditional federated conformal risk control. arXiv 2026-06 | arXiv:2606.20115 | BACKGROUND (method) | Pooled CRC FNR control fails at 40% of institutions (brain tumour seg); shrinkage between local and pooled calibration. Analog for site-level validity. |
| N7 | Su et al. Data expansion and local tuning for AI in pulmonary nodule screening. *Technol Health Care* 2026 | 10.1177/09287329261508375 | PARTIAL (low; transfer arm) | Local fine-tuning raised cross-centre accuracy 53.6%→85.4%, sensitivity 0.55→0.87. No sample-size curve, no calibration/guarantee. |
| N8 | Chen et al. Malignancy prediction of small nodules in different populations using transfer learning on LDCT. *Diagnostics* 2025 | 10.3390/diagnostics15121460 | PARTIAL (low; transfer arm) | NLST ↔ Taiwan (CGH): 15–98% drop across populations, TL recovers AUC 0.90–0.97. Population shift + TL, no calibration or rule-out. |
| N9 | Cai et al. Impact of localized fine tuning on segmentation and classification of lung nodules. *Front Oncol* 2023 | 10.3389/fonc.2023.1140635 | BACKGROUND (transfer arm) | LIDC baseline, fine-tuned with local external data (HB, XZ); improved external performance. |
| N10 | Moon, Jin et al. StratCP: error-controlled decision policies for medical foundation models. medRxiv 2026-02 | 10.64898/2026.02.23.26346927 | BACKGROUND (method) | Stratified conformal selection with FDR control + deferral; not lung, no shift. |
| N11 | Li et al. Performance of lung cancer prediction models for screening, incidental and biopsied nodules. *Radiol Artif Intell* 2025 | 10.1148/ryai.230506 | BACKGROUND (motivation) | 8 models × 9 cohorts; no single best model, performance depends on clinical setting (case-mix/prevalence). Discrimination only. |
| N12 | Lee et al. Conformal prediction for molecular properties under label shift. arXiv 2026-08 | arXiv:2608.17678 | BACKGROUND (method) | Label-ratio-weighted conformal; same estimator family as our prevalence-weighted conformal. |

Seen but not verifiable / not relevant: Mozafary, Reeves et al., *Sybil vs Lung-RADS* (JTO 2026 suppl., WCLC abstract
MO14.06, 10.1016/j.jtho.2026.104387; no abstract text available — detection comparison, title only);
Abdalla et al. "AI as a safety net … nodule follow-up" (Lung Cancer 2026, 10.1016/j.lungcan.2026.109186; no abstract,
title is about follow-up alerts, not rule-out); Bressem & Kim RYAI editorial 10.1148/ryai.260529 (no abstract);
LoRA-GRL cross-centre nodules (J Imaging 2026, 10.3390/jimaging12090461; verified: domain harmonisation, 264 patients,
no calibration). No new paper uses DLCS for calibration, conformal or rule-out. No paper cites PeriKAN-Fusion yet.

### Updated verdict: **GO-with-changes**

No direct duplicate appeared since 2/12: still no paper sets a nodule/patient malignancy rule-out threshold with a
finite-sample miss-rate guarantee, tests it under NLST→external screening shift, or uses DLCS for calibration/rule-out.
Changes required before freeze:

1. **Soften the method-novelty claim on the local-label budget.** "How many local cases restore a risk-control
   guarantee after shift" (N1, CT segmentation) and "spend local labels on recalibration vs adaptation" (N2, LTT, VQA)
   now exist as designs. Claim only: *first such analysis for lung-nodule malignancy rule-out under screening
   population/prevalence shift*. Cite N1, N2, N6 in Methods/Discussion.
2. **Soften the clinical claim on threshold transfer.** N3 already transfers NLST-calibrated Sybil/Brock low-risk
   thresholds to a US clinical screening cohort (exam-level interval extension, empirical). Do not write "no study has
   tested NLST-derived rule-out thresholds in a US clinical screening population"; write that prior transfers were
   empirical, exam-level and without a finite-sample guarantee or recalibration budget. Cite N3 with Heuvelmans 2021
   and Reeves 2026.
3. **Small-m reporting.** Following N5 (and N1: CRC can look valid with 10–15 cases but has a heavy tail), report
   calibration-conditional/high-probability control (LTT/RCPS-type bound) alongside marginal CRC for each m; prespecify
   this.
4. **Transfer-learning arm:** cite N7–N9 as evidence that local fine-tuning helps cross-site nodule malignancy, and
   state that none measured calibration or a miss-rate guarantee vs m.
5. Keep all 2/12 positioning (PeriKAN-Fusion still the closest malignancy-conformal paper; avoid "first conformal for
   nodule malignancy"). Add N4 (LungAI) as a recent Lung-RADS-refinement comparator and N11 for setting dependence.
6. Re-run `src/novelty_recheck.py` before submission (medRxiv/arXiv in this area are moving monthly).
