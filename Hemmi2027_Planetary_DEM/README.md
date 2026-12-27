# Planetary terrain release records and measurement checks

Ryodo Hemmi · ISAS/JAXA · [ORCID](https://orcid.org/0000-0002-9638-6926)

This research package provides a checker, reporting forms, seven worked records, study comparison tables, plotting scripts and retrieval logs for assessing the evidence behind geological uses of planetary elevation models. The examples cover two lunar terrain products and stereo mapping at Jezero crater on Mars. The checker records what the supplied evidence supports. It does not establish independent terrain accuracy.

## Start here

| Goal | Entry point |
|---|---|
| Record a proposed use | [Editable release forms](framework/release_forms.docx) · [print copy](framework/release_forms.pdf) · [user report](framework/user_report.csv) |
| Check a release | [Checklist](framework/checklist.md) · [seven decisions](framework/examples/outcomes.csv) · [Jezero example](framework/examples/HRSC.md) |
| Trace a reported value | [Study references](SOURCES.csv) · [software versions and data identifiers](#software-and-data-versions) · [credits and terms](THIRD_PARTY.md) · [local inputs](INPUTS.md) |

This independent research resource accompanies *Which Geological Measurements Can a Planetary Elevation Model Support? A Critical Review of Image-Derived Topography and Its Validation*. Release v1.0.0 identifies the review materials. The separate value v09 in framework_version identifies the checker schema. The proposed workflow benchmarks in Section 7.2 and Online Resource 1, Text S8 are a research agenda. This archive contains reporting tools and published examples. It contains no new benchmark measurements or simulated images. Tables 5 and 7 are explanatory. Table 6 compares earlier guidance with the proposed use record.

## Rights and citation

Apache-2.0 applies to the original Python code. CC BY 4.0 applies to original documentation, forms, examples and table designs. Individual facts, upstream metadata, license texts and third-party rights are outside these grants. See LICENSE.txt and THIRD_PARTY.md. The numerical input for Figure 2 and the populated comparison for Table S8 are excluded. INPUTS.md explains how to supply them locally.

For reuse, cite Ryodo Hemmi, *Planetary terrain release records and measurement checks*, release v1.0.0, with the archive DOI or commit used. Preserve study and mission credits. The two licenses have separate scopes even when this directory is hosted inside a larger repository.

## Reproduction
Use CPython 3.12. From the package root install the tested dependency set with python -m pip install --require-hashes -r requirements.lock in a clean environment. The shorter requirements.txt lists direct dependencies only. Run from the extracted root.

    python framework/test_assess.py
    python framework/assess.py
    python figures/source/draw.py

The default run evaluates seven files. Compare framework/build/decisions.json with framework/expected_decisions.json and inspect framework/examples/outcomes.csv. Check the printed HRSC comparison and its limits in framework/examples/HRSC.md. LROC examples identify posting, while both slope decisions remain open. No numerical wall-angle conversion is justified by the release statistics. No terrain analysis was performed. By default the plotter generates Figures 1, 3, 4 and S1. See INPUTS.md for Figure 2 and Table S8. Figure 4 illustrates the distinction between section depth and a slope on fixed endpoints. To draw it separately, run python figures/source/draw_Fig4.py from the archive root. The plotting coordinates are schematic and carry no physical units. Other review tables are in tables/source. Keep this directory with the framework. The checker reads the five-column Table4.csv directly.

## Record a claim
1. Use framework/release_forms.docx or the blank CSVs. Keep native adjustment logs. In a release inventory distinguish supplied, partial, not_evaluated, not_computed, not_recoverable and not_applicable. Describe omissions in exceptions. An unknown version is not a confirmed release. The dated LROC records refer to documentation snapshots.
2. Freeze a measurement_requirements_template.csv row for each assessment_id, including product_id, version, measurand_id, reference and profile. For report, use only A01 and identify a quantity without judging its performance. For use, require A01 A02 A03 A04 M01 M05 O01, every starting check for the profile in Table 4 and any additional checks the question demands. Use separate assessments for distinct statistics, units or limits. Use assessment_template.json or CSV. Use framework_version v09. CSV evidence types are separated by spaces. Dates are ISO calendar dates. UTF-8 BOM is accepted.
3. Use the exact operator code le or ge in decision_rule and in the quantitative M05 row. Describe the statistical definition separately in uncertainty_requirement. Only nonnegative limits are supported. Keep the units identical. A complete interval must lie on the passing side including equality. A valid interval wholly outside fails even if mislabeled inconclusive or not_evaluated. A straddling interval cannot pass. Metadata alone cannot verify performance. For genuine qualitative equality only, use categorical, unit category, tolerance none and nonnumeric labels. Never encode a numerical limit as prose. A person must check the meaning of the fields.
4. Supply reference_roles.csv for every substantive pass (including sensitivity, theory and internal comparisons). The role must be held_out, comparison, control, training, model or internal. The independent_for field keys the measurement even when independence is not claimed. Only held_out can support an independence claim. A missing or inconsistent role blocks a substantive pass. A valid adverse comparison still fails. Definition checks may use metadata alone. Keys are product, product_version, source and independent_for (the exact measurand_id). Match evidence_ref to source or evidence_link. Record held_out status, actual withheld_units, shared_priors and training_use. Mark the last two none only when justified. Separate subsets are necessary where roles differ. A conflict cannot support an independence claim. An adverse result on an applicable comparison remains a failure of that comparison, even if dependent. A user must separately establish comparability, acceptable reference uncertainty and coverage. An external absolute error cannot be inferred from discrepancy alone.
5. Set contradiction to none except for fail_by_construction. Use demonstrated for a documented logical incompatibility with theory, notes and next_check on a categorical premise. Use absent_evidence for absence, which cannot refute the claim. Record the latter as not_evaluated in new assessments. Use a separate premise for logical failures in numeric studies. Exclusions require reasons and another signatory. Date an exempt row on the signed assessment snapshot date, with approval_date equal to date. Retain earlier decisions in the version history. Required exemptions block support. Optional passes cannot offset required failures. Inspect recorded, effective, missing, overrides, conflicts and undetermined_reason.
6. Use combine on a list of distinct result records for the same product and version. Check linkage to a single claim and completeness first. Pass all components. Empty input is undetermined. Unlabeled strings, repeated identifiers and mixed products are invalid. The tool cannot verify the truth of supplied evidence, detect intentionally omitted history or determine which extra checks matter. Regression fixtures in framework/regression.json are synthetic, separate from scientific examples.

    python framework/assess.py --requirements framework/examples/requirements.csv --roles framework/examples/reference_roles.csv framework/examples/SHACKRDGE02_use.json

Run from the extracted root. JSON Schema verifies row structure. The Python code performs cross-record checks. Failure to parse a record is distinct from a scientific decision.


For a limit on product error, propagate a defensible bound on reference error into the interval for the stated statistic before testing it (Section 6.2). Without such a bound, an exceedance establishes only that the difference exceeds its limit.

## Reading the results
At a retrospective limit of 15 stereo-channel GSD, the pair fails the width check and the full triplet passes it. The printed eastern entry of the same triplet fails. Local slope accuracy remains unresolved in all three. See framework/examples/HRSC.md. The file framework/expected_decisions.json is a regression snapshot of the software output, not independent truth. outputs/decisions.json is the same snapshot. Separate assertions in test_assess.py specify the example outcomes. S8b and S8c use synthetic complete positive records without registration. Neither can support a use. A human must verify the evidence, the assignment of every role and any claimed logical contradiction.

## Literature retrieval and forms
search/crossref.csv gives source order, DOI and returned score for Table S3. search/openalex.csv gives seed, rank and identifiers for the retrieved forward links. These discovery records do not define inclusion. Table S4 study numbers join to Table S5. The last column in Table 4 pairs each code with a label. The checker reads the first token of each comma-separated item. Record external controls by component. See Table S1 and framework/jigsaw_report.csv before completing the compact form. Retire checks used in revision. If an independent check is required but unavailable, keep it unevaluated and preserve any failure for the version that was tested.

## Minimum reporting by users

Use framework/user_report.csv once per derivative, area and baseline. The five prompts in Section 6.1 do not require rerunning the producer’s adjustment. Unknown source quality remains unknown. This reporting aid does not replace Table 4 for an assessment.

## Interpreting the Jezero example

An eastern/site width ratio of 1.21 survives a common multiplicative bias. Omitted edge trimming may bias widths low by about 10% and need not affect both domains equally. The threshold of 15 applies only to printed widths. Our M05 evidence type is sensitivity because the comparison varies the width of the filter on a finer surface and selects the minimum dispersion. A catalog entry without that experiment would be metadata. Labeling the eastern width metadata makes the use undetermined. The code cannot verify the label. See framework/examples/HRSC.md and Text S5.

In framework/examples/reference_roles.csv the two lunar roles record the same source used for control and comparison. The independent_for key names the measurement only. Neither role qualifies as held_out.

## Applying the checks

For each profile, the starting IDs in Table 4 are mandatory. The condition column guides selection outside that minimum. For a required ID, select a procedure suited to the source and measurement before inspecting the result. An approved exclusion records an omission and cannot pass a required check. Use the updated I01, N02 and K04 procedures in checklist_master.csv. A single endpoint pair cannot establish response over a wall. Document direction, footprint, spacing, registration and coverage for profiles. If the evidence is insufficient, leave the check open.

The two lunar use records now verify the declared quantity and decision rule (A01 and A04) against the review requirements. These are definition checks only. The other eight checks remain unevaluated. O01 distinguishes the reported product identity from a verified release record. The separate reporting records identify posting. The five use decisions are unchanged. The equal bounds on the Jezero widths encode the published numbers alone. The illustrative range for the full triplet (14.2–15.2) crosses the limit and carries no confidence level.

The first page of each OpenAlex response followed the returned default order, most cited (age-adjusted) first. See search/openalex_order.json. The two saved pages do not establish which search first identified a cited work.

## Scope of this snapshot

The review traces how a reference surface can enter a solution through registration, scale recovery or map annotation. When using the forms, describe each role before interpreting a residual. For small bodies, identify the model version, the geometry used for area estimates and the transformations applied to any comparison scans. Retrieval logs preserve the original search results, including records that the article does not cite. Release v1.0.0 includes the source for Figure 4. The script checks the sampled heights, section depths and gradients shown in the illustration. Existing PEPS identifiers are stable across versions. LAURA2020 and SPEYERER2026 identify two additional sources. All seven example decisions and the checker are unchanged.

## Software and data versions

The checks run on recorded evidence. The Python tests require neither ASP nor ISIS and produce no new terrain model. Use [SOURCES.csv](SOURCES.csv) to locate the releases, product files and studies. The version notes below apply to the cited examples.

- **Ames Stereo Pipeline 3.8.0** ([Alexandrov et al. 2026](https://doi.org/10.5281/zenodo.25428293)). For a line-scan adjustment, log the build, camera state, anchor distribution, sampling intervals, losses and weights. The [anchor uncertainty](https://github.com/NeoGeographyToolkit/StereoPipeline/blob/3.8.0/docs/tools/jitter_solve.rst#L407-L415) is supplied in meters and converted to pixels with the local ground sample distance at each anchor. Earlier builds could apply the input directly in pixels. Check the [release notes](https://github.com/NeoGeographyToolkit/StereoPipeline/blob/3.8.0/docs/news.rst#L195-L199) before comparing runs. In the [CTX example](https://github.com/NeoGeographyToolkit/StereoPipeline/blob/3.8.0/docs/tools/jitter_solve.rst#L861-L886), inspect the residual in areas of sparse MOLA control and possible mosaic seams.
- **ASP shape from shading.** [Record the brightness weights](https://github.com/NeoGeographyToolkit/StereoPipeline/blob/3.8.0/docs/sfs_usage.rst#L2217-L2252) with the output of `--save-variances`, which replaces the obsolete `--estimate-height-errors`. Each variance comes from the diagonal of the estimated parameter covariance matrix. Without weights accounting for brightness uncertainty, the square roots describe relative uncertainty only. They cannot supply an elevation uncertainty in meters.
- **ISIS 10.0.0** ([USGS Astrogeology Science Center 2026](https://doi.org/10.5066/P14F2NX4)). Record the [build and control files](https://github.com/DOI-USGS/ISIS3/tree/10.0.0/isis/src/control) with [jigsaw_report.csv](framework/jigsaw_report.csv). The file-level links in SOURCES.csv distinguish the weight, residual and covariance calculations within one software release.
- **LROC RDR** ([Robinson 2009](https://doi.org/10.17189/1520341)). In [volume LROLRC_2001](https://pds.mcp.nasa.gov/data/index.html#/data/store/img/lunar_reconnaissance_orbiter/pds4/lroc/lro-l-lroc-5-rdr/LROLRC_2001/), locate NAC_DTM_ARISTARCH10 and NAC_DTM_SHACKRDGE02 under `DATA/SDP/NAC_DTM/` and the catalogue under `EXTRAS/SHAPEFILE/NAC_DTMS/`. Retain product-specific dates and identifiers alongside the collection citation.
- **Archive metadata.** Table S9 uses the [PDS4 Data Provider’s Handbook 1.27.0](https://doi.org/10.17189/xvwt-9h51) and public descriptions of [ISO 19115-1:2014](https://www.iso.org/standard/53798.html) and [ISO 19157-1:2023](https://www.iso.org/standard/78900.html). Compare the [lunar checklist](https://psdi.astrogeology.usgs.gov/moon/standards/data_checklist/) and the [analysis-ready data portal](https://stac.astrogeology.usgs.gov/docs/).

Tables follow the citation display of their own document. In the main article, Bland et al. (2021a) concerns Europa terrain and Bland et al. (2021b) supplies the Figure 2 network statistics. The latter appears as Bland et al. (2021) in Online Resource 1. The lunar Qian et al. (2025a) study likewise appears as Qian et al. (2025) in Table S8. Match the DOI across files. Plain-text tables use Unicode subscripts and superscripts for mathematical notation.

For viewing geometry, see [Laura et al. (2020), Figs. 3–7](https://doi.org/10.1029/2019EA000713). For illumination-dependent crater outlines, see [Speyerer et al. (2026), Fig. 10](https://doi.org/10.5140/JASS.2026.43.4.195). Their equatorial analogue comparison does not provide a correction factor for diameters fitted from polar terrain profiles. The original retrieval logs and the numbered study comparisons retain their original scope.
