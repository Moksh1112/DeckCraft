#!/usr/bin/env python3
"""Privacy-conscious PPTX inspection, standard library only.

profile: aggregate explicitly declared colors, fonts and sizes; no text, paths
or artwork in the output. audit: heuristic flags; not visual validation.
"""
import argparse
from collections import Counter
import json
import re
import sys
import xml.etree.ElementTree as ET
import zipfile

NS = {
    "a": "http://schemas.openxmlformats.org/drawingml/2006/main",
    "p": "http://schemas.openxmlformats.org/presentationml/2006/main",
    "r": "http://schemas.openxmlformats.org/officeDocument/2006/relationships",
}
PKG = "{http://schemas.openxmlformats.org/package/2006/relationships}"
EMU = 914400

def tag(name):
    prefix, local = name.split(":")
    return "{" + NS[prefix] + "}" + local

def top(c, n=16):
    return [{"value": k, "count": v} for k, v in c.most_common(n)]

def slides(z, presentation):
    # Follow presentation order when relationship data is available.
    import posixpath
    ids = presentation.findall("./p:sldIdLst/p:sldId", NS)
    rels = ET.fromstring(z.read("ppt/_rels/presentation.xml.rels"))
    targets = {r.get("Id"): r.get("Target") for r in rels.findall(PKG + "Relationship")}
    names = []
    for slide in ids:
        target = targets.get(slide.get(tag("r:id")))
        if target:
            path = target.lstrip("/") if target.startswith("/") else posixpath.normpath(posixpath.join("ppt", target))
            names.append(path)
    if not names:
        names = sorted((n for n in z.namelist() if re.fullmatch(r"ppt/slides/slide\d+\.xml", n)),
                       key=lambda n: int(re.search(r"(\d+)\.xml", n).group(1)))
    return names

def inspect(path, mode, min_font=16):
    with zipfile.ZipFile(path) as z:
        p = ET.fromstring(z.read("ppt/presentation.xml"))
        sz = p.find("p:sldSz", NS)
        width, height = int(sz.get("cx")), int(sz.get("cy"))
        names = slides(z, p)
        colors, fonts, sizes = Counter(), Counter(), Counter()
        counts, findings = Counter(), []
        for i, name in enumerate(names, 1):
            root = ET.fromstring(z.read(name))
            if mode == "audit":
                for effect, label in (("gradFill", "explicit_gradient_fill"), ("glow", "explicit_glow_effect")):
                    count = len(root.findall(".//a:" + effect, NS))
                    if count:
                        findings.append({"slide": i, "type": label, "count": count})
            for c in root.findall(".//a:srgbClr", NS):
                val = c.get("val", "")
                if re.fullmatch(r"[0-9a-fA-F]{6}", val):
                    colors["#" + val.upper()] += 1
            for font in root.findall(".//a:latin", NS):
                if font.get("typeface"):
                    fonts[font.get("typeface")] += 1
            tree = root.find("./p:cSld/p:spTree", NS)
            if tree is None:
                continue
            for shape in tree.iter():
                kind = shape.tag.rsplit("}", 1)[-1]
                if kind in ("sp", "pic", "cxnSp", "graphicFrame", "grpSp"):
                    counts[kind] += 1
            for run in root.findall(".//a:r", NS):
                props = run.find("a:rPr", NS)
                val = props.get("sz") if props is not None else None
                if val and val.isdigit():
                    pt = int(val) / 100
                    sizes[pt] += 1
                    if mode == "audit" and pt < min_font:
                        findings.append({"slide": i, "type": "small_explicit_run", "font_pt": pt})
            if mode != "audit":
                continue
            for shape in list(tree):
                kind = shape.tag.rsplit("}", 1)[-1]
                if kind not in ("sp", "pic", "graphicFrame", "cxnSp"):
                    continue
                xf = shape.find("./p:spPr/a:xfrm", NS)
                if xf is None:
                    xf = shape.find("./p:xfrm", NS)
                if xf is None or xf.get("rot", "0") != "0":
                    continue
                off, ext = xf.find("a:off", NS), xf.find("a:ext", NS)
                if off is None or ext is None:
                    continue
                x, y = int(off.get("x")), int(off.get("y"))
                w, h = int(ext.get("cx")), int(ext.get("cy"))
                tol = 0.02 * EMU
                if x < -tol or y < -tol or x + w > width + tol or y + h > height + tol:
                    findings.append({"slide": i, "type": "possible_canvas_overflow", "shape_kind": kind,
                                     "bounds_in": [round(v / EMU, 3) for v in (x,y,w,h)]})
        result = {"slide_count": len(names), "canvas_in": [round(width/EMU,3),round(height/EMU,3)]}
        if mode == "profile":
            result.update({"explicit_rgb": top(colors), "explicit_fonts": top(fonts),
                           "explicit_run_sizes_pt": top(sizes), "shape_counts": dict(counts),
                           "limitations": "Explicit slide XML only; frequencies are not visual area. Theme colors, inherited defaults, image palettes and visual composition need rendered review."})
        else:
            # Many adjacent small runs can produce duplicate findings; summarize.
            unique = Counter((f["slide"], f["font_pt"]) for f in findings if f["type"] == "small_explicit_run")
            result.update({"min_font_pt": min_font,
                           "small_text_candidates": [{"slide": s, "font_pt": pt,"runs": n} for (s,pt),n in sorted(unique.items())],
                           "overflow_candidates": [f for f in findings if f["type"] == "possible_canvas_overflow"],
                           "decorative_effect_candidates": [f for f in findings if f["type"] in ("explicit_gradient_fill", "explicit_glow_effect")],
                           "limitations": "Heuristic only: ignores inherited font sizes, groups, rotation, intentional bleed, visual overlaps and actual text fitting. Gradient/glow checks cover explicit slide XML only, not inherited theme/layout, chart XML or raster images; inspect all rendered slides. Render and inspect every slide."})
        return result

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=("profile", "audit"))
    parser.add_argument("file")
    parser.add_argument("--min-font", type=float, default=16)
    args = parser.parse_args()
    if args.min_font <= 0:
        parser.error("--min-font must be positive")
    try:
        print(json.dumps(inspect(args.file, args.mode, args.min_font), indent=2))
    except (OSError, zipfile.BadZipFile, ET.ParseError, KeyError, ValueError, TypeError, AttributeError) as e:
        # Do not echo user paths or XML details in diagnostics.
        print("Could not inspect PPTX: " + type(e).__name__, file=sys.stderr)
        return 2
    return 0

if __name__ == "__main__":
    sys.exit(main())
