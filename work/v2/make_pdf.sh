#!/bin/sh
# Render all three parts of v2/print.html (?all) to v2/criminal-adjudication-v2.pdf with headless Chrome (bookmarks from the headings).
# Run after build_skeleton.py:  sh work/v2/make_pdf.sh
set -e
cd "$(dirname "$0")/../.."
CHROME="/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
"$CHROME" --headless=new --disable-gpu --no-pdf-header-footer --generate-pdf-document-outline \
  --run-all-compositor-stages-before-draw --virtual-time-budget=20000 \
  --print-to-pdf="$PWD/v2/criminal-adjudication-v2.pdf" "file://$PWD/v2/print.html?all" 2>/dev/null
ls -l v2/criminal-adjudication-v2.pdf
