# Decide phase

Turn approved intent plus complete evidence into committed decisions in
`SYNTHESIS.md`. Read `~/.claude/skills/gsd-product/references/conventions.md`
first (skip if
already read in this conversation). `<S>` means `~/.claude/skills/gsd-product`; `<root>` is the project root.

## Entry

Standard lane only. Legal entry is `research/done` (enter with `transition
--expect-phase research --expect-status done --set-phase decide --set-status
active --event "decision synthesis started"`) or `decide/active|blocked`.
Require INTENT.md, RESEARCH.md, and every evidence file the manifest marks
`dispatched`. If the manifest or a dispatched file is missing or invalid, route
back to research; run `check research` to prove it.

## Process

1. Run `check research` so the decider receives a complete, intentional evidence
   set.
2. Read `<S>/references/decider.md`. Dispatch one decider with the Agent tool
   (on the current model unless the user asks for a stronger one), or do it yourself when
   subagents are unavailable. Give it absolute paths to the role file, INTENT.md,
   RESEARCH.md, every evidence file, `<S>/templates/synthesis.md`, and the output
   `.product/research/SYNTHESIS.md`.
3. Run `check decide`. Every genuinely open choice has a decision block with
   Decision, Runner-up, Evidence (citing an `evidence-*.md`), and Confidence; choices
   settled by intent are one line under Settled; `## For the spec` has Riskiest
   assumptions, Thinnest valuable slice, and Pitfalls → requirements. On failure,
   redispatch one complete corrected brief and re-run the gate. If it still fails,
   `transition --set-status blocked` with an event naming the failed gate,
   present Outcome / Review / Next, and stop.
4. Present the decision list and link the resolved absolute SYNTHESIS.md before
   every `[NEEDS-USER]` item. Use the interactive question tool when available,
   else ask in chat and wait. For each item, give the options with the
   evidence-preferred one first, marked `(recommended)` with a one-line
   justification; a pure values call with no evidence either way carries no
   recommendation, and you say so. For each answer: append it under
   `## User rulings`, revise every decision it affects, and only then remove the
   tag.
5. Also offer the user the chance to challenge any single decision. A challenged
   decision that the user overrides is recorded as a ruling with the evidence
   gap noted, not rewritten as if the evidence supported it.
6. When `check decide` passes with no `[NEEDS-USER]` left:

```
python3 -B <S>/scripts/product_state.py transition --repo <root> \
  --expect-phase decide --expect-status active \
  --set-phase decide --set-status done \
  --event "decisions settled: <n> decisions, <n> settled"
```

Confirm the outcome, link SYNTHESIS.md again, and state the next step.

## Rules

- Commitments, not option lists. Name the runner-up and why it lost when a real
  alternative was weighed; never invent one.
- Cite evidence by file and finding heading for every decision. Reject uncited
  decisions.
- Low-confidence decisions get validated first, in the thinnest valuable slice.
- Resolve evidence conflicts by source quality and fit; escalate a true values
  decision to the user; never average.
- No new research here. A missing fact goes back to research as a new
  `[RESEARCH]` question via `--reopen` with the owner's ruling.
