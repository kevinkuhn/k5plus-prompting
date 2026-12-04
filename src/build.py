#!/usr/bin/env python3
"""Baut die drei Kursdecks (Beginner, Intermediate, Advanced).

Ausgaben (ins Repository-Root, bereit für GitHub Pages)
  index.html                       Startseite mit den drei Stufen
  <deck>/index.html, <slug>.html   Ein Deck pro Stufe; gemeinsame Dateien in assets/
  glossar.html                     Das Glossar aller Stufen; dieselbe Seite steht auch in jedem Deck
  <deck>/print.html                Alle Seiten untereinander (Vorlage für das PDF)
  <deck>/ki-prompting-<deck>.md    Folieninhalt als Markdown (für das eigene KI-Tool)
  <deck>/<deck>.pdf                Handout (nur mit --pdf, braucht Chrome)

Aufruf: python3 src/build.py [--pdf]
"""
import html
import os
from html.parser import HTMLParser
import re
import shutil
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
from decks import SITE, DECKS, CHAPTERS  # noqa: E402
from sources import SOURCES  # noqa: E402
from abteilungen import ABTEILUNGEN, BEISPIELE  # noqa: E402

ROMAN = ["I", "II", "III", "IV", "V", "VI", "VII", "VIII"]

FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com">'
         '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=League+Spartan:wght@300;400;500;600;700;800'
         '&family=IBM+Plex+Mono:wght@400;500&display=swap">')


def read(path):
    with open(path, encoding="utf-8") as f:
        return f.read()


def write(path, text):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)


def plain(title):
    """Titel ohne <em>-Auszeichnung (für <title>, Navigation, Inhaltsverzeichnis)."""
    return re.sub(r"<[^>]+>", "", title)


# Schweizer Typografie: Gedankenstrich mit Abstand als Halbgeviertstrich, kein ß
_TAG = re.compile(r"<[^>]+>")


def normalize_de(fragment):
    out, pos = [], 0
    for m in _TAG.finditer(fragment):
        text = fragment[pos:m.start()]
        out.append(text.replace(" — ", " – ").replace("—", "–").replace("ß", "ss"))
        out.append(m.group(0))
        pos = m.end()
    out.append(fragment[pos:].replace(" — ", " – ").replace("—", "–").replace("ß", "ss"))
    return "".join(out)


# ---------------------------------------------------------------------------
# deck sequence
# ---------------------------------------------------------------------------
def sequence(deck):
    """Alle Seiten eines Decks in Reihenfolge: Titel, je Teil eine Trennseite plus Kapitel, Quellen, Glossar, Dank."""
    seq = [{"slug": "index", "title": plain(deck["title"]), "short": "Start", "kind": "cover", "part": None}]
    num = 0
    for pi, part in enumerate(deck["parts"]):
        if part.get("divider", True):
            seq.append({"slug": f"teil-{pi + 1}", "title": part["title"], "short": part["title"],
                        "kind": "divider", "part": pi, "sub": part.get("sub", "")})
        for slug in part["chapters"]:
            if slug not in CHAPTERS:
                raise SystemExit(f'{deck["id"]}: Kapitel «{slug}» fehlt in decks.CHAPTERS')
            c = dict(CHAPTERS[slug], slug=slug, part=pi)
            c.setdefault("kind", "chapter")
            c.setdefault("short", plain(c["title"]))
            if c["kind"] == "chapter" or c.get("numbered"):  # "numbered": freie Seite, die wie eine Folie mitzählt
                num += 1
                c["num"] = num
            seq.append(c)
    seq.append({"slug": "quellen", "title": "Quellen", "short": "Quellen", "kind": "sources", "part": None})
    seq.append(dict(CHAPTERS["glossar"], slug="glossar", short="Glossar", part=None))
    seq.append({"slug": "danke", "title": "Vielen Dank", "short": "Danke", "kind": "closing", "part": None})
    return seq


GLOSSARY = "glossar"  # in jedem Deck dieselbe Seite, dazu einmal im Root


def href_for(slug):
    return f"{slug}.html"


def resolve(fragment, deck_slugs, cited, where=""):
    """[[ref:a,b]] -> Fussnoten-Links (öffnen die Quelle in neuem Tab); href="@slug" -> Link im Deck (fehlt die Seite im Deck, bleibt nur der Text)."""
    urls = {s["id"]: s.get("url") for s in SOURCES}
    known = set(urls)
    missing = []

    def ref_sub(m):
        parts = []
        for rid in [x.strip() for x in m.group(1).split(",")]:
            if rid not in known:
                missing.append(rid)
                continue
            if rid not in cited:
                cited.append(rid)
            n = cited.index(rid) + 1
            # Direkt zur Quelle in einem neuen Tab: so bleibt die Folie stehen. Ohne URL zur Quellenseite.
            if urls[rid]:
                parts.append(f'<a href="{html.escape(urls[rid], quote=True)}" target="_blank" rel="noopener" '
                             f'title="Quelle {n} in neuem Tab öffnen">{n}</a>')
            else:
                parts.append(f'<a href="quellen.html#src-{rid}" title="Quelle {n}">{n}</a>')
        return '<sup class="ref">' + ", ".join(parts) + "</sup>"

    fragment = re.sub(r"\[\[ref:([^\]]+)\]\]", ref_sub, fragment)
    if missing:
        raise SystemExit(f"{where}: unbekannte Quellen {missing}")

    def link_sub(m):
        slug, anchor, text = m.group(1), m.group(2), m.group(3)
        if slug not in deck_slugs:
            return text
        return f'<a href="{href_for(slug)}{"#" + anchor if anchor else ""}">{text}</a>'

    fragment = re.sub(r'<a href="@([a-z0-9-]+)(?:#([a-zA-Z0-9_-]+))?">([\s\S]*?)</a>', link_sub, fragment)
    return fragment.replace('src="img/', 'src="../assets/img/')


def expand(text, deck_id, where=""):
    """Bausteine in einem Kapitel: <!-- include:name --> (content/_name.html, Blöcke mit data-decks nur in den
    genannten Stufen; mit first=x steht content/_x.html als erste Übung davor), {{abt:picker}} (Auswahl der Abteilung) und {{abt:feld}} (Beispiele je Abteilung)."""
    def include(m):
        inc = read(os.path.join(HERE, "content", f"_{m.group(1)}.html"))
        if m.group(2):  # first=name: eigene erste Übung der Seite, dafür ohne Titel und Einleitung
            inc = re.sub(r"<!-- head -->[\s\S]*?<!-- /head -->\n", "", inc)
            inc = inc.replace('class="wx-list"', 'class="wx-list first"')
            inc = inc.replace("<!-- first -->\n", read(os.path.join(HERE, "content", f"_{m.group(2)}.html")))
        inc = inc.replace("<!-- head -->\n", "").replace("<!-- /head -->\n", "").replace("<!-- first -->\n", "")

        def keep(b):
            return re.sub(r' data-decks="[^"]*"', "", b.group(0), count=1) if deck_id in b.group(1).split() else ""
        return re.sub(r'<details class="wx" data-decks="([^"]*)">[\s\S]*?\n</details>\n', keep, inc)

    text = re.sub(r"<!-- include:([a-z0-9-]+)(?: first=([a-z0-9-]+))? -->", include, text)

    def abt(m):
        key = m.group(1)
        if key == "picker":
            btns = "".join(f'<button type="button" data-value="{i}" aria-pressed="{"true" if n == 0 else "false"}">{label}</button>'
                           for n, (i, label) in enumerate(ABTEILUNGEN))
            return ('<div class="abt" data-widget="dept"><p class="k">Deine Abteilung</p>'
                    f'<div class="abt-opts" role="group" aria-label="Abteilung wählen">{btns}</div>'
                    '<p class="abt-hint">Die Beispiele auf den Übungsseiten passen sich an. Die Wahl bleibt auf diesem Gerät gespeichert.</p></div>')
        if key not in BEISPIELE:
            raise SystemExit(f"{where}: unbekanntes Feld {{{{abt:{key}}}}}")
        missing = [i for i, _ in ABTEILUNGEN if i not in BEISPIELE[key]]
        if missing:
            raise SystemExit(f"abteilungen.py: Feld «{key}» fehlt für {missing}")
        return '<div class="abt-var">' + "".join(
            f'<p data-dept="{i}"><b class="abt-l">{label}:</b> {BEISPIELE[key][i]}</p>' for i, label in ABTEILUNGEN) + "</div>"

    return re.sub(r"\{\{abt:([a-z-]+)\}\}", abt, text)


def fragment_for(slug, deck_slugs, cited, deck_id):
    if slug == GLOSSARY:  # in allen Stufen gleich: alle Begriffe
        return glossary_fragment(levels=True)
    path = os.path.join(HERE, "content", CHAPTERS[slug].get("file", slug) + ".html")
    text = expand(read(path).replace("{{deck}}", deck_id), deck_id, slug)
    return normalize_de(resolve(text, deck_slugs, cited, slug))


def glossary_fragment(levels=False):
    """Das Glossar: alle Begriffe aller Stufen aus content/glossar.html.

    Ein Begriff pro Zeile; data-decks nennt die Stufen, in denen er vorkommt. Mit levels=True
    steht das als kleine Marke neben dem Begriff (und ist über das Suchfeld auffindbar)."""
    names = {d["id"]: d["level"] for d in DECKS}

    def mark(m):
        chips = "".join(f"<span>{names[x]}</span>" for x in m.group(1).split() if x in names)
        return f'><dt>{m.group(2)} <span class="gl-lv">{chips}</span></dt>' if levels else f'><dt>{m.group(2)}</dt>'

    text = re.sub(r' data-decks="([^"]*)"><dt>(.*?)</dt>', mark, read(os.path.join(HERE, "content", "glossar.html")))
    if 'data-decks' in text:
        raise SystemExit("glossar: jede Zeile braucht data-decks direkt vor <dt>")
    return normalize_de(text)


# ---------------------------------------------------------------------------
# page pieces
# ---------------------------------------------------------------------------
def toc_html(deck, seq, current_slug=None):
    out = ['<dialog class="toc" aria-label="Inhalt">', '<div class="toc-head">', '<h2>Inhalt</h2>',
           '<button class="toc-close" aria-label="Schliessen">×</button></div>', '<div class="toc-grid">']
    for pi, part in enumerate(deck["parts"]):
        out.append(f'<div class="toc-part"><h3>{part["title"]}</h3><ol>')
        for item in seq:
            if item["part"] != pi or item["kind"] == "divider":
                continue
            cur = ' aria-current="page"' if item["slug"] == current_slug else ""
            n = f'{item["num"]:02d}' if item.get("num") else "·"
            out.append(f'<li><a href="{href_for(item["slug"])}"{cur}><span class="n">{n}</span><span>{item["short"]}</span></a></li>')
        out.append("</ol></div>")
    out.append('<div class="toc-part"><h3>Mehr</h3><ol>')
    for slug, label in (("index", "Titelseite"), ("quellen", "Quellen"), ("glossar", "Glossar"), ("danke", "Kontakt")):
        out.append(f'<li><a href="{href_for(slug)}"><span class="n">·</span><span>{label}</span></a></li>')
    out.append('<li><a href="../index.html"><span class="n">·</span><span>Alle drei Stufen</span></a></li>')
    out.append("</ol></div></div></dialog>")
    return "".join(out)


def top_html(deck, crumb="", progress=0):
    return ('<header class="top"><div class="top-row"><div class="top-left">'
            f'<a class="home" href="index.html">{SITE["title"]} · {deck["level"]}</a>'
            f'<span class="crumb">{crumb}</span></div>'
            '<div class="top-right">'
            '<button type="button" class="btn-ghost toc-btn" aria-haspopup="dialog">Inhalt</button>'
            f'</div></div><div class="progress"><span style="width:{progress}%"></span></div></header>')


def nav_html(prev=None, nxt=None, count=""):
    def link(cls, item, k):
        if item is None:
            return f'<a class="{cls} ph"><span class="k">{k}</span><span class="t"></span></a>'
        return (f'<a class="{cls}" href="{href_for(item["slug"])}"><span class="k">{k}</span>'
                f'<span class="t">{item["short"]}</span></a>')
    return ('<footer class="nav"><div class="nav-row">'
            + link("prev", prev, "← Zurück")
            + f'<span class="count">{count}</span>'
            + link("next", nxt, "Weiter →")
            + "</div></footer>")


def eyebrow(deck, item):
    part = deck["parts"][item["part"]]["title"] if item.get("part") is not None else ""
    n = f'<span class="n">{item["num"]:02d}</span>' if item.get("num") else ""
    return f'<div class="eyebrow"><span>{part}</span>{n}</div>'


def cover_body(deck, seq):
    return ('<div class="cover-photo"><img src="../assets/img/team.jpg" alt="">'
            '<img class="cover-logo" src="../assets/img/logo-white.png" alt="Gopf"></div>'
            '<div class="cover-text">'
            f'<div class="eyebrow"><span>{deck["kicker"]}</span></div>'
            f'<h1>{deck["title"]}</h1>'
            f'<p class="cover-date">{deck["date"]}</p>'
            f'<a class="start" href="{href_for(seq[1]["slug"])}">Los geht’s <span aria-hidden="true">→</span></a>'
            '<p class="cover-hint">Weiter mit <kbd>→</kbd>, zurück mit <kbd>←</kbd>. Jede Seite hat unten ein «Mehr lesen».</p>'
            '</div>')


def closing_body(deck):
    c = SITE["contact"]
    return ('<h1>Vielen Dank, dass du mit dabei warst!</h1>'
            '<div class="closing-row">'
            '<img class="closing-photo" src="../assets/img/kevin-round.jpg" alt="Kevin Kuhn">'
            '<img class="closing-qr" src="../assets/img/qr.png" alt="QR-Code zum Kontakt">'
            f'<div class="closing-contact"><p><b>{c["name"]}</b></p><p>{c["phone"]}<br>'
            f'<a href="mailto:{c["mail"]}">{c["mail"]}</a></p>'
            '<p class="closing-icons">'
            + (f'<a href="{c["linkedin"]}"><img src="../assets/img/linkedin.png" alt="LinkedIn"></a>' if c["linkedin"] else "")
            + f'<a href="mailto:{c["mail"]}"><img src="../assets/img/mail.png" alt="E-Mail"></a>'
            '<img class="closing-logo" src="../assets/img/logo-dark.png" alt="Gopf"></p></div>'
            '</div>'
            '<p class="closing-links"><a href="index.html">Zurück zum Anfang</a> · <a href="../index.html">Alle drei Stufen</a></p>')


def sources_body(cited):
    if not cited:
        return '<p class="intro">Dieses Deck zitiert keine externen Quellen.</p>'
    by_id = {s["id"]: s for s in SOURCES}
    out = ['<p class="intro">Zahlen und Aussagen in den Kapiteln verweisen auf diese Quellen. Titel stehen in der Originalsprache.</p>',
           '<div class="sources"><ol>']
    for n, rid in enumerate(cited, 1):
        s = by_id[rid]
        out.append(f'<li id="src-{rid}"><span class="n">{n}</span><span>{html.escape(s["text"])} '
                   f'<a href="{html.escape(s["url"])}" target="_blank" rel="noopener">{html.escape(s["url"])}</a></span></li>')
    out.append("</ol></div>")
    return "".join(out)


def article_html(deck, item, i, seq, cited, bodies):
    slug, kind = item["slug"], item["kind"]
    prev = seq[i - 1] if i > 0 else None
    nxt = seq[i + 1] if i + 1 < len(seq) else None
    attrs = {
        "id": slug, "data-title": plain(item["title"]),
        "data-prev": href_for(prev["slug"]) if prev else "",
        "data-next": href_for(nxt["slug"]) if nxt else "",
    }
    if item.get("num"):
        attrs["data-num"] = f'{item["num"]:02d}'
    attr_s = " ".join(f'{k}="{html.escape(str(v), quote=True)}"' for k, v in attrs.items())

    if kind == "cover":
        return f'<article class="cover" {attr_s}>{cover_body(deck, seq)}</article>'
    if kind == "divider":
        sub = f'<p>{item["sub"]}</p>' if item.get("sub") else ""
        return f'<article class="divider" {attr_s}><div class="divider-in"><h1>{item["title"]}</h1>{sub}</div></article>'
    if kind == "closing":
        return f'<article class="page closing" {attr_s}>{closing_body(deck)}</article>'
    if kind == "sources":
        return f'<article class="page" {attr_s}><h1>Quellen</h1>{sources_body(cited)}</article>'
    frag = bodies[slug]
    if kind == "page":
        head = eyebrow(deck, item) if item.get("part") is not None else ""
        return f'<article class="page" {attr_s}>{head}<h1>{item["title"]}</h1>{frag}</article>'
    if "<!-- /slide -->" not in frag:
        raise SystemExit(f"{slug}: Fragment braucht <!-- /slide --> nach dem Lead")
    lead, rest = frag.split("<!-- /slide -->", 1)
    fig_m = re.search(r"<figure[\s\S]*?</figure>", rest)
    if not fig_m:
        raise SystemExit(f"{slug}: Fragment braucht eine <figure>")
    figure = fig_m.group(0)
    notes_m = re.search(r'<div class="slide-notes">[\s\S]*?</div>', rest)
    notes = notes_m.group(0) if notes_m else ""
    more = rest.replace(figure, "", 1).replace(notes, "", 1)
    head = f'{eyebrow(deck, item)}<header class="slide"><h1>{item["title"]}</h1>{lead}</header>'
    cls = "chapter wide" if item.get("wide") else "chapter"
    return (f'<article class="{cls}" {attr_s}><div class="col-text">{head}{notes}</div>'
            f'<div class="col-fig">{figure}</div>{more}</article>')


# ---------------------------------------------------------------------------
# Markdown-Export: der Text aller Folien in einer Datei
# ---------------------------------------------------------------------------
class _ToMarkdown(HTMLParser):
    """Wandelt ein Folien-Fragment in Markdown um. Interaktive Figuren haben keinen Text und fallen weg."""
    SKIP = {"script", "style", "svg", "button", "input", "select", "textarea", "img"}
    BLOCK = {"p", "div", "section", "figure", "figcaption", "dl", "dd", "blockquote", "summary", "details", "header"}

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.out, self.skip, self.pre, self.lists, self.href = [], 0, False, [], []

    def _nl(self, n=2):
        text = "".join(self.out).rstrip(" ")
        have = len(text) - len(text.rstrip("\n"))
        self.out = [text + "\n" * max(0, n - have)] if text else []

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag in self.SKIP or "hidden" in a:
            self.skip += 1
            return
        if self.skip:
            if tag not in ("br", "hr", "input", "img"):
                self.skip += 1
            return
        if tag == "pre":
            self._nl(); self.out.append("```\n"); self.pre = True
        elif tag in ("h2", "h3", "h4"):
            self._nl(); self.out.append("#### ")
        elif tag == "dt":
            self._nl(); self.out.append("**")
        elif tag in ("ul", "ol"):
            self._nl(1 if self.lists else 2); self.lists.append([tag, 0])
        elif tag == "li":
            self._nl(1)
            kind = self.lists[-1] if self.lists else ["ul", 0]
            kind[1] += 1
            self.out.append("  " * (len(self.lists) - 1) + (f"{kind[1]}. " if kind[0] == "ol" else "- "))
        elif tag in ("b", "strong"):
            self.out.append("**")
        elif tag in ("em", "i"):
            self.out.append("*")
        elif tag == "kbd":
            self.out.append("`")
        elif tag == "br":
            self.out.append("\n" if self.pre else " ")
        elif tag == "a":
            self.href.append(a.get("href", "")); self.out.append("[")
        elif tag == "sup":
            self.out.append(" (Quelle ")
        elif tag in self.BLOCK:
            self._nl()

    def handle_endtag(self, tag):
        if self.skip:
            self.skip -= 1
            return
        if tag == "pre":
            self._nl(1); self.out.append("```\n\n"); self.pre = False
        elif tag in ("h2", "h3", "h4"):
            self._nl()
        elif tag == "dt":
            self.out.append("**"); self._nl(1)
        elif tag in ("ul", "ol"):
            if self.lists:
                self.lists.pop()
            self._nl(2 if not self.lists else 1)
        elif tag in ("b", "strong"):
            self.out.append("**")
        elif tag in ("em", "i"):
            self.out.append("*")
        elif tag == "kbd":
            self.out.append("`")
        elif tag == "a":
            href = self.href.pop() if self.href else ""
            self.out.append(f"]({href})" if href.startswith("http") else "]")
        elif tag == "sup":
            self.out.append(")")
        elif tag in self.BLOCK:
            self._nl()

    def handle_data(self, data):
        if self.skip:
            return
        if self.pre:
            self.out.append(data)
        else:
            text = re.sub(r"\s+", " ", data)
            if text.strip() or (self.out and not self.out[-1].endswith(("\n", " "))):
                self.out.append(text)

    def result(self):
        text = "".join(self.out)
        text = re.sub(r"\[([^\]\[]*)\](?!\()", r"\1", text)      # Links ohne Ziel: nur der Text
        text = re.sub(r"\*\*\s*\*\*", "", text)
        text = re.sub(r"[ \t]+\n", "\n", text)
        return re.sub(r"\n{3,}", "\n\n", text).strip()


def to_markdown(fragment):
    parser = _ToMarkdown()
    parser.feed(fragment.replace("<!-- /slide -->", ""))
    return parser.result()


def build_markdown(deck, seq, cited, bodies):
    """Schreibt <deck>/ki-prompting-<deck>.md: Titel, Teile, Folientext, Quellen."""
    by_id = {s["id"]: s for s in SOURCES}
    site = f'{SITE["title"]} · {deck["level"]}'
    out = [f'# {plain(deck["title"])}', f'{SITE["kicker"]} · {deck["kicker"]}. {deck["date"]}.',
           "Der Text aller Folien dieser Schulung. Interaktive Figuren sind nur online sichtbar."]
    for item in seq:
        kind = item["kind"]
        if kind == "divider":
            out.append(f'## {plain(item["title"])}')
            if item.get("sub"):
                out.append(item["sub"])
        elif kind in ("chapter", "page"):
            body = to_markdown(glossary_fragment() if item["slug"] == GLOSSARY else bodies[item["slug"]])
            num = f'{item["num"]:02d} · ' if item.get("num") else ""
            out.append(f'### {num}{plain(item["title"])}')
            if body:
                out.append(body)
        elif kind == "sources" and cited:
            out.append("## Quellen")
            out.append("\n".join(f'{n}. {by_id[rid]["text"]} {by_id[rid].get("url", "")}'.rstrip()
                                 for n, rid in enumerate(cited, 1)))
    name = f'ki-prompting-{deck["id"]}.md'
    write(os.path.join(ROOT, deck["id"], name), normalize_de("\n\n".join(out)) + "\n")
    return name


# ---------------------------------------------------------------------------
# assembly
# ---------------------------------------------------------------------------
def css_all():
    parts = [read(os.path.join(HERE, "assets", n)) for n in ("style.css", "widgets.css", "blocks.css")]
    wdir = os.path.join(HERE, "widgets")
    for name in sorted(os.listdir(wdir)):
        if name.endswith(".css"):
            parts.append(f"/* ---- {name} ---- */\n" + read(os.path.join(wdir, name)))
    parts.append(read(os.path.join(HERE, "assets", "skin.css")))
    return "\n".join(parts)


def widgets_js():
    parts = []
    wdir = os.path.join(HERE, "widgets")
    for name in sorted(os.listdir(wdir)):
        if name.endswith(".js"):
            parts.append(f"/* ---- {name} ---- */\n" + read(os.path.join(wdir, name)))
    return "\n".join(parts)


def head_html(title, prefix="../"):
    return ('<!DOCTYPE html><html lang="de"><head><meta charset="utf-8">'
            '<meta name="viewport" content="width=device-width, initial-scale=1">'
            f'<title>{html.escape(title)}</title>{FONTS}'
            f'<link rel="stylesheet" href="{prefix}assets/style.css"></head>')


def build_assets():
    adir = os.path.join(ROOT, "assets")
    os.makedirs(os.path.join(adir, "img"), exist_ok=True)
    write(os.path.join(adir, "style.css"), css_all())
    shutil.copy(os.path.join(HERE, "assets", "app.js"), os.path.join(adir, "app.js"))
    write(os.path.join(adir, "widgets.js"), widgets_js())
    for name in os.listdir(os.path.join(HERE, "img")):
        shutil.copy(os.path.join(HERE, "img", name), os.path.join(adir, "img", name))


def crumb_for(deck, item):
    if item.get("part") is None:
        return ""
    return deck["parts"][item["part"]]["title"]


def build_deck(deck):
    seq = sequence(deck)
    slugs = {it["slug"] for it in seq}
    out_dir = os.path.join(ROOT, deck["id"])
    if os.path.isdir(out_dir):
        shutil.rmtree(out_dir)
    cited, bodies = [], {}
    for it in seq:  # erst alle Fragmente, damit die Quellenseite alle Zitate kennt
        if it["kind"] in ("chapter", "page"):
            bodies[it["slug"]] = fragment_for(it["slug"], slugs, cited, deck["id"])
    site = f'{SITE["title"]} · {deck["level"]}'
    n_seq = len(seq) - 1
    arts = []
    for i, item in enumerate(seq):
        art = article_html(deck, item, i, seq, cited, bodies)
        arts.append(art)
        prev = seq[i - 1] if i > 0 else None
        nxt = seq[i + 1] if i + 1 < len(seq) else None
        progress = round(i / n_seq * 100)
        title = site if item["kind"] == "cover" else f'{plain(item["title"])} – {site}'
        page = (head_html(title)
                + f'<body data-mode="multi" data-deck="{deck["id"]}" data-kind="{item["kind"]}" data-site="{html.escape(site)}"><div class="app-root">'
                + '<a class="skip" href="#main">Zum Inhalt springen</a>'
                + top_html(deck, crumb_for(deck, item), progress)
                + f'<main id="main">{art}</main>'
                + nav_html(prev, nxt, f"{i + 1} / {len(seq)}")
                + '</div>' + toc_html(deck, seq, item["slug"])
                + '<script src="../assets/app.js"></script><script src="../assets/widgets.js"></script></body></html>')
        write(os.path.join(out_dir, item["slug"] + ".html"), page)
    # Druckversion: alle Seiten untereinander, «Mehr lesen» aufgeklappt
    printed = "".join(arts).replace('<details class="more">', '<details class="more" open>').replace('<details class="wx">', '<details class="wx" open>')
    write(os.path.join(out_dir, "print.html"),
          head_html(site) + f'<body data-mode="print" data-deck="{deck["id"]}" data-site="{html.escape(site)}"><div class="app-root">'
          f'<main id="main">{printed}</main></div>'
          '<script src="../assets/app.js"></script><script src="../assets/widgets.js"></script></body></html>')
    build_markdown(deck, seq, cited, bodies)
    n_ch = sum(1 for it in seq if it["kind"] == "chapter")
    print(f'{deck["id"]}: {len(seq)} Seiten, davon {n_ch} Kapitel, {len(cited)} Quellen')


def build_home():
    cards = []
    for d in DECKS:
        fits = "".join(f"<li>{x}</li>" for x in d["fits"])
        tag, go = ("a", "Zum Deck →") if d["ready"] else ("div", "Folgt in Kürze")
        cards.append(f'<{tag} class="level" href="{d["id"]}/index.html"><p class="k">Stufe {d["stufe"]}</p>'
                     f'<h2>{d["level"]}</h2><ul>{fits}</ul>'
                     f'<p class="k">Das nehme ich mit</p><p class="take">{d["take"]}</p>'
                     f'<span class="go">{go}</span></{tag}>')
    page = (head_html(SITE["title"], prefix="")
            + f'<body data-mode="multi" data-kind="home" data-site="{html.escape(SITE["title"])}"><div class="app-root">'
            '<main id="main"><article class="home-page">'
            '<img class="home-logo" src="assets/img/logo-dark.png" alt="Gopf">'
            f'<div class="eyebrow"><span>{SITE["kicker"]}</span></div>'
            f'<h1>{SITE["headline"]}</h1><p class="lead">{SITE["subtitle"]}</p>'
            f'<div class="levels">{"".join(cards)}</div>'
            f'<p class="home-more"><a href="{GLOSSARY}.html">Glossar: alle Fachbegriffe der drei Stufen</a></p>'
            '</article></main></div></body></html>')
    write(os.path.join(ROOT, "index.html"), normalize_de(page))


def build_glossary():
    """glossar.html im Root: alle Begriffe, ein Suchfeld. Kommt jemand aus einem Deck, führt «Zurück» dorthin."""
    decks = "".join(f'<a class="btn-ghost" href="{d["id"]}/index.html">{d["level"]}</a>' for d in DECKS if d["ready"])
    page = (head_html(f'Glossar – {SITE["title"]}', prefix="")
            + f'<body data-mode="multi" data-kind="page" data-site="{html.escape(SITE["title"])}"><div class="app-root">'
            '<a class="skip" href="#main">Zum Inhalt springen</a>'
            '<header class="top"><div class="top-row"><div class="top-left">'
            f'<a class="home" href="index.html">{SITE["title"]}</a><span class="crumb">Glossar</span></div>'
            f'<div class="top-right gl-decks">{decks}</div></div><div class="progress"></div></header>'
            f'<main id="main"><article class="page" id="{GLOSSARY}" data-title="Glossar">'
            '<p class="gl-back-row"><a class="gl-back" href="index.html">← Zurück</a></p>'
            f'<h1>Glossar</h1>{glossary_fragment(levels=True)}</article></main></div>'
            '<script src="assets/app.js"></script><script src="assets/widgets.js"></script></body></html>')
    write(os.path.join(ROOT, GLOSSARY + ".html"), page)


CHROME_CANDIDATES = [
    "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
    "google-chrome", "google-chrome-stable", "chromium", "chromium-browser",
]


def build_pdf(deck):
    chrome = next((c for c in CHROME_CANDIDATES if shutil.which(c) or os.path.exists(c)), None)
    if not chrome:
        raise SystemExit("PDF: Google Chrome oder Chromium nicht gefunden")
    ddir = os.path.join(ROOT, deck["id"])
    jobs = [(f'ki-prompting-{deck["id"]}.pdf', "print.html")]
    sheet = next((s for p in deck["parts"] for s in p["chapters"] if s.endswith("spickzettel")), None)
    if sheet:
        jobs.append((f'spickzettel-{deck["id"]}.pdf', sheet + ".html"))
    for name, page in jobs:
        out = os.path.join(ddir, name)
        subprocess.run([chrome, "--headless", "--disable-gpu", "--no-pdf-header-footer",
                        "--virtual-time-budget=10000", "--run-all-compositor-stages-before-draw",
                        f"--print-to-pdf={out}", "file://" + os.path.join(ddir, page)],
                       check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        print(f"PDF: {os.path.getsize(out) / 1024:.0f} KB -> {out}")


if __name__ == "__main__":
    build_assets()
    build_home()
    build_glossary()
    for deck in DECKS:
        if not deck["ready"]:
            continue
        build_deck(deck)
        if "--pdf" in sys.argv:
            build_pdf(deck)
