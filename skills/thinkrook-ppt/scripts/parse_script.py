#!/usr/bin/env python3
"""Turn an instructor script (.docx) into a clean, structured markdown file for storyboarding.

- Splits into lectures on headings like "Section - 2.1: Title"
- Keeps **bold** key terms (these are usually the on-slide keywords)
- Extracts instructor cues: <show this image ...>, <recreate ... for ppt>, (recreate ...)
- Lists reviewer comments SEPARATELY (they are feedback on the script, never slide content)
- Drops the References block into its own section

Usage: python parse_script.py Section_2.docx > storyboard_input.md
"""
import re, sys, zipfile
from docx import Document

CUE = re.compile(r"[<(]\s*(show|recreate|use|add|display|insert)[^>)]*[>)]", re.I)
LECTURE = re.compile(r"^\s*Section\s*-?\s*(\d+\.\d+)\s*[:.\-–]\s*(.+)$", re.I)

def comments(path):
    try:
        x = zipfile.ZipFile(path).read("word/comments.xml").decode("utf8")
    except KeyError:
        return []
    out = []
    for m in re.finditer(r'<w:comment [^>]*w:author="([^"]*)"[^>]*>(.*?)</w:comment>', x, re.S):
        out.append((m.group(1), "".join(re.findall(r"<w:t[^>]*>([^<]*)</w:t>", m.group(2)))))
    return out

def para_md(p):
    s = ""
    for r in p.runs:
        t = r.text
        if r.bold and t.strip():
            lead = t[: len(t) - len(t.lstrip())]; trail = t[len(t.rstrip()):]
            s += f"{lead}**{t.strip()}**{trail}"
        else:
            s += t
    s = re.sub(r"\*\*(\s*)\*\*", r"\1", s)       # merge adjacent bold runs
    s = re.sub(r"(\*\*[^*]+?)\*\*(\s*)\*\*", r"\1\2", s)
    return re.sub(r"\s+", " ", s).strip()

def main(path):
    doc = Document(path)
    lectures, cur, in_refs = [], None, False
    for p in doc.paragraphs:
        raw = p.text.strip()
        if not raw:
            continue
        m = LECTURE.match(raw)
        if m:
            cur = {"id": m.group(1), "title": m.group(2).strip(), "paras": [], "refs": []}
            lectures.append(cur); in_refs = False; continue
        if cur is None:
            continue
        if raw.lower().startswith("references"):
            in_refs = True; continue
        (cur["refs"] if in_refs else cur["paras"]).append(p)
    print(f"# Parsed script: {path}\n")
    for L in lectures:
        print(f"## Lecture {L['id']} — {L['title']}\n")
        n = 0
        for p in L["paras"]:
            md = para_md(p)
            cues = [c.group(0) for c in CUE.finditer(md)]
            if cues and len(re.sub(CUE, "", md).strip()) < 5:
                print(f"> 🎯 **CUE (needs a visual):** {md}\n"); continue
            n += 1
            keys = re.findall(r"\*\*(.+?)\*\*", md)
            print(f"[P{n}] {md}")
            if keys: print(f"    keywords: {', '.join(dict.fromkeys(k.strip(' :') for k in keys))}")
            print()
        if L["refs"]:
            print("**References (not for slides):**")
            for p in L["refs"]: print(f"- {p.text.strip()}")
            print()
    cs = comments(path)
    if cs:
        print("---\n## Reviewer comments (feedback on the SCRIPT — do NOT put on slides)\n")
        for a, t in cs: print(f"- {a}: {t}")

if __name__ == "__main__":
    main(sys.argv[1])
