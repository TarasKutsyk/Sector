---
kind: plan
date: YYYY-MM-DD
status: head
workstream: <name>
supersedes: null
superseded_by: null
required_context: [env.testing, style.code, workflow.solo]   # workflow.solo or workflow.orchestrator: the mode the build follows
page: plans/YYYY-MM-DD_<name>.html        # THE PLAN. This Markdown file is its stub.
artifact: https://claude.ai/code/artifact/<id>   # the published page, if one was published; else leave empty
control: code-level | goal-level          # how much of the implementation the owner steers (the Control line of AGENTS.md / CLAUDE.md)
proof_of_work:
  - artifacts/<name>/<planned-proof>.png
---

# <Plan Title>

The plan is the HTML page named in `page:`, built from `templates/plan_page.html`: if your agent can publish pages (Claude's Artifact tool, for example), it is published so the owner can comment on any snippet; otherwise the owner opens the local page in a browser. This file exists so the validator, `live_docs` and supersession stamps keep working. It carries the pointer, a summary, and nothing the page does not.

## Summary

- Goal, one line: the user-visible behaviour, capability or fix that exists after this plan.
- Non-goals, one line.
- The proof the debrief links first, one line.
- Gates, one line each: name, the condition it protects (in words; numbers are rough signals unless the owner set them), what happens if unmet (default: fix and iterate until the condition holds; stop only where the owner says so).
- Overall agent-filled share of the page, as the page computes it.

## How a plan is made

1. **Interview first, then write.** The frontier rule, borrowed from mattpocock's `grilling`, with three house additions.
   - **The tree and its frontier.** The plan is a tree of decisions. The frontier is every decision whose prerequisites are settled. Each round takes its questions from the frontier, sized by the round rule below, then waits for the owner. A question that depends on one still open belongs to a later round.
   - **Rounds are sized by the context a question needs**. The test for every round: all its questions share a single context, or need no context at all.
     - A big conceptual question, one that needs the most context to decide, earns a round of its own: usually one question per round, with at most one or two side questions that can be answered from the same context.
     - Later questions the owner can answer from will or experience alone (the workflow mode, the budget, persistence, safeguards) can be batched together.
   - **Walk in order.** Decisions come in the order they would appear in a rigid step-by-step walkthrough. Never skip a design or implementation step to reach a later one ("don't run ahead of your father into hell"). The frontier's order becomes the walkthrough's order.
   - **Facts and definitions are the agent's job, never the owner's.** When a question needs a fact, a subagent, a grep or a run finds it. A running lookup blocks only the questions downstream of it, never the rest of the round.
   - **Each question = debrief, then question.** The debrief is everything the owner needs to answer: definitions and facts included, calibrated against the owner profile (never explain what the owner already knows, never jargon the owner has to decode). Its length follows the question, one line for an easy one, several paragraphs for a hard one; it never carries sections just because a shape mandates them. The question itself is short and crisp, with options where they exist and a recommended answer.
   - **Always asked: persistence.** "How persistent should I be? **(a) the default (recommended)**: I fix and iterate on every failure (crashes, launch and environment flaps, failed gates I set, a harness that looks wrong) until the goal is met, and rule out the boring reasons before calling a null; I stop and ask only for changes you must authorize (environment, scope, budget). (b) Stop and report at the first failure of a kind you name. (c) Your own stop conditions." The answer goes into the plan's Goal & gates; if it changes the card's Persistence line, the card is updated with the owner's wording.
   - **Always asked in an orchestrated plan: usage and workers.** "Which usage rule: stop at X% of the weekly limit, or push until the end? How many workers at once: **(a) at most 3 (recommended)**, (b) more (only if this is your only session and the limits are far from used up), (c) fewer." The answers go into the page's Workflow section. Nothing from an earlier plan carries over: the owner said "usage policies are never fixed and depend on a short interview round". With little usage left, no new workers start and the running ones wrap up.
   - **The last question: the workflow mode**, asked only when `orchestrator.md` is installed in the workflow pack: "How should this run? **(a) solo (default)**: I build it myself (b) orchestrated: one subagent per stage, I verify". The answer goes into `required_context` (`workflow.solo` or `workflow.orchestrator`) and heads the page's Workflow section. With solo alone, name `workflow.solo` without asking.
   - **Done** when the frontier is empty and the owner confirms a shared understanding. Only then is the page written.
   - **Provenance record, per decision:** the owner decided it (plain ink), the owner accepted the recommendation as offered (green background), or it never came up and appears for the first time in the page (amber background). Marks are background tints and the text stays ink.
2. **Match the walkthrough to the control level** recorded in the project block of AGENTS.md / CLAUDE.md (asked once at seed time, re-askable per plan):
   - **code-level** (default): the owner steers the code surface. Walkthrough sections are implementation steps: files that change, reuse points, seams, data shapes, the verification command for each.
   - **goal-level**: the owner steers outcomes and the agent owns the code surface. Walkthrough sections are goals, each with the proof of work that shows it met and the live check the owner runs (open the app, click through, call the endpoint). Architecture appears only where a choice is hard to unwind later, marked amber or red so the owner can veto it in one line.
   - **No launch on an unapproved crucial default.** Before the plan freezes, list every crucial decision the run rests on (what is measured and how it is counted, data splits, who builds held-out material, baselines, anything on the owner's surface). Each one is asked in the interview and marked on the page as answered by the owner, with their words. A crucial decision that carries only the agent's default blocks the launch of everything that depends on it, unless the owner said "all defaults". "Just launch it" skips the review of the page; it does not approve unanswered crucial defaults. (The owner: "unless I say \"all defaults\", you should NEVER start a run/workers acting on your defaults I never approved".)
3. **Write the page** from `plan_page.html`, to the chat standard (`style_main.md`, "Pages the owner reads"): every section and delta raises understanding at the owner's level and carries its own context; bullets and lists (two levels at most), diagrams (ASCII in the page's diagram block when it fits the column, SVG for spatial mechanisms) and small tables, each where it fits best; no walls of text, no raw artifact tables pasted whole (the report copies this walkthrough verbatim, so the plan sets its shape), in this order: Context echo → Planned implementation walkthrough → Goal & gates (non-goals explicit) → Workflow → Proof of work (summary). The summary is two lists: what the owner looks at to stay in the driver's seat (screenshots, demos, live runs first) and what exists for provenance and later debugging. Every sentence carries its provenance; the page computes the agent-filled share per section from the marked spans. Marking is honour-system: the agent marks its own inventions, and under-marking is the bug this shape exists to prevent.
   - **Writing the gates:** each gate names the condition it protects, in words, declared before results: a question answered in a particular way, or a high-level condition ("the calibration error is low enough"). Its numbers are rough signals unless the owner set them, never a threshold to optimize against. The default when a gate is unmet is fix and iterate until the condition holds; the plan says "stop" only where the owner asked for it.
4. **Publish and iterate.** If your agent can publish pages (Claude's Artifact tool, for example), publish the page (a copy without the doctype/html/head/body wrapper, since such tools add their own). The owner comments on snippets; on the next pass the agent answers in the thread, edits the page, republishes to the same URL, and resolves the thread. Otherwise, open the local page for the owner, take their feedback in chat, and edit the page on each pass. Repeat until the owner says frozen. If the owner said to just launch it, skip this step: freeze the first version, say in one line where the page is, and start the build. In-place editing by the owner is deferred; edits go through comments.
5. **Freeze.** The frozen page is saved under `plans/`, this stub is written next to it, both go into the card's `live_docs`. The build op implements the walkthrough section by section; the report's Confessions come from the amber and red spans first.
