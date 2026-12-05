#!/usr/bin/env python3
"""Generate assets/github-stats.svg and assets/top-langs.svg from the GitHub GraphQL API.

Runs inside GitHub Actions (see .github/workflows/profile-assets.yml), so the cards live in
your own repo and never depend on a third-party server that can hit rate limits.

Usage:
  GITHUB_TOKEN=... GH_USER=engzooz python scripts/generate_stats.py
  python scripts/generate_stats.py --placeholder     # cards with dashes, no network
  python scripts/generate_stats.py --mock            # fake numbers, for local layout testing only
"""
import json, os, sys, urllib.request
from html import escape

USER = os.environ.get("GH_USER", "engzooz")
OUT = os.path.join(os.path.dirname(__file__), "..", "assets")
EXCLUDE_LANGS = {s.strip() for s in os.environ.get("EXCLUDE_LANGS", "").split(",") if s.strip()}

INK, PANEL, LINE = "#0a111c", "#0e1727", "#1f2d45"
TEXT, MUTED, BLUE, MINT = "#d6e0ef", "#7f90ab", "#5aa9ff", "#3ddc97"
MONO = "ui-monospace, SFMono-Regular, Menlo, Consolas, 'Liberation Mono', 'Courier New', monospace"
SANS = "'Segoe UI', -apple-system, Helvetica, Arial, sans-serif"

QUERY = """
query($login:String!){ user(login:$login){
  followers{totalCount}
  repositories(ownerAffiliations:OWNER, isFork:false, first:100, privacy:PUBLIC){
    totalCount
    nodes{ stargazerCount languages(first:8, orderBy:{field:SIZE,direction:DESC}){ edges{ size node{ name color } } } }
  }
  contributionsCollection{
    totalCommitContributions totalPullRequestContributions
    totalIssueContributions totalPullRequestReviewContributions
    contributionCalendar{ totalContributions }
  }
}}"""

def fetch():
    token = os.environ["GITHUB_TOKEN"]
    req = urllib.request.Request(
        "https://api.github.com/graphql",
        data=json.dumps({"query": QUERY, "variables": {"login": USER}}).encode(),
        headers={"Authorization": f"bearer {token}", "Content-Type": "application/json", "User-Agent": "profile-stats"},
    )
    with urllib.request.urlopen(req, timeout=30) as r:
        payload = json.load(r)
    if "errors" in payload:
        raise SystemExit(f"GraphQL error: {payload['errors']}")
    return payload["data"]["user"]

def summarize(u):
    repos = u["repositories"]["nodes"]
    cc = u["contributionsCollection"]
    langs = {}
    for repo in repos:
        for e in repo["languages"]["edges"]:
            n = e["node"]["name"]
            if n in EXCLUDE_LANGS:
                continue
            cur = langs.setdefault(n, {"size": 0, "color": e["node"]["color"] or "#7f90ab"})
            cur["size"] += e["size"]
    return {
        "Contributions, last year": cc["contributionCalendar"]["totalContributions"],
        "Commits": cc["totalCommitContributions"],
        "Pull requests": cc["totalPullRequestContributions"],
        "Issues opened": cc["totalIssueContributions"],
        "Public repositories": u["repositories"]["totalCount"],
        "Stars received": sum(r["stargazerCount"] for r in repos),
        "Followers": u["followers"]["totalCount"],
    }, langs

def fmt(v):
    return "-" if v is None else f"{v:,}"

def stats_svg(stats):
    rows, css = [], []
    for i, (k, v) in enumerate(stats.items()):
        y = 70 + i * 19
        css.append(f".s{i}{{opacity:0;animation:in .5s ease-out {0.12*i+0.1:.2f}s forwards}}")
        rows.append(f'<g class="s{i}"><text x="24" y="{y}" font-family="{SANS}" font-size="13.5" fill="{TEXT}">{escape(k)}</text>'
                    f'<text x="456" y="{y}" text-anchor="end" font-family="{MONO}" font-size="13.5" fill="{BLUE}">{fmt(v)}</text></g>')
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 480 210" width="480" height="210" role="img" aria-label="GitHub activity for {escape(USER)}">
  <style>@keyframes in{{to{{opacity:1}}}}{''.join(css)}@media (prefers-reduced-motion:reduce){{*{{animation:none!important;opacity:1!important}}}}</style>
  <rect width="480" height="210" rx="14" fill="{INK}"/><rect x=".5" y=".5" width="479" height="209" rx="13.5" fill="none" stroke="{LINE}"/>
  <text x="24" y="36" font-family="{SANS}" font-size="17" font-weight="700" fill="#e8eefb">GitHub activity</text>
  <line x1="24" y1="48" x2="456" y2="48" stroke="{LINE}"/>
  {''.join(rows)}
</svg>
"""

def langs_svg(langs):
    items = sorted(langs.items(), key=lambda kv: kv[1]["size"], reverse=True)[:6]
    total = sum(v["size"] for _, v in items) or 1
    x, segs, legend = 24.0, [], []
    for i, (name, v) in enumerate(items):
        w = 432 * v["size"] / total
        segs.append(f'<rect x="{x:.1f}" y="62" width="{max(w-2,1):.1f}" height="10" fill="{v["color"]}"/>')
        x += w
        col, row = i % 2, i // 2
        lx, ly = 24 + col * 220, 108 + row * 28
        legend.append(f'<circle cx="{lx+5}" cy="{ly-4}" r="5" fill="{v["color"]}"/>'
                      f'<text x="{lx+18}" y="{ly}" font-family="{SANS}" font-size="13.5" fill="{TEXT}">{escape(name)}</text>'
                      f'<text x="{lx+196}" y="{ly}" text-anchor="end" font-family="{MONO}" font-size="12.5" fill="{MUTED}">{100*v["size"]/total:.1f}%</text>')
    if not items:
        legend.append(f'<text x="24" y="108" font-family="{SANS}" font-size="13.5" fill="{MUTED}">Generated on the first workflow run.</text>')
        segs.append(f'<rect x="24" y="62" width="432" height="10" fill="{LINE}"/>')
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 480 210" width="480" height="210" role="img" aria-label="Top languages for {escape(USER)}">
  <defs><clipPath id="bar"><rect x="24" y="62" width="432" height="10" rx="5"/></clipPath></defs>
  <style>.fill{{transform-origin:24px 67px;transform:scaleX(0);animation:grow 1.1s ease-out .2s forwards}}@keyframes grow{{to{{transform:scaleX(1)}}}}
  @media (prefers-reduced-motion:reduce){{*{{animation:none!important}}.fill{{transform:none}}}}</style>
  <rect width="480" height="210" rx="14" fill="{INK}"/><rect x=".5" y=".5" width="479" height="209" rx="13.5" fill="none" stroke="{LINE}"/>
  <text x="24" y="36" font-family="{SANS}" font-size="17" font-weight="700" fill="#e8eefb">Top languages</text>
  <g clip-path="url(#bar)"><g class="fill">{''.join(segs)}</g></g>
  {''.join(legend)}
</svg>
"""

def main():
    if "--placeholder" in sys.argv:
        stats = {k: None for k in ["Contributions, last year", "Commits", "Pull requests", "Issues opened", "Public repositories", "Stars received", "Followers"]}
        langs = {}
    elif "--mock" in sys.argv:
        stats = dict(zip(["Contributions, last year", "Commits", "Pull requests", "Issues opened", "Public repositories", "Stars received", "Followers"], [812, 640, 12, 4, 9, 3, 21]))
        langs = {"Python": {"size": 520, "color": "#3572A5"}, "C++": {"size": 380, "color": "#f34b7d"}, "C#": {"size": 120, "color": "#178600"},
                 "JavaScript": {"size": 90, "color": "#f1e05a"}, "HTML": {"size": 60, "color": "#e34c26"}, "Shell": {"size": 30, "color": "#89e051"}}
    else:
        stats, langs = summarize(fetch())
    os.makedirs(OUT, exist_ok=True)
    open(os.path.join(OUT, "github-stats.svg"), "w", encoding="utf-8").write(stats_svg(stats))
    open(os.path.join(OUT, "top-langs.svg"), "w", encoding="utf-8").write(langs_svg(langs))
    print("wrote github-stats.svg and top-langs.svg")

if __name__ == "__main__":
    main()
