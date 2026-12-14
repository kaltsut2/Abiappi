"use strict";

/* ==========================================================================
   Poissaolon jakaminen

   Kello jatkaa käyntiä, kun välilehti menee taustalle: yo-tehtävää voidaan
   ratkoa paperilla, joten pysähtyvä kello valehtelisi. Mutta yhtä lailla
   voi olla, että väliin tuli tauko, ja silloin kello valehtelee toiseen
   suuntaan.

   Siksi sitä kysytään. Palatessa näytetään, montako minuuttia välilehti oli
   poissa, ja liukusäätimellä kerrotaan kuinka paljon siitä oli opiskelua.
   Ääripäät ovat omina painikkeinaan, koska useimmiten vastaus on jompikumpi
   niistä eikä mitään siltä väliltä.

   Taukoon merkitty aika vähennetään siitä laskurista, johon se kertyi:
   tehtäväkohtaisesta ajasta, harjoitteluajasta ja päivän lokista.
   ========================================================================== */

/* Alle minuutin poissaolo ei ole tauko vaan välilehden vaihto. Kysyminen
   joka kerta tekisi kysymyksestä hälyä, jota ei luettaisi. */
const POISSAOLON_KYSYMYSRAJA_SEK = 60;

let poissaolonAlku = null;
let poissaoloAvoinna = false;

/* Mihin laskuriin aika kertyi poissaolon aikana. Tämä päätellään
   poistumishetkellä, koska paluun jälkeen näkymä on voinut vaihtua. */
let poissaolonKohde = null;

function aikakirjanpitoKaynnista() {
  document.addEventListener("visibilitychange", () => {
    if (document.hidden) {
      poissaolonKohde = poissaolonNykyinenKohde();
      poissaolonAlku = poissaolonKohde ? Date.now() : null;
      return;
    }
    if (!poissaolonAlku || poissaoloAvoinna) { poissaolonAlku = null; return; }
    const sekunnit = Math.floor((Date.now() - poissaolonAlku) / 1000);
    const kohde = poissaolonKohde;
    poissaolonAlku = null;
    poissaolonKohde = null;
    if (sekunnit < POISSAOLON_KYSYMYSRAJA_SEK || !kohde) return;
    naytaPoissaolokysely(sekunnit, kohde);
  });
}

/* Mikä laskuri käy juuri nyt. null tarkoittaa, ettei mikään – silloin
   poissaolosta ei tarvitse kysyä mitään. */
function poissaolonNykyinenKohde() {
  if (typeof yoAjanotonTunnus === "function") {
    const tunnus = yoAjanotonTunnus();
    if (tunnus && !(typeof yoTauolla !== "undefined" && yoTauolla)) {
      return { laji: "tehtava", tunnus };
    }
  }
  if (typeof harjoittelussa === "function" && harjoittelussa()) {
    return { laji: "harjoittelu" };
  }
  return null;
}

/* Taukoon merkitty aika pois siitä laskurista, johon se kertyi. Päivän
   loki on yhteinen, joten siitä vähennetään joka tapauksessa. */
function vahennaTauko(sekunnit, kohde) {
  if (sekunnit <= 0) return;
  if (kohde.laji === "tehtava") {
    edistyminen.yoAjat = edistyminen.yoAjat || {};
    edistyminen.yoAjat[kohde.tunnus] =
      Math.max(0, (edistyminen.yoAjat[kohde.tunnus] || 0) - sekunnit);
  } else {
    edistyminen.yoAikaSek = Math.max(0, (edistyminen.yoAikaSek || 0) - sekunnit);
  }
  kirjaaOpiskeluaika(-sekunnit);
  tallenna();
  piirra();
}

function poissaoloKesto(sekunnit) {
  const min = Math.round(sekunnit / 60);
  if (min < 60) return `${min} min`;
  const tunnit = Math.floor(min / 60);
  const loput = min % 60;
  return loput ? `${tunnit} h ${loput} min` : `${tunnit} h`;
}

function naytaPoissaolokysely(sekunnit, kohde) {
  poissaoloAvoinna = true;
  const otsikko = aineTeksti("poissaoloOtsikko", "Olitko tauolla?");

  avaaLevy(otsikko, (sisus, sulje) => {
    const valmis = (taukoSek) => {
      vahennaTauko(Math.round(taukoSek), kohde);
      poissaoloAvoinna = false;
      sulje();
    };

    /* {aika} täytetään molemmissa kielissä samalla tavalla, jotta
       käännöksen ei tarvitse tietää mihin kohtaan luku kuuluu. */
    lisaa(sisus, el("p", "t-pieni haalea", aineTeksti("poissaoloSelite",
      "Välilehti oli taustalla {aika}. Kello jatkoi käyntiä koko ajan – "
      + "kerro kuinka paljon siitä oli opiskelua.")
      .replace("{aika}", poissaoloKesto(sekunnit))));

    /* Liukusäädin minuutteina: sekunnin tarkkuus olisi tarpeetonta
       näpertelyä, kun kyse on arviosta. */
    const minuutteja = Math.max(1, Math.round(sekunnit / 60));
    const sailio = el("div", "poissaolo-saadin");
    const luvut = el("div", "poissaolo-luvut");
    const opiskeluTeksti = el("span", "poissaolo-opiskelu");
    const taukoTeksti = el("span", "poissaolo-tauko");
    lisaa(luvut, opiskeluTeksti, taukoTeksti);
    lisaa(sailio, luvut);

    const saadin = el("input");
    saadin.type = "range";
    saadin.min = "0";
    saadin.max = String(minuutteja);
    saadin.step = "1";
    /* Vasen reuna on täysi opiskelu, oikea täysi tauko. Oletus on vasen:
       kello kävi, koska tehtävä oli kesken. */
    saadin.value = "0";
    saadin.setAttribute("aria-label", aineTeksti("poissaoloSaadin",
      "Kuinka suuri osa ajasta oli taukoa"));
    lisaa(sailio, saadin);

    const paivita = () => {
      const tauko = Number(saadin.value);
      opiskeluTeksti.textContent =
        `${aineTeksti("poissaoloOpiskelu", "Opiskelua")} ${minuutteja - tauko} min`;
      taukoTeksti.textContent =
        `${aineTeksti("poissaoloTauko", "Taukoa")} ${tauko} min`;
    };
    paivita();
    saadin.addEventListener("input", paivita);
    lisaa(sisus, sailio);

    lisaa(sisus, nappi(aineTeksti("poissaoloVahvista", "Merkitse näin"),
      "ensisijainen leve", () => valmis(Number(saadin.value) * 60)));

    /* Ääripäät omina painikkeinaan: useimmiten vastaus on jompikumpi
       niistä, eikä säädintä tarvitse koskea lainkaan. */
    const napit = el("div", "napit");
    lisaa(napit, nappi(aineTeksti("poissaoloKaikkiOpiskelua", "Opiskelin"),
      "", () => valmis(0)));
    lisaa(napit, nappi(aineTeksti("poissaoloKaikkiTaukoa", "Olin tauolla"),
      "", () => valmis(sekunnit)));
    lisaa(sisus, napit);
  }, () => { poissaoloAvoinna = false; });
}

/* ==========================================================================
   Opiskeluhistoria

   Sama sivu kaikissa aineissa: kalenteri lukee jokaisen aineen oman
   edistymistiedoston ja laskee ne yhteen. Avoinna oleva aine luetaan
   muistista eikä levyltä, koska sen loki on tuoreempi kuin viimeksi
   tallennettu.
   ========================================================================== */
let kalenterinKuukausi = null;   // kuukauden ensimmäinen päivä
let kalenterinPaiva = null;      // avattu päivä, paivaAvain-muodossa

const KUUKAUDET = ["tammikuu", "helmikuu", "maaliskuu", "huhtikuu", "toukokuu",
  "kesäkuu", "heinäkuu", "elokuu", "syyskuu", "lokakuu", "marraskuu", "joulukuu"];
const KUUKAUDET_EN = ["January", "February", "March", "April", "May", "June",
  "July", "August", "September", "October", "November", "December"];
const VIIKONPAIVAT = ["ma", "ti", "ke", "to", "pe", "la", "su"];
const VIIKONPAIVAT_EN = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"];

function kalenterinKielella(fi, en) {
  return aineTeksti("kalenteriEnglanniksi", "") ? en : fi;
}

/* Kalenteri on kaikille aineille sama sivu, mutta sen kieli seuraa avointa
   ainetta. Siksi ainenimiä ei voi ottaa suoraan rekisteristä: englannin
   puolella myös muiden aineiden nimet kuuluu lukea englanniksi. */
function aineenNimi(moduuli) {
  return kalenterinKielella(moduuli.nimi, moduuli.nimiEn || moduuli.nimi);
}

/* Jokaisen aineen päiväloki. Luetaan levyltä, paitsi avoin aine muistista,
   jonka loki on tuoreempi kuin viimeksi tallennettu. */
/* Muiden aineiden tiedot reposta. Täytetään taustalla, kun kalenteri
   avataan, ja käytetään jos se on laitteen omaa varastoa tuoreempi. */
const synkatutAineet = new Map();
let synkatutHaettu = false;

async function haeMuidenAineidenTiedot() {
  if (synkatutHaettu || typeof synkkaHaeAine !== "function") return;
  synkatutHaettu = true;
  const muut = AINEET.filter((m) => !aine || m.id !== aine.id);
  const tulokset = await Promise.all(muut.map((m) => synkkaHaeAine(m.id)));
  let muuttui = false;
  muut.forEach((m, i) => {
    if (tulokset[i]) { synkatutAineet.set(m.id, tulokset[i]); muuttui = true; }
  });
  /* Piirretään uudelleen vain jos jotain tuli: turha piirto veisi
     vierityskohdan ja avatun päivän. */
  if (muuttui && valilehti === "kalenteri") piirraSisalto();
}

/* Tuoreempi kahdesta: repossa oleva kopio voi olla toiselta laitteelta ja
   siten uudempi, mutta tässä laitteessa tehty työ voi olla vielä
   synkronoimatta. Päiväkohtainen suurempi arvo on oikea kummassakin
   tapauksessa, koska aika vain kasvaa. */
function yhdistaPaivalokit(a, b) {
  const ulos = { ...(a || {}) };
  for (const [paiva, sek] of Object.entries(b || {})) {
    ulos[paiva] = Math.max(ulos[paiva] || 0, sek || 0);
  }
  return ulos;
}

function kaikkienAineidenLoki() {
  const loki = {};
  /* Kaksi ämpäriä päivää ja ainetta kohti: sovelluksessa mitattu ja muualla
     käsin kirjattu. Ne pidetään erillään loppuun asti, koska toinen on
     mittaus ja toinen arvio. */
  const lisaa_ = (paiva, aineId, sekunnit, laji = "appi") => {
    if (!sekunnit) return;
    loki[paiva] = loki[paiva] || {};
    loki[paiva][aineId] = loki[paiva][aineId] || { appi: 0, muu: 0 };
    loki[paiva][aineId][laji] += sekunnit;
  };

  for (const moduuli of AINEET) {
    let tiedot = null;
    if (aine && moduuli.id === aine.id) {
      tiedot = edistyminen;
    } else {
      try {
        const raaka = localStorage.getItem(moduuli.tallennusavain);
        tiedot = raaka ? JSON.parse(raaka) : {};
      } catch { tiedot = {}; }
      /* Laitteen oma varasto on tuore vain jos aine on avattu tässä
         laitteessa. Repo tietää myös muilla laitteilla tehdyn. */
      const synkattu = synkatutAineet.get(moduuli.id);
      if (synkattu) {
        tiedot = {
          ...tiedot,
          aikaloki: yhdistaPaivalokit(tiedot.aikaloki, synkattu.aikaloki),
          aikalokiMuu: yhdistaPaivalokit(tiedot.aikalokiMuu, synkattu.aikalokiMuu),
          yoYritykset: (synkattu.yoYritykset || []).length > (tiedot.yoYritykset || []).length
            ? synkattu.yoYritykset : tiedot.yoYritykset,
          aikalokiAlkoi: Math.min(tiedot.aikalokiAlkoi || Infinity,
                                  synkattu.aikalokiAlkoi || Infinity),
        };
        if (!Number.isFinite(tiedot.aikalokiAlkoi)) delete tiedot.aikalokiAlkoi;
      }
    }

    for (const [paiva, sekunnit] of Object.entries(tiedot.aikaloki || {})) {
      lisaa_(paiva, moduuli.id, sekunnit);
    }
    for (const [paiva, sekunnit] of Object.entries(tiedot.aikalokiMuu || {})) {
      lisaa_(paiva, moduuli.id, sekunnit, "muu");
    }

    /* Ennen päiväkirjanpitoa tehdyt yritykset eivät ole lokissa, mutta
       niillä on aikaleima ja kesto, joten ne osataan sijoittaa päivilleen
       jälkikäteen. Vain lokia vanhemmat: sitä uudemmat ovat jo mukana, ja
       molemmista laskeminen tuplaisi ne. */
    const alkoi = tiedot.aikalokiAlkoi || Date.now();
    for (const yritys of tiedot.yoYritykset || []) {
      if (!yritys.kesto || yritys.aika >= alkoi) continue;
      lisaa_(paivaAvain(yritys.aika), moduuli.id, yritys.kesto);
    }
  }
  return loki;
}

/* Merkkipäivät: kokeet ainerekisteristä ja omat etapit yksityisestä
   oma.json-tiedostosta, jolloin niitä voi lisätä koskematta koodiin:
   { "etapit": [{ "pvm": "2027-01-15", "nimi": "Preliminäärit" }] } */
function kalenterinMerkkipaivat() {
  const merkit = {};
  const lisaa_ = (paiva, teksti, laji, aineId) => {
    const avain = paivaAvain(paiva);
    merkit[avain] = merkit[avain] || [];
    merkit[avain].push({ teksti, laji, aine: aineId });
  };
  for (const moduuli of AINEET) {
    if (moduuli.laskuri && moduuli.laskuri.paiva) {
      lisaa_(moduuli.laskuri.paiva,
             kalenterinKielella(moduuli.laskuri.nimi,
                                moduuli.laskuri.nimiEn || moduuli.laskuri.nimi),
             "koe", moduuli.id);
    }
  }
  const omat = (typeof omaTieto === "function" && omaTieto("etapit")) || null;
  const lista = Array.isArray(omat) ? omat : (omat && omat.etapit) || [];
  for (const etappi of lista) {
    const aika = new Date(etappi.pvm);
    if (!Number.isFinite(aika.getTime())) continue;
    lisaa_(aika, etappi.nimi || "Etappi", "etappi", null);
  }
  return merkit;
}

function kalenterinKesto(sekunnit) {
  const min = Math.round((sekunnit || 0) / 60);
  if (min < 60) return `${min} min`;
  const tunnit = Math.floor(min / 60);
  const loput = min % 60;
  return loput ? `${tunnit} h ${loput} min` : `${tunnit} h`;
}

/* Mistä kalenteriin tultiin, jotta paluunuoli vie takaisin sinne eikä
   oletusvälilehdelle. */
let kalenterinPaluulehti = null;

function avaaKalenteri() {
  /* Haetaan muiden aineiden tiedot taustalla. Kalenteri piirtyy heti
     laitteen omilla tiedoilla, ja täydentyy kun haku valmistuu. */
  haeMuidenAineidenTiedot();
  kalenterinKuukausi = null;
  kalenterinPaiva = null;
  kalenterinPaluulehti = valilehti;
  vaihdaValilehti("kalenteri");
}

function kalenteriSivu() {
  const nyt = new Date();
  if (!kalenterinKuukausi) {
    kalenterinKuukausi = new Date(nyt.getFullYear(), nyt.getMonth(), 1);
  }
  const loki = kaikkienAineidenLoki();
  const merkit = kalenterinMerkkipaivat();

  const rajat = kalenterinRajat(loki, merkit, nyt);
  if (rajat.kuukausi(kalenterinKuukausi) < rajat.kuukausi(rajat.alku)) {
    kalenterinKuukausi = new Date(rajat.alku);
  }

  const juuri = el("div", "yo-sivu");

  const otsake = el("div", "yo-otsake");
  lisaa(otsake, el("h1", null,
    kalenterinKielella("Opiskeluhistoria", "Study history")));
  const kaikkiSek = Object.values(loki).reduce((s, p) => s + paivanSumma(p), 0);
  lisaa(otsake, el("span", "yo-haalea yo-pieni",
    `${kalenterinKesto(kaikkiSek)} ${kalenterinKielella("yhteensä", "in total")}`));
  lisaa(juuri, otsake);
  lisaa(juuri, kalenterinAine_erittely(loki));

  lisaa(juuri, kalenteriRuudukko(loki, merkit, nyt));
  if (kalenterinPaiva) lisaa(juuri, kalenterinPaivanSivu(loki, merkit));
  lisaa(juuri, kalenterinTulevat(merkit, nyt));
  return juuri;
}

/* Kalenterin rajat. Taaksepäin ei pääse pidemmälle kuin mistä tietoa on:
   kirjanpito alkoi vasta kun se rakennettiin, eikä tyhjiä kuukausia ole
   syytä selata. Eteenpäin pääsee viimeiseen merkkipäivään asti, koska
   kokeet ovat se, mitä tulevaisuudesta halutaan katsoa. */
function kalenterinRajat(loki, merkit, nyt) {
  const kuukausi = (d) => d.getFullYear() * 12 + d.getMonth();
  const kuukaudeksi = (avain) => {
    const osat = avain.split("-").map(Number);
    return new Date(osat[0], osat[1] - 1, 1);
  };

  let alku = new Date(nyt.getFullYear(), nyt.getMonth(), 1);
  for (const avain of Object.keys(loki)) {
    const p = kuukaudeksi(avain);
    if (kuukausi(p) < kuukausi(alku)) alku = p;
  }
  let loppu = new Date(nyt.getFullYear(), nyt.getMonth(), 1);
  for (const avain of Object.keys(merkit)) {
    const p = kuukaudeksi(avain);
    if (kuukausi(p) > kuukausi(loppu)) loppu = p;
  }
  return { alku, loppu, kuukausi };
}

/* Päivän kaikkien aineiden ja kummankin ämpärin summa. */
function paivanSumma(paiva) {
  return Object.values(paiva || {})
    .reduce((s, o) => s + (o.appi || 0) + (o.muu || 0), 0);
}

/* Kokonaisaika aineittain. Otsikon luku on kaikkien aineiden summa, mikä ei
   kerro mihin aika on mennyt – tämä rivi kertoo.

   Kirjoitettu koe jätetään pois: ruotsi on tehty, eikä sen aika kuvaa enää
   mitään tulevaa. Siksi rivien summa voi olla otsikon lukua pienempi, eikä
   sitä esitetä summana. */
function kalenterinAine_erittely(loki) {
  const ajat = new Map();
  for (const paiva of Object.values(loki)) {
    for (const [aineId, osuus] of Object.entries(paiva)) {
      ajat.set(aineId, (ajat.get(aineId) || 0) + (osuus.appi || 0) + (osuus.muu || 0));
    }
  }

  const rivit = AINEET
    .filter((m) => !(m.laskuri && m.laskuri.tehty) && ajat.get(m.id))
    .map((m) => ({ moduuli: m, sek: ajat.get(m.id) }));
  if (!rivit.length) return el("div");

  /* Sama rivimuoto kuin Edessä-kortissa: tunnus vasemmalla, nimi keskellä,
     luku oikealla. Aineen kuvake on sama laatta kuin ainevalinnassa ja
     päivänäkymässä, jolloin aine tunnistetaan samasta merkistä kaikkialla. */
  const kortti = el("div", "yo-kortti");
  lisaa(kortti, el("h2", "yo-kortin-otsikko",
    kalenterinKielella("Aineittain", "By subject")));
  for (const { moduuli, sek } of rivit) {
    const rivi = el("div", "yo-lokirivi kalenteri-ainetotal");
    lisaa(rivi, moduuli.lippu ? lippulaatta(moduuli.lippu) : tunnuslaatta(moduuli));
    lisaa(rivi, el("span", "yo-lokirivi-nimi", aineenNimi(moduuli)));
    lisaa(rivi, el("span", "kalenteri-aika", kalenterinKesto(sek)));
    lisaa(kortti, rivi);
  }
  return kortti;
}

function kalenteriRuudukko(loki, merkit, nyt) {
  const kortti = el("div", "yo-kortti");
  const rajat = kalenterinRajat(loki, merkit, nyt);
  const nykyinen = rajat.kuukausi(kalenterinKuukausi);

  const ohjain = el("div", "kalenteri-ohjain");
  const taakse = el("button", "yo-nappi", "‹");
  taakse.type = "button";
  taakse.dataset.laji = "vaalea";
  taakse.disabled = nykyinen <= rajat.kuukausi(rajat.alku);
  taakse.setAttribute("aria-label", kalenterinKielella("Edellinen kuukausi", "Previous month"));
  taakse.addEventListener("click", () => {
    kalenterinKuukausi = new Date(kalenterinKuukausi.getFullYear(),
                                  kalenterinKuukausi.getMonth() - 1, 1);
    kalenterinPaiva = null;
    piirra();
  });
  const kuukaudet = kalenterinKielella(KUUKAUDET, KUUKAUDET_EN);
  const nimi = el("h2", "yo-kortin-otsikko",
    `${kuukaudet[kalenterinKuukausi.getMonth()]} ${kalenterinKuukausi.getFullYear()}`);
  const eteen = el("button", "yo-nappi", "›");
  eteen.type = "button";
  eteen.dataset.laji = "vaalea";
  eteen.disabled = nykyinen >= rajat.kuukausi(rajat.loppu);
  eteen.setAttribute("aria-label", kalenterinKielella("Seuraava kuukausi", "Next month"));
  eteen.addEventListener("click", () => {
    kalenterinKuukausi = new Date(kalenterinKuukausi.getFullYear(),
                                  kalenterinKuukausi.getMonth() + 1, 1);
    kalenterinPaiva = null;
    piirra();
  });
  lisaa(ohjain, taakse, nimi, eteen);
  lisaa(kortti, ohjain);

  const ruudukko = el("div", "kalenteri");
  for (const paiva of kalenterinKielella(VIIKONPAIVAT, VIIKONPAIVAT_EN)) {
    lisaa(ruudukko, el("div", "kalenteri-otsikko", paiva));
  }

  /* Viikko alkaa maanantaista: getDay() antaa sunnuntain nollana. */
  const ensimmainen = new Date(kalenterinKuukausi);
  const alkuSiirto = (ensimmainen.getDay() + 6) % 7;
  for (let i = 0; i < alkuSiirto; i++) lisaa(ruudukko, el("div", "kalenteri-tyhja"));

  const paiviaKuussa = new Date(kalenterinKuukausi.getFullYear(),
                                kalenterinKuukausi.getMonth() + 1, 0).getDate();
  for (let p = 1; p <= paiviaKuussa; p++) {
    const pvm = new Date(kalenterinKuukausi.getFullYear(),
                         kalenterinKuukausi.getMonth(), p);
    const avain = paivaAvain(pvm);
    const paivanLoki = loki[avain] || {};
    const summa = paivanSumma(paivanLoki);

    const solu = el("button", "kalenteri-paiva");
    solu.type = "button";
    if (avain === paivaAvain(nyt)) solu.dataset.tanaan = "1";
    if (avain === kalenterinPaiva) solu.dataset.auki = "1";
    if (merkit[avain]) solu.dataset.merkki = "1";
    lisaa(solu, el("span", "kalenteri-numero", String(p)));

    /* Palkki on aina koko solun levyinen ja kertoo vain aineiden
       keskinäisen suhteen. Aiemmin pituus kuvasi päivän osuutta kuukauden
       parhaasta, mikä tuotti kaksi ongelmaa: sama 72 minuutin päivä näytti
       eri pituiselta eri kuukausina, eikä lyhyen päivän 8 prosentin
       palkkiin mahtunut kahta väriä luettavasti.

       Määrä luetaan numerosta, joka näkyy nyt myös puhelimessa – ilman
       sitä mobiilikalenterista katoaisi määrä kokonaan. */
    if (summa) {
      lisaa(solu, el("span", "kalenteri-maara", kalenterinKesto(summa)));
      const palkki = el("span", "kalenteri-palkki");
      for (const moduuli of AINEET) {
        const osuus = paivanLoki[moduuli.id];
        const yhteensa = osuus ? (osuus.appi || 0) + (osuus.muu || 0) : 0;
        if (!yhteensa) continue;
        const osa = el("i");
        osa.dataset.aine = moduuli.id;
        osa.style.flex = String(yhteensa);
        lisaa(palkki, osa);
      }
      lisaa(solu, palkki);
    }

    solu.addEventListener("click", () => {
      kalenterinPaiva = kalenterinPaiva === avain ? null : avain;
      piirra();
    });
    lisaa(ruudukko, solu);
  }
  lisaa(kortti, ruudukko);
  return kortti;
}

function kalenterinPaivanSivu(loki, merkit) {
  const kortti = el("div", "yo-kortti");
  const osat = kalenterinPaiva.split("-").map(Number);
  const pvm = new Date(osat[0], osat[1] - 1, osat[2]);

  const ylarivi = el("div", "yo-otsake");
  lisaa(ylarivi, el("h2", "yo-kortin-otsikko",
    pvm.toLocaleDateString(kalenterinKielella("fi-FI", "en-GB"),
      { weekday: "long", day: "numeric", month: "long" })));
  const paivanLoki = loki[kalenterinPaiva] || {};
  const summa = paivanSumma(paivanLoki);
  lisaa(ylarivi, el("span", "yo-haalea yo-pieni", kalenterinKesto(summa)));
  lisaa(kortti, ylarivi);

  for (const merkki of merkit[kalenterinPaiva] || []) {
    const rivi = el("div", "kalenteri-merkkirivi");
    rivi.dataset.laji = merkki.laji;
    lisaa(rivi, el("span", null, merkki.teksti));
    lisaa(kortti, rivi);
  }

  if (!summa) {
    lisaa(kortti, el("p", "yo-haalea yo-pieni",
      kalenterinKielella("Ei opiskeltua aikaa tältä päivältä.",
                         "No study time recorded for this day.")));
  }

  /* Aineittain, ja sen sisällä erikseen mitattu ja käsin kirjattu. Muualla
     tehtyä voi korjata, mitattua ei: mittaus on tapahtunut, arvio on
     arvio. */
  for (const moduuli of AINEET) {
    const osuus = paivanLoki[moduuli.id] || { appi: 0, muu: 0 };
    const yhteensa = (osuus.appi || 0) + (osuus.muu || 0);
    const muokattava = kalenterinPaiva <= paivaAvain(Date.now());
    if (!yhteensa && !muokattava) continue;

    const rivi = el("div", "kalenteri-ainerivi");
    rivi.dataset.aine = moduuli.id;
    lisaa(rivi, moduuli.lippu ? lippulaatta(moduuli.lippu) : tunnuslaatta(moduuli));

    const teksti = el("div", "kasvaa");
    lisaa(teksti, el("div", null, aineenNimi(moduuli)));
    const erittely = el("div", "t-nano haalein");
    if (osuus.appi) {
      erittely.textContent = `${kalenterinKielella("Abiapissa", "In Abiappi")} `
        + kalenterinKesto(osuus.appi);
    }
    if (osuus.muu) {
      erittely.textContent += `${osuus.appi ? " · " : ""}`
        + `${kalenterinKielella("muualla", "elsewhere")} ${kalenterinKesto(osuus.muu)}`;
    }
    if (erittely.textContent) lisaa(teksti, erittely);
    lisaa(rivi, teksti);

    lisaa(rivi, el("span", "kalenteri-aika",
      yhteensa ? kalenterinKesto(yhteensa) : "–"));

    /* Korjaus koskee vain muualla tehtyä. Napit muuttavat sitä
       varttitunnin askelin, mikä riittää arviolle eikä vaadi näppäimistöä. */
    if (muokattava) {
      const saato = el("div", "kalenteri-saato");
      for (const askel of [-15, 15]) {
        const nappi = el("button", null, askel > 0 ? "+" : "−");
        nappi.type = "button";
        nappi.setAttribute("aria-label",
          `${aineenNimi(moduuli)} ${kalenterinKielella("muualla", "elsewhere")} `
          + `${askel} min`);
        nappi.disabled = askel < 0 && !osuus.muu;
        nappi.addEventListener("click", () => {
          const muutos = Math.max(askel * 60, -(osuus.muu || 0));
          kirjaaMuuAikaAineelle(moduuli.id, muutos, pvm.getTime());
          piirra();
        });
        lisaa(saato, nappi);
      }
      lisaa(rivi, saato);
    }
    lisaa(kortti, rivi);
  }
  return kortti;
}

/* Tulevat merkkipäivät omana listanaan: kalenterissa ne näkyvät vasta kun
   oikeaan kuukauteen selaa, ja koepäivä on se, jota vasten kaikki muu
   mitataan. */
function kalenterinTulevat(merkit, nyt) {
  const tulevat = [];
  for (const [avain, lista] of Object.entries(merkit)) {
    const osat = avain.split("-").map(Number);
    const pvm = new Date(osat[0], osat[1] - 1, osat[2]);
    if (pvm.getTime() < nyt.getTime() - 86400000) continue;
    for (const merkki of lista) tulevat.push({ pvm, ...merkki });
  }
  tulevat.sort((a, b) => a.pvm - b.pvm);
  if (!tulevat.length) return el("div");

  const kortti = el("div", "yo-kortti");
  lisaa(kortti, el("h2", "yo-kortin-otsikko",
    kalenterinKielella("Edessä", "Coming up")));
  for (const merkki of tulevat) {
    const rivi = el("button", "yo-lokirivi");
    rivi.type = "button";
    const paivia = Math.ceil((merkki.pvm.getTime() - Date.now()) / 86400000);
    lisaa(rivi, el("span", "yo-pisteluku-teksti",
      `${Math.max(0, paivia)} ${kalenterinKielella("pv", "d")}`));
    lisaa(rivi, el("span", "yo-lokirivi-nimi", merkki.teksti));
    lisaa(rivi, el("span", "yo-pieni yo-haalea",
      merkki.pvm.toLocaleDateString(kalenterinKielella("fi-FI", "en-GB"))));
    rivi.addEventListener("click", () => {
      kalenterinKuukausi = new Date(merkki.pvm.getFullYear(), merkki.pvm.getMonth(), 1);
      kalenterinPaiva = paivaAvain(merkki.pvm);
      piirra();
      window.scrollTo(0, 0);
    });
    lisaa(kortti, rivi);
  }
  return kortti;
}

/* ==========================================================================
   Muualla tehty työ

   Kirjan tehtävät ja paperilla laskeminen eivät näy sovelluksen kellossa,
   joten niitä varten on oma kello. Se käy seinäkellosta eikä tikityksestä:
   aloitushetki tallennetaan, ja kulunut aika lasketaan siitä. Niin kello
   kestää sivun sulkemisen, puhelimen lukituksen ja laitteen vaihdon.

   Kirjattu aika menee omaan ämpäriinsä, eikä sekoitu mitattuun. Kalenteri
   näyttää ne erikseen: "Abiapissa" ja "muualla".
   ========================================================================== */

/* Yli kuuden tunnin yhtäjaksoinen kirjaus on käytännössä aina unohtunut
   kello. Sitä ei kirjata kysymättä. */
const MUUN_KELLON_EPAILYRAJA = 6 * 3600;

let muunKellonAjastin = null;

function muunKellonTila() {
  const kello = edistyminen && edistyminen.muuKello;
  return kello && kello.alkoi ? kello : null;
}

function kaynnistaMuuKello() {
  edistyminen.muuKello = { alkoi: Date.now(), muokattu: Date.now() };
  tallenna();
  piirra();
}

function peruMuuKello() {
  edistyminen.muuKello = { alkoi: null, muokattu: Date.now() };
  tallenna();
  piirra();
}

/* Kirjaus voi mennä toiselle aineelle kuin se, joka on auki: kello
   käynnistetään siitä näkymästä, joka sattuu olemaan esillä, eikä se kerro
   mitä pöydällä tehdään. Toisen aineen edistyminen luetaan ja kirjoitetaan
   suoraan, koska vain avoin aine on muistissa. */
function kirjaaMuuAikaAineelle(aineId, sekunnit, aika) {
  if (!sekunnit) return;
  if (aine && aineId === aine.id) {
    kirjaaMuuAika(sekunnit, aika);
    edistyminen.aikalokiMuuMuokattu = edistyminen.aikalokiMuuMuokattu || {};
    edistyminen.aikalokiMuuMuokattu[paivaAvain(aika || Date.now())] = Date.now();
    tallenna();
    return;
  }
  const moduuli = AINEET.find((m) => m.id === aineId);
  if (!moduuli) return;
  try {
    const raaka = localStorage.getItem(moduuli.tallennusavain);
    const tiedot = raaka ? JSON.parse(raaka) : {};
    /* Versionumero on pakko asettaa. Lataaja hylkää ilman sitä koko
       varaston äänettömästi, jolloin kirjattu aika katoaa lukiessa ja
       ylikirjoittuu seuraavalla tallennuksella. Aine, jota ei ole vielä
       avattu, saa tässä ensimmäisen varastonsa; loput kentät täyttyvät
       oletuksista, kun aine aukeaa. */
    tiedot.versio = 1;
    tiedot.aikalokiMuu = tiedot.aikalokiMuu || {};
    tiedot.aikalokiMuuMuokattu = tiedot.aikalokiMuuMuokattu || {};
    const paiva = paivaAvain(aika || Date.now());
    const uusi = Math.max(0, (tiedot.aikalokiMuu[paiva] || 0) + sekunnit);
    if (uusi) tiedot.aikalokiMuu[paiva] = uusi;
    else delete tiedot.aikalokiMuu[paiva];
    tiedot.aikalokiMuuMuokattu[paiva] = Date.now();
    localStorage.setItem(moduuli.tallennusavain, JSON.stringify(tiedot));
  } catch { /* tallennus voi olla täynnä; kirjaus menetetään, ei kaadu */ }
}

/* Pysäytys kysyy aineen: kello käynnistetään siitä näkymästä, joka sattuu
   olemaan esillä, eikä se tiedä mitä pöydällä tehdään. Oletuksena avoin
   aine, koska useimmiten se on oikea. */
function pysaytaMuuKello(kello) {
  const sekunnit = Math.floor((Date.now() - kello.alkoi) / 1000);
  if (sekunnit < 60) {
    if (!confirm(aineTeksti("muuKelloLyhyt",
      "Alle minuutti. Kirjataanko silti?"))) { peruMuuKello(); return; }
  }

  avaaLevy(aineTeksti("muuKelloMihin", "Mihin aika kirjataan?"), (sisus, sulje) => {
    lisaa(sisus, el("p", "t-pieni haalea",
      `${kalenterinKesto(sekunnit)} · ${new Date(kello.alkoi)
        .toLocaleDateString(kalenterinKielella("fi-FI", "en-GB"))}`));

    /* Epäilyttävän pitkä mittaus sanotaan ääneen, muttei estetä: kuuden
       tunnin lukupäivä on mahdollinen, unohtunut kello todennäköisempi. */
    if (sekunnit > MUUN_KELLON_EPAILYRAJA) {
      const varo = el("p", "t-pieni yo-viesti");
      varo.dataset.savy = "varo";
      varo.textContent = aineTeksti("muuKelloPitka",
        "Tämä on pitkä yhtäjaksoinen aika. Tarkista, ettei kello jäänyt päälle.");
      lisaa(sisus, varo);
    }

    for (const moduuli of AINEET) {
      const nappi = el("button", "muukello-aine");
      nappi.type = "button";
      lisaa(nappi, moduuli.lippu ? lippulaatta(moduuli.lippu) : tunnuslaatta(moduuli));
      lisaa(nappi, el("span", "kasvaa", aineenNimi(moduuli)));
      nappi.addEventListener("click", () => {
        kirjaaMuuAikaAineelle(moduuli.id, sekunnit, kello.alkoi);
        peruMuuKello();
        sulje();
      });
      lisaa(sisus, nappi);
    }
  });
}

/* Kellon kortti tilannesivulle. Käynnissä oleva kello päivittää vain oman
   lukunsa, ei koko sivua: sekunnin välein piirretty sivu veisi fokuksen
   ja vierityskohdan. */
function muunKellonKortti() {
  const kortti = el("div", "yo-kortti muukello");
  const kaynnissa = muunKellonTila();

  const ylarivi = el("div", "yo-otsake");
  lisaa(ylarivi, el("h2", "yo-kortin-otsikko",
    aineTeksti("muuKelloOtsikko", "Opiskelu muualla")));
  lisaa(kortti, ylarivi);

  if (!kaynnissa) {
    lisaa(kortti, el("p", "yo-pieni yo-haalea", aineTeksti("muuKelloSelite",
      "Kirjan tehtävät ja paperilla laskeminen eivät näy sovelluksen "
      + "kellossa. Käynnistä tämä, niin aika tulee mukaan.")));
    const nappi = el("button", "yo-nappi", aineTeksti("muuKelloAloita", "Käynnistä kello"));
    nappi.type = "button";
    nappi.dataset.laji = "tumma";
    nappi.addEventListener("click", kaynnistaMuuKello);
    lisaa(kortti, lisaa(el("div", "yo-linkit"), nappi));
    return kortti;
  }

  const rivi = el("div", "muukello-rivi");
  const naytto = el("span", "yo-ajanotto-luku",
    yoAika(Math.floor((Date.now() - kaynnissa.alkoi) / 1000)));
  naytto.id = "muukello-luku";
  lisaa(rivi, naytto);
  lisaa(kortti, rivi);

  if (muunKellonAjastin) clearInterval(muunKellonAjastin);
  muunKellonAjastin = setInterval(() => {
    const solmu = document.getElementById("muukello-luku");
    if (!solmu) { clearInterval(muunKellonAjastin); muunKellonAjastin = null; return; }
    const nyt = muunKellonTila();
    if (!nyt) return;
    solmu.textContent = yoAika(Math.floor((Date.now() - nyt.alkoi) / 1000));
  }, 1000);

  const napit = el("div", "yo-linkit");
  const lopeta = el("button", "yo-nappi", aineTeksti("muuKelloLopeta", "Pysäytä ja kirjaa"));
  lopeta.type = "button";
  lopeta.dataset.laji = "tumma";
  lopeta.addEventListener("click", () => pysaytaMuuKello(kaynnissa));
  lisaa(napit, lopeta);
  const peru = el("button", "yo-nappi", aineTeksti("muuKelloPeru", "Hylkää"));
  peru.type = "button";
  peru.dataset.laji = "vaalea";
  peru.addEventListener("click", () => {
    if (confirm(aineTeksti("muuKelloPeruVarmistus",
      "Hylätäänkö mittaus kirjaamatta?"))) peruMuuKello();
  });
  lisaa(napit, peru);
  lisaa(kortti, napit);
  return kortti;
}
