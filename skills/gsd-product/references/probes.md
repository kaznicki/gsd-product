# Edge and guardrail probes

Frame runs two probes over the drafted success criteria before approval. Both
leave a table in INTENT.md. Spec, review, and the roadmap read them; the
`intent` and `spec` gates enforce them.

## Why

A reviewer, engineer, or stakeholder can only check what the intent states. An
edge nobody wrote down ships as whatever was easiest, and a guardrail nobody
named gets traded away under deadline pressure. The PM is present at frame, so
frame is where each gets a ruling.

## Edge probe

Walk every success criterion. Name who and what it touches, then raise only the
categories that apply:

| Category | Probe question |
|----------|----------------|
| segment | Does it behave differently for new vs. existing, free vs. paid, SMB vs. enterprise, region, or role? Who is excluded, and is that intended? |
| state | What happens for empty, partial, in-progress, expired, or deleted data and accounts? |
| scale | What happens at 10x volume, at the largest customer, at zero usage? |
| permission | Who may see or do this, and what do the others see? |
| locale | Currency, language, time zone, regulation by market? |
| accessibility | Can everyone who is meant to use it, including by keyboard, screen reader, low bandwidth? |
| migration | What happens to existing users, data, contracts, integrations, and habits on day one? |
| failure | What does the user see when a dependency, payment, or message fails or is slow? |

For each raised category write one concrete candidate edge with the ruling you
recommend, ask the user in one small round (all criteria together, recommended
ruling first), and record each answer as a row:

- `criterion SCn`: observable by the user; add or amend that criterion.
- `requirement`: a precise rule or examples that belong in the PRD; Detail holds
  the ruling verbatim and the PRD pins it with `Pins: En`.
- `dismissed`: cannot occur; Detail says why. "Not important" is not a reason.

Every criterion gets at least one row; a criterion with no edge gets one row,
category `none`, dismissed, with its reason. Never rule on an edge yourself.

## Guardrail probe

Walk every success criterion with one adversarial question: what could this
silently become that the owner would not want, though nothing forbids it?
Candidates to keep: customer trust and consent, privacy, fairness between
segments, pricing or contract promises, brand and tone, cannibalizing another
product line, support or ops load, harm to existing customers, dark patterns.
Drop routine engineering items and generic compliance canon; a real compliance
need goes under Constraints.

Present kept items with a recommended ruling and record each as a row:
`criterion SCn` (measurable), `requirement` (a PRD requirement guards it),
`judgment` (the reviewer or launch checklist judges it; Detail says what to look
for), or `dismissed`. Work that affects no person directly records one row:
`| G1 | all | none | dismissed | <why no person is affected> |`.

## Absence criteria

A criterion that claims absence ("no customer loses X", "never Y") needs a
bounded form: the search space, the check, and the absent result. Propose one in
the same round as the edges, and amend after the user rules. Do not narrow the
search space yourself; that is a scope ruling.

## Table shapes

```markdown
## Edge coverage

| Edge | Criterion | Category | Disposition | Detail |
|------|-----------|----------|-------------|--------|
| E1 | SC1 | migration | requirement | existing annual plans keep their price until renewal |
| E2 | SC1 | none | dismissed | closed internal tool, one segment |

## Guardrails

| Guardrail | Criterion | Must not | Disposition | Detail |
|-----------|-----------|----------|-------------|--------|
| G1 | SC1 | push upgrades to users who opted out of marketing | criterion SC3 | |
| G2 | SC2 | use urgency or scarcity wording | judgment | copy reads as neutral and factual |
```

Ids are contiguous from `E1` and `G1`. Detail is required on every row that is
not `criterion SCn`.
