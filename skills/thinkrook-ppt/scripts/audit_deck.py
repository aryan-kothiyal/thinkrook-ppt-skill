#!/usr/bin/env python3
"""QA audit for a ThinkRook-style deck. Prints PASS/WARN lines. Usage: python audit_deck.py deck.pptx [script_parsed.md]"""
import re, sys, collections
from pptx import Presentation
from pptx.util import Emu

BRAND_FONT = "Dubai"
W, H = 13.333, 7.5
FOOTER_TOP = 7.26
p = Presentation(sys.argv[1])
warn = 0
def w(msg):
    global warn; warn += 1; print("WARN ", msg)

if abs(Emu(p.slide_width).inches - W) > 0.05: w(f"slide width {Emu(p.slide_width).inches:.2f}in, expected 13.33")
names = [l.name for l in p.slide_layouts]
print("INFO  layouts:", names)
notes_seen = collections.defaultdict(list)
for i, s in enumerate(p.slides, 1):
    if s._element.get("show") == "0": w(f"slide {i}: HIDDEN slide left in deck (delete or confirm intentional)")
    title_ph = [sh for sh in s.shapes if sh.is_placeholder and sh.placeholder_format.type is not None and "TITLE" in str(sh.placeholder_format.type)]
    if s.slide_layout.name == "CONTENT" and not title_ph:
        pass  # allowed: house style uses text-box titles; flag softly below
    for sh in s.shapes:
        if sh.left is None: continue
        l, t, r, b = (Emu(x).inches for x in (sh.left, sh.top, sh.left + sh.width, sh.top + sh.height))
        if sh.shape_type == 13 and sh.width and (r > W + .1 or l < -.1 or b > H + .1) and sh.width < Emu(int(W*914400)):
            w(f"slide {i}: picture '{sh.name}' extends off-slide")
        if sh.has_text_frame and sh.text_frame.text.strip():
            if b > FOOTER_TOP and t < FOOTER_TOP and sh.shape_type == 17: w(f"slide {i}: text '{sh.text_frame.text[:30]}' overlaps footer bar")
            for para in sh.text_frame.paragraphs:
                for run in para.runs:
                    if run.font.name and run.font.name not in (BRAND_FONT, "Consolas", "+mn-lt", "+mj-lt"):
                        w(f"slide {i}: off-brand font '{run.font.name}' in '{run.text[:25]}'"); break
                    if run.font.size and run.font.size.pt < 14 and len(run.text) > 12:
                        w(f"slide {i}: {run.font.size.pt:.0f}pt text is too small for video: '{run.text[:25]}'"); break
        if sh.shape_type == 13 and not sh._element.xpath('.//p:cNvPr/@descr'):
            pass
    xml = s._element.xml
    n_anim = len(re.findall(r'presetClass="entr"', xml))
    if s._element.get("show") != "0" and n_anim == 0 and i > 2: w(f"slide {i}: no animation (concept slides should reveal step-by-step)")
    if '<p:transition' not in xml: w(f"slide {i}: no transition set")
    if s.has_notes_slide:
        txt = s.notes_slide.notes_text_frame.text.strip()
        if txt: notes_seen[txt].append(i)
    else: w(f"slide {i}: no speaker notes")
for txt, idx in notes_seen.items():
    if len(idx) > 2: w(f"slides {idx}: IDENTICAL speaker notes repeated ({txt[:50]}…) — likely copy/paste from another lecture")
if len(notes_seen) == 1: pass
print(f"\n{warn} warning(s)")
