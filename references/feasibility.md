# Assess the feasibility of an observation

## Define the scientific test

Frame the research goal as a question a reviewer can evaluate. For interacting galaxies, ask whether models of the individual H I disks, convolved to the single-dish resolution, can reproduce both spectral peaks at distinct velocities and the spatial distribution of emission at neighboring positions.

Identify the strongest alternative explanation, the essential control, the predicted difference, the precision needed to resolve it, and the outcomes that would remain ambiguous. Justify each threshold with physics, statistics, or published evidence.

## Check each requested target or candidate

1. **Verify the target.** Cross-check aliases and coordinates against catalogs and original papers. Record the coordinate frame and epoch, systemic velocity and convention, distance, angular scale, source size, flux or brightness, line width, and uncertainties. Distinguish the optical counterpart, radio centroid, background source, science region, and pointing center. For multiple targets, check membership, duplicates, and whether the controls are independent.
2. **Check for prior and planned observations.** Search the literature, public archives, surveys, and available lists of approved programs by name, cone search, and sky footprint. Record the search area and date, program IDs, science pointings, footprints, frequency, resolution, depth, and data availability. A galaxy nucleus, reference field, OFF position, or mosaic center alone cannot establish target coverage. Distinguish a failed query from a completed search with no matches.
3. **Test existing data first.** Inspect FITS headers, WCS, units, masks, and valid coverage at the target. Extract spectra at science and control positions, measure noise in signal-free regions, and match the spatial and spectral resolution of data and models before comparing them. Determine usable exposure and depth independently of logged scan durations. If only a published figure is available, estimate the uncertainty of reading positions from it and use it only for preliminary region selection or illustration. Identify the specific measurement that new observations would add.
4. **Verify the setup.** Overlay targets and controls on the actual field, slit, mosaic, or multibeam footprint. Check edge response, the number of independent resolution elements, visibility windows, and observing season. For each critical line, verify coverage of the entire observed-frame line window. Reconcile optical and radio velocity conventions, reference frames, and air and vacuum wavelengths. Assess foregrounds, interference, airglow, sky lines, detector gaps, and unavailable modes.
5. **Predict the precision of the science measurement.** Calculate the precision achievable within the time budget or solve for the minimum time needed. For a fixed sample, check the per-target requirements and the combined total, counting shared overheads once. For competing candidates, compare at equal total time or equal precision. Save the version, inputs, outputs, and date of the official exposure time calculator (ETC), time and sensitivity estimator (TSE), or equivalent. Label direct calculations, scaled predictions, analytic estimates, and scheduling checks separately. If official results are unavailable, document the inputs, assumptions, and limitations so the calculation can be reproduced.
6. **Test assumptions that could change the conclusion.** Give justified nominal and conservative cases for the most influential inputs. Where useful, find the flux, source size, integration time, or background level at which the plan fails. Assess whether changing the allocation would change the inference. Scale signal-to-noise ratio (S/N) with the square root of net integration time only when the noise model supports it. Retain systematic uncertainties and fixed overheads.

## Checks by observing mode

### Single-dish mapping, interferometry, and millimeter spectroscopy

- For maps, derive dwell time and noise at each position from scan length, speed, row spacing, repeats, and actual beam tracks. Account for overheads separately. For interferometers, evaluate primary-beam response, synthesized beam, short baselines, and spatial filtering separately. Calculate total flux, brightness per beam, beam-averaged column density, and the point-source mass limit as distinct quantities.
- Estimate local noise for the chosen beam, channel width, line width, smoothing, and weighting. For a spectrum s, effective channel widths w, and noise covariance matrix C, the integral is wᵀs and its variance is wᵀCw. Apply the primary-beam correction once. Test the noise estimate in line-free windows of equal width. For resolved sources, include spatial covariance, aperture losses, and flux recovery. Retain negative values and distinguish masked samples, missing coverage, and measured zeros.
- When comparing regions or gas phases, propagate uncertainties directly to the difference, line ratio, or residual. Include shared calibration errors and uncertainty in the denominator. Check the frequency factor when converting between brightness-temperature luminosity ratios and integrated flux ratios. Fit in flux space when a denominator is weak or only upper limits are available. Test sensitivity to mismatched templates for multiple components, hyperfine structure, and unusual line widths.

### Ultraviolet, optical, and near-infrared spectroscopy and imaging

- For absorption sightlines, use the background continuum at the critical observed wavelength. Distinguish measured spectra from broadband extrapolations. Include extinction, variability, absorption, background, blends, saturation, and the line-spread function. Distinguish S/N per pixel from S/N per resolution element. Estimate the equivalent-width limit, then test whether the desired component can be separated from the others. Model the mismatch between beam-averaged single-dish emission and pencil-beam absorption as an uncertainty or a range of scenarios.
- For imaging and integral-field spectroscopy, use the surface brightness distribution, PSF or seeing, pixel scale, extraction aperture, slit losses where relevant, sky brightness, read noise, and dither pattern. Check whether the key scales, regions, or gradients remain measurable after convolution. Include correlations from spatial binning, sky subtraction, and resampling. Estimate extended-source sensitivity separately from point-source depth.
- For orbit requests, account for target visibility, acquisition, reacquisition, configuration changes, and readout. Verify the plan with the appropriate scheduling tool. For ground-based optical programs, relate the number of nights, lunar phase, and sky background constraints to the measurement. At other wavelengths, select count statistics appropriate to the instrument response and background.

## Assess weak signals and make the decision

Define coordinates, windows, and test statistics in advance. When selecting peaks across positions, channels, or models, repeat the entire search on blank data or simulations to estimate the false-positive rate. For ambiguous cases, inject sources with different physical origins, sizes, or velocity components and fit them with the same pipeline. Report recovery, misclassification, and inconclusive fractions. Keep expected S/N, detection probability, and component identification rate distinct. For a nondetection, state which parameter ranges could be excluded and which interpretations would remain viable.

Trace each conclusion to a data file, a published table or figure, an official calculation, or a derivation with units. Keep the scripts, parameters, and random seeds needed to reproduce key results. Explain any missing measurements. For a full proposal, refine the pointings, observing table, and key figures. Explain why less time or another available facility would leave the test incomplete.

### When the target is specified

Lead with the predicted measurement, its uncertainty, and whether it meets the science requirement within the total time limit. For a fixed sample, check each member and the joint program. If the plan works, skip the search for alternatives unless the user requests it. If a missing input could decide feasibility, give its threshold and the check needed to resolve it. Distinguish uncertainty from a demonstrated shortfall.

### When the proposed observation falls short

Identify the limiting factor and show how far the plan misses the requirement. Address both questions in the same assessment, within the user’s stated scope.

1. **Can the same target work?** Test changes that address the limitation, such as a different tuning, weighting, pointing, or time allocation. Recompute the science metric and charged time, including overheads. Check that the revised resolution or coverage still supports the test. Flag any option that exceeds the budget or answers a narrower question.
2. **Would another target work better?** Use the same science test, facility constraints, and time cap to screen a few alternatives. Give 2–3 named options when supported, or fewer if necessary. For each, cite the evidence, show how it avoids the limitation, and identify new risks or unchecked assumptions. For a fixed sample, explain how changing a member would affect the comparison. If no credible substitute is available, give measurable selection criteria instead of inventing a candidate.

Compare the original plan, the best feasible adjustment, and any promising alternatives on the same terms. For example, if spectral coverage is the issue, check the cost of an extra tuning and look for targets whose full line windows fit the usable band. If the science is unique to the original object, describe what an analogue could test and what would be lost. State which option you recommend and what would change that judgment. A recommendation alone does not change the selected target.

### Comparing targets when needed

| Candidate and control | Existing data and new information | Setup and visibility | Net integration / total request | Observable and required precision | Nominal / conservative results | Decision and conditions for switching |
|---|---|---|---|---|---|---|

Apply hard constraints first. Rank feasible plans by their ability to distinguish hypotheses within budget, their gain over archival data, and the constraints they could still deliver if the expected signal is absent. If one unknown drives the choice, identify the smallest additional check that would settle it.

## Worked examples

The following hypothetical examples show how to evaluate a proposed observation.

### Can two regions be distinguished?

Two resolved regions have predicted line ratios of 0.080 and 0.050, each with an independent uncertainty of 0.010. The expected difference is 0.030 and its uncertainty is √(0.010² + 0.010²) ≈ 0.014. The contrast is only 2.12σ. If the proposal needs a 3σ contrast, the uncertainty in the difference must fall to 0.010. That takes twice the net integration in the thermal-noise limit. Recompute the total with overheads and check the impact of any shared calibration errors before requesting more time.

### Is the entire line observable?

A line with rest frequency 100 GHz spanning redshifts 0.01–0.03 requires approximately 97.09–99.01 GHz. A setup with usable windows of 96–98 and 98.5–101 GHz misses 0.5 GHz inside that interval. A longer exposure cannot recover the missing channels. Check whether a second tuning can close the gap and include its time cost. If continuous coverage is essential, a candidate requiring the same redshift span at z = 0.021–0.041 would place the full window at approximately 96.06–97.94 GHz. Verify the candidate’s science value, visibility, and sensitivity before recommending a switch.

### Will the program fit?

A visit provides 3 h on source and incurs 0.8 h in overheads. With one additional 0.4 h setup charge for the program, two visits use 2 × (3 + 0.8) + 0.4 = 8 h. The sensitivity forecast uses 6 h of integration. For a single visit, the request falls to 4.2 h and the thermal noise rises by a factor of √2. Reassess the scientific test before proposing a partial allocation.
