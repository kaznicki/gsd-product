# Roadmap phase

Sequence the approved requirements into independently valuable milestones with
goals and metrics. Run in the main conversation. Read
`~/.claude/skills/gsd-product/references/conventions.md` first (skip if
already read in this conversation). `<S>` means
`~/.claude/skills/gsd-product`; `<root>` is the project root.

## Entry

Legal entry is `spec/done` (`transition ... --set-phase roadmap --set-status
active --event "roadmap started"`) or `roadmap/active|blocked`. Require an
approved PRD (`Status: approved`), INTENT.md, and on the standard lane
SYNTHESIS.md.

A re-slice later (new information, a cut, a shifted deadline) is
`--reopen roadmap` with the owner's ruling quoted in the event. Shipped
milestones are never edited except `Status`; dropped milestones are never edited.

## Process

1. Read the PRD requirements and their priorities, SYNTHESIS.md's riskiest
   assumptions and thinnest valuable slice, INTENT.md constraints (deadline,
   capacity, dependencies), and success criteria.
2. Draft `.product/ROADMAP.md` from `<S>/templates/roadmap.md`:
   - **M1 is the thinnest valuable slice**: the smallest release that delivers real
     user value and tests the riskiest assumption first. It is `Horizon: now`.
   - Each later milestone is independently valuable on its stated dependencies,
     with a goal that is an outcome, an outcome metric (metric, baseline, target,
     reading date), the requirements it delivers, what it deliberately leaves out,
     risks, and a kill or pivot signal.
   - Horizons: `now` is committed and specific, `next` is intended and shaped,
     `later` is directional. Do not fake precision in `later`.
   - Every requirement is in a milestone or under `## Deferred` with a reason. A
     `must` requirement is never deferred.
   - Dependencies point only to earlier milestones.
   - No tasks, tickets, sprint plans, or estimates beyond an S / M / L size note.
   - Sequencing rationale states the tradeoff made (learning vs. revenue, risk
     first vs. customer commitment) in plain words.
3. Check against constraints: if the INTENT.md deadline, capacity, or dependency
   constraints cannot be met by `now` plus `next`, say so and put the cut options
   to the user rather than silently shrinking scope or stretching the date.
4. Run `check roadmap`; fix every error.
5. Present each milestone as one line (id, goal, horizon, metric) and ask what is
   in the wrong order, too large to ship alone, or missing. Surface scope cuts as
   `[NEEDS-USER]` decisions; never drop PRD scope silently. Re-gate after changes.

## Approval

Present **Outcome** (milestones with goals and metrics, what is deferred and why),
**Review** (link the resolved absolute ROADMAP.md), **Next** (approve, or request
changes; approve first as `(recommended)` only when constraints are met). On
approval:

```
python3 -B <S>/scripts/product_state.py transition --repo <root> \
  --expect-phase roadmap --expect-status active \
  --set-phase roadmap --set-status done --event "roadmap approved: <n> milestones"
```

Require `"ok": true`. Report the initiative complete and offer, once, the next
steps: `/gsd-product-comms` for a stakeholder update or review packet, and
`archive` to start another initiative. Offer to publish the roadmap or PRD as a
shared page if the user wants others to read it.

## Rules

- Cover the PRD exactly: no unmapped requirement, no milestone without
  requirements.
- Milestone granularity only: no tasks, tickets, or file scopes.
- Every milestone is shippable on its stated dependencies.
- Surface tradeoffs and cuts to the owner; never decide them quietly.
