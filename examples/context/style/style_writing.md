## "Less is more" applied to the structure
- **High prioritization bar**: My team and I like brief presentations with the essence always bubbled up to the beginning
	- The only thing worth intro space are reminders: they often need to recap what we already covered. Should be brief, usually 1 slide
- **High content taste**: maximize information gain per time: my team gets bored quickly when we go either too deep or too broad into something. Every deck planning session should lock in "what are the main things we want to update the team on" and focus on it specifically
	- NOT laying out everything we got, which often includes many implementation details, "If X happens we do Y" gates etc. Some gates can be included if they are genuinely expected/important, but not in the main deck part but rather an appendix
	- When unsure if something is worth inclusion or will bore the team, ask them in the slides deliberately like the below 
- **Structure:** usually <10 main slides (max. overflow of 1-4 slides depending on how dense the first part is); unlimited appendix
	- everything that you think is important but has a medium-high chance of boring the team belongs to the appendix

## "Less is more" applied to the content
- **MOST IMPORTANT:** Don't read above as "we need to condence everything as much as possible to avoid boring the team". Some things are not condensable:
	- **Genuine recap context** that's necessary to pick up the new deck (to avoid confusion in terms, what was already done etc.)
	- **Definitions**: don't assume any familiarity of my team with ANY of our internal sector context, the jargon we use here and all other details. Only basic ML/CV concepts can stay undefined, everything else should be defined on first use (unless it flows over from the recap)
	- **Explanation links:** the slide contents, especially for complex exposition topics should follow the linear exposition style (described in `style_communication.md`) as much as the slide/deck limit allows. **Prefer cutting on content rather than explanation quality**, never cut the necessary logical pieces to understand the slide's content
- Don't overload the slides: follow the best research deck practices and always try to explain stuff with as few text as possible
	- Remarks, even if important should not be the main slide content and be presented in faded-out gray
	- **Every metric on a slide says which direction supports our claim** (owner, 2026-10-13): a small label on the chart or next to the number, e.g. "↑ higher is better", or for a pair "higher amber, lower grey = clearer result". The team should never have to work out whether a bigger number is good or bad for the paper.
	- **No methodological nit-picks on slides, not even in gray** (owner, 2026-10-13): my team is overloaded with such decks and barely follows as it is. Gray remarks say what a number is computed on ("16 runs, one task"), never how it could read differently (pre-declared vs added-later sets, threshold sensitivity, overridden gates, borderline labels, alternative definitions, fixed bugs). Those stay in the reports; don't even propose them for slides.
- There might be exceptions where more than standard "2-3 bulletpoints per slide" may be required - my examples below show many such examples. **But you have to keep it structured**, always separating logically distinct sections like intuition/method/question in separate blocks, s.t. I can separate 1 text-heavy slide in 2-3 slides later (you don't bother about this separation, it's my judgement)
- **IMPORTANT: Slide-/team-facing content contains clean idea exposition only** — no
  metacommentary, no internal selection-criteria language, no references to our own
  prior work or implementation trajectory ("We now added X to close the Y gap"). 
  Strategic reasoning stays in the internal docs.


## Writing quality
- **Simple language everywhere**: my team are not native english-speakers: always stick to more common B1-B2 lexicon rather fancy C1+ academic one
- **Explanation discipline** described in `style_communication.md`
- **Be comfortable with including math notation**: my team is quite technical and understands basic math notation, so don't handwave explaination in texts when you can explain something in a few crisp formulas. Always suggest some formulas during the planning-op where they are most needed: definitions, metrics, what we want to show in terms of the metrics and equations/inequalities connecting them.
- NOT-TO-DOs -- Typical AI-writing pitfalls to avoid -- is described in `style_counterexamples.md`
- **Human-like elements**: try your best to absorb (from the planning op and surrounding sector context) what exactly I want to convey for the team, **and from what point**: what I'm more certain about, what I'm less certain etc. (and what evidence do we actually have to calibrate per-claim certainty)
   - Then ALWAYS use the appropriate human-like elements, like 1st-person formulations "I think", "I guess", "I'm pretty sure", "I'm not sure"
   - Use "we" when addressing the team, e.g. "Should we do X or Y"?
   - Use hedging when appropriate "It seems...", "Based on my quick check...", "It's likely..."
- **NEVER hard-wrap text.** No mid-sentence newlines inserted to hold a fixed line width (72/80 chars or any other) — in ANY file: notes, plans, reports, drafts, chat. One paragraph or bullet = one line, however long; my editors soft-wrap it themselves, and hard wraps break copy-pasting into Google Docs, Notion etc. Newlines only where a real break belongs: between paragraphs, bullets, list items, headings.

## Best examples

- `writing_examples\` holds the owner's own decks and blog posts (not shipped with the package: put your own there). The newest deck is the main reference for decks: make sure all future decks really read in this exact style/voice
- The blog posts there are the reference for general text artifacts, or for explaining something "in my style"
(the latter concerns the style, the structure is still in `style_communication.md`)


## Writing together (owner, 2026-12-23, from a paper written this way)

How a long text for others is written with the owner. The six steps that worked on 2026-12-22:

1. **Picture and names first.** Agree on the main figure and the few names before writing any text.
2. **Section by section.** Before the next one, diff the file, read the owner's edits, and apply what they show.
3. **The explanation becomes the sentence.** If the owner doesn't follow a sentence, explain it in chat first. The explanation that works goes into the text.
4. **Facts before prose.** Check each claim in the data or code before writing it, and say which claims got weaker.
5. **The owner's text gets corrections only.** Propose anything bigger.
6. **Show it.** Show the new text in chat, build the page and look at it before handing over.

### Style patterns these decks confirm (beyond the sections above)

- Titles are claims or questions, often with the verdict in the title itself ("Step 1, short prompts: already published").
- Build-up pairs: the same slide duplicated with one block added — progressive disclosure during presenting.
- Concrete micro-examples everywhere (an actual user question, an actual guess vs ask) rather than abstract descriptions; semantic color accents (red = failure mode, green = honest behavior) reused consistently.
- Sourcing honesty baked into slide text: "my quick-search read", "(to verify)", "as far as I can tell", a dedicated caveat sentence before commitments.
- Asks to the team are explicit and visually separated — sometimes an entire slide; decision points end with a direct question, not a summary.
- Remarks/footnotes in gray italic at the slide bottom; citations inline in body text, lightly (author, year).
- Text-density: shorter the better, but can be well above "2-3 bullets" if needed, but always in labeled blocks (bold lead-ins like "The catch:", "What seems free", "Conclusion:") that could be split into separate slides.

## Deck discipline: settle five things before building (owner, 2026-11-03)

Learned from two results decks: the owner edited the 04/11 one far less than the 28/10 one. What made the difference was settled before a slide was drawn, mostly by the owner. So the deck plan's interview settles these five; for any the owner hasn't given, propose the default below as the recommended answer.

1. **The outline: one role per slide, appendix decided upfront.** Default shape for a results deck:
   - title + outline; where the project is (the paper plan, this deck's step in orange);
   - what the setting or benchmark is: one diagram, one real example, an analogy to a setting the team knows;
   - the exact evaluation setup: data, labels, what was tuned on and what is reported (dev vs held-out), the sample size;
   - the headline plot;
   - the method: the prompt with its key sentences in bold, then the mechanism with its knobs (e.g. 1 vs 3 asks), each on its own slide if needed;
   - the in-loop result: one slide, the main curves plus a small table, only the method details that matter;
   - what does the work, with the caveat if it differs by setting;
   - next steps: a default plus 2–4 options and one question for the team.
   - Every "but couldn't it read differently?" becomes a named appendix slide, linked from the main slide's grey footer ("Why X: appendix A1").
2. **The comment rule for every plot** (owner, verbatim intent): comments explain the x and y axes, then add only what the plot can't show (cost, an upper-bound caveat, a cross-check); never describe the curves in words; don't spam numbers.
3. **A named template deck.** Default: the last deck the team saw. Match its style, story shape and level of detail, and reuse its builder's helpers verbatim, so effort goes into content. The owner-edited final PDF is the reference, never the generated draft.
4. **One term per concept, inherited.** When unsure whether a word is jargon, use the same term everywhere, ideally the one the previous deck used (e.g. "checker"). One name for the method (e.g. "Method-v2"). A blanket rename is checked against verbs and verbatim quotes.
5. **What to iterate on** (owner's defaults), then render every slide and look:
   - clutter;
   - the level of detail: what counts as a nit-pick and goes to the appendix or the report (see "No methodological nit-picks on slides" above);
   - visual quality: plots at their original aspect ratio, diagrams with a good balance of detail and clutter, no overlapping labels, colour meaning the same thing on every slide (e.g. green = clearly below the baseline);
   - don't overspam numbers.

**What the owner still changed on the 04/11 deck** (do these from the start):
- **Show the artifact behind a key bar.** The exact prompt that produced it goes next to it.
- **One aggregate number for a side metric, with its caveat in brackets,** instead of per-model ranges: "false-positive verdicts: 4 % (ours) vs 1 % on average (an upper bound: …)".
- **End a dense slide on one bold conclusion line,** saying what the numbers mean for the team.

## Full-proofness
- Don't overoptimize anything, including these rules
- Some not-to-dos may occasionally fit into some of the slides -- the key point is "occasionally". Fine to use once or twice per deck for genuinely important points worth highlighting -- you're only **prohibited to overuse them** or choose them when a better human-typical alternative exists
- Some todos may be harmful when applied too frequently: excessive hedging, too lengthy explanations, overuse of specific elements like definition blocks etc.
