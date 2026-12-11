"use strict";

/* ==========================================================================
   Ruotsin moduuli – sanat, kuusi harjoitustyyppiä ja ruotsin ääntäminen.

   Kaikki tässä tiedostossa tuntee sanan rakenteen: ruotsi, suomi, taivutus,
   suku, rektio. Moottori ei tunne mitään näistä. Vaatii moottori.js:n
   ladatuksi ensin.
   ========================================================================== */

/* ==========================================================================
   3. Sanasto ja korttien johtaminen
   ========================================================================== */
const SUUNNAT = { SVFI: "sv→fi", FISV: "fi→sv" };

let sanasto = null;
let kaikkiSanat = [];          // luettelojärjestyksessä
let sanatTunnuksella = new Map();
let kortit = [];
let kortitTunnuksella = new Map();
let kortitSanalla = new Map(); // sanan id -> [kortti, kortti]

function kortinTunnus(sana, suunta) { return sana.id + ":" + suunta; }

function keraaSanat(data) {
  const sanat = [];
  for (const luku of data.luvut) {
    for (const alaluku of luku.alaluvut) {
      for (const kohta of alaluku.sisalto) {
        if (kohta.tyyppi === "sana") {
          kohta._luku = luku.otsikko;
          kohta._alaluku = alaluku.otsikko;
          sanat.push(kohta);
        }
      }
    }
  }
  return sanat;
}

function rakennaSanastoUudelleen() {
  paivitaLukuAnkkurit();
  kaikkiSanat = keraaSanat(sanasto);
  sanatTunnuksella = new Map(kaikkiSanat.map((s) => [s.id, s]));
  kortitSanalla = new Map();
  kortit = teeKortit(kaikkiSanat);
  kortitTunnuksella = new Map(kortit.map((k) => [k.id, k]));
}

/* Kortiksi kelpaa sana, jolla on molemmat kielet eikä se toistu myöhemmästä
   luvusta. Kielioppiluvut eivät tuota kortteja lainkaan. */
function kelpaaKortiksi(sana) {
  return !sana.paallekkainen
    && sana.ruotsi && sana.suomi.length
    && !/^7 /.test(sana.kategoria || "");
}

function teeKortit(sanat) {
  const tulos = [];
  for (const sana of sanat) {
    if (!kelpaaKortiksi(sana)) continue;
    const pari = [];
    for (const suunta of [SUUNNAT.SVFI, SUUNNAT.FISV]) {
      const kortti = { id: kortinTunnus(sana, suunta), sana, suunta };
      tulos.push(kortti);
      pari.push(kortti);
    }
    kortitSanalla.set(sana.id, pari);
  }
  return tulos;
}

function hyvaksytytVastaukset(sana, suunta) {
  const joukko = new Set();
  const lisaaMuoto = (teksti) => {
    const siisti = teksti.trim();
    if (siisti) joukko.add(siisti);
  };
  if (suunta === SUUNNAT.FISV) {
    for (const osa of sana.ruotsi.split(" / ")) {
      lisaaMuoto(osa);
      // Artikkeli saa puuttua, mutta väärä artikkeli ei kelpaa.
      if (sana.suku && !/^(en|ett)\s/.test(osa)) lisaaMuoto(sana.suku + " " + osa);
    }
    // Koko taivutus pilkuilla eroteltuna kelpaa myös, ei vain perusmuoto:
    // "pratsam, pratsamt, pratsamma" hyväksytään "pratsam" rinnalla. Pilkku
    // katoaa normalisoinnissa, joten välilyönneillä eroteltuna kelpaisi yhtä
    // hyvin – kirjoitusasu ei siis ole tiukka, järjestyksen pitää vain täsmätä.
    // Sama koskee kaikkia sanaluokkia: verbin aikamuodot ja substantiivin
    // taivutus hyväksytään yhtä lailla kokonaisena listana.
    if (sana.taivutus.length) {
      const koko = [sana.ruotsi, ...sana.taivutus].join(", ");
      lisaaMuoto(koko);
      // Substantiivilla artikkeli saa olla mukana myös koko taivutuksen edessä.
      if (sana.suku) lisaaMuoto(sana.suku + " " + koko);
    }
  } else {
    for (const merkitys of sana.suomi) {
      for (const osa of merkitys.split(" / ")) lisaaMuoto(osa);
    }
  }
  return [...joukko];
}

/* Palauttaa "oikein" | "melkein" | "vaarin".
   "melkein" = oikea kirjainjono mutta å/ä/ö kirjoitettu a/o:na. Sitä ei
   hyväksytä, koska kokeessa se on virhe – mutta palaute kertoo syyn. */
function tarkistaVastaus(kirjoitettu, sana, suunta) {
  const vastaus = normalisoi(kirjoitettu);
  if (!vastaus) return { tulos: "vaarin", oikeat: hyvaksytytVastaukset(sana, suunta) };
  const oikeat = hyvaksytytVastaukset(sana, suunta);
  for (const oikea of oikeat) {
    if (vastaus === normalisoi(oikea)) return { tulos: "oikein", osuma: oikea, oikeat };
  }
  for (const oikea of oikeat) {
    if (riisuTarkkeet(vastaus) === riisuTarkkeet(normalisoi(oikea))) {
      return { tulos: "melkein", osuma: oikea, oikeat, syy: "tarkkeet" };
    }
  }
  return { tulos: "vaarin", oikeat };
}

/* ==========================================================================
   5. Edistyminen – localStorage, korttikohtaisesti
   ========================================================================== */
const AVAIN = "ruotsi.edistyminen.v1";

/* Sama tähti kuin Teoriassa. Harjoituksissa se kertoo kesken suorituksen,
   että juuri tämä sana kannattaa osata – siksi se on kehotteen vieressä,
   samassa paikassa joka tehtävätyypissä. */
function yoMerkki() {
  const tahti = el("span", "lippu yo", "★");
  tahti.title = "Toistuu ylioppilaskokeissa";
  return tahti;
}

/* Koko paradigma yhtenä rivinä: perusmuoto artikkeleineen ja kaikki muodot.
   Näytetään jokaisen tehtävätyypin palautteessa riippumatta siitä, meniko
   vastaus oikein: hetki vastauksen jälkeen on se, jolloin muodot tarttuvat.
   Palauttaa null, jos sanalla ei ole taivutusmuotoja lähteessä. */
function taivutusMuodot(sana) {
  if (!sana.taivutus.length) return null;
  const alku = (sana.suku ? sana.suku + " " : "") + sana.ruotsi;
  return [alku, ...sana.taivutus].join(" · ");
}

/* Sanan konteksti: mistä luvusta se on ja mitä siihen liittyy. */
function sanavihje(sana) {
  const osat = [];
  if (sana.sanaluokka) osat.push(sana.sanaluokka);
  if (sana.luokka) osat.push(sana.luokka);
  return osat.join(" · ");
}

function hakusana(sana) {
  const alku = (sana.suku ? sana.suku + " " : "") + sana.ruotsi;
  return sana.taivutus.length ? alku + ", " + sana.taivutus.join(", ") : alku;
}

/* ==========================================================================
   7. Häiriövaihtoehdot – läheltä, ei satunnaisesti koko sanastosta
   ========================================================================== */
function vastausTeksti(sana, suunta) {
  return suunta === SUUNNAT.FISV ? sana.ruotsi : sana.suomi[0];
}
/* Monivalinnassa selittävä sulkulisäys paljastaisi oikean vastauksen
   pituudellaan, joten vaihtoehdot näytetään ilman sitä. */
function lyhytVastaus(sana, suunta) {
  return vastausTeksti(sana, suunta).replace(/\s*\([^)]*\)/g, "").trim();
}
function kysymysTeksti(sana, suunta) {
  return suunta === SUUNNAT.FISV ? sana.suomi.join(", ") : hakusana(sana);
}

function hairiot(sana, suunta, maara = 3) {
  const kaytetty = new Set([lyhytVastaus(sana, suunta)]);
  const tulos = [];
  const lisaaEhdokkaat = (ehdokkaat) => {
    for (const ehdokas of sekoita(ehdokkaat)) {
      if (tulos.length >= maara) return;
      if (ehdokas === sana || !kelpaaKortiksi(ehdokas)) continue;
      const teksti = lyhytVastaus(ehdokas, suunta);
      if (!teksti || kaytetty.has(teksti)) continue;
      kaytetty.add(teksti);
      tulos.push(teksti);
    }
  };
  // Vastakohta on paras mahdollinen häiriö: se pakottaa erottamaan parin.
  if (sana.vastakohta && sanatTunnuksella.has(sana.vastakohta)) {
    lisaaEhdokkaat([sanatTunnuksella.get(sana.vastakohta)]);
  }
  lisaaEhdokkaat(kaikkiSanat.filter((s) => s._alaluku === sana._alaluku));
  if (tulos.length < maara) lisaaEhdokkaat(kaikkiSanat.filter((s) => s._luku === sana._luku));
  if (tulos.length < maara) lisaaEhdokkaat(kaikkiSanat.filter((s) => s.sanaluokka === sana.sanaluokka));
  if (tulos.length < maara) lisaaEhdokkaat(kaikkiSanat);
  return tulos;
}

/* ==========================================================================
   8. Opi – uuden sanan sisäänajo erissä
   ========================================================================== */
const ERAN_KOKO = 7;
const VAIHEET = [
  { nimi: "Esittely",   ohje: "Katso ja lue" },
  { nimi: "Tunnistus",  ohje: "Ruotsi → suomi" },
  { nimi: "Suunnanvaihto", ohje: "Suomi → ruotsi" },
  { nimi: "Palautus",   ohje: "Kirjoita suomeksi" },
  { nimi: "Tuottaminen", ohje: "Kirjoita ruotsiksi" },
];

let oppiIstunto = null;

function uusiaSanoja(suodatettu = true) {
  const joukko = suodatettu ? suodatetutSanat() : kaikkiSanat;
  return joukko.filter((sana) => {
    const pari = kortitSanalla.get(sana.id);
    return pari && pari.every(onAloittamaton);
  });
}

function aloitaEra(sanat) {
  const era = sanat.slice(0, ERAN_KOKO).map((sana) => {
    for (const kortti of kortitSanalla.get(sana.id)) {
      const t = tilaTaiUusi(kortti);
      t.stage = 0;
    }
    return { sana, vaihe: 0, perakkaisetVirheet: 0, valmis: false };
  });
  oppiIstunto = { kohteet: era, viimeksi: [], nykyinen: null, naytaVastaus: false, pompatut: new Set() };
  tallenna();
  seuraavaOppiKohde();
}

function seuraavaOppiKohde() {
  const kesken = oppiIstunto.kohteet.filter((k) => !k.valmis);
  if (!kesken.length) { oppiIstunto.nykyinen = null; return; }
  // Samaa sanaa ei kysytä kahdesti peräkkäin: väliin vähintään kaksi muuta.
  let ehdokkaat = kesken.filter((k) => !oppiIstunto.viimeksi.includes(k.sana.id));
  if (!ehdokkaat.length) ehdokkaat = kesken.filter((k) => k.sana.id !== oppiIstunto.viimeksi[0]);
  if (!ehdokkaat.length) ehdokkaat = kesken;
  // Alimmasta vaiheesta eteenpäin, jotta erä etenee tasaisesti.
  const alin = Math.min(...ehdokkaat.map((k) => k.vaihe));
  const valinta = sekoita(ehdokkaat.filter((k) => k.vaihe === alin))[0];
  oppiIstunto.nykyinen = valinta;
  oppiIstunto.viimeksi = [valinta.sana.id, oppiIstunto.viimeksi[0]].filter(Boolean);
}

function oppiVastaus(kohde, oikein) {
  if (oikein) {
    kohde.perakkaisetVirheet = 0;
    kohde.vaihe += 1;
    if (kohde.vaihe > 4) {
      kohde.valmis = true;
      for (const kortti of kortitSanalla.get(kohde.sana.id)) {
        const t = tilaTaiUusi(kortti);
        t.stage = null;
        t.graduated = true;
        t.repetitions = 1;
        t.interval = 1;
        t.nextReview = tanaan() + PAIVA;
      }
    }
  } else {
    kohde.perakkaisetVirheet += 1;
    // Vaiheeseen 0 ei palata: esittely nähdään kerran.
    if (kohde.perakkaisetVirheet < 2) kohde.vaihe = Math.max(1, kohde.vaihe - 1);
  }
  for (const kortti of kortitSanalla.get(kohde.sana.id)) {
    const t = tilaTaiUusi(kortti);
    if (!t.graduated) t.stage = kohde.vaihe;
    t.nahty += 1;
    if (!oikein) t.virheita += 1;
  }
  tallenna();
}

/* Kertaus ja uuden opettelu ovat saman työn kaksi puolta, eivät kahta eri
   paikkaa: kumpikin vastaa kysymykseen "mitä teen nyt". Siksi ne ovat yhdellä
   sivulla. Erääntyneet ovat ensin, koska vain ne vanhenevat. */
function opinAloitus() {
  const eraantyvat = eraantyvatKortit();
  const uudet = uusiaSanoja();
  const lohko = el("div", "pino");

  if (!eraantyvat.length && !uudet.length) {
    lisaa(lohko, tyhjaNakyma("Kaikki ajan tasalla", seuraavaKertaus()
      || "Jokainen sanastokohta on käyty läpi.", null, "✓"));
    return lohko;
  }

  if (eraantyvat.length) {
    const kortti = el("div", "levealohko pino");
    lisaa(kortti, el("p", "t-nano haalein", "Erääntynyt"));
    lisaa(kortti, el("p", "t-nayttava", String(eraantyvat.length)));
    lisaa(kortti, el("p", "t-pieni haalea",
      eraantyvat.length > ISTUNNON_PITUUS
        ? `Istunnossa ${ISTUNNON_PITUUS} korttia kerrallaan, loput jäävät jonoon.`
        : "Kaikki kirjoittamalla – tunnistaminen ja tuottaminen ovat eri taitoja."));
    lisaa(kortti, nappi("Aloita kertaus", "ensisijainen leve",
      () => { aloitaKertaus(eraantyvat); piirra(); }));
    lisaa(lohko, kortti);
  } else if (kortit.some((k) => tila(k))) {
    lisaa(lohko, el("p", "t-pieni haalea", seuraavaKertaus() || "Ei kerrattavaa tänään."));
  }

  if (uudet.length) {
    const kortti = el("div", "levealohko pino");
    lisaa(kortti, el("p", "t-nano haalein", "Uusia sanoja"));
    lisaa(kortti, el("p", "t-nayttava", String(uudet.length)));
    lisaa(kortti, el("p", "t-pieni haalea",
      "Erässä on seitsemän sanaa – suunnilleen se määrä, jonka työmuisti pitää kerralla "
      + "hallussaan. Sanat kiertävät vaiheittain, kunnes kaikki on kirjoitettu ruotsiksi."));
    lisaa(kortti, nappi(`Aloita erä (${Math.min(ERAN_KOKO, uudet.length)} sanaa)`,
      eraantyvat.length ? "leve" : "ensisijainen leve",
      () => { aloitaEra(uudet); piirra(); }));
    lisaa(lohko, kortti);
    lisaa(lohko, seuraavatSanatLista(uudet.slice(0, ERAN_KOKO)));
  } else {
    lisaa(lohko, el("p", "t-pieni haalea", "Kaikki sanat on aloitettu."));
  }
  return lohko;
}

/* Milloin seuraava kortti erääntyy. null, jos kortteja ei ole aloitettu. */
function seuraavaKertaus() {
  const seuraava = kortit
    .map(tila).filter((t) => t?.graduated && t.nextReview)
    .sort((a, b) => a.nextReview - b.nextReview)[0];
  return seuraava
    ? "Seuraavat kortit erääntyvät " + new Date(seuraava.nextReview).toLocaleDateString("fi-FI") + "."
    : null;
}

function naytaOpi() {
  /* Kesken oleva istunto voittaa aina: siihen palataan suoraan. */
  if (harjoitusValinta || kertausIstunto) return naytaKertaa();
  if (!oppiIstunto) return opinAloitus();

  if (!oppiIstunto.nykyinen) {
    const opitut = oppiIstunto.kohteet.map((k) => k.sana);
    oppiIstunto = null;
    const lohko = el("div", "pino");
    lisaa(lohko, tyhjaNakyma("Erä valmis",
      "Sanat siirtyivät kertaukseen ja palaavat huomenna.", null, "✓"));
    lisaa(lohko, seuraavatSanatLista(opitut, "Tämän erän sanat"));
    const napit = el("div", "napit");
    if (uusiaSanoja().length) {
      lisaa(napit, nappi("Uusi erä", "ensisijainen", () => { aloitaEra(uusiaSanoja()); piirra(); }));
    }
    if (eraantyvatKortit().length) {
      lisaa(napit, nappi("Kertaa erääntyneet", "",
        () => { aloitaKertaus(eraantyvatKortit()); piirra(); }));
    }
    lisaa(lohko, napit);
    return lohko;
  }

  const kohde = oppiIstunto.nykyinen;
  const { sana, vaihe } = kohde;
  const lohko = el("div", "pino");

  const yla = el("div", "rivi-vali");
  lisaa(yla, el("span", "t-nano haalein", VAIHEET[vaihe].nimi + " · " + VAIHEET[vaihe].ohje));
  const pisteet = el("div", "pisteet");
  for (const k of oppiIstunto.kohteet) {
    const piste = el("i");
    piste.dataset.tila = k.valmis ? "valmis" : (k === kohde ? "kesken" : "");
    if (k.valmis && !oppiIstunto.pompatut.has(k.sana.id)) {
      oppiIstunto.pompatut.add(k.sana.id);
      requestAnimationFrame(() => pomppaa(piste));
    }
    lisaa(pisteet, piste);
  }
  lisaa(yla, pisteet);
  lisaa(lohko, yla);

  const kortti = el("div", "kortti");

  if (oppiIstunto.naytaVastaus || vaihe === 0) {
    // Esittely: ei arvausta, vain sana kokonaisuudessaan.
    lisaa(kortti, esittelyLohko(sana));
    lisaa(kortti, nappi("Seuraava", "ensisijainen leve", () => {
      oppiIstunto.naytaVastaus = false;
      if (vaihe === 0) oppiVastaus(kohde, true);
      seuraavaOppiKohde();
      piirra();
    }));
  } else if (vaihe === 1 || vaihe === 2) {
    const suunta = vaihe === 1 ? SUUNNAT.SVFI : SUUNNAT.FISV;
    const oikea = lyhytVastaus(sana, suunta);
    lisaa(kortti, kysymysLohko(VAIHEET[vaihe].ohje, kysymysTeksti(sana, suunta), sanavihje(sana),
      null, sana));
    const vaihtoehdot = sekoita([oikea, ...hairiot(sana, suunta)]);
    lisaa(kortti, vaihtoehtolohko(vaihtoehdot, (valittu, palkki) => {
      const osui = valittu === oikea;
      for (const b of palkki.children) {
        b.disabled = true;
        if (b.textContent === oikea) b.classList.add("oikein");
        else if (b.textContent === valittu) b.classList.add("vaarin");
      }
      lisaa(kortti, palautelohko(osui ? "oikein" : "vaarin", oikea, null, null,
                                 taivutusMuodot(sana)));
      oppiVastaus(kohde, osui);
      jatkaHetkenPaasta(osui, () => {
        if (!osui && kohde.perakkaisetVirheet >= 2) oppiIstunto.naytaVastaus = true;
        else seuraavaOppiKohde();
        piirra();
      });
    }));
  } else {
    const suunta = vaihe === 3 ? SUUNNAT.SVFI : SUUNNAT.FISV;
    lisaa(kortti, kysymysLohko(VAIHEET[vaihe].ohje, kysymysTeksti(sana, suunta), sanavihje(sana),
      null, sana));
    let osuiViimeksi = false;
    const muoto = vastauslomake({
      paikanpitaja: suunta === SUUNNAT.FISV ? "ruotsiksi" : "suomeksi",
      onTarkista: ([arvo]) => {
        const tulos = tarkistaVastaus(arvo, sana, suunta);
        osuiViimeksi = tulos.tulos === "oikein";
        if (!osuiViimeksi) kirjaaVirhe({ id: kortinTunnus(sana, suunta), sana, suunta }, arvo, tulos.oikeat[0]);
        oppiVastaus(kohde, osuiViimeksi);
        return {
          tulos: tulos.tulos, oikea: tulos.oikeat[0], kirjoitettu: arvo,
          lisatieto: tulos.syy === "tarkkeet" ? "Kirjainmerkki ratkaisee: kokeessa tämä on virhe." : null,
          taivutus: taivutusMuodot(sana),
        };
      },
      onJatka: () => {
        if (!osuiViimeksi && kohde.perakkaisetVirheet >= 2) oppiIstunto.naytaVastaus = true;
        else seuraavaOppiKohde();
        piirra();
      },
    });
    lisaa(kortti, muoto);
    queueMicrotask(() => muoto._kentat[0].focus());
  }

  lisaa(lohko, kortti);
  lisaa(lohko, teoriaLinkki(sana));
  return lohko;
}

/* Ensikohtaaminen: sana, käännös ja taivutus yhdellä silmäyksellä, keskitettynä
   samalle akselille kuin myöhemmät kysymykset – sama paikka, eri sisältö. */
function esittelyLohko(sana) {
  const lohko = el("div", "kysymys");
  const kehoterivi = el("p", "kehote t-nano haalein", "Uusi sana");
  if (sana.yo) lisaa(kehoterivi, yoMerkki());
  lisaa(lohko, kehoterivi);
  lisaa(lohko, el("p", "sana t-nayttava", (sana.suku ? sana.suku + " " : "") + sana.ruotsi));
  lisaa(lohko, el("p", "kaannos t-otsikko", sana.suomi.join(", ")));

  const merkinnat = [];
  if (sana.taivutus.length) merkinnat.push(sana.taivutus.join(" · "));
  const alarivi = [sana.sanaluokka, sana.luokka].filter(Boolean).join(" · ");
  if (alarivi) merkinnat.push(alarivi);
  if (sana.rektio) merkinnat.push("rektio: " + sana.rektio);
  const pari = sana.vastakohta && sanatTunnuksella.get(sana.vastakohta);
  if (pari) merkinnat.push("↔ " + pari.ruotsi);
  for (const teksti of merkinnat) lisaa(lohko, el("p", "vihje t-pieni haalea", teksti));

  const aani = aaninappi(sana.ruotsi);
  if (aani) { aani.style.margin = "0.75rem auto 0"; lisaa(lohko, aani); }
  if (sana.esimerkit.length) {
    const lista = esimerkkiLista(sana.esimerkit.slice(0, 3));
    lista.style.textAlign = "left";
    lista.style.marginTop = "1rem";
    lisaa(lohko, lista);
  }
  return lohko;
}

function seuraavatSanatLista(sanat, otsikko = "Tulossa") {
  const lohko = el("div", "pino-tiivis");
  lisaa(lohko, el("p", "t-nano haalein", otsikko));
  for (const sana of sanat) {
    const rivi = el("div", "sana-rivi");
    const sisus = el("div", "sisus");
    lisaa(sisus, el("div", "sv", hakusana(sana)));
    lisaa(sisus, el("div", "fi", sana.suomi.join(", ")));
    lisaa(rivi, el("i", "osaaminen"), sisus);
    lisaa(lohko, rivi);
  }
  return lohko;
}

function esimerkkiLista(esimerkit) {
  const lista = el("ul", "esimerkit");
  for (const esim of esimerkit) {
    const kohta = el("li", null, esim.sv);
    if (esim.fi) lisaa(kohta, el("span", "kaannos", esim.fi));
    lisaa(lista, kohta);
  }
  return lista;
}

function teoriaLinkki(sana) {
  const b = nappi("Näytä asiayhteydessä", "hiljainen leve", () => {
    naytaTeoriassa(sana);
  });
  return b;
}
let kertausIstunto = null;

function eraantyvatKortit() {
  const sallitut = new Set(suodatetutSanat().map((s) => s.id));
  return kortit
    .filter((kortti) => sallitut.has(kortti.sana.id) && erääntyy(kortti))
    .sort((a, b) => (tila(a).nextReview || 0) - (tila(b).nextReview || 0));
}

/* Neljä tapaa harjoitella yhtä kategoriaa. Suunta rajaa kortit: kirjoitustiloissa
   vain toinen suunta, flashcardeissa ja monivalinnassa molemmat. */
/* Kuvake haetaan nimellä vasta piirrettäessä: KUVAKKEET määritellään
   myöhemmin tiedostossa, eikä siihen voi viitata tässä. */
/* Kuvake haetaan nimellä vasta piirrettäessä (ks. KUVAKKEET alempana).

   Kirjoitustiloilla suunta on osa niiden identiteettiä, joten se on kiinteä.
   Flashcardeissa ja monivalinnassa suunta on vapaa valinta – niiden selite
   kertoo valitun suunnan, jotta näkyy mihin suuntanappi vaikuttaa. */
const TREENITILAT = [
  { id: "flashcard",   nimi: "Flashcards",         kuvaus: null,
    kuvake: "kortti",   vari: "var(--luokka-verbi)",        suunnat: null },
  { id: "kirjoita-sv", nimi: "Kirjoita ruotsiksi", kuvaus: "Suomesta ruotsiin",
    kuvake: "kyna",     vari: "var(--luokka-prepositio)",   suunnat: ["fi→sv"] },
  { id: "kirjoita-fi", nimi: "Kirjoita suomeksi",  kuvaus: "Ruotsista suomeen",
    kuvake: "kyna",     vari: "var(--luokka-substantiivi)", suunnat: ["sv→fi"] },
  { id: "monivalinta", nimi: "Monivalinta",        kuvaus: null,
    kuvake: "ruudukko", vari: "var(--huomio)",              suunnat: null },
];

const SUUNTAVALINNAT = [
  { arvo: "molemmat", lyhyt: "Molemmat", pitka: "Molemmat suunnat" },
  { arvo: "fi→sv",    lyhyt: "FI → SV",  pitka: "Suomesta ruotsiin" },
  { arvo: "sv→fi",    lyhyt: "SV → FI",  pitka: "Ruotsista suomeen" },
];
const suunnanNimi = (arvo) =>
  (SUUNTAVALINNAT.find((v) => v.arvo === arvo) || SUUNTAVALINNAT[0]).pitka;

let harjoitusValinta = null;   // { otsikko, sanat }

function avaaHarjoitusvalinta(otsikko, sanat) {
  const kelpaavat = sanat.filter(kelpaaKortiksi);
  if (!kelpaavat.length) return;
  harjoitusValinta = { otsikko, sanat: kelpaavat };
  kertausIstunto = null;
  // vaihdaValilehti ei piirrä uudelleen, jos ollaan jo Opi-välilehdellä.
  if (valilehti === "opi") piirra();
  else vaihdaValilehti("opi");
}

function aloitaTreeni(treenitila) {
  // Kiinteä suunta voittaa; muuten käytetään valittua suuntaa.
  const valittu = edistyminen.asetukset.treeniSuunta || "molemmat";
  const suunnat = treenitila.suunnat
    || (valittu === "molemmat" ? null : [valittu]);
  // Sanamäärä rajataan ennen korttien muodostusta – "10 sanaa" tarkoittaa
  // kymmentä sanaa, ei kymmentä korttia, vaikka molemmat-suunta tuottaisi
  // kaksi korttia per sana.
  const maara = valittuMaaraLuku(harjoitusValinta.sanat.length);
  const valitutSanat = sekoita(harjoitusValinta.sanat).slice(0, maara);
  const lista = [];
  for (const sana of valitutSanat) {
    for (const kortti of kortitSanalla.get(sana.id) || []) {
      if (!suunnat || suunnat.includes(kortti.suunta)) lista.push(kortti);
    }
  }
  const lahde = { otsikko: harjoitusValinta.otsikko, sanat: harjoitusValinta.sanat };
  harjoitusValinta = null;
  if (!lista.length) return;
  aloitaKertaus(sekoita(lista), {
    vapaa: true,                    // ei sotke välitoiston aikataulua
    otsikko: lahde.otsikko,
    tila: treenitila.id,
    tilanNimi: treenitila.nimi,
    lahde,                          // paluunappi vie takaisin tapavalintaan
    // Sanamäärä on jo rajattu yllä – kertausistunto ei saa katkaista listaa
    // uudestaan oletuspituuteen, kun käyttäjä valitsi "Kaikki".
    pituus: lista.length,
  });
}

function naytaHarjoitusvalinta() {
  const { otsikko, sanat } = harjoitusValinta;
  const lohko = el("div", "pino");

  const maaraVaihtoehdotLista = maaraVaihtoehdot(sanat.length);
  const maara = valittuMaaraTunnus(sanat.length);
  const maaraLuku = valittuMaaraLuku(sanat.length);

  const ylin = el("div", "kysymys");
  lisaa(ylin, el("p", "kehote t-nano haalein", "Harjoittele"));
  lisaa(ylin, el("p", "sana t-otsikko", otsikko));
  lisaa(ylin, el("p", "vihje t-pieni haalea",
    (maaraLuku === sanat.length ? sanat.length + " sanaa" : maaraLuku + " / " + sanat.length + " sanaa")
    + " · valitse tapa"));
  lisaa(lohko, ylin);

  if (maaraVaihtoehdotLista.length > 1) {
    const maaralohko = el("div", "pino-tiivis");
    lisaa(maaralohko, el("p", "t-nano haalein", "Määrä"));
    lisaa(maaralohko, segmenttivalinta(maaraVaihtoehdotLista, maara,
      "Harjoiteltavien sanojen määrä", (arvo) => {
        edistyminen.asetukset.treeniMaara = arvo;
        tallenna();
        piirra();
      }));
    lisaa(lohko, maaralohko);
  }

  const suunta = edistyminen.asetukset.treeniSuunta || "molemmat";

  const suuntalohko = el("div", "pino-tiivis");
  lisaa(suuntalohko, el("p", "t-nano haalein", "Suunta"));
  lisaa(suuntalohko, segmenttivalinta(SUUNTAVALINNAT, suunta,
    "Harjoittelun suunta", (arvo) => {
      edistyminen.asetukset.treeniSuunta = arvo;
      tallenna();
      piirra();
    }));
  lisaa(lohko, suuntalohko);

  const ruudukko = el("div", "vaihtoehdot ruudukko");
  for (const treenitila of TREENITILAT) {
    const b = el("button", "vaihtoehto tilalaatta");
    b.type = "button";
    const kuori = el("span", "laatta-kuvake");
    kuori.style.setProperty("--luokkavari", treenitila.vari);
    lisaa(kuori, ikoni(KUVAKKEET[treenitila.kuvake], 22));
    lisaa(b, kuori);
    lisaa(b, el("span", "t-vali", treenitila.nimi));
    // Vapaasuuntaisten selite näyttää valitun suunnan – siitä näkee, mihin
    // laattoihin suuntanappi vaikuttaa.
    lisaa(b, el("span", "t-pieni haalea", treenitila.kuvaus || suunnanNimi(suunta)));
    b.addEventListener("click", () => { aloitaTreeni(treenitila); piirra(); });
    lisaa(ruudukko, b);
  }
  lisaa(lohko, ruudukko);

  lisaa(lohko, nappi("Peruuta", "hiljainen leve", () => {
    harjoitusValinta = null;
    vaihdaValilehti("teoria");
  }));
  return lohko;
}

function aloitaKertaus(lista, asetukset = {}) {
  edistysArvot.delete("kertaus");
  const pituus = asetukset.pituus ?? ISTUNNON_PITUUS;
  const jono = lista.slice(0, pituus);
  kertausIstunto = {
    jono, alkuperainen: jono.slice(),
    indeksi: 0, oikein: 0, vaarin: 0, vastattu: null, vaarat: [],
    vapaa: false, otsikko: null, tila: null, tilanNimi: null, lahde: null,
    pituus,
  };
  Object.assign(kertausIstunto, asetukset);
}

function naytaKertaa() {
  if (harjoitusValinta) return naytaHarjoitusvalinta();
  if (!kertausIstunto) return opinAloitus();

  const { jono, indeksi } = kertausIstunto;
  if (indeksi >= jono.length) {
    // Talteen ennen nollausta, jotta samat asetukset voidaan ajaa uudestaan.
    const { oikein, vaarin, vaarat, alkuperainen, vapaa, otsikko, tila: treeni,
            tilanNimi, lahde, pituus } = kertausIstunto;
    const asetukset = { vapaa, otsikko, tila: treeni, tilanNimi, lahde, pituus };
    kertausIstunto = null;

    const lohko = el("div", "pino");
    lisaa(lohko, tyhjaNakyma("Istunto valmis",
      `${oikein} oikein, ${vaarin} väärin.`, null, "✓"));

    if (vaarat.length) {
      lisaa(lohko, nappi(`Harjoittele väärin menneet (${vaarat.length})`, "ensisijainen leve",
        () => { aloitaKertaus(sekoita(vaarat), asetukset); piirra(); }));
    }
    const napit = el("div", "napit");
    lisaa(napit, nappi("Kaikki uudelleen", vaarat.length ? "" : "ensisijainen",
      () => { aloitaKertaus(sekoita(alkuperainen), asetukset); piirra(); }));
    if (lahde) {
      lisaa(napit, nappi("Vaihda tapaa", "",
        () => avaaHarjoitusvalinta(lahde.otsikko, lahde.sanat)));
    } else if (eraantyvatKortit().length) {
      lisaa(napit, nappi("Jatka kertausta", "",
        () => { aloitaKertaus(eraantyvatKortit()); piirra(); }));
    } else {
      lisaa(napit, nappi("Harjoitukset", "", () => vaihdaValilehti("harjoitukset")));
    }
    lisaa(lohko, napit);
    return lohko;
  }

  const kortti = jono[indeksi];
  const { sana, suunta } = kortti;
  const lohko = el("div", "pino");

  lisaa(lohko, edistyspalkki("kertaus", indeksi / jono.length));

  const yla = el("div", "rivi-vali t-nano haalein");
  lisaa(yla, el("span", null, (suunta === SUUNNAT.FISV ? "Suomi → ruotsi" : "Ruotsi → suomi")));
  lisaa(yla, el("span", null, `${indeksi + 1} / ${jono.length}`));
  lisaa(lohko, yla);

  const laatikko = el("div", "kortti");
  const treenitila = kertausIstunto.tila || "kirjoita";
  const seuraava = () => { kertausIstunto.indeksi += 1; piirra(); };

  if (treenitila === "flashcard") {
    lisaa(laatikko, kysymysLohko("Muista käännös", kysymysTeksti(sana, suunta),
      sanavihje(sana), suunta === SUUNNAT.SVFI ? sana.ruotsi : null, sana));
    const paljasta = nappi("Näytä vastaus", "ensisijainen leve", () => {
      paljasta.remove();
      const vastaus = el("div", "palaute saapuu");
      vastaus.style.background = "var(--pinta-2)";
      lisaa(vastaus, el("div", "oikea-vastaus", hyvaksytytVastaukset(sana, suunta).join(" / ")));
      const muodot = suunta === SUUNNAT.FISV ? taivutusMuodot(sana) : null;
      if (muodot) lisaa(vastaus, el("div", "lisa t-pieni", muodot));
      lisaa(laatikko, vastaus);
      if (sana.esimerkit.length) lisaa(laatikko, esimerkkiLista(sana.esimerkit.slice(0, 2)));
      const arvio = el("div", "napit");
      lisaa(arvio, nappi("En osannut", "", () => {
        kirjaaKertausvastaus(kortti, 0, false);
        seuraava();
      }));
      const osasin = nappi("Osasin", "ensisijainen", () => {
        kirjaaKertausvastaus(kortti, 5, true);
        seuraava();
      });
      lisaa(arvio, osasin);
      lisaa(laatikko, arvio);
      osasin.focus();
    });
    lisaa(laatikko, paljasta);
    queueMicrotask(() => paljasta.focus());

  } else if (treenitila === "monivalinta") {
    const oikea = lyhytVastaus(sana, suunta);
    lisaa(laatikko, kysymysLohko("Valitse oikea", kysymysTeksti(sana, suunta),
      sanavihje(sana), suunta === SUUNNAT.SVFI ? sana.ruotsi : null, sana));
    lisaa(laatikko, vaihtoehtolohko(sekoita([oikea, ...hairiot(sana, suunta)]), (valittu, palkki) => {
      const osui = valittu === oikea;
      for (const b of palkki.children) {
        b.disabled = true;
        if (b.textContent === oikea) b.classList.add("oikein");
        else if (b.textContent === valittu) b.classList.add("vaarin");
      }
      kirjaaKertausvastaus(kortti, osui ? 5 : 0, osui, valittu, oikea);
      if (sana.esimerkit.length) lisaa(laatikko, esimerkkiLista(sana.esimerkit.slice(0, 2)));
      const jatka = nappi("Jatka", "ensisijainen leve", seuraava);
      lisaa(laatikko, jatka);
      jatka.focus();
    }));

  } else {
    lisaa(laatikko, kysymysLohko(
      suunta === SUUNNAT.FISV ? "Kirjoita ruotsiksi" : "Kirjoita suomeksi",
      kysymysTeksti(sana, suunta),
      sanavihje(sana) + (onLeech(kortti) ? " · vaikea sana" : ""),
      suunta === SUUNNAT.SVFI ? sana.ruotsi : null, sana));

    const muoto = vastauslomake({
      paikanpitaja: suunta === SUUNNAT.FISV ? "ruotsiksi" : "suomeksi",
      onTarkista: ([arvo]) => {
        const tulos = tarkistaVastaus(arvo, sana, suunta);
        const osui = tulos.tulos === "oikein";
        // Tilannekuva ennen arvostelua, jotta hyväksyntä voi palauttaa sen.
        const ennen = tila(kortti) ? JSON.parse(JSON.stringify(tila(kortti))) : null;
        kirjaaKertausvastaus(kortti, osui ? 5 : (tulos.tulos === "melkein" ? 2 : 0),
                             osui, arvo, tulos.oikeat[0]);
        // Esimerkit napin alapuolelle: näin toimintonappi ei siirry pituuden mukaan.
        if (sana.esimerkit.length) lisaa(laatikko, esimerkkiLista(sana.esimerkit.slice(0, 2)));
        return {
          tulos: tulos.tulos, oikea: tulos.oikeat.join(" / "), kirjoitettu: arvo,
          lisatieto: tulos.syy === "tarkkeet" ? "Kirjainmerkki ratkaisee: kokeessa tämä on virhe." : null,
          taivutus: taivutusMuodot(sana),
          onHyvaksy: osui ? null : () => hyvaksyKertausvastaus(kortti, ennen),
        };
      },
      onJatka: seuraava,
    });
    lisaa(laatikko, muoto);
    queueMicrotask(() => muoto._kentat[0].focus());
  }

  lisaa(lohko, laatikko);
  lisaa(lohko, teoriaLinkki(sana));
  return lohko;
}

/* Yhteinen kirjaus kaikille kertaustavoille. Välitoiston aikataulua muutetaan
   vain valmistuneille korteille, kun kyse on vapaasta kategoriaharjoittelusta –
   muuten yksi flashcard-kierros sotkisi koko aikataulun. */
function kirjaaKertausvastaus(kortti, laatu, osui, kirjoitettu, oikea) {
  const t = tilaTaiUusi(kortti);
  t.nahty += 1;
  if (!osui) {
    t.virheita += 1;
    if (kirjoitettu != null) kirjaaVirhe(kortti, kirjoitettu, oikea);
  }
  if (t.graduated || !kertausIstunto.vapaa) paivitaValitoisto(t, laatu);
  kertausIstunto[osui ? "oikein" : "vaarin"] += 1;
  if (!osui && !kertausIstunto.vaarat.includes(kortti)) kertausIstunto.vaarat.push(kortti);
  tallenna();
}

/* Kumoaa juuri kirjatun väärän vastauksen: palauttaa kortin tilan
   arvostelua edeltäneeksi ja arvostelee uudestaan oikeana. */
function hyvaksyKertausvastaus(kortti, tilannekuva) {
  if (tilannekuva) edistyminen.kortit[kortti.id] = tilannekuva;
  else delete edistyminen.kortit[kortti.id];
  kertausIstunto.vaarin = Math.max(0, kertausIstunto.vaarin - 1);
  kertausIstunto.vaarat = kertausIstunto.vaarat.filter((k) => k !== kortti);
  const i = edistyminen.virheloki.findIndex((v) => v.kortti === kortti.id);
  if (i !== -1) edistyminen.virheloki.splice(i, 1);
  kirjaaKertausvastaus(kortti, 5, true);
}

/* ==========================================================================
   10. Harjoitukset – kaikki samasta datasta, ei erillistä sisältöä
   ========================================================================== */
const AJAN_PREPOSITIOT = ["i", "på", "om", "för", "under", "sedan", "inom", "före",
                          "efter", "från", "till", "mellan", "vid"];

function ensimmainenVaihtoehto(teksti) { return teksti.split(" / ")[0].trim(); }

function taivutusTehtavat() {
  const OTSIKOT = {
    verbi: ["preesens", "imperfekti", "supiini"],
    substantiivi: ["yks. määräinen", "mon. epämääräinen", "mon. määräinen"],
    adjektiivi: ["ett-muoto", "monikko"],
  };
  return suodatetutSanat()
    .filter((sana) => sana.taivutus.length >= 2 && OTSIKOT[sana.sanaluokka]
                      && !sana.ruotsi.includes(" / ") && kelpaaKortiksi(sana))
    .map((sana) => ({
      tyyppi: "kentat",
      sana,
      kehote: "Täydennä taivutus",
      kysymys: (sana.suku ? sana.suku + " " : "") + sana.ruotsi,
      // Taivutusluokka kertoo kaavan. Ilman sitä muodot on haettava muistista,
      // mikä on lähempänä kokeen tilannetta.
      vihje: [sana.sanaluokka,
              edistyminen.asetukset.naytaLuokka ? sana.luokka : null,
              sana.suomi[0]].filter(Boolean).join(" · "),
      kentat: sana.taivutus.map((muoto, i) => ({
        otsikko: OTSIKOT[sana.sanaluokka][i] || "muoto " + (i + 1),
        vastaukset: [muoto],
      })),
    }));
}

function rektioTehtavat() {
  const tulos = [];
  for (const sana of suodatetutSanat()) {
    if (!sana.rektio || !kelpaaKortiksi(sana)) continue;
    const vaihtoehdot = sana.rektio.split("/").map((p) => p.trim());
    const ensimmainen = vaihtoehdot[0];
    const kuvio = new RegExp("(^|\\s)" + ensimmainen + "(\\s|$)");
    let lause = null;
    for (const esim of sana.esimerkit) {
      if (esim.sv && kuvio.test(esim.sv)) { lause = esim; break; }
    }
    const pohja = lause ? lause.sv : ensimmainenVaihtoehto(sana.ruotsi);
    let kysymys;
    if (kuvio.test(pohja)) {
      kysymys = pohja.replace(kuvio, (osuma, a, b) => a + "___" + b);
    } else {
      kysymys = pohja + " ___";
    }
    tulos.push({
      tyyppi: "kirjoita",
      sana,
      kehote: "Mikä prepositio?",
      kysymys,
      vihje: (lause && lause.fi) ? lause.fi : sana.suomi.join(", "),
      paikanpitaja: "prepositio",
      vastaukset: vaihtoehdot,
    });
  }
  return tulos;
}

function prepositioTehtavat() {
  const tulos = [];
  for (const sana of suodatetutSanat()) {
    if (!/^6 /.test(sana.kategoria || "")) continue;
    if (!/^6\.[12]\b/.test(sana.alakategoria || "")) continue;
    const lauseke = ensimmainenVaihtoehto(sana.ruotsi);
    const osat = lauseke.split(" ");
    if (osat.length < 2 || !AJAN_PREPOSITIOT.includes(osat[0])) continue;
    tulos.push({
      tyyppi: "kirjoita",
      sana,
      kehote: "Aika vai paikka?",
      kysymys: "___ " + osat.slice(1).join(" "),
      vihje: ensimmainenVaihtoehto(sana.suomi.join(", ")),
      paikanpitaja: "prepositio",
      vastaukset: [osat[0]],
    });
  }
  return tulos;
}

function vastakohtaTehtavat() {
  const tulos = [];
  for (const sana of suodatetutSanat()) {
    if (!sana.vastakohta || !kelpaaKortiksi(sana)) continue;
    const pari = sanatTunnuksella.get(sana.vastakohta);
    if (!pari) continue;
    tulos.push({
      tyyppi: "kirjoita",
      sana: pari,
      kehote: "Mikä on vastakohta?",
      kysymys: sana.ruotsi,
      vihje: sana.suomi.join(", ") + " ↔ " + pari.suomi.join(", "),
      paikanpitaja: "ruotsiksi",
      vastaukset: hyvaksytytVastaukset(pari, SUUNNAT.FISV),
    });
  }
  return tulos;
}

function lauseTehtavat() {
  const tulos = [];
  for (const sana of suodatetutSanat()) {
    for (const esim of sana.esimerkit) {
      if (!esim.sv || !esim.fi) continue;
      const sanoja = esim.sv.split(/\s+/).length;
      if (sanoja < 2 || sanoja > 7) continue;
      tulos.push({
        tyyppi: "kirjoita",
        sana,
        kehote: "Käännä ruotsiksi",
        kysymys: esim.fi,
        vihje: "Avainsana: " + sana.ruotsi,
        paikanpitaja: "ruotsiksi",
        vastaukset: [esim.sv],
      });
    }
  }
  return tulos;
}

function sukuTehtavat() {
  return suodatetutSanat()
    .filter((sana) => sana.suku && kelpaaKortiksi(sana))
    .map((sana) => ({
      tyyppi: "napit",
      sana,
      kehote: "en vai ett?",
      kysymys: sana.ruotsi,
      vihje: sana.suomi.join(", "),
      napit: ["en", "ett"],
      vastaukset: [sana.suku],
    }));
}


const HARJOITUKSET = [
  { id: "taivutus",   osasto: "Muodot",      vari: "var(--korostus-kirkas)",     kuvake: KUVAKKEET.taivutus,
    nimi: "Taivutustreeni",   kuvaus: "Kaikki muodot omiin kenttiinsä",                  tee: taivutusTehtavat,
    tyhjaSyy: "Aineistossa ei ole taivutusmuotoja" },
  { id: "suku",       osasto: "Muodot",      vari: "var(--luokka-substantiivi)", kuvake: KUVAKKEET.suku,
    nimi: "en vai ett",       kuvaus: "Substantiivien suku nopeasti",                    tee: sukuTehtavat,
    tyhjaSyy: "Aineistossa ei ole substantiiveja, joilla on suku" },
  { id: "rektio",     osasto: "Prepositiot", vari: "var(--luokka-prepositio)",   kuvake: KUVAKKEET.rektio,
    nimi: "Rektioaukot",      kuvaus: "Verbi, adjektiivi tai substantiivi + prepositio", tee: rektioTehtavat,
    tyhjaSyy: "Aineistossa ei ole rektioita" },
  { id: "prepositio", osasto: "Prepositiot", vari: "var(--huomio)",              kuvake: KUVAKKEET.paikka,
    nimi: "Prepositiotreeni", kuvaus: "Ajan ja paikan i / på / om / för",                tee: prepositioTehtavat,
    tyhjaSyy: "Aineistossa ei ole ajan tai paikan prepositioilmauksia" },
  { id: "vastakohta", osasto: "Merkitys",    vari: "var(--luokka-adjektiivi)",   kuvake: KUVAKKEET.vastakohta,
    nimi: "Vastakohtaparit",  kuvaus: "Näytä sana, kirjoita sen vastakohta",             tee: vastakohtaTehtavat,
    tyhjaSyy: "Aineistossa ei ole vastakohtapareja" },
  { id: "lause",      osasto: "Merkitys",    vari: "var(--luokka-verbi)",        kuvake: KUVAKKEET.lause,
    nimi: "Lauseesta sana",   kuvaus: "Suomenkielinen lause ruotsiksi",                  tee: lauseTehtavat,
    tyhjaSyy: "Aineistossa ei ole esimerkkilauseita" },
];

const OSASTOT = [
  { nimi: "Muodot",      vari: "var(--korostus-kirkas)",   kuvake: KUVAKKEET.taivutus },
  { nimi: "Prepositiot", vari: "var(--luokka-prepositio)", kuvake: KUVAKKEET.paikka },
  { nimi: "Merkitys",    vari: "var(--huomio)",            kuvake: KUVAKKEET.lause },
];

function naytaHarjoitukset() {
  if (!harjoitusIstunto) {
    const lohko = el("div", "pino");
    for (const osasto of OSASTOT) {
      const kuuluvat = HARJOITUKSET.filter((h) => h.osasto === osasto.nimi);
      const maarat = kuuluvat.map((h) => h.tee().length);
      lisaa(lohko, osastonOtsikko(osasto, maarat.reduce((a, b) => a + b, 0)));
      const lista = el("div", "rivilista");
      kuuluvat.forEach((maaritys, i) => {
        const rivi = el("button", "rivi");
        rivi.type = "button";
        lisaa(rivi, laatta(maaritys.vari, maaritys.kuvake));
        const kasvaa = el("div", "kasvaa");
        lisaa(kasvaa, el("div", "t-vali", maaritys.nimi));
        /* Nolla tehtävää on tila, ei virhe – mutta harmaa rivi ilman syytä
           näyttää rikkinäiseltä. Siksi kuvauksen tilalla on syy. */
        const tyhja = maarat[i] === 0;
        const selite = tyhja
          ? (edistyminen.asetukset.suodatin
              ? "Ei tehtäviä rajauksella " + suodattimenNimi()
              : maaritys.tyhjaSyy || "Aineistossa ei ole tähän sopivaa sanastoa")
          : maaritys.kuvaus;
        lisaa(kasvaa, el("div", "t-pieni haalea", selite));
        const nuoli = ikoni('<path d="M8 5.5v13l11-6.5z"/>', 17);
        nuoli.classList.add("nuoli");
        nuoli.setAttribute("fill", "currentColor");
        nuoli.setAttribute("stroke", "none");
        lisaa(rivi, kasvaa, el("span", "maara t-pieni", String(maarat[i])), nuoli);
        rivi.disabled = maarat[i] === 0;
        rivi.addEventListener("click", () => { aloitaHarjoitus(maaritys); piirra(); });
        lisaa(lista, rivi);
      });
      lisaa(lohko, lista);
    }
    return lohko;
  }

  const { tehtavat, indeksi, maaritys } = harjoitusIstunto;
  if (indeksi >= tehtavat.length) {
    const { oikein, vaarin, vaarat } = harjoitusIstunto;
    const kaikki = tehtavat.slice();
    harjoitusIstunto = null;

    const lohko = el("div", "pino");
    lisaa(lohko, tyhjaNakyma(maaritys.nimi + " valmis",
      `${oikein} oikein, ${vaarin} väärin.`, null, "✓"));

    if (vaarat.length) {
      lisaa(lohko, nappi(`Harjoittele väärin menneet (${vaarat.length})`, "ensisijainen leve",
        () => { aloitaHarjoitus(maaritys, vaarat); piirra(); }));
    }
    const napit = el("div", "napit");
    lisaa(napit, nappi("Kaikki uudelleen", vaarat.length ? "" : "ensisijainen",
      () => { aloitaHarjoitus(maaritys, kaikki); piirra(); }));
    lisaa(napit, nappi("Uusi erä", "", () => { aloitaHarjoitus(maaritys); piirra(); }));
    lisaa(napit, nappi("Muut harjoitukset", "", () => piirra()));
    lisaa(lohko, napit);
    return lohko;
  }
  return harjoitusNakyma(tehtavat[indeksi], indeksi, tehtavat.length, maaritys.nimi, () => {
    harjoitusIstunto.indeksi += 1;
    piirra();
  }, (osui) => { harjoitusIstunto[osui ? "oikein" : "vaarin"] += 1; });
}

/* ==========================================================================
   11. Ääntäminen
   ========================================================================== */
/* Ruotsin ääntäminen.

   Pelkkä lang = "sv-SE" ei riitä: ilman nimettyä ääntä selain käyttää
   järjestelmän oletusta, joka tällä koneella on suomalainen. Kolme muutakin
   asiaa kaataa äänivalinnan käytännössä:

   1. cancel() ja speak() samalla tikillä – WebKit pudottaa uuden lausuman
      äänivalinnan ja käyttää oletusta. Uusi lausuma siirretään omalle tikilleen.
   2. lang, joka ei täsmää valitun äänen kanssa – asetetaan lang aina äänestä.
   3. äänilista, joka ei ollut vielä valmis sivun latautuessa – ääni haetaan
      uudestaan jokaisella puhekerralla, ei vain kerran käynnistyksessä. */
let ruotsinAani = null;

function ruotsinAanet() {
  if (!window.speechSynthesis) return [];
  return (speechSynthesis.getVoices() || []).filter((a) => /^sv([-_]|$)/i.test(a.lang));
}

function valitseAani(toivottuNimi) {
  const aanet = ruotsinAanet();
  if (toivottuNimi) {
    const osuma = aanet.find((a) => a.name === toivottuNimi);
    if (osuma) return osuma;
  }
  return aanet.find((a) => /^sv[-_]se$/i.test(a.lang)) || aanet[0] || null;
}

function paivitaAanet() {
  ruotsinAani = valitseAani(edistyminen.asetukset.aaninimi);
}
if (window.speechSynthesis) {
  paivitaAanet();
  speechSynthesis.addEventListener("voiceschanged", paivitaAanet);
}

let puhuAjastin = null;
function puhu(teksti) {
  if (!window.speechSynthesis) return;
  try {
    paivitaAanet();
    clearTimeout(puhuAjastin);
    const aloita = () => {
      const puhe = new SpeechSynthesisUtterance(teksti);
      if (ruotsinAani) {
        puhe.voice = ruotsinAani;
        puhe.lang = ruotsinAani.lang;
      } else {
        puhe.lang = "sv-SE";
      }
      puhe.rate = 0.92;
      speechSynthesis.speak(puhe);
    };
    if (speechSynthesis.speaking || speechSynthesis.pending) {
      speechSynthesis.cancel();
      puhuAjastin = setTimeout(aloita, 70);
    } else {
      aloita();
    }
  } catch (virhe) { /* ääni ei ole koskaan välttämätön */ }
}
function aaninappi(teksti) {
  if (!window.speechSynthesis || !edistyminen.asetukset.aani) return null;
  const b = el("button", "kuvakenappi");
  b.type = "button";
  b.setAttribute("aria-label", "Kuuntele: " + teksti);
  lisaa(b, ikoni('<path d="M11 5 6 9H3v6h3l5 4z"/><path d="M15.5 8.5a5 5 0 0 1 0 7"/>', 19));
  b.addEventListener("click", (tapahtuma) => { tapahtuma.stopPropagation(); puhu(teksti); });
  return b;
}

const LUOKKAVARIT = {
  verbi: "var(--luokka-verbi)",
  substantiivi: "var(--luokka-substantiivi)",
  adjektiivi: "var(--luokka-adjektiivi)",
  adverbi: "var(--luokka-adverbi)",
  ilmaus: "var(--luokka-ilmaus)",
};
function luokkaVari(sanaluokka) { return LUOKKAVARIT[sanaluokka] || null; }

function osaamisenTila(sana) {
  const pari = kortitSanalla.get(sana.id);
  if (!pari) return "";
  if (pari.some(onLeech)) return "vaikea";
  if (pari.every(onValmistunut)) return "valmis";
  if (pari.some((kortti) => tila(kortti))) return "opittava";
  return "";
}

function osuukoHakuun(sana, matala) {
  if (hakusana(sana).toLowerCase().includes(matala)) return true;
  if (sana.suomi.join(", ").toLowerCase().includes(matala)) return true;
  return sana.esimerkit.some((esim) =>
    (esim.sv || "").toLowerCase().includes(matala) ||
    (esim.fi || "").toLowerCase().includes(matala));
}

function piirraSanaRivi(sana, haku) {
  const rivi = el("div", "sana-rivi");
  rivi.id = "sana-" + sana.id;
  const merkki = el("i", "osaaminen");
  const tilanne = osaamisenTila(sana);
  if (tilanne) merkki.dataset.tila = tilanne;
  merkki.title = { opittava: "Opi-vaiheessa", valmis: "Valmistunut", vaikea: "Vaikea sana" }[tilanne] || "Ei aloitettu";
  lisaa(rivi, merkki);

  const sisus = el("div", "sisus");
  const otsikko = el("div", "sv");
  otsikko.appendChild(korostaOsumat(hakusana(sana), haku));
  if (sana.yo) lisaa(otsikko, yoMerkki());
  if (sana.rektio) lisaa(otsikko, el("span", "lippu rektio", sana.rektio));
  if (sana.luokka) {
    const lippu = el("span", "lippu", sana.luokka);
    const vari = luokkaVari(sana.sanaluokka);
    if (vari) {
      lippu.dataset.luokkavari = sana.sanaluokka;
      lippu.style.setProperty("--luokkavari", vari);
      lippu.title = sana.sanaluokka;
    }
    lisaa(otsikko, lippu);
  }
  lisaa(sisus, otsikko);

  const kaannos = el("div", "fi");
  kaannos.appendChild(korostaOsumat(sana.suomi.join(", "), haku));
  const pari = sana.vastakohta && sanatTunnuksella.get(sana.vastakohta);
  if (pari) lisaa(kaannos, el("span", "vastakohta", "↔ " + pari.ruotsi));
  lisaa(sisus, kaannos);

  if (sana.esimerkit.length) lisaa(sisus, esimerkkiLista(sana.esimerkit));
  lisaa(rivi, sisus);
  const aani = aaninappi(sana.ruotsi);
  if (aani) lisaa(rivi, aani);
  return rivi;
}

/* Muuttaa tekstissä olevat luku- ja alalukuviittaukset ("ks. 7.4") linkeiksi. */
function linkitaViittaukset(teksti) {
  const pala = document.createDocumentFragment();
  const kuvio = /\b\d+\.\d+\b/g;
  let alku = 0, osuma;
  while ((osuma = kuvio.exec(teksti)) !== null) {
    const kohde = lukuAnkkurit.get(osuma[0]);
    if (!kohde) continue;
    if (osuma.index > alku) {
      pala.appendChild(document.createTextNode(teksti.slice(alku, osuma.index)));
    }
    const linkki = el("button", "lukulinkki", osuma[0]);
    linkki.type = "button";
    linkki.title = kohde.otsikko;
    linkki.addEventListener("click", () => vieriKohtaan(kohde.id));
    pala.appendChild(linkki);
    alku = osuma.index + osuma[0].length;
  }
  pala.appendChild(document.createTextNode(teksti.slice(alku)));
  return pala;
}

function piirraKohta(kohta, haku) {
  switch (kohta.tyyppi) {
    case "sana": return piirraSanaRivi(kohta, haku);
    case "teksti": return lisaa(el("p", "teksti"), linkitaViittaukset(kohta.teksti));
    case "otsikko": return el("h4", "valiotsikko", kohta.teksti);
    case "korjaus": {
      const solmu = el("div", "korjaus");
      lisaa(solmu, el("b", null, "Korjaus: "));
      solmu.appendChild(linkitaViittaukset(kohta.teksti));
      return solmu;
    }
    case "huomio": return lisaa(el("div", "huomio"), linkitaViittaukset(kohta.teksti));
    case "muistilista": return lisaa(el("div", "muistilista"), linkitaViittaukset(kohta.teksti));
    case "esimerkki": return esimerkkiLista(kohta.esimerkit);
    default: return null;
  }
}

function alaluvunSanat(alaluku) {
  return alaluku.sisalto.filter((k) => k.tyyppi === "sana" && kelpaaKortiksi(k));
}
function luvunSanat(luku) {
  return luku.alaluvut.flatMap(alaluvunSanat);
}

/* Harjoittele-nappi lukujen ja alalukujen otsikoissa. */
function harjoitusNappi(otsikko, sanat) {
  if (sanat.length < 3) return null;
  const b = el("button", "harjoita", "Harjoittele");
  b.type = "button";
  b.setAttribute("aria-label", "Harjoittele: " + otsikko);
  b.addEventListener("click", (tapahtuma) => {
    tapahtuma.stopPropagation();
    avaaHarjoitusvalinta(otsikko, sanat);
  });
  return b;
}

function naytaTeoria() {
  const juuri = document.createDocumentFragment();
  const haku = teoriaHaku.trim();

  if (haku.length >= 2) {
    const matala = haku.toLowerCase();
    let osumia = 0;
    for (const luku of sanasto.luvut) {
      for (const alaluku of luku.alaluvut) {
        const osuvat = alaluku.sisalto.filter((kohta) =>
          kohta.tyyppi === "sana" && osuukoHakuun(kohta, matala));
        if (!osuvat.length) continue;
        osumia += osuvat.length;
        lisaa(juuri, el("h3", "alaluku t-vali", (alaluku.otsikko || luku.otsikko)));
        for (const sana of osuvat) lisaa(juuri, hakuosuma(sana, haku));
      }
    }
    if (!osumia) {
      lisaa(juuri, tyhjaNakyma("Ei osumia", `Haulla “${haku}” ei löytynyt sanoja.`, null, "○"));
    } else {
      const laskuri = el("p", "t-nano haalein", osumia + " osumaa");
      juuri.insertBefore(laskuri, juuri.firstChild);
    }
    return juuri;
  }

  for (const kohta of sanasto.johdanto) {
    const solmu = piirraKohta(kohta, "");
    if (solmu) lisaa(juuri, solmu);
  }

  const selite = el("div", "selite");
  for (const [sanaluokka, vari] of Object.entries(LUOKKAVARIT)) {
    const kohta = el("span");
    const merkki = el("i");
    merkki.style.setProperty("--luokkavari", vari);
    lisaa(kohta, merkki, document.createTextNode(sanaluokka));
    lisaa(selite, kohta);
  }
  lisaa(juuri, selite);

  const sanojaYhteensa = sanasto.luvut.reduce((summa, luku) => summa + luku.alaluvut.reduce(
    (a, alaluku) => a + alaluku.sisalto.filter((k) => k.tyyppi === "sana").length, 0), 0);
  lisaa(juuri, osastonOtsikko(
    { nimi: "Luvut", vari: "var(--korostus-kirkas)", kuvake: KUVAKKEET.muodot }, sanojaYhteensa));

  const sisallys = el("div", "rivilista sisallys-luvut");
  for (const luku of sanasto.luvut) {
    const sanoja = luku.alaluvut.reduce(
      (summa, a) => summa + a.sisalto.filter((k) => k.tyyppi === "sana").length, 0);
    if (!sanoja && !luku.alaluvut.length) continue;
    const nimetytAlaluvut = luku.alaluvut.filter((a) => a.otsikko);
    const avattava = nimetytAlaluvut.length > 1;
    const auki = teoriaAuki.has(luku.otsikko);

    const rivi = el("button", "rivi");
    rivi.type = "button";
    const numero = (luku.otsikko.match(/^(\d+)\s/) || [])[1];
    const nimi = numero ? luku.otsikko.slice(numero.length + 1) : luku.otsikko;
    /* Sama tunnus kuin matematiikan sisällyksessä: värillinen teksti, ei
       laattaa. Aineiden sisällysluettelot ovat saman kirjan sivuja. */
    const merkki = el("span", "lukutunnus", numero || "·");
    merkki.style.setProperty("--laatanvari", lukuVari(luku.otsikko));
    lisaa(rivi, merkki);
    const kasvaa = el("div", "kasvaa");
    lisaa(kasvaa, el("div", "t-vali", nimi));
    lisaa(rivi, kasvaa, el("span", "maara t-pieni", String(sanoja)));
    if (avattava) {
      const nuoli = ikoni('<path d="m9 6 6 6-6 6"/>', 18);
      nuoli.classList.add("sisallysnuoli");
      nuoli.dataset.auki = auki ? "kylla" : "ei";
      lisaa(rivi, nuoli);
      rivi.setAttribute("aria-expanded", String(auki));
    }
    // Monialalukuinen luku avautuu; yhden alaluvun luku vie suoraan perille.
    rivi.addEventListener("click", () => {
      if (!avattava) { vieriKohtaan(lukuTunniste(luku.otsikko)); return; }
      if (auki) teoriaAuki.delete(luku.otsikko);
      else teoriaAuki.add(luku.otsikko);
      piirraSisalto();
    });
    lisaa(sisallys, rivi);

    if (avattava && auki) {
      const lista = el("div", "sisallys-alaluvut");
      for (const alaluku of nimetytAlaluvut) {
        const maara = alaluku.sisalto.filter((k) => k.tyyppi === "sana").length;
        const alarivi = el("button", "alalukurivi");
        alarivi.type = "button";
        lisaa(alarivi, el("span", null, alaluku.otsikko));
        if (maara) lisaa(alarivi, el("span", "maara t-pieni", String(maara)));
        alarivi.addEventListener("click", () => {
          // Suljetaan ennen vieritystä: sisällys kutistuu, joten kohteen
          // paikka muuttuu. Jos vierittäisi ensin, se osuisi väärään kohtaan.
          teoriaAuki.delete(luku.otsikko);
          piirraSisalto();
          vieriKohtaan(lukuTunniste(alaluku.otsikko));
        });
        lisaa(lista, alarivi);
      }
      lisaa(sisallys, lista);
    }
  }
  /* Sanakori on sanaston viimeinen luku: lajittelematta jääneet sanat
     kuuluvat sanastoon, mutta eivät kuratoidun aineiston sekaan. */
  lisaa(sisallys, sanakorinSisallysrivi());
  lisaa(juuri, sisallys);

  for (const luku of sanasto.luvut) {
    const vari = lukuVari(luku.otsikko);
    const otsikko = el("h2", "luku t-otsikko");
    otsikko.id = lukuTunniste(luku.otsikko);
    if (vari) otsikko.style.setProperty("--luokkavari", vari);
    lisaa(otsikko, varineliö(vari), el("span", "kasvaa", luku.otsikko));
    const lukunappi = harjoitusNappi(luku.otsikko, luvunSanat(luku));
    if (lukunappi) lisaa(otsikko, lukunappi);
    lisaa(juuri, otsikko);
    for (const alaluku of luku.alaluvut) {
      if (alaluku.otsikko) {
        const rivi = el("h3", "alaluku t-vali");
        rivi.id = lukuTunniste(alaluku.otsikko);
        lisaa(rivi, varineliö(vari), el("span", null, alaluku.otsikko));
        const alanappi = harjoitusNappi(alaluku.otsikko, alaluvunSanat(alaluku));
        if (alanappi) lisaa(rivi, alanappi);
        lisaa(juuri, rivi);
      }
      for (const kohta of alaluku.sisalto) {
        const solmu = piirraKohta(kohta, "");
        if (solmu) lisaa(juuri, solmu);
      }
    }
  }
  lisaa(juuri, sanakorinOsio());
  return juuri;
}

/* Hakutulos on pikakulku: klikkaus vie sanan omalle paikalleen teorialistaan,
   jossa näkyvät myös ympäröivä alaluku, esimerkit ja naapurisanat. */
function hakuosuma(sana, haku) {
  const rivi = piirraSanaRivi(sana, haku);
  rivi.classList.add("osuma");
  rivi.setAttribute("role", "button");
  rivi.tabIndex = 0;
  rivi.title = "Näytä teoriassa";
  const avaa = () => naytaTeoriassa(sana);
  rivi.addEventListener("click", avaa);
  rivi.addEventListener("keydown", (tapahtuma) => {
    if (tapahtuma.key !== "Enter" && tapahtuma.key !== " ") return;
    tapahtuma.preventDefault();
    avaa();
  });
  return rivi;
}

function naytaTeoriassa(sana) {
  teoriaHaku = "";
  teoriaKohdistus = sana.id;
  if (valilehti === "teoria") { piirra(); return; }
  vaihdaValilehti("teoria");
}

/* ==========================================================================
   14. Suodatin ja asetukset
   ========================================================================== */
function suodatetutSanat() {
  const suodatin = edistyminen.asetukset.suodatin;
  if (!suodatin) return kaikkiSanat;
  if (suodatin.tyyppi === "yo") return kaikkiSanat.filter((s) => s.yo);
  if (suodatin.tyyppi === "luku") return kaikkiSanat.filter((s) => s._luku === suodatin.arvo);
  if (suodatin.tyyppi === "sanaluokka") return kaikkiSanat.filter((s) => s.sanaluokka === suodatin.arvo);
  return kaikkiSanat;
}
function suodattimenNimi() {
  const suodatin = edistyminen.asetukset.suodatin;
  if (!suodatin) return "Koko sanasto";
  return suodatin.tyyppi === "yo" ? "★ yo-sanat" : suodatin.arvo;
}

/* Ruotsin omat asetusrivit. Moottori piirtää aineen valinnan ja
   versionumeron tämän ympärille. */
function ruotsinAsetukset(sisus, sulje) {
  /* Harjoittelun rajaus poistettiin: yhden kategorian treeni aloitetaan
     Teorian Harjoittele-napista, joka antaa sanat suoraan. Vanha rajaus
     nollataan, ettei se jää päälle ilman säädintä jolla sen saisi pois. */
  if (edistyminen.asetukset.suodatin) {
    edistyminen.asetukset.suodatin = null;
    tallenna();
  }

  /* Vaikeustaso */
  lisaa(sisus, kytkinrivi(
    "Näytä taivutusluokka",
    "Piilota, kun haluat hakea muodot muistista.",
    edistyminen.asetukset.naytaLuokka,
    (arvo) => { edistyminen.asetukset.naytaLuokka = arvo; tallenna(); piirra(); }));

  /* Ääni */
  if (window.speechSynthesis) {
    lisaa(sisus, kytkinrivi(
      "Ääntämisnappi sanojen vieressä", null,
      edistyminen.asetukset.aani,
      (arvo) => { edistyminen.asetukset.aani = arvo; tallenna(); piirra(); }));
    const aanet = ruotsinAanet();
    if (aanet.length) {
      const valinta = el("div", "pino-tiivis");
      lisaa(valinta, el("p", "t-nano haalein", "Ruotsin ääni"));
      const valikko = el("select", "kentta");
      for (const aani of aanet) {
        const kohta = el("option", null, aani.name + " (" + aani.lang + ")");
        kohta.value = aani.name;
        if (ruotsinAani && aani.name === ruotsinAani.name) kohta.selected = true;
        lisaa(valikko, kohta);
      }
      valikko.addEventListener("change", () => {
        edistyminen.asetukset.aaninimi = valikko.value;
        paivitaAanet();
        tallenna();
        puhu("Jag talar svenska");
      });
      lisaa(valinta, valikko);
      lisaa(valinta, nappi("Kokeile ääntä", "leve", () => puhu("Jag undviker att svara")));
      lisaa(valinta, el("p", "t-pieni haalea",
        aanet.length > 1
          ? "Useampi ruotsin ääni asennettuna. Valitse se, joka kuulostaa parhaalta."
          : "Vain yksi ruotsin ääni asennettuna. Parempilaatuisia saa macOS:n " +
            "Järjestelmäasetukset → Käyttöapu → Puhuttu sisältö → Järjestelmän ääni → " +
            "Hallitse ääniä → Ruotsi."));
      lisaa(sisus, valinta);
    } else {
      lisaa(sisus, el("p", "t-pieni haalea",
        "Ruotsin ääntä ei ole asennettuna, joten lausuminen menee suomalaisittain. " +
        "macOS: Järjestelmäasetukset → Käyttöapu → Puhuttu sisältö → Järjestelmän ääni → " +
        "Hallitse ääniä → Ruotsi. iOS: Asetukset → Käyttöapu → Puhuttu sisältö → Äänet → Ruotsi."));
    }
  }

  /* Varmuuskopiot omana näkymänään */
  const kopiorivi = el("button", "rivi");
  kopiorivi.type = "button";
  const kopiokasvaa = el("div", "kasvaa");
  lisaa(kopiokasvaa, el("div", "t-vali", "Varmuuskopiot"));
  lisaa(kopiokasvaa, el("div", "t-pieni haalea", "Vie ja palauta edistyminen"));
  const kopionuoli = ikoni('<path d="m9 6 6 6-6 6"/>', 18);
  kopionuoli.classList.add("nuoli");
  lisaa(kopiorivi, kopiokasvaa, kopionuoli);
  kopiorivi.addEventListener("click", () => { sulje(); avaaVarmuuskopiot(); });
  lisaa(sisus, kopiorivi);

  /* Vaikeat sanat */
  const vaikeat = kortit.filter(onLeech);
  if (vaikeat.length) {
    const lohko = el("div", "pino-tiivis");
    lisaa(lohko, el("p", "t-nano haalein", `Vaikeat sanat (${vaikeat.length})`));
    lisaa(lohko, el("p", "t-pieni haalea",
      "Väärin vähintään viisi kertaa. Kokeile esimerkkilausetta tai muistisääntöä."));
    const nahdyt = new Set();
    for (const kortti of vaikeat.slice(0, 12)) {
      if (nahdyt.has(kortti.sana.id)) continue;
      nahdyt.add(kortti.sana.id);
      const rivi = el("button", "rivi");
      rivi.type = "button";
      const kasvaa = el("div", "kasvaa");
      lisaa(kasvaa, el("div", "t-vali", kortti.sana.ruotsi));
      lisaa(kasvaa, el("div", "t-pieni haalea", kortti.sana.suomi.join(", ")));
      lisaa(rivi, kasvaa, el("span", "maara t-pieni", (tila(kortti)?.virheita || 0) + " virhettä"));
      rivi.addEventListener("click", () => { sulje(); naytaTeoriassa(kortti.sana); });
      lisaa(lohko, rivi);
    }
    lisaa(sisus, lohko);
  }

  /* Virheloki */
  if (edistyminen.virheloki.length) {
    const lohko = el("div", "pino-tiivis");
    lisaa(lohko, el("p", "t-nano haalein", "Viimeisimmät virheet"));
    for (const virhe of edistyminen.virheloki.slice(0, 12)) {
      const rivi = el("div", "sana-rivi");
      const sisus2 = el("div", "sisus");
      const yla = el("div", "t-pieni");
      lisaa(yla, el("del", null, virhe.kirjoitettu || "(tyhjä)"));
      lisaa(yla, el("span", null, "  →  "));
      lisaa(yla, el("b", null, virhe.oikea));
      lisaa(sisus2, yla);
      lisaa(sisus2, el("div", "t-nano haalein", virhe.sana + " · " + virhe.suunta));
      lisaa(rivi, sisus2);
      lisaa(lohko, rivi);
    }
    lisaa(sisus, lohko);
  }

  /* Nollaus */
  const nollaus = nappi("Nollaa kaikki edistyminen", "", () => {
    if (!confirm("Tämä poistaa kaikki laatikot, virhelokin ja välitoiston tiedot. Ei voi perua.")) return;
    edistyminen = oletusEdistyminen();
    oppiIstunto = kertausIstunto = harjoitusIstunto = null;
    tallenna(); sulje(); piirra();
  });
  nollaus.style.color = "var(--vaarin)";
  lisaa(sisus, nollaus);

  /* Tilastot */
  const valmiit = kortit.filter(onValmistunut).length;
  const aloitetut = kortit.filter((k) => tila(k)).length;
  lisaa(sisus, el("p", "t-nano haalein",
    `${kortit.length} korttia · ${aloitetut} aloitettua · ${valmiit} välitoistossa`));
}

function avaaVarmuuskopiot() {
  avaaLevy("Varmuuskopiot", (sisus, sulje) => {

    /* --- Vie --- */
    const vienti = osio("Vie edistyminen",
      "Edistyminen elää vain tämän selaimen muistissa ja katoaa, jos selaimen tiedot " +
      "tyhjennetään. Ota kopio silloin tällöin.");
    const vientiViesti = el("p", "t-pieni haalea");
    const vientiLaatikko = tekstilaatikko(JSON.stringify(edistyminen), true, 4);
    const vientiNapit = el("div", "napit");
    lisaa(vientiNapit, nappi("Vie tiedostoon", "ensisijainen", () => {
      vientiViesti.textContent = vieEdistyminen()
        ? "Tiedosto tallennettu." : "Lataus ei onnistunut – kopioi teksti alta.";
    }));
    lisaa(vientiNapit, nappi("Kopioi", "", () => {
      vientiLaatikko.select();
      kopioiLeikepoydalle(vientiLaatikko.value, (v) => { vientiViesti.textContent = v; });
    }));
    lisaa(vienti, vientiNapit, vientiLaatikko, vientiViesti);
    lisaa(sisus, vienti);

    /* --- Palauta --- */
    const palautus = osio("Palauta varmuuskopiosta",
      "Korvaa kaiken nykyisen edistymisen. Liitä varmuuskopion teksti tai valitse tiedosto.");
    const palautusViesti = el("p", "t-pieni haalea");
    const palautusLaatikko = tekstilaatikko("", false, 4);
    palautusLaatikko.placeholder = "Liitä varmuuskopion JSON tähän";
    const tiedosto = el("input");
    tiedosto.type = "file";
    tiedosto.accept = "application/json,.json";
    tiedosto.style.display = "none";
    const palautaTeksti = (teksti) => {
      try {
        tuoEdistyminen(teksti);
        rakennaSanastoUudelleen();
        sulje();
        piirra();
        ilmoita("Edistyminen palautettu.");
      } catch (virhe) {
        palautusViesti.textContent = "Ei onnistunut: " + virhe.message;
      }
    };
    tiedosto.addEventListener("change", async () => {
      const valittu = tiedosto.files?.[0];
      if (valittu) palautaTeksti(await valittu.text());
    });
    const palautusNapit = el("div", "napit");
    lisaa(palautusNapit, nappi("Palauta liitetystä", "", () => {
      if (!palautusLaatikko.value.trim()) { palautusViesti.textContent = "Laatikko on tyhjä."; return; }
      if (confirm("Tämä korvaa kaiken nykyisen edistymisen. Jatketaanko?")) palautaTeksti(palautusLaatikko.value);
    }));
    lisaa(palautusNapit, nappi("Tuo tiedostosta", "", () => tiedosto.click()));
    lisaa(palautus, palautusLaatikko, palautusNapit, palautusViesti, tiedosto);
    lisaa(sisus, palautus);

  });
}

/* ==========================================================================
   15. Navigaatio ja piirto
   ========================================================================== */
/* ==========================================================================
   Tilanne

   Ruotsin koe on kirjoitettu, joten tämä sivu ei ole edistymismittari vaan
   muistutus. Se kertoo mitä ruotsiin meni ja kääntää katseen kahteen
   jäljellä olevaan aineeseen – niiden laskurit luetaan rekisteristä, joten
   ne pysyvät oikeina ilman että päivämääriä kirjoitetaan tänne.
   ========================================================================== */
function ruotsinKoonti() {
  const juuri = el("div", "yo-sivu");

  const valmiit = kortit.filter(onValmistunut).length;
  const aloitetut = kortit.filter((k) => tila(k)).length;
  const sanoja = new Set(kortit.map((k) => k.sana.id)).size;
  const virheita = (edistyminen.virheloki || []).length;

  const karki = el("div", "ruotsi-valmis");
  lisaa(karki, el("span", "yo-silmakulma", "Ruotsi, keskipitkä"));
  const otsikko = el("h1", "yo-laskuri");
  lisaa(otsikko, el("span", null, "Kirjoitettu"));
  lisaa(otsikko, el("span", "ruotsi-valmis-merkki", "✓"));
  lisaa(karki, otsikko);
  lisaa(karki, el("p", "yo-pieni yo-haalea",
    "Tämä aine on pulkassa. Sanasto jää tänne kertausta varten, mutta "
    + "työ siirtyy muualle."));
  lisaa(juuri, karki);

  /* Luvut ovat todiste eivätkä tavoite: ne kertovat, että sama tekeminen
     on jo kerran viety maaliin. */
  const luvut = el("div", "yo-luvut");
  lisaa(luvut, yoLuku("Sanoja", String(sanoja), "sanastossa"));
  lisaa(luvut, yoLuku("Aloitettu", String(aloitetut), "korttia"));
  lisaa(luvut, yoLuku("Välitoistossa", String(valmiit), "osattu ja kypsynyt"));
  lisaa(luvut, yoLuku("Virheitä korjattu", String(virheita), "lokissa"));
  lisaa(juuri, luvut);

  const tsemppi = el("div", "yo-kortti");
  lisaa(tsemppi, el("h2", "yo-kortin-otsikko", "Sama uudestaan, kaksi kertaa"));
  /* Lause taipuu lukujen mukaan: tällä laitteella kertaus on voitu tehdä
     toisaalla, eikä tyhjä laskuri saa väittää ettei työtä tehty. */
  lisaa(tsemppi, el("p", "yo-teksti", aloitetut
    ? `Ruotsiin meni ${sanoja} sanaa ja ${aloitetut} aloitettua korttia. `
      + "Se ei ollut lahjakkuutta vaan toistoa, ja toisto siirtyy aineesta "
      + "toiseen. Englanti ja pitkä matematiikka ovat samassa asennossa, "
      + "jossa ruotsi oli: paljon jäljellä, aikaa vielä riittävästi."
    : `Ruotsin sanastossa on ${sanoja} sanaa, ja koe on takana. `
      + "Se ei ollut lahjakkuutta vaan toistoa, ja toisto siirtyy aineesta "
      + "toiseen. Englanti ja pitkä matematiikka ovat samassa asennossa, "
      + "jossa ruotsi oli: paljon jäljellä, aikaa vielä riittävästi."));
  lisaa(juuri, tsemppi);

  lisaa(juuri, ruotsinSeuraavatAineet());
  return juuri;
}

/* Muut aineet laskureineen. Aine tietää itse kokeensa päivän, joten tämä
   ei toista sitä – näin mikään ei jää jälkeen, jos päivä muuttuu. */
function ruotsinSeuraavatAineet() {
  const lohko = el("div", "yo-kortti");
  lisaa(lohko, el("h2", "yo-kortin-otsikko", "Seuraavaksi"));

  const muut = AINEET.filter((m) => m.id !== "ruotsi" && m.laskuri && m.laskuri.paiva)
    .sort((a, b) => a.laskuri.paiva - b.laskuri.paiva);
  if (!muut.length) {
    lisaa(lohko, el("p", "yo-haalea", "Muita kokeita ei ole merkitty."));
    return lohko;
  }

  for (const moduuli of muut) {
    const paivia = Math.ceil((moduuli.laskuri.paiva.getTime() - Date.now()) / 86400000);
    const rivi = el("button", "yo-rivi");
    rivi.type = "button";
    rivi.dataset.aine = moduuli.id;
    lisaa(rivi, moduuli.lippu ? lippulaatta(moduuli.lippu) : tunnuslaatta(moduuli));

    const paa = el("div", "yo-rivi-paa");
    lisaa(paa, el("span", "yo-rivi-otsikko", moduuli.nimi));
    lisaa(paa, el("span", "yo-haalea yo-pieni",
      `${moduuli.laskuri.nimi} · ${moduuli.laskuri.paiva.toLocaleDateString("fi-FI")}`));
    lisaa(rivi, paa);

    const meta = el("div", "yo-rivi-meta");
    const merkki = el("span", "palkin-laskuri", `${paivia} pv`);
    lisaa(meta, merkki);
    lisaa(rivi, meta);

    rivi.addEventListener("click", () => vaihdaAine(moduuli.id));
    lisaa(lohko, rivi);
  }

  lisaa(lohko, el("p", "t-nano haalein",
    "Hyvä arvosana syntyy samalla tavalla kuin ruotsissa: vähän joka päivä, "
    + "eikä paljon viimeisellä viikolla."));
  return lohko;
}

const VALILEHDET = [
  /* Yksi Opi: erääntyneet ja uudet samalla sivulla. Merkkipallo kertoo
     erääntyneiden määrän, koska se on se luku, joka vaatii toimimaan. */
  { id: "koonti", nimi: "Tilanne", piirra: ruotsinKoonti, levea: true, omaOtsikko: true,
    kuvake: '<path d="M4 19.5h16"/><rect x="5.5" y="11" width="3.4" height="6" rx="1"/>'
            + '<rect x="10.3" y="7" width="3.4" height="10" rx="1"/>'
            + '<rect x="15.1" y="13" width="3.4" height="4" rx="1"/>' },
  /* Opi ei ole palkissa: koko sanaston läpikäyntiä ei käytetä, vaan
     harjoittelu aloitetaan teoriasta yksi kategoria kerrallaan. Näkymä on
     yhä olemassa ja sinne pääsee Teorian Harjoittele-napista. */
  { id: "opi", nimi: "Opi", piirra: naytaOpi, piilossa: true,
    merkki: () => kortit.filter(erääntyy).length,
    kuvake: '<path d="M12 20.6v-6.8"/><path d="M12 13.8c0-3.1 2.3-5.4 5.4-5.4 0 3.1-2.3 5.4-5.4 5.4z"/><path d="M12 16c0-2.6-2-4.6-4.6-4.6 0 2.6 2 4.6 4.6 4.6z"/>' },
  { id: "harjoitukset", nimi: "Treeni", piirra: naytaHarjoitukset,
    kuvake: '<circle cx="6.4" cy="7.9" r="3"/><path d="M12 7.9h8.4"/><circle cx="6.4" cy="16.1" r="3"/><path d="m5.2 16.1 .9 .9 1.3-1.6" stroke-width="1.5"/><path d="M12 16.1h8.4"/>' },
  { id: "teoria", nimi: "Sanasto", piirra: naytaTeoria,
    haku: true, hakuVihje: "Hae ruotsista tai suomesta",
    kuvake: '<path d="M4 5.5A1.5 1.5 0 0 1 5.5 4H19v16H5.5A1.5 1.5 0 0 1 4 18.5z"/><path d="M8 8.5h7M8 12h7M8 15.5h4"/>' },
];
/* ==========================================================================
   Moduulin rekisteröinti
   ========================================================================== */

/* Mihin paluunuoli vie ruotsin omista tiloista. Harjoitusistunnon paluun
   hoitaa moottori, koska se on sama kaikille aineille. */
function ruotsinPaluu() {
  if (valilehti === "opi" && oppiIstunto) {
    return () => { oppiIstunto = null; piirra(); };
  }
  if (valilehti === "opi") {
    if (kertausIstunto) {
      const lahde = kertausIstunto.lahde;
      return () => {
        kertausIstunto = null;
        if (lahde) avaaHarjoitusvalinta(lahde.otsikko, lahde.sanat);
        else piirra();
      };
    }
    if (harjoitusValinta) {
      return () => { harjoitusValinta = null; vaihdaValilehti("teoria"); };
    }
  }
  return null;
}

rekisteroiAine({
  id: "ruotsi",
  nimi: "Ruotsi",
  kuvaus: "Sanasto, kielioppi ja kuusi harjoitustyyppiä",
  vari: "var(--luokka-verbi)",
  /* Etusivulla aine tunnistetaan lipusta; kuvake jää varalle, jos lippu
     joskus osoittautuu vääräksi tavaksi merkitä kieltä. */
  lippu: "ruotsi",
  /* Ruotsin koe on jo kirjoitettu, joten laskuria ei ole: merkki kertoo
     sen sijaan, että koe on tehty. */
  laskuri: { nimi: "Ruotsi, keskipitkä", tehty: true },
  kuvake: '<path d="M20.5 13.4a2.5 2.5 0 0 1-2.5 2.5H9.2L4.5 19.5V6.5A2.5 2.5 0 0 1 7 4h11a2.5 2.5 0 0 1 2.5 2.5z"/>'
        + '<path d="M8.8 8.5h7.4"/><path d="M8.8 11.6h4.4"/>',
  tallennusavain: AVAIN,
  aineisto: "sanasto.json",
  latausvirhe: "Sanastoa ei saatu ladattua",
  latausteksti: "Ladataan ruotsin sanastoa…",
  oletusValilehti: "koonti",
  valilehdet: VALILEHDET,
  kohdistusEtuliite: "sana-",

  valmistele(data) {
    sanasto = data;
    lataaEdistyminen();
    rakennaSanastoUudelleen();
  },

  rakenne: () => sanasto,
  paluuToiminto: ruotsinPaluu,
  asetukset: ruotsinAsetukset,

  palkinOtsikko(lehti) {
    if (harjoitusValinta) return harjoitusValinta.otsikko;
    if (kertausIstunto && kertausIstunto.otsikko) {
      return kertausIstunto.otsikko
        + (kertausIstunto.tilanNimi ? " · " + kertausIstunto.tilanNimi : "");
    }
    if (edistyminen.asetukset.suodatin) return lehti.nimi + " · " + suodattimenNimi();
    return null;
  },

  istunnossa: () => Boolean(oppiIstunto || kertausIstunto || harjoitusValinta),

  nollaaIstunnot() { oppiIstunto = kertausIstunto = null; harjoitusValinta = null; },

  sanaMerkki: (sana) => (sana && sana.yo ? yoMerkki() : null),
  aaninappi: (teksti) => aaninappi(teksti),
  kortitTehtavalle: (tehtava) => kortitSanalla.get(tehtava.sana.id) || [],
  lisatieto: (tehtava) => taivutusMuodot(tehtava.sana),
  teoriaLinkki: (sana) => teoriaLinkki(sana),
});
