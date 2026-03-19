# Affinity Templates

This folder holds Affinity Designer (`.afdesign`) and Affinity Publisher (`.afpub`) master files.

## Template Library

| File | App | Size | Post Type | Visual Mode |
|---|---|---|---|---|
| `linkedin_big-number_master_v01.afdesign` | Designer | 1080×1080 | Single dominant stat | data-led |
| `linkedin_ranked-comparison_master_v01.afdesign` | Designer | 1080×1080 | Ranked bar / lollipop | data-led |
| `linkedin_before-after_master_v01.afdesign` | Designer | 1080×1080 | Before/after comparison | data-led |
| `instagram_stat-image_master_v01.afdesign` | Designer | 1080×1350 | Stat overlaid on image | hybrid |
| `carousel_report-summary_master_v01.afpub` | Publisher | 1080×1080 | 4–7 slide carousel | data-led |
| `story_vertical_master_v01.afdesign` | Designer | 1080×1920 | Story / reel format | hybrid |

SVG wireframe layouts for all templates are in `Templates/Components/wireframes/`. Use these to trace the zone layout when building masters.

---

## How to Build a Master File

### Step 1: Create artboard

- Open Affinity Designer or Publisher
- New Document → set dimensions per table above
- Set colour space to RGB, DPI to 144 (retina feed quality)
- Name artboard: `[platform]_[post-type]_master`

### Step 2: Add brand colours as swatches

- Open the Swatches panel
- Add from `Branding/Colors/palette.json`:
  - Accent `#1A1A2E`
  - Highlight `#E94560`
  - Neutral `#B0B0C0`
  - Background `#FFFFFF`
- Name each swatch exactly as above

### Step 3: Create named layer groups

Every master must have these named layers, in order from bottom to top:

```
[Group] background      — locked, solid fill rectangle
[Group] brand           — logo placement, accent bar
[Group] image           — image container / placeholder (lock frame, leave content editable)
[Group] chart           — chart SVG container
[Group] headline        — primary text block
[Group] body            — subhead / body text
[Group] source          — attribution / citation text
[Group] cta             — call to action or closing element
```

Lock the `background` and `brand` layers in the master. All other layers should remain editable.

### Step 4: Set up text styles

Create paragraph styles for:

| Style name | Font weight | Size guidance |
|---|---|---|
| `Headline` | Bold / ExtraBold | 60–80pt for 1080px artboard |
| `Stat` | ExtraBold | 120–200pt for 1080px artboard |
| `Label` | Medium | 24–30pt |
| `Source` | Regular, italic | 18–20pt |
| `CTA` | Bold | 26–32pt |

### Step 5: Place chart and image containers

- Draw a rectangle for the `chart` zone
- Draw a rectangle for the `image` zone (image-led or hybrid templates only)
- Set these as frame/crop containers so assets can be swapped without moving the frame
- Label frames clearly in the Layers panel

### Step 6: Add export slices

In Export Persona, create one slice per artboard. Set:
- Format: PNG
- Resolution: 2x (outputs at correct pixel density for feeds)
- Naming: `{platform}_{topic}_{postNN}_{WxH}_v01`

### Step 7: Save as template

- File > Save As > name per convention (e.g. `linkedin_big-number_master_v01.afdesign`)
- Do not Save As template format (`.aftemplate`) unless you want Affinity's built-in template browser

---

## How to Use a Master File

1. Open the `.afdesign` or `.afpub` master
2. **Save As** a new working file immediately — never edit the master directly
   - Working file naming: `linkedin_social-engagement_post01_v01.afdesign`
3. Place the chart SVG: File > Place > select from `Assets/Charts/`
4. Place the image if applicable: File > Place > select from `Images/Processed/`
5. Update text in `headline`, `body`, `source`, `cta` layers
6. Run QA checklist (`Docs/Workflow/qa-checklist.md`)
7. Export via Export Persona to `Exports/{Platform}/`

---

## Making Chart SVGs Editable in Affinity

After placing a chart SVG from `Assets/Charts/`:

1. Select the placed SVG on the canvas
2. Click **Edit Document** in the context toolbar
3. In the Layers panel, expand the layer
4. Select all child layers, right-click → **Release**
5. The chart is now fully editable vector elements
6. Regroup after editing to keep the Layers panel clean

---

## Layer Naming Standard

All layers inside a master must be clearly named. Never leave default names like `Rectangle 3` or `Text 7`.

| Layer name format | Example |
|---|---|
| `[type] description` | `[rect] background-fill` |
| `[text] headline` | `[text] headline` |
| `[svg] chart-container` | `[svg] chart-container` |
| `[img] image-frame` | `[img] image-frame` |
| `[logo] brand-mark` | `[logo] brand-mark` |
