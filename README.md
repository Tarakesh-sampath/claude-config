# claude-config

Backup of Claude Code user config from the server: `CLAUDE.md` (global instructions, from `~/.claude/CLAUDE.md`) `skills/` (from `~/.claude/skills/`, without `synced/`), and `memory/<project>/` (from `~/.claude/projects/<project>/memory/`).

Restore: `cp CLAUDE.md ~/.claude/ && rsync -a skills/ ~/.claude/skills/`

Restore memory: `for d in memory/*/; do p=$(basename $d); mkdir -p ~/.claude/projects/$p/memory; rsync -a $d ~/.claude/projects/$p/memory/; done`
