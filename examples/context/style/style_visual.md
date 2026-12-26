# Visual style — colour for decks and teaching artifacts

**Applies to:** every visual artifact this project produces for a human to look at — slide decks (`.pptx`/`.pdf`), the HTML lesson/walkthrough artifacts, figures, diagrams, and any chart or plot that ends up in front of the owner or the team.

**Status:** the palette values are **locked** — copy them, never approximate. The green variant below is the **default**; use it unless this doc names a reason to switch.

Origin note: the palette came from the owner's personal-website design handover and was adopted for artifacts on 2026-08-31, after the full-team deck was restyled and the green variant was chosen over the blue one by eye. The "how it should feel" section is kept verbatim from that handover because it is the rationale — it is what lets you make a *new* colour decision this doc does not cover.

---

## How it should feel

TL;DR: All owner-facing pages should be written AT LEAST on the level of clarity and formatting standards as you'd use when walking me through smth in the chat. The pages should contain MORE formatting features (like additional figures/visualizations/colored blocks, maybe even animations when appropriate), NEVER less (e.g. dumping walls of text instead of step-by-step breakdown with bullet points).

### Visual

- **Illuminated-manuscript-like.** Ink text, generous whitespace, calm and deliberate — never corporate-SaaS.
- The owner's words for the target: *"If you walk in the forest and look into the skies on a sunny day, you'll have a similar unity-with-nature-and-God feeling that my website conveys; and see a similar colour palette (sky-blue, light-green, sun-gold)."*
- The aesthetic draws on Christianity and Biblical themes, hiking, and walks in nature — forests, mountains, rivers.
- The register to aim for: neo-classical elegance and calm, with modern readability (the Distill / Transformer-Circuits family of research writing is the reference point).
- **The sunny-green/gold pairing is the main theme** — leaves with the sun passing through them. Darker tree-greens carry the load where an accent must be readable. Blue is parked for rarer elements and for things that are conventionally blue, like links.

---

## The palette (locked — copy exactly)

| Role | Hex | Use for |
|---|---|---|
| Surface | `#FFFFFF` | the ground for team-facing artifacts; panels on parchment |
| Parchment | `#FBF8F1` | panels on white; the ground for owner-facing documents that are not Sector pages (see below) |
| Ink | `#131313` | all body text and headings that are not accented |
| Hairline | `#E7E1D4` | rules, borders, table gridlines, dividers |
| Sunny green | `#CFF309` | fills and highlights only — see the legibility table |
| Gold | `#F0D253` | alternative accent, fills |
| Gold deep | `#EDB937` | gold's shadow/edge |
| Gold sparkle | `#FEFC86` | gold's highlight |
| Graphite | `#5B6B7C` | secondary text, muted labels, footnotes |
| Ash | `#A08C7D` | tertiary / de-emphasised marks |
| Blue (primary) | `#0971D2` | links; the alternative accent (see variants) |
| Blue fill | `#4995EE` | progress bars, continuous fills |
| Calm blue | `#63ABF3` | soft highlights, quiet callouts |
| Warning | `#C4652F` | errors, failure states, alerts — sparingly |

**The ground depends on the audience** — this is the one rule that differs per artifact, so decide it first:

| Audience | Ground | Panels sitting on it |
|---|---|---|
| **Team / outward-facing** — decks, anything shown to the group, a manager or a client | Surface `#FFFFFF` | Parchment `#FBF8F1` |
| **Owner-facing only** — plan and report pages, HTML lessons, walkthroughs, prep docs, reading material, anything written for the owner alone | Warm cream `#FCF2D8` by default (the Sector light theme; amber `#BC450E`, red `#B83A2E` on it), with a switch to the night-blue dark theme `#05070F`→`#0A0D1C` (owner-set 2026-09-28, replacing parchment) | `#FFFCF3` on cream, `#0B1020` on night |

On the light grounds, white, parchment and cream stay one warm family, so an artifact never looks off-family when it changes audience. Ink holds 17.52:1 on parchment and 18.58:1 on white — both are comfortable, no contrast adjustment is needed when switching. The owner-facing tokens are listed under HTML artifacts below.

### Derived values

The locked palette has no green that is legible as text, so two greens are derived from it. Both are stable and should be reused rather than re-derived.

| Name | Hex | What it is | Contrast on white |
|---|---|---|---|
| Forest | `#3E6B1B` | **the default primary accent** — sunny green taken deep enough to lead | 6.32:1 |
| Leaf | `#4A7C1F` | the semantic "good / honest / success" green | 5.01:1 |

Panel and border tints are locked colours alpha-composited over white, so they stay inside the palette family instead of becoming new invented hues:

| Name | Hex | Derivation |
|---|---|---|
| Green panel | `#F4FCDA` | sunny green at 18% |
| Green line | `#B3C8A1` | leaf at 42% |
| Blue panel | `#ECF5FE` | calm blue at 12% |
| Blue line | `#A9D1F8` | calm blue at 55% |
| Warn panel | `#F9F0EA` | warning at 10% |
| Warn line | `#E6BEA8` | warning at 42% |

### Marking text: a background tint, never a font colour (owner, 2026-11-22)

Whenever a page marks a span of running text as special (provenance in plans and reports, changes since the last version, a new or proposed sentence), the mark is a background tint and the text stays ink. Never mark running text by changing its font colour: coloured body text is harder to read, and several marks then compete with headings and links. This holds in every template and every owner page.

- **Inline spans:** a tint behind the words, 3px rounded, with `box-decoration-break: clone` so it wraps cleanly over lines.
- **Whole blocks** (a list, a table cell, a box): the block takes the tint, optionally with a 3px left rule in the mark's strong colour.
- **The tints in the templates:** green `--agreed-bg` (light `#E2EFD0`, dark `#10341C`), amber `--new-bg` (light `#FCE5D5`, dark `#3A2700`), violet for "changed in this version" (light `#F4ECFC`, dark `#211A33`). The legend shows each mark as a sample of the mark itself.
- **The marks switch** (owner, 2026-12-26): every page carries a button next to the theme switch that shows the marks as coloured text instead of tints. With no saved choice, marks are tints in the light theme and coloured text in the dark theme. An agent still marks text only with the template's mark classes, never with a hand-set font colour.
- **What still takes a font colour:** headings, links, and the short label at the head of a box ("Decision 8", "Weak:"). Those are labels, not running text.

### Legibility — which colours may carry text

Measured against white. WCAG AA needs 4.5:1 for body text and 3.0:1 for large text (18pt+, or 14pt+ bold).

| Colour | Ratio | Verdict |
|---|---|---|
| Ink `#131313` | 18.58 | body text |
| Forest `#3E6B1B` | 6.32 | body text |
| Graphite `#5B6B7C` | 5.47 | body text |
| Leaf `#4A7C1F` | 5.01 | body text |
| Blue `#0971D2` | 4.88 | body text |
| Warning `#C4652F` | 4.00 | **large/bold only** |
| Ash `#A08C7D` | 3.21 | **large/bold only** |
| Blue fill `#4995EE` | 3.08 | **large/bold only** |
| Calm blue `#63ABF3` | 2.43 | **never as text** |
| Gold deep `#EDB937` | 1.81 | **never as text** |
| Sunny green `#CFF309` | 1.27 | **never as text** |

Muted text is ink at 45–60% opacity, or graphite — not a new grey invented on the spot.

---

## Roles — what to actually use where

### Default: the green variant

| Role in the artifact | Colour |
|---|---|
| Ground | White for team-facing; cream (default) or night for owner-facing (see the table above) |
| Titles, section headings, the header bar | Forest `#3E6B1B` |
| Body text | Ink `#131313` |
| Secondary text, footnotes, gray remarks | Graphite `#5B6B7C` |
| Rules, borders, table gridlines | Hairline `#E7E1D4` |
| Neutral panel fill | Whichever of parchment/white is *not* the ground |
| "Good / honest / correct behaviour" | Leaf `#4A7C1F` on green panel `#F4FCDA`, border green line `#B3C8A1` |
| "Failure / wrong / the bad case" | Warning `#C4652F` on warn panel `#F9F0EA`, border warn line `#E6BEA8` |
| Two or more contrasted options that are not good vs bad (e.g. two routes) | Clearly different hues: blue, green, orange. Never two shades of one hue: a lesson's amber and red panels read as "two magentas" (owner, 2026-10-26) |
| Neutral-but-highlighted callout | Blue `#0971D2` on blue panel `#ECF5FE`, border blue line `#A9D1F8` |
| A dark/inverted block | Ink `#131313` ground, hairline `#E7E1D4` text |
| Links | Blue `#0971D2` — in both variants, always |

### The alternative: the blue variant

Identical in every respect except that the primary accent becomes blue `#0971D2` and blue stops being available as the neutral callout colour. It exists because it is genuinely better on one axis, so switch to it when either applies:

- **The artifact leans hard on green-vs-orange semantic coding and the colour is the only channel** (no text labels on the states). Under the green default, the forest title sits close to the leaf "good" colour, and for red-green colour-blind viewers forest and warning converge. Blue keeps a wide separation from both under every vision type.
- **Small coloured text is unavoidable.** Both greens clear AA, but blue's separation from the semantic colours is worth more than forest's extra contrast when the layout is dense.

Otherwise stay on green. The known weakness of the default is documented below rather than hidden, and it is mild in practice.

### The known weakness of the green default, and the fix

Forest (titles) and leaf (the "good" state) are close enough that they read as one visual layer, and under protanopia forest and warning converge. This is acceptable **as long as coloured states also carry a word** — "guesses" / "asks" / "checks the docs" — so colour is redundant coding rather than the only channel. Always label the states.

If an artifact genuinely needs three separated layers in green: darken the title toward ink, or push the "good" panels toward the sunnier end. Do not fix it by inventing a fourth green.

---

## Per-medium notes

### Decks

- Decks are team-facing, so the ground is **white**; panels are parchment or a tinted panel colour, with a 1pt border in hairline or the matching tint line.
- The top accent bar and all slide titles take the primary accent.
- Semantic colour goes on the box title, not the body text inside it — the body stays ink for readability.
- Charts and sketch figures: build them from real PowerPoint shapes, not images, so the owner can edit them. Colour bars with the semantic roles above; never use the sunny green or gold as a bar colour if a value label sits on top of it.
- **Plot images keep their aspect ratio** (owner, 2026-10-20): a PNG on a slide is never stretched to fill its box. Fit it inside the box at its own width-to-height ratio, and draw the figure at roughly the size it takes on the slide (figure width in inches ≈ the slide box's width), legends inside the plot area, so its text stays readable without scaling. Check by eye on the render: bars, dots and fonts must not look squashed or tall.
- Gray remarks and caveat lines at slide bottom: graphite, italic — this is a standing convention from `style_writing.md`, this doc only fixes the colour.

### HTML teaching artifacts (lessons, walkthroughs, prep docs)

These are written for the owner to read, so they look like the plan and report pages in `templates/`: **light (warm cream) by default**, with the night-blue dark theme behind a switch (top-right) that remembers the reader's choice; lessons carry the same switch. Light sits on `:root` and dark on `<html data-theme="dark">`, never the reverse: a published Artifact drops the `<html>` tag, so a default set there would be lost. Same roles otherwise. Paste-ready tokens, identical to the templates (the templates also carry the dark-only nebula background, a few refinements and the switch script; copy their `<style>` block and script for a full match):

```css
/* light is the default (on :root, survives publishing); dark when <html data-theme="dark"> */
:root { color-scheme:light; --ground:#fcf2d8; --panel:#fffcf3; --panel-2:#f8f0dd; --ink:#131313; --bright:var(--accent); --hairline:#e3ddcf; --hairline-2:#e3ddcf; --accent:#3e6b1b; --graphite:#6b665b; --ash:#7988b6; --agreed:#3e6b1b; --new:#f5c563; --new-panel:#2e2b2a; --amber:#bc450e; --amber-panel:#fbe9dc; --amber-line:#eab79c; --red:#b83a2e; --red-panel:#f8e8e4; --red-line:#e9bcb4; --good:#4a7c1f; --good-panel:#f4fcda; --good-line:#b3c8a1; --info:#0971d2; --info-panel:#ecf5fe; --info-line:#a9d1f8; --link:#0971d2; }
:root[data-theme="dark"] { color-scheme:dark; --ground:#05070f; --panel:#090c17; --panel-2:#111729; --ink:#eef0f4; --bright:#ffffff; --hairline:#222b47; --hairline-2:#313d66; --accent:#ffffff; --graphite:#bcc3d0; --ash:#7988b6; --agreed:#a9e38c; --new:#ffcf6b; --new-panel:#1c1708; --amber:#ffcf6b; --amber-panel:#1c1708; --amber-line:#8a6f2c; --red:#ffa193; --red-panel:#1e1016; --red-line:#8a4750; --good:#a9e38c; --good-panel:#0c1a12; --good-line:#3f6a45; --info:#93bbff; --info-panel:#0c1730; --info-line:#3d5796; --link:#93bbff; }
body { background: var(--ground); color: var(--ink); }
/* team-facing HTML (something the group will open): light only, with --ground:#ffffff; --panel:#fbf8f1 */
```

Inline SVG figures follow the same roles: ink for labels, graphite for axis/sub-labels, accent for emphasis bars, good/warn for the semantic pair. Give every SVG an explicit background rect in the ground colour rather than leaving it transparent, so a figure keeps its intended ground if it is ever pulled out of the page.

**No code blocks in HTML artifacts (owner-set 2026-09-03).** A `<pre>` block never renders full-width: long lines and trailing comments produce a horizontal scrollbar and the right edge is lost (observed on the submodule lesson). Fenced code blocks and ASCII diagrams belong to chat turns and markdown notes, not to a page a human reads in a browser. In HTML:

- Commands go **one per row in a two-column command list** — the command in monospace, allowed to wrap (`overflow-wrap: anywhere`), the explanation in plain text beside it. Never a comment trailing the command on the same line.
- Diagrams are built from **HTML boxes (grid/flex) or inline SVG sized to the column**, or, for simple flows, ASCII in the page's styled diagram block (the templates' `.diagram`) when it fits the column, about 90 characters wide (owner, 2026-10-16). Never a raw `<pre>`, never a block that scrolls sideways.
- Inline `<code>` spans for names and short literals are fine.
- Formulas are LaTeX rendered by the templates' KaTeX (display `$$ … $$`, inline `\( … \)`), never Unicode stand-ins; internal terms are defined in the text at first mention (hovers only as rare reminders); depth goes into `details`/`summary` blocks and comparisons into the `.pair` panels (owner, 2026-10-16; `style_main.md`, "Pages the owner reads").

The diagram-first rule from `style_main.md` still applies to HTML: an SVG or HTML diagram for spatial mechanisms, a column-wide ASCII one in the diagram block for simple flows.

## Look before delivering (owner-set 2026-10-16)

Every visual artifact is rendered and looked at before it is called done: plan and report pages, lessons, figures, decks. The check is by eye, on the rendered output, never on the source.

- **HTML pages:** open the page in a headless browser and read screenshots of the whole page, in both themes.
  - Nothing scrolls sideways; every image and every formula renders; no wall of text runs longer than a screen.
  - Every internal term is defined in the text at its first mention: list the page's internal terms and check each one.
  - On Windows: `msedge --headless=new --window-size=1100,2600 --screenshot=out.png file:///…` (add `--virtual-time-budget=8000` so the formulas finish rendering).
- **Figures:** open the PNG itself: no overlapping labels, a legend that names every series, readable axes.
- **Decks:** render every slide to an image and read each one before handing the deck over.
- **Reading screenshots:** thin vertical strokes (a formula's `\mid`, a table rule) show coloured fringes from subpixel antialiasing; that is the screenshot, not the page.

### Type

Deliberately unresolved. Decks currently use Calibri, HTML artifacts use Segoe UI / system-ui, and the website handover proposed Fraunces + Inter. Keep whatever the medium already uses and do not change fonts as a side effect of a colour task — this is an open owner decision, not an agent one.
