"use strict";

/* ==========================================================================
   Englannin yo-tehtävät

   Rakenne seuraa matematiikan yotehtavat.js:ää, koska opiskelutapa on sama:
   pankki, yksi tehtävä kerrallaan, yritys talteen. Ero on siinä, mitä
   tehtävä on. Matematiikassa vastaus on yksi essee, jonka Claude arvioi.
   Englannissa yhdessä tehtävässä on useita kysymyksiä, ja niistä 814/983 on
   koneellisesti tarkistettavia: monivalinnat ja pudotusvalikot kantavat
   pisteet vaihtoehdoissaan, lyhyet vastaukset hyväksyttyjen listan. Vain
   169 avointa kysymystä tarvitsee Clauden.

   Sisältö ei ole sovelluksen mukana vaan yksityisessä repossa – ks.
   koesisalto.js. Tämä tiedosto ei tiedä mistä sisältö tulee.
   ========================================================================== */

/* Hallussa-raja on laudista: englannissa 0.9, kun matematiikassa 0.75.
   Kielessä pistemäärät ovat pieniä ja vastaus joko on oikein tai ei, joten
   raja on tiukempi. */
const ENKKU_HALLUSSA = 0.9;

/* Kolme nimeä: kaksikirjaiminen tunnus riville, täysi nimi otsikoihin ja
   lyhennetty taulukkoon, jossa "Grammar and vocabulary" katkesi kapealla
   ruudulla kolmelle riville. */
const ENKKU_OSAT = {
  listening:  { nimi: "Listening", taulukko: "Listening", lyhyt: "LI" },
  reading:    { nimi: "Reading", taulukko: "Reading", lyhyt: "RE" },
  grammar:    { nimi: "Grammar and vocabulary", taulukko: "Grammar", lyhyt: "GR" },
  production: { nimi: "Writing", taulukko: "Writing", lyhyt: "WR" },
};

let enkkuAvoin = null;          // avoinna olevan tehtävän tunnus
let enkkuAvoinKoe = null;       // avoimen tehtävän koe ladattuna
let enkkuLatausVirhe = "";
let enkkuSuodatin = { koe: "", osa: "", tila: "" };

/* Avoimen tehtävän vastaukset elävät näkymän ulkopuolella, jotta piirra()
   ei pyyhi niitä. Avain on kysymyksen numero. */
let enkkuVastaukset = {};
let enkkuTarkistus = null;      // { kysymykset: {num: {pisteet, oikein}}, yhteensa }

/* Esseekentät ovat editoriolioita, joilta sisältö kysytään vasta
   tallennettaessa: editori ei kerro muutoksistaan joka näppäimellä. */
const enkkuEsseekentat = new Map();

/* Kuuntelukerrat ovat istuntokohtaisia: ne eivät kuulu edistymiseen, koska
   ne kertovat vain tästä kerrasta. */
const enkkuKuuntelut = new Map();

/* ==========================================================================
   Aineisto
   ========================================================================== */
/* Pankki jättää varatut kokeet pois, kunnes ne on tehty. Varaus on
   koesimulaation puolella, koska se tietää mitkä kokeet on suoritettu. */
function enkkuKaikkiTehtavat() {
  return englanninKoetehtavat().filter((t) => !enkkuVarattu(t.koe, t.osa));
}


function enkkuKokeet() {
  return koeLuettelo ? koeLuettelo.kokeet : [];
}

function enkkuKokeenNimi(tunnus) {
  const kausi = tunnus.endsWith("K") ? "spring" : "autumn";
  return `${kausi} ${tunnus.slice(0, 4)}`;
}

/* Tehtävän tila on sen paras yritys: kerran osattu tehtävä ei muutu
   osaamattomaksi siitä, että sen yrittää uudelleen huonommin. */
function enkkuParas(tunnus) {
  let paras = null;
  for (const y of edistyminen.yoYritykset || []) {
    if (y.tehtava !== tunnus) continue;
    if (!paras || y.pisteet > paras.pisteet) paras = y;
  }
  return paras;
}

function enkkuTilanNimi(t) {
  const paras = enkkuParas(t.id);
  if (!paras) return "uusi";
  return paras.pisteet / t.pisteet >= ENKKU_HALLUSSA ? "osattu" : "kertaa";
}

/* Tilan tunnus pysyy suomenkielisenä, koska se on avain: sekä tyylit että
   suodatin nojaavat siihen, ja matematiikka käyttää samoja. Vain näytettävä
   teksti kääntyy. */
const ENKKU_TILAT = { uusi: "new", kertaa: "review", osattu: "mastered" };

function enkkuTilamerkki(t) {
  const nimi = enkkuTilanNimi(t);
  const merkki = el("span", "yo-tila", ENKKU_TILAT[nimi] || nimi);
  merkki.dataset.tila = nimi;
  return merkki;
}

function enkkuOsatunnus(osa) {
  const tiedot = ENKKU_OSAT[osa] || { nimi: osa, lyhyt: osa.slice(0, 2).toUpperCase() };
  const merkki = el("span", "yo-osa", tiedot.lyhyt);
  merkki.dataset.osa = osa;
  merkki.title = tiedot.nimi;
  return merkki;
}

/* ==========================================================================
   Lataustilat

   Luettelo riittää listaan. Yksittäisen kokeen sisältö haetaan vasta kun
   sen tehtävä avataan, koska koko aineisto on megatavuja.
   ========================================================================== */
function enkkuLatausNakyma() {
  if (koeLuettelo) return null;
  const juuri = el("div", "yo-sivu");
  const kortti = el("div", "yo-kortti");
  if (koesisallonTila.tila === "lataa") {
    lisaa(kortti, el("p", "yo-haalea", "Loading exam content…"));
  } else if (koesisallonTila.tila === "ei") {
    lisaa(kortti, el("h2", null, "Exam content missing"));
    lisaa(kortti, el("p", "yo-haalea",
      "Past exam tasks live in a private repository, because the source "
      + "texts and transcripts are under copyright. Turn on syncing in "
      + "Settings and the tasks will appear."));
    const napit = el("div", "yo-linkit");
    const siirry = el("button", "yo-nappi", "Open settings");
    siirry.type = "button";
    siirry.dataset.laji = "tumma";
    siirry.addEventListener("click", () => vaihdaValilehti("asetukset"));
    lisaa(napit, siirry);
    lisaa(kortti, napit);
  } else {
    lisaa(kortti, el("h2", null, "Could not load exam content"));
    lisaa(kortti, el("p", "yo-haalea", koesisallonTila.virhe || "Unknown error."));
  }
  lisaa(juuri, kortti);
  if (!koeLuettelo && koesisallonTila.tila !== "lataa"
      && koesisallonTila.tila !== "virhe") lataaKoeluettelo();
  return juuri;
}

/* ==========================================================================
   Tehtäväpankki
   ========================================================================== */
function enkkuTehtavatSivu() {
  if (!koeLuettelo) {
    const lataus = enkkuLatausNakyma();
    if (lataus) return lataus;
  }
  if (enkkuAvoin) {
    const tehtava = enkkuKaikkiTehtavat().find((t) => t.id === enkkuAvoin);
    if (tehtava) return enkkuTehtavanSivu(tehtava);
    enkkuAvoin = null;
  }

  const juuri = el("div", "yo-sivu");
  const kaikki = enkkuKaikkiTehtavat();

  const sopii = (t, ohita) =>
    (ohita === "koe"  || !enkkuSuodatin.koe  || t.koe === enkkuSuodatin.koe)
    && (ohita === "osa"  || !enkkuSuodatin.osa  || t.osa === enkkuSuodatin.osa)
    && (ohita === "tila" || !enkkuSuodatin.tila || enkkuTilanNimi(t) === enkkuSuodatin.tila);
  const osuvat = kaikki.filter((t) => sopii(t));

  const otsake = el("div", "yo-otsake");
  lisaa(otsake, el("h1", null, "Tasks"));
  lisaa(otsake, el("span", "yo-haalea yo-pieni",
    osuvat.length === kaikki.length
      ? `${kaikki.length} tasks`
      : `${osuvat.length} / ${kaikki.length} tasks`));
  lisaa(juuri, otsake);

  /* Jokaisessa vaihtoehdossa on sen oma osumamäärä, jotta tyhjän rajauksen
     näkee ennen valintaa eikä vasta sen jälkeen. */
  const maara = (nimi, osuu) => kaikki.filter((t) => sopii(t, nimi) && osuu(t)).length;
  const vaihtoehdot = (nimi, kaikkiNimi, lista) =>
    [{ nimi: `${kaikkiNimi} (${kaikki.filter((t) => sopii(t, nimi)).length})`, arvo: "" }]
      .concat(lista.map((v) => ({ nimi: `${v.nimi} (${maara(nimi, v.osuu)})`, arvo: v.arvo })));

  const suodattimet = el("div", "yo-suodattimet");
  lisaa(suodattimet, yoValikko("Section", enkkuSuodatin.osa,
    vaihtoehdot("osa", "All sections",
      Object.keys(ENKKU_OSAT).map((o) => ({
        nimi: ENKKU_OSAT[o].nimi, arvo: o, osuu: (t) => t.osa === o }))),
    (arvo) => { enkkuSuodatin.osa = arvo; piirra(); }));
  lisaa(suodattimet, yoValikko("Status", enkkuSuodatin.tila,
    vaihtoehdot("tila", "All statuses",
      Object.keys(ENKKU_TILAT).map((x) => ({
        nimi: ENKKU_TILAT[x][0].toUpperCase() + ENKKU_TILAT[x].slice(1),
        arvo: x, osuu: (t) => enkkuTilanNimi(t) === x }))),
    (arvo) => { enkkuSuodatin.tila = arvo; piirra(); }));
  lisaa(suodattimet, yoValikko("Exam", enkkuSuodatin.koe,
    vaihtoehdot("koe", "All exams",
      enkkuKokeet().map((k) => ({
        nimi: enkkuKokeenNimi(k.koe), arvo: k.koe, osuu: (t) => t.koe === k.koe }))),
    (arvo) => { enkkuSuodatin.koe = arvo; piirra(); }));
  lisaa(juuri, suodattimet);

  /* Varatuista kerrotaan ääneen. Jos ne vain puuttuisivat, pankki
     näyttäisi vajaalta eikä syytä näkisi mistään. */
  const varatut = englanninKoetehtavat()
    .map((t) => ({ t, v: enkkuVaraus(t.koe, t.osa) }))
    .filter((x) => x.v);
  if (varatut.length) {
    const mock = varatut.filter((x) => x.v.syy === "mock").length;
    const kurssi = varatut.filter((x) => x.v.syy === "kurssi");
    const rivi = el("div", "yo-varatutrivi");
    const osat = [];
    if (mock) osat.push(`${mock} saved for mock exams`);
    if (kurssi.length) {
      /* Lähin palautuspäivä kertoo, milloin ensimmäinen erä vapautuu. */
      const seuraava = kurssi.map((x) => x.v.pvm).filter(Boolean)
        .sort((a, b) => a - b)[0];
      osat.push(`${kurssi.length} done on the course`
        + (seuraava ? ` (first batch opens ${seuraava.toLocaleDateString("fi-FI")})` : ""));
    }
    lisaa(rivi, el("span", "yo-pieni yo-haalea",
      `${varatut.length} tasks are hidden: ${osat.join(", ")}.`));
    lisaa(juuri, rivi);
  }

  if (!osuvat.length) {
    const tyhja = el("div", "yo-kortti");
    lisaa(tyhja, el("p", "yo-haalea", "No tasks match this filter."));
    lisaa(juuri, tyhja);
    return juuri;
  }

  const lista = el("ul", "yo-lista");
  for (const t of osuvat) {
    const kohta = el("li");
    const rivi = el("button", "yo-rivi");
    rivi.type = "button";
    lisaa(rivi, enkkuOsatunnus(t.osa));

    const paa = el("div", "yo-rivi-paa");
    lisaa(paa, el("span", "yo-rivi-otsikko", t.otsikko));
    lisaa(paa, el("span", "yo-haalea yo-pieni",
      `${enkkuKokeenNimi(t.koe)} · task ${t.numero}`));
    lisaa(rivi, paa);

    const meta = el("div", "yo-rivi-meta");
    if (t.aanitteita) lisaa(meta, yoSiru(`${t.aanitteita} audio`));
    if (t.esseita) lisaa(meta, yoSiru(`${t.esseita} essay`, "lime"));
    else if (t.kysymyksia) lisaa(meta, yoSiru(`${t.kysymyksia} questions`));
    const paras = enkkuParas(t.id);
    lisaa(meta, yoSiru(paras ? `${paras.pisteet}/${t.pisteet} pts` : `${t.pisteet} pts`));
    lisaa(meta, enkkuTilamerkki(t));
    lisaa(rivi, meta);

    rivi.addEventListener("click", () => enkkuAvaa(t));
    lisaa(kohta, rivi);
    lisaa(lista, kohta);
  }
  lisaa(juuri, lista);
  return juuri;
}

/* Avaaminen hakee kokeen sisällön. Lataus on näkyvä tila eikä tyhjä ruutu,
   koska tiedosto on satoja kilotavuja ja tulee verkosta. */
function enkkuAvaa(t) {
  enkkuAvoin = t.id;
  /* Kello käyntiin: tallennettu yritys jätti sen tauolle, ja ilman tätä
     tauko periytyisi seuraavaan tehtävään. Matematiikassa sama tehdään
     tehtävää avattaessa. */
  yoTauolla = false;
  enkkuVastaukset = {};
  enkkuTarkistus = null;
  enkkuLatausVirhe = "";
  enkkuAvoinKoe = koeValimuisti.get(t.koe) || null;
  piirra();
  window.scrollTo(0, 0);
  if (enkkuAvoinKoe) return;
  lataaKoe(t.koe).then((koe) => {
    if (enkkuAvoin !== t.id) return;
    enkkuAvoinKoe = koe;
    piirra();
  }).catch((virhe) => {
    if (enkkuAvoin !== t.id) return;
    enkkuLatausVirhe = virhe.message;
    piirra();
  });
}

/* ==========================================================================
   Äänite

   Kokeessa kuuntelukertoja on rajattu, ja rajoitus on osa tehtävää: jos
   nauhan saa soittaa kymmenesti, tehtävä on eri tehtävä. Raja on siksi
   voimassa myös harjoitellessa, mutta sen saa nollata erikseen – tämä on
   harjoittelua, ei koe.
   ========================================================================== */
function enkkuAanitteenAvain(src) { return src; }

function enkkuSoitin(solmu) {
  const src = solmu.dataset.src;
  if (!src) return;
  const kertoja = Number(solmu.dataset.times || 0);
  const otsikko = solmu.querySelector(".lm-audio__title")?.textContent?.trim() || "Audio";
  const avain = enkkuAanitteenAvain(src);

  solmu.textContent = "";
  solmu.classList.add("enkku-soitin");

  const aani = document.createElement("audio");
  aani.src = src;
  aani.preload = "none";

  const rivi = el("div", "enkku-soitin-rivi");
  const nappi = el("button", "enkku-soitin-nappi");
  nappi.type = "button";
  const merkki = ikoni('<polygon points="6,4 19,12 6,20"/>', 18);
  lisaa(nappi, merkki);
  lisaa(rivi, nappi);

  const tiedot = el("div", "kasvaa");
  lisaa(tiedot, el("div", "enkku-soitin-otsikko", otsikko));
  const tila = el("div", "yo-pieni yo-haalea");
  lisaa(tiedot, tila);
  lisaa(rivi, tiedot);

  const palkki = el("div", "enkku-soitin-palkki");
  const tayte = el("i");
  lisaa(palkki, tayte);

  /* Nollaus on oma nappinsa eikä rajan ohitus vahingossa: sen painaminen on
     tietoinen päätös poiketa koetilanteesta. */
  const nollaa = el("button", "yo-nappi", "Reset play count");
  nollaa.type = "button";
  nollaa.dataset.laji = "vaalea";
  nollaa.hidden = true;
  nollaa.addEventListener("click", () => {
    enkkuKuuntelut.set(avain, 0);
    paivita();
  });

  const kaytetty = () => enkkuKuuntelut.get(avain) || 0;
  const loppu = () => kertoja > 0 && kaytetty() >= kertoja;

  function paivita() {
    if (!kertoja) {
      tila.textContent = "No limit on listening";
    } else {
      const jaljella = Math.max(0, kertoja - kaytetty());
      tila.textContent = jaljella
        ? `Listens left: ${jaljella}/${kertoja}`
        : `No listens left (${kertoja} used)`;
    }
    nappi.disabled = loppu() && aani.paused;
    nollaa.hidden = !loppu();
  }

  nappi.addEventListener("click", () => {
    if (aani.paused) {
      if (loppu()) return;
      /* Kerta lasketaan soiton alkaessa eikä sen loputtua: kokeessakin
         kerta kuluu, vaikka nauhan keskeyttäisi. */
      if (aani.currentTime === 0 || aani.ended) {
        enkkuKuuntelut.set(avain, kaytetty() + 1);
      }
      aani.play().catch(() => {
        tila.textContent = "Could not play the audio. It is fetched from Yle\u2019s server.";
      });
    } else {
      aani.pause();
    }
    paivita();
  });

  aani.addEventListener("play", () => {
    merkki.innerHTML = '<rect x="7" y="5" width="3.5" height="14" rx="1"/>'
                     + '<rect x="13.5" y="5" width="3.5" height="14" rx="1"/>';
    paivita();
  });
  const seis = () => {
    merkki.innerHTML = '<polygon points="6,4 19,12 6,20"/>';
    paivita();
  };
  aani.addEventListener("pause", seis);
  aani.addEventListener("ended", () => { aani.currentTime = 0; seis(); });
  aani.addEventListener("timeupdate", () => {
    if (!aani.duration) return;
    tayte.style.width = `${(aani.currentTime / aani.duration) * 100}%`;
  });

  lisaa(solmu, rivi);
  lisaa(solmu, palkki);
  lisaa(solmu, nollaa);
  lisaa(solmu, aani);
  paivita();
}

/* ==========================================================================
   Vastauskentät

   Kysymys tietää itse, mitä siltä kysytään. Monivalinta ja pudotusvalikko
   kantavat pisteet vaihtoehdoissaan, lyhyt vastaus hyväksyttyjen listan, ja
   avoin kysymys ei kanna mitään – sen arvioi Claude tai lukija itse.
   ========================================================================== */
function enkkuVastauskentta(q) {
  if (q.kind === "choice")   return enkkuMonivalinta(q);
  if (q.kind === "dropdown") return enkkuPudotus(q);
  if (q.kind === "scored")   return enkkuLyhyt(q);
  return enkkuAvoinKentta(q);
}

function enkkuTulos(q) {
  return enkkuTarkistus ? enkkuTarkistus.kysymykset[q.num] : null;
}

function enkkuMonivalinta(q) {
  const lohko = el("div", "enkku-valinnat");
  const tulos = enkkuTulos(q);
  for (const v of q.options) {
    const label = el("label", "enkku-valinta");
    const nappi = el("input");
    nappi.type = "radio";
    nappi.name = `enkku-${q.num}`;
    nappi.value = v.id;
    nappi.checked = enkkuVastaukset[q.num] === v.id;
    nappi.disabled = Boolean(tulos);
    nappi.addEventListener("change", () => { enkkuVastaukset[q.num] = v.id; });
    lisaa(label, nappi);
    const teksti = el("span");
    teksti.innerHTML = v.html;
    lisaa(label, teksti);
    /* Tarkistuksen jälkeen oikea vaihtoehto näkyy aina, myös silloin kun se
       jäi valitsematta: muuten virheestä ei oppisi mitään. */
    if (tulos) {
      if (v.score > 0) label.dataset.tila = "oikein";
      else if (enkkuVastaukset[q.num] === v.id) label.dataset.tila = "vaarin";
    }
    lisaa(lohko, label);
  }
  return lohko;
}

function enkkuPudotus(q) {
  const tulos = enkkuTulos(q);
  const valitsin = el("select", "enkku-pudotus");
  valitsin.setAttribute("aria-label", `Question ${q.num}`);
  valitsin.disabled = Boolean(tulos);
  const tyhja = el("option", null, "– choose –");
  tyhja.value = "";
  lisaa(valitsin, tyhja);
  for (const v of q.options) {
    const kohta = el("option", null, (v.html || "").replace(/<[^>]*>/g, ""));
    kohta.value = v.id;
    if (enkkuVastaukset[q.num] === v.id) kohta.selected = true;
    lisaa(valitsin, kohta);
  }
  valitsin.addEventListener("change", () => { enkkuVastaukset[q.num] = valitsin.value; });
  if (tulos) valitsin.dataset.tila = tulos.oikein ? "oikein" : "vaarin";
  if (!tulos) return valitsin;

  const kuori = el("span", "enkku-inline");
  lisaa(kuori, valitsin);
  const oikea = q.options.find((v) => v.score > 0);
  if (oikea && !tulos.oikein) {
    lisaa(kuori, el("span", "enkku-oikea", (oikea.html || "").replace(/<[^>]*>/g, "")));
  }
  return kuori;
}

function enkkuLyhyt(q) {
  const tulos = enkkuTulos(q);
  const kuori = el("span", "enkku-inline");
  const kentta = el("input", "enkku-lyhyt");
  kentta.type = "text";
  kentta.setAttribute("aria-label", `Question ${q.num}`);
  if (q.hint) kentta.placeholder = q.hint;
  kentta.value = enkkuVastaukset[q.num] || "";
  kentta.disabled = Boolean(tulos);
  kentta.addEventListener("input", () => { enkkuVastaukset[q.num] = kentta.value; });
  if (tulos) kentta.dataset.tila = tulos.oikein ? "oikein" : "vaarin";
  lisaa(kuori, kentta);
  if (tulos && !tulos.oikein) {
    lisaa(kuori, el("span", "enkku-oikea",
      (q.accepted || []).filter((v) => v.score > 0).map((v) => v.text).join(" / ")));
  }
  return kuori;
}

/* Avoin kysymys: esseelle Abitin editori, muille tavallinen tekstikenttä.
   Esseessä muotoilu on osa vastausta, lyhyessä se ei ole. */
function enkkuAvoinKentta(q) {
  const lohko = el("div", "enkku-avoin");
  if (q.essay) {
    const kentta = vastauskentta(enkkuVastaukset[q.num] || "",
      "Write your answer here.");
    kentta.solmu.addEventListener("focusout", () => {
      enkkuVastaukset[q.num] = kentta.html();
    });
    enkkuEsseekentat.set(q.num, kentta);
    lisaa(lohko, kentta.solmu);
  } else {
    const kentta = el("textarea", "enkku-tekstikentta");
    kentta.rows = q.singleLine ? 2 : 4;
    kentta.value = enkkuVastaukset[q.num] || "";
    kentta.setAttribute("aria-label", `Question ${q.num}`);
    kentta.addEventListener("input", () => { enkkuVastaukset[q.num] = kentta.value; });
    lisaa(lohko, kentta);
  }
  lisaa(lohko, el("p", "yo-pieni yo-haalea",
    "Open answer: points come from Claude\u2019s assessment or your own."));
  return lohko;
}

/* ==========================================================================
   Konetarkistus

   983 kysymyksestä 814 kantaa oikean vastauksen mukanaan: monivalinnat ja
   pudotusvalikot vaihtoehtojensa pisteissä, lyhyet vastaukset hyväksyttyjen
   listassa. Ne tarkistetaan heti eikä niistä tarvitse kysyä keneltäkään.
   ========================================================================== */

/* Lyhyen vastauksen vertailu on armollinen muodolle mutta ei sisällölle:
   isot kirjaimet, välimerkit ja ylimääräiset välilyönnit eivät ole se asia,
   jota kysymys mittaa. */
function enkkuNormaali(teksti) {
  return (teksti || "")
    .toLowerCase()
    .replace(/[’´`]/g, "'")
    .replace(/[.,!?;:"]/g, "")
    .replace(/\s+/g, " ")
    .trim();
}

function enkkuKoneellinen(q) {
  return q.kind === "choice" || q.kind === "dropdown" || q.kind === "scored";
}

function enkkuPisteytaKysymys(q, vastaus) {
  if (q.kind === "choice" || q.kind === "dropdown") {
    const valittu = (q.options || []).find((v) => v.id === vastaus);
    return valittu ? valittu.score : 0;
  }
  if (q.kind === "scored") {
    const annettu = enkkuNormaali(vastaus);
    if (!annettu) return 0;
    let paras = 0;
    for (const v of q.accepted || []) {
      if (enkkuNormaali(v.text) === annettu) paras = Math.max(paras, v.score);
    }
    return paras;
  }
  return 0;
}

/* Avointen maksimi ei ole niiden kysymysten pisteiden summa vaan se, mitä
   tehtävän katosta jää koneellisten jälkeen. Kirjoitustehtävässä on neljä
   vaihtoehtoista aihetta à 99 p., mutta kirjoitetaan yksi: summa olisi 396
   ja koko kokeen maksimi 299. maxPoints on se, mitä tehtävästä voi saada. */
function enkkuAvointenMaksimi(tehtava) {
  const koneellistenKatto = (tehtava.order || [])
    .map((n) => tehtava.questions[n])
    .filter((q) => q && enkkuKoneellinen(q))
    .reduce((summa, q) => summa + q.points, 0);
  return Math.max(0, (tehtava.maxPoints || 0) - koneellistenKatto);
}

function enkkuTarkista(tehtava) {
  const kysymykset = {};
  let koneelliset = 0;
  for (const num of tehtava.order) {
    const q = tehtava.questions[num];
    if (!q || !enkkuKoneellinen(q)) continue;
    const pisteet = enkkuPisteytaKysymys(q, enkkuVastaukset[num]);
    kysymykset[num] = { pisteet, oikein: pisteet >= q.points && q.points > 0 };
    koneelliset += pisteet;
  }
  enkkuTarkistus = { kysymykset, koneelliset, avoimet: enkkuAvointenMaksimi(tehtava) };
}

/* ==========================================================================
   Yksittäinen tehtävä
   ========================================================================== */
function enkkuTehtavanSivu(t) {
  const juuri = el("div", "yo-sivu");

  const paa = el("div", "yo-paa");
  const vasen = el("div");
  lisaa(vasen, el("span", "yo-silmakulma",
    `${enkkuKokeenNimi(t.koe)} · task ${t.numero}`));
  lisaa(vasen, el("h1", null, t.otsikko));
  const meta = el("div", "yo-rivi-meta");
  lisaa(meta, enkkuOsatunnus(t.osa));
  lisaa(meta, yoSiru(`${t.pisteet} pts`));
  if (t.kysymyksia) lisaa(meta, yoSiru(`${t.kysymyksia} questions`));
  lisaa(meta, enkkuTilamerkki(t));
  lisaa(vasen, meta);
  lisaa(paa, vasen);
  lisaa(paa, yoAjanottoLohko(t.id));
  lisaa(juuri, paa);

  if (enkkuLatausVirhe) {
    const kortti = el("div", "yo-kortti");
    lisaa(kortti, el("h2", null, "Could not load the task"));
    lisaa(kortti, el("p", "yo-haalea", enkkuLatausVirhe));
    lisaa(juuri, kortti);
    return juuri;
  }
  if (!enkkuAvoinKoe) {
    const kortti = el("div", "yo-kortti");
    lisaa(kortti, el("p", "yo-haalea", "Loading the task…"));
    lisaa(juuri, kortti);
    return juuri;
  }

  const tehtava = enkkuAvoinKoe.tasks.find((x) => x.id === t.id);
  if (!tehtava) {
    const kortti = el("div", "yo-kortti");
    lisaa(kortti, el("p", "yo-haalea", `Task ${t.id} is not in the exam file.`));
    lisaa(juuri, kortti);
    return juuri;
  }

  const ruudukko = el("div", "yo-ratkaisu");

  const anto = el("div", "yo-kortti yo-anto");
  lisaa(anto, enkkuSisalto(tehtava));
  lisaa(ruudukko, anto);

  const sivu = el("div", "yo-sivusarake");
  lisaa(sivu, enkkuTarkistuslohko(t, tehtava));
  const litteroinnit = enkkuLitterointilohko(tehtava);
  if (litteroinnit) lisaa(sivu, litteroinnit);
  const avoimet = enkkuAvoimetLohko(t, tehtava);
  if (avoimet) lisaa(sivu, avoimet);
  lisaa(sivu, enkkuLahdelohko(t));
  const historia = enkkuHistorialohko(t);
  if (historia) lisaa(sivu, historia);
  lisaa(ruudukko, sivu);

  lisaa(juuri, ruudukko);
  return juuri;
}

/* Tehtävänanto on valmista HTML:ää omasta aineistosta. Vastauspaikat ja
   äänitteet ovat siinä tyhjinä paikanpitäjinä, jotka täytetään tässä. */
function enkkuSisalto(tehtava) {
  const lohko = el("div", "yo-teksti enkku-teksti");
  lohko.innerHTML = tehtava.html;

  for (const solmu of lohko.querySelectorAll(".lm-audio")) enkkuSoitin(solmu);

  for (const solmu of lohko.querySelectorAll(".lm-answer")) {
    const num = solmu.dataset.q;
    const q = tehtava.questions[num];
    if (!q) continue;
    solmu.textContent = "";
    lisaa(solmu, enkkuVastauskentta(q));
    const tulos = enkkuTulos(q);
    if (tulos) {
      const merkki = el("span", "enkku-pisteet",
        `${tulos.pisteet}/${q.points} pts`);
      merkki.dataset.tila = tulos.oikein ? "oikein" : "vaarin";
      lisaa(solmu, merkki);
    }
  }

  /* Aineistotekstit ovat tehtävän osa, mutta ne vievät paljon tilaa, joten
     ne avautuvat erikseen silloin kun niitä luetaan. */
  for (const materiaali of tehtava.materials || []) {
    const avattava = el("details", "yo-avattava enkku-aineisto");
    avattava.open = true;
    lisaa(avattava, el("summary", null, materiaali.title || materiaali.label || "Source text"));
    const sisus = el("div", "yo-teksti");
    sisus.innerHTML = materiaali.html;
    lisaa(avattava, sisus);
    lisaa(lohko, avattava);
  }
  return lohko;
}

function enkkuLitterointilohko(tehtava) {
  if (!(tehtava.transcripts || []).length) return null;
  const lohko = el("div", "yo-kortti");
  lisaa(lohko, el("span", "yo-silmakulma", "Transcripts"));
  lisaa(lohko, el("p", "yo-pieni yo-haalea",
    "Open only after listening: the text gives away the answers."));
  for (const litterointi of tehtava.transcripts) {
    const avattava = el("details", "yo-avattava");
    lisaa(avattava, el("summary", "yo-pieni", litterointi.title || "Transcript"));
    const sisus = el("div", "yo-teksti");
    sisus.innerHTML = litterointi.html;
    lisaa(avattava, sisus);
    lisaa(lohko, avattava);
  }
  return lohko;
}

function enkkuLahdelohko(t) {
  const koe = enkkuKokeet().find((k) => k.koe === t.koe);
  const lohko = el("div", "yo-kortti");
  lisaa(lohko, el("span", "yo-silmakulma", "Sources"));
  const linkit = el("div", "yo-linkit");
  const lisaaLinkki = (teksti, url) => {
    if (!url) return;
    const a = el("a", "yo-nappi", teksti);
    a.dataset.laji = "vaalea";
    a.href = url; a.target = "_blank"; a.rel = "noopener";
    lisaa(linkit, a);
  };
  lisaaLinkki("Exam on Abitreenit ↗", koe?.lahteet?.yle);
  lisaaLinkki("Marking guidelines ↗", koe?.lahteet?.hvp);
  lisaa(lohko, linkit);
  return lohko;
}

/* ==========================================================================
   Tarkistus ja yritys
   ========================================================================== */
function enkkuTarkistuslohko(t, tehtava) {
  const lohko = el("div", "yo-kortti");
  lisaa(lohko, el("span", "yo-silmakulma", "Checking"));

  const koneellisia = tehtava.order
    .filter((n) => tehtava.questions[n] && enkkuKoneellinen(tehtava.questions[n])).length;
  const avoimia = tehtava.order.length - koneellisia;

  if (!enkkuTarkistus) {
    lisaa(lohko, el("p", "yo-pieni yo-haalea",
      koneellisia && avoimia
        ? `${koneellisia} questions check instantly, ${avoimia} need assessment.`
        : koneellisia
          ? `${koneellisia} questions check instantly.`
          : "This task has only open questions."));
    if (koneellisia) {
      const nappi = el("button", "yo-nappi", "Check answers");
      nappi.type = "button";
      nappi.dataset.laji = "tumma";
      nappi.addEventListener("click", () => {
        enkkuKeraaEsseet();
        enkkuTarkista(tehtava);
        piirra();
      });
      lisaa(lohko, lisaa(el("div", "yo-linkit"), nappi));
      return lohko;
    }
    enkkuTarkista(tehtava);
  }

  const { koneelliset, avoimet } = enkkuTarkistus;
  const koneenMaksimi = t.pisteet - avoimet;
  if (koneenMaksimi > 0) {
    lisaa(lohko, el("p", "enkku-summa",
      `${koneelliset}/${koneenMaksimi} pts from auto-checked questions`));
    lisaa(lohko, enkkuPalkki(koneelliset, koneenMaksimi));
  }
  if (avoimet > 0) {
    lisaa(lohko, el("p", "yo-pieni yo-haalea",
      `Open questions are worth ${avoimet} pts. Assess them below.`));
  }
  return lohko;
}

function enkkuPalkki(arvo, maksimi) {
  const palkki = el("div", "enkku-palkki");
  const tayte = el("i");
  tayte.style.width = `${maksimi ? (arvo / maksimi) * 100 : 0}%`;
  lisaa(palkki, tayte);
  return palkki;
}

/* Editori ei kerro muutoksistaan joka näppäimellä, joten esseiden sisältö
   kysytään kentiltä erikseen ennen jokaista tarkistusta ja tallennusta. */
function enkkuKeraaEsseet() {
  for (const [num, kentta] of enkkuEsseekentat) {
    enkkuVastaukset[num] = kentta.html();
  }
}

/* ==========================================================================
   Avoimet kysymykset

   Promptin muoto on laudista: VIRHE-rivit kertyvät virhelokiin ja
   ILMAUS-rivit sanastoon, joten arvio ei jää yhteen lukuun.
   ========================================================================== */
function enkkuPrompti(t, tehtava) {
  const avoimet = tehtava.order
    .map((n) => tehtava.questions[n])
    .filter((q) => q && !enkkuKoneellinen(q));
  if (!avoimet.length) return "";

  const osa = ENKKU_OSAT[t.osa]?.nimi || t.osa;
  const kysymykset = avoimet.map((q) => {
    const vastaus = (enkkuVastaukset[q.num] || "").trim();
    return `<kysymys numero="${q.num}" pisteet="${q.points}">\n`
      + `${yoTekstiksi(q.titleHtml || "")}\n`
      + `<vastaus>\n${vastaus ? yoTekstiksi(vastaus) : "(tyhjä vastaus)"}\n</vastaus>\n`
      + `</kysymys>`;
  }).join("\n\n");

  const maksimi = avoimet.reduce((s, q) => s + q.points, 0);
  return `Toimi ylioppilastutkintolautakunnan englannin sensorina. Arvioi alla olevat vastaukset tiukasti YTL:n arvostelun mukaan.

Tehtävä ${t.numero}: ${t.otsikko}, englanti pitkä, ${enkkuKokeenNimi(t.koe)}, ${osa}.

<tehtavananto>
${yoTekstiksi(tehtava.html).slice(0, 4000)}
</tehtavananto>

${kysymykset}

Ohjeet:
1. Arvioi jokainen kysymys erikseen: vastaako se kysyttyyn, onko sisältö oikein, ja onko kieli ymmärrettävää. Kuuntelussa ja luetun ymmärtämisessä kieliasu ei vaikuta pisteisiin, kirjoittamisessa vaikuttaa.
2. Kirjoita jokaisesta selvästä kielivirheestä oma rivinsä muodossa:
   VIRHE: <virheellinen ilmaus> → <korjattu> (<mikä sääntö>)
3. Kirjoita jokaisesta ilmauksesta, joka olisi nostanut vastausta, oma rivinsä muodossa:
   ILMAUS: <englanniksi> = <suomeksi>
4. Anna kysymyskohtaiset pisteet muodossa: PISTEET 1.1: x/y
5. Anna lopuksi yhteispisteet omalla rivillään muodossa: PISTEET: x/${maksimi}
6. Kerro yhdellä lauseella, mikä yksittäinen muutos olisi nostanut pisteitä eniten.`;
}

function enkkuAvoimetLohko(t, tehtava) {
  const avoimet = tehtava.order
    .map((n) => tehtava.questions[n])
    .filter((q) => q && !enkkuKoneellinen(q));
  if (!avoimet.length && !enkkuTarkistus) return null;

  const lohko = el("div", "yo-kortti");
  lisaa(lohko, el("span", "yo-silmakulma",
    avoimet.length ? "Open questions" : "Attempt"));

  const avoinPisteet = new Map();
  if (avoimet.length) {
    const kopioi = el("button", "yo-nappi", "Copy Claude prompt");
    kopioi.type = "button";
    kopioi.dataset.laji = "tumma";
    kopioi.addEventListener("click", async () => {
      enkkuKeraaEsseet();
      const teksti = enkkuPrompti(t, tehtava);
      try {
        await navigator.clipboard.writeText(teksti);
        kopioi.textContent = "Copied ✓";
      } catch {
        kopioi.textContent = "Copy the text below";
        const varalla = yoTekstikentta(8, "", teksti);
        varalla.readOnly = true;
        lisaa(lohko, varalla);
        varalla.select();
      }
      setTimeout(() => { kopioi.textContent = "Copy Claude prompt"; }, 2500);
    });
    const claude = el("a", "yo-nappi", "Open Claude.ai ↗");
    claude.dataset.laji = "vaalea";
    claude.href = "https://claude.ai/new";
    claude.target = "_blank"; claude.rel = "noopener";
    lisaa(lohko, lisaa(el("div", "yo-linkit"), kopioi, claude));

    /* Kun avoimia on yksi, sen katto on koko avointen osuus: niin
       kirjoitustehtävän valittu aihe saa oikeat 99 pistettä eikä neljäsosaa.
       Useammalla avoimella kysymyksellä kunkin oma pistemäärä pätee. */
    const yksiAvoin = avoimet.length === 1;
    for (const q of avoimet) {
      const katto = yksiAvoin ? enkkuTarkistus.avoimet : q.points;
      const kentta = el("input");
      kentta.type = "number";
      kentta.min = "0"; kentta.max = String(katto); kentta.step = "1";
      kentta.className = "yo-pisteluku";
      kentta.dataset.katto = String(katto);
      avoinPisteet.set(q.num, kentta);
      lisaa(lohko, yoKentta(`Question ${q.num} (0–${katto})`, kentta));
    }
  }

  const clauden = yoTekstikentta(3,
    'Paste Claude\u2019s whole reply here. Points are read from lines "PISTEET 1.1: x/y".');
  clauden.setAttribute("aria-label", "Claude\u2019s reply");
  const viesti = el("span", "yo-pieni yo-viesti");
  clauden.addEventListener("input", () => {
    if (!clauden.value.trim()) { viesti.textContent = ""; return; }
    let loydetty = 0;
    for (const [num, kentta] of avoinPisteet) {
      const pisteet = enkkuLuePisteet(clauden.value, num);
      if (pisteet === null) continue;
      kentta.value = String(Math.max(0, Math.min(Number(kentta.dataset.katto), pisteet)));
      loydetty++;
    }
    if (loydetty) {
      viesti.textContent = `Read points for ${loydetty} questions.`;
      viesti.dataset.savy = "ok";
    } else {
      viesti.textContent = 'No "PISTEET 1.1: x/y" lines found. Enter the points yourself.';
      viesti.dataset.savy = "varo";
    }
  });
  if (avoimet.length) {
    lisaa(lohko, yoKentta("Claude\u2019s reply (optional)", clauden, viesti));
  }

  const virhe = el("p", "yo-pieni yo-viesti");
  virhe.dataset.savy = "varo";
  lisaa(lohko, virhe);

  const tallennaNappi = el("button", "yo-nappi", "Save attempt");
  tallennaNappi.type = "button";
  tallennaNappi.dataset.laji = "tumma";
  tallennaNappi.addEventListener("click", () => {
    enkkuKeraaEsseet();
    if (!enkkuTarkistus) enkkuTarkista(tehtava);
    let avoimetPisteet = 0;
    for (const [num, kentta] of avoinPisteet) {
      if (kentta.value === "") {
        virhe.textContent = `Question ${num} has no points yet.`;
        return;
      }
      avoimetPisteet += Math.max(0,
        Math.min(Number(kentta.dataset.katto), Math.round(Number(kentta.value))));
    }
    const yhteensa = enkkuTarkistus.koneelliset + avoimetPisteet;

    edistyminen.yoYritykset = edistyminen.yoYritykset || [];
    edistyminen.yoYritykset.push({
      tehtava: t.id,
      aika: Date.now(),
      pisteet: yhteensa,
      maksimi: t.pisteet,
      kesto: yoKaytettyAika(t.id),
      koneelliset: enkkuTarkistus.koneelliset,
      avoimet: avoimetPisteet,
      vastaukset: { ...enkkuVastaukset },
      clauden: clauden.value.trim(),
      arvioija: clauden.value.trim() ? "claude" : "itse",
      lahde: "pankki",
    });
    if (clauden.value.trim()) enkkuPoimiPalaute(t, clauden.value);
    if (edistyminen.yoAjat) delete edistyminen.yoAjat[t.id];
    yoTauolla = true;
    tallenna();
    enkkuAvoin = null;
    enkkuVastaukset = {};
    enkkuTarkistus = null;
    enkkuEsseekentat.clear();
    piirra();
    window.scrollTo(0, 0);
  });
  lisaa(lohko, lisaa(el("div", "yo-linkit"), tallennaNappi));
  return lohko;
}

/* Kysymyskohtainen pisterivi. Numero on muotoa 1.1, joten piste on
   suojattava – muuten se osuisi mihin tahansa merkkiin. */
function enkkuLuePisteet(teksti, numero) {
  const suojattu = numero.replace(/[.*+?^${}()|[\]\\]/g, "\\$&");
  const osumat = [...teksti.matchAll(
    new RegExp(`PISTEET\\s*${suojattu}\\s*[:：]\\s*\\**\\s*(\\d+(?:[.,]\\d+)?)`, "gi"))];
  const viimeinen = osumat.at(-1);
  if (!viimeinen) return null;
  const luku = Number(viimeinen[1].replace(",", "."));
  return Number.isFinite(luku) ? Math.round(luku) : null;
}

function enkkuHistorialohko(t) {
  const yritykset = (edistyminen.yoYritykset || [])
    .filter((y) => y.tehtava === t.id).slice().reverse();
  if (!yritykset.length) return null;

  const lohko = el("div", "yo-kortti");
  lisaa(lohko, el("span", "yo-silmakulma", `Earlier attempts (${yritykset.length})`));
  for (const y of yritykset) {
    const rivi = el("details", "yo-avattava");
    const otsikko = el("summary");
    lisaa(otsikko, el("span", "yo-pisteluku-teksti", `${y.pisteet}/${y.maksimi}`));
    lisaa(otsikko, el("span", "yo-haalea yo-pieni",
      ` ${new Date(y.aika).toLocaleDateString("en-GB")} · `
      + (y.arvioija === "claude" ? "Claude" : "self-assessed")));
    lisaa(rivi, otsikko);
    if (typeof y.koneelliset === "number") {
      lisaa(rivi, el("p", "yo-pieni yo-haalea",
        `Auto-checked ${y.koneelliset} pts · open ${y.avoimet || 0} pts`));
    }
    if (y.clauden) {
      const claude = el("details", "yo-avattava");
      lisaa(claude, el("summary", "yo-pieni", "Claude\u2019s assessment"));
      lisaa(claude, el("pre", "yo-esimuotoiltu", y.clauden));
      lisaa(rivi, claude);
    }
    lisaa(lohko, rivi);
  }
  return lohko;
}

/* ==========================================================================
   Palautteen poiminta

   Clauden arvio on pitkä teksti, ja ilman poimintaa se jäisi yhdeksi
   luvuksi historiaan. VIRHE-rivit menevät virhelokiin, jossa ne näkyvät
   tilannesivulla, ja ILMAUS-rivit sanastokoriin, josta ne kategorisoidaan
   myöhemmin varsinaiseen sanastoon.
   ========================================================================== */
function enkkuPoimiPalaute(t, teksti) {
  const mista = `${enkkuKokeenNimi(t.koe)} · task ${t.numero}`;

  for (const rivi of teksti.matchAll(/^\s*VIRHE\s*[:：]\s*(.+)$/gim)) {
    const sisalto = rivi[1].trim();
    if (!sisalto) continue;
    /* Nuolen molemmat puolet talteen erikseen: virheloki näyttää mitä
       kirjoitettiin ja mikä olisi ollut oikein, kuten harjoituksissakin. */
    const jako = sisalto.split(/\s*(?:→|->|=>)\s*/);
    edistyminen.virheloki.unshift({
      aika: Date.now(),
      kortti: `yo:${t.id}:${Date.now()}:${Math.random().toString(36).slice(2, 7)}`,
      sana: (jako[0] || sisalto).slice(0, 80),
      suunta: "yo",
      kirjoitettu: (jako[0] || "").trim().slice(0, 80),
      oikea: (jako[1] || sisalto).trim().slice(0, 120),
      mista,
    });
  }
  edistyminen.virheloki = edistyminen.virheloki.slice(0, 200);

  for (const rivi of teksti.matchAll(/^\s*ILMAUS\s*[:：]\s*(.+)$/gim)) {
    const sisalto = rivi[1].trim();
    if (!sisalto) continue;
    const jako = sisalto.split(/\s*=\s*/);
    const sana = (jako[0] || "").trim();
    if (!sana) continue;
    /* Sama ilmaus ei kerry koriin kahdesti, vaikka se nousisi useasta
       arviosta: korissa on tarkoitus olla työlista, ei loki. */
    if (omatSanat().some((s) => s.sana.toLowerCase() === sana.toLowerCase())) continue;
    omatSanat().push({
      sana,
      konteksti: (jako[1] || "").trim(),
      mista: `${aine.nimi} · ${mista}`,
      aika: Date.now(),
    });
  }
}

/* Tehtävästä poistuminen tyhjentää vastaukset: kesken jäänyt vastaus ei ole
   luonnos vaan yritys, jota ei viety loppuun. Käytetty aika jää talteen. */
function enkkuSulje() {
  enkkuAvoin = null;
  enkkuAvoinKoe = null;
  enkkuVastaukset = {};
  enkkuTarkistus = null;
  enkkuEsseekentat.clear();
}

/* ==========================================================================
   Overview

   Sama näkymä kuin matematiikassa, mutta kurssien tilalla kokeen osat:
   englannissa ei ole kursseja, vaan kuuntelu, luetun ymmärtäminen, sanasto
   ja kirjoittaminen. Ne ovat se jako, jolla heikkous kannattaa löytää,
   koska koe pisteyttää ne erikseen.
   ========================================================================== */
/* Tavoitearvosanan pisteraja. YTL asettaa rajat kokeen jälkeen normaali-
   jakaumasta, joten tarkkaa lukua ei ole etukäteen olemassa – tämä on arvio
   viime vuosien rajoista, ja se sanotaan ääneen. Oman luvun voi asettaa
   yksityisen datarepon oma.json-tiedostossa:
   { "englanti": { "tavoite": "E", "tavoiteraja": 250 } } */
const ENKKU_TAVOITE_OLETUS = { tavoite: "L", raja: 276 };

function enkkuTavoite() {
  const omat = (typeof omaTieto === "function" && omaTieto("englanti")) || {};
  const raja = Number(omat.tavoiteraja);
  return {
    tavoite: typeof omat.tavoite === "string" && omat.tavoite
      ? omat.tavoite : ENKKU_TAVOITE_OLETUS.tavoite,
    raja: Number.isFinite(raja) && raja > 0 ? raja : ENKKU_TAVOITE_OLETUS.raja,
    omaRaja: Number.isFinite(raja) && raja > 0,
  };
}

const ENKKU_KOEPAIVA = new Date(2027, 2, 22);
const ENKKU_KIRJOITUSTEN_ALKU = new Date(2027, 2, 16);

/* Kokeen maksimi luetaan aineistosta eikä kirjoiteta tähän: se on 299,
   mutta luku kuuluu aineistoon eikä koodiin. */
function enkkuKokeenMaksimi() {
  const kokeet = enkkuKokeet();
  return kokeet.length ? kokeet[kokeet.length - 1].pisteet : 0;
}

function enkkuYrityksetUusinEnsin() {
  return (edistyminen.yoYritykset || []).slice().sort((a, b) => b.aika - a.aika);
}

const enkkuOsuus = (y) => (y.maksimi ? y.pisteet / y.maksimi : 0);

function enkkuOsatilanne() {
  const osat = new Map();
  for (const t of enkkuKaikkiTehtavat()) {
    if (!osat.has(t.osa)) osat.set(t.osa, { osa: t.osa, kaikki: [], tehdyt: [] });
    osat.get(t.osa).kaikki.push(t);
  }
  for (const tila of osat.values()) {
    tila.hallussa = 0;
    tila.viimeksi = null;
    tila.pisteet = 0;
    tila.maksimi = 0;
    for (const t of tila.kaikki) {
      const paras = enkkuParas(t.id);
      if (!paras) continue;
      tila.tehdyt.push(enkkuOsuus(paras));
      tila.pisteet += paras.pisteet || 0;
      tila.maksimi += paras.maksimi || 0;
      if (enkkuOsuus(paras) >= ENKKU_HALLUSSA) tila.hallussa++;
      if (!tila.viimeksi || paras.aika > tila.viimeksi) tila.viimeksi = paras.aika;
    }
    /* Onnistumisprosentti lasketaan pisteistä, ei tehtävien keskiarvona.
       Kokeessa kuuden pisteen tehtava ei paina yhtä paljon kuin
       kahdeksantoista pisteen, joten tehtävien keskiarvo antaisi
       ennusteelle väärän pohjan: puolikas pienessä tehtävässä painoi
       yhtä paljon kuin puolikas suurimmassa. */
    tila.keskiarvo = tila.maksimi ? tila.pisteet / tila.maksimi : null;
  }
  const jarjestys = Object.keys(ENKKU_OSAT);
  return [...osat.values()].sort(
    (a, b) => jarjestys.indexOf(a.osa) - jarjestys.indexOf(b.osa));
}

/* Heikoin osa on se, jossa on tehty tarpeeksi sanoakseen mitään ja
   keskiarvo on matalin. Yksi huono yritys ei tee osasta heikointa. */
function enkkuHeikoimmat(tilanne, montako = 2) {
  return tilanne.filter((o) => o.tehdyt.length >= 2)
    .sort((a, b) => a.keskiarvo - b.keskiarvo)
    .slice(0, montako);
}

/* Seuraava ehdotus: tekemätön tehtävä heikoimmasta osasta. Jos heikointa ei
   vielä tiedetä, pienin tehtävä – aloittaminen on tärkeämpää kuin
   optimointi. Englannissa ei ole vaikeustasoa, joten pisteet kertovat
   koon. */
function enkkuSeuraavaEhdotus(tilanne) {
  const tekemattomat = enkkuKaikkiTehtavat().filter((t) => !enkkuParas(t.id));
  if (!tekemattomat.length) return null;
  const heikoin = enkkuHeikoimmat(tilanne, 1)[0];
  if (heikoin) {
    const osuvat = tekemattomat.filter((t) => t.osa === heikoin.osa);
    if (osuvat.length) {
      return { tehtava: osuvat.sort((a, b) => a.pisteet - b.pisteet)[0],
               syy: `weakest section: ${ENKKU_OSAT[heikoin.osa].nimi.toLowerCase()}` };
    }
  }
  return { tehtava: tekemattomat.sort((a, b) => a.pisteet - b.pisteet)[0], syy: null };
}

function enkkuKoontiSivu() {
  const juuri = el("div", "yo-sivu");
  if (!koeLuettelo) {
    /* Laskuri näkyy ilman koesisältöäkin: päivät kokeeseen eivät riipu
       siitä, onko tehtäväaineisto ladattu. */
    lisaa(juuri, enkkuLaskurilohko());
    const kortti = el("div", "yo-kortti");
    lisaa(kortti, el("p", "yo-haalea",
      koesisallonTila.tila === "lataa"
        ? "Loading exam content…"
        : "Task statistics appear once the exam content loads."));
    lisaa(juuri, kortti);
    if (koesisallonTila.tila !== "lataa") lataaKoeluettelo();
    return juuri;
  }

  const yritykset = enkkuYrityksetUusinEnsin();
  const tilanne = enkkuOsatilanne();
  const tehtavat = enkkuKaikkiTehtavat();

  const karki = el("div", "yo-karki");
  lisaa(karki, enkkuLaskurilohko());

  /* Seuraavaksi-kortti vie tehtäväsivulle, jota puhelimessa ei ole, joten
     sitä ei myöskään tarjota siellä. */
  const ehdotus = leveaRuutu.matches ? enkkuSeuraavaEhdotus(tilanne) : null;
  if (ehdotus) {
    const kortti = el("button", "yo-seuraava");
    kortti.type = "button";
    lisaa(kortti, el("span", "yo-silmakulma", "Up next"));
    const nimi = el("span", "yo-seuraava-nimi");
    lisaa(nimi, enkkuOsatunnus(ehdotus.tehtava.osa));
    lisaa(nimi, el("span", null, ehdotus.tehtava.otsikko));
    lisaa(kortti, nimi);
    lisaa(kortti, el("span", "yo-pieni yo-seuraava-tiedot",
      `${enkkuKokeenNimi(ehdotus.tehtava.koe)} · task ${ehdotus.tehtava.numero}`
      + (ehdotus.syy ? ` · ${ehdotus.syy}` : "")));
    kortti.addEventListener("click", () => {
      enkkuAvaa(ehdotus.tehtava);
      vaihdaValilehti("enkkutehtavat");
    });
    lisaa(karki, kortti);
  } else if (leveaRuutu.matches) {
    const tyhja = el("div", "yo-seuraava yo-seuraava-tyhja");
    lisaa(tyhja, el("span", null, "Every task has been done."));
    lisaa(karki, tyhja);
  }
  lisaa(juuri, karki);

  const luvut = el("div", "yo-luvut");
  const tanaan = yritykset.filter((y) => paivaAvain(y.aika) === paivaAvain(Date.now()));
  const hallussa = tehtavat.filter((t) => {
    const paras = enkkuParas(t.id);
    return paras && enkkuOsuus(paras) >= ENKKU_HALLUSSA;
  }).length;
  lisaa(luvut, yoLuku("Today", String(tanaan.length), "tasks"));
  const putki = yoPutki(yritykset);
  lisaa(luvut, yoLuku("Streak", String(putki), "days in a row",
    putki > 0 ? yoLiekki(putki) : null));
  lisaa(luvut, yoLuku("Mastered", `${hallussa}/${tehtavat.length}`,
    `at least ${Math.round(ENKKU_HALLUSSA * 100)} % of the points`));
  lisaa(luvut, yoLuku("Studied today", yoKesto(yoAikaTanaan()),
    null, null, avaaKalenteri));
  lisaa(juuri, luvut);

  const kello = muunKellonKortti();
  if (kello) lisaa(juuri, kello);

  lisaa(juuri, enkkuOsataulukko(tilanne));

  if (yritykset.length) {
    const loki = el("div", "yo-kortti");
    lisaa(loki, el("h2", "yo-kortin-otsikko", "Latest"));
    for (const y of yritykset.slice(0, 10)) {
      const rivi = el("button", "yo-lokirivi");
      rivi.type = "button";
      lisaa(rivi, el("span", "yo-pisteluku-teksti", `${y.pisteet}/${y.maksimi}`));
      const tehtava = tehtavat.find((t) => t.id === y.tehtava);
      lisaa(rivi, el("span", "yo-lokirivi-nimi", tehtava ? tehtava.otsikko : y.tehtava));
      lisaa(rivi, el("span", "yo-pieni yo-haalea",
        `${new Date(y.aika).toLocaleDateString("en-GB")} · `
        + (y.arvioija === "claude" ? "Claude" : "self-assessed")
        + (y.lahde === "koe" ? " · exam" : "")));
      if (tehtava && leveaRuutu.matches) {
        rivi.addEventListener("click", () => {
          enkkuAvaa(tehtava);
          vaihdaValilehti("enkkutehtavat");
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

function enkkuLaskurilohko() {
  const laskuri = el("div");
  lisaa(laskuri, el("span", "yo-silmakulma",
    `English, advanced · ${ENKKU_KOEPAIVA.toLocaleDateString("en-GB")}`));
  const otsikko = el("h1", "yo-laskuri");
  lisaa(otsikko, el("span", null, String(paiviaJaljella(ENKKU_KOEPAIVA))));
  lisaa(otsikko, el("span", "yo-haalea", " days to the English exam"));
  lisaa(laskuri, otsikko);
  /* Budjetti vaatii kokeen maksimipisteet, ja ne tulevat koeaineistosta.
     Ilman sitä rivillä luki "about 276/0 ... roughly 0 points to lose",
     mikä on pahempaa kuin ei riviä lainkaan – niin käy Safarissa, jossa
     tokenia ei ole. */
  const maksimi = enkkuKokeenMaksimi();
  if (maksimi > 0) {
    const { tavoite, raja, omaRaja } = enkkuTavoite();
    lisaa(laskuri, el("p", "enkku-budjetti",
      `${omaRaja ? "Your target" : `An ${tavoite} usually needs`} about ${raja}/${maksimi}.`
      + ` That leaves roughly ${Math.max(0, maksimi - raja)} points to lose.`));
  }
  lisaa(laskuri, el("p", "yo-pieni yo-haalea",
    `The exam period starts ${ENKKU_KIRJOITUSTEN_ALKU.toLocaleDateString("en-GB")}`
    + `, in ${paiviaJaljella(ENKKU_KIRJOITUSTEN_ALKU)} days.`));
  return laskuri;
}

/* ==========================================================================
   Tavoitebudjetti

   Osataulukko kertoo, montako pistettä kussakin osassa on jo menetetty, kun
   nykyinen taso skaalataan koko kokeeseen. Keskiarvo yksinään ei kerro
   mitään siitä, riittääkö se: 80 % kuulostaa hyvältä, mutta 80 % koko
   kokeesta on 60 pistettä hukassa, kun varaa on 23.

   Osa, jota ei ole kokeiltu, jätetään ennusteen ulkopuolelle. Nollan
   olettaminen tekisi luvusta pelottavan ja täyden pistemäärän
   olettaminen valheellisen.
   ========================================================================== */
function enkkuOsataulukko(tilanne) {
  const maksimi = enkkuKokeenMaksimi();
  const { tavoite, raja, omaRaja } = enkkuTavoite();
  const varaa = Math.max(0, maksimi - raja);

  const kortti = el("div", "yo-kortti");
  const ylarivi = el("div", "yo-otsake");
  lisaa(ylarivi, el("h2", "yo-kortin-otsikko",
    omaRaja ? "Target budget" : `${tavoite} budget`));
  const kokeiltu = tilanne.filter((o) => o.tehdyt.length);
  if (kokeiltu.length < tilanne.length) {
    lisaa(ylarivi, el("span", "yo-pieni yo-haalea",
      "Try every section to see a projected total."));
  }
  lisaa(kortti, ylarivi);
  lisaa(kortti, el("p", "yo-pieni yo-haalea",
    "Your best attempt in each section, scaled to a full exam. "
    + `You can afford to lose about ${varaa} points in total.`));

  const taulu = el("table", "yo-kurssitaulu enkku-budjettitaulu");
  const otsikot = el("tr");
  /* Viimeinen sarake on ennuste koko osasta, ei luettelo jo menetetyistä
     pisteistä. Otsikko sanoo sen, koska se luetaan ennen kortin selitettä. */
  for (const teksti of ["Section", "Exam points", "Mastered", "Your rate",
                        "Projected loss"]) {
    lisaa(otsikot, el("th", null, teksti));
  }
  lisaa(taulu, lisaa(el("thead"), otsikot));

  const runko = el("tbody");
  let menetetty = 0;
  for (const o of tilanne) {
    const osanPisteet = enkkuOsanPisteet(o.osa);
    const rivi = el("tr");
    if (!o.tehdyt.length) rivi.dataset.tyhja = "1";
    lisaa(rivi, lisaa(el("td"),
      el("strong", null, ENKKU_OSAT[o.osa].taulukko || ENKKU_OSAT[o.osa].nimi)));
    lisaa(rivi, el("td", null, String(osanPisteet)));

    const hallussasolu = el("td", "yo-hallussa");
    const palkki = el("div", "yo-palkki");
    const tayte = el("div", "yo-palkki-tayte");
    tayte.style.width = `${Math.round((o.hallussa / o.kaikki.length) * 100)}%`;
    lisaa(palkki, tayte);
    lisaa(hallussasolu, palkki);
    lisaa(hallussasolu, el("span", null, `${o.hallussa}/${o.kaikki.length}`));
    lisaa(rivi, hallussasolu);

    lisaa(rivi, el("td", null,
      o.keskiarvo === null ? "–" : `${Math.round(o.keskiarvo * 100)} %`));

    if (o.keskiarvo === null) {
      lisaa(rivi, el("td", null, "–"));
    } else {
      const hukassa = Math.round(osanPisteet * (1 - o.keskiarvo));
      menetetty += hukassa;
      const solu = el("td", "enkku-hukka", `${hukassa}`);
      /* Yksittäinen osa merkitään vasta kun se yksin syö koko varan:
         muuten jokainen rivi näyttäisi hälyttävältä. */
      if (hukassa > varaa) solu.dataset.tila = "yli";
      lisaa(rivi, solu);
    }

    /* Rivi vie tehtävälistaan rajattuna – vain siellä, missä se on. */
    if (leveaRuutu.matches) {
      rivi.dataset.avattava = "1";
      rivi.addEventListener("click", () => {
        enkkuSuodatin = { koe: "", osa: o.osa, tila: "" };
        vaihdaValilehti("enkkutehtavat");
      });
    }
    lisaa(runko, rivi);
  }

  const summa = el("tr", "enkku-summarivi");
  lisaa(summa, lisaa(el("td"), el("strong", null, "Total")));
  lisaa(summa, el("td", null, String(maksimi)));
  lisaa(summa, el("td", null, ""));
  lisaa(summa, el("td", null, ""));
  if (kokeiltu.length === tilanne.length && tilanne.length) {
    const solu = el("td", "enkku-hukka", String(menetetty));
    solu.dataset.tila = menetetty > varaa ? "yli" : "alle";
    lisaa(summa, solu);
  } else {
    lisaa(summa, el("td", null, "–"));
  }
  lisaa(runko, summa);
  lisaa(taulu, runko);
  /* Kehys vierittää taulukon tarvittaessa itse. Ilman sitä leveä taulukko
     vierittää koko sivua sivusuunnassa, ja kapealla ruudulla sisältö jää
     vasemmalle reunan taakse. */
  lisaa(kortti, lisaa(el("div", "yo-taulukehys"), taulu));

  if (kokeiltu.length === tilanne.length && tilanne.length) {
    const ennuste = maksimi - menetetty;
    lisaa(kortti, el("p", "enkku-ennuste",
      menetetty > varaa
        ? `At this level you would score about ${ennuste}/${maksimi}`
          + ` – ${menetetty - varaa} points short of ${tavoite}.`
        : `At this level you would score about ${ennuste}/${maksimi}`
          + `, which reaches ${tavoite}.`));
  }
  return kortti;
}

/* Osan pistemäärä luetaan aineistosta. Se vaihtelee kokeittain hieman,
   joten käytetään uusinta koetta – se on lähimpänä sitä, mikä omassa
   kokeessa on edessä. */
function enkkuOsanPisteet(osa) {
  const kokeet = enkkuKokeet();
  if (!kokeet.length) return 0;
  const osat = kokeet[kokeet.length - 1].osat || [];
  const tiedot = osat.find((o) => o.part === osa);
  return tiedot ? tiedot.maxScore : 0;
}
