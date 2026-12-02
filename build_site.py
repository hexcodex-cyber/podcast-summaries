#!/usr/bin/env python3
"""Build the static podcast-summaries site.

Reads episodes_meta.json, copies ONLY summary.md from each episode folder under
SOURCE (default /workspace/podcasts) into summaries/<folder>/summary.md (full, untrimmed),
and generates episodes.json, search-index.json, index.html and episodes/<folder>.html.
Transcripts and audio are never read or copied.

Usage:  python3 build_site.py [--source /workspace/podcasts]
"""
import argparse, html, json, re, shutil, sys
from pathlib import Path
import markdown

ROOT = Path(__file__).parent
SIGNED = "Podcast Summaries, 2 Dec 2026; re-check against the live site if more than 2 weeks old."

FOOTER = f"""<footer>
<p>These summaries are unofficial and automatically generated from audio transcripts. Claims made by hosts and guests are
their own, not established fact. Please support the creators by listening to the original episodes (links on each page).</p>
<p class="sig">{html.escape(SIGNED)}</p>
</footer>"""

def page(title, body, depth=0, extra_head=""):
    p = "../" * depth
    return f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)}</title>
<link rel="stylesheet" href="{p}assets/style.css">{extra_head}</head>
<body><header class="top"><a href="{p}index.html">Podcast Summaries</a></header>
<main>{body}</main>
{FOOTER}
</body></html>"""

def plain(md_text):
    t = re.sub(r"[`*_#>\[\]]", " ", md_text)
    return re.sub(r"\s+", " ", t).strip()

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--source", default="/workspace/podcasts")
    src = Path(ap.parse_args().source)
    metas = json.loads((ROOT / "episodes_meta.json").read_text())
    metas.sort(key=lambda m: m["published"], reverse=True)
    (ROOT / "episodes").mkdir(exist_ok=True)
    index, search = [], []
    for m in metas:
        f = m["folder"]
        dest = ROOT / "summaries" / f / "summary.md"
        s = src / f / "summary.md"
        if s.exists():
            dest.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(s, dest)
        if not dest.exists():
            sys.exit(f"missing summary for {f}")
        md = dest.read_text()
        body_html = markdown.markdown(md, extensions=["extra", "sane_lists"])
        links = "".join(f'<a class="btn" href="{html.escape(l["url"])}" rel="noopener">{html.escape(l["label"])}</a>' for l in m["links"])
        tags = "".join(f'<span class="tag">{html.escape(t)}</span>' for t in m["tags"])
        head = f"""<p class="meta">{html.escape(m['show'])} &middot; published {m['published']} &middot; {html.escape(m['duration'])}</p>
<p>{tags}</p><p class="links">{links}</p><p class="small"><a href="../summaries/{f}/summary.md">Raw markdown</a></p>
<article>{body_html}</article>
<p><a href="../index.html">&larr; All episodes</a></p>"""
        (ROOT / "episodes" / f"{f}.html").write_text(page(m["title"], head, 1))
        index.append({**m, "page": f"episodes/{f}.html", "summary": f"summaries/{f}/summary.md"})
        search.append({"folder": f, "text": plain(md)})
    (ROOT / "episodes.json").write_text(json.dumps(index, indent=2, ensure_ascii=False) + "\n")
    (ROOT / "search-index.json").write_text(json.dumps(search, ensure_ascii=False) + "\n")
    body = """<h1>Podcast Summaries</h1>
<p>Unofficial summaries of podcast and video episodes. Filter by tag or search the full text of the summaries.</p>
<input id="q" type="search" placeholder="Search summaries, shows, tags..." aria-label="Search">
<div id="tags" class="tagbar"></div>
<p id="count" class="small"></p>
<ul id="list" class="eps"></ul>
<script src="assets/app.js"></script>"""
    (ROOT / "index.html").write_text(page("Podcast Summaries", body))
    (ROOT / ".nojekyll").write_text("")
    print(f"built {len(index)} episodes")

if __name__ == "__main__":
    main()
