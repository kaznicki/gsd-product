# gsdProduct conventions

Every phase contract reads this first. Paths are relative to the **project
root** (the folder the user is working in; no git repository is required).

## Helper

**Interpreter:** every command below and in the phase contracts is written
with `python3`. If `python3` is not on PATH (common on Windows), run it with
`python` instead; check once with `python --version` (3.9 or newer) and use
whichever works for the rest of the session.

`python3 -B ~/.claude/skills/gsd-product/scripts/product_state.py <cmd> --repo <absolute project root>`

Commands: `init`, `status`, `route`, `transition`, `check <gate>`, `archive`.
Never edit `.product/STATE.md` by hand. Never reproduce gate logic in your head:
run the gate, print its errors, fix the artifact. A transition to `done` runs
that phase's gate itself and refuses on failure. If the helper exits non-zero,
show its output verbatim and stop; do not repair state by hand.

## Layout

```
.product/
  STATE.md                 phase, status, lane, Log (helper-owned)
  frame/OPPORTUNITY.md     optional ideation notes
  frame/INTENT.md          approved intent  (frame)
  research/RESEARCH.md     manifest         (research)
  research/evidence-*.md   one per dispatched dimension
  research/SYNTHESIS.md    decisions        (decide)
  spec/PRD.md              requirements     (spec)
  ROADMAP.md               milestones       (roadmap)
  comms/                   audience updates (sidecar, any time after frame)
  archive/                 finished initiatives
```

## Phases and lanes

| Phase | Output | Gate | Lane |
|-------|--------|------|------|
| frame | INTENT.md | `intent` | all |
| research | RESEARCH.md + evidence | `research` | standard |
| decide | SYNTHESIS.md | `decide` | standard |
| spec | PRD.md | `spec` | all |
| roadmap | ROADMAP.md | `roadmap` | all |

**standard** runs every phase. **quick** skips research and decide and is legal
only when INTENT.md has no `[RESEARCH]` or `[NEEDS-USER]` question and the
outcome is small and well understood. The frame phase chooses the lane and may
change it before approval.

State is `<phase>/<active|blocked|done>`. Enter the next phase only from a
`done` phase. Going back (`--reopen`) needs the owner's explicit ruling quoted
in the `--event`, and every artifact downstream of the reopened phase is stale
until regenerated; say so and list them.

## Writing

Applies to chat and documents. Plain business prose, point first. Say each thing
once. In chat, keep reports to a few lines, link the file instead of repeating it,
and describe internal IDs and pipeline terms in ordinary words. Keep document
sections as short as their content allows; required headings and IDs stay.

## Rules that apply everywhere

- **The human decides values.** Recommend, then record the ruling verbatim. Never
  silently choose a target segment, a metric target, a scope cut, a price, or a
  tradeoff between stakeholders.
- **Evidence over opinion.** A claim in research or decide cites a source that
  was actually opened. Never cite memory. Mark hypotheses as hypotheses.
- **Outcomes over outputs.** A success criterion names a change in user or
  business behavior with a metric, baseline, target, and window. "Ship X" is a
  scope item, not a criterion.
- **Vetoes are hard.** `Scope: out` and `Constraints` in INTENT.md override
  research, decisions, the PRD, and the roadmap.
- **Playback, then approval.** Before each approval, present: **Outcome** (the
  summary in the user's terms), **Review** (a link to the artifact file), and
  **Next** (one approval question, `(recommended)` option first only when the
  evidence supports it). Record requested changes verbatim under Corrections or
  User rulings, update the artifact, relink, and ask again.
- **Say what you did not verify.** If a source could not be opened or a metric
  baseline is unknown, write it as unknown. Do not fill gaps with plausible
  numbers.
- **Answers that need a human go in a block of their own**, with any text the
  user must paste back in a fenced code block.
- Existing skills can feed a phase when they fit (`product-management:*`,
  `marketing:competitive-brief`, `data:*`, connectors for docs, tickets, call
  notes, analytics). Use them to gather input; the artifact formats here stay
  the contract.

## Tags

`[RESEARCH]`: an evidence question a researcher can answer. `[NEEDS-USER]`: a
human decision. A question never disappears between phases; it is answered, or
it moves to `Still unknown` with a plan.
