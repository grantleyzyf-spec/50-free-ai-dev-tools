#!/usr/bin/env python3
"""Single-source deterministic builder for 50-free-ai-dev-tools.

Reads data/categories.json, data/tools.json, and optional data/audit_summary.json,
then generates:
  - README.md
  - docs/index.html   (searchable interactive directory)
  - docs/404.html     (explicit 404 page to disable Cloudflare Pages SPA 200 fallback)
  - docs/robots.txt   (valid text/plain crawler policy)
"""
from __future__ import annotations

import html
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CATS_PATH = ROOT / "data" / "categories.json"
TOOLS_PATH = ROOT / "data" / "tools.json"
AUDIT_PATH = ROOT / "data" / "audit_summary.json"
README_PATH = ROOT / "README.md"
DOCS_DIR = ROOT / "docs"


def cost_badge(item: dict) -> str:
    parts = ["Free" if item["cost"] == "free" else "Free tier"]
    if item.get("oss"):
        parts.append("OSS")
    if item.get("no_signup"):
        parts.append("No login")
    return " · ".join(parts)


def build_readme(cats: list[dict], tools: list[dict], audit: dict) -> str:
    checked_at = audit.get("checked_at", "2026-12-22")
    r200_ver = audit.get("real200_version", "0.5.4")
    free_cnt = sum(1 for t in tools if t["cost"] == "free")
    tier_cnt = sum(1 for t in tools if t["cost"] == "tier")
    oss_cnt = sum(1 for t in tools if t.get("oss"))
    nologin_cnt = sum(1 for t in tools if t.get("no_signup"))

    lines = [
        '<a id="top"></a>',
        "# 50 Free AI & Developer Tools (Every Catch Spelled Out)",
        "",
        "50 official `$0` AI APIs, coding agents, hosting tiers, site-audit tools, and developer credit packs — hard-capped at 50 entries so every link stays curated and verified.",
        "",
        f"![50 Tools](https://img.shields.io/badge/tools-{len(tools)}-1f4e43?style=flat-square) "
        f"![6 Categories](https://img.shields.io/badge/categories-{len(cats)}-d96b43?style=flat-square) "
        f"![Checked {checked_at}](https://img.shields.io/badge/real200_checked-{checked_at.replace('-', '--')}-2563eb?style=flat-square) "
        f"![MIT License](https://img.shields.io/badge/license-MIT-16a34a?style=flat-square)",
        "",
        "**[Live Quota Reset Radar (makeplum.com/free-ai)](https://makeplum.com/free-ai/)** · "
        "[Categories](#categories) · [Labels](#labels) · [Daily Audit (`real200`)](audit.md) · [Contribute](#contributing)",
        "",
        "---",
        "",
        '<a id="labels"></a>',
        "## Labels",
        "",
        "| Label | Meaning | Count |",
        "|---|---|--:|",
        f"| **Free** | Core workflow costs `$0` without an arbitrary trial cliff. | {free_cnt} |",
        f"| **Free tier** | Legitimate `$0` tier with explicit daily, monthly, or storage caps noted in the catch column. | {tier_cnt} |",
        f"| **OSS** | Open-source codebase you can audit, fork, or self-host. | {oss_cnt} |",
        f"| **No login** | Usable immediately in the browser or CLI without creating an account. | {nologin_cnt} |",
        "",
        '<a id="categories"></a>',
        "## Categories",
        "",
    ]

    by_cat: dict[str, list[dict]] = {c["id"]: [] for c in cats}
    for t in tools:
        by_cat[t["cat"]].append(t)

    for idx, c in enumerate(cats, 1):
        lines.append(f"{idx}. **[{c['title']}](#{c['id']})** ({len(by_cat[c['id']])} tools) — {c['blurb']}")
    lines.append("")

    for c in cats:
        items = by_cat[c["id"]]
        lines.append(f'<a id="{c["id"]}"></a>')
        lines.append(f"## {c['title']}")
        lines.append("")
        lines.append(f"*{c['blurb']}*")
        lines.append("")
        lines.append("| # | Tool | Honest Catch / Free Limit | Tags |")
        lines.append("|--:|---|---|---|")
        for t in items:
            catch_safe = t["catch"].replace("|", "/")
            lines.append(f"| {t['n']} | [**{t['name']}**]({t['url']}) | {catch_safe} | `{cost_badge(t)}` |")
        lines.append("")
        lines.append('<div align="right"><sub><a href="#top">↑ back to top</a></sub></div>')
        lines.append("")

    lines.extend([
        "---",
        "",
        "## Automated Daily Link & Ghost-200 Audit",
        "",
        f"Unlike hand-checked lists that drift stale, this repository runs [`real200`](https://github.com/grantleyzyf-spec/real200) (`v{r200_ver}`) daily via GitHub Actions to detect non-200 errors, HTTP 200 WAF interstitials, and raw HTML vs SPA shells. See the latest run in [audit.md](audit.md).",
        "",
        '<a id="contributing"></a>',
        "## Contributing",
        "",
        "Because this list is intentionally capped at **50 entries**, new suggestions should replace a weaker or deprecated entry rather than bloating the catalog:",
        "",
        "1. Edit `data/tools.json` and include an honest `catch` field naming the exact rate limit, signup wall, or restriction.",
        "2. Run `python3 scripts/build.py` to regenerate `README.md` and `docs/`.",
        "3. Open a pull request explaining why the new tool earns a slot.",
        "",
        "Maintained by [MakePlum](https://makeplum.com/free-ai/) · MIT Licensed.",
        "",
    ])
    return "\n".join(lines)


def build_docs(cats: list[dict], tools: list[dict], audit: dict) -> None:
    DOCS_DIR.mkdir(parents=True, exist_ok=True)
    checked_at = audit.get("checked_at", "2026-12-22")
    cat_map = {c["id"]: c["title"] for c in cats}

    cards_html = []
    for t in tools:
        q = f"{t['name']} {t['catch']} {cat_map.get(t['cat'], '')}".lower()
        tags = []
        tags.append(f'<span class="tag {"tag-free" if t["cost"] == "free" else "tag-tier"}">{"Free" if t["cost"] == "free" else "Free tier"}</span>')
        if t.get("oss"):
            tags.append('<span class="tag tag-oss">OSS</span>')
        if t.get("no_signup"):
            tags.append('<span class="tag tag-nologin">No login</span>')
        cards_html.append(
            f'<article class="card" data-cat="{html.escape(t["cat"])}" data-cost="{html.escape(t["cost"])}" '
            f'data-oss="{"1" if t.get("oss") else "0"}" data-nologin="{"1" if t.get("no_signup") else "0"}" '
            f'data-q="{html.escape(q)}">'
            f'<div class="card-top"><span class="num">#{t["n"]:02d}</span><div class="tags">{"".join(tags)}</div></div>'
            f'<h3><a href="{html.escape(t["url"])}" target="_blank" rel="noopener noreferrer">{html.escape(t["name"])}</a></h3>'
            f'<p>{html.escape(t["catch"])}</p>'
            f'<div class="cat-label">{html.escape(cat_map.get(t["cat"], ""))}</div>'
            f"</article>"
        )

    cat_pills = ['<button class="pill active" data-cat="all">All (50)</button>']
    for c in cats:
        cnt = sum(1 for t in tools if t["cat"] == c["id"])
        cat_pills.append(f'<button class="pill" data-cat="{html.escape(c["id"])}">{html.escape(c["title"])} ({cnt})</button>')

    index_html = f"""<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>50 Free AI &amp; Developer Tools — Every Catch Spelled Out</title>
  <meta name="description" content="50 hand-picked official free AI APIs, coding agents, hosting tiers, site audit utilities, and credit packs with honest limits and daily real200 checks.">
  <style>
    :root {{ --bg:#faf7f2; --card:#fff; --ink:#1c2320; --muted:#56625c; --brand:#1f4e43; --accent:#d96b43; --border:#e5ded2; }}
    * {{ box-sizing:border-box; }}
    body {{ margin:0; background:var(--bg); color:var(--ink); font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,sans-serif; line-height:1.55; }}
    .wrap {{ max-width:1120px; margin:0 auto; padding:28px 18px 64px; }}
    header {{ display:flex; flex-wrap:wrap; justify-content:space-between; align-items:flex-end; gap:16px; border-bottom:1px solid var(--border); padding-bottom:20px; margin-bottom:20px; }}
    h1 {{ font-family:Georgia,serif; font-size:clamp(26px,4vw,40px); margin:0 0 8px; line-height:1.15; }}
    .lead {{ margin:0; color:var(--muted); max-width:720px; }}
    .meta-links {{ display:flex; gap:10px; flex-wrap:wrap; }}
    .btn {{ display:inline-block; padding:9px 14px; border-radius:10px; font-weight:700; font-size:13.5px; text-decoration:none; border:1px solid var(--border); color:var(--ink); background:var(--card); }}
    .btn-primary {{ background:var(--brand); color:#fff; border-color:var(--brand); }}
    .controls {{ display:flex; flex-wrap:wrap; gap:10px; align-items:center; margin-bottom:14px; }}
    .search {{ flex:1 1 260px; padding:10px 14px; border-radius:10px; border:1.5px solid var(--border); font-size:14.5px; background:#fff; }}
    .toggle {{ padding:8px 12px; border-radius:999px; border:1px solid var(--border); background:#fff; cursor:pointer; font-size:13px; font-weight:600; }}
    .toggle.active {{ background:var(--accent); color:#fff; border-color:var(--accent); }}
    .pills {{ display:flex; flex-wrap:wrap; gap:8px; margin-bottom:20px; }}
    .pill {{ padding:7px 12px; border-radius:999px; border:1px solid var(--border); background:#fff; cursor:pointer; font-size:12.5px; font-weight:600; color:var(--ink); }}
    .pill.active {{ background:var(--brand); color:#fff; border-color:var(--brand); }}
    .grid {{ display:grid; grid-template-columns:repeat(auto-fill,minmax(310px,1fr)); gap:14px; }}
    .card {{ background:var(--card); border:1px solid var(--border); border-radius:14px; padding:16px; display:flex; flex-direction:column; gap:8px; }}
    .card.hidden {{ display:none; }}
    .card-top {{ display:flex; justify-content:space-between; align-items:center; gap:8px; }}
    .num {{ font-family:ui-monospace,Menlo,monospace; font-size:12px; color:var(--muted); }}
    .tags {{ display:flex; gap:5px; flex-wrap:wrap; }}
    .tag {{ font-size:11px; font-weight:700; padding:2px 7px; border-radius:999px; }}
    .tag-free {{ background:#e6f4ee; color:#14532d; }}
    .tag-tier {{ background:#fef3c7; color:#92400e; }}
    .tag-oss {{ background:#e0e7ff; color:#3730a3; }}
    .tag-nologin {{ background:#f3e8ff; color:#6b21a8; }}
    .card h3 {{ margin:0; font-size:16.5px; }}
    .card h3 a {{ color:var(--ink); text-decoration:none; }}
    .card h3 a:hover {{ color:var(--brand); text-decoration:underline; }}
    .card p {{ margin:0; font-size:13.5px; color:var(--muted); flex:1; }}
    .cat-label {{ font-size:11.5px; font-weight:600; color:var(--brand); padding-top:6px; border-top:1px dashed var(--border); }}
    footer {{ margin-top:36px; padding-top:18px; border-top:1px solid var(--border); font-size:13px; color:var(--muted); display:flex; justify-content:space-between; flex-wrap:wrap; gap:10px; }}
    footer a {{ color:var(--brand); }}
  </style>
</head>
<body>
  <div class="wrap">
    <header>
      <div>
        <h1>50 Free AI &amp; Developer Tools</h1>
        <p class="lead">Capped at 50 official $0 tools with every catch spelled out. Checked daily with <code>real200</code> (last run: {html.escape(checked_at)}).</p>
      </div>
      <div class="meta-links">
        <a class="btn btn-primary" href="https://makeplum.com/free-ai/">Live UTC Quota Radar &rarr;</a>
        <a class="btn" href="https://github.com/grantleyzyf-spec/50-free-ai-dev-tools">GitHub (MIT)</a>
      </div>
    </header>
    <div class="controls">
      <input id="q" class="search" type="search" placeholder="Search 50 tools or catches... (press /)" aria-label="Search tools">
      <button id="fNoLogin" class="toggle" type="button">No Login Only</button>
      <button id="fOss" class="toggle" type="button">Open Source Only</button>
      <span id="count" style="font-size:13px;color:var(--muted);font-weight:600;">50 shown</span>
    </div>
    <div class="pills" id="catPills">{"".join(cat_pills)}</div>
    <main class="grid" id="grid">{"".join(cards_html)}</main>
    <footer>
      <span>MIT Licensed &middot; Maintained by <a href="https://makeplum.com/free-ai/">MakePlum</a></span>
      <span>Audited daily by <a href="https://makeplum.com/real200/">real200</a></span>
    </footer>
  </div>
  <script>
    (function() {{
      var cat = "all", noLogin = false, oss = false;
      var qEl = document.getElementById("q");
      var cards = Array.prototype.slice.call(document.querySelectorAll(".card"));
      var countEl = document.getElementById("count");
      function apply() {{
        var term = (qEl.value || "").trim().toLowerCase();
        var shown = 0;
        cards.forEach(function(c) {{
          var ok = (cat === "all" || c.dataset.cat === cat)
            && (!noLogin || c.dataset.nologin === "1")
            && (!oss || c.dataset.oss === "1")
            && (!term || c.dataset.q.indexOf(term) !== -1);
          c.classList.toggle("hidden", !ok);
          if (ok) shown++;
        }});
        countEl.textContent = shown + " shown";
      }}
      qEl.addEventListener("input", apply);
      document.addEventListener("keydown", function(e) {{
        if (e.key === "/" && document.activeElement !== qEl) {{ e.preventDefault(); qEl.focus(); }}
      }});
      document.getElementById("fNoLogin").addEventListener("click", function() {{
        noLogin = !noLogin; this.classList.toggle("active", noLogin); apply();
      }});
      document.getElementById("fOss").addEventListener("click", function() {{
        oss = !oss; this.classList.toggle("active", oss); apply();
      }});
      document.getElementById("catPills").addEventListener("click", function(e) {{
        if (!e.target.classList.contains("pill")) return;
        cat = e.target.dataset.cat;
        document.querySelectorAll(".pill").forEach(function(p) {{ p.classList.toggle("active", p === e.target); }});
        apply();
      }});
    }})();
  </script>
</body>
</html>
"""
    (DOCS_DIR / "index.html").write_text(index_html, encoding="utf-8")

    # Explicit 404.html disables Cloudflare Pages implicit SPA HTTP-200 fallback
    not_found_html = """<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>404 — Page Not Found | 50 Free AI &amp; Dev Tools</title>
  <meta name="robots" content="noindex">
  <style>body{font-family:-apple-system,BlinkMacSystemFont,sans-serif;max-width:560px;margin:80px auto;padding:0 18px;color:#1c2320;background:#faf7f2;}a{color:#1f4e43;font-weight:700;}</style>
</head>
<body>
  <h1>404 — Page Not Found</h1>
  <p>This path does not exist. Return to the <a href="/">50 Free AI &amp; Developer Tools</a> directory.</p>
</body>
</html>
"""
    (DOCS_DIR / "404.html").write_text(not_found_html, encoding="utf-8")
    (DOCS_DIR / "robots.txt").write_text("User-agent: *\nAllow: /\n", encoding="utf-8")


def main() -> None:
    cats = json.loads(CATS_PATH.read_text(encoding="utf-8"))
    tools = json.loads(TOOLS_PATH.read_text(encoding="utf-8"))
    audit = json.loads(AUDIT_PATH.read_text(encoding="utf-8")) if AUDIT_PATH.exists() else {}
    assert len(tools) == 50, f"Expected 50 tools, got {len(tools)}"
    README_PATH.write_text(build_readme(cats, tools, audit), encoding="utf-8")
    build_docs(cats, tools, audit)
    print(f"BUILD_OK tools={len(tools)} cats={len(cats)}")


if __name__ == "__main__":
    main()
