# DUPR Rating Tracker

A free, single-page web app that charts your DUPR pickleball rating history —
current rating, change since your first match, best rating, a rating-over-time
chart, and a full match-by-match history table. No account, no server, no
cost: it's one static HTML page plus one small JSON data file.

Live examples:

- Dy Nguyen: https://dybnguyen.github.io/dupr-rating/
  (also on GitLab: https://dupr-rating-3a8655.gitlab.io/)
- Hanh Nguyen: https://dybnguyen.github.io/dupr-rating/hanh.html
- Manh Le: https://dybnguyen.github.io/dupr-rating/manh.html
- Ed Carr: https://dybnguyen.github.io/dupr-rating/ed.html
- Teresa Carr: https://dybnguyen.github.io/dupr-rating/teresa.html
- Keenan Carr: https://dybnguyen.github.io/dupr-rating/kenan.html
- William Hamilton: https://dybnguyen.github.io/dupr-rating/william.html
- Victoria Collier: https://dybnguyen.github.io/dupr-rating/vicky.html
- Andrew Nguyen: https://dybnguyen.github.io/dupr-rating/andrew.html

## Get your own page (GitHub, ~2 minutes, $0)

Each player gets their own independent page — your repo, your data, your URL.

1. **Fork** this repository (button at the top right of the repo page).
2. In your fork, go to **Settings > Pages**. Under "Build and deployment",
   choose **Deploy from a branch**, branch **main**, folder **/ (root)**, Save.
3. Your page is live at `https://yourname.github.io/dupr-rating/`
   (GitHub may take a minute for the first deploy).
4. Replace the data with yours (see below), commit, and the page updates
   automatically on every push.

> **$0 note:** on GitHub's free plan, Pages only works from a **public**
> repository. That's fine here — DUPR ratings are already public — but never
> put anything private (passwords, personal notes) in the repo.

### GitLab alternative

GitLab Pages also works and allows private repos on the free tier, but
deploying runs a CI job: on a free gitlab.com account you must either pass
GitLab's identity verification (a $1 card authorization hold) to use their
shared runners, or register your own runner (that's what the live GitLab
example above does — a `dupr-pages` tagged runner running the included
`.gitlab-ci.yml`). GitHub is the simpler path for most players.

## Put your ratings in

The page reads `dupr-data.json`. Two ways to fill it:

### Option A: import your history automatically

If you play DUPR-reported tournaments, your history is public on
pickleball.com. Find your profile slug — the part after `/players/` in your
profile URL, e.g. `https://pickleball.com/players/dy-nguyen/rating-history`
→ slug `dy-nguyen` — then run:

```bash
python3 import_dupr.py your-slug dupr-data.json
```

(Python 3, no extra packages.) Commit the result and you're done. Re-run it
after tournaments to refresh.

### Option B: edit the data file by hand

Start from `dupr-data-template.json`, rename it to `dupr-data.json`, and list
one entry per match or rating update, oldest first:

```json
{
  "player": "Your Name",
  "entries": [
    {"date": "2026-01-15", "doubles": 3.5, "singles": 3.4,
     "note": "Example — replace with your ratings"},
    {"date": "2026-02-01", "doubles": 3.62, "note": "Club ladder"}
  ]
}
```

- `date` — `YYYY-MM-DD`
- `doubles` / `singles` — include whichever you have; either may be omitted
- `note` — optional, e.g. the tournament name

To add a new rating later, just append an entry and commit. (The page also
has an "Add a rating" form, but that only saves in that one browser — editing
the JSON is what publishes for everyone.)

## Privacy

Only put public rating data in the repo. The app itself collects nothing:
no analytics, no accounts, no tracking. Entries you add through the page's
form stay in your own browser's local storage.

## Files

| File | Purpose |
|---|---|
| `index.html` | The tracker page (self-contained, no libraries) |
| `dupr-data.json` | Your rating history |
| `dupr-data-template.json` | Starter data file to copy |
| `import_dupr.py` | Imports your public history from pickleball.com |
| `hanh.html` / `hanh-data.json` | Example second player page |
| `.gitlab-ci.yml` | GitLab Pages deploy (only needed on GitLab) |
