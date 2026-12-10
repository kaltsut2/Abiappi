#!/bin/sh
# Kaikki testit kerralla:  sh tyokalut/testaa.sh
set -e
cd "$(dirname "$0")/.."
echo "— syntaksi —"
for f in moottori.js kaavat.js piirturi.js ruotsi.js englanti.js matikka.js \
         yotehtavat.js yokoe.js yoomat.js yokoonti.js synkka.js vastauskentta.js omatsanat.js; do
  node --check "$f" && echo "  $f ok"
done
echo "— aineistot —"
python3 -c "
import json, glob
for f in ('sanasto.json','englanti.json','matikka.json','yotehtavat.json'): json.load(open(f))
# Englannin kokeet ovat omina tiedostoinaan, ja luettelon on vastattava niitä:
# puuttuva koe näkyisi sovelluksessa tyhjänä listana eikä virheenä.
luettelo = json.load(open('englanti-kokeet/index.json'))
tiedostot = {f.split('/')[-1][:-5] for f in glob.glob('englanti-kokeet/20*.json')}
nimet = {k['koe'] for k in luettelo['kokeet']}
assert nimet == tiedostot, f'luettelo ja tiedostot eroavat: {nimet ^ tiedostot}'
for k in luettelo['kokeet']: json.load(open(f\"englanti-kokeet/{k['koe']}.json\"))
print(f'  json ok ({len(nimet)} englannin koetta)')
"
echo "— yksikkötestit —"
node tyokalut/testaa_kaavat.js
node tyokalut/testaa_piirturi.js
node tyokalut/testaa_aineisto.js
