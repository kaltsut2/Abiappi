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
    .filter((k) => edistyminen.yoKokeet[k]?.valmis));
}

function yoPankinTehtavat() {
  const suoritetut = yoSuoritetutKokeet();
  return yoKaikkiTehtavat().filter((t) => !t.varattu || suoritetut.has(t.koe));
}

function yoTila(tehtava) { return (edistyminen.yoTehtavat || {})[tehtava.id] || null; }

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

  const juuri = el("div", "yo-sivu");
  const kaikki = yoPankinTehtavat();

  const sopii = (t, ohita) =>
    (ohita === "kurssi"  || !yoSuodatin.kurssi  || t.kurssit.includes(yoSuodatin.kurssi))
    && (ohita === "osa"     || !yoSuodatin.osa     || t.osa === yoSuodatin.osa)
    && (ohita === "vaikeus" || !yoSuodatin.vaikeus || String(t.vaikeus) === yoSuodatin.vaikeus)
    && (ohita === "koe"     || !yoSuodatin.koe     || t.koe === yoSuodatin.koe)
    && (ohita === "tila"    || !yoSuodatin.tila    || yoTilanNimi(t) === yoSuodatin.tila);

  const osuvat = kaikki.filter((t) => sopii(t));

  const otsake = el("div", "yo-otsake");
  lisaa(otsake, el("h1", null, "Tehtävät"));
  lisaa(otsake, el("span", "yo-haalea yo-pieni",
    osuvat.length === kaikki.length
      ? `${kaikki.length} tehtävää`
      : `${osuvat.length} / ${kaikki.length} tehtävää`));
  lisaa(juuri, otsake);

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
    lisaa(meta, yoSiru(`${t.pisteet} p.`));
    lisaa(meta, yoTilamerkki(t));
    lisaa(rivi, meta);

    rivi.addEventListener("click", () => { yoAvoin = t.id; piirra(); window.scrollTo(0, 0); });
    lisaa(kohta, rivi);
    lisaa(lista, kohta);
  }
  lisaa(juuri, lista);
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
    lisaa(kortti, el("div", "yo-linkit", uudelleen));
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

  lisaa(ruudukko, sivu);
  lisaa(juuri, ruudukko);
  return juuri;
}

/* ==========================================================================
   Kokeet
   ========================================================================== */
function yoKokeetSivu() {
  const lataus = yoLatausNakyma();
  if (lataus) return lataus;

  const juuri = el("div", "yo-sivu");
  const otsake = el("div", "yo-otsake");
  lisaa(otsake, el("h1", null, "Kokeet"));
  lisaa(juuri, otsake);

  const selite = el("div", "yo-kortti");
  lisaa(selite, el("p", "yo-haalea", null));
  selite.firstChild.textContent =
    "Kolme uusinta koetta on varattu koesimulaatioon: niiden tehtävät eivät ole "
    + "tehtäväpankissa ennen kuin koe on tehty. Muiden kokeiden tehtäviä olet "
    + "voinut jo harjoitella, joten niistä saatu tulos näyttää todellista paremmalta.";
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
    const varattu = VARATUT_KOKEET.includes(koe.koe) && !suoritetut.has(koe.koe);
    if (varattu) {
      lisaa(meta, yoSiru("koesimulaatio tulossa"));
      nappi.disabled = true;
    } else if (suoritetut.has(koe.koe)) {
      const tehty = el("span", "yo-tila", "tehty");
      tehty.dataset.tila = "osattu";
      lisaa(meta, tehty);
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
