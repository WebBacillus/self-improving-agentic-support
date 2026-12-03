#!/bin/sh
# Rebuild the report HTML from artifacts, then print it to PDF with headless Chrome.
set -eu
cd "$(dirname "$0")/../.."
python3 docs/final-report/build_report.py
CHROME="${CHROME:-/Applications/Google Chrome.app/Contents/MacOS/Google Chrome}"
"$CHROME" --headless --disable-gpu --no-pdf-header-footer \
  --print-to-pdf="docs/final-report/final-report.pdf" \
  "file://$(pwd)/docs/final-report/final-report.html"
echo "wrote docs/final-report/final-report.pdf"
