# DeckCraft

**A portable, diagram-first presentation design skill for AI agents.**

DeckCraft turns a short brief into a professional presentation workflow, and
helps redesign existing slide decks while preserving the original wording and
logic. It emphasizes clear language, meaningful editable diagrams, visual
storytelling, restrained solid color palettes and three full-deck review passes.

This is an early public beta, not a standalone presentation generator. Output
depends on the host agent and its available slide-authoring and rendering tools.

## Install

Download or clone this repository and install the complete `deckcraft/` directory
using your agent's supported Agent Skills installation mechanism. Keep
`SKILL.md`, `references/`, and `scripts/` together. Do not upload the entire
repository as a skill if your host requires an individual skill folder.

- **ChatGPT:** where Skills are enabled, use the Skills interface to add/import
  the skill folder or ask ChatGPT to install the skill from the downloaded
  files. Availability and import formats depend on your account and workspace.
- **Codex:** use your environment's skill installer, or place the complete
  `deckcraft/` folder in the repository's `.agents/skills/` directory. Then
  invoke the skill in that project.
- **Other compatible agents:** follow that agent's Agent Skills installation
  documentation. The workflow is portable; model and tool capabilities differ.

Example project-local install on macOS/Linux/Git Bash, from a project directory
with this repository cloned as `DeckCraft`:

```sh
mkdir -p .agents/skills
cp -R DeckCraft/deckcraft .agents/skills/
```

See the [Agent Skills specification](https://agentskills.io/specification)
and your host's current installation documentation.

## Example prompts

- Use DeckCraft to create an eight-slide pitch about an AI-powered cybersecurity platform.
- Use DeckCraft to explain how solar panels work to a beginner.
- Use DeckCraft to redesign my existing PowerPoint without changing any text, numbers, or logic.
- Use DeckCraft to create a professional business proposal for an ice cream parlour.

## What the skill does

- Selects a topic-specific art direction and uses professional, solid palettes.
- Prioritizes editable diagrams and charts over decorative AI-generated imagery.
- Avoids gradient fills, glows, generic neon tech styling and unnecessary tags.
- Builds clear slide narratives; uses plain language for new presentations.
- Locks source wording, content, data and meaning in redesign mode.
- Performs three full-deck reviews, with rendered validation when supported.
- Includes a curated resource atlas and optional design themes.

## Optional local utilities

Python 3.9+ is recommended; inspection and text comparison use only the standard
library. Rendering additionally needs LibreOffice, PyMuPDF and Pillow.

```sh
python deckcraft/scripts/inspect_pptx.py profile source.pptx
python deckcraft/scripts/inspect_pptx.py audit final.pptx
python deckcraft/scripts/compare_pptx_text.py source.pptx final.pptx
python -m pip install -r requirements-render.txt
python deckcraft/scripts/render_review.py final.pptx review-pass-1
```

The checks are diagnostics, not a substitute for visual and semantic review.
The content audit is sensitive to paragraph text changes and additions, but
cannot prove all chart, image, animation, or logic preservation.

## Tests

```sh
python -m unittest discover -s tests -v
```

## Privacy and licensing

Only original workflow instructions and code are included. No private reference
presentations, slides, prompts containing private data, stock images, or copied
third-party templates are bundled. The listed sites are discovery resources,
not a grant to redistribute their material. Verify asset-specific licenses.

DeckCraft's original code and instructions are released under the MIT license.
Third-party assets and software retain their own licenses.

## Contributing

Report a reproducible issue with a short public or synthetic prompt. Never
upload confidential decks or personal data. Improvements to visual quality,
factual fidelity, compatibility and reproducible tests are welcome.
