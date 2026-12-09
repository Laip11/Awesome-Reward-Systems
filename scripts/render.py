#!/usr/bin/env python3
"""Render papers.yaml into the paper list in README.md.

Only the text between the BEGIN/END PAPERS markers is replaced, so the
hand-written parts of the README are kept.

Usage:
    python scripts/render.py [--check]

With --check, the script exits with status 1 if README.md is out of date. CI uses this.
"""
from __future__ import annotations

import argparse
import re
import sys
from collections import OrderedDict, defaultdict
from pathlib import Path
from urllib.parse import quote_plus

import yaml

ROOT = Path(__file__).resolve().parent.parent
BEGIN, END = "<!-- BEGIN PAPERS -->", "<!-- END PAPERS -->"


def slug(heading: str) -> str:
    """GitHub's anchor for a heading."""
    s = heading.strip().lower()
    s = re.sub(r"[^\w\- ]", "", s, flags=re.UNICODE)
    return s.replace(" ", "-")


def venue_year(p: dict) -> tuple[str, str]:
    """Display venue (with the year once) and a link taken from a URL-valued venue, if any."""
    venue, year = str(p.get("venue") or "").strip(), str(p.get("year") or "").strip()
    url = ""
    if venue.startswith("http"):
        url, venue = venue, "Blog"
    if year and year in venue:
        return venue, url
    return " ".join(x for x in (venue, year) if x), url


def entry(p: dict) -> str:
    venue, venue_url = venue_year(p)
    link = p.get("link") or venue_url
    line = f"- **{p['title']}**"
    if venue:
        line += f" · `{venue}`"
    links = []
    if link:
        links.append(f"[Paper]({link})")
    else:  # no landing page in the bibliography: fall back to a title search
        links.append(f"[Search](https://scholar.google.com/scholar?q={quote_plus(p['title'])})")
    if p.get("code"):
        links.append(f"[Code]({p['code']})")
    line += " · " + " · ".join(links)
    if p.get("note"):
        line += f" <br><sub>{p['note']}</sub>"
    return line


def sort_key(p: dict):
    year = p.get("year") if isinstance(p.get("year"), int) else 0
    return (-year, p["title"].lower())


def figure(f: dict) -> str:
    """An optional group figure from taxonomy.yaml: {src, alt, caption}."""
    html = f'<p align="center">\n  <img src="{f["src"]}" width="92%" alt="{f["alt"]}"/>\n</p>\n'
    if f.get("caption"):
        cap = " ".join(str(f["caption"]).split())
        html += f"\n<p align=\"center\"><sub><i>{cap}</i></sub></p>\n"
    return html


def build(papers: list[dict], taxonomy: dict) -> str:
    cat_title: "OrderedDict[str, str]" = OrderedDict()
    cat_group: dict[str, str] = {}
    for r in taxonomy["categories"]:
        cat_title.setdefault(r["id"], r["title"])
        cat_group.setdefault(r["id"], r["group"])

    by_cat: dict[str, list[dict]] = defaultdict(list)
    extra: list[dict] = []
    for p in papers:
        primary = p.get("primary_override") or p.get("primary")
        if primary and primary not in cat_title:
            sys.exit(f"{p['key']}: unknown category {primary!r}")
        (by_cat[primary] if primary else extra).append(p)

    out: list[str] = []
    n_listed = sum(len(v) for v in by_cat.values())

    # GitHub adds -1, -2, ... to repeated heading anchors, in document order.
    seen: dict[str, int] = {"contents": 1}
    anchors: dict[str, str] = {}

    def anchor(kind: str, ident: str, title: str) -> None:
        base = slug(title)
        n = seen.get(base, 0)
        seen[base] = n + 1
        anchors[f"{kind}:{ident}"] = base if n == 0 else f"{base}-{n}"

    for g in taxonomy["groups"]:
        cats = [c for c in cat_title if cat_group[c] == g["id"] and by_cat.get(c)]
        if cats:
            anchor("g", g["id"], g["title"])
            if len(cats) > 1:  # a group with one category gets no subheading
                for c in cats:
                    anchor("c", c, cat_title[c])

    # Table of contents (compact survey navigation table)
    out.append("## Contents\n")
    out.append(f"**{n_listed + len(extra)} papers**, each listed once under the survey section that discusses it most "
               "specifically (sorted newest first within each section).\n")
    out.append("| Survey | Section | Subtopics | Papers |")
    out.append("|:--:|:--|:--|--:|")
    for g in taxonomy["groups"]:
        cats = [c for c in cat_title if cat_group[c] == g["id"] and by_cat.get(c)]
        if not cats:
            continue
        n = sum(len(by_cat[c]) for c in cats)
        sec_link = f"[**{g['title']}**](#{anchors['g:' + g['id']]})"
        if len(cats) > 1:
            sub = " · ".join(f"[{cat_title[c]}](#{anchors['c:' + c]}) ({len(by_cat[c])})" for c in cats)
        else:
            sub = "—"
        out.append(f"| `{g['survey']}` | {sec_link} | {sub} | {n} |")
    if extra:
        out.append(f"| — | [**Additional References**](#additional-references) | Uncited bibliography entries | {len(extra)} |")
    out.append("")

    for g in taxonomy["groups"]:
        cats = [c for c in cat_title if cat_group[c] == g["id"] and by_cat.get(c)]
        if not cats:
            continue
        out.append(f"## {g['title']}\n")
        blurb = " ".join(str(g.get("blurb", "")).split())
        out.append(f"> **Survey {g['survey']}**" + (f" · {blurb}" if blurb else "") + "\n")
        if g.get("figure"):
            out.append(figure(g["figure"]))
        for c in cats:
            if len(cats) > 1:
                out.append(f"### {cat_title[c]}\n")
            out.extend(entry(p) for p in sorted(by_cat[c], key=sort_key))
            out.append("")
        out.append('<p align="right"><a href="#contents">↑ Back to top</a></p>\n')

    if extra:
        out.append("## Additional References\n")
        out.append("Papers in the survey's bibliography that are not tied to a single section.\n")
        out.append(f"<details>\n<summary>Show {len(extra)} papers</summary>\n")
        out.extend(entry(p) for p in sorted(extra, key=sort_key))
        out.append("\n</details>\n")
    return "\n".join(out).rstrip() + "\n"


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true", help="fail if README.md is not up to date")
    args = ap.parse_args()

    papers = yaml.safe_load((ROOT / "papers.yaml").read_text(encoding="utf-8"))
    taxonomy = yaml.safe_load((ROOT / "taxonomy.yaml").read_text(encoding="utf-8"))
    readme_path = ROOT / "README.md"
    readme = readme_path.read_text(encoding="utf-8")
    if BEGIN not in readme or END not in readme:
        sys.exit(f"README.md must contain {BEGIN} and {END}")
    head, rest = readme.split(BEGIN, 1)
    _, tail = rest.split(END, 1)
    new = f"{head}{BEGIN}\n\n{build(papers, taxonomy)}\n{END}{tail}"

    if args.check:
        if new != readme:
            sys.exit("README.md is out of date. Run: python scripts/render.py")
        print("README.md is up to date")
        return
    readme_path.write_text(new, encoding="utf-8")
    print(f"README.md updated ({len(papers)} papers)")


if __name__ == "__main__":
    main()
