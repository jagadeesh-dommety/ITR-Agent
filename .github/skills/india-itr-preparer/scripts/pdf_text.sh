#!/bin/bash
# Extract text from PDFs into a private temp dir; prints the output path.
# Usage: pdf_text.sh file1.pdf [file2.pdf ...]; remove the exact output path and /tmp/pdfenv after use.
set -e
umask 077
if [ ! -x /tmp/pdfenv/bin/python ] || ! /tmp/pdfenv/bin/python -c 'import pypdf' >/dev/null 2>&1; then
  echo "pypdf is unavailable in /tmp/pdfenv. Ask for approval before creating the venv and installing it." >&2
  exit 2
fi
OUT=$(mktemp -d /tmp/pdftext.XXXX)
for f in "$@"; do
  /tmp/pdfenv/bin/python -c "import pypdf,sys;r=pypdf.PdfReader(sys.argv[1]);open(sys.argv[2],'w').write('\n\f'.join((p.extract_text() or '') for p in r.pages))" "$f" "$OUT/$(basename "$f" .pdf).txt"
done
echo "$OUT"
