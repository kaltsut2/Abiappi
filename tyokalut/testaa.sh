#!/bin/sh
# Kaikki testit kerralla:  sh tyokalut/testaa.sh
set -e
cd "$(dirname "$0")/.."
echo "— syntaksi —"
for f in moottori.js kaavat.js piirturi.js ruotsi.js englanti.js matikka.js; do
  node --check "$f" && echo "  $f ok"
done
echo "— aineistot —"
python3 -c "import json;[json.load(open(f)) for f in ('sanasto.json','englanti.json','matikka.json','yotehtavat.json')];print('  json ok')"
echo "— yksikkötestit —"
node tyokalut/testaa_kaavat.js
node tyokalut/testaa_piirturi.js
node tyokalut/testaa_aineisto.js
