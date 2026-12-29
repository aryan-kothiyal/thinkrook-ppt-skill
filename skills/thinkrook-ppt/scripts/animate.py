#!/usr/bin/env python3
"""Add entrance animations (on-click build sequence) to shapes by name. Needs: pip install python-pptx lxml

    from animate import add_entrance_sequence
    add_entrance_sequence(slide, [("Text 40", "fade"), ("Picture 5", "wipe"), ("Box A", "zoom", "with")])

Each item = (shape_name, effect[, trigger]) ; trigger = "click" (default) | "with" (with previous) | "after" (after previous).
Effects: fade (preset 10), wipe (22, from left), zoom (53), appear (1).
Always open the result in PowerPoint and play the slide once — LibreOffice does not preview these reliably.
"""
from lxml import etree
P = "http://schemas.openxmlformats.org/presentationml/2006/main"
NS = {"p": P}
FILTER = {"fade": "fade", "wipe": "wipe(left)"}
PRESET = {"appear": 1, "fade": 10, "wipe": 22, "zoom": 53}

def _effect(idn, spid, kind, node_type, delay=0):
    pid = PRESET[kind]
    sub = 0 if kind in ("appear", "fade", "zoom") else 8
    set_vis = f'''<p:set><p:cBhvr><p:cTn id="{idn+2}" dur="1" fill="hold"><p:stCondLst><p:cond delay="0"/></p:stCondLst></p:cTn>
      <p:tgtEl><p:spTgt spid="{spid}"/></p:tgtEl><p:attrNameLst><p:attrName>style.visibility</p:attrName></p:attrNameLst></p:cBhvr>
      <p:to><p:strVal val="visible"/></p:to></p:set>'''
    if kind == "appear": body = set_vis
    elif kind == "zoom":
        body = set_vis + f'''<p:anim calcmode="lin" valueType="num"><p:cBhvr><p:cTn id="{idn+3}" dur="500" fill="hold"/><p:tgtEl><p:spTgt spid="{spid}"/></p:tgtEl><p:attrNameLst><p:attrName>ppt_w</p:attrName></p:attrNameLst></p:cBhvr><p:tavLst><p:tav tm="0"><p:val><p:fltVal val="0"/></p:val></p:tav><p:tav tm="100000"><p:val><p:strVal val="#ppt_w"/></p:val></p:tav></p:tavLst></p:anim>
        <p:anim calcmode="lin" valueType="num"><p:cBhvr><p:cTn id="{idn+4}" dur="500" fill="hold"/><p:tgtEl><p:spTgt spid="{spid}"/></p:tgtEl><p:attrNameLst><p:attrName>ppt_h</p:attrName></p:attrNameLst></p:cBhvr><p:tavLst><p:tav tm="0"><p:val><p:fltVal val="0"/></p:val></p:tav><p:tav tm="100000"><p:val><p:strVal val="#ppt_h"/></p:val></p:tav></p:tavLst></p:anim>'''
    else:
        body = set_vis + f'''<p:animEffect transition="in" filter="{FILTER[kind]}"><p:cBhvr><p:cTn id="{idn+3}" dur="500"/><p:tgtEl><p:spTgt spid="{spid}"/></p:tgtEl></p:cBhvr></p:animEffect>'''
    return f'''<p:par><p:cTn id="{idn}" presetID="{pid}" presetClass="entr" presetSubtype="{sub}" fill="hold" nodeType="{node_type}">
      <p:stCondLst><p:cond delay="{delay}"/></p:stCondLst><p:childTnLst>{body}</p:childTnLst></p:cTn></p:par>'''

def add_entrance_sequence(slide, items):
    by_name = {sh.name: sh.shape_id for sh in slide.shapes}
    steps, nid = [], 5
    for it in items:
        name, kind = it[0], it[1]; trig = it[2] if len(it) > 2 else "click"
        if name not in by_name: raise KeyError(f"shape '{name}' not on slide; have {sorted(by_name)}")
        steps.append((by_name[name], kind, trig))
    clicks, cur = [], None
    for spid, kind, trig in steps:
        if trig == "click" or cur is None: cur = []; clicks.append(cur)
        cur.append((spid, kind, trig))
    xml = ""
    for grp in clicks:
        inner = ""
        for spid, kind, trig in grp:
            nt = {"click": "clickEffect", "with": "withEffect", "after": "afterEffect"}[trig]
            inner += _effect(nid, spid, kind, nt); nid += 6
        xml += f'''<p:par><p:cTn id="{nid}" fill="hold"><p:stCondLst><p:cond delay="indefinite"/></p:stCondLst><p:childTnLst>
          <p:par><p:cTn id="{nid+1}" fill="hold"><p:stCondLst><p:cond delay="0"/></p:stCondLst><p:childTnLst>{inner}</p:childTnLst></p:cTn></p:par>
          </p:childTnLst></p:cTn></p:par>'''; nid += 2
    timing = f'''<p:timing xmlns:p="{P}"><p:tnLst><p:par><p:cTn id="1" dur="indefinite" restart="never" nodeType="tmRoot"><p:childTnLst>
      <p:seq concurrent="1" nextAc="seek"><p:cTn id="2" dur="indefinite" nodeType="mainSeq"><p:childTnLst>{xml}</p:childTnLst></p:cTn>
      <p:prevCondLst><p:cond evt="onPrev" delay="0"><p:tgtEl><p:sldTgt/></p:tgtEl></p:cond></p:prevCondLst>
      <p:nextCondLst><p:cond evt="onNext" delay="0"><p:tgtEl><p:sldTgt/></p:tgtEl></p:cond></p:nextCondLst></p:seq>
      </p:childTnLst></p:cTn></p:par></p:tnLst></p:timing>'''
    sld = slide._element
    for old in sld.findall("p:timing", NS): sld.remove(old)
    new = etree.fromstring(timing)
    # schema order: ... transition, timing, extLst
    ext = sld.find("p:extLst", NS)
    (ext.addprevious(new) if ext is not None else sld.append(new))
