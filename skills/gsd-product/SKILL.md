---
name: gsd-product
description: Product-management router for the gsdProduct pipeline. Takes an idea through frame (ideation and intent), research, decide, spec (PRD), and roadmap, with approval gates and cited evidence, then drafts audience-ready updates. Use when the user invokes /gsd-product, asks to start or continue a product initiative, or asks where an initiative stands. Pass `status` for a read-only report.
---

# gsdProduct router

Determine where the current initiative stands, report it briefly, and run the next
valid phase. Disk is the only phase memory. Run in the main conversation.

`<S>` = `~/.claude/skills/gsd-product`. `<root>` = the absolute path of the folder
the user is working in (the current working directory unless they name another).
Before anything else read `<S>/references/conventions.md`.

Commands below say `python3`; use `python` if `python3` is not on PATH.

Any text the user must send back verbatim goes in its own fenced code block.

## Status-only mode

When the argument is exactly `status`, report and stop. Do not initialize, advance,
or spawn anything.

1. Run `python3 -B <S>/scripts/product_state.py status --repo <root>`. Treat its
   JSON as the only authority.
2. Present **Outcome** (initiative, phase/status, lane, which artifacts exist),
   **Review** (links to the artifacts that exist, as absolute paths), and **Next**
   (the `route.do` line and the command to run). Add the open-question counts.

## Routing

1. Run `status`. The JSON `route` field is the decision; do not evaluate the phase
   table in your head.
   - `action: init`: no initiative here. Ask for a one-paragraph description and a
     working title, then follow the frame contract (it runs `init`). If `<root>` is
     a parent folder of many unrelated projects, say so and ask which folder holds
     this initiative; `.product/` belongs inside it.
   - `action: run-phase`: read the matching contract and follow it in this
     conversation:
     - frame → `<S>/phases/FRAME.md`
     - research → `<S>/phases/RESEARCH.md`
     - decide → `<S>/phases/DECIDE.md`
     - spec → `<S>/phases/SPEC.md`
     - roadmap → `<S>/phases/ROADMAP.md`
   - `action: complete`: report the initiative complete. Offer, once: a
     stakeholder update (`<S>/phases/COMMS.md`), or `archive` to start another
     initiative.
2. Report **Outcome / Review / Next** before running a phase: one line on where we
   are, the artifact link, and what is about to happen.
3. When a phase finishes, re-run `status` and continue to the next phase if the
   previous was non-interactive and nothing is blocked. Phases that need the user
   (frame, decide rulings, spec, roadmap approvals) always stop for them. Never
   ask for approval twice at one gate.

## Other requests the router handles

- **Re-open an earlier phase** ("the problem changed", "new competitor"): confirm
  the owner's ruling, state which downstream artifacts become stale, then run
  `transition --reopen --set-phase <phase> --set-status active --event
  "<ruling quoted>"`. Never edit approved artifacts in place without it.
- **Change the lane**: only during frame. Quick skips research and decide.
- **Start a second initiative**: the project folder holds one at a time. Run
  `archive` (needs `roadmap/done`, or `--force` with the owner's ruling to
  abandon), then `init`. For parallel initiatives suggest separate folders.
- **Comms**: `<S>/phases/COMMS.md`, any time after frame is approved.
- **Helper failure**: print its output verbatim and stop. Do not repair state by
  hand or rerun the same command unchanged.

## Flow at a glance

```
frame ─▶ research ─▶ decide ─▶ spec ─▶ roadmap ─▶ complete   (standard)
frame ─────────────────────▶ spec ─▶ roadmap ─▶ complete     (quick)
         comms: sidecar, any time after frame
```

| Phase | Interactive? | Output | Gate |
|-------|--------------|--------|------|
| frame | yes | `frame/INTENT.md` | `check intent` |
| research | dispatch, no questions | `research/RESEARCH.md`, `evidence-*.md` | `check research` |
| decide | rulings only | `research/SYNTHESIS.md` | `check decide` |
| spec | yes | `spec/PRD.md` | `check spec` |
| roadmap | yes | `ROADMAP.md` | `check roadmap` |

## Rules

- Never skip or weaken a gate. A request for a PRD with no approved intent routes
  through the missing producers.
- Artifacts outrank summary state; if STATE.md and an artifact disagree, surface
  the conflict instead of choosing.
- Stop on a hard constraint, an unresolved user ruling, or conflicting sources of
  truth. Never choose a user value silently.
