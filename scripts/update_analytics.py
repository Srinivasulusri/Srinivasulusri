"""Generate original SVG analytics using actual public GitHub GraphQL data."""
from datetime import date
from pathlib import Path
import json
import os
import urllib.request
from xml.sax.saxutils import escape

OUT = Path(__file__).resolve().parent.parent / "assets"
USER = os.environ.get("GITHUB_REPOSITORY_OWNER", "Srinivasulusri")
TOKEN = os.environ.get("GITHUB_TOKEN")
QUERY = """
query($login: String!, $cursor: String) {
  user(login: $login) {
    login
    followers { totalCount }
    repositories(first: 100, after: $cursor, privacy: PUBLIC,
                 ownerAffiliations: OWNER, isFork: false) {
      totalCount
      pageInfo { hasNextPage endCursor }
      nodes {
        stargazerCount
        languages(first: 10, orderBy: {field: SIZE, direction: DESC}) {
          edges { size node { name color } }
        }
      }
    }
    contributionsCollection {
      contributionCalendar {
        totalContributions
        weeks { contributionDays { date contributionCount } }
      }
    }
  }
}
"""

def fetch():
    if not TOKEN:
        raise RuntimeError("Set GITHUB_TOKEN or run the included GitHub Action.")
    cursor = None
    repositories = []
    profile = None
    while True:
        data = json.dumps({"query": QUERY, "variables": {"login": USER, "cursor": cursor}}).encode()
        req = urllib.request.Request("https://api.github.com/graphql", data=data, headers={
            "Authorization": f"Bearer {TOKEN}", "Content-Type": "application/json",
            "User-Agent": "profile-readme-analytics"
        })
        with urllib.request.urlopen(req, timeout=45) as response:
            result = json.load(response)
        if result.get("errors"):
            raise RuntimeError("GitHub GraphQL: " + "; ".join(e.get("message", "error") for e in result["errors"]))
        user = result["data"]["user"]
        if not user:
            raise RuntimeError("GitHub user not found")
        if profile is None:
            profile = user
        page = user["repositories"]
        repositories.extend(n for n in page["nodes"] if n)
        if not page["pageInfo"]["hasNextPage"]:
            break
        cursor = page["pageInfo"]["endCursor"]
        if not cursor:
            raise RuntimeError("GitHub pagination returned no cursor")
    return profile, repositories

def render(user, repos, mode):
    if mode == "dark":
        bg, fg, muted, border, panel = "#151b23", "#eef2f7", "#a4afbf", "#36414e", "#111720"
    else:
        bg, fg, muted, border, panel = "#f7f9fb", "#232a33", "#526070", "#d5dde6", "#ffffff"
    red = "#d43d4e"
    calendar = user["contributionsCollection"]["contributionCalendar"]
    weeks = calendar["weeks"]
    weekly = [sum(day["contributionCount"] for day in week["contributionDays"]) for week in weeks][-53:]
    stars = sum(r["stargazerCount"] for r in repos)
    languages = {}
    for repo in repos:
        for edge in repo["languages"]["edges"]:
            name = edge["node"]["name"]
            languages[name] = languages.get(name, 0) + edge["size"]
    langs = sorted(languages.items(), key=lambda it: (-it[1], it[0]))[:5]
    denominator = sum(languages.values())

    svg = ['<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="420" viewBox="0 0 1200 420" role="img">',
           f'<title>{escape(USER)} GitHub activity and public repository analytics</title>',
           f'<rect x="1" y="1" width="1198" height="418" rx="8" fill="{bg}" stroke="{border}"/>',
           f'<rect x="24" y="25" width="4" height="24" rx="2" fill="{red}"/>']
    def text(x,y,value,size=18,color=None,weight=400,anchor="start"):
        svg.append(f'<text x="{x}" y="{y}" font-family="Arial,Helvetica,sans-serif" font-size="{size}" font-weight="{weight}" fill="{color or fg}" text-anchor="{anchor}">{escape(str(value))}</text>')
    text(40,44,"GITHUB ANALYTICS",22,fg,700)
    text(1176,43,"Actual GitHub data · " + date.today().isoformat(),14,muted,400,"end")
    cards = [("Contributions",calendar["totalContributions"]),("Public non-fork repos",len(repos)),("Repository stars",stars),("Followers",user["followers"]["totalCount"])]
    for i,(label,value) in enumerate(cards):
        x=24+i*291
        svg.append(f'<rect x="{x}" y="66" width="279" height="92" rx="5" fill="{panel}" stroke="{border}"/>')
        text(x+15,92,label,15,muted,600)
        text(x+15,137,f"{value:,}",32,fg,700)
    svg.append(f'<rect x="24" y="176" width="720" height="213" rx="6" fill="{panel}" stroke="{border}"/><rect x="757" y="176" width="419" height="213" rx="6" fill="{panel}" stroke="{border}"/>')
    text(41,204,"Weekly contribution activity",18,fg,700)
    text(41,225,"Past year · contributions per week",13,muted)
    max_val=max(weekly or [0]) or 1
    svg.append(f'<line x1="43" y1="354" x2="724" y2="354" stroke="{border}"/>')
    for i,value in enumerate(weekly):
        h=0 if value==0 else max(2,100*value/max_val)
        x=49+i*(670/max(1,len(weekly)))
        bw=max(3,670/max(1,len(weekly))-3)
        svg.append(f'<rect x="{x:.2f}" y="{354-h:.2f}" width="{bw:.2f}" height="{max(1,h):.2f}" rx="1" fill="{red if value else border}"><title>{value} contributions</title></rect>')
    text(43,374,"Older",13,muted)
    text(724,374,"Recent",13,muted,400,"end")
    text(774,204,"Top repository languages",18,fg,700)
    text(774,225,"Bytes in public, owned, non-fork repositories",13,muted)
    if not langs:
        text(774,280,"No language data available yet.",16,muted)
    for i,(name,size) in enumerate(langs):
        y=252+i*25
        pct=100*size/denominator
        text(774,y,name,14,fg,600)
        text(1155,y,f"{pct:.1f}%",14,muted,600,"end")
        svg.append(f'<rect x="930" y="{y-10}" width="150" height="8" rx="4" fill="{border}"/><rect x="930" y="{y-10}" width="{150*pct/100:.2f}" height="8" rx="4" fill="{red}"/>')
    text(24,408,"Language shares use the top 10 languages returned per repository; they do not measure proficiency.",12,muted)
    svg.append("</svg>")
    return "".join(svg)+"\n"

def main():
    profile, repos=fetch()
    for mode in ("dark","light"):
        (OUT/f"analytics-{mode}.svg").write_text(render(profile,repos,mode),encoding="utf-8")
    print(f"Updated analytics from {len(repos)} public non-fork repositories.")

if __name__ == "__main__":
    main()
