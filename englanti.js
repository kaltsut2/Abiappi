"use strict";

/* ==========================================================================
   Englannin moduuli – sanat, kuusi harjoitustyyppiä ja englannin ääntäminen.

   Kaikki tässä tiedostossa tuntee sanan rakenteen: englanti, suomi, taivutus,
   partikkeli. Moottori ei tunne mitään näistä. Vaatii moottori.js:n ladatuksi
   ensin.

   Rakenne seuraa ruotsin moduulia, koska opiskelutapa on sama. Ero on siinä,
   mitä kielestä kysytään: ruotsissa suku ja taivutusluokka, englannissa
   epäsäännölliset muodot, rektiot ja fraasiverbit.

   Koko tiedosto on funktiolausekkeen sisällä, koska ruotsin moduuli käyttää
   samoja nimiä globaalissa näkyvyysalueessa. Moottorin nimet (el, lisaa,
   edistyminen, piirra, …) näkyvät tänne sisään normaalisti.
   ========================================================================== */
(function () {

/* ==========================================================================
   3. Sanasto ja korttien johtaminen
   ========================================================================== */
const SUUNNAT = { ENFI: "en→fi", FIEN: "fi→en" };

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

/* ==========================================================================
   3b. Omat sanat – JSONilla lisätyt, localStoragessa elävät sanat
   --------------------------------------------------------------------------
   Sanasto itse on kiinteä tiedosto repossa. Omat sanat ovat sen päälle tuleva
   kerros: ne sijoitetaan samaan lukurakenteeseen joka latauksella, joten ne
   näkyvät Teoriassa oikeassa kohdassa ja tuottavat kortteja kuten muutkin.
   ========================================================================== */
const OMA_ETULIITE = "oma-";

/* Hyväksyy kolme muotoa: koko dokumentin (\{luvut: […]\}), listan sanoja tai
   yhden sanan. Näin sanastodumpin tuloste kelpaa sellaisenaan. */
function jasennaSanaSyote(teksti) {
  const data = JSON.parse(teksti);
  const kerätyt = [];
  if (data && Array.isArray(data.luvut)) {
    for (const luku of data.luvut) {
      for (const alaluku of luku.alaluvut || []) {
        for (const kohta of alaluku.sisalto || []) {
          if (kohta && kohta.tyyppi === "sana") {
            kerätyt.push(Object.assign({
              kategoria: luku.otsikko, alakategoria: alaluku.otsikko,
            }, kohta));
          }
        }
      }
    }
  } else if (Array.isArray(data)) {
    kerätyt.push(...data);
  } else if (data && typeof data === "object") {
    kerätyt.push(data);
  }
  return kerätyt.map(normalisoiOmaSana).filter(Boolean);
}

function normalisoiOmaSana(raaka) {
  if (!raaka || typeof raaka !== "object") return null;
  const englanti = String(raaka.englanti ?? raaka.en ?? "").trim();
  let suomi = raaka.suomi ?? raaka.fi ?? [];
  if (typeof suomi === "string") suomi = suomi.split(",").map((o) => o.trim());
  suomi = (Array.isArray(suomi) ? suomi : []).map((o) => String(o).trim()).filter(Boolean);
  if (!englanti || !suomi.length) return null;

  let taivutus = raaka.taivutus ?? [];
  if (typeof taivutus === "string") taivutus = taivutus.split(",").map((o) => o.trim());
  const esimerkit = (Array.isArray(raaka.esimerkit) ? raaka.esimerkit : [])
    .map((e) => ({ en: e && e.en ? String(e.en) : null, fi: e && e.fi ? String(e.fi) : null }))
    .filter((e) => e.en);

  return {
    tyyppi: "sana",
    id: OMA_ETULIITE + Math.random().toString(36).slice(2, 9),
    sanaluokka: raaka.sanaluokka || "ilmaus",
    englanti,
    suomi,
    taivutus: (Array.isArray(taivutus) ? taivutus : []).map(String).filter(Boolean),
    luokka: raaka.luokka ?? null,
    kategoria: raaka.kategoria ?? null,
    alakategoria: raaka.alakategoria ?? null,
    valiotsikko: null,
    vastakohta: null,
    rektio: raaka.rektio ?? null,
    esimerkit,
    muistiinpano: raaka.muistiinpano ?? null,
    paallekkainen: false,
    oma: true,
  };
}

const OMA_LUKU = "Omat sanat";

/* Sijoittaa sanan lukurakenteeseen: olemassa olevaan alalukuun jos nimi
   täsmää, muuten omaan lukuunsa. Palauttaa alaluvun otsikon. */
function sijoitaSana(sana) {
  const etsiLuku = (otsikko) => sanasto.luvut.find((l) => l.otsikko === otsikko);
  let luku = sana.kategoria ? etsiLuku(sana.kategoria) : null;
  let alaluku = null;
  if (luku && sana.alakategoria) {
    alaluku = luku.alaluvut.find((a) => a.otsikko === sana.alakategoria);
  }
  if (!alaluku && sana.alakategoria) {
    for (const l of sanasto.luvut) {
      const osuma = l.alaluvut.find((a) => a.otsikko === sana.alakategoria);
      if (osuma) { luku = l; alaluku = osuma; break; }
    }
  }
  if (!alaluku) {
    luku = etsiLuku(OMA_LUKU);
    if (!luku) { luku = { otsikko: OMA_LUKU, alaluvut: [] }; sanasto.luvut.push(luku); }
    const nimi = sana.alakategoria || "Lisätyt sanat";
    alaluku = luku.alaluvut.find((a) => a.otsikko === nimi);
    if (!alaluku) { alaluku = { otsikko: nimi, sisalto: [] }; luku.alaluvut.push(alaluku); }
  }
  alaluku.sisalto.push(sana);
  sana.kategoria = luku.otsikko;
  sana.alakategoria = alaluku.otsikko;
  return alaluku.otsikko;
}

function poistaOmatSanat(idt) {
  const poistettavat = new Set(idt);
  if (!poistettavat.size) return 0;
  for (const id of poistettavat) {
    for (const kortti of kortitSanalla.get(id) || []) delete edistyminen.kortit[kortti.id];
  }
  edistyminen.omatSanat = edistyminen.omatSanat.filter((s) => !poistettavat.has(s.id));
  for (const luku of sanasto.luvut) {
    for (const alaluku of luku.alaluvut) {
      alaluku.sisalto = alaluku.sisalto.filter((k) => !poistettavat.has(k.id));
    }
    luku.alaluvut = luku.alaluvut.filter((a) => a.sisalto.length || luku.otsikko !== OMA_LUKU);
  }
  sanasto.luvut = sanasto.luvut.filter(
    (l) => l.otsikko !== OMA_LUKU || l.alaluvut.some((a) => a.sisalto.length));
  // Peruutuserästä pois poistetut, jottei nappi lupaa enempää kuin on jäljellä.
  const era = edistyminen.viimeisinLisays;
  if (era) {
    era.idt = era.idt.filter((id) => !poistettavat.has(id));
    if (!era.idt.length) edistyminen.viimeisinLisays = null;
  }
  rakennaSanastoUudelleen();
  tallenna();
  return poistettavat.size;
}

function poistaOmaSana(id) { return poistaOmatSanat([id]); }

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
    && sana.englanti && sana.suomi.length
    && !/^7 /.test(sana.kategoria || "");
}

function teeKortit(sanat) {
  const tulos = [];
  for (const sana of sanat) {
    if (!kelpaaKortiksi(sana)) continue;
    const pari = [];
    for (const suunta of [SUUNNAT.ENFI, SUUNNAT.FIEN]) {
      const kortti = { id: kortinTunnus(sana, suunta), sana, suunta };
      tulos.push(kortti);
      pari.push(kortti);
    }
    kortitSanalla.set(sana.id, pari);
  }
  return tulos;
}

/* Rektiolistat on kirjoitettu täydennyksineen: "accuse sb of sth". Hahmo on
   se, joka pitää osata, mutta paikanpitäjien kirjoittaminen on näpyttelyä,
   joten riisuttu muoto ("accuse of") kelpaa myös. */
const PAIKANPITAJA = /\b(sb|sth|sb's|sth's|oneself|somebody|something)\b/g;

function ilmanPaikanpitajia(teksti) {
  return teksti.replace(PAIKANPITAJA, " ").replace(/\s+/g, " ").trim();
}

function hyvaksytytVastaukset(sana, suunta) {
  const joukko = new Set();
  const lisaaMuoto = (teksti) => {
    const siisti = teksti.trim();
    if (siisti) joukko.add(siisti);
  };
  if (suunta === SUUNNAT.FIEN) {
    for (const osa of sana.englanti.split(" / ")) {
      lisaaMuoto(osa);
      lisaaMuoto(ilmanPaikanpitajia(osa));
    }
    // Koko taivutus pilkuilla eroteltuna kelpaa myös, ei vain perusmuoto:
    // "go, went, gone" hyväksytään "go":n rinnalla. Pilkku
    // katoaa normalisoinnissa, joten välilyönneillä eroteltuna kelpaisi yhtä
    // hyvin – kirjoitusasu ei siis ole tiukka, järjestyksen pitää vain täsmätä.
    // Sama koskee vertailumuotoja: "good, better, best" kelpaa kokonaisena.
    if (sana.taivutus.length) {
      const koko = [sana.englanti, ...sana.taivutus].join(", ");
      lisaaMuoto(koko);
    }
  } else {
    for (const merkitys of sana.suomi) {
      for (const osa of merkitys.split(" / ")) lisaaMuoto(osa);
    }
  }
  return [...joukko];
}

/* Palauttaa "oikein" | "melkein" | "vaarin".
   "melkein" = oikea kirjainjono mutta tarke väärin (café → cafe). Sitä ei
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
const AVAIN = "englanti.edistyminen.v1";

/* Sama tähti kuin Teoriassa. Harjoituksissa se kertoo kesken suorituksen,
   että juuri tämä sana kannattaa osata – siksi se on kehotteen vieressä,
   samassa paikassa joka tehtävätyypissä. */
function yoMerkki(sana) {
  const maara = sana && sana.esiintymia;
  const tahti = el("span", "lippu yo", maara > 1 ? "★ " + maara : "★");
  tahti.title = maara > 1
    ? "Esiintyy ylioppilaskokeissa " + maara + " kertaa"
    : "Toistuu ylioppilaskokeissa";
  return tahti;
}

/* Koko paradigma yhtenä rivinä: perusmuoto ja epäsäännölliset muodot.
   Näytetään jokaisen tehtävätyypin palautteessa riippumatta siitä, meniko
   vastaus oikein: hetki vastauksen jälkeen on se, jolloin muodot tarttuvat.
   Palauttaa null, jos sanalla ei ole taivutusmuotoja lähteessä. */
function taivutusMuodot(sana) {
  if (!sana.taivutus.length) return null;
  return [sana.englanti, ...sana.taivutus].join(" · ");
}

/* Sanan konteksti: mistä luvusta se on ja mitä siihen liittyy. */
function sanavihje(sana) {
  const osat = [];
  if (sana.sanaluokka) osat.push(sana.sanaluokka);
  if (sana.luokka) osat.push(sana.luokka);
  return osat.join(" · ");
}

function hakusana(sana) {
  return sana.taivutus.length
    ? sana.englanti + ", " + sana.taivutus.join(", ")
    : sana.englanti;
}

/* ==========================================================================
   7. Häiriövaihtoehdot – läheltä, ei satunnaisesti koko sanastosta
   ========================================================================== */
function vastausTeksti(sana, suunta) {
  return suunta === SUUNNAT.FIEN ? sana.englanti : sana.suomi[0];
}
/* Monivalinnassa selittävä sulkulisäys paljastaisi oikean vastauksen
   pituudellaan, joten vaihtoehdot näytetään ilman sitä. */
function lyhytVastaus(sana, suunta) {
  return vastausTeksti(sana, suunta).replace(/\s*\([^)]*\)/g, "").trim();
}
function kysymysTeksti(sana, suunta) {
  return suunta === SUUNNAT.FIEN ? sana.suomi.join(", ") : hakusana(sana);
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
  { nimi: "Tunnistus",  ohje: "Englanti → suomi" },
  { nimi: "Suunnanvaihto", ohje: "Suomi → englanti" },
  { nimi: "Palautus",   ohje: "Kirjoita suomeksi" },
  { nimi: "Tuottaminen", ohje: "Kirjoita englantiksi" },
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

function naytaOpi() {
  const uudet = uusiaSanoja();

  if (!oppiIstunto) {
    const lohko = el("div", "pino");
    if (!uudet.length) {
      lisaa(lohko, tyhjaNakyma("Kaikki sanat aloitettu",
        "Jokainen sanasto­kohta on käynyt Opi-putken läpi. Loppu tapahtuu Kertaa-välilehdellä.",
        nappi("Siirry kertaamaan", "ensisijainen", () => vaihdaValilehti("kertaa"))));
      return lohko;
    }
    const kortti = el("div", "kortti pino");
    lisaa(kortti, el("p", "t-nano haalein", "Uusia sanoja"));
    lisaa(kortti, el("p", "t-nayttava", String(uudet.length)));
    lisaa(kortti, el("p", "t-pieni haalea",
      "Erässä on seitsemän sanaa – suunnilleen se määrä, jonka työmuisti pitää kerralla hallussaan. " +
      "Sanat kiertävät vaiheittain, kunnes kaikki on kirjoitettu englantiksi."));
    lisaa(kortti, nappi(`Aloita erä (${Math.min(ERAN_KOKO, uudet.length)} sanaa)`, "ensisijainen leve",
      () => { aloitaEra(uudet); piirra(); }));
    lisaa(lohko, kortti);
    lisaa(lohko, seuraavatSanatLista(uudet.slice(0, ERAN_KOKO)));
    return lohko;
  }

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
    lisaa(napit, nappi("Kertaa", "", () => vaihdaValilehti("kertaa")));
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
    const suunta = vaihe === 1 ? SUUNNAT.ENFI : SUUNNAT.FIEN;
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
    const suunta = vaihe === 3 ? SUUNNAT.ENFI : SUUNNAT.FIEN;
    lisaa(kortti, kysymysLohko(VAIHEET[vaihe].ohje, kysymysTeksti(sana, suunta), sanavihje(sana),
      null, sana));
    let osuiViimeksi = false;
    const muoto = vastauslomake({
      paikanpitaja: suunta === SUUNNAT.FIEN ? "englantiksi" : "suomeksi",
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
  if (sana.yo) lisaa(kehoterivi, yoMerkki(sana));
  lisaa(lohko, kehoterivi);
  lisaa(lohko, el("p", "sana t-nayttava", sana.englanti));
  lisaa(lohko, el("p", "kaannos t-otsikko", sana.suomi.join(", ")));

  const merkinnat = [];
  if (sana.taivutus.length) merkinnat.push(sana.taivutus.join(" · "));
  const alarivi = [sana.sanaluokka, sana.luokka].filter(Boolean).join(" · ");
  if (alarivi) merkinnat.push(alarivi);
  if (sana.rektio) merkinnat.push("partikkeli: " + sana.rektio);
  const pari = sana.vastakohta && sanatTunnuksella.get(sana.vastakohta);
  if (pari) merkinnat.push("↔ " + pari.englanti);
  for (const teksti of merkinnat) lisaa(lohko, el("p", "vihje t-pieni haalea", teksti));

  const aani = aaninappi(sana.englanti);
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
    lisaa(sisus, el("div", "en", hakusana(sana)));
    lisaa(sisus, el("div", "fi", sana.suomi.join(", ")));
    lisaa(rivi, el("i", "osaaminen"), sisus);
    lisaa(lohko, rivi);
  }
  return lohko;
}

function esimerkkiLista(esimerkit) {
  const lista = el("ul", "esimerkit");
  for (const esim of esimerkit) {
    const kohta = el("li", null, esim.en);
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
  { id: "kirjoita-en", nimi: "Kirjoita englantiksi", kuvaus: "Suomesta englantiin",
    kuvake: "kyna",     vari: "var(--luokka-prepositio)",   suunnat: ["fi→en"] },
  { id: "kirjoita-fi", nimi: "Kirjoita suomeksi",  kuvaus: "Englantista suomeen",
    kuvake: "kyna",     vari: "var(--luokka-substantiivi)", suunnat: ["en→fi"] },
  { id: "monivalinta", nimi: "Monivalinta",        kuvaus: null,
    kuvake: "ruudukko", vari: "var(--huomio)",              suunnat: null },
];

const SUUNTAVALINNAT = [
  { arvo: "molemmat", lyhyt: "Molemmat", pitka: "Molemmat suunnat" },
  { arvo: "fi→en",    lyhyt: "FI → EN",  pitka: "Suomesta englantiin" },
  { arvo: "en→fi",    lyhyt: "EN → FI",  pitka: "Englantista suomeen" },
];
const suunnanNimi = (arvo) =>
  (SUUNTAVALINNAT.find((v) => v.arvo === arvo) || SUUNTAVALINNAT[0]).pitka;

let harjoitusValinta = null;   // { otsikko, sanat }

function avaaHarjoitusvalinta(otsikko, sanat) {
  const kelpaavat = sanat.filter(kelpaaKortiksi);
  if (!kelpaavat.length) return;
  harjoitusValinta = { otsikko, sanat: kelpaavat };
  kertausIstunto = null;
  // vaihdaValilehti ei piirrä uudelleen, jos ollaan jo Kertaa-välilehdellä.
  if (valilehti === "kertaa") piirra();
  else vaihdaValilehti("kertaa");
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
  if (!kertausIstunto) {
    const eraantyvat = eraantyvatKortit();
    const lohko = el("div", "pino");
    if (!eraantyvat.length) {
      const seuraava = kortit
        .map(tila).filter((t) => t?.graduated && t.nextReview)
        .sort((a, b) => a.nextReview - b.nextReview)[0];
      const teksti = seuraava
        ? "Seuraavat kortit erääntyvät " + new Date(seuraava.nextReview).toLocaleDateString("fi-FI") + "."
        : "Aloita Opi-välilehdeltä, niin kortteja alkaa kertyä tänne.";
      lisaa(lohko, tyhjaNakyma("Ei kerrattavaa tänään", teksti,
        nappi("Opi uusia sanoja", "ensisijainen", () => vaihdaValilehti("opi")), "✓"));
      return lohko;
    }
    const kortti = el("div", "kortti pino");
    lisaa(kortti, el("p", "t-nano haalein", "Erääntynyt"));
    lisaa(kortti, el("p", "t-nayttava", String(eraantyvat.length)));
    lisaa(kortti, el("p", "t-pieni haalea",
      eraantyvat.length > ISTUNNON_PITUUS
        ? `Istunnossa ${ISTUNNON_PITUUS} korttia kerrallaan, loput jäävät jonoon.`
        : "Kaikki kirjoittamalla – tunnistaminen ja tuottaminen ovat eri taitoja."));
    lisaa(kortti, nappi("Aloita kertaus", "ensisijainen leve",
      () => { aloitaKertaus(eraantyvat); piirra(); }));
    lisaa(lohko, kortti);
    return lohko;
  }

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
  lisaa(yla, el("span", null, (suunta === SUUNNAT.FIEN ? "Suomi → englanti" : "Englanti → suomi")));
  lisaa(yla, el("span", null, `${indeksi + 1} / ${jono.length}`));
  lisaa(lohko, yla);

  const laatikko = el("div", "kortti");
  const treenitila = kertausIstunto.tila || "kirjoita";
  const seuraava = () => { kertausIstunto.indeksi += 1; piirra(); };

  if (treenitila === "flashcard") {
    lisaa(laatikko, kysymysLohko("Muista käännös", kysymysTeksti(sana, suunta),
      sanavihje(sana), suunta === SUUNNAT.ENFI ? sana.englanti : null, sana));
    const paljasta = nappi("Näytä vastaus", "ensisijainen leve", () => {
      paljasta.remove();
      const vastaus = el("div", "palaute saapuu");
      vastaus.style.background = "var(--pinta-2)";
      lisaa(vastaus, el("div", "oikea-vastaus", hyvaksytytVastaukset(sana, suunta).join(" / ")));
      const muodot = suunta === SUUNNAT.FIEN ? taivutusMuodot(sana) : null;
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
      sanavihje(sana), suunta === SUUNNAT.ENFI ? sana.englanti : null, sana));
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
      suunta === SUUNNAT.FIEN ? "Kirjoita englantiksi" : "Kirjoita suomeksi",
      kysymysTeksti(sana, suunta),
      sanavihje(sana) + (onLeech(kortti) ? " · vaikea sana" : ""),
      suunta === SUUNNAT.ENFI ? sana.englanti : null, sana));

    const muoto = vastauslomake({
      paikanpitaja: suunta === SUUNNAT.FIEN ? "englantiksi" : "suomeksi",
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
function ensimmainenVaihtoehto(teksti) { return teksti.split(" / ")[0].trim(); }

/* Taivutus merkitään lähteeseen vain, kun se on epäsäännöllinen, joten tämä
   harjoitus osuu täsmälleen niihin sanoihin, joissa muoto pitää muistaa. */
function taivutusTehtavat() {
  const OTSIKOT = {
    verbi: ["imperfekti", "partisiippi"],
    adjektiivi: ["komparatiivi", "superlatiivi"],
    adverbi: ["komparatiivi", "superlatiivi"],
    substantiivi: ["monikko"],
  };
  return suodatetutSanat()
    .filter((sana) => sana.taivutus.length >= 1 && OTSIKOT[sana.sanaluokka]
                      && !sana.englanti.includes(" / ") && kelpaaKortiksi(sana))
    .map((sana) => ({
      tyyppi: "kentat",
      sana,
      kehote: "Täydennä muodot",
      kysymys: sana.englanti,
      vihje: [sana.sanaluokka,
              edistyminen.asetukset.naytaLuokka ? sana.luokka : null,
              sana.suomi[0]].filter(Boolean).join(" · "),
      kentat: sana.taivutus.map((muoto, i) => ({
        otsikko: OTSIKOT[sana.sanaluokka][i] || "muoto " + (i + 1),
        vastaukset: [muoto],
      })),
    }));
}

/* Rektio = verbin, adjektiivin tai substantiivin vaatima prepositio
   (depend on, good at, reason for). Aukko viedään esimerkkilauseeseen aina
   kun sellainen on, koska kokeessa prepositio valitaan lauseen sisällä. */
function rektioTehtavat() {
  const tulos = [];
  for (const sana of suodatetutSanat()) {
    if (!sana.rektio || onFraasiverbi(sana) || !kelpaaKortiksi(sana)) continue;
    const vaihtoehdot = sana.rektio.split("/").map((p) => p.trim());
    const ensimmainen = vaihtoehdot[0];
    const kuvio = new RegExp("(^|\\s)" + ensimmainen + "(\\s|$)");
    let lause = null;
    for (const esim of sana.esimerkit) {
      if (esim.en && kuvio.test(esim.en)) { lause = esim; break; }
    }
    const pohja = lause ? lause.en : ensimmainenVaihtoehto(sana.englanti);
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

/* Fraasiverbi tunnistetaan luokkamerkinnästä tai alaluvun otsikosta. Merkitys
   ei seuraa osistaan (give up ≠ anna ylös), joten partikkeli on itse asia. */
function onFraasiverbi(sana) {
  return sana.luokka === "fraasiverbi"
      || /fraasiverbi/i.test(sana.alakategoria || "");
}

function fraasiverbiTehtavat() {
  const tulos = [];
  for (const sana of suodatetutSanat()) {
    if (!onFraasiverbi(sana) || !sana.rektio || !kelpaaKortiksi(sana)) continue;
    const koko = ensimmainenVaihtoehto(sana.englanti);
    const osat = koko.split(" ");
    if (osat.length < 2) continue;
    tulos.push({
      tyyppi: "kirjoita",
      sana,
      kehote: "Mikä partikkeli?",
      kysymys: osat.slice(0, -1).join(" ") + " ___",
      vihje: sana.suomi.join(", "),
      paikanpitaja: "partikkeli",
      vastaukset: [osat[osat.length - 1]],
    });
  }
  return tulos;
}

/* Prepositioilmauksessa prepositio on alussa: "at least", "in the long run".
   Aukko tulee siis eteen, ei loppuun. Ne ilmaukset, joilla on rektio
   ("according to"), hoituvat Rektioaukoissa eivätkä kuulu tänne. */
function prepositioilmausTehtavat() {
  const tulos = [];
  for (const sana of suodatetutSanat()) {
    if (sana.sanaluokka !== "prepositioilmaus" || sana.rektio) continue;
    if (!kelpaaKortiksi(sana)) continue;
    const koko = ensimmainenVaihtoehto(sana.englanti);
    const osat = koko.split(" ");
    if (osat.length < 2) continue;
    tulos.push({
      tyyppi: "kirjoita",
      sana,
      kehote: "Mikä prepositio?",
      kysymys: "___ " + osat.slice(1).join(" "),
      vihje: sana.suomi.join(", "),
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
      kysymys: sana.englanti,
      vihje: sana.suomi.join(", ") + " ↔ " + pari.suomi.join(", "),
      paikanpitaja: "englanniksi",
      vastaukset: hyvaksytytVastaukset(pari, SUUNNAT.FIEN),
    });
  }
  return tulos;
}

function lauseTehtavat() {
  const tulos = [];
  for (const sana of suodatetutSanat()) {
    for (const esim of sana.esimerkit) {
      if (!esim.en || !esim.fi) continue;
      const sanoja = esim.en.split(/\s+/).length;
      if (sanoja < 2 || sanoja > 9) continue;
      tulos.push({
        tyyppi: "kirjoita",
        sana,
        kehote: "Käännä englanniksi",
        kysymys: esim.fi,
        vihje: "Avainsana: " + sana.englanti,
        paikanpitaja: "englanniksi",
        vastaukset: [esim.en],
      });
    }
  }
  return tulos;
}

const HARJOITUKSET = [
  { id: "taivutus",    osasto: "Muodot",      vari: "var(--korostus-kirkas)",   kuvake: KUVAKKEET.taivutus,
    nimi: "Epäsäännölliset", kuvaus: "Verbien ja vertailumuotojen muodot",            tee: taivutusTehtavat },
  { id: "rektio",      osasto: "Prepositiot", vari: "var(--luokka-prepositio)", kuvake: KUVAKKEET.rektio,
    nimi: "Rektioaukot",     kuvaus: "Verbi, adjektiivi tai substantiivi + prepositio", tee: rektioTehtavat },
  { id: "fraasiverbi", osasto: "Prepositiot", vari: "var(--huomio)",            kuvake: KUVAKKEET.muodot,
    nimi: "Fraasiverbit",    kuvaus: "Verbi näkyy, partikkeli puuttuu",               tee: fraasiverbiTehtavat },
  { id: "prepilmaus",  osasto: "Prepositiot", vari: "var(--luokka-ilmaus)",     kuvake: KUVAKKEET.paikka,
    nimi: "Prepositioilmaukset", kuvaus: "Vakiintunut ilmaus, prepositio puuttuu alusta", tee: prepositioilmausTehtavat },
  { id: "vastakohta",  osasto: "Merkitys",    vari: "var(--luokka-adjektiivi)", kuvake: KUVAKKEET.vastakohta,
    nimi: "Vastakohtaparit", kuvaus: "Näytä sana, kirjoita sen vastakohta",           tee: vastakohtaTehtavat },
  { id: "lause",       osasto: "Merkitys",    vari: "var(--luokka-verbi)",      kuvake: KUVAKKEET.lause,
    nimi: "Lauseesta sana",  kuvaus: "Suomenkielinen lause englanniksi",              tee: lauseTehtavat },
];

const OSASTOT = [
  { nimi: "Muodot",      vari: "var(--korostus-kirkas)",   kuvake: KUVAKKEET.taivutus },
  { nimi: "Prepositiot", vari: "var(--luokka-prepositio)", kuvake: KUVAKKEET.paikka },
  { nimi: "Merkitys",    vari: "var(--huomio)",            kuvake: KUVAKKEET.lause },
];

function naytaHarjoitukset() {
  if (!harjoitusIstunto) {
    const lohko = el("div", "pino");
    lisaa(lohko, el("p", "t-pieni haalea",
      "Nämä syntyvät samasta sanastosta kuin kortitkin. Rektiot ja fraasiverbit ovat " +
      "käytännössä ylioppilaskokeen aukkotehtävä sellaisenaan."));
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
        lisaa(kasvaa, el("div", "t-pieni haalea", maaritys.kuvaus));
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
/* Englannin ääntäminen.

   Pelkkä lang = "en-GB" ei riitä: ilman nimettyä ääntä selain käyttää
   järjestelmän oletusta, joka tällä koneella on suomalainen. Kolme muutakin
   asiaa kaataa äänivalinnan käytännössä:

   1. cancel() ja speak() samalla tikillä – WebKit pudottaa uuden lausuman
      äänivalinnan ja käyttää oletusta. Uusi lausuma siirretään omalle tikilleen.
   2. lang, joka ei täsmää valitun äänen kanssa – asetetaan lang aina äänestä.
   3. äänilista, joka ei ollut vielä valmis sivun latautuessa – ääni haetaan
      uudestaan jokaisella puhekerralla, ei vain kerran käynnistyksessä. */
let englanninAani = null;

function englanninAanet() {
  if (!window.speechSynthesis) return [];
  return (speechSynthesis.getVoices() || []).filter((a) => /^en([-_]|$)/i.test(a.lang));
}

function valitseAani(toivottuNimi) {
  const aanet = englanninAanet();
  if (toivottuNimi) {
    const osuma = aanet.find((a) => a.name === toivottuNimi);
    if (osuma) return osuma;
  }
  return aanet.find((a) => /^en[-_]gb$/i.test(a.lang))
      || aanet.find((a) => /^en[-_]us$/i.test(a.lang)) || aanet[0] || null;
}

function paivitaAanet() {
  englanninAani = valitseAani(edistyminen.asetukset.aaninimi);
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
      if (englanninAani) {
        puhe.voice = englanninAani;
        puhe.lang = englanninAani.lang;
      } else {
        puhe.lang = "en-GB";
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
  prepositio: "var(--luokka-prepositio)",
  sidesana: "var(--luokka-prepositio)",
  /* Koulun rektiolistat ovat oma lajinsa, eivät yo-sanaston sanaluokkia. */
  rektio: "var(--korostus-kirkas)",
  prepositioilmaus: "var(--huomio)",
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
    (esim.en || "").toLowerCase().includes(matala) ||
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
  const otsikko = el("div", "en");
  otsikko.appendChild(korostaOsumat(hakusana(sana), haku));
  if (sana.yo) lisaa(otsikko, yoMerkki(sana));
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
  if (pari) lisaa(kaannos, el("span", "vastakohta", "↔ " + pari.englanti));
  lisaa(sisus, kaannos);

  if (sana.esimerkit.length) lisaa(sisus, esimerkkiLista(sana.esimerkit));
  lisaa(rivi, sisus);
  const aani = aaninappi(sana.englanti);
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

  const sisallys = el("div", "rivilista");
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

/* Englannin omat asetusrivit. Moottori piirtää aineen valinnan ja
   versionumeron tämän ympärille. */
function englanninAsetukset(sisus, sulje) {
  /* Rajaus */
  const rajaus = el("div", "pino-tiivis");
  lisaa(rajaus, el("p", "t-nano haalein", "Rajaa harjoittelu"));
  const valikko = el("select", "kentta");
  const lisaaValinta = (teksti, arvo, valittu) => {
    const kohta = el("option", null, teksti);
    kohta.value = arvo;
    if (valittu) kohta.selected = true;
    lisaa(valikko, kohta);
  };
  const nyt = edistyminen.asetukset.suodatin;
  lisaaValinta("Koko sanasto", "", !nyt);
  const yoMaara = kaikkiSanat.filter((s) => s.yo && kelpaaKortiksi(s)).length;
  if (yoMaara) lisaaValinta(`★ Vain yo-sanat (${yoMaara})`, "yo:", nyt?.tyyppi === "yo");
  for (const luku of sanasto.luvut) {
    const maara = luku.alaluvut.reduce(
      (s, a) => s + a.sisalto.filter((k) => k.tyyppi === "sana" && kelpaaKortiksi(k)).length, 0);
    if (maara) lisaaValinta(`${luku.otsikko} (${maara})`, "luku:" + luku.otsikko,
                            nyt?.tyyppi === "luku" && nyt.arvo === luku.otsikko);
  }
  const MONIKOT = { verbi: "verbit", substantiivi: "substantiivit",
                    adjektiivi: "adjektiivit", adverbi: "adverbit",
                    ilmaus: "ilmaukset" };
  for (const sanaluokka of Object.keys(MONIKOT)) {
    const maara = kaikkiSanat.filter((s) => s.sanaluokka === sanaluokka && kelpaaKortiksi(s)).length;
    if (maara) lisaaValinta(`Vain ${MONIKOT[sanaluokka]} (${maara})`, "sanaluokka:" + sanaluokka,
                            nyt?.tyyppi === "sanaluokka" && nyt.arvo === sanaluokka);
  }
  valikko.addEventListener("change", () => {
    const arvo = valikko.value;
    edistyminen.asetukset.suodatin = arvo
      ? { tyyppi: arvo.slice(0, arvo.indexOf(":")), arvo: arvo.slice(arvo.indexOf(":") + 1) }
      : null;
    oppiIstunto = kertausIstunto = harjoitusIstunto = null;
    tallenna();
    piirra();
  });
  lisaa(rajaus, valikko);
  lisaa(sisus, rajaus);

  /* Vaikeustaso */
  lisaa(sisus, kytkinrivi(
    "Näytä taivutusluokka",
    "Taivutustreenissä luokka (I, IIb, 3, 5…) kertoo kaavan. Piilota se, kun " +
    "haluat hakea muodot muistista.",
    edistyminen.asetukset.naytaLuokka,
    (arvo) => { edistyminen.asetukset.naytaLuokka = arvo; tallenna(); piirra(); }));

  /* Ääni */
  if (window.speechSynthesis) {
    lisaa(sisus, kytkinrivi(
      "Ääntämisnappi sanojen vieressä", null,
      edistyminen.asetukset.aani,
      (arvo) => { edistyminen.asetukset.aani = arvo; tallenna(); piirra(); }));
    const aanet = englanninAanet();
    if (aanet.length) {
      const valinta = el("div", "pino-tiivis");
      lisaa(valinta, el("p", "t-nano haalein", "Englannin ääni"));
      const valikko = el("select", "kentta");
      for (const aani of aanet) {
        const kohta = el("option", null, aani.name + " (" + aani.lang + ")");
        kohta.value = aani.name;
        if (englanninAani && aani.name === englanninAani.name) kohta.selected = true;
        lisaa(valikko, kohta);
      }
      valikko.addEventListener("change", () => {
        edistyminen.asetukset.aaninimi = valikko.value;
        paivitaAanet();
        tallenna();
        puhu("This is the English voice.");
      });
      lisaa(valinta, valikko);
      lisaa(valinta, nappi("Kokeile ääntä", "leve", () => puhu("Jag undviker att svara")));
      lisaa(valinta, el("p", "t-pieni haalea",
        aanet.length > 1
          ? "Useampi englannin ääni asennettuna. Valitse se, joka kuulostaa parhaalta."
          : "Vain yksi englannin ääni asennettuna. Parempilaatuisia saa macOS:n " +
            "Järjestelmäasetukset → Käyttöapu → Puhuttu sisältö → Järjestelmän ääni → " +
            "Hallitse ääniä → Englanti."));
      lisaa(sisus, valinta);
    } else {
      lisaa(sisus, el("p", "t-pieni haalea",
        "Englannin ääntä ei ole asennettuna, joten lausuminen menee suomalaisittain. " +
        "macOS: Järjestelmäasetukset → Käyttöapu → Puhuttu sisältö → Järjestelmän ääni → " +
        "Hallitse ääniä → Englanti. iOS: Asetukset → Käyttöapu → Puhuttu sisältö → Äänet → Englanti."));
    }
  }

  /* Varmuuskopiot omana näkymänään */
  const omia = (edistyminen.omatSanat || []).length;
  const kopiorivi = el("button", "rivi");
  kopiorivi.type = "button";
  const kopiokasvaa = el("div", "kasvaa");
  lisaa(kopiokasvaa, el("div", "t-vali", "Varmuuskopiot ja omat sanat"));
  lisaa(kopiokasvaa, el("div", "t-pieni haalea",
    omia ? `Vie, palauta ja lisää sanoja – ${omia} omaa sanaa` : "Vie, palauta ja lisää sanoja"));
  const kopionuoli = ikoni('<path d="m9 6 6 6-6 6"/>', 18);
  kopionuoli.classList.add("nuoli");
  lisaa(kopiorivi, kopiokasvaa, kopionuoli);
  kopiorivi.addEventListener("click", () => { sulje(); avaaVarmuuskopiot(); });
  lisaa(sisus, kopiorivi);

  /* Vaikeat sanat */
  const vaikeat = kortit.filter(onLeech);
  if (vaikeat.length) {
    const lohko = el("div", "pino-tiivis");
    lisaa(lohko, el("p", "t-nano haalein", `VAIKEAT SANAT (${vaikeat.length})`));
    lisaa(lohko, el("p", "t-pieni haalea",
      "Nämä ovat menneet väärin vähintään viisi kertaa. Toistaminen ei yleensä auta – " +
      "kokeile opetella ne esimerkkilauseen tai muistisäännön kautta."));
    const nahdyt = new Set();
    for (const kortti of vaikeat.slice(0, 12)) {
      if (nahdyt.has(kortti.sana.id)) continue;
      nahdyt.add(kortti.sana.id);
      const rivi = el("button", "rivi");
      rivi.type = "button";
      const kasvaa = el("div", "kasvaa");
      lisaa(kasvaa, el("div", "t-vali", kortti.sana.englanti));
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
  avaaLevy("Varmuuskopiot ja omat sanat", (sisus, sulje) => {
    const paluu = nappi("‹ Asetukset", "hiljainen", () => { sulje(); avaaAsetukset(); });
    paluu.style.alignSelf = "flex-start";
    lisaa(sisus, paluu);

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
        for (const sana of edistyminen.omatSanat || []) sijoitaSana(sana);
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

    /* --- Lisää sanoja --- */
    const lisays = osio("Lisää sanoja JSONilla",
      "Liitä sanastodumpin tuloste sellaisenaan, tai lista sanoja. Sanat sijoittuvat " +
      "niihin lukuihin, jotka niissä on merkitty – tuntemattomat menevät lukuun “Omat sanat”.");
    const lisaysViesti = el("p", "t-pieni haalea");
    const lisaysLaatikko = tekstilaatikko("", false, 6);
    lisaysLaatikko.placeholder =
      '[{"englanti": "go", "suomi": ["mennä"], "sanaluokka": "verbi",\n' +
      '  "luokka": "epäsäänn.", "taivutus": ["went", "gone"]}]';
    const sijoita = nappi("Sijoita sanastoon", "ensisijainen", () => {
      const teksti = lisaysLaatikko.value.trim();
      if (!teksti) { lisaysViesti.textContent = "Laatikko on tyhjä."; return; }
      let sanat;
      try {
        sanat = jasennaSanaSyote(teksti);
      } catch (virhe) {
        lisaysViesti.textContent = "JSON ei jäsentynyt: " + virhe.message;
        return;
      }
      if (!sanat.length) {
        lisaysViesti.textContent =
          "Yhtään sanaa ei löytynyt. Jokaisella pitää olla vähintään englanti ja suomi.";
        return;
      }
      const kohteet = new Set();
      for (const sana of sanat) {
        edistyminen.omatSanat.push(sana);
        kohteet.add(sijoitaSana(sana));
      }
      edistyminen.viimeisinLisays = { aika: Date.now(), idt: sanat.map((s) => s.id) };
      rakennaSanastoUudelleen();
      tallenna();
      lisaysLaatikko.value = "";
      lisaysViesti.textContent =
        `${sanat.length} sanaa sijoitettu: ${[...kohteet].join(", ")}.`;
      ilmoita(sanat.length + " sanaa lisätty sanastoon.");
      piirra();
    });
    lisaa(lisays, lisaysLaatikko, sijoita, lisaysViesti);

    const era = edistyminen.viimeisinLisays;
    if (era && era.idt.length) {
      const hetki = new Date(era.aika).toLocaleString("fi-FI",
        { day: "numeric", month: "numeric", hour: "2-digit", minute: "2-digit" });
      const peru = nappi(`Peru viimeisin lisäys (${era.idt.length} sanaa)`, "leve", () => {
        const maara = poistaOmatSanat(era.idt);
        sulje();
        avaaVarmuuskopiot();
        piirra();
        ilmoita(maara + " sanaa poistettu.");
      });
      peru.style.color = "var(--vaarin)";
      lisaa(lisays, peru);
      lisaa(lisays, el("p", "t-nano haalein", "Lisätty " + hetki));
    }

    lisaa(sisus, lisays);

    /* --- Omat sanat --- */
    const omat = edistyminen.omatSanat || [];
    if (omat.length) {
      const lista = osio(`Omat sanat (${omat.length})`,
        "Nämä elävät selaimen muistissa, eivät sanastotiedostossa. Ne kulkevat mukana " +
        "varmuuskopiossa.");
      for (const sana of omat.slice().reverse()) {
        const rivi = el("div", "rivi");
        const kasvaa = el("div", "kasvaa");
        lisaa(kasvaa, el("div", "t-vali", sana.englanti));
        lisaa(kasvaa, el("div", "t-pieni haalea",
          sana.suomi.join(", ") + " · " + (sana.alakategoria || sana.kategoria || "")));
        const poista = el("button", "kuvakenappi");
        poista.type = "button";
        poista.setAttribute("aria-label", "Poista " + sana.englanti);
        lisaa(poista, ikoni('<path d="M18 6 6 18M6 6l12 12"/>', 18));
        poista.addEventListener("click", () => {
          if (!confirm(`Poistetaanko “${sana.englanti}” ja sen edistyminen?`)) return;
          poistaOmaSana(sana.id);
          sulje();
          avaaVarmuuskopiot();
          piirra();
        });
        lisaa(rivi, kasvaa, poista);
        lisaa(lista, rivi);
      }
      lisaa(sisus, lista);
    }
  });
}

/* ==========================================================================
   15. Navigaatio ja piirto
   ========================================================================== */
const VALILEHDET = [
  { id: "opi", nimi: "Opi", piirra: naytaOpi,
    kuvake: '<circle cx="12" cy="12" r="8.5"/><path d="M12 8.5v7M8.5 12h7"/>' },
  { id: "kertaa", nimi: "Kertaa", piirra: naytaKertaa,
    merkki: () => kortit.filter(erääntyy).length,
    kuvake: '<path d="M20 11.5a8 8 0 1 1-2.6-5.4"/><path d="M20 4v5h-5"/>' },
  { id: "harjoitukset", nimi: "Harjoitukset", piirra: naytaHarjoitukset,
    kuvake: '<rect x="3.5" y="3.5" width="7" height="7" rx="1.6"/><rect x="13.5" y="3.5" width="7" height="7" rx="1.6"/><rect x="3.5" y="13.5" width="7" height="7" rx="1.6"/><rect x="13.5" y="13.5" width="7" height="7" rx="1.6"/>' },
  { id: "teoria", nimi: "Teoria", piirra: naytaTeoria,
    haku: true, hakuVihje: "Hae englantista tai suomesta",
    kuvake: '<path d="M4 5.5A1.5 1.5 0 0 1 5.5 4H19v16H5.5A1.5 1.5 0 0 1 4 18.5z"/><path d="M8 8.5h7M8 12h7M8 15.5h4"/>' },
];
/* ==========================================================================
   Moduulin rekisteröinti
   ========================================================================== */

/* Mihin paluunuoli vie englannin omista tiloista. Harjoitusistunnon paluun
   hoitaa moottori, koska se on sama kaikille aineille. */
function englanninPaluu() {
  if (valilehti === "opi" && oppiIstunto) {
    return () => { oppiIstunto = null; piirra(); };
  }
  if (valilehti === "kertaa") {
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
  id: "englanti",
  nimi: "Englanti",
  kuvaus: "Yo-sanasto, rektiot ja fraasiverbit",
  vari: "var(--luokka-substantiivi)",
  /* Etusivulla aine tunnistetaan lipusta; kuvake jää varalle, jos lippu
     joskus osoittautuu vääräksi tavaksi merkitä kieltä. */
  lippu: "uk",
  kuvake: '<path d="M20.5 13.4a2.5 2.5 0 0 1-2.5 2.5H9.2L4.5 19.5V6.5A2.5 2.5 0 0 1 7 4h11a2.5 2.5 0 0 1 2.5 2.5z"/>'
        + '<path d="M8.8 8.5h7.4"/><path d="M8.8 11.6h4.4"/>',
  tallennusavain: AVAIN,
  aineisto: "englanti.json",
  latausvirhe: "Englannin sanastoa ei saatu ladattua",
  oletusValilehti: "teoria",
  valilehdet: VALILEHDET,
  kohdistusEtuliite: "sana-",

  /* Edistyminen ensin: omat sanat sijoitetaan lukurakenteeseen ennen kuin
     sanat kerätään ja kortit johdetaan. */
  valmistele(data) {
    sanasto = data;
    lataaEdistyminen();
    for (const sana of edistyminen.omatSanat || []) sijoitaSana(sana);
    rakennaSanastoUudelleen();
  },

  rakenne: () => sanasto,
  paluuToiminto: englanninPaluu,
  asetukset: englanninAsetukset,

  palkinOtsikko(lehti) {
    if (harjoitusValinta) return harjoitusValinta.otsikko;
    if (kertausIstunto && kertausIstunto.otsikko) {
      return kertausIstunto.otsikko
        + (kertausIstunto.tilanNimi ? " · " + kertausIstunto.tilanNimi : "");
    }
    if (edistyminen.asetukset.suodatin) return lehti.nimi + " · " + suodattimenNimi();
    return null;
  },

  nollaaIstunnot() { oppiIstunto = kertausIstunto = null; harjoitusValinta = null; },

  sanaMerkki: (sana) => (sana && sana.yo ? yoMerkki(sana) : null),
  aaninappi: (teksti) => aaninappi(teksti),
  kortitTehtavalle: (tehtava) => kortitSanalla.get(tehtava.sana.id) || [],
  lisatieto: (tehtava) => taivutusMuodot(tehtava.sana),
  teoriaLinkki: (sana) => teoriaLinkki(sana),
});
})();
