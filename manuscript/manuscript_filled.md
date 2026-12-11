# Transfer of artificial intelligence rule-out thresholds for lung nodules between two screening cohorts: a prespecified external test

Quang-Tuyen Lai^a^, Thanh-Nghia Nguyen^a,*^

^a^ Faculty of Electrical and Electronics Engineering, Ho Chi Minh City University of Technology and Engineering, 1 Vo Van Ngan Street, Thu Duc, Ho Chi Minh City 700000, Vietnam

Corresponding author: Thanh-Nghia Nguyen, nghiant@hcmute.edu.vn

## Abstract

AIM: To test whether an artificial intelligence (AI) rule-out threshold for lung nodules, set to miss at most 5% of cancers, keeps this miss rate in a second screening cohort.

MATERIALS AND METHODS: In a prespecified study, two models, a three-dimensional convolutional neural network (CNN) and a probe on a CT foundation model (FMCIB), were developed on the LUNA25 subset of the National Lung Screening Trial (2,120 patients, 333 with cancer). Patient-level conformal thresholds were tested on the Duke Lung Cancer Screening dataset (1,613 patients, 144 with cancer). Repair strategies and the Lung CT Screening Reporting and Data System (Lung-RADS) category 2 or lower were compared. CI, confidence interval.

RESULTS: The CNN threshold missed 24/144 (16.7%; 95% CI: 11.0–23.8%) cancers (P < .001). With matched model ensembles, it missed 21–29 (14.6–20.1%) (pooled threshold) and 15–33 (10.4–22.9%) (fold thresholds). The FMCIB threshold missed 8/144 (5.6%; 95% CI: 2.4–10.7%), compatible with up to about 10%. The CNN missed 18/23 cancers under 6 mm. For cancers with a recorded date, it missed 13/118 (11.0%; 95% CI: 6.0–18.1%); for cancers diagnosed within 1 year, it missed 5/94 (5.3%; 95% CI: 1.7–12.0%). A local threshold controlled misses but ruled out few benign patients. Neither model ruled out more benign patients than Lung-RADS 2 or lower.

CONCLUSION: Whether the CNN threshold transferred depended on the outcome definition: it failed for all labeled and dated cancers but not clearly for cancers diagnosed within 1 year. Sites should check the miss rate locally.

Keywords: Lung neoplasms; Mass screening; Artificial intelligence; Calibration; Validation study

## Introduction

Low-dose computed tomography (CT) screening reduces lung cancer mortality [1,2]. Most screen-detected nodules are benign, so follow-up imaging forms a large part of screening cost and harm [3]. Malignancy risk models such as the Brock model help to sort nodules [4,5]. Deep learning models reach similar or better discrimination [6–9].

One proposed use of these models is rule-out. A low score would return a nodule to routine screening. For this use, discrimination is not enough. The operator must know the miss rate, that is, the fraction of cancers that fall below the threshold. A threshold is usually set on development data and then applied unchanged at a new site. Clinical AI tools often behave differently at new sites [10–12]. Screening cohorts differ in prevalence, nodule size, scanners, and the time from scan to diagnosis.

External tests of fixed AI operating points for nodules already exist [8]. Conformal prediction can instead set a threshold with a finite-sample miss-rate guarantee [13,14]. The guarantee holds only when new patients are exchangeable with the calibration patients, and extensions for shifted data need extra assumptions [15]. Size-conditional conformal sets have recently been applied to nodule malignancy [16]. A threshold set on the scores of cancer patients does not depend on prevalence. A threshold on a calibrated probability does. In a search of PubMed, Europe PMC, and OpenAlex on 2 December 2026, we found no study that tested a rule-out guarantee for nodule malignancy across screening cohorts. This study is an empirical external test of that guarantee.

The aim of this study was to test whether a conformal rule-out threshold set on one screening cohort keeps its nominal miss rate in another. Secondary aims were to compare repair strategies with and without local labels and to compare the benign yield with Lung-RADS.

## Materials and methods

### Study design and protocol

This retrospective study used two public de-identified datasets. The protocol, hypotheses, endpoints, and analysis code were frozen internally on 4 December 2026, before any external result was computed (version-control commit; not a public registration). One amendment, made before analysis, added head retraining. Analyses added after an internal review are marked post hoc (Supplementary Table S6). Reporting follows TRIPOD+AI and CLAIM [17,18] (Supplementary Table S5).

### Data

The development set was the LUNA25 public development set [19,20]. It contains 2,120 National Lung Screening Trial participants with annotated nodules; We used the earliest examination of each patient. At that examination, 333 patients (15.7%) had at least one nodule labeled malignant. The release gives no time from scan to diagnosis. The external test set was the Duke Lung Cancer Screening (DLCS) dataset [21,22]. It contains 1,613 patients with annotated nodules on one screening CT each. Of these, 144 (8.9%) are labeled as having cancer: 94 diagnosed within 1 year of the scan, 24 after 1 year, and 26 without a recorded date. The label is given per patient, and the culprit nodule is not identified. Of the 1,469 benign patients, 722 had at least 1 year of follow-up. The released Lung-RADS category (version 1.0 for 514 and version 1.1 for 1,099 patients) [23] was assigned to the examination at the time of screening. Nodule size was the largest diameter of the annotation box in DLCS, as prespecified. LUNA25 has no boxes, so its size came from an automatic measurement (the diameter of the largest sphere inside the −400 HU mask within 5 mm of the nodule center on a 1-mm patch). Post hoc, we applied the same automatic measurement to DLCS. Table 1 compares the cohorts.

### Models

Both models were developed on LUNA25 only and were not trained on DLCS data. The primary model was a residual three-dimensional CNN. Its input was a 32-mm cube centered on the nodule, resampled to 1-mm voxels and windowed from −1000 to 400 HU. It was trained with patient-level five-fold cross-validation and three random seeds. The network had about 0.21 million parameters. Training used class-weighted cross-entropy, batch size 32, AdamW (learning rate 0.001), and 60 epochs with a cosine schedule. Augmentation used random flips and 90° rotations. Patches were centered on the LUNA25 nodule coordinates and on the center of the DLCS annotation box. In each fold, the checkpoint was chosen on an inner validation split of 15% of the training patients. The out-of-fold LUNA25 score was the mean of the three seeds; the DLCS score was the mean of all 15 checkpoints. The secondary model was a logistic probe on frozen features from a public CT foundation model for cancer imaging biomarkers (FMCIB) [24]. Features (4096 values) came from a 50-mm cube resampled to 1-mm voxels and scaled from −1024 HU. The probe's regularization was chosen by nested cross-validation. The DLCS score was the mean of the five fold probes. The patient score was the maximum over the patient's annotated nodules.

### Rule-out procedures

The nominal miss rate α was 5% (primary), with 2% and 10% as secondary levels. A patient was ruled out when the patient score was below the threshold. For the conformal procedures, let *s*~(1)~ ≤ … ≤ *s*~(n₁)~ be the sorted scores of the *n*₁ LUNA25 patients with cancer. The threshold and its guarantee were

@EQ

where *s* is the score of a new patient with cancer and Pr~cancer~ is the probability among patients with cancer. The guarantee holds when the new patients are exchangeable with the calibration patients [13].

- R0 (primary, no DLCS data): class-conditional split conformal threshold, Eq. (1), with n₁ = 333. R0-PAC (probably approximately correct) used a Learn-then-Test bound [25], which holds with probability 0.90.
- R1 (probability threshold): the probability cut-off that missed α of LUNA25 cancers, applied to DLCS (a) unchanged, (b) after logit correction with the known DLCS prevalence, or (c) after correction with prevalence estimated by expectation–maximization [26]. Variants (d–f) used intercept, intercept-and-slope, or Platt recalibration on m local patients [27,28].
- R2 (no DLCS labels): separate conformal thresholds for four bands of largest nodule size (<6, 6 to <8, 8 to <15, and ≥15 mm).
- R3 (no DLCS labels, exploratory): covariate-weighted conformal threshold [15]. Weights came from a logistic domain classifier on age, sex, and log nodule size.
- R4 (m local labeled patients): conformal threshold from the m DLCS patients only, or from pooled LUNA25 and DLCS patients.
- R5a (m local labeled patients, FMCIB only): the probe was refitted on LUNA25 plus the m DLCS patients, or on the m patients with a penalty towards the LUNA25 weights. Half of the m patients fitted the probe and half set the threshold. R4 with the same split was the paired control.

For R1b and R1c, the LUNA25 probability *p* of a DLCS patient was corrected for the change in prevalence [26]:

@EQ

where π~L~ is the LUNA25 prevalence and π~D~ the DLCS prevalence, known in R1b and estimated by expectation–maximization in R1c. The R1 cut-off was then applied to *p̃*.

For R1d–f, R4, and R5a, m was 50, 100, 200, 300, 400, 600, or 800. Patients were drawn at random without stratification, as a site collecting consecutive cases would do. Each m was drawn 1000 times, and each threshold was tested on the remaining DLCS patients. An oracle threshold set directly on DLCS cancers gave the best achievable benign yield at the nominal miss rate.

### Comparators and endpoints

The comparators were Lung-RADS category 2 or lower [3] and a largest nodule smaller than 6 mm. The Brock model could not be applied because DLCS does not release nodule type or spiculation. The primary endpoint was the miss rate of R0 for the CNN at α = 5% on DLCS. The secondary endpoint was the benign rule-out fraction among the 722 benign patients with at least 1 year of follow-up. For a threshold *t*, with the set *P* of *n*~P~ DLCS patients with cancer and the set *B* of *n*~B~ benign patients, the two endpoints were

@EQ

where 𝟙(·) is 1 when its argument is true and 0 otherwise. Prespecified sensitivity analyses used cancers diagnosed within 1 year (later and undated cancers excluded) and cancers with a recorded date. The benign denominator was always the patients with at least 1 year of follow-up, including in the local-data simulations; all 1,469 benign patients were a sensitivity analysis. A prespecified ensemble-matching analysis re-scored DLCS with the three seeds of each fold separately, applying either the pooled threshold or a threshold from that fold's LUNA25 cancers only.

### Statistical analysis

Miss rates are given with exact Clopper–Pearson 95% confidence intervals (CIs) [29]. The guarantee was judged violated if a one-sided exact binomial test against the nominal level gave P < .05. This prespecified test treats the threshold as fixed. Post hoc, we added a test that allows for calibration uncertainty. Under exchangeability, the miss probability of the threshold in Eq. (1) follows a beta distribution, so the number of misses *K* among the *n*~P~ DLCS cancers follows a beta-binomial distribution:

@EQ

Only the primary endpoint was tested formally; other P values are descriptive and not corrected for multiplicity. For the comparison with Lung-RADS and size, the model threshold was set at the comparator's number of misses on DLCS, and the difference in benign rule-out was estimated with 2000 paired patient-level bootstrap samples [30]. Post hoc, the model threshold was also re-selected within each bootstrap sample. For the local-data analyses, we report the mean and the 2.5th and 97.5th percentiles across draws. Analyses used Python 3.12.3 with NumPy 1.26.4, SciPy 1.17.1, scikit-learn 1.9.0, pandas 2.2.2, and PyTorch 2.11.0.

## Results

### Cohorts and discrimination

DLCS patients were older than LUNA25 patients and had a lower cancer prevalence (Table 1). The area under the receiver operating characteristic curve (AUC) was 0.82 (0.80–0.85) for the CNN on LUNA25 (out of fold) and 0.79 (0.74–0.83) on DLCS. For FMCIB, it was 0.78 (0.75–0.81) and 0.79 (0.74–0.83). Both models overestimated risk on DLCS. The calibration intercept and slope were −2.14 and 0.57 for the CNN, and −2.04 and 0.83 for FMCIB.

### Primary endpoint

The CNN R0 threshold at α = 5% missed 24/144 (16.7%; 95% CI: 11.0–23.8%) DLCS cancers (P < .001; Table 2, Fig 1). The beta-binomial test gave P < .001. The guarantee was therefore violated. The threshold ruled out 49.7% of benign patients, against 39.2% of LUNA25 benign patients. At α = 2% and 10%, the CNN missed 9 (6.2%) (P = .003) and 36 (25.0%) (P < .001) cancers, each tested against its own level. R0-PAC reduced the CNN misses only to 21 (14.6%).

The violation did not depend on the ensemble mismatch or on patch centering. Moving the input patch by 2 mm along each axis gave 23–24 misses. When DLCS was scored by each fold's three seeds, the pooled threshold missed 21–29 (14.6–20.1%) cancers across the five folds. Fold-specific thresholds missed 15–33 (10.4–22.9%), and single checkpoints missed 20–31 (Supplementary Table S4).

For FMCIB, R0 missed 8/144 (5.6%; 95% CI: 2.4–10.7%) cancers (P = .43; beta-binomial P = .39). A violation was not shown, but the data were compatible with up to about 10% misses. It ruled out 25.9% of benign patients. With matched ensembles, FMCIB missed 6–14 (4.2–9.7%) cancers with the pooled threshold and 5–12 (3.5–8.3%) with fold-specific thresholds. At α = 10%, FMCIB missed 18 (12.5%) cancers (P = .19).

### Where the misses occurred

CNN misses were concentrated in small nodules (Fig 2a). The CNN missed 18/23 cancer patients whose largest nodule was smaller than 6 mm, 5/19 at 6 to <8 mm, and 1/102 at 8 mm or larger. For FMCIB, the counts were 6/23, 0/19, and 2/102. Missed cancers were also concentrated in late and undated diagnoses (Fig 2b). For cancers diagnosed within 1 year, the CNN missed 5/94 (5.3%; 95% CI: 1.7–12.0%) (P = .51). This non-significant result does not show that the threshold holds, because the upper confidence limit was 12.0%. The CNN missed 8/24 (33.3%; 95% CI: 15.6–55.3%) of cancers diagnosed after 1 year and 11/26 (42.3%; 95% CI: 23.4–63.1%) of undated cancers. In the prespecified analysis of cancers with a recorded date, it missed 13/118 (11.0%; 95% CI: 6.0–18.1%), and FMCIB missed 4/118 (3.4%; 95% CI: 0.9–8.5%). Small nodules and late diagnoses overlapped: of 23 cancers with a largest nodule under 6 mm, 11 were diagnosed after 1 year and 7 had no date (Supplementary Table S7). Of the 24 CNN misses, 15 occurred in examinations already assigned Lung-RADS 2, 6 in Lung-RADS 3, and 3 in Lung-RADS 4. Patients with a single annotated nodule were missed more often (17/70) than patients with two or more (7/74). Using the score of the largest nodule instead of the maximum gave 25 (17.4%) CNN misses and 14 (9.7%) FMCIB misses. Averaging DLCS patches over 2-mm slabs to mimic thicker slices gave 24 (16.7%) CNN misses (AUC 0.79). By Lung-RADS version, the CNN missed 11/77 (14.3%) (version 1.0) and 13/67 (19.4%) (version 1.1). Miss rates did not differ notably by sex, race, or scanner manufacturer, but these groups were small (Supplementary Table S1). All but one DLCS cancer patient had slices of 1 mm or thinner (median DLCS slice thickness 0.625 mm), so slice thickness could not be studied within DLCS. A post hoc size-only score put through the same R0 procedure missed 0 cancers with box size and 19 with automatic size, because its threshold was 2.8 mm. The size measurement itself therefore shifted between cohorts. The automatic size measurement gave smaller DLCS nodules, with a median of 4.0 (2.8–6.6) mm. Its correlation with box size was 0.68. With this measurement, the CNN missed 18/57 cancers with a largest nodule under 6 mm.

### Repair without local labels

Correcting the CNN probabilities for the known DLCS prevalence (R1b) increased misses to 29 (20.1%). This is the expected effect: the correction lowers all probabilities against a fixed cut-off. Prevalence estimated without labels was 0.45 for the CNN and 0.87 for FMCIB, against a true value of 8.9%. This overestimate raised the probabilities, which lowered misses (R1c: 7 (4.9%)) but also reduced benign rule-out to 21.2%. Because R2 and R3 used different size measurements in the two cohorts, their prespecified versions are invalid by design and are reported for completeness. Size-band thresholds (R2) gave 24 (16.7%) CNN misses and 10 (6.9%) FMCIB misses, and covariate weighting (R3) gave 31 (21.5%) and 18 (12.5%) (Table 2). With the automatic size measurement, R2 missed 20 (13.9%) (CNN) and 8 (5.6%) (FMCIB) cancers. R3 missed 23 (16.0%) and 8 (5.6%).

### Repair with local labels

Probability recalibration with local patients (R1d–f) did not restore the target at any m (Fig 3). A local conformal threshold (R4) kept the mean held-out miss rate below 5% at every m, but the 97.5th percentile across draws was 11.8% at m = 600. With fewer than 200 patients (fewer than about 18 local cancers), the local threshold ruled out almost no patients. From m = 300 (about 27 local cancers), its mean benign rule-out was 12.1% to 14.4%, or 72% to 86% of the oracle yield of 16.8%. For FMCIB, the local threshold gave mean misses of 3.5% to 4.3% and benign rule-out of 16.6% to 20.5% from m = 400 to 800. Pooling the m patients with LUNA25 did not help: the mean miss rate stayed at 13.7% at m = 600. For the local conformal threshold at m = 600, the held-out miss rate exceeded 7.5% in 14% of draws (a post hoc tolerance).

Probe retraining (R5a) did not improve on threshold-only repair. At m = 600, the pooled probe had a mean miss rate of 3.5% and benign rule-out of 15.1%. The penalized probe had 3.6% and 15.3%, and the paired control had 3.6% and 15.9% (Supplementary Table S3). With 200 or fewer patients, all half-split procedures ruled out almost no benign patients.

### Comparison with Lung-RADS and nodule size

Lung-RADS category 2 or lower missed 24/144 (16.7%; 95% CI: 11.0–23.8%) cancers and ruled out 56.2% of benign patients. A largest nodule smaller than 6 mm missed 23/144 (16.0%; 95% CI: 10.4–23.0%) and ruled out 51.8%. We then set each model threshold to the same number of misses as Lung-RADS. The CNN ruled out 51.5% of benign patients (−4.7 percentage points (95% CI: −8.2 to −1.2)). FMCIB ruled out 49.0% (−7.2 percentage points (95% CI: −11.1 to −3.4)). The prespecified comparison therefore favored Lung-RADS. When the model threshold was re-selected in each bootstrap sample, the intervals widened and included zero (CNN −4.7 percentage points (95% CI: −20.5 to +6.9); FMCIB −7.2 percentage points (95% CI: −19.3 to +5.7)). This CNN threshold differs slightly from R0 (benign rule-out 49.7%) because it lies just below the 25th-lowest DLCS cancer score. Against the size rule, the differences were −2.5 percentage points (95% CI: −5.6 to +0.7) for the CNN and −3.5 percentage points (95% CI: −7.4 to +0.3) for FMCIB. With the automatic size measurement, the size rule missed 57/144 (39.6%; 95% CI: 31.5–48.1%) cancers.

In a post hoc combined rule, patients were ruled out when Lung-RADS was 2 or lower or the model score was below the R0 threshold. The combined CNN rule missed 33 (22.9%) cancers and ruled out 64.5% of benign patients. Among examinations with Lung-RADS 3 or higher, the CNN threshold added 9/120 (7.5%; 95% CI: 3.5–13.8%) missed cancers and downgraded 60/316 (19.0%; 95% CI: 14.8–23.8%) benign patients. For FMCIB, these values were 3/120 (2.5%; 95% CI: 0.5–7.1%) and 35/316 (11.1%; 95% CI: 7.8–15.1%). In Lung-RADS 3, the CNN missed 6/14 cancers and downgraded 48/142 (33.8%) benign patients. In Lung-RADS 4, it missed 3/106 and downgraded 12/174 (6.9%). These analyses were post hoc and hypothesis-generating.

## Discussion

In this prespecified external test, a conformal rule-out threshold for nodule malignancy failed for the CNN under the released labels. The CNN threshold missed about three times the nominal rate. This held when development and external scores came from the same ensemble. For FMCIB, a violation was not shown, but up to about 10% misses was compatible with the data. A guarantee that fails for one of two models cannot be assumed at a new site. Both models discriminated less well than needed to beat Lung-RADS, so the size of the failure may differ for stronger models.

The pattern of misses points to differences in case mix and outcome definition, not prevalence. A threshold set on cancer scores does not depend on prevalence, yet the CNN still failed. Most missed cancers had a largest nodule smaller than 6 mm, and most were diagnosed after 1 year or had no date. For such cancers, the annotated nodule may not be the lesion that later became cancer. For cancers diagnosed within 1 year, the CNN miss rate was not significantly above 5%, but the interval was wide. The LUNA25 release does not give diagnosis timing, so the two outcome definitions cannot be fully aligned. A rule-out guarantee therefore depends on what counts as cancer. Sites should fix the target outcome before they check a threshold.

The prevalence result is expected, but it has a practical consequence. Recalibrating predicted probabilities to the local prevalence is a common step [27,28]. Applied to a probability cut-off chosen for a miss rate, it moves more cancers below the cut-off. If the goal is a miss rate, the threshold should be set on local cancer scores, not on a recalibrated probability.

Local labels can protect the miss rate, but they reveal a low yield. Once misses were controlled, the models ruled out only about one in six (CNN) to one in five (FMCIB) benign patients on DLCS. The transferred thresholds ruled out more benign patients only because they missed more cancers. A site needs roughly 300 labeled patients, or about 27 cancers, before a local threshold rules out a useful fraction. Even then, the miss rate exceeded 7.5% in about one draw in seven. Probe retraining did not reduce this budget. The limiting factor was the number of local cancers.

Neither model beat Lung-RADS 2 or lower at the same number of misses. Most CNN misses were in examinations that Lung-RADS had already assigned to category 2, so they would not change standard care. The clinically relevant use is to downgrade Lung-RADS 3 or 4 examinations. In that group, the FMCIB threshold downgraded about one in nine benign patients at the cost of 3 of 120 cancers. The CNN downgraded about one in five at the cost of 9. Most of these misses were in Lung-RADS 3. These post hoc estimates need a prespecified test. Other work also suggests a role for AI alongside guideline categories [31].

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

LUNA25 values refer to the earliest examination of each patient; AUCs on LUNA25 are out of fold. Automatic size is the diameter of the largest sphere inside the −400 HU mask near the nodule center. AUC, area under the receiver operating characteristic curve; CNN, convolutional neural network; DLCS, Duke Lung Cancer Screening; FMCIB, foundation-model probe; IQR, interquartile range.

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

Misses are given as number (percentage of 144 cancer patients). The oracle threshold was set on DLCS cancers and gives the best achievable yield. Comparator rows do not depend on the model, so they are shown once. R1a (unchanged probability cut-off) is identical to R0 by construction. With all 1,469 benign patients as the denominator, R0 ruled out 51.8% (CNN) and 26.7% (FMCIB).

<!--FIGURES-->

**Fig 1** Miss rate on the external test set (DLCS) for each rule-out procedure at a nominal miss rate of 5% (dashed line). The two comparators (diamonds) were not calibrated to 5%. Points are estimates; bars are exact 95% confidence intervals. CNN, convolutional neural network; FMCIB, foundation-model probe.

**Fig 2** Missed cancer patients for the primary threshold (R0, α = 5%) by largest nodule size (a) and by time from scan to diagnosis (b). Labels give missed/cancer patients. The dashed line marks 5%.

**Fig 3** Local recalibration for the CNN (FMCIB values are given in the text). Mean held-out miss rate (a) and benign rule-out (b) across 1000 random draws of m labeled DLCS patients. The shaded band shows the 2.5th–97.5th percentiles for the local conformal threshold (R4). Dashed line, 5% target; dotted line, oracle yield.

<!--REFERENCES-->
[1] The National Lung Screening Trial Research Team. Reduced Lung-Cancer Mortality with Low-Dose Computed Tomographic Screening. N Engl J Med 2011;365:395-409. https://doi.org/10.1056/NEJMoa1102873
[2] de Koning HJ, van der Aalst CM, de Jong PA, Scholten ET, Nackaerts K, Heuvelmans MA, et al. Reduced Lung-Cancer Mortality with Volume CT Screening in a Randomized Trial. N Engl J Med 2020;382:503-13. https://doi.org/10.1056/NEJMoa1911793
[3] Christensen J, Prosper AE, Wu CC, Chung J, Lee E, Elicker B, et al. ACR Lung-RADS v2022: Assessment Categories and Management Recommendations. Chest 2024;165:738-53. https://doi.org/10.1016/j.chest.2023.10.028
[4] McWilliams A, Tammemagi MC, Mayo JR, Roberts H, Liu G, Soghrati K, et al. Probability of Cancer in Pulmonary Nodules Detected on First Screening CT. N Engl J Med 2013;369:910-9. https://doi.org/10.1056/NEJMoa1214726
[5] Chen S, Lin WL, Liu WT, Zou LY, Chen Y, Lu F. Pulmonary nodule malignancy probability: a meta-analysis of the Brock model. Clin Radiol 2025;82:106788. https://doi.org/10.1016/j.crad.2024.106788
[6] Ardila D, Kiraly AP, Bharadwaj S, Choi B, Reicher JJ, Peng L, et al. End-to-end lung cancer screening with three-dimensional deep learning on low-dose chest computed tomography. Nat Med 2019;25:954-61. https://doi.org/10.1038/s41591-019-0447-x
[7] Venkadesh KV, Setio AAA, Schreuder A, Scholten ET, Chung K, Wille MMW, et al. Deep Learning for Malignancy Risk Estimation of Pulmonary Nodules Detected at Low-Dose Screening CT. Radiology 2021;300:438-47. https://doi.org/10.1148/radiol.2021204433
[8] Baldwin DR, Gustafson J, Pickup L, Arteta C, Novotny P, Declerck J, et al. External validation of a convolutional neural network artificial intelligence tool to predict malignancy in pulmonary nodules. Thorax 2020;75:306-12. https://doi.org/10.1136/thoraxjnl-2019-214104
[9] Ather S, Kadir T, Gleeson F. Artificial intelligence and radiomics in pulmonary nodule management: current status and future applications. Clin Radiol 2020;75:13-9. https://doi.org/10.1016/j.crad.2019.04.017
[10] Finlayson SG, Subbaswamy A, Singh K, Bowers J, Kupke A, Zittrain J, et al. The clinician and dataset shift in artificial intelligence [letter]. N Engl J Med 2021;385:283-6. https://doi.org/10.1056/NEJMc2104626
[11] Shelmerdine SC, Togher D, Rickaby S, Dean G. Artificial intelligence (AI) implementation within the National Health Service (NHS): the South West London AI Working Group experience. Clin Radiol 2024;79:665-72. https://doi.org/10.1016/j.crad.2024.05.018
[12] Hare SS, Robinson GRE, Tavare A, Head J, Selby I, Barnett J, et al. Scaling AI-enabled imaging-based screening: lessons from reporting for the NHS England lung cancer screening programme. Clin Radiol 2026;100:107429. https://doi.org/10.1016/j.crad.2026.107429
[13] Angelopoulos AN, Bates S. Conformal Prediction: A Gentle Introduction. Found Trends Mach Learn 2023;16:494-591. https://doi.org/10.1561/2200000101
[14] Vovk V, Gammerman A, Shafer G. Algorithmic Learning in a Random World. Springer International Publishing; 2022. https://doi.org/10.1007/978-3-031-06649-8
[15] Barber RF, Candès EJ, Ramdas A, Tibshirani RJ. Conformal prediction beyond exchangeability. Ann. Statist. 2023;51:816-45. https://doi.org/10.1214/23-aos2276
[16] Guerrero-Osorio L, Forero MG. PeriKAN-Fusion: An Interpretable Kolmogorov–Arnold Fusion with Size-Conditional Conformal Prediction for Pulmonary Nodule Malignancy. Mathematics 2026;14:4407. https://doi.org/10.3390/math14234407
[17] Collins GS, Moons KGM, Dhiman P, Riley RD, Beam AL, Van Calster B, et al. TRIPOD+AI statement: updated guidance for reporting clinical prediction models that use regression or machine learning methods. BMJ 2024;385:e078378. https://doi.org/10.1136/bmj-2023-078378
[18] Tejani AS, Klontzas ME, Gatti AA, Mongan JT, Moy L, Park SH, et al. Checklist for Artificial Intelligence in Medical Imaging (CLAIM): 2024 Update. Radiol Artif Intell 2024;6:e240300. https://doi.org/10.1148/ryai.240300
[19] Peeters D, Obreja B, Antonissen N, Jacobs C. The LUNA25 Challenge: Public Training and Development set - Imaging Data [dataset]. Zenodo; 2025. https://doi.org/10.5281/zenodo.14223624
[20] Peeters D, Obreja B, Antonissen N, Jacobs C. The LUNA25 Challenge: Public Training and Development set - Annotation Data [dataset]. Zenodo; 2025. https://doi.org/10.5281/zenodo.14673658
[21] Wang AJ, Tushar FI, Harowicz MR, Tong BC, Lafata KJ, Tailor TD, et al. The Duke Lung Cancer Screening (DLCS) Dataset: A Reference Dataset of Annotated Low-Dose Screening Thoracic CT. Radiol Artif Intell 2025;7:e240248. https://doi.org/10.1148/ryai.240248
[22] Wang A, Tushar FI, Harowicz MR, Lafata KJ, Tailor TD, Lo JY. Duke Lung Cancer Screening Dataset 2024 [dataset]. Zenodo; 2024. https://doi.org/10.5281/zenodo.13799069
[23] Kastner J, Hossain R, Jeudy J, Dako F, Mehta V, Dalal S, et al. Lung-RADS Version 1.0 versus Lung-RADS Version 1.1: Comparison of Categories Using Nodules from the National Lung Screening Trial. Radiology 2021;300:199-206. https://doi.org/10.1148/radiol.2021203704
[24] Pai S, Bontempi D, Hadzic I, Prudente V, Sokač M, Chaunzwa TL, et al. Foundation model for cancer imaging biomarkers. Nat Mach Intell 2024;6:354-67. https://doi.org/10.1038/s42256-024-00807-9
[25] Angelopoulos AN, Bates S, Candès EJ, Jordan MI, Lei L. Learn then test: Calibrating predictive algorithms to achieve risk control. Ann. Appl. Stat. 2025;19:1641-62. https://doi.org/10.1214/24-aoas1998
[26] Saerens M, Latinne P, Decaestecker C. Adjusting the Outputs of a Classifier to New a Priori Probabilities: A Simple Procedure. Neural Comput 2002;14:21-41. https://doi.org/10.1162/089976602753284446
[27] Janssen KJM, Moons KGM, Kalkman CJ, Grobbee DE, Vergouwe Y. Updating methods improved the performance of a clinical prediction model in new patients. J Clin Epidemiol 2008;61:76-86. https://doi.org/10.1016/j.jclinepi.2007.04.018
[28] Van Calster B, Nieboer D, Vergouwe Y, De Cock B, Pencina MJ, Steyerberg EW. A calibration hierarchy for risk models was defined: from utopia to empirical data. J Clin Epidemiol 2016;74:167-76. https://doi.org/10.1016/j.jclinepi.2015.12.005
[29] Clopper CJ, Pearson ES. The use of confidence or fiducial limits illustrated in the case of the binomial. Biometrika 1934;26:404-13. https://doi.org/10.1093/biomet/26.4.404
[30] Efron B, Tibshirani RJ. An Introduction to the Bootstrap. Chapman and Hall/CRC; 1994. https://doi.org/10.1201/9780429246593
[31] Duerden L, Krajina BA, Calhoun ME, Bouhbib Y, Masani V, Khine C, et al. A CADx tool improves lung nodule risk stratification when compared to British Thoracic Society guidelines on routine computed tomography (CT). Clin Radiol 2026;92:107135. https://doi.org/10.1016/j.crad.2025.107135
