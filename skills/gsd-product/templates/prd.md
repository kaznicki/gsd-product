# PRD — <initiative name>

<!-- Written by /gsd-product-spec. Engineers and designers build from this.
     Describes what and why, never how: no architecture, no file lists.
     Gate: `product_state.py check spec`. -->

Status: draft        <!-- draft | approved -->
Owner: <name>
Intent: .product/frame/INTENT.md
Decisions: .product/research/SYNTHESIS.md   <!-- omit on the quick lane -->

## Overview

<Problem, who it is for, the bet, and the outcome we are targeting, in 5–8
sentences. Restate the approved Summary; do not reinterpret it.>

## Requirements

<!-- Ordered by priority then dependency. Contiguous ids from R1.
     Statement is user-visible behavior. Acceptance is checkable by someone who
     did not write it. Pins lists the E/G rows from INTENT.md that this
     requirement closes (every row ruled 'requirement' must be pinned once). -->

### R1 — <title>
Priority: must        <!-- must | should | could -->
Covers: SC1
Pins: E1
Statement: <what the user can do or what the system guarantees>
Acceptance:
- Given <context>, when <action>, then <observable result>.
Notes: <design links, copy, analytics events, rollout, dependencies>

## Intent coverage

<!-- Every success criterion maps to at least one requirement. -->

| Success criterion | Requirements |
|-------------------|--------------|
| SC1 | R1 |

## Metrics and instrumentation

<How each success criterion will be measured: event or source, owner, baseline,
review date. Name anything that must be instrumented before launch.>

## Dependencies and assumptions

<Teams, vendors, platform work, legal review, data access. Carry the riskiest
assumptions from SYNTHESIS.md and say how each gets validated.>

## Out of scope

<Copied from INTENT.md Scope: out, plus anything cut during spec with the reason.>

## Rollout and launch

<Phasing, feature flags, who is told what and when, support readiness, rollback.>

## Open questions

<!-- None may be tagged [NEEDS-USER] at approval. Write "None" if empty. -->
- None
