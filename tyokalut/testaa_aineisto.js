"use strict";
/* Tarkistaa, että jokainen matikka.json:in kaava kääntyy MathMLksi ilman
   tuntematonta komentoa:  node tyokalut/testaa_aineisto.js
   Hiljainen kaavavirhe näyttäisi sovelluksessa oikealta mutta olisi väärä. */
const { kaavaMathML } = require("../kaavat.js");
const data = require("../matikka.json");

const kaavat = [];
function kerää(x, polku) {
  if (Array.isArray(x)) return x.forEach((v, i) => kerää(v, `${polku}[${i}]`));
  if (!x || typeof x !== "object") return;
  for (const [avain, arvo] of Object.entries(x)) {
    if (typeof arvo !== "string") { kerää(arvo, `${polku}/${avain}`); continue; }
    if (avain === "kaava" || avain === "ehto") kaavat.push([`${polku}/${avain}`, arvo]);
    else if (["selitys", "teksti", "perustelu", "miksi", "kysymys"].includes(avain)) {
      arvo.split("$").forEach((osa, i) => {
        if (i % 2) kaavat.push([`${polku}/${avain}`, osa]);
      });
    }
  }
  if (Array.isArray(x.rivit)) {
    x.rivit.forEach((r, i) => r.split("$").forEach((osa, j) => {
      if (j % 2) kaavat.push([`${polku}/rivit[${i}]`, osa]);
    }));
  }
}
kerää(data, "");

let virheita = 0;
for (const [polku, latex] of kaavat) {
  const tulos = kaavaMathML(latex);
  if (!tulos.includes("kaavavirhe")) continue;
  virheita++;
  const syy = (tulos.match(/kaavavirhe">([^<]*)</) || [])[1];
  console.log(`✗ ${polku}\n    ${latex}\n    tuntematon: ${syy}`);
}
console.log(virheita
  ? `\n${virheita} kaavavirhettä / ${kaavat.length} kaavaa`
  : `kaikki ${kaavat.length} aineiston kaavaa kääntyi puhtaasti`);
process.exit(virheita ? 1 : 0);
