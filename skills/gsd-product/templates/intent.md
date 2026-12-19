# Intent — <initiative name>

<!-- Written by /gsd-product-frame. Every downstream phase reads this first.
     Scope-out vetoes, constraints, and guardrails here override everything
     downstream. Changes after approval need a new ruling under Corrections.
     Gate: `product_state.py check intent`. -->

## Summary

<3–5 sentences: the problem, who has it, what the first release does, and how
we will know it worked. This is the paragraph the user signed off on.>

## Problem

<What hurts today, for whom, how badly. Evidence if the user gave any: data,
quotes, tickets, revenue at stake. Mark anything that is only a hypothesis.>

## Users

<Segments, rough size, the job they are trying to get done, what they use today,
and who decides vs. who uses vs. who pays.>

## Success criteria

<!-- Observable, ideally measurable, numbered from 1. The PRD maps each one to
     requirements as SC1, SC2, ... A criterion names the metric, the baseline
     if known, the target, and the window ("activation within 7 days rises
     from 31% to 40% by Q3"). Outputs shipped is not an outcome. -->
1. <criterion>

## Edge coverage

<!-- Written by the edge probe (references/probes.md). One row per applicable
     edge; every SC appears at least once. A criterion with no edge gets one
     row, category none, dismissed, with the reason.
     Categories: segment, state, scale, permission, locale, accessibility,
     migration, failure, none.
     Disposition: criterion SCn (stated in that criterion) | requirement (a PRD
     requirement will pin it; Detail holds the ruling) | dismissed (Detail says
     why it cannot matter). -->

| Edge | Criterion | Category | Disposition | Detail |
|------|-----------|----------|-------------|--------|
| E1 | SC1 | none | dismissed | <reason> |

## Guardrails

<!-- Written by the guardrail probe. What each criterion must never silently
     become: trust, privacy, fairness, pricing, brand, support load, existing
     customers. Not generic engineering canon.
     Disposition: criterion SCn | requirement | judgment (reviewer judges it;
     Detail says what to look for) | dismissed.
     Work that affects no one directly: one row, Criterion all, Must not none,
     dismissed. -->

| Guardrail | Criterion | Must not | Disposition | Detail |
|-----------|-----------|----------|-------------|--------|
| G1 | SC1 | <what it must never become> | judgment | <what to look for> |

## Scope: in

<The smallest version that hits the success criteria. Bullets.>
- <capability>

## Scope: out

<!-- Vetoes. Nothing in research, spec, or roadmap may include these. -->
- <vetoed item> — <user's reason, verbatim where possible>

## Constraints

<Deadline, budget, team capacity, platform or stack, integrations, legal or
compliance, brand, dependencies on other teams.>

## Risks

<!-- What the user is most unsure about. Research prioritizes these. -->
- <risk>

## Open questions

<!-- Tags: [RESEARCH] a researcher can answer it with evidence;
     [NEEDS-USER] a human decision for a later checkpoint. Write "None" if
     there are none. -->
- [RESEARCH] <question>

## Corrections

<!-- Verbatim user corrections and later rulings. Append-only, numbered C1... -->
- C1 <YYYY-MM-DD>: "<what the user said>"
