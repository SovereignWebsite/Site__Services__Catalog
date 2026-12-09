#!/usr/bin/env python3
"""Render the catalogue pages from the entry files, so the pages never drift from the data.

    python3 tools/build-entries.py

Reads site/entries/<slug>/entry.json for every folder, writes site/entries/index.json (the list for tools),
site/entries/index.html (the list for people) and site/entries/<slug>/index.html (one page per entry).
Head and styles are copied from site/index.html, so every page carries the same Open Graph and Twitter tags.
Plain Python 3, no packages: anyone can run it without these sessions.
"""
import html, json, re, sys
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SITE = ROOT / "site"
ENTRIES = SITE / "entries"
BASE = "https://catalog.services.sovereignweb.site"
DELIVERIES = "https://sovereignweb-site.github.io/Site__Factory/deliveries/"
ORDER = ["live", "ready to show", "has evidence", "drafted", "idea"]
e = html.escape


def page(path, title, desc, main):
    src = (SITE / "index.html").read_text()
    head, body = src.split("</head>", 1)
    old_desc = re.search(r'<meta name="description" content="([^"]*)"', head).group(1)
    url = f"{BASE}{path}"
    head = head.replace("<title>Service catalogue</title>", f"<title>{e(title)}</title>")
    head = head.replace(f'content="{old_desc}"', f'content="{e(desc)}"')
    head = head.replace(f'content="{BASE}/"', f'content="{url}"').replace(f'href="{BASE}/"', f'href="{url}"')
    head = head.replace('property="og:title" content="Service catalogue"', f'property="og:title" content="{e(title)}"')
    head = head.replace('name="twitter:title" content="Service catalogue"', f'name="twitter:title" content="{e(title)}"')
    start, end = body.index('<main id="main">'), body.index("<footer>")
    return head + "</head>" + body[:start] + '<main id="main">\n' + main + body[end:]


def link(u, text=None):
    return f'<a href="{e(u)}">{e(text or u)}</a>'


def entry_page(d):
    ev = "".join(
        f"<li>{link(x['url'], x['ref'])}" + (f": {e(x['note'])}" if x.get("note") else "")
        + (f" <small>(checked {e(x['checked'])})</small>" if x.get("checked") else " <small>(not yet checked)</small>") + "</li>"
        for x in d["evidence"])
    lst = lambda xs: "".join(f"<li>{e(x)}</li>" for x in xs) or "<li>None yet.</li>"
    main = f"""<div class="mark">{e(d['kind'])} · {e(d['status'])} · {e(d['price'])}</div>
<h1>{e(d['title'])}</h1>
<p>{e(d['one_line'])}</p>
<h2>What is handed over</h2>
<ul class="plain">{lst(d['contents'])}</ul>
<h2>Evidence</h2>
<ul class="plain">{ev or '<li>None yet.</li>'}</ul>
<h2>Who makes it</h2>
<ul class="plain">{lst(d['who_makes_it'])}</ul>
<h2>Home and articles</h2>
<ul class="plain"><li>Home: {e(d['home']) if d['home'] else 'none yet; a repository of its own comes after Dinis names it.'}</li>{lst(d['articles'])}</ul>
<h2>Files</h2>
<ul class="plain"><li><a href="entry.json">entry.json</a></li><li><a href="entry.md">entry.md</a></li><li><a href="{e(d['replicate'])}">replicate.md</a>: how anyone makes it again</li></ul>
<p><a href="../">All entries</a></p>
"""
    return page(f"/entries/{d['slug']}/", f"{d['title']} | Service catalogue", d["one_line"], main)


def main():
    items = []
    for f in sorted(ENTRIES.glob("*/entry.json")):
        d = json.loads(f.read_text())
        if d["price"] != "beta, no price":
            sys.exit(f"{f}: price must be 'beta, no price'")
        (f.parent / "index.html").write_text(entry_page(d))
        items.append(d)
    items.sort(key=lambda d: (ORDER.index(d["status"]), d["title"]))
    rows = "".join(
        f'<li><a href="{e(d["slug"])}/">{e(d["title"])}</a> <small>({e(d["kind"])}, {e(d["status"])})</small><br>{e(d["one_line"])}</li>'
        for d in items) or "<li>None yet. The first entries will be the ones Dinis picks.</li>"
    main_html = f"""<div class="mark">Entries</div>
<h1>Service entries</h1>
<p>Each service is one entry: what the buyer gets, what is handed over, the past work that shows it, who makes it, and how anyone can make it again. Every service is beta, with no price.</p>
<h2>Entries</h2>
<ul class="plain">{rows}</ul>
<h2>Ideas being shaped</h2>
<ul class="plain"><li><a href="../ideas/skills-with-teams/">Skills with teams</a>: a skill plus a team of agents, locked down for a use case.</li></ul>
<h2>How an entry is made</h2>
<ul class="plain">
<li>One folder per service, with <code>entry.json</code>, <code>entry.md</code> and <code>replicate.md</code>: <a href="README.md">the shape</a> and <a href="entry.schema.json">its schema</a>.</li>
<li>The list for tools: <a href="index.json">index.json</a>.</li>
<li>Evidence comes from past deliveries: <a href="{DELIVERIES}">the Factory's Deliveries page</a>.</li>
<li>Plain files and vault references only, so the catalogue works without any one session or provider.</li>
</ul>
"""
    desc = "The services in the catalogue: one entry per service, each with what the buyer gets, what is handed over and the evidence. Every service is beta, with no price."
    (ENTRIES / "index.html").write_text(page("/entries/", "Entries | Service catalogue", desc, main_html))
    idx_path = ENTRIES / "index.json"
    idx = json.loads(idx_path.read_text())
    idx["entries"] = [{k: d[k] for k in ("slug", "title", "one_line", "kind", "status", "price")} | {"path": f"/entries/{d['slug']}/"} for d in items]
    idx["updated"] = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%MZ")
    idx_path.write_text(json.dumps(idx, indent=2, ensure_ascii=False) + "\n")
    print(f"{len(items)} entries rendered")


if __name__ == "__main__":
    main()
