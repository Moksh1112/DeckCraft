#!/usr/bin/env python3
"""Render a final local PPTX into review artifacts, not a QA verdict.

Requirements: LibreOffice/soffice, PyMuPDF (fitz), Pillow.
Output: deck.pdf, full-size slide PNGs, contact sheets, manifest.json.
Choose a new output directory per pass. Do not bundle review files in the skill.
"""
import argparse
import json
import math
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

def render(source: Path, dest: Path, pixel_width: int = 1600, timeout: int = 180):
    import fitz
    from PIL import Image, ImageDraw
    source, dest = source.resolve(), dest.resolve()
    if source.suffix.lower() != ".pptx" or not source.is_file():
        raise ValueError("Input must be an existing .pptx file.")
    if dest.exists():
        raise ValueError("Review output directory must not already exist.")
    office = shutil.which("soffice") or shutil.which("libreoffice")
    if not office:
        raise RuntimeError("LibreOffice is unavailable.")
    dest.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix=".deckcraft-review-", dir=dest.parent) as temp:
        tmp = Path(temp)
        stage = tmp / "review"
        converted = tmp / "pdf"
        profile = tmp / "profile"
        stage.mkdir()
        converted.mkdir()
        result = subprocess.run([office, "-env:UserInstallation=" + profile.as_uri(),
                                 "--headless", "--convert-to", "pdf",
                                 "--outdir", str(converted), str(source)],
                                stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                                timeout=timeout, check=False)
        pdfs = list(converted.glob("*.pdf"))
        if result.returncode or len(pdfs) != 1 or pdfs[0].stat().st_size == 0:
            raise RuntimeError("PowerPoint to PDF conversion failed.")
        pdf = stage / "deck.pdf"
        shutil.move(str(pdfs[0]), str(pdf))
        full_names, contacts = [], []
        with fitz.open(pdf) as doc:
            if len(doc) == 0:
                raise RuntimeError("No renderable slides.")
            for i, page in enumerate(doc, start=1):
                scale = pixel_width / page.rect.width
                pix = page.get_pixmap(matrix=fitz.Matrix(scale, scale), alpha=False)
                name = f"slide-{i:03d}.png"
                pix.save(str(stage / name))
                full_names.append(name)
            # Contact sheets of up to 12 slides preserve legibility and avoid huge images.
            for start in range(0, len(full_names), 12):
                batch = full_names[start:start + 12]
                cols, cell_w, cell_h = 3, 460, 310
                rows = math.ceil(len(batch) / cols)
                sheet = Image.new("RGB", (cols * cell_w, rows * cell_h), "#E8E8E8")
                draw = ImageDraw.Draw(sheet)
                for j, name in enumerate(batch):
                    with Image.open(stage / name) as original:
                        preview = original.convert("RGB")
                    preview.thumbnail((cell_w - 20, cell_h - 32), Image.Resampling.LANCZOS)
                    x, y = (j % cols) * cell_w, (j // cols) * cell_h
                    draw.text((x + 10, y + 6), f"Slide {start + j + 1}", fill="#222222")
                    sheet.paste(preview, (x + (cell_w - preview.width) // 2, y + 24))
                contact = f"contact-{start // 12 + 1:02d}.png"
                sheet.save(stage / contact)
                contacts.append(contact)
        manifest = {"slide_count": len(full_names), "pdf": "deck.pdf",
                    "slides": full_names, "contact_sheets": contacts,
                    "note": "Render artifacts only. Human or agent visual inspection is still required."}
        (stage / "manifest.json").write_text(json.dumps(manifest, indent=2), encoding="utf-8")
        stage.rename(dest)
    return manifest

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("pptx", type=Path)
    parser.add_argument("output_dir", type=Path)
    parser.add_argument("--width", type=int, default=1600)
    parser.add_argument("--timeout", type=int, default=180)
    args = parser.parse_args()
    if not 600 <= args.width <= 4000 or not 10 <= args.timeout <= 1800:
        parser.error("Width must be 600–4000 pixels; timeout 10–1800 seconds.")
    try:
        print(json.dumps(render(args.pptx, args.output_dir, args.width, args.timeout), indent=2))
    except (ImportError, OSError, ValueError, RuntimeError, subprocess.TimeoutExpired) as e:
        print(f"Render review could not be completed: {e}", file=sys.stderr)
        return 2
    return 0

if __name__ == "__main__":
    sys.exit(main())
