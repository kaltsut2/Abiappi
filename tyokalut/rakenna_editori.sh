#!/bin/sh
# Rakentaa kirjastot/abitti-editori.js:n – YTL:n rich-text-editorin, saman jota
# käytetään Abitissa ja oikeassa yo-kokeessa. Tulos on commitoitu repoon, joten
# tätä tarvitsee ajaa vain kun editoria päivitetään.
#
# Lähde on kirjastot/abitti-editori-lahde.js. Kaavat ladotaan MathJaxilla
# SVG-data-URLeiksi, koska rich-text-editor hakisi ne oletuksena palvelimelta
# osoitteesta /math.svg?latex=... eikä palvelinta ole.
set -e
TYOHAKEMISTO=$(mktemp -d)
cd "$TYOHAKEMISTO"
npm init -y >/dev/null
npm i --no-audit --no-fund \
  rich-text-editor@8.13.0 react@18.3.1 react-dom@18.3.1 \
  jquery@4.1.0 sanitize-html@2 mathjax-full@3.2.2 esbuild
cp "$OLDPWD/kirjastot/abitti-editori-lahde.js" entry.js
npx esbuild entry.js --bundle --minify --format=iife --target=es2020 \
  --define:process.env.NODE_ENV='"production"' \
  --loader:.woff=file --loader:.woff2=file --loader:.ttf=file \
  --loader:.otf=file --loader:.eot=file --loader:.svg=file \
  --asset-names='fontit/[name]' \
  --outfile=abitti-editori.js
cp abitti-editori.js abitti-editori.css "$OLDPWD/kirjastot/"
cp fontit/Symbola.woff fontit/Symbola.woff2 "$OLDPWD/kirjastot/fontit/"
echo "Valmis. Kaksi käsityötä jää vielä:"
echo "  1. Karsi CSS:n @font-face-säännöstä eot/svg/ttf – vain woff2 ja woff kopioidaan."
echo "  2. Tarkista, että fonttipolut ovat muotoa fontit/Symbola.woff2:"
echo "     CSS:n url() ratkeaa CSS-tiedoston sijainnista, ei sivun juuresta."
