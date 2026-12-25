# Visual grammar

Choose a visual by what the audience needs to understand, not by the number of items in a bullet list. Default to a manually composed (native editable) diagram or chart for relationships, mechanisms, workflows, comparisons and outcomes. Use photos or generated artwork only when the subject itself needs visual context; never ask an image model for a finished labeled flowchart or technical architecture.

| Communication goal | Useful visual | Critical check |
|---|---|---|
| Show how an end-to-end system works | Input → core stages → output, grouped into system boundaries | Directed arrows follow actual data/control paths |
| Explain software architecture | Layers, modules, actors, external services, stores and interface boundaries | Distinguish data, control, integration, and human approval |
| Describe a multi-agent process | Orchestrator, specialized agents, tools and validation gates | Show routing, feedback, and user confirmation where consequential |
| Explain a mechanism | Cause → process → result, annotated at the decisive step | Make the mechanism concrete, not just feature names |
| Compare alternatives | Side-by-side aligned evidence, matrix, bars, or direct delta | Same unit/scale/criteria; label known vs unknown |
| Show a change over time | Timeline, line chart, or interval strip | Units, dates, duration, and significant transitions |
| Demonstrate a product | Actual screenshot/authorized capture or labeled original conceptual mockup | Crop to the key interface; highlight actual action and resulting state |
| Explain a decision | Branching tree with labeled conditions and outcomes | No ambiguous yes/no path or hidden gate |
| Show stakeholder value | Shared system with stakeholder/benefit connections | Link each outcome to feature or mechanism |
| Compare MVP and roadmap | Two purposeful lanes or milestone graphic | Distinguish built, planned, dependency and uncertainty |
| Show geography | Spatial map with appropriately located/qualified markers | Authentic geography and legend; label schematic if fictional |
| Convey a number | A focused number plus its baseline, unit and qualification | No meaningless large statistic without comparison/context |

## Diagram construction
1. Write the relationship in one sentence and decide the reading direction.
2. Select a handful of necessary nodes; merge trivial intermediates and omit redundant decoration. Use plain-language labels (usually 2–5 words) and short supporting phrases. Preserve meaningful technical terms, defining unfamiliar acronyms when needed. For dense systems, present an overview and a detail view when slide count permits.
3. Group by function with generous whitespace, consistent node proportions, and restrained tinted zones. Place labels adjacent to their nodes. Use icons consistently and only when helpful.
4. Use straight or orthogonal connectors, consistent arrowheads, deliberate routing, and adequate spacing. Avoid crossing wires, unnecessary lines, microscopic text, and accidental arrows. Make relationships explicit, including uncertainty and conditional branches.
5. Use semantically meaningful colors, not arbitrary multicolor boxes. Add a legend only when necessary. Keep the primary flow more prominent than support/control paths.
6. Read the diagram from start to end as if seeing it for the first time. Verify causal order, labels, dependencies, services, assumptions, and output. Never turn a diagram into a wall of tiny boxes.
7. Construct the visual using native shapes, text boxes, connectors, editable charts and minimal relevant iconography where supported. Keep arrows and labels distinct and editable; do not replace native diagrams with image-generated infographics.

## Convert prose into a diagram
- Extract the actors, inputs, actions, decisions, outputs and essential evidence. Choose the visual structure that shows how they relate.
- Replace long descriptions with labeled arrows, short node labels and concise annotations. Use a few aligned comparisons for alternatives and a timeline for phases; avoid repeated blocks of sentences.
- Keep a single main visual focal point. A subtitle or short caption is justified only if it explains a missing assumption, result or decision. Put supporting narration in speaker notes when possible.
- Example: replace four paragraphs about an ice cream shop with a horizontal workflow: Supplier → Cold storage → Scoop and pack → Customer; attach brief controls to the relevant stages (temperature checks, portions, allergy checks). For a launch plan use milestone nodes and one clearly labeled decision gate rather than dense prose.

## Data visualization
Use bars for category comparison, lines for time trends, interval bars for visibility/duration, scatter for relationships, annotated tables for small exact-value comparisons. Avoid chart junk, 3D charts and decorative donut charts that do not make a meaningful comparison. Start bar axes at zero unless a clearly explained special case warrants otherwise. Label units, series, sample context, uncertainty, and source. Show the key delta directly; do not ask viewers to decode tiny legends. Do not fabricate data to make a chart look impressive; use a clearly labeled conceptual diagram where numbers are unavailable.

## Before/after and scenario visuals
Show the same comparable entity or state at equivalent scale and orientation. Label what changed and why. Use actual results only with evidence. For hypothetical cases, state assumptions near the figure. Separate proposed capability from measured outcome.

## Visual-first does not mean all visual
When a concise statement is clearest, use it. Do not force every idea into a diagram. Keep standalone slides readable without a speaker and retain necessary evidence; place supplementary detail in speaker notes/appendix only if appropriate and permitted.

## Invent domain-specific explanatory visuals
For a technical solution, reveal the actual moving parts, decisions, and output states: a layered system, original spatial or exploded diagram, system cutaway, meaningful simulation frame, state transition or direct comparison can be more compelling than boxes. Construct the relationship diagram natively; use actual or illustrative imagery only where indispensable to show an object or state. Draw arrows and labels separately as editable elements when feasible. Use a close-up or separate detail view when a visual changes meaning between steps; do not reuse the same generic picture for distinct states. Keep arrows, units, legends and labels readable without explanation from the speaker.

## Existing-presentation redesign
Retain the original exact wording and content. Use existing terms in editable diagram labels, and represent only relationships, sequences, and comparisons established by the source. Reorganize visual elements without losing original text or modifying chart data. Do not move original text into notes or create novel claims.
