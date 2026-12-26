# Solo workflow (research): you run the plan's experiments yourself

The only acceptable operating mode for autonomous experiment execution. The
goal is simple:

- the agent runs a real script
- the script saves readable standalone artifacts
- the agent interprets those artifacts
- the report is a linear chain of claims checkable against the saved artifacts

If a result cannot be reconstructed from the saved outputs, it does not count.

## Core Dogmas

1. **One real entrypoint.** The script is the experiment; the agent is only
   the operator and interpreter. Sweeps are config knobs on the script, never
   re-implemented logic in chat.
2. **Save artifacts at every meaningful step.** Markdown for human reading,
   JSON for machine state. Terminal scrollback is never the evidence record.
3. **Interpret only from saved artifacts.** run -> save -> inspect -> update
   hypothesis -> rerun. Not: watch terminal -> form a story -> maybe save.
4. **Reports are downstream of evidence.** Every conclusion references the
   exact artifact that supports it; the report is a transparent replay log,
   not a retrospective narrative.
5. **Minimize the cheating surface.** Concrete script output + readable
   artifacts + a report that links back = the owner can verify everything
   without trusting the agent's prose.
6. **Every cited metric is sanity-checked on raw data.** Metrics are unreliable even when well designed, so each time a metric value is cited, inspect the raw data behind it, qualitatively included: read the rows, the labels, the transcripts by hand. Very low and very high values make the check more load-bearing: spend more time on them, and if the value is implausible or unacceptable, find the cause and react before citing it.
7. **Research initiative within constraints.** Hard constraints and
   owner-set criteria are inviolable (agent-set gate numbers are rough
   signals of the condition they protect); the initial ideas are a starting
   point. The guiding question: what would a high-taste researcher do next,
   given these results? Obvious follow-ups get run (documented); strategy
   changes get recommended, not taken unilaterally.
8. **Rehearse before you spend.** Before an expensive or remote run (a cluster job, a long model sweep, anything a failure costs an hour to learn about), run the whole chain once at reduced scale with every costly dependency stubbed: a fake model endpoint with scripted replies, fewer seeds and rounds, a tiny dataset. The rehearsal must pass every step after the stub (scoring, gates, aggregation, figures), since that is where control-flow bugs hide; it proves the plumbing, never the result.

## Execution Loop
Execution Loop is generally defined by the corresponding plan -- plan owns the truth.

Maintain a **highlights log** during execution: surprising observations,
non-monotone metrics, things that "don't look right". It is the primary
mechanism for surfacing what the owner didn't know to ask for.

## Transparency Requirements

- **No silent reruns.** A failed run that was rerun with different settings
  appears in the report: the failure, what changed, the rerun.
- **No selective reporting.** 5 configs run, 3 failed -> all 5 appear.
  Failures are often more informative than successes.
- **No undocumented judgment calls.** "I noticed X, so I tried Y" is fine;
  silently doing Y is not.
- **No post-hoc criteria.** Discovering mid-run that the declared rule is
  wrong is a flagged criteria change, never a quiet adoption.

## Gates protect conditions, not numbers

A gate exists to make sure a question is answered in a particular way, or that a high-level condition holds ("the calibration error is low enough"), before work goes on.

- Every number in a gate is a preliminary rough signal unless the owner set it: never optimize against your own threshold, and a missed agent-set number never decides on its own.
- When a gate fires, read its evidence against the condition it protects:
  - the condition holds, or the gate measures the wrong thing: continue, and write a Confession;
  - the condition fails: fix and iterate until it holds.
- A failed gate stops the work only when the plan says to stop on that failure. This is rare: every agent-set gate defaults to "fix and iterate".
- When results arrive, check again that the gates and the declared measurement still answer the question the claim is about. If they do not, keep the declared result and add the right one, flagged.

## Stopping policy

Fix-and-iterate first; confess only what remains. A crash, wrong path, or
judge that skipped rows is fixed and rerun within the op — it becomes a
tooling note at the report's end, never a hole in the results. Stopping
mid-plan is justified only by:

1. an explicit plan gate whose condition fails AND whose plan says to stop on that failure ("Gates protect conditions" above; rare, since every agent-set gate defaults to fix and iterate),
2. an environmental failure needing owner-authorized changes,
3. a plan-expectation anomaly (every run diverges, a replication that doesn't
   replicate) — the agent's judgment against the plan, surfaced in
   §Confessions and §Plan recap & fidelity.

## Minimal Success Criterion

A fresh reader can open the artifacts, read the report, see exactly why each
conclusion was reached, rerun the same script path to challenge any step, and
see what the agent tried beyond the letter of the plan — and why.
