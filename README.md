# astro-proposal

An [Agent Skill](https://agentskills.io/specification) for astronomers preparing telescope time proposals. If you already have a target, the skill assesses it first. If the proposed observation falls short, it evaluates changes to the setup and suggests other targets for the same science question. You decide whether to switch. If you are starting without a target, the skill can find and compare candidates.

For example, a bright line in each of two clouds may still leave their line ratios indistinguishable. The skill asks whether the **difference between the clouds** can be measured precisely enough to answer the science question.

## Install

Choose the instructions for your app. The same [SKILL.md](SKILL.md), reference guides, and optional Python helper work together as a single folder. The [OpenAI metadata](agents/openai.yaml) is optional. Keep any customized copy separate.

### Claude Code

For a personal installation on macOS or Linux, run

```bash
git clone https://github.com/Yans59/astro-proposal.git "$HOME/.claude/skills/astro-proposal"
```

Invoke `/astro-proposal` followed by your request. For a project installation, use `.claude/skills/astro-proposal` in the project root instead. See the [Claude Code skill guide](https://code.claude.com/docs/en/skills).

### Codex

For a personal installation on macOS or Linux, run

```bash
git clone https://github.com/Yans59/astro-proposal.git "$HOME/.agents/skills/astro-proposal"
```

Open your research project and invoke `$astro-proposal`. If Codex already recognizes an existing installation, keep just one copy in its skill search paths. See the [Codex skill guide](https://developers.openai.com/codex/skills/).

### Claude on the web

From a Git clone of this repository, run the following command at its root to build an uploadable ZIP from the current commit.

```bash
git archive --format=zip --prefix=astro-proposal/ -o ../astro-proposal.zip HEAD SKILL.md LICENSE references scripts
```

Alternatively, put `SKILL.md`, `LICENSE`, `references/`, and `scripts/` inside a folder named `astro-proposal`, then compress the folder itself. The ZIP must contain `astro-proposal/SKILL.md`. GitHub’s default source download uses a branch suffix such as `-main`.

In [Claude Plugins](https://claude.ai/plugins), choose **Add → Upload plugin** and select the ZIP. If your sidebar shows **Customize**, use **Customize → Skills → + → Create skill → Upload a skill**. Check the [Claude upload instructions](https://support.claude.com/en/articles/12512180-use-skills-in-claude) for account requirements. Only the skill files are needed for installation. Keep research data and unpublished drafts out of the ZIP.

### Other Agent Skills clients

Install the folder as `astro-proposal` in the location your client scans for skills. Keep the relative paths intact. Invocation syntax, web access, file access, and code execution depend on the client. The instructions can still guide a review with only the call and notes you supply.

## Try it

In a command-based client, put the invocation before one of these requests. In chat, ask the assistant to use the **astro-proposal** skill.

**Assess a target you have already chosen**

> My target is galaxy G1 in the attached catalog. Can I measure a difference in line ratios between its two regions within six hours including overheads? Use the supplied spectra to estimate the precision. If the plan falls short, compare a revised setup for G1 with other galaxies from the same catalog.

**Select a target**

> Compare two or three nearby galaxies for a millimeter line-ratio experiment. Each alternative has an eight-hour cap including overheads. Check the current NOEMA call, archival coverage, and the precision of the ratio difference. Stop after recommending a target.

**Prepare a proposal**

> Turn my science notes and the attached call into a telescope time proposal. Save the outline first, then draft the scientific and technical justification. Flag any exposure estimates that still need an official calculator run.

**Review a draft**

> Check the time budget, sensitivity, and target table in this draft. Identify the strongest competing explanation and say what a non-detection could rule out.

## Workflow

| Stage | What you get |
| --- | --- |
| Check the call | Deadlines in the official and local time zones, eligible modes, bandpasses, resolution, sensitivity assumptions, and submission rules |
| Select targets only if needed | Skip the initial search for a specified target or sample. Compare supplied options when asked, or shortlist two or three candidates for an open search. |
| Assess feasibility | Expected precision, total time, and limiting factors. If the original plan misses its goal, compare setup changes and alternative targets under the same constraints. |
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

## License

[MIT License](LICENSE) · Copyright (c) 2026 Yans59
