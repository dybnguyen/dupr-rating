#!/usr/bin/env python3
"""Import a player's public DUPR rating history from pickleball.com.

Usage:
    python3 import_dupr.py <pickleball.com-slug> [output.json]

Example:
    python3 import_dupr.py dy-nguyen dupr-data.json

Your slug is the part of your pickleball.com profile URL after /players/,
e.g. https://pickleball.com/players/dy-nguyen/rating-history -> dy-nguyen

Writes {"player": ..., "entries": [...]} oldest -> newest, one entry per
match, ready to drop into the dupr-rating tracker as dupr-data.json.
Python 3 standard library only. Requests are sequential and polite.
"""
import html
import json
import re
import sys
import time
import urllib.request
from datetime import datetime

HEADERS = {
    "User-Agent": ("Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) "
                   "AppleWebKit/537.36 (KHTML, like Gecko) "
                   "Chrome/131.0 Safari/537.36"),
    "Accept": "text/html,application/xhtml+xml",
    "Accept-Language": "en-US",
}
DATE_RE = re.compile(
    r"^(Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec) \d{1,2} 20\d\d$")
RATING_RE = re.compile(r"^[+-]?\d+\.\d+$")


def fetch(slug, page):
    url = (f"https://pickleball.com/players/{slug}/rating-history"
           f"?current_page={page}")
    req = urllib.request.Request(url, headers=HEADERS)
    with urllib.request.urlopen(req, timeout=30) as resp:
        return resp.read().decode("utf-8", "replace")


def text_lines(page_html):
    t = re.sub(r"<script.*?</script>", " ", page_html, flags=re.S)
    t = re.sub(r"<style.*?</style>", " ", t, flags=re.S)
    t = re.sub(r"<[^>]+>", "\n", t)
    t = html.unescape(t)
    return [ln.strip() for ln in t.splitlines() if ln.strip()]


def parse_page(lines, player, event):
    """Return (matches, event). Matches are newest-first as listed."""
    matches = []
    i = 0
    while i < len(lines):
        if not DATE_RE.match(lines[i]):
            i += 1
            continue
        # Event header, when present, is the line just before the date and
        # is not a score/rating from the previous match.
        prev = lines[i - 1] if i else ""
        if (prev and not RATING_RE.match(prev) and prev not in ("<", ">")
                and not prev.isdigit() and prev not in ("Doubles", "Singles")
                and "Rating History" not in prev and prev != "Next"):
            event = prev
        date = datetime.strptime(lines[i], "%b %d %Y").date().isoformat()
        kind = lines[i + 1].lower() if i + 1 < len(lines) else ""
        if kind not in ("doubles", "singles"):
            i += 1
            continue
        # Layout after date/type: initials, player name, info line, then
        # rating numbers: old format pre / +/-change / post, newer format
        # post / post. The post-match rating is the last number in the run.
        j = i + 2
        # skip initials line; next line should be the player's name
        name = lines[j + 1] if j + 1 < len(lines) else ""
        j += 3  # initials, name, info
        nums = []
        while j < len(lines) and RATING_RE.match(lines[j]):
            nums.append(lines[j])
            j += 1
        if nums and name.lower() == player.lower():
            entry = {"date": date, kind: float(nums[-1])}
            if event:
                entry["note"] = event
            matches.append(entry)
        i = j
    return matches, event


def main():
    if len(sys.argv) < 2:
        print(__doc__)
        return 2
    slug = sys.argv[1].strip().strip("/")
    out = sys.argv[2] if len(sys.argv) > 2 else "dupr-data.json"

    player = None
    event = ""
    all_matches = []
    page = 1
    while True:
        lines = text_lines(fetch(slug, page))
        if player is None:
            for ln in lines:
                if ln.endswith(" - Pickleball Rating History"):
                    player = ln[: -len(" - Pickleball Rating History")]
                    break
            if player is None:
                print(f"Could not find a player profile for slug '{slug}'.",
                      file=sys.stderr)
                return 1
        matches, event = parse_page(lines, player, event)
        # The page renders the match list twice (responsive duplicates);
        # if the two halves are identical, keep only one.
        half = len(matches) // 2
        if half and len(matches) % 2 == 0 and matches[:half] == matches[half:]:
            matches = matches[:half]
        print(f"page {page}: {len(matches)} matches")
        if not matches:
            break
        all_matches.extend(matches)
        page += 1
        time.sleep(1)  # be polite

    entries = list(reversed(all_matches))  # oldest -> newest
    with open(out, "w") as f:
        json.dump({"player": player, "entries": entries}, f, indent=1)
        f.write("\n")
    if entries:
        last = entries[-1]
        rating = last.get("doubles", last.get("singles"))
        print(f"{player}: {len(entries)} entries, "
              f"{entries[0]['date']} -> {last['date']}, "
              f"latest rating {rating}. Wrote {out}")
    else:
        print(f"{player}: no matches found. Wrote empty {out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
