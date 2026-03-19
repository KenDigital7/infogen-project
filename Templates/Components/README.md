# Reusable Components

Drop-in SVG building blocks for Affinity templates. Import any of these via **File > Place**, then use **Edit Document → Release** to make elements editable.

## Component Library

| File | Description | Typical placement |
|---|---|---|
| `source-footer.svg` | Citation line with top border | Bottom of any post |
| `stat-card.svg` | Highlighted stat pill/card | Chart zone or overlay |
| `cta-bar.svg` | Pill-shaped CTA button | Below body text |
| `category-tag.svg` | Eyebrow category badge | Above headline |
| `benchmark-line.svg` | Dashed reference line with label | Over chart zone |
| `arrow-annotation.svg` | Curved arrow pointing to a data element | Over chart zone |
| `carousel-marker.svg` | Slide number badge (e.g. 2 / 6) | Top-right of carousel slides |
| `quote-block.svg` | Pull quote with accent bar | Body zone or standalone |

## Wireframes

Template zone layouts for building Affinity masters are in `wireframes/`:

| File | Template | Size |
|---|---|---|
| `linkedin_big-number_wireframe.svg` | Big number post | 1080×1080 |
| `linkedin_ranked-comparison_wireframe.svg` | Ranked bar/lollipop | 1080×1080 |
| `linkedin_before-after_wireframe.svg` | Before/after split | 1080×1080 |
| `instagram_stat-image_wireframe.svg` | Stat overlaid on image | 1080×1350 |
| `story_vertical_wireframe.svg` | Story/reel vertical | 1080×1920 |
| `carousel_slide-01_cover_wireframe.svg` | Carousel cover slide | 1080×1080 |

## How to use wireframes to build Affinity masters

1. Open the wireframe SVG in Affinity Designer
2. Use the zone guides (dashed outlines) to position your background, chart, image, and text layers
3. Delete the guide rectangles once the real elements are in place
4. Set up paragraph styles matching the size guides in the wireframe labels
5. Save the file as `[platform]_[post-type]_master_v01.afdesign` in `Templates/Affinity/`

## Colour Reference

All components use the default palette. To apply your brand colours, update hex values after releasing in Affinity:

| Token | Default hex |
|---|---|
| Highlight / accent | `#E94560` |
| Primary dark | `#1A1A2E` |
| Neutral | `#B0B0C0` |
| Background | `#FFFFFF` |
