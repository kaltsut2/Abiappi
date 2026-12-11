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
