"use strict";

/* ==========================================================================
   Englannin koesisältö

   Sisältö ei ole sovelluksen mukana vaan yksityisessä GitHub-reposssa.
   Syy on tekijänoikeus: mukana on luetun ymmärtämisen aineistotekstejä ja
   kuunteluiden litterointeja, joihin oikeudet ovat alkuperäisillä
   tekijöillä, eikä Ylen julkaisu anna lupaa levittää niitä edelleen.
   Matematiikan tehtävänannot ovat YTL:n omaa tekstiä ilman lainattuja
   artikkeleita, joten ne pysyvät sovelluksen mukana – matematiikka toimii
   ilman tokenia ja ilman verkkoa.

   Kaksi tasoa: luettelo (47 kt) tarvitaan listaan ja suodattimiin, ja se
   pidetään muistissa. Yhden kokeen sisältö haetaan vasta kun sen tehtävä
   avataan. Luetteloa lukuun ottamatta mitään ei talleteta selaimen
   muistiin: koko aineisto veisi siitä viidenneksen, ja äänitteet
   vaativat verkon joka tapauksessa.
   ========================================================================== */

const KOESISALTO_AVAIN = "abiappi.koeluettelo";

let koeLuettelo = null;
let koeLuettelonLataus = null;
const koeValimuisti = new Map();
let koesisallonTila = { tila: "ei", virhe: "", paivitetty: 0 };

/* Kehityksessä tiedostot ovat sovelluksen vieressä; julkaistussa
   versiossa niitä ei ole, jolloin ne haetaan yksityisestä reposta. Näin
   kehittäminen ei vaadi tokenia eikä verkkoa. */
async function haeKoetiedosto(nimi) {
  try {
    const paikallinen = await fetch(`englanti-kokeet/${nimi}`, { cache: "no-store" });
    if (paikallinen.ok) return await paikallinen.json();
  } catch { /* ei paikallista kopiota – jatketaan reposta */ }

  if (!synkkaValmis()) {
    const virhe = new Error("Koesisältö on yksityisessä repossa. "
      + "Ota synkronointi käyttöön asetuksista.");
    virhe.syy = "ei-tokenia";
    throw virhe;
  }
  const vastaus = await koerepoPyynto(nimi);
  if (vastaus.status === 404) {
    throw new Error(`Tiedostoa ${nimi} ei ole repossa `
      + `${synkkaAsetukset.repo}/${KOESISALLON_KANSIO}/.`);
  }
  if (!vastaus.ok) throw new Error(synkkaVirhe(vastaus.status, await vastaus.text()));
  const tiedot = await vastaus.json();
  return JSON.parse(tiedot.content
    ? synkkaTekstiksi(tiedot.content)
    : await (await koerepoPyynto(nimi, "application/vnd.github.raw+json")).text());
}

const KOESISALLON_KANSIO = "englanti-kokeet";

function koerepoPyynto(nimi, hyvaksy = "application/vnd.github+json") {
  const polku = `${KOESISALLON_KANSIO}/${nimi}`.split("/").map(encodeURIComponent).join("/");
  return fetch(`https://api.github.com/repos/${synkkaAsetukset.repo}/contents/${polku}`
               + `?t=${Date.now()}`, {
    headers: {
      Authorization: `Bearer ${synkkaAsetukset.token}`,
      Accept: hyvaksy,
      "X-GitHub-Api-Version": "2022-11-28",
    },
    cache: "no-store",
  });
}

function paivitaKoesisallonTila(muutos) {
  Object.assign(koesisallonTila, muutos);
  if (valilehti === "asetukset") piirraSisalto();
}

/* Luettelo talletetaan, jotta lista aukeaa heti myös ilman verkkoa.
   Yksittäisen kokeen sisältöä ei talleteta. */
function lataaKoeluettelo() {
  if (koeLuettelo) return Promise.resolve(koeLuettelo);
  if (koeLuettelonLataus) return koeLuettelonLataus;

  try {
    const tallessa = localStorage.getItem(KOESISALTO_AVAIN);
    if (tallessa) {
      koeLuettelo = JSON.parse(tallessa);
      paivitaKoesisallonTila({ tila: "valmis" });
    }
  } catch { /* rikkinäinen välimuisti haetaan uudelleen */ }

  koeLuettelonLataus = (async () => {
    paivitaKoesisallonTila({ tila: "lataa", virhe: "" });
    try {
      const data = await haeKoetiedosto("index.json");
      koeLuettelo = data;
      try { localStorage.setItem(KOESISALTO_AVAIN, JSON.stringify(data)); }
      catch { /* luettelo mahtuu yleensä; jos ei, haetaan joka kerta */ }
      paivitaKoesisallonTila({ tila: "valmis", virhe: "", paivitetty: Date.now() });
      piirra();
      return data;
    } catch (virhe) {
      paivitaKoesisallonTila({
        tila: virhe.syy === "ei-tokenia" ? "ei" : "virhe",
        virhe: virhe.message,
      });
      return koeLuettelo;
    } finally { koeLuettelonLataus = null; }
  })();
  return koeLuettelonLataus;
}

async function lataaKoe(tunnus) {
  if (koeValimuisti.has(tunnus)) return koeValimuisti.get(tunnus);
  const koe = await haeKoetiedosto(`${tunnus}.json`);
  koeValimuisti.set(tunnus, koe);
  return koe;
}

/* Kaikki tehtävät luettelosta yhtenä listana. */
function englanninKoetehtavat() {
  if (!koeLuettelo) return [];
  return koeLuettelo.kokeet.flatMap((k) => k.tehtavat);
}

/* ==========================================================================
   Asetusosio
   ========================================================================== */
function koesisaltoAsetussivu() {
  /* Asetussivu on usein ensimmäinen paikka, jossa sisältöä katsotaan, joten
     se myös käynnistää latauksen – muuten tila näyttäisi tyhjältä vaikka
     kaikki olisi kunnossa. */
  if (!koeLuettelo && koesisallonTila.tila !== "lataa") lataaKoeluettelo();
  const lohko = osio("Englannin koesisältö",
    "Vanhojen yo-kokeiden tehtävät eivät ole sovelluksen mukana, vaan "
    + "samassa yksityisessä repossa kuin edistyminen. Kuunteluiden "
    + "litteroinnit ja luetun ymmärtämisen tekstit ovat tekijöidensä, "
    + "eikä niitä levitetä eteenpäin.");

  const tilarivi = el("div", "synkkatila");
  const pallo = el("span", "synkkapallo");
  pallo.dataset.tila = { valmis: "valmis", lataa: "kaynnissa", virhe: "virhe" }[koesisallonTila.tila] || "pois";
  lisaa(tilarivi, pallo);
  const kokeita = koeLuettelo ? koeLuettelo.kokeet.length : 0;
  lisaa(tilarivi, el("span", "t-pieni",
    koesisallonTila.tila === "lataa" ? "Ladataan…"
    : kokeita ? `${kokeita} koetta ladattu`
    : "Ei koesisältöä"));
  lisaa(lohko, tilarivi);
  if (koesisallonTila.virhe) {
    lisaa(lohko, el("p", "t-pieni synkkavirhe", koesisallonTila.virhe));
  }
  if (kokeita) {
    lisaa(lohko, el("p", "t-pieni haalea",
      koeLuettelo.kokeet.map((k) => k.koe).join(" · ")));
  }

  const napit = el("div", "napit");
  lisaa(napit, nappi("Tarkista päivitykset", "ensisijainen", () => {
    koeLuettelo = null;
    koeValimuisti.clear();
    try { localStorage.removeItem(KOESISALTO_AVAIN); } catch { /* ei kriittinen */ }
    lataaKoeluettelo();
  }));
  lisaa(lohko, napit);

  const ohje = el("details", "synkkaohje");
  lisaa(ohje, el("summary", "t-pieni", "Miten sisältö viedään repoon"));
  const askeleet = el("ol", "t-pieni");
  for (const teksti of [
    "Avaa sama yksityinen repo, jota käytät synkronointiin.",
    `Luo sinne kansio ${KOESISALLON_KANSIO}.`,
    "Vie sinne index.json ja koekohtaiset tiedostot (2021S.json ja muut).",
    "Palaa tänne ja paina Tarkista päivitykset.",
  ]) lisaa(askeleet, el("li", null, teksti));
  lisaa(ohje, askeleet);
  lisaa(ohje, el("p", "t-pieni haalea",
    "Tokeniin ei tarvita uusia oikeuksia: Contents: Read and write riittää "
    + "sekä edistymiseen että sisällön lukemiseen."));
  lisaa(lohko, ohje);
  return lohko;
}
