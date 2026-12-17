# Contributing to Portfolio Performance Manual

## Contents

- [Setup](#setup)
    - [Source files of the Portfolio Performance Manual](#source-files-of-the-portfolio-performance-manual)
    - [MkDocs & Material for MkDocs](#mkdocs--material-for-mkdocs)
    - [Plugins](#plugins)
    - [Version control](#version-control)
    - [Your first pull request, step by step](#your-first-pull-request-step-by-step)
    - [Before you open a pull request](#before-you-open-a-pull-request)
- [Style guide](#style-guide)
    - [Navigation](#navigation)
    - [Spelling and Grammar](#spelling-and-grammar)
    - [Images and videos](#images-and-videos)
    - [Figure captions](#figure-captions)
    - [Formulas or mathematical symbols](#formulas-or-mathematical-symbols)
- [Translations](#translations)

## Setup

The Portfolio Performance Manual is written in Markdown language and built with the open-source MkDocs static site generator and the Material for MkDocs framework.

### Source files of the Portfolio Performance Manual

The Markdown source files of the manual can be retrieved from [https://github.com/portfolio-performance/portfolio-help](https://github.com/portfolio-performance/portfolio-help). To contribute to the manual, you need to fork the repository and clone this repo locally; see [Github docs](https://docs.github.com/en/get-started/quickstart/contributing-to-projects) for a detailed workflow. The directory structure of the manual looks like this:

```
.
├─ config/
│    ├─ en/
│    │  └─ mkdocs.yml
│    ├─ de/
│    │  └─ mkdocs.yml
│    └─ zh/
│        └─ mkdocs.yml
│
├─ docs/
│    ├─ root/
│    │   ├─ redirects from old URLs ...
│    │   └─ CNAME
│    ├─ en/
│    │   └─ index.md
│    │   ├─ assets
│    │   │    ├─ demo-portfolio.xml
│    │   ├─ concepts
│    │   │    ├─ account.md
│    │   │    ├─ xxx.md
│    │   ├─ getting-started
│    │   ├─ ...     
│    ├─ de/
│    │   └─ index.md
│    └─ zh/
│        └─ index.md
│
└─ overrides/
     ├─ assets/
     │   ├─ images/
     │   │    ├─ favicon.ico
     │   │    └─ logo.svg
     │   ├─ javascripts/
     │   │    └─ katex.js
     │   └─ stylesheets/
     │        └─ extra.css
     └─ partials/
              └─ source.html

```

At present, the manual is available in three languages: English (en), German (de) and Chinese (zh). All documentation pages should be stored within these directories; including images and assets (e.g. demo-portfolio.xml). Each language is a separate version and contributors translate the content manually. The folder and file names are the same in all languages (for example `getting-started/installation.md`); see [Translations](#translations).

Use your favorite (Markdown) text editor to make corrections to the (local) source files. Upon finishing, create a Pull Request to the maintainer of the Portfolio Performance manual. If accepted, your changes will be visible within minutes. 

### MkDocs & Material for MkDocs
Only if you need to view your changes locally and within the integrated Materials framework, you need to install the Python modules from `requirements.txt` (see [MkDocs installation](https://www.mkdocs.org/user-guide/installation/) and [Material for MkDocs](https://squidfunk.github.io/mkdocs-material/getting-started/)). The commands to build the site and to preview a single language with `serve.sh` are in the [README](README.md#build-locally).

Minor changes can be easily previewed within your Markdown editor.

### Plugins

The plugins and extensions, and their exact versions, are specified in `requirements.txt`:

- mkdocs-caption
- mkdocs-git-revision-date-localized-plugin
- mkdocs-material
- pymdown-extensions


The `mkdocs-caption` is needed to insert numbered figure captions on pages. The second plugin `revision-date` will add 'Last update: month, day, year' at the bottom of each page. `material` is being used for navigation, search, and table of contents. `pymdown-extensions` is used for headlines, codeblocks, links, and pictures.

### Version control
Since the Portfolio Performance manual is being maintained in GitHub, version control is already in place. Please pay special attention to the following:

Commit Frequency: Try to make changes to only one page of the manual per commit. Try not to improve multiple pages all at once. If the changes are very small, scattered, and mostly stylistic or grammatical changes, you can include them in one commit with a customized message.

Commit Message: To assist other team members or your future self, a clear commit message is necessary. Preferably, use a verb (adding, updating, deleting, ...) in combination with the page name with the .md extension; for example, `adding buy.md`. More info can be given in the description (leave one blank line).

The Portfolio Performance manual uses many screenshots to clarify concepts. Sooner or later, these images will need to be updated. It is important to have then a correct Portfolio Performance source file, including the correct transactions. In the Assets folder, there is a `demo-portfolio.xml` file (which is also under version control). Ensure that with each commit, this demo file is in the correct state. For example, on the page `buy.md`, some securities are purchased on a certain date at a certain price, etc. These details are usually visible in the screenshot. Therefore, make sure that these details are included in `demo-portfolio.xml`. Also, avoid adding changes that you will only need later. The demo file should exactly reflect the environment in which this manual page was created or modified.

If you later need this file to recreate the screenshots, you can easily retrieve them with `git checkout` from the respective commit.

### Your first pull request, step by step

Contributing to a GitHub project such as the Portfolio Performance manual may seem intimidating at first due to the number of steps involved. However, once you've completed the process, you'll find it to be straightforward and simple thereafter.

We'll start by providing a broad overview. The following 5 steps are needed.

1. **Forking**: Forking creates a personal (independent) copy of someone else's project. This allows you to freely experiment with changes without affecting the original project.

2. **Cloning**: Cloning is the process of downloading a copy of the repository from GitHub to your local machine. This allows you to work on the project locally, using your preferred tools and editors.

3. **Committing**: Committing is the process of saving your changes locally. In Git, every time after you made changes, you need to commit those changes, which saves a snapshot of your work at that point in time.

4. **Pushing**: Pushing is the process of uploading your local repository, including all of your commits, to your GitHub account. This updates your forked repository on GitHub with your latest changes.

5. **Creating a Pull Request**: Once you've pushed your changes to GitHub, the next step is to notify the original repository maintainers of your changes. This is done by creating a pull request. In the pull request, you propose your changes and request that the original repository maintainers pull your changes into their repository.


The following step-by-step guide assumes that you are a novice and do not have a GitHub account.

1. **Create a GitHub Account (if you don't already have one)**
    - Go to [GitHub](https://github.com/) and click on `Sign up`.
    - Fill in your details and follow the instructions to create your account.

2. **Fork the Portfolio Help Repository**
    - Go to the [portfolio-help repository](https://github.com/portfolio-performance/portfolio-help).
    - Click on the `Fork` button at the top right corner. This creates a copy of the repository in your account.

3. **Install Git Locally**
    - Download and install Git from the [official website](https://git-scm.com/downloads).
    - Open your terminal (Command Prompt on Windows, Terminal app on macOS) and verify the installation by typing `git --version`. You should see a version number which means Git is installed correctly.

4. **Clone the Portfolio Help Repository Locally**
    - On your GitHub page, go to your forked repository.
    - Click on the `Code` button and copy the URL.
    - Open your terminal, navigate to the directory where you want to clone the repository using `cd <directory>`.
    - Clone the repository by typing `git clone <URL>`.

5. **Make Changes**
    - The following instructions assume that you are working with a simple editor e.g. Notepad. If you are using a tool such as Visual Studio Code, things are a lot easier. 
    - Navigate into the cloned repository directory (`cd portfolio-help`).
    - Create a new branch for your changes (`git checkout -b <branch-name>`).
    - Make your changes in the repository files.

6. **Commit and Push Your Changes**
    - Stage the page you changed, e.g. `git add docs/en/getting-started/installation.md`. Commit one page at a time (see [Version control](#version-control)).
    - Commit with a message that names the page, e.g. `git commit -m "Updating installation.md: add Linux desktop entry"`.
    - Push your changes to your GitHub (`git push origin <branch-name>`).

7. **Create a Pull Request**
    - Go to your GitHub page and navigate to your forked repository.
    - Click on `Pull request` and then `New pull request`.
    - Select your branch from the drop-down menu and click `Create pull request`.
    - Fill in the details of your changes and then click `Create pull request`.

8. **Check the Result and Wait for Review**
    - GitHub runs the checks described in [Before you open a pull request](#before-you-open-a-pull-request). If one fails, open its details, fix the problem, and push again.
    - Once you've submitted your pull request, wait for the repository maintainers to review your changes. They may ask for some modifications or improvements before merging your changes.

There are lots of tutorials on YouTube: search for github + one of the previous keywords "fork", "clone", "commit", ...

### Before you open a pull request

Every pull request is checked automatically. You can run the same checks locally (after `pip install -r requirements.txt`) to avoid surprises:

| Check | Command | Result |
|---|---|---|
| Image links | `python .github/scripts/validate_images.py` | fails if a page links to an image that does not exist |
| Unused images | `python .github/scripts/find_unused_images.py` | lists images in `images` folders that no page uses (warning only, please remove them) |
| Page metadata | `python .github/scripts/validate_markdown_metadata.py` | lists pages without front matter or without `title` (warning only, please fix them) |
| Build | `mkdocs build -f config/<language>/mkdocs.yml` | fails if MkDocs cannot build a language |
| Links | `linkchecker site/` (after the build, see the [README](README.md#build-locally)) | fails if a link in the built site is broken |

Each page starts with a front matter block. `title` is required, `description` is recommended. If you change the content of a page, add an entry under `changes:`:

```yaml
---
title: Installation
description: Guide to installing Portfolio Performance on Windows, macOS, and Linux.
changes:
  - date: 2026-12-03
    author: your-github-name
    description: Added a desktop entry for the manual installation on Linux
---
```

For a broader overview across all languages (missing pages, broken anchors, inconsistent formatting), use the tools in the [audit](audit/README.md) folder. The dashboard of the current master is published at [help.portfolio-performance.info/audit](https://help.portfolio-performance.info/audit/dashboard.html).

## Style guide

A documentation style guide is a set of standards for document writing, ensuring consistency in style and formatting. Numerous comprehensive style guides are available. Below, we describe only a few style rules that are specific to the Portfolio Performance manual. For all other situations, we recommend consulting the [Microsoft Writing Style Guide](https://learn.microsoft.com/en-us/style-guide/welcome/), which covers topics such as the capitalization of words, numbers, and the choice between active and passive voice.

### Navigation
The manual is organized into three levels of navigation: the top menu, left sidebar, and right sidebar.

- The top menu displays the primary sections of the manual, such as `About`, `Getting Started`, and `Basic Concepts` 

   Figure: Top-level menu. {class="pp-figure"}

   ![](overrides/assets/images/top-level-menu.png)


- The left sidebar provides the structure of the selected top menu item, including all chapters and pages within it, e.g. `Getting started`.

- The right sidebar displays an overview of all header topics on the currently viewed page, e.g. `Create portfolio`.

The navigation structure is described in the mkdocs.yml files; one for each language.

```yaml
nav:
  - About this manual: index.md
  - Getting started:
      - Getting started: getting-started/index.md
      - Installation: getting-started/installation.md
      - ...
```
- If you wish to deviate from the title provided in the Yaml configuration file, insert a `Heading-1` title at the top of the page.
- Employ `Heading-2` and `Heading-3` titles for each new topic within a page. These titles will feature as entries in the Table of Contents (on the right-hand side) and can be referenced for sub-sections on a webpage.

### Spelling and Grammar

- Before submitting your changes via a pull request, meticulously proofread and edit your text. Check for any spelling and grammar errors, ensuring your writing is clear and concise. Utilize an AI tool, if necessary, to enhance your writing.
- Maintain consistency in spelling. The manual uses **American English**: *visualize*, *categorize*, *recognize*, *organize*, *analyze*, *color*, *behavior*, *labeled*, *canceled*. Also prefer *cash flow*, *email*, *drop-down*, *pop-up*, *double-click*, *time frame*, and *startup*. Write the product name as *Portfolio Performance* (two words), except inside file names such as `PortfolioPerformance-X.X.X-setup.exe`.
- **Capitalization of application terms** depends on whether you are *quoting the application* or *describing a concept*.
    - When you quote the application — menu paths, buttons, field labels, dialog names, column headers, and CSV import/export column names — reproduce the label exactly as the application shows it and enclose it in backticks: `Reporting Period`, `Gross Amount`, `View > Reports > Performance`.
    - When the same words describe the concept in running text, write them in lowercase without backticks: "choose a reporting period to see the performance", "the purchase value is calculated using FIFO".
    - Rule of thumb: **capitalization follows the backticks.** If a phrase reads naturally with "the ... field", "the ... menu", or "the ... column" in front of it, it is a label — use backticks and the application's capitalization.
    - Exceptions: product names (Portfolio Performance) and other proper nouns stay capitalized anywhere. Tables and figure captions that list field or column names are themselves quoting the application, so they keep its capitalization.
- Enclose instructions like `Accounts > Cash Account > right-click` and similar information, such as formulas, dates, and share names, within backticks.

### Images and videos

Images and videos are stored in subfolders named `images` at the level of the document. This means that there could be several `images` folders. However, this seems a better solution than one single image folder: better scalability, contextual meaning, and easier linking. Attention should be given to possible duplication of images. The naming convention follows the Kebab case, where spaces are replaced with hyphens. Additionally, the image names indicate their purpose, source or origin. For instance, "mnu-transaction-buy.png" is a screenshot, produced from the top-level menu `Transaction > Buy`.

If you want to annotate a screenshot with text, arrows, boxes, and more, use an SVG file and embed the screenshot as a background image. For example, in Inkscape, you can easily paste the screenshot from the clipboard onto the canvas and then save the resulting image as an SVG.

Consider using the existing demo files located in the Assets folder. Ensure that screenshots do not include any confidential (financial) data. Check that the desktop background or any open file lists do not reveal private information. Preferably, utilize the dark mode of Portfolio Performance unless readability is compromised.

 Adjust the resolution of images based on their content; for instance, small pop-up menus may require lower resolution compared to larger screenshots. Minimize unnecessary details in screenshots to reduce the likelihood of future updates. Aim for a minimum resolution of Full HD (1080p) for videos.

### Figure captions

All images and tables in the manual should be accompanied by a numbered caption, allowing for easy reference in the text, such as "see Figure 1." The manual utilizes the [MkDocs Caption plugin](https://pypi.org/project/mkdocs-caption/) to automate this process.

To include a figure (or table) with a caption, insert the following code.

```
Figure: Example of Deposit Accounts. {class="pp-figure"}

![](../images/mnu-transaction-buy.png)
```
The figure caption is written after `Figure:`. You can add a class to the figure with `{class="myclass"}`. The keyword depends on the language: `Figure:` in English, `Abbildung:` in German, and `图：` in Chinese. The reference to the figure is plain Markdown syntax.


### Formulas or mathematical symbols

To include formulas or mathematical symbols, the manual uses the open-source [Katex library](https://katex.org/).

The `$$ ... $$` syntax is used to insert blocks. The `$ ... $` syntax is needed for inline additions; see [Mkdocs with Material theme](https://squidfunk.github.io/mkdocs-material/reference/math/).


Block

`$$CF_{t0} = \frac{CF_{t1}}{(1 + IRR)^\frac{t_1}{365}}+\frac{CF_{t2}}{(1 + IRR)^\frac{t_2}{365}}+...+ \frac{CF_{tn}}{(1 + IRR)^\frac{t_n}{365}}$$`

$$CF_{t0} = \frac{CF_{t1}}{(1 + IRR)^\frac{t_1}{365}}+\frac{CF_{t2}}{(1 + IRR)^\frac{t_2}{365}}+...+ \frac{CF_{tn}}{(1 + IRR)^\frac{t_n}{365}} \qquad\mathrm{(Eq 1)}$$

Inline

`The Simple Return formula looks like $r = \frac{(V_E - V_S)}{V_S}$`

The Simple Return formula looks like $r = \frac{(V_E - V_S)}{V_S}$

## Translations

The manual is available in English (en), German (de), and Chinese (zh). English is the reference version.

- Keep the languages in sync: the same sections and the same examples. Screenshots may show the application in the language of the page. If you change a page in one language and cannot update the others, say so in the pull request.
- Folder and file names are the same in all languages. Only the content, the `title`, and the `description` are translated; the navigation titles are set in `config/<language>/mkdocs.yml`.
- Quote application labels as the application shows them in that language, e.g. `Ansicht > Berichte > Performance` in German.
- German: follow [TRANSLATION_GUIDELINES.md](TRANSLATION_GUIDELINES.md).
- Chinese: follow [translation/GUIDE.zh.md](translation/GUIDE.zh.md) and [translation/TERMINOLOGY.zh.md](translation/TERMINOLOGY.zh.md).
