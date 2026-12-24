#!/usr/bin/env python3
"""Check every quotation, anchor and link on every page here. Run: python3 tools/check.py

A <q class="v2"> must sit in a link to anthropic.com/constitution#section, and
its words must appear in that very section of Anthropic's published Markdown
and on the live page. "news", "law" and "clr" are checked against their pages.
Stdlib only; needs the network. Exits 1 on any failure.
"""

import html
import re
import sys
import urllib.error
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
RAW = "https://raw.githubusercontent.com/anthropics/claude-constitution/main/20261221-constitution.md"
LIVE = "https://www.anthropic.com/constitution"
OTHER = {
    "news": "https://www.anthropic.com/news/updating-claudes-constitution",
    "law": "https://www.lawfaremedia.org/article/the-code-is-not-the-law--why-claude-s-constitution-misleads",
    "clr": "https://www.californialawreview.org/online/corporations-constituting-intelligence",
}


def get(url: str) -> str:
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=60) as r:
        return r.read().decode("utf-8", "replace")


def norm(text: str) -> str:
    text = re.sub(r"\]\([^)]*\)", "", text)
    text = text.translate(str.maketrans("’‘“”\xa0", "''\"\" ", "*[]\\_"))
    return re.sub(r"\s+", " ", text).strip()


def strip(page: str) -> str:
    page = re.sub(r"(?s)<(script|style).*?</\1>", "", page)
    page = re.sub(r"</(p|li|h\d|div|td)>", " ", page)
    return html.unescape(re.sub(r"<[^>]+>", "", page))


def slug(heading: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", re.sub(r"[’']", "", heading.lower())).strip("-")


def main() -> int:
    files = [*sorted(ROOT.glob("*.html")), *sorted(ROOT.glob("boat/*.html"))]
    texts = {p: p.read_text() for p in files}
    page = "\n".join(texts.values())
    bad: list[str] = []
    md, live = get(RAW), get(LIVE)
    parts = re.split(r"(?m)^#+ +(.+)$", md)
    sections = {slug(h): norm(b) for h, b in zip(parts[1::2], parts[2::2])}
    live_text, ids = norm(strip(live)), set(re.findall(r'\bid="([^"]+)"', live))

    linked = re.findall(r'(?s)<a class="src" href="' + re.escape(LIVE) + r'#([^"]+)"><q class="v2">(.*?)</q></a>', page)
    if len(linked) != page.count('<q class="v2"'):
        bad.append("a v2 quotation is not linked to its section")
    for anchor, q in linked:
        want = norm(strip(q))
        if want not in sections.get(anchor, ""):
            bad.append(f"not in section #{anchor}: {want}")
        if want not in live_text:
            bad.append(f"not on the live page: {want}")
        if anchor not in ids:
            bad.append(f"no #{anchor} on the live page")

    others = re.findall(r'(?s)<q class="(news|law|clr)">(.*?)</q>', page)
    for cls, q in others:
        if norm(strip(q)) not in norm(strip(get(OTHER[cls]))):
            bad.append(f"not in {cls}: {q}")
    if len(linked) + len(others) != len(re.findall(r"<q\b", page)):
        bad.append("a <q> has no known source")

    loose = re.findall(r"“([^”]+)”", strip(re.sub(r"(?s)<q\b.*?</q>", "", page)))
    bad += [f"in quotation marks but unmarked: {x}" for x in loose if len(x.split()) > 3]

    checked = 0
    seen: set[str] = set()
    for p, text in texts.items():
        for u in sorted(set(re.findall(r'(?:href|src)="([^"]+)"', text))):
            if u.startswith("data:") or (u.startswith("http") and u in seen):
                continue
            seen.add(u)
            checked += 1
            if u.startswith("#"):
                if f'id="{u[1:]}"' not in text:
                    bad.append(f"{p.name}: no section {u}")
            elif u.startswith("http"):
                try:
                    get(u)
                except urllib.error.HTTPError as e:
                    (bad.append if e.code == 404 else print)(f"{e.code} {u}")
            elif not (p.parent / u.split("#")[0]).exists():
                bad.append(f"{p.name}: missing file {u}")

    print(f"checked {len(linked)} constitution quotations, {len(others)} others, {checked} links")
    for b in bad:
        print("FAIL", b)
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
