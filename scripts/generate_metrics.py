#!/usr/bin/env python3
"""Generate assets/github-metrics.svg from live GitHub GraphQL API (stdlib only)."""
from __future__ import annotations

import datetime as dt
import html
import json
import os
import sys
import urllib.request
from pathlib import Path

USERNAME = os.environ.get("GITHUB_USERNAME", "MlkBlk-IT")
TOKEN = os.environ.get("GITHUB_TOKEN", "")
OUT = Path(__file__).resolve().parent.parent / "assets" / "github-metrics.svg"

QUERY = """
query($login: String!) {
  user(login: $login) {
    name
    followers { totalCount }
    repositories(first: 100, privacy: PUBLIC, ownerAffiliations: OWNER, isFork: false) {
      totalCount
      nodes {
        stargazerCount
        languages(first: 8, orderBy: {field: SIZE, direction: DESC}) {
          edges {
            size
            node { name color }
          }
        }
      }
    }
    contributionsCollection {
      totalCommitContributions
      totalPullRequestContributions
      totalIssueContributions
      contributionCalendar {
        totalContributions
        weeks {
          contributionDays {
            date
            contributionCount
          }
        }
      }
    }
  }
}
"""


def fetch_graphql(login: str, token: str) -> dict:
    if not token:
        raise RuntimeError("GITHUB_TOKEN is required")
    body = json.dumps({"query": QUERY, "variables": {"login": login}}).encode("utf-8")
    req = urllib.request.Request(
        "https://api.github.com/graphql",
        data=body,
        headers={
            "Authorization": f"Bearer {token}",
            "Content-Type": "application/json",
            "User-Agent": "mlkblk-metrics-generator/1.0",
        },
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=30) as resp:
        data = json.loads(resp.read().decode("utf-8"))
    if "errors" in data:
        raise RuntimeError(f"GraphQL errors: {data['errors']}")
    return data["data"]["user"]


def compute_streaks(days: list[dict]) -> tuple[int, int]:
    # days sorted ascending by YYYY-MM-DD
    longest = 0
    run = 0
    for d in days:
        if d["contributionCount"] > 0:
            run += 1
            if run > longest:
                longest = run
        else:
            run = 0

    # Current streak: walk backwards from latest day; allow today=0 if yesterday>0
    current = 0
    idx = len(days) - 1
    if idx >= 0 and days[idx]["contributionCount"] == 0:
        idx -= 1
    while idx >= 0 and days[idx]["contributionCount"] > 0:
        current += 1
        idx -= 1
    return current, longest


def render_svg(user: dict) -> str:
    repos = user["repositories"]
    public_repos = repos["totalCount"]
    total_stars = sum(n["stargazerCount"] for n in repos["nodes"])
    followers = user["followers"]["totalCount"]

    cc = user["contributionsCollection"]
    cal = cc["contributionCalendar"]
    total_contribs = cal["totalContributions"]
    total_commits = cc["totalCommitContributions"]
    total_prs = cc["totalPullRequestContributions"]
    total_issues = cc["totalIssueContributions"]

    all_days = [d for w in cal["weeks"] for d in w["contributionDays"]]
    cur_streak, best_streak = compute_streaks(all_days)

    # Aggregate language bytes across public non-fork repos
    lang_sizes: dict[str, int] = {}
    lang_colors: dict[str, str] = {}
    for repo in repos["nodes"]:
        for edge in repo["languages"]["edges"]:
            name = edge["node"]["name"]
            color = edge["node"]["color"] or "#4285f4"
            lang_sizes[name] = lang_sizes.get(name, 0) + edge["size"]
            lang_colors[name] = color

    top_langs = sorted(lang_sizes.items(), key=lambda kv: kv[1], reverse=True)[:5]
    total_lang_bytes = sum(v for _, v in top_langs) or 1

    # Build stacked language bar (width 560px at x=64, y=268)
    bar_x = 64.0
    bar_w = 560.0
    bar_rects = []
    legend_items = []
    cur_x = bar_x
    for idx, (lname, sz) in enumerate(top_langs):
        pct = (sz / total_lang_bytes) * 100.0
        seg_w = max(4.0, (sz / total_lang_bytes) * bar_w)
        col = lang_colors.get(lname, "#4285f4")
        bar_rects.append(
            f'<rect x="{cur_x:.1f}" y="268" width="{seg_w:.1f}" height="14" fill="{html.escape(col)}"/>'
        )
        cur_x += seg_w
        lx = 64 + (idx % 3) * 190
        ly = 304 + (idx // 3) * 24
        legend_items.append(
            f'<circle cx="{lx}" cy="{ly - 4}" r="4.5" fill="{html.escape(col)}"/>'
            f'<text x="{lx + 11}" y="{ly}" font-size="13" font-weight="600" fill="#dbe8ff">'
            f'{html.escape(lname)} <tspan fill="#8fa8d8">{pct:.1f}%</tspan></text>'
        )

    # Last 14 weeks bar sparkline (x=688..1336, y=230..320)
    recent_weeks = cal["weeks"][-14:]
    week_totals = [sum(d["contributionCount"] for d in w["contributionDays"]) for w in recent_weeks]
    max_wk = max(week_totals) if week_totals else 1
    max_wk = max(max_wk, 1)
    spark_bars = []
    sx0 = 688
    step = 46
    for i, val in enumerate(week_totals):
        h = max(4, int((val / max_wk) * 82))
        x = sx0 + i * step
        y = 318 - h
        fill = "#6be04b" if i == len(week_totals) - 1 else "#4285f4"
        op = "0.95" if i == len(week_totals) - 1 else "0.72"
        spark_bars.append(
            f'<rect x="{x}" y="{y}" width="30" height="{h}" rx="7" fill="{fill}" fill-opacity="{op}"/>'
        )

    now_utc = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%d %H:%M UTC")

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1400 370" width="1400" height="370" role="img" aria-labelledby="t d">
  <title id="t">MlkBlk-IT Live GitHub Metrics</title>
  <desc id="d">Auto-updated GitHub metrics: {total_contribs} contributions, {public_repos} public repos, {total_stars} stars, {cur_streak} day streak</desc>
  <defs>
    <clipPath id="c"><rect width="1400" height="370" rx="32"/></clipPath>
    <clipPath id="barClip"><rect x="64" y="268" width="560" height="14" rx="7"/></clipPath>
    <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="#0b1f4d"/>
      <stop offset=".55" stop-color="#0f2a63"/>
      <stop offset="1" stop-color="#143a82"/>
    </linearGradient>
    <linearGradient id="sp" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stop-color="#4285f4"/>
      <stop offset=".33" stop-color="#ea4335"/>
      <stop offset=".66" stop-color="#fbbc04"/>
      <stop offset="1" stop-color="#34a853"/>
    </linearGradient>
    <linearGradient id="card" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stop-color="#ffffff" stop-opacity=".10"/>
      <stop offset="1" stop-color="#ffffff" stop-opacity=".03"/>
    </linearGradient>
  </defs>

  <g clip-path="url(#c)">
    <rect width="1400" height="370" fill="url(#bg)"/>
    <rect y="362" width="1400" height="8" fill="url(#sp)"/>
  </g>
  <rect x="1" y="1" width="1398" height="368" rx="31" fill="none" stroke="rgba(255,255,255,0.22)" stroke-width="1.5"/>

  <g font-family="Inter,'Segoe UI Variable Display','Segoe UI',system-ui,-apple-system,Arial,sans-serif">
    <!-- Header -->
    <circle cx="56" cy="44" r="5" fill="#34a853"/>
    <text x="70" y="49" font-size="13.5" font-weight="700" letter-spacing="2" fill="#ffffff">LIVE GITHUB TELEMETRY · AUTO-UPDATED EVERY 6H</text>
    <text x="1352" y="49" font-size="12" font-weight="600" text-anchor="end" fill="#8fa8d8">Updated {html.escape(now_utc)}</text>

    <!-- 4 KPI Cards -->
    <rect x="48" y="72" width="308" height="114" rx="22" fill="url(#card)" stroke="rgba(66,133,244,0.45)" stroke-width="1.3"/>
    <text x="72" y="102" font-size="12" font-weight="700" letter-spacing="1.6" fill="#93c5fd">CONTRIBUTIONS (12M)</text>
    <text x="72" y="148" font-size="42" font-weight="800" fill="#ffffff">{total_contribs:,}</text>
    <text x="72" y="172" font-size="12" fill="#8fa8d8">{total_commits:,} commits · {total_prs} PRs · {total_issues} issues</text>

    <rect x="380" y="72" width="308" height="114" rx="22" fill="url(#card)" stroke="rgba(251,188,4,0.45)" stroke-width="1.3"/>
    <text x="404" y="102" font-size="12" font-weight="700" letter-spacing="1.6" fill="#fde68a">PUBLIC REPOSITORIES</text>
    <text x="404" y="148" font-size="42" font-weight="800" fill="#ffffff">{public_repos}</text>
    <text x="404" y="172" font-size="12" fill="#8fa8d8">Real-time GitHub GraphQL count</text>

    <rect x="712" y="72" width="308" height="114" rx="22" fill="url(#card)" stroke="rgba(52,168,83,0.45)" stroke-width="1.3"/>
    <text x="736" y="102" font-size="12" font-weight="700" letter-spacing="1.6" fill="#86efac">STARS &amp; FOLLOWERS</text>
    <text x="736" y="148" font-size="42" font-weight="800" fill="#ffffff">{total_stars} <tspan font-size="22" font-weight="600" fill="#86efac">★</tspan></text>
    <text x="736" y="172" font-size="12" fill="#8fa8d8">{followers} followers · MlkBlk-IT</text>

    <rect x="1044" y="72" width="308" height="114" rx="22" fill="url(#card)" stroke="rgba(234,67,53,0.45)" stroke-width="1.3"/>
    <text x="1068" y="102" font-size="12" font-weight="700" letter-spacing="1.6" fill="#fca5a5">COMMIT STREAK</text>
    <text x="1068" y="148" font-size="42" font-weight="800" fill="#ffffff">{cur_streak} <tspan font-size="18" font-weight="600" fill="#8fa8d8">days</tspan></text>
    <text x="1068" y="172" font-size="12" fill="#8fa8d8">Longest streak: {best_streak} days</text>

    <!-- Lower Left: Top Languages -->
    <rect x="48" y="206" width="596" height="138" rx="22" fill="url(#card)" stroke="rgba(255,255,255,0.16)" stroke-width="1.2"/>
    <text x="64" y="238" font-size="13" font-weight="700" letter-spacing="1.6" fill="#dbe8ff">TOP LANGUAGES (PUBLIC REPOS)</text>
    <rect x="64" y="268" width="560" height="14" rx="7" fill="rgba(255,255,255,0.08)"/>
    <g clip-path="url(#barClip)">
      {''.join(bar_rects)}
    </g>
    {''.join(legend_items)}

    <!-- Lower Right: 14-Week Activity Sparkline -->
    <rect x="664" y="206" width="688" height="138" rx="22" fill="url(#card)" stroke="rgba(255,255,255,0.16)" stroke-width="1.2"/>
    <text x="688" y="232" font-size="13" font-weight="700" letter-spacing="1.6" fill="#dbe8ff">WEEKLY ACTIVITY (LAST 14 WEEKS)</text>
    <text x="1328" y="232" font-size="12" font-weight="600" text-anchor="end" fill="#6be04b">Peak: {max_wk} / wk</text>
    {''.join(spark_bars)}
  </g>
</svg>
"""


def main() -> int:
    user = fetch_graphql(USERNAME, TOKEN)
    svg = render_svg(user)
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(svg, encoding="utf-8")
    print(f"Wrote {OUT} ({len(svg)} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
