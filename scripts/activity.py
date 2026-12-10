"""Refresh the public repository inventory and contribution calendar from GitHub."""
from collections import Counter
from datetime import date, timedelta
import json
import os
from pathlib import Path
from urllib.request import Request, urlopen

ROOT = Path(__file__).resolve().parents[1]
OWNER = "Brammawaxanan"
SNAPSHOT = ROOT / "data/activity.json"


def request(url, query=None):
    payload = json.dumps(query).encode() if query else None
    headers = {"Authorization": "Bearer " + os.environ["GITHUB_TOKEN"],
               "User-Agent": "waxan-profile-refresh", "Content-Type": "application/json"}
    with urlopen(Request(url, data=payload, headers=headers), timeout=30) as response:
        return json.load(response)


def snapshot(repos, days):
    """Keep the latest 84 reported dates. Reject partial calendars before saving."""
    ordered = sorted(days)
    end = date.fromisoformat(ordered[-1])
    dates = [(end - timedelta(days=n)).isoformat() for n in reversed(range(84))]
    counts = [days[d] for d in dates]
    if any(type(n) != int or n < 0 for n in counts):
        raise ValueError("Invalid contribution counts")
    languages = Counter(p["language"] for p in repos if p["language"])
    return {"owner": OWNER, "through": dates[-1], "since": dates[0],
            "public_repositories": len(repos), "stars": sum(p['stargazers_count'] for p in repos),
            "primary_languages": dict(sorted(languages.items(), key=lambda x: (-x[1], x[0]))),
            "daily_contributions": counts}


def main():
    repos = []
    page = 1
    while True:
        batch = request(f"https://api.github.com/users/{OWNER}/repos?per_page=100&page={page}")
        repos.extend(batch)
        if len(batch) < 100:
            break
        page += 1
    query = """query($login:String!) { user(login:$login) { contributionsCollection {
      contributionCalendar { weeks { contributionDays { date contributionCount } } }
    } } }"""
    result = request("https://api.github.com/graphql", {"query":query,"variables":{"login":OWNER}})
    weeks = result["data"]["user"]["contributionsCollection"]["contributionCalendar"]["weeks"]
    days = {d["date"]:d["contributionCount"] for w in weeks for d in w["contributionDays"]}
    SNAPSHOT.write_text(json.dumps(snapshot(repos,days), indent=2) + "\n")


if __name__ == "__main__":
    main()
