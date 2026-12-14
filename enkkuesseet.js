"use strict";

/* ==========================================================================
   Esseepankki

   Laudin ominaisuus, jota muualla sovelluksessa ei ole: kirjoitetut esseet
   ja niiden palautteet säilyvät yhdessä, ja palautteesta poimitut virheet
   kertyvät listaksi. Yksi essee kertoo yhdestä kerrasta; kymmenen esseen
   virhelista kertoo mitä pitää oppia.

   Esseeaiheet ovat kokeiden kirjoitusosasta, 44 kappaletta yhdestätoista
   kokeesta. Otsikot tulevat luettelosta, itse tehtävänanto haetaan vasta
   kun aihe avataan.
   ========================================================================== */

let enkkuAvoinEssee = null;    // "<koetunnus>|<kysymyksen numero>"
let enkkuEsseenKoe = null;     // avoimen aiheen koe ladattuna
let enkkuEsseeVirhe = "";
let enkkuEsseeOsio = "aiheet"; // "aiheet" | "omat" | "virheet"
let enkkuEsseeSuodatin = { koe: "", tila: "" };

function enkkuEsseet() {
  edistyminen.esseet = edistyminen.esseet || [];
  return edistyminen.esseet;
}

/* Kaikki aiheet luettelosta. Varattujen kokeiden aiheet jäävät pois samalla
   säännöllä kuin tehtävätkin: koesimulaatiossa kirjoitetaan yksi niistä. */
function enkkuEsseeAiheet() {
  if (!koeLuettelo) return [];
  const aiheet = [];
  for (const koe of koeLuettelo.kokeet) {
    /* Kirjoitustehtävä on production-osaa, joten varaus kysytään sillä
       tarkkuudella: kokeesta voi olla varattuna vain kuunteluosa. */
    if (enkkuVarattu(koe.koe, "production")) continue;
    for (const t of koe.tehtavat) {
      for (const e of t.esseet || []) {
        aiheet.push({
          tunnus: `${koe.koe}|${e.num}`,
          koe: koe.koe,
          tehtava: t.id,
          num: e.num,
          otsikko: e.otsikko,
          pisteet: t.pisteet,
        });
      }
    }
  }
  return aiheet;
}

function enkkuEsseenKirjoitukset(tunnus) {
  return enkkuEsseet().filter((e) => e.aihe === tunnus)
    .slice().sort((a, b) => b.aika - a.aika);
}

function enkkuEsseenParas(tunnus) {
  let paras = null;
  for (const e of enkkuEsseenKirjoitukset(tunnus)) {
    if (paras === null || (e.pisteet || 0) > (paras.pisteet || 0)) paras = e;
  }
  return paras;
}

/* ==========================================================================
   Sivu
   ========================================================================== */
function enkkuEsseetSivu() {
  if (!koeLuettelo) {
    const lataus = enkkuLatausNakyma();
    if (lataus) return lataus;
  }
  if (enkkuAvoinEssee) return enkkuEsseenSivu(enkkuAvoinEssee);

  const juuri = el("div", "yo-sivu");
  const otsake = el("div", "yo-otsake");
  lisaa(otsake, el("h1", null, "Essays"));
  lisaa(juuri, otsake);

  const valitsin = el("div", "yo-osiovalitsin");
  valitsin.setAttribute("role", "group");
  for (const [tunnus, nimi, maara] of [
    ["aiheet", "Prompts", enkkuEsseeAiheet().length],
    ["omat", "Written", enkkuEsseet().length],
    ["virheet", "Mistakes", enkkuEsseeVirheet().length],
  ]) {
    const nappi = el("button", null, `${nimi} (${maara})`);
    nappi.type = "button";
    nappi.setAttribute("aria-pressed", String(enkkuEsseeOsio === tunnus));
    nappi.addEventListener("click", () => { enkkuEsseeOsio = tunnus; piirra(); });
    lisaa(valitsin, nappi);
  }
  lisaa(juuri, valitsin);

  if (enkkuEsseeOsio === "omat")    { lisaa(juuri, enkkuOmatEsseetLista()); return juuri; }
  if (enkkuEsseeOsio === "virheet") { lisaa(juuri, enkkuVirhelista());      return juuri; }

  const kaikki = enkkuEsseeAiheet();
  const sopii = (a, ohita) =>
    (ohita === "koe" || !enkkuEsseeSuodatin.koe || a.koe === enkkuEsseeSuodatin.koe)
    && (ohita === "tila" || !enkkuEsseeSuodatin.tila
        || (enkkuEsseeSuodatin.tila === "kirjoitettu") === Boolean(enkkuEsseenParas(a.tunnus)));
  const osuvat = kaikki.filter((a) => sopii(a));

  const maara = (nimi, osuu) => kaikki.filter((a) => sopii(a, nimi) && osuu(a)).length;
  const vaihtoehdot = (nimi, kaikkiNimi, lista) =>
    [{ nimi: `${kaikkiNimi} (${kaikki.filter((a) => sopii(a, nimi)).length})`, arvo: "" }]
      .concat(lista.map((v) => ({ nimi: `${v.nimi} (${maara(nimi, v.osuu)})`, arvo: v.arvo })));

  const suodattimet = el("div", "yo-suodattimet");
  lisaa(suodattimet, yoValikko("Status", enkkuEsseeSuodatin.tila,
    vaihtoehdot("tila", "All", [
      { nimi: "Written", arvo: "kirjoitettu", osuu: (a) => Boolean(enkkuEsseenParas(a.tunnus)) },
      { nimi: "Not written", arvo: "uusi", osuu: (a) => !enkkuEsseenParas(a.tunnus) },
    ]),
    (arvo) => { enkkuEsseeSuodatin.tila = arvo; piirra(); }));
  lisaa(suodattimet, yoValikko("Exam", enkkuEsseeSuodatin.koe,
    vaihtoehdot("koe", "All exams",
      enkkuKokeet().filter((k) => !enkkuVarattu(k.koe, "production")).map((k) => ({
        nimi: enkkuKokeenNimi(k.koe), arvo: k.koe, osuu: (a) => a.koe === k.koe }))),
    (arvo) => { enkkuEsseeSuodatin.koe = arvo; piirra(); }));
  lisaa(juuri, suodattimet);

  if (!osuvat.length) {
    const tyhja = el("div", "yo-kortti");
    lisaa(tyhja, el("p", "yo-haalea", "No prompts match this filter."));
    lisaa(juuri, tyhja);
    return juuri;
  }

  const lista = el("ul", "yo-lista");
  for (const a of osuvat) {
    const kohta = el("li");
    const rivi = el("button", "yo-rivi");
    rivi.type = "button";
    lisaa(rivi, enkkuOsatunnus("production"));

    const paa = el("div", "yo-rivi-paa");
    lisaa(paa, el("span", "yo-rivi-otsikko", a.otsikko || `Prompt ${a.num}`));
    lisaa(paa, el("span", "yo-haalea yo-pieni",
      `${enkkuKokeenNimi(a.koe)} · prompt ${a.num}`));
    lisaa(rivi, paa);

    const meta = el("div", "yo-rivi-meta");
    const kirjoitukset = enkkuEsseenKirjoitukset(a.tunnus);
    const paras = enkkuEsseenParas(a.tunnus);
    if (kirjoitukset.length > 1) lisaa(meta, yoSiru(`${kirjoitukset.length} versions`));
    lisaa(meta, yoSiru(paras ? `${paras.pisteet}/${a.pisteet} pts` : `${a.pisteet} pts`));
    const tila = el("span", "yo-tila", paras ? "written" : "new");
    tila.dataset.tila = paras ? "osattu" : "uusi";
    lisaa(meta, tila);
    lisaa(rivi, meta);

    rivi.addEventListener("click", () => enkkuAvaaEssee(a));
    lisaa(kohta, rivi);
    lisaa(lista, kohta);
  }
  lisaa(juuri, lista);
  return juuri;
}

function enkkuAvaaEssee(aihe) {
  enkkuAvoinEssee = aihe.tunnus;
  /* Kello käyntiin, ks. enkkuAvaa. */
  yoTauolla = false;
  enkkuEsseeVirhe = "";
  enkkuEsseenKoe = koeValimuisti.get(aihe.koe) || null;
  enkkuEsseekentat.clear();
  piirra();
  window.scrollTo(0, 0);
  if (enkkuEsseenKoe) return;
  lataaKoe(aihe.koe).then((koe) => {
    if (enkkuAvoinEssee !== aihe.tunnus) return;
    enkkuEsseenKoe = koe;
    piirra();
  }).catch((virhe) => {
    if (enkkuAvoinEssee !== aihe.tunnus) return;
    enkkuEsseeVirhe = virhe.message;
    piirra();
  });
}

function enkkuSuljeEssee() {
  enkkuAvoinEssee = null;
  enkkuEsseenKoe = null;
  enkkuEsseeVirhe = "";
  enkkuEsseekentat.clear();
}

/* ==========================================================================
   Yksittäinen aihe
   ========================================================================== */
function enkkuEsseenSivu(tunnus) {
  const aihe = enkkuEsseeAiheet().find((a) => a.tunnus === tunnus);
  if (!aihe) { enkkuSuljeEssee(); return enkkuEsseetSivu(); }

  const juuri = el("div", "yo-sivu");
  const paa = el("div", "yo-paa");
  const vasen = el("div");
  lisaa(vasen, el("span", "yo-silmakulma",
    `${enkkuKokeenNimi(aihe.koe)} · prompt ${aihe.num}`));
  lisaa(vasen, el("h1", null, aihe.otsikko || `Prompt ${aihe.num}`));
  const meta = el("div", "yo-rivi-meta");
  lisaa(meta, enkkuOsatunnus("production"));
  lisaa(meta, yoSiru(`${aihe.pisteet} pts`));
  lisaa(vasen, meta);
  lisaa(paa, vasen);
  lisaa(paa, yoAjanottoLohko(aihe.tunnus));
  lisaa(juuri, paa);

  if (enkkuEsseeVirhe) {
    const kortti = el("div", "yo-kortti");
    lisaa(kortti, el("h2", null, "Could not load the prompt"));
    lisaa(kortti, el("p", "yo-haalea", enkkuEsseeVirhe));
    lisaa(juuri, kortti);
    return juuri;
  }
  if (!enkkuEsseenKoe) {
    const kortti = el("div", "yo-kortti");
    lisaa(kortti, el("p", "yo-haalea", "Loading the prompt…"));
    lisaa(juuri, kortti);
    return juuri;
  }

  const tehtava = enkkuEsseenKoe.tasks.find((t) => t.id === aihe.tehtava);
  const kysymys = tehtava && tehtava.questions[aihe.num];
  if (!kysymys) {
    const kortti = el("div", "yo-kortti");
    lisaa(kortti, el("p", "yo-haalea", `Prompt ${aihe.num} is not in the exam file.`));
    lisaa(juuri, kortti);
    return juuri;
  }

  const ruudukko = el("div", "yo-ratkaisu");

  const anto = el("div", "yo-kortti yo-anto");
  const sisus = el("div", "yo-teksti enkku-teksti");
  sisus.innerHTML = kysymys.bodyHtml || kysymys.titleHtml || "";
  lisaa(anto, sisus);
  lisaa(ruudukko, anto);

  const sivu = el("div", "yo-sivusarake");
  lisaa(sivu, enkkuEsseenKirjoituslohko(aihe, kysymys));
  const aiemmat = enkkuEsseenHistoria(aihe);
  if (aiemmat) lisaa(sivu, aiemmat);
  lisaa(ruudukko, sivu);

  lisaa(juuri, ruudukko);
  return juuri;
}

/* Sanamäärä on esseessä osa tehtävää: YTL:n ohjeessa on pituus, ja sen
   yli tai ali meneminen maksaa pisteitä. Siksi luku näkyy koko ajan. */
function enkkuSanamaara(html) {
  const teksti = yoTekstiksi(html || "");
  const sanat = teksti.split(/\s+/).filter(Boolean);
  return sanat.length;
}

function enkkuEsseenKirjoituslohko(aihe, kysymys) {
  const lohko = el("div", "yo-kortti");
  lisaa(lohko, el("span", "yo-silmakulma", "Your essay"));

  const luonnokset = edistyminen.esseeLuonnokset || {};
  const tallessa = luonnokset[aihe.tunnus];
  const kentta = vastauskentta(tallessa?.teksti || "", "Write your essay here.");
  lisaa(lohko, kentta.solmu);
  enkkuEsseekentat.set(aihe.tunnus, kentta);

  const laskuri = el("p", "yo-pieni yo-haalea");
  const paivitaLaskuri = () => {
    laskuri.textContent = `${enkkuSanamaara(kentta.html())} words`;
  };
  paivitaLaskuri();
  lisaa(lohko, laskuri);

  /* Luonnos tallennetaan hetken välein eikä joka näppäimestä: editori
     ilmoittaa muutoksesta itse, mutta kirjoittaminen on tiheää. */
  const tallennaLuonnos = () => {
    edistyminen.esseeLuonnokset = edistyminen.esseeLuonnokset || {};
    edistyminen.esseeLuonnokset[aihe.tunnus] =
      { teksti: kentta.html(), muokattu: Date.now() };
    tallenna();
    paivitaLaskuri();
  };
  setInterval(() => { if (document.contains(kentta.solmu)) tallennaLuonnos(); }, 5000);
  kentta.solmu.addEventListener("focusout", tallennaLuonnos);

  const kopioi = el("button", "yo-nappi", "Copy Claude prompt");
  kopioi.type = "button";
  kopioi.dataset.laji = "tumma";
  kopioi.addEventListener("click", async () => {
    const teksti = enkkuEsseePrompti(aihe, kysymys, kentta.html());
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

  const pisteet = el("input");
  pisteet.type = "number";
  pisteet.min = "0"; pisteet.max = String(aihe.pisteet); pisteet.step = "1";
  pisteet.className = "yo-pisteluku";

  const viesti = el("span", "yo-pieni yo-viesti");
  const palaute = yoTekstikentta(4,
    `Paste Claude’s whole reply here. Points are read from "PISTEET: x/${aihe.pisteet}".`);
  palaute.setAttribute("aria-label", "Claude’s feedback");
  palaute.addEventListener("input", () => {
    if (!palaute.value.trim()) { viesti.textContent = ""; return; }
    const luettu = yoLuePisteet(palaute.value, aihe.pisteet);
    const virheita = enkkuPoimiRivit(palaute.value, "VIRHE").length;
    const ilmauksia = enkkuPoimiRivit(palaute.value, "ILMAUS").length;
    if (luettu === null) {
      viesti.textContent = `No "PISTEET: x/${aihe.pisteet}" line found. Enter the points yourself.`;
      viesti.dataset.savy = "varo";
    } else {
      pisteet.value = String(luettu);
      viesti.textContent = `${luettu}/${aihe.pisteet} pts · ${virheita} mistakes `
        + `· ${ilmauksia} expressions`;
      viesti.dataset.savy = "ok";
    }
  });
  lisaa(lohko, yoKentta("Claude’s feedback", palaute, viesti));
  lisaa(lohko, yoKentta(`Points (0–${aihe.pisteet})`, pisteet));

  const virhe = el("p", "yo-pieni yo-viesti");
  virhe.dataset.savy = "varo";
  lisaa(lohko, virhe);

  const tallennaNappi = el("button", "yo-nappi", "Save the essay");
  tallennaNappi.type = "button";
  tallennaNappi.dataset.laji = "tumma";
  tallennaNappi.addEventListener("click", () => {
    const teksti = kentta.html();
    if (!yoTekstiksi(teksti).trim()) { virhe.textContent = "The essay is empty."; return; }
    if (pisteet.value === "") { virhe.textContent = "Enter the points first."; return; }
    enkkuTallennaEssee(aihe, teksti, Number(pisteet.value), palaute.value.trim());
  });
  lisaa(lohko, lisaa(el("div", "yo-linkit"), tallennaNappi));
  return lohko;
}

function enkkuTallennaEssee(aihe, teksti, pisteet, palaute) {
  const virheet = enkkuPoimiRivit(palaute, "VIRHE");
  const ilmaukset = enkkuPoimiRivit(palaute, "ILMAUS");
  enkkuEsseet().push({
    id: `${aihe.tunnus}|${Date.now()}`,
    aihe: aihe.tunnus,
    koe: aihe.koe,
    otsikko: aihe.otsikko,
    aika: Date.now(),
    teksti,
    sanoja: enkkuSanamaara(teksti),
    pisteet: Math.max(0, Math.min(aihe.pisteet, Math.round(pisteet))),
    maksimi: aihe.pisteet,
    kesto: yoKaytettyAika(aihe.tunnus),
    palaute,
    virheet,
    ilmaukset,
    arvioija: palaute ? "claude" : "itse",
  });

  /* Essee on myös yritys: näin se näkyy Overview'n luvuissa ja
     kirjoitusosan keskiarvossa eikä jää omaksi saarekkeekseen. */
  edistyminen.yoYritykset = edistyminen.yoYritykset || [];
  edistyminen.yoYritykset.push({
    tehtava: aihe.tehtava,
    aika: Date.now(),
    pisteet: Math.max(0, Math.min(aihe.pisteet, Math.round(pisteet))),
    maksimi: aihe.pisteet,
    arvioija: palaute ? "claude" : "itse",
    lahde: "essee",
  });

  if (palaute) enkkuPoimiPalaute({ koe: aihe.koe, numero: aihe.num, id: aihe.tehtava }, palaute);
  if (edistyminen.esseeLuonnokset) delete edistyminen.esseeLuonnokset[aihe.tunnus];
  if (edistyminen.yoAjat) delete edistyminen.yoAjat[aihe.tunnus];
  yoTauolla = true;
  tallenna();
  enkkuSuljeEssee();
  enkkuEsseeOsio = "omat";
  piirra();
  window.scrollTo(0, 0);
}

/* Palautteen rivit talteen sellaisenaan. Sama muoto kuin tehtävissä, mutta
   tässä ne myös säilyvät esseen mukana: virhelista on esseepankin pointti. */
function enkkuPoimiRivit(teksti, tunniste) {
  return [...(teksti || "").matchAll(
    new RegExp(`^\\s*${tunniste}\\s*[:：]\\s*(.+)$`, "gim"))]
    .map((r) => r[1].trim()).filter(Boolean);
}

/* ==========================================================================
   Claude-prompti

   Esseen arviointi on eri asia kuin tehtävän: pisteitä ei anneta
   kysymyskohtaisesti vaan kokonaisuudesta, ja kieli on osa arviota.
   ========================================================================== */
function enkkuEsseePrompti(aihe, kysymys, teksti) {
  const puhdas = yoTekstiksi(teksti || "").trim();
  return `Toimi ylioppilastutkintolautakunnan englannin sensorina. Arvioi alla oleva kirjoitelma tiukasti YTL:n arvostelun mukaan.

Koe: englanti pitkä, ${enkkuKokeenNimi(aihe.koe)}, kirjoitustehtävä ${aihe.num} (${aihe.pisteet} p.).

<tehtavananto>
${yoTekstiksi(kysymys.bodyHtml || kysymys.titleHtml || "")}
</tehtavananto>

<kirjoitelma sanoja="${enkkuSanamaara(teksti)}">
${puhdas || "(tyhjä vastaus)"}
</kirjoitelma>

Ohjeet:
1. Arvioi erikseen tehtävänannon noudattaminen, sisältö ja rakenne, sanasto sekä kielen oikeellisuus. Kerro kustakin yhdellä kappaleella, mikä toimii ja mikä ei.
2. Huomioi pituusvaatimus: liian lyhyt tai liian pitkä teksti menettää pisteitä.
3. Kirjoita jokaisesta kielivirheestä oma rivinsä muodossa:
   VIRHE: <virheellinen ilmaus> → <korjattu> (<mikä sääntö>)
4. Kirjoita jokaisesta ilmauksesta, joka olisi nostanut tekstiä, oma rivinsä muodossa:
   ILMAUS: <englanniksi> = <suomeksi>
5. Anna kokonaispisteet omalla rivillään muodossa: PISTEET: x/${aihe.pisteet}
6. Kerro lopuksi yhdellä lauseella, mikä yksittäinen muutos olisi nostanut pisteitä eniten.`;
}

/* ==========================================================================
   Omat esseet
   ========================================================================== */
function enkkuOmatEsseetLista() {
  const esseet = enkkuEsseet().slice().sort((a, b) => b.aika - a.aika);
  if (!esseet.length) {
    const tyhja = el("div", "yo-kortti");
    lisaa(tyhja, el("h2", "yo-kortin-otsikko", "Nothing written yet"));
    lisaa(tyhja, el("p", "yo-haalea",
      "Pick a prompt, write it, and paste Claude’s feedback. The essay "
      + "and its feedback stay here, and the mistakes collect into a list."));
    return tyhja;
  }

  const juuri = el("div");
  const keskiarvo = esseet.reduce((s, e) => s + (e.pisteet / e.maksimi), 0) / esseet.length;
  const sanat = Math.round(esseet.reduce((s, e) => s + (e.sanoja || 0), 0) / esseet.length);

  const luvut = el("div", "yo-luvut");
  lisaa(luvut, yoLuku("Essays", String(esseet.length), "written"));
  lisaa(luvut, yoLuku("Average", `${Math.round(keskiarvo * 100)} %`, "of the maximum"));
  lisaa(luvut, yoLuku("Length", String(sanat), "words on average"));
  lisaa(luvut, yoLuku("Mistakes", String(enkkuEsseeVirheet().length), "in the list"));
  lisaa(juuri, luvut);

  for (const e of esseet) {
    const kortti = el("details", "yo-kortti enkku-essee");
    const otsikko = el("summary");
    lisaa(otsikko, el("span", "yo-pisteluku-teksti", `${e.pisteet}/${e.maksimi}`));
    lisaa(otsikko, el("span", "yo-lokirivi-nimi", e.otsikko || e.aihe));
    lisaa(otsikko, el("span", "yo-pieni yo-haalea",
      `${new Date(e.aika).toLocaleDateString("en-GB")} · ${e.sanoja || 0} words`
      + ` · ${e.arvioija === "claude" ? "Claude" : "self-assessed"}`));
    lisaa(kortti, otsikko);

    const teksti = el("div", "yo-teksti yo-vastausnakyma");
    teksti.innerHTML = e.teksti || "";
    lisaa(kortti, teksti);

    if (e.virheet?.length || e.ilmaukset?.length) {
      const poimitut = el("div", "enkku-poiminnat");
      if (e.virheet?.length) {
        lisaa(poimitut, el("p", "t-nano haalein", `Mistakes (${e.virheet.length})`));
        const lista = el("ul", "yo-pieni");
        for (const v of e.virheet) lisaa(lista, el("li", null, v));
        lisaa(poimitut, lista);
      }
      if (e.ilmaukset?.length) {
        lisaa(poimitut, el("p", "t-nano haalein", `Expressions (${e.ilmaukset.length})`));
        const lista = el("ul", "yo-pieni");
        for (const i of e.ilmaukset) lisaa(lista, el("li", null, i));
        lisaa(poimitut, lista);
      }
      lisaa(kortti, poimitut);
    }

    if (e.palaute) {
      const palaute = el("details", "yo-avattava");
      lisaa(palaute, el("summary", "yo-pieni", "Claude’s full feedback"));
      lisaa(palaute, el("pre", "yo-esimuotoiltu", e.palaute));
      lisaa(kortti, palaute);
    }

    const poista = el("button", "yo-nappi", "Delete");
    poista.type = "button";
    poista.dataset.laji = "vaalea";
    poista.addEventListener("click", () => {
      if (!confirm("Delete this essay and its feedback? This cannot be undone.")) return;
      merkitsePoistetuksi(`essee|${e.id}`);
      edistyminen.esseet = enkkuEsseet().filter((x) => x.id !== e.id);
      tallenna();
      piirra();
    });
    lisaa(kortti, lisaa(el("div", "yo-linkit"), poista));
    lisaa(juuri, kortti);
  }
  return juuri;
}

function enkkuEsseenHistoria(aihe) {
  const aiemmat = enkkuEsseenKirjoitukset(aihe.tunnus);
  if (!aiemmat.length) return null;
  const lohko = el("div", "yo-kortti");
  lisaa(lohko, el("span", "yo-silmakulma", `Earlier versions (${aiemmat.length})`));
  for (const e of aiemmat) {
    const rivi = el("details", "yo-avattava");
    const otsikko = el("summary");
    lisaa(otsikko, el("span", "yo-pisteluku-teksti", `${e.pisteet}/${e.maksimi}`));
    lisaa(otsikko, el("span", "yo-haalea yo-pieni",
      ` ${new Date(e.aika).toLocaleDateString("en-GB")} · ${e.sanoja || 0} words`));
    lisaa(rivi, otsikko);
    const teksti = el("div", "yo-teksti yo-vastausnakyma");
    teksti.innerHTML = e.teksti || "";
    lisaa(rivi, teksti);
    lisaa(lohko, rivi);
  }
  return lohko;
}

/* ==========================================================================
   Virhelista

   Esseepankin varsinainen hyöty: yksi essee kertoo yhdestä kerrasta, mutta
   kymmenen esseen virheet yhdessä kertovat mitä pitää oppia. Samat virheet
   niputetaan, jotta toistuva nousee esiin.
   ========================================================================== */
function enkkuEsseeVirheet() {
  const virheet = [];
  for (const e of enkkuEsseet()) {
    for (const v of e.virheet || []) {
      virheet.push({ teksti: v, aika: e.aika, essee: e.otsikko || e.aihe });
    }
  }
  return virheet;
}

/* Niputusavain on nuolen vasen puoli: sama väärä ilmaus on sama virhe,
   vaikka selitys olisi kirjoitettu eri sanoin. */
function enkkuVirheenAvain(teksti) {
  const vasen = teksti.split(/\s*(?:→|->|=>)\s*/)[0] || teksti;
  return vasen.toLowerCase().replace(/[^\p{L}\p{N} ]/gu, "").trim();
}

function enkkuVirhelista() {
  const virheet = enkkuEsseeVirheet();
  if (!virheet.length) {
    const tyhja = el("div", "yo-kortti");
    lisaa(tyhja, el("h2", "yo-kortin-otsikko", "No mistakes collected yet"));
    lisaa(tyhja, el("p", "yo-haalea",
      "Claude’s feedback lines that start with VIRHE collect here. "
      + "One essay tells you about one attempt; ten essays’ mistakes "
      + "together tell you what to learn."));
    return tyhja;
  }

  const ryhmat = new Map();
  for (const v of virheet) {
    const avain = enkkuVirheenAvain(v.teksti);
    if (!ryhmat.has(avain)) ryhmat.set(avain, { avain, kerrat: [], teksti: v.teksti });
    ryhmat.get(avain).kerrat.push(v);
  }
  const jarjestetty = [...ryhmat.values()]
    .sort((a, b) => b.kerrat.length - a.kerrat.length
                 || b.kerrat[0].aika - a.kerrat[0].aika);

  const juuri = el("div");
  const toistuvat = jarjestetty.filter((r) => r.kerrat.length > 1).length;
  const kortti = el("div", "yo-kortti");
  const ylarivi = el("div", "yo-otsake");
  lisaa(ylarivi, el("h2", "yo-kortin-otsikko", "Mistakes from essay feedback"));
  lisaa(ylarivi, el("span", "yo-pieni yo-haalea",
    `${virheet.length} in total · ${jarjestetty.length} distinct`
    + (toistuvat ? ` · ${toistuvat} repeated` : "")));
  lisaa(kortti, ylarivi);

  for (const r of jarjestetty) {
    const rivi = el("div", "enkku-virherivi");
    if (r.kerrat.length > 1) rivi.dataset.toistuva = "1";
    lisaa(rivi, el("span", "kasvaa", r.teksti));
    if (r.kerrat.length > 1) {
      lisaa(rivi, yoSiru(`${r.kerrat.length}×`, "lime"));
    }
    lisaa(rivi, el("span", "yo-pieni yo-haalea",
      new Date(r.kerrat[0].aika).toLocaleDateString("en-GB")));
    lisaa(kortti, rivi);
  }
  lisaa(juuri, kortti);
  return juuri;
}
