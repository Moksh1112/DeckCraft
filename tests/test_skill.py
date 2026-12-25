import pathlib
import sys
import tempfile
import unittest
import zipfile
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parents[1]
SKILL = ROOT / "deckcraft"
sys.path.insert(0, str(SKILL / "scripts"))
from inspect_pptx import inspect
from compare_pptx_text import compare

P = "http://schemas.openxmlformats.org/presentationml/2006/main"
A = "http://schemas.openxmlformats.org/drawingml/2006/main"
R = "http://schemas.openxmlformats.org/officeDocument/2006/relationships"

def fixture(path, effect):
    with zipfile.ZipFile(path, "w") as archive:
        archive.writestr("ppt/presentation.xml", f'<p:presentation xmlns:p="{P}" xmlns:r="{R}"><p:sldIdLst><p:sldId r:id="rId1"/></p:sldIdLst><p:sldSz cx="9144000" cy="6858000"/></p:presentation>')
        archive.writestr("ppt/_rels/presentation.xml.rels", '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships"><Relationship Id="rId1" Target="slides/slide1.xml"/></Relationships>')
        archive.writestr("ppt/slides/slide1.xml", f'<p:sld xmlns:p="{P}" xmlns:a="{A}"><p:cSld><p:spTree><p:sp><p:spPr>{effect}</p:spPr></p:sp></p:spTree></p:cSld></p:sld>')

class SkillTests(unittest.TestCase):
    def test_manifest_and_references(self):
        import re
        text = (SKILL / "SKILL.md").read_text(encoding="utf-8")
        self.assertTrue(text.startswith("---\nname: deckcraft\n"))
        for link in re.findall(r"\]\((references/[^)]+)\)", text):
            self.assertTrue((SKILL / link).is_file(), link)

    def test_content_preservation(self):
        before = [(Counter(["Original wording.", "Value 42"]), Counter(["Notes"]))]
        self.assertFalse(compare(before, before)["differences"])
        after = [(Counter(["Rewritten wording.", "Value 42"]), Counter(["Notes changed"]))]
        result = compare(before, after)["differences"][0]
        self.assertEqual(result["visible_text"]["missing_paragraphs"], 1)
        self.assertEqual(result["notes"]["missing_paragraphs"], 1)
        self.assertEqual(compare(before, [])["differences"][0]["status"], "missing slide")

    def test_decorative_effects(self):
        with tempfile.TemporaryDirectory() as folder:
            path = pathlib.Path(folder) / "synthetic.pptx"
            fixture(path, "<a:solidFill/>")
            self.assertFalse(inspect(path, "audit")["decorative_effect_candidates"])
            fixture(path, "<a:gradFill/><a:glow/>")
            self.assertEqual(len(inspect(path, "audit")["decorative_effect_candidates"]), 2)
