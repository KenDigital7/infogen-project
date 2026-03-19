# QA Checklist

Run this checklist on every asset before moving `status` to `approved` in `Content/posts.csv`.

---

## Data Accuracy

- [ ] Every number on screen matches a verified row in `Content/claims.csv`
- [ ] The source page reference in `claims.csv` has been checked against the original report
- [ ] The headline does not overclaim, round up, or misrepresent the data
- [ ] Comparison labels (baseline, benchmark) are clearly stated
- [ ] Confidence level is `high` or `medium` — never publish a `low` confidence claim without a caveat

---

## Copy

- [ ] The hook reads as a standalone sentence — no jargon, no vague subject
- [ ] The subhead directly supports and extends the hook
- [ ] The source citation is present, even if abbreviated
- [ ] CTA text is present if the template includes a CTA zone

---

## Visual

- [ ] Text is readable at mobile feed size (preview at 375px width equivalent)
- [ ] Colour contrast meets a minimum WCAG AA standard for body text
- [ ] There is one clear visual focal point — chart, stat, or image — not three competing for attention
- [ ] The logo or brand mark is in the correct position and size per brand guidelines
- [ ] Brand colours match `Branding/Colors/palette.json` — no off-brand hex values

---

## Images (if applicable)

- [ ] Image file is from `Images/Processed/` — not from `Images/Raw/`
- [ ] Image has a registry entry in `Images/Processed/image-registry.csv`
- [ ] Usage rights are confirmed: `owned`, `licensed`, `stock-free`, `stock-paid`, or `creative-commons`
- [ ] Attribution text is included on-asset if `attribution_required = yes`
- [ ] Image orientation matches the artboard format

---

## Export

- [ ] Export dimensions match the target platform spec (see table below)
- [ ] PNG is exported at 2x or higher resolution
- [ ] File is saved to the correct `Exports/{Platform}/` subfolder
- [ ] File is named per naming convention in `Docs/Workflow/naming-conventions.md`
- [ ] `status` updated to `exported` in `Content/posts.csv`

---

## Platform Export Specs

| Platform | Format | Dimensions |
|---|---|---|
| LinkedIn feed | Single image | 1080 × 1080 px or 1080 × 1350 px |
| LinkedIn carousel | Multi-page PDF | 1080 × 1080 px per slide |
| Instagram feed | Single image | 1080 × 1080 px or 1080 × 1350 px |
| Instagram Stories | Vertical | 1080 × 1920 px |
| X (Twitter) | Single image | 1200 × 675 px (16:9) |
| X Stories | Vertical | 1080 × 1920 px |

---

## Sign-off

| Check | Initials | Date |
|---|---|---|
| Data accuracy | | |
| Copy review | | |
| Visual review | | |
| Export confirmed | | |
