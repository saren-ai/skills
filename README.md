# Skills to Pay the Bills

Open-source Claude skills for marketing, design, and ops — built by [Saren Sakurai](https://saren.ai).

These are plug-and-play skills for [Claude Code](https://docs.anthropic.com/en/docs/claude-code) and [Cowork](https://claude.ai). Each one packages up a workflow I've battle-tested on real client work so you can skip the trial-and-error.

---

## Available Skills

| Skill | What it does | Install |
|-------|-------------|---------|
| [brand-style-guide-audit](./brand-style-guide-audit/) | Audits a website codebase and generates a living `/brand` style guide page with color palette, typography scale, WCAG contrast matrix, layout system, buttons, and more | [Download .skill](./brand-style-guide-audit.skill) |
| [brand-conformance-sweep](./brand-conformance-sweep/) | Sweeps every file in the codebase and fixes deviations — raw hex values, inconsistent typography, misaligned layouts, non-standard buttons, accessibility failures | [Download .skill](./brand-conformance-sweep.skill) |

> **Recommended workflow:** Run `brand-style-guide-audit` first to define your standard, review and adjust the `/brand` page, then run `brand-conformance-sweep` to enforce it across the codebase.

---

## How to install

### Claude Code

```bash
/install-skill path/to/skill-name.skill
```

### Cowork

Drag and drop the `.skill` file into the chat.

### Manual

Copy the skill folder into your Claude skills directory:

```bash
cp -r skill-name/ ~/.claude/skills/skill-name/
# or project-local
cp -r skill-name/ .claude/skills/skill-name/
```

---

## How skills work

Each skill is a folder with a `SKILL.md` (instructions for Claude) and optional bundled scripts or references. When installed, Claude reads the skill automatically when your prompt matches its trigger — no slash commands needed, just describe what you want.

The `.skill` file is a packaged zip of that folder for easy distribution.

---

## What's coming

This repo will grow over time. If you want to see what I'm building or request a skill, open an issue.

---

## About

I'm a fractional CMO and AI ops consultant. These skills come out of real engagements — the stuff I find myself doing repeatedly that's worth encoding into a reusable workflow.

More at [saren.ai](https://saren.ai) — or check out the [AI Playbook](https://saren.ai/thinking) for the thinking behind these tools.

---

## License

MIT
