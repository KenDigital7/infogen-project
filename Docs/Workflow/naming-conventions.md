# Naming Conventions

All files in this project follow a consistent naming pattern. Consistent naming makes batch production, search, and version control significantly faster.

## General Rules

- Use lowercase and hyphens instead of spaces: `my-file.svg` not `My File.svg`
- Include a version suffix on everything: `_v01`, `_v02`
- Include date prefix on time-sensitive files: `YYYY-MM_`
- Never include spaces, special characters, or capital letters in filenames

---

## Reports

Pattern: `YYYY-MM_topic_source_vNN.pdf`

| Part | Meaning |
|---|---|
| `YYYY-MM` | Publication month |
| `topic` | Short topic slug |
| `source` | Publisher or origin (abbreviated) |
| `vNN` | Version number |

Examples:
- `2026-03_social-engagement_whatiff_v01.pdf`
- `2026-02_ai-adoption_gartner_v01.pdf`

---

## Processed Data Files

Pattern: `topic_metric-family_vNN.csv`

Examples:
- `social-engagement_by-format_v01.csv`
- `ai-adoption_by-sector_v01.csv`

---

## Chart SVGs

Pattern: `topic_chart-type_platform_variant_vNN.svg`

| Part | Meaning |
|---|---|
| `topic` | Subject matter slug |
| `chart-type` | `big-number`, `ranked-bar`, `before-after`, `donut`, `slope`, `lollipop` |
| `platform` | `linkedin`, `instagram`, `x`, `stories`, `all` |
| `variant` | Optional: `dark`, `light`, `square`, `portrait` |
| `vNN` | Version |

Examples:
- `social-engagement_ranked-bar_linkedin_v01.svg`
- `ai-adoption_big-number_all_v01.svg`
- `growth-rate_before-after_linkedin_portrait_v01.svg`

---

## Images (Raw)

Pattern: `topic_subject_orientation_source_vNN.ext`

Examples:
- `social-media_team-working_landscape_unsplash_v01.jpg`
- `data_screen_portrait_internal_v01.png`

---

## Images (Processed)

Same pattern as Raw, but orientation reflects the crop applied:
- `social-media_team-working_square_unsplash_v01.jpg`
- `social-media_team-working_portrait_unsplash_v01.jpg`
- `social-media_team-working_story_unsplash_v01.jpg`

---

## Affinity Masters

Pattern: `platform_post-type_master_vNN.afdesign` or `.afpub`

| Part | Meaning |
|---|---|
| `platform` | `linkedin`, `instagram`, `x`, `stories`, `multi` |
| `post-type` | `big-number`, `ranked-comparison`, `before-after`, `stat-image`, `carousel`, `story` |
| `master` | Literal word — marks it as a template, not a working file |
| `vNN` | Version |

Examples:
- `linkedin_big-number_master_v01.afdesign`
- `instagram_stat-image_master_v01.afdesign`
- `carousel_report-summary_master_v01.afpub`

---

## Final Export Files

Pattern: `platform_topic_postNN_WxH_vNN.png`

| Part | Meaning |
|---|---|
| `platform` | `linkedin`, `instagram`, `x`, `stories` |
| `topic` | Campaign or report topic slug |
| `postNN` | Sequential post number: `post01`, `post02` |
| `WxH` | Pixel dimensions: `1080x1080`, `1080x1350`, `1080x1920` |
| `vNN` | Version |

Examples:
- `linkedin_social-engagement_post01_1080x1080_v01.png`
- `instagram_ai-adoption_post03_1080x1350_v01.png`
- `stories_growth-rate_post01_1080x1920_v01.png`

---

## Version Control

- `v01` is always the first working version
- Increment to `v02` when a substantially different layout or content version is needed
- Do not use `_final` or `_FINAL` — use version numbers instead
- Keep old versions in the same folder; do not delete them
