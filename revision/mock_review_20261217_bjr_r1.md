# Mock review BJR r1 (17/12/2026, paper-reviewer agent, model fable) — Major revision (borderline reject)

Reviewer recomputed all CIs, P values, beta-binomial P and the 92% power: all reproduce.

| # | Point | Check | Action |
|---|---|---|---|
| 1 | Outcome-definition mismatch; ≤1-year result 5/94 not significant; Lung-RADS ≤2 also misses 24/144 | Correct | Table 3 (all / dated / ≤1 year × CNN, FMCIB, Lung-RADS ≤2, <6 mm; src/w16_outcome_defs.py); Abstract, Advances, Discussion made symmetric (LR≤2 4/94 within 1 year) |
| 2 | Only two in-house models; size-only score and combined rule listed in Table S6 but not reported | Correct (both had been cut for length) | Both reported again; limitation states no public pretrained model with OOF scores. No new model run (no speculative experiments). |
| 3 | Novelty limited; search undocumented | Partly | Search log in repository (lit/novelty_gate.md); wording "empirical external test" kept |
| 4 | "300 patients" is arithmetic; FMCIB local yield > oracle | Correct | Stated k = ⌊α(n₁+1)⌋ ≥ 1 needs ≥19 cancers; removed from Advances; oracle computed on all DLCS vs held-out subsets stated |
| 5 | Sens/spec/NPV; CIs for rule-out; Lung-RADS version vs v2022 citation; LR≥3 stratum | Correct | Miss = 1 − sensitivity, rule-out = specificity; NPV at DLCS prevalence; Table 3 benign CIs; comparator cites v1.1; combined rule reported |
| 6 | R2/R3 invalid by design still shown | Correct | Labelled "invalid by design" in Figure 1 and caption; kept for completeness (prespecified) |
| 7 | Multiplicity, slice thickness, Lung-RADS version claim wrong for FMCIB, FMCIB pretraining overlap | Correct | Multiplicity sentence restored; Lung-RADS version FMCIB difference stated; FMCIB pretrained on DeepLesion stated; slab result dropped for length (limitation kept) |
| 8 | Prespecification unverifiable; prior DLCS exposure | Correct | Prior DLCS scoring (discrimination study) disclosed; commit hash on title page |
| 9 | Calibration curves, EM prevalence failure, AUC CI method | Partly | EM overestimate linked to overestimated risk; AUC CI method stated; no new curves |
| minor | Words >3,000 incl. headings; Lung-RADS naming; 6.25→6.2 rounding; figure US spelling; "centreing"; Table S5 power row; Helsinki; Fig 2B y label; long sentences; STARD ref volume | Correct | All fixed (half-up rounding, 2,987 words body) |
