#!/bin/sh
# Reproduce everything from the derived tables in data/derived/ (author-free extracts of the PBDB snapshot).
# To rebuild those from PBDB itself: python src/fetch_pbdb.py && python src/derive.py
set -e
python src/control_c0.py
python src/analysis.py data/derived results
python src/figure.py
