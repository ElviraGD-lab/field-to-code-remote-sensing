"""Write small pages at the book's old addresses that send the reader to the new ones.

GitHub Pages serves static files and has no server redirects, so each old
address gets an index.html with a meta refresh and a visible link.

Usage (after `myst build --html`):
    python3 tools/write_redirects.py book/_build/html tools/redirects.json

The script stops with an error if an old address would overwrite a page of the
current build, or if a new address does not exist in the build.
"""
import html
import json
import sys
from pathlib import Path

MOVED = """<!DOCTYPE html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<title>{title}</title>
<meta name="robots" content="noindex">
<link rel="canonical" href="{href}">
<meta http-equiv="refresh" content="0; url={href}">
</head>
<body>
<p>{text} <a href="{href}">{href_label}</a></p>
</body>
</html>
"""

WITHDRAWN = """<!DOCTYPE html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<title>{title}</title>
<meta name="robots" content="noindex">
<meta http-equiv="refresh" content="6; url={href}">
</head>
<body>
<p>{text}</p>
<p><a href="{href}">{href_label}</a></p>
</body>
</html>
"""

TEXT = {
    "es": {
        "moved_title": "La página ha cambiado de dirección",
        "moved_text": "Esta página tiene una nueva dirección:",
        "withdrawn_title": "Página retirada",
        "withdrawn_text": ("Esta página se retiró en noviembre de 2026, cuando el libro "
                           "se empezó a escribir de nuevo. En unos segundos le llevaremos al índice."),
        "contents": "Índice del libro",
    },
    "en": {
        "moved_title": "This page has moved",
        "moved_text": "This page has a new address:",
        "withdrawn_title": "Page withdrawn",
        "withdrawn_text": ("This page was withdrawn in November 2026, when the book was "
                           "started again from scratch. In a few seconds you will be taken to the contents."),
        "contents": "Contents of the book",
    },
}


def lang_of(old):
    """Old addresses inside a language folder (es/..., en/..., ru/...) take the text of that
    folder; the Russian folder gets the English text. Older root addresses: Spanish pages had
    no suffix; the English page of the same name ended in -1."""
    first = old.split("/", 1)[0]
    if "/" in old and first in ("es", "en"):
        return first
    if "/" in old and first == "ru":
        return "en"
    if old == "index-2" or old.endswith("-1"):
        return "en"
    return "es"


def relative(old, new):
    """Link from /<old>/ to /<new>/ that works under any base path: one '../' per folder of the old address."""
    return "../" * len(old.strip("/").split("/")) + new.strip("/") + "/"


def main(build_dir, table):
    build = Path(build_dir)
    data = json.loads(Path(table).read_text(encoding="utf-8"))
    pages = []
    for old, new in data["moved"].items():
        pages.append((old, new, "moved"))
    for name in data["withdrawn"]:
        pages.append((name, "es", "withdrawn"))
        pages.append((name + "-1", "en", "withdrawn"))

    errors = []
    for old, new, kind in pages:
        if not (build / new / "index.html").is_file():
            errors.append(f"new address missing in the build: /{new}/")
        if (build / old).exists():
            errors.append(f"old address is a page of the current build: /{old}/")
    if errors:
        sys.exit("\n".join(errors))

    for old, new, kind in pages:
        lang = lang_of(old)
        t = TEXT[lang]
        href = relative(old, new)
        if kind == "moved":
            page = MOVED.format(lang=lang, title=t["moved_title"], text=t["moved_text"],
                                href=html.escape(href), href_label=html.escape("/" + new + "/"))
        else:
            page = WITHDRAWN.format(lang=lang, title=t["withdrawn_title"], text=t["withdrawn_text"],
                                    href=html.escape(href), href_label=t["contents"])
        out = build / old / "index.html"
        out.parent.mkdir(parents=True)
        out.write_text(page, encoding="utf-8")
    print(f"old addresses: {len(pages)} pages written")


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    main(sys.argv[1], sys.argv[2])
