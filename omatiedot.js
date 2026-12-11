"use strict";

/* ==========================================================================
   Omat tiedot

   Yksi tiedosto yksityisessä datarepossa, oma.json, jonka Kalle kirjoittaa
   itse GitHubissa. Siinä on se, mikä on henkilökohtaista eikä kuulu
   sovelluksen mukana julkiseen repoon: kirjoitettujen kokeiden arvosanat ja
   oma viesti itselle.

   Tiedosto luetaan samalla tokenilla kuin edistyminen ja englannin
   koesisältö. Ilman tokenia sitä ei ole, joten julkisessa versiossa – tai
   kenen tahansa muun selaimessa – mitään näistä ei ole olemassa. Mitään ei
   tarvitse piilottaa erikseen.

   Muoto:
   {
     "ruotsi": {
       "arvosana": "E",
       "viesti": "Vapaa teksti, näkyy ruotsin Tilanne-sivulla."
     }
   }
   ========================================================================== */

const OMAT_TIEDOT_AVAIN = "abiappi.omatiedot";
const OMAT_TIEDOT_TIEDOSTO = "oma.json";

let omatTiedot = null;
let omatTiedotLataus = null;
let omatTiedotHaettu = false;

/* Kehityksessä tiedosto voi olla sovelluksen vieressä, jolloin tokenia ei
   tarvita. Julkaistussa versiossa sitä ei ole, ja silloin se haetaan
   reposta. */
async function haeOmatTiedot() {
  /* Paikallinen kopio on kehitystä varten eikä sitä ole julkaistussa
     versiossa: oma.json on .gitignoressa, joten se ei päädy julkiseen
     repoon. Julkaistussa versiossa ainoa reitti on token. */
  if (!synkkaValmis()) {
    try {
      const paikallinen = await fetch(OMAT_TIEDOT_TIEDOSTO, { cache: "no-store" });
      if (paikallinen.ok) return await paikallinen.json();
    } catch { /* ei paikallista kopiota eikä tokenia – ei omia tietoja */ }
    return null;
  }
  const polku = encodeURIComponent(OMAT_TIEDOT_TIEDOSTO);
  const vastaus = await fetch(
    `https://api.github.com/repos/${synkkaAsetukset.repo}/contents/${polku}?t=${Date.now()}`, {
      headers: {
        Authorization: `Bearer ${synkkaAsetukset.token}`,
        Accept: "application/vnd.github+json",
        "X-GitHub-Api-Version": "2022-11-28",
      },
      cache: "no-store",
    });
  /* Puuttuva tiedosto ei ole virhe: se tarkoittaa, ettei omia tietoja ole
     vielä kirjoitettu. */
  if (vastaus.status === 404) return null;
  if (!vastaus.ok) throw new Error(synkkaVirhe(vastaus.status, await vastaus.text()));
  const tiedot = await vastaus.json();
  return JSON.parse(synkkaTekstiksi(tiedot.content));
}

/* Talletetaan selaimeen, jotta sivu aukeaa heti myös ilman verkkoa. Tiedot
   ovat jo valmiiksi vain omalla laitteella: edistyminen on samassa
   muistissa eikä arvosana ole sen arkaluonteisempi. */
function lataaOmatTiedot() {
  if (omatTiedot) return Promise.resolve(omatTiedot);
  if (omatTiedotLataus) return omatTiedotLataus;

  /* Välimuistia luetaan vain tokenin kanssa. Ilman sitä laite ei ole
     kirjautunut, eikä aiemmin haettu arvosana saa jäädä näkyviin – muuten
     synkronoinnin poistaminen ei poistaisi arvosanaa ruudulta. Samalla
     vanha kopio siivotaan pois. */
  if (!synkkaValmis()) {
    omatTiedot = null;
    try { localStorage.removeItem(OMAT_TIEDOT_AVAIN); } catch { /* ei kriittinen */ }
  } else if (!omatTiedotHaettu) {
    try {
      const tallessa = localStorage.getItem(OMAT_TIEDOT_AVAIN);
      if (tallessa) omatTiedot = JSON.parse(tallessa);
    } catch { /* rikkinäinen välimuisti haetaan uudelleen */ }
  }

  omatTiedotLataus = (async () => {
    try {
      const data = await haeOmatTiedot();
      if (data) {
        omatTiedot = data;
        try { localStorage.setItem(OMAT_TIEDOT_AVAIN, JSON.stringify(data)); }
        catch { /* mahtuu yleensä; jos ei, haetaan joka kerta */ }
        piirra();
      }
      return omatTiedot;
    } catch {
      /* Verkkovirhe ei saa rikkoa sivua: ilman omia tietoja sivu toimii
         muuten normaalisti. */
      return omatTiedot;
    } finally {
      omatTiedotHaettu = true;
      omatTiedotLataus = null;
    }
  })();
  return omatTiedotLataus;
}

/* Yhden aineen omat tiedot. Lataus käynnistyy ensimmäisellä kysymisellä,
   jolloin sivujen ei tarvitse tietää latauksesta mitään. */
function omaTieto(aineId) {
  if (!omatTiedot && !omatTiedotHaettu && !omatTiedotLataus) lataaOmatTiedot();
  const tiedot = omatTiedot && omatTiedot[aineId];
  return tiedot && typeof tiedot === "object" ? tiedot : null;
}

function unohdaOmatTiedot() {
  omatTiedot = null;
  omatTiedotHaettu = false;
  try { localStorage.removeItem(OMAT_TIEDOT_AVAIN); } catch { /* ei kriittinen */ }
}
