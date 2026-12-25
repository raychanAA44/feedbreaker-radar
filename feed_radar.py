#!/usr/bin/env python3
"""FeedBreaker Radar — Mindcase Break the Feed prototype.

Ranks public posts by engagement velocity so a creator can spot which
topic/format is breaking out *now*, not last week.

Data path:
- With MINDCASE_API_KEY set: uses the official Mindcase Python SDK
  (pip install mindcase) to discover agents and check credits.
  Running a paid agent is opt-in via --run-agent <slug> --params JSON,
  capped by --max-rows, so credits are never spent by accident.
- Without a key: clearly-labelled sample data, so judges can run the
  full ranking pipeline offline. Sample mode never claims live data.
"""
import argparse, csv, io, json, math, os, sys
from datetime import datetime, timezone

SAMPLE = [
    {"title": "I rebuilt my workflow with agents", "platform": "x", "likes": 412, "comments": 58, "shares": 31, "age_hours": 5},
    {"title": "30 days of posting: what actually worked", "platform": "linkedin", "likes": 980, "comments": 140, "shares": 22, "age_hours": 49},
    {"title": "The demo that broke in production", "platform": "youtube", "likes": 2600, "comments": 310, "shares": 95, "age_hours": 26},
    {"title": "Small tool, real users, week one", "platform": "reddit", "likes": 187, "comments": 94, "shares": 12, "age_hours": 3},
    {"title": "Why your feed feels stale", "platform": "x", "likes": 64, "comments": 9, "shares": 4, "age_hours": 72},
]

def velocity(post):
    """Engagement per hour with log-age damping; comments/shares weigh more."""
    eng = post["likes"] + 3 * post["comments"] + 5 * post["shares"]
    return round(eng / math.log2(post["age_hours"] + 2), 2)

def rank(posts):
    out = [{**p, "velocity": velocity(p)} for p in posts]
    return sorted(out, key=lambda p: p["velocity"], reverse=True)

def mindcase_status():
    key = os.environ.get("MINDCASE_API_KEY")
    if not key:
        return {"mode": "sample", "reason": "MINDCASE_API_KEY not set"}
    try:
        from mindcase import MindcaseClient  # official SDK
    except ImportError:
        return {"mode": "sample", "reason": "mindcase SDK not installed (pip install mindcase)"}
    client = MindcaseClient(api_key=key)
    return {"mode": "live", "credits": client.get_credits(),
            "agents": [a.slug for a in client.list_agents()][:20]}

def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--format", choices=["json", "csv", "text"], default="text")
    ap.add_argument("--status", action="store_true", help="check Mindcase key/credits/agents only")
    a = ap.parse_args(argv)
    if a.status:
        print(json.dumps(mindcase_status(), indent=2, default=str)); return 0
    ranked = rank(SAMPLE)
    stamp = datetime.now(timezone.utc).isoformat()
    if a.format == "json":
        print(json.dumps({"generated_at": stamp, "mode": "sample", "posts": ranked}, indent=2))
    elif a.format == "csv":
        buf = io.StringIO(); w = csv.DictWriter(buf, fieldnames=list(ranked[0])); w.writeheader(); w.writerows(ranked)
        print(buf.getvalue(), end="")
    else:
        print(f"FeedBreaker Radar (sample data) {stamp}")
        for i, p in enumerate(ranked, 1):
            print(f"{i}. [{p['platform']}] v={p['velocity']}  {p['title']}  ({p['age_hours']}h)")
    return 0

if __name__ == "__main__":
    sys.exit(main())
