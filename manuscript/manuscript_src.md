# Transfer of artificial intelligence rule-out thresholds for lung nodules between two screening cohorts: a prespecified external test

Quang-Tuyen Lai^a^, Thanh-Nghia Nguyen^a,*^

^a^ Faculty of Electrical and Electronics Engineering, Ho Chi Minh City University of Technology and Engineering, 1 Vo Van Ngan Street, Thu Duc, Ho Chi Minh City 700000, Vietnam

Corresponding author: Thanh-Nghia Nguyen, nghiant@hcmute.edu.vn

## Abstract

**Objectives:** To test whether an artificial intelligence rule-out threshold for lung nodules, set to miss at most 5% of cancers, keeps this miss rate in a second screening cohort.

**Methods:** In a prespecified study, a convolutional neural network and a foundation-model probe were developed on the LUNA25 subset of the National Lung Screening Trial ({{nL}} patients, {{cL}} with cancer). Patient-level conformal thresholds were tested on the Duke Lung Cancer Screening dataset ({{nD}} patients, {{cD}} with cancer). Repair strategies and Lung Computed Tomography Screening Reporting and Data System category 2 or lower were compared under three outcome definitions.

**Results:** The network threshold missed {{cR0_5}} cancers (P {{cR0_5p}}), and {{cd4B_5r2}} with matched ensembles. The foundation-model threshold missed {{fR0_5}}, or {{fbig}} with the largest-nodule score. The network missed {{csz0}} cancers under 6 mm. For cancers diagnosed within 1 year, it missed {{co_within_1y}}, against 4/94 for category 2 or lower. A local threshold kept mean misses near 5% but ruled out few benign patients; neither model beat category 2 or lower.

**Conclusions:** For one of two models, the miss-rate guarantee failed for all labelled cancers but not clearly for cancers diagnosed within 1 year. Sites should fix the outcome and check the miss rate locally.

**Advances in knowledge:** Whether a conformal rule-out guarantee for lung nodules transfers between screening cohorts depends on the outcome definition; misses concentrate in small nodules and in late or undated cancers.

Keywords: Lung neoplasms; Mass screening; Artificial intelligence; Calibration; Validation study; Tomography, X-ray computed

## Introduction

Low-dose computed tomography (CT) screening reduces lung cancer mortality [@nlst; @nelson], but implementation in practice is complex [@bjr_silva]. Most screen-detected nodules are benign, so follow-up imaging forms a large part of screening cost and harm [@lungrads; @bjr_morgan]. Malignancy risk models such as the Brock model help to sort nodules [@brock; @cr_chen]. Deep learning models reach similar or better discrimination [@ardila; @venk21; @baldwin; @cr_ather].

One proposed use of these models is rule-out: a low score would return a nodule to routine screening. The operator must know the miss rate, the fraction of cancers that fall below the threshold. A threshold is usually set on development data and applied unchanged at a new site. Yet clinical artificial intelligence (AI) tools often behave differently at new sites and in new populations [@finlayson; @bjr_mellothoms; @bjr_agarwal]. Screening cohorts differ in prevalence, nodule size, scanners, and the time from scan to diagnosis.

External tests of fixed AI operating points for nodules exist [@baldwin]. Conformal prediction can instead set a threshold with a finite-sample miss-rate guarantee [@angelopoulos; @vovk]. The guarantee holds only when new patients are exchangeable with the calibration patients; extensions for shifted data need extra assumptions [@barber]. Size-conditional conformal sets have recently been applied to nodule malignancy [@perikan]. A threshold set on the scores of cancer patients does not depend on prevalence, whereas a threshold on a calibrated probability does. In a search of PubMed, Europe PMC, and OpenAlex on 2 December 2026, we found no study that tested a rule-out guarantee for nodule malignancy across screening cohorts.

The aim of this study was to test whether a conformal rule-out threshold set on one screening cohort keeps its nominal miss rate in another (Figure 1). Secondary aims were to compare repair strategies with and without local labels and to compare the benign yield with the Lung Computed Tomography Screening Reporting and Data System (Lung-RADS).

## Methods

### Study design and protocol

This retrospective study used two public de-identified datasets, collected under the approvals described in their original publications [@luna25img; @dlcs]; further ethics approval and consent were therefore not required, and the analysis followed the principles of the Declaration of Helsinki. The protocol, hypotheses, endpoints, and analysis code were frozen internally on 4 December 2026, before any rule-out result was computed (version-control commit; not a public registration). The same frozen models had been scored on DLCS in an earlier study of discrimination; thresholds and miss rates had not been examined. One amendment, made before analysis, added head retraining. Analyses added after an internal review are marked post hoc (Supplementary Table S1). Reporting follows STARD 2015, TRIPOD+AI, and CLAIM [@stard; @tripodai; @claim] (Supplementary Table S2). Claude Opus 5.5 (Anthropic) assisted with analysis code, drafting, and language editing (Declaration of AI use).

### Data

The development set was the LUNA25 public development set [@luna25img; @luna25ann]: {{nL}} National Lung Screening Trial (NLST) participants with annotated nodules, of whom {{cL}} ({{pL}}) had at least one nodule labelled malignant at their earliest examination, which we used. The external test set was the Duke Lung Cancer Screening (DLCS) dataset [@dlcs; @dlcsds]: {{nD}} patients with annotated nodules on one screening CT each. Of these, {{cD}} ({{pD}}) are labelled as having cancer: {{c1y}} diagnosed within 1 year of the scan, {{n_late}} after 1 year, and {{n_undated}} without a recorded date. The label is given per patient; the culprit nodule is not identified. Of the 1,469 benign patients, {{bD}} had at least 1 year of follow-up. The released Lung-RADS category (version 1.0 for {{lrv10}} and version 1.1 for {{lrv11}} patients) [@lrv11] was assigned at screening. Nodule size was the largest diameter of the DLCS annotation box, as prespecified. LUNA25 has no boxes, so its size came from an automatic measurement (the largest sphere inside the −400 Hounsfield units (HU) mask within 5 mm of the nodule centre); post hoc, we applied the same measurement to DLCS.

### Models

Both models were developed on LUNA25 only. The primary model was a residual three-dimensional convolutional neural network (CNN; about 0.21 million parameters). Its input was a 32-mm cube centred on the nodule, resampled to 1-mm voxels and windowed from −1000 to 400 HU. It was trained with patient-level five-fold cross-validation and three random seeds (training details in the Supplementary material). Checkpoints were chosen on an inner 15% validation split. The out-of-fold LUNA25 score was the mean of the three seeds; the DLCS score was the mean of all 15 checkpoints. The secondary model was a logistic probe on frozen features from a public CT foundation model for cancer imaging biomarkers (FMCIB), pretrained on DeepLesion rather than NLST or DLCS data [@fmcib], with regularisation chosen by nested cross-validation. The patient score was the maximum over the patient's annotated nodules.

### Rule-out procedures

The nominal miss rate α was 5% (primary), with 2% and 10% as secondary levels. A patient was ruled out when the patient score was below the threshold. For the conformal procedures, let *s*~(1)~ ≤ … ≤ *s*~(n₁)~ be the sorted scores of the *n*₁ LUNA25 patients with cancer. The threshold and its guarantee were

@EQ

where *s* is the score of a new patient with cancer and Pr~cancer~ is the probability among patients with cancer.

- R0 (primary, no DLCS data): class-conditional split conformal threshold, Equation (1), with n₁ = {{cL}}. R0-PAC (probably approximately correct) used a Learn-then-Test bound [@ltt] that holds with probability 0.90.
- R1 (probability threshold): the probability cut-off that missed α of LUNA25 cancers, applied to DLCS (a) unchanged, (b) after logit correction with the known DLCS prevalence, or (c) with prevalence estimated by expectation–maximisation [@saerens]. Variants (d–f) used intercept, intercept-and-slope, or Platt recalibration on m local patients [@janssen; @vancalster].
- R2 (no DLCS labels): separate conformal thresholds for four bands of largest nodule size (<6, 6 to <8, 8 to <15, and ≥15 mm).
- R3 (no DLCS labels, exploratory): covariate-weighted conformal threshold [@barber], with weights from a logistic domain classifier on age, sex, and log nodule size.
- R4 (m local labelled patients): conformal threshold from the m DLCS patients only, or from pooled LUNA25 and DLCS patients.
- R5a (m local labelled patients, FMCIB only): the probe was refitted on LUNA25 plus the m DLCS patients, or on the m patients with a penalty towards the LUNA25 weights. Half of the m patients fitted the probe and half set the threshold; R4 with the same split was the paired control.

For R1b and R1c, the LUNA25 probability *p* of a DLCS patient was corrected for the change in prevalence [@saerens]:

@EQ

where π~L~ is the LUNA25 prevalence and π~D~ the DLCS prevalence, known in R1b and estimated in R1c. The R1 cut-off was then applied to *p̃*.

For R1d–f, R4, and R5a, m was 50, 100, 200, 300, 400, 600, or 800 patients drawn at random without stratification. Each m was drawn 1000 times, and each threshold was tested on the remaining DLCS patients. An oracle threshold set directly on DLCS cancers gave the best achievable benign yield.

### Comparators and endpoints

The comparators were the released Lung-RADS category 2 or lower [@lrv11] and a largest nodule smaller than 6 mm. The primary endpoint was the miss rate of R0 for the CNN at α = 5% on DLCS. The secondary endpoint was the benign rule-out fraction among the {{bD}} benign patients with at least 1 year of follow-up. For a threshold *t*, with the set *P* of *n*~P~ DLCS patients with cancer and the set *B* of *n*~B~ benign patients, the two endpoints were

@EQ

where 𝟙(·) is 1 when its argument is true and 0 otherwise. The miss rate equals 1 − sensitivity and the benign rule-out fraction equals specificity of the rule-out test. Prespecified sensitivity analyses used cancers diagnosed within 1 year and cancers with a recorded date, and all 1,469 benign patients; post hoc, the comparators were evaluated under the same three outcome definitions. A prespecified ensemble-matching analysis re-scored DLCS with the three seeds of each fold separately, applying either the pooled threshold or a threshold from that fold's LUNA25 cancers only.

### Statistical analysis

Miss rates are given with exact Clopper–Pearson 95% confidence intervals (CIs) [@clopper]. The guarantee was judged violated if a one-sided exact binomial test against the nominal level gave P < .05. This prespecified test treats the threshold as fixed. The sample size was set by the public datasets; with 144 DLCS cancers, the test had 92% power to detect a true miss rate of 12.5% (post hoc calculation). Post hoc, we added a test that allows for calibration uncertainty. Under exchangeability, the miss probability of the threshold in Equation (1) follows a beta distribution. The number of misses *K* among the *n*~P~ DLCS cancers then follows a beta-binomial distribution:

@EQ

Only the primary endpoint was tested formally; other P values are descriptive and not corrected for multiplicity. For the comparison with Lung-RADS and size, the model threshold was set at the comparator's number of misses on DLCS, and the difference in benign rule-out was estimated with 2000 paired patient-level bootstrap samples [@efron]; post hoc, the threshold was also re-selected within each bootstrap sample. AUC intervals used patient-level bootstrap percentiles. For the local-data analyses, we report the mean and the 2.5th and 97.5th percentiles across draws. Analyses used Python 3.12.3 with NumPy 1.26.4, SciPy 1.17.1, scikit-learn 1.9.0, pandas 2.2.2, and PyTorch 2.11.0.

## Results

### Cohorts and discrimination

DLCS patients were older than LUNA25 patients and had a lower cancer prevalence (Table 1). The area under the receiver operating characteristic curve (AUC) was {{cauc_luna25}} for the CNN on LUNA25 (out of fold) and {{cauc_dlcs}} on DLCS; for FMCIB, it was {{fauc_luna25}} and {{fauc_dlcs}}. Both models overestimated DLCS risk (calibration intercept and slope {{ccalib_dlcs_int}} and {{ccalib_dlcs_sl}} for the CNN; {{fcalib_dlcs_int}} and {{fcalib_dlcs_sl}} for FMCIB).

### Primary endpoint

The CNN R0 threshold at α = 5% missed {{cR0_5}} DLCS cancers (P {{cR0_5p}}; beta-binomial P {{cbb_5}}; Table 2, Figure 2). The guarantee was violated. The threshold ruled out {{cR0_5ro}} of benign patients, against {{cR0_5roL}} of LUNA25 benign patients; the negative predictive value among the 722 benign and 144 cancer patients was {{npv_c722}} ({{npv_f722}} for FMCIB). At α = 2% and 10%, the CNN also exceeded the nominal level (Supplementary Table S3).

The violation persisted with 2-mm patch shifts ({{jit}} misses) and with matched ensembles (pooled threshold {{cd4A_5r2}}; fold-specific thresholds {{cd4B_5r2}}; Supplementary Table S4).

For FMCIB, R0 missed {{fR0_5}} cancers (P {{fR0_5p}}; beta-binomial P {{fbb_5}}). A violation was not shown, but the data were compatible with up to about 10% misses. It ruled out {{fR0_5ro}} of benign patients.

### Where the misses occurred

CNN misses were concentrated in small nodules (Figure 3A). The CNN missed {{csz0}} cancers under 6 mm, {{csz1}} at 6 to <8 mm, and {{csz23}} at 8 mm or larger (FMCIB: {{fsz0}}, {{fsz1}}, and {{fsz23}}). Misses were also concentrated in late and undated diagnoses (Figure 3B). For cancers diagnosed within 1 year, the CNN missed {{co_within_1y}} (P {{co_within_1yp}}). The CNN missed {{co_after_1y}} of cancers diagnosed after 1 year and {{co_undated}} of undated cancers. Under this definition, Lung-RADS 2 or lower missed {{od_lungrads_le2_within_1y}} (Table 3). Small nodules and late diagnoses overlapped: of 23 cancers with a largest nodule under 6 mm, {{txb0l}} were diagnosed after 1 year and {{txb0u}} had no date (Supplementary Table S5). Of the 24 CNN misses, {{cml2}} occurred in examinations already assigned Lung-RADS 2, {{cml3}} in Lung-RADS 3, and {{cml4}} in Lung-RADS 4. Patients with one annotated nodule were missed more often ({{cnn1}}) than patients with two or more ({{cnn2}}). Using the score of the largest nodule instead of the maximum gave {{cbig}} CNN misses and {{fbig}} FMCIB misses. CNN miss rates did not differ by sex, race, or scanner manufacturer; FMCIB missed more cancers with Lung-RADS version 1.0 ({{flrv10}}) than with version 1.1 ({{flrv11}}) (small groups; Supplementary Table S6). A size-only score put through the same R0 procedure missed {{ss_box}} cancers with box size and {{ss_auto}} with automatic size, so size measurement itself shifted between cohorts.

### Repair without local labels

Correcting CNN probabilities for the known DLCS prevalence (R1b) increased misses to {{cR1b_5}}. Prevalence estimated without labels was {{cpiem}} for the CNN and {{fpiem}} for FMCIB, against a true value of 0.09. This overestimate, which follows from the models' overestimated risk, lowered misses (R1c: {{cR1c_5}}) but also reduced benign rule-out to {{cR1c_5ro}}. R2 and R3 used different size measurements in the two cohorts, so their prespecified versions are invalid by design (Table 2); with automatic size, R2 and R3 still missed {{cR2a_5}} and {{cR3a_5}} CNN cancers.

### Repair with local labels

Probability recalibration with local patients (R1d–f) did not restore the target at any m (Figure 4). A local conformal threshold (R4) kept the mean held-out miss rate below 5% at every m, but the 97.5th percentile across draws was {{clc_600_p975}} at m = 600. By construction, at α = 5% a local conformal threshold rules out nobody until at least 19 local cancers are available (⌊α(n₁ + 1)⌋ ≥ 1); with fewer than 200 patients, it ruled out almost no patients. From m = 300 (about 27 local cancers), its mean benign rule-out was {{clc_R4_local_400ro}} to {{clc_R4_local_800ro}}, or {{clc_400_vso}} to {{clc_800_vso}} of the oracle yield of {{cOR_5ro}}. For FMCIB, the local threshold gave mean misses of 3.5% to 4.3% and benign rule-out of 16.6% to 20.5% from m = 400 to 800 (held-out subsets; the oracle was computed on all DLCS patients).

Probe retraining (R5a) did not improve on threshold-only repair (Supplementary Table S7).

### Comparison with Lung-RADS and nodule size

Lung-RADS category 2 or lower missed {{lrd}} cancers and ruled out {{lrdro}} of benign patients. A largest nodule smaller than 6 mm missed {{sz6}} and ruled out {{sz6ro}}. At the same number of misses as Lung-RADS, the CNN ruled out {{cm_lrdro}} of benign patients ({{cm_lrdd}}) and FMCIB {{fm_lrdro}} ({{fm_lrdd}}). Against the size rule, the differences were {{cm_sz6d}} (CNN) and {{fm_sz6d}} (FMCIB). The prespecified comparison therefore favoured Lung-RADS, and the CNN was no better than the size rule. When the model threshold was re-selected in each bootstrap sample, the intervals widened and included zero (CNN {{crs_lrd}}; FMCIB {{frs_lrd}}).

In a post hoc analysis of examinations with Lung-RADS 3 or higher, the CNN threshold added {{cl3m}} missed cancers and downgraded {{cl3b}} benign patients. For FMCIB, these values were {{fl3m}} and {{fl3b}}. A combined rule (Lung-RADS 2 or lower or a CNN score below R0) missed {{ccomb}} cancers. In Lung-RADS 3, the CNN missed {{clr3m}} cancers. These analyses were hypothesis-generating.

## Discussion

In this prespecified external test, a conformal rule-out threshold for nodule malignancy failed for the CNN when all labelled cancers counted, missing about three times the nominal rate. For cancers diagnosed within 1 year, the miss rate was compatible with 5%, and Lung-RADS 2 or lower missed a similar number. For FMCIB, a violation was not shown, but up to about 10% misses was compatible with the data. A guarantee that fails for one of two models cannot be assumed at a new site.

Because the threshold was set on cancer scores, the failure points to differences in case mix and outcome definition, not prevalence. Most missed cancers had a largest nodule smaller than 6 mm, and most were diagnosed after 1 year or had no date. For such cancers, the annotated nodule may not be the lesion that later became cancer. Because LUNA25 gives no diagnosis timing, the two outcome definitions cannot be fully aligned. A rule-out guarantee therefore depends on what counts as cancer.

Recalibrating probabilities to the local prevalence [@janssen; @vancalster] moved more cancers below a fixed cut-off, so a miss-rate threshold should be set on local cancer scores.

Local labels can protect the miss rate, but they reveal a low yield. With misses controlled, the models ruled out only one in six to one in five benign patients. At α = 5% and this prevalence, a site needed roughly 300 labelled patients, or about 27 cancers, before a local threshold ruled out a useful fraction, and even then the held-out miss rate exceeded 7.5% in {{clc_600_bad}} of draws (a post hoc tolerance). Collecting confirmed outcomes takes time, the same problem faced by screening audit and quality assurance [@bjr_taib].

Neither model beat Lung-RADS 2 or lower at the same number of misses. Most CNN misses were in examinations already assigned Lung-RADS 2, so they would not change standard care. The clinically relevant use is to downgrade Lung-RADS 3 or 4 examinations, where AI may add to guideline categories [@cr_duerden]; our post hoc estimates for this use need a prespecified test.

This study had limitations. First, DLCS labels are per patient, so the culprit nodule is unknown, and the maximum over nodules favoured patients with several nodules. Second, DLCS has 144 cancer patients, which limits subgroup analyses and local-data estimates. Third, both cohorts come from the USA, and only two models developed by us were tested, because no public pretrained model with out-of-fold development scores was available; LUNA25 slices (median 2.0 mm) were thicker than DLCS slices (0.625 mm). Fourth, the local-data analyses were simulations within one dataset. Fifth, nodule size was measured differently in the two cohorts, so size-based results are uncertain. Sixth, nodule type was not available (so the Brock model could not be applied), and the cohort included only patients with annotated nodules. Seventh, Lung-RADS has since been revised [@lrv2026].

## Conclusion

A rule-out threshold for lung nodule malignancy did not transfer between two screening cohorts for one of two models. The failure was concentrated in small nodules and in late or undated cancers. Sites should define the outcome and check the miss rate on local data before using such a threshold.

## Data availability

LUNA25 and DLCS are publicly available from the cited repositories. The protocol, analysis code, and lists of the included patient identifiers are publicly available in a code repository (link given on the title page to keep review anonymised). Per-patient LUNA25 scores are included; DLCS per-patient data are not redistributed under the dataset licence.

## Declaration of AI use

During the preparation of this work, the authors used Claude Opus 5.5 (Anthropic, generative AI assistant) to assist with analysis code, drafting, and language editing. After using this tool, the authors reviewed and edited all output, checked all reported numbers against the analysis outputs, and take full responsibility for the content of the article.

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

LUNA25 values refer to the earliest examination of each patient; AUCs on LUNA25 are out of fold. Automatic size is the diameter of the largest sphere inside the −400 HU mask near the nodule centre. AUC, area under the receiver operating characteristic curve; CNN, convolutional neural network; DLCS, Duke Lung Cancer Screening; FMCIB, foundation-model probe; IQR, interquartile range.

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

Misses are given as number (percentage of 144 cancer patients). The oracle threshold was set on DLCS cancers and gives the best achievable yield. Comparator rows do not depend on the model, so they are shown once. R1a (unchanged probability cut-off) is identical to R0 by construction. With all 1,469 benign patients as the denominator, R0 ruled out {{cro_all}} (CNN) and {{fro_all}} (FMCIB). CI, confidence interval; CNN, convolutional neural network; DLCS, Duke Lung Cancer Screening; FMCIB, foundation-model probe; Lung-RADS, Lung Computed Tomography Screening Reporting and Data System; PAC, probably approximately correct.

**Table 3** Missed cancer patients on DLCS under three outcome definitions, and benign rule-out (722 benign patients with at least 1 year of follow-up); post hoc for the comparators.

| Rule | All labelled cancers | Cancers with a recorded date | Cancers diagnosed within 1 year | Benign rule-out |
|---|---|---|---|---|
| CNN, R0 (α = 5%) | {{od_cnn_all}} | {{od_cnn_dated}} | {{od_cnn_within_1y}} | {{od_cnn_ben}} |
| FMCIB, R0 (α = 5%) | {{od_fmcib_all}} | {{od_fmcib_dated}} | {{od_fmcib_within_1y}} | {{od_fmcib_ben}} |
| Lung-RADS ≤2 | {{od_lungrads_le2_all}} | {{od_lungrads_le2_dated}} | {{od_lungrads_le2_within_1y}} | {{od_lungrads_le2_ben}} |
| Largest nodule <6 mm | {{od_size_lt6_all}} | {{od_size_lt6_dated}} | {{od_size_lt6_within_1y}} | {{od_size_lt6_ben}} |

Values are number/total (percentage; exact 95% confidence interval). The R0 thresholds were set on LUNA25 at α = 5% and were not changed. CNN, convolutional neural network; DLCS, Duke Lung Cancer Screening; FMCIB, foundation-model probe; Lung-RADS, Lung Computed Tomography Screening Reporting and Data System.

<!--FIGURES-->

**Figure 1** Study workflow. (1) The development cohort was LUNA25; the images are axial 32-mm views of four LUNA25 nodules (−1000 to 400 Hounsfield units). (2) Two models gave one score per patient. (3) The rule-out threshold (dashed line) was set so that 5% of LUNA25 patients with cancer scored below it. (4) The same threshold was applied to DLCS, and cancer patients below it were counted as missed (hatched bars). The histograms show the actual CNN scores of the cancer patients in each cohort. CNN, convolutional neural network; DLCS, Duke Lung Cancer Screening; FMCIB, foundation-model probe; Lung-RADS, Lung Computed Tomography Screening Reporting and Data System; NLST, National Lung Screening Trial.

Alt text: Flow diagram with four numbered panels: example CT images of nodules from the development cohort, the two models, a histogram of development cancer scores with the threshold, and a histogram of external cancer scores with more patients below the same threshold. Two boxes below list the repair strategies and the evaluation.

**Figure 2** Miss rate on the external test set (DLCS) for each rule-out procedure at a nominal miss rate of 5% (dashed line). The two comparators (diamonds) were not calibrated to 5%. R2 and R3 used different size measurements in the two cohorts and are invalid by design. Points are estimates; bars are exact 95% confidence intervals. CNN, convolutional neural network; FMCIB, foundation-model probe.

Alt text: Forest plot of miss rates with 95% confidence intervals for each rule-out procedure and both models; the primary network threshold lies well above the 5% target line, the foundation-model threshold close to it.

**Figure 3** Missed cancer patients for the primary threshold (R0, α = 5%) by largest nodule size (A) and by time from scan to diagnosis (B). Labels give missed/cancer patients. The dashed line marks 5%. CNN, convolutional neural network; FMCIB, foundation-model probe.

Alt text: Two bar charts. Panel A shows that most missed cancers had a largest nodule under 6 mm; panel B shows higher miss rates for cancers diagnosed after 1 year or without a date.

**Figure 4** Local recalibration for the CNN (FMCIB summary values are given in the Results). Mean held-out miss rate (A) and benign rule-out (B) across 1000 random draws of m labelled DLCS patients. The shaded band shows the 2.5th–97.5th percentiles for the local conformal threshold (R4). Dashed line, 5% target; dotted line, oracle yield. CNN, convolutional neural network; DLCS, Duke Lung Cancer Screening; FMCIB, foundation-model probe.

Alt text: Two line charts against the number of local labelled patients. Panel A shows that only the local conformal threshold keeps the mean miss rate below 5%; panel B shows that its benign rule-out stays low until about 300 patients.

<!--REFERENCES-->
