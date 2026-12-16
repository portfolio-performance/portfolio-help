#!/bin/bash

# serve.sh [en|de|de-v2]   -- Standard: en
VARIANT="${1:-en}"

# Activate venv if it exists
if [ -d ".venv" ]; then
    source .venv/bin/activate
else
    echo "No .venv found. Create it with: python3 -m venv .venv"
    exit 1
fi

# Move into the requested config folder
cd "config/${VARIANT}" || { echo "Directory config/${VARIANT} not found"; exit 1; }

if ! [ -f mkdocs.yml ]; then
    echo "config/${VARIANT}/mkdocs.yml not found."
    exit 1
fi

# Check if mkdocs is installed
if ! command -v mkdocs >/dev/null 2>&1; then
    echo "mkdocs not found in the virtual environment."
    echo "Install it with: pip install mkdocs mkdocs-material"
    exit 1
fi

echo "Serving '${VARIANT}' from config/${VARIANT} ..."
mkdocs serve --dirtyreload --livereload -a localhost:8005

