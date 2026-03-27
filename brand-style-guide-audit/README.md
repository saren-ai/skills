# Brand Style Guide Audit

A Claude skill that audits any website codebase and generates a living brand style guide page — then sweeps the entire codebase to enforce conformance.

**Built by [Saren Sakurai](https://saren.ai)** | **More skills:** [github.com/saren-ai/skills](https://github.com/saren-ai/skills)

---

## What it does

**Phase 1 — Document:** Extracts your site's design system from the actual CSS/code and creates a `/brand` page with live-rendered examples of colors, typography, buttons, layout, icons, animations, and a full WCAG 2.1 accessibility contrast matrix.

**Phase 2 — Enforce:** Sweeps every file in your codebase and fixes violations — raw hex values, inconsistent typography, misaligned layouts, non-standard buttons, accessibility failures, and more.

### Includes

- `SKILL.md` — Instructions for Claude (the skill itself)
- `scripts/contrast_audit.py` — Standalone WCAG 2.1 contrast ratio calculator with fix suggestions

---

## Install

### Option A: Install the `.skill` file (Claude Code / Cowork)

1. Download `brand-style-guide-audit.skill` from this repo
2. In Claude Code, run:
   ```
   /install-skill brand-style-guide-audit.skill
   ```
   Or in Cowork, drag and drop the `.skill` file into the chat.

### Option B: Manual install

1. Copy the `brand-style-guide-audit/` folder into your Claude skills directory:
   ```bash
   # Claude Code
   cp -r brand-style-guide-audit/ ~/.claude/skills/brand-style-guide-audit/

   # Or into a project's local skills
   cp -r brand-style-guide-audit/ .claude/skills/brand-style-guide-audit/
   ```
2. The skill will be available in your next Claude session.

---

## Usage

Once installed, the skill triggers automatically when you ask Claude to do things like:

- "Create a brand style guide page for my site"
- "Audit my site's design system and fix inconsistencies"
- "Check all my color contrast ratios for WCAG compliance"
- "Standardize the typography and buttons across my website"
- "Make sure everything on my site follows the same visual standard"

### Example prompts

**Generate the brand page:**
```
Audit my website's design system and create a /brand page that documents
the color palette, typography scale, button variants, layout system, and
a full WCAG 2.1 contrast matrix. Flag any accessibility violations.
```

**Enforce conformance:**
```
Sweep every page and component in my codebase. Replace raw hex values with
design tokens, standardize heading sizes, fix any buttons using inline
styles instead of the button classes, and ensure all color combinations
meet WCAG AA (4.5:1) minimum.
```

### Standalone contrast script

The bundled `scripts/contrast_audit.py` can also be run independently:

```bash
python scripts/contrast_audit.py \
  --colors '{"primary":"#C43322","secondary":"#2F6D8E","muted":"#5B6470"}' \
  --backgrounds '{"light":"#F5F5F7","white":"#FFFFFF","dark":"#0F0F0F"}' \
  --suggest-fix \
  --table
```

Outputs a contrast matrix with WCAG grades and, with `--suggest-fix`, recommends adjusted colors for any failing pairs.

---

## What the skill checks

| Category | What it audits |
|----------|---------------|
| Colors | Raw hex values, default Tailwind palette usage, missing dark mode support |
| Typography | Inconsistent heading sizes/weights, wrong font families, one-off overrides |
| Contrast | Every fg/bg pair graded AAA/AA/AA-Large/FAIL, gradient stops tested separately |
| Layout | Container width alignment (nav vs hero vs content vs footer), redundant overrides |
| Buttons | Inline styles vs. button classes, correct variant per background, pill shape |
| Elements | Breadcrumbs, cards, hero sections, metric displays, gradients |
| Icons | Library consistency, sizing conventions, inline SVG duplication |
| Animations | Correct trigger patterns, consistent stagger timing |
| Images | Framework image component usage, fill-mode parent requirements |

---

## Requirements

- Claude Code or Cowork (any model)
- Python 3.10+ (for the contrast script)
- Works with any frontend framework (Next.js, React, Vue, static HTML, etc.)

---

## License

MIT

---

## Contributing

Found a bug or want to improve the skill? Open an issue or PR at [github.com/saren-ai/skills](https://github.com/saren-ai/skills).
