# Do rule-out thresholds for artificial intelligence lung nodule scores transfer between screening populations? A prespecified external test

Quang-Tuyen Lai^a^, Thanh-Nghia Nguyen^a,*^

^a^ Faculty of Electrical and Electronics Engineering, Ho Chi Minh City University of Technology and Engineering, 1 Vo Van Ngan Street, Thu Duc, Ho Chi Minh City 700000, Vietnam

Corresponding author: Thanh-Nghia Nguyen, nghiant@hcmute.edu.vn

## Abstract

AIM: To test whether an artificial intelligence (AI) rule-out threshold for lung nodule malignancy, set to miss at most 5% of cancers in one screening population, keeps this miss rate in another population, and how much local data are needed to repair it.

MATERIALS AND METHODS: The protocol was frozen before external analysis. Two frozen models, a three-dimensional convolutional neural network (CNN) and a foundation-model probe, were developed on LUNA25 (National Lung Screening Trial; {{nL}} patients, {{cL}} cancers). Patient-level thresholds were set with conformal prediction and tested on the Duke Lung Cancer Screening dataset ({{nD}} patients, {{cD}} cancers). Repair strategies with and without local labels were compared with Lung-RADS category 2 or lower.

RESULTS: The CNN threshold missed {{cR0_5}} cancers, above the 5% target (P {{cR0_5p}}). The foundation-model threshold missed {{fR0_5}} (not significantly above 5%). CNN misses were concentrated in nodules smaller than 6 mm ({{csz0}}) and in cancers diagnosed later than 1 year; for cancers diagnosed within 1 year, it missed {{csens_one_year_cancers}}. Prevalence correction of predicted probabilities increased misses. Local recalibration restored the target only with 400–600 labelled patients, and head retraining added nothing. At the same miss count, both models ruled out fewer benign patients than Lung-RADS 2 or lower (CNN {{cm_lrdd}}).

CONCLUSION: A rule-out threshold from one screening population did not reliably transfer to another. Sites should verify the miss rate locally before use.

Keywords: Lung neoplasms; Mass screening; Artificial intelligence; Calibration; Validation study

## Introduction

Low-dose computed tomography (CT) screening reduces lung cancer mortality [@nlst; @nelson]. Most screen-detected nodules are benign, so follow-up imaging and work-up form a large part of screening cost and harm [@lungrads; @baldwin]. Malignancy risk models such as the Brock model help to sort nodules [@brock; @cr_chen]. Deep learning models now reach similar or better discrimination [@ardila; @venk21; @baldwin; @cr_ather].

One attractive use of these models is rule-out. A low score would let a benign nodule return to routine screening. For this use, discrimination is not enough. The operator must know the miss rate, that is, the fraction of cancers that fall below the threshold. A threshold is usually set on development data and then applied unchanged at a new site. Clinical AI tools often behave differently at new sites [@finlayson; @cr_shelmerdine; @cr_hare]. Screening programmes differ in prevalence, nodule size mix, scanners, and the time between scan and diagnosis.

Conformal prediction can set a threshold with a finite-sample miss-rate guarantee [@angelopoulos; @vovk]. The guarantee holds only when the new patients are exchangeable with the calibration patients. A miss-rate threshold set on cancer patients only is, in theory, unaffected by a change in prevalence. A threshold on a calibrated probability is not. Under pure prevalence shift, these two kinds of rule should therefore behave differently. We found no study that tested a rule-out miss-rate guarantee for nodule malignancy across screening populations, or the local budget needed to repair it.

The aim of this study was to test whether a conformal rule-out threshold set on one screening population keeps its nominal miss rate in another. Secondary aims were to compare repair strategies with and without local labels, to estimate the number of local labelled patients needed, and to compare the benign yield with Lung-RADS.

## Materials and methods

### Study design and protocol

This retrospective study used two public de-identified datasets. The protocol, hypotheses, endpoints, and analysis code were frozen on 4 December 2026, before any external-testing result was computed. One amendment, made before analysis, added head retraining (below). Reporting follows TRIPOD+AI and CLAIM [@tripodai; @claim].

### Data

The development set was the LUNA25 public development set [@luna25img; @luna25ann]. It contains {{nL}} National Lung Screening Trial (NLST) participants with annotated nodules; {{cL}} ({{pL}}) had at least one malignant nodule. One examination per patient was used. The external test set was the Duke Lung Cancer Screening (DLCS) dataset [@dlcs; @dlcsds]. It contains {{nD}} patients with annotated nodules on one screening CT each; {{cD}} ({{pD}}) are labelled as having cancer. The DLCS label is given per patient, and the culprit nodule is not identified. The released benchmark split was not used. Table 1 compares the two cohorts.

### Models

Both models were frozen before this study; no model was trained on DLCS data for the primary analysis. The primary model was a three-dimensional convolutional neural network (CNN) trained on LUNA25 nodule patches. Out-of-fold LUNA25 scores came from patient-level five-fold cross-validation with three random seeds (mean score). DLCS scores were the mean of the 15 fold-and-seed checkpoints. The secondary model was a logistic probe on frozen features from a public CT foundation model (FMCIB) [@fmcib], with nested out-of-fold LUNA25 scores. The patient score was the maximum score over the patient's annotated nodules. A patient was ruled out when the patient score was below the threshold.

### Rule-out procedures

The nominal miss rate α was 5% (primary), with 2% and 10% as secondary levels.

- R0 (primary, no DLCS data): class-conditional split conformal threshold. The threshold was the k-th smallest LUNA25 cancer score, with k = ⌊α(n₁ + 1)⌋ and n₁ the number of LUNA25 cancer patients [@angelopoulos]. R0-PAC used a Learn-then-Test bound with δ = 0.10.
- R1 (probability threshold): the probability cut-off that missed α of LUNA25 cancers, applied to DLCS (a) unchanged, (b) after logit correction with the known DLCS prevalence, (c) after correction with prevalence estimated without labels by expectation–maximization [@saerens], or after (d) intercept, (e) intercept-and-slope, or (f) Platt recalibration on m local labelled patients [@janssen; @vancalster].
- R2 (no DLCS labels): separate conformal thresholds for four size bands of the largest nodule (<6, 6 to <8, 8 to <15, and ≥15 mm).
- R3 (no DLCS labels, exploratory): covariate-weighted conformal threshold, with weights from a domain classifier on age, sex, and nodule size.
- R4 (m local labelled patients): conformal threshold from the m DLCS patients only (R4-local), with a Learn-then-Test bound, or from pooled LUNA25 and DLCS patients.
- R5a (m local labelled patients, FMCIB only): the logistic head was refitted on LUNA25 plus the m DLCS patients (DLCS weight 1 or 5), or on the m patients with a penalty towards the LUNA25 weights. Half of the m patients fitted the head and half set the conformal threshold. R4 with the same half-split served as the paired control.

For R1d–f, R4, and R5a, m was 50, 100, 200, 300, 400, 600, or 800. Patients were drawn at random without stratification, as a site collecting consecutive cases would do. Each m was drawn 1000 times, and each threshold was tested on the remaining DLCS patients. An oracle threshold set directly on DLCS cancers gave the best achievable benign yield.

### Comparators and endpoints

The comparators were Lung-RADS category 2 or lower [@lungrads] and a largest nodule smaller than 6 mm. The primary endpoint was the realized patient-level miss rate of R0 on DLCS for the CNN at α = 5%. The secondary endpoint was the benign rule-out fraction among the {{bD}} benign patients with at least 1 year of follow-up. Prespecified sensitivity analyses used cancers diagnosed within 1 year ({{c1y}} patients) and cancers with a recorded diagnosis date.

### Statistical analysis

Miss rates are given with exact Clopper–Pearson 95% confidence intervals (CIs) [@clopper]. The guarantee was judged violated if a one-sided exact binomial test of a miss rate of 5% or lower gave P < .05. For the comparison with Lung-RADS and size, the model threshold was set to give the same number of misses as the comparator. The difference in benign rule-out was tested with 2000 paired patient-level bootstrap samples [@efron]. For the local-data analyses, we report the mean held-out miss rate and benign rule-out across the 1000 draws, and the fraction of draws with a miss rate of 7.5% or lower. Analyses used Python 3 with NumPy, SciPy, and scikit-learn.

## Results

### Cohorts and discrimination

DLCS patients were older than LUNA25 patients and had a lower cancer prevalence (Table 1). The CNN had an area under the receiver operating characteristic curve (AUC) of {{aucL_cnn}} on LUNA25 (out of fold) and {{aucD_cnn}} on DLCS. The FMCIB probe had an AUC of {{aucL_fm}} and {{aucD_fm}}, respectively.

### Primary endpoint

The CNN R0 threshold at α = 5% missed {{cR0_5}} DLCS cancers (P {{cR0_5p}}; Table 2, Fig 1). The guarantee was therefore violated. It ruled out {{cR0_5ro}} of benign patients, against {{cR0_5roL}} of LUNA25 benign patients. At α = 2% and 10%, the CNN missed {{cR0_2s}} (P = {{cR0_2pa}}) and {{cR0_10s}} (P {{cR0_10pa}}) cancers, each tested against its own nominal level. For the FMCIB R0 threshold, the miss rate at α = 5% was {{fR0_5}} (P = {{fR0_5p}}), so a violation was not shown, although the interval does not exclude a miss rate near 10%. It ruled out {{fR0_5ro}} of benign patients. At α = 10%, it missed {{fR0_10s}} cancers (P = {{fR0_10pa}}). The R0-PAC threshold reduced the CNN misses only to {{cPAC_5}}.

### Where the misses occurred

CNN misses were concentrated in small nodules (Fig 2). The CNN missed {{csz0}} cancer patients whose largest nodule was smaller than 6 mm, {{csz1}} at 6 to <8 mm, and {{csz23}} at 8 mm or larger. For FMCIB, the corresponding counts were {{fsz0}}, {{fsz1}}, and {{fsz23}}. When the outcome was limited to cancers diagnosed within 1 year of the scan, the CNN missed {{csens_one_year_cancers}}, and FMCIB missed {{fsens_one_year_cancers}}. Among cancers with a recorded diagnosis date, the CNN missed {{csens_excl_no_timing}}. Miss rates did not differ notably by sex, race, or scanner manufacturer (Supplementary Table S1), but these subgroups were small.

### Repair without local labels

Correcting the CNN probabilities for the known DLCS prevalence (R1b) increased misses to {{cR1b_5}}, because lower predicted probabilities placed more cancers below the fixed cut-off. Label-free prevalence estimation (R1c) did not recover the true prevalence. It pushed probabilities upwards, which lowered misses to {{cR1c_5}} but also cut benign rule-out to {{cR1c_5ro}}. Size-band thresholds (R2) gave {{cR2_5}} CNN misses and {{fR2_5}} FMCIB misses. Covariate weighting (R3) gave {{cR3_5}} and {{fR3_5}} misses (Table 2).

### Repair with local labels

Recalibration of the probability (R1d–f) with local patients did not restore the target at any m. With 600 local patients, the mean CNN miss rate was {{clc_R1d_600}} for R1d, {{clc_R1e_600}} for R1e, and {{clc_R1f_600}} for R1f (Fig 3). A local conformal threshold (R4-local) gave a mean miss rate of {{clc_R4_local_400}} with 400 patients and {{clc_R4_local_600}} with 600 patients. Its benign rule-out was {{clc_R4_local_600ro}} at m = 600, below the oracle value of {{cOR_5ro}}. The miss rate stayed at 7.5% or below in {{clc_R4_local_600ok}} of draws. For FMCIB, R4-local reached {{flc_R4_local_600}} misses with {{flc_R4_local_600ro}} rule-out at m = 600.

Head retraining (R5a) did not improve on threshold-only repair at the same budget. At m = 600, the mean miss rate and benign rule-out were {{r5_R5a_pool1_600}} and {{r5_R5a_pool1_600ro}} for the pooled head, {{r5_R5a_warm_600}} and {{r5_R5a_warm_600ro}} for the penalized head, and {{r5_R4_half_source_600}} and {{r5_R4_half_source_600ro}} for the paired threshold-only control. Below m = 300, all half-split procedures ruled out almost no patients.

### Comparison with Lung-RADS and nodule size

Lung-RADS category 2 or lower missed {{lrd}} cancers and ruled out {{lrdro}} of benign patients. A largest nodule smaller than 6 mm missed {{sz6}} and ruled out {{sz6ro}}. At the same number of misses as Lung-RADS, the CNN ruled out {{cm_lrdro}} of benign patients ({{cm_lrdd}}), and FMCIB ruled out {{fm_lrdro}} ({{fm_lrdd}}). Against the size rule, the differences were {{cm_sz6d}} for the CNN and {{fm_sz6d}} for FMCIB.

## Discussion

In this prespecified external test, a conformal rule-out threshold for nodule malignancy did not reliably keep its miss rate in a new screening population. The CNN threshold missed about three times the nominal rate. For the FMCIB threshold, a violation was not shown at any level, but the confidence intervals were wide. A guarantee that fails for one of two models cannot be assumed at a new site.

The pattern of misses points to a change in case mix, not only in prevalence. A miss-rate threshold set on cancer patients does not depend on prevalence. The CNN still failed, so the cancers themselves differed. Most missed cancers had a largest nodule smaller than 6 mm, and many were diagnosed more than 1 year after the scan. For such cancers, the annotated nodule may not be the lesion that later became cancer. For cancers diagnosed within 1 year, the CNN miss rate was close to 5%. The meaning of "cancer" in the label therefore changes what a rule-out guarantee means. Sites should define the target outcome before they check a threshold.

The prevalence result has a direct practical lesson. Recalibrating predicted probabilities to the local prevalence is a common step [@janssen; @vancalster]. Here, it made a probability cut-off miss more cancers. The cut-off was fixed on the miss rate, while recalibration moved scores downwards. Recalibration and threshold setting must target the same quantity. If the goal is a miss rate, the threshold should be set on local cancer scores, not on a recalibrated probability.

Local data did help, but only with many patients. A site with a cancer prevalence near 9% needs about 400–600 labelled patients to obtain enough cancers for a stable threshold. Even then, about one draw in seven exceeded a 7.5% miss rate, and the benign yield was low. Head retraining did not reduce this budget. The limiting factor was the small number of local cancers, not the model weights.

Neither model beat Lung-RADS as a rule-out rule at the same number of misses. This agrees with reports that AI adds most when combined with existing categories rather than when used alone [@cr_duerden; @cr_tolliday]. Our results do not show that AI rule-out is unsafe in general. They show that a threshold must be verified at each site.

This study has limitations. First, DLCS labels are per patient, so the culprit nodule is unknown, and the patient score used the maximum over nodules. Second, DLCS has 144 cancer patients, which limits subgroup analyses and the precision of local-data estimates. Third, the CNN scores on DLCS averaged 15 checkpoints, whereas the LUNA25 out-of-fold scores averaged three. Fourth, both datasets come from the USA, and only two models were tested. Fifth, the local-data analyses were simulations within one dataset, not a prospective deployment.

In conclusion, an AI rule-out threshold for lung nodules did not reliably transfer between screening populations. The failure was concentrated in small nodules and late cancers. Prevalence correction of probabilities made it worse, and local repair needed several hundred labelled patients. Sites should verify the miss rate on local data before using such a threshold.

## Declaration of competing interests

The authors declare no competing interests.

## Funding

This research did not receive any specific grant from funding agencies in the public, commercial, or not-for-profit sectors.

## Ethics statement

This study used only publicly available, de-identified data. Ethical approval and informed consent were therefore not required.

## Data availability

LUNA25 and DLCS are publicly available from the cited repositories. Analysis code is available from the corresponding author on reasonable request.

## CRediT authorship contribution statement

Quang-Tuyen Lai: Conceptualization, Methodology, Software, Formal analysis, Writing – original draft. Thanh-Nghia Nguyen: Supervision, Methodology, Writing – review and editing.

## Declaration of generative AI and AI-assisted technologies in the manuscript preparation process

During the preparation of this work the authors used Claude (Anthropic) to assist with analysis code, drafting, and language editing. After using this tool, the authors reviewed and edited the content as needed and take full responsibility for the content of the published article.

<!--TABLES-->

**Table 1** Cohort characteristics.

| Characteristic | LUNA25 (development) | DLCS (external test) |
|---|---|---|
| Patients | {{nL}} | {{nD}} |
| Cancer patients | {{cL}} ({{pL}}) | {{cD}} ({{pD}}) |
| Age, median (IQR), years | 62 (58–67) | 67 (62–72) |
| Female | 42.9% | 49.8% |
| Largest nodule diameter, median, mm | 5.7 | 5.8 |
| More than one annotated nodule | – | 35.6% |
| CNN AUC | {{aucL_cnn}} (out of fold) | {{aucD_cnn}} |
| FMCIB AUC | {{aucL_fm}} (out of fold) | {{aucD_fm}} |

AUC, area under the receiver operating characteristic curve; CNN, convolutional neural network; DLCS, Duke Lung Cancer Screening; FMCIB, foundation model for cancer imaging biomarkers; IQR, interquartile range.

**Table 2** Miss rate and benign rule-out on DLCS at a nominal miss rate of 5% (144 cancer patients; 722 benign patients with at least 1 year of follow-up).

| Procedure | DLCS labels used | CNN misses | CNN benign rule-out | FMCIB misses | FMCIB benign rule-out |
|---|---|---|---|---|---|
| R0, conformal threshold (primary) | None | {{cR0_5s}} | {{cR0_5ro}} | {{fR0_5s}} | {{fR0_5ro}} |
| R0-PAC, Learn-then-Test | None | {{cPAC_5}} | {{cPAC_5ro}} | {{fPAC_5}} | {{fPAC_5ro}} |
| R1b, known-prevalence correction | Prevalence only | {{cR1b_5}} | {{cR1b_5ro}} | {{fR1b_5}} | {{fR1b_5ro}} |
| R1c, estimated-prevalence correction | None | {{cR1c_5}} | {{cR1c_5ro}} | {{fR1c_5}} | {{fR1c_5ro}} |
| R2, size-band thresholds | None | {{cR2_5}} | {{cR2_5ro}} | {{fR2_5}} | {{fR2_5ro}} |
| R3, covariate-weighted threshold | None | {{cR3_5}} | {{cR3_5ro}} | {{fR3_5}} | {{fR3_5ro}} |
| Oracle threshold | All | {{cOR_5}} | {{cOR_5ro}} | {{fOR_5}} | {{fOR_5ro}} |
| Lung-RADS ≤2 | – | 24 (16.7%) | {{lrdro}} | 24 (16.7%) | {{lrdro}} |
| Largest nodule <6 mm | – | 23 (16.0%) | {{sz6ro}} | 23 (16.0%) | {{sz6ro}} |

Misses are given as number (percentage of 144 cancer patients). The oracle threshold was set on DLCS cancers and gives the best achievable yield. R1a (unchanged probability cut-off) is identical to R0 by construction.

<!--FIGURES-->

**Fig 1** Realized miss rate on the external test set (DLCS) for each rule-out procedure at a nominal miss rate of 5% (dashed line). Points are estimates; bars are exact 95% confidence intervals. CNN, convolutional neural network; FMCIB, foundation-model probe.

**Fig 2** Missed cancer patients by largest-nodule size band (a) and by time from scan to diagnosis (b) for the primary threshold (R0, α = 5%).

**Fig 3** Local recalibration learning curves. Mean held-out miss rate (a) and benign rule-out (b) across 1000 random draws of m labelled DLCS patients, for the CNN. The dashed line marks the 5% target.

<!--REFERENCES-->
