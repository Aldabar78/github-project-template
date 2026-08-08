#!/usr/bin/env python3
"""
Supprime les fichiers de structure générés par structure_inventaire.

UTILISATION SOUS WINDOWS
========================

Dans le répertoire du projet :

1. Ctrl + L
2. taper :
   cmd

3. Pour voir ce qui serait supprimé sans rien effacer :
   python remove_structures_inventaires.py --preview

4. Pour supprimer réellement les fichiers détectés :
   python remove_structures_inventaires.py --apply


SÉCURITÉ
========

Le script ne supprime un fichier que si :

- son nom est STRUCTURE_GENERALE.md
  ou commence par STRUCTURE_ et se termine par .md ;

ET

- il contient le marqueur :
  Généré par `update_structures_inventaires.py`.

Un fichier STRUCTURE_*.md sans ce marqueur n'est jamais supprimé.
"""

import argparse
import sys
from pathlib import Path


MARKER = "Généré par `update_structures_inventaires.py`."

STRUCTURE_GENERAL_NAME = "STRUCTURE_GENERALE.md"
STRUCTURE_PREFIX = "STRUCTURE_"
STRUCTURE_SUFFIX = ".md"

EXCLUDED_DIRECTORIES = {
    ".git",
    "__pycache__",
    "node_modules",
    ".venv",
    "venv",
    "env",
}


def is_structure_filename(path: Path) -> bool:
    """Vérifie si le nom correspond à un fichier de structure."""
    name = path.name

    if name == STRUCTURE_GENERAL_NAME:
        return True

    return (
        name.startswith(STRUCTURE_PREFIX)
        and name.endswith(STRUCTURE_SUFFIX)
    )


def contains_marker(path: Path) -> bool:
    """Vérifie si le fichier contient la signature attendue."""
    try:
        content = path.read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError):
        return False

    return MARKER in content


def find_generated_structures(root: Path):
    """Recherche récursivement les structures générées et signées."""
    matches = []

    for path in root.rglob("*.md"):
        if any(part in EXCLUDED_DIRECTORIES for part in path.parts):
            continue

        if not path.is_file():
            continue

        if not is_structure_filename(path):
            continue

        if not contains_marker(path):
            continue

        matches.append(path)

    return sorted(matches)


def parse_args():
    parser = argparse.ArgumentParser(
        description=(
            "Recherche et supprime uniquement les fichiers STRUCTURE_*.md "
            "portant la signature structure_inventaire."
        )
    )

    mode = parser.add_mutually_exclusive_group()

    mode.add_argument(
        "--preview",
        action="store_true",
        help="Affiche les fichiers détectés sans les supprimer.",
    )

    mode.add_argument(
        "--apply",
        action="store_true",
        help="Supprime réellement les fichiers détectés.",
    )

    return parser.parse_args()


def main():
    args = parse_args()

    # Sécurité : si aucun mode n'est précisé, on reste en aperçu.
    apply_mode = args.apply

    root = Path.cwd()
    files = find_generated_structures(root)

    print()
    print("=" * 60)
    print("Nettoyage des structures générées")
    print("=" * 60)
    print(f"Répertoire analysé : {root}")
    print()

    if not files:
        print("Aucun fichier de structure signé n'a été trouvé.")
        print()
        sys.exit(0)

    print(f"Fichiers détectés : {len(files)}")
    print()

    for path in files:
        try:
            relative = path.relative_to(root)
        except ValueError:
            relative = path

        print(f"  - {relative}")

    print()

    if not apply_mode:
        print("MODE APERÇU : aucun fichier n'a été supprimé.")
        print()
        print("Pour effectuer la suppression :")
        print("  python remove_structures_inventaires.py --apply")
        print()
        sys.exit(0)

    deleted = 0
    errors = []

    for path in files:
        try:
            path.unlink()
            deleted += 1

            try:
                relative = path.relative_to(root)
            except ValueError:
                relative = path

            print(f"Supprimé : {relative}")

        except OSError as exc:
            errors.append(f"{path}: {exc}")

    print()
    print("=" * 60)
    print(f"Fichiers supprimés : {deleted}")
    print(f"Erreurs : {len(errors)}")

    if errors:
        print()
        for error in errors:
            print(f"  ✗ {error}")

    print("=" * 60)
    print()

    sys.exit(1 if errors else 0)


if __name__ == "__main__":
    main()
