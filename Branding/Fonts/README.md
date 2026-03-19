# Fonts

Store font files here, or add install notes if licensing prevents file storage.

## Required Fonts

Add your brand fonts here when available.

| Font | Weight(s) | Usage |
|---|---|---|
| Primary Display Font | Bold, ExtraBold | Headlines, stat values |
| Primary Body Font | Regular, Medium | Subheads, labels, source text |

## Installation Notes

If fonts are licensed and cannot be redistributed in this repo:
- Include a `FONTS.txt` file with the font names, foundry, and where to purchase/download
- Ensure every Affinity master file has the correct fonts embedded or notes the required fonts in its layer comments

## Fallback

The current chart generator uses `Arial / sans-serif` as a system fallback. Once brand fonts are confirmed and installed, update `Branding/Colors/palette.json`:

```json
{
  "font_family": "YourFontNameHere"
}
```

Then regenerate all charts via `Scripts/build_charts.py`.
