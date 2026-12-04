#!/bin/bash
# Weekly disk/cache/permissions report for this box. Read-only: prints findings,
# fixes nothing. No sudo needed (user is in the models-access group).

echo "=== Disk usage ==="
df -h / /data 2>/dev/null | grep -v ^Filesystem
for fs in / /data; do
  pct=$(df --output=pcent "$fs" 2>/dev/null | tail -1 | tr -dc 0-9)
  [ -n "$pct" ] && [ "$pct" -ge 90 ] && echo "WARNING: $fs at ${pct}%"
done

echo; echo "=== Shared caches (/data/models) ==="
du -sh /data/models/.hf-cache /data/models/.uv-cache 2>/dev/null
echo "-- largest model snapshots --"
du -sh /data/models/.hf-cache/hub/models--* 2>/dev/null | sort -rh | head -8

echo; echo "=== User-local caches (should stay small; HF_HOME belongs on /data/models) ==="
du -sh ~/.cache/huggingface ~/.cache/uv ~/.cache/pip 2>/dev/null

echo; echo "=== models-access group perms on shared caches ==="
for d in /data/models/.hf-cache /data/models/.uv-cache; do
  [ -d "$d" ] || continue
  stat -c '%A %G %n' "$d"
  # files not group-writable or wrong group => collaborators will hit perm errors
  bad=$(find "$d" \( ! -group models-access -o ! -perm -g+rw \) 2>/dev/null | head -5)
  n=$(find "$d" \( ! -group models-access -o ! -perm -g+rw \) 2>/dev/null | wc -l)
  if [ "$n" -gt 0 ]; then
    echo "WARNING: $n entries in $d not group-rw/models-access; first few:"
    echo "$bad"
    echo "fix: chgrp -R models-access '$d' && chmod -R g+rwX '$d'  (only files you own)"
  fi
done

echo; echo "=== Biggest space users under /data/tarakesh ==="
du -sh /data/tarakesh/*/ 2>/dev/null | sort -rh | head -10
echo "-- stray venvs/caches inside projects --"
du -sh /data/tarakesh/*/.venv 2>/dev/null | sort -rh | head -5

echo; echo "=== Docker disk ==="
docker system df 2>/dev/null || echo "(docker unavailable)"
