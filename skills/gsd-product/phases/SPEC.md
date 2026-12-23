# Spec phase

Write the PRD: requirements an engineer and designer can build from, traced to
approved intent. Run in the main conversation. Read
`~/.claude/skills/gsd-product/references/conventions.md` first (skip if
already read in this conversation). `<S>` means
`~/.claude/skills/gsd-product`; `<root>` is the project root.

## Entry

Legal entry:
- standard lane: `decide/done` → `transition ... --set-phase spec --set-status
  active --event "spec started"`;
- quick lane: `frame/done` → same transition;
- `spec/active|blocked`: continue or resume.

Require INTENT.md; on the standard lane also require SYNTHESIS.md with no
`[NEEDS-USER]`. Read both fully, plus the evidence files for any decision rated
`low` confidence. If the lane is quick and you discover real unknowns, stop and
propose `--reopen` to frame with `--set-lane standard`.

## Process

1. **Draft the requirement set.** From INTENT.md (success criteria, scope in/out,
   Edge coverage and Guardrails rows ruled `requirement`) and SYNTHESIS.md
   (decisions, riskiest assumptions, thinnest valuable slice, pitfalls →
   requirements), draft requirements in `.product/spec/PRD.md` from
   `<S>/templates/prd.md`.
   - One requirement is one user-visible capability or guarantee. State what, not
     how: no architecture, libraries, schemas, or file lists.
   - Every success criterion is covered by at least one requirement (`Covers:`).
   - Every edge or guardrail ruled `requirement` is pinned by exactly one
     requirement (`Pins: E1`). Carry the ruling's detail into Acceptance.
   - Acceptance is checkable by someone who did not write it: given / when / then,
     with concrete values from the intent rulings.
   - Priority is `must` (the criteria fail without it), `should`, or `could`. The
     thinnest valuable slice from SYNTHESIS.md is the `must` set.
   - Nothing in `Scope: out` appears. Anything you want to add that is not traced
     to a criterion goes to the user as a scope question, not into the PRD.
   - Each pitfall in `For the spec` is dodged by a named requirement or recorded
     under Dependencies and assumptions.
2. **Metrics and instrumentation.** For each success criterion say how it will be
   measured: source or event, owner, baseline (or "unknown, measure before
   launch"), review date. Missing instrumentation becomes a requirement.
3. **Review with the user in rounds.** Present requirements as a short numbered
   list (title, priority, one line), not the whole file. Ask what is missing, what
   is too much, and what priority is wrong. Resolve open questions: a question
   you cannot answer from the artifacts is a `[NEEDS-USER]` item and blocks
   approval until ruled. Record scope cuts with their reason under Out of scope.
4. Run `check spec` and fix every error. Common failures: a success criterion
   with no covering requirement, a `requirement` edge nobody pins, a missing
   `must`, non-contiguous ids.
5. Offer an independent critique when the PRD is large (more than about 8
   requirements) or a decision is low confidence: dispatch one reviewer subagent
   to read INTENT.md, SYNTHESIS.md, and PRD.md and report ambiguous acceptance
   criteria, untested edge rulings, requirements untraceable to a criterion, and
   scope creep, with evidence. The reviewer reports; you and the user decide.
   This is optional and advisory.

## Approval

Present **Outcome** (requirement list by priority, the thinnest slice, and the
coverage of every success criterion), **Review** (link the resolved absolute
PRD.md), **Next** (approve, or request changes). Record changes, update, re-run
`check spec`, relink, ask again. On approval set `Status: approved` in the PRD
header, then:

```
python3 -B <S>/scripts/product_state.py transition --repo <root> \
  --expect-phase spec --expect-status active \
  --set-phase spec --set-status done --event "PRD approved: <n> requirements"
```

Require `"ok": true` and report the next step. If the user also wants a Google
Doc, Notion page, or shared page, offer to publish it after approval; never
publish without being asked.

## Rules

- Requirements describe outcomes the user can observe, never implementation.
- Every requirement traces to a success criterion; every criterion has a
  requirement. No orphans either way.
- Do not choose between stakeholder interests silently; surface the tradeoff.
- Nothing is invented: a number or date not in an approved artifact is an open
  question.
