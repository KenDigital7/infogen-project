# Images / Processed

Store production-ready image assets here. Every file here **must** have a corresponding row in `image-registry.csv` and be linked in `Content/posts.csv` via the `image_asset` field.

These are the only images approved for use in actual social posts and exports.

## What belongs here

- Cropped and resized images ready for Affinity placement
- Background-removed cutouts
- Colour-adjusted or contrast-corrected versions

## Standard crops to prepare per image

| Crop | Dimensions | Platform |
|---|---|---|
| Square | 1080 × 1080 px | LinkedIn, Instagram feed |
| Portrait (4:5) | 1080 × 1350 px | Instagram, LinkedIn |
| Story / Reel | 1080 × 1920 px | Instagram Stories, TikTok |

## Naming Convention

`topic_subject_orientation_source_vNN.ext`

Examples:
- `social-media_team-working_square_unsplash_v01.jpg`
- `data_dashboard-screen_portrait_internal_v01.png`

## Registry

Keep `image-registry.csv` updated every time a new image is added. Fields:
`image_id, filename, subject, orientation, rights, source, attribution_required, attribution_text, platform_suitability, linked_claims, linked_posts, notes`
