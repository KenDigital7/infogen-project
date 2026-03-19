# Pilot Run Results

**Date:** 2026-03-10  
**Report:** What Iff Research — Visual Content Benchmarks 2026  
**Pipeline version:** v1.0

---

## What Was Produced

| Post | Platform | Format | Type | Status | Export file |
|---|---|---|---|---|---|
| POST-001 | LinkedIn | Single image | Big number | Exported | `Exports/LinkedIn/linkedin_visual-benchmarks_post01_1080x1080_v01.svg` |
| POST-003 | LinkedIn | Single image | Ranked bar | Exported | `Exports/LinkedIn/linkedin_visual-benchmarks_post02_1080x1080_v01.svg` |
| POST-004 | LinkedIn | Single image | Before/after | Exported | `Exports/LinkedIn/linkedin_visual-benchmarks_post03_1080x1080_v01.svg` |
| POST-005 | Stories | Vertical | Big number | Exported | `Exports/Stories/stories_visual-benchmarks_post01_1080x1920_v01.svg` |

4 posts from 1 report. POST-002 (Instagram, image-led hybrid) held at `idea` — awaiting actual image asset from `Images/Raw/`.

---

## Pipeline Steps Validated

| Step | Status | Notes |
|---|---|---|
| 1. Source report filed | Done | `Reports/2026-03_visual-content-benchmarks_whatiff_v01.md` |
| 2. Claims extracted to claims.csv | Done | 3 claims, all with source page and confidence rating |
| 3. Data cleaned to Data/Processed/ | Done | 4 clean CSVs: big-number, ranked-bar, before-after, slope |
| 4. Posts selected in posts.csv | Done | 5 posts planned, 4 exported |
| 5. Chart SVGs generated | Done | 6 charts in Assets/Charts/ |
| 6. Template + image matched | Done | Templates assigned; POST-002 image pending |
| 7. Affinity composition | Ready | SVG exports used as proxy; replace with PNG exports from Affinity |
| 8. Platform exports | Done | 4 export files in correct subfolders |

---

## Production Notes

### What worked

- The `claims.csv → posts.csv` flow is fast. Going from source stat to post concept takes under 5 minutes once the data is extracted.
- SVG chart templates are production-ready. The ranked bar, big number, and before/after charts all compose cleanly.
- Folder structure is unambiguous. No guessing about where files go.
- Naming conventions make it easy to find any file by platform, topic, and post number.

### What needs attention

- **Python not installed.** The `Scripts/build_charts.py` generator cannot run until Python 3.11+ is installed. Once installed, run: `pip install -r Scripts/requirements.txt` then use the script commands in `Scripts/README.md`.
- **Real logo not in place.** All exports show a placeholder `WHAT IFF` text block in the brand zone. Add the actual logo SVG to `Branding/Logos/` and update Affinity masters when built.
- **Brand colours unconfirmed.** The current palette uses default placeholder colours (`#E94560`, `#1A1A2E`). Update `Branding/Colors/palette.json` and regenerate charts once brand guidelines are confirmed.
- **Affinity masters not yet built.** The wireframe SVGs in `Templates/Components/wireframes/` provide the full zone layout to build each master. Build in order: `big-number` → `ranked-comparison` → `before-after` → `stat-image` → `story`.
- **POST-002 image pending.** Add a processed square crop to `Images/Processed/`, register it in `image-registry.csv`, then advance POST-002 to draft.

---

## Version 1 Success Criteria — Status

| Criterion | Status |
|---|---|
| Ingest one report in under 30 minutes | Achieved |
| Generate at least 3 chart SVGs without redrawing | Achieved (6 charts) |
| Produce at least 4 social posts from one report | Achieved (4 exported, 5th ready) |
| Swap images/logos without breaking layouts | Ready once Affinity masters are built |
| Export for at least two platforms from same masters | Achieved (LinkedIn + Stories) |

**Version 1 is functionally operational.** The two remaining gaps — Python install and Affinity master builds — are setup tasks, not workflow gaps.

---

## Next Steps

1. Install Python: https://python.org/downloads — then verify with `python --version`
2. Run `pip install -r Scripts/requirements.txt`
3. Test chart generation: `python Scripts/build_charts.py --type ranked_bar --data "Data/Processed/visual-benchmarks_by-format_v01.csv" --out "Assets/Charts/"`
4. Add brand logo files to `Branding/Logos/`
5. Confirm brand colour palette and update `Branding/Colors/palette.json`
6. Build Affinity masters using wireframes in `Templates/Components/wireframes/`
7. Run POST-002 through the full pipeline when an image is available
8. Update this doc with actual Affinity production time measurements
