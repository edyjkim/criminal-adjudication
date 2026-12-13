#!/bin/sh
# Render each part of v2/print.html to its own PDF with headless Chrome (bookmarks from the headings):
# the study guide, the case packet, and the class notes and problem sets.
# Run after build_skeleton.py:  sh work/v2/make_pdf.sh
set -e
cd "$(dirname "$0")/../.."
CHROME="/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
for pair in guide:study-guide packet:case-packet notes:class-notes; do
  part=${pair%%:*}; name=${pair#*:}
  "$CHROME" --headless=new --disable-gpu --no-pdf-header-footer --generate-pdf-document-outline \
    --run-all-compositor-stages-before-draw --virtual-time-budget=20000 \
    --print-to-pdf="$PWD/v2/criminal-adjudication-v2-$name.pdf" "file://$PWD/v2/print.html?part=$part" 2>/dev/null
done
ls -l v2/criminal-adjudication-v2-*.pdf
