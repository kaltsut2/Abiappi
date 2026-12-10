"use strict";

/* ==========================================================================
   Omat tehtävät

   Kaikkea ei löydy yo-kokeista: oppikirjan tehtävän, kokeen tai monisteen
   voi kirjoittaa tai valokuvata tähän ja pisteyttää samalla tavalla. Koska
   virallista pisteytysohjetta ei ole, Claude laatii sellaisen ensin itse.

   Omat tehtävät ovat Tehtävät-sivulla osiovalitsimen takana eivätkä omana
   välilehtenään: kuudes välilehti ei mahtuisi puhelimen alapalkkiin, ja
   kyse on samasta asiasta – tehtävien tekemisestä.
   ========================================================================== */

const KUVAN_LEVEYS = 1100;
const KUVAN_LAATU = 0.85;

let yoAvoinOma = null;

function yoOmat() {
  edistyminen.yoOmat = edistyminen.yoOmat || [];
  return edistyminen.yoOmat;
}

function yoUusiOma() {
  const oma = {
    id: `oma-${Date.now()}-${Math.random().toString(36).slice(2, 7)}`,
    otsikko: "", pisteet: 6, teksti: "", kuva: null,
    luotu: Date.now(), muokattu: Date.now(),
  };
  yoOmat().push(oma);
  tallenna();
  return oma;
}

/* Yritykset talletetaan samaan listaan kuin yo-tehtävien, omalla
   tunnusetuliitteellä: historia ja pisteiden luku toimivat silloin
   sellaisenaan eikä rinnakkaista kirjanpitoa synny. */
const yoOmanTunnus = (oma) => `oma:${oma.id}`;

function yoOmanYritykset(oma) {
  return (edistyminen.yoYritykset || [])
    .filter((y) => y.tehtava === yoOmanTunnus(oma))
    .slice().reverse();
}

/* Valokuva pienennetään ennen tallennusta: puhelimen ottama kuva on
   megatavuja, ja selaimen muisti loppuisi muutamaan tehtävään. */
async function yoPienennaKuva(tiedosto) {
  const kuva = await createImageBitmap(tiedosto);
  const suhde = Math.min(1, KUVAN_LEVEYS / kuva.width);
  const kangas = document.createElement("canvas");
  kangas.width = Math.round(kuva.width * suhde);
  kangas.height = Math.round(kuva.height * suhde);
  const piirto = kangas.getContext("2d");
  /* Valkoinen pohja, koska JPEG ei tunne läpinäkyvyyttä ja skannatun
     sivun läpinäkyvä tausta muuttuisi mustaksi. */
  piirto.fillStyle = "#fff";
  piirto.fillRect(0, 0, kangas.width, kangas.height);
  piirto.drawImage(kuva, 0, 0, kangas.width, kangas.height);
  kuva.close();
  return kangas.toDataURL("image/jpeg", KUVAN_LAATU);
}

function yoKuvaTiedostoista(siirto) {
  if (!siirto) return null;
  for (const kohde of Array.from(siirto.items || [])) {
    if (kohde.kind === "file" && kohde.type.startsWith("image/")) return kohde.getAsFile();
  }
  return null;
}

function yoOmaPrompti(oma, vastaus) {
  const osat = [oma.teksti.trim(),
                oma.kuva ? "(Tehtävä on myös kuvana: liitän kuvakaappauksen tämän viestin mukaan.)" : ""]
    .filter(Boolean).join("\n\n");
  return `Toimi ylioppilastutkintolautakunnan matematiikan sensorina (pitkä matematiikka). Tälle tehtävälle ei ole virallista pisteytysohjetta.

Tehtävä: ${oma.otsikko || "nimetön tehtävä"} (${oma.pisteet} p.)

<tehtava>
${osat || "(Tehtävä on kuvana: liitän kuvakaappauksen tämän viestin mukaan.)"}
</tehtava>

<opiskelijan_vastaus>
${(vastaus || "").trim() || "(tyhjä vastaus)"}
</opiskelijan_vastaus>

Ohjeet:
1. Ratkaise tehtävä ensin itse ja laadi lyhyt, YTL:n hyvän vastauksen piirteiden tyylinen pisteytys ${oma.pisteet} pisteelle.
2. Käy pisteytys läpi kohta kohdalta. Kerro jokaisesta kohdasta, saako vastaus pisteet vai ei, ja miksi.
3. Arvioi perustelut, välivaiheet, merkinnät ja vastauksen selkeys niin kuin sensori arvioisi. Pelkkä oikea lopputulos ei riitä.
4. Anna kokonaispisteet omalla rivillään muodossa: PISTEET: x/${oma.pisteet}
5. Kerro lopuksi yhdellä lauseella, mikä yksittäinen muutos olisi nostanut pisteitä eniten.`;
}

/* ==========================================================================
   Luettelo
   ========================================================================== */
function yoOmatSivu() {
  if (yoAvoinOma) {
    const oma = yoOmat().find((o) => o.id === yoAvoinOma);
    if (oma) return yoOmaSivu(oma);
    yoAvoinOma = null;
  }

  const juuri = el("div", "pino");
  const lista = yoOmat().slice().sort((a, b) => b.muokattu - a.muokattu);

  const uusi = el("button", "yo-nappi", "Uusi oma tehtävä");
  uusi.type = "button";
  uusi.dataset.laji = "tumma";
  uusi.addEventListener("click", () => {
    yoAvoinOma = yoUusiOma().id;
    piirra();
    window.scrollTo(0, 0);
  });
  lisaa(juuri, lisaa(el("div", "yo-linkit"), uusi));

  if (!lista.length) {
    const tyhja = el("div", "yo-kortti");
    lisaa(tyhja, el("p", "yo-haalea",
      "Ei vielä omia tehtäviä. Kirjoita tai valokuvaa oppikirjan tai kokeen "
      + "tehtävä, niin saat siihen saman pisteytyksen kuin yo-tehtäviin – "
      + "Claude laatii pisteytysohjeen itse."));
    lisaa(juuri, tyhja);
    return juuri;
  }

  const rivit = el("ul", "yo-lista");
  for (const oma of lista) {
    const kohta = el("li");
    const rivi = el("button", "yo-rivi");
    rivi.type = "button";
    if (oma.kuva) {
      const pikku = el("img", "yo-pikkukuva");
      pikku.src = oma.kuva;
      pikku.alt = "";
      lisaa(rivi, pikku);
    } else {
      lisaa(rivi, el("span", "yo-osa", "?"));
    }
    const paa = el("div", "yo-rivi-paa");
    lisaa(paa, el("span", "yo-rivi-otsikko", oma.otsikko || "Nimetön tehtävä"));
    lisaa(paa, el("span", "yo-haalea yo-pieni",
      new Date(oma.luotu).toLocaleDateString("fi-FI")));
    lisaa(rivi, paa);

    const meta = el("div", "yo-rivi-meta");
    const paras = yoOmanYritykset(oma)
      .reduce((p, y) => (!p || y.pisteet > p.pisteet ? y : p), null);
    lisaa(meta, yoSiru(paras ? `${paras.pisteet}/${oma.pisteet} p.` : `${oma.pisteet} p.`));
    lisaa(rivi, meta);

    rivi.addEventListener("click", () => {
      yoAvoinOma = oma.id; yoTauolla = false; piirra(); window.scrollTo(0, 0);
    });
    lisaa(kohta, rivi);
    lisaa(rivit, kohta);
  }
  lisaa(juuri, rivit);
  return juuri;
}

/* ==========================================================================
   Yksi oma tehtävä
   ========================================================================== */
function yoOmaSivu(oma) {
  const juuri = el("div", "yo-sivu");
  const muuttui = () => { oma.muokattu = Date.now(); tallenna(); };

  const ruudukko = el("div", "yo-ratkaisu");

  /* Vasen: tehtävän tiedot */
  const anto = el("div", "yo-kortti yo-anto");
  lisaa(anto, el("span", "yo-silmakulma", "Tehtävä"));

  const otsikko = el("input", "kentta");
  otsikko.type = "text";
  otsikko.value = oma.otsikko;
  otsikko.placeholder = "Tehtävän nimi";
  otsikko.setAttribute("aria-label", "Tehtävän nimi");
  otsikko.addEventListener("input", () => { oma.otsikko = otsikko.value; muuttui(); });
  lisaa(anto, otsikko);

  const pisteet = el("input");
  pisteet.type = "number";
  pisteet.min = "1"; pisteet.max = "20"; pisteet.step = "1";
  pisteet.className = "yo-pisteluku";
  pisteet.value = String(oma.pisteet);
  pisteet.addEventListener("input", () => {
    const arvo = Math.max(1, Math.min(20, Math.round(Number(pisteet.value) || 1)));
    oma.pisteet = arvo; muuttui();
  });
  lisaa(anto, yoKentta("Enimmäispisteet", pisteet));

  const teksti = yoTekstikentta(6,
    "Kirjoita tehtävänanto, tai jätä tyhjäksi jos liität sen kuvana.", oma.teksti);
  teksti.setAttribute("aria-label", "Tehtävänanto");
  teksti.addEventListener("input", () => { oma.teksti = teksti.value; muuttui(); });
  lisaa(anto, yoKentta("Tehtävänanto", teksti));

  lisaa(anto, yoKuvalohko(oma, muuttui));
  lisaa(ruudukko, anto);

  /* Oikea: vastaus ja pisteytys */
  const sivu = el("div", "yo-sivusarake");

  const vastauskortti = el("div", "yo-kortti");
  const ylarivi = el("div", "yo-otsake");
  lisaa(ylarivi, el("span", "yo-silmakulma", "Oma vastaus"));
  lisaa(ylarivi, yoAjanottoLohko(yoOmanTunnus(oma)));
  lisaa(vastauskortti, ylarivi);
  const vastaus = vastauskentta(oma.luonnos || "", "Kirjoita ratkaisusi.");
  lisaa(vastauskortti, vastaus.solmu);
  const talleta = () => { oma.luonnos = vastaus.html(); muuttui(); };
  setInterval(() => { if (document.contains(vastaus.solmu)) talleta(); }, 5000);
  vastaus.solmu.addEventListener("focusout", talleta);

  const napit = el("div", "yo-linkit");
  const kopioi = el("button", "yo-nappi", "Kopioi Claude-prompti");
  kopioi.type = "button";
  kopioi.dataset.laji = "tumma";
  kopioi.addEventListener("click", async () => {
    try {
      await navigator.clipboard.writeText(yoOmaPrompti(oma, vastaus.teksti()));
      kopioi.textContent = "Kopioitu ✓";
      setTimeout(() => { kopioi.textContent = "Kopioi Claude-prompti"; }, 2500);
    } catch { kopioi.textContent = "Leikepöytä ei ole käytössä"; }
  });
  lisaa(napit, kopioi);

  if (oma.kuva) {
    /* Kuva on kopioitava erikseen: promptin teksti ei voi sisältää sitä,
       ja leikepöytä ottaa kuvan vain PNG:nä. */
    const kuvaNappi = el("button", "yo-nappi", "Kopioi tehtävän kuva");
    kuvaNappi.type = "button";
    kuvaNappi.dataset.laji = "vaalea";
    kuvaNappi.addEventListener("click", async () => {
      try {
        const png = await yoKuvaPngksi(oma.kuva);
        await navigator.clipboard.write([new ClipboardItem({ "image/png": png })]);
        kuvaNappi.textContent = "Kuva kopioitu ✓";
      } catch {
        kuvaNappi.textContent = "Kuvaa ei voitu kopioida";
      }
      setTimeout(() => { kuvaNappi.textContent = "Kopioi tehtävän kuva"; }, 2500);
    });
    lisaa(napit, kuvaNappi);
  }

  const claudeLinkki = el("a", "yo-nappi", "Avaa Claude.ai ↗");
  claudeLinkki.dataset.laji = "vaalea";
  claudeLinkki.href = "https://claude.ai/new";
  claudeLinkki.target = "_blank"; claudeLinkki.rel = "noopener";
  lisaa(napit, claudeLinkki);
  lisaa(vastauskortti, napit);
  lisaa(sivu, vastauskortti);

  lisaa(sivu, yoOmaPisteytys(oma, vastaus));

  const yritykset = yoOmanYritykset(oma);
  if (yritykset.length) {
    const historia = el("div", "yo-kortti");
    lisaa(historia, el("span", "yo-silmakulma", `Aiemmat yritykset (${yritykset.length})`));
    for (const y of yritykset) {
      const rivi = el("details", "yo-avattava");
      const ots = el("summary");
      lisaa(ots, el("span", "yo-pisteluku-teksti", `${y.pisteet}/${y.maksimi}`));
      lisaa(ots, el("span", "yo-haalea yo-pieni",
        ` ${new Date(y.aika).toLocaleDateString("fi-FI")} · `
        + (y.arvioija === "claude" ? "Claude" : "itsearvio")));
      lisaa(rivi, ots);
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
      lisaa(historia, rivi);
    }
    lisaa(sivu, historia);
  }

  const poistolohko = el("div", "yo-linkit");
  const poista = el("button", "yo-nappi", "Poista tehtävä");
  poista.type = "button";
  poista.dataset.laji = "vaalea";
  poista.addEventListener("click", () => {
    if (!confirm("Poistetaanko tämä oma tehtävä? Myös sen yritykset poistetaan.")) return;
    edistyminen.yoOmat = yoOmat().filter((o) => o.id !== oma.id);
    edistyminen.yoYritykset = (edistyminen.yoYritykset || [])
      .filter((y) => y.tehtava !== yoOmanTunnus(oma));
    yoAvoinOma = null;
    tallenna();
    piirra();
  });
  lisaa(poistolohko, poista);
  lisaa(sivu, poistolohko);

  lisaa(ruudukko, sivu);
  lisaa(juuri, ruudukko);
  return juuri;
}

function yoKuvalohko(oma, muuttui) {
  const lohko = el("div", "pino-tiivis");
  lisaa(lohko, el("span", "yo-kentan-nimi", "Kuva (valinnainen)"));

  if (oma.kuva) {
    const kuva = el("img", "yo-tehtavakuva");
    kuva.src = oma.kuva;
    kuva.alt = "Tehtävän kuva";
    lisaa(lohko, kuva);
    const poista = el("button", "yo-nappi", "Poista kuva");
    poista.type = "button";
    poista.dataset.laji = "vaalea";
    poista.addEventListener("click", () => { oma.kuva = null; muuttui(); piirra(); });
    lisaa(lohko, lisaa(el("div", "yo-linkit"), poista));
    return lohko;
  }

  const pudotus = el("div", "yo-kuvapudotus");
  pudotus.tabIndex = 0;
  pudotus.setAttribute("role", "button");
  lisaa(pudotus, el("span", null, "Vedä kuva tähän, liitä se Ctrl+V:llä tai valitse tiedosto"));
  const virhe = el("span", "yo-pieni yo-viesti");
  virhe.dataset.savy = "varo";
  lisaa(pudotus, virhe);

  const valitsin = el("input");
  valitsin.type = "file";
  valitsin.accept = "image/*";
  valitsin.className = "vain-ruudunlukijalle";
  lisaa(pudotus, valitsin);

  const ota = async (tiedosto) => {
    if (!tiedosto) return;
    try {
      oma.kuva = await yoPienennaKuva(tiedosto);
      muuttui();
      piirra();
    } catch {
      /* Yleisin syy on, että selaimen muisti täyttyi: kerrotaan se
         suoraan sen sijaan että kuva katoaisi hiljaa. */
      virhe.textContent = "Kuvaa ei voitu tallentaa. Muisti voi olla täynnä.";
    }
  };

  pudotus.addEventListener("click", () => valitsin.click());
  pudotus.addEventListener("keydown", (e) => {
    if (e.key === "Enter" || e.key === " ") { e.preventDefault(); valitsin.click(); }
  });
  valitsin.addEventListener("change", () => ota(valitsin.files[0]));
  pudotus.addEventListener("dragover", (e) => {
    e.preventDefault(); pudotus.dataset.ylla = "1";
  });
  pudotus.addEventListener("dragleave", () => { pudotus.dataset.ylla = ""; });
  pudotus.addEventListener("drop", (e) => {
    e.preventDefault(); pudotus.dataset.ylla = "";
    ota(yoKuvaTiedostoista(e.dataTransfer));
  });
  pudotus.addEventListener("paste", (e) => ota(yoKuvaTiedostoista(e.clipboardData)));
  lisaa(lohko, pudotus);
  return lohko;
}

/* Leikepöytä ottaa vastaan vain PNG:n, joten JPEG käännetään. */
async function yoKuvaPngksi(dataUrl) {
  const kuva = new Image();
  kuva.src = dataUrl;
  await kuva.decode();
  const kangas = document.createElement("canvas");
  kangas.width = kuva.naturalWidth;
  kangas.height = kuva.naturalHeight;
  kangas.getContext("2d").drawImage(kuva, 0, 0);
  return new Promise((valmis, virhe) => {
    kangas.toBlob((b) => (b ? valmis(b) : virhe(new Error("ei kuvaa"))), "image/png");
  });
}

function yoOmaPisteytys(oma, vastaus) {
  const lohko = el("div", "yo-kortti");
  lisaa(lohko, el("span", "yo-silmakulma", "Pisteytys"));

  const pisteet = el("input");
  pisteet.type = "number";
  pisteet.min = "0"; pisteet.max = String(oma.pisteet); pisteet.step = "1";
  pisteet.className = "yo-pisteluku";

  const viesti = el("span", "yo-pieni yo-viesti");
  const clauden = yoTekstikentta(3,
    `Liitä Clauden koko vastaus tähän. Pisteet luetaan rivistä "PISTEET: x/${oma.pisteet}".`);
  clauden.setAttribute("aria-label", "Clauden vastaus");
  clauden.addEventListener("input", () => {
    if (!clauden.value.trim()) { viesti.textContent = ""; return; }
    const luettu = yoLuePisteet(clauden.value, oma.pisteet);
    if (luettu === null) {
      viesti.textContent = `Riviä "PISTEET: x/${oma.pisteet}" ei löytynyt. Kirjoita pisteet itse.`;
      viesti.dataset.savy = "varo";
    } else {
      viesti.textContent = `Clauden pisteet: ${luettu}/${oma.pisteet}`;
      viesti.dataset.savy = "ok";
      pisteet.value = String(luettu);
    }
  });
  lisaa(lohko, yoKentta("Clauden vastaus (valinnainen)", clauden, viesti));
  lisaa(lohko, yoKentta(`Pisteet (0–${oma.pisteet})`, pisteet));

  const puuttui = yoTekstikentta(2, "esim. unohdin perustella merkkikaavion");
  puuttui.setAttribute("aria-label", "Mikä jäi puuttumaan?");
  lisaa(lohko, yoKentta("Mikä jäi puuttumaan?", puuttui));

  const tallennaNappi = el("button", "yo-nappi", "Tallenna yritys");
  tallennaNappi.type = "button";
  tallennaNappi.dataset.laji = "tumma";
  tallennaNappi.addEventListener("click", () => {
    if (pisteet.value === "") {
      viesti.textContent = "Kirjoita pisteet ensin.";
      viesti.dataset.savy = "varo";
      return;
    }
    edistyminen.yoYritykset = edistyminen.yoYritykset || [];
    edistyminen.yoYritykset.push({
      tehtava: yoOmanTunnus(oma),
      aika: Date.now(),
      pisteet: Math.max(0, Math.min(oma.pisteet, Math.round(Number(pisteet.value)))),
      maksimi: oma.pisteet,
      vastaus: vastaus.html(),
      kesto: yoKaytettyAika(yoOmanTunnus(oma)),
      puuttui: puuttui.value.trim(),
      clauden: clauden.value.trim(),
      arvioija: clauden.value.trim() ? "claude" : "itse",
      lahde: "oma",
    });
    oma.luonnos = "";
    oma.muokattu = Date.now();
    if (edistyminen.yoAjat) delete edistyminen.yoAjat[yoOmanTunnus(oma)];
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
