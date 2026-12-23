# Frame phase

Turn a raw idea, problem, or request into an approved `INTENT.md`. Run in the
main conversation; never delegate the interview. Read
`~/.claude/skills/gsd-product/references/conventions.md` first (skip if
already read in this conversation). `<S>` below means
`~/.claude/skills/gsd-product`.

## Entry

Run `python3 -B <S>/scripts/product_state.py status --repo <root>`.

- No state: run `init --repo <root> [--initiative <slug>]`. Initiative slug is
  lowercase kebab, from the user's working title.
- `frame/active|blocked`: continue. If blocked, say why from the Log and resume
  with `transition --expect-phase frame --expect-status blocked --set-status active
  --event "frame resumed"`.
- Any later phase: frame is closed. Changing approved intent means `--reopen`
  with the owner's ruling, and the downstream artifacts become stale; name them.

If `.product/frame/INTENT.md` exists from an earlier session, read it and resume
its open gaps instead of starting over.

## Modes

**Explore** (the idea is fuzzy, or the user says "I have an idea / not sure
yet"). Run a Socratic ideation round before framing, in plain chat:

1. Restate the starting point in one sentence and ask what triggered it.
2. Separate problem from solution: for every solution-shaped statement, ask what
   pain it would remove, for whom. Write each underlying pain as a hypothesis.
3. Offer two or three distinct options (different bets, not variants), each with
   why it could win, why it might not, and the cheapest way to learn.
4. Ask the user to choose a direction or park everything. Capture the session in
   `.product/frame/OPPORTUNITY.md` from `<S>/templates/opportunity.md`: hypotheses,
   options, parked ideas, chosen direction. Exploration is not scope.

Skip Explore when the user arrives with a clear problem. Stop exploring when a
direction is chosen; then frame it.

**Supplied-input** (the user hands in a brief, strategy doc, customer notes,
ticket, or earlier PRD). Read it fully before the first question and map it to
the coverage checklist. State what it settles, for correction, and interview only
the gaps and contradictions. Record its path in the INTENT.md Summary.

**Standard** (default): interview against the checklist.

## Coverage checklist

Obtain a confident answer in every area, then stop:

1. **Problem**: what hurts, for whom, how badly, how we know (evidence or hypothesis).
2. **Users**: segments, size, the job to be done, current alternative, buyer vs. user.
3. **Success**: the observable change in behavior or business result, as a metric
   with baseline, target, and window.
4. **Scope in**: the smallest version that achieves that result.
5. **Scope out**: explicit vetoes later phases must not include.
6. **Constraints**: deadline, budget, team capacity, platform, integrations,
   legal, brand, dependencies on other teams.
7. **Risks**: the assumptions and unknowns research must investigate.
8. **Stakeholders**: who must approve, who is affected, who may object.
9. **Edges and guardrails**: after the criteria are drafted, run the probes in
   `<S>/references/probes.md`.

## Process

1. Open with the strongest context available: the Explore result, the supplied
   input, or, when none exists, ask for a one-paragraph description of the idea
   and stop for the reply.
2. Ask small rounds of questions aimed at the weakest checklist areas. Never ask
   what a supplied document already answers. Use the interactive question tool when
   available; otherwise numbered questions in chat, then stop. When a question has
   options, list the recommended one first, marked `(recommended)` with one line of
   reason. Leave genuinely open questions open.
3. Surface contradictions immediately and ask the user to choose; never average
   incompatible answers.
4. Challenge the largest remaining assumption at least once: what happens if it is
   false? Challenge solution-shaped problems and output-shaped success criteria
   ("launch X") until they become outcomes.
5. Stop when the checklist is covered or the user says `enough`. Record remaining
   uncertainty under `## Open questions` as `[RESEARCH]` (evidence can answer it)
   or `[NEEDS-USER]` (a human decision). `enough` does not skip the probes.
6. Run the edge probe, then the guardrail probe, over the drafted success criteria
   (one question round each, recommended ruling first). Any ruling observable by
   the user becomes or amends a success criterion; write every ruling into the
   tables.
7. Choose the lane. `quick` only if the scope is small, the problem and users are
   well understood, and there are no `[RESEARCH]` or `[NEEDS-USER]` questions.
   Otherwise `standard`. Pass `--set-lane <lane>` on the approval transition
   below (the gate then checks the lane), or earlier with a `lane set` event.
8. Write `.product/frame/INTENT.md` from `<S>/templates/intent.md`. Fill every
   section; delete template comments you do not need but keep headings exactly.
   Run `check intent`; fix every error before asking for approval.

## Approval

Present **Outcome** (the Summary, success criteria, scope in/out, and proposed
lane in the user's terms), **Review** (link the resolved absolute path of
INTENT.md), and **Next** (one question: approve, or request changes). Record
corrections verbatim under `## Corrections` as `C1`, `C2`, ... with the date,
update the file, re-run `check intent`, relink, and ask again.

On approval:

```
python3 -B <S>/scripts/product_state.py transition --repo <root> \
  --expect-phase frame --expect-status active \
  --set-phase frame --set-status done --event "intent approved"
```

Require `"ok": true`. Then report the outcome, link INTENT.md once more, and state
the next step from the returned `route`.

## Rules

- Trace every question to a checklist gap; no curiosity questions.
- Treat solution-shaped problems as hypotheses and find the pain beneath them.
- Preserve vetoes and corrections verbatim.
- Never rule on an edge or a guardrail yourself; recommend, then record the ruling.
- Never invent a baseline, a market size, or a customer quote. Unknown stays
  unknown and becomes a `[RESEARCH]` question.
