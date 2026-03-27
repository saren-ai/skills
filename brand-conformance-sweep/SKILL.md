---
name: brand-conformance-sweep
description: >
  Sweeps an entire website codebase to enforce brand conformance against a defined style guide. Audits and fixes: colors (raw hex, default palette classes), typography (inconsistent sizes/weights), layout alignment (container widths, margins, padding), buttons (inline styles vs. classes), cards, breadcrumbs, hero sections, icons, animations, gradients, images, and WCAG accessibility contrast. Use this skill whenever the user wants to enforce consistency, clean up visual debt, standardize components, fix accessibility issues, align layout/spacing, or do a "brand sweep" or "conformance pass" across their site. Also trigger when the user says things like "make everything consistent," "clean up the CSS," "fix the styling across all pages," or "enforce the design system." This is the companion to brand-style-guide-audit — that skill defines the standard, this one enforces it.
---

# Brand Conformance Sweep

Systematically audits every file in a frontend codebase and fixes deviations from the project's brand style guide. This is the enforcement half of a two-skill workflow — the companion [brand-style-guide-audit](https://github.com/saren-ai/skills) creates the standard, and this skill enforces it.

Works with any component-based frontend codebase (Next.js, React, Vue, Svelte, static HTML, Astro, etc.).

---

## Before you start

You need a source of truth. Look for one of these (in priority order):

1. **A /brand or /style-guide page** in the codebase (best — it's a living reference with computed values)
2. **Design system docs** in the repo (e.g., `.claude/rules/design-system.md`, `docs/brand.md`, a Storybook config)
3. **The main CSS/theme file** (globals.css, theme.css, tailwind.config, CSS custom properties)

Read whatever exists before changing anything. If none of these exist, tell the user they should define their brand standard first — suggest the brand-style-guide-audit skill.

Extract and internalize:
- The color tokens (names, hex values, CSS variables, utility classes)
- The typography scale (font families, sizes, weights per heading level)
- The layout model (container classes, max-widths, padding, responsive breakpoints)
- The button variants (classes, when to use each)
- The component patterns (cards, breadcrumbs, heroes)
- The accessibility standards (minimum contrast ratios)

---

## The sweep

Work through every file in the app/pages directory and the components directory. Process one file at a time. For each file, check all 12 categories below. Only modify what's actually wrong — don't rewrite files that already conform.

### 1. Colors

Find and replace:
- **Raw hex values** in className or inline styles → replace with the project's token classes
- **Default framework palette classes** (gray-*, zinc-*, blue-*, red-*, slate-*, etc. from Tailwind/Bootstrap defaults) → replace with design system tokens
- **Inline style={{ color/backgroundColor }}** using non-token colors → convert to token classes
- **Dark mode gaps**: every element with a text or background color should have a working dark mode equivalent, either via automatic CSS remapping or explicit dark: variants

How to find them:
```
grep -rn '#[0-9A-Fa-f]\{3,8\}' src/  # raw hex in source files
grep -rn 'text-gray\|text-zinc\|text-blue\|bg-gray\|bg-zinc' src/  # default palette
grep -rn 'style={{' src/ | grep -i 'color'  # inline color styles
```

### 2. Typography

Standardize heading and body text to match the brand guide:
- All h1 elements should share the same font-size, font-weight, and line-height across pages
- Same for h2, h3, h4
- Body text should use the designated body font at the standard weight
- Data/metric text should use the monospace/data font if one is defined
- Remove one-off font-size or font-weight overrides that create visual inconsistency between pages — unless the deviation is intentional and documented

Look for things like: one page uses `text-4xl font-bold` for h2 while another uses `text-3xl font-semibold`. Pick whichever matches the brand guide. If the brand guide doesn't specify, pick the most common pattern and standardize to it.

### 3. Layout & Containers

This is the most commonly broken category. Audit:

- **Every page uses the standard section/container wrapper** — whatever the project defines (e.g., `.section > .container-narrow`, a max-width wrapper, etc.)
- **No redundant width overrides** layered on top of the container class (e.g., adding `max-w-[1200px] mx-auto` when the container already does this)
- **No undefined/orphaned classes** — classes referenced in markup that don't exist in the CSS
- **Width alignment**: the navigation, hero sections, main content, and footer should all produce the same visual content width. This is the most common misalignment. Check the math:
  - If nav uses `w-[80%] max-w-[1200px]` and content uses `max-w-[1200px] px-6`, they'll match at large viewports but diverge on medium ones
  - Hero sections with fixed pixel margins (e.g., `mx-4 md:mx-8`) produce a different width than percentage-based containers
  - Document the canonical width model and make everything match it
- **Consistent vertical spacing** between sections — no pages with tighter or looser section gaps than the standard

### 4. Buttons

Find every `<button>`, `<a>` styled as a button, and any element with click-handler + button-like styling:

- Must use the project's defined button classes (e.g., `.btn-primary`, `.btn-secondary`)
- **No inline Tailwind/utility classes replicating button styles** — if you see `rounded-full bg-red-600 text-white px-6 py-3 font-semibold` that's an inline button that should be a class
- Correct variant per context:
  - Primary CTA for the main action
  - Secondary (light variant) on light backgrounds
  - Secondary (dark variant) on dark backgrounds — gradient sections, dark cards, footers
- All buttons should share the same border-radius (typically pill/full-round or a consistent radius)

### 5. Cards & Boxes

- All card-like elements (bordered box with content) should use the project's card class
- Consistent border-radius, shadow, and padding across all cards
- Fix one-off implementations where someone wrote inline `border rounded-lg shadow-sm p-6` instead of using the class
- Dark mode: card backgrounds should remap correctly

### 6. Breadcrumbs

- Find every breadcrumb implementation across the site
- Standardize to one canonical pattern: same markup structure, same separator (chevron, slash, etc.), same styling
- If breadcrumbs exist as copy-pasted markup on multiple pages, extract to a shared component
- Every interior page (not the homepage) should have breadcrumbs if the site uses them at all

### 7. Hero Sections

- Every page's hero/header area should follow the same structure:
  - h1 for the page title (always — never h2 or h3 for the primary page heading)
  - Consistent spacing between heading, description/subtext, and CTA
  - Consistent text alignment and animation pattern
- If multiple pages have near-identical hero markup, extract a shared component with props for title, description, and CTA

### 8. Icons

- All icons should come from the project's designated icon library (Lucide, Heroicons, etc.)
- No inline SVGs that duplicate an icon already available in the library
- Consistent sizing by context:
  - Navigation icons: one size
  - Content/section icons: one size
  - Inline with text: one size
- Consistent alignment pattern when icons sit next to text (flex + items-center + gap)

### 9. Animations

- **Scroll-triggered elements**: should use the project's scroll-animation pattern (e.g., framer-motion `whileInView` with `viewport={{ once: true }}`, or IntersectionObserver, or CSS scroll-animations)
- **Above-fold/hero content**: should animate on mount, not on scroll
- **Stagger/cascade timing**: if the project uses staggered delays (e.g., `delay: index * 0.05`), verify it's consistent — no pages using `index * 0.1` while others use `index * 0.05`
- **No animation on static content** that doesn't benefit from it (footers, legal text, breadcrumbs)

### 10. Gradients

- Use the project's defined gradient classes consistently
- No one-off inline gradient definitions that should be using the standard class
- **Dark mode**: gradient stops (`from-*`, `to-*`, `via-*`) typically don't auto-remap in dark mode frameworks. Every gradient needs explicit dark mode variants or it will look wrong.

### 11. Images

- All images use the framework's image component (next/image `<Image>`, Nuxt `<NuxtImg>`, etc.) — never raw `<img>` tags
- `fill` or `layout="fill"` images must have a parent with `position: relative` and explicit dimensions
- Consistent border-radius on image containers across the site
- Alt text present on all meaningful images

### 12. Accessibility Contrast

Using the minimum standards from the brand guide (or WCAG AA if no brand guide exists):

| Context | Minimum ratio |
|---------|--------------|
| Body text (any size) | 4.5:1 |
| Large text (≥18px / ≥14px bold) | 3:1, target 4.5:1 |
| Interactive elements (buttons, links, inputs) | 4.5:1 in all states |
| Non-text (borders, icons, focus rings) | 3:1 |

For each violation:
- If a color token is being used in a context where it doesn't meet the ratio (e.g., a muted color on body text), swap to a token that does
- If the token itself is the problem, note it as a brand-level issue that needs a design decision — don't unilaterally change token values
- Pay special attention to: text on gradient backgrounds (test both ends of the gradient), disabled/placeholder text, and hover states

---

## Logging and verification

### During the sweep

For each file you modify, note:
- File path
- What was changed
- Which category (1–12) the fix falls under

### After the sweep

1. **Run the build** — the project must compile cleanly
2. **Run the linter** — fix any new lint errors introduced
3. **Create a changelog** — write a summary of all changes, grouped by category, saved in the project's docs/changelogs directory (or similar). Include counts: "Fixed 14 raw hex values across 8 files, standardized 6 button implementations, aligned hero sections on 4 pages."
4. **List unresolved items** — if you found issues that require a design decision (e.g., "copper token doesn't meet AA at body text size — needs stakeholder input on whether to darken it or restrict its usage"), list them separately as recommendations.

---

## Tips

- Work file by file, not category by category. It's more efficient to fix all 12 categories in one file before moving to the next.
- The layout/container category (#3) is the hardest to get right because misalignment can be subtle. Check the actual computed widths at a few viewport sizes, not just the class names.
- Don't create new utility classes or components without checking if one already exists. The goal is consolidation, not proliferation.
- If a file is already fully conformant, skip it and move on. Don't touch files that don't need changes.
- When in doubt about intent (is this deviation intentional?), fix it and note it in the changelog. The user can revert if it was on purpose.
