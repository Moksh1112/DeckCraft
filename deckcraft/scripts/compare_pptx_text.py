#!/usr/bin/env python3
"""Compare per-slide text and notes in two PPTX files without emitting private text.

Structural check only. Does not verify meaning, image text, diagrams, charts,
media, effects, links, or layout. Review every slide visually as well.
Exit 0: exact normalized paragraph multiset and note match, 1: differences,
2: input/parse failure.
"""
import argparse
from collections import Counter
import json
import posixpath
import re
import sys
import xml.etree.ElementTree as ET
import zipfile
from inspect_pptx import NS, PKG, slides

def normalized(text):
    # Line breaks/whitespace can change with design while words/punctuation cannot.
    return " ".join(text.split())

def paragraph_text(root):
    result = Counter()
    for p in root.findall(".//a:p", NS):
        text = []
        for child in p:
            local = child.tag.split("}")[-1]
            if local in ("r", "fld"):
                text.extend(t.text or "" for t in child.findall("a:t", NS))
            elif local == "br":
                text.append(" ")
        value = normalized("".join(text))
        if value:
            result[value] += 1
    return result

def notes_part(z, slide):
    relpath = posixpath.join(posixpath.dirname(slide), "_rels", posixpath.basename(slide) + ".rels")
    if relpath not in z.namelist():
        return Counter()
    rels = ET.fromstring(z.read(relpath))
    for rel in rels.findall(PKG + "Relationship"):
        if rel.get("Type", "").endswith("/notesSlide") and rel.get("TargetMode") != "External":
            target = rel.get("Target")
            path = target.lstrip("/") if target.startswith("/") else posixpath.normpath(posixpath.join(posixpath.dirname(slide), target))
            return paragraph_text(ET.fromstring(z.read(path)))
    return Counter()

def read_deck(path):
    with zipfile.ZipFile(path) as z:
        p = ET.fromstring(z.read("ppt/presentation.xml"))
        return [(paragraph_text(ET.fromstring(z.read(s))), notes_part(z,s)) for s in slides(z,p)]

def diff(before, after):
    missing, added = before - after, after - before
    reused = Counter()
    for text,n in added.items():
        if any(re.search(r"(?<!\w)" + re.escape(text) + r"(?!\w)", original) for original in before):
            reused[text] = n
    return {"missing_paragraphs": sum(missing.values()),
            "added_paragraphs": sum(added.values()),
            "possible_reused_source_labels": sum(reused.values()),
            "other_added_paragraphs": sum((added-reused).values())}

def compare(before, after):
    rows=[]
    for i in range(max(len(before), len(after))):
        if i >= len(before) or i >= len(after):
            rows.append({"slide": i+1, "status": "extra slide" if i>=len(before) else "missing slide"})
            continue
        text, notes = diff(before[i][0], after[i][0]), diff(before[i][1], after[i][1])
        if text["missing_paragraphs"] or text["added_paragraphs"] or notes["missing_paragraphs"] or notes["added_paragraphs"]:
            rows.append({"slide": i+1,"visible_text":text,"notes":notes})
    return {"original_slides":len(before),"redesigned_slides":len(after),
            "text_status":"review_required" if rows else "exact_normalized_paragraph_match",
            "differences":rows,
            "limitations":"Paragraph multiset per slide (ignores whitespace and internal order). Does not verify image text, charts, non-textual content, semantics, links, hidden state, layout or editability. Manually check all slides and diagram labels."}

def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("original")
    ap.add_argument("redesigned")
    args=ap.parse_args()
    try:
        result=compare(read_deck(args.original),read_deck(args.redesigned))
    except (OSError, zipfile.BadZipFile, ET.ParseError, KeyError, TypeError, ValueError, AttributeError) as exc:
        print("Could not compare PPTX: "+type(exc).__name__, file=sys.stderr)
        return 2
    print(json.dumps(result,indent=2))
    return 1 if result["differences"] else 0
if __name__=="__main__":
    sys.exit(main())
