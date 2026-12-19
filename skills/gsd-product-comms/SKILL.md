---
name: gsd-product-comms
description: Draft audience-tailored stakeholder updates, decision memos, exec summaries, and PRD review packets from approved gsdProduct artifacts. Use when the user invokes /gsd-product-comms or the /gsd-product router routes to this phase.
---

# gsdProduct — comms

Read `~/.claude/skills/gsd-product/phases/COMMS.md` and follow it fully in this
conversation. Read `~/.claude/skills/gsd-product/references/conventions.md`
first. The project root is the current working directory unless the user names
another folder. If `.product/STATE.md` is missing or the phase is not legal,
run `python3 -B ~/.claude/skills/gsd-product/scripts/product_state.py status --repo <root>`
and follow the router (`/gsd-product`) instead of improvising.
