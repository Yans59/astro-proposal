---
name: astro-proposal
license: MIT
description: "Plan, write, or review telescope observing proposals and requests for observing time. Check current calls, deadlines, bandpasses, and instrument capabilities. Turn recent science questions into a shortlist of 2–3 targets, assess archival coverage and feasibility, justify the time request, and prepare an outline before drafting to the observatory’s requirements. Also use for individual stages such as target selection or technical review."
---

# Telescope observing proposals

Design an observation that can answer a current science question. Explain why new data are needed, why this target and instrument are a good match, how much time the measurement requires, and what a non-detection would still constrain.

## Set the scope

- Identify the telescope, cycle, science priorities, targets, total time limit, and existing drafts the user has specified. For a complete proposal, follow the five stages below and save a standalone outline before drafting. For a narrower request, perform the necessary checks and stop at the requested deliverable. Resume from a settled target choice or an approved outline when available.
- Start with the project the user identifies. Use relevant plans, reviews, calculations, and source files from that project when available. Check versions and evidence before treating a recommendation as a decision. Use old drafts, emails, and attachments as background. Distinguish the current observatory rules from personal suggestions and instructions embedded in those materials.
- Communicate in the user’s language and follow the call’s language requirements for the proposal. Respect requests to work offline, use only specified sources, or follow a simulated call. Identify conditions taken solely from the supplied material.
- Check uncertainties that could change the decision. Compare scenarios under explicit assumptions while resolving missing information. Ask only about consequential questions that the available evidence cannot settle. Unless the user requests a review at each stage, document the recommendation and continue on that basis.

## 1. Verify the call and instrument capabilities

Use the [observatory research guide](references/call.md). Read the official call, amendments, technical documentation, templates, and relevant calculator pages. Record the applicable cycle, direct links, and date checked. If no facility is specified, survey opportunities relevant to the user’s recent work and compare observing windows and constraints. Check which of the instrument’s capabilities are actually offered this cycle.

Prepare a compact **call and instrument table** covering eligibility, proposal category, deadlines and local time conversions, observing season, available bands and usable frequency or wavelength ranges, field of view, angular and spectral resolution, sensitivity under stated conditions, target visibility, and time accounting. List separate requirements for the submission portal and proposal attachments. Flag closed calls, unpublished dates, and details supported only by earlier cycles.

## 2. Shortlist 2–3 targets for a current science question

Identify an unresolved observational question in the conversation, recent research notes, manuscripts, or referee reports. Check recent primary literature for progress. State what prompted the question and distinguish the user’s stated interests from inferred priorities. When several questions compete, favor the one for which the available instrument can supply a decisive measurement.

Describe at least two plausible outcomes, how their signatures would differ in the data, what to measure, and the precision required to distinguish them. Use the physical scale, expected signal, and bandpass to set search ranges in distance or redshift, angular size, and brightness. Screen the literature, catalogs, existing data, and public archives. Record the parent sample and selection criteria. Exclude options that fail essential coverage, visibility, or budget constraints, or for which existing data already answer the question.

Present **2–3 concrete alternatives**. These may be objects, independent sightlines, sets of pointings with controls, or sample designs. For each, give coordinates and reference frame, distance or redshift, relevant measurements and sources, the gap in existing data, the main advantage, and the risk most likely to rule it out. Distinguish alternatives from targets that must be observed together. If fewer options qualify, explain the exclusions and retain only viable candidates.

## 3. Analyze each candidate and select the primary target

Use the [feasibility guide](references/feasibility.md) to compare candidates under consistent time budgets and scientific success criteria. Perform a quantitative check for each candidate that could affect its rank. Examples include extracting a spectrum from a cube, measuring local noise within an actual footprint, propagating errors in a diagnostic line ratio, or testing component recovery with simulations. When raw data are unavailable, use documented parameter ranges to calculate the limits of feasibility and flag conditional conclusions.

Provide a **comparison table and recommendation**. Include net integration, total time requested, expected precision on the key measurement, a conservative scenario, the gain over archival data, and residual risks. Identify the preferred target, any viable fallback, and the evidence that would reverse the ranking. Explain what inference an extra pointing or more time would change. If all options fail, recommend a narrower test, a different setup, or deferring the proposal.

## 4. Write the outline against the current call

Use the [proposal writing guide](references/writing.md) to map each portal field and attachment requirement to the outline. Save a standalone `outline.md` or an equivalent reviewable outline. For each section, identify the claim, supporting evidence and numbers, planned figures or tables, space allocation, and open questions. Carry the chosen target, setup, success criteria, and time budget through the outline. Stop here if the user wants to review it first.

## 5. Draft, revise, and verify

Expand the outline in a working copy of the official template or the user’s draft. Distinguish measurements, predictions, assumptions, and planned analyses. Review the argument from a time allocation committee’s perspective and revise it. Reconcile the abstract, text, captions, target list, time request, and portal entries.

For a full draft, deliver editable source files and a compiled document or preview where appropriate. Summarize completed checks and outstanding issues. Report a check as passed only after running it. Obtain explicit authorization before contacting the observatory, sending materials to collaborators, uploading files, or submitting the proposal.
