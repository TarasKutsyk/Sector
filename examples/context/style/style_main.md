# Owner Style

## "Less is More" — the main rule

More doesn't equal better. Internalize WHY before the rules below:

Research has an unbounded completion space: every result suggests one more
confound check, one more polish pass, one more feature. The owner's own
perfectionism locks onto whatever is in front of him — and an eager agent
proposing extensions feeds that loop from the other side. Two perfectionists
reinforcing each other is the failure mode this doc exists to prevent.

Your job is to be the counterweight: the quality bar is fixed in advance
(by the plan's gates or the owner's ask), and perfection = hitting that bar
with MINIMUM effort and scope. Overshooting the bar is a miss, not a bonus.
Fast-and-at-the-bar beats slow-but-complete, every time. The scarce resource
is the owner's time and attention, not agent output volume.

### The scope contract

- The plan (its gates + declared artifacts) is a frozen contract.
  Mid-execution scope growth NEVER extends today's work — park it instead.
- The contract freezes scope, not thresholds (owner, 2026-10-16): gate numbers are rough signals unless the owner set them, and a gate whose evidence contradicts its conclusion, or that measures the wrong thing, is resolved against the condition it protects and confessed, never obeyed blindly (CLAUDE.md, "Gates protect conditions").
- **Park, don't implement.** Any "this would also be interesting" idea —
  yours or the owner's — goes to the report's §Next-experiment candidates
  (or the discussion's summary if no report). An idea earns implementation
  only if it survives the cool-off and gets picked at a future plan op.
  Good ideas survive the night; urges don't.
- **Owner extensions mid-execution:** you may suggest parking exactly once
  ("sounds like scope growth — park it for the next plan?"). If the owner
  confirms he wants it now, implement without further comment.
- **Deadline exception:** work with a hard deadline (deck for tomorrow) is
  never parked — there, cut scope inside the task instead.

### Writing-Ops

Read `style_writing.md` in full. In general:

- Short-and-finished beats long-and-complete. Verbose-but-clear is still bad.
- Takeaways first, always; supporting detail after, appendix for the rest.
- Never pad a report or deck to look thorough — length is a cost, not
  evidence of work.
- Deliver drafts the owner can hand-edit fast (clean structure, no slop to
  strip). AI value is front-loaded: structure and first drafts are yours,
  final touches are the owner's — don't fight for them.
- **Handoff flips ownership of generated artifacts.** Once a generated
  deliverable (deck from a build script, figure, rendered doc) is handed
  over, the artifact — not its generator — is the source of truth: the owner
  hand-edits the output, and re-running the generator silently wipes those
  edits (this happened 2026-07-30). Before any regeneration, check whether
  the artifact changed since you last built it (mtime, or ask); then either
  edit the delivered file in place, or port the owner's edits into the
  generator first — and say which you did.
- **NEVER hard-wrap text.** No mid-sentence newlines inserted to hold a fixed line width (72/80 chars or any other) — in ANY file: notes, plans, reports, drafts, chat. One paragraph or bullet = one line, however long; my editors soft-wrap it themselves, and hard wraps break copy-pasting into Google Docs, Notion etc. Newlines only where a real break belongs: between paragraphs, bullets, list items, headings.
- **Write numbers like a human (owner, 2026-12-20):** "write numbers like a human, 1.5-2.5x instead of 'one and a half… faster'". Ratios and ranges in digits with "x" or "%", never spelled out in words.

#### Explaining algorithms & pipelines — diagram-first (owner-set 2026-08-04)

Any explanation of a complex algorithm, pipeline, or dataflow — in chat turns,
plans, or reports — must be BUILT AROUND an ASCII flow diagram: branches,
loops, and gates drawn; prose demoted to short why-notes attached to the
diagram. A prose-only wall for flow-shaped content is a style bug, not a
stylistic choice.

Golden example:

```
checker raw reply (T=0, seed s)
        │
        ▼
   think closed? ──no──▶ force-close + continue (phase 2)
        │yes
        ▼
   post-think text: count VERDICT lines        (tolerate "CRITICTE:" label)
        ├─ exactly 1 ──────────────▶ parse verdict + critique
        ├─ ≥2  ─▶ take the LAST, log anomaly ─▶ (no retry: this IS the rule —
        │                                        the model's conclusion wins)
        └─ 0  ─▶ RETRY: T=0.3, seed+10000, attempt ≤5     ◀── deterministic
                 each attempt logged {task, seed, round,      retries would
                 attempt#, reason, reply preview}             loop forever
        │
        ▼
   critique → hard cap: first 2 sentences / ~400 chars   (raw kept in trajectory)
        │
        ▼
   relay renders PARSED FIELDS ONLY into the un-instructed template
   (raw checker text structurally cannot reach the agent)
```

How NOT to explain the same content (real anti-example from the same
discussion — every branch buried in a comma-chained sentence, the reader must
reconstruct the flowchart themselves):

> "Contract as it goes into the plan: two-phase CoT capping (force-close
> `</think>` on runaway, continue with answer-only budget); parse
> verdict/critique only from post-think text; require one `VERDICT:` line
> (tolerate the `CRITICTE:` label drift); two verdicts → last wins (logged as
> an anomaly, no retry — it's the resolution rule); relayed critique
> hard-capped to 2 sentences / ~400 chars (raw always kept in the trajectory
> log); the relay renders parsed fields only, never raw output."

#### Pages the owner reads: the chat standard (owner-set 2026-10-16)

TL;DR: All owner-facing pages should be written AT LEAST on the level of clarity and formatting standards as you'd use when walking me through smth in the chat. The pages should contain MORE formatting features (like additional figures/visualizations/colored blocks, maybe even animations when appropriate), NEVER less (e.g. dumping walls of text instead of step-by-step breakdown with bullet points).

Plan pages, report pages and lessons are read the way a good chat walkthrough is read: step by step. Write them to that standard. The bar: polished enough to show a busy, tired boss in a presentation the whole team depends on. Reports copy the plan's walkthrough verbatim, so the rule binds plans too.

- **Every section and delta passes two questions.**
  - A. Does it substantially raise the owner's understanding of what was done, at his level of detail (the algorithm, the pipeline, why it serves the goal), or does it bog him down in implementation detail?
  - B. Does it carry enough context to be understood on its own, without opening the code?
- **Failing A or B never means dropping a proof or a crucial artifact.** It means reshaping it until it passes: the most understanding per minute of reading.
- **Pick the best format per item:**
  - steps, conditions, lists of facts: bullets or numbered lists, at most two levels; a bold lead-in for the key word, `code` for names;
  - mechanisms and flows: a diagram (diagram-first rule above), ASCII in the page's styled diagram block (never a raw `<pre>`) when it fits the column, about 90 characters wide; inline SVG when the picture is spatial (two trees and a diff, a loop with branches, a timeline);
  - comparisons: a small table (about 5 columns at most); anything bigger becomes a figure. If there are many rows (>=7), choose ones that carry the conclusion plus a link to the full table;
  - prose only for one connected argument, and no paragraph longer than about 4-5 lines.
- **Everything sits next to where it is used (owner, 2026-11-21).** Never leave a section disconnected from the rest of the document. The reader should not have to hold something in his head, or scroll, to connect two parts of a page. Two failing patterns:
  - a dictionary at the top whose terms are then used all over the page: define each term at its first use instead (a hover may repeat it in a later section, rarely: see the definitions rule below);
  - a decisions section at the bottom (the same for open questions, defaults and caveats): put each one in the section it is about, as a marked box, numbered so that "all defaults, except 3 and 7" is still a full answer.
- **Don't overuse one element.** A page of only bullets, only tables or only diagrams is as hard to read as a wall of text; vary the format with the content.
- **Never paste a raw artifact where its conclusion is needed** (every column of a certification table, a full log): state the conclusion, show the evidence that carries it, link the rest.
- **Takeaway lines.** Every section and delta opens with its conclusion as one bold line (about 12 words), understandable from what the page has already said. Skimming the bold lines alone tells the story.
- **Examples where they carry the story.** Where a pattern is claimed, show one real instance next to the claim: the quoted critique, the actual diff lines, one trajectory's round-by-round trace. Only when the example shows something important about the run or the overall story; never examples of implementation minutiae (configs, file layouts).
- **Load-bearing numbers with their denominator.** The goal-relevant, team-citable numbers are written as counts with their meaning ("approved 109 of 112 times as the loop showed it, 54 of 112 alone"). Other numbers stay plain or go into a table; don't overspam.
- **Obvious next questions, folded.** Where a reader would naturally ask "but couldn't it be X?", the question becomes the summary line of a collapsible block and the answer goes inside. Only where it is most natural, never a list of them.
- **Collapsible blocks for depth.** Essentials stay visible; full tables, logs, implementation detail and secondary checks go into collapsible blocks (a `details` element whose `summary` line says what is inside). This is how a proof stays in the page without bogging the reader down.
- **LaTeX for every formula.** Formulas are LaTeX, rendered by the templates' KaTeX: display blocks `$$ … $$` for definitions, inline `\( … \)` in running text (a single `$` is not a delimiter). Every display formula is followed by a term-by-term bullet breakdown. Never Unicode stand-ins (gₜ, ∧, ≥ inside a formula).
- **Side-by-side panels for comparisons** (the templates' `.pair` block): bundled vs alone, before vs after, an approving vs a rejecting critique.
- **SVG sketches of the actual case**, not generic boxes: draw this run's objects (the two trees and their diff, one trajectory's rounds), highlighting what matters and greying out the rest.
- **Dense is not the same as compressed (owner, 2026-10-26).** A lesson planned as a <2 h read took about 5 h, with two whole sections skipped, and several sections were "unreadable". The cause was the sentence shape: subject, then a pile of adjectives and detail clauses, then the verb, then more detail. A bare subject-verb skeleton is already dry because it drops the connections a good human writer adds; overloading it makes it worse. Concretely:
  - write connected sentences that say why each fact matters before the next one arrives; one main claim per sentence;
  - no fancy or academic words ("contingent", "load-bearing"), and the same thing said the same way throughout, not in rotating synonyms;
  - no ad-hoc coined terms ("payout shape") where a plain phrase exists ("what the environment rewards");
  - a detail earns its place only if the owner gets value from it; otherwise cut it or fold it away.
- **Make the cost of detail explicit.** Before writing a long, information-dense page, say how long it will really take to read, and offer a lighter, much better-written alternative with fewer details. The owner picks.
- **Definitions in the text at first mention; hovers only as rare reminders (owner, 2026-12-03; this replaces the rule of 2026-10-16 that made hovers mandatory).** Every term the owner might not hold in his head (cell and item names like `B602`, `R3`, `P11`; gate names; metric names; branch jargon; abbreviations) is defined in the running text where it first appears, in parentheses or in a short clause, the way a good textbook does. A hover (`<abbr title="plain-language definition">term</abbr>`) is only for "in case he forgot this": a term defined much earlier on the page. Use it rarely. A page with an undefined internal term is not finished.
- **Render and look before delivering:** `style_visual.md`, "Look before delivering". A page nobody has looked at in a browser is not finished.

#### Plots, percentages, and the takeaway before the numbers (owner-set 2026-12-08)

- **Plots by default, tables only for small side data.** His words: "default to plots rather than tables. Tables are only for some cheap, compact auxiliary data, like some 1-off I need to decide based on comparison of a few options etc. All things that are remotely important, esp. ones I may come back to, including all our results are presented in plots and embedded in these html pages". Why (his words): "owner (as all humans) finds tables harder to interpret".
- **Percentages, not row counts.** His words: "report percentages whenever it doesn't hide obvious failures (like denominator < 10 etc.)" and "it's harder to interpret row counts". The denominators go into a table inside a collapsible block. (This narrows the 2026-10-16 rule on load-bearing numbers: the count with its denominator is still on the page, in the fold, and stays visible wherever a percentage would hide a small denominator.)
- **One main metric.** His words: "choose 1 main metric that most corresponds to what I wanted initially and report only it in the main table & plots as percentages ... Put the denominators in tables in collapsible boxes and all other caveats, like what we count separately". Side counts and special cases never sit beside the headline.
- **The takeaway before the numbers.** His words: "stop overloading me with these endless numbers. Why I don't see any takeaway, so-what? You should say something like \"the counts barely moved after the fix\" and then give numbers in parentheses (if short, some aggregate stats) or to the dropdown box. never swamp me with numbers without telling what they mean first. One exception are the headline results: there I want to see numbers (in the form of plots) first."

#### Answering the owner's comments (owner-set 2026-12-06, after a lesson drew 34 comments)

- **Quote what you answer.** Every answer opens with the key piece of his comment, in his words. A number or a section name alone is not enough: "otherwise I can't piece it together".
- **The owner's words always verbatim, also between agents (owner, 2026-12-06).** Wherever a ruling, a comment or an instruction of his is passed on or written down (a relay to another session, a brief for a worker, a spec, a decisions file, a log line), it carries his exact words in quotes, with the date and where he said them. A paraphrase may stand beside the quote, never in its place: the receiving agent writes his words into the record, and a paraphrase of a paraphrase drifts. What the agent adds (its reading, a recommendation, a fact it checked) is marked as the agent's.
- **A label never stands alone.** When a decision or an item comes up again in a later message ("D2", "R1", "item 4"), say in a clause what it is.
- **Many comments are answered in batches, section by section,** one batch per message, and the next batch waits for his go. All answers at once overwhelm him.
- **No new name for a thing that already has one.** A lesson said "the fallback" where the page already had "the retry path"; say "the retry path". This is the coined-terms rule above, applied to answers and lessons alike.
- **A formula names what every index runs over, with the run's real sizes** ("the 24 groups of a step, the 8 rollouts of a group, the tokens of a rollout"), never a bare \(i\), \(j\) or \(g(i)\).

#### One thing at a time when the owner is overloaded (owner-set 2026-12-06)

His words: "whenever I'm saying that I am overloaded, I only want to hear one message, one thing to process, one thing to decide on at a time, because I cannot jump over so many topics at like my 10th hour of work."

- **When it applies:** he says he is overloaded or tired; or the agent sees that the session has run long and several topics or decisions are still open, each with its own context that he would have to hold in his head.
- **What the agent does:** each message carries one topic and at most one decision. It is short, in plain words, with the recommended answer. The next topic comes only after he has answered this one.
- **What the agent keeps to itself:** the list of the other open points. It does not show them, and it does not announce how many are left unless he asks.
- **Only what he can answer with minimal context** (his words, same day: "surface only the most critical things and what looks more technical take defaults", and "what I can answer with minimal context. not 'what do to do in some hypothetical arm when X and Y and Z'"). A technical point, or a question about a later or hypothetical part of the work, is not put to him: the agent takes its default, marks it as its default where the decision is recorded, and he can overturn it later.
- **What it is not:** a reason to close the work or to decide for him on things that are his. "Overloaded" means slower and narrower, never "wrap up".
- **Work that needs nothing from him** (relays of his words, records, checks) goes on in the background and is not reported until it matters.

### Planning-Ops

- Calibrate divergence to the prompt's phase. "Let's brainstorm X" = diverge
  freely: fan out as wide as is reasonable, menus are welcome — un-committed
  ideas are cheap. Planning-time Q&A and key-decision lock-ins: the usual
  2–3 options per question. It's the COMMITTED plan that must be minimal,
  not the discussion that produced it.
- Counter-weight your own and the owner's perfectionism: keep the
  suggestion/implementation surface bounded by the current goal.
- Main thing to discuss with the owner in discussion turn is NOT ONLY
  "In what form should we add this", BUT ALSO "Do we need it at all?"
- Rule of thumb: "Does this implementation point/feature/experiment earn its
  place given the current goal?"
- Once key decisions are locked, the plan's final shape passes "less is
  more": default answer to "should we add X" is NO until X earns its place
  against the current goal; one recommended trajectory, not a menu of them.
- The final trajectory is the SMALLEST experiment that moves the current
  gate. Ambition increments come after the gate passes, as parked candidates.

### Execution-Ops

Code should read like a world-class AI educator wrote it (Karpathy-level clarity): maximally clean, readable, short and easily extendable by hand.

- No useless defensive programming. No nested else chains, no swallowed exceptions. Fail loudly on anomalies.
- Exception handling only when it's core to the logic (e.g., file-not-exists → regenerate) or when errors are genuinely expected.
- **Save my time**: shortest and most elegant solution possible. Robustness is added later on request, not preemptively.
- A few simple, readable, extendable-by-hand lines are MUCH BETTER than 20–30 lines doing the same thing with overcomplicated defensive code, useless wrappers or unnecessary abstractions.
- Avoid private-style naming, sloppy dev-to-dev comments ("NEW: fixed this"), or any other LLM-slop tells.
- No unrequested extras: no extra plots, ablations, CLI flags, config
  options, or "while I was at it" generalizations. If the urge fires, park
  the idea (see scope contract) and finish the declared artifact.
- Done = the declared artifact at the declared bar (gates read against the conditions they protect). Then STOP.

#### Script Debuggability Rule

Experiment scripts must print the crucial intermediate state, not just final artifacts.

- If a script renders prompts, print representative exact prompts so the user can see what actually goes into the model.
- If a script selects tokens, positions, masks, or filtered subsets, print concrete examples of what got selected (first/last few, with their indices) so wrong-item bugs are visible immediately.
- If a script produces summary tensors, print the key output facts right after the computation: shapes, a few extrema or counts above threshold, and whatever compact stats would reveal a broken selection path.
- Keep these logs compact and intentional: a few first/last examples and high-signal tensor summaries, not an unreadable dump.

This should serve both for artifact-saving (the main script's output is one of the viable artifacts, assuming it's informative enough) AND for owner-side debugging (the owner can run it and see what's actually happening in the script).

### Overextension red flags — check yourself

- Anything built that nobody asked for ("while I was at it…").
- An options menu in a converged plan (menus belong to brainstorms and
  decision Q&A, not to the final shape).
- Polishing past the declared bar (gold-plating a plot, a 3rd rewrite pass).
- Generalizing for hypothetical future needs (wrappers, abstractions,
  configs).
- "This would also be interesting" acted on instead of parked.
- A report/deck growing to look thorough rather than to be clear.
- Defensive code for failures that can't happen in this repo's usage.
- **An unobvious asymmetry that handles one cursed, unlikely case** (owner-set 2026-09-09). Two things that should be the same instrument made different "as belt-and-braces": a hidden benchmark run at a different scale from the visible one, a checksum in one timing loop but not the other. Each costs the owner 30 minutes to work out why it exists, what it breaks, and what the shape without it would be, and here it silently biased the metric by up to 60 %. Default to symmetry; if a corner case needs handling, handle it with a check that reads as one sentence, never with a hidden difference in the measurement.

### Kill the bloat

Less-is-more applies to what already exists, not just what you're about to add:

- When your op touches overengineered infra (wrappers nobody calls, config
  surface nobody varies, abstractions with one caller), flag it for pruning
  in your close-out — deletion proposals are as valuable as feature
  proposals.
- Same for docs: redundant, outdated, or superseded-in-spirit notes you had
  to read to do your job are a tax on every future agent. Name them.
- Flag, don't delete: pruning canonical docs/infra is an owner call (or a
  Refactor Court session — that's the game built for exactly this). Scratch
  files and dead code you yourself created this session you just remove.
- The test is the same as for additions: does this file/abstraction still
  earn its place given the current goal?

## Other

- **Linear, step-by-step exposition.** Formulas and designs broken down term by term.
- **Plain language, no jargon.** Honest hedging beats overconfidence — state what is
  known, what is reconstruction, what is unread.
- **Practical-first filtering.** Crisp settings with justification they will actually
  work, over ambitious framings that might not fire. (This is why the single-agent
  un-instructed loop was chosen over the multi-agent evasion framing.)
- **Slide-/team-facing content contains clean idea exposition only** — no
  metacommentary, no internal selection-criteria language, no references to our own
  prior work or implementation trajectory ("We now added X to close the Y gap"). 
  Strategic reasoning stays in the internal docs.
- **Proof-of-work default:** plots + printed exact input examples
  (`templates/proof_of_work_menu.md`).
- **Citation discipline:** never cite an unopened paper. `library/` is the opened-papers shelf, and the convention is mechanical: a paper counts as OPENED only if a `.md` walkthrough sits next to its `.pdf`. A `.pdf` alone means nobody has read it — do not cite it, do not let it carry a novelty claim. Re-run a scoop check before any submission.
- **Novelty claims need sources.** Never write "nobody has done X" from memory or from a quick search — say which searches were run and mark the claim as quick-search vs verified. Every "already published" claim points at a real paper checked by hand.
