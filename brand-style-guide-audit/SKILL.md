---
name: brand-style-guide-audit
description: >
  Comprehensive brand style guide auditor and generator for any website codebase. Creates a living /brand page documenting colors, typography, accessibility contrast, layout/margins, buttons, taxonomy, iconography, and animations — then sweeps the entire codebase for conformance violations and fixes them. Use this skill whenever the user mentions: brand guide, style guide, design system, design audit, brand conformance, accessibility audit, contrast audit, WCAG compliance, color tokens, typography standards, layout consistency, button standardization, visual consistency, brand page, or wants to enforce a unified visual standard across their site. Also trigger when the user wants to "clean up" or "standardize" the look and feel of a website, even if they don't use the word "brand."
---

# Brand Style Guide Audit

A two-phase skill for (1) extracting and documenting a website's design system into a living brand style guide page, and (2) sweeping the entire codebase to enforce conformance.

This skill works with any frontend codebase (Next.js, React, Vue, static HTML, etc.) but is optimized for component-based frameworks with CSS/Tailwind design tokens.

---

## Phase 1: Create the Brand Style Guide Page

### Step 0 — Discover the design system

Before writing any code, read these sources of truth (adapt paths to the project):

- The main CSS file (globals.css, styles.css, tailwind config, theme files)
- The root layout (fonts, metadata)
- Any existing design system docs (.claude/rules/, docs/, README)
- Component files to find actual usage patterns

Build a mental model of what the design system *is* before documenting it.

### Step 1 — Create the /brand route

Create a new page at the project's brand route (e.g., `src/app/brand/page.tsx` for Next.js). This page should use the site's own design system — it's a living reference, not an external doc.

The page must include these sections, each with **live rendered examples** and the class/token to use:

#### 1. Color Palette

Render every design token as swatches showing:
- Light and dark mode values
- Hex codes and CSS variable names
- Tailwind/utility class names
- WCAG contrast ratio against the default background
- Compliance level (AAA / AA / AA-Large / Fail)

Flag any raw hex values, default Tailwind palette classes (gray-*, zinc-*, blue-*, etc.), or inline color styles found in the codebase that should be using tokens instead.

#### 2. Typography

Show every font family in use. Render live examples of each heading level (h1–h4), body, small, and monospace text at their actual sizes and weights. Document:
- font-family, font-size, font-weight, line-height, letter-spacing
- Which font is for what (headings, body, data/metrics, code)
- Pull values from the actual CSS — don't invent sizes

#### 3. Accessibility & Contrast Audit

This is the most important section. For every text color + background color combination that exists or could exist on the site:

- **Compute contrast ratios programmatically** from actual hex values (use the bundled `contrast_audit.py` script or compute client-side)
- Render a **matrix/table** of every foreground/background pair in both light and dark mode
- Mark each cell: **AAA** (>=7:1), **AA** (>=4.5:1), **AA-Large** (>=3:1), or **FAIL**
- Use green/yellow/red visual indicators

**Minimum Standards** (display prominently at the top of this section):

| Context | Minimum | Target |
|---------|---------|--------|
| Body text (any size) | AA (4.5:1) | AAA (7:1) |
| Large text (>=18px regular / >=14px bold) | AA-Large (3:1) | AA (4.5:1) |
| Interactive elements (buttons, links, forms) | AA (4.5:1) | AAA (7:1) |
| Non-text contrast (borders, icons, focus rings) | 3:1 | 4.5:1 |

**Specifically flag these problem areas:**
- Text colors that only barely pass AA (ratio between 4.5:1 and 5:1)
- Any color restricted to large text only (like copper/gold tones)
- Text on gradient backgrounds — test against both the darkest and lightest gradient stops
- Subtle/muted text (placeholder, disabled, secondary) on both light and dark backgrounds
- Interactive element states: hover backgrounds, focus rings, active states
- Any combination that FAILS — provide a recommended fix (e.g., "darken to #XXXXXX to reach 4.5:1")

#### 4. Layout & Spacing System

Audit every page in the codebase and document the canonical layout model:

**Width model** — Document the responsive width tiers. A common pattern:
- Mobile: X% width
- Tablet: Y% width
- Desktop: Z% width
- Max-width cap (e.g., 1200px)

Verify that **all width-controlling elements share the same model**: navigation, hero sections, content containers, footers. If they diverge (e.g., nav uses `w-[80%] max-w-[1200px]` but hero uses fixed pixel margins), flag it and define the canonical standard.

**Container classes** — Document each wrapper class with its exact CSS:
- The primary section wrapper (padding, responsive breakpoints)
- The content container (max-width, margin, padding)
- Any wide/full-width variants

**Spacing rhythm** — Document the vertical spacing between sections, within sections, and component-level gaps. Note any inconsistencies.

**Alignment audit** — Verify that on a given viewport width, the left/right edges of the nav, hero, content, and footer all line up. If they don't, flag the deviations.

#### 5. Buttons

Render live examples of every button variant:
- Primary CTA (color, shape, text color)
- Secondary CTA (light background variant)
- Secondary CTA (dark background variant)
- Show default, hover, focus, and disabled states
- Document when to use each variant
- Include contrast ratios for text vs. background in every state

Flag any buttons in the codebase that use inline Tailwind instead of the button classes.

#### 6. Standardized Elements

Audit the codebase for recurring patterns and document each with a live example:
- **Breadcrumbs** — find all implementations, pick the canonical one
- **Hero sections** — standard layout: heading level, subtext, CTA placement
- **Cards** — the .card class and any variants (border-radius, shadow, hover behavior)
- **Metric displays** — how numbers/stats are styled
- **Gradient backgrounds** — each gradient class with dark mode variants
- **Dividers/separators** — if any standard pattern exists

#### 7. Taxonomy

Catalog the site's content hierarchy:
- Page categories and how they're structured
- Navigation structure (pull from nav/menu config files)
- Tag/label conventions
- Naming patterns for routes, components, data files

#### 8. Iconography

Document:
- The icon library in use (e.g., Lucide React, Heroicons, Font Awesome)
- All icons currently imported across the codebase (grep for imports)
- Icon sizing conventions by context
- Icon + text alignment pattern

#### 9. Animation Patterns

Document the standard motion patterns:
- Scroll-triggered animations (whileInView, IntersectionObserver, etc.)
- Page-load/hero animations
- Stagger/cascade timing
- CSS animation utility classes
- Any animation library constraints (e.g., "@dnd-kit only for drag features")

### Step 2 — Add to navigation

Add the /brand page to the site's navigation (mega menu, footer, sitemap — wherever internal tool pages live).

### Step 3 — Build and verify

Run the project's build command. Fix any errors. The brand page is now the single source of truth.

---

## Phase 2: Codebase Conformance Sweep

After the brand page is created and reviewed, sweep every file in the codebase.

### Sweep checklist

For **every file** in the app and components directories:

1. **Colors** — Replace raw hex values and default palette classes with design tokens. Verify dark mode works for every color.

2. **Typography** — Standardize heading sizes/weights to match the brand guide. Replace one-off font overrides. Ensure data/metric text uses the monospace font.

3. **Layout** — Every page uses the standard section > container wrapper. Remove redundant max-width or padding overrides that conflict with container classes. Verify width alignment between nav, hero, content, and footer.

4. **Buttons** — Every button uses the defined button classes. No inline Tailwind replicating button styles. Correct variant used per background (dark vs. light).

5. **Cards** — All card-like elements use the .card class. Consistent border-radius, shadow, padding.

6. **Breadcrumbs** — Standardize to one canonical pattern. Extract to a shared component if not already.

7. **Hero sections** — Consistent heading hierarchy (h1 for page title). Consistent spacing and CTA placement.

8. **Icons** — All from the designated icon library. Consistent sizing. No inline SVGs duplicating available library icons.

9. **Animations** — Correct trigger pattern (scroll vs. mount). Consistent stagger timing. No animation on elements that shouldn't animate.

10. **Gradients** — Standard gradient classes used. Dark mode variants specified for all gradient stops.

11. **Images** — Framework image component used (e.g., next/image), no raw `<img>` tags. Fill-mode images have relative parent with dimensions.

12. **Accessibility** — Every text/background combination meets the minimum contrast standard from the brand guide. Fix any violations with recommended colors from the contrast matrix.

### Logging

For each file changed, log what was fixed. After all changes, create a changelog summarizing the sweep.

### Final verification

Run the build. Run linting. Verify nothing broke.

---

## Bundled Scripts

### `scripts/contrast_audit.py`

A standalone Python script that:
- Accepts a list of color hex values (foreground and background)
- Computes WCAG 2.1 relative luminance and contrast ratios for every pair
- Outputs a JSON matrix with ratio, AA/AAA pass/fail, and recommended fixes for failures
- Can be run standalone or called from the brand page build process

Usage:
```bash
python scripts/contrast_audit.py --colors '{"ember":"#C43322","charcoal":"#1D1D1F","ash":"#F5F5F7","electric":"#2F6D8E","copper":"#C17D3A","slate":"#5B6470"}' --backgrounds '{"ash":"#F5F5F7","white":"#FFFFFF","offblack":"#0F0F0F","dark-card":"#1A1A1A"}'
```

The script also accepts `--suggest-fix` to output darkened/lightened alternatives for any failing combinations.

---

## Tips for best results

- Run Phase 1 first, review the brand page with the site owner, and only then run Phase 2. The brand page defines the standard; the sweep enforces it.
- The accessibility contrast section often reveals that "it looked fine to me" colors are actually below AA. Trust the math.
- For gradient backgrounds, test contrast against both the lightest and darkest stops — text that passes on the dark end might fail on the light end.
- Layout alignment issues (nav vs. hero vs. content not lining up) are the most commonly overlooked inconsistency. The width model audit catches these.
