# Content Schema Reference

Every infographic in this workflow starts from two production tables: `claims.csv` and `posts.csv`. Neither is a design file. Both are editorial tools that force every asset to start from a verified fact rather than a visual idea.

---

## claims.csv

**Location:** `Content/claims.csv`

**Purpose:** One row per extractable claim from a source report. This is the single source of truth for every stat, metric, or insight that may become a social asset.

| Field | Type | Description |
|---|---|---|
| `claim_id` | string | Unique ID, format `CL-NNN` |
| `report_file` | string | Exact filename from `Reports/` |
| `source_page` | integer | Page number in the source document |
| `claim_text` | string | The raw claim in plain language |
| `metric_value` | number | The primary numeric value |
| `metric_unit` | string | Unit: `%`, `x`, `$`, `pts`, etc. |
| `comparison_value` | number | Baseline or benchmark to compare against |
| `comparison_label` | string | Description of the comparison baseline |
| `confidence` | enum | `high`, `medium`, `low` — based on sample size and methodology |
| `citation_short` | string | Short form for on-asset attribution |
| `citation_long` | string | Full citation for QA and verification |
| `image_candidate` | string | Optional filename from `Images/Raw/` or `Images/Processed/` |
| `notes` | string | Editorial notes, caveats, suggested post types |

**Rules:**
- Never add a claim without verifying `source_page`
- Mark `confidence: low` any time the sample size is under 100 or methodology is unclear
- A `claim_id` must exist in this table before it can be referenced in `posts.csv`

---

## posts.csv

**Location:** `Content/posts.csv`

**Purpose:** One row per planned social asset. This is the production tracker. It links a claim to a template, a platform, and an export path.

| Field | Type | Description |
|---|---|---|
| `post_id` | string | Unique ID, format `POST-NNN` |
| `claim_id` | string | FK to `claims.csv` |
| `platform` | enum | `LinkedIn`, `Instagram`, `X`, `Stories` |
| `format` | enum | `single-image`, `carousel`, `story` |
| `visual_mode` | enum | `data-led`, `image-led`, `hybrid` |
| `hook` | string | The scroll-stopping headline — one sentence, no jargon |
| `subhead` | string | Secondary copy supporting the hook |
| `chart_type` | enum | `big-number`, `ranked-comparison`, `before-after`, `stat-image`, `donut`, `slope`, `bar`, `lollipop` |
| `image_asset` | string | Optional path to image in `Images/Processed/` |
| `template_name` | string | Exact Affinity master filename from `Templates/Affinity/` |
| `status` | enum | `idea`, `draft`, `in-review`, `approved`, `exported` |
| `export_target` | string | Target subfolder in `Exports/` |
| `owner` | string | Name or initials of person responsible |

**Status flow:**
```
idea → draft → in-review → approved → exported
```

**Rules:**
- `hook` must read as a standalone sentence that could stand alone as a pull quote
- `image_asset` must point to a file in `Images/Processed/`, never `Images/Raw/`
- `template_name` must correspond to an actual `.afdesign` or `.afpub` file in `Templates/Affinity/`
- Only move to `approved` after QA checklist is signed off

---

## image-registry.csv

**Location:** `Images/Processed/image-registry.csv`

**Purpose:** Tracks every processed image, its rights status, and which posts it is used in.

| Field | Description |
|---|---|
| `image_id` | Unique ID, format `IMG-NNN` |
| `filename` | Exact filename in `Images/Processed/` |
| `subject` | What the image shows |
| `orientation` | `square`, `portrait`, `landscape`, `story` |
| `rights` | `owned`, `licensed`, `stock-free`, `stock-paid`, `creative-commons` |
| `source` | Where it came from |
| `attribution_required` | `yes` or `no` |
| `attribution_text` | Full attribution string if required |
| `platform_suitability` | Comma-separated: `LinkedIn`, `Instagram`, `X`, `Stories` |
| `linked_claims` | Comma-separated `claim_id` values |
| `linked_posts` | Comma-separated `post_id` values |
| `notes` | Any restrictions or usage notes |

---

## Post Type Decision Guide

| Use this type | When... |
|---|---|
| `big-number` | One metric tells the whole story on its own |
| `ranked-comparison` | Value comes from ordering or ranking categories |
| `before-after` | Change over time matters more than absolute size |
| `image-led stat post` | Emotion or subject matter should pull attention first |
| `carousel summary` | One report has 3–7 connected insights to sequence |

---

## Image Asset Workflow

### Image Layers: Reference → Raw → Processed

The `Images/` folder has three distinct layers, each serving a different purpose:

| Layer | Location | Purpose | Use In Posts? |
|---|---|---|---|
| **Reference** | `Images/Reference/` | Inspiration, style examples, composition guides, mood boards | **No** — for design direction only |
| **Raw** | `Images/Raw/` | Source images being evaluated for production use | **No** — must be processed first |
| **Processed** | `Images/Processed/` | Final, approved production assets | **Yes** — linked in `posts.csv` |

### Workflow Rules

1. **For inspiration or visual guidance:** Store examples in `Images/Reference/` (covers, styles, mood boards).
2. **For candidate source images:** Place untouched photos in `Images/Raw/`.
3. **After processing:** Crop, resize, and approve, then move to `Images/Processed/`.
4. **Track in registry:** Add every processed image to `Images/Processed/image-registry.csv`.
5. **Link in posts:** Reference only `Images/Processed/` files in the `image_asset` field of `posts.csv`.

### Quick Decision Rules

- **"I should study this for inspiration"** → `Images/Reference/`
- **"This might become part of a post"** → `Images/Raw/`
- **"This is approved and ready to use"** → `Images/Processed/`

---

## Visual Mode Decision Guide

| Use this mode | When... |
|---|---|
| `data-led` | The chart or number is the strongest visual element |
| `image-led` | The image creates emotional context; data supports it |
| `hybrid` | Image and chart share roughly equal weight in the frame |
