# Portfolio Performance Manual

Visit the manual at [https://help.portfolio-performance.info/en](https://help.portfolio-performance.info/en/) (English version), [https://help.portfolio-performance.info/de](https://help.portfolio-performance.info/de/) (German version) or [https://help.portfolio-performance.info/zh](https://help.portfolio-performance.info/zh/) (Chinese version).

## Build locally

The manual is written in Markdown files and generated using [mkdocs](https://www.mkdocs.org) and [mkdocs-material](https://squidfunk.github.io/mkdocs-material/). The project uses a [multi-language setup](https://github.com/squidfunk/mkdocs-material/discussions/2346) with one configuration per language in `config/<language>/mkdocs.yml`.

To build the whole site, adapt the following instructions to your operating system:

```
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
mkdocs build -f config/en/mkdocs.yml
mkdocs build -f config/de/mkdocs.yml
mkdocs build -f config/zh/mkdocs.yml
cp -R docs/root/* site
cd site
python3 -m http.server
```

To preview a single language while you edit, run `./serve.sh en` (or `de`, `zh`) and open [http://localhost:8005](http://localhost:8005). The script expects the virtual environment in `.venv`.

## Contributing

Contributions are welcome — from fixing a typo to writing a new page.

- [CONTRIBUTING.md](CONTRIBUTING.md): how to contribute (including a step-by-step guide for your first pull request), the style guide, and the checks that run on every pull request.
- [TRANSLATION_GUIDELINES.md](TRANSLATION_GUIDELINES.md): rules for the German manual (Übersetzungsrichtlinien).
- [translation/GUIDE.zh.md](translation/GUIDE.zh.md) and [translation/TERMINOLOGY.zh.md](translation/TERMINOLOGY.zh.md): rules and terminology for the Chinese manual.
- [audit/README.md](audit/README.md): local tools to check pages, links, and images across all languages.
