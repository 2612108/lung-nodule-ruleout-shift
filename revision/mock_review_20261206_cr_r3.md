# Bài 8 – mock review round 3 (fresh agent), Clinical Radiology, 06/12/2026 — MAJOR REVISION
All numbers recomputed by reviewer matched. Addressed: beta-binomial (marginal conformal) test added (CNN P<.001, FMCIB .39);
matched-miss bootstrap with threshold re-selection (CIs now include 0 -> "neither ruled out more", not "fewer"); Lung-RADS 3 vs 4
split; abstract/highlights reframed around outcome definition; FMCIB wording "compatible with up to ~10%"; CNN details
(0.21 M params, weighted CE, batch 32); size method made consistent + Table 1 both sizes; Tolliday (abstract) dropped; spelling,
cover letter UK claim, figure labels/captions.
NOT fixable now (structural): external pretrained model with valid LUNA25 calibration scores (none: LUNA25 baseline/Sybil trained on
NLST/LUNA25); public timestamp of protocol (repo private until submission by user rule); prespecified Lung-RADS-conditional
threshold (would be post hoc and overlap bài 4); culprit-nodule adjudication (needs reader).
