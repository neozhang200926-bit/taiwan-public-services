# 12 — Ops follow-ups: content-status write-back path + SG-E2 uptime monitoring

**What to build:** Close the two loose ends flagged after tickets 08–11: (A) the content-`status` drift loophole found in ticket 09 (checker/review flip the deployed copy; the repo copy goes stale and a redeploy could bypass the review gate), and (B) the "optional" Uptime Kuma monitor for sg-e2.3kms.uk noted in DASHBOARD 2026-12-26.

**Blocked by:** 09, 11

**Status:** done (2026-12-27)

## A. Content-status write-back path

Rule adopted (documented in both script headers):

| field group | canonical | direction |
|---|---|---|
| title / body / source_url / last_updated / category / region / pair_id | **repo** | repo → server on deploy |
| `status:` | **server runtime copy** (checker + human review write it) | server → repo after review/flip |

- `ops/deploy.sh` — repo → server in one tar, but the server's current `status:` line is preserved for every content file (a deploy can never silently republish a `pending` item). Tested end-to-end.
- `ops/sync-status-from-server.sh` — pulls server `status:` lines into repo copies, auto-commits on change. Run after any review session or checker flip.

**Incident during first test run (found + fixed + documented so it cannot recur):** the first `deploy.sh` tarred the staging dir as a `.` member; `mktemp -d`'s 0700 mode was therefore applied to the live site dir → nginx (www-data) 403/404 for ~1 minute. Server restored (`chmod 755` dirs / `644` files, removed macOS AppleDouble `._*` files); `deploy.sh` fixed: explicit tar members (never `.`), `COPYFILE_DISABLE=1`, staged dirs 755 / files 644 before tarring. Re-run verified: 4×200, site dir 755, zero `._*` files, 4×`approved` preserved through the merge.

## B. Uptime monitoring for sg-e2.3kms.uk

Monitor created via Kuma's socket API (no browser/UI login needed):

- name `sg-e2.3kms.uk - HTTPS`, id 108, type http, GET `https://sg-e2.3kms.uk/`, interval 120s, maxretries 3, timeout 30s, accepted 200-299, notifications: none (dashboard-only).
- Admin credentials fetched from the Credential Broker at runtime inside the script (`Uptime Kuma admin` entry); never printed, never stored.

Kuma 1.x quirks discovered (know these before touching this instance):

1. **`add` / `editMonitor` socket handlers throw AFTER storing the row**: `Unexpected number in JSON at position 4`. Reproduced precisely: some post-store serialization path JSON.parses the `created_date` datetime string (`JSON.parse("2026-12-26 16:49:13")` yields exactly that message). Consequence: the row IS stored, but `sendMonitorList`/`startMonitor` are skipped → a freshly added monitor stays unstarted until a container restart. Workaround used: store via socket, then `docker restart uptime-kuma` (startup loads + starts all monitors from DB).
2. **The live DB is `/app/data/kuma.db`** (volume mount `uptime-kuma-stack_uptime-kuma-data`). `/app/db/kuma.db` inside the image is a stale empty decoy (old 13-column schema, zero rows) — probing it gives misleading answers.
3. Driver inside the container is `@louislam/sqlite3` (async), not better-sqlite3.

**Vantage-point caveat (measured 2026-12-27):** the checking host — HP ProDesk 值守机 hpprodeskbylhermes (TS 100.67.156.84) — has an intermittently failing public path to SG-E2: node https from that host gave 2/4 attempts timeout/ECONNRESET then 200 in 2.2–7.3s; the Minhang Mac reaches the same site in 0.3s. With a ~50%-failure vantage no retry setting is noise-free; the chosen config (120s / 3 retries = 4 attempts per check) absorbs transient failures into PENDING/retry and still catches real outages (a real outage fails 100% of attempts). If the flap becomes unacceptable: repoint this monitor at the tailnet path, drop it, or give Kuma a better vantage point.

Verified: monitor present in `/metrics` (`monitor_status` / `monitor_response_time` with `monitor_name="sg-e2.3kms.uk - HTTPS"`), checks running after restart; status cycles UP/PENDING as the link dictates.

## Comments

- 2026-12-27: Both scripts committed and tested; monitor live. Kuma add/edit bug + decoy-DB trap documented above so the next AI doesn't rediscover them the hard way.