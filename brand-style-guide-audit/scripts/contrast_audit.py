#!/usr/bin/env python3
"""
WCAG 2.1 Contrast Ratio Auditor

Computes contrast ratios for every foreground/background color pair,
grades them against WCAG AA/AAA thresholds, and optionally suggests
fixes for failing combinations by adjusting lightness.

Usage:
    python contrast_audit.py \
        --colors '{"ember":"#C43322","charcoal":"#1D1D1F","electric":"#2F6D8E"}' \
        --backgrounds '{"ash":"#F5F5F7","white":"#FFFFFF","offblack":"#0F0F0F"}' \
        [--suggest-fix] [--output results.json]

Output: JSON with a matrix of all pairs, each containing:
    - ratio: float (e.g., 5.06)
    - grade: "AAA" | "AA" | "AA-Large" | "FAIL"
    - passes_body: bool (>= 4.5:1)
    - passes_large: bool (>= 3:1)
    - passes_aaa: bool (>= 7:1)
    - suggested_fix: hex string (only if --suggest-fix and grade != "AAA")
"""

import argparse
import json
import math
import sys
from typing import Optional


def hex_to_rgb(hex_color: str) -> tuple[int, int, int]:
    """Convert hex color string to RGB tuple."""
    h = hex_color.lstrip("#")
    if len(h) == 3:
        h = "".join(c * 2 for c in h)
    return int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16)


def rgb_to_hex(r: int, g: int, b: int) -> str:
    """Convert RGB tuple to hex string."""
    return f"#{r:02X}{g:02X}{b:02X}"


def relative_luminance(hex_color: str) -> float:
    """
    Calculate WCAG 2.1 relative luminance.
    https://www.w3.org/TR/WCAG21/#dfn-relative-luminance
    """
    r, g, b = hex_to_rgb(hex_color)

    def linearize(c: int) -> float:
        s = c / 255.0
        return s / 12.92 if s <= 0.04045 else ((s + 0.055) / 1.055) ** 2.4

    return 0.2126 * linearize(r) + 0.7152 * linearize(g) + 0.0722 * linearize(b)


def contrast_ratio(fg: str, bg: str) -> float:
    """Calculate WCAG 2.1 contrast ratio between two colors."""
    l1 = relative_luminance(fg)
    l2 = relative_luminance(bg)
    lighter = max(l1, l2)
    darker = min(l1, l2)
    return (lighter + 0.05) / (darker + 0.05)


def grade_ratio(ratio: float) -> str:
    """Grade a contrast ratio against WCAG thresholds."""
    if ratio >= 7.0:
        return "AAA"
    elif ratio >= 4.5:
        return "AA"
    elif ratio >= 3.0:
        return "AA-Large"
    else:
        return "FAIL"


def rgb_to_hsl(r: int, g: int, b: int) -> tuple[float, float, float]:
    """Convert RGB to HSL."""
    r_, g_, b_ = r / 255.0, g / 255.0, b / 255.0
    mx, mn = max(r_, g_, b_), min(r_, g_, b_)
    l = (mx + mn) / 2.0

    if mx == mn:
        h = s = 0.0
    else:
        d = mx - mn
        s = d / (2.0 - mx - mn) if l > 0.5 else d / (mx + mn)
        if mx == r_:
            h = (g_ - b_) / d + (6.0 if g_ < b_ else 0.0)
        elif mx == g_:
            h = (b_ - r_) / d + 2.0
        else:
            h = (r_ - g_) / d + 4.0
        h /= 6.0

    return h, s, l


def hsl_to_rgb(h: float, s: float, l: float) -> tuple[int, int, int]:
    """Convert HSL to RGB."""
    if s == 0:
        v = int(round(l * 255))
        return v, v, v

    def hue2rgb(p: float, q: float, t: float) -> float:
        if t < 0: t += 1
        if t > 1: t -= 1
        if t < 1/6: return p + (q - p) * 6 * t
        if t < 1/2: return q
        if t < 2/3: return p + (q - p) * (2/3 - t) * 6
        return p

    q = l * (1 + s) if l < 0.5 else l + s - l * s
    p = 2 * l - q
    r = hue2rgb(p, q, h + 1/3)
    g = hue2rgb(p, q, h)
    b = hue2rgb(p, q, h - 1/3)

    return int(round(r * 255)), int(round(g * 255)), int(round(b * 255))


def suggest_fix(fg_hex: str, bg_hex: str, target_ratio: float = 4.5) -> Optional[str]:
    """
    Suggest a modified foreground color that meets the target contrast ratio
    against the given background. Adjusts lightness while preserving hue/saturation.
    """
    bg_lum = relative_luminance(bg_hex)
    r, g, b = hex_to_rgb(fg_hex)
    h, s, l = rgb_to_hsl(r, g, b)

    # Determine if we need to go darker or lighter
    # If bg is light, darken the fg. If bg is dark, lighten the fg.
    go_darker = bg_lum > 0.5

    best_hex = None
    step = 0.005

    if go_darker:
        test_l = l
        while test_l >= 0:
            r2, g2, b2 = hsl_to_rgb(h, s, test_l)
            candidate = rgb_to_hex(r2, g2, b2)
            ratio = contrast_ratio(candidate, bg_hex)
            if ratio >= target_ratio:
                best_hex = candidate
                break
            test_l -= step
    else:
        test_l = l
        while test_l <= 1.0:
            r2, g2, b2 = hsl_to_rgb(h, s, test_l)
            candidate = rgb_to_hex(r2, g2, b2)
            ratio = contrast_ratio(candidate, bg_hex)
            if ratio >= target_ratio:
                best_hex = candidate
                break
            test_l += step

    return best_hex


def audit(
    foregrounds: dict[str, str],
    backgrounds: dict[str, str],
    do_suggest_fix: bool = False,
    target_ratio: float = 4.5
) -> dict:
    """
    Run a full contrast audit across all foreground/background pairs.
    Returns a structured result with the matrix and a summary of violations.
    """
    matrix = {}
    violations = []

    for fg_name, fg_hex in foregrounds.items():
        matrix[fg_name] = {}
        for bg_name, bg_hex in backgrounds.items():
            ratio = contrast_ratio(fg_hex, bg_hex)
            ratio_rounded = round(ratio, 2)
            grade = grade_ratio(ratio)

            entry = {
                "fg": fg_hex,
                "bg": bg_hex,
                "ratio": ratio_rounded,
                "grade": grade,
                "passes_aaa": ratio >= 7.0,
                "passes_body": ratio >= 4.5,
                "passes_large": ratio >= 3.0,
            }

            if do_suggest_fix and not entry["passes_body"]:
                fix = suggest_fix(fg_hex, bg_hex, target_ratio)
                if fix:
                    fix_ratio = round(contrast_ratio(fix, bg_hex), 2)
                    entry["suggested_fix"] = fix
                    entry["fix_ratio"] = fix_ratio
                    entry["fix_grade"] = grade_ratio(fix_ratio)

            if grade == "FAIL":
                violations.append({
                    "fg_name": fg_name,
                    "bg_name": bg_name,
                    "ratio": ratio_rounded,
                    "grade": grade,
                })
            elif not entry["passes_body"]:
                violations.append({
                    "fg_name": fg_name,
                    "bg_name": bg_name,
                    "ratio": ratio_rounded,
                    "grade": grade,
                    "note": "Only passes for large text (>=18px regular / >=14px bold)"
                })

            matrix[fg_name][bg_name] = entry

    summary = {
        "total_pairs": len(foregrounds) * len(backgrounds),
        "aaa_count": sum(1 for fg in matrix.values() for e in fg.values() if e["passes_aaa"]),
        "aa_count": sum(1 for fg in matrix.values() for e in fg.values() if e["passes_body"]),
        "large_only_count": sum(1 for fg in matrix.values() for e in fg.values() if e["passes_large"] and not e["passes_body"]),
        "fail_count": sum(1 for fg in matrix.values() for e in fg.values() if not e["passes_large"]),
        "violations": violations,
    }

    return {"matrix": matrix, "summary": summary}


def print_table(results: dict, foregrounds: dict, backgrounds: dict) -> None:
    """Print a human-readable contrast table to stdout."""
    bg_names = list(backgrounds.keys())

    # Header
    header = f"{'':>15}" + "".join(f"{name:>15}" for name in bg_names)
    print(header)
    print("-" * len(header))

    for fg_name in foregrounds:
        row = f"{fg_name:>15}"
        for bg_name in bg_names:
            entry = results["matrix"][fg_name][bg_name]
            cell = f"{entry['ratio']:.2f} {entry['grade']}"
            row += f"{cell:>15}"
        print(row)

    print()
    s = results["summary"]
    print(f"Total pairs: {s['total_pairs']}")
    print(f"  AAA (>=7:1):     {s['aaa_count']}")
    print(f"  AA (>=4.5:1):    {s['aa_count']}")
    print(f"  Large only:      {s['large_only_count']}")
    print(f"  FAIL (<3:1):     {s['fail_count']}")

    if s["violations"]:
        print(f"\nViolations ({len(s['violations'])}):")
        for v in s["violations"]:
            note = f" — {v['note']}" if "note" in v else ""
            print(f"  {v['fg_name']} on {v['bg_name']}: {v['ratio']}:1 ({v['grade']}){note}")


def main():
    parser = argparse.ArgumentParser(description="WCAG 2.1 Contrast Ratio Auditor")
    parser.add_argument(
        "--colors", required=True,
        help='JSON object of foreground colors: {"name": "#hex", ...}'
    )
    parser.add_argument(
        "--backgrounds", required=True,
        help='JSON object of background colors: {"name": "#hex", ...}'
    )
    parser.add_argument(
        "--suggest-fix", action="store_true",
        help="Suggest adjusted foreground colors for failing pairs"
    )
    parser.add_argument(
        "--target-ratio", type=float, default=4.5,
        help="Target contrast ratio for fix suggestions (default: 4.5)"
    )
    parser.add_argument(
        "--output", "-o", type=str,
        help="Output JSON file path (prints to stdout if not specified)"
    )
    parser.add_argument(
        "--table", action="store_true",
        help="Print human-readable table to stdout"
    )

    args = parser.parse_args()

    try:
        foregrounds = json.loads(args.colors)
        backgrounds = json.loads(args.backgrounds)
    except json.JSONDecodeError as e:
        print(f"Error parsing JSON: {e}", file=sys.stderr)
        sys.exit(1)

    results = audit(foregrounds, backgrounds, args.suggest_fix, args.target_ratio)

    if args.table:
        print_table(results, foregrounds, backgrounds)
        print()

    output_json = json.dumps(results, indent=2)

    if args.output:
        with open(args.output, "w") as f:
            f.write(output_json)
        print(f"Results written to {args.output}", file=sys.stderr)
    else:
        print(output_json)


if __name__ == "__main__":
    main()
