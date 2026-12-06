# Bài 8 – blind mock review round 1 (paper-reviewer agent), target Clinical Radiology, 06/12/2026
Recommendation: MAJOR REVISION (not ready for external review).

## Major concerns (reviewer) and verification
1. Non-exchangeable scoring: DLCS = mean of 15 checkpoints, LUNA25 OOF = mean of 3 seeds. VALID (protocol D4 sensitivity, not yet run; needs GPU fold-matched re-scoring).
2. Outcome mismatch: DLCS cancers incl. 24 diagnosed >1 y and 26 undated; LUNA25 cancer definition/time window not stated; 1-year outcome 5/94 (P=0.51); benign denominator restricted (722/1469) but cancers not. VALID – reframe, state both definitions, co-primary horizon-matched outcome.
3. Wrong P value: FMCIB alpha=10% 18/144 reported P<.001 (that P tested against 5%); correct P vs 10% = 0.19. VERIFIED TRUE -> FIXED 06/12 (P now tested against each nominal level; Discussion sentence rewritten). Marginal vs conditional guarantee and multiplicity: VALID, to address.
4. Lung-RADS comparison: need rule-out within Lung-RADS 3/4A and size bands; Lung-RADS source/version; Brock/public model; explain 49.7% (R0) vs 51.5% (matched, threshold at upper end of the gap between the 24th and 25th cancer score). VALID. Caution: within-Lung-RADS analysis overlaps bài 4 (AJR) – keep distinct.
5. "400–600 patients" not supported as stated: R4-local never violates the miss target; the issue is yield; 7.5% tolerance unjustified; no percentile bands. VALID – redefine criterion, report bands, express as number of local cancers.
6. Prevalence result is true by construction; no calibration curves/slope/intercept; EM estimate not reported; R1c FMCIB degenerate. VALID – reframe as expected consequence, add calibration + EM values (w4_transfer.json has them).
7. Generalizability: two in-house models, one site; temper title/conclusion; discuss 1 vs >=2 nodules (17/70 vs 7/74). VALID.
8. Reproducibility: protocol timestamp (git commit e62c917), model details, checklists, software versions. VALID.

## Minor
- E-mail truncated in docx ("edu.v"): TRUE (markdown '*' parsing) -> FIXED.
- "&lt;" entities: artefact of the text extraction only, not in the docx.
- 9/144 = 6.25% shown as 6.2% (rounding); Table 1 gaps; no flow diagram; keyword with "of" (FIXED -> Mass screening); refs 27–28 do not support the sentence (to fix); Fig 2 label overlap; Fig 3 CNN only.
