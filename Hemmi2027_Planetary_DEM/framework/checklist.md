# Check selection by measurement

Use the profile matrix, then freeze the required set before examining scores. The prompts have no universal numerical thresholds. For M01 an ensemble may document dependence and sensitivity. An ensemble narrower than a tolerance alone cannot establish independence or exclude common bias.

**A01 · Freeze quantity, unit and sign**  
Required for every use. Write the operator and sign, then identify its unit. Write the operator and sign, then identify its unit.

**A02 · Map domain and epoch**  
Required for every use. Draw the valid polygon and record acquisition epochs. Draw the valid polygon and record acquisition epochs.

**A03 · Specify support and operator**  
Required for every use. Specify weights at the footprint, endpoints or facets. Specify weights at the footprint, endpoints or facets.

**A04 · Set tolerance and risk rule**  
Required for every use. Declare the bound, direction and handling of a straddling interval. Declare the bound, direction and handling of a straddling interval.

**A05 · State detectable effect and consequences**  
Require when missed events or false positives have asymmetric cost. State detectable effect and consequences. Retain effect in target units for each relevant stratum.

**B01 · Identify detector and readout mode**  
Require when detector readout changes the time model. Identify detector and readout mode. Retain sensor log for each relevant stratum.

**B02 · Measure directional point spread**  
Require when optical transfer limits separable relief. Measure directional point spread. Retain width in pixels for each relevant stratum.

**B03 · Bound read noise and quantisation**  
Require when dark terrain approaches the sensor floor. Bound read noise and quantisation. Retain SNR and bits for each relevant stratum.

**B04 · Check timing against a clock**  
Require when timing drift could move a ray beyond tolerance. Check timing against a clock. Retain offset in ms for each relevant stratum.

**B05 · Test calibration stability between sessions**  
Require when calibration epochs span thermal changes. Test calibration stability between sessions. Retain drift in pixels for each relevant stratum.

**C01 · Measure motion and defocus spread**  
Require when exposure motion broadens a target edge. Measure motion and defocus spread. Retain blur in pixels for each relevant stratum.

**C02 · Test residuals against row time**  
Require when residuals vary with detector line. Test residuals against row time. Retain shift in pixels for each relevant stratum.

**C03 · Compare original and compressed frames**  
Require when quantization could displace a matched feature. Compare original and compressed frames. Retain tie displacement in pixels for each relevant stratum.

**C04 · Map saturation and missing data**  
Require when saturated or absent samples intersect the target. Map saturation and missing data. Retain invalid fraction for each relevant stratum.

**C05 · Verify crop and resampling transforms**  
Require when cropping changes the ray origin or scale. Verify crop and resampling transforms. Retain round trip in pixels for each relevant stratum.

**D01 · Map local footprint**  
Require when incidence varies appreciably across the feature. Map local footprint. Retain GSD in m for each relevant stratum.

**D02 · Stratify intersection strength**  
Require when convergence varies over the target. Stratify intersection strength. Retain angle in degrees and baseline ratio for each relevant stratum.

**D03 · Count usable rays after masking**  
Require when masking can remove an essential stereo partner. Count usable rays after masking. Retain views per patch for each relevant stratum.

**D04 · Map unseen surfaces**  
Require when occlusion could hide the inferred boundary. Map unseen surfaces. Retain area fraction for each relevant stratum.

**D05 · Perturb weak network directions**  
Require when bearing-only geometry leaves weak directions. Perturb weak network directions. Retain target shift for each relevant stratum.

**E01 · Verify sensor projection across relief**  
Require when camera approximations vary with elevation. Verify sensor projection across relief. Retain image residual in pixels for each relevant stratum.

**E02 · Compare focal length and principal point to calibration**  
Require when interior parameters are estimated or transferred. Compare focal length and principal point to calibration. Retain offset in pixels for each relevant stratum.

**E03 · Map residuals by radius**  
Require when a radial distortion field could deform relief. Map residuals by radius. Retain distortion in pixels for each relevant stratum.

**E04 · Test parameter coupling under alternate calibrations**  
Require when self-calibration may absorb a surface trend. Test parameter coupling under alternate calibrations. Retain correlation and target shift for each relevant stratum.

**E05 · Split calibration by session**  
Require when sessions differ in focus or camera state. Split calibration by session. Retain parameter drift for each relevant stratum.

**F01 · Check pose against unused observations**  
Require when absolute pointing controls placement. Check pose against unused observations. Retain metres and degrees for each relevant stratum.

**F02 · Propagate timing and boresight errors**  
Require when time or mounting uncertainty shifts the footprint. Propagate timing and boresight errors. Retain pose shift for each relevant stratum.

**F03 · Inspect tie tracks and rejected matches**  
Require when automated matching or culling selects network support. Inspect tie tracks and rejected matches. Retain outlier map for each relevant stratum.

**F04 · Identify unconstrained modes after priors**  
Require when pose priors may leave an unconstrained mode. Identify unconstrained modes after priors. Retain rank and gauge for each relevant stratum.

**F05 · Map weighted residuals by flight line**  
Require when scan offsets could imitate topography. Map weighted residuals by flight line. Retain standardised residual for each relevant stratum.

**G01 · Test correspondence on reserved features**  
Require when image correspondences determine view agreement. Compare predicted and observed positions in withheld views on the fixed mask.

**G02 · Check triangulation or predicted range**  
Require when rays are intersected to estimate depth. Check triangulation or predicted range. Retain range bias in m for each relevant stratum.

**G03 · Map depth consistency across views**  
Require when redundant views offer independent range predictions. Map depth consistency across views. Retain depth spread for each relevant stratum.

**G04 · Separate occlusion from low texture**  
Require when weak texture could be confused with occlusion. Separate occlusion from low texture. Retain valid fraction by class for each relevant stratum.

**G05 · Test retained error versus rejection**  
Require when rejection changes completeness or tail risk. Test retained error versus rejection. Retain risk and coverage for each relevant stratum.

**H01 · Vary reflectance law**  
Require when a scattering law determines local relief. Vary reflectance law. Retain height difference for each relevant stratum.

**H02 · Check illumination and cast shadows**  
Require when shadow edges or illumination determine correspondence. Overlay shadow boundaries under each illumination separately and look for duplicated rims.

**H03 · Perturb albedo separately from relief**  
Require when albedo and local normals are jointly ambiguous. Perturb albedo separately from relief. Retain slope change for each relevant stratum.

**H04 · Mask specular or transparent areas**  
Require when glints contaminate a radiometric fit. Mask specular or transparent areas. Retain coverage change for each relevant stratum.

**H05 · Test motion and regularisation assumptions**  
Require when a prior or temporal constraint fills weakly seen relief. Test motion and regularisation assumptions. Retain target sensitivity for each relevant stratum.

**I01 · Test metric scale**  
Require when scale affects the result. Identify the scale source. Test reserved lengths after fitting, or compare distances with independent control at the relevant scale without refitting orbital geometry.

**I02 · Test control distribution and weights**  
Require when control weights or distribution anchor the solution. Test control distribution and weights. Retain control covariance for each relevant stratum.

**I03 · Check datum and epoch against independent positions**  
Require when absolute placement is claimed. Compare held-out body-fixed coordinates at the stated epoch without re-alignment.

**I04 · Verify vertical or body axes**  
Require when the datum or body axes affect reported components. Rotate a known axis into the declared frame and verify sign and vertical.

**I05 · Propagate scale and pose parameters**  
Require when a fitted scale or orientation enters a derivative. Propagate scale and pose parameters. Retain transformation covariance for each relevant stratum.

**J01 · List freedoms and test quantity invariance**  
Require when a free transform could absorb the target quantity. Construct a displacement invisible to the comparison. Evaluate its effect on the quantity.

**J02 · Vary starting pose and overlap**  
Require when a registration depends on approximate starting pose. Vary starting pose and overlap. Retain transform spread for each relevant stratum.

**J03 · Separate fitting and scoring regions**  
Require when the same region might be used for fitting and scoring. Separate fitting and scoring regions. Retain overlap and residual map for each relevant stratum.

**J04 · Compare raw and registered errors on the same mask**  
Require when alignment is allowed before comparison. Compare raw and registered errors on the same mask. Retain RMS in m for each relevant stratum.

**J05 · Inject a known displacement before correction**  
Require when registration could remove real displacement. Apply a known shift before registration and recover it outside the fitting region.

**K01 · Specify depth and surface crossing**  
Require when multiple intersections occur on a ray. Specify depth and surface crossing. Retain surface definition for each relevant stratum.

**K02 · Vary meshing and interpolation settings**  
Require when interpolation or tessellation modifies relief. Vary meshing and interpolation settings. Retain target shift for each relevant stratum.

**K03 · Report valid area and tolerance completeness**  
Require when site completeness is claimed. Report valid area and tolerance completeness. Retain fractions of domain for each relevant stratum.

**K04 · Test response at the target scale**  
Require when resolution approaches a feature width or baseline. Sweep smoothing on finer terrain. For a directional claim, compare relief and offsets along well-registered profiles that resolve the target scale.

**K05 · Perturb boundaries and hole filling**  
Require when a measured boundary touches filled data. Perturb boundaries and hole filling. Retain volume or area shift for each relevant stratum.

**L01 · Map signed residuals and doming**  
Require when a coherent signed displacement could pass a global RMS. Map signed residuals and doming. Retain trend in m for each relevant stratum.

**L02 · Test scale drift between regions**  
Require when scale may drift across long traverses. Test scale drift between regions. Retain local scale ratio for each relevant stratum.

**L03 · Compare directional variograms**  
Require when directional covariance affects a difference. Compare variograms by azimuth and lag with pair counts.

**L04 · Measure seams across blocks**  
Require when a feature crosses a mosaic seam. Measure seams across blocks. Retain step in m for each relevant stratum.

**L05 · Stratify tails by terrain and outliers**  
Require when extreme slopes or outliers control risk. Stratify tails by terrain and outliers. Retain quantiles and counts for each relevant stratum.

**M01 · Trace all reference roles through fitting and tuning**  
Required for every use. Trace each reference unit by ID through control, training, tuning and evaluation. Trace each reference unit by ID through control, training, tuning and evaluation.

**M02 · Quantify reference resolution and uncertainty**  
Require when reference precision competes with the tolerance. Quantify reference resolution and uncertainty. Retain reference budget for each relevant stratum.

**M03 · Separate bias and scatter with masks**  
Require when a signed bias can hide in reported dispersion. Separate bias and scatter with masks. Retain mean SD RMSE and count for each relevant stratum.

**M04 · Check covariance and empirical coverage on reserved units**  
Require when an interval is used for a population decision. Check covariance and empirical coverage on reserved units. Retain coverage by region for each relevant stratum.

**M05 · Apply the declared limit to the correct statistic**  
Required for every use. Compare the specified statistic and its interval with the declared limit. Compare the specified statistic and its interval with the declared limit.

**N01 · Test lengths and dimensionless shape ratios**  
Require when a dimension or ratio is reported. Repeat identical endpoint selection on independent geometry. Compare lengths or ratios.

**N02 · Vary defining features or base**  
Require when feature location or the base affects the result. Vary rim picks for diameter, rim and floor definitions for depth, or boundary and base for volume. Propagate endpoint uncertainty for fixed lengths.

**N03 · Compare derivatives and roughness at matched support**  
Require when a gradient or roughness is inferred. Match masks and baseline. Fix registration and endpoints independently or propagate their uncertainty. Report median signed and P95 absolute slope errors. For roughness, compare RMS detrended heights with identical windows and detrending.

**N04 · Include cross-epoch covariance and stable-region checks**  
Require when a difference between epochs is claimed. Propagate both epoch covariances including cross-terms and inspect stable terrain.

**N05 · Recompute physical inputs jointly under perturbation**  
Require when gravity or another physical field enters the result. Recompute gravity and normals for the same perturbed shape and spin.

**O01 · Record input hashes and usage rights**  
Required for every use. Record product identifier, version, hashes where available and access rights. Record product identifier, version, hashes where available and access rights.

**O02 · Record software and settings**  
Require when settings influence reconstruction or scoring. Record software and settings. Retain version list for each relevant stratum.

**O03 · Rerun from saved seeds and intermediate products**  
Require when stochastic stages can affect acceptance. Rerun from saved seeds and intermediate products. Retain result spread for each relevant stratum.

**O04 · Publish split definitions where permitted**  
Require when reserved and training populations need traceability. Publish split definitions where permitted. Retain split manifest for each relevant stratum.

**O05 · Log attempted and failed cases**  
Require when failed candidates might be omitted from a comparison. Log attempted and failed cases. Retain failure fraction for each relevant stratum.

**ML01 · Test raw metric or relative output and local drift**  
Require when a model predicts relative or metric geometry. Test raw metric or relative output and local drift. Retain scale and shift for each relevant stratum.

**ML02 · Identify weights and training domains**  
Require when training history affects the intended domain. Identify weights and training domains. Retain model provenance for each relevant stratum.

**ML03 · Hold out domains and stratify errors**  
Require when the new body differs from the training population. Hold out domains and stratify errors. Retain grouped error for each relevant stratum.

**ML04 · Mask predicted geometry without ray support**  
Require when inferred surfaces extend outside observed rays. Mask predicted geometry without ray support. Retain unsupported fraction for each relevant stratum.

**ML05 · Compare predicted poses and depths across views**  
Require when learned geometry combines views. Compare predicted poses and depths across views. Retain consistency map for each relevant stratum.

**ML06 · Separate view scores from geometric tests**  
Require when an appearance score is offered for geometric quality. Separate view scores from geometric tests. Retain held-out PSNR in dB for each relevant stratum.

**ML07 · Vary extraction and fusion choices**  
Require when a field or splat representation is converted to a surface. Vary extraction and fusion choices. Retain mesh displacement for each relevant stratum.

**ML08 · Test confidence against held-out errors**  
Require when confidence controls masking or selection. Test confidence against held-out errors. Retain calibration by bin for each relevant stratum.

**ML09 · Trace training, mask and test overlap**  
Require when training and evaluation regions might overlap. Trace training, mask and test overlap. Retain leakage record for each relevant stratum.

**ML10 · Repeat with changed seeds or weights**  
Require when seed sensitivity affects selection. Repeat with changed seeds or weights. Retain target spread for each relevant stratum.

**ML11 · Match supervision and compute for comparisons**  
Require when performance is attributed to an algorithm comparison. Match supervision and compute for comparisons. Retain input and cost record for each relevant stratum.