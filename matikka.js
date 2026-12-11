"use strict";

/* ==========================================================================
   Matematiikan moduuli – pitkä matematiikka (MAA)

   Tavoite ei ole laskea monivaiheisia tehtäviä vaihe vaiheelta vaan tunnistaa
   tilanne ja valita oikea työkalu: mikä laskusääntö, mikä määrittelyehto,
   millä tämä perustellaan. Laskurutiini tulee kertauskurssilta.

   Siksi täällä ei ole Opia eikä Kertausta. Pääreitti on teorialista, josta
   avataan yksittäisen alaluvun harjoitus – sama tapa, jolla ruotsia
   käytännössä opiskeltiin.
   ========================================================================== */

let matikka = null;                 // aineisto sellaisenaan
let matikanTehtavat = [];           // kaikki tehtävät luettelojärjestyksessä
let tehtavatAlaluvuittain = new Map();
let matikanValinta = null;          // { otsikko, tehtavat }
let avoinKurssi = null;             // teoriassa avoinna oleva kurssi, otsikko
let saannotTunnuksella = new Map(); // sääntötunnus -> { kohta, alaluku, luku }
let matikanIstunto = null;

const MATIKAN_AVAIN = "matikka.edistyminen.v1";

const TEHTAVALAJIT = [
  { id: "lahestymistapa", nimi: "Miten etenet?", kehote: "Miten etenet?",
    kuvaus: "Kokeen tehtävänanto – valitse työkalu, älä laske",
    vari: "var(--korostus-kirkas)", kuvake: "risteys" },
  { id: "maarittelyehto", nimi: "Määrittelyehdot", kehote: "Millä ehdolla määritelty?",
    kuvaus: "Milloin nimittäjä, juuri tai logaritmi rajoittaa",
    vari: "var(--luokka-prepositio)", kuvake: "ehto" },
  { id: "laskusaanto", nimi: "Laskusäännöt", kehote: "Mikä sääntö sopii?",
    kuvaus: "Valitse sieventämiseen oikea sääntö",
    vari: "var(--luokka-substantiivi)", kuvake: "kirja" },
  { id: "perustelu", nimi: "Perustelut", kehote: "Millä tämä perustellaan?",
    kuvaus: "Kokeessa ulkoa osattavat perustelut",
    vari: "var(--luokka-verbi)", kuvake: "oivallus" },
  { id: "valivaihe", nimi: "Seuraava välivaihe", kehote: "Mikä askel seuraa?",
    kuvaus: "Tunnista mitä tehdään seuraavaksi ja miksi",
    vari: "var(--luokka-adjektiivi)", kuvake: "portaat" },
  { id: "kuvaaja", nimi: "Yhtälö ja kuvaaja", kehote: "Mikä kuvaaja vastaa yhtälöä?",
    kuvaus: "Tavallisimmat käyrät tunnistettuna",
    vari: "var(--huomio)", kuvake: "kayra" },
];

const lajinTiedot = (id) => TEHTAVALAJIT.find((l) => l.id === id) || TEHTAVALAJIT[0];

/* --------------------------------------------------------------------------
   Aineiston valmistelu
   -------------------------------------------------------------------------- */
function valmisteleMatikka(data) {
  matikka = data;
  lataaEdistyminen();
  saannotTunnuksella = new Map();
  for (const luku of data.luvut) {
    for (const alaluku of luku.alaluvut) {
      for (const kohta of alaluku.sisalto || []) {
        kohta._haku = hakuteksti(kohta, alaluku.otsikko, luku.otsikko);
        kohta._alaluku = alaluku.otsikko;
        if (kohta.tyyppi === "saanto" && kohta.id) {
          saannotTunnuksella.set(kohta.id, { kohta, alaluku: alaluku.otsikko, luku: luku.otsikko });
        }
      }
    }
  }
  matikanTehtavat = [];
  tehtavatAlaluvuittain = new Map();
  for (const tehtava of data.tehtavat || []) {
    /* Generoidut kuvaajavaihtoehdot avataan kerran latauksessa, jotta muu
       koodi näkee tehtävät samanlaisina riippumatta siitä, onko vaihtoehdot
       kirjoitettu käsin vai johdettu lausekkeesta. */
    if (tehtava.lauseke && !tehtava.vaihtoehdot) {
      tehtava.vaihtoehdot = kuvaajanVaihtoehdot(tehtava);
    }
    matikanTehtavat.push(tehtava);
    const avain = tehtava.alaluku || "";
    if (!tehtavatAlaluvuittain.has(avain)) tehtavatAlaluvuittain.set(avain, []);
    tehtavatAlaluvuittain.get(avain).push(tehtava);
  }
}

function alaluvunTehtavat(otsikko) { return tehtavatAlaluvuittain.get(otsikko) || []; }

/* Minkä kurssin sivulta sääntö löytyy. Ristiviittaus ja tehtävän
   "Näytä sääntö teoriassa" tarvitsevat tämän, koska sääntöön ei voi enää
   hypätä avaamatta ensin sen kurssia. */
function saannonKurssi(id) {
  const tiedot = saannotTunnuksella.get(id);
  return tiedot ? tiedot.luku : null;
}

/* Kuvaajatehtävän harhautukset syntyvät oikeasta lausekkeesta muuntamalla.
   Perustelu kertoo, mikä sekaannus kuhunkin vaihtoehtoon johtaa. */
const MUUNNOKSEN_SYY = {
  pysty:    (k) => `Vakiotermi siirtää kuvaajaa pystysuunnassa ${k > 0 ? "ylös" : "alas"}, ei muuta sen muotoa.`,
  vaaka:    (k) => `Muuttujasta vähentäminen siirtää kuvaajaa vaakasuunnassa ${k > 0 ? "oikealle" : "vasemmalle"} – pystysuunta ei muutu.`,
  peilaaX:  () => "Miinusmerkki koko lausekkeen edessä peilaa kuvaajan $x$-akselin suhteen.",
  peilaaY:  () => "Muuttujan merkin vaihto peilaa kuvaajan $y$-akselin suhteen.",
  venyta:   (k) => `Kerroin ${k} venyttää kuvaajaa pystysuunnassa jyrkemmäksi.`,
  loivenna: (k) => `Jakaminen luvulla ${k} litistää kuvaajaa pystysuunnassa loivemmaksi.`,
};

function kuvaajanVaihtoehdot(tehtava) {
  const ulos = [{ lauseke: tehtava.lauseke, oikein: true }];
  for (const harhautus of tehtava.harhautukset || []) {
    const lauseke = muunnaLauseke(tehtava.lauseke, harhautus.muunnos, harhautus.kerroin);
    const syy = MUUNNOKSEN_SYY[harhautus.muunnos];
    if (!lauseke || !syy) continue;
    ulos.push({ lauseke, miksi: harhautus.miksi || syy(harhautus.kerroin) });
  }
  return ulos;
}

function luvunTehtavat(luku) {
  const ulos = [];
  for (const alaluku of luku.alaluvut) ulos.push(...alaluvunTehtavat(alaluku.otsikko));
  return ulos;
}

/* Tehtävän tilastot talletetaan samaan rakenteeseen kuin ruotsin korttitilat,
   jolloin varmuuskopiot ja nollaus toimivat ilman omaa koodia. */
function tehtavanTila(tehtava) { return edistyminen.kortit[tehtava.id] || null; }

function kirjaaMatikanVastaus(tehtava, osui) {
  let t = edistyminen.kortit[tehtava.id];
  if (!t) { t = { kortinId: tehtava.id, oikein: 0, virheita: 0, nahty: 0 }; edistyminen.kortit[tehtava.id] = t; }
  t.nahty = (t.nahty || 0) + 1;
  if (osui) t.oikein = (t.oikein || 0) + 1;
  else t.virheita = (t.virheita || 0) + 1;
  tallenna();
}

/* Vihreä kun viimeksi meni oikein eikä virheitä ole kertynyt, keltainen kun
   on sekä osumia että virheitä, punainen kun pelkkiä virheitä. */
function tehtavanOsaaminen(tehtava) {
  const t = tehtavanTila(tehtava);
  if (!t || !t.nahty) return null;
  if (!t.virheita) return "valmis";
  if (!t.oikein) return "vaikea";
  return "opittava";
}

/* --------------------------------------------------------------------------
   Kaavat näkyviin
   -------------------------------------------------------------------------- */
function kaavalohko(latex, luokka) {
  const solmu = kaava(latex, { lohko: true });
  if (luokka) solmu.classList.add(luokka);
  return solmu;
}

/* Teksti, jonka seassa voi olla kaavoja $...$ välissä. Aineisto on omaa, joten
   dollarimerkki riittää erottimeksi – samaa tapaa käytetään LaTeXissa. */
function tekstiKaavoilla(teksti) {
  const kuori = el("span");
  const osat = String(teksti == null ? "" : teksti).split("$");
  osat.forEach((osa, i) => {
    if (i % 2) lisaa(kuori, kaava(osa));
    else if (osa) lisaa(kuori, document.createTextNode(osa));
  });
  return kuori;
}

/* --------------------------------------------------------------------------
   Teoria
   -------------------------------------------------------------------------- */
/* Matematiikan kursseilla ei ole luonnollista väriluokkaa kuten ruotsin
   sanaluokilla, joten sävy kiertää järjestyksessä. Tällöin sisällysluettelon
   laatat erottuvat toisistaan ja sama kurssi pitää värinsä joka avauksella. */
const KURSSIVARIT = [
  "var(--luokka-verbi)", "var(--luokka-prepositio)", "var(--luokka-ilmaus)",
  "var(--luokka-substantiivi)", "var(--luokka-adverbi)", "var(--luokka-adjektiivi)",
];
function kurssiVari(jarjestys) {
  return KURSSIVARIT[jarjestys % KURSSIVARIT.length];
}

/* Laskimen ruutu. Rivit ladotaan kaavoina eikä tekstinä, jotta ne näyttävät
   samalta kuin laskimen omalla ruudulla: jakolasku päällekkäisellä
   jakoviivalla, juuret juurimerkin alla ja vektorit hakasulkeissa. Syöte ja
   tulos erottaa kolmiomerkki ▸, sama jolla laskin itse erottaa ne. */
function laskinruutu(rivit) {
  const ruutu = el("div", "laskinruutu");
  for (const rivi of rivit) {
    const p = el("p", "laskinrivi");
    const syote = kaava(rivi.syote);
    syote.classList.add("syote");
    lisaa(p, syote);
    if (rivi.tulos) {
      const tulos = kaava(rivi.tulos);
      tulos.classList.add("tulos");
      lisaa(p, el("span", "nuoli", "▸"), tulos);
    }
    lisaa(ruutu, p);
  }
  return ruutu;
}

function matikanKohta(kohta) {
  if (kohta.tyyppi === "kappale") {
    const p = el("p", "teoriakappale");
    lisaa(p, tekstiKaavoilla(kohta.teksti));
    return p;
  }
  if (kohta.tyyppi === "valiotsikko") return el("h4", "valiotsikko t-vali", kohta.teksti);
  if (kohta.tyyppi === "saanto") {
    const laatikko = el("div", "saanto");
    if (kohta.id) laatikko.id = "saanto-" + kohta.id;
    const ylarivi = el("div", "saanto-ylarivi");
    lisaa(ylarivi, el("span", "saanto-nimi t-vali", kohta.nimi || "Sääntö"));
    if (kohta.osa) lisaa(ylarivi, el("span", "lippu osa", kohta.osa));
    lisaa(laatikko, ylarivi);
    /* Laskinkomento ladotaan tasalevyisellä kirjasimella eikä kaavana: se on
       kirjoitettava merkki merkiltä oikein, eikä sulkeiden tai isojen
       kirjainten paikasta saa jäädä epäselvyyttä.

       Kahtiajako seuraa muistiinpanojen omaa tapaa: ensin syntaksi eli se
       mitä kirjoitetaan, sitten laskimen ruutu eli se mitä siellä näkyy.
       Ruudulla syöte on sinisellä ja tulos kolmiomerkin jälkeen, kuten
       laskimessa itsessään. */
    if (kohta.komento) {
      laatikko.classList.add("laskin");
      const syntaksi = kaava(kohta.komento);
      syntaksi.classList.add("komento-syntaksi");
      lisaa(laatikko, syntaksi);
      if (kohta.naytto) lisaa(laatikko, laskinruutu(kohta.naytto));
    }
    if (kohta.kaava) lisaa(laatikko, kaavalohko(kohta.kaava));
    if (kohta.ehto) {
      const ehto = el("p", "saanto-ehto t-pieni");
      lisaa(ehto, document.createTextNode("kun "), kaava(kohta.ehto));
      lisaa(laatikko, ehto);
    }
    if (kohta.selitys) {
      const s = el("p", "saanto-selitys t-pieni haalea");
      lisaa(s, tekstiKaavoilla(kohta.selitys));
      lisaa(laatikko, s);
    }
    if (kohta.milloin) {
      const rivi = el("p", "saanto-milloin t-pieni");
      lisaa(rivi, el("span", "milloin-nimio", "Milloin: "));
      lisaa(rivi, tekstiKaavoilla(kohta.milloin));
      lisaa(laatikko, rivi);
    }
    const viittaukset = viittauslohko(kohta);
    if (viittaukset) lisaa(laatikko, viittaukset);
    return laatikko;
  }
  if (kohta.tyyppi === "miksi") {
    /* Perustelu sille, miksi sääntö on sellainen kuin on. Ilman tätä kaava
       jää ulkoluvuksi, joka unohtuu heti kokeen jälkeen. */
    const laatikko = el("div", "miksilaatikko");
    lisaa(laatikko, el("p", "t-nano haalein", (kohta.otsikko || "Miksi näin?")));
    const teksti = el("p");
    lisaa(teksti, tekstiKaavoilla(kohta.teksti));
    lisaa(laatikko, teksti);
    if (kohta.kaava) lisaa(laatikko, kaavalohko(kohta.kaava));
    return laatikko;
  }
  if (kohta.tyyppi === "esimerkki") {
    const laatikko = el("div", "esimerkkilaatikko");
    lisaa(laatikko, el("p", "t-nano haalein", (kohta.otsikko || "Esimerkki")));
    if (kohta.tehtava) {
      const t = el("p", "esimerkki-tehtava");
      lisaa(t, tekstiKaavoilla(kohta.tehtava));
      lisaa(laatikko, t);
    }
    if (kohta.kaava) lisaa(laatikko, kaavalohko(kohta.kaava));
    /* Vaiheet: jokaisessa näkyy sekä mitä tehdään että miksi. */
    for (const vaihe of kohta.vaiheet || []) {
      const rivi = el("div", "vaihe");
      if (vaihe.kaava) lisaa(rivi, kaavalohko(vaihe.kaava));
      if (vaihe.teksti) {
        const p = el("p", "t-pieni haalea");
        lisaa(p, tekstiKaavoilla(vaihe.teksti));
        lisaa(rivi, p);
      }
      lisaa(laatikko, rivi);
    }
    if (kohta.selitys) {
      const s = el("p", "t-pieni haalea");
      lisaa(s, tekstiKaavoilla(kohta.selitys));
      lisaa(laatikko, s);
    }
    return laatikko;
  }
  if (kohta.tyyppi === "huomio") {
    const laatikko = el("div", "huomiolaatikko");
    lisaa(laatikko, tekstiKaavoilla(kohta.teksti));
    return laatikko;
  }
  if (kohta.tyyppi === "lista") {
    const lista = el("ul", "teorialista");
    for (const rivi of kohta.rivit || []) {
      const li = el("li");
      lisaa(li, tekstiKaavoilla(rivi));
      lisaa(lista, li);
    }
    return lista;
  }
  return null;
}

/* Kaavat ovat LaTeXia, joten hakusana "murtoluku" ei osuisi merkintään
   \frac. Jokaiselle merkinnälle kirjataan sen suomenkieliset nimet, ja ne
   liitetään hakutekstiin. Näin teoriasta voi etsiä sillä sanalla, joka
   mielessä on – ei sillä, miltä merkintä näyttää. */
const KAAVASANAT = {
  frac: "murtoluku osamäärä jakolasku", dfrac: "murtoluku",
  sqrt: "juuri neliöjuuri kuutiojuuri", int: "integraali", sum: "summa",
  prod: "tulo", lim: "raja-arvo", infty: "ääretön äärettömyys",
  sin: "sini", cos: "kosini", tan: "tangentti", log: "logaritmi",
  ln: "luonnollinen logaritmi", lg: "kymmenkantainen logaritmi",
  pi: "pii", alpha: "alfa", beta: "beeta", gamma: "gamma", delta: "delta",
  theta: "theeta", varphi: "fii", phi: "fii", sigma: "sigma", mu: "myy",
  lambda: "lambda", omega: "omega", Delta: "delta muutos",
  neq: "eri suuri erisuuri", leq: "pienempi tai yhtä suuri korkeintaan",
  geq: "suurempi tai yhtä suuri vähintään", pm: "plus miinus",
  cdot: "kertolasku tulo", times: "kertolasku ristitulo", div: "jakolasku",
  binom: "binomikerroin kombinaatio", equiv: "kongruenssi",
  mid: "jaollisuus jakaa", mathrm: "", operatorname: "",
  overline: "vektori keskiarvo", vec: "vektori", partial: "osittaisderivaatta",
  Rightarrow: "implikaatio seuraa", Leftrightarrow: "ekvivalenssi yhtäpitävä",
  land: "konjunktio ja", lor: "disjunktio tai", neg: "negaatio ei",
  forall: "kaikilla", exists: "on olemassa", in: "kuuluu joukkoon",
  mathbb: "lukujoukko", pmod: "modulo jakojäännös", circ: "aste",
  begin: "", end: "", left: "", right: "", text: "", quad: "",
};

function kaavanSanat(latex) {
  const osat = [];
  for (const komento of String(latex).match(/\\[A-Za-z]+/g) || []) {
    const sanat = KAAVASANAT[komento.slice(1)];
    if (sanat) osat.push(sanat);
  }
  /* Myös pelkkä merkintä ilman kenoviivoja, jotta "x^2" ja "ab" löytyvät. */
  osat.push(String(latex).replace(/\\[A-Za-z]+/g, " ").replace(/[{}]/g, ""));
  return osat.join(" ");
}

/* Hakuteksti rakennetaan kerran latauksessa, ei joka näppäimen painalluksella. */
function hakuteksti(kohta, alaluku, luku) {
  const osat = [kohta.nimi, kohta.teksti, kohta.selitys, alaluku, luku];
  for (const kentta of ["kaava", "ehto"]) {
    if (kohta[kentta]) osat.push(kohta[kentta], kaavanSanat(kohta[kentta]));
  }
  for (const rivi of kohta.rivit || []) osat.push(rivi, kaavanSanat(rivi));
  return osat.filter(Boolean).join(" ").toLowerCase();
}

/* Sama sääntö tarvitaan usein toisella kurssilla: derivointi nojaa
   murtopotenssiin, integrointi merkkikaavioon. Viittaus kertoo myös kurssin,
   jottei tarvitse arvata mistä se löytyy. Tälle samalle mekanismille
   rakentuvat myöhemmin TI-Nspiren komentoviittaukset. */
function viittauslohko(kohta) {
  const kohteet = (kohta.viittaa || [])
    .map((id) => [id, saannotTunnuksella.get(id)])
    .filter(([, tiedot]) => tiedot);
  if (!kohteet.length) return null;
  const rivi = el("div", "viittaukset");
  for (const [id, tiedot] of kohteet) {
    const b = el("button", "viittaus");
    b.type = "button";
    lisaa(b, document.createTextNode(tiedot.kohta.nimi + " "));
    lisaa(b, el("span", "luku", tiedot.luku.split(" ")[0]));
    b.title = "Näytä: " + tiedot.alaluku;
    b.addEventListener("click", (tapahtuma) => {
      tapahtuma.stopPropagation();
      teoriaHaku = "";
      teoriaKohdistus = id;
      avoinKurssi = saannonKurssi(id);
      piirra();
    });
    lisaa(rivi, b);
  }
  return rivi;
}

function osuukoMatikanHakuun(kohta, matala) {
  return (kohta._haku || "").includes(matala);
}

/* Alaluvun osaaminen on sen tehtävien yhteenveto: vihreä kun kaikki kokeillut
   menivät oikein, punainen kun yksikään ei, keltainen siltä väliltä.
   Tieto on jo kerätty – tämä vain näyttää sen siellä, missä sitä katsotaan. */
function alaluvunOsaaminen(otsikko) {
  const tehtavat = alaluvunTehtavat(otsikko).filter(tehtavanTila);
  if (!tehtavat.length) return null;
  const tilat = tehtavat.map(tehtavanOsaaminen);
  if (tilat.every((t) => t === "valmis")) return "valmis";
  if (tilat.every((t) => t === "vaikea")) return "vaikea";
  return "opittava";
}

function osaamismerkki(tila, otsikko) {
  const merkki = el("i", "osaaminen");
  if (tila) merkki.dataset.tila = tila;
  merkki.title = { valmis: "Osattu", opittava: "Osittain", vaikea: "Vaikea" }[tila]
    || "Ei kokeiltu";
  if (otsikko) merkki.title += ": " + otsikko;
  return merkki;
}

function matikanHarjoitteleNappi(otsikko, tehtavat) {
  if (!tehtavat.length) return null;
  const b = el("button", "harjoita", "Harjoittele");
  b.type = "button";
  b.setAttribute("aria-label", "Harjoittele: " + otsikko);
  b.addEventListener("click", (tapahtuma) => {
    tapahtuma.stopPropagation();
    avaaMatikanValinta(otsikko, tehtavat);
  });
  return b;
}

function matikanTeoria() {
  const juuri = document.createDocumentFragment();
  if (!matikka || !matikka.luvut.length) {
    lisaa(juuri, tyhjaNakyma("Aineisto puuttuu",
      "matikka.json on vielä tyhjä. Lisää kurssin sisältö, niin se ilmestyy tähän.",
      null, "∑"));
    return juuri;
  }

  /* Avoin kurssi voittaa valikon, mutta haku voittaa molemmat: hakutulokset
     koskevat koko aineistoa eivätkä yhtä kurssia. */
  const haku = teoriaHaku.trim();
  if (!haku && avoinKurssi) {
    const luku = matikka.luvut.find((l) => l.otsikko === avoinKurssi);
    if (luku) return kurssinSivu(luku);
    avoinKurssi = null;
  }
  if (haku.length >= 2) {
    const matala = haku.toLowerCase();
    let osumia = 0;
    for (const luku of matikka.luvut) {
      for (const alaluku of luku.alaluvut) {
        const osuvat = (alaluku.sisalto || []).filter((k) => osuukoMatikanHakuun(k, matala));
        if (!osuvat.length) continue;
        osumia += osuvat.length;
        lisaa(juuri, el("h3", "alaluku t-vali", alaluku.otsikko || luku.otsikko));
        for (const kohta of osuvat) {
          const solmu = matikanKohta(kohta);
          if (!solmu) continue;
          /* Osuma on pikakulku omalle paikalleen teoriassa, samoin kuin
             ruotsin sanastossa. */
          if (kohta.tyyppi === "saanto" && kohta.id) {
            solmu.classList.add("osuma");
            solmu.setAttribute("role", "button");
            solmu.tabIndex = 0;
            const avaa = () => {
              teoriaHaku = "";
              teoriaKohdistus = kohta.id;
              /* Haku ulottuu kaikkiin kursseihin, joten osuman kurssi on
                 avattava – muuten haun tyhjennyttyä näkyisi hakemisto eikä
                 kohdetta olisi piirretty mihinkään. */
              avoinKurssi = luku.otsikko;
              piirra();
            };
            solmu.addEventListener("click", avaa);
            solmu.addEventListener("keydown", (tapahtuma) => {
              if (tapahtuma.key !== "Enter" && tapahtuma.key !== " ") return;
              tapahtuma.preventDefault();
              avaa();
            });
          }
          lisaa(juuri, solmu);
        }
      }
    }
    if (!osumia) {
      lisaa(juuri, tyhjaNakyma("Ei osumia", `Haulla “${haku}” ei löytynyt mitään.`, null, "○"));
    } else {
      juuri.insertBefore(el("p", "t-nano haalein", osumia + " osumaa"), juuri.firstChild);
    }
    return juuri;
  }

  /* Kurssivalikko on oma sivunsa. Koko matematiikan teoria on yli kaksisataa
     sääntöä, eikä niitä kannata ladata samaan vieritykseen: valikosta
     avataan yksi kurssi kerrallaan. */
  lisaa(juuri, kurssivalikko());
  return juuri;
}

function kurssivalikko() {
  const sisallys = el("div", "rivilista sisallys-luvut");
  for (const [jarjestys, luku] of matikka.luvut.entries()) {
    const rivi = el("button", "rivi");
    rivi.type = "button";
    /* Tunnus on otsikon ensimmäinen sana, jos se on kokonaan versaalein:
       MAA9, MAY1 tai CAS. Numeroa ei vaadita, koska laskinluvulla ei ole
       kurssinumeroa vaan tunnus. */
    const tunnus = (luku.otsikko.match(/^([A-ZÅÄÖ]+\d*)\s/) || [])[1];
    const merkki = el("span", "lukutunnus pitka", tunnus || "·");
    merkki.style.setProperty("--laatanvari", kurssiVari(jarjestys));
    lisaa(rivi, merkki);
    const kasvaa = el("div", "kasvaa");
    lisaa(kasvaa, el("div", "t-vali", tunnus ? luku.otsikko.slice(tunnus.length + 1) : luku.otsikko));
    /* Kurssirivi avaa ja sulkee alalukulistan; kurssin sivulle mennään
       alaluvusta. Näin hakemisto pysyy lyhyenä mutta sisällön näkee
       halutessaan avaamatta kurssia. */
    const auki = teoriaAuki.has(luku.otsikko);
    const nuoli = ikoni('<path d="m9 6 6 6-6 6"/>', 18);
    nuoli.classList.add("sisallysnuoli");
    nuoli.dataset.auki = auki ? "kylla" : "ei";
    lisaa(rivi, kasvaa, nuoli);
    rivi.setAttribute("aria-expanded", String(auki));
    rivi.addEventListener("click", () => {
      if (auki) teoriaAuki.delete(luku.otsikko); else teoriaAuki.add(luku.otsikko);
      piirraSisalto();
    });
    lisaa(sisallys, rivi);

    if (auki) {
      const alaluvut = el("div", "sisallys-alaluvut");
      for (const alaluku of luku.alaluvut) {
        const alarivi = el("button", "alalukurivi");
        alarivi.type = "button";
        lisaa(alarivi, osaamismerkki(alaluvunOsaaminen(alaluku.otsikko), alaluku.otsikko));
        lisaa(alarivi, el("span", null, alaluku.otsikko));
        alarivi.addEventListener("click", () =>
          avaaKurssi(luku.otsikko, lukuTunniste(alaluku.otsikko)));
        lisaa(alaluvut, alarivi);
      }
      lisaa(sisallys, alaluvut);
    }
  }
  return sisallys;
}

function avaaKurssi(otsikko, kohde) {
  avoinKurssi = otsikko;
  piirra();
  if (kohde) vieriKohtaan(kohde); else window.scrollTo(0, 0);
}

/* Yhden kurssin sivu: ensin sen oma sisällys, sitten sisältö. */
function kurssinSivu(luku) {
  const juuri = document.createDocumentFragment();
  const vari = lukuVari(luku.otsikko);

  /* Kurssin nimi sivun alkuun: yläpalkissa on haku, joten otsikolle ei ole
     siellä tilaa, eikä sivulta muuten näkisi mikä kurssi on auki. */
  const otsikko = el("h2", "luku t-otsikko kurssin-otsikko");
  otsikko.id = lukuTunniste(luku.otsikko);
  if (vari) otsikko.style.setProperty("--luokkavari", vari);
  lisaa(otsikko, varineliö(vari), el("span", "kasvaa", luku.otsikko));
  /* Harjoittele-nappi otsikkoriville, kuten alaluvuissakin: irrallaan se jäi
     listan alle omaksi asiakseen eikä näyttänyt kuuluvan mihinkään. */
  const lukunappi = matikanHarjoitteleNappi(luku.otsikko, luvunTehtavat(luku));
  if (lukunappi) lisaa(otsikko, lukunappi);
  lisaa(juuri, otsikko);

  const sisallys = el("div", "kurssin-sisallys");
  for (const alaluku of luku.alaluvut) {
    const rivi = el("button", "alalukurivi");
    rivi.type = "button";
    lisaa(rivi, osaamismerkki(alaluvunOsaaminen(alaluku.otsikko), alaluku.otsikko));
    lisaa(rivi, el("span", null, alaluku.otsikko));
    rivi.addEventListener("click", () => vieriKohtaan(lukuTunniste(alaluku.otsikko)));
    lisaa(sisallys, rivi);
  }
  lisaa(juuri, sisallys);

  /* Jokainen alaluku on oma lohkonsa, jotta kiinnitetty otsikko pysyy
     ylhäällä vain oman osionsa ajan. Ilman lohkoa kaikilla otsikoilla olisi
     sama vierityskonteksti ja ne kasaantuisivat päällekkäin ruudun ylälaitaan
     sen sijaan että vaihtuisivat. */
  for (const alaluku of luku.alaluvut) {
    const osa = el("section", "alalukuosa");
    const rivi = el("h3", "alaluku t-vali");
    rivi.id = lukuTunniste(alaluku.otsikko);
    lisaa(rivi, varineliö(vari), el("span", "kasvaa", alaluku.otsikko));
    const tila = alaluvunOsaaminen(alaluku.otsikko);
    if (tila) lisaa(rivi, osaamismerkki(tila, alaluku.otsikko));
    const nappi2 = matikanHarjoitteleNappi(alaluku.otsikko, alaluvunTehtavat(alaluku.otsikko));
    if (nappi2) lisaa(rivi, nappi2);
    lisaa(osa, rivi);
    for (const kohta of alaluku.sisalto || []) {
      const solmu = matikanKohta(kohta);
      if (solmu) lisaa(osa, solmu);
    }
    lisaa(juuri, osa);
  }
  return juuri;
}

/* --------------------------------------------------------------------------
   Harjoitukset-välilehti: tehtävälajit ja kurssit
   -------------------------------------------------------------------------- */
function matikanHarjoitukset() {
  if (matikanIstunto) return matikanIstuntoNakyma();
  if (matikanValinta) return matikanValintaNakyma();

  const juuri = el("div", "pino");
  if (!matikanTehtavat.length) {
    lisaa(juuri, tyhjaNakyma("Ei tehtäviä",
      "Tehtävät tulevat samasta aineistosta kuin teoria. Lisää ne matikka.json:iin.",
      null, "∑"));
    return juuri;
  }
  lisaa(juuri, el("p", "t-pieni haalea",
    "Valitse tehtävälaji tai avaa yksittäinen aihe Teoriasta Harjoittele-napista."));

  const lista = el("div", "rivilista");
  for (const laji of TEHTAVALAJIT) {
    const tehtavat = matikanTehtavat.filter((t) => t.tyyppi === laji.id);
    if (!tehtavat.length) continue;
    const rivi = el("button", "rivi");
    rivi.type = "button";
    lisaa(rivi, laatta(laji.vari, KUVAKKEET[laji.kuvake]));
    const kasvaa = el("div", "kasvaa");
    lisaa(kasvaa, el("div", "t-vali", laji.nimi));
    lisaa(kasvaa, el("div", "t-pieni haalea", laji.kuvaus));
    lisaa(rivi, kasvaa, el("span", "maara t-pieni", String(tehtavat.length)));
    rivi.addEventListener("click", () => avaaMatikanValinta(laji.nimi, tehtavat));
    lisaa(lista, rivi);
  }
  lisaa(juuri, lista);

  const kurssit = el("div", "rivilista");
  lisaa(juuri, osastonOtsikko(
    { nimi: "Kurssit", vari: "var(--luokka-substantiivi)", kuvake: KUVAKKEET.kurssit },
    matikanTehtavat.length));
  for (const luku of matikka.luvut) {
    const tehtavat = luvunTehtavat(luku);
    if (!tehtavat.length) continue;
    const rivi = el("button", "rivi");
    rivi.type = "button";
    const kasvaa = el("div", "kasvaa");
    lisaa(kasvaa, el("div", "t-vali", luku.otsikko));
    lisaa(rivi, kasvaa, el("span", "maara t-pieni", String(tehtavat.length)));
    rivi.addEventListener("click", () => avaaMatikanValinta(luku.otsikko, tehtavat));
    lisaa(kurssit, rivi);
  }
  lisaa(juuri, kurssit);
  return juuri;
}

/* --------------------------------------------------------------------------
   Harjoituksen valinta – sama kaava kuin ruotsissa: montako ja mitä
   -------------------------------------------------------------------------- */
function avaaMatikanValinta(otsikko, tehtavat) {
  matikanValinta = { otsikko, tehtavat };
  matikanIstunto = null;
  if (valilehti === "harjoitukset") piirra();
  else vaihdaValilehti("harjoitukset");
}

function matikanValintaNakyma() {
  const { otsikko, tehtavat } = matikanValinta;
  const juuri = el("div", "pino");
  const kortti = el("div", "kortti pino");
  lisaa(kortti, el("p", "t-nano haalein", "Harjoittele"));
  lisaa(kortti, el("p", "t-otsikko", otsikko));

  const valittuMaara = valittuMaaraLuku(tehtavat.length);
  lisaa(kortti, el("p", "t-pieni haalea",
    `${Math.min(valittuMaara, tehtavat.length)} / ${tehtavat.length} tehtävää · valitse laji`));

  const maarat = el("div", "pino-tiivis");
  lisaa(maarat, el("p", "t-nano haalein", "Määrä"));
  lisaa(maarat, segmenttivalinta(maaraVaihtoehdot(tehtavat.length),
    valittuMaaraTunnus(tehtavat.length), "Tehtävien määrä", (arvo) => {
      /* Sama kenttä kuin ruotsissa ja englannissa: valittuMaaraTunnus
         lukee treeniMaaran, joten muu nimi tallentuisi paikkaan jota
         kukaan ei lue – valinta näytti menevän läpi muttei muuttanut
         mitään. */
      edistyminen.asetukset.treeniMaara = arvo;
      tallenna();
      piirraSisalto();
    }));
  lisaa(kortti, maarat);

  const lajit = [...new Set(tehtavat.map((t) => t.tyyppi))];
  const napit = el("div", "pino-tiivis");
  lisaa(napit, el("p", "t-nano haalein", "Laji"));
  if (lajit.length > 1) {
    const kaikki = nappi(`Kaikki lajit (${tehtavat.length})`, "ensisijainen leve",
      () => aloitaMatikanIstunto(otsikko, tehtavat));
    lisaa(napit, kaikki);
  }
  for (const lajiId of lajit) {
    const laji = lajinTiedot(lajiId);
    const omat = tehtavat.filter((t) => t.tyyppi === lajiId);
    lisaa(napit, nappi(`${laji.nimi} (${omat.length})`,
      lajit.length > 1 ? "leve" : "ensisijainen leve",
      () => aloitaMatikanIstunto(`${otsikko} · ${laji.nimi}`, omat)));
  }
  lisaa(kortti, napit);
  lisaa(juuri, kortti);
  return juuri;
}

/* --------------------------------------------------------------------------
   Istunto
   -------------------------------------------------------------------------- */
function aloitaMatikanIstunto(otsikko, tehtavat, asetukset) {
  const maara = valittuMaaraLuku(tehtavat.length);
  const jono = (asetukset && asetukset.jarjestyksessa)
    ? tehtavat.slice(0, maara)
    : sekoita(tehtavat).slice(0, maara);
  matikanIstunto = {
    otsikko, jono, indeksi: 0, oikein: 0, vaarat: [], vastattu: false,
    lahde: matikanValinta,
  };
  matikanValinta = null;
  piirra();
}

function matikanIstuntoNakyma() {
  const istunto = matikanIstunto;
  if (istunto.indeksi >= istunto.jono.length) return matikanYhteenveto();

  const tehtava = istunto.jono[istunto.indeksi];
  const laji = lajinTiedot(tehtava.tyyppi);
  const juuri = el("div", "pino");
  lisaa(juuri, edistyspalkki("matikka", istunto.indeksi / istunto.jono.length));

  const yla = el("div", "rivi-vali t-nano haalein");
  lisaa(yla, el("span", null, laji.nimi));
  lisaa(yla, el("span", null, `${istunto.indeksi + 1} / ${istunto.jono.length}`));
  lisaa(juuri, yla);

  const kortti = el("div", "kortti");
  /* Tehtävänanto on kokeen kieltä ja luetaan kokonaisena, joten se saa oman
     lohkonsa kysymyksen ylle – ei kehotteen perään pienellä. */
  if (tehtava.tehtavananto) {
    const anto = el("div", "tehtavananto");
    lisaa(anto, el("p", "t-nano haalein", "Tehtävä"));
    const teksti = el("p");
    lisaa(teksti, tekstiKaavoilla(tehtava.tehtavananto));
    lisaa(anto, teksti);
    lisaa(kortti, anto);
  }
  const kysymys = el("div", "kysymys");
  /* Tehtävän oma kysymys on sisältöä ja sisältää usein kaavan, joten se
     ladotaan kuten muukin teksti. Lajin yleinen kehote ("Miten etenet?") on
     pelkkä tarra eikä sisällä koskaan kaavoja. Aiemmin molemmat menivät samaan
     pieneen tarratyyliin suoraan tekstinä, jolloin kaavan dollarimerkit jäivät
     näkyviin 43 tehtävässä. */
  if (tehtava.kysymys) {
    const p = el("p", "tehtavakysymys");
    lisaa(p, tekstiKaavoilla(tehtava.kysymys));
    lisaa(kysymys, p);
  } else {
    lisaa(kysymys, el("p", "kehote t-nano haalein", laji.kehote));
  }
  if (tehtava.kaava) lisaa(kysymys, kaavalohko(tehtava.kaava, "iso"));
  if (tehtava.teksti) {
    const p = el("p", "vihje t-pieni haalea");
    lisaa(p, tekstiKaavoilla(tehtava.teksti));
    lisaa(kysymys, p);
  }
  lisaa(kortti, kysymys);

  /* Vaihtoehdot sekoitetaan kerran tehtävää kohti, ei joka piirrolla – muuten
     ne hyppisivät vastauksen jälkeen. */
  if (!istunto.vaihtoehdot) {
    istunto.vaihtoehdot = sekoita((tehtava.vaihtoehdot || []).map((v, i) => ({ ...v, indeksi: i })));
  }

  const palkki = el("div", tehtava.tyyppi === "kuvaaja" ? "kuvaajaruudukko" : "vaihtoehdot pino-tiivis");
  for (const vaihtoehto of istunto.vaihtoehdot) {
    const b = el("button", tehtava.tyyppi === "kuvaaja" ? "vaihtoehto kuvaajavaihtoehto" : "vaihtoehto");
    b.type = "button";
    lisaa(b, vaihtoehdonSisus(vaihtoehto, tehtava));
    /* Merkinnät piirretään tilasta eikä muuteta klikatessa: näkymä piirtyy
       vastauksen jälkeen uudestaan, jolloin suoraan DOMiin lisätyt värit
       katoaisivat. Oikea näkyy aina, jotta senkin näkee joka meni ohi. */
    if (istunto.vastattu) {
      b.disabled = true;
      if (vaihtoehto.oikein) b.classList.add("oikein");
      else if (vaihtoehto === istunto.valittu) b.classList.add("vaarin");
    } else {
      b.addEventListener("click", () => vastaaMatikassa(vaihtoehto));
    }
    lisaa(palkki, b);
  }
  lisaa(kortti, palkki);
  lisaa(juuri, kortti);

  if (istunto.vastattu) lisaa(juuri, matikanPalaute(tehtava));
  return juuri;
}

function vaihtoehdonSisus(vaihtoehto, tehtava) {
  if (tehtava.tyyppi === "kuvaaja" && vaihtoehto.lauseke) {
    return piirraKuvaaja(vaihtoehto.lauseke, Object.assign(
      { kuvaus: "Vaihtoehtoinen kuvaaja" }, tehtava.ikkuna || {}));
  }
  if (vaihtoehto.kaava) return kaava(vaihtoehto.kaava);
  return tekstiKaavoilla(vaihtoehto.teksti || "");
}

function vastaaMatikassa(valittu) {
  const istunto = matikanIstunto;
  if (istunto.vastattu) return;
  istunto.vastattu = true;
  istunto.valittu = valittu;
  const tehtava = istunto.jono[istunto.indeksi];
  const osui = Boolean(valittu.oikein);
  if (osui) istunto.oikein++;
  else istunto.vaarat.push(tehtava);
  kirjaaMatikanVastaus(tehtava, osui);
  piirraSisalto();
}

function matikanPalaute(tehtava) {
  const istunto = matikanIstunto;
  const valittu = istunto.valittu;
  const osui = Boolean(valittu && valittu.oikein);
  const lohko = el("div", "palaute saapuu " + (osui ? "oikein" : "vaarin"));

  lisaa(lohko, el("p", "t-vali", osui ? "Oikein" : "Väärin"));
  /* Väärän vaihtoehdon oma perustelu on tärkein osa: se kertoo mikä
     ajatusvirhe siihen johtaa. */
  if (!osui && valittu && valittu.miksi) {
    const p = el("p", "t-pieni");
    lisaa(p, tekstiKaavoilla(valittu.miksi));
    lisaa(lohko, p);
  }
  /* Perustelu on se, mitä tehtävästä pitäisi jäädä käteen, joten se ei ole
     haalea. Oikein vastatessa se on ainoa teksti, joka kertoo miksi vastaus
     oli oikea – himmeänä se jäi lukematta. */
  if (tehtava.perustelu) {
    const p = el("p", "t-pieni perustelu");
    lisaa(p, tekstiKaavoilla(tehtava.perustelu));
    lisaa(lohko, p);
  }
  if (tehtava.saanto) {
    lisaa(lohko, nappi("Näytä sääntö teoriassa", "hiljainen leve", () => {
      teoriaHaku = "";
      teoriaKohdistus = tehtava.saanto;
      avoinKurssi = saannonKurssi(tehtava.saanto);
      vaihdaValilehti("teoria");
    }));
  }

  const jatka = nappi(istunto.indeksi + 1 >= istunto.jono.length ? "Valmis" : "Jatka",
    "ensisijainen leve", () => {
      istunto.indeksi++;
      istunto.vastattu = false;
      istunto.vaihtoehdot = null;
      istunto.valittu = null;
      piirra();
    });
  lisaa(lohko, jatka);
  queueMicrotask(() => jatka.focus());
  return lohko;
}

function matikanYhteenveto() {
  const istunto = matikanIstunto;
  const juuri = el("div", "pino");
  const kortti = el("div", "kortti pino");
  lisaa(kortti, valmisMerkki());
  lisaa(kortti, el("p", "t-nano haalein", "Valmis"));
  lisaa(kortti, el("p", "t-nayttava", `${istunto.oikein} / ${istunto.jono.length}`));
  lisaa(kortti, el("p", "t-pieni haalea", istunto.otsikko));

  if (istunto.vaarat.length) {
    lisaa(kortti, nappi(`Harjoittele väärin menneet (${istunto.vaarat.length})`,
      "ensisijainen leve",
      () => aloitaMatikanIstunto(istunto.otsikko, istunto.vaarat, { jarjestyksessa: true })));
  }
  lisaa(kortti, nappi("Harjoittele kaikki uudelleen", istunto.vaarat.length ? "leve" : "ensisijainen leve",
    () => aloitaMatikanIstunto(istunto.otsikko, istunto.jono, { jarjestyksessa: true })));
  lisaa(kortti, nappi("Takaisin", "leve", () => { matikanIstunto = null; piirra(); }));
  lisaa(juuri, kortti);
  return juuri;
}

/* --------------------------------------------------------------------------
   Asetukset ja rekisteröinti
   -------------------------------------------------------------------------- */
function matikanAsetukset(sisus, sulje) {
  const tehty = matikanTehtavat.filter((t) => tehtavanTila(t)).length;
  const osatut = matikanTehtavat.filter((t) => tehtavanOsaaminen(t) === "valmis").length;

  const nollaus = nappi("Nollaa matematiikan edistyminen", "", () => {
    if (!confirm("Tämä poistaa matematiikan tehtävätilastot. Ei voi perua.")) return;
    edistyminen = oletusEdistyminen();
    matikanIstunto = null;
    matikanValinta = null;
    tallenna(); sulje(); piirra();
  });
  nollaus.style.color = "var(--vaarin)";
  lisaa(sisus, nollaus);
  lisaa(sisus, el("p", "t-nano haalein",
    `${matikanTehtavat.length} tehtävää · ${tehty} kokeiltu · ${osatut} osattu`));
}

rekisteroiAine({
  id: "matikka",
  nimi: "Matikka",
  nimiEn: "Maths",
  kuvaus: "Pitkän matematiikan teoriapankki, MAY1–MAA12",
  vari: "var(--luokka-ilmaus)",
  /* Etusivulla aineen tunnus on täytetty laatta, koska naapureina on liput. */
  tunnusvari: "var(--tunnus-matikka)",
  /* Neljä merkkiä neljään nurkkaan. Merkit on levitetty kauas toisistaan ja
     Neljä laskumerkkiä nurkissa muuttui pikkuruudussa mössöksi, joten tunnus
     on nyt yksi merkki: piin molemmat jalat kaartuvat ulospäin, mikä erottaa
     sen suuresta pii-merkistä ja pöydältä. Yksi iso muoto kestää pienennyksen,
     neljä pientä ei. */
  kuvake: '<path d="M4.6 7.4h14.8"/>'
        + '<path d="M9.3 7.4v6.5c0 1.4-.6 2.3-1.9 2.6"/>'
        + '<path d="M14.7 7.4v6.3c0 1.6.8 2.5 2.2 2.6"/>',
  tallennusavain: MATIKAN_AVAIN,
  /* Yläpalkin laskuri. Kevään 2027 kirjoitukset, pitkä matematiikka. */
  laskuri: { nimi: "Pitkä matematiikka", nimiEn: "Advanced maths",
             paiva: new Date(2027, 2, 24) },
  aineisto: "matikka.json",
  latausvirhe: "Matematiikan aineistoa ei saatu ladattua",
  latausteksti: "Ladataan matematiikan aineistoa…",
  oletusValilehti: "koonti",
  kohdistusEtuliite: "saanto-",

  /* Sama järjestys kuin kielissä: tekeminen ensin, lähde sen jälkeen,
     ja asetukset viimeisenä (moottori lisää sen). */
  valilehdet: [
    /* Yo-tehtävät ovat matematiikan pääasia, joten ne ovat ensin. Treeni on
       nykyinen monivalintaharjoittelu: eri asia kuin yo-tehtävä, joten eri
       nimi ja oma paikkansa. */
    { id: "koonti", nimi: "Tilanne", piirra: yoKoontiSivu, levea: true, omaOtsikko: true,
      kuvake: '<path d="M4 19.5h16"/><rect x="5.5" y="11" width="3.4" height="6" rx="1"/>'
            + '<rect x="10.3" y="7" width="3.4" height="10" rx="1"/>'
            + '<rect x="15.1" y="13" width="3.4" height="4" rx="1"/>' },
    { id: "yotehtavat", nimi: "Tehtävät", piirra: yoTehtavatSivu, levea: true, omaOtsikko: true,
      piilossa: () => !leveaRuutu.matches,
      /* Yksittäinen tehtävä tarvitsee kaksi saraketta, luettelo ei. */
      leveampi: () => Boolean(yoAvoin || yoAvoinOma),
      kuvake: '<path d="M5 3.5h11.5L20 7v13.5H5z"/><path d="M16 3.5V7h4"/>'
            + '<path d="M8.5 12.5h7M8.5 16h4.5"/>' },
    { id: "yokokeet", nimi: "Kokeet", piirra: yoKokeetSivu, levea: true, omaOtsikko: true,
      piilossa: () => !leveaRuutu.matches,
      leveampi: () => Boolean(yoAvoinKoe),
      kuvake: '<rect x="3.2" y="4.2" width="17.6" height="15.6" rx="2.4"/>'
            + '<path d="M3.2 9h17.6"/><path d="M8 13h8M8 16.2h5"/>' },
    { id: "harjoitukset", nimi: "Treeni", piirra: matikanHarjoitukset, levea: true,
      kuvake: '<circle cx="6.4" cy="7.9" r="3"/><path d="M12 7.9h8.4"/><circle cx="6.4" cy="16.1" r="3"/><path d="m5.2 16.1 .9 .9 1.3-1.6" stroke-width="1.5"/><path d="M12 16.1h8.4"/>' },
    { id: "teoria", nimi: "Teoria", piirra: matikanTeoria, levea: true,
      haku: true, hakuVihje: "Hae säännöistä ja kaavoista",
      kuvake: '<path d="M4 5.5A1.5 1.5 0 0 1 5.5 4H19v16H5.5A1.5 1.5 0 0 1 4 18.5z"/><path d="M8 8.5h7M8 12h7M8 15.5h4"/>' },
  ],

  valmistele: valmisteleMatikka,
  rakenne: () => matikka,
  asetukset: matikanAsetukset,

  paluuToiminto() {
    if (valilehti === "yotehtavat" && yoAvoin) {
      return () => { yoAvoin = null; piirra(); window.scrollTo(0, 0); };
    }
    if (valilehti === "yotehtavat" && yoAvoinOma) {
      return () => { yoAvoinOma = null; piirra(); window.scrollTo(0, 0); };
    }
    if (valilehti === "yokokeet" && yoAvoinKoe) {
      return () => { yoAvoinKoe = null; piirra(); window.scrollTo(0, 0); };
    }
    if (valilehti === "teoria") {
      if (!avoinKurssi) return null;
      return () => { avoinKurssi = null; piirra(); window.scrollTo(0, 0); };
    }
    if (valilehti !== "harjoitukset") return null;
    if (matikanIstunto) {
      const lahde = matikanIstunto.lahde;
      return () => {
        matikanIstunto = null;
        matikanValinta = lahde;
        piirra();
      };
    }
    if (matikanValinta) return () => { matikanValinta = null; vaihdaValilehti("teoria"); };
    return null;
  },

  palkinOtsikko() {
    if (matikanIstunto) return matikanIstunto.otsikko;
    if (matikanValinta) return matikanValinta.otsikko;
    if (valilehti === "yotehtavat" && yoAvoin) {
      const t = yoKaikkiTehtavat().find((x) => x.id === yoAvoin);
      if (t) return `${yoKokeenNimi(t.koe)} · tehtävä ${t.numero}`;
    }
    if (valilehti === "yokokeet" && yoAvoinKoe) return yoKokeenNimi(yoAvoinKoe);
    if (valilehti === "teoria" && avoinKurssi && !teoriaHaku) return avoinKurssi;
    return null;
  },

  istunnossa: () => Boolean(matikanIstunto || matikanValinta || yoAvoin || yoAvoinKoe
                            || yoAvoinOma),

  /* Mitä kello mittaa matematiikassa. Ilman tätä treeni ei kerryttänyt
     aikaa lainkaan: kello tikittää vain harjoitusIstunnolle tai sille,
     minkä aine itse ilmoittaa, eikä matikan treeni ole kumpaakaan.

     Valintaruutu ei ole mukana, koska siinä selataan eikä harjoitella.
     Yo-tehtävät ja kokeet eivät ole mukana, koska niillä on oma kellonsa
     – tikitys ohittaa tämän silloin, ettei sama sekunti mene kahdesti. */
  ajanotossa: () => Boolean(matikanIstunto),

  nollaaIstunnot() {
    matikanIstunto = null; matikanValinta = null; avoinKurssi = null;
    yoAvoin = null; yoAvoinKoe = null; yoAvoinOma = null;
  },
});
