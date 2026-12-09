# Transfer of artificial intelligence rule-out thresholds for lung nodules between two screening cohorts: a prespecified external test

Quang-Tuyen Lai^a^, Thanh-Nghia Nguyen^a,*^

^a^ Faculty of Electrical and Electronics Engineering, Ho Chi Minh City University of Technology and Engineering, 1 Vo Van Ngan Street, Thu Duc, Ho Chi Minh City 700000, Vietnam

Corresponding author: Thanh-Nghia Nguyen, nghiant@hcmute.edu.vn

## Abstract

AIM: To test whether an artificial intelligence (AI) rule-out threshold for lung nodules, set to miss at most 5% of cancers, keeps this miss rate in a second screening cohort.

MATERIALS AND METHODS: In a prespecified study, two models, a three-dimensional convolutional neural network (CNN) and a probe on a CT foundation model (FMCIB), were developed on the LUNA25 subset of the National Lung Screening Trial ({{nL}} patients, {{cL}} with cancer). Patient-level conformal thresholds were tested on the Duke Lung Cancer Screening dataset ({{nD}} patients, {{cD}} with cancer). Repair strategies and the Lung CT Screening Reporting and Data System (Lung-RADS) category 2 or lower were compared. CI, confidence interval.

RESULTS: The CNN threshold missed {{cR0_5}} cancers (P {{cR0_5p}}). With matched model ensembles, it missed {{cd4A_5r2}} (pooled threshold) and {{cd4B_5r2}} (fold thresholds). The FMCIB threshold missed {{fR0_5}}, compatible with up to about 10%. The CNN missed {{csz0}} cancers under 6 mm. For cancers with a recorded date, it missed {{cdat}}; for cancers diagnosed within 1 year, it missed {{co_within_1y}}. A local threshold controlled misses but ruled out few benign patients. Neither model ruled out more benign patients than Lung-RADS 2 or lower.

CONCLUSION: Whether the CNN threshold transferred depended on the outcome definition: it failed for all labeled and dated cancers but not clearly for cancers diagnosed within 1 year. Sites should check the miss rate locally.

Keywords: Lung neoplasms; Mass screening; Artificial intelligence; Calibration; Validation study

## Introduction

Low-dose computed tomography (CT) screening reduces lung cancer mortality [@nlst; @nelson]. Most screen-detected nodules are benign, so follow-up imaging forms a large part of screening cost and harm [@lungrads]. Malignancy risk models such as the Brock model help to sort nodules [@brock; @cr_chen]. Deep learning models reach similar or better discrimination [@ardila; @venk21; @baldwin; @cr_ather].

One proposed use of these models is rule-out. A low score would return a nodule to routine screening. For this use, discrimination is not enough. The operator must know the miss rate, that is, the fraction of cancers that fall below the threshold. A threshold is usually set on development data and then applied unchanged at a new site. Clinical AI tools often behave differently at new sites [@finlayson; @cr_shelmerdine; @cr_hare]. Screening cohorts differ in prevalence, nodule size, scanners, and the time from scan to diagnosis.

External tests of fixed AI operating points for nodules already exist [@baldwin]. Conformal prediction can instead set a threshold with a finite-sample miss-rate guarantee [@angelopoulos; @vovk]. The guarantee holds only when new patients are exchangeable with the calibration patients, and extensions for shifted data need extra assumptions [@barber]. Size-conditional conformal sets have recently been applied to nodule malignancy [@perikan]. A threshold set on the scores of cancer patients does not depend on prevalence. A threshold on a calibrated probability does. In a search of PubMed, Europe PMC, and OpenAlex on 2 December 2026, we found no study that tested a rule-out guarantee for nodule malignancy across screening cohorts. This study is an empirical external test of that guarantee.

The aim of this study was to test whether a conformal rule-out threshold set on one screening cohort keeps its nominal miss rate in another. Secondary aims were to compare repair strategies with and without local labels and to compare the benign yield with Lung-RADS.

## Materials and methods

### Study design and protocol

This retrospective study used two public de-identified datasets. The protocol, hypotheses, endpoints, and analysis code were frozen internally on 4 December 2026, before any external result was computed (version-control commit; not a public registration). One amendment, made before analysis, added head retraining. Analyses added after an internal review are marked post hoc (Supplementary Table S6). Reporting follows TRIPOD+AI and CLAIM [@tripodai; @claim] (Supplementary Table S5).

### Data

The development set was the LUNA25 public development set [@luna25img; @luna25ann]. It contains {{nL}} National Lung Screening Trial participants with annotated nodules; We used the earliest examination of each patient. At that examination, {{cL}} patients ({{pL}}) had at least one nodule labeled malignant. The release gives no time from scan to diagnosis. The external test set was the Duke Lung Cancer Screening (DLCS) dataset [@dlcs; @dlcsds]. It contains {{nD}} patients with annotated nodules on one screening CT each. Of these, {{cD}} ({{pD}}) are labeled as having cancer: {{c1y}} diagnosed within 1 year of the scan, {{n_late}} after 1 year, and {{n_undated}} without a recorded date. The label is given per patient, and the culprit nodule is not identified. Of the 1,469 benign patients, {{bD}} had at least 1 year of follow-up. The released Lung-RADS category (version 1.0 for {{lrv10}} and version 1.1 for {{lrv11}} patients) [@lrv11] was assigned to the examination at the time of screening. Nodule size was the largest diameter of the annotation box in DLCS, as prespecified. LUNA25 has no boxes, so its size came from an automatic measurement (the diameter of the largest sphere inside the −400 HU mask within 5 mm of the nodule center on a 1-mm patch). Post hoc, we applied the same automatic measurement to DLCS. Table 1 compares the cohorts.

### Models

Both models were developed on LUNA25 only and were not trained on DLCS data. The primary model was a residual three-dimensional CNN. Its input was a 32-mm cube centered on the nodule, resampled to 1-mm voxels and windowed from −1000 to 400 HU. It was trained with patient-level five-fold cross-validation and three random seeds. The network had about 0.21 million parameters. Training used class-weighted cross-entropy, batch size 32, AdamW (learning rate 0.001), and 60 epochs with a cosine schedule. Augmentation used random flips and 90° rotations. Patches were centered on the LUNA25 nodule coordinates and on the center of the DLCS annotation box. In each fold, the checkpoint was chosen on an inner validation split of 15% of the training patients. The out-of-fold LUNA25 score was the mean of the three seeds; the DLCS score was the mean of all 15 checkpoints. The secondary model was a logistic probe on frozen features from a public CT foundation model for cancer imaging biomarkers (FMCIB) [@fmcib]. Features (4096 values) came from a 50-mm cube resampled to 1-mm voxels and scaled from −1024 HU. The probe's regularization was chosen by nested cross-validation. The DLCS score was the mean of the five fold probes. The patient score was the maximum over the patient's annotated nodules.

### Rule-out procedures

The nominal miss rate α was 5% (primary), with 2% and 10% as secondary levels. A patient was ruled out when the patient score was below the threshold. For the conformal procedures, let *s*~(1)~ ≤ … ≤ *s*~(n₁)~ be the sorted scores of the *n*₁ LUNA25 patients with cancer. The threshold and its guarantee were

@EQ

where *s* is the score of a new patient with cancer and Pr~cancer~ is the probability among patients with cancer. The guarantee holds when the new patients are exchangeable with the calibration patients [@angelopoulos].

- R0 (primary, no DLCS data): class-conditional split conformal threshold, Eq. (1), with n₁ = {{cL}}. R0-PAC (probably approximately correct) used a Learn-then-Test bound [@ltt], which holds with probability 0.90.
- R1 (probability threshold): the probability cut-off that missed α of LUNA25 cancers, applied to DLCS (a) unchanged, (b) after logit correction with the known DLCS prevalence, or (c) after correction with prevalence estimated by expectation–maximization [@saerens]. Variants (d–f) used intercept, intercept-and-slope, or Platt recalibration on m local patients [@janssen; @vancalster].
- R2 (no DLCS labels): separate conformal thresholds for four bands of largest nodule size (<6, 6 to <8, 8 to <15, and ≥15 mm).
- R3 (no DLCS labels, exploratory): covariate-weighted conformal threshold [@barber]. Weights came from a logistic domain classifier on age, sex, and log nodule size.
- R4 (m local labeled patients): conformal threshold from the m DLCS patients only, or from pooled LUNA25 and DLCS patients.
- R5a (m local labeled patients, FMCIB only): the probe was refitted on LUNA25 plus the m DLCS patients, or on the m patients with a penalty towards the LUNA25 weights. Half of the m patients fitted the probe and half set the threshold. R4 with the same split was the paired control.

For R1b and R1c, the LUNA25 probability *p* of a DLCS patient was corrected for the change in prevalence [@saerens]:

@EQ

where π~L~ is the LUNA25 prevalence and π~D~ the DLCS prevalence, known in R1b and estimated by expectation–maximization in R1c. The R1 cut-off was then applied to *p̃*.

For R1d–f, R4, and R5a, m was 50, 100, 200, 300, 400, 600, or 800. Patients were drawn at random without stratification, as a site collecting consecutive cases would do. Each m was drawn 1000 times, and each threshold was tested on the remaining DLCS patients. An oracle threshold set directly on DLCS cancers gave the best achievable benign yield at the nominal miss rate.

### Comparators and endpoints

The comparators were Lung-RADS category 2 or lower [@lungrads] and a largest nodule smaller than 6 mm. The Brock model could not be applied because DLCS does not release nodule type or spiculation. The primary endpoint was the miss rate of R0 for the CNN at α = 5% on DLCS. The secondary endpoint was the benign rule-out fraction among the {{bD}} benign patients with at least 1 year of follow-up. For a threshold *t*, with the set *P* of *n*~P~ DLCS patients with cancer and the set *B* of *n*~B~ benign patients, the two endpoints were

@EQ

where 𝟙(·) is 1 when its argument is true and 0 otherwise. Prespecified sensitivity analyses used cancers diagnosed within 1 year (later and undated cancers excluded) and cancers with a recorded date. The benign denominator was always the patients with at least 1 year of follow-up, including in the local-data simulations; all 1,469 benign patients were a sensitivity analysis. A prespecified ensemble-matching analysis re-scored DLCS with the three seeds of each fold separately, applying either the pooled threshold or a threshold from that fold's LUNA25 cancers only.

### Statistical analysis

Miss rates are given with exact Clopper–Pearson 95% confidence intervals (CIs) [@clopper]. The guarantee was judged violated if a one-sided exact binomial test against the nominal level gave P < .05. This prespecified test treats the threshold as fixed. Post hoc, we added a test that allows for calibration uncertainty. Under exchangeability, the miss probability of the threshold in Eq. (1) follows a beta distribution, so the number of misses *K* among the *n*~P~ DLCS cancers follows a beta-binomial distribution:

@EQ

Only the primary endpoint was tested formally; other P values are descriptive and not corrected for multiplicity. For the comparison with Lung-RADS and size, the model threshold was set at the comparator's number of misses on DLCS, and the difference in benign rule-out was estimated with 2000 paired patient-level bootstrap samples [@efron]. Post hoc, the model threshold was also re-selected within each bootstrap sample. For the local-data analyses, we report the mean and the 2.5th and 97.5th percentiles across draws. Analyses used Python 3.12.3 with NumPy 1.26.4, SciPy 1.17.1, scikit-learn 1.9.0, pandas 2.2.2, and PyTorch 2.11.0.

## Results

### Cohorts and discrimination

DLCS patients were older than LUNA25 patients and had a lower cancer prevalence (Table 1). The area under the receiver operating characteristic curve (AUC) was {{cauc_luna25}} for the CNN on LUNA25 (out of fold) and {{cauc_dlcs}} on DLCS. For FMCIB, it was {{fauc_luna25}} and {{fauc_dlcs}}. Both models overestimated risk on DLCS. The calibration intercept and slope were {{ccalib_dlcs_int}} and {{ccalib_dlcs_sl}} for the CNN, and {{fcalib_dlcs_int}} and {{fcalib_dlcs_sl}} for FMCIB.

### Primary endpoint

The CNN R0 threshold at α = 5% missed {{cR0_5}} DLCS cancers (P {{cR0_5p}}; Table 2, Fig 1). The beta-binomial test gave P {{cbb_5}}. The guarantee was therefore violated. The threshold ruled out {{cR0_5ro}} of benign patients, against {{cR0_5roL}} of LUNA25 benign patients. At α = 2% and 10%, the CNN missed {{cR0_2s}} (P {{cR0_2pa}}) and {{cR0_10s}} (P {{cR0_10pa}}) cancers, each tested against its own level. R0-PAC reduced the CNN misses only to {{cPAC_5}}.

The violation did not depend on the ensemble mismatch or on patch centering. Moving the input patch by 2 mm along each axis gave {{jit}} misses. When DLCS was scored by each fold's three seeds, the pooled threshold missed {{cd4A_5r2}} cancers across the five folds. Fold-specific thresholds missed {{cd4B_5r2}}, and single checkpoints missed {{cd4C_5}} (Supplementary Table S4).

For FMCIB, R0 missed {{fR0_5}} cancers (P {{fR0_5p}}; beta-binomial P {{fbb_5}}). A violation was not shown, but the data were compatible with up to about 10% misses. It ruled out {{fR0_5ro}} of benign patients. With matched ensembles, FMCIB missed {{fd4A_5r2}} cancers with the pooled threshold and {{fd4B_5r2}} with fold-specific thresholds. At α = 10%, FMCIB missed {{fR0_10s}} cancers (P {{fR0_10pa}}).

### Where the misses occurred

CNN misses were concentrated in small nodules (Fig 2a). The CNN missed {{csz0}} cancer patients whose largest nodule was smaller than 6 mm, {{csz1}} at 6 to <8 mm, and {{csz23}} at 8 mm or larger. For FMCIB, the counts were {{fsz0}}, {{fsz1}}, and {{fsz23}}. Missed cancers were also concentrated in late and undated diagnoses (Fig 2b). For cancers diagnosed within 1 year, the CNN missed {{co_within_1y}} (P {{co_within_1yp}}). This non-significant result does not show that the threshold holds, because the upper confidence limit was 12.0%. The CNN missed {{co_after_1y}} of cancers diagnosed after 1 year and {{co_undated}} of undated cancers. In the prespecified analysis of cancers with a recorded date, it missed {{cdat}}, and FMCIB missed {{fdat}}. Small nodules and late diagnoses overlapped: of 23 cancers with a largest nodule under 6 mm, {{txb0l}} were diagnosed after 1 year and {{txb0u}} had no date (Supplementary Table S7). Of the 24 CNN misses, {{cml2}} occurred in examinations already assigned Lung-RADS 2, {{cml3}} in Lung-RADS 3, and {{cml4}} in Lung-RADS 4. Patients with a single annotated nodule were missed more often ({{cnn1}}) than patients with two or more ({{cnn2}}). Using the score of the largest nodule instead of the maximum gave {{cbig}} CNN misses and {{fbig}} FMCIB misses. Averaging DLCS patches over 2-mm slabs to mimic thicker slices gave {{thick}} CNN misses (AUC {{thickauc}}). By Lung-RADS version, the CNN missed {{clrv10}} (version 1.0) and {{clrv11}} (version 1.1). Miss rates did not differ notably by sex, race, or scanner manufacturer, but these groups were small (Supplementary Table S1). All but one DLCS cancer patient had slices of 1 mm or thinner (median DLCS slice thickness 0.625 mm), so slice thickness could not be studied within DLCS. A post hoc size-only score put through the same R0 procedure missed {{ss_box}} cancers with box size and {{ss_auto}} with automatic size, because its threshold was {{ss_t}} mm. The size measurement itself therefore shifted between cohorts. The automatic size measurement gave smaller DLCS nodules, with a median of {{daq}} mm. Its correlation with box size was {{corr_ba}}. With this measurement, the CNN missed {{csza0}} cancers with a largest nodule under 6 mm.

### Repair without local labels

Correcting the CNN probabilities for the known DLCS prevalence (R1b) increased misses to {{cR1b_5}}. This is the expected effect: the correction lowers all probabilities against a fixed cut-off. Prevalence estimated without labels was {{cpiem}} for the CNN and {{fpiem}} for FMCIB, against a true value of {{pD}}. This overestimate raised the probabilities, which lowered misses (R1c: {{cR1c_5}}) but also reduced benign rule-out to {{cR1c_5ro}}. Because R2 and R3 used different size measurements in the two cohorts, their prespecified versions are invalid by design and are reported for completeness. Size-band thresholds (R2) gave {{cR2_5}} CNN misses and {{fR2_5}} FMCIB misses, and covariate weighting (R3) gave {{cR3_5}} and {{fR3_5}} (Table 2). With the automatic size measurement, R2 missed {{cR2a_5}} (CNN) and {{fR2a_5}} (FMCIB) cancers. R3 missed {{cR3a_5}} and {{fR3a_5}}.

### Repair with local labels

Probability recalibration with local patients (R1d–f) did not restore the target at any m (Fig 3). A local conformal threshold (R4) kept the mean held-out miss rate below 5% at every m, but the 97.5th percentile across draws was {{clc_600_p975}} at m = 600. With fewer than 200 patients (fewer than about 18 local cancers), the local threshold ruled out almost no patients. From m = 300 (about 27 local cancers), its mean benign rule-out was {{clc_R4_local_400ro}} to {{clc_R4_local_800ro}}, or {{clc_400_vso}} to {{clc_800_vso}} of the oracle yield of {{cOR_5ro}}. For FMCIB, the local threshold gave mean misses of 3.5% to 4.3% and benign rule-out of 16.6% to 20.5% from m = 400 to 800. Pooling the m patients with LUNA25 did not help: the mean miss rate stayed at {{clc_pool_600}} at m = 600. For the local conformal threshold at m = 600, the held-out miss rate exceeded 7.5% in {{clc_600_bad}} of draws (a post hoc tolerance).

Probe retraining (R5a) did not improve on threshold-only repair. At m = 600, the pooled probe had a mean miss rate of {{r5_R5a_pool1_600}} and benign rule-out of {{r5_R5a_pool1_600ro}}. The penalized probe had {{r5_R5a_warm_600}} and {{r5_R5a_warm_600ro}}, and the paired control had {{r5_R4_half_source_600}} and {{r5_R4_half_source_600ro}} (Supplementary Table S3). With 200 or fewer patients, all half-split procedures ruled out almost no benign patients.

### Comparison with Lung-RADS and nodule size

Lung-RADS category 2 or lower missed {{lrd}} cancers and ruled out {{lrdro}} of benign patients. A largest nodule smaller than 6 mm missed {{sz6}} and ruled out {{sz6ro}}. We then set each model threshold to the same number of misses as Lung-RADS. The CNN ruled out {{cm_lrdro}} of benign patients ({{cm_lrdd}}). FMCIB ruled out {{fm_lrdro}} ({{fm_lrdd}}). The prespecified comparison therefore favored Lung-RADS. When the model threshold was re-selected in each bootstrap sample, the intervals widened and included zero (CNN {{crs_lrd}}; FMCIB {{frs_lrd}}). This CNN threshold differs slightly from R0 (benign rule-out {{cR0_5ro}}) because it lies just below the 25th-lowest DLCS cancer score. Against the size rule, the differences were {{cm_sz6d}} for the CNN and {{fm_sz6d}} for FMCIB. With the automatic size measurement, the size rule missed {{sz6a}} cancers.

In a post hoc combined rule, patients were ruled out when Lung-RADS was 2 or lower or the model score was below the R0 threshold. The combined CNN rule missed {{ccomb}} cancers and ruled out {{ccombro}} of benign patients. Among examinations with Lung-RADS 3 or higher, the CNN threshold added {{cl3m}} missed cancers and downgraded {{cl3b}} benign patients. For FMCIB, these values were {{fl3m}} and {{fl3b}}. In Lung-RADS 3, the CNN missed {{clr3m}} cancers and downgraded {{clr3b}} benign patients. In Lung-RADS 4, it missed {{clr4m}} and downgraded {{clr4b}}. These analyses were post hoc and hypothesis-generating.

## Discussion

In this prespecified external test, a conformal rule-out threshold for nodule malignancy failed for the CNN under the released labels. The CNN threshold missed about three times the nominal rate. This held when development and external scores came from the same ensemble. For FMCIB, a violation was not shown, but up to about 10% misses was compatible with the data. A guarantee that fails for one of two models cannot be assumed at a new site. Both models discriminated less well than needed to beat Lung-RADS, so the size of the failure may differ for stronger models.

The pattern of misses points to differences in case mix and outcome definition, not prevalence. A threshold set on cancer scores does not depend on prevalence, yet the CNN still failed. Most missed cancers had a largest nodule smaller than 6 mm, and most were diagnosed after 1 year or had no date. For such cancers, the annotated nodule may not be the lesion that later became cancer. For cancers diagnosed within 1 year, the CNN miss rate was not significantly above 5%, but the interval was wide. The LUNA25 release does not give diagnosis timing, so the two outcome definitions cannot be fully aligned. A rule-out guarantee therefore depends on what counts as cancer. Sites should fix the target outcome before they check a threshold.

The prevalence result is expected, but it has a practical consequence. Recalibrating predicted probabilities to the local prevalence is a common step [@janssen; @vancalster]. Applied to a probability cut-off chosen for a miss rate, it moves more cancers below the cut-off. If the goal is a miss rate, the threshold should be set on local cancer scores, not on a recalibrated probability.

Local labels can protect the miss rate, but they reveal a low yield. Once misses were controlled, the models ruled out only about one in six (CNN) to one in five (FMCIB) benign patients on DLCS. The transferred thresholds ruled out more benign patients only because they missed more cancers. A site needs roughly 300 labeled patients, or about 27 cancers, before a local threshold rules out a useful fraction. Even then, the miss rate exceeded 7.5% in about one draw in seven. Probe retraining did not reduce this budget. The limiting factor was the number of local cancers.

Neither model beat Lung-RADS 2 or lower at the same number of misses. Most CNN misses were in examinations that Lung-RADS had already assigned to category 2, so they would not change standard care. The clinically relevant use is to downgrade Lung-RADS 3 or 4 examinations. In that group, the FMCIB threshold downgraded about one in nine benign patients at the cost of 3 of 120 cancers. The CNN downgraded about one in five at the cost of 9. Most of these misses were in Lung-RADS 3. These post hoc estimates need a prespecified test. Other work also suggests a role for AI alongside guideline categories [@cr_duerden].

This study has limitations. First, DLCS labels are per patient, so the culprit nodule is unknown, and the patient score used the maximum over nodules; this favored patients with several nodules. Second, DLCS has 144 cancer patients, which limits subgroup analyses and the precision of local-data estimates. Third, both cohorts come from the USA, and only two models developed by us were tested. LUNA25 slice spacing had a median of 2.0 mm (IQR 1.8–2.0 mm), against 0.625 mm in DLCS, which may affect small nodules. Fourth, the local-data analyses were simulations within one dataset. Fifth, nodule size was measured differently in the two cohorts, and the two DLCS measurements agreed only moderately, so size-based results are uncertain. Sixth, nodule type was not available, and no external pretrained model with out-of-fold development scores was available.

In conclusion, a rule-out threshold for lung nodule malignancy did not transfer between two screening cohorts for one of two models. The failure was concentrated in small nodules and in late or undated cancers. Sites should define the outcome and check the miss rate on local data before using such a threshold.

## Declaration of competing interests

The authors declare no competing interests.

## Funding

This research did not receive any specific grant from funding agencies in the public, commercial, or not-for-profit sectors.

## Ethics statement

This study used only publicly available, de-identified data. Ethical approval and informed consent were therefore not required.

## Data availability

LUNA25 and DLCS are publicly available from the cited repositories. The protocol, analysis code, and lists of the included LUNA25 and DLCS patient identifiers are publicly available at https://github.com/2612108/lung-nodule-ruleout-shift (protocol frozen in commit e62c917; this is an internally frozen plan, not a registered protocol). Per-patient scores for LUNA25 are included; DLCS per-patient data are not redistributed under the dataset license.

## CRediT authorship contribution statement

Quang-Tuyen Lai: Conceptualization, Methodology, Software, Formal analysis, Writing – original draft. Thanh-Nghia Nguyen: Supervision, Methodology, Writing – review and editing.

## Declaration of generative AI and AI-assisted technologies in the manuscript preparation process

During the preparation of this work the authors used Claude (Anthropic) to assist with analysis code, drafting, and language editing. After using this tool, the authors reviewed and edited the content as needed, checked all reported numbers against the analysis outputs, and take full responsibility for the content of the published article.

<!--TABLES-->

**Table 1** Cohort characteristics.

| Characteristic | LUNA25 (development) | DLCS (external test) |
|---|---|---|
| Patients | {{nL}} | {{nD}} |
| Cancer patients | {{cL}} ({{pL}}) | {{cD}} ({{pD}}) |
| Age, median (IQR), years | 62 (58–67) | 67 (62–72) |
| Female | 909 (42.9%) | 803 (49.8%) |
| Largest nodule diameter, automatic, median (IQR), mm | {{lq}} | {{daq}} |
| Largest nodule diameter, annotation box, median (IQR), mm | Not available | {{dq}} |
| More than one annotated nodule | 549 ({{lmulti}}) | 574 ({{dmulti}}) |
| Current smoker | Not released | 827 (51.3%) |
| CNN AUC (95% CI) | {{cauc_luna25}} | {{cauc_dlcs}} |
| FMCIB AUC (95% CI) | {{fauc_luna25}} | {{fauc_dlcs}} |

LUNA25 values refer to the earliest examination of each patient; AUCs on LUNA25 are out of fold. Automatic size is the diameter of the largest sphere inside the −400 HU mask near the nodule center. AUC, area under the receiver operating characteristic curve; CNN, convolutional neural network; DLCS, Duke Lung Cancer Screening; FMCIB, foundation-model probe; IQR, interquartile range.

**Table 2** Miss rate and benign rule-out on DLCS at a nominal miss rate of 5% (144 cancer patients; 722 benign patients with at least 1 year of follow-up).

| Procedure | DLCS labels used | CNN misses (95% CI) | CNN benign rule-out | FMCIB misses (95% CI) | FMCIB benign rule-out |
|---|---|---|---|---|---|
| R0, conformal threshold (primary) | None | {{cR0_5full}} | {{cR0_5ro}} | {{fR0_5full}} | {{fR0_5ro}} |
| R0-PAC, Learn-then-Test | None | {{cPAC_5full}} | {{cPAC_5ro}} | {{fPAC_5full}} | {{fPAC_5ro}} |
| R1b, known-prevalence correction | Prevalence only | {{cR1b_5full}} | {{cR1b_5ro}} | {{fR1b_5full}} | {{fR1b_5ro}} |
| R1c, estimated-prevalence correction | None | {{cR1c_5full}} | {{cR1c_5ro}} | {{fR1c_5full}} | {{fR1c_5ro}} |
| R2, size-band thresholds | None | {{cR2_5full}} | {{cR2_5ro}} | {{fR2_5full}} | {{fR2_5ro}} |
| R3, covariate-weighted threshold | None | {{cR3_5full}} | {{cR3_5ro}} | {{fR3_5full}} | {{fR3_5ro}} |
| Oracle threshold | All | {{cOR_5full}} | {{cOR_5ro}} | {{fOR_5full}} | {{fOR_5ro}} |
| Comparator: Lung-RADS ≤2 | – | {{lrdfull}} | {{lrdro}} | – | – |
| Comparator: largest nodule <6 mm | – | {{sz6full}} | {{sz6ro}} | – | – |

Misses are given as number (percentage of 144 cancer patients). The oracle threshold was set on DLCS cancers and gives the best achievable yield. Comparator rows do not depend on the model, so they are shown once. R1a (unchanged probability cut-off) is identical to R0 by construction. With all 1,469 benign patients as the denominator, R0 ruled out {{cro_all}} (CNN) and {{fro_all}} (FMCIB).

<!--FIGURES-->

**Fig 1** Miss rate on the external test set (DLCS) for each rule-out procedure at a nominal miss rate of 5% (dashed line). The two comparators (diamonds) were not calibrated to 5%. Points are estimates; bars are exact 95% confidence intervals. CNN, convolutional neural network; FMCIB, foundation-model probe.

**Fig 2** Missed cancer patients for the primary threshold (R0, α = 5%) by largest nodule size (a) and by time from scan to diagnosis (b). Labels give missed/cancer patients. The dashed line marks 5%.

**Fig 3** Local recalibration for the CNN (FMCIB values are given in the text). Mean held-out miss rate (a) and benign rule-out (b) across 1000 random draws of m labeled DLCS patients. The shaded band shows the 2.5th–97.5th percentiles for the local conformal threshold (R4). Dashed line, 5% target; dotted line, oracle yield.

<!--REFERENCES-->
