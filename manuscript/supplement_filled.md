# Supplementary material

Transfer of artificial intelligence rule-out thresholds for lung nodules between two screening cohorts: a prespecified external test

## CNN training details

The CNN was trained with class-weighted cross-entropy, batch size 32, AdamW (learning rate 0.001), and 60 epochs with a cosine schedule. Augmentation used random flips and 90° rotations. Patches were centred on the LUNA25 nodule coordinates and on the centre of the DLCS annotation box. Averaging DLCS patches over 2-mm slabs to mimic thicker LUNA25 slices gave 24 (16.7%) CNN misses (AUC 0.79). Trained weights are available from the corresponding author on reasonable request.

**Table S1** Status of each analysis.

| Analysis | Status |
|---|---|
| R0 at α = 5% for the CNN (primary endpoint); α = 2% and 10%; FMCIB | Prespecified (protocol v1) |
| R0-PAC, R1a–f, R2, R3, R4, oracle | Prespecified |
| Lung-RADS ≤2 and size <6 mm comparators with matched-miss bootstrap | Prespecified |
| One-year outcome, dated-cancer outcome, all-benign denominator | Prespecified sensitivity analyses |
| Subgroups (sex, race, manufacturer, Lung-RADS version, size band, nodule count) | Prespecified, descriptive |
| R5a probe retraining (pooled weight 1 and 5, penalised) | Amendment before analysis |
| Ensemble-matched re-scoring (fold-specific and single-checkpoint) | Prespecified as decision D4; single-checkpoint analysis post hoc |
| Automatic size on DLCS and size × timing table | Post hoc (internal review) |
| Patch-centring jitter, 2-mm slab simulation, largest-nodule aggregation, size-only score, beta-binomial test, bootstrap re-selection | Post hoc (internal review) |
| Combined Lung-RADS and model rule; Lung-RADS ≥3 subgroup | Post hoc (internal review) |
| 7.5% tolerance for local draws; AUC confidence intervals | Post hoc |

No decision rule for declaring the FMCIB threshold valid was prespecified; FMCIB results are secondary.

**Table S2** Reporting checklist (TRIPOD+AI and CLAIM; main items).

| Item | Where reported |
|---|---|
| Title and abstract identify development and external test of a rule-out threshold | Title, Abstract |
| Background, objectives, and prespecified hypotheses | Introduction; Methods, Study design and protocol |
| Data sources, eligibility, and patient flow | Methods, Data; Table 1 |
| Outcome definitions and timing | Methods, Data; Results, Where the misses occurred |
| Predictors and image input (patch, model inputs) | Methods, Models |
| Model architecture, training, and selection | Methods, Models |
| Sample size and power | Methods, Statistical analysis; Discussion, limitations |
| Missing data | No missing scores; undated cancers analysed separately |
| Threshold selection and procedures | Methods, Rule-out procedures |
| Performance measures and uncertainty | Methods, Statistical analysis |
| Comparators | Methods, Comparators and endpoints |
| Subgroup and sensitivity analyses | Results; Supplementary Tables S3, S4, S6, S7 |
| Fairness (sex, race) | Supplementary Table S6 |
| Limitations and generalisability | Discussion |
| Code, protocol, and data availability | Data availability |
| Funding and conflicts of interest | Title page |

**Table S3** Primary threshold (R0) at nominal miss rates of 2% and 10%.

| Model, α | Misses | Benign rule-out |
|---|---|---|
| CNN, 2% | 9/144 (6.3%; 95% CI: 2.9–11.5%) | 28.8% |
| CNN, 10% | 36/144 (25.0%; 95% CI: 18.2–32.9%) | 65.5% |
| FMCIB, 2% | 3/144 (2.1%; 95% CI: 0.4–6.0%) | 13.9% |
| FMCIB, 10% | 18/144 (12.5%; 95% CI: 7.6–19.0%) | 42.7% |

**Table S4** Ensemble-matching analysis at α = 5%. DLCS was scored by the models of each cross-validation fold only (CNN: mean of three seeds; FMCIB: one probe). A, pooled LUNA25 threshold (as R0); B, threshold from that fold's LUNA25 cancers only.

| Fold | CNN misses, A | CNN rule-out, A | CNN misses, B | CNN rule-out, B | FMCIB misses, A | FMCIB misses, B |
|---|---|---|---|---|---|---|
| 0 | 27 (18.8%) | 54.6% | 27 (18.8%) | 53.9% | 6 (4.2%) | 6 (4.2%) |
| 1 | 21 (14.6%) | 49.2% | 15 (10.4%) | 38.2% | 14 (9.7%) | 5 (3.5%) |
| 2 | 29 (20.1%) | 57.9% | 17 (11.8%) | 42.7% | 9 (6.3%) | 5 (3.5%) |
| 3 | 21 (14.6%) | 44.7% | 33 (22.9%) | 63.4% | 10 (6.9%) | 12 (8.3%) |
| 4 | 22 (15.3%) | 47.6% | 29 (20.1%) | 58.3% | 7 (4.9%) | 12 (8.3%) |

Misses are number (percentage of 144 cancer patients); rule-out is among 722 benign patients. Single CNN checkpoints with the pooled threshold missed 20–31 cancers.

**Table S5** Cancer patients by largest nodule size and time from scan to diagnosis (box size, prespecified; automatic size in brackets).

| Largest nodule | ≤1 year | >1 year | No date |
|---|---|---|---|
| <6 mm | 5 [26] | 11 [15] | 7 [16] |
| 6 to <8 mm | 11 [14] | 1 [4] | 7 [4] |
| 8 to <15 mm | 34 [36] | 10 [5] | 6 [4] |
| ≥15 mm | 44 [18] | 2 [0] | 6 [2] |

**Table S6** Missed cancer patients by subgroup for the primary threshold (R0, α = 5%) on DLCS.

| Subgroup | CNN misses | FMCIB misses |
|---|---|---|
| Female | 13/84 (15.5%) | 4/84 (4.8%) |
| Male | 11/60 (18.3%) | 4/60 (6.7%) |
| White | 18/111 (16.2%) | 8/111 (7.2%) |
| Black or African American | 5/30 (16.7%) | 0/30 (0.0%) |
| Other race | 1/3 | 0/3 |
| GE scanner | 16/91 (17.6%) | 6/91 (6.6%) |
| Siemens scanner | 8/52 (15.4%) | 2/52 (3.8%) |
| Scanner not recorded | 0/1 | 0/1 |
| Lung-RADS version 1.0 | 11/77 (14.3%) | 7/77 (9.1%) |
| Lung-RADS version 1.1 | 13/67 (19.4%) | 1/67 (1.5%) |
| One annotated nodule | 17/70 (24.3%) | 6/70 (8.6%) |
| Two or more annotated nodules | 7/74 (9.5%) | 2/74 (2.7%) |

Values are missed/cancer patients (percentage). Subgroups are small; results are descriptive.

**Table S7** Head retraining (R5a, FMCIB) versus the paired threshold-only control: mean held-out miss rate / mean benign rule-out across 1000 draws (α = 5%; half of m fits the head, half sets the threshold).

| m | Pooled head (weight 1) | Pooled head (weight 5) | Penalised head | Threshold only |
|---|---|---|---|---|
| 50 | 0.0% / 0.0% | 0.0% / 0.0% | 0.0% / 0.0% | 0.0% / 0.0% |
| 100 | 0.0% / 0.0% | 0.0% / 0.0% | 0.0% / 0.0% | 0.0% / 0.0% |
| 200 | 0.0% / 0.0% | 0.0% / 0.0% | 0.0% / 0.0% | 0.0% / 0.0% |
| 300 | 0.3% / 1.4% | 0.4% / 1.2% | 0.3% / 1.3% | 0.3% / 1.4% |
| 400 | 2.1% / 8.3% | 2.1% / 7.6% | 2.1% / 8.2% | 2.1% / 8.4% |
| 600 | 3.5% / 15.1% | 3.6% / 13.5% | 3.6% / 15.3% | 3.6% / 15.9% |
| 800 | 3.6% / 15.1% | 3.5% / 12.7% | 3.4% / 14.9% | 3.5% / 15.6% |
