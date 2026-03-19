# Brand Colour Palette

Update these values when brand guidelines are confirmed.
The `palette.json` in this folder is used by `Scripts/build_charts.py` to apply brand colours to generated charts.

## Current Palette

| Name | Hex | Usage |
|---|---|---|
| Accent / Primary | `#1A1A2E` | Backgrounds, headlines, dark elements |
| Highlight / CTA | `#E94560` | Key stats, callouts, accent bars, CTA buttons |
| Neutral | `#B0B0C0` | Secondary labels, source text, inactive elements |
| Background | `#FFFFFF` | Page background |
| Text Dark | `#1A1A2E` | Body text on light backgrounds |
| Text Light | `#FFFFFF` | Text on dark/highlight backgrounds |

## Usage Rules

- Use `Highlight` for only one dominant element per frame — the stat, bar, or callout that the reader must notice first
- Use `Neutral` for supporting labels, source citations, and baseline comparisons
- Keep backgrounds white unless a dark panel is specifically needed for contrast
- Never use more than two colours in a single chart — use tone and weight to create hierarchy

## Updating Charts

To regenerate SVG charts with updated brand colours:

1. Edit `Branding/Colors/palette.json` with new hex values
2. Run:

```powershell
python Scripts/build_charts.py --all --data "Data/Processed/engagement_by_format.csv" --out "Assets/Charts/" --theme "Branding/Colors/palette.json"
```
