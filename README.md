# astro-proposal

A Codex skill for astronomers preparing telescope time proposals. It helps you choose a target, check what an observation can measure, justify the requested time, and write a proposal that follows the current call.

For example, a bright line in each of two clouds may still leave their line ratios indistinguishable. The skill asks whether the **difference between the clouds** can be measured precisely enough to answer the science question.

## Install

Clone this repository into your personal Codex skills directory. The command below is for a macOS or Linux shell.

```bash
git clone https://github.com/Yans59/astro-proposal.git "${CODEX_HOME:-$HOME/.codex}/skills/astro-proposal"
```

If you already have a customized copy, keep it separate or back it up before installing. Open a new Codex chat in your research project and invoke `$astro-proposal`.

## Try it

**Select a target**

> Use $astro-proposal to compare two or three nearby galaxies for a millimeter line-ratio experiment. Each alternative has an eight-hour cap including overheads. Check the current NOEMA call, archival coverage, and the precision of the ratio difference. Stop after recommending a target.

**Prepare a proposal**

> Use $astro-proposal to turn my science notes and the attached call into a telescope time proposal. Save the outline first, then draft the scientific and technical justification. Flag any exposure estimates that still need an official calculator run.

**Review a draft**

> Use $astro-proposal to check the time budget, sensitivity, and target table in this draft. Identify the strongest competing explanation and say what a non-detection could rule out.

## Workflow

| Stage | What you get |
| --- | --- |
| Check the call | Deadlines in the official and local time zones, eligible modes, bandpasses, resolution, sensitivity assumptions, and submission rules |
| Shortlist targets | Two or three viable alternatives when available, with the science question and selection criteria |
| Assess feasibility | A quantitative comparison, a recommended target, fallback conditions, and a time budget including overheads |
| Outline | A separate outline that maps evidence, figures, and page limits to the required sections |
| Draft and review | An editable proposal, consistency checks across the text and observing tables, and unresolved issues |

The [skill instructions](SKILL.md) link to guides for [observatory calls](references/call.md), [feasibility and worked examples](references/feasibility.md), and [proposal writing](references/writing.md). You can request a single stage or the full workflow. The skill can use supplied documents offline. Live calls, archive searches, and official calculations depend on access to the relevant services.

## Optional command-line checks

Run these examples from the repository root with Python 3.9 or later. The deadline converter uses the IANA time zone database. If your system lacks it, install the Python package `tzdata`. The inputs below are hypothetical.

```bash
python3 scripts/check_setup.py deadline 2028-07-12T17:00 America/New_York --local UTC
python3 scripts/check_setup.py band freq 100 0.01 0.03 --window 96 98 --window 98.5 101
python3 scripts/check_setup.py time --block 2 3 0.8 --shared 0.4 --cap 8
```

The examples convert a deadline to 21:00 UTC, flag a gap in the observed spectrum, and show how 6 hours on source can use an entire 8-hour allocation. Read the reported coverage and budget status even when the command exits successfully. For final estimates, check the observatory’s exposure calculator and scheduling rules.

Run the tests with `python3 -B -m unittest discover -s tests -v`.
