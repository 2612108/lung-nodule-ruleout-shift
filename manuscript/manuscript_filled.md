# Transfer of artificial intelligence rule-out thresholds for lung nodules between two screening cohorts: a prespecified external test

Quang-Tuyen Lai^a^, Thanh-Nghia Nguyen^a,*^

^a^ Faculty of Electrical and Electronics Engineering, Ho Chi Minh City University of Technology and Engineering, 1 Vo Van Ngan Street, Thu Duc, Ho Chi Minh City 700000, Vietnam

Corresponding author: Thanh-Nghia Nguyen, nghiant@hcmute.edu.vn

## Abstract

**Objectives:** To test whether an artificial intelligence rule-out threshold for lung nodules, set to miss at most 5% of cancers, keeps this miss rate in a second screening cohort.

**Methods:** In a prespecified study, a convolutional neural network and a foundation-model probe were developed on the LUNA25 subset of the National Lung Screening Trial (2,120 patients, 333 with cancer). Patient-level conformal thresholds were tested on the Duke Lung Cancer Screening dataset (1,613 patients, 144 with cancer). Repair strategies and Lung Computed Tomography Screening Reporting and Data System category 2 or lower were compared under three outcome definitions.

**Results:** The network threshold missed 24/144 (16.7%; 95% confidence interval 11.0–23.8%) cancers (P < .001), and 15–33 (10.4–22.9%) with matched ensembles. The foundation-model threshold missed 8/144 (5.6%; 95% confidence interval 2.4–10.7%), or 14 (9.7%) with the largest-nodule score. The network missed 18/23 cancers under 6 mm. For cancers diagnosed within 1 year, it missed 5/94 (5.3%; 95% confidence interval 1.7–12.0%), against 4/94 for category 2 or lower. A local threshold kept mean misses near 5% but ruled out few benign patients; neither model beat category 2 or lower.

**Conclusions:** For one of two models, the miss-rate guarantee failed for all labelled cancers but not clearly for cancers diagnosed within 1 year. Sites should fix the outcome and check the miss rate locally.

**Advances in knowledge:** Whether a conformal rule-out guarantee for lung nodules transfers between screening cohorts depends on the outcome definition; misses concentrate in small nodules and in late or undated cancers.

Keywords: Lung neoplasms; Mass screening; Artificial intelligence; Calibration; Validation study; Tomography, X-ray computed

## Introduction

Low-dose computed tomography (CT) screening reduces lung cancer mortality [1,2], but implementation in practice is complex [3]. Most screen-detected nodules are benign, so follow-up imaging forms a large part of screening cost and harm [4,5]. Malignancy risk models such as the Brock model help to sort nodules [6,7]. Deep learning models reach similar or better discrimination [8–11].

One proposed use of these models is rule-out: a low score would return a nodule to routine screening. The operator must know the miss rate, the fraction of cancers that fall below the threshold. A threshold is usually set on development data and applied unchanged at a new site. Yet clinical artificial intelligence (AI) tools often behave differently at new sites and in new populations [12–14]. Screening cohorts differ in prevalence, nodule size, scanners, and the time from scan to diagnosis.

External tests of fixed AI operating points for nodules exist [10]. Conformal prediction can instead set a threshold with a finite-sample miss-rate guarantee [15,16]. The guarantee holds only when new patients are exchangeable with the calibration patients; extensions for shifted data need extra assumptions [17]. Size-conditional conformal sets have recently been applied to nodule malignancy [18]. A threshold set on the scores of cancer patients does not depend on prevalence, whereas a threshold on a calibrated probability does. In a search of PubMed, Europe PMC, and OpenAlex on 2 December 2026, we found no study that tested a rule-out guarantee for nodule malignancy across screening cohorts.

The aim of this study was to test whether a conformal rule-out threshold set on one screening cohort keeps its nominal miss rate in another (Figure 1). Secondary aims were to compare repair strategies with and without local labels and to compare the benign yield with the Lung Computed Tomography Screening Reporting and Data System (Lung-RADS).

## Methods

### Study design and protocol

This retrospective study used two public de-identified datasets, collected under the approvals described in their original publications [19,20]; further ethics approval and consent were therefore not required, and the analysis followed the principles of the Declaration of Helsinki. The protocol, hypotheses, endpoints, and analysis code were frozen internally on 4 December 2026, before any rule-out result was computed (version-control commit; not a public registration). The same frozen models had been scored on DLCS in an earlier study of discrimination; thresholds and miss rates had not been examined. One amendment, made before analysis, added head retraining. Analyses added after an internal review are marked post hoc (Supplementary Table S1). Reporting follows STARD 2015, TRIPOD+AI, and CLAIM [21–23] (Supplementary Table S2). Claude Opus 5.5 (Anthropic) assisted with analysis code, drafting, and language editing (Declaration of AI use).

### Data

The development set was the LUNA25 public development set [19,24]: 2,120 National Lung Screening Trial (NLST) participants with annotated nodules, of whom 333 (15.7%) had at least one nodule labelled malignant at their earliest examination, which we used. The external test set was the Duke Lung Cancer Screening (DLCS) dataset [20,25]: 1,613 patients with annotated nodules on one screening CT each. Of these, 144 (8.9%) are labelled as having cancer: 94 diagnosed within 1 year of the scan, 24 after 1 year, and 26 without a recorded date. The label is given per patient; the culprit nodule is not identified. Of the 1,469 benign patients, 722 had at least 1 year of follow-up. The released Lung-RADS category (version 1.0 for 514 and version 1.1 for 1,099 patients) [26] was assigned at screening. Nodule size was the largest diameter of the DLCS annotation box, as prespecified. LUNA25 has no boxes, so its size came from an automatic measurement (the largest sphere inside the −400 Hounsfield units (HU) mask within 5 mm of the nodule centre); post hoc, we applied the same measurement to DLCS.

### Models

Both models were developed on LUNA25 only. The primary model was a residual three-dimensional convolutional neural network (CNN; about 0.21 million parameters). Its input was a 32-mm cube centred on the nodule, resampled to 1-mm voxels and windowed from −1000 to 400 HU. It was trained with patient-level five-fold cross-validation and three random seeds (training details in the Supplementary material). Checkpoints were chosen on an inner 15% validation split. The out-of-fold LUNA25 score was the mean of the three seeds; the DLCS score was the mean of all 15 checkpoints. The secondary model was a logistic probe on frozen features from a public CT foundation model for cancer imaging biomarkers (FMCIB), pretrained on DeepLesion rather than NLST or DLCS data [27], with regularisation chosen by nested cross-validation. The patient score was the maximum over the patient's annotated nodules.

### Rule-out procedures

The nominal miss rate α was 5% (primary), with 2% and 10% as secondary levels. A patient was ruled out when the patient score was below the threshold. For the conformal procedures, let *s*~(1)~ ≤ … ≤ *s*~(n₁)~ be the sorted scores of the *n*₁ LUNA25 patients with cancer. The threshold and its guarantee were

@EQ

where *s* is the score of a new patient with cancer and Pr~cancer~ is the probability among patients with cancer.

- R0 (primary, no DLCS data): class-conditional split conformal threshold, Equation (1), with n₁ = 333. R0-PAC (probably approximately correct) used a Learn-then-Test bound [28] that holds with probability 0.90.
- R1 (probability threshold): the probability cut-off that missed α of LUNA25 cancers, applied to DLCS (a) unchanged, (b) after logit correction with the known DLCS prevalence, or (c) with prevalence estimated by expectation–maximisation [29]. Variants (d–f) used intercept, intercept-and-slope, or Platt recalibration on m local patients [30,31].
- R2 (no DLCS labels): separate conformal thresholds for four bands of largest nodule size (<6, 6 to <8, 8 to <15, and ≥15 mm).
- R3 (no DLCS labels, exploratory): covariate-weighted conformal threshold [17], with weights from a logistic domain classifier on age, sex, and log nodule size.
- R4 (m local labelled patients): conformal threshold from the m DLCS patients only, or from pooled LUNA25 and DLCS patients.
- R5a (m local labelled patients, FMCIB only): the probe was refitted on LUNA25 plus the m DLCS patients, or on the m patients with a penalty towards the LUNA25 weights. Half of the m patients fitted the probe and half set the threshold; R4 with the same split was the paired control.

For R1b and R1c, the LUNA25 probability *p* of a DLCS patient was corrected for the change in prevalence [29]:

@EQ

where π~L~ is the LUNA25 prevalence and π~D~ the DLCS prevalence, known in R1b and estimated in R1c. The R1 cut-off was then applied to *p̃*.

For R1d–f, R4, and R5a, m was 50, 100, 200, 300, 400, 600, or 800 patients drawn at random without stratification. Each m was drawn 1000 times, and each threshold was tested on the remaining DLCS patients. An oracle threshold set directly on DLCS cancers gave the best achievable benign yield.

### Comparators and endpoints

The comparators were the released Lung-RADS category 2 or lower [26] and a largest nodule smaller than 6 mm. The primary endpoint was the miss rate of R0 for the CNN at α = 5% on DLCS. The secondary endpoint was the benign rule-out fraction among the 722 benign patients with at least 1 year of follow-up. For a threshold *t*, with the set *P* of *n*~P~ DLCS patients with cancer and the set *B* of *n*~B~ benign patients, the two endpoints were

@EQ

where 𝟙(·) is 1 when its argument is true and 0 otherwise. The miss rate equals 1 − sensitivity and the benign rule-out fraction equals specificity of the rule-out test. Prespecified sensitivity analyses used cancers diagnosed within 1 year and cancers with a recorded date, and all 1,469 benign patients; post hoc, the comparators were evaluated under the same three outcome definitions. A prespecified ensemble-matching analysis re-scored DLCS with the three seeds of each fold separately, applying either the pooled threshold or a threshold from that fold's LUNA25 cancers only.

### Statistical analysis

Miss rates are given with exact Clopper–Pearson 95% confidence intervals (CIs) [32]. The guarantee was judged violated if a one-sided exact binomial test against the nominal level gave P < .05. This prespecified test treats the threshold as fixed. The sample size was set by the public datasets; with 144 DLCS cancers, the test had 92% power to detect a true miss rate of 12.5% (post hoc calculation). Post hoc, we added a test that allows for calibration uncertainty. Under exchangeability, the miss probability of the threshold in Equation (1) follows a beta distribution. The number of misses *K* among the *n*~P~ DLCS cancers then follows a beta-binomial distribution:

@EQ

Only the primary endpoint was tested formally; other P values are descriptive and not corrected for multiplicity. For the comparison with Lung-RADS and size, the model threshold was set at the comparator's number of misses on DLCS, and the difference in benign rule-out was estimated with 2000 paired patient-level bootstrap samples [33]; post hoc, the threshold was also re-selected within each bootstrap sample. AUC intervals used patient-level bootstrap percentiles. For the local-data analyses, we report the mean and the 2.5th and 97.5th percentiles across draws. Analyses used Python 3.12.3 with NumPy 1.26.4, SciPy 1.17.1, scikit-learn 1.9.0, pandas 2.2.2, and PyTorch 2.11.0.

## Results

### Cohorts and discrimination

DLCS patients were older than LUNA25 patients and had a lower cancer prevalence (Table 1). The area under the receiver operating characteristic curve (AUC) was 0.82 (0.80–0.85) for the CNN on LUNA25 (out of fold) and 0.79 (0.74–0.83) on DLCS; for FMCIB, it was 0.78 (0.75–0.81) and 0.79 (0.74–0.83). Both models overestimated DLCS risk (calibration intercept and slope −2.14 and 0.57 for the CNN; −2.04 and 0.83 for FMCIB).

### Primary endpoint

The CNN R0 threshold at α = 5% missed 24/144 (16.7%; 95% CI: 11.0–23.8%) DLCS cancers (P < .001; beta-binomial P < .001; Table 2, Figure 2). The guarantee was violated. The threshold ruled out 49.7% of benign patients, against 39.2% of LUNA25 benign patients; the negative predictive value among the 722 benign and 144 cancer patients was 93.7% (90.8–95.9%) (95.9% (92.1–98.2%) for FMCIB). At α = 2% and 10%, the CNN also exceeded the nominal level (Supplementary Table S3).

The violation persisted with 2-mm patch shifts (23–24 misses) and with matched ensembles (pooled threshold 21–29 (14.6–20.1%); fold-specific thresholds 15–33 (10.4–22.9%); Supplementary Table S4).

For FMCIB, R0 missed 8/144 (5.6%; 95% CI: 2.4–10.7%) cancers (P = .43; beta-binomial P = .39). A violation was not shown, but the data were compatible with up to about 10% misses. It ruled out 25.9% of benign patients.

### Where the misses occurred

CNN misses were concentrated in small nodules (Figure 3A). The CNN missed 18/23 cancers under 6 mm, 5/19 at 6 to <8 mm, and 1/102 at 8 mm or larger (FMCIB: 6/23, 0/19, and 2/102). Misses were also concentrated in late and undated diagnoses (Figure 3B). For cancers diagnosed within 1 year, the CNN missed 5/94 (5.3%; 95% CI: 1.7–12.0%) (P = .51). The CNN missed 8/24 (33.3%; 95% CI: 15.6–55.3%) of cancers diagnosed after 1 year and 11/26 (42.3%; 95% CI: 23.4–63.1%) of undated cancers. Under this definition, Lung-RADS 2 or lower missed 4/94 (4.3%; 1.2–10.5%) (Table 3). Small nodules and late diagnoses overlapped: of 23 cancers with a largest nodule under 6 mm, 11 were diagnosed after 1 year and 7 had no date (Supplementary Table S5). Of the 24 CNN misses, 15 occurred in examinations already assigned Lung-RADS 2, 6 in Lung-RADS 3, and 3 in Lung-RADS 4. Patients with one annotated nodule were missed more often (17/70) than patients with two or more (7/74). Using the score of the largest nodule instead of the maximum gave 25 (17.4%) CNN misses and 14 (9.7%) FMCIB misses. CNN miss rates did not differ by sex, race, or scanner manufacturer; FMCIB missed more cancers with Lung-RADS version 1.0 (7/77 (9.1%)) than with version 1.1 (1/67 (1.5%)) (small groups; Supplementary Table S6). A size-only score put through the same R0 procedure missed 0 cancers with box size and 19 with automatic size, so size measurement itself shifted between cohorts.

### Repair without local labels

Correcting CNN probabilities for the known DLCS prevalence (R1b) increased misses to 29 (20.1%). Prevalence estimated without labels was 0.45 for the CNN and 0.87 for FMCIB, against a true value of 0.09. This overestimate, which follows from the models' overestimated risk, lowered misses (R1c: 7 (4.9%)) but also reduced benign rule-out to 21.2%. R2 and R3 used different size measurements in the two cohorts, so their prespecified versions are invalid by design (Table 2); with automatic size, R2 and R3 still missed 20 (13.9%) and 23 (16.0%) CNN cancers.

### Repair with local labels

Probability recalibration with local patients (R1d–f) did not restore the target at any m (Figure 4). A local conformal threshold (R4) kept the mean held-out miss rate below 5% at every m, but the 97.5th percentile across draws was 11.8% at m = 600. By construction, at α = 5% a local conformal threshold rules out nobody until at least 19 local cancers are available (⌊α(n₁ + 1)⌋ ≥ 1); with fewer than 200 patients, it ruled out almost no patients. From m = 300 (about 27 local cancers), its mean benign rule-out was 12.1% to 14.4%, or 72% to 86% of the oracle yield of 16.8%. For FMCIB, the local threshold gave mean misses of 3.5% to 4.3% and benign rule-out of 16.6% to 20.5% from m = 400 to 800 (held-out subsets; the oracle was computed on all DLCS patients).

Probe retraining (R5a) did not improve on threshold-only repair (Supplementary Table S7).

### Comparison with Lung-RADS and nodule size

Lung-RADS category 2 or lower missed 24/144 (16.7%; 95% CI: 11.0–23.8%) cancers and ruled out 56.2% of benign patients. A largest nodule smaller than 6 mm missed 23/144 (16.0%; 95% CI: 10.4–23.0%) and ruled out 51.8%. At the same number of misses as Lung-RADS, the CNN ruled out 51.5% of benign patients (−4.7 percentage points (95% CI: −8.2 to −1.2)) and FMCIB 49.0% (−7.2 percentage points (95% CI: −11.1 to −3.4)). Against the size rule, the differences were −2.5 percentage points (95% CI: −5.6 to +0.7) (CNN) and −3.5 percentage points (95% CI: −7.4 to +0.3) (FMCIB). The prespecified comparison therefore favoured Lung-RADS, and the CNN was no better than the size rule. When the model threshold was re-selected in each bootstrap sample, the intervals widened and included zero (CNN −4.7 percentage points (95% CI: −20.5 to +6.9); FMCIB −7.2 percentage points (95% CI: −19.3 to +5.7)).

In a post hoc analysis of examinations with Lung-RADS 3 or higher, the CNN threshold added 9/120 (7.5%; 95% CI: 3.5–13.8%) missed cancers and downgraded 60/316 (19.0%; 95% CI: 14.8–23.8%) benign patients. For FMCIB, these values were 3/120 (2.5%; 95% CI: 0.5–7.1%) and 35/316 (11.1%; 95% CI: 7.8–15.1%). A combined rule (Lung-RADS 2 or lower or a CNN score below R0) missed 33 (22.9%) cancers. In Lung-RADS 3, the CNN missed 6/14 cancers. These analyses were hypothesis-generating.

## Discussion

In this prespecified external test, a conformal rule-out threshold for nodule malignancy failed for the CNN when all labelled cancers counted, missing about three times the nominal rate. For cancers diagnosed within 1 year, the miss rate was compatible with 5%, and Lung-RADS 2 or lower missed a similar number. For FMCIB, a violation was not shown, but up to about 10% misses was compatible with the data. A guarantee that fails for one of two models cannot be assumed at a new site.

Because the threshold was set on cancer scores, the failure points to differences in case mix and outcome definition, not prevalence. Most missed cancers had a largest nodule smaller than 6 mm, and most were diagnosed after 1 year or had no date. For such cancers, the annotated nodule may not be the lesion that later became cancer. Because LUNA25 gives no diagnosis timing, the two outcome definitions cannot be fully aligned. A rule-out guarantee therefore depends on what counts as cancer.

Recalibrating probabilities to the local prevalence [30,31] moved more cancers below a fixed cut-off, so a miss-rate threshold should be set on local cancer scores.

Local labels can protect the miss rate, but they reveal a low yield. With misses controlled, the models ruled out only one in six to one in five benign patients. At α = 5% and this prevalence, a site needed roughly 300 labelled patients, or about 27 cancers, before a local threshold ruled out a useful fraction, and even then the held-out miss rate exceeded 7.5% in 14% of draws (a post hoc tolerance). Collecting confirmed outcomes takes time, the same problem faced by screening audit and quality assurance [34].

Neither model beat Lung-RADS 2 or lower at the same number of misses. Most CNN misses were in examinations already assigned Lung-RADS 2, so they would not change standard care. The clinically relevant use is to downgrade Lung-RADS 3 or 4 examinations, where AI may add to guideline categories [35]; our post hoc estimates for this use need a prespecified test.

This study had limitations. First, DLCS labels are per patient, so the culprit nodule is unknown, and the maximum over nodules favoured patients with several nodules. Second, DLCS has 144 cancer patients, which limits subgroup analyses and local-data estimates. Third, both cohorts come from the USA, and only two models developed by us were tested, because no public pretrained model with out-of-fold development scores was available; LUNA25 slices (median 2.0 mm) were thicker than DLCS slices (0.625 mm). Fourth, the local-data analyses were simulations within one dataset. Fifth, nodule size was measured differently in the two cohorts, so size-based results are uncertain. Sixth, nodule type was not available (so the Brock model could not be applied), and the cohort included only patients with annotated nodules. Seventh, Lung-RADS has since been revised [36].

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
| Patients | 2,120 | 1,613 |
| Cancer patients | 333 (15.7%) | 144 (8.9%) |
| Age, median (IQR), years | 62 (58–67) | 67 (62–72) |
| Female | 909 (42.9%) | 803 (49.8%) |
| Largest nodule diameter, automatic, median (IQR), mm | 5.7 (3.5–8.9) | 4.0 (2.8–6.6) |
| Largest nodule diameter, annotation box, median (IQR), mm | Not available | 5.8 (4.6–8.8) |
| More than one annotated nodule | 549 (25.9%) | 574 (35.6%) |
| Current smoker | Not released | 827 (51.3%) |
| CNN AUC (95% CI) | 0.82 (0.80–0.85) | 0.79 (0.74–0.83) |
| FMCIB AUC (95% CI) | 0.78 (0.75–0.81) | 0.79 (0.74–0.83) |

LUNA25 values refer to the earliest examination of each patient; AUCs on LUNA25 are out of fold. Automatic size is the diameter of the largest sphere inside the −400 HU mask near the nodule centre. AUC, area under the receiver operating characteristic curve; CNN, convolutional neural network; DLCS, Duke Lung Cancer Screening; FMCIB, foundation-model probe; IQR, interquartile range.

**Table 2** Miss rate and benign rule-out on DLCS at a nominal miss rate of 5% (144 cancer patients; 722 benign patients with at least 1 year of follow-up).

| Procedure | DLCS labels used | CNN misses (95% CI) | CNN benign rule-out | FMCIB misses (95% CI) | FMCIB benign rule-out |
|---|---|---|---|---|---|
| R0, conformal threshold (primary) | None | 24 (16.7%; 11.0–23.8%) | 49.7% | 8 (5.6%; 2.4–10.7%) | 25.9% |
| R0-PAC, Learn-then-Test | None | 21 (14.6%; 9.3–21.4%) | 46.4% | 7 (4.9%; 2.0–9.8%) | 21.7% |
| R1b, known-prevalence correction | Prevalence only | 29 (20.1%; 13.9–27.6%) | 59.1% | 21 (14.6%; 9.3–21.4%) | 44.3% |
| R1c, estimated-prevalence correction | None | 7 (4.9%; 2.0–9.8%) | 21.2% | 0 (0.0%; 0.0–2.5%) | 0.0% |
| R2, size-band thresholds | None | 24 (16.7%; 11.0–23.8%) | 43.4% | 10 (6.9%; 3.4–12.4%) | 19.4% |
| R3, covariate-weighted threshold | None | 31 (21.5%; 15.1–29.1%) | 61.8% | 18 (12.5%; 7.6–19.0%) | 42.4% |
| Oracle threshold | All | 6 (4.2%; 1.5–8.8%) | 16.8% | 6 (4.2%; 1.5–8.8%) | 19.8% |
| Comparator: Lung-RADS ≤2 | – | 24 (16.7%; 11.0–23.8%) | 56.2% | – | – |
| Comparator: largest nodule <6 mm | – | 23 (16.0%; 10.4–23.0%) | 51.8% | – | – |

Misses are given as number (percentage of 144 cancer patients). The oracle threshold was set on DLCS cancers and gives the best achievable yield. Comparator rows do not depend on the model, so they are shown once. R1a (unchanged probability cut-off) is identical to R0 by construction. With all 1,469 benign patients as the denominator, R0 ruled out 51.8% (CNN) and 26.7% (FMCIB). CI, confidence interval; CNN, convolutional neural network; DLCS, Duke Lung Cancer Screening; FMCIB, foundation-model probe; Lung-RADS, Lung Computed Tomography Screening Reporting and Data System; PAC, probably approximately correct.

**Table 3** Missed cancer patients on DLCS under three outcome definitions, and benign rule-out (722 benign patients with at least 1 year of follow-up); post hoc for the comparators.

| Rule | All labelled cancers | Cancers with a recorded date | Cancers diagnosed within 1 year | Benign rule-out |
|---|---|---|---|---|
| CNN, R0 (α = 5%) | 24/144 (16.7%; 11.0–23.8%) | 13/118 (11.0%; 6.0–18.1%) | 5/94 (5.3%; 1.7–12.0%) | 359/722 (49.7%; 46.0–53.4%) |
| FMCIB, R0 (α = 5%) | 8/144 (5.6%; 2.4–10.7%) | 4/118 (3.4%; 0.9–8.5%) | 2/94 (2.1%; 0.3–7.5%) | 187/722 (25.9%; 22.7–29.3%) |
| Lung-RADS ≤2 | 24/144 (16.7%; 11.0–23.8%) | 14/118 (11.9%; 6.6–19.1%) | 4/94 (4.3%; 1.2–10.5%) | 406/722 (56.2%; 52.5–59.9%) |
| Largest nodule <6 mm | 23/144 (16.0%; 10.4–23.0%) | 16/118 (13.6%; 8.0–21.1%) | 5/94 (5.3%; 1.7–12.0%) | 374/722 (51.8%; 48.1–55.5%) |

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
[1] The National Lung Screening Trial Research Team. Reduced lung-cancer mortality with low-dose computed tomographic screening. N Engl J Med 2011;365:395-409. https://doi.org/10.1056/NEJMoa1102873
[2] de Koning HJ, van der Aalst CM, de Jong PA, Scholten ET, Nackaerts K, Heuvelmans MA, et al. Reduced lung-cancer mortality with volume CT screening in a randomized trial. N Engl J Med 2020;382:503-13. https://doi.org/10.1056/NEJMoa1911793
[3] Silva M, Milanese G, Ledda RE, Nayak SM, Pastorino U, Sverzellati N. European lung cancer screening: valuable trial evidence for optimal practice implementation. Br J Radiol 2022;95:20200260. https://doi.org/10.1259/bjr.20200260
[4] Christensen J, Prosper AE, Wu CC, Chung J, Lee E, Elicker B, et al. ACR Lung-RADS v2022: assessment categories and management recommendations. Chest 2024;165:738-53. https://doi.org/10.1016/j.chest.2023.10.028
[5] Morgan H, Baldwin DR. Important parameters for cost-effective implementation of lung cancer screening. Br J Radiol 2023;96:20220489. https://doi.org/10.1259/bjr.20220489
[6] McWilliams A, Tammemagi MC, Mayo JR, Roberts H, Liu G, Soghrati K, et al. Probability of cancer in pulmonary nodules detected on first screening CT. N Engl J Med 2013;369:910-9. https://doi.org/10.1056/NEJMoa1214726
[7] Chen S, Lin WL, Liu WT, Zou LY, Chen Y, Lu F. Pulmonary nodule malignancy probability: a meta-analysis of the Brock model. Clin Radiol 2025;82:106788. https://doi.org/10.1016/j.crad.2024.106788
[8] Ardila D, Kiraly AP, Bharadwaj S, Choi B, Reicher JJ, Peng L, et al. End-to-end lung cancer screening with three-dimensional deep learning on low-dose chest computed tomography. Nat Med 2019;25:954-61. https://doi.org/10.1038/s41591-019-0447-x
[9] Venkadesh KV, Setio AAA, Schreuder A, Scholten ET, Chung K, Wille MMW, et al. Deep learning for malignancy risk estimation of pulmonary nodules detected at low-dose screening CT. Radiology 2021;300:438-47. https://doi.org/10.1148/radiol.2021204433
[10] Baldwin DR, Gustafson J, Pickup L, Arteta C, Novotny P, Declerck J, et al. External validation of a convolutional neural network artificial intelligence tool to predict malignancy in pulmonary nodules. Thorax 2020;75:306-12. https://doi.org/10.1136/thoraxjnl-2019-214104
[11] Ather S, Kadir T, Gleeson F. Artificial intelligence and radiomics in pulmonary nodule management: current status and future applications. Clin Radiol 2020;75:13-9. https://doi.org/10.1016/j.crad.2019.04.017
[12] Finlayson SG, Subbaswamy A, Singh K, Bowers J, Kupke A, Zittrain J, et al. The clinician and dataset shift in artificial intelligence [letter]. N Engl J Med 2021;385:283-6. https://doi.org/10.1056/NEJMc2104626
[13] Mello-Thoms C, Mello CAB. Clinical applications of artificial intelligence in radiology. Br J Radiol 2023;96:20221031. https://doi.org/10.1259/bjr.20221031
[14] Agarwal H, Bansal GJ. Beyond the screening paradigm: why NHS symptomatic breast services require bespoke artificial intelligence monitoring parameters. Br J Radiol 2026. https://doi.org/10.1093/bjr/tqag277
[15] Angelopoulos AN, Bates S. Conformal prediction: a gentle introduction. Found Trends Mach Learn 2023;16:494-591. https://doi.org/10.1561/2200000101
[16] Vovk V, Gammerman A, Shafer G. Algorithmic Learning in a Random World. Springer International Publishing; 2022. https://doi.org/10.1007/978-3-031-06649-8
[17] Barber RF, Candès EJ, Ramdas A, Tibshirani RJ. Conformal prediction beyond exchangeability. Ann Stat 2023;51:816-45. https://doi.org/10.1214/23-aos2276
[18] Guerrero-Osorio L, Forero MG. PeriKAN-Fusion: an interpretable Kolmogorov–Arnold fusion with size-conditional conformal prediction for pulmonary nodule malignancy. Mathematics 2026;14:4407. https://doi.org/10.3390/math14234407
[19] Peeters D, Obreja B, Antonissen N, Jacobs C. The LUNA25 Challenge: Public Training and Development set - Imaging Data [dataset]. Zenodo; 2025. https://doi.org/10.5281/zenodo.14223624
[20] Wang AJ, Tushar FI, Harowicz MR, Tong BC, Lafata KJ, Tailor TD, et al. The Duke Lung Cancer Screening (DLCS) dataset: a reference dataset of annotated low-dose screening thoracic CT. Radiol Artif Intell 2025;7:e240248. https://doi.org/10.1148/ryai.240248
[21] Bossuyt PM, Reitsma JB, Bruns DE, Gatsonis CA, Glasziou PP, Irwig L, et al. STARD 2015: an updated list of essential items for reporting diagnostic accuracy studies. BMJ 2015;351:h5527. https://doi.org/10.1136/bmj.h5527
[22] Collins GS, Moons KGM, Dhiman P, Riley RD, Beam AL, Van Calster B, et al. TRIPOD+AI statement: updated guidance for reporting clinical prediction models that use regression or machine learning methods. BMJ 2024;385:e078378. https://doi.org/10.1136/bmj-2023-078378
[23] Tejani AS, Klontzas ME, Gatti AA, Mongan JT, Moy L, Park SH, et al. Checklist for Artificial Intelligence in Medical Imaging (CLAIM): 2024 update. Radiol Artif Intell 2024;6:e240300. https://doi.org/10.1148/ryai.240300
[24] Peeters D, Obreja B, Antonissen N, Jacobs C. The LUNA25 Challenge: Public Training and Development set - Annotation Data [dataset]. Zenodo; 2025. https://doi.org/10.5281/zenodo.14673658
[25] Wang A, Tushar FI, Harowicz MR, Lafata KJ, Tailor TD, Lo JY. Duke Lung Cancer Screening Dataset 2024 [dataset]. Zenodo; 2024. https://doi.org/10.5281/zenodo.13799069
[26] Kastner J, Hossain R, Jeudy J, Dako F, Mehta V, Dalal S, et al. Lung-RADS version 1.0 versus Lung-RADS version 1.1: comparison of categories using nodules from the National Lung Screening Trial. Radiology 2021;300:199-206. https://doi.org/10.1148/radiol.2021203704
[27] Pai S, Bontempi D, Hadzic I, Prudente V, Sokač M, Chaunzwa TL, et al. Foundation model for cancer imaging biomarkers. Nat Mach Intell 2024;6:354-67. https://doi.org/10.1038/s42256-024-00807-9
[28] Angelopoulos AN, Bates S, Candès EJ, Jordan MI, Lei L. Learn then test: calibrating predictive algorithms to achieve risk control. Ann Appl Stat 2025;19:1641-62. https://doi.org/10.1214/24-aoas1998
[29] Saerens M, Latinne P, Decaestecker C. Adjusting the outputs of a classifier to new a priori probabilities: a simple procedure. Neural Comput 2002;14:21-41. https://doi.org/10.1162/089976602753284446
[30] Janssen KJM, Moons KGM, Kalkman CJ, Grobbee DE, Vergouwe Y. Updating methods improved the performance of a clinical prediction model in new patients. J Clin Epidemiol 2008;61:76-86. https://doi.org/10.1016/j.jclinepi.2007.04.018
[31] Van Calster B, Nieboer D, Vergouwe Y, De Cock B, Pencina MJ, Steyerberg EW. A calibration hierarchy for risk models was defined: from utopia to empirical data. J Clin Epidemiol 2016;74:167-76. https://doi.org/10.1016/j.jclinepi.2015.12.005
[32] Clopper CJ, Pearson ES. The use of confidence or fiducial limits illustrated in the case of the binomial. Biometrika 1934;26:404-13. https://doi.org/10.1093/biomet/26.4.404
[33] Efron B, Tibshirani RJ. An Introduction to the Bootstrap. Chapman and Hall/CRC; 1994. https://doi.org/10.1201/9780429246593
[34] Taib AG, Au-Yong ITH, Nair A, Devaraj A, Chen Y, Baldwin DR. Quality assurance in lung cancer screening. Br J Radiol 2025;98:173-9. https://doi.org/10.1093/bjr/tqae229
[35] Duerden L, Krajina BA, Calhoun ME, Bouhbib Y, Masani V, Khine C, et al. A CADx tool improves lung nodule risk stratification when compared to British Thoracic Society guidelines on routine computed tomography (CT). Clin Radiol 2026;92:107135. https://doi.org/10.1016/j.crad.2025.107135
[36] Petranović M, Prosper AE, Hunsaker AR, Lam S, Christensen JD. ACR Lung-RADS: updates and future directions. Cancer Imaging 2026;26:147. https://doi.org/10.1186/s40644-026-01140-7
