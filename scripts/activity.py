"""Draws assets/activity-*.svg from the GitHub API. Needs GITHUB_TOKEN. Run daily by a workflow."""
import json, os, urllib.request
from theme import THEMES, line, rect, save, text

LOGIN = "IshaanNene"
QUERY = """query($login:String!,$prs:String!){
  user(login:$login){contributionsCollection{contributionCalendar{totalContributions
    weeks{contributionDays{contributionCount date}}}}}
  search(type:ISSUE,query:$prs){issueCount}}"""

req = urllib.request.Request(
    "https://api.github.com/graphql",
    json.dumps({"query": QUERY, "variables": {"login": LOGIN, "prs": f"author:{LOGIN} is:pr is:merged is:public"}}).encode(),
    {"Authorization": f"Bearer {os.environ['GITHUB_TOKEN']}", "Content-Type": "application/json"})
with urllib.request.urlopen(req, timeout=30) as res:
    reply = json.load(res)
if reply.get("errors"):
    raise SystemExit(reply["errors"])
cal = reply["data"]["user"]["contributionsCollection"]["contributionCalendar"]
weeks = [w["contributionDays"] for w in cal["weeks"]]
totals = [sum(d["contributionCount"] for d in w) for w in weeks]
active = sum(d["contributionCount"] > 0 for w in weeks for d in w)
peak = max(max(totals), 1)
stats = [(f"{cal['totalContributions']:,}", "contributions"), (str(active), "active days"),
         (str(max(totals)), "in the busiest week"), (str(reply["data"]["search"]["issueCount"]), "public PRs merged, all time")]
MONTHS = "Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split()

for theme, c in THEMES.items():
    body = text(56, 56, "The last 12 months, by week", 22, c["mut"])
    for i, (n, label) in enumerate(stats):
        x = 56 + i * 280
        body += text(x, 112, n, 42, c["ink"], weight=700) + text(x, 142, label, 20, c["mut"])
    base, step, seen = 290, 1088 / len(weeks), None
    for i, (w, n) in enumerate(zip(weeks, totals)):
        h = max(round(n / peak * 110), 3)
        x = round(56 + i * step, 1)
        body += rect(x, base - h, round(step - 5, 1), h, c["lead"] if n == max(totals) else c["ok"] if n else c["line"], r=2)
        month = int(w[0]["date"][5:7])
        if month != seen and i < len(weeks) - 2 and (seen is not None or w[0]["date"][8:] <= "07"):
            body += text(x, base + 28, MONTHS[month - 1], 17, c["mut"])
        seen = month
    save("activity", theme, 1200, 340, "GitHub activity, last 12 months: " + ", ".join(f"{a} {b}" for a, b in stats), body)
