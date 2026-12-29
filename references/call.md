# Check the call for proposals and the instrument setup

First establish whether the facility offers the proposed observations in this cycle. Use its official site to find the call and amendments, capabilities, proposal guide, technical manuals, calculators, templates and submission portal for the relevant category. Check the cycle and dates in each document. Search rankings, page update dates and past schedules cannot establish the current deadline. Cite the relevant sections directly. If the current call is unavailable, identify the latest version you could verify and list what remains unknown.

## Compare facilities

Use these rows to compare facilities side by side. Keep only the information relevant to the project.

| Item | What to record |
|---|---|
| Opportunity | Facility, instrument, cycle, proposal category, eligibility, permitted time request, observing dates and whether the call is open. Distinguish regular, special, joint and archival programs. |
| Deadlines | List letters of intent, preregistration, technical review and full proposals separately. Give each official date, time and time zone, plus conversions to UTC and the user's local time. Check for extensions. Keep internal targets separate. |
| Available configurations | Receivers, filters, gratings or arrays offered this cycle. Include frequency or wavelength limits, instantaneous coverage, gaps, observing modes, polarization options and restrictions on data products. |
| Resolution and depth | Field of view, primary beam, PSF or synthesized beam, maximum recoverable scale, sampling and effective spectral resolution. Quote sensitivity with units and assumptions about exposure, bandwidth or channel width, aperture, weighting and background. |
| Scheduling | Declination, elevation or visibility windows, season and configuration, solar elongation, lunar phase, weather, bright-source limits, uninterrupted duration and timing constraints. Explain how calibration, readout, slews, acquisition, repeats and shared overheads count toward the request. |
| Proposal requirements | Review criteria, portal fields, attachments, target lists, language, page limits and what counts toward them, anonymity, disclosures and submission route. Record document versions, dates checked and direct links. |

If sources disagree, check the category, cycle, instrument version, amendments and whether each time estimate includes overheads. If the conflict persists, cite both sources, state which value you used provisionally and show how the alternative affects the conclusion. Preserve the official wording when a time or time zone is missing. Never assume midnight. If a page is inaccessible, check official PDFs, copies of the announcement or current documents supplied by the user. State what you could verify.

## Official starting points

Follow these links to the current call each time. Apply the same checks to other facilities.

- [FAST science and data portal](https://fast.bao.ac.cn/) and [observing log](https://fast.bao.ac.cn/observation_log/observed_source_search). Find the observing call, receiver and backend specifications, modes and matching target-list template for the year and category. Distinguish observing time from research grants.
- [ASKAP Guest Science guide](https://research.csiro.au/askap-guide/guest-science-projects/) and [ATNF telescope status](https://www.atnf.csiro.au/facilities/apply-for-time/telescope-status/). Check available modes, beam footprints, processing products, data retention and how OPAL defines the requested time.
- [IRAM call for proposals](https://iram-institute.org/science-portal/proposals/call-for-proposals/) and [NOEMA time and sensitivity estimator](https://oms.iram.fr/tse/#noema). Match the capabilities document, configuration, tuning and time estimate to the same semester. Check NOEMA and single-dish requirements separately.
- [STScI HST Proposing](https://www.stsci.edu/hst/proposing/). Follow the current call to the Primer, instrument handbooks, ETC, APT and attachment templates. Verify the program category, duplication rules, bright-object safety and orbit accounting.
- [TAP proposal system](https://tap.china-vo.org/) and [National Astronomical Observatories of China](https://nao.cas.cn/). Match the current TAP announcement to each telescope's supplemental call and instrument documentation. Check for additional cover sheets, the number of nights and observing conditions.

## Optional local checks

Run [check_setup.py](../scripts/check_setup.py) from the skill directory with Python 3.9 or later. The examples use fictional inputs. Inspect the reported status even when the command succeeds. A successful run only confirms that the script could process the inputs.

```bash
python3 scripts/check_setup.py deadline 2028-07-12T17:00 America/New_York --local Asia/Shanghai
python3 scripts/check_setup.py band freq 100 0.01 0.03 --window 96 98 --window 98.5 101
python3 scripts/check_setup.py band wave 1500 0.01 0.02 --window 1500 1550
python3 scripts/check_setup.py time --block 2 3 0.6 --block 1 0.5 0.1 --shared 0.3 --cap 8
```

- **Deadline.** Give `deadline` the actual date and the IANA time zone corresponding to the published deadline so it can account for daylight saving time. If the clock time occurs twice, verify and append the UTC offset explicitly. Set `--local` to the user's time zone. The default is Beijing time (`Asia/Shanghai`).
- **Spectral coverage.** For `band`, specify `freq` or `wave`, the rest value, the minimum and maximum redshifts, and one or more usable windows. Use consistent units and a common spectral reference frame. Include the line width, velocity uncertainty and edge margins in the redshift interval. Exclude unusable channels from the windows. The observed frequency is ν₀/(1+z) and the observed wavelength is λ₀(1+z). The gap in the frequency example leaves part of the line window uncovered. Check each line separately, then verify that the instrument can observe them simultaneously.
- **Time budget.** Each `--block` for `time` specifies the repeat count, net hours per repeat and charged overhead hours per repeat. Use `--shared` for overhead charged once and `--cap` for the total hours available to this plan. The example requires 8.1 h for 6.5 h of net integration, exceeding the 8 h cap. Enter only on-source time as net integration. Use facility rules to account separately for orbits, nights, simultaneous beams and complex mosaics. The script does not schedule observations or predict sensitivity.
