#!/bin/sh
# Builds masters/ and the brand book (index.html) from the numbers in scripts/. macOS (qlmanage, sips, iconutil).
# PY: a Python with fontTools (pip install fonttools); default python3.
set -e
cd "$(dirname "$0")"
PY=${PY:-python3}
$PY scripts/gen.py
$PY scripts/wordmark.py fonts/SchibstedGrotesk.ttf
$PY scripts/social.py
$PY scripts/book.py
$PY scripts/site.py
