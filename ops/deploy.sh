#!/bin/bash
# Deploy site/ to Oracle SG-E2 (neo-e2-sg-free, 161.118.218.118).
#
# Status-field merge rule (see .scratch/mvp-platform/issues/12-ops-followups.md):
#   - All content fields (title/body/source_url/last_updated/category/region/pair_id):
#     repo is canonical, pushed to the server.
#   - The `status:` field: the SERVER copy is canonical at runtime (the source-checker
#     flips approved->pending there on real source changes, and human review flips
#     pending->approved there too). A deploy must NEVER silently overwrite a server
#     `status: pending` with a stale repo `status: approved` — that would bypass the
#     review gate (this exact drift happened once, found 2026-12-27 ticket 09).
#     So this script keeps the server's current status line for every content file.
#   - After human review or a checker flip, run sync-status-from-server.sh to bring
#     the repo copy back in line.
#
# Usage: bash ops/deploy.sh   (run from anywhere; resolves repo root from script path)
set -euo pipefail

REPO="$(cd "$(dirname "$0")/.." && pwd)"
HOST="ubuntu@161.118.218.118"
KEY="$HOME/.ssh/id_ed25519"
SSH="ssh -o BatchMode=yes -i $KEY"
REMOTE="/var/www/taiwan-public-services"

STAGE="$(mktemp -d)"
trap 'rm -rf "$STAGE"' EXIT
cp -R "$REPO/site/." "$STAGE/"

# Merge server status into the staged content copies.
for f in "$STAGE"/content/legal/*.md; do
  b="$(basename "$f")"
  remote_status="$($SSH "$HOST" "grep -m1 '^status:' '$REMOTE/content/legal/$b' 2>/dev/null" || true)"
  if [ -n "$remote_status" ]; then
    if grep -qm1 '^status:' "$f"; then
      sed "s|^status:.*|$remote_status|" "$f" > "$f.merged" && mv "$f.merged" "$f"
    else
      echo "WARN: $b has no status line in repo; appending server status" >&2
      printf '%s\n' "$remote_status" >> "$f"
    fi
  fi
done

# Normalize staged perms (mktemp -d is 0700; Google Drive xattrs spawn AppleDouble
# ._* files on macOS). Tar only explicit members — never "." — so the staging dir's
# mode is never applied to the server's site directory (2026-12-27 incident: a "."
# member carrying mktemp's 0700 chmod'd the live site to 700 and nginx 403'd).
find "$STAGE" -type d -exec chmod 755 {} +
find "$STAGE" -type f -exec chmod 644 {} +
COPYFILE_DISABLE=1 tar czf - -C "$STAGE" index.html utilities legal assets content |
  $SSH "$HOST" "tar xzf - -C '$REMOTE'"

echo "deployed. verify:"
for p in / /utilities/ /legal/ /legal/review.html; do
  printf "  %s -> " "$p"
  curl -sS -o /dev/null -w "%{http_code}\n" --max-time 10 "https://sg-e2.3kms.uk$p"
done