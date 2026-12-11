"use strict";

/* ==========================================================================
   Koesimulaatio

   Oikea pitkän matematiikan koe kestää kuusi tuntia, ja siinä on kolme osaa.
   A-osa tehdään ilman CAS-laskinta ja palautetaan ennen kuin laskimen saa
   käyttöön – sen jälkeen A-osan vastauksiin ei enää kosketa. Kustakin osasta
   arvostellaan vain sallittu määrä tehtäviä, ja opiskelija valitsee itse
   mitkä. Arvosana tulee sen kokeen omista pisterajoista.

   Kaikki nämä säännöt ovat täällä, koska ilman niitä simulaatio antaisi
   liian hyvän tuloksen eikä kertoisi mitään oikeasta kokeesta.
   ========================================================================== */

const KOE_KESTO_SEK = 6 * 60 * 60;
const ARVOSANAT = ["L", "E", "M", "C", "B", "A"];

let yoAvoinKoe = null;     // koetunnus, kun koenäkymä on auki
let yoKoeTehtava = null;   // avoinna oleva tehtävä koenäkymässä
let yoKello = null;        // kellon ajastin, jotta se voidaan pysäyttää

function yoKokeet() {
  edistyminen.yoKokeet = edistyminen.yoKokeet || {};
  return edistyminen.yoKokeet;
}

function yoIstunto(koe) { return yoKokeet()[koe] || null; }

/* Jokainen muutos leimataan, jotta synkronointi osaa valita tuoreimman
   istunnon kahden laitteen välillä. */
function yoKoeTallenna(istunto) {
  istunto.muokattu = Date.now();
  tallenna();
}

function yoAloitaKoe(koe) {
  const nyt = Date.now();
  yoKokeet()[koe] = {
    koe, aloitettu: nyt, kulunutSek: 0, kayntiin: nyt,
    aPalautettu: null, vaihe: "kirjoitus",
    vastaukset: {}, lasketut: [], arviot: {}, valmistunut: null,
  };
  tallenna();
}

/* Kulunut aika on tallennettu sekuntimäärä plus käynnissä oleva jakso.
   Näin tauko ei vaadi omaa ajastintaan eikä aika juokse välilehden
   ollessa kiinni. */
function yoKulunut(istunto) {
  const kaynnissa = istunto.kayntiin ? (Date.now() - istunto.kayntiin) / 1000 : 0;
  return Math.floor(istunto.kulunutSek + kaynnissa);
}

function yoTauolle(istunto) {
  istunto.kulunutSek = yoKulunut(istunto);
  istunto.kayntiin = null;
  yoKoeTallenna(istunto);
}

function yoJatka(istunto) {
  istunto.kayntiin = Date.now();
  yoKoeTallenna(istunto);
}

function yoAika(sekunnit) {
  const s = Math.max(0, Math.floor(sekunnit));
  const tunnit = Math.floor(s / 3600);
  const min = String(Math.floor((s % 3600) / 60)).padStart(2, "0");
  const sek = String(s % 60).padStart(2, "0");
  return `${tunnit}:${min}:${sek}`;
}

function yoKoeData(koe) {
  return yoAineisto.kokeet.find((k) => k.koe === koe) || null;
}

/* Tehtävät osittain, kunkin osan oma vastausraja mukana. */
function yoKoeOsat(koe) {
  const data = yoKoeData(koe);
  if (!data) return [];
  return data.osat.map((o) => ({
    ...o,
    tehtavat: data.tehtavat.filter((t) => t.osa === o.osa)
      .sort((a, b) => a.numero - b.numero),
  }));
}

const yoVastattu = (teksti) => Boolean(teksti && teksti.trim());

function yoArvosana(koe, pisteet) {
  const rajat = (yoAineisto.pisterajat || {})[koe];
  if (!rajat) return null;
  return ARVOSANAT.find((a) => pisteet >= rajat[a]) || "I";
}

function yoKoePisteet(istunto) {
  return istunto.lasketut.reduce(
    (summa, id) => summa + (istunto.arviot[id]?.pisteet || 0), 0);
}

/* ==========================================================================
   Kokonaisnäkymä
   ========================================================================== */
function yoKoeNakyma(koe) {
  const istunto = yoIstunto(koe);
  if (!istunto) { yoAvoinKoe = null; return yoKokeetSivu(); }
  if (istunto.vaihe === "kirjoitus") return yoKirjoitusNakyma(istunto);
  if (istunto.vaihe === "valinta")   return yoValintaNakyma(istunto);
  if (istunto.vaihe === "arvostelu") return yoArvosteluNakyma(istunto);
  return yoTulosNakyma(istunto);
}

/* ==========================================================================
   Kirjoitusvaihe
   ========================================================================== */
function yoKirjoitusNakyma(istunto) {
  const juuri = el("div", "yo-sivu");
  const osat = yoKoeOsat(istunto.koe);
  const kaikki = osat.flatMap((o) => o.tehtavat);
  if (!yoKoeTehtava || !kaikki.some((t) => t.id === yoKoeTehtava)) {
    yoKoeTehtava = kaikki[0]?.id || null;
  }

  /* Kello ja ohjaus */
  const paa = el("div", "yo-paa");
  const vasen = el("div");
  lisaa(vasen, el("span", "yo-silmakulma", "Koeharjoitus"));
  lisaa(vasen, el("h1", null, yoKokeenNimi(istunto.koe)));
  lisaa(paa, vasen);

  const kello = el("div", "yo-kello");
  const luku = el("div", "yo-kello-luku");
  lisaa(kello, luku);
  const tila = el("div", "yo-pieni yo-haalea");
  lisaa(kello, tila);
  lisaa(paa, kello);
  lisaa(juuri, paa);

  const paivitaKello = () => {
    const jaljella = KOE_KESTO_SEK - yoKulunut(istunto);
    luku.textContent = yoAika(jaljella);
    luku.dataset.loppu = jaljella <= 0 ? "1" : "";
    tila.textContent = istunto.kayntiin
      ? (jaljella <= 0 ? "aika loppui" : "käynnissä")
      : "tauolla";
  };
  paivitaKello();
  clearInterval(yoKello);
  /* Kello päivittyy suoraan solmuun: koko näkymän piirtäminen sekunnin
     välein tyhjentäisi vastauskentän ja veisi kirjoituskohdan. */
/* Koekello mittaa aikaa seinäkellosta eikä tikityksestä, joten päivälokiin
   kirjataan erotus viime kirjauksesta. Pelkkä sekunti per tikitys hukkaisi
   ajan, joka kului näkymän ollessa kiinni. */
  const kirjaaKoeaika = () => {
    const nyt = yoKulunut(istunto);
    kirjaaOpiskeluaika(nyt - (istunto.kirjattuSek || 0));
    istunto.kirjattuSek = nyt;
  };
  kirjaaKoeaika();
  yoKello = setInterval(() => {
    if (!document.contains(luku)) { clearInterval(yoKello); return; }
    kirjaaKoeaika();
    paivitaKello();
  }, 1000);

  const ohjaus = el("div", "yo-linkit");
  const taukoNappi = el("button", "yo-nappi", istunto.kayntiin ? "Tauko" : "Jatka");
  taukoNappi.type = "button";
  taukoNappi.dataset.laji = "vaalea";
  taukoNappi.addEventListener("click", () => {
    if (istunto.kayntiin) yoTauolle(istunto); else yoJatka(istunto);
    piirra();
  });
  lisaa(ohjaus, taukoNappi);

  if (!istunto.aPalautettu) {
    const palautaA = el("button", "yo-nappi", "Palauta A-osa");
    palautaA.type = "button";
    palautaA.dataset.laji = "vaalea";
    palautaA.addEventListener("click", () => {
      if (!confirm("Palautetaanko A-osa? Sen vastauksia ei voi enää muokata.")) return;
      istunto.aPalautettu = Date.now();
      yoKoeTallenna(istunto);
      piirra();
    });
    lisaa(ohjaus, palautaA);
  }

  const lopeta = el("button", "yo-nappi", "Lopeta kirjoittaminen");
  lopeta.type = "button";
  lopeta.dataset.laji = "tumma";
  lopeta.addEventListener("click", () => {
    yoTauolle(istunto);
    istunto.vaihe = "valinta";
    yoKoeTallenna(istunto);
    piirra();
    window.scrollTo(0, 0);
  });
  lisaa(ohjaus, lopeta);
  lisaa(juuri, ohjaus);

  if (istunto.aPalautettu) {
    const ilmo = el("div", "yo-ilmoitus");
    ilmo.dataset.savy = "ok";
    lisaa(ilmo, el("span", null,
      "A-osa on palautettu. CAS-laskin on nyt käytössä, eikä A-osan "
      + "vastauksiin voi enää koskea."));
    lisaa(juuri, ilmo);
  }

  /* Sisällys ja tehtävä vierekkäin */
  const ruudukko = el("div", "yo-koeruudukko");
  lisaa(ruudukko, yoKoeSisallys(istunto, osat));

  const tehtava = kaikki.find((t) => t.id === yoKoeTehtava);
  if (tehtava) lisaa(ruudukko, yoKoeTehtavaNakyma(istunto, tehtava));
  lisaa(juuri, ruudukko);
  return juuri;
}

function yoKoeSisallys(istunto, osat) {
  const lohko = el("nav", "yo-sisallys");
  lohko.setAttribute("aria-label", "Kokeen tehtävät");
  for (const osa of osat) {
    const otsikko = el("div", "yo-sisallys-osa");
    lisaa(otsikko, el("span", "yo-silmakulma", osa.otsikko));
    const vastattu = osa.tehtavat.filter((t) => yoVastattu(istunto.vastaukset[t.id])).length;
    lisaa(otsikko, el("span", "yo-pieni yo-haalea",
      `${osa.ohje} Vastattu ${vastattu}${osa.raja ? `/${osa.raja}` : ""}.`));
    lisaa(lohko, otsikko);
    for (const t of osa.tehtavat) {
      const nappi = el("button", "yo-sisallys-rivi");
      nappi.type = "button";
      if (t.id === yoKoeTehtava) nappi.dataset.auki = "1";
      lisaa(nappi, el("span", "yo-sisallys-numero", String(t.numero)));
      lisaa(nappi, el("span", "yo-sisallys-nimi", t.otsikko));
      if (yoVastattu(istunto.vastaukset[t.id])) {
        lisaa(nappi, el("span", "yo-sisallys-merkki", "✓"));
      }
      nappi.addEventListener("click", () => { yoKoeTehtava = t.id; piirra(); });
      lisaa(lohko, nappi);
    }
  }
  return lohko;
}

function yoKoeTehtavaNakyma(istunto, t) {
  const lohko = el("div", "yo-koetehtava");

  const anto = el("div", "yo-kortti");
  const meta = el("div", "yo-rivi-meta");
  lisaa(meta, yoOsatunnus(t.osa));
  lisaa(meta, yoSiru(`${t.pisteet} p.`));
  lisaa(anto, meta);
  lisaa(anto, el("h2", "yo-koetehtava-otsikko", `${t.numero}. ${t.otsikko}`));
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
  lisaa(lohko, anto);

  const vastauskortti = el("div", "yo-kortti");
  const lukittu = t.osa === "A" && istunto.aPalautettu;
  lisaa(vastauskortti, el("span", "yo-silmakulma",
    lukittu ? "Vastaus (A-osa palautettu)" : "Vastaus"));
  if (lukittu) {
    /* Palautettua A-osaa ei voi muokata, joten se näytetään sellaisenaan
       eikä editoria avata lainkaan. */
    const nakyma = el("div", "yo-teksti yo-lukittu");
    nakyma.innerHTML = istunto.vastaukset[t.id] || "<p>(tyhjä)</p>";
    lisaa(vastauskortti, nakyma);
  } else {
    const kentta = vastauskentta(istunto.vastaukset[t.id] || "",
      "Kirjoita ratkaisusi.");
    lisaa(vastauskortti, kentta.solmu);
    const talleta = () => {
      istunto.vastaukset[t.id] = kentta.html();
      yoKoeTallenna(istunto);
      /* Sisällyksen ✓ päivitetään suoraan, jottei koko näkymää tarvitse
         piirtää uudelleen kesken kirjoittamisen. */
      const rivi = [...document.querySelectorAll(".yo-sisallys-rivi")]
        .find((r) => r.querySelector(".yo-sisallys-nimi")?.textContent === t.otsikko);
      if (!rivi) return;
      const merkki = rivi.querySelector(".yo-sisallys-merkki");
      if (yoVastattu(istunto.vastaukset[t.id]) && !merkki) {
        lisaa(rivi, el("span", "yo-sisallys-merkki", "✓"));
      } else if (!yoVastattu(istunto.vastaukset[t.id]) && merkki) {
        merkki.remove();
      }
    };
    setInterval(() => { if (document.contains(kentta.solmu)) talleta(); }, 5000);
    kentta.solmu.addEventListener("focusout", talleta);
  }
  lisaa(lohko, vastauskortti);
  return lohko;
}

/* ==========================================================================
   Valintavaihe – mitkä vastaukset jätetään arvosteltaviksi
   ========================================================================== */
function yoValintaNakyma(istunto) {
  const juuri = el("div", "yo-sivu");
  const osat = yoKoeOsat(istunto.koe);
  const aikaLoppui = yoKulunut(istunto) >= KOE_KESTO_SEK;

  lisaa(juuri, el("h1", null, aikaLoppui ? "Aika loppui" : "Lopetetaanko kirjoittaminen?"));
  lisaa(juuri, el("p", "yo-haalea",
    "Valitse, mitkä vastaukset jätät arvosteltaviksi. Kuten oikeassa kokeessa, "
    + "kustakin osasta arvostellaan enintään sallittu määrä. Vastaamattomat "
    + "tehtävät ovat 0 pistettä."));

  const valitut = new Set(istunto.lasketut);
  const laskurit = new Map();

  for (const osa of osat) {
    const kortti = el("div", "yo-kortti");
    const ylarivi = el("div", "yo-otsake");
    lisaa(ylarivi, el("strong", null, osa.otsikko));
    const laskuri = el("span", "yo-pieni yo-haalea");
    lisaa(ylarivi, laskuri);
    lisaa(kortti, ylarivi);
    laskurit.set(osa.osa, { solmu: laskuri, osa });

    const vastatut = osa.tehtavat.filter((t) => yoVastattu(istunto.vastaukset[t.id]));
    if (!vastatut.length) {
      lisaa(kortti, el("p", "yo-pieni yo-haalea", "Ei vastauksia."));
    }
    for (const t of vastatut) {
      const rivi = el("label", "yo-valinta");
      const ruutu = el("input");
      ruutu.type = "checkbox";
      ruutu.checked = valitut.has(t.id);
      ruutu.addEventListener("change", () => {
        if (ruutu.checked) valitut.add(t.id); else valitut.delete(t.id);
        paivitaLaskurit();
      });
      lisaa(rivi, ruutu);
      lisaa(rivi, el("span", null, `${t.numero}. ${t.otsikko} (${t.pisteet} p.)`));
      lisaa(kortti, rivi);
    }
    lisaa(juuri, kortti);
  }

  const virhe = el("p", "yo-pieni yo-viesti");
  virhe.dataset.savy = "varo";

  function paivitaLaskurit() {
    let liikaa = false;
    for (const [tunnus, { solmu, osa }] of laskurit) {
      const n = osa.tehtavat.filter((t) => valitut.has(t.id)).length;
      solmu.textContent = `valittu ${n}/${osa.raja ?? "–"}`;
      const yli = osa.raja && n > osa.raja;
      solmu.dataset.savy = yli ? "varo" : "";
      if (yli) liikaa = true;
    }
    virhe.textContent = liikaa
      ? "Jostakin osasta on valittu liikaa tehtäviä. Poista valintoja."
      : "";
    return !liikaa;
  }
  paivitaLaskurit();
  lisaa(juuri, virhe);

  const napit = el("div", "yo-linkit");
  const takaisin = el("button", "yo-nappi", "Jatka kirjoittamista");
  takaisin.type = "button";
  takaisin.dataset.laji = "vaalea";
  takaisin.addEventListener("click", () => {
    istunto.vaihe = "kirjoitus";
    yoJatka(istunto);
    piirra();
  });
  lisaa(napit, takaisin);

  const eteenpain = el("button", "yo-nappi", "Siirry arvosteluun");
  eteenpain.type = "button";
  eteenpain.dataset.laji = "tumma";
  eteenpain.addEventListener("click", () => {
    if (!paivitaLaskurit()) return;
    istunto.lasketut = [...valitut];
    istunto.aPalautettu = istunto.aPalautettu || Date.now();
    istunto.vaihe = "arvostelu";
    yoKoeTallenna(istunto);
    piirra();
    window.scrollTo(0, 0);
  });
  lisaa(napit, eteenpain);
  lisaa(juuri, napit);
  return juuri;
}

/* ==========================================================================
   Arvosteluvaihe – jokainen laskettava tehtävä pisteytetään
   ========================================================================== */
function yoArvosteluNakyma(istunto) {
  const juuri = el("div", "yo-sivu");
  lisaa(juuri, el("h1", null, "Arvostelu"));
  lisaa(juuri, el("p", "yo-haalea",
    "Pisteytä jokainen arvosteltavaksi jätetty tehtävä. Saat jokaiselle "
    + "oman Claude-promptin, joka sisältää YTL:n hyvän vastauksen piirteet."));

  const kaikki = yoKoeOsat(istunto.koe).flatMap((o) => o.tehtavat);
  const lasketut = kaikki.filter((t) => istunto.lasketut.includes(t.id));

  for (const t of lasketut) {
    const arvio = istunto.arviot[t.id];
    const kortti = el("details", "yo-kortti yo-arvio");
    if (!arvio) kortti.open = true;
    const otsikko = el("summary");
    lisaa(otsikko, el("span", "yo-arvio-nimi", `${t.numero}. ${t.otsikko}`));
    lisaa(otsikko, el("span", "yo-pisteluku-teksti",
      arvio ? `${arvio.pisteet}/${t.pisteet}` : `–/${t.pisteet}`));
    lisaa(kortti, otsikko);

    const anto = el("details", "yo-avattava");
    lisaa(anto, el("summary", "yo-pieni", "Tehtävänanto"));
    lisaa(anto, yoSisalto(t.tehtavaHtml, "yo-teksti"));
    lisaa(kortti, anto);

    const ohje = el("details", "yo-ohje");
    lisaa(ohje, el("summary", null, "YTL:n hyvän vastauksen piirteet"));
    lisaa(ohje, yoSisalto(t.ohjeHtml, "yo-teksti"));
    lisaa(kortti, ohje);

    const vastaus = istunto.vastaukset[t.id] || "";
    lisaa(kortti, el("span", "yo-silmakulma", "Oma vastaus"));
    const vastausNakyma = el("div", "yo-teksti yo-vastausnakyma");
    vastausNakyma.innerHTML = vastaus || "<p>(tyhjä)</p>";
    lisaa(kortti, vastausNakyma);

    lisaa(kortti, yoKoeArviolohko(istunto, t, vastaus));
    lisaa(juuri, kortti);
  }

  const puuttuu = lasketut.filter((t) => !istunto.arviot[t.id]).length;
  const valmis = el("button", "yo-nappi",
    puuttuu ? `Arvioi vielä ${puuttuu}` : "Valmis: näytä tulos");
  valmis.type = "button";
  valmis.dataset.laji = "tumma";
  valmis.disabled = Boolean(puuttuu);
  valmis.addEventListener("click", () => {
    istunto.vaihe = "valmis";
    istunto.valmistunut = Date.now();
    /* Kokeen tehtävät siirtyvät nyt tehtäväpankkiin: niitä ei voi enää
       pilata, kun koe on tehty. */
    edistyminen.yoYritykset = edistyminen.yoYritykset || [];
    for (const id of istunto.lasketut) {
      const arvio = istunto.arviot[id];
      const tehtava = kaikki.find((x) => x.id === id);
      if (!arvio || !tehtava) continue;
      edistyminen.yoYritykset.push({
        tehtava: id, aika: istunto.valmistunut,
        pisteet: arvio.pisteet, maksimi: tehtava.pisteet,
        vastaus: istunto.vastaukset[id] || "",
        puuttui: arvio.puuttui, clauden: arvio.clauden,
        arvioija: arvio.arvioija, lahde: "koe",
      });
    }
    yoKoeTallenna(istunto);
    piirra();
    window.scrollTo(0, 0);
  });
  lisaa(juuri, lisaa(el("div", "yo-linkit"), valmis));
  return juuri;
}

function yoKoeArviolohko(istunto, t, vastaus) {
  const lohko = el("div");
  const napit = el("div", "yo-linkit");
  const kopioi = el("button", "yo-nappi", "Kopioi Claude-prompti");
  kopioi.type = "button";
  kopioi.dataset.laji = "tumma";
  kopioi.addEventListener("click", async () => {
    try {
      await navigator.clipboard.writeText(yoPrompti(t, vastaus));
      kopioi.textContent = "Kopioitu ✓";
      setTimeout(() => { kopioi.textContent = "Kopioi Claude-prompti"; }, 2500);
    } catch {
      kopioi.textContent = "Leikepöytä ei ole käytössä";
    }
  });
  lisaa(napit, kopioi);
  const claudeLinkki = el("a", "yo-nappi", "Avaa Claude.ai ↗");
  claudeLinkki.dataset.laji = "vaalea";
  claudeLinkki.href = "https://claude.ai/new";
  claudeLinkki.target = "_blank"; claudeLinkki.rel = "noopener";
  lisaa(napit, claudeLinkki);
  lisaa(lohko, napit);

  const aiempi = istunto.arviot[t.id] || {};
  const pisteet = el("input");
  pisteet.type = "number";
  pisteet.min = "0"; pisteet.max = String(t.pisteet); pisteet.step = "1";
  pisteet.className = "yo-pisteluku";
  if (aiempi.pisteet != null) pisteet.value = String(aiempi.pisteet);

  const viesti = el("span", "yo-pieni yo-viesti");
  const clauden = yoTekstikentta(3,
    `Liitä Clauden koko vastaus tähän. Pisteet luetaan rivistä "PISTEET: x/${t.pisteet}".`,
    aiempi.clauden);
  clauden.setAttribute("aria-label", "Clauden vastaus");
  clauden.addEventListener("input", () => {
    if (!clauden.value.trim()) { viesti.textContent = ""; return; }
    const luettu = yoLuePisteet(clauden.value, t.pisteet);
    if (luettu === null) {
      viesti.textContent = `Riviä "PISTEET: x/${t.pisteet}" ei löytynyt. Kirjoita pisteet itse.`;
      viesti.dataset.savy = "varo";
    } else {
      viesti.textContent = `Clauden pisteet: ${luettu}/${t.pisteet}`;
      viesti.dataset.savy = "ok";
      pisteet.value = String(luettu);
    }
  });
  lisaa(lohko, yoKentta("Clauden vastaus (valinnainen)", clauden, viesti));
  lisaa(lohko, yoKentta(`Pisteet (0–${t.pisteet})`, pisteet));

  const puuttui = yoTekstikentta(2, "esim. unohdin perustella merkkikaavion", aiempi.puuttui);
  puuttui.setAttribute("aria-label", "Mikä jäi puuttumaan?");
  lisaa(lohko, yoKentta("Mikä jäi puuttumaan?", puuttui));

  const tallennaNappi = el("button", "yo-nappi", "Tallenna pisteet");
  tallennaNappi.type = "button";
  tallennaNappi.dataset.laji = "vaalea";
  tallennaNappi.addEventListener("click", () => {
    if (pisteet.value === "") { viesti.textContent = "Kirjoita pisteet ensin."; viesti.dataset.savy = "varo"; return; }
    istunto.arviot[t.id] = {
      pisteet: Math.max(0, Math.min(t.pisteet, Math.round(Number(pisteet.value)))),
      puuttui: puuttui.value.trim(),
      clauden: clauden.value.trim(),
      arvioija: clauden.value.trim() ? "claude" : "itse",
    };
    yoKoeTallenna(istunto);
    piirra();
  });
  lisaa(lohko, lisaa(el("div", "yo-linkit"), tallennaNappi));
  return lohko;
}

/* ==========================================================================
   Tulos
   ========================================================================== */
function yoTulosNakyma(istunto) {
  const juuri = el("div", "yo-sivu");
  const pisteet = yoKoePisteet(istunto);
  const arvosana = yoArvosana(istunto.koe, pisteet);
  const rajat = (yoAineisto.pisterajat || {})[istunto.koe];
  const kaikki = yoKoeOsat(istunto.koe).flatMap((o) => o.tehtavat);

  lisaa(juuri, el("span", "yo-silmakulma", yoKokeenNimi(istunto.koe)));
  lisaa(juuri, el("h1", null, "Koe tehty"));

  const kortti = el("div", "yo-kortti");
  const paarivi = el("div", "yo-tulosrivi");
  const vasen = el("div");
  lisaa(vasen, el("div", "yo-tulospisteet", String(pisteet)));
  lisaa(vasen, el("div", "yo-pieni yo-haalea",
    `pistettä · aikaa käytetty ${yoAika(yoKulunut(istunto))}`));
  lisaa(paarivi, vasen);
  if (arvosana) {
    const oikea = el("div", "yo-tulosarvosana");
    lisaa(oikea, el("strong", null, arvosana));
    lisaa(oikea, el("div", "yo-pieni yo-haalea", "arvosana"));
    lisaa(paarivi, oikea);
  }
  lisaa(kortti, paarivi);

  if (rajat) {
    const rivi = el("div", "yo-rajat");
    for (const a of ARVOSANAT) {
      const merkki = el("span", "yo-raja", `${a} ${rajat[a]}`);
      if (pisteet >= rajat[a]) merkki.dataset.saavutettu = "1";
      lisaa(rivi, merkki);
    }
    lisaa(kortti, rivi);
    const seuraava = ARVOSANAT.slice().reverse().find((a) => rajat[a] > pisteet);
    if (seuraava) {
      lisaa(kortti, el("p", "yo-pieni yo-haalea",
        `Arvosanaan ${seuraava} olisi tarvittu vielä ${rajat[seuraava] - pisteet} pistettä.`));
    }
  }
  lisaa(juuri, kortti);

  /* Menetetyt pisteet tehtävittäin: tästä näkee mihin kannattaa palata. */
  const hukka = istunto.lasketut
    .map((id) => {
      const t = kaikki.find((x) => x.id === id);
      const arvio = istunto.arviot[id];
      return t && arvio ? { t, menetetty: t.pisteet - arvio.pisteet, arvio } : null;
    })
    .filter((x) => x && x.menetetty > 0)
    .sort((a, b) => b.menetetty - a.menetetty);

  if (hukka.length) {
    const lohko = el("div", "yo-kortti");
    lisaa(lohko, el("span", "yo-silmakulma", "Mistä pisteet jäivät"));
    for (const { t, menetetty, arvio } of hukka) {
      const rivi = el("div", "yo-hukkarivi");
      const nimi = el("div");
      lisaa(nimi, el("div", null, `${t.numero}. ${t.otsikko}`));
      if (arvio.puuttui) lisaa(nimi, el("div", "yo-pieni yo-haalea", arvio.puuttui));
      lisaa(rivi, nimi);
      lisaa(rivi, el("span", "yo-pisteluku-teksti", `−${menetetty} p.`));
      lisaa(lohko, rivi);
    }
    lisaa(juuri, lohko);
  }

  const napit = el("div", "yo-linkit");
  const pankkiin = el("button", "yo-nappi", "Tehtävät ovat nyt tehtäväpankissa");
  pankkiin.type = "button";
  pankkiin.dataset.laji = "tumma";
  pankkiin.addEventListener("click", () => {
    yoSuodatin = { kurssi: "", osa: "", vaikeus: "", tila: "", koe: istunto.koe };
    yoAvoinKoe = null;
    vaihdaValilehti("yotehtavat");
  });
  lisaa(napit, pankkiin);

  const takaisin = el("button", "yo-nappi", "Takaisin kokeisiin");
  takaisin.type = "button";
  takaisin.dataset.laji = "vaalea";
  takaisin.addEventListener("click", () => { yoAvoinKoe = null; piirra(); });
  lisaa(napit, takaisin);
  lisaa(juuri, napit);
  return juuri;
}
