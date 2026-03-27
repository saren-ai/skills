# Brand Conformance Sweep

A Claude skill that audits every file in a frontend codebase and fixes deviations from the project's brand style guide. The enforcement companion to [brand-style-guide-audit](../brand-style-guide-audit/).

**Built by [Saren Sakurai](https://saren.ai)** | **More skills:** [github.com/saren-ai/skills](https://github.com/saren-ai/skills)

---

## What it does

Systematically sweeps your codebase file-by-file and fixes 12 categories of visual inconsistency:

1. **Colors** — Raw hex values, default palette classes, missing dark mode
2. **Typography** — Inconsistent heading sizes/weights, wrong fonts
3. **Layout** — Container misalignment, redundant width overrides, undefined classes
4. **Buttons** — Inline styles vs. button classes, wrong variant per background
5. **Cards** — One-off implementations that should use the standard class
6. **Breadcrumbs** — Inconsistent patterns, missing shared component
7. **Hero sections** — Heading hierarchy, spacing, alignment
8. **Icons** — Library consistency, sizing, inline SVG duplication
9. **Animations** — Trigger patterns, stagger timing, unnecessary motion
10. **Gradients** — One-off definitions, missing dark mode stops
11. **Images** — Raw `<img>` tags, missing alt text, fill-mode parents
12. **Accessibility** — WCAG contrast violations with recommended fixes

Produces a changelog summarizing every change.

---

## Install

### Claude Code

```bash
/install-skill brand-conformance-sweep.skill
```

### Cowork

Drag and drop the `.skill` file into the chat.

### Manual

```bash
cp -r brand-conformance-sweep/ ~/.claude/skills/brand-conformance-sweep/
```

---

## Usage

Best used after running [brand-style-guide-audit](../brand-style-guide-audit/) to establish the standard:

```
Sweep my entire codebase and enforce conformance with the brand style guide.
Fix any inconsistencies in colors, typography, layout, buttons, and accessibility.
```

Or target specific categories:

```
Audit all buttons across the site — replace any inline Tailwind button
styles with the proper .btn-primary/.btn-secondary classes.
```

---

## Requirements

- Claude Code or Cowork (any model)
- A defined brand standard (brand page, design system docs, or theme CSS)
- Works with any frontend framework

---

## License

MIT
