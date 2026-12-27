# Recreating two optional inputs locally

You can run all seven examples and the regression suite without either file. The plotter skips Figure 2 when its input is absent. Table S8 is an illustrative comparison and is never read by the checker.

Use a lawfully accessed copy of each source. Save a copy of each relevant template **outside this directory**. Keep the header, row labels, column order and UTF-8 comma-separated format. Enter numbers only in empty cells. Use a period for the decimal point and omit thousands separators. No data download, API key or publisher login is performed by the helper.

## Figure 2

Copy [Europa.input.csv](figures/source/Europa.input.csv). Refer to [Bland et al. (2021b in the article, 2021 in Online Resource 1), Table 1, PDF page 10](https://doi.org/10.1029/2021EA001935). For each of the four networks enter total RMS in pixels first (two decimals), then latitude, longitude and radius RMS in meters (one decimal each). Use the printed table for the final longitude, which differs from the abstract. The Voyager coordinate values describe residuals. The other rows describe uncertainties.

    python restore_inputs.py europa ../Europa.local.csv
    python figures/source/draw.py

The helper writes figures/source/Europa.csv. The plotting script writes Figure 2 alongside the other figures in figures/final.

## Table S8

Copy [TableS8.input.csv](tables/source/TableS8.input.csv). Fill the initial and refined columns in meters in the order below.

1. First four rows. [Jia et al. (2026)](https://doi.org/10.1016/j.actaastro.2025.09.068), Tables 5 and 7 (PDF pages 11 and 13). Use the RMSE column for LDEM and SfS-SI DEM for each profile. Keep the two printed decimals. Keep the exclusion note on the fourth row. Its printed RMS values exceed the corresponding reported maxima, so the review draws no inference from this row. Do not infer a correction from neighboring columns in Table 7.
2. Last two rows. [Qian et al. (2025)](https://doi.org/10.1016/j.icarus.2025.116494), Table 3 (PDF page 9). Use MAD for LOLA DEM and SS-SFS DEM for each dataset. Keep three decimals. Do not pool MAD with RMSE.

    python restore_inputs.py s8 ../TableS8.local.csv

The helper adds the original RMS or MAD labels and writes tables/source/TableS8.csv. The SHA-256 check tests agreement with the archived transcription, not the accuracy of a source. It rejects blanks, mismatches and overwrites. Files created locally have no additional redistribution permission. Keep them out of commits and public archives. Git ignore rules do not filter ZIP files.
