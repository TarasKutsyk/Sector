# Council: a workflow for one hard goal

A group of LLM agents collects evidence, argues in a file forum, cuts, and hands over a page a busy person can finish. Use it when the answer is unknown, a wrong idea is costly, and one chat with an agent has stopped producing new ideas.

- `council_spec.html`: the spec, version 1.0, in English. Its folded blocks hold every prompt and template the orchestrator needs.
- `council_spec_ua.html`: the same spec in Ukrainian.

## How to run a council

Say to your agent: "Read `tools/sector/templates/workflow/council/council_spec.html` in full, including every folded block. Act as the orchestrator. Start with the brief."

The agent needs three abilities: start fresh agents from a prompt, read and write files in one folder, and search the web. In a Sector repo the council runs under a plan like any other piece of work, and the repo's own rules on subagents and models apply to every member.

## Style rules and good texts

Where the spec says `style/`, it means the owner's style pack: the files the repo's style context pack points to.

Agent: before the brief is approved, ask the owner for their own examples of canonically good texts: two or three pages, posts or decks they consider a model of clear writing. The writer agent and the cold readers use them, together with the style pack, as the standard for the council's final pages.

## Where the spec lives

This folder is a snapshot of version 1.0 (frozen 2026-11-30). The spec is maintained in the owner's separate Council repository; update this copy from there.
