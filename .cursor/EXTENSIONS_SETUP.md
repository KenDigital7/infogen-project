# Recommended Cursor Extensions

This document outlines the best VS Code / Cursor extensions to enhance your SVG, chart, and design workflow.

## Installation Instructions

In Cursor:
1. Open the Extensions sidebar (`Ctrl+Shift+X` on Windows)
2. Search for each extension by name
3. Click Install

## Recommended Extensions (Priority Order)

### 1. Better SVG
**By**: midudev  
**Purpose**: Live SVG preview, SVGO optimization, side-by-side editing  
**Why it matters**: Since your workflow is heavily SVG-based, live preview while editing `Assets/Charts/`, `Templates/Components/`, and `Exports/` is critical.

**Features**:
- Real-time preview with grid background
- SVGO optimization (30-50% file size reduction)
- Zoom/pan controls
- Dark background toggle
- currentColor control for dynamic styling

---

### 2. Color Highlight
**By**: naumovs  
**Purpose**: Inline color preview in code and config files  
**Why it matters**: Your color system is token-driven via `Branding/Colors/palette.json` and SVG hex values. This extension shows color swatches inline, making palette consistency checks instant.

**Features**:
- Shows color swatches next to hex values
- Works in SVG, JSON, CSS, and markdown
- Quickly verify you're using approved palette colors: `#1A1A2E`, `#E94560`, `#B0B0C0`, `#FFFFFF`

---

### 3. Python
**By**: Microsoft  
**Purpose**: Python language support and IntelliSense  
**Why it matters**: Your primary code asset is `Scripts/build_charts.py`. This extension provides:
- Syntax highlighting
- Linting and error detection
- Go-to-definition for pandas, matplotlib imports
- Quick documentation on hover

---

### 4. Pylance
**By**: Microsoft  
**Purpose**: Advanced Python language server (type checking, refactoring)  
**Why it matters**: Ensures chart generator code is maintainable and catches import/type errors early when extending chart functions.

**Features**:
- Type checking (especially useful for pandas/numpy operations)
- Smart IntelliSense
- Rename refactoring
- Import optimization

**Note**: Requires the `Python` extension; they work together.

---

### 5. Rainbow CSV
**By**: mechatroner  
**Purpose**: CSV visualization and data inspection  
**Why it matters**: Your chart generation pipeline depends on clean CSV inputs in `Data/Processed/`. This extension colorizes CSV columns, making data validation much faster.

**Features**:
- Color-codes each CSV column
- Quick column statistics (hover over headers)
- SQL-like query syntax (optional)
- RBQL (RainbowQuery) for data filtering

**Alternative**: If you prefer a richer data preview, use `Data Preview` instead (see below).

---

### 6. Data Preview (Optional Alternative to Rainbow CSV)
**By**: RandomFractals  
**Purpose**: CSV and data file visualization with charting  
**Why it matters**: If you want to preview chart data inputs as interactive tables or charts before generation, this is more powerful than Rainbow CSV.

**Features**:
- CSV table preview with sorting/filtering
- Built-in charting (quick preview of your data)
- Support for JSON, YAML, Apache Arrow, Parquet
- Export capabilities

**Recommendation**: Use this if you want to validate chart data visually before running `build_charts.py`. Use `Rainbow CSV` if you prefer simplicity.

---

## Optional: Accessibility / WCAG Compliance

### A11yWatch or WCAG Compliance Checker
**Purpose**: Contrast and accessibility checking  
**Why it matters**: Your QA checklist requires WCAG AA minimum contrast. This helps validate text color pairs before export.

**Recommendation**: Optional, but useful if you're creating text-heavy layouts or updating the palette.

---

## Installation Checklist

- [ ] **Better SVG** — live SVG preview
- [ ] **Color Highlight** — inline palette validation
- [ ] **Python** — code support for chart scripts
- [ ] **Pylance** — advanced Python checking
- [ ] **Rainbow CSV** (or **Data Preview**) — CSV inspection

Once installed, restart Cursor and the rules in `.cursor/rules/` will automatically apply to matching file types.

---

## Workflow Integration

### Typical Workflow with These Extensions

1. **Check palette color**: Open `Branding/Colors/palette.json` → Color Highlight shows swatches
2. **Inspect data**: Open a CSV in `Data/Processed/` → Rainbow CSV colorizes columns
3. **Edit chart generator**: Open `Scripts/build_charts.py` → Python/Pylance provide code hints
4. **Generate SVGs**: Run `build_charts.py` → outputs appear in `Assets/Charts/`
5. **Preview SVG**: Open generated SVG → Better SVG shows live preview
6. **Edit in Affinity**: Cursor rules remind you to keep vector-friendly structure

---

## Notes

- These are all VS Code–compatible extensions available in the Cursor marketplace.
- No configuration needed; they work out-of-the-box.
- If you add more chart types to `Scripts/build_charts.py`, Pylance will help catch errors faster.
- The four Cursor rules in `.cursor/rules/` (svg-asset-standards.mdc, chart-generator-contract.mdc, visual-qa-and-branding.mdc, export-and-naming.mdc) will automatically guide you when editing matching files.
