---
name: gsd-product-research
description: Dispatch parallel researchers for market, customers, competitors, internal context, and feasibility, and gate their cited evidence. Use when the user invokes /gsd-product-research or the /gsd-product router routes to this phase.
---

# gsdProduct — research

Read `~/.claude/skills/gsd-product/phases/RESEARCH.md` and follow it fully in this
conversation. Read `~/.claude/skills/gsd-product/references/conventions.md`
first. The project root is the current working directory unless the user names
another folder. If `.product/STATE.md` is missing or the phase is not legal,
run `python3 -B ~/.claude/skills/gsd-product/scripts/product_state.py status --repo <root>`
and follow the router (`/gsd-product`) instead of improvising.
