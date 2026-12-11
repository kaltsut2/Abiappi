"use strict";

/* ==========================================================================
   Englannin koesimulaatio

   Kolme uusinta koetta on varattu tähän eikä niiden tehtäviä näytetä
   pankissa. Syy on sama kuin Limesissä: aito koekerta on kertakäyttöinen,
   ja jos tehtävät on jo nähty erikseen, simulaatio mittaa muistia eikä
   osaamista. Varaus purkautuu, kun koe on tehty.

   Ero matematiikkaan: englannin aineistossa ei ole pisterajoja, joten
   arvosanaa ei voi laskea. Tulos on pisteet ja prosentti. Pisterajan
   keksiminen olisi pahempi kuin sen puuttuminen.
   ========================================================================== */

/* Varaukset. Kaksi syytä pitää aineisto näkemättömänä:

   "mock" – kolme uusinta koetta on tallessa omaa koesimulaatiota varten.
   Varaus purkautuu, kun koe on tehty sovelluksessa.

   "kurssi" – nämä tehdään koulussa osana kurssia, eikä niitä kannata
   pilata etukäteen. Varaus purkautuu palautuspäivänä: silloin kurssi on
   käynyt tehtävän läpi, ja aineisto muuttuu kertausmateriaaliksi.

   Osakohtainen varaus on tarpeen, koska kahdesta kokeesta tehdään vain
   kuunteluosa. Ilman "osat"-kenttää varaus koskee koko koetta. */
const ENKKU_VARAUKSET = [
  { koe: "2025S", syy: "mock" },
  { koe: "2026K", syy: "mock" },
  { koe: "2026S", syy: "mock" },
  /* Kurssin palautuspäivät Kallen omasta aikataulusta. Vuodet eivät ole
     listassa, mutta kurssi on käynnissä, joten joulukuu on 2026 ja
     tammikuu 2027. */
  { koe: "2023S", osat: ["listening"], syy: "kurssi", pvm: new Date(2026, 11, 8) },
  { koe: "2024S", osat: ["listening", "reading", "grammar"], syy: "kurssi",
    pvm: new Date(2026, 11, 15) },
  { koe: "2024S", osat: ["production"], syy: "kurssi", pvm: new Date(2027, 0, 7) },
  { koe: "2024K", osat: ["listening"], syy: "kurssi", pvm: new Date(2027, 0, 19) },
  { koe: "2025K", osat: ["production"], syy: "kurssi", pvm: new Date(2027, 0, 25) },
  { koe: "2025K", osat: ["listening", "reading", "grammar"], syy: "kurssi",
    pvm: new Date(2027, 0, 26) },
];

/* Kokeet, jotka on varattu koesimulaatioon. Nämä pidetään omana listanaan,
   koska koesivu puhuu niistä eri tavalla kuin kurssin varauksista. */
const ENKKU_VARATUT = ENKKU_VARAUKSET
  .filter((v) => v.syy === "mock").map((v) => v.koe);
const ENKKU_KOE_KESTO_SEK = 6 * 60 * 60;

let enkkuAvoinKoeTunnus = null;  // koetunnus, kun koenäkymä on auki
let enkkuKoeTehtava = null;      // avoinna oleva tehtävä koenäkymässä
let enkkuKoeSisalto = null;      // ladattu koetiedosto
let enkkuKoeKello = null;

function enkkuKoeIstunnot() {
  edistyminen.yoKokeet = edistyminen.yoKokeet || {};
  return edistyminen.yoKokeet;
}

function enkkuIstunto(koe) { return enkkuKoeIstunnot()[koe] || null; }

/* Jokainen muutos leimataan, jotta synkronointi osaa valita tuoreimman
   istunnon kahden laitteen välillä. */
function enkkuKoeTallenna(istunto) {
  istunto.muokattu = Date.now();
  tallenna();
}

function enkkuSuoritetutKokeet() {
  return new Set(Object.keys(enkkuKoeIstunnot())
    .filter((k) => enkkuKoeIstunnot()[k]?.vaihe === "valmis"));
}

/* Voimassa oleva varaus tehtävälle, tai null. Osa on valinnainen: ilman
   sitä kysytään, onko koko koe varattu. */
function enkkuVaraus(koe, osa) {
  const suoritetut = enkkuSuoritetutKokeet();
  for (const v of ENKKU_VARAUKSET) {
    if (v.koe !== koe) continue;
    if (v.osat && osa && !v.osat.includes(osa)) continue;
    if (v.syy === "mock" && suoritetut.has(koe)) continue;
    if (v.pvm && Date.now() >= v.pvm.getTime()) continue;
    /* Osakohtainen varaus ei piilota koko koetta, kun osaa ei kysytty. */
    if (v.osat && !osa) continue;
    return v;
  }
  return null;
}

function enkkuVarattu(koe, osa) {
  return Boolean(enkkuVaraus(koe, osa));
}

/* Onko kokeesta jokin osa varattu – koeluettelo haluaa tietää tämän,
   vaikka koko koe ei olisi varattu. */
function enkkuKokeessaVarauksia(koe) {
  return ENKKU_VARAUKSET.some((v) => v.koe === koe
    && !(v.syy === "mock" && enkkuSuoritetutKokeet().has(koe))
    && !(v.pvm && Date.now() >= v.pvm.getTime()));
}

function enkkuVarauksenSelite(v) {
  if (v.syy === "mock") return "saved for a mock exam";
  const pvm = v.pvm ? v.pvm.toLocaleDateString("fi-FI") : null;
  return pvm ? `done on the course, due ${pvm}` : "done on the course";
}

function enkkuAloitaKoe(koe) {
  const nyt = Date.now();
  enkkuKoeIstunnot()[koe] = {
    koe, aloitettu: nyt, kulunutSek: 0, kayntiin: nyt,
    vaihe: "kirjoitus", vastaukset: {}, arviot: {}, valmistunut: null,
  };
  tallenna();
}

/* Kulunut aika on tallennettu sekuntimäärä plus käynnissä oleva jakso.
   Näin tauko ei vaadi omaa ajastintaan. */
function enkkuKulunut(istunto) {
  const kaynnissa = istunto.kayntiin ? (Date.now() - istunto.kayntiin) / 1000 : 0;
  return Math.floor(istunto.kulunutSek + kaynnissa);
}

function enkkuKoeTauolle(istunto) {
  istunto.kulunutSek = enkkuKulunut(istunto);
  istunto.kayntiin = null;
  enkkuKoeTallenna(istunto);
}

function enkkuKoeJatka(istunto) {
  istunto.kayntiin = Date.now();
  enkkuKoeTallenna(istunto);
}

function enkkuKoeOsat(sisalto) {
  return sisalto.sections.map((o) => ({
    ...o,
    tehtavat: sisalto.tasks.filter((t) => t.part === o.part)
      .sort((a, b) => a.number - b.number),
  }));
}

/* ==========================================================================
   Koeluettelo
   ========================================================================== */
function enkkuKokeetSivu() {
  if (!koeLuettelo) {
    const lataus = enkkuLatausNakyma();
    if (lataus) return lataus;
  }
  if (enkkuAvoinKoeTunnus) return enkkuKoeNakyma(enkkuAvoinKoeTunnus);

  const juuri = el("div", "yo-sivu");
  const otsake = el("div", "yo-otsake");
  lisaa(otsake, el("h1", null, "Exams"));
  lisaa(juuri, otsake);

  const ohje = el("div", "yo-kortti");
  lisaa(ohje, el("p", "yo-haalea",
    `A full past exam in one sitting: six hours, every section, no answer `
    + `keys until you submit. The three newest exams are reserved for this `
    + `and their tasks stay out of the Tasks bank until you have sat them.`));
  lisaa(juuri, ohje);

  const lista = el("ul", "yo-lista");
  for (const k of enkkuKokeet()) {
    const istunto = enkkuIstunto(k.koe);
    const kohta = el("li");
    const rivi = el("button", "yo-rivi");
    rivi.type = "button";

    const paa = el("div", "yo-rivi-paa");
    lisaa(paa, el("span", "yo-rivi-otsikko", enkkuKokeenNimi(k.koe)));
    lisaa(paa, el("span", "yo-haalea yo-pieni",
      `${k.tehtavat.length} tasks · ${k.pisteet} points`));
    lisaa(rivi, paa);

    const meta = el("div", "yo-rivi-meta");
    if (ENKKU_VARATUT.includes(k.koe)) lisaa(meta, yoSiru("reserved"));
    /* Kurssilla tehtävä koe merkitään erikseen: sen voi yhä aloittaa, mutta
       se tehdään koulussa, joten simulaationa se menisi hukkaan. */
    const kurssivaraus = ENKKU_VARAUKSET.find((v) => v.koe === k.koe
      && v.syy === "kurssi" && (!v.pvm || Date.now() < v.pvm.getTime()));
    if (kurssivaraus) lisaa(meta, yoSiru("on the course", "lime"));
    if (istunto?.vaihe === "valmis") {
      const pisteet = enkkuKoePisteet(istunto);
      lisaa(meta, yoSiru(`${pisteet}/${k.pisteet} pts`, "lime"));
      lisaa(meta, yoSiru(`${Math.round((pisteet / k.pisteet) * 100)} %`));
    } else if (istunto) {
      lisaa(meta, yoSiru(`in progress · ${yoAika(enkkuKulunut(istunto))}`, "lime"));
    } else {
      lisaa(meta, yoSiru("not started"));
    }
    lisaa(rivi, meta);

    rivi.addEventListener("click", () => {
      enkkuAvoinKoeTunnus = k.koe;
      enkkuKoeTehtava = null;
      enkkuKoeSisalto = koeValimuisti.get(k.koe) || null;
      piirra();
      window.scrollTo(0, 0);
      if (!enkkuKoeSisalto) {
        lataaKoe(k.koe).then((sisalto) => {
          if (enkkuAvoinKoeTunnus !== k.koe) return;
          enkkuKoeSisalto = sisalto;
          piirra();
        }).catch((virhe) => {
          if (enkkuAvoinKoeTunnus !== k.koe) return;
          enkkuLatausVirhe = virhe.message;
          piirra();
        });
      }
    });
    lisaa(kohta, rivi);
    lisaa(lista, kohta);
  }
  lisaa(juuri, lista);
  return juuri;
}

function enkkuKoePisteet(istunto) {
  return Object.values(istunto.arviot || {})
    .reduce((summa, a) => summa + (a.pisteet || 0), 0);
}

function enkkuSuljeKoe() {
  if (enkkuKoeKello) { clearInterval(enkkuKoeKello); enkkuKoeKello = null; }
  enkkuAvoinKoeTunnus = null;
  enkkuKoeTehtava = null;
  enkkuKoeSisalto = null;
  enkkuEsseekentat.clear();
}

/* ==========================================================================
   Yksittäinen koe
   ========================================================================== */
function enkkuKoeNakyma(koe) {
  const istunto = enkkuIstunto(koe);
  if (!istunto) return enkkuKoeAloitusNakyma(koe);
  if (istunto.vaihe === "valmis") return enkkuKoeTulosNakyma(istunto);
  if (istunto.vaihe === "arvostelu") return enkkuKoeArvosteluNakyma(istunto);
  return enkkuKoeKirjoitusNakyma(istunto);
}

function enkkuKoeOtsake(koe, oikea) {
  const paa = el("div", "yo-paa");
  const vasen = el("div");
  lisaa(vasen, el("span", "yo-silmakulma", "Exam simulation"));
  lisaa(vasen, el("h1", null, `English, advanced · ${enkkuKokeenNimi(koe)}`));
  lisaa(paa, vasen);
  if (oikea) lisaa(paa, oikea);
  return paa;
}

function enkkuKoeAloitusNakyma(koe) {
  const juuri = el("div", "yo-sivu");
  lisaa(juuri, enkkuKoeOtsake(koe));
  const tiedot = enkkuKokeet().find((k) => k.koe === koe);

  const kortti = el("div", "yo-kortti");
  lisaa(kortti, el("h2", "yo-kortin-otsikko", "Before you start"));
  const lista = el("ul", "yo-teksti");
  for (const teksti of [
    `Six hours, ${tiedot?.tehtavat.length || 0} tasks, ${tiedot?.pisteet || 0} points.`,
    "The clock keeps running when you close the tab. Use Pause if you step away.",
    "Listening recordings keep their play limits. There is no reset button here.",
    "Transcripts and answer keys stay hidden until you submit.",
    "You can submit at any time. Submitting cannot be undone.",
  ]) lisaa(lista, el("li", null, teksti));
  lisaa(kortti, lista);

  if (ENKKU_VARATUT.includes(koe)) {
    lisaa(kortti, el("p", "yo-pieni yo-haalea",
      "This exam is reserved for simulation. Once you have sat it, its tasks "
      + "also appear in the Tasks bank."));
  }
  const kurssivaraukset = ENKKU_VARAUKSET.filter((v) => v.koe === koe
    && v.syy === "kurssi" && (!v.pvm || Date.now() < v.pvm.getTime()));
  if (kurssivaraukset.length) {
    const paivat = kurssivaraukset.map((v) => v.pvm)
      .filter(Boolean).sort((a, b) => a - b);
    lisaa(kortti, el("p", "yo-pieni yo-viesti",
      "This exam is done on your course"
      + (paivat.length
          ? `, due ${paivat.map((p) => p.toLocaleDateString("fi-FI")).join(" and ")}`
          : "")
      + ". Sitting it here first would spend it twice."));
  }

  const napit = el("div", "yo-linkit");
  const aloita = el("button", "yo-nappi", "Start the exam");
  aloita.type = "button";
  aloita.dataset.laji = "tumma";
  aloita.addEventListener("click", () => { enkkuAloitaKoe(koe); piirra(); });
  lisaa(napit, aloita);
  lisaa(kortti, napit);
  lisaa(juuri, kortti);
  return juuri;
}

/* Kello piirretään omaan solmuunsa sekunnin välein, ei koko sivua: sivun
   uudelleenpiirto nollaisi kirjoituskohdan joka sekunti. */
function enkkuKoeKellolohko(istunto) {
  const lohko = el("div", "yo-ajanotto");
  const jaljella = Math.max(0, ENKKU_KOE_KESTO_SEK - enkkuKulunut(istunto));
  const naytto = el("span", "yo-ajanotto-luku", yoAika(jaljella));
  naytto.id = "enkku-koekello";
  lisaa(lohko, naytto);
  if (!istunto.kayntiin) lohko.dataset.tauolla = "1";

  const tauko = el("button", "yo-nappi", istunto.kayntiin ? "Pause" : "Continue");
  tauko.type = "button";
  tauko.dataset.laji = "vaalea";
  tauko.addEventListener("click", () => {
    if (istunto.kayntiin) enkkuKoeTauolle(istunto); else enkkuKoeJatka(istunto);
    piirra();
  });
  lisaa(lohko, tauko);

/* Koekello mittaa aikaa seinäkellosta eikä tikityksestä, joten päivälokiin
   kirjataan erotus viime kirjauksesta. Pelkkä sekunti per tikitys hukkaisi
   ajan, joka kului näkymän ollessa kiinni. */
  const kirjaaKoeaika = () => {
    const kulunut = enkkuKulunut(istunto);
    kirjaaOpiskeluaika(kulunut - (istunto.kirjattuSek || 0));
    istunto.kirjattuSek = kulunut;
  };
  kirjaaKoeaika();
  if (enkkuKoeKello) clearInterval(enkkuKoeKello);
  enkkuKoeKello = setInterval(() => {
    const solmu = document.getElementById("enkku-koekello");
    if (!solmu) { clearInterval(enkkuKoeKello); enkkuKoeKello = null; return; }
    if (!istunto.kayntiin) return;
    kirjaaKoeaika();
    const jaljella2 = Math.max(0, ENKKU_KOE_KESTO_SEK - enkkuKulunut(istunto));
    solmu.textContent = yoAika(jaljella2);
    if (jaljella2 === 0) solmu.dataset.tila = "loppu";
  }, 1000);
  return lohko;
}

function enkkuKoeKirjoitusNakyma(istunto) {
  const juuri = el("div", "yo-sivu");
  lisaa(juuri, enkkuKoeOtsake(istunto.koe, enkkuKoeKellolohko(istunto)));

  if (!enkkuLatausVirhe && !enkkuKoeSisalto) {
    const kortti = el("div", "yo-kortti");
    lisaa(kortti, el("p", "yo-haalea", "Loading the exam…"));
    lisaa(juuri, kortti);
    return juuri;
  }
  if (enkkuLatausVirhe) {
    const kortti = el("div", "yo-kortti");
    lisaa(kortti, el("h2", null, "Could not load the exam"));
    lisaa(kortti, el("p", "yo-haalea", enkkuLatausVirhe));
    lisaa(juuri, kortti);
    return juuri;
  }

  const osat = enkkuKoeOsat(enkkuKoeSisalto);
  const ruudukko = el("div", "yo-ratkaisu");

  const avoin = enkkuKoeTehtava
    && enkkuKoeSisalto.tasks.find((t) => t.id === enkkuKoeTehtava);
  const anto = el("div", "yo-kortti yo-anto");
  if (avoin) {
    lisaa(anto, el("span", "yo-silmakulma",
      `Task ${avoin.number} · ${avoin.maxPoints} points`));
    lisaa(anto, el("h2", "yo-kortin-otsikko", avoin.title));
    /* Vastaukset ovat istunnossa eivätkä pankin väliaikaistilassa, jotta
       tehtävien välillä liikkuminen ei hukkaa mitään. */
    enkkuVastaukset = istunto.vastaukset;
    enkkuTarkistus = null;
    lisaa(anto, enkkuSisalto(avoin));
  } else {
    lisaa(anto, el("h2", "yo-kortin-otsikko", "Choose a task"));
    lisaa(anto, el("p", "yo-haalea",
      "Pick a task from the list. You can move between them freely; "
      + "answers are kept."));
  }
  lisaa(ruudukko, anto);

  const sivu = el("div", "yo-sivusarake");
  lisaa(sivu, enkkuKoeSisallys(istunto, osat));
  lisaa(sivu, enkkuKoePalautuslohko(istunto, osat));
  lisaa(ruudukko, sivu);
  lisaa(juuri, ruudukko);
  return juuri;
}

/* Sisällys kertoo myös mihin on vastattu: koetilanteessa tärkein kysymys
   on, mikä on vielä tekemättä. */
function enkkuKoeSisallys(istunto, osat) {
  const lohko = el("nav", "yo-sisallys");
  lohko.setAttribute("aria-label", "Tasks in this exam");
  for (const osa of osat) {
    const otsikko = el("div", "yo-sisallys-osa");
    lisaa(otsikko, el("span", "yo-silmakulma", osa.title));
    const kysymyksia = osa.tehtavat.flatMap((t) => t.order || []);
    const vastattu = kysymyksia.filter((n) => enkkuKoeVastattu(istunto.vastaukset[n])).length;
    lisaa(otsikko, el("span", "yo-pieni yo-haalea",
      `${osa.maxScore} p. · answered ${vastattu}/${kysymyksia.length}.`));
    lisaa(lohko, otsikko);
    for (const t of osa.tehtavat) {
      const omat = t.order || [];
      const vastattuja = omat.filter((n) => enkkuKoeVastattu(istunto.vastaukset[n])).length;
      const nappi = el("button", "yo-sisallys-rivi");
      nappi.type = "button";
      if (t.id === enkkuKoeTehtava) nappi.dataset.auki = "1";
      lisaa(nappi, el("span", "yo-sisallys-numero", String(t.number)));
      lisaa(nappi, el("span", "yo-sisallys-nimi", t.title));
      /* Merkki vasta kun kaikkiin tehtävän kysymyksiin on vastattu:
         puolikas tehtävä ei ole tehty tehtävä. */
      if (omat.length && vastattuja === omat.length) {
        lisaa(nappi, el("span", "yo-sisallys-merkki", "✓"));
      } else if (vastattuja) {
        lisaa(nappi, el("span", "yo-sisallys-merkki", `${vastattuja}/${omat.length}`));
      }
      nappi.addEventListener("click", () => {
        enkkuKoeTehtava = t.id;
        piirra();
        window.scrollTo(0, 0);
      });
      lisaa(lohko, nappi);
    }
  }
  return lohko;
}

const enkkuKoeVastattu = (arvo) => Boolean(arvo && String(arvo).trim());

function enkkuKoePalautuslohko(istunto, osat) {
  const lohko = el("div", "yo-kortti");
  lisaa(lohko, el("span", "yo-silmakulma", "Submit"));

  const kaikki = osat.flatMap((o) => o.tehtavat).flatMap((t) => t.order || []);
  const vastattuja = kaikki.filter((n) => enkkuKoeVastattu(istunto.vastaukset[n])).length;
  lisaa(lohko, el("p", "yo-pieni yo-haalea",
    `${vastattuja}/${kaikki.length} questions answered.`));

  const nappi = el("button", "yo-nappi", "Submit the exam");
  nappi.type = "button";
  nappi.dataset.laji = "tumma";
  nappi.addEventListener("click", () => {
    enkkuKeraaEsseet();
    if (!confirm(`Submit the exam? ${kaikki.length - vastattuja} questions are `
               + "unanswered. This cannot be undone.")) return;
    enkkuKoeTauolle(istunto);
    istunto.vaihe = "arvostelu";
    enkkuKoeArvostele(istunto);
    enkkuKoeTallenna(istunto);
    piirra();
    window.scrollTo(0, 0);
  });
  lisaa(lohko, lisaa(el("div", "yo-linkit"), nappi));
  return lohko;
}

/* ==========================================================================
   Arvostelu

   Koneellisesti tarkistettavat kysymykset pisteytetään heti palautuksessa.
   Avoimet jäävät odottamaan arviota, ja niistä tehdään yksi prompti koko
   kokeelle – yksitoista erillistä promptia olisi käytännössä sama kuin ei
   arviointia lainkaan.
   ========================================================================== */
function enkkuKoeArvostele(istunto) {
  istunto.arviot = istunto.arviot || {};
  for (const t of enkkuKoeSisalto.tasks) {
    let koneelliset = 0;
    for (const num of t.order || []) {
      const q = t.questions[num];
      if (!q || !enkkuKoneellinen(q)) continue;
      koneelliset += enkkuPisteytaKysymys(q, istunto.vastaukset[num]);
    }
    const vanha = istunto.arviot[t.id] || {};
    istunto.arviot[t.id] = {
      ...vanha,
      koneelliset,
      avoimienMaksimi: enkkuAvointenMaksimi(t),
      avoimet: vanha.avoimet || 0,
      pisteet: koneelliset + (vanha.avoimet || 0),
    };
  }
}

function enkkuKoePrompti(istunto) {
  const palat = [];
  for (const t of enkkuKoeSisalto.tasks) {
    const avoimet = (t.order || [])
      .map((n) => t.questions[n])
      .filter((q) => q && !enkkuKoneellinen(q));
    if (!avoimet.length) continue;
    const kysymykset = avoimet.map((q) => {
      const vastaus = (istunto.vastaukset[q.num] || "").trim();
      return `<kysymys numero="${q.num}" pisteet="${q.points}">\n`
        + `${yoTekstiksi(q.titleHtml || "")}\n`
        + `<vastaus>\n${vastaus ? yoTekstiksi(vastaus) : "(tyhjä vastaus)"}\n</vastaus>\n`
        + `</kysymys>`;
    }).join("\n\n");
    palat.push(`<tehtava numero="${t.number}" otsikko="${t.title}">\n`
      + `${kysymykset}\n</tehtava>`);
  }
  if (!palat.length) return "";

  const maksimi = Object.values(istunto.arviot)
    .reduce((s, a) => s + (a.avoimienMaksimi || 0), 0);
  return `Toimi ylioppilastutkintolautakunnan englannin sensorina. Arvioi alla olevat vastaukset tiukasti YTL:n arvostelun mukaan.

Koe: englanti pitkä, ${enkkuKokeenNimi(istunto.koe)}. Arvioitavana ovat kokeen avoimet kysymykset.

${palat.join("\n\n")}

Ohjeet:
1. Arvioi jokainen kysymys erikseen: vastaako se kysyttyyn, onko sisältö oikein, ja onko kieli ymmärrettävää. Kuuntelussa ja luetun ymmärtämisessä kieliasu ei vaikuta pisteisiin, kirjoittamisessa vaikuttaa.
2. Kirjoita jokaisesta selvästä kielivirheestä oma rivinsä muodossa:
   VIRHE: <virheellinen ilmaus> → <korjattu> (<mikä sääntö>)
3. Kirjoita jokaisesta ilmauksesta, joka olisi nostanut vastausta, oma rivinsä muodossa:
   ILMAUS: <englanniksi> = <suomeksi>
4. Anna kysymyskohtaiset pisteet muodossa: PISTEET 1.1: x/y
5. Anna lopuksi yhteispisteet omalla rivillään muodossa: PISTEET: x/${maksimi}
6. Kerro lopuksi kolmella lauseella, mitkä kolme asiaa nostaisivat pisteitä eniten seuraavassa kokeessa.`;
}

function enkkuKoeArvosteluNakyma(istunto) {
  const juuri = el("div", "yo-sivu");
  lisaa(juuri, enkkuKoeOtsake(istunto.koe));

  if (!enkkuKoeSisalto) {
    const kortti = el("div", "yo-kortti");
    lisaa(kortti, el("p", "yo-haalea", "Loading the exam…"));
    lisaa(juuri, kortti);
    lataaKoe(istunto.koe).then((s) => {
      if (enkkuAvoinKoeTunnus !== istunto.koe) return;
      enkkuKoeSisalto = s;
      enkkuKoeArvostele(istunto);
      piirra();
    });
    return juuri;
  }

  const koneelliset = Object.values(istunto.arviot)
    .reduce((s, a) => s + (a.koneelliset || 0), 0);
  const avoimienMaksimi = Object.values(istunto.arviot)
    .reduce((s, a) => s + (a.avoimienMaksimi || 0), 0);
  const maksimi = enkkuKoeSisalto.maxScore;

  const yhteenveto = el("div", "yo-kortti");
  lisaa(yhteenveto, el("h2", "yo-kortin-otsikko", "Auto-checked"));
  lisaa(yhteenveto, el("p", "enkku-summa",
    `${koneelliset}/${maksimi - avoimienMaksimi} pts`));
  lisaa(yhteenveto, enkkuPalkki(koneelliset, maksimi - avoimienMaksimi));
  lisaa(yhteenveto, el("p", "yo-pieni yo-haalea", avoimienMaksimi
    ? `Open questions are worth ${avoimienMaksimi} pts. Assess them below to `
      + "finish the exam."
    : "This exam had no open questions."));
  lisaa(juuri, yhteenveto);

  const prompti = enkkuKoePrompti(istunto);
  const kentat = new Map();

  if (prompti) {
    const arvio = el("div", "yo-kortti");
    lisaa(arvio, el("span", "yo-silmakulma", "Assess the open questions"));
    lisaa(arvio, el("p", "yo-pieni yo-haalea",
      "One prompt covers every open question in the exam."));

    const kopioi = el("button", "yo-nappi", "Copy Claude prompt");
    kopioi.type = "button";
    kopioi.dataset.laji = "tumma";
    kopioi.addEventListener("click", async () => {
      try {
        await navigator.clipboard.writeText(prompti);
        kopioi.textContent = "Copied ✓";
      } catch {
        kopioi.textContent = "Copy the text below";
        const varalla = yoTekstikentta(8, "", prompti);
        varalla.readOnly = true;
        lisaa(arvio, varalla);
        varalla.select();
      }
      setTimeout(() => { kopioi.textContent = "Copy Claude prompt"; }, 2500);
    });
    const claude = el("a", "yo-nappi", "Open Claude.ai ↗");
    claude.dataset.laji = "vaalea";
    claude.href = "https://claude.ai/new";
    claude.target = "_blank"; claude.rel = "noopener";
    lisaa(arvio, lisaa(el("div", "yo-linkit"), kopioi, claude));

    for (const t of enkkuKoeSisalto.tasks) {
      const tiedot = istunto.arviot[t.id];
      if (!tiedot || !tiedot.avoimienMaksimi) continue;
      const kentta = el("input");
      kentta.type = "number";
      kentta.min = "0"; kentta.max = String(tiedot.avoimienMaksimi); kentta.step = "1";
      kentta.className = "yo-pisteluku";
      kentta.value = tiedot.avoimet ? String(tiedot.avoimet) : "";
      kentat.set(t.id, kentta);
      lisaa(arvio, yoKentta(
        `Task ${t.number} · ${t.title} (0–${tiedot.avoimienMaksimi})`, kentta));
    }

    const clauden = yoTekstikentta(4,
      'Paste Claude’s whole reply here. Points are read from lines "PISTEET 1.1: x/y".');
    clauden.setAttribute("aria-label", "Claude’s reply");
    const viesti = el("span", "yo-pieni yo-viesti");
    clauden.addEventListener("input", () => {
      if (!clauden.value.trim()) { viesti.textContent = ""; return; }
      let loydetty = 0;
      for (const t of enkkuKoeSisalto.tasks) {
        const kentta = kentat.get(t.id);
        if (!kentta) continue;
        const katto = istunto.arviot[t.id].avoimienMaksimi;
        let summa = 0;
        let osui = false;
        for (const num of t.order || []) {
          const q = t.questions[num];
          if (!q || enkkuKoneellinen(q)) continue;
          const pisteet = enkkuLuePisteet(clauden.value, num);
          if (pisteet === null) continue;
          summa += Math.max(0, pisteet);
          osui = true;
        }
        if (osui) { kentta.value = String(Math.min(katto, summa)); loydetty++; }
      }
      if (loydetty) {
        viesti.textContent = `Read points for ${loydetty} tasks.`;
        viesti.dataset.savy = "ok";
      } else {
        viesti.textContent = 'No "PISTEET 1.1: x/y" lines found. Enter the points yourself.';
        viesti.dataset.savy = "varo";
      }
    });
    lisaa(arvio, yoKentta("Claude’s reply (optional)", clauden, viesti));

    const virhe = el("p", "yo-pieni yo-viesti");
    virhe.dataset.savy = "varo";
    lisaa(arvio, virhe);

    const valmis = el("button", "yo-nappi", "Finish the exam");
    valmis.type = "button";
    valmis.dataset.laji = "tumma";
    valmis.addEventListener("click", () => {
      for (const [id, kentta] of kentat) {
        if (kentta.value === "") {
          virhe.textContent = "Every task needs points before the exam can be finished.";
          return;
        }
        const tiedot = istunto.arviot[id];
        tiedot.avoimet = Math.max(0, Math.min(tiedot.avoimienMaksimi,
          Math.round(Number(kentta.value))));
        tiedot.pisteet = tiedot.koneelliset + tiedot.avoimet;
      }
      enkkuViimeisteleKoe(istunto, clauden.value.trim());
    });
    lisaa(arvio, lisaa(el("div", "yo-linkit"), valmis));
    lisaa(juuri, arvio);
  } else {
    const valmis = el("button", "yo-nappi", "Finish the exam");
    valmis.type = "button";
    valmis.dataset.laji = "tumma";
    valmis.addEventListener("click", () => enkkuViimeisteleKoe(istunto, ""));
    lisaa(juuri, lisaa(el("div", "yo-linkit"), valmis));
  }
  return juuri;
}

/* Koe kirjataan samaan yrityslokiin kuin pankin tehtävät, tehtävä
   kerrallaan. Näin Overview'n luvut ja osataulukko kertovat myös kokeesta
   eikä koe jää omaksi saarekkeekseen. */
function enkkuViimeisteleKoe(istunto, claudenVastaus) {
  istunto.vaihe = "valmis";
  istunto.valmistunut = Date.now();
  istunto.clauden = claudenVastaus;

  edistyminen.yoYritykset = edistyminen.yoYritykset || [];
  for (const t of enkkuKoeSisalto.tasks) {
    const tiedot = istunto.arviot[t.id];
    if (!tiedot) continue;
    edistyminen.yoYritykset.push({
      tehtava: t.id,
      aika: istunto.valmistunut,
      pisteet: tiedot.pisteet,
      maksimi: t.maxPoints,
      koneelliset: tiedot.koneelliset,
      avoimet: tiedot.avoimet,
      arvioija: claudenVastaus ? "claude" : "itse",
      lahde: "koe",
    });
  }
  if (claudenVastaus) {
    enkkuPoimiPalaute(
      { koe: istunto.koe, numero: "–", id: istunto.koe }, claudenVastaus);
  }
  enkkuKoeTallenna(istunto);
  piirra();
  window.scrollTo(0, 0);
}

/* ==========================================================================
   Tulos
   ========================================================================== */
function enkkuKoeTulosNakyma(istunto) {
  const juuri = el("div", "yo-sivu");
  lisaa(juuri, enkkuKoeOtsake(istunto.koe));

  const tiedot = enkkuKokeet().find((k) => k.koe === istunto.koe);
  const maksimi = tiedot?.pisteet || enkkuKoeSisalto?.maxScore || 0;
  const pisteet = enkkuKoePisteet(istunto);

  const tulos = el("div", "yo-kortti");
  lisaa(tulos, el("span", "yo-silmakulma",
    `Sat ${new Date(istunto.valmistunut).toLocaleDateString("en-GB")}`
    + ` · ${yoAika(istunto.kulunutSek)} used`));
  const rivi = el("h2", "yo-laskuri");
  lisaa(rivi, el("span", null, `${pisteet}`));
  lisaa(rivi, el("span", "yo-haalea", `/${maksimi} points`));
  lisaa(tulos, rivi);
  lisaa(tulos, enkkuPalkki(pisteet, maksimi));
  lisaa(tulos, el("p", "yo-pieni yo-haalea",
    `${maksimi ? Math.round((pisteet / maksimi) * 100) : 0} % of the maximum. `
    + "YTL’s point limits for grades are not in this material, so no grade "
    + "is shown – a made-up limit would be worse than none."));
  lisaa(juuri, tulos);

  if (!enkkuKoeSisalto) {
    lataaKoe(istunto.koe).then((s) => {
      if (enkkuAvoinKoeTunnus !== istunto.koe) return;
      enkkuKoeSisalto = s;
      piirra();
    }).catch(() => { /* tulos näkyy ilman erittelyä */ });
    return juuri;
  }

  /* Osakohtainen erittely: koe pisteyttää osat erikseen, joten tulos on
     luettava samalla jaolla. */
  const osat = enkkuKoeOsat(enkkuKoeSisalto);
  const erittely = el("div", "yo-kortti");
  lisaa(erittely, el("h2", "yo-kortin-otsikko", "By section"));
  const taulu = el("table", "yo-kurssitaulu");
  const otsikot = el("tr");
  for (const teksti of ["Section", "Points", "Share"]) lisaa(otsikot, el("th", null, teksti));
  lisaa(taulu, lisaa(el("thead"), otsikot));
  const runko = el("tbody");
  for (const osa of osat) {
    const osanPisteet = osa.tehtavat
      .reduce((s, t) => s + (istunto.arviot[t.id]?.pisteet || 0), 0);
    const r = el("tr");
    lisaa(r, lisaa(el("td"), el("strong", null, osa.title)));
    lisaa(r, el("td", null, `${osanPisteet}/${osa.maxScore}`));
    const osuussolu = el("td", "yo-hallussa");
    const palkki = el("div", "yo-palkki");
    const tayte = el("div", "yo-palkki-tayte");
    tayte.style.width = `${osa.maxScore ? (osanPisteet / osa.maxScore) * 100 : 0}%`;
    lisaa(palkki, tayte);
    lisaa(osuussolu, palkki);
    lisaa(osuussolu, el("span", null,
      `${osa.maxScore ? Math.round((osanPisteet / osa.maxScore) * 100) : 0} %`));
    lisaa(r, osuussolu);
    lisaa(runko, r);
  }
  lisaa(taulu, runko);
  lisaa(erittely, lisaa(el("div", "yo-taulukehys"), taulu));
  lisaa(juuri, erittely);

  /* Tehtäväkohtainen lista, josta pääsee katsomaan tehtävän uudelleen:
     koe on nyt tehty, joten sen tehtävät ovat pankissa. */
  const lista = el("div", "yo-kortti");
  lisaa(lista, el("h2", "yo-kortin-otsikko", "By task"));
  for (const t of enkkuKoeSisalto.tasks) {
    const arvio = istunto.arviot[t.id];
    if (!arvio) continue;
    const r = el("button", "yo-lokirivi");
    r.type = "button";
    lisaa(r, el("span", "yo-pisteluku-teksti", `${arvio.pisteet}/${t.maxPoints}`));
    lisaa(r, el("span", "yo-lokirivi-nimi", t.title));
    lisaa(r, el("span", "yo-pieni yo-haalea",
      `auto ${arvio.koneelliset} · open ${arvio.avoimet || 0}`));
    r.addEventListener("click", () => {
      const pankissa = enkkuKaikkiTehtavat().find((x) => x.id === t.id);
      if (!pankissa) return;
      enkkuSuljeKoe();
      enkkuAvaa(pankissa);
      vaihdaValilehti("enkkutehtavat");
    });
    lisaa(lista, r);
  }
  lisaa(juuri, lista);

  if (istunto.clauden) {
    const claude = el("div", "yo-kortti");
    lisaa(claude, el("h2", "yo-kortin-otsikko", "Claude’s assessment"));
    lisaa(claude, el("pre", "yo-esimuotoiltu", istunto.clauden));
    lisaa(juuri, claude);
  }
  return juuri;
}
