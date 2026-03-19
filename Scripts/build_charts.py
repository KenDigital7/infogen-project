"""
build_charts.py
---------------
Reads cleaned data from Data/Processed/ and outputs chart SVGs to Assets/Charts/.

Supported chart types:
  big_number       -- Single dominant stat with optional label
  ranked_bar       -- Horizontal bar chart ranked by value
  before_after     -- Side-by-side or arrow comparison of two values
  donut            -- Single-series donut with centre label
  slope            -- Two-point slope chart showing change over two periods
  lollipop         -- Ranked lollipop chart (clean alternative to bar)

Usage:
  python Scripts/build_charts.py --type big_number --data Data/Processed/example_dataset.csv --out Assets/Charts/
  python Scripts/build_charts.py --all --data Data/Processed/example_dataset.csv --out Assets/Charts/

Options:
  --type     Chart type to generate (see list above)
  --all      Generate all chart types from the dataset
  --data     Path to the processed CSV file
  --out      Output folder for SVG files
  --theme    Path to JSON colour/font theme file (optional, uses defaults if omitted)
"""

import argparse
import os
import json
import sys
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import pandas as pd
import numpy as np

# ---------------------------------------------------------------------------
# Default brand theme -- override with --theme path/to/theme.json
# ---------------------------------------------------------------------------
DEFAULT_THEME = {
    "accent":      "#1A1A2E",
    "highlight":   "#E94560",
    "neutral":     "#B0B0C0",
    "background":  "#FFFFFF",
    "text_dark":   "#1A1A2E",
    "text_light":  "#FFFFFF",
    "font_family": "sans-serif",
    "font_size_headline": 52,
    "font_size_label":    18,
    "font_size_source":   14,
}


def load_theme(path=None):
    if path and os.path.exists(path):
        with open(path) as f:
            overrides = json.load(f)
        theme = {**DEFAULT_THEME, **overrides}
    else:
        theme = DEFAULT_THEME.copy()
    return theme


def ensure_dir(path):
    os.makedirs(path, exist_ok=True)


# ---------------------------------------------------------------------------
# Utility: save figure as SVG, close, return output path
# ---------------------------------------------------------------------------
def save_svg(fig, out_dir, filename):
    ensure_dir(out_dir)
    path = os.path.join(out_dir, filename)
    fig.savefig(path, format="svg", bbox_inches="tight", transparent=False)
    plt.close(fig)
    print(f"  Saved: {path}")
    return path


# ---------------------------------------------------------------------------
# Chart generators
# ---------------------------------------------------------------------------

def chart_big_number(df, out_dir, theme, stem):
    """Single dominant statistic. Expects columns: metric_value, metric_unit, hook, citation_short."""
    row = df.iloc[0]
    value = str(row.get("metric_value", ""))
    unit  = str(row.get("metric_unit", ""))
    hook  = str(row.get("hook", ""))
    cite  = str(row.get("citation_short", ""))

    fig, ax = plt.subplots(figsize=(10, 10))
    fig.patch.set_facecolor(theme["background"])
    ax.set_facecolor(theme["background"])
    ax.axis("off")

    ax.text(0.5, 0.62, value + unit,
            ha="center", va="center", transform=ax.transAxes,
            fontsize=theme["font_size_headline"] * 2,
            fontweight="bold", color=theme["highlight"],
            fontfamily=theme["font_family"])

    ax.text(0.5, 0.42, hook,
            ha="center", va="center", transform=ax.transAxes,
            fontsize=theme["font_size_label"] + 4,
            color=theme["text_dark"], wrap=True,
            fontfamily=theme["font_family"])

    ax.text(0.5, 0.08, cite,
            ha="center", va="bottom", transform=ax.transAxes,
            fontsize=theme["font_size_source"],
            color=theme["neutral"], style="italic",
            fontfamily=theme["font_family"])

    return save_svg(fig, out_dir, f"{stem}_big-number.svg")


def chart_ranked_bar(df, out_dir, theme, stem):
    """Horizontal ranked bar chart. Expects columns: label, value."""
    if "label" not in df.columns or "value" not in df.columns:
        print("  Skipping ranked_bar: needs 'label' and 'value' columns.")
        return

    df = df.sort_values("value", ascending=True).reset_index(drop=True)
    fig, ax = plt.subplots(figsize=(12, max(4, len(df) * 0.9)))
    fig.patch.set_facecolor(theme["background"])
    ax.set_facecolor(theme["background"])

    colors = [theme["highlight"] if i == len(df) - 1 else theme["neutral"]
              for i in range(len(df))]
    bars = ax.barh(df["label"], df["value"], color=colors, height=0.55)

    for bar, val in zip(bars, df["value"]):
        ax.text(bar.get_width() + (df["value"].max() * 0.01),
                bar.get_y() + bar.get_height() / 2,
                str(val), va="center", ha="left",
                fontsize=theme["font_size_label"],
                color=theme["text_dark"],
                fontfamily=theme["font_family"])

    ax.set_xlim(0, df["value"].max() * 1.18)
    ax.tick_params(axis="y", labelsize=theme["font_size_label"],
                   labelcolor=theme["text_dark"])
    ax.tick_params(axis="x", bottom=False, labelbottom=False)
    for spine in ax.spines.values():
        spine.set_visible(False)
    ax.yaxis.tick_left()

    plt.tight_layout()
    return save_svg(fig, out_dir, f"{stem}_ranked-bar.svg")


def chart_before_after(df, out_dir, theme, stem):
    """Two-value before/after comparison. Expects columns: label, before_value, after_value."""
    if not {"label", "before_value", "after_value"}.issubset(df.columns):
        print("  Skipping before_after: needs 'label', 'before_value', 'after_value'.")
        return

    row = df.iloc[0]
    before = float(row["before_value"])
    after  = float(row["after_value"])
    label  = str(row.get("label", ""))

    fig, ax = plt.subplots(figsize=(10, 6))
    fig.patch.set_facecolor(theme["background"])
    ax.set_facecolor(theme["background"])
    ax.axis("off")

    for spine in ax.spines.values():
        spine.set_visible(False)

    ax.text(0.22, 0.65, str(before),
            ha="center", va="center", transform=ax.transAxes,
            fontsize=theme["font_size_headline"] * 1.4,
            fontweight="bold", color=theme["neutral"],
            fontfamily=theme["font_family"])
    ax.text(0.22, 0.38, "Before",
            ha="center", va="center", transform=ax.transAxes,
            fontsize=theme["font_size_label"],
            color=theme["neutral"],
            fontfamily=theme["font_family"])

    ax.text(0.5, 0.60, "→",
            ha="center", va="center", transform=ax.transAxes,
            fontsize=theme["font_size_headline"],
            color=theme["text_dark"],
            fontfamily=theme["font_family"])

    ax.text(0.78, 0.65, str(after),
            ha="center", va="center", transform=ax.transAxes,
            fontsize=theme["font_size_headline"] * 1.4,
            fontweight="bold", color=theme["highlight"],
            fontfamily=theme["font_family"])
    ax.text(0.78, 0.38, "After",
            ha="center", va="center", transform=ax.transAxes,
            fontsize=theme["font_size_label"],
            color=theme["highlight"],
            fontfamily=theme["font_family"])

    ax.text(0.5, 0.12, label,
            ha="center", va="center", transform=ax.transAxes,
            fontsize=theme["font_size_label"],
            color=theme["text_dark"],
            fontfamily=theme["font_family"])

    return save_svg(fig, out_dir, f"{stem}_before-after.svg")


def chart_donut(df, out_dir, theme, stem):
    """Donut chart with centre label. Expects columns: label, value."""
    if "label" not in df.columns or "value" not in df.columns:
        print("  Skipping donut: needs 'label' and 'value' columns.")
        return

    values = df["value"].tolist()
    labels = df["label"].tolist()
    palette = [theme["highlight"]] + [theme["neutral"]] * (len(values) - 1)

    fig, ax = plt.subplots(figsize=(8, 8))
    fig.patch.set_facecolor(theme["background"])
    ax.set_facecolor(theme["background"])

    wedges, _ = ax.pie(values, labels=None, colors=palette,
                       startangle=90, wedgeprops=dict(width=0.45, edgecolor="white"))

    total = sum(values)
    pct = f"{values[0]/total*100:.0f}%"
    ax.text(0, 0, pct, ha="center", va="center",
            fontsize=theme["font_size_headline"],
            fontweight="bold", color=theme["highlight"],
            fontfamily=theme["font_family"])

    ax.legend(wedges, labels, loc="lower center",
              bbox_to_anchor=(0.5, -0.08), ncol=len(labels),
              fontsize=theme["font_size_source"],
              frameon=False)

    plt.tight_layout()
    return save_svg(fig, out_dir, f"{stem}_donut.svg")


def chart_slope(df, out_dir, theme, stem):
    """Two-point slope chart. Expects columns: label, value_start, value_end, period_start, period_end."""
    required = {"label", "value_start", "value_end"}
    if not required.issubset(df.columns):
        print("  Skipping slope: needs 'label', 'value_start', 'value_end'.")
        return

    period_start = df.get("period_start", pd.Series(["Before"] * len(df))).iloc[0]
    period_end   = df.get("period_end",   pd.Series(["After"]  * len(df))).iloc[0]

    fig, ax = plt.subplots(figsize=(8, 8))
    fig.patch.set_facecolor(theme["background"])
    ax.set_facecolor(theme["background"])

    for _, row in df.iterrows():
        vs = float(row["value_start"])
        ve = float(row["value_end"])
        lbl = str(row["label"])
        color = theme["highlight"] if ve > vs else theme["neutral"]
        ax.plot([0, 1], [vs, ve], "o-", color=color, linewidth=2.5, markersize=8)
        ax.text(-0.06, vs, f"{lbl}: {vs}", ha="right", va="center",
                fontsize=theme["font_size_label"] - 2, color=theme["text_dark"],
                fontfamily=theme["font_family"])
        ax.text(1.06, ve, f"{ve}", ha="left", va="center",
                fontsize=theme["font_size_label"] - 2, color=color,
                fontfamily=theme["font_family"])

    ax.set_xticks([0, 1])
    ax.set_xticklabels([str(period_start), str(period_end)],
                       fontsize=theme["font_size_label"],
                       color=theme["text_dark"])
    ax.set_xlim(-0.35, 1.35)
    ax.tick_params(axis="y", left=False, labelleft=False)
    for spine in ax.spines.values():
        spine.set_visible(False)
    ax.xaxis.tick_bottom()

    plt.tight_layout()
    return save_svg(fig, out_dir, f"{stem}_slope.svg")


def chart_lollipop(df, out_dir, theme, stem):
    """Ranked lollipop chart. Expects columns: label, value."""
    if "label" not in df.columns or "value" not in df.columns:
        print("  Skipping lollipop: needs 'label' and 'value' columns.")
        return

    df = df.sort_values("value", ascending=True).reset_index(drop=True)
    fig, ax = plt.subplots(figsize=(12, max(4, len(df) * 0.9)))
    fig.patch.set_facecolor(theme["background"])
    ax.set_facecolor(theme["background"])

    for i, row in df.iterrows():
        color = theme["highlight"] if i == len(df) - 1 else theme["neutral"]
        ax.hlines(row["label"], 0, row["value"], color=theme["neutral"],
                  linewidth=1.5, linestyle="--")
        ax.plot(row["value"], row["label"], "o", color=color, markersize=14)
        ax.text(row["value"] + (df["value"].max() * 0.015), row["label"],
                str(row["value"]), va="center",
                fontsize=theme["font_size_label"],
                color=theme["text_dark"],
                fontfamily=theme["font_family"])

    ax.set_xlim(0, df["value"].max() * 1.2)
    ax.tick_params(axis="y", labelsize=theme["font_size_label"],
                   labelcolor=theme["text_dark"])
    ax.tick_params(axis="x", bottom=False, labelbottom=False)
    for spine in ax.spines.values():
        spine.set_visible(False)

    plt.tight_layout()
    return save_svg(fig, out_dir, f"{stem}_lollipop.svg")


# ---------------------------------------------------------------------------
# Dispatch
# ---------------------------------------------------------------------------

CHART_FUNCTIONS = {
    "big_number":   chart_big_number,
    "ranked_bar":   chart_ranked_bar,
    "before_after": chart_before_after,
    "donut":        chart_donut,
    "slope":        chart_slope,
    "lollipop":     chart_lollipop,
}


def main():
    parser = argparse.ArgumentParser(description="Generate social infographic chart SVGs.")
    parser.add_argument("--type",  help="Chart type to generate", choices=CHART_FUNCTIONS.keys())
    parser.add_argument("--all",   action="store_true", help="Generate all chart types")
    parser.add_argument("--data",  required=True, help="Path to processed CSV file")
    parser.add_argument("--out",   default="Assets/Charts/", help="Output folder")
    parser.add_argument("--theme", help="Optional JSON theme override file")
    args = parser.parse_args()

    if not os.path.exists(args.data):
        print(f"Error: data file not found: {args.data}")
        sys.exit(1)

    df = pd.read_csv(args.data)
    theme = load_theme(args.theme)
    stem = os.path.splitext(os.path.basename(args.data))[0]

    targets = list(CHART_FUNCTIONS.keys()) if args.all else ([args.type] if args.type else [])

    if not targets:
        print("Specify --type <chart_type> or --all")
        parser.print_help()
        sys.exit(1)

    print(f"Generating {len(targets)} chart(s) from: {args.data}")
    for t in targets:
        print(f"  [{t}]")
        CHART_FUNCTIONS[t](df, args.out, theme, stem)

    print("Done.")


if __name__ == "__main__":
    main()
