#!/usr/bin/env bash
# Download Barron's TOEFL iBT 15th Edition PDF provided by the user.
# Run on your own machine/network (some sandboxes block this host), then
# keep the PDF out of git — it is already covered by .gitignore.
set -euo pipefail
URL="https://dl.languagecentre.ir/barron/TOEFL_iBT_15th_Edition.pdf"
OUT="books/TOEFL_iBT_15th_Edition.pdf"
mkdir -p books
curl -L --fail --retry 3 -o "$OUT" "$URL"
file "$OUT" || true
ls -lh "$OUT"
