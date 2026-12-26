#!/bin/bash
# Pull the server's runtime `status:` fields for content/legal/*.md back into the repo
# copies, then commit if anything changed.
#
# Why: the source-checker (cron on SG-E2) and human review both flip `status:` on the
# DEPLOYED copy under /var/www/...; the repo copy otherwise drifts (happened 2026-12-27:
# repo said approved while the server said pending after a real source change).
# Run this after any review session or checker flip; deploy.sh preserves server status
# in the other direction.
#
# Usage: bash ops/sync-status-from-server.sh
set -euo pipefail

REPO="$(cd "$(dirname "$0")/.." && pwd)"
HOST="ubuntu@161.118.218.118"
KEY="$HOME/.ssh/id_ed25519"
SSH="ssh -o BatchMode=yes -i $KEY"
REMOTE="/var/www/taiwan-public-services/content/legal"

cd "$REPO"
changed=0
for f in site/content/legal/*.md; do
  b="$(basename "$f")"
  remote_status="$($SSH "$HOST" "grep -m1 '^status:' '$REMOTE/$b' 2>/dev/null" || true)"
  [ -z "$remote_status" ] && { echo "WARN: no status line on server for $b (skipped)"; continue; }
  local_status="$(grep -m1 '^status:' "$f" || true)"
  if [ "$remote_status" != "$local_status" ]; then
    echo "sync: $b  repo[$local_status] -> server[$remote_status]"
    sed "s|^status:.*|$remote_status|" "$f" > "$f.merged" && mv "$f.merged" "$f"
    changed=1
  fi
done

if [ "$changed" = "1" ]; then
  git add site/content/legal/
  git commit -m "sync content status from server (review/checker write-back)"
  echo "committed."
else
  echo "repo already matches server statuses; nothing to commit."
fi