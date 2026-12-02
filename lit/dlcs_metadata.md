# DLCS metadata check and frozen-score inventory (aggregate counts only)

Date: 2026-12-02. Read-only check of the local DLCS release on `/media/smart/LUNG_HDD1/duke/` (same files used by
~/dlcs_gap and ~/paper4: `DLCSD24_metadata_v1.1.csv`, `DLCSD24_Annotations.csv`, `DLCSD24_CT_ImageInfo_v1.csv`).
Computed with ~/paper_fm/venv (pandas), no files written to the HDD, no patient-level rows or IDs copied here.
DLCS licence CC BY-NC-ND: data stay on the HDD.

## 1. Files and units

| File | Rows | Unit | Notes |
|---|---|---|---|
| metadata v1.1 | 2061 | patient | 11 columns |
| Annotations | 2487 | nodule | 1613 patients, 1613 CT files (one CT per patient) |
| CT_ImageInfo v1 | 1611 | CT | 41 DICOM-derived columns; 2 annotated patients have no image-info row |

All 1613 annotated patients are in the metadata; 448 metadata patients have no annotated nodule.

## 2. Fields available

| Field | Level | Values (all 2061 metadata patients) | Missing |
|---|---|---|---|
| Age | patient | mean 66.7, SD 6.2, range 45–89 | 0 |
| Sex | patient | Female 1032, Male 1029 | 0 |
| Race | patient | White 1519, Black 476, Other 66 | 0 |
| Smoking status | patient | Current 1049, Former 897, Never 2, Unknown 113 | 0 (113 "Unknown") |
| Lung-RADS score | **exam** (not nodule) | 1: 11, 2: 1145, 3: 363, 4A: 286, 4B: 188, 4X: 68 | 0 |
| Lung-RADS version | exam | 1.0: 646, 1.1: 1415 | 0 |
| Cancer diagnosis and timing | patient | within 1 y: 118; 1–2 y: 18; >2 y: 19 (total 155) | 1906 (= no cancer) |
| Screen-detected cancer | patient | yes 126, no 29 | 1906 (= no cancer) |
| At least 1 year follow-up | patient | Yes 1072, No 989 | 0 |
| annotation_group | patient | 4 groups (1485 / 283 / 99 / 194) | 0 |
| Nodule centre (x,y,z), bounding box w,h,d | nodule | max(w,h): median 5.4 mm, IQR 4.5–7.7, range 2.6–70.7 | 0 |
| Malignant_lbl | nodule (copied from patient) | 264 of 2487 nodules = 144 patients | 0 |
| benchmark_split | nodule/patient | train/validation/test | 0 |
| Manufacturer / model | CT | GE 1087, Siemens 524; 10 models | 0 |
| ConvolutionKernel | CT | GE STANDARD 1086; Siemens Br40f 276, Br40d 97, I31f 77, B31f 67, Bf37f 7; BONE 1 | 0 |
| Slice thickness | CT | 0.625 mm 1085, 0.6 mm 524, 1.25 mm 2 | 0 |
| kVp | CT | 120: 750, 100: 677, 150: 142, 90: 32, 140: 6, 110: 4 | 0 |
| CTDIvol, DLP, tube current, scan length | CT | – | 544 missing each |
| XRayModulationType | CT | – | 1264 missing |

(Exact cancer-timing labels in the file: "Cancer DX within 1 year of screening" 118, "Cancer DX between 1 and 2
years of screening" 18, "Cancer DX 2 years after screening" 19; total 155.)

**Not available:** follow-up duration (only a yes/no ≥1-year flag), date of diagnosis, stage, histology,
**nodule type (solid / part-solid / ground-glass)**, nodule-level Lung-RADS, pack-years, BMI, emphysema, family
history, nodule-level pathology truth. Brock (PanCan) therefore cannot be computed on DLCS as published (needs
nodule type, spiculation, emphysema, family history) – only a reduced "size + age + sex" proxy would be possible.

## 3. Cohort counts relevant to bài 8 (1613 annotated patients)

| Quantity | Count |
|---|---|
| Patients / nodules | 1613 / 2487 |
| Nodules per patient | 1: 1039, 2: 372, 3: 135, 4: 46, 5: 14, 6: 4, 7: 3 |
| Patients with Malignant_lbl = 1 | 144 (264 nodules; 70 with 1 labelled nodule, 74 with 2–6) |
| Patient-level cancer prevalence (annotated) | 144/1613 = 8.9% |
| Cancer patients by timing (annotated, Malignant_lbl=1) | ≤1 y: 94; 1–2 y: 13; >2 y: 11; **no timing entry: 26** |
| Benign-labelled patients with ≥1 y follow-up / without | 722 / 747 |
| Cancer patients with ≥1 y follow-up flag Yes / No | 113 / 31 |
| Exam Lung-RADS ≤2 (benign / cancer patients) | 886 / 24 |
| Exam Lung-RADS ≥3 (benign / cancer patients) | 583 / 120 |
| Largest nodule < 6 mm (benign / cancer patients) | 818 / 23 |
| Nodule max(w,h) bands, benign vs malignant-labelled nodules | <4 mm 225/8; 4–<6: 1167/70; 6–<8: 403/46; 8–<15: 309/81; 15–<30: 105/44; ≥30: 14/15 |
| Sex (benign / cancer patients) | F 719/84, M 750/60 |
| Race (benign / cancer patients) | White 1082/111, Black 338/30, Other 49/3 |
| Manufacturer (benign / cancer patients) | GE 996/91, Siemens 472/52, no image info 1/1 |
| benchmark_split, patients (benign / cancer) | train 965/93, validation 324/33, test 180/18 |

**Data issues that matter for the protocol (decisions needed):**

1. Malignant_lbl is patient-level and copied to every nodule of a cancer patient (264 "malignant" nodules in 144
   patients). The culprit nodule is not identified → primary unit must be the **patient** (score = max over
   nodules), with nodule-level analyses only as sensitivity analyses.
2. 155 metadata patients have a cancer diagnosis, but only 118 of them have annotated nodules; 37 cancer patients
   have no annotation (not in the scoreable set). Conversely, **26 Malignant_lbl=1 patients have no cancer-timing
   entry** in metadata v1.1. Inconsistency between files; must be stated and handled (e.g. primary = Malignant_lbl
   as released; sensitivity = cancers with a timing entry).
3. Benign status is only reliable with follow-up: 747 benign-labelled patients lack ≥1 y follow-up. A miss-rate
   (false-negative) endpoint is not affected, but the **benign rule-out fraction** and NPV are; prespecify the
   denominator (e.g. benign patients with ≥1 y follow-up, n=722) and report the all-patient version as sensitivity.
4. Only 144 cancer patients (94 within 1 year): a 5% miss-rate target implies ~7 allowed misses; the Clopper–Pearson
   95% CI for 7 misses among 144 cancers (4.9%) is 2.0%–9.8%; for 5 of 94 one-year cancers (5.3%) it is 1.7%–12.0%.
   Small Lung-RADS ≤2 cancer count (24) limits subgroup work.

## 4. Existing frozen score files (~/paper4/data, produced for bài 4)

| File | Level | Rows | Patients | Models / columns | NaN |
|---|---|---|---|---|---|
| scores_cnn_fmcib_nodules.csv | nodule | 2487 | 1613 | `cnn` (paper-1 LUNA25 3D CNN, mean of 3 seeds × 5 fold checkpoints), `fmcib` (FMCIB frozen features + LUNA25 logistic probe); patch centre voxel, centre HU | 0 |
| scores_cnn_fmcib.csv | patient (max over nodules) | 1613 | 1613 | cnn, fmcib | 0 |
| scores_luna25base_nodules.csv | nodule | 2487 | 1613 | `luna25_3d`, `luna25_2d` = official LUNA25 challenge baseline (DIAGNijmegen, commit eff2776), run on CPU | 0 |
| scores_luna25base.csv | patient (max) | 1613 | 1613 | luna25_3d, luna25_2d | 0 |
| scores_luna25base_partial.csv | nodule | 2487 | 1613 | same columns (intermediate/partial run file) | 0 |
| scores_sybil_S.csv / _A / _B | patient (exam) | 1516 / 49 / 48 | 1516 / 49 / 48 | Sybil v1.7.2 years 1–6 risk + n_slices | 0 |
| scores_all.csv | patient | 1613 | 1613 | sybil (1-year), cnn, fmcib | 0 |
| thresholds.json | – | – | – | 95%-sensitivity thresholds for cnn/fmcib from paper-1 independent NLST nodules (bài 4 artefact; do not reuse as our primary threshold) | – |

Sybil S+A+B together give 1613 distinct patients (checked).

## 5. Source-domain (LUNA25) out-of-fold scores – these exist

| File | N | Content |
|---|---|---|
| ~/paper_pathology/exp/preds/luna25_{cvck,cv_s1,cv_s2}_oof.npy | 6163 nodules each | OOF probabilities of the same 3D CNN (same 3 seeds used for DLCS); 5-fold **patient-level** split with a fixed fold map (RandomState(42) shuffle of patients, cv_luna25.py); per-fold files `luna25_<tag>_fold<k>.npz` (p, idx) |
| ~/paper_pathology/exp/preds/luna25_cv_oof.npy, luna25_matched_oof.npy | 6163 | earlier replicate and size-matched-training variants |
| ~/paper_pathology/exp/luna25_meta.npz | 6163 | label, patient id, age, sex, spacing, nodule id, date (row order of the OOF arrays) |
| ~/paper_fm/feats/fmcib_oof_nested.npy (+ C-grid variants) | 6163 | FMCIB frozen + logistic probe, nested OOF |
| ~/paper_fm/feats/auto_vol.npy | 6163 | automatic nodule volume (size proxy for LUNA25) |
| ~/paper_fm/feats/nlst_scores.npz | 4519 | paper-1 independent NLST nodules: CNN (+per seed), FMCIB, CT-FM, size (automatic); 3468 labelled, **2617 not in LUNA25 (745 malignant, 648 patients; 0 patients shared with LUNA25 – checked)** |
| ~/paper_fm/feats/nlst_brock.csv | 3468 | Brock inputs/score available for 951 of 3468 labelled NLST nodules |
| ~/paper7/results | – | JSON summaries only (no per-nodule score arrays) |

Checks run now (nodule level, LUNA25 OOF): 555 malignant / 6163 nodules, 333 malignant of 2120 patients;
AUC of the mean of the three seed OOF arrays 0.879 (single seeds 0.871–0.879); FMCIB nested OOF 0.836.

Caveats:
* DLCS CNN score = mean of 15 checkpoints (3 seeds × 5 folds); the matching LUNA25 OOF score is the mean of the 3
  seeds' held-out-fold models (3 models per nodule). Ensemble size differs (15 vs 3); calibration may shift slightly.
  Option: use the per-fold DLCS scores only if re-scored (needs GPU or a long CPU run) – otherwise state it.
* The official LUNA25 baseline (luna25_3d/2d) was trained on all of LUNA25 by its authors → **no LUNA25 OOF scores**
  exist; it can only be used for DLCS-internal (local-calibration) analyses, not for source→target transfer.
* Size definitions differ between domains (LUNA25 automatic volume vs DLCS annotation bounding box); a size-only
  comparator must be defined in each domain consistently or calibrated on DLCS only.
* No Brock on DLCS (fields missing, §2).

## 6. Conclusion: CPU-only reuse

Yes. The core experiment (calibrate conformal / risk-control thresholds and recalibration maps on LUNA25 OOF scores of
the CNN and FMCIB probe → apply to frozen DLCS scores; local-calibration learning curves on DLCS; comparison with
Lung-RADS ≤2 and size) can run entirely on CPU from existing files. NLST independent nodules (2617, patient-disjoint
from LUNA25) offer an optional third domain. No new GPU scoring is required unless the user wants per-fold DLCS
scores or new models. Important disclosure: these DLCS scores were already generated and analysed for bài 4
(discrimination within Lung-RADS); bài 8 must state that models and scores were frozen before bài 8 analyses and
that its endpoints (miss-rate coverage, rule-out yield, recalibration budget) were prespecified in a dated protocol
before any bài 8 analysis is run.
