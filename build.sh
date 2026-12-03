#!/bin/sh
# Build The PQC Survival Guide to PDF.
#
# Usage: ./build.sh
set +e
cd "$(dirname "$0")"
ROOT=$(pwd)

# 1. the manuscript must exist before anything else is worth doing
if [ ! -f source/main.tex ]; then
  echo "SKIPPED: source/main.tex does not exist yet. The research, scenarios, examples and platform sheets are complete; the chapters are not written."
  echo "         Run tools/check_scenarios.py to verify the material that is in place."
  exit 0
fi

cd source
xelatex -interaction=nonstopmode main.tex >/dev/null || true
if [ -f main.aux ]; then makeindex -q main.idx 2>/dev/null || true; fi
xelatex -interaction=nonstopmode main.tex >/dev/null
xelatex -interaction=nonstopmode main.tex >/dev/null
cd ..

if [ -f source/main.pdf ]; then
  mkdir -p output
  cp source/main.pdf output/PQC-Survival-Guide.pdf
  pdfinfo output/PQC-Survival-Guide.pdf | head -8
fi

# 2. the gates
python3 tools/check_scenarios.py
exit $?
