# Research phase

Dispatch independent researchers and gate their cited evidence. Keep synthesis
out of this phase. Read `~/.claude/skills/gsd-product/references/conventions.md`
first (skip if
already read in this conversation). `<S>` means `~/.claude/skills/gsd-product`; `<root>` is the project root.

## Entry

Standard lane only. Legal entry is `frame/done` (enter with `transition
--expect-phase frame --expect-status done --set-phase research --set-status
active --event "research started"`) or `research/active|blocked` (resume a
blocked phase with `--set-status active`). Anything else: stop and show
`status`. Require `.product/frame/INTENT.md`.

Confirm a live search or web-reading capability exists before dispatching any
external dimension. If it does not, set the phase blocked with that reason rather
than allowing memory-based citations.

## Process

1. Read INTENT.md. Extract the `[RESEARCH]` questions, constraints, vetoes, and
   risks. Create `.product/research/RESEARCH.md` from
   `<S>/templates/research-manifest.md`. Record every standard dimension exactly
   once as `dispatched` or `skipped` with a reason, and copy each `[RESEARCH]`
   question text exactly into one `Question assignments` row naming one or more
   dispatched dimensions, each in its own code span.
2. Dispatch a dimension only when it owns at least one assigned question. Never
   spawn a researcher to fill a file. Depth is **light** unless the user asks for
   `deep`: at most three dispatched dimensions, grouping questions to fit. Dimensions: `market`, `customers`,
   `competitors`, `internal`, `feasibility` (see
   `<S>/references/researcher.md`). Up to six total with custom ones; a custom
   dimension supplements a standard one, never replaces it.
3. If an `internal` dimension is dispatched, ask the user which sources to use
   (docs, data exports, call notes, analytics, connected tools) before dispatch
   and pass their paths or identifiers in the brief. Never let a researcher guess
   what internal material says.
4. Spawn one researcher per dispatched dimension with the Agent tool, in parallel
   up to available capacity. Each brief names: the role file
   `<S>/references/researcher.md`, the dimension, the exact assigned questions,
   absolute paths to INTENT.md, the evidence template `<S>/templates/evidence.md`,
   any internal sources, the depth (`light` or `deep`), and the exact output path
   `.product/research/evidence-<dimension>.md`. Briefs are independent. Where
   subagents are unavailable, run the dimensions yourself, one at a time, to the
   same standard.
5. As each file returns, check it: at least one `## Finding` with Claim, Source,
   Confidence, and Why it matters here, and an answer to every assigned question.
   For a missing or invalid file, redispatch one complete corrected brief. Never
   hand-fix evidence you did not gather.
6. When every dimension has settled, run `check research`. If anything still
   fails after its one redispatch, transition to `--set-status blocked` with an
   event naming the failed gate, present **Outcome** (the failed gate),
   **Review** (link RESEARCH.md), and **Next** (the one correction or decision
   needed), and stop. Never advance on partial research.
7. On a pass:

```
python3 -B <S>/scripts/product_state.py transition --repo <root> \
  --expect-phase research --expect-status active \
  --set-phase research --set-status done \
  --event "research complete: dispatched <dims>; skipped <dims>; <n> questions"
```

Report the outcome, link RESEARCH.md, and list each evidence file with its single
most decision-relevant finding, one line each. Do not synthesize; decide owns that.
Then stop: tell the user to run `/clear` and then `/gsd-product` to continue with a
fresh context (progress is saved on disk).

## Rules

- Evidence, not opinion: every claim needs a source actually opened and a tie-back
  to this initiative.
- Record conflicting sources side by side; do not resolve them here.
- Preserve dead ends and explicit `no reliable source found` answers.
- Respect INTENT.md vetoes. Do not research a vetoed option.
