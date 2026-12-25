# FeedBreaker Radar — Mindcase Break the Feed

> Current state (2026-12-25): API key `feedbreaker` created, live Reddit batch done (30 rows, $0.15, balance $19.83), demo hosted at https://raychanaa44.github.io/feedbreaker-radar/ (live-data snapshot, not real-time). Older sections below are history where superseded.

- Contest: Mindcase Break the Feed, submit 2026-12-26 ~ 2027-01-17 23:59 PT;
  top-10 by real users share $5,000; tool must use Mindcase APIs;
  X post tagging @mindcase_ai (public post = yellow-zone approval).
- Credits: $20 already landed 2026-12-23 (console.mindcase.co,
  wearsyourlove@vip.qq.com, $0 used at read-back). No API key created yet.
- Prototype (2026-12-24): `feed_radar.py` ranks posts by engagement
  velocity (likes + 3×comments + 5×shares, log-age damped);
  `test_feed_radar.py` 5/5 PASS; sample mode is labelled, never live.
- Live path (not yet run): create API key in console Developer > API Keys,
  set MINDCASE_API_KEY, `pip install mindcase`, verify SDK class name
  (PyPI 0.2 shows MindcaseClient, 0.3 snippet shows Mind — confirm at
  install), then `--status` to read credits/agents before any paid run.
  Paid agent runs stay opt-in with a row cap; do not burn the $20 blind.
- Remaining: key creation (account action, next AI round with existing
  console session), one real agent run + velocity report, hosting link,
  X post + submission (yellow), 3-4 heterogeneous reviews before submit.

## Update 2026-12-24 (console read-back, supersedes $20 line above)
- Balance is ₹2,000 (not $20), never expires; API key `feedbreaker`
  created in console (2/5 keys; value stays in console, not recorded).
- Real run done: X search ×2 returned 0 rows, charged ₹0.60;
  Reddit Posts returned 3 rows, charged ₹1.55; balance ₹1,997.85.
- Data source decided: Reddit endpoint (₹0.50/row + ₹0.05/call).
  Next: pull a capped Reddit batch (≤50 rows ≈ ₹25) into
  feed_radar ranking, host demo, X post + submit in window
  2026-12-26~2027-01-17 PT (yellow-zone for public post/submit).

## Update 2026-12-25 11:45 CST (live batch)
- Console session reused; Billing read-back in USD: $19.98 -> $19.83
  ($0.02 -> $0.17 used). Earlier ₹2,000/₹1,997.85 reading was the same
  balance in another display currency ($0.005/row = ₹0.50/row).
- Reddit Posts run COMPLETED, 30 records, cost $0.15, 15s:
  r/indiehackers, keyword "AI tools", Hot, max 30.
  Run: https://console.mindcase.co/runs/98336fa7-ee22-4aef-8d66-b643073e1be5
- Ranked batch saved: live-batch-2026-12-25.json (engagement =
  upvotes + 3*comments; age not returned, shares n/a — labelled).
  Top: "first tool in April, 1,000 users $5K+" eng 773.
- Tests 5/5 PASS. Remaining: hosting link, X post tagging
  @mindcase_ai + submit in window 2026-12-26~2027-01-17 PT
  (yellow-zone), 3-4 heterogeneous reviews before submit.

## Update 2026-12-25 12:4x CST (demo live)
- demo.html regenerated from live-batch-2026-12-25.json (30 posts,
  Mode: live, top engagement 773); sample page retired. Tests 5/5 PASS.
- Remaining yellow-zone: hosting link, X post tagging @mindcase_ai,
  formal submission in window 2026-12-26~2027-01-17 PT, 3-4 lens review.
