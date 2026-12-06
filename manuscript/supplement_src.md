# Supplementary material

Do rule-out thresholds for artificial intelligence lung nodule scores transfer between screening populations? A prespecified external test

**Table S1** Missed cancer patients by subgroup for the primary threshold (R0, α = 5%) on DLCS.

| Subgroup | CNN misses | FMCIB misses |
|---|---|---|
| Female | {{csg_sex_Femal}} | {{fsg_sex_Femal}} |
| Male | {{csg_sex_Male}} | {{fsg_sex_Male}} |
| White | {{csg_race_Cauca}} | {{fsg_race_Cauca}} |
| Black or African American | {{csg_race_Black}} | {{fsg_race_Black}} |
| GE scanner | {{csg_manufacturer_GE}} | {{fsg_manufacturer_GE}} |
| Siemens scanner | {{csg_manufacturer_Sieme}} | {{fsg_manufacturer_Sieme}} |
| One annotated nodule | {{csg_n_nodules_1}} | {{fsg_n_nodules_1}} |
| Two or more annotated nodules | {{csg_n_nodules_>=2}} | {{fsg_n_nodules_>=2}} |

Values are missed/cancer patients (percentage). Subgroups are small; results are descriptive.

**Table S2** Primary threshold (R0) at nominal miss rates of 2% and 10%.

| Model, α | Misses | Benign rule-out |
|---|---|---|
| CNN, 2% | {{cR0_2}} | {{cR0_2ro}} |
| CNN, 10% | {{cR0_10}} | {{cR0_10ro}} |
| FMCIB, 2% | {{fR0_2}} | {{fR0_2ro}} |
| FMCIB, 10% | {{fR0_10}} | {{fR0_10ro}} |

**Table S3** Head retraining (R5a, FMCIB) versus the paired threshold-only control: mean held-out miss rate / mean benign rule-out across 1000 draws (α = 5%; half of m fits the head, half sets the threshold).

| m | Pooled head (weight 1) | Pooled head (weight 5) | Penalized head | Threshold only |
|---|---|---|---|---|
| 400 | {{r5_R5a_pool1_400}} / {{r5_R5a_pool1_400ro}} | {{r5_R5a_pool5_400}} / {{r5_R5a_pool5_400ro}} | {{r5_R5a_warm_400}} / {{r5_R5a_warm_400ro}} | {{r5_R4_half_source_400}} / {{r5_R4_half_source_400ro}} |
| 600 | {{r5_R5a_pool1_600}} / {{r5_R5a_pool1_600ro}} | {{r5_R5a_pool5_600}} / {{r5_R5a_pool5_600ro}} | {{r5_R5a_warm_600}} / {{r5_R5a_warm_600ro}} | {{r5_R4_half_source_600}} / {{r5_R4_half_source_600ro}} |
| 800 | {{r5_R5a_pool1_800}} / {{r5_R5a_pool1_800ro}} | {{r5_R5a_pool5_800}} / {{r5_R5a_pool5_800ro}} | {{r5_R5a_warm_800}} / {{r5_R5a_warm_800ro}} | {{r5_R4_half_source_800}} / {{r5_R4_half_source_800ro}} |
