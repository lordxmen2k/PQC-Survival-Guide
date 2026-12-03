#!/bin/sh
# Build The PQC Survival Guide to PDF.
#
# Usage: ./build.sh
#
# The gates run before the typesetting, so a broken manuscript is caught
# in seconds rather than in minutes. The scenario gate is the editorial
# contract from BUILD_NOTES.md, enforced mechanically.
set +e
cd "$(dirname "$0")"
BOOK=$(pwd)
ROOT=$(cd .. && pwd)

# ---------------------------------------------------------------------
# 1. the manuscript must exist
# ---------------------------------------------------------------------
if [ ! -f source/main.tex ]; then
  echo "SKIPPED: source/main.tex does not exist yet."
  exit 0
fi

# ---------------------------------------------------------------------
# 2. the lint gate and the generators
# ---------------------------------------------------------------------
python3 build/lint_tex.py --fix || exit 1
python3 build/make_glossary.py || exit 1
python3 build/make_body.py || exit 1
python3 build/make_figures.py || exit 1

# ---------------------------------------------------------------------
# 3. the covers, when the artwork is present
# ---------------------------------------------------------------------
if [ -f figures/cover_art.jpg ]; then
  python3 build/make_cover_art.py || exit 1
  for name in cover_front cover_back; do
    ( cd source && xelatex -interaction=nonstopmode "$name.tex" >/dev/null 2>&1 \
      && xelatex -interaction=nonstopmode "$name.tex" >/dev/null 2>&1 ) \
      && cp "source/$name.pdf" "figures/$name.pdf" \
      && echo "wrote figures/$name.pdf" \
      || echo "FAILED: $name"
  done
fi

# ---------------------------------------------------------------------
# 4. typeset
# ---------------------------------------------------------------------
cd source
rm -f main.aux main.log main.pdf main.toc main.idx main.ind main.lof main.lot
xelatex -interaction=nonstopmode main.tex >/dev/null 2>&1
if [ -f main.idx ]; then makeindex -q main.idx 2>/dev/null; fi
xelatex -interaction=nonstopmode main.tex >/dev/null 2>&1
xelatex -interaction=nonstopmode main.tex >/dev/null 2>&1
cd ..

if [ -f source/main.pdf ]; then
  mkdir -p output
  cp source/main.pdf output/PQC-Survival-Guide.pdf
  pdfinfo output/PQC-Survival-Guide.pdf | head -6
else
  echo "FAILED: no PDF was produced"
  grep -n '^!' source/main.log | head -10
  exit 1
fi

# ---------------------------------------------------------------------
# 5. the gates
# ---------------------------------------------------------------------
python3 build/verify.py || exit 1
cd "$ROOT"
python3 tools/check_scenarios.py || exit 1
echo "ALL GATES PASSED"
exit 0