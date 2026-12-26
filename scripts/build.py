#!/usr/bin/env python3
"""Reconstruit les cheat sheets à partir d'un clone de OWASP/CheatSheetSeries.

Usage : python3 scripts/build.py <dossier du clone OWASP> [--force]

--force accepte un changement massif (beaucoup de fiches modifiées ou retirées d'un coup),
à n'utiliser qu'après l'avoir vérifié à la source.

Le résultat ne dépend que de la source : si OWASP n'a rien changé, git ne voit aucun changement.
Rien de ce qui vient d'OWASP n'est exécuté : les fichiers sont seulement lus comme du texte.
"""
import argparse
import json
import re
import shutil
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "cheatsheets"
SITE = "https://cheatsheetseries.owasp.org/cheatsheets"
ASSETS = "https://raw.githubusercontent.com/OWASP/CheatSheetSeries/master/assets"

MIN_SHEETS = 100          # moins que ça : la source est cassée ou a changé de forme
MAX_LOSS = 0.10           # part maximale de fiches qui peuvent disparaître d'un coup
MAX_CHANGE = 1 / 3        # part maximale de fiches modifiées, ajoutées ou retirées d'un coup
MAX_BYTES = 500_000       # la plus grosse fiche pèse environ 70 Ko
DEFAULT_THEME = "divers"

SAFE_NAME = re.compile(r"[A-Za-z0-9_-]+_Cheat_Sheet")
# Caractères invisibles qui servent à cacher du texte à un lecteur humain : trait d'union
# conditionnel, zéro largeur, inversion du sens de lecture, « tags » et sélecteurs de variante
# Unicode. Restent en place ceux qui composent les émojis (U+200D, U+FE0E, U+FE0F).
INVISIBLE = re.compile(
    "[\u00ad\u061c\u180e\u200b\u200c\u200e\u200f\u202a-\u202e\u2060-\u2064\u2066-\u2069"
    "\ufe00-\ufe0d\ufeff\U000e0000-\U000e007f\U000e0100-\U000e01ef]")
# Blocs et extraits de code : leur contenu est un exemple, on n'y touche pas.
CODE = re.compile(r"(^[ \t]*```.*?^[ \t]*```[^\n]*$|`[^`\n]+`)", flags=re.S | re.M)
HTML_COMMENT = re.compile(r"<!--(.*?)-->\n?", flags=re.S)
# Définition de lien Markdown, « [nom]: cible » : GitHub ne l'affiche jamais.
LINK_DEF = re.compile(r"^ {0,3}\[([^\]\n]+)\]:[ \t]*(\S[^\n]*)$\n?", flags=re.M)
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


def source_note(note):
    return "> Note de la source : " + re.sub(r"[<>]", "", note) + "\n\n"


def reveal_hidden(text):
    """Rend visible ce que GitHub cache dans une page, sauf dans les exemples de code.

    Commentaires HTML : certains portent un copyright ou un crédit à conserver ; les consignes
    de linter sont retirées. Définitions de lien : celles qu'aucun lien n'utilise sont du texte
    que personne ne voit ; les autres restent, sinon leurs liens casseraient.
    """
    parts = CODE.split(text)
    prose = "".join(parts[::2]).casefold()
    definitions = Counter(match[1] for match in LINK_DEF.finditer(prose))

    def reveal_comment(match):
        note = " ".join(match[1].strip("- \n").split())
        return "" if LINT_NOTE.fullmatch(note) else source_note(note)

    def reveal_definition(match):
        name = match[1].casefold()
        if prose.count(f"[{name}]") > definitions[name]:
            return match[0]
        return source_note(f"[{match[1]}] {match[2].strip()}")

    parts[::2] = [LINK_DEF.sub(reveal_definition, HTML_COMMENT.sub(reveal_comment, p)) for p in parts[::2]]
    return "".join(parts)


def render(stem, text, theme_of):
    def sheet_link(match):
        target, anchor = match[1], match[2] or ""
        if target in theme_of:
            return f"](../{theme_of[target]}/{slugify(target)}.md{anchor})"
        return f"]({SITE}/{target}.html{anchor})"

    text = reveal_hidden(INVISIBLE.sub("", text))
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
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("source", type=Path, help="dossier du clone OWASP")
    parser.add_argument("--force", action="store_true", help="accepter un changement massif")
    args = parser.parse_args()

    config = json.loads((ROOT / "scripts" / "themes.json").read_text(encoding="utf-8"))
    labels = config["labels"]
    sheets = read_sheets(args.source / "cheatsheets")
    published = {p.relative_to(OUT).as_posix(): p.read_text(encoding="utf-8") for p in OUT.rglob("*.md")}

    if len(sheets) < MIN_SHEETS:
        fail(f"seulement {len(sheets)} fiches à la source")
    if len({slugify(s) for s in sheets}) != len(sheets):
        fail("deux fiches auraient le même nom")

    theme_of = {s: config["sheets"].get(s, DEFAULT_THEME) for s in sheets}
    pages = {f"{theme_of[s]}/{slugify(s)}.md": render(s, text, theme_of) for s, text in sheets.items()}
    changed = sorted(page for page in published.keys() | pages.keys() if published.get(page) != pages.get(page))

    # Sans fiche déjà publiée (première génération), il n'y a rien à quoi comparer.
    if published and not args.force:
        if len(sheets) < len(published) * (1 - MAX_LOSS):
            fail(f"seulement {len(sheets)} fiches à la source, contre {len(published)} publiées")
        if len(changed) > len(published) * MAX_CHANGE:
            fail(f"{len(changed)} fiches changeraient d'un coup, sur {len(published)} publiées. "
                 "Vérifie la source, puis relance avec --force si c'est normal")

    shutil.rmtree(OUT, ignore_errors=True)
    for page, content in pages.items():
        path = OUT / page
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content, encoding="utf-8")
    write_readme(sheets, theme_of, labels)
    print(f"{len(sheets)} fiches générées, {len(changed)} modifiées, ajoutées ou retirées")
    for page in changed:
        print(f"  {page}")


if __name__ == "__main__":
    main()
