# Context pack: owner style

The style pack the owner's sectors actually run on, kept close to **verbatim** rather than genericized — a real one beats a plausible one, and the details you would sand off (a named script, a dated incident, a worked example from a live experiment) are exactly what makes a style rule land. Only the names of private projects, files and research were replaced with neutral ones.

Copy these files into your repo's context dir (`core/style/`) and make them yours.

**Read order for a bare `style` entry: all five, `style_main.md` first.** They are complements, not alternatives — the spine, then the op-specific rules, then the blacklist to scan against before finishing.

**Producing anything a human will look at — a deck, an HTML lesson, a figure, a chart? `style_visual.md` is not optional.** Its palette is locked and its green variant is the default. Do not pick colours by taste.

| file | what it governs |
|---|---|
| `style_main.md` | the "less is more" spine + per-op rules (writing, planning, execution, external-facing) |
| `style_writing.md` | deck/slide rules: structure, density, human-like hedging, worked examples |
| `style_communication.md` | explanation discipline — the paper-walkthrough shape, reused for any "explain this" ask |
| `style_counterexamples.md` | the LLM-slop blacklist prose is scanned against before finishing |
| `style_visual.md` | **colour and layout for every visual artifact** — decks, HTML lessons, figures, charts. Locked palette, green default, per-audience ground rule, and the HTML rule: no code blocks in a page a human reads (commands as two-column rows, diagrams as HTML/SVG) |
| `writing_examples/` | your own decks and blog posts — the voice every deck and prose artifact is matched against (the owner's are not shipped: add yours) |

Cards reach these through `required_context: [style]`, which resolves to this pack's index (`INDEX.md` once copied); pin a single file with `style:style_writing` when a card needs only one.

The pair to load for any deck or teaching artifact is `style_writing.md` (what to say) plus `style_visual.md` (what it looks like); neither substitutes for the other.

**Paths.** References between these files are pack-relative (`style_communication.md`, `writing_examples\`). Everything else is relative to the sector root of the repo the pack sits in (`templates/`, `library/`). The worked ASCII diagram in `style_main.md` comes from one project's checker pipeline; it is kept for the shape it demonstrates.

**Theme.** Owner-facing pages are light (warm cream) by default, with the night-blue theme behind the switch; `style_visual.md` carries the tokens.
