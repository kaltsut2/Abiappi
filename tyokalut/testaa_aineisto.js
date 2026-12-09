"use strict";
/* Tarkistaa, että jokainen matikka.json:in kaava kääntyy MathMLksi ilman
   tuntematonta komentoa:  node tyokalut/testaa_aineisto.js
   Hiljainen kaavavirhe näyttäisi sovelluksessa oikealta mutta olisi väärä. */
const { kaavaMathML } = require("../kaavat.js");
const data = require("../matikka.json");

const kaavat = [];
const tekstit = [];
/* Kentät, joissa kaava merkitään dollarimerkein tekstin seassa. Jos jokin
   näistä unohtuu sovelluksessa ladottavaksi tekstiKaavoilla-funktiolla, tai
   jos dollarimerkki jää sulkematta, merkki näkyy käyttäjälle sellaisenaan. */
const TEKSTIKENTAT = ["selitys", "milloin", "teksti", "perustelu", "miksi",
                      "kysymys", "tehtavananto", "nimi"];
function kerää(x, polku) {
  if (Array.isArray(x)) return x.forEach((v, i) => kerää(v, `${polku}[${i}]`));
  if (!x || typeof x !== "object") return;
  for (const [avain, arvo] of Object.entries(x)) {
    if (typeof arvo !== "string") { kerää(arvo, `${polku}/${avain}`); continue; }
    /* komento, syote ja tulos ovat laskinkomentojen LaTeXia: ne ladotaan
       kaavoina, joten ne on tarkistettava samoin kuin muutkin kaavat. */
    if (["kaava", "ehto", "komento", "syote", "tulos"].includes(avain)) {
      kaavat.push([`${polku}/${avain}`, arvo]);
    }
    else if (TEKSTIKENTAT.includes(avain)) {
      tekstit.push([`${polku}/${avain}`, arvo]);
      arvo.split("$").forEach((osa, i) => {
        if (i % 2) kaavat.push([`${polku}/${avain}`, osa]);
      });
    }
  }
  if (Array.isArray(x.rivit)) {
    x.rivit.forEach((r, i) => {
      tekstit.push([`${polku}/rivit[${i}]`, r]);
      r.split("$").forEach((osa, j) => {
        if (j % 2) kaavat.push([`${polku}/rivit[${i}]`, osa]);
      });
    });
  }
}
kerää(data, "");

/* Pariton dollarimerkkien määrä tarkoittaa, että kaava jää sulkematta ja
   dollarimerkki päätyy ruudulle sellaisenaan. Tätä ei huomaa kaavatestissä,
   koska pariton puolikas ei ole kaava vaan tavallista tekstiä. */
let parittomia = 0;
for (const [polku, teksti] of tekstit) {
  const osumat = (teksti.match(/\$/g) || []).length;
  if (osumat % 2 === 0) continue;
  parittomia++;
  console.log(`✗ ${polku}\n    pariton määrä dollarimerkkejä: ${teksti.slice(0, 80)}`);
}

/* Yo-tehtävien kaavat ovat HTML:n sisällä data-latex-attribuutteina, eivät
   omina kenttinään, joten ne poimitaan erikseen. Tuntematon komento näkyisi
   tehtävänannossa kenoviivoineen. */
const yo = require("../yotehtavat.json");
let yoKaavoja = 0;
for (const koe of yo.kokeet) {
  for (const t of koe.tehtavat) {
    for (const kentta of ["tehtavaHtml", "ohjeHtml"]) {
      for (const osuma of (t[kentta] || "").matchAll(/data-latex="([^"]*)"/g)) {
        const latex = osuma[1]
          .replace(/&quot;/g, '"').replace(/&lt;/g, "<")
          .replace(/&gt;/g, ">").replace(/&amp;/g, "&");
        kaavat.push([`${t.id}/${kentta}`, latex]);
        yoKaavoja++;
      }
    }
  }
}

let virheita = parittomia;
for (const [polku, latex] of kaavat) {
  const tulos = kaavaMathML(latex);
  if (!tulos.includes("kaavavirhe")) continue;
  virheita++;
  const syy = (tulos.match(/kaavavirhe">([^<]*)</) || [])[1];
  console.log(`✗ ${polku}\n    ${latex}\n    tuntematon: ${syy}`);
}
console.log(virheita
  ? `\n${virheita} virhettä / ${kaavat.length} kaavaa ja ${tekstit.length} tekstiä`
  : `kaikki ${kaavat.length} aineiston kaavaa kääntyi puhtaasti`
    + ` (joista ${yoKaavoja} yo-tehtävistä)`
    + ` ja ${tekstit.length} tekstin dollarimerkit ovat pareittain`);
process.exit(virheita ? 1 : 0);
