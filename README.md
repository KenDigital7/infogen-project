# What Iff — Social Infographic Production System

A repeatable workflow for turning research reports into editable, scroll-stopping social graphics for Affinity Designer and Affinity Publisher.

---

## How It Works

```
Reports + Research
      ↓
Extract claims → Content/claims.csv
      ↓
Plan posts → Content/posts.csv
      ↓
Clean data → Data/Processed/
      ↓
Generate chart SVGs → Assets/Charts/
      ↓
Match templates + images → Templates/Affinity/ + Images/Processed/
      ↓
Compose in Affinity
      ↓
Export to platform folders → Exports/
```

---

## Folder Map

| Folder | Purpose |
|---|---|
| `Branding/` | Logos, colours, fonts, brand guidelines |
| `Reports/` | Source reports (PDF or markdown) |
| `Research/` | Raw notes, screenshots, working material |
| `Images/Reference/` | Inspiration, style guides, composition examples (not for production) |
| `Images/Raw/` | Untouched source photography/imagery |
| `Images/Processed/` | Cropped, production-ready image assets |
| `Data/Raw/` | Extracted tables and source data |
| `Data/Processed/` | Cleaned CSV files ready for chart generation |
| `Content/` | claims.csv, posts.csv — the editorial backbone |
| `Assets/Charts/` | Generated SVG chart files |
| `Assets/Exports/` | Intermediate working exports |
| `Templates/Affinity/` | Affinity master files (.afdesign, .afpub) |
| `Templates/Components/` | Reusable SVG components and wireframe layouts |
| `Exports/LinkedIn/` | Final LinkedIn post exports |
| `Exports/Instagram/` | Final Instagram post exports |
| `Exports/X/` | Final X (Twitter) post exports |
| `Exports/Stories/` | Final Stories/Reels vertical exports |
| `Scripts/` | Chart generation script and setup |
| `Docs/Workflow/` | SOPs, naming conventions, QA checklist |

---

## Quick Start

### 1. Add a report
Drop the PDF into `Reports/` using the naming convention:
`YYYY-MM_topic_source_v01.pdf`

### 2. Extract claims
Open `Content/claims.csv` and add rows for each stat or insight you want to use.

### 3. Plan posts
Open `Content/posts.csv` and add rows for each planned social asset. Assign `platform`, `format`, `visual_mode`, `chart_type`, and `template_name`.

### 4. Clean data
Extract the data for each chart into `Data/Processed/` as a CSV.

### 5. Generate charts
```powershell
python Scripts/build_charts.py --type ranked_bar --data "Data/Processed/your-data_v01.csv" --out "Assets/Charts/" --theme "Branding/Colors/palette.json"
```
See `Scripts/README.md` for all chart types and usage.

### 6. Compose in Affinity
Open the relevant master from `Templates/Affinity/`. Save As a working file. Place your chart SVG, image, and update text zones. Run the QA checklist.

### 7. Export
Use Export Persona in Affinity to output to `Exports/{Platform}/`. Name per convention. Update `status` to `exported` in `posts.csv`.

---

## Key Documents

- `Docs/Workflow/content-schema.md` — field definitions for claims.csv and posts.csv
- `Docs/Workflow/naming-conventions.md` — file naming rules
- `Docs/Workflow/qa-checklist.md` — QA sign-off before exporting
- `Docs/Workflow/weekly-cadence.md` — production rhythm
- `Templates/Affinity/README.md` — how to build and use Affinity masters
- `Templates/Components/README.md` — reusable SVG components
- `Scripts/README.md` — chart generator usage

---

## Setup Requirements

- **Affinity Designer 2** or **Affinity Publisher 2** for template composition and export
- **Python 3.11+** for automated chart generation (optional but recommended)
  - Install from https://python.org/downloads
  - Then: `pip install -r Scripts/requirements.txt`
- No other software required

---

## Pilot Run

A full pilot run using sample data is documented in `Docs/Workflow/pilot-run-results.md`.  
Pilot outputs are in `Exports/LinkedIn/` and `Exports/Stories/`.
