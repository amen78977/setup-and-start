# Project memory pack (CLAUDE.md / AGENTS.md)

These files load in every session, so each line must earn its place. Keep only what
an agent would get wrong without it: non-obvious commands, required tools, real traps.

- Leave out codebase overviews, generic advice and anything readable from the code.
- Cleanup: list stale, duplicate, conflicting or obvious lines, then delete after the user agrees.
- Recurring mistake: add one line, `When <situation>: do <fix>, because <reason>`. Skip one-off errors.
- Claude Code and Codex together: keep shared rules in `AGENTS.md`; make `CLAUDE.md`
  import it with `@AGENTS.md` plus Claude-only lines. If both exist, show the merge first.
- Re-check the file when the model changes; old workarounds may no longer be needed.
