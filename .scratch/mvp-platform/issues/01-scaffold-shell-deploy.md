# 01 — Scaffold project + navigation shell, deployed offshore

**What to build:** A minimal, publicly reachable website deployed to an offshore host (Vercel/Cloudflare Pages-class), consisting only of a shared navigation shell and placeholder pages for the two future modules (utilities dashboard, legal content site). This proves the deployment pipeline works end to end before any real feature is built.

**Blocked by:** None — can start immediately

**Status:** done

- [x] Repo scaffolded with a build/deploy pipeline targeting an offshore host
- [x] Shared navigation shell renders with links/placeholders for "Utilities" and "Legal & Cross-Strait" sections
- [x] Site is reachable at a public URL
- [x] No mainland China hosting/ICP filing work is attempted (out of scope per spec)

## Comments

- 2026-08-07: Deployed to Vercel first (`taiwan-public-services.vercel.app`). Confirmed unreliable from both the agent's environment and the user's own network (intermittent `ERR_TIMED_OUT` on TLS handshake, reproduced independently by both sides) — not fit for a public-facing MVP.
- 2026-08-07: Redeployed to self-hosted nginx on Oracle Singapore E2 (`neo-e2-sg-free`, `161.118.218.118`), user's own VPS (see `AI/projects/servers/README.md` #8). Had to open two firewall layers that defaulted to SSH-only: local iptables (added ACCEPT for tcp/80, tcp/443) and the OCI VCN security list (added ingress rules for tcp/80, tcp/443). Verified reachable via curl and an independent browser render — all three pages (`/`, `/utilities/`, `/legal/`) return 200.
- Live at: http://161.118.218.118/
