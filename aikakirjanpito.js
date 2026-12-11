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

/* Jokaisen aineen päiväloki. Luetaan levyltä, paitsi avoin aine muistista,
   jonka loki on tuoreempi kuin viimeksi tallennettu. */
function kaikkienAineidenLoki() {
  const loki = {};
  const lisaa_ = (paiva, aineId, sekunnit) => {
    if (!sekunnit) return;
    loki[paiva] = loki[paiva] || {};
    loki[paiva][aineId] = (loki[paiva][aineId] || 0) + sekunnit;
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
    }

    for (const [paiva, sekunnit] of Object.entries(tiedot.aikaloki || {})) {
      lisaa_(paiva, moduuli.id, sekunnit);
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
      lisaa_(moduuli.laskuri.paiva, moduuli.laskuri.nimi, "koe", moduuli.id);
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
  const kaikkiSek = Object.values(loki)
    .reduce((s, p) => s + Object.values(p).reduce((a, b) => a + b, 0), 0);
  lisaa(otsake, el("span", "yo-haalea yo-pieni",
    `${kalenterinKesto(kaikkiSek)} ${kalenterinKielella("yhteensä", "in total")}`));
  lisaa(juuri, otsake);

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
  /* Palkin korkeus suhteutetaan kuukauden parhaaseen päivään: kiinteä
     maksimi tekisi hiljaisesta kuukaudesta tyhjän näköisen. */
  let paras = 0;
  for (let p = 1; p <= paiviaKuussa; p++) {
    const avain = paivaAvain(new Date(kalenterinKuukausi.getFullYear(),
                                      kalenterinKuukausi.getMonth(), p));
    const summa = Object.values(loki[avain] || {}).reduce((a, b) => a + b, 0);
    paras = Math.max(paras, summa);
  }

  for (let p = 1; p <= paiviaKuussa; p++) {
    const pvm = new Date(kalenterinKuukausi.getFullYear(),
                         kalenterinKuukausi.getMonth(), p);
    const avain = paivaAvain(pvm);
    const paivanLoki = loki[avain] || {};
    const summa = Object.values(paivanLoki).reduce((a, b) => a + b, 0);

    const solu = el("button", "kalenteri-paiva");
    solu.type = "button";
    if (avain === paivaAvain(nyt)) solu.dataset.tanaan = "1";
    if (avain === kalenterinPaiva) solu.dataset.auki = "1";
    if (merkit[avain]) solu.dataset.merkki = "1";
    lisaa(solu, el("span", "kalenteri-numero", String(p)));

    /* Vaakapalkki solun alareunassa: pystypylväs jäi pienessä solussa
       muutaman pikselin korkuiseksi eikä kertonut mitään. Palkin pituus
       on päivän osuus kuukauden parhaasta, ja se jakautuu aineittain,
       joten päivästä näkee myös mitä tehtiin eikä vain kuinka kauan. */
    if (summa) {
      lisaa(solu, el("span", "kalenteri-maara",
        `${Math.round(summa / 60)} min`));
      const palkki = el("span", "kalenteri-palkki");
      palkki.style.width = `${paras ? Math.max(8, (summa / paras) * 100) : 0}%`;
      for (const moduuli of AINEET) {
        const osuus = paivanLoki[moduuli.id];
        if (!osuus) continue;
        const osa = el("i");
        osa.dataset.aine = moduuli.id;
        osa.style.flex = String(osuus);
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
  const summa = Object.values(paivanLoki).reduce((a, b) => a + b, 0);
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
    return kortti;
  }

  for (const moduuli of AINEET) {
    const osuus = paivanLoki[moduuli.id];
    if (!osuus) continue;
    const rivi = el("div", "kalenteri-ainerivi");
    rivi.dataset.aine = moduuli.id;
    lisaa(rivi, moduuli.lippu ? lippulaatta(moduuli.lippu) : tunnuslaatta(moduuli));
    lisaa(rivi, el("span", "kasvaa", moduuli.nimi));
    const palkki = el("div", "yo-palkki");
    const tayte = el("div", "yo-palkki-tayte");
    tayte.style.width = `${(osuus / summa) * 100}%`;
    lisaa(palkki, tayte);
    lisaa(rivi, palkki);
    lisaa(rivi, el("span", "kalenteri-aika", kalenterinKesto(osuus)));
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
      merkki.pvm.toLocaleDateString("fi-FI")));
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
