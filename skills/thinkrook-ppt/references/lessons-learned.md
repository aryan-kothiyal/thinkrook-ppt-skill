# Lessons learned

Add a line here whenever the same hand-fix happens twice. If the mistake can be detected in the file, also add a check to `scripts/audit_deck.py`.

## Do not repeat

- The PowerPoint theme may still be the Office default. Real colors and Dubai are set on each shape. Do not "fix" the theme unless the designer asks and reviews the template.
- The network graphic belongs on the layout. Do not paste it onto every slide as loose shapes.
- Use the layout title placeholder when one exists. A plain text box breaks outline view and accessibility.
- Speaker notes copied from another lecture are wrong. Notes must be this lecture's script.
- Hidden leftover slides must not ship. The audit flags `show="0"`.
- A slide with no speaker notes is incomplete, except a cover or thank-you slide the storyboard marks as having none.
- Reviewer comments in the `.docx` stay off the slides.
- Demo lectures in a reference deck may be hidden title cards only. Ask before inventing demo slides.
- Do not substitute Dubai with another font because a preview machine lacks it. Report the missing font and keep Dubai in the file.
