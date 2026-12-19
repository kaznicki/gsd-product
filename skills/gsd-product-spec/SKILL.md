---
name: gsd-product-spec
description: Write and approve a PRD with traceable requirements, acceptance criteria, and metrics from approved intent and decisions. Use when the user invokes /gsd-product-spec or the /gsd-product router routes to this phase.
---

# gsdProduct — spec

Read `~/.claude/skills/gsd-product/phases/SPEC.md` and follow it fully in this
conversation. Read `~/.claude/skills/gsd-product/references/conventions.md`
first. The project root is the current working directory unless the user names
another folder. If `.product/STATE.md` is missing or the phase is not legal,
run `python3 -B ~/.claude/skills/gsd-product/scripts/product_state.py status --repo <root>`
and follow the router (`/gsd-product`) instead of improvising.
