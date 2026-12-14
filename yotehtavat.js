"use strict";

/* ==========================================================================
   Yo-tehtävät – tehtäväpankki ja kokeet

   Aineisto (yotehtavat.json, 146 kt pakattuna) on kuusi kertaa suurempi kuin
   teorian aineisto, joten sitä ei ladata sovelluksen mukana vaan vasta kun
   Tehtävät tai Kokeet avataan ensimmäisen kerran.

   Kolme uusinta koetta on varattu koesimulaatioon eivätkä ne näy pankissa.
   Syy on, ettei niitä pilata harjoittelemalla etukäteen: koe mittaa jotain
   vain kerran. Suoritettu koe vapauttaa tehtävänsä pankkiin.
   ========================================================================== */

const VARATUT_KOKEET = ["2025S", "2026K", "2026S"];

let yoAineisto = null;
let yoLataus = null;          // "kesken" | "virhe" | null
let yoAvoin = null;           // avoinna olevan tehtävän tunnus
let yoOsio = "yo";            // "yo" | "omat"
let yoNaytaVaratut = false;   // näytetäänkö koesimulaatioon varatut pankissa
/* Varoituksen ohitus elää vain istunnon ajan: jokainen varattu tehtävä
   kysytään erikseen, eikä päätös jää voimaan seuraavaan kertaan. */
const yoVarattuVahvistettu = new Set();
let yoSuodatin = { kurssi: "", osa: "", vaikeus: "", tila: "", koe: "" };

function lataaYoAineisto() {
  if (yoAineisto || yoLataus === "kesken") return;
  yoLataus = "kesken";
  fetch("yotehtavat.json")
    .then((v) => { if (!v.ok) throw new Error("HTTP " + v.status); return v.json(); })
    .then((data) => {
      yoAineisto = data;
      for (const koe of data.kokeet) {
        for (const t of koe.tehtavat) t.varattu = VARATUT_KOKEET.includes(t.koe);
      }
      yoLataus = null;
      piirra();
    })
    .catch(() => { yoLataus = "virhe"; piirra(); });
}

/* Kaikki tehtävät yhtenä listana, uusin koe ensin. */
function yoKaikkiTehtavat() {
  if (!yoAineisto) return [];
  return yoAineisto.kokeet.flatMap((k) => k.tehtavat);
}

/* Suoritetut kokeet vapauttavat varatut tehtävänsä pankkiin. Koesessiot
   tulevat myöhemmässä vaiheessa; tila on jo nyt olemassa, jotta pankin
   sääntö on yhdessä paikassa. */
function yoSuoritetutKokeet() {
  return new Set(Object.keys(edistyminen.yoKokeet || {})
    .filter((k) => edistyminen.yoKokeet[k]?.vaihe === "valmis"));
}

function yoPankinTehtavat() {
  const suoritetut = yoSuoritetutKokeet();
  return yoKaikkiTehtavat().filter((t) => !t.varattu || suoritetut.has(t.koe));
}

/* Tehtävän tila on sen paras yritys: kerran osattu tehtävä ei muutu
   osaamattomaksi siitä, että sen yrittää uudelleen huonommin. */
function yoTila(tehtava) {
  let paras = null;
  for (const y of edistyminen.yoYritykset || []) {
    if (y.tehtava !== tehtava.id) continue;
    if (!paras || y.pisteet > paras.pisteet) paras = y;
  }
  return paras;
}

/* ==========================================================================
   Tehtävänannon latominen

   Aineiston HTML on omasta tiedostosta, joten se on luotettavaa sisältöä.
   Kaavat ovat data-latex-attribuutteina, ja ne ladotaan samalla muuntimella
   kuin teorian kaavat – KaTeXia ei tarvita.
   ========================================================================== */
function yoSisalto(html, luokka) {
  const lohko = el("div", luokka);
  lohko.innerHTML = html;
  for (const solmu of lohko.querySelectorAll(".lm-math, .lm-math-block")) {
    const latex = solmu.getAttribute("data-latex") || "";
    const lohkona = solmu.classList.contains("lm-math-block");
    solmu.innerHTML = kaavaMathML(latex, { lohko: lohkona });
  }
  return lohko;
}

/* Limesin omat rakennuspalikat: siru, vaikeuspallot, osatunnus, tilamerkki. */
function yoSiru(teksti, savy) {
  const siru = el("span", "yo-siru", teksti);
  if (savy) siru.dataset.savy = savy;
  return siru;
}

function yoVaikeus(taso) {
  const lohko = el("span", "vaikeus");
  lohko.title = `Vaikeus ${taso}/5`;
  for (let i = 1; i <= 5; i++) {
    const piste = el("i");
    if (i <= taso) piste.dataset.tayte = "1";
    lisaa(lohko, piste);
  }
  return lohko;
}

function yoOsatunnus(osa) {
  const merkki = el("span", "yo-osa", osa);
  merkki.dataset.osa = osa;
  merkki.title = osa === "A" ? "A-osa, ei CAS-laskinta" : `${osa}-osa`;
  return merkki;
}

/* Tila kertoo mitä tehtävälle pitää tehdä, ei mitä sille on tehty: alle
   kolme neljäsosaa pisteistä tarkoittaa, että se kannattaa kerrata. */
function yoTilanNimi(tehtava) {
  const tila = yoTila(tehtava);
  if (!tila) return "uusi";
  return tila.pisteet / tehtava.pisteet >= 0.75 ? "osattu" : "kertaa";
}

function yoTilamerkki(tehtava) {
  const nimi = yoTilanNimi(tehtava);
  const merkki = el("span", "yo-tila", nimi);
  merkki.dataset.tila = nimi;
  return merkki;
}

function yoValikko(otsikko, arvo, vaihtoehdot, muutos) {
  const valitsin = el("select");
  valitsin.setAttribute("aria-label", otsikko);
  for (const v of vaihtoehdot) {
    const kohta = el("option", null, v.nimi);
    kohta.value = v.arvo;
    if (v.arvo === arvo) kohta.selected = true;
    lisaa(valitsin, kohta);
  }
  valitsin.addEventListener("change", () => muutos(valitsin.value));
  return valitsin;
}

/* ==========================================================================
   Tehtäväpankki
   ========================================================================== */
function yoTehtavatSivu() {
  const lataus = yoLatausNakyma();
  if (lataus) return lataus;
  if (yoAvoin) {
    const tehtava = yoKaikkiTehtavat().find((t) => t.id === yoAvoin);
    if (tehtava) return yoTehtavanSivu(tehtava);
    yoAvoin = null;
  }
  if (yoOsio === "omat" && yoAvoinOma) {
    const oma = yoOmat().find((o) => o.id === yoAvoinOma);
    if (oma) return yoOmaSivu(oma);
    yoAvoinOma = null;
  }

  const juuri = el("div", "yo-sivu");
  const suoritetut = yoSuoritetutKokeet();
  const varatutPiilossa = yoKaikkiTehtavat()
    .filter((t) => t.varattu && !suoritetut.has(t.koe));
  const kaikki = yoNaytaVaratut
    ? yoKaikkiTehtavat()
    : yoPankinTehtavat();

  const sopii = (t, ohita) =>
    (ohita === "kurssi"  || !yoSuodatin.kurssi  || t.kurssit.includes(yoSuodatin.kurssi))
    && (ohita === "osa"     || !yoSuodatin.osa     || t.osa === yoSuodatin.osa)
    && (ohita === "vaikeus" || !yoSuodatin.vaikeus || String(t.vaikeus) === yoSuodatin.vaikeus)
    && (ohita === "koe"     || !yoSuodatin.koe     || t.koe === yoSuodatin.koe)
    && (ohita === "tila"    || !yoSuodatin.tila    || yoTilanNimi(t) === yoSuodatin.tila);

  const osuvat = kaikki.filter((t) => sopii(t));

  const otsake = el("div", "yo-otsake");
  lisaa(otsake, el("h1", null, "Tehtävät"));
  if (yoOsio === "yo") {
    lisaa(otsake, el("span", "yo-haalea yo-pieni",
      osuvat.length === kaikki.length
        ? `${kaikki.length} tehtävää`
        : `${osuvat.length} / ${kaikki.length} tehtävää`));
  }
  lisaa(juuri, otsake);

  /* Yo-tehtävät ja omat tehtävät ovat sama asia eri lähteestä, joten ne
     ovat samalla sivulla osiovalitsimen takana eivätkä omina välilehtinään. */
  const valitsin = el("div", "yo-osiovalitsin");
  valitsin.setAttribute("role", "group");
  for (const [tunnus, nimi, maara] of [
    ["yo", "Yo-tehtävät", kaikki.length],
    ["omat", "Omat tehtävät", yoOmat().length],
  ]) {
    const nappi = el("button", null, `${nimi} (${maara})`);
    nappi.type = "button";
    nappi.setAttribute("aria-pressed", String(yoOsio === tunnus));
    nappi.addEventListener("click", () => { yoOsio = tunnus; piirra(); });
    lisaa(valitsin, nappi);
  }
  lisaa(juuri, valitsin);

  if (yoOsio === "omat") {
    lisaa(juuri, yoOmatSivu());
    return juuri;
  }

  /* Valikon jokaisessa vaihtoehdossa on sen oma osumamäärä, jotta tyhjän
     rajauksen näkee ennen valintaa eikä vasta sen jälkeen. */
  const maara = (nimi, osuu) => kaikki.filter((t) => sopii(t, nimi) && osuu(t)).length;
  const vaihtoehdot = (nimi, kaikkiNimi, lista) =>
    [{ nimi: `${kaikkiNimi} (${kaikki.filter((t) => sopii(t, nimi)).length})`, arvo: "" }]
      .concat(lista.map((v) => ({ nimi: `${v.nimi} (${maara(nimi, v.osuu)})`, arvo: v.arvo })));

  const suodattimet = el("div", "yo-suodattimet");
  const kurssit = (matikka?.luvut || [])
    .map((l) => l.otsikko.split(" ")[0]).filter((k) => k !== "CAS");
  lisaa(suodattimet, yoValikko("Kurssi", yoSuodatin.kurssi,
    vaihtoehdot("kurssi", "Kaikki kurssit",
      kurssit.map((k) => ({ nimi: k, arvo: k, osuu: (t) => t.kurssit.includes(k) }))),
    (arvo) => { yoSuodatin.kurssi = arvo; piirra(); }));
  lisaa(suodattimet, yoValikko("Kokeen osa", yoSuodatin.osa,
    vaihtoehdot("osa", "Kaikki osat",
      ["A", "B1", "B2"].map((o) => ({
        nimi: o === "A" ? "A-osa (ei CAS)" : `${o}-osa`, arvo: o, osuu: (t) => t.osa === o }))),
    (arvo) => { yoSuodatin.osa = arvo; piirra(); }));
  lisaa(suodattimet, yoValikko("Vaikeus", yoSuodatin.vaikeus,
    vaihtoehdot("vaikeus", "Kaikki vaikeudet",
      [1, 2, 3, 4, 5].map((v) => ({
        nimi: `Vaikeus ${v}`, arvo: String(v), osuu: (t) => t.vaikeus === v }))),
    (arvo) => { yoSuodatin.vaikeus = arvo; piirra(); }));
  lisaa(suodattimet, yoValikko("Tila", yoSuodatin.tila,
    vaihtoehdot("tila", "Kaikki tilat",
      ["uusi", "kertaa", "osattu"].map((x) => ({
        nimi: x[0].toUpperCase() + x.slice(1), arvo: x, osuu: (t) => yoTilanNimi(t) === x }))),
    (arvo) => { yoSuodatin.tila = arvo; piirra(); }));
  lisaa(suodattimet, yoValikko("Koe", yoSuodatin.koe,
    vaihtoehdot("koe", "Kaikki kokeet",
      yoAineisto.kokeet.map((k) => ({
        nimi: yoKokeenNimi(k.koe), arvo: k.koe, osuu: (t) => t.koe === k.koe }))
        .filter((v) => v.nimi)),
    (arvo) => { yoSuodatin.koe = arvo; piirra(); }));
  lisaa(juuri, suodattimet);

  /* Varatut tehtävät saa näkyviin, mutta ei vahingossa: oletuksena ne ovat
     piilossa ja avaaminen kysyy erikseen. */
  if (varatutPiilossa.length) {
    const rivi = el("div", "yo-varatutrivi");
    lisaa(rivi, el("span", "yo-pieni yo-haalea",
      `Koesimulaatioon on varattu ${varatutPiilossa.length} tehtävää.`));
    const nappi = el("button", "yo-nappi",
      yoNaytaVaratut ? "Piilota ne" : "Näytä ne silti");
    nappi.type = "button";
    nappi.dataset.laji = "vaalea";
    nappi.addEventListener("click", () => { yoNaytaVaratut = !yoNaytaVaratut; piirra(); });
    lisaa(rivi, nappi);
    lisaa(juuri, rivi);
  }

  if (!osuvat.length) {
    const tyhja = el("div", "yo-kortti");
    lisaa(tyhja, el("p", "yo-haalea", "Ei tehtäviä tällä rajauksella."));
    lisaa(juuri, tyhja);
    return juuri;
  }

  const lista = el("ul", "yo-lista");
  for (const t of osuvat) {
    const kohta = el("li");
    const rivi = el("button", "yo-rivi");
    rivi.type = "button";
    lisaa(rivi, yoOsatunnus(t.osa));

    const paa = el("div", "yo-rivi-paa");
    lisaa(paa, el("span", "yo-rivi-otsikko", t.otsikko));
    lisaa(paa, el("span", "yo-haalea yo-pieni",
      `${yoKokeenNimi(t.koe)} · tehtävä ${t.numero}`));
    lisaa(rivi, paa);

    const meta = el("div", "yo-rivi-meta");
    for (const k of t.kurssit) lisaa(meta, yoSiru(k, "lime"));
    lisaa(meta, yoVaikeus(t.vaikeus));
    const paras = yoTila(t);
    if (t.varattu && !suoritetut.has(t.koe)) lisaa(meta, yoSiru("varattu"));
    lisaa(meta, yoSiru(paras ? `${paras.pisteet}/${t.pisteet} p.` : `${t.pisteet} p.`));
    lisaa(meta, yoTilamerkki(t));
    lisaa(rivi, meta);

    rivi.addEventListener("click", () => {
      yoAvoin = t.id; yoTauolla = false; piirra(); window.scrollTo(0, 0);
    });
    lisaa(kohta, rivi);
    lisaa(lista, kohta);
  }
  lisaa(juuri, lista);
  return juuri;
}

function yoVarattuVaroitus(t) {
  const juuri = el("div", "yo-sivu");
  const kortti = el("div", "yo-kortti");
  lisaa(kortti, el("h1", null, "Varattu koeharjoitukseen"));
  lisaa(kortti, el("p", null,
    `${yoKokeenNimi(t.koe)} on säästetty kokonaiseksi harjoituskokeeksi. `
    + "Jos avaat tehtävän nyt, menetät yhden aidon koeharjoituksen: "
    + "tulos ei enää kerro, miten koe menisi kylmiltään."));
  const napit = el("div", "yo-linkit");
  const takaisin = el("button", "yo-nappi", "Takaisin");
  takaisin.type = "button";
  takaisin.dataset.laji = "tumma";
  takaisin.addEventListener("click", () => { yoAvoin = null; piirra(); window.scrollTo(0, 0); });
  lisaa(napit, takaisin);
  const silti = el("button", "yo-nappi", "Avaa silti");
  silti.type = "button";
  silti.dataset.laji = "vaalea";
  silti.addEventListener("click", () => { yoVarattuVahvistettu.add(t.id); piirra(); });
  lisaa(napit, silti);
  lisaa(kortti, napit);
  lisaa(juuri, kortti);
  return juuri;
}

function yoKokeenNimi(koe) {
  return (koe.endsWith("K") ? "kevät " : "syksy ") + koe.slice(0, 4);
}

/* Lataus ja virhe ovat samat molemmilla sivuilla. */
function yoLatausNakyma() {
  if (yoAineisto) return null;
  lataaYoAineisto();
  const juuri = el("div", "yo-sivu");
  const kortti = el("div", "yo-kortti");
  if (yoLataus === "virhe") {
    lisaa(kortti, el("p", null, "Tehtäviä ei saatu ladattua. Tarkista verkkoyhteys."));
    const uudelleen = el("button", "yo-nappi", "Yritä uudelleen");
    uudelleen.type = "button";
    uudelleen.addEventListener("click", () => { yoLataus = null; piirra(); });
    lisaa(kortti, lisaa(el("div", "yo-linkit"), uudelleen));
  } else {
    lisaa(kortti, el("p", "yo-haalea", "Ladataan yo-tehtäviä…"));
  }
  lisaa(juuri, kortti);
  return juuri;
}

/* ==========================================================================
   Yksittäinen tehtävä

   Leveällä ruudulla tehtävänanto on vasemmalla ja pysyy näkyvissä, oikealla
   ovat pisteytysohje ja lähteet.
   ========================================================================== */
function yoTehtavanSivu(t) {
  /* Varattu tehtävä kuuluu koesimulaatioon. Avaaminen ei ole kiellettyä,
     mutta se maksaa yhden aidon koekerran, joten se sanotaan ääneen. */
  if (t.varattu && !yoSuoritetutKokeet().has(t.koe)
      && !yoVarattuVahvistettu.has(t.id)) {
    return yoVarattuVaroitus(t);
  }

  const juuri = el("div", "yo-sivu");

  const paa = el("div", "yo-paa");
  const vasen = el("div");
  lisaa(vasen, el("span", "yo-silmakulma",
    `${yoKokeenNimi(t.koe)} · tehtävä ${t.numero}`));
  lisaa(vasen, el("h1", null, t.otsikko));
  const meta = el("div", "yo-rivi-meta");
  lisaa(meta, yoOsatunnus(t.osa));
  for (const k of t.kurssit) lisaa(meta, yoSiru(k, "lime"));
  lisaa(meta, yoVaikeus(t.vaikeus));
  lisaa(meta, yoSiru(`${t.pisteet} p.`));
  lisaa(meta, yoTilamerkki(t));
  lisaa(vasen, meta);
  lisaa(paa, vasen);
  lisaa(paa, yoAjanottoLohko(t.id));
  lisaa(juuri, paa);

  const ruudukko = el("div", "yo-ratkaisu");

  const anto = el("div", "yo-kortti yo-anto");
  if (t.aiheet.length) {
    lisaa(anto, el("span", "yo-silmakulma", t.aiheet.join(" · ")));
  }
  lisaa(anto, yoSisalto(t.tehtavaHtml, "yo-teksti"));
  if (t.liitteet.length) {
    const liitteet = el("div", "yo-linkit");
    for (const liite of t.liitteet) {
      const linkki = el("a", "yo-nappi", liite.label);
      linkki.dataset.laji = "vaalea";
      linkki.href = liite.url; linkki.target = "_blank"; linkki.rel = "noopener";
      lisaa(liitteet, linkki);
    }
    lisaa(anto, liitteet);
  }
  lisaa(ruudukko, anto);

  const sivu = el("div", "yo-sivusarake");

  /* Pisteytysohje on piilossa: sen näkeminen ennen vastaamista veisi
     tehtävältä pohjan. */
  const ohje = el("details", "yo-ohje");
  lisaa(ohje, el("summary", null, "YTL:n hyvän vastauksen piirteet"));
  lisaa(ohje, yoSisalto(t.ohjeHtml, "yo-teksti"));
  lisaa(sivu, ohje);

  const koe = yoAineisto.kokeet.find((k) => k.koe === t.koe);
  if (koe) {
    const lahteet = el("div", "yo-kortti");
    lisaa(lahteet, el("span", "yo-silmakulma", "Lähteet"));
    const linkit = el("div", "yo-linkit");
    const lisaaLinkki = (teksti, url) => {
      if (!url) return;
      const a = el("a", "yo-nappi", teksti);
      a.dataset.laji = "vaalea";
      a.href = url; a.target = "_blank"; a.rel = "noopener";
      lisaa(linkit, a);
    };
    lisaaLinkki("Koe Abitreeneissä", koe.lahteet.exam);
    lisaaLinkki("YTL:n pisteytysohje", koe.lahteet.rubric);
    lisaaLinkki(t.mafySivu ? `Mallivastaus (s. ${t.mafySivu})` : "Mallivastaus",
                koe.lahteet.mafy);
    lisaa(lahteet, linkit);
    lisaa(sivu, lahteet);
  }

  const { lohko: vastauslohko, vastaus } = yoVastauslohko(t);
  lisaa(sivu, vastauslohko);
  lisaa(sivu, yoPisteytyslohko(t, vastaus));
  const historia = yoHistorialohko(t);
  if (historia) lisaa(sivu, historia);

  lisaa(ruudukko, sivu);
  lisaa(juuri, ruudukko);
  return juuri;
}

/* ==========================================================================
   Tekoaika

   Mittaa, montako tuntia tehtävien parissa on istuttu. Kello käy niin kauan
   kuin tehtävä on auki, myös silloin kun välilehti ei ole esillä: ratkaisu
   kirjoitetaan paperille, lasketaan toisessa ohjelmassa tai tarkistutetaan
   Claudella, eikä se aika ole vähemmän työtä kuin tämän ruudun katsominen.
   Limes tekee saman eikä sekään katso näkyvyyttä.

   Hinta on se, että auki unohtunut välilehti kerryttäisi aikaa ikuisesti.
   Siksi tauko on oma painikkeensa, kuten Limesissä.

   Mittaus on tikitys eikä aloitus–lopetus-kirjanpito: näkymästä poistutaan
   monella tavalla eikä jokaista voi muistaa sulkea, mutta tikitys ei voi
   unohtaa mitään, koska se kysyy tilan joka kerta uudelleen.
   ========================================================================== */
let yoTauolla = false;

/* Mitä tehtävää kello mittaa, tai null jos mitään. Aine saa vastata itse:
   ajanotto oli sidottu matematiikkaan, jolloin englannin tehtäväsivun kello
   näkyi mutta ei liikkunut. */
function yoAjanotonTunnus() {
  if (!aine) return null;
  if (aine.ajanotonTunnus) return aine.ajanotonTunnus();
  if (aine.id !== "matikka" || valilehti !== "yotehtavat") return null;
  if (yoAvoin) return yoAvoin;
  if (yoAvoinOma) return `oma:${yoAvoinOma}`;
  return null;
}

/* Koe mittaa oman aikansa itse, joten sitä ei tikitetä täällä. */
setInterval(() => {
  if (yoTauolla) return;
  const tunnus = yoAjanotonTunnus();
  if (!tunnus) return;
  edistyminen.yoAjat = edistyminen.yoAjat || {};
  const sekunnit = (edistyminen.yoAjat[tunnus] || 0) + 1;
  edistyminen.yoAjat[tunnus] = sekunnit;
  kirjaaOpiskeluaika(1);
  const naytto = document.getElementById("yo-ajanotto");
  if (naytto) naytto.textContent = yoAika(sekunnit);
  /* Levylle kymmenen sekunnin välein: tallennus herättää synkronoinnin,
     eikä sitä kannata tehdä sekunnin välein. */
  if (sekunnit % 10 === 0) tallenna();
}, 1000);

const yoKaytettyAika = (tunnus) => (edistyminen.yoAjat || {})[tunnus] || 0;

/* Kello ja taukopainike tehtävän otsikkoriville. */
function yoAjanottoLohko(tunnus) {
  const lohko = el("div", "yo-ajanotto");
  const luku = el("span", "yo-ajanotto-luku", yoAika(yoKaytettyAika(tunnus)));
  luku.id = "yo-ajanotto";
  lisaa(lohko, luku);
  /* Napin teksti aineen kielellä: ajanotto on jaettu, mutta englannissa
     suomenkielinen nappi englanninkielisen tehtävän vieressä rikkoo
     kielen. */
  const tauolle = () => aineTeksti("tauko", "Tauko");
  const jatka = () => aineTeksti("jatka", "Jatka");
  const nappi = el("button", "yo-nappi", yoTauolla ? jatka() : tauolle());
  nappi.type = "button";
  nappi.dataset.laji = "vaalea";
  nappi.addEventListener("click", () => {
    yoTauolla = !yoTauolla;
    nappi.textContent = yoTauolla ? jatka() : tauolle();
    lohko.dataset.tauolla = yoTauolla ? "1" : "";
  });
  if (yoTauolla) lohko.dataset.tauolla = "1";
  lisaa(lohko, nappi);
  return lohko;
}

/* Yhteenlaskettu aika: kirjatut yritykset, kesken olevat tehtävät ja
   koeistunnot. Kesken oleva aika lasketaan mukaan, jottei luku hyppää
   taaksepäin siinä vaiheessa kun yritys tallennetaan. */
function yoAikaYhteensa() {
  let sekunnit = 0;
  for (const y of edistyminen.yoYritykset || []) sekunnit += y.kesto || 0;
  for (const arvo of Object.values(edistyminen.yoAjat || {})) sekunnit += arvo;
  for (const koe of Object.values(edistyminen.yoKokeet || {})) sekunnit += koe.kulunutSek || 0;
  /* Harjoittelu on opiskelua siinä missä yo-tehtävätkin: treenisivulla
     käytetty aika kertyy tähän erikseen, ks. moottori.js. */
  sekunnit += edistyminen.yoAikaSek || 0;
  /* Muualla tehty työ on opiskelua siinä missä sovelluksessa tehtykin:
     se on osa kokonaisaikaa, vaikka kalenteri erottelee ne. */
  for (const arvo of Object.values(edistyminen.aikalokiMuu || {})) sekunnit += arvo;
  return sekunnit;
}

/* Tämän päivän opiskeluaika avoimessa aineessa. Kokonaisaika kertoo mitä on
   tehty puolessa vuodessa, mikä ei auta tänään – tilannesivulla kiinnostaa
   se, paljonko on jo tullut tehtyä. Kokonaisaika näkyy kalenterissa. */
function yoAikaTanaan() {
  const paiva = paivaAvain(Date.now());
  return ((edistyminen.aikaloki || {})[paiva] || 0)
       + ((edistyminen.aikalokiMuu || {})[paiva] || 0);
}

/* "3 h 20 min" tai "48 min". Tunnit ja minuutit erikseen, koska
   desimaalituntia ei lue kukaan. */
function yoKesto(sekunnit) {
  const min = Math.round((sekunnit || 0) / 60);
  if (!min) return "–";
  if (min < 60) return `${min} min`;
  const tunnit = Math.floor(min / 60);
  const loput = min % 60;
  return loput ? `${tunnit} h ${loput} min` : `${tunnit} h`;
}

/* ==========================================================================
   Vastaaminen ja pisteytys

   Pisteytys tapahtuu Claudella: sovellus kokoaa promptin, jossa on
   tehtävänanto, YTL:n hyvän vastauksen piirteet ja opiskelijan vastaus, ja
   lukee vastauksesta pisterivin. Mitään ei lähetetä mihinkään – prompti
   menee leikepöydälle ja vastaus liitetään takaisin käsin.
   ========================================================================== */

/* HTML tekstiksi promptia varten: kaavat LaTeXina dollarimerkkien väliin,
   taulukot putkimerkein, vastausviivat alaviivoina. Claude lukee tämän
   paremmin kuin HTML:n, eikä merkkauksen sekaan huku mitään. */
function yoTekstiksi(html) {
  const asiakirja = new DOMParser().parseFromString(`<div id="r">${html}</div>`, "text/html");
  const juuri = asiakirja.getElementById("r");

  const kavelija = asiakirja.createTreeWalker(juuri, NodeFilter.SHOW_TEXT);
  for (let solmu = kavelija.nextNode(); solmu; solmu = kavelija.nextNode()) {
    solmu.nodeValue = solmu.nodeValue.replace(/\s+/g, " ");
  }
  /* Kaava on vastauksessa kuvana, jonka alt-attribuutissa on LaTeX. Se
     palautetaan dollarimerkkien väliin, jotta Claude lukee kaavan eikä
     pelkkää merkintää "[kuva]". */
  juuri.querySelectorAll("img").forEach((k) => {
    const latex = k.getAttribute("alt");
    const lahde = k.getAttribute("src") || "";
    k.replaceWith(latex && (!lahde || lahde.startsWith("data:image/svg+xml"))
      ? `$${latex}$` : "[kuva]");
  });
  juuri.querySelectorAll("span[data-latex]").forEach((k) => {
    const latex = k.dataset.latex || "";
    k.replaceWith(k.classList.contains("lm-math-block") ? `\n$$${latex}$$\n` : `$${latex}$`);
  });
  juuri.querySelectorAll(".lm-blank").forEach((k) => k.replaceWith("____"));
  juuri.querySelectorAll("li").forEach((k) => k.prepend("- "));
  juuri.querySelectorAll("td, th").forEach((k) => k.append(" | "));
  juuri.querySelectorAll("br").forEach((k) => k.replaceWith("\n"));
  juuri.querySelectorAll("p, div, li, h4, h5, h6, tr, ul, ol, table").forEach((k) => {
    k.prepend("\n"); k.append("\n");
  });
  return (juuri.textContent || "")
    .split("\n").map((rivi) => rivi.replace(/[ \t ]+/g, " ").trim()).join("\n")
    .replace(/\n{3,}/g, "\n\n").trim();
}

/* Promptin sanamuoto on Limesistä sellaisenaan: se on viritetty niin, että
   Claude arvioi kuten sensori eikä anna pisteitä pelkästä lopputuloksesta. */
function yoPrompti(t, vastaus) {
  const cas = t.osa === "A" ? " A-osassa ei ole käytössä CAS-laskinta." : "";
  const aineisto = t.liitteet.length
    ? `\nTehtävään liittyy aineisto (${t.liitteet.map((l) => l.label).join(", ")}),`
      + " jota ei ole liitetty tähän."
    : "";
  return `Toimi ylioppilastutkintolautakunnan matematiikan sensorina. Arvioi alla oleva vastaus tiukasti YTL:n lopullisten hyvän vastauksen piirteiden mukaan.

Tehtävä ${t.numero}: ${t.otsikko} (${t.pisteet} p.), pitkä matematiikka ${yoKokeenNimi(t.koe)}, ${t.osa}-osa.${cas}${aineisto}

<tehtava>
${yoTekstiksi(t.tehtavaHtml)}
</tehtava>

<hyvan_vastauksen_piirteet>
${yoTekstiksi(t.ohjeHtml)}
</hyvan_vastauksen_piirteet>

<opiskelijan_vastaus>
${(vastaus || "").trim() || "(tyhjä vastaus)"}
</opiskelijan_vastaus>

Ohjeet:
1. Käy pisteytysohje läpi kohta kohdalta. Kerro jokaisesta kohdasta, saako vastaus pisteet vai ei, ja miksi.
2. Huomioi tehtäväkohtaiset erillisohjeet, tyyppivirheet ja pistekatot.
3. Arvioi perustelut, välivaiheet, merkinnät ja vastauksen selkeys niin kuin sensori arvioisi. Pelkkä oikea lopputulos ei riitä.
4. Anna kokonaispisteet omalla rivillään muodossa: PISTEET: x/${t.pisteet}
5. Kerro lopuksi yhdellä lauseella, mikä yksittäinen muutos olisi nostanut pisteitä eniten.`;
}

/* Pisterivi luetaan vastauksen lopusta: Claude saattaa mainita välipisteitä
   matkan varrella, ja viimeinen rivi on se lopullinen. */
function yoLuePisteet(teksti, maksimi) {
  const osumat = [...teksti.matchAll(
    /PISTEET\s*[:：]\s*\**\s*(\d+(?:[.,]\d+)?)\s*\**\s*\/\s*(\d+)/gi)];
  const viimeinen = osumat.at(-1);
  if (!viimeinen) return null;
  const luku = Number(viimeinen[1].replace(",", "."));
  if (!Number.isFinite(luku)) return null;
  return Math.max(0, Math.min(maksimi, Math.round(luku)));
}

function yoKentta(otsikko, solmu, vihje) {
  const label = el("label", "yo-kentta");
  lisaa(label, el("span", "yo-kentan-nimi", otsikko));
  lisaa(label, solmu);
  if (vihje) lisaa(label, vihje);
  return label;
}

function yoTekstikentta(rivit, paikanpitaja, arvo) {
  const kentta = el("textarea");
  kentta.rows = rivit;
  kentta.placeholder = paikanpitaja;
  kentta.value = arvo || "";
  return kentta;
}

/* Vastauslohko piirretään kerran. Näppäily ei saa kutsua piirra():ta, koska
   koko näkymä rakennettaisiin uudelleen ja kirjoituskohta hyppäisi alkuun;
   yksittäiset viestit päivitetään suoraan solmuun. */
function yoVastauslohko(t) {
  const lohko = el("div", "yo-kortti");
  lisaa(lohko, el("span", "yo-silmakulma", "Oma vastaus"));

  /* Luonnos oli ennen pelkkä merkkijono. Muoto on nyt { teksti, muokattu },
     jotta synkronointi osaa valita tuoreemman; vanha muoto luetaan yhä. */
  const tallessa = (edistyminen.yoLuonnokset || {})[t.id];
  const luonnos = typeof tallessa === "string" ? tallessa : (tallessa?.teksti || "");
  const vastaus = vastauskentta(luonnos, "Kirjoita ratkaisusi tähän.");
  lisaa(lohko, vastaus.solmu);
  /* Luonnos tallennetaan hetken välein eikä joka näppäimestä: editori
     ilmoittaa muutoksesta itse, mutta kirjoittaminen on tiheää. */
  const tallennaLuonnos = () => {
    edistyminen.yoLuonnokset = edistyminen.yoLuonnokset || {};
    edistyminen.yoLuonnokset[t.id] = { teksti: vastaus.html(), muokattu: Date.now() };
    tallenna();
  };
  setInterval(() => { if (document.contains(vastaus.solmu)) tallennaLuonnos(); }, 5000);
  vastaus.solmu.addEventListener("focusout", tallennaLuonnos);

  const napit = el("div", "yo-linkit");
  const kopioi = el("button", "yo-nappi", "Kopioi Claude-prompti");
  kopioi.type = "button";
  kopioi.dataset.laji = "tumma";
  kopioi.addEventListener("click", async () => {
    const teksti = yoPrompti(t, vastaus.teksti());
    try {
      await navigator.clipboard.writeText(teksti);
      kopioi.textContent = "Kopioitu ✓";
    } catch {
      /* Leikepöytä voi olla estetty. Silloin prompti näytetään, jotta sen
         voi valita ja kopioida itse – nappi ei jää valehtelemaan. */
      kopioi.textContent = "Kopioi teksti alta";
      const varalla = yoTekstikentta(8, "", teksti);
      varalla.readOnly = true;
      lisaa(lohko, varalla);
      varalla.select();
    }
    setTimeout(() => { kopioi.textContent = "Kopioi Claude-prompti"; }, 2500);
  });
  lisaa(napit, kopioi);
  const claude = el("a", "yo-nappi", "Avaa Claude.ai ↗");
  claude.dataset.laji = "vaalea";
  claude.href = "https://claude.ai/new";
  claude.target = "_blank"; claude.rel = "noopener";
  lisaa(napit, claude);
  lisaa(lohko, napit);

  return { lohko, vastaus };
}

function yoPisteytyslohko(t, vastaus) {
  const lohko = el("div", "yo-kortti");
  lisaa(lohko, el("span", "yo-silmakulma", "Pisteytys"));

  const pisteet = el("input");
  pisteet.type = "number";
  pisteet.min = "0"; pisteet.max = String(t.pisteet); pisteet.step = "1";
  pisteet.className = "yo-pisteluku";

  const viesti = el("span", "yo-pieni yo-viesti");
  let claudenPisteet = null;

  const clauden = yoTekstikentta(3,
    `Liitä Clauden koko vastaus tähän. Pisteet luetaan rivistä "PISTEET: x/${t.pisteet}".`);
  clauden.setAttribute("aria-label", "Clauden vastaus");
  clauden.addEventListener("input", () => {
    if (!clauden.value.trim()) { viesti.textContent = ""; claudenPisteet = null; return; }
    claudenPisteet = yoLuePisteet(clauden.value, t.pisteet);
    if (claudenPisteet === null) {
      viesti.textContent = `Riviä "PISTEET: x/${t.pisteet}" ei löytynyt. Kirjoita pisteet itse.`;
      viesti.dataset.savy = "varo";
    } else {
      viesti.textContent = `Clauden pisteet: ${claudenPisteet}/${t.pisteet}`;
      viesti.dataset.savy = "ok";
      pisteet.value = String(claudenPisteet);
    }
  });
  lisaa(lohko, yoKentta("Clauden vastaus (valinnainen)", clauden, viesti));
  lisaa(lohko, yoKentta(`Pisteet (0–${t.pisteet})`, pisteet));

  const puuttui = yoTekstikentta(2, "esim. unohdin perustella merkkikaavion");
  puuttui.setAttribute("aria-label", "Mikä jäi puuttumaan?");
  lisaa(lohko, yoKentta("Mikä jäi puuttumaan?", puuttui));

  const virhe = el("p", "yo-pieni yo-viesti");
  virhe.dataset.savy = "varo";
  lisaa(lohko, virhe);

  const tallennaNappi = el("button", "yo-nappi", "Tallenna yritys");
  tallennaNappi.type = "button";
  tallennaNappi.dataset.laji = "tumma";
  tallennaNappi.addEventListener("click", () => {
    if (pisteet.value === "") { virhe.textContent = "Kirjoita pisteet ensin."; return; }
    const arvo = Math.max(0, Math.min(t.pisteet, Math.round(Number(pisteet.value))));
    edistyminen.yoYritykset = edistyminen.yoYritykset || [];
    edistyminen.yoYritykset.push({
      tehtava: t.id,
      aika: Date.now(),
      pisteet: arvo,
      maksimi: t.pisteet,
      vastaus: vastaus.html(),
      kesto: yoKaytettyAika(t.id),
      puuttui: puuttui.value.trim(),
      clauden: clauden.value.trim(),
      /* Arvioijaksi merkitään Claude vain jos sen vastaus on oikeasti
         liitetty: muuten historiasta ei näe, mihin pisteet perustuvat. */
      arvioija: clauden.value.trim() ? "claude" : "itse",
      lahde: "pankki",
    });
    if (edistyminen.yoLuonnokset) delete edistyminen.yoLuonnokset[t.id];
    /* Aika siirtyy yritykseen, joten kello alkaa seuraavalla kerralla
       nollasta – mutta kokonaissumma ei muutu. */
    if (edistyminen.yoAjat) delete edistyminen.yoAjat[t.id];
    /* Yritys on kirjattu: kello pysähtyy, koska nyt luetaan palautetta eikä
       ratkaista. Seuraava tehtävä käynnistää sen uudelleen. */
    yoTauolla = true;
    tallenna();
    piirra();
    window.scrollTo(0, 0);
  });
  lisaa(lohko, lisaa(el("div", "yo-linkit"), tallennaNappi));
  return lohko;
}

function yoHistorialohko(t) {
  const yritykset = (edistyminen.yoYritykset || [])
    .filter((y) => y.tehtava === t.id).slice().reverse();
  if (!yritykset.length) return null;

  const lohko = el("div", "yo-kortti");
  lisaa(lohko, el("span", "yo-silmakulma", `Aiemmat yritykset (${yritykset.length})`));
  for (const y of yritykset) {
    const rivi = el("details", "yo-avattava");
    const otsikko = el("summary");
    lisaa(otsikko, el("span", "yo-pisteluku-teksti", `${y.pisteet}/${y.maksimi}`));
    lisaa(otsikko, el("span", "yo-haalea yo-pieni",
      ` ${new Date(y.aika).toLocaleDateString("fi-FI")} · `
      + (y.arvioija === "claude" ? "Claude" : "itsearvio")));
    lisaa(rivi, otsikko);
    if (y.puuttui) lisaa(rivi, el("p", "yo-pieni", y.puuttui));
    if (y.vastaus) {
      const nakyma = el("div", "yo-teksti yo-vastausnakyma");
      nakyma.innerHTML = y.vastaus;
      lisaa(rivi, nakyma);
    }
    if (y.clauden) {
      const claude = el("details", "yo-avattava");
      lisaa(claude, el("summary", "yo-pieni", "Clauden arvio"));
      lisaa(claude, el("pre", "yo-esimuotoiltu", y.clauden));
      lisaa(rivi, claude);
    }
    lisaa(lohko, rivi);
  }
  return lohko;
}

/* ==========================================================================
   Kokeet
   ========================================================================== */
function yoKokeetSivu() {
  const lataus = yoLatausNakyma();
  if (lataus) return lataus;
  if (yoAvoinKoe) return yoKoeNakyma(yoAvoinKoe);

  const juuri = el("div", "yo-sivu");
  const otsake = el("div", "yo-otsake");
  lisaa(otsake, el("h1", null, "Kokeet"));
  lisaa(juuri, otsake);

  const selite = el("div", "yo-kortti");
  lisaa(selite, el("p", "yo-haalea",
    "Kolme uusinta koetta on varattu koesimulaatioon: niiden tehtävät eivät ole "
    + "tehtäväpankissa ennen kuin koe on tehty. Muiden kokeiden tehtäviä olet "
    + "voinut jo harjoitella, joten niistä saatu tulos näyttää todellista paremmalta."));
  lisaa(juuri, selite);

  const suoritetut = yoSuoritetutKokeet();
  const rivi = (koeTunnus, tunnus) => {
    const koe = yoAineisto.kokeet.find((k) => k.koe === koeTunnus);
    if (!koe) return null;
    const nappi = el("button", "yo-rivi");
    nappi.type = "button";
    lisaa(nappi, el("span", "yo-osa", tunnus));

    const paa = el("div", "yo-rivi-paa");
    lisaa(paa, el("span", "yo-rivi-otsikko", yoKokeenNimi(koe.koe)));
    const pisteet = koe.tehtavat.reduce((s, x) => s + x.pisteet, 0);
    lisaa(paa, el("span", "yo-haalea yo-pieni",
      `${koe.tehtavat.length} tehtävää · ${pisteet} p. · ${koe.paiva}`));
    lisaa(nappi, paa);

    const meta = el("div", "yo-rivi-meta");
    /* Varatun kokeen rivi aloittaa kokeen tai jatkaa kesken jäänyttä. */
    const varattu = VARATUT_KOKEET.includes(koe.koe);
    const istunto = yoIstunto(koe.koe);
    if (varattu && (!istunto || istunto.vaihe !== "valmis")) {
      const VAIHEEN_NIMI = {
        kirjoitus: "kesken", valinta: "lopetus kesken", arvostelu: "arvostelu kesken",
      };
      lisaa(meta, yoSiru(
        istunto ? (VAIHEEN_NIMI[istunto.vaihe] || "kesken") : "aloita koe", "lime"));
      nappi.addEventListener("click", () => {
        if (!istunto) {
          if (!confirm(`Aloitetaanko koe ${yoKokeenNimi(koe.koe)}? Kello alkaa heti, `
                     + "ja kokeen tehtävät siirtyvät tehtäväpankkiin vasta kun koe on tehty.")) return;
          yoAloitaKoe(koe.koe);
        }
        yoAvoinKoe = koe.koe;
        yoKoeTehtava = null;
        piirra();
        window.scrollTo(0, 0);
      });
    } else if (suoritetut.has(koe.koe)) {
      const tehty = el("span", "yo-tila", "tehty");
      tehty.dataset.tila = "osattu";
      lisaa(meta, tehty);
      nappi.addEventListener("click", () => {
        yoAvoinKoe = koe.koe; piirra(); window.scrollTo(0, 0);
      });
    } else {
      lisaa(meta, yoSiru("tehtävät pankissa", "lime"));
      nappi.addEventListener("click", () => {
        yoSuodatin = { kurssi: "", osa: "", vaikeus: "", tila: "", koe: koe.koe };
        vaihdaValilehti("yotehtavat");
      });
    }
    lisaa(nappi, meta);
    return nappi;
  };

  const varatutLohko = el("div");
  lisaa(varatutLohko, el("span", "yo-silmakulma", "Koeharjoitukset"));
  const varatutLista = el("ul", "yo-lista");
  VARATUT_KOKEET.slice().reverse().forEach((k, i) => {
    const r = rivi(k, String(i + 1));
    if (r) lisaa(varatutLista, lisaa(el("li"), r));
  });
  lisaa(varatutLohko, varatutLista);
  lisaa(juuri, varatutLohko);

  const muut = yoAineisto.kokeet.map((k) => k.koe)
    .filter((k) => !VARATUT_KOKEET.includes(k));
  const muutLohko = el("details", "yo-avattava");
  lisaa(muutLohko, el("summary", null, `Muut kokeet (${muut.length})`));
  const muutLista = el("ul", "yo-lista");
  for (const k of muut) {
    const r = rivi(k, k.slice(2));
    if (r) lisaa(muutLista, lisaa(el("li"), r));
  }
  lisaa(muutLohko, muutLista);
  lisaa(juuri, muutLohko);
  return juuri;
}
