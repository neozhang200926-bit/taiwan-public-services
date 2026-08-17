#!/bin/bash
# Fetches the Taipei Water outage API and writes a cached copy for fallback use.
# Fails safe: only overwrites the cache file if the fetch succeeded and returned valid JSON.
set -euo pipefail

SRC_URL="https://webs.water.gov.taipei/apps/outage.asmx/outageOpenData"
CACHE_DIR="/var/www/taiwan-public-services/data"
CACHE_FILE="$CACHE_DIR/utilities-cache.json"
TMP_FILE="$(mktemp)"

trap 'rm -f "$TMP_FILE"' EXIT

if curl -fsS --max-time 15 "$SRC_URL" -o "$TMP_FILE" && python3 -c "import json,sys; json.load(open('$TMP_FILE'))" 2>/dev/null; then
  mv "$TMP_FILE" "$CACHE_FILE"
  echo "$(date -u +%Y-%m-%dT%H:%M:%SZ) OK: cache refreshed" >> "$CACHE_DIR/refresh.log"
else
  echo "$(date -u +%Y-%m-%dT%H:%M:%SZ) FAILED: kept last-known-good cache" >> "$CACHE_DIR/refresh.log"
fi
