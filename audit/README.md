Documentation Audit & Quality Dashboard

This folder contains local helper scripts and an interactive browser dashboard to check the Portfolio Performance documentation across all languages (de, en, zh).
They help you verify that:
• Every page exists in all languages and matches the folder structure.
• All internal links, #anchor jump links, and image paths work properly.
• Headings, code blocks, tables, and admonition boxes (!!!) are formatted consistently.
• Unused images or outdated assets are detected before creating a pull request.

Folder Contents


File	Purpose
generate_audit.py
	Scans docs/ across all languages and creates audit.json.
audit.json
	Generated report containing page coverage, structure trees, and quality checks.
dashboard.html
	Interactive local web dashboard to inspect audit.json in your browser.
find_orphans.py
	Finds unused images and asset files that are no longer referenced anywhere.


Prerequisites

• Python 3.10 or higher installed on your system (no extra third-party packages are required; only Python's built-in standard library is used).
• Open a terminal and navigate to the root directory of the repository (portfolio-help).

Step-by-Step Guide


1. Generate the Audit Report (audit.json)

Whenever you add, move, rename, or edit Markdown files, run the audit generator first so the report reflects your latest local changes:
Terminal or command line:
python3 audit/generate_audit.py

The script prints a short coverage summary in the terminal and writes the updated data to audit/audit.json.
Tip: You can run this command from the repository root (portfolio-help/) or directly from inside audit/. It will always update audit/audit.json.

2. Open the Interactive Dashboard in Your Browser

Because modern browsers block local HTML files from loading JSON files directly via file://, start a small local web server using Python:
Terminal or command line:
python3 -m http.server 8080 -d audit

1. Open your browser and go to: http://localhost:8080/dashboard.html
2. Keep the terminal window open while using the dashboard.
3. Whenever you edit Markdown files and re-run python3 audit/generate_audit.py, simply click the ↻ Reload JSON button in the dashboard to refresh the results without losing your current filters.
4. When you are done, press Ctrl + C in the terminal to stop the local server.

Helpful Dashboard Features

• Reference Selector (Top Right): Choose English (EN) (or any other language) as your 100% baseline to compare target languages against it.
• 10 Quality Check Cards: Click any card (e.g., Heading Levels, Broken Images, Broken Links & Anchors) to immediately filter the table below to pages with warnings in that category.
• Custom Checkboxes: Combine multiple quality checks freely or use All / None to focus on specific issues.
• Details Expander: Click (Details) on any warning row to see the exact missing link, anchor, or heading mismatch.
• Export Filtered CSV: Download your currently filtered table view as a semicolon-separated .csv file (UTF-8 with BOM for Excel).

3. Find Unused Images and Assets (find_orphans.py)

After deleting or restructuring pages, old screenshots or demo files might be left behind. find_orphans.py scans the repository across all languages, configs, and overrides to find files that are no longer referenced anywhere.

Check images/ folders across all languages (recommended default)

Terminal or command line:
python3 audit/find_orphans.py


Check a single language only

Terminal or command line:
python3 audit/find_orphans.py --lang de


Also include assets/ folders (sample portfolios, CSVs, PDFs)

Terminal or command line:
python3 audit/find_orphans.py --include-all-folders

Note: Many files inside assets/ are historical sample portfolios or test files kept intentionally. Always double-check before removing files from assets/.

Safely move unused files to a quarantine folder

Instead of deleting files right away, you can move them into a temporary folder (audit/orphans_<lang>/) to test your local MkDocs build first:
Terminal or command line:
python3 audit/find_orphans.py --lang de --quarantine

(Remember to delete any temporary audit/orphans_* folders before committing your changes.)

Recommended Workflow Before Creating a Pull Request

1. Run python3 audit/generate_audit.py and verify in dashboard.html that Broken Images and Broken Links & Anchors are at 100% (0 warnings).
2. Run python3 audit/find_orphans.py to make sure your changes did not leave behind unused screenshots.
3. Run the strict MkDocs build for all languages:Terminal or command line:
mkdocs build --strict -f config/en/mkdocs.yml
mkdocs build --strict -f config/de/mkdocs.yml
mkdocs build --strict -f config/zh/mkdocs.yml
