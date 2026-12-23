# gsdProduct

Product-management pipeline for Claude Code: frame → research → decide → spec (PRD) → roadmap, plus audience comms.
Borrowed from the original gsd-path, with much respect, admiration, and full attribution. 

## Install
- Windows: `powershell -ExecutionPolicy Bypass -File install.ps1`
- macOS/Linux: `sh install.sh`

Or copy every folder in `skills/` into `~/.claude/skills/` by hand. Requires Python 3.9+ (stdlib only) as `python3` or `python`; the skills use whichever exists. Restart Claude Code afterward.

## Use
In the folder for one initiative, run `/gsd-product` (or `/gsd-product status`). Work is stored in `.product/`. Phases: `/gsd-product-frame|research|decide|spec|roadmap|comms`.
Research is light by default (up to three researchers, capped searches); ask for `deep` research on big bets.

## Privacy
Nothing here phones home. Research uses your Claude session's web search; internal sources come only from what you supply or connect.
Uninstall: delete the `gsd-product*` folders from `~/.claude/skills/`.
