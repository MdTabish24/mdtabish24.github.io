"""Builds data.json from public GitHub data only. Runs daily (.github/workflows/daily.yml)."""
import json, os, re, time, urllib.request
from datetime import datetime, timedelta, timezone
from pathlib import Path

USER = "MdTabish24"
IST = timezone(timedelta(hours=5, minutes=30))
TOKEN = os.environ.get("GITHUB_TOKEN")


def get(url, api=True):
    h = {"User-Agent": "portfolio-build", "Accept": "application/vnd.github+json" if api else "text/html"}
    if api and TOKEN:
        h["Authorization"] = f"Bearer {TOKEN}"
    for attempt in range(4):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=h), timeout=40) as r:
                body = r.read().decode("utf-8")
            return json.loads(body) if api else body
        except Exception:
            if attempt == 3:
                raise
            time.sleep(5 * (attempt + 1))


def days():
    """The contribution calendar exactly as any visitor sees it on the profile."""
    page = get(f"https://github.com/users/{USER}/contributions", api=False)
    dates = dict(re.findall(r'data-date="([\d-]+)" id="([^"]+)"', page))
    tips = {k: int(v.replace(",", "")) if v[0].isdigit() else 0
            for k, v in re.findall(r'<tool-tip[^>]*\sfor="([^"]+)"[^>]*>(No|[\d,]+) contribution', page)}
    out = {d: tips[i] for d, i in dates.items() if i in tips}
    if len(out) < 300:
        raise SystemExit(f"calendar looks wrong: only {len(out)} days")
    total = re.search(r"([\d,]+)\s+contributions\s+in", page)      # the number GitHub prints above the calendar
    return dict(sorted(out.items())), int(total[1].replace(",", "")) if total else sum(out.values())


def achievements():
    page = get(f"https://github.com/{USER}?tab=achievements", api=False)
    return sorted(set(re.findall(r'alt="Achievement: ([^"]+)"', page)))


now = datetime.now(IST)
cal, total = days()
done = (now - timedelta(days=1)).strftime("%Y-%m-%d")          # the last day that is over in India
repos = [r for p in (1, 2, 3) for r in get(f"https://api.github.com/users/{USER}/repos?per_page=100&type=owner&page={p}")]
user = get(f"https://api.github.com/users/{USER}")
data = {
    "built": now.isoformat(timespec="minutes"),
    "complete_through": min(done, max(cal)),
    "contributions": total,
    "commits": get(f"https://api.github.com/search/commits?q=author:{USER}&per_page=1")["total_count"],
    "prs": get(f"https://api.github.com/search/issues?q=author:{USER}+type:pr&per_page=1")["total_count"],
    "stars": sum(r["stargazers_count"] for r in repos if not r["fork"]),
    "repos": user["public_repos"],
    "followers": user["followers"],
    "achievements": achievements(),
    "days": [[d, n] for d, n in cal.items()],
}
Path(__file__).resolve().parent.parent.joinpath("data.json").write_bytes((json.dumps(data, separators=(",", ":")) + "\n").encode())
print({k: v for k, v in data.items() if k != "days"}, len(data["days"]), "days", sum(cal.values()))
