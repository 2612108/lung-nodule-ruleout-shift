# Bài 8 – mock review round 2 (fresh paper-reviewer agent), Clinical Radiology, 06/12/2026
Recommendation: MAJOR REVISION. Verified and addressed (post hoc analyses marked in Table S6):
3.1 outcome mismatch -> dated-cancer analysis reported (13/118 CNN), size x timing table S7, 5/94 non-significance wording, abstract "under the released labels". NLST timing linkage impossible (LUNA25 release has no dates; NLST clinical data need CDAS) -> limitation.
3.2 Lung-RADS practice -> post hoc combined rule + within Lung-RADS >=3 (results/w12_combined.json), Discussion rewritten. Kept descriptive to stay distinct from bài 4.
3.3 size measured differently -> automatic size applied to DLCS (w11_autosize.json; R2/R3/subgroups rerun = w678_autosize.json); limitation added (box vs auto r=0.68).
3.4 consistent cohort -> dated cohort reported; all-benign denominator in Table 2 note.
3.5 abstract now gives fold-specific ranges for both models.
3.6 protocol commit e62c917 cited; Table S6 status of each analysis; repo shared with reviewers (public on submission per user rule).
3.7 Fig 3 vs text fixed (12.1–14.4%); R5a all m in Table S3; R4 pooled described; bootstrap thresholds fixed stated.
3.8 no external pretrained model with OOF development scores -> limitation (LUNA25 official baseline exists only as exploratory, protocol §4).
3.9 technical details + library versions added. 3.10 novelty softened.
Minor: US spelling, P format, Table 2 merged comparators + CIs, long sentences split, refs LTWA/letter fixed. Not done: Table 1 Lung-RADS/race/manufacturer for LUNA25 (not released).
