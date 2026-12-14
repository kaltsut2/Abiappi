"use strict";

/* ==========================================================================
   Tilanne – matematiikan koontinäkymä

   Tämä sivu vastaa yhteen kysymykseen: mitä pitäisi tehdä seuraavaksi.
   Siksi kärjessä on yksi ehdotus eikä luettelo, ja sen perustelu näkyy.
   Luvut ovat alempana: ne kertovat miten menee, mutta eivät kerro mitä tehdä.
   ========================================================================== */

/* Kevään 2027 kirjoitukset. Päivät ovat kiinteät, koska ne tiedetään
   etukäteen eikä niitä voi laskea mistään. */
const KOEPAIVA = new Date(2027, 2, 24);       // pitkä matematiikka 24.3.2027
const KIRJOITUSTEN_ALKU = new Date(2027, 2, 16);

const paiviaJaljella = (paiva) =>
  Math.ceil((paiva.getTime() - Date.now()) / 86400000);

function yoYrityksetUusinEnsin() {
  return (edistyminen.yoYritykset || []).slice().sort((a, b) => b.aika - a.aika);
}

/* Putki on peräkkäisten harjoittelupäivien määrä. Jos tänään ei ole vielä
   harjoiteltu, lasketaan eilisestä: muuten putki näyttäisi katkeavan joka
   aamu ennen ensimmäistä tehtävää. */
function yoPutki(yritykset) {
  const paivat = new Set(yritykset.map((y) => paivaAvain(y.aika)));
  const kursori = new Date();
  if (!paivat.has(paivaAvain(kursori.getTime()))) kursori.setDate(kursori.getDate() - 1);
  let pituus = 0;
  while (paivat.has(paivaAvain(kursori.getTime()))) {
    pituus++;
    kursori.setDate(kursori.getDate() - 1);
  }
  return pituus;
}

const yoOsuus = (y) => (y.maksimi ? y.pisteet / y.maksimi : 0);

/* Kurssikohtainen tilanne: montako tehtävää on tehty ja millä keskiarvolla. */
function yoKurssitilanne() {
  const tehtavat = yoPankinTehtavat();
  const kurssit = new Map();
  for (const t of tehtavat) {
    for (const k of t.kurssit) {
      if (!kurssit.has(k)) kurssit.set(k, { kurssi: k, kaikki: [], tehdyt: [] });
      kurssit.get(k).kaikki.push(t);
    }
  }
  for (const tila of kurssit.values()) {
    tila.hallussa = 0;
    tila.viimeksi = null;
    tila.pisteet = 0;
    tila.maksimi = 0;
    for (const t of tila.kaikki) {
      const paras = yoTila(t);
      if (!paras) continue;
      tila.tehdyt.push(yoOsuus(paras));
      tila.pisteet += paras.pisteet || 0;
      tila.maksimi += paras.maksimi || 0;
      if (yoOsuus(paras) >= 0.75) tila.hallussa++;
      if (!tila.viimeksi || paras.aika > tila.viimeksi) tila.viimeksi = paras.aika;
    }
    /* Keskiarvo lasketaan pisteistä eikä tehtävien prosenttien
       keskiarvona: kolmen pisteen tehtävä ei paina kokeessa yhtä paljon
       kuin yhdeksän pisteen, joten tehtäväkohtainen keskiarvo antaisi
       kurssista väärän kuvan. Sama tehtiin englannin osataulukossa. */
    tila.keskiarvo = tila.maksimi ? tila.pisteet / tila.maksimi : null;
  }
  /* Kurssit samaan järjestykseen kuin teoriassa. */
  const jarjestys = (matikka?.luvut || []).map((l) => l.otsikko.split(" ")[0]);
  return [...kurssit.values()].sort(
    (a, b) => jarjestys.indexOf(a.kurssi) - jarjestys.indexOf(b.kurssi));
}

/* Heikoin kurssi on se, jossa on tehty tarpeeksi tehtäviä sanoakseen
   mitään ja keskiarvo on matalin. Yksi huono yritys ei tee kurssista
   heikointa. */
function yoHeikoimmat(tilanne, montako = 2) {
  return tilanne.filter((k) => k.tehdyt.length >= 2)
    .sort((a, b) => a.keskiarvo - b.keskiarvo)
    .slice(0, montako);
}

/* Seuraava ehdotus: tekemätön tehtävä heikoimmalta kurssilta. Jos heikointa
   ei vielä tiedetä, helpoin tekemätön – aloittaminen on tärkeämpää kuin
   optimointi. */
function yoSeuraavaEhdotus(tilanne) {
  const tekemattomat = yoPankinTehtavat().filter((t) => !yoTila(t));
  if (!tekemattomat.length) return null;
  const heikoin = yoHeikoimmat(tilanne, 1)[0];
  if (heikoin) {
    const osuvat = tekemattomat.filter((t) => t.kurssit.includes(heikoin.kurssi));
    if (osuvat.length) {
      return { tehtava: osuvat.sort((a, b) => a.vaikeus - b.vaikeus)[0],
               syy: `heikoin kurssi ${heikoin.kurssi}` };
    }
  }
  return { tehtava: tekemattomat.sort((a, b) => a.vaikeus - b.vaikeus)[0], syy: null };
}

/* Viides parametri tekee laatasta painikkeen. Painettava laatta on nappi
   eikä div, jotta se toimii myös näppäimistöllä. */
function yoLuku(otsikko, arvo, vihje, lisamerkki, toiminto) {
  const laatta = el(toiminto ? "button" : "div", "yo-luku");
  if (toiminto) {
    laatta.type = "button";
    laatta.dataset.painettava = "1";
    laatta.addEventListener("click", toiminto);
  }
  lisaa(laatta, el("span", "yo-silmakulma", otsikko));
  const rivi = el("span", "yo-luku-rivi");
  lisaa(rivi, el("span", "yo-luku-arvo", arvo));
  if (lisamerkki) lisaa(rivi, lisamerkki);
  lisaa(laatta, rivi);
  if (vihje) lisaa(laatta, el("span", "yo-pieni yo-haalea", vihje));
  return laatta;
}

/* Liekki palaa vain kun putki on päällä. Tyhjä putki ei ansaitse merkkiä –
   jos liekki näkyisi aina, se ei kertoisi mitään. */
function yoLiekki(putki) {
  const merkki = el("span", "yo-liekki");
  merkki.title = `${putki} päivää peräkkäin`;
  const svg = document.createElementNS("http://www.w3.org/2000/svg", "svg");
  svg.setAttribute("viewBox", "0 0 24 24");
  svg.setAttribute("aria-hidden", "true");
  svg.innerHTML = '<path fill="currentColor" d="M13.1 2.2c.4 2.6-.6 4-1.7 5.2-1.2 1.3-2.6 2.5-2.6 4.8 0 1 .4 2 1 2.7'
    + '-.2-1.6.4-3 1.6-4.2-.3 2.3 1 3.3 2.2 4.6 1 1.1 1.3 2.6.8 4 1.8-1 3-3 3-5.3'
    + ' 0-3.5-2.4-5.3-3.4-6.2.2 1.3-.2 2.4-.8 3C13.9 8 14.5 4.6 13.1 2.2z"/>'
    + '<path fill="currentColor" opacity=".55" d="M12 22a6 6 0 0 1-6-6c0-1 .2-1.8.6-2.6'
    + 'A7 7 0 0 0 12 22z"/>';
  lisaa(merkki, svg);
  return merkki;
}

function yoKoontiSivu() {
  const lataus = yoLatausNakyma();
  if (lataus) return lataus;

  const juuri = el("div", "yo-sivu");
  const yritykset = yoYrityksetUusinEnsin();
  const tilanne = yoKurssitilanne();
  const tehtavat = yoPankinTehtavat();

  /* Laskuri ja seuraava ehdotus vierekkäin. */
  const karki = el("div", "yo-karki");

  const laskuri = el("div");
  lisaa(laskuri, el("span", "yo-silmakulma",
    `Pitkä matematiikka · ${KOEPAIVA.toLocaleDateString("fi-FI")}`));
  const paivia = paiviaJaljella(KOEPAIVA);
  const otsikko = el("h1", "yo-laskuri");
  lisaa(otsikko, el("span", null, String(paivia)));
  lisaa(otsikko, el("span", "yo-haalea", " päivää matikan kokeeseen"));
  lisaa(laskuri, otsikko);
  lisaa(laskuri, el("p", "yo-pieni yo-haalea",
    `Ensimmäinen koe ${KIRJOITUSTEN_ALKU.toLocaleDateString("fi-FI")}`
    + ` eli ${paiviaJaljella(KIRJOITUSTEN_ALKU)} päivän päästä.`));
  lisaa(karki, laskuri);

  /* Seuraavaksi vie tehtäväsivulle, jota puhelimessa ei ole. */
  const ehdotus = leveaRuutu.matches ? yoSeuraavaEhdotus(tilanne) : null;
  if (ehdotus) {
    const kortti = el("button", "yo-seuraava");
    kortti.type = "button";
    lisaa(kortti, el("span", "yo-silmakulma", "Seuraavaksi"));
    const nimi = el("span", "yo-seuraava-nimi");
    lisaa(nimi, yoOsatunnus(ehdotus.tehtava.osa));
    lisaa(nimi, el("span", null, ehdotus.tehtava.otsikko));
    lisaa(kortti, nimi);
    lisaa(kortti, el("span", "yo-pieni yo-seuraava-tiedot",
      `${yoKokeenNimi(ehdotus.tehtava.koe)} · tehtävä ${ehdotus.tehtava.numero}`
      + (ehdotus.syy ? ` · ${ehdotus.syy}` : "")));
    kortti.addEventListener("click", () => {
      yoOsio = "yo";
      yoAvoin = ehdotus.tehtava.id;
      vaihdaValilehti("yotehtavat");
    });
    lisaa(karki, kortti);
  } else if (leveaRuutu.matches) {
    const tyhja = el("div", "yo-seuraava yo-seuraava-tyhja");
    lisaa(tyhja, el("span", null, "Kaikki pankin tehtävät on tehty."));
    lisaa(karki, tyhja);
  }
  lisaa(juuri, karki);

  /* Neljä lukua */
  const luvut = el("div", "yo-luvut");
  const tanaan = yritykset.filter((y) => paivaAvain(y.aika) === paivaAvain(Date.now()));
  const hallussa = tehtavat.filter((t) => {
    const paras = yoTila(t);
    return paras && yoOsuus(paras) >= 0.75;
  }).length;
  lisaa(luvut, yoLuku("Tänään", String(tanaan.length), "tehtävää"));
  const putki = yoPutki(yritykset);
  lisaa(luvut, yoLuku("Putki", String(putki), "päivää peräkkäin",
    putki > 0 ? yoLiekki(putki) : null));
  lisaa(luvut, yoLuku("Hallussa", `${hallussa}/${tehtavat.length}`,
    "vähintään 75 % pisteistä"));
  lisaa(luvut, yoLuku("Opiskeltu aika tänään", yoKesto(yoAikaTanaan()),
    null, null, avaaKalenteri));
  lisaa(juuri, luvut);

  const muukello = muunKellonKortti();
  if (muukello) lisaa(juuri, muukello);

  /* Kurssitaulukko */
  const kurssikortti = el("div", "yo-kortti");
  const ylarivi = el("div", "yo-otsake");
  lisaa(ylarivi, el("h2", "yo-kortin-otsikko", "Kurssit"));
  const heikoimmat = yoHeikoimmat(tilanne);
  if (heikoimmat.length) {
    lisaa(ylarivi, el("span", "yo-pieni yo-haalea", "Heikoimmat: "
      + heikoimmat.map((k) => `${k.kurssi} (${Math.round(k.keskiarvo * 100)} %)`)
        .join(", ")));
  }
  lisaa(kurssikortti, ylarivi);

  const taulu = el("table", "yo-kurssitaulu yo-kurssitaulu-matikka");
  const otsikot = el("tr");
  for (const teksti of ["Kurssi", "Hallussa", "Keskiarvo", "Viimeksi"]) {
    lisaa(otsikot, el("th", null, teksti));
  }
  lisaa(taulu, lisaa(el("thead"), otsikot));
  const runko = el("tbody");
  for (const k of tilanne) {
    const rivi = el("tr");
    if (!k.tehdyt.length) rivi.dataset.tyhja = "1";
    const nimisolu = el("td");
    lisaa(nimisolu, el("strong", null, k.kurssi));
    const luku = (matikka?.luvut || []).find((l) => l.otsikko.startsWith(k.kurssi + " "));
    if (luku) {
      lisaa(nimisolu, el("span", "yo-haalea",
        " " + luku.otsikko.slice(k.kurssi.length + 1)));
    }
    lisaa(rivi, nimisolu);

    /* Hallussa-sarakkeessa palkki ja luku vierekkäin, kuten Limesissä. */
    const hallussasolu = el("td", "yo-hallussa");
    const palkki = el("div", "yo-palkki");
    const tayte = el("div", "yo-palkki-tayte");
    tayte.style.width = `${Math.round((k.hallussa / k.kaikki.length) * 100)}%`;
    lisaa(palkki, tayte);
    lisaa(hallussasolu, palkki);
    lisaa(hallussasolu, el("span", null, `${k.hallussa}/${k.kaikki.length}`));
    lisaa(rivi, hallussasolu);

    lisaa(rivi, el("td", null,
      k.keskiarvo === null ? "–" : `${Math.round(k.keskiarvo * 100)} %`));
    lisaa(rivi, el("td", null,
      k.viimeksi ? new Date(k.viimeksi).toLocaleDateString("fi-FI") : "–"));
    if (leveaRuutu.matches) {
      rivi.dataset.avattava = "1";
      rivi.addEventListener("click", () => {
        yoOsio = "yo";
        yoSuodatin = { kurssi: k.kurssi, osa: "", vaikeus: "", tila: "", koe: "" };
        vaihdaValilehti("yotehtavat");
      });
    }
    lisaa(runko, rivi);
  }
  lisaa(taulu, runko);
  lisaa(kurssikortti, lisaa(el("div", "yo-taulukehys"), taulu));
  lisaa(juuri, kurssikortti);

  /* Viimeisimmät yritykset */
  if (yritykset.length) {
    const loki = el("div", "yo-kortti");
    lisaa(loki, el("h2", "yo-kortin-otsikko", "Viimeisimmät"));
    for (const y of yritykset.slice(0, 10)) {
      const rivi = el("button", "yo-lokirivi");
      rivi.type = "button";
      lisaa(rivi, el("span", "yo-pisteluku-teksti", `${y.pisteet}/${y.maksimi}`));
      const nimi = y.tehtava.startsWith("oma:")
        ? (yoOmat().find((o) => yoOmanTunnus(o) === y.tehtava)?.otsikko || "Oma tehtävä")
        : (yoKaikkiTehtavat().find((t) => t.id === y.tehtava)?.otsikko || y.tehtava);
      lisaa(rivi, el("span", "yo-lokirivi-nimi", nimi));
      lisaa(rivi, el("span", "yo-pieni yo-haalea",
        `${new Date(y.aika).toLocaleDateString("fi-FI")} · `
        + (y.arvioija === "claude" ? "Claude" : "itsearvio")
        + (y.lahde === "koe" ? " · koe" : "")));
      if (leveaRuutu.matches) {
        rivi.addEventListener("click", () => {
          if (y.tehtava.startsWith("oma:")) {
            yoOsio = "omat";
            yoAvoinOma = y.tehtava.slice(4);
          } else {
            yoOsio = "yo";
            yoAvoin = y.tehtava;
          }
          vaihdaValilehti("yotehtavat");
        });
      } else {
        rivi.disabled = true;
      }
      lisaa(loki, rivi);
    }
    lisaa(juuri, loki);
  }
  return juuri;
}
