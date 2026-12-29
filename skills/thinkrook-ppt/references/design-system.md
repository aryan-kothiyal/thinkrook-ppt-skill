# Design system (measured from Section-2 reference deck)

## Canvas & layouts (assets/template/ThinkRook_Template.pptx)
| Layout | Use | Key geometry (in) |
|---|---|---|
| TITLE | Section opener (slide 1) and lecture divider (dark bg, play icon) | title placeholder 0.7,1.6 6.1x3.0; subtitle 0.7,4.85; LangChain logo top-left |
| CONTENT | 90% of slides | LangChain logo 0.54,0.24; title placeholder 0.7,0.85 9.6x0.7; body 0.7,2.3 11.9x4.5; ThinkRook logo bottom-right 12.23,6.92 |
| FEATURE | left-title + big visual on right | title 0.7,1.55 5.9x1.0 |
| DEFAULT | empty, rarely used | — |
- Slide 13.333 x 7.5. Footer bar y=7.26 h=0.24, text "LangChain Course | Copyright © Thinknyx Technologies LLP". **Nothing may overlap the footer bar.**
- Keep 0.7 in left/right margin; safe content area y 0.9 → 7.0.

## Typography
- Font: **Dubai** for everything. **Consolas** for code, package names, model IDs (dark chip, white text).
- Slide title: 36 pt (cover 48 pt, divider 40 pt). Concept box / node label: 20–24 pt. Supporting label: min 16 pt. **Nothing under 14 pt** (videos are watched small).
- Max ~12 words per text block on screen. Full sentences from the script go to speaker notes, not onto the slide.

## Palette (hex, no #)
| Role | Hex |
|---|---|
| Primary dark teal (title bg, footer, headings) | 1F3B3B (alt 1E3A3A) |
| Sage mid (connectors, outlines, soft fills) | 8DB5AC |
| Sage light (fills) | A9C7C0 |
| Sage pale (cards, chips bg) | C4D9D4 / DCE7E4 |
| Sage dark accent | 7FA39B |
| Active/highlight blue (current concept node) | 3D7AAA |
| Navy tag (parent-category tag, e.g. "Language Models") | 002060 |
| User-quote label red | FF0000 |
| Success / check green | 00B050 |
| Body grey text | 4A5F5D |
| White | FFFFFF |
Peach/orange tiles are used for the Closed-Source / Open-Source pair — sample the exact value from the reference deck (slide 20) instead of guessing. Keep to ONE accent family per slide.

## Recurring brand elements
- **Network-node graphic** top-right of content slides (sage dots + lines). Belongs on the layout.
- **ThinkRook logo** bottom-right, **LangChain logo** top-left. Do not move or recolor.
- Rounded cards with thin sage outline + soft shadow for providers/logos; speech-bubble callouts for dialogue (User = light blue bubble, model = light green bubble, with avatar icons).
- Check ✓ (green) / cross ✗ (red) icons for can / cannot lists.

## The breadcrumb tree (signature pattern — keep it)
When a lecture drills down a taxonomy (Models → Language Models → LLMs / Chat Models → Closed / Open Source) show the **tree at the top of every slide in that branch**: parent boxes small and outlined, the current node filled **blue 3D7AAA**, siblings outlined/grey. Curved connectors link parent→child. Advance one level per slide so the viewer always knows where they are. (Reference: slides 10–24.)

## Assets
- Provider logos, avatars, icons come from `assets/logos/`, `assets/icons/`, and `assets/images/` only. If missing → labeled placeholder, never a redrawn/guessed logo.
- Images ≥ 1000 px on the long edge, PNG with transparency for logos. Alt text on every picture.
