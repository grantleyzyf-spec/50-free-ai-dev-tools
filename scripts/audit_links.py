#!/usr/bin/env python3
"""Run real200 v0.5.4+ across all 50 URLs in data/tools.json and generate audit.md + data/audit_summary.json."""
from __future__ import annotations

import concurrent.futures
import datetime as dt
import json
import sys
import urllib.parse
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TOOLS_PATH = ROOT / "data" / "tools.json"
SUMMARY_PATH = ROOT / "data" / "audit_summary.json"
AUDIT_MD = ROOT / "audit.md"

try:
    from real200.checker import audit_url
    from real200 import __version__ as REAL200_VER
except ImportError:
    local_r200 = Path("/Users/a627692/Desktop/makeplum相关资料/real200")
    if local_r200.exists():
        sys.path.insert(0, str(local_r200))
        from real200.checker import audit_url  # type: ignore
        from real200 import __version__ as REAL200_VER  # type: ignore
    else:
        raise


def classify(item: dict) -> dict:
    url = item["url"]
    rep = audit_url(url, timeout=10.0, check_downloads=False, check_en_duplicate=False)
    status = int(rep.get("http_status", 0))
    codes = [f.get("code", "") for f in rep.get("findings", [])]
    if status == 200 and "WAF_CHALLENGE_AS_200" in codes:
        state = "bot-wall"
    elif status in (401, 403, 429, 202):
        state = "bot-wall"
    elif status == 200 and "GHOST_200_EMPTY_SHELL" in codes:
        state = "spa-200"
    elif status == 200:
        state = "ok"
    else:
        state = "check"
    return {
        "n": item["n"],
        "name": item["name"],
        "url": url,
        "final_url": rep.get("final_url", url),
        "http_status": status,
        "state": state,
        "words": rep.get("word_count", 0),
        "title": (rep.get("title") or "")[:70],
        "codes": [c for c in codes if c not in ("SLOW_TTFB", "MODERATE_TTFB")],
    }


def main() -> None:
    tools = json.loads(TOOLS_PATH.read_text(encoding="utf-8"))
    with concurrent.futures.ThreadPoolExecutor(max_workers=10) as ex:
        rows = list(ex.map(classify, tools))
    rows.sort(key=lambda r: r["n"])

    today = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%d")
    counts = {
        "ok": sum(1 for r in rows if r["state"] == "ok"),
        "spa-200": sum(1 for r in rows if r["state"] == "spa-200"),
        "bot-wall": sum(1 for r in rows if r["state"] == "bot-wall"),
        "check": sum(1 for r in rows if r["state"] == "check"),
    }
    summary = {
        "checked_at": today,
        "real200_version": REAL200_VER,
        "total": len(rows),
        "counts": counts,
        "rows": rows,
    }
    SUMMARY_PATH.write_text(json.dumps(summary, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    lines = [
        "# Automated Link & HTTP-200 Truth Audit",
        "",
        f"Last run: **{today}** across all **{len(rows)}** URLs using [`real200`](https://github.com/grantleyzyf-spec/real200) `v{REAL200_VER}`.",
        "",
        "| Bucket | Count | Meaning |",
        "|---|--:|---|",
        f"| `ok` | {counts['ok']} | Returns HTTP 200 with readable server-rendered HTML |",
        f"| `spa-200` | {counts['spa-200']} | Returns HTTP 200 client-side JS app shell (<30 raw HTML words; works in browsers) |",
        f"| `bot-wall` | {counts['bot-wall']} | Behind Cloudflare/WAF anti-bot challenge (403/429/202 or 200 challenge interstitial) |",
        f"| `check` | {counts['check']} | Timeout, TLS quirk, or non-200 status needing manual spot-check |",
        "",
        "## Full Results",
        "",
        "| # | Tool | HTTP | Bucket | Notes |",
        "|--:|---|--:|---|---|",
    ]
    for r in rows:
        host = urllib.parse.urlparse(r["url"]).netloc
        note = r["title"].replace("|", "/") if r["title"] else (", ".join(r["codes"][:3]) or host)
        lines.append(f"| {r['n']} | [{r['name']}]({r['url']}) | {r['http_status']} | `{r['state']}` | {note} |")

    AUDIT_MD.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"AUDIT_DONE total={len(rows)} counts={counts}")


if __name__ == "__main__":
    main()
