# Slope use conditional on the published smoothing width

Kirk et al. (2021), https://doi.org/10.3390/rs13173511, USGS NGATE + AATE. Use the printed optimum smoothing width in stereo-channel ground sample distances. A smaller width meets a tighter requirement. This threshold was chosen after reading the paper. It has no mission authority.

Domain | Source | Width | M05 at 15 | P4 use under this requirement
---|---|---:|---|---
Pair, full | Table 3 p. 18 | 15.99 | fail | not supported
Triplet, full | Table 3 p. 18 | 13.34 | pass | undetermined
Triplet, smooth east | Table 2 p. 13 | 16.20 | fail | not supported

The two domains share one triplet. East / full = 16.20 / 13.34 ≈ 1.21. Table 2 (East, All, West) gives product divided by matching error of 16.19, 13.34 and 11.32. The apparent All–West mix-up is consistent with the log-slope check in Text S5 (−0.294 versus the source’s −0.299, compared with −0.193 using the printed row). Use Table 3 for the full site. No cell was replaced. With East withheld, its M05 and P4 are undetermined.

Pages 10 and 29 describe a likely low bias of about 10% from omitting edge trimming. Applying 6–12% illustratively to each printed width gives full 14.2–15.2 and east 17.2–18.4. The ratio cancels only a common multiplier. The intervals are scenarios, not confidence bounds. The full-site width screen at 15 can change. Only the printed numbers separate the domains for 13.34 ≤ T < 16.20.

M05 evaluates the published filter sweep as sensitivity evidence. Metadata alone would leave the eastern use undetermined. The sweep does not establish gain and phase (K04), local slope errors (N03) or their spatial dependence (L03). Figure 7 compares RMS slopes on a 50 m baseline. A local slope tolerance would require a separate assessment.
