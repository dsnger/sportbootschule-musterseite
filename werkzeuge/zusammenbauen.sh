#!/bin/sh
# Baut Grundfassung und Varianten und legt sie wie auf GitHub Pages zusammen: ZIEL/, ZIEL/variante-a/ ...
set -e
ZIEL=${1:-docs}
cd "$(dirname "$0")/../src"
python3 build.py
for v in a b c; do VARIANTE=$v python3 build.py; done
cd ../werkzeuge
for v in a b c; do node marke_varianten.mjs ../dist-variante-$v ../src/assets/img; done
cd ..
rm -rf "$ZIEL" && cp -r dist "$ZIEL"
for v in a b c; do cp -r dist-variante-$v "$ZIEL/variante-$v"; done
echo "fertig: $ZIEL"
