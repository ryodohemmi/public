# Running the checker

Run commands from the [package root](../README.md). Keep tables/source/Table4.csv in its original location. See the [reproduction instructions](../README.md#reproduction), [local inputs](../INPUTS.md), [license](../LICENSE.txt) and [source credits](../THIRD_PARTY.md).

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

## Using the v1.0.0 forms

Use the R4 entry in release_record.csv to document the distribution of source samples, interpolation, search radius, weights and filled cells. Report unavailable information explicitly. The partial examples describe what this review recorded. They do not establish that a producer omitted information. With the source points held fixed, varying the gridding settings tests sensitivity. Check accuracy separately against independent observations at the intended baseline.

Use the evidence type column on the decision sheet for the schema term applicable to each check. Record the evidence link and whether independent observations were required. For a percentile of absolute errors, the same segments and weights must be used when applying a uniform reference error bound. RMS and LE90 alone cannot supply that bound.

The three HRSC records apply a retrospective condition on the published smoothing width only. The two failures refer to that condition. All three local slope errors remain undetermined. See examples/HRSC.md.

When describing a check, distinguish a point withheld from the image adjustment from a height reference used to constrain it. For a trajectory tied to a basemap, record which positions were identified directly and how intermediate positions were estimated. A comparison in that frame can miss an offset shared with the map.

For a crater density, record how the surveyed area was defined, including the sphere radius or mesh version and mask. For measurements on a projected image, identify the surface used for projection and inspect the same feature in source views with different emission angles. For laser comparisons, state whether the scans were aligned to one another or fitted individually to the model under test.
