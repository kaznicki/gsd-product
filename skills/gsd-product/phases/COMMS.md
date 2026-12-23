# Comms sidecar

Turn approved gsdProduct artifacts into audience-ready writing. This is a sidecar:
it never changes phase state and never advances a gate. Read
`~/.claude/skills/gsd-product/references/conventions.md` first (skip if
already read in this conversation). `<S>` means
`~/.claude/skills/gsd-product`; `<root>` is the project root.

## Entry

Run `status`. Legal whenever `frame` is done (INTENT.md approved) or later. If
nothing is approved yet, say so and offer `/gsd-product-frame` instead. Drafts
may use only approved artifacts: INTENT.md, SYNTHESIS.md (when decide is done),
PRD.md (when approved), ROADMAP.md (when approved). Never describe unapproved
work as decided.

## Process

1. Ask, in one round: **audience** (exec, board, peer product, engineering, design,
   sales/CS, customers), **type** (initiative update, decision memo, exec summary,
   PRD review packet, kickoff brief, launch brief, one-pager, FAQ), and **the ask**
   (the decision or action wanted, or "FYI"). Offer a recommendation based on the
   current phase. Skip anything the user already said.
2. Choose the shape from `<S>/templates/update.md`, adapted to the type. Drop any
   section with nothing to say. Engineering gets scope, acceptance, and open
   questions; execs get the outcome, the bet, the risk, and the ask; sales and CS
   get what changes for customers and what to say; the board gets progress against
   the success criteria and the decisions it must make.
3. Every number, date, and claim traces to an artifact. List the artifacts used
   only in the closing `Sources` comment, never in the text. If the user asks for something the artifacts do
   not support (current status, a launch date, a revenue figure), ask for it and
   mark it as user-supplied; do not invent it.
4. Save to `.product/comms/<YYYY-MM-DD>-<type>-<audience>.md`. Present **Outcome**
   (one sentence), **Review** (the link), and **Next** (one question: any changes?).
   Do not repeat the update's content in chat.
5. Revise on request; keep the file current. Sending, posting, or emailing is the
   user's action: never send to Slack, email, or a doc without being asked, and
   confirm the exact recipient and content first.
6. For a PRD review packet, add a short reviewer guide: what decisions you need,
   what to challenge, and by when.

## Rules

- Write for a busy person who has never seen the pipeline: a calm, businesslike
  memo, point first.
- Exec and board updates fit in 250 words; other audiences in 400, unless the
  user asks for more or the type needs it (PRD review packet, FAQ).
- Full sentences in the summary and context. Bullets only for parallel items.
- No internal terms or IDs (SC1, R1, E1, M1, gate, lane, phase, artifact,
  `[NEEDS-USER]`). Say what they stand for.
- No emoji, hype, hedging stacks, bold scattered through text, or restating a
  point already made.
- Never contradict an approved artifact. If the writing exposes a gap in one,
  tell the user and suggest `--reopen` rather than papering over it.
