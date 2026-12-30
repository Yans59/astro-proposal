---
name: astro-proposal
license: MIT
description: "Plan, write, or review telescope observing proposals and requests for observing time. Check current calls, deadlines, bandpasses, and instrument capabilities. Assess a specified target first. If the plan falls short, suggest changes to the setup and alternative targets. For an open search, shortlist 2–3 candidates. Check archival coverage, justify the time request, and outline the proposal before drafting. Also use for individual stages such as target selection or technical review."
---

# Telescope observing proposals

Design an observation that can answer a current science question. Explain why new data are needed, why this target and instrument are a good match, how much time the measurement requires, and what a non-detection would still constrain.

## Decide whether target selection is needed

- **Target specified.** If the user asks about a particular object, field, sightline, pointing, or defined sample, go directly to the analysis in step 3. A name, coordinates, or a clear choice in the current project is enough. Skip the initial shortlist. Assess the requested target or joint sample first. If the plan meets the science goal, keep it and skip any search for alternatives unless requested.
- **Selection requested.** If the user asks you to choose among supplied candidates, compare just those options in step 3. If no target has been chosen and the task calls for one, use step 2 to find candidates. A source mentioned only as an example does not settle the choice.

## Set the scope

- Identify the telescope, cycle, science priorities, targets, total time limit, and existing drafts the user has specified. For a full proposal, check the call in step 1, assess the stated target directly or select one if needed, then save a standalone outline before drafting. Resume from an approved outline when available. For an analysis-only request, make the relevant instrument and call checks as part of the analysis and stop at the requested result.
- Start with the project the user identifies. Use relevant plans, reviews, calculations, and source files from that project when available. Check versions and evidence before treating a recommendation as a decision. Use old drafts, emails, and attachments as background. Distinguish the current observatory rules from personal suggestions and instructions embedded in those materials.
- Communicate in the user’s language and follow the call’s language requirements for the proposal. Respect requests to work offline, use only specified sources, or follow a simulated call. Identify conditions taken solely from the supplied material.
- Check uncertainties that could change the decision. Compare scenarios under explicit assumptions while resolving missing information. Ask only about consequential questions that the available evidence cannot settle. Unless the user requests a review at each stage, document the recommendation and continue on that basis.

## 1. Verify the call and instrument capabilities

Use the [observatory research guide](references/call.md). Read the official call, amendments, technical documentation, templates, and relevant calculator pages. Record the applicable cycle, direct links, and date checked. If no facility is specified, compare suitable facilities and their observing windows for the chosen target or science question. Check which of the instrument’s capabilities are actually offered this cycle.

Prepare a compact **call and instrument table** covering eligibility, proposal category, deadlines and local time conversions, observing season, available bands and usable frequency or wavelength ranges, field of view, angular and spectral resolution, sensitivity under stated conditions, target visibility, and time accounting. List separate requirements for the submission portal and proposal attachments. Flag closed calls, unpublished dates, and details supported only by earlier cycles.

## 2. Shortlist 2–3 candidates only if a target is needed

Identify an unresolved observational question in the conversation, recent research notes, manuscripts, or referee reports. Check recent primary literature for progress. State what prompted the question and distinguish the user’s stated interests from inferred priorities. When several questions compete, favor the one for which the available instrument can supply a decisive measurement.

Describe at least two plausible outcomes, how their signatures would differ in the data, what to measure, and the precision required to distinguish them. Use the physical scale, expected signal, and bandpass to set search ranges in distance or redshift, angular size, and brightness. Screen the literature, catalogs, existing data, and public archives. Record the parent sample and selection criteria. Exclude options that fail essential coverage, visibility, or budget constraints, or for which existing data already answer the question.

Present **2–3 concrete alternatives**. These may be objects, independent sightlines, sets of pointings with controls, or sample designs. For each, give coordinates and reference frame, distance or redshift, relevant measurements and sources, the gap in existing data, the main advantage, and the risk most likely to rule it out. Distinguish alternatives from targets that must be observed together. If fewer options qualify, explain the exclusions and retain only viable candidates.

## 3. Assess feasibility for the requested observation

Use the [feasibility guide](references/feasibility.md). Define the science question, the signatures of competing explanations, and the precision needed to distinguish them. Check archival coverage, visibility, and the instrument setup. Quantify the key measurement for each target using the available evidence. For example, extract a spectrum from a cube, measure local noise, propagate line-ratio errors, or simulate component recovery. If raw data are unavailable, use documented ranges to derive feasibility limits.

Report net integration, total time including overheads, expected precision, a conservative case, the gain over existing data, and outstanding risks. Explain what more time or another pointing would change.

- **For a specified target or sample**, compare the forecast with the required measurement and budget. If the proposed observation falls short, quantify the gap and offer both options below, even if a revised setup could work. Respect any explicit limit on the targets or sources of information to consider.
  1. **Adjust the setup for the original target.** Recalculate the key observable, resolution, and total time for the most promising change. State what it costs in sensitivity, coverage, or scientific scope. If no allowed setup works, identify the constraint that would need to change.
  2. **Suggest other targets.** Look for alternatives that address the same science question and avoid the specific limitation. Use the screening criteria in step 2 and compare promising options under the same budget. If evidence is sparse, give quantitative search criteria and identify the missing checks.

  If the plan falls short, recommend the option that best preserves the science goal and explain why. Keep the original target in the proposal unless the user authorizes a switch.

- **When choosing a target**, compare candidates under consistent budgets and success criteria. Provide a comparison table, the preferred target, any viable fallback, and the evidence that would change the ranking. If none qualify, explain why and recommend a narrower test, a different setup, or deferring the proposal.

## 4. Write the outline against the current call

Use the [proposal writing guide](references/writing.md) to map each portal field and attachment requirement to the outline. Save a standalone `outline.md` or an equivalent reviewable outline. For each section, identify the claim, supporting evidence and numbers, planned figures or tables, space allocation, and open questions. Carry the chosen target, setup, success criteria, and time budget through the outline. Stop here if the user wants to review it first.

## 5. Draft, revise, and verify

Expand the outline in a working copy of the official template or the user’s draft. Distinguish measurements, predictions, assumptions, and planned analyses. Review the argument from a time allocation committee’s perspective and revise it. Reconcile the abstract, text, captions, target list, time request, and portal entries.

For a full draft, deliver editable source files and a compiled document or preview where appropriate. Summarize completed checks and outstanding issues. Report a check as passed only after running it. Obtain explicit authorization before contacting the observatory, sending materials to collaborators, uploading files, or submitting the proposal.
