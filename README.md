<p align="center">
  <a href="https://github.com/LcplYoohoo/claude-skills"><img src="assets/banner.png" alt="Cory. AI-agent systems, built with Claude Code. Veteran. Self-taught trader." width="100%"></a>
</p>

I build AI-agent systems with [Claude Code](https://claude.com/claude-code) and [Codex](#codex-skills). I publish the parts that are useful to other people.

## Open source

**[claude-skills](https://github.com/LcplYoohoo/claude-skills)** is fourteen Claude Code skills I use daily, cleaned up so they run on someone else's machine. MIT licensed. Nothing in it installs anything, phones home or runs at load time.

| Start with | What it does |
|---|---|
| [`skill-security-audit`](https://github.com/LcplYoohoo/claude-skills/tree/main/skills/skill-security-audit) | Vet a third-party skill, plugin, hook or MCP config before it touches your machine |
| [`adversarial-code-review`](https://github.com/LcplYoohoo/claude-skills/tree/main/skills/adversarial-code-review) | Eighteen angles that find the defects a re-read cannot, plus a mechanical checker |
| [`skill-publishing`](https://github.com/LcplYoohoo/claude-skills/tree/main/skills/skill-publishing) | Publish your own skill without your name, paths or projects coming with it |
| [`ship-check`](https://github.com/LcplYoohoo/claude-skills/tree/main/skills/ship-check) | Browser support, contrast, landmarks and reduced motion, checked before a page ships |
| [`claude-desktop-windows-triage`](https://github.com/LcplYoohoo/claude-skills/tree/main/skills/claude-desktop-windows-triage) | Why Claude Desktop on Windows died or relaunched, from its own logs |

[All fourteen](https://github.com/LcplYoohoo/claude-skills#skills) are listed in the repo. Several stand on other people's work, and each of those is [credited by name](https://github.com/LcplYoohoo/claude-skills#credits) with a link and the licence.

## Codex skills

I use these nine Codex skills for a second pass on my work. One example is a cut sheet where every dimension looks right on its own, but rounding three parts separately makes the assembly too wide.

| Skill | What it checks |
|---|---|
| [`unit-roundtrip`](https://github.com/LcplYoohoo/LcplYoohoo/tree/main/codex-skills/unit-roundtrip) | Toggle inches to millimeters and back, then see if the saved dimensions or fit changed |
| [`render-fit-check`](https://github.com/LcplYoohoo/LcplYoohoo/tree/main/codex-skills/render-fit-check) | Trace an off-center hole from the math to the drawing and the printed plan |
| [`dashboard-counts`](https://github.com/LcplYoohoo/LcplYoohoo/tree/main/codex-skills/dashboard-counts) | Reconcile a dashboard total with its source records, including retries and stale data |
| [`action-scope`](https://github.com/LcplYoohoo/LcplYoohoo/tree/main/codex-skills/action-scope) | Check whether a form saves a skipped field or a bulk action ignores a filter |
| [`cutoff-replay`](https://github.com/LcplYoohoo/LcplYoohoo/tree/main/codex-skills/cutoff-replay) | Replay a historical result with later records added to see whether the future leaks into the past |
| [`buyer-evidence`](https://github.com/LcplYoohoo/LcplYoohoo/tree/main/codex-skills/buyer-evidence) | Check whether buyers paid for the feature, a broader product or a related service |
| [`rebuild-parity`](https://github.com/LcplYoohoo/LcplYoohoo/tree/main/codex-skills/rebuild-parity) | Follow a change through a rebuild and verify it reaches the page or package people open |
| [`privacy-canary`](https://github.com/LcplYoohoo/LcplYoohoo/tree/main/codex-skills/privacy-canary) | Use synthetic markers to find private fields in exports, including hidden page data |
| [`test-delta`](https://github.com/LcplYoohoo/LcplYoohoo/tree/main/codex-skills/test-delta) | Compare two test runs to spot new failures, missing tests and lost coverage |

Each [skill folder](https://github.com/LcplYoohoo/LcplYoohoo/tree/main/codex-skills) has a `SKILL.md` you can read on GitHub. Privacy Canary and Test Delta also include optional Python scripts that use only the standard library.

## What I'm building

| Project | What it is | Status |
|---|---|---|
| [buildmybox.app](https://buildmybox.app) | A subwoofer enclosure designer for car audio: box math, vehicle fitment and a cut sheet | Live |
| A risk-managed trading desk | Agents that work a tested strategy for my own account, under hard limits they cannot change | Private |

Nothing I publish is trading or financial advice.

## How I work

- Every claim gets checked against its source before it is written down, and what could not be checked is said plainly.
- Third-party code is audited as data before it runs here.
- The simplest thing that already works beats a new dependency.

## Get in touch

Found a problem in a skill, or something of yours without proper credit? [Open an issue](https://github.com/LcplYoohoo/claude-skills/issues/new/choose). Security problems go through [private reporting](https://github.com/LcplYoohoo/claude-skills/security/policy).
