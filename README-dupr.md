# DUPR Rating History Tracker

A static page that charts Dy's DUPR rating over time. It lives in the same
GitHub Pages repo as the Pickleball Scorekeeper, so it is free to host.

**URL (once pushed):** https://dybnguyen.github.io/pickleball-scorekeeper/dupr.html

## Files

| File | Purpose |
|---|---|
| `dupr.html` | The tracker page (self-contained, no libraries) |
| `dupr-data.json` | The rating history data the page reads |

Both files go in the root of the `dybnguyen/pickleball-scorekeeper` repo,
next to the scorekeeper's `index.html`.

## How to add a rating entry

### Easiest: ask Ember
Just say e.g. "My DUPR doubles rating is 3.750 today after ACE ladder" and
Ember will add the entry and push it.

### On GitHub's website
1. Open the repo → `dupr-data.json` → pencil (Edit) icon.
2. Add an entry inside the `"entries": [ ... ]` list (see format below).
   Entries are separated by commas; no trailing comma after the last one.
3. Commit changes. The page updates within a minute or two.

### From the tracker page itself
The form at the bottom of `dupr.html` can:
- **Save on this device** — kept in that browser only (localStorage),
  shown immediately, not visible on other devices.
- **Make JSON snippet** — generates one entry to paste into `dupr-data.json`.
- **Export JSON** — generates the full `dupr-data.json` contents
  (file entries + device entries) to replace the file in the repo.

## Entry format

```json
{"date": "2026-12-15", "doubles": 3.750, "singles": 3.500, "note": "ACE club ladder"}
```

- `date` — required, `YYYY-MM-DD`
- `doubles` — doubles rating (the chart and headline stats use this)
- `singles` — optional; if only singles is present, it is used instead
- `note` — optional event/description

Example `dupr-data.json` with two entries:

```json
{
  "player": "Dy Nguyen",
  "entries": [
    {"date": "2026-11-01", "doubles": 3.620, "note": "Season start"},
    {"date": "2026-12-15", "doubles": 3.750, "singles": 3.500, "note": "ACE club ladder"}
  ]
}
```

(The ratings above are examples only — replace with real ones.)

## Notes

- GitHub Pages is static hosting: the page cannot write back to the repo,
  which is why permanent entries go through `dupr-data.json` commits.
- The page has no external dependencies and works on phone and desktop.
  On iPhone, Share → "Add to Home Screen" makes it feel like an app.
