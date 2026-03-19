# Weekly Production Cadence

A repeatable five-day rhythm for producing a batch of social infographic assets from one or more reports.

---

## Monday — Ingest and Shortlist

**Goal:** Have a verified list of candidate claims ready by end of day.

1. Drop any new source reports into `Reports/`
2. Read through reports and extract candidate stats into `Content/claims.csv`
3. Set `confidence` level on each claim
4. Move supporting notes and working material to `Research/`
5. Target: 10–20 candidate claims shortlisted

---

## Tuesday — Post Matrix

**Goal:** Have a complete `posts.csv` draft with post types, platforms, and templates assigned.

1. Review shortlisted claims in `claims.csv`
2. Select the 4–8 strongest for the week
3. Add rows to `Content/posts.csv` with `status: idea`
4. Assign `platform`, `format`, `visual_mode`, `chart_type`, `template_name`
5. Write `hook` and `subhead` for each post
6. Identify which posts need images — note `image_candidate` from claims
7. Advance posts to `status: draft`

---

## Wednesday — Assets

**Goal:** Charts and images are production-ready.

1. Clean data for charting into `Data/Processed/`
2. Generate chart SVGs using `Scripts/build_charts.py`
3. Verify charts landed in `Assets/Charts/` and look correct
4. Select supporting images from `Images/Raw/` if needed
5. Prepare crops and save to `Images/Processed/`
6. Update `image-registry.csv` with any new images

---

## Thursday — Composition and QA

**Goal:** Assets are composed, refined, and QA-approved in Affinity.

1. Open the relevant Affinity master from `Templates/Affinity/`
2. Place chart SVGs and images into the layout
3. Update headline, stat, subhead, source, and CTA text zones
4. Export intermediate working version to `Assets/Exports/`
5. Run QA checklist from `Docs/Workflow/qa-checklist.md`
6. Fix any issues
7. Advance status to `approved` in `posts.csv`

---

## Friday — Export and Review

**Goal:** Final platform exports delivered and performance notes filed.

1. Export platform assets from Affinity Export Persona
2. Save to correct `Exports/{Platform}/` subfolder
3. Name files per naming convention
4. Update `status` to `exported` in `posts.csv`
5. Review performance notes from the previous week's posts
6. Update `Research/` or `Docs/Workflow/` with any lessons

---

## Output Targets Per Week

| Volume | Description |
|---|---|
| Minimum | 3 posts from 1 report |
| Standard | 5–7 posts from 1–2 reports |
| High | 8–12 posts from 2–3 reports (requires additional production time) |
