import html
import re
import sys
from datetime import datetime, timezone
from pathlib import Path

import requests
from bs4 import BeautifulSoup

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "assets" / "stats"
OUT.mkdir(parents=True, exist_ok=True)
S = requests.Session()
S.headers.update({"User-Agent": "Mozilla/5.0 (compatible; PublicCodingStats/1.0)"})
TIMEOUT = 25
PROFILES = {
    "leetcode": ("LeetCode", "kitadc173"),
    "codeforces": ("Codeforces", "kit26tarune"),
    "codechef": ("CodeChef", "tarun_arul"),
    "hackerrank": ("HackerRank", "kit30adc173"),
}

def leetcode(user):
    q = '''query userProblemsSolved($username: String!) {
      matchedUser(username: $username) {
        submitStats { acSubmissionNum { difficulty count } }
      }
    }'''
    r = S.post("https://leetcode.com/graphql",
               json={"query": q, "variables": {"username": user}}, timeout=TIMEOUT)
    r.raise_for_status()
    obj = (r.json().get("data") or {}).get("matchedUser")
    if not obj:
        raise ValueError("Profile unavailable or private")
    rows = obj["submitStats"]["acSubmissionNum"]
    all_row = next((x for x in rows if x.get("difficulty") == "All"), None)
    return int(all_row["count"] if all_row else sum(int(x["count"]) for x in rows))

def codeforces(user):
    start, size, solved = 1, 1000, set()
    while True:
        r = S.get("https://codeforces.com/api/user.status",
                  params={"handle": user, "from": start, "count": size}, timeout=TIMEOUT)
        r.raise_for_status()
        data = r.json()
        if data.get("status") != "OK":
            raise ValueError(data.get("comment", "API request failed"))
        batch = data.get("result", [])
        for sub in batch:
            if sub.get("verdict") == "OK":
                p = sub.get("problem") or {}
                if p.get("contestId") is not None and p.get("index"):
                    solved.add((p["contestId"], p["index"]))
        if len(batch) < size:
            break
        start += len(batch)
        if start > 200000:
            raise ValueError("Submission history exceeds safety limit")
    return len(solved)

def page_text(url):
    r = S.get(url, timeout=TIMEOUT)
    r.raise_for_status()
    soup = BeautifulSoup(r.text, "html.parser")
    for tag in soup(["script", "style", "noscript"]):
        tag.decompose()
    return " ".join(soup.get_text(" ", strip=True).split())

def labeled_count(text, patterns):
    for pat in patterns:
        m = re.search(pat, text, re.I)
        if m:
            return int(m.group(1).replace(",", ""))
    raise ValueError("No recognizable public solved-count field")

def codechef(user):
    t = page_text(f"https://www.codechef.com/users/{user}")
    return labeled_count(t, [
        r"(?:fully\s+solved|problems?\s+solved|solved\s+problems?)\s*[:\\-]?\s*([\d,]+)",
        r"([\d,]+)\s+problems?\s+solved"
    ])

def hackerrank(user):
    t = page_text(f"https://www.hackerrank.com/profile/{user}")
    return labeled_count(t, [
        r"(?:problems?\s+solved|solved\s+problems?|challenges?\s+solved)\s*[:\\-]?\s*([\d,]+)",
        r"([\d,]+)\s+(?:problems?|challenges?)\s+solved"
    ])

FETCH = {"leetcode": leetcode, "codeforces": codeforces,
         "codechef": codechef, "hackerrank": hackerrank}

def make_svg(platform, username, count, checked):
    p, u, c, d = [html.escape(str(x)) for x in (platform, username, count, checked)]
    svg = (
        '<svg xmlns="http://www.w3.org/2000/svg" width="490" height="154" viewBox="0 0 490 154">'
        '<defs><linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0%" stop-color="#171b25"/><stop offset="100%" stop-color="#0d1117"/></linearGradient></defs>'
        '<rect x="1" y="1" width="488" height="152" rx="14" fill="url(#bg)" stroke="#30363d" stroke-width="1.5"/>'
        '<rect x="1" y="1" width="5" height="152" rx="2" fill="#94a3b8"/>'
        f'<text x="26" y="39" fill="#f0f6fc" font-family="Arial,sans-serif" font-size="19" font-weight="600">{p}</text>'
        f'<text x="26" y="62" fill="#8b949e" font-family="Arial,sans-serif" font-size="12">@{u}</text>'
        '<text x="26" y="111" fill="#8b949e" font-family="Arial,sans-serif" font-size="11" letter-spacing="1">PROBLEMS SOLVED</text>'
        f'<text x="462" y="108" text-anchor="end" fill="#f0f6fc" font-family="Arial,sans-serif" font-size="25" font-weight="700">{c}</text>'
        f'<text x="26" y="137" fill="#6e7681" font-family="Arial,sans-serif" font-size="10">Updated {d}</text></svg>'
    )
    return svg

def main():
    checked = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    for key, (platform, user) in PROFILES.items():
        try:
            count = f"{FETCH[key](user):,}"
            print(platform, count)
        except Exception as exc:
            count = "Not publicly available"
            print(f"{platform}: {exc}", file=sys.stderr)
        (OUT / f"{key}.svg").write_text(make_svg(platform, user, count, checked), encoding="utf-8")
    rp = ROOT / "README.md"
    content = rp.read_text(encoding="utf-8")
    content = re.sub(r"<!-- STATS_UPDATED -->.*?<!-- /STATS_UPDATED -->",
                     f"<!-- STATS_UPDATED -->Last checked: {checked}<!-- /STATS_UPDATED -->",
                     content, flags=re.S)
    rp.write_text(content, encoding="utf-8")

if __name__ == "__main__":
    main()
