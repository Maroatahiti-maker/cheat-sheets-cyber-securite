#!/usr/bin/env python3
"""Reconstruit les cheat sheets à partir d'un clone de OWASP/CheatSheetSeries.

Usage : python3 scripts/build.py <dossier du clone OWASP>

Le résultat ne dépend que de la source : si OWASP n'a rien changé, git ne voit aucun changement.
Rien de ce qui vient d'OWASP n'est exécuté : les fichiers sont seulement lus comme du texte.
"""
import json
import re
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "cheatsheets"
SITE = "https://cheatsheetseries.owasp.org/cheatsheets"
ASSETS = "https://raw.githubusercontent.com/OWASP/CheatSheetSeries/master/assets"

MIN_SHEETS = 100          # moins que ça : la source est cassée ou a changé de forme
MAX_LOSS = 0.10           # part maximale de fiches qui peuvent disparaître d'un coup
MAX_BYTES = 500_000       # la plus grosse fiche pèse environ 70 Ko
DEFAULT_THEME = "divers"

SAFE_NAME = re.compile(r"[A-Za-z0-9_-]+_Cheat_Sheet")
# Caractères invisibles qui servent à cacher du texte à un lecteur humain (zéro largeur,
# inversion du sens de lecture, « tags » Unicode).
INVISIBLE = re.compile("[\u200b\u200c\u200e\u200f\u202a-\u202e\u2060-\u2064\u2066-\u2069\U000e0000-\U000e007f]")
SHEET_LINK = re.compile(r"\]\((?:\.\./cheatsheets/|\./)?([A-Za-z0-9_-]+_Cheat_Sheet)\.(?:md|html)(#[^)\s]*)?\)")
ASSET_LINK = re.compile(r"\]\((?:\.\./|\./|/)?assets/([^)]+)\)")
LINT_NOTE = re.compile(r"(?:markdownlint|textlint)-(?:disable|enable)[\w ,-]*")
ASSET_SRC = re.compile(r"(src=[\"'])(?:\.\./|\./|/)?assets/")


def fail(message):
    sys.exit(f"ARRÊT, rien n'est publié : {message}")


def slugify(stem):
    return stem.removesuffix("_Cheat_Sheet").replace("_", "-").lower()


def read_sheets(source):
    sheets = {}
    for path in sorted(source.glob("*_Cheat_Sheet.md")):
        if path.is_symlink() or not path.is_file():
            fail(f"{path.name} n'est pas un fichier normal")
        if not SAFE_NAME.fullmatch(path.stem):
            fail(f"nom de fichier inattendu : {path.name!r}")
        if path.stat().st_size > MAX_BYTES:
            fail(f"{path.name} est anormalement gros")
        sheets[path.stem] = path.read_text(encoding="utf-8")
    return sheets


def reveal_comments(text):
    """Rend visibles les commentaires HTML, que GitHub cache, sauf dans les exemples de code.

    Certains portent un copyright ou un crédit à conserver ; les consignes de linter sont retirées.
    """
    def reveal(match):
        note = " ".join(match[1].strip("- \n").split())
        if LINT_NOTE.fullmatch(note):
            return ""
        return "> Note de la source : " + re.sub(r"[<>]", "", note) + "\n\n"

    parts = re.split(r"(^[ \t]*```.*?^[ \t]*```[^\n]*$|`[^`\n]+`)", text, flags=re.S | re.M)
    parts[::2] = [re.sub(r"<!--(.*?)-->\n?", reveal, p, flags=re.S) for p in parts[::2]]
    return "".join(parts)


def render(stem, text, theme_of):
    def sheet_link(match):
        target, anchor = match[1], match[2] or ""
        if target in theme_of:
            return f"](../{theme_of[target]}/{slugify(target)}.md{anchor})"
        return f"]({SITE}/{target}.html{anchor})"

    text = reveal_comments(INVISIBLE.sub("", text))
    text = SHEET_LINK.sub(sheet_link, text)
    text = ASSET_LINK.sub(rf"]({ASSETS}/\1)", text)
    text = ASSET_SRC.sub(rf"\1{ASSETS}/", text)
    credit = (f"*Source : [OWASP Cheat Sheet Series]({SITE}/{stem}.html), "
              "[CC BY-SA 4.0](../../LICENSE.md). Liens adaptés pour ce dépôt.*")
    return f"{text.strip()}\n\n---\n\n{credit}\n"


def title_of(stem, text):
    match = re.search(r"^#\s+(.+?)\s*$", text, flags=re.M)
    title = match[1] if match else stem.replace("_", " ")
    return re.sub(r"[\[\]<>]", "", title).removesuffix(" Cheat Sheet")


def write_readme(sheets, theme_of, labels):
    index = []
    for theme, label in labels.items():
        stems = [s for s in sheets if theme_of[s] == theme]
        if not stems:
            continue
        index.append(f"### {label}\n")
        entries = sorted((title_of(s, sheets[s]), slugify(s)) for s in stems)
        index += [f"- [{title}](cheatsheets/{theme}/{slug}.md)" for title, slug in entries]
        index.append("")
    template = (ROOT / "scripts" / "README.template.md").read_text(encoding="utf-8")
    readme = template.replace("{{COUNT}}", str(len(sheets))).replace("{{INDEX}}", "\n".join(index).strip())
    (ROOT / "README.md").write_text(readme, encoding="utf-8")


def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    config = json.loads((ROOT / "scripts" / "themes.json").read_text(encoding="utf-8"))
    labels = config["labels"]
    sheets = read_sheets(Path(sys.argv[1]) / "cheatsheets")

    published = len(list(OUT.rglob("*.md")))
    if len(sheets) < max(MIN_SHEETS, published * (1 - MAX_LOSS)):
        fail(f"seulement {len(sheets)} fiches à la source, contre {published} publiées")
    if len({slugify(s) for s in sheets}) != len(sheets):
        fail("deux fiches auraient le même nom")

    theme_of = {s: config["sheets"].get(s, DEFAULT_THEME) for s in sheets}
    shutil.rmtree(OUT, ignore_errors=True)
    for stem, text in sheets.items():
        page = OUT / theme_of[stem] / f"{slugify(stem)}.md"
        page.parent.mkdir(parents=True, exist_ok=True)
        page.write_text(render(stem, text, theme_of), encoding="utf-8")
    write_readme(sheets, theme_of, labels)
    print(f"{len(sheets)} fiches générées")


if __name__ == "__main__":
    main()
