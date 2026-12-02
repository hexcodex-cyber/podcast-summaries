# Podcast Summaries

Unofficial summaries of podcast/video episodes, published as a static site (GitHub Pages).
Full `summary.md` files are stored under `summaries/<episode-folder>/`. Transcripts and audio are NOT in this repo.

Summaries are unofficial; claims are the speakers' own, not fact. Please support the original creators via the links on each episode page.

## Add an episode
1. Add an entry to `episodes_meta.json` (folder, title, show, published date, duration, tags, links).
2. Run `python3 build_site.py --source /workspace/podcasts` (needs `pip install -r requirements.txt`). It copies only `summary.md`, regenerates `episodes.json`, `search-index.json`, `index.html` and `episodes/*.html`.
3. Commit and push to `main`; Pages redeploys.

Podcast Summaries, 2 Dec 2026; re-check against the live site if more than 2 weeks old.
