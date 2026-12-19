# Comms sidecar

Turn approved gsdProduct artifacts into audience-ready writing. This is a sidecar:
it never changes phase state and never advances a gate. Read
`~/.claude/skills/gsd-product/references/conventions.md` first. `<S>` means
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
2. Choose the shape from `<S>/templates/update.md`, adapted to the type. Lead with
   the point: status, decision, or ask in the first sentence. Give context only
   as the audience needs it. Engineering gets scope, acceptance, and open
   questions; execs get the outcome, the bet, the risk, and the ask; sales and CS
   get what changes for customers and what to say; the board gets progress against
   the success criteria and the decisions it must make.
3. Every number, date, and claim traces to an artifact. Cite the source artifact
   in the `Source artifacts` line. If the user asks for something the artifacts do
   not support (current status, a launch date, a revenue figure), ask for it and
   mark it as user-supplied; do not invent it.
4. Save to `.product/comms/<YYYY-MM-DD>-<type>-<audience>.md`. Present **Outcome**
   (the headline and ask), **Review** (the link), and **Next** (send as is, adjust
   tone or length, or publish as a shared page).
5. Revise on request; keep the file current. Sending, posting, or emailing is the
   user's action: never send to Slack, email, or a doc without being asked, and
   confirm the exact recipient and content first.
6. For a PRD review packet, add a short reviewer guide: what decisions you need,
   what to challenge, and by when.

## Rules

- Headline first. No buried lede.
- Never contradict an approved artifact. If the writing exposes a gap in one,
  tell the user and suggest `--reopen` rather than papering over it.
- Plain words, short sentences, no filler. Match the length to the audience.
