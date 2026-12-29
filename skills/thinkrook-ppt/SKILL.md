---
name: thinkrook-ppt
description: Build branded ThinkRook and Thinknyx course PowerPoint decks from an instructor script. Use when the user provides a course script, lecture notes, a .docx script, or asks for lecture slides, a section deck, a storyboard, or an animated course presentation.
---

# ThinkRook course-deck skill

Turn an instructor script into a storyboard, then a branded animated `.pptx`, then a QA hand-off. The human designer approves the storyboard and polishes the deck.

This skill folder is the source of truth. Resolve every path below from the directory that contains this `SKILL.md`. Call that directory `SKILL_DIR`. Do not look for a separate kit folder.

## Read before building

1. `references/design-system.md` for size, fonts, colors, and layout geometry.
2. `references/script-to-slides.md` for what belongs on a slide.
3. `references/slide-patterns.md` and `assets/reference/Section-2_reference.pptx` for the look to copy.
4. `references/animation-rules.md` before adding builds.
5. `references/lessons-learned.md` for mistakes that must not be repeated.

## Hard rules

- Build only from `assets/template/ThinkRook_Template.pptx`. Use layout names TITLE, CONTENT, FEATURE, and DEFAULT. Do not start from a blank presentation.
- Slide size is 13.333 x 7.5 in. Use Dubai for text and Consolas only for code, package names, and model IDs. Do not substitute fonts.
- Use only the palette in `references/design-system.md`.
- Keep greetings, outros, reviewer comments, the References list, and URLs longer than a domain off the slides.
- Reviewer comments are feedback on the script. Report them. Do not turn them into slide content.
- Do not invent facts, model names, versions, prices, or logos. If a visual is requested and the file is missing from `assets/`, add a labeled placeholder such as `LOGO: Ollama` and list it in the hand-off.
- Write outputs to `outputs/<lecture-id>/` in the current working directory. Do not edit files inside `SKILL_DIR`. Do not overwrite the user's source files.
- Ask before a choice that changes the whole deck, such as whether a demo lecture gets slides. Otherwise state assumptions in the storyboard.

## Workflow

Do not skip the approval gate.

1. Parse the script:
   `python SKILL_DIR/scripts/parse_script.py <script.docx> > outputs/<id>/script_parsed.md`
   Read the full output, including reviewer comments.
2. Classify the lecture. A concept lecture needs slides. A demo lecture is a screen recording: ask whether the user wants no slides, one agenda slide, or a recap. Default is one agenda slide and one recap slide.
3. Write `outputs/<id>/storyboard.md` using `references/storyboard-template.md` and the chunking rules in `references/script-to-slides.md`. Stop and wait for approval.
4. After approval, build `outputs/<id>/<id>.pptx` with python-pptx from the template. Follow the design system. Reuse the slide patterns.
5. Add entrance builds with `scripts/animate.py`, following `references/animation-rules.md`. Give shapes readable names.
6. Speaker notes are the script text that slide covers, verbatim, with cue tags removed. Never copy notes from another lecture.
7. Render slides when LibreOffice and Poppler are available, and look at every slide. Then run:
   `python SKILL_DIR/scripts/audit_deck.py outputs/<id>/<id>.pptx`
   Fix every warning, or explain it.
8. Hand off: slide count, placeholders still needed, animations to verify in PowerPoint, and open script questions.

## Rendering

`soffice --headless --convert-to pdf deck.pptx`, then `pdftoppm -r 80 -png deck.pdf slide`. LibreOffice does not play animations. Judge layout only. The person opens the file in PowerPoint and plays each slide once.

## Done when

Every script paragraph is covered by a slide or listed as deliberately skipped, every visual cue is resolved or listed as a placeholder, the audit has no unexplained warnings, and the renders were checked.
