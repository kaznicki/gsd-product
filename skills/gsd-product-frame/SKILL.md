---
name: gsd-product-frame
description: Frame a product idea or problem into an approved INTENT.md: optional ideation, interview, success metrics, edge and guardrail rulings. Use when the user invokes /gsd-product-frame or the /gsd-product router routes to this phase.
---

# gsdProduct — frame

Read `~/.claude/skills/gsd-product/phases/FRAME.md` and follow it fully in this
conversation. Read `~/.claude/skills/gsd-product/references/conventions.md`
first. The project root is the current working directory unless the user names
another folder. If `.product/STATE.md` is missing or the phase is not legal,
run `python3 -B ~/.claude/skills/gsd-product/scripts/product_state.py status --repo <root>`
and follow the router (`/gsd-product`) instead of improvising.
