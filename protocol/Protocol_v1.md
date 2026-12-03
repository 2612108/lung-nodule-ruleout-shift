# Protocol v1 – **FROZEN 2026-12-04** (before any bài 8 analysis)

Bài 8 – Guaranteed benign-nodule rule-out under population shift: does a miss-rate guarantee for a frozen
lung-nodule malignancy model survive the move from LUNA25 (NLST) to a U.S. clinical screening cohort (DLCS), and how
many local cases are needed to restore it?

Draft date: 2026-12-02 (v0). **Frozen: 2026-12-04 (v1)**, after the novelty re-check (lit/novelty_gate.md, section
"Re-check 2026-12-04"). No bài 8 analysis has been run at freezing. Any later change goes into §14 (amendment log)
with date and reason, and is reported in the manuscript.

Disclosure already known at drafting time (from the metadata check, lit/dlcs_metadata.md): the comparator operating
points on DLCS are visible from metadata alone (Lung-RADS ≤2: 24 of 144 cancer patients, 886 of 1469 benign-labelled
patients; largest nodule < 6 mm: 23 of 144 and 818 of 1469). Model scores on DLCS exist from bài 4 (discrimination
analyses) but no rule-out threshold, miss rate, calibration or recalibration analysis has been done with them.

## 1. Background and gap (short)

* Rule-out of benign nodules is a stated clinical goal (fixed NLST-derived thresholds transferred to Europe:
  Heuvelmans 2021, doi:10.1016/j.lungcan.2021.01.027; composite safety-net rule: Reeves 2026, doi:10.1148/ryct.260087).
* NLST-trained models overestimate risk in other settings (Dinnessen 2025, doi:10.1007/s00330-025-11829-1); LUNA25
  probabilities come from a cancer-enriched design (doi:10.1148/ryai.260179).
* Conformal methods give finite-sample guarantees only under exchangeability; they fail under shift (Mehrtens,
  arXiv 2506.18162). Conformal work on nodules so far: detection (Hulsman, arXiv 2412.20167) and size-band
  coverage sets for malignancy on LIDC→LUNA25/LNDb (PeriKAN-Fusion, doi:10.3390/math14234407). No study tests a
  rule-out miss-rate guarantee across screening populations or the local-data budget to repair it (lit/novelty_gate.md).

## 2. Aims

* **Aim 1 – Transfer.** Calibrate rule-out thresholds with a nominal miss-rate guarantee on the development data
  (LUNA25 out-of-fold scores) and measure the realised miss rate on DLCS (external testing).
* **Aim 2 – Repair.** Compare repair strategies that use (a) no DLCS labels (prevalence/label-shift adjustment,
  covariate-weighted conformal, size-Mondrian thresholds) and (b) m labelled DLCS patients (local split conformal /
  conformal risk control / Learn-then-Test; intercept and slope recalibration). Estimate the number of local labelled
  patients needed, and whether local transfer learning (head re-training or partial fine-tuning, R5) adds
  anything over recalibration at the same local budget.
* **Aim 3 – Yield.** At the guaranteed miss rate, report the fraction of benign patients ruled out, versus
  Lung-RADS category ≤2 and largest nodule < 6 mm.

Distinct from bài 4 (added value of AI *within* Lung-RADS categories) and bài 7 (reconstruction-kernel pairs): here the
question is coverage guarantees and probability calibration under population/prevalence shift. Neither unpublished
paper is cited.

## 3. Data

* **Development (internal testing of calibration):** LUNA25 public development set (NLST; 6163 nodules, 555
  malignant, 2120 patients). Out-of-fold scores from patient-level 5-fold cross-validation already exist (no
  retraining). Calibration sets for conformal thresholds are drawn from these OOF scores only.
* **External testing:** DLCS (Duke), 1613 patients with annotated nodules (2487 nodules), one CT per patient,
  patient-level label Malignant_lbl (144 cancer patients). DLCS is used only for external testing and for the
  simulated "local calibration" subsets in Aim 2 (disjoint calibration/test splits inside DLCS). The released
  benchmark_split column is not used.
* **Optional third domain (decision D5):** independent NLST nodules from paper 1 (2617 labelled nodules, 648
  patients, 745 malignant nodules; no patient overlap with LUNA25), with Brock available for a subset.
* Public data only; DLCS stays on the local HDD (CC BY-NC-ND); no DLCS rows/IDs in git. Ethics: standard
  public-data sentence. No funding.

## 4. Models (frozen; no training for bài 8)

| Role | Model | LUNA25 OOF | DLCS scores |
|---|---|---|---|
| Primary | Paper-1 3D CNN, LUNA25-trained, 3 seeds | yes (mean of 3 seed OOF) | yes (mean of 15 checkpoints) |
| Secondary | FMCIB frozen features + logistic probe | yes (nested OOF) | yes |
| Comparator model | Size only (logistic on log diameter) | to define (D3) | DLCS bounding-box diameter |
| Exploratory (local analyses only) | Official LUNA25 baseline 3D/2D; Sybil 1-year | no OOF | yes |

Known mismatch: ensemble size 15 (DLCS) vs 3 (LUNA25 OOF); reported as a limitation and examined by a sensitivity
analysis if per-fold DLCS scores become available.

## 5. Units and outcome

* **Primary unit: patient.** Patient score = maximum over the patient's annotated nodules. A patient is "ruled out"
  when the patient score is below the threshold. Rationale: DLCS labels are patient-level copies (the culprit nodule is
  unknown).
* LUNA25 patient unit: one exam per patient (D2); exam score = max over nodules in that exam; exam label = any
  malignant nodule.
* **Primary outcome (DLCS):** Malignant_lbl as released (any cancer, 144 patients).
* **Secondary outcomes:** cancer diagnosed within 1 year of screening (94 patients); cancers with a timing entry only
  (118; excludes the 26 labelled patients without a timing entry).
* **Benign denominator for yield:** benign-labelled patients with ≥1 year follow-up (722) – primary; all 1469
  benign-labelled patients – sensitivity.
* Nodule-level analyses (all nodules of a cancer patient counted as positive) only as sensitivity analyses, with
  patient-cluster bootstrap.

## 6. Rule-out procedures

Notation: s = patient score; α = nominal miss rate (false-negative rate among cancer patients).

* **R0 – Source conformal threshold (no DLCS data).** Class-conditional split conformal on LUNA25 cancer patients:
  t = k-th smallest cancer score with k = ⌊α(n₁+1)⌋ (n₁ = calibration cancers). Guarantee (exchangeable case):
  P(s_new < t | cancer) ≤ α. Equivalent to conformal risk control with the false-negative loss.
* **R0-PAC – Learn-then-Test (LTT).** Largest t such that the exact binomial upper (1–δ) bound of the miss rate
  ≤ α, δ = 0.10 (high-probability rather than marginal guarantee).
* **R1 – Probability-threshold rule (calibration-dependent).** Rule out if predicted probability < τ, τ chosen on
  LUNA25 so that the miss rate is α there; then re-applied on DLCS after: (a) no change; (b) prior/label-shift
  correction of the logit with the known DLCS prevalence (offset log[π_T/(1–π_T)] – log[π_S/(1–π_S)]); (c) the same
  with prevalence estimated without labels (EM, Saerens et al. 2002); (d) intercept-only recalibration with m local
  labelled patients; (e) intercept + slope (logistic) recalibration; (f) Platt / temperature scaling on m patients.
* **R2 – Mondrian by size band (no DLCS labels).** Separate conformal thresholds per largest-nodule size band
  (<6, 6–<8, 8–<15, ≥15 mm), calibrated on LUNA25; requires a common size definition (D3).
* **R3 – Covariate-weighted conformal risk control (no DLCS labels, exploratory).** Weights w(x)=p_T(x)/p_S(x) from a
  domain classifier on label-free covariates (size, age, sex; score optionally) (Tibshirani et al. 2019 weighted
  conformal; weighted CRC). Valid only under the covariate-shift assumption; reported as exploratory.
* **R4 – Local recalibration (m DLCS labelled patients).** Split conformal / CRC / LTT using only the m local
  patients, or pooled LUNA25 + m DLCS patients (weighted), m ∈ {50, 100, 200, 300, 400, 600, 800}; random
  patient-level draws, stratification by cancer status **not** used (mimics a site collecting consecutive cases);
  evaluation on the remaining DLCS patients; 1000 repeats per m.

* **R5 – Local transfer learning (m DLCS labelled patients; added 03/12/2026 on the user's request, before any
  bài 8 analysis).** Same m grid, same random patient-level draws and the same held-out DLCS patients as R4, so the
  arms are paired. (a) **Head re-training (CPU):** frozen feature extractor (FMCIB features, and the CNN penultimate
  features if available), logistic head re-fitted on LUNA25 + m DLCS patients (DLCS weighted ×{1, 5}) or on m DLCS
  patients warm-started from the LUNA25 head (L2 towards the source weights); then the R4 local conformal / LTT step
  on a separate part of the m patients (split m into 50% fit / 50% calibrate). (b) **Partial fine-tuning (GPU, after
  the bài 6 queue):** last block + head of the CNN fine-tuned on the m patients' nodules for a fixed small budget
  (no early stopping on test data; hyper-parameters fixed in advance from LUNA25 internal folds), followed by the
  same calibration step. m ≥ 100 only for (b). Inference and evaluation of all arms on CPU.
  **Hypothesis (prespecified):** at equal m, recalibration (R1d–f, R4) gives a held-out miss rate and benign
  rule-out fraction no worse than R5; R5(b) is expected to over-fit at small m (DLCS has 144 cancer patients, so
  m = 100 contains about 7). Comparison = paired difference across the 1000 draws (mean and 2.5/97.5 percentiles);
  descriptive, no superiority claim unless the 95% interval excludes 0.

Key conceptual point to test (prespecified hypothesis): a class-conditional miss-rate threshold (R0) is invariant to
pure label (prevalence) shift, so any loss of coverage on DLCS indicates class-conditional shift (case mix, size,
scanner); probability-threshold rules and NPV (R1) are affected by prevalence shift and should be repaired by
R1(b–f). This decomposition is the main scientific contribution.

## 7. Endpoints

**Primary endpoint (Aim 1):** realised patient-level miss rate on DLCS of R0 (primary model, α = 5%), with exact
Clopper–Pearson 95% CI. Guarantee judged violated if the one-sided exact binomial test of H0: miss ≤ 5% gives
P < .05 (with 144 cancers: ≥13 misses).

**Secondary endpoints**
1. Miss rate for α = 2% and 10%; for R0-PAC; for the FMCIB probe.
2. Benign rule-out fraction (specificity among benign patients with ≥1 y follow-up) and NPV at each threshold; NPV
   also reported at assumed screening prevalences (e.g. 1%, 2%, 4%) via Bayes' rule.
3. Calibration on DLCS before/after recalibration: calibration-in-the-large (O/E ratio), calibration intercept and
   slope, ECE (10 equal-frequency bins; patient level), Brier score, reliability diagram.
4. Aim 2 learning curves: for each m and method – mean held-out miss rate, proportion of repeats with held-out miss
   rate ≤ α + 2.5 percentage points, benign rule-out fraction. **Local-budget endpoint:** smallest m at which (i)
   the mean held-out miss rate is ≤ α and (ii) the benign rule-out fraction reaches ≥ 90% of the "oracle" fraction
   (threshold fitted on all DLCS patients).
5. Aim 3: benign rule-out fraction of each model rule at the guaranteed α vs Lung-RADS ≤2 and size < 6 mm, compared
   (a) at matched miss rate (model threshold set to the comparator's miss rate) and (b) at α = 5%. Paired bootstrap
   differences with 95% CIs.

**Prespecified margins (proposal, D6):** coverage "maintained" if the upper 95% CI of the realised miss rate is
≤ 2α; repair "sufficient" if the mean held-out miss rate ≤ α. Non-inferiority of AI rule-out vs Lung-RADS ≤2 is
**not** claimed unless miss rates are matched.

**Power note (honest):** with 144 cancer patients, the exact one-sided test at α = 5% detects a true miss rate of
10% with ~69% power, 12% with ~89% and 15% with ~99%; with 94 one-year cancers, 61% / 81% / 95%. Small violations
(≤8%) cannot be excluded; CIs will be wide and are reported as such. Subgroups (Lung-RADS ≤2 has 24 cancer
patients) are descriptive only.

## 8. Subgroup and sensitivity analyses (descriptive)

Sex, race (White/Black), manufacturer (GE/Siemens), Lung-RADS version (1.0/1.1), largest nodule size band, number
of nodules (1 vs ≥2). Sensitivity: nodule-level analysis; outcome definitions (§5); exclusion of the 26 labelled
patients without a timing entry; benign denominator = all benign-labelled patients; Sybil and LUNA25 baseline in
local-only analyses.

## 9. Statistics

* Exact binomial (Clopper–Pearson) CIs for miss rates; Wilson for yields where needed.
* Patient-level bootstrap (2000 resamples) for differences and calibration metrics; nodule-level analyses use
  patient-cluster bootstrap.
* Aim 2: 1000 random local-calibration draws per m (seeded); report mean and 2.5/97.5 percentiles across draws.
* Software: Python (numpy/scipy/pandas/scikit-learn), CPU only; all numbers in text generated from results JSON and
  cross-checked before writing.
* Two-sided α = 0.05 except the prespecified one-sided coverage test; no multiplicity correction for secondary
  endpoints (labelled exploratory).

## 10. Reporting

CLAIM 2024 checklist; wording "internal testing" (LUNA25 cross-validation) and "external testing" (DLCS) instead of
"validation". TRIPOD+AI items for calibration. Code public at submission; DLCS data not redistributed.

## 11. Timeline (weeks 2–10, CPU)

W2 freeze protocol v1 → W3 assemble score tables (patient level), reproduce known AUCs as sanity check only →
W4 calibration on DLCS (before repair) → W5 recalibration + learning curves → W6 conformal / LTT transfer →
W7 weighted / Mondrian / local + comparators → W8 subgroups, NLST third domain if chosen → W9 manuscript →
W10 blind mock review. GPU not needed unless D4 = yes (after the bài 6 queue).

## 12. Decisions (frozen 2026-12-04; proposed 2/12, no objection from the user)

* **D1** Primary α = 5%; α = 2% and 10% secondary.
* **D2** LUNA25: one exam per patient, the earliest exam; all-exam analysis with patient clustering = sensitivity.
* **D3** Size: DLCS = annotation bounding-box max(w, h) in mm (the same definition behind the metadata comparator
  points); LUNA25 = equivalent-sphere diameter from auto_vol. Used only for R2 size bands and size covariates in R3;
  the definitional mismatch is a stated limitation. If an identical automatic size can be computed on DLCS from
  existing patches on CPU, it is added as a sensitivity analysis (decided before looking at R2 results).
* **D4** Primary analysis uses the existing DLCS scores (15-model average) and LUNA25 out-of-fold scores (3-model
  average); fold-matched DLCS re-scoring on GPU after the bài 6 queue is a sensitivity analysis.
* **D5** NLST independent set (no LUNA25 patient overlap) = third domain, secondary.
* **D6** Margins as in §7: coverage "maintained" if upper 95% CI of realised miss rate ≤ 2α; repair "sufficient" if
  mean held-out miss rate ≤ α and yield ≥ 90% of oracle.
* **D7** Malignant_lbl as released = primary; excluding the 26 labelled patients without a timing entry = sensitivity.
* **D8** Journal chosen after results, indexing verified live.

## 13. Claims policy (from the novelty re-check)

* Not claimed: "first conformal method for nodule malignancy" (PeriKAN-Fusion 2026); "first transfer of NLST
  low-risk thresholds to a US clinical screening cohort" (Nowroozi, medRxiv 2026); "first estimate of local cases
  needed to restore a conformal guarantee" in general (Adhikary, arXiv 2608.18193) or "first adapt-vs-recalibrate
  comparison" in general (Khanmohammadi, arXiv 2606.15910).
* Claimed only in scope: finite-sample miss-rate guarantee for patient-level nodule rule-out tested LUNA25→DLCS;
  decomposition prevalence vs class-conditional shift; local-budget and recalibrate-vs-transfer analysis for nodule
  rule-out under prevalence shift; comparison with Lung-RADS ≤2 and size < 6 mm on DLCS.
* For small m (R4, R5), report the high-probability (LTT/PAC) guarantee alongside the marginal one
  (Kladny, Artif Intell Med 2026).

## 14. Amendment log

* 2026-12-03 (before freezing, before analysis): R5 local transfer-learning arm added at the user's request.
