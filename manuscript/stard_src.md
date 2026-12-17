# STARD 2015 checklist

Manuscript: "Transfer of artificial intelligence rule-out thresholds for lung nodules between two screening cohorts: a prespecified external test". Index test: AI rule-out threshold (patient score below threshold = ruled out). Reference standard: dataset cancer labels (LUNA25 malignancy label; DLCS patient-level cancer label with follow-up). Section names refer to the main manuscript.

| No. | Item | Where reported |
|---|---|---|
| 1 | Identification as a study of diagnostic accuracy using at least one measure of accuracy | Title; Abstract (miss rate, benign rule-out) |
| 2 | Structured summary | Abstract |
| 3 | Scientific and clinical background, intended use and clinical role of the index test | Introduction, paragraphs 1–2 |
| 4 | Study objectives and hypotheses | Introduction, last paragraph; Methods, Study design and protocol |
| 5 | Prospective or retrospective data collection | Methods, Study design and protocol (retrospective, public datasets) |
| 6 | Eligibility criteria | Methods, Data |
| 7 | Basis for identifying potentially eligible participants | Methods, Data (annotated nodules in the public releases) |
| 8 | Where and when potentially eligible participants were identified | Methods, Data; dataset references |
| 9 | Consecutive, random or convenience series | Methods, Data (all released patients with annotated nodules); Discussion, limitations |
| 10a | Index test, in sufficient detail to allow replication | Methods, Models; Rule-out procedures; Equations 1–2; code repository |
| 10b | Reference standard, in sufficient detail to allow replication | Methods, Data (dataset labels, timing of diagnosis, follow-up) |
| 11 | Rationale for choosing the reference standard | Methods, Data; Discussion (outcome definition) |
| 12a | Definition of and rationale for index test positivity cut-offs, prespecified vs exploratory | Methods, Rule-out procedures (α = 5% primary; 2%, 10% secondary); post hoc analyses marked; Supplementary Table S1 |
| 12b | Definition of reference standard categories | Methods, Data (cancer within 1 year, after 1 year, undated; benign with ≥1 year follow-up) |
| 13a | Whether clinical information and reference standard results were available to the index test | Methods, Models (models use image patches only; developed on LUNA25 only, no DLCS labels used by R0) |
| 13b | Whether index test results were available to the assessors of the reference standard | Not applicable: dataset labels were assigned before and independently of this study |
| 14 | Methods for estimating or comparing measures of diagnostic accuracy | Methods, Comparators and endpoints (Equation 3); Statistical analysis (Equation 4, bootstrap) |
| 15 | How indeterminate index test or reference standard results were handled | No indeterminate index results (continuous scores); undated cancers analysed as a separate group |
| 16 | How missing data were handled | No missing scores; benign patients without 1 year of follow-up excluded from the primary benign denominator and included in a sensitivity analysis |
| 17 | Analyses of variability, prespecified vs exploratory | Methods, Comparators and endpoints; Statistical analysis; Results (subgroups); Supplementary Tables S1, S3, S4, S6, S7 |
| 18 | Intended sample size and how it was determined | Methods, Statistical analysis (fixed by public datasets; power calculation) |
| 19 | Flow of participants, using a diagram | Methods, Data and Table 1 give the number at each stage (Figure 1 shows the study workflow; all released patients were included) |
| 20 | Baseline demographic and clinical characteristics | Table 1 |
| 21a | Distribution of severity of disease in those with the target condition | Results, Where the misses occurred (nodule size, time to diagnosis); Supplementary Table S5 |
| 21b | Distribution of alternative diagnoses in those without the target condition | Not available in the public releases (benign patients have no further diagnosis) |
| 22 | Time interval and clinical interventions between index test and reference standard | Methods, Data (time from scan to diagnosis); Results, Figure 3B |
| 23 | Cross tabulation of index test results by reference standard | Table 2 (misses among 144 cancer patients; rule-out among 722 benign patients) |
| 24 | Estimates of diagnostic accuracy and their precision | Results; Table 2 (exact 95% confidence intervals) |
| 25 | Adverse events from performing the index test or reference standard | Not applicable (retrospective analysis of existing images) |
| 26 | Study limitations | Discussion, limitations paragraph |
| 27 | Implications for practice | Discussion; Conclusion paragraph |
| 28 | Registration number and name of registry | Not registered; protocol frozen internally before analysis (Methods, Study design and protocol) |
| 29 | Where the full study protocol can be accessed | Data availability (code repository; link on the title page) |
| 30 | Sources of funding and other support; role of funders | Title page (no funding) |
