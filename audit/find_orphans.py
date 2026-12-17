#!/usr/bin/env python3
import argparse
import re
import shutil
from pathlib import Path

ASSET_EXTENSIONS = {
    ".png", ".jpg", ".jpeg", ".gif", ".svg", ".webp",
    ".pdf", ".xml", ".xlm", ".xlsx", ".settings", ".csv", ".portfolio"
}

def collect_all_referenced_files(repo_root: Path) -> set[Path]:
    """Collects ALL referenced files across all languages, configs, and overrides."""
    referenced = set()
    scan_roots = [repo_root / "docs", repo_root / "config", repo_root / "overrides"]

    for base in scan_roots:
        if not base.exists():
            continue
        for file_path in base.rglob("*"):
            if file_path.suffix.lower() not in {".md", ".yml", ".yaml", ".html", ".css"}:
                continue
            content = file_path.read_text(encoding="utf-8", errors="ignore")

            # Markdown images & links: ![alt](path) or [text](path)
            for raw in re.findall(r"!?\[[^\]]*\]\(([^)#?\s]+)", content):
                if raw.startswith(("http://", "https://", "mailto:", "data:")):
                    continue
                referenced.add((file_path.parent / raw).resolve())

            # HTML src="..." or href="..."
            for raw in re.findall(r'(?:src|href)=["\']([^"\'#?\s]+)["\']', content):
                if raw.startswith(("http://", "https://", "mailto:", "data:")):
                    continue
                referenced.add((file_path.parent / raw).resolve())

    return referenced

def main():
    parser = argparse.ArgumentParser(description="Find and optionally quarantine unused assets in docs.")
    parser.add_argument("--lang", default="all", help="Language folder (e.g., de, en, zh, or 'all')")
    parser.add_argument(
        "--include-all-folders",
        action="store_true",
        help="Also scan assets/ and other folders instead of only images/ folders",
    )
    parser.add_argument(
        "--quarantine",
        action="store_true",
        help="Safely move unused files to audit/orphans_<lang>/",
    )
    args = parser.parse_args()

    repo_root = Path(__file__).resolve().parent.parent
    docs_root = repo_root / "docs"
    ignored = {"root", "assets", "images", "img", "static", "overrides", "stylesheets"}

    if args.lang.lower() == "all":
        langs = sorted(
            d.name for d in docs_root.iterdir()
            if d.is_dir() and not d.name.startswith(".") and d.name.lower() not in ignored
        )
    else:
        langs = [args.lang]

    referenced = collect_all_referenced_files(repo_root)
    scope_label = "all folders" if args.include_all_folders else "images/ folders"

    for lang in langs:
        docs_lang_dir = docs_root / lang
        if not docs_lang_dir.exists():
            print(f"Directory not found: {docs_lang_dir}")
            continue

        orphans = []
        for f in sorted(docs_lang_dir.rglob("*")):
            if not f.is_file() or f.suffix.lower() not in ASSET_EXTENSIONS:
                continue
            if not args.include_all_folders and "images" not in f.parts:
                continue
            if f.resolve() not in referenced:
                orphans.append(f)

        print(f"[{lang.upper()}] Unused files across all languages (in {scope_label}): {len(orphans)}")
        for o in orphans:
            siblings = [s.name for s in o.parent.iterdir() if s.is_file() and s.resolve() in referenced]
            hint = (
                f" (active in folder: {', '.join(siblings[:3])}{'...' if len(siblings) > 3 else ''})"
                if siblings
                else " (entire folder unused)"
            )
            print(f"  - {o.relative_to(repo_root).as_posix()}{hint}")

        if args.quarantine and orphans:
            target_dir = Path(__file__).resolve().parent / f"orphans_{lang}"
            for o in orphans:
                rel = o.relative_to(docs_lang_dir)
                dest = target_dir / rel
                dest.parent.mkdir(parents=True, exist_ok=True)
                shutil.move(str(o), str(dest))
            print(f"\nAll {len(orphans)} files for {lang.upper()} have been safely moved to: {target_dir}\n")

if __name__ == "__main__":
    main()

