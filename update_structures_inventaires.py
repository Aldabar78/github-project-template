#!/usr/bin/env python3
#
# POUR LANCER CE PROGRAMME SOUS WINDOWS :
# 1. Ouvrir dans l’Explorateur le répertoire du projet à analyser.
# 2. Cliquer dans la barre d’adresse (ou faire Ctrl+L).
# 3. Taper : cmd
# 4. Appuyer sur Entrée.
# 5. Dans la fenêtre noire qui s’ouvre, taper :
#
#       python update_structures_inventaires.py --apply
#
# Pour vérifier les changements sans modifier les fichiers :
#
#       python update_structures_inventaires.py --preview
#
"""
Script de mise à jour automatique des structures du projet.

Crée et met à jour les fichiers STRUCTURE_*.md selon l'arborescence réelle,
sans modifier le contenu situé hors des balises automatiques.

Les structures affichent :
- un résumé du répertoire ;
- le nombre de fichiers ;
- le nombre de répertoires ;
- la taille cumulée ;
- la dernière modification détectée ;
- l'arborescence ;
- la taille de chaque fichier et répertoire ;
- la dernière modification de chaque fichier et répertoire.

Modes d'exécution :
  python update_structures_inventaires.py --preview
  python update_structures_inventaires.py --apply
  python update_structures_inventaires.py --preview --depth 3
  python update_structures_inventaires.py --apply --depth 3

Règles appliquées :
  - Seuil pour structure locale : 5 éléments directs
  - Structure générale obligatoire à la racine : STRUCTURE_GENERALE.md
  - Balises automatiques :
      <!-- STRUCTURE_AUTO_DEBUT -->
      <!-- STRUCTURE_AUTO_FIN -->
  - Conservation du contenu manuel hors balises
  - Profondeur d'arborescence configurable, 2 par défaut
  - Tri stable et idempotence
  - Les fichiers STRUCTURE_*.md générés sont exclus des statistiques
"""

import argparse
import os
import re
import sys
from datetime import datetime
from pathlib import Path
from typing import Dict, List, Optional, Set, Tuple


MIN_ITEMS_FOR_STRUCTURE = 5

EXCLUDED_DIRECTORIES = {
    ".git",
    "__pycache__",
    "node_modules",
    ".venv",
    "venv",
    "env",
}

EXCLUDED_FILES = {
    ".DS_Store",
    "Thumbs.db",
    "desktop.ini",
}

STRUCTURE_GENERAL_NAME = "STRUCTURE_GENERALE.md"
STRUCTURE_PREFIX = "STRUCTURE_"
STRUCTURE_SUFFIX = ".md"

AUTO_BEGIN_MARKER = "<!-- STRUCTURE_AUTO_DEBUT -->"
AUTO_END_MARKER = "<!-- STRUCTURE_AUTO_FIN -->"

GENERATED_BY_LINE = (
    "> Généré par `update_structures_inventaires.py`."
)

LEGACY_GENERATED_BY_LINE = (
    "> Généré automatiquement par `update_structures_inventaires.py`."
)

USER_COMMENTS_HEADING = "## Commentaires utilisateur"

LEGACY_USER_COMMENTS_BLOCK = (
    f"{USER_COMMENTS_HEADING}\n\n"
    "- \n"
    "- \n"
    "- \n\n"
)

USER_COMMENTS_BLOCK = (
    f"{USER_COMMENTS_HEADING}\n\n"
    "\n"
)


class StructureManager:
    """Gère la création et la mise à jour des fichiers de structure."""

    def __init__(
        self,
        project_root: Path,
        apply_mode: bool = False,
        max_depth: int = 2,
    ):
        self.project_root = project_root.resolve()
        self.apply_mode = apply_mode
        self.preview_mode = not apply_mode
        self.max_depth = max_depth

        self.structures_to_create: Set[Path] = set()
        self.structures_to_update: Set[Path] = set()
        self.structures_unchanged: Set[Path] = set()
        self.structures_obsolete: Set[Path] = set()
        self.errors: List[str] = []

        # Cache :
        # chemin -> (taille, dernière modification, fichiers, dossiers)
        self.stats_cache: Dict[
            Path,
            Tuple[int, Optional[float], int, int]
        ] = {}

    # ==============================================================
    # NOMS ET EXCLUSIONS
    # ==============================================================

    def normalize_directory_name(self, dirname: str) -> str:
        """Normalise un nom de répertoire pour créer le nom du fichier."""
        name = dirname.upper()
        name = re.sub(r"[\s\-.]+", "_", name)
        name = re.sub(r"[^A-Z0-9_]", "", name)
        return name

    def get_structure_filename(self, dirpath: Path) -> str:
        """Retourne le nom du fichier de structure attendu."""
        if dirpath.resolve() == self.project_root:
            return STRUCTURE_GENERAL_NAME

        normalized = self.normalize_directory_name(dirpath.name)
        return f"{STRUCTURE_PREFIX}{normalized}{STRUCTURE_SUFFIX}"

    def should_exclude(self, name: str, is_dir: bool) -> bool:
        """Détermine si un élément doit être exclu."""
        if is_dir:
            return name in EXCLUDED_DIRECTORIES

        return name in EXCLUDED_FILES

    def is_generated_structure_file(self, path: Path) -> bool:
        """
        Détermine si le fichier est une structure générée.

        Les STRUCTURE_*.md sont exclus des statistiques pour empêcher
        le script de modifier ses propres statistiques à chaque exécution.
        """
        name = path.name

        if name == STRUCTURE_GENERAL_NAME:
            return True

        return (
            name.startswith(STRUCTURE_PREFIX)
            and name.endswith(STRUCTURE_SUFFIX)
        )

    # ==============================================================
    # LISTE DES ÉLÉMENTS
    # ==============================================================

    def list_direct_items(
        self,
        dirpath: Path,
    ) -> Tuple[List[str], List[str]]:
        """Retourne les fichiers et dossiers directs, triés."""
        try:
            items = sorted(
                os.listdir(dirpath),
                key=str.lower,
            )

        except (OSError, PermissionError) as exc:
            self.errors.append(
                f"Erreur de lecture {dirpath}: {exc}"
            )
            return [], []

        files: List[str] = []
        directories: List[str] = []

        own_structure_name = self.get_structure_filename(
            dirpath
        )

        for item in items:
            item_path = dirpath / item
            is_dir = item_path.is_dir()

            if self.should_exclude(item, is_dir):
                continue

            # Ne pas afficher la structure du dossier
            # dans sa propre structure.
            if (
                not is_dir
                and item == own_structure_name
            ):
                continue

            if is_dir:
                directories.append(item)
            else:
                files.append(item)

        return directories, files

    def count_direct_items(self, dirpath: Path) -> int:
        directories, files = self.list_direct_items(
            dirpath
        )

        return len(directories) + len(files)

    def should_have_structure(
        self,
        dirpath: Path,
    ) -> bool:
        return (
            self.count_direct_items(dirpath)
            >= MIN_ITEMS_FOR_STRUCTURE
        )

    # ==============================================================
    # TAILLES ET DATES
    # ==============================================================

    def format_size(self, size_bytes: int) -> str:
        """Transforme une taille en valeur lisible."""
        units = ["o", "Ko", "Mo", "Go", "To"]

        size = float(size_bytes)

        for unit in units:
            if size < 1024 or unit == units[-1]:

                if unit == "o":
                    return f"{int(size)} {unit}"

                if size >= 100:
                    return f"{size:.0f} {unit}"

                if size >= 10:
                    return f"{size:.1f} {unit}"

                return f"{size:.2f} {unit}"

            size /= 1024

        return f"{size_bytes} o"

    def format_timestamp(
        self,
        timestamp: Optional[float],
    ) -> str:
        """Transforme un timestamp en date lisible."""
        if timestamp is None:
            return "—"

        return datetime.fromtimestamp(
            timestamp
        ).strftime("%d/%m/%Y %H:%M")

    def get_file_stats(
        self,
        filepath: Path,
    ) -> Tuple[int, Optional[float]]:
        """Retourne taille et date d'un fichier."""
        try:
            stat = filepath.stat()

            return (
                stat.st_size,
                stat.st_mtime,
            )

        except (OSError, PermissionError) as exc:
            self.errors.append(
                f"Erreur de métadonnées "
                f"{filepath}: {exc}"
            )

            return 0, None

    def get_directory_stats(
        self,
        dirpath: Path,
    ) -> Tuple[
        int,
        Optional[float],
        int,
        int,
    ]:
        """
        Retourne :
        - taille cumulée ;
        - dernière modification ;
        - nombre de fichiers ;
        - nombre de dossiers.

        Les STRUCTURE_*.md générés sont exclus.
        """
        resolved = dirpath.resolve()

        if resolved in self.stats_cache:
            return self.stats_cache[resolved]

        total_size = 0
        latest_mtime: Optional[float] = None

        file_count = 0
        directory_count = 0

        try:
            entries = sorted(
                dirpath.iterdir(),
                key=lambda p: p.name.lower(),
            )

        except (OSError, PermissionError) as exc:
            self.errors.append(
                f"Erreur de lecture {dirpath}: {exc}"
            )

            result = (
                0,
                None,
                0,
                0,
            )

            self.stats_cache[resolved] = result
            return result

        for entry in entries:
            is_dir = entry.is_dir()

            if self.should_exclude(
                entry.name,
                is_dir,
            ):
                continue

            if is_dir:

                (
                    child_size,
                    child_mtime,
                    child_files,
                    child_dirs,
                ) = self.get_directory_stats(entry)

                total_size += child_size

                directory_count += 1
                directory_count += child_dirs

                file_count += child_files

                if child_mtime is not None:
                    if (
                        latest_mtime is None
                        or child_mtime > latest_mtime
                    ):
                        latest_mtime = child_mtime

            else:

                # Les structures générées sont exclues
                # des statistiques.
                if self.is_generated_structure_file(
                    entry
                ):
                    continue

                size, mtime = self.get_file_stats(
                    entry
                )

                total_size += size
                file_count += 1

                if mtime is not None:
                    if (
                        latest_mtime is None
                        or mtime > latest_mtime
                    ):
                        latest_mtime = mtime

        result = (
            total_size,
            latest_mtime,
            file_count,
            directory_count,
        )

        self.stats_cache[resolved] = result

        return result

    # ==============================================================
    # EN-TÊTES
    # ==============================================================

    def generate_header_content(
        self,
        dirpath: Path,
    ) -> str:
        if dirpath.resolve() == self.project_root:

            title = "# Structure générale du projet"

            intro = (
                "Cette structure présente "
                "l’arborescence du projet."
            )

        else:

            title = (
                f"# Structure du répertoire "
                f"`{dirpath.name}/`"
            )

            intro = (
                f"Cette structure présente "
                f"l’arborescence du répertoire "
                f"`{dirpath.name}/`."
            )

        return (
            f"{GENERATED_BY_LINE}\n\n"
            f"{title}\n\n"
            f"{intro}\n\n"
            f"{USER_COMMENTS_BLOCK}"
        )

    # ==============================================================
    # ARBORESCENCE
    # ==============================================================

    def collect_tree_entries(
        self,
        dirpath: Path,
        depth_remaining: int,
        prefix: str = "",
    ) -> List[
        Tuple[
            str,
            int,
            Optional[float],
            bool,
            int,
        ]
    ]:
        """
        Construit une liste intermédiaire contenant :

        affichage,
        taille,
        date,
        est_un_dossier,
        profondeur.
        """
        directories, files = self.list_direct_items(
            dirpath
        )

        entries: List[Tuple[str, bool]] = []

        entries.extend(
            (name, True)
            for name in directories
        )

        entries.extend(
            (name, False)
            for name in files
        )

        result = []

        for index, (name, is_dir) in enumerate(
            entries
        ):
            is_last = (
                index == len(entries) - 1
            )

            branch = (
                "└── "
                if is_last
                else "├── "
            )

            item_path = dirpath / name

            display_name = (
                f"{name}/"
                if is_dir
                else name
            )

            display = (
                f"{prefix}"
                f"{branch}"
                f"{display_name}"
            )

            if is_dir:

                (
                    size,
                    mtime,
                    _file_count,
                    _dir_count,
                ) = self.get_directory_stats(
                    item_path
                )

            else:

                size, mtime = self.get_file_stats(
                    item_path
                )

            current_depth = (
                len(prefix) // 4
            )

            result.append(
                (
                    display,
                    size,
                    mtime,
                    is_dir,
                    current_depth,
                )
            )

            if (
                is_dir
                and depth_remaining > 1
            ):

                child_prefix = (
                    prefix
                    + (
                        "    "
                        if is_last
                        else "│   "
                    )
                )

                result.extend(
                    self.collect_tree_entries(
                        item_path,
                        depth_remaining - 1,
                        child_prefix,
                    )
                )

        return result

    def format_tree(
        self,
        dirpath: Path,
    ) -> str:
        """Produit l'arbre final avec colonnes alignées."""

        entries = self.collect_tree_entries(
            dirpath,
            self.max_depth,
        )

        if not entries:
            return f"{dirpath.name}/"

        # Largeur dynamique de la colonne nom.
        longest_name = max(
            len(entry[0])
            for entry in entries
        )

        name_width = max(
            48,
            longest_name + 3,
        )

        # Évite des colonnes très éloignées
        # si un nom de fichier est exceptionnellement long.
        name_width = min(
            name_width,
            90,
        )

        size_width = 10

        lines = []

        # Racine
        lines.append(
            f"{dirpath.name}/"
        )

        # Titres des colonnes
        header_indent = " " * name_width

        lines.append(
            f"{header_indent}"
            f"{'TAILLE':>{size_width}}"
            f"    MODIFIÉ"
        )

        previous_root_entry = False

        for (
            display,
            size,
            mtime,
            is_dir,
            depth,
        ) in entries:

            # Ligne blanche entre les grands blocs
            # du premier niveau.
            if (
                depth == 0
                and previous_root_entry
            ):
                lines.append("")

            size_text = self.format_size(size)

            date_text = self.format_timestamp(
                mtime
            )

            # Si un nom dépasse la largeur,
            # on conserve quand même au moins 2 espaces.
            spacing = max(
                2,
                name_width - len(display),
            )

            line = (
                f"{display}"
                f"{' ' * spacing}"
                f"{size_text:>{size_width}}"
                f"    "
                f"{date_text}"
            )

            lines.append(line)

            previous_root_entry = (
                depth == 0
            )

        return "\n".join(lines)

    # ==============================================================
    # CONTENU AUTOMATIQUE
    # ==============================================================

    def generate_structure_content(
        self,
        dirpath: Path,
    ) -> str:
        """Génère uniquement le bloc automatique."""

        self.stats_cache.clear()

        (
            total_size,
            latest_mtime,
            file_count,
            directory_count,
        ) = self.get_directory_stats(
            dirpath
        )

        tree = self.format_tree(
            dirpath
        )

        summary = (
            "## Résumé\n\n"
            f"- **Taille totale :** "
            f"{self.format_size(total_size)}\n"
            f"- **Fichiers :** "
            f"{file_count}\n"
            f"- **Répertoires :** "
            f"{directory_count}\n"
            f"- **Dernière modification :** "
            f"{self.format_timestamp(latest_mtime)}\n\n"
            "## Arborescence\n\n"
        )

        return (
            f"{AUTO_BEGIN_MARKER}\n\n"
            f"{summary}"
            f"```text\n"
            f"{tree}\n"
            f"```\n\n"
            f"{AUTO_END_MARKER}\n"
        )

    # ==============================================================
    # LECTURE ET CONSERVATION DU CONTENU MANUEL
    # ==============================================================

    def read_structure_file(
        self,
        filepath: Path,
    ) -> str:
        try:
            return filepath.read_text(
                encoding="utf-8"
            )

        except (
            OSError,
            UnicodeDecodeError,
        ) as exc:

            self.errors.append(
                f"Erreur de lecture "
                f"{filepath}: {exc}"
            )

            return ""

    def extract_manual_content(
        self,
        filepath: Path,
    ) -> Tuple[str, str, str]:
        """
        Retourne :
        (avant, bloc automatique, après)

        Sans balises :
        tout le fichier est considéré manuel.
        """
        content = self.read_structure_file(
            filepath
        )

        has_begin = (
            AUTO_BEGIN_MARKER in content
        )

        has_end = (
            AUTO_END_MARKER in content
        )

        if not has_begin and not has_end:
            return content, "", ""

        if has_begin != has_end:
            self.errors.append(
                f"Balise orpheline dans "
                f"{filepath}"
            )

            return content, "", ""

        if (
            content.count(
                AUTO_BEGIN_MARKER
            ) != 1
            or content.count(
                AUTO_END_MARKER
            ) != 1
        ):
            self.errors.append(
                f"Balises dupliquées dans "
                f"{filepath}"
            )

            return content, "", ""

        begin_pos = content.find(
            AUTO_BEGIN_MARKER
        )

        end_pos = content.find(
            AUTO_END_MARKER
        )

        if begin_pos > end_pos:
            self.errors.append(
                f"Balises inversées dans "
                f"{filepath}"
            )

            return content, "", ""

        end_marker_pos = (
            end_pos
            + len(AUTO_END_MARKER)
        )

        if (
            end_marker_pos < len(content)
            and content[end_marker_pos] == "\n"
        ):
            end_marker_pos += 1

        before = content[:begin_pos]

        auto = content[
            begin_pos:end_marker_pos
        ]

        after = content[
            end_marker_pos:
        ]

        return before, auto, after

    # ==============================================================
    # MISE À JOUR
    # ==============================================================

    def ensure_generated_header(
        self,
        before: str,
    ) -> str:
        """
        Ajoute la signature et une zone de commentaires aux anciennes
        structures qui ne les possèdent pas encore.

        Tout le contenu manuel existant est conservé.
        """
        if LEGACY_GENERATED_BY_LINE in before:
            before = before.replace(
                LEGACY_GENERATED_BY_LINE,
                GENERATED_BY_LINE,
                1,
            )

        if LEGACY_USER_COMMENTS_BLOCK in before:
            before = before.replace(
                LEGACY_USER_COMMENTS_BLOCK,
                USER_COMMENTS_BLOCK,
                1,
            )

        if GENERATED_BY_LINE in before:
            if USER_COMMENTS_HEADING in before:
                return before

            return before.replace(
                GENERATED_BY_LINE,
                f"{GENERATED_BY_LINE}\n\n{USER_COMMENTS_BLOCK}",
                1,
            )

        prefix = (
            f"{GENERATED_BY_LINE}\n\n"
            f"{USER_COMMENTS_BLOCK}"
        )

        if before and not before.startswith("\n"):
            return prefix + before

        return prefix + before.lstrip("\n")

    def needs_update(
        self,
        filepath: Path,
        dirpath: Path,
    ) -> bool:

        before, old_auto, _ = (
            self.extract_manual_content(
                filepath
            )
        )

        if (
            GENERATED_BY_LINE not in before
            or USER_COMMENTS_HEADING not in before
            or LEGACY_USER_COMMENTS_BLOCK in before
        ):
            return True

        if not old_auto:
            return True

        new_auto = (
            self.generate_structure_content(
                dirpath
            )
        )

        return old_auto != new_auto

    def write_structure_file(
        self,
        filepath: Path,
        dirpath: Path,
    ) -> None:

        if filepath.exists():

            (
                before,
                _old_auto,
                after,
            ) = self.extract_manual_content(
                filepath
            )

            if any(
                str(filepath) in error
                for error in self.errors
            ):
                return

            before = self.ensure_generated_header(before)

        else:

            before = (
                self.generate_header_content(
                    dirpath
                )
            )

            after = ""

        new_auto = (
            self.generate_structure_content(
                dirpath
            )
        )

        new_content = (
            before
            + new_auto
            + after
        )

        if self.apply_mode:

            try:
                filepath.write_text(
                    new_content,
                    encoding="utf-8",
                )

            except OSError as exc:
                self.errors.append(
                    f"Erreur d'écriture "
                    f"{filepath}: {exc}"
                )

    # ==============================================================
    # ANALYSE DU PROJET
    # ==============================================================

    def scan_project(self) -> None:
        """Parcourt le projet."""

        general_path = (
            self.project_root
            / STRUCTURE_GENERAL_NAME
        )

        if not general_path.exists():

            self.structures_to_create.add(
                general_path
            )

        elif self.needs_update(
            general_path,
            self.project_root,
        ):

            self.structures_to_update.add(
                general_path
            )

        else:

            self.structures_unchanged.add(
                general_path
            )

        for root, dirs, _files in os.walk(
            self.project_root
        ):

            root_path = Path(root)

            dirs[:] = sorted(
                [
                    d
                    for d in dirs
                    if not self.should_exclude(
                        d,
                        True,
                    )
                ],
                key=str.lower,
            )

            if (
                root_path.resolve()
                == self.project_root
            ):
                continue

            structure_path = (
                root_path
                / self.get_structure_filename(
                    root_path
                )
            )

            if self.should_have_structure(
                root_path
            ):

                if not structure_path.exists():

                    self.structures_to_create.add(
                        structure_path
                    )

                elif self.needs_update(
                    structure_path,
                    root_path,
                ):

                    self.structures_to_update.add(
                        structure_path
                    )

                else:

                    self.structures_unchanged.add(
                        structure_path
                    )

            elif structure_path.exists():

                self.structures_obsolete.add(
                    structure_path
                )

    # ==============================================================
    # APPLICATION
    # ==============================================================

    def apply_changes(self) -> None:

        for filepath in sorted(
            self.structures_to_create
        ):
            self.write_structure_file(
                filepath,
                filepath.parent,
            )

        for filepath in sorted(
            self.structures_to_update
        ):
            self.write_structure_file(
                filepath,
                filepath.parent,
            )

    # ==============================================================
    # RAPPORT TERMINAL
    # ==============================================================

    def print_report(self) -> None:

        mode_str = (
            "APERÇU"
            if self.preview_mode
            else "RÉSULTAT"
        )

        print(
            f"\n{'=' * 60}"
        )

        print(
            f"Rapport de mise à jour "
            f"des structures ({mode_str})"
        )

        print(
            f"{'=' * 60}\n"
        )

        if self.structures_to_create:

            print(
                "Structures à créer :"
            )

            for path in sorted(
                self.structures_to_create
            ):
                print(
                    f"  + "
                    f"{path.relative_to(self.project_root)}"
                )

        else:

            print(
                "Structures à créer : aucune"
            )

        print()

        if self.structures_to_update:

            print(
                "Structures à mettre à jour :"
            )

            for path in sorted(
                self.structures_to_update
            ):
                print(
                    f"  ~ "
                    f"{path.relative_to(self.project_root)}"
                )

        else:

            print(
                "Structures à mettre à jour : aucune"
            )

        print()

        if self.structures_unchanged:

            print(
                f"Structures inchangées : "
                f"{len(self.structures_unchanged)}"
            )

        else:

            print(
                "Structures inchangées : aucune"
            )

        print()

        if self.structures_obsolete:

            print(
                "Structures devenues facultatives "
                "(non supprimées automatiquement) :"
            )

            for path in sorted(
                self.structures_obsolete
            ):
                print(
                    f"  ! "
                    f"{path.relative_to(self.project_root)}"
                )

        else:

            print(
                "Structures obsolètes : aucune"
            )

        print()

        if self.errors:

            print(
                f"Erreurs "
                f"({len(self.errors)}) :"
            )

            for error in self.errors:
                print(
                    f"  ✗ {error}"
                )

        else:

            print(
                "Erreurs : aucune"
            )

        print(
            f"\n{'=' * 60}\n"
        )


# ==============================================================
# ARGUMENTS
# ==============================================================

def parse_args() -> argparse.Namespace:

    parser = argparse.ArgumentParser(
        description=(
            "Crée et met à jour "
            "les fichiers STRUCTURE_*.md."
        )
    )

    mode = (
        parser.add_mutually_exclusive_group()
    )

    mode.add_argument(
        "--preview",
        action="store_true",
        help=(
            "Affiche les changements "
            "sans modifier les fichiers."
        ),
    )

    mode.add_argument(
        "--apply",
        action="store_true",
        help="Applique les changements.",
    )

    parser.add_argument(
        "--depth",
        type=int,
        default=2,
        help=(
            "Profondeur maximale "
            "de l'arborescence, "
            "2 par défaut."
        ),
    )

    return parser.parse_args()


# ==============================================================
# MAIN
# ==============================================================

def main() -> None:

    args = parse_args()

    if args.depth < 1:

        print(
            "Erreur : --depth doit être "
            "supérieur ou égal à 1."
        )

        sys.exit(1)

    project_root = Path.cwd()

    apply_mode = args.apply

    manager = StructureManager(
        project_root=project_root,
        apply_mode=apply_mode,
        max_depth=args.depth,
    )

    print(
        f"Analyse du projet dans "
        f"{project_root} "
        f"(profondeur : {args.depth})..."
    )

    manager.scan_project()

    manager.print_report()

    if apply_mode and (
        manager.structures_to_create
        or manager.structures_to_update
    ):

        print(
            "Application des changements..."
        )

        manager.apply_changes()

        if manager.errors:

            print(
                "Application terminée "
                "avec erreur(s)."
            )

        else:

            print(
                "Changements appliqués."
            )

            print(
                "\nPour vérifier "
                "les modifications : git diff"
            )

    sys.exit(
        1
        if manager.errors
        else 0
    )


if __name__ == "__main__":
    main()
