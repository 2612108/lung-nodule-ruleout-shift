# Supplementary material

Transfer of artificial intelligence rule-out thresholds for lung nodules between two screening cohorts: a prespecified external test

## CNN training details

The CNN was trained with class-weighted cross-entropy, batch size 32, AdamW (learning rate 0.001), and 60 epochs with a cosine schedule. Augmentation used random flips and 90° rotations. Patches were centred on the LUNA25 nodule coordinates and on the centre of the DLCS annotation box. Averaging DLCS patches over 2-mm slabs to mimic thicker LUNA25 slices gave {{thick}} CNN misses (AUC {{thickauc}}). Trained weights are available from the corresponding author on reasonable request.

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
| CNN, 2% | {{cR0_2}} | {{cR0_2ro}} |
| CNN, 10% | {{cR0_10}} | {{cR0_10ro}} |
| FMCIB, 2% | {{fR0_2}} | {{fR0_2ro}} |
| FMCIB, 10% | {{fR0_10}} | {{fR0_10ro}} |

**Table S4** Ensemble-matching analysis at α = 5%. DLCS was scored by the models of each cross-validation fold only (CNN: mean of three seeds; FMCIB: one probe). A, pooled LUNA25 threshold (as R0); B, threshold from that fold's LUNA25 cancers only.

| Fold | CNN misses, A | CNN rule-out, A | CNN misses, B | CNN rule-out, B | FMCIB misses, A | FMCIB misses, B |
|---|---|---|---|---|---|---|
| 0 | {{cd4A_5_0}} | {{cd4A_5_0ro}} | {{cd4B_5_0}} | {{cd4B_5_0ro}} | {{fd4A_5_0}} | {{fd4B_5_0}} |
| 1 | {{cd4A_5_1}} | {{cd4A_5_1ro}} | {{cd4B_5_1}} | {{cd4B_5_1ro}} | {{fd4A_5_1}} | {{fd4B_5_1}} |
| 2 | {{cd4A_5_2}} | {{cd4A_5_2ro}} | {{cd4B_5_2}} | {{cd4B_5_2ro}} | {{fd4A_5_2}} | {{fd4B_5_2}} |
| 3 | {{cd4A_5_3}} | {{cd4A_5_3ro}} | {{cd4B_5_3}} | {{cd4B_5_3ro}} | {{fd4A_5_3}} | {{fd4B_5_3}} |
| 4 | {{cd4A_5_4}} | {{cd4A_5_4ro}} | {{cd4B_5_4}} | {{cd4B_5_4ro}} | {{fd4A_5_4}} | {{fd4B_5_4}} |

Misses are number (percentage of 144 cancer patients); rule-out is among 722 benign patients. Single CNN checkpoints with the pooled threshold missed {{cd4C_5}} cancers.

**Table S5** Cancer patients by largest nodule size and time from scan to diagnosis (box size, prespecified; automatic size in brackets).

| Largest nodule | ≤1 year | >1 year | No date |
|---|---|---|---|
| <6 mm | {{txb01}} [{{txa01}}] | {{txb0l}} [{{txa0l}}] | {{txb0u}} [{{txa0u}}] |
| 6 to <8 mm | {{txb11}} [{{txa11}}] | {{txb1l}} [{{txa1l}}] | {{txb1u}} [{{txa1u}}] |
| 8 to <15 mm | {{txb21}} [{{txa21}}] | {{txb2l}} [{{txa2l}}] | {{txb2u}} [{{txa2u}}] |
| ≥15 mm | {{txb31}} [{{txa31}}] | {{txb3l}} [{{txa3l}}] | {{txb3u}} [{{txa3u}}] |

**Table S6** Missed cancer patients by subgroup for the primary threshold (R0, α = 5%) on DLCS.

| Subgroup | CNN misses | FMCIB misses |
|---|---|---|
| Female | {{csg_sex_Femal}} | {{fsg_sex_Femal}} |
| Male | {{csg_sex_Male}} | {{fsg_sex_Male}} |
| White | {{csg_race_Cauca}} | {{fsg_race_Cauca}} |
| Black or African American | {{csg_race_Black}} | {{fsg_race_Black}} |
| Other race | 1/3 | 0/3 |
| GE scanner | {{csg_manufacturer_GE}} | {{fsg_manufacturer_GE}} |
| Siemens scanner | {{csg_manufacturer_Sieme}} | {{fsg_manufacturer_Sieme}} |
| Scanner not recorded | 0/1 | 0/1 |
| Lung-RADS version 1.0 | {{clrv10}} | {{flrv10}} |
| Lung-RADS version 1.1 | {{clrv11}} | {{flrv11}} |
| One annotated nodule | {{csg_n_nodules_1}} | {{fsg_n_nodules_1}} |
| Two or more annotated nodules | {{csg_n_nodules_>=2}} | {{fsg_n_nodules_>=2}} |

Values are missed/cancer patients (percentage). Subgroups are small; results are descriptive.

**Table S7** Head retraining (R5a, FMCIB) versus the paired threshold-only control: mean held-out miss rate / mean benign rule-out across 1000 draws (α = 5%; half of m fits the head, half sets the threshold).

| m | Pooled head (weight 1) | Pooled head (weight 5) | Penalised head | Threshold only |
|---|---|---|---|---|
| 50 | {{r5_R5a_pool1_50}} / {{r5_R5a_pool1_50ro}} | {{r5_R5a_pool5_50}} / {{r5_R5a_pool5_50ro}} | {{r5_R5a_warm_50}} / {{r5_R5a_warm_50ro}} | {{r5_R4_half_source_50}} / {{r5_R4_half_source_50ro}} |
| 100 | {{r5_R5a_pool1_100}} / {{r5_R5a_pool1_100ro}} | {{r5_R5a_pool5_100}} / {{r5_R5a_pool5_100ro}} | {{r5_R5a_warm_100}} / {{r5_R5a_warm_100ro}} | {{r5_R4_half_source_100}} / {{r5_R4_half_source_100ro}} |
| 200 | {{r5_R5a_pool1_200}} / {{r5_R5a_pool1_200ro}} | {{r5_R5a_pool5_200}} / {{r5_R5a_pool5_200ro}} | {{r5_R5a_warm_200}} / {{r5_R5a_warm_200ro}} | {{r5_R4_half_source_200}} / {{r5_R4_half_source_200ro}} |
| 300 | {{r5_R5a_pool1_300}} / {{r5_R5a_pool1_300ro}} | {{r5_R5a_pool5_300}} / {{r5_R5a_pool5_300ro}} | {{r5_R5a_warm_300}} / {{r5_R5a_warm_300ro}} | {{r5_R4_half_source_300}} / {{r5_R4_half_source_300ro}} |
| 400 | {{r5_R5a_pool1_400}} / {{r5_R5a_pool1_400ro}} | {{r5_R5a_pool5_400}} / {{r5_R5a_pool5_400ro}} | {{r5_R5a_warm_400}} / {{r5_R5a_warm_400ro}} | {{r5_R4_half_source_400}} / {{r5_R4_half_source_400ro}} |
| 600 | {{r5_R5a_pool1_600}} / {{r5_R5a_pool1_600ro}} | {{r5_R5a_pool5_600}} / {{r5_R5a_pool5_600ro}} | {{r5_R5a_warm_600}} / {{r5_R5a_warm_600ro}} | {{r5_R4_half_source_600}} / {{r5_R4_half_source_600ro}} |
| 800 | {{r5_R5a_pool1_800}} / {{r5_R5a_pool1_800ro}} | {{r5_R5a_pool5_800}} / {{r5_R5a_pool5_800ro}} | {{r5_R5a_warm_800}} / {{r5_R5a_warm_800ro}} | {{r5_R4_half_source_800}} / {{r5_R4_half_source_800ro}} |
