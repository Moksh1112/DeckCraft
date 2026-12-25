# Content-preserving redesign

Use when the user gives an existing PPT/PPTX and asks to redesign, improve, beautify, change theme, add visuals or make it professional. Treat that deck as the authoritative editing target, not a reference template. Preserve the original file; create a separate revised copy unless the user explicitly requests overwrite.

## Content lock
- Preserve every original visible sentence, word, title, label, caption, number, unit, citation, table value, and source qualification verbatim. Preserve slide count/order, notes, existing logic, chart data and meaningful relationships. Preserve mandatory branding, logos, templates, hyperlinks, accessibility/alt text, media, animations and hidden slides where supported. Never silently remove or rewrite content, even if the wording is long or awkward. If space is limited, adjust layout, typography, margins and visual treatment; request approval before splitting a slide, moving text to notes, shortening wording, or changing content.
- Only change layout, spacing, typography, color, shapes, backgrounds, visual hierarchy and theme. Improve diagrams and add original examples of visual relationships only when directly supported by the original text. Prefer native editable shapes/connectors/charts. When adding labels, use exact existing words or phrases only and keep original text intact; avoid redundant labels if possible. Do not introduce new claims, data, labels that alter meaning, or causal/sequence relationships not supported by the source. Preserve an existing meaningful visual (e.g., evidence photo, chart, technical drawing, screenshot) or faithfully restyle it; never swap actual product evidence for conceptual artwork.
- Optional content edits require explicit scope. If you detect an apparent error or redundant wording, flag it separately; do not silently fix it. Keep the rest unchanged.
- Match the user's requested theme if provided; otherwise use professional restrained design. A style suggestion is not permission to change content.

## Workflow
1. Inspect source slide by slide, including original text, tables, charts, diagrams, images, notes and relationships. Establish a per-slide preservation inventory; do not bundle the source or inventory into DeckCraft.
2. Design an improved layout using the same content. Add visual structure and diagram emphasis while keeping all text editable and present.
3. Validate the revised artifact against the original. For local PPTX, run:
   `python scripts/compare_pptx_text.py original.pptx redesigned.pptx`
   The script checks per-slide paragraph and note-text preservation, slide counts, and additional labels. Review any flagged changes; exact repeated source phrases may be approved diagram labels, but do not waive missing text. It does not inspect meaning, charts or graphic content: manually compare all values, logic, diagrams, citations, assets, links, speaker notes, and other relevant content.
4. Complete all three quality-gate passes. On final delivery disclose any content changes explicitly approved and any unsupported preservation checks. If an original limitation prevents faithful preservation, pause or explain what cannot be retained; do not deliver an undisclosed changed deck.
