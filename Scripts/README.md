# Scripts

## build_charts.py

Reads cleaned data from `Data/Processed/` and writes chart SVGs to `Assets/Charts/`.

### Setup

1. Install Python 3.11 or newer from https://python.org/downloads
2. From the project root, run:

```powershell
pip install -r Scripts/requirements.txt
```

### Usage

Generate a specific chart type:

```powershell
python Scripts/build_charts.py --type big_number --data "Data/Processed/big_number_example.csv" --out "Assets/Charts/"
```

Generate all chart types from one dataset:

```powershell
python Scripts/build_charts.py --all --data "Data/Processed/engagement_by_format.csv" --out "Assets/Charts/"
```

Apply a custom brand colour/font theme:

```powershell
python Scripts/build_charts.py --type ranked_bar --data "Data/Processed/engagement_by_format.csv" --out "Assets/Charts/" --theme "Branding/Colors/palette.json"
```

### Supported Chart Types

| Type | Use when | Required columns |
|---|---|---|
| `big_number` | One stat tells the whole story | `metric_value`, `metric_unit`, `hook`, `citation_short` |
| `ranked_bar` | Ordering categories by value | `label`, `value` |
| `before_after` | Change matters more than size | `label`, `before_value`, `after_value` |
| `donut` | Part-to-whole breakdown | `label`, `value` |
| `slope` | Trend across two time points | `label`, `value_start`, `value_end`, `period_start`, `period_end` |
| `lollipop` | Clean ranked alternative to bar | `label`, `value` |

### Example datasets in Data/Processed/

- `big_number_example.csv` — single dominant stat
- `engagement_by_format.csv` — ranked comparison (bar, lollipop, donut)
- `before_after_example.csv` — two-value comparison
- `slope_example.csv` — two-period trend

### Output

All SVGs land in `Assets/Charts/`. File naming pattern:

```
{dataset-stem}_{chart-type}.svg
```

Example: `engagement_by_format_ranked-bar.svg`

### Importing into Affinity

1. In Affinity Designer or Publisher, use **File > Place** to import the SVG
2. Select the placed object, click **Edit Document** in the toolbar
3. Expand the layer, select all child layers, right-click, choose **Release**
4. The chart is now fully editable vector elements
