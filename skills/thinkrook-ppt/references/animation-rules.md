# Animation & transition rules (matches reference deck)

- **Entrance only** (Wipe, Fade, Zoom; Appear for tiny items). Emphasis only for a single "look here" pulse. No exit animations, no motion paths, no spin/bounce.
- Every slide after the divider builds **step by step on click**, in the same order the instructor speaks. Click count ≈ number of spoken beats (typically 3–8).
- Reveal order: parent/context first → new concept → example → takeaway.
- Direction: Wipe from left for flows (left→right). Fade for labels/text. Zoom for logos and icons.
- Connectors appear **with** (or right after) the node they point to, never alone.
- Speech bubbles: User bubble (click) → model bubble (click) → follow-up (click).
- Duration 0.5 s default; use "after previous" only for pairs that should read as one thing.
- Slide transition: soft Fade on every slide (reference uses a slow fade, 2 s on a few openers) — consistent across the deck.
- Never animate the footer, logos, or the network graphic.

## How the agent adds them
`scripts/animate.py` → `add_entrance_sequence(slide, [("ShapeName","fade"), ("Other","wipe","with"), …])`.
Give shapes **meaningful names** when you create them (`bubble_user`, `arrow_1`) so the sequence is readable.
Always tell the user to play each slide once in PowerPoint (slide show mode) — LibreOffice cannot preview these.
