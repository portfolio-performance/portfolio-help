#!/usr/bin/env python3

import argparse
import json
import re
import unicodedata

from pathlib import Path

IGNORED_DIRS = {"root", "assets", "images", "img", "static", "overrides", "stylesheets"}

# Only for transition phase until all language folders have identical names
FOLDER_ALIASES = {
    "referenzhandbuch": "reference",
    "erste-schritte": "getting-started",
    "grundlagen": "concepts",
    "transaktionen": "transaction",
}


def discover_languages(docs_root: Path) -> list[str]:
    if not docs_root.exists():
        raise FileNotFoundError(f"Docs directory not found: {docs_root}")

    return sorted(
        item.name
        for item in docs_root.iterdir()
        if item.is_dir()
        and not item.name.startswith(".")
        and item.name.lower() not in IGNORED_DIRS
        and not item.name.lower().endswith(("_old", "_bak", "_backup", "_archive"))
    )


def get_canonical_id(rel_path: Path, duplicate_stems: set[str], unified_folders: bool) -> str:
    """Generates the cross-language ID for a file."""
    if unified_folders:
        return rel_path.as_posix()

    if rel_path.stem in duplicate_stems:
        normalized_parts = [FOLDER_ALIASES.get(p, p) for p in rel_path.parts]
        return "/".join(normalized_parts)

    return rel_path.stem


def determine_section(page_path: str) -> str:
    parts = Path(page_path).parts
    if "reference" in parts or "referenzhandbuch" in parts:
        return "reference"
    if "getting-started" in parts or "erste-schritte" in parts:
        return "getting-started"
    if "concepts" in parts or "grundlagen" in parts:
        return "concepts"
    if "how-to" in parts:
        return "how-to"
    return "other"


def determine_content_status(file_path: Path) -> str:
    try:
        content = file_path.read_text(encoding="utf-8").strip()
    except Exception:
        return "NOT_PRESENT"

    if content.startswith("---"):
        lines = content.splitlines()
        for i in range(1, len(lines)):
            if lines[i].strip() == "---":
                content = "\n".join(lines[i + 1:]).strip()
                break

    return "CONTENT" if content else "TITLE_ONLY"

def extract_heading_anchors(md_path: Path) -> set[str]:
    """Extracts all valid MkDocs anchor slugs from a Markdown file."""
    try:
        raw = md_path.read_text(encoding="utf-8")
    except Exception:
        return set()

    text_no_code = re.sub(r"```[\s\(\S\)]*?```", "", raw)
    anchors = set()
    counts ={}
    seen_counts: dict[str, int] = {}

    # Capture explicit HTML anchors like <a id="..."></a> or <span id="...">
    for html_id in re.findall(r'\bid=["\']([A-Za-z0-9_-]+)["\']', text_no_code):
        anchors.add(html_id.lower())

    for line in text_no_code.splitlines():
        # Capture both headings (# ...) and MkDocs tabs (=== "Tab Title")
        m = re.match(r"^(?:-\s+)?(?:#{1,6}\s+|===\s+\"([^\"]+)\"\s*$)(.*)$", line.strip())
        if not m:
            continue
        heading_raw = (m.group(1) or m.group(2)).strip()

        # Check explicit attr_list ID, e.g. ### Title { #my-anchor }
        custom_id = re.search(r"\{[^}]*#([A-Za-z0-9_-]+)[^}]*\}", heading_raw)
        if custom_id:
            anchors.add(custom_id.group(1).lower())
            continue

        # Build standard MkDocs slug from heading
        clean = re.sub(r"\{[^}]*\}", "", heading_raw)
        clean = re.sub(r"<[^>]+>", "", clean)
        clean = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", clean)
        clean = re.sub(r"[`*_~.]", "", clean).strip().lower()
        clean = unicodedata.normalize("NFKD", clean).encode("ascii", "ignore").decode("ascii")
        slug = re.sub(r"[^\w\s-]", " ", clean)
        slug = re.sub(r"[\s-]+", "-", slug).strip("-")
        if not slug:
            empty_count = counts.get("_empty", 0) + 1
            counts["_empty"] = empty_count
            slug = f"_{empty_count}"
        if not slug:
            continue

        if slug in seen_counts:
            seen_counts[slug] += 1
            anchors.add(f"{slug}_{seen_counts[slug]}")
        else:
            seen_counts[slug] = 0
            anchors.add(slug)

    return anchors

def analyze_markdown_metrics(file_path: Path, docs_root: Path, lang: str) -> dict:
    """Extracts structure and quality metrics from a Markdown file."""
    try:
        raw = file_path.read_text(encoding="utf-8")
    except Exception:
        return {}

    # Remove frontmatter
    body = raw.strip()
    if body.startswith("---"):
        lines = body.splitlines()
        for i in range(1, len(lines)):
            if lines[i].strip() == "---":
                body = "\n".join(lines[i + 1:]).strip()
                break

    if not body:
        return {"empty": True}

    # Count code blocks and mask them out for text analysis
    code_blocks = len(re.findall(r"```", body)) // 2
    text_no_code = re.sub(r"```[\s\(\S\)]*?```", "", body)

    # Headings (H1-H4), images, tables, admonitions (MkDocs !!!)
    heading_matches = re.findall(r"^(#{1,4})\s+(.+)$", text_no_code, flags=re.MULTILINE)
    headings = len(heading_matches)
    heading_list = [f"{lvl} {title.strip()}" for lvl, title in heading_matches]

    image_matches = re.findall(r"!\[[^\]]*\]\(([^)\s]+)", text_no_code)
    images = len(image_matches)
    image_files = [Path(src).name for src in image_matches]

    captions = len(re.findall(r"\{[^}]*\bpp-figure\b[^}]*\}", text_no_code))
    untranslated_captions = len(re.findall(r"^Abbildung:", text_no_code, flags=re.MULTILINE)) if lang != "de" else 0
    lines = text_no_code.splitlines()
    uncaptioned_images = []
    for idx, line in enumerate(lines):
        img_m = re.search(r"!\[([^\]]*)\]\(([^)\s]+)", line)
        if img_m:
            prev_line = lines[idx - 1].strip() if idx > 0 else ""
            if "pp-figure" not in prev_line and "align-right" not in prev_line:
                uncaptioned_images.append(f"{Path(img_m.group(2)).name} (Alt: '{img_m.group(1)}')")

    tables = len(re.findall(r"^\|.+\|\s*\n\|[-:\s|]+\|", text_no_code, flags=re.MULTILINE))
    admonitions = len(re.findall(r"^!!!\s+\w+", text_no_code, flags=re.MULTILINE))

    # Sentences and words (without Markdown syntax)
    plain = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", text_no_code)
    plain = re.sub(r"[#>*_`|-]", " ", plain)
    sentences = len([s for s in re.split(r"[.!?。！？]+(?:\s|$)", plain) if len(s.strip()) > 3])
    words = len(plain.split())

    # 1. Check broken image paths (![alt](path))
    broken_images = []
    for img_src in image_matches:
        if img_src.startswith(("http://", "https://", "data:")):
            continue
        clean_img = img_src.split("#")[0].split("?")[0]
        resolved_img = (file_path.parent / clean_img).resolve()
        if not resolved_img.exists():
            broken_images.append(img_src)

    # 2. Check internal links & #anchors
    broken_links = []
    wrong_lang_links = []
    internal_link_list = []
    own_anchors = extract_heading_anchors(file_path)

    for link_text, raw_target in re.findall(r"(?<!!)\[([^\]]+)\]\(([^)\s]+)\)", text_no_code):
        if raw_target.startswith(("http://", "https://", "mailto:")):
            continue
        internal_link_list.append(f"[{link_text}]({raw_target})")

        parts = raw_target.split("#", 1)
        target = parts[0]
        anchor = parts[1].lower() if len(parts) > 1 and parts[1] else None

        if not target:
            # Pure jump link on the same page (#anchor)
            if anchor and anchor not in own_anchors:
                broken_links.append(f"#{anchor} (Anchor missing on this page)")
            continue

        if re.match(r"^/?(de|en|es|zh|fr|it|ja|pt)/", target) and not target.lstrip("/").startswith(f"{lang}/"):
            wrong_lang_links.append(target)
            continue

        resolved = (file_path.parent / target).resolve()
        target_md = resolved if resolved.exists() else (resolved.with_suffix(".md") if resolved.with_suffix(".md").exists() else None)
        if not target_md:
            broken_links.append(raw_target)
        elif anchor and target_md.suffix == ".md":
            target_anchors = extract_heading_anchors(target_md)
            if anchor not in target_anchors:
                broken_links.append(f"{raw_target} (Anchor #{anchor} missing in {target_md.name})")

    # 3. Check admonition indentation (!!! note / !!! tip needs 4 spaces indentation)
    format_warnings = []
    for idx, line in enumerate(lines):
        adm_m = re.match(r"^(\s*)!!!\s+(\w+)", line)
        if adm_m:
            base_indent = len(adm_m.group(1))
            # Search for next non-empty line
            for next_idx in range(idx + 1, len(lines)):
                nxt = lines[next_idx]
                if not nxt.strip():
                    continue
                expanded = nxt.expandtabs(4)
                next_indent = len(expanded) - len(expanded.lstrip(" "))
                if next_indent < base_indent + 4:
                    format_warnings.append(f"Line {idx + 1}: '!!! {adm_m.group(2)}' has insufficient indentation (<4 spaces)")
                break

    # Forgotten placeholders / TODOs
    markers = re.findall(r"\b(TODO|FIXME|TBD|WIP)\b", text_no_code)

    return {
        "headings": headings,
        "headingList": heading_list,
        "images": images,
        "imageFiles": image_files,
        "brokenImages": broken_images,
        "captions": captions,
        "untranslatedCaptions": untranslated_captions,
        "uncaptionedImages": uncaptioned_images,
        "codeBlocks": code_blocks,
        "tables": tables,
        "admonitions": admonitions,
        "formatWarnings": format_warnings,
        "sentences": sentences,
        "words": words,
        "internalLinks": len(internal_link_list),
        "internalLinkList": internal_link_list,
        "brokenLinks": broken_links,
        "wrongLangLinks": wrong_lang_links,
        "markers": len(markers),
    }


def build_tree(pages: list[dict]) -> dict:
    tree = {}
    for page in pages:
        current = tree
        segments = page.get("pathSegments", [])
        if not segments:
            continue

        for segment in segments[:-1]:
            current = current.setdefault(segment, {})

        current[segments[-1]] = {
            "id": page["id"],
            "displayName": page["displayName"],
            "status": page["status"],
            "languages": page["languages"],
            "presentIn": page["presentIn"],
            "inAllLanguages": page["inAllLanguages"],
            "exclusiveTo": page["exclusiveTo"],
            "contentStatus": page["contentStatus"],
            "pathSegmentsByLang": page.get("pathSegmentsByLang", {}),
        }
    return tree


def build_section_coverage(pages: list[dict], languages: list[str]) -> dict:
    sections: dict[str, list[dict]] = {}
    for page in pages:
        sections.setdefault(page["section"], []).append(page)

    result = {}
    for section, section_pages in sorted(sections.items()):
        total = len(section_pages)
        result[section] = {}
        for lang in languages:
            count = sum(
                1 for p in section_pages
                if p["contentStatus"].get(lang, "NOT_PRESENT") != "NOT_PRESENT"
            )
            coverage = round((count / total) * 100, 1) if total else 0
            result[section][lang] = {
                "pages": count,
                "coverage": coverage,
            }
    return result


def build_content_summary(pages: list[dict], languages: list[str]) -> dict:
    result = {}
    for lang in languages:
        result[lang] = {"CONTENT": 0, "TITLE_ONLY": 0, "NOT_PRESENT": 0}
        for page in pages:
            status = page["contentStatus"].get(lang, "NOT_PRESENT")
            result[lang][status] += 1
    return result

IMAGE_EXTENSIONS = {".png", ".jpg", ".jpeg", ".gif", ".svg", ".webp", ".bmp", ".ico"}


def find_unused_images_by_lang(repo_root: Path, docs_root: Path, languages: list[str]) -> dict[str, list[dict]]:
    """Finds image files inside docs/<lang>/**/images/ that are not referenced anywhere."""
    referenced: set[Path] = set()
    scan_dirs = [repo_root / "docs", repo_root / "config", repo_root / "overrides"]

    for base_dir in scan_dirs:
        if not base_dir.exists():
            continue
        for src_file in base_dir.rglob("*"):
            if not src_file.is_file() or src_file.suffix.lower() not in {".md", ".yml", ".yaml", ".html"}:
                continue
            try:
                content = src_file.read_text(encoding="utf-8")
            except Exception:
                continue

            for m in re.finditer(r"!\[[^\]]*\]\(([^)\s]+)", content):
                ref = m.group(1).split("#")[0].split("?")[0]
                if not ref.startswith(("http://", "https://", "data:")):
                    referenced.add((src_file.parent / ref).resolve())

            for m in re.finditer(r'(?:src|href)=["\']([^"\']+)["\']', content):
                ref = m.group(1).split("#")[0].split("?")[0]
                if not ref.startswith(("http://", "https://", "data:", "mailto:", "#")):
                    referenced.add((src_file.parent / ref).resolve())
                    referenced.add((docs_root / ref.lstrip("/")).resolve())

    unused_by_lang: dict[str, list[dict]] = {}
    for lang in languages:
        lang_dir = docs_root / lang
        orphans = []
        for f in sorted(lang_dir.rglob("*")):
            if not f.is_file() or f.suffix.lower() not in IMAGE_EXTENSIONS:
                continue
            if "images" not in f.parts:
                continue
            if f.resolve() not in referenced:
                siblings = [s.name for s in f.parent.iterdir() if s.is_file() and s.resolve() in referenced]
                orphans.append({
                    "path": f.relative_to(repo_root).as_posix(),
                    "folder": f.parent.relative_to(repo_root).as_posix(),
                    "file": f.name,
                    "activeInFolder": len(siblings) > 0,
                })
        unused_by_lang[lang] = orphans
    return unused_by_lang

def build_audit(unified_folders: bool = False) -> dict:
    repo_root = Path(__file__).resolve().parent.parent
    docs_root = repo_root / "docs"
    languages = discover_languages(docs_root)

    # 1. Detect duplicate filenames (e.g. index.md)
    duplicate_stems = set()
    if not unified_folders:
        for lang in languages:
            seen = set()
            for md_file in (docs_root / lang).rglob("*.md"):
                if md_file.stem in seen:
                    duplicate_stems.add(md_file.stem)
                seen.add(md_file.stem)

    # 2. Group all files by their canonical ID
    grouped: dict[str, dict[str, Path]] = {}
    for lang in languages:
        lang_dir = docs_root / lang
        for md_file in lang_dir.rglob("*.md"):
            rel_path = md_file.relative_to(lang_dir).with_suffix("")
            page_id = get_canonical_id(rel_path, duplicate_stems, unified_folders)
            grouped.setdefault(page_id, {})[lang] = md_file

    # 3. Build page objects & dynamic statistics
    pages = []
    in_all_languages_count = 0
    lang_stats = {
        lang: {
            "totalPresent": 0,
            "exclusive": 0,
            "missing": 0,
            "content": 0,
            "titleOnly": 0,
        }
        for lang in languages
    }

    for page_id in sorted(grouped.keys()):
        lang_files = grouped[page_id]
        present_langs = sorted(lang_files.keys())

        # Select representative path for metadata (prefer 'en' if present)
        sample_lang = "en" if "en" in lang_files else present_langs[0]
        sample_rel_path = lang_files[sample_lang].relative_to(docs_root / sample_lang).with_suffix("")

        is_in_all = len(present_langs) == len(languages)
        is_exclusive = len(present_langs) == 1
        exclusive_lang = present_langs[0] if is_exclusive else None

        if is_in_all:
            in_all_languages_count += 1

        # Compatible status field for dashboard filters (mapped / <lang>-exclusive / partial)
        if is_in_all:
            status = "mapped"
        elif is_exclusive:
            status = f"{exclusive_lang}-exclusive"
        else:
            status = "partial"

        language_flags = {}
        content_status = {}
        paths = {}
        path_segments_by_lang = {}
        metrics_by_lang = {}  # <-- NEW

        for lang in languages:
            if lang in lang_files:
                file_path = lang_files[lang]
                c_status = determine_content_status(file_path)
                rel_lang_path = file_path.relative_to(docs_root / lang).with_suffix("")
                language_flags[lang] = True
                content_status[lang] = c_status
                paths[lang] = f"docs/{lang}/{file_path.relative_to(docs_root / lang).as_posix()}"
                path_segments_by_lang[lang] = list(rel_lang_path.parts)
                metrics_by_lang[lang] = analyze_markdown_metrics(file_path, docs_root, lang) 

                lang_stats[lang]["totalPresent"] += 1
                if is_exclusive:
                    lang_stats[lang]["exclusive"] += 1
                if c_status == "CONTENT":
                    lang_stats[lang]["content"] += 1
                elif c_status == "TITLE_ONLY":
                    lang_stats[lang]["titleOnly"] += 1
            else:
                language_flags[lang] = False
                content_status[lang] = "NOT_PRESENT"
                lang_stats[lang]["missing"] += 1

        pages.append({
            "id": page_id,
            "displayName": sample_rel_path.stem.replace("-", " ").replace("_", " ").title(),
            "pathSegments": list(sample_rel_path.parts),
             "pathSegmentsByLang": path_segments_by_lang,
            "section": determine_section(sample_rel_path.as_posix()),
            "status": status,
            "languages": language_flags,
            "presentIn": present_langs,
            "inAllLanguages": is_in_all,
            "exclusiveTo": exclusive_lang,
            "contentStatus": content_status,
            "paths": paths,
            "metrics": metrics_by_lang,
        })

    target_universe = len(pages)

    # Top-level coverage & translationDebt for the dashboard
    coverage = {}
    translation_debt = {}
    for lang in languages:
        present = lang_stats[lang]["totalPresent"]
        pct = round((present / target_universe) * 100, 1) if target_universe else 0
        lang_stats[lang]["coveragePct"] = pct
        coverage[lang] = {
            "pages": present,
            "coverage": pct,
        }
        translation_debt[lang] = target_universe - present

    exclusive_summary = {
        f"{lang}Exclusive": lang_stats[lang]["exclusive"]
        for lang in languages
    }
    unused_images = find_unused_images_by_lang(repo_root, docs_root, languages)

    return {
        "languages": languages,
        "summary": {
            "total": target_universe,
            "targetUniverse": target_universe,
            "languages": len(languages),
            "inAllLanguages": in_all_languages_count,
            "mappedPages": in_all_languages_count,
            **exclusive_summary,
            "byLanguage": lang_stats,
        },
        "coverage": coverage,
        "sectionCoverage": build_section_coverage(pages, languages),
        "contentSummary": build_content_summary(pages, languages),
        "translationDebt": translation_debt,
        "unusedImages": unused_images,
        "tree": build_tree(pages),
        "pages": pages,
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", default="audit.json", help="Output audit JSON")
    parser.add_argument(
        "--unified-folders",
        action="store_true",
        help="Enable once folder structure is identical across all languages",
    )
    args = parser.parse_args()

    audit = build_audit(unified_folders=args.unified_folders)

    out_path = Path(args.output)
    if not out_path.is_absolute():
        out_path = Path(__file__).resolve().parent / out_path

    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(audit, f, indent=2, ensure_ascii=False)

    summary = audit["summary"]
    print(f"Audit written to: {out_path}")

    print(f"Total: {summary['total']} | In all languages: {summary['inAllLanguages']}")
    for lang, stats in summary["byLanguage"].items():
        print(
            f"  {lang.upper()}: {stats['totalPresent']} present "
            f"({stats['exclusive']} exclusive, {stats['missing']} missing, {stats['coveragePct']}%)"
        )


if __name__ == "__main__":
    main()
