# claude-config

Backup of Claude Code user config from the server: `CLAUDE.md` (global instructions, from `~/.claude/CLAUDE.md`) and `skills/` (from `~/.claude/skills/`, without `synced/`).

Restore: `cp CLAUDE.md ~/.claude/ && rsync -a skills/ ~/.claude/skills/`
