"use strict";

/* ==========================================================================
   Moottori – se osa sovelluksesta, joka ei tiedä mitä ainetta opiskellaan.

   Omistaa tallennuksen, välitoiston, kuoren, harjoitusistunnon rungon ja
   liikkeen. Aine (ruotsi.js, matikka.js) tuo oman aineistonsa, välilehtensä
   ja vastauksen tarkistuksensa. Tiedostot ovat tavallisia skriptejä ja
   jakavat saman globaalin näkyvyysalueen, joten moottori on ladattava ensin.
   ========================================================================== */

const AINEET = [];
let aine = null;
/* Vanha nimi jää avaimeen: nimen vaihto ei saa unohtaa valittua ainetta. */
const AINE_AVAIN = "abisanakirja.aine";

/* Aine rekisteröi itsensä latautuessaan. Sopimus on kuvattu SUUNNITELMA.md:ssä. */
function rekisteroiAine(moduuli) { AINEET.push(moduuli); }

function tallennettuAine() {
  try { return localStorage.getItem(AINE_AVAIN); } catch (virhe) { return null; }
}

/* Avoin välilehti muistetaan ainekohtaisesti. Sivun lataaminen ei ole
   sovelluksen lopettamista vaan tauko kesken työn, ja takaisin pudottaminen
   Tilanne-sivulle tarkoitti, että paikka piti hakea uudestaan joka kerta.
   Ainekohtaisesti siksi, että aineen vaihto palaa siihen, mitä siinä
   aineessa viimeksi tehtiin. */
const LEHTI_AVAIN = "abisanakirja.valilehti";

function tallennetutLehdet() {
  try { return JSON.parse(localStorage.getItem(LEHTI_AVAIN)) || {}; }
  catch (virhe) { return {}; }
}

function muistaLehti(aineId, lehtiId) {
  if (!aineId) return;
  try {
    const lehdet = tallennetutLehdet();
    lehdet[aineId] = lehtiId;
    localStorage.setItem(LEHTI_AVAIN, JSON.stringify(lehdet));
  } catch (virhe) { /* ei kriittinen */ }
}

/* Palautetaan vain jos lehti on yhä olemassa eikä ole piilossa tässä
   ruutukoossa: työpöydällä avattu Tehtävät ei saa jäädä puhelimeen
   tyhjäksi näkymäksi. */
function muistettuLehti(moduuli) {
  const oletus = moduuli.oletusValilehti || moduuli.valilehdet[0].id;
  const muistettu = tallennetutLehdet()[moduuli.id];
  if (!muistettu) return oletus;
  const lehti = moduuli.valilehdet.concat([ASETUSLEHTI])
    .find((v) => v.id === muistettu);
  if (!lehti || lehtiPiilossa(lehti)) return oletus;
  return muistettu;
}

/* Aineen vaihto lataa sivun uudestaan. Moduulit pitävät omaa tilaansa
   moduulitason muuttujissa – istunnot, haku, avatut luvut – ja niiden
   siivoaminen käsin jättäisi varmasti jotain väliin. Lataus on sekä
   yksinkertaisin että ainoa varma tapa aloittaa puhtaalta pöydältä. */
function vaihdaAine(id) {
  if (!AINEET.some((a) => a.id === id) || (aine && id === aine.id)) return;
  tallennaHeti();
  try { localStorage.setItem(AINE_AVAIN, id); } catch (virhe) { /* ei kriittinen */ }
  location.reload();
}

/* Etusivulle palataan tyhjentämällä valinta. */
function avaaEtusivu() {
  tallennaHeti();
  try { localStorage.removeItem(AINE_AVAIN); } catch (virhe) { /* ei kriittinen */ }
  location.reload();
}


/* Harjoitusnäkymä näyttää vastauksen alla aineen oman lisätiedon – ruotsissa
   taivutusmuodot, matematiikassa säännön nimen. */
function aineenLisatieto(tehtava) {
  return aine.lisatieto ? aine.lisatieto(tehtava) : null;
}

/* ==========================================================================
   1. Pikkuapurit
   ========================================================================== */
const $ = (valitsin, juuri = document) => juuri.querySelector(valitsin);

function el(tagi, luokka, teksti) {
  const solmu = document.createElement(tagi);
  if (luokka) solmu.className = luokka;
  if (teksti != null) solmu.textContent = teksti;
  return solmu;
}
function lisaa(vanhempi, ...lapset) {
  for (const lapsi of lapset) if (lapsi) vanhempi.appendChild(lapsi);
  return vanhempi;
}
function nappi(teksti, luokka, kasittelija) {
  const b = el("button", "nappi " + (luokka || ""), teksti);
  b.type = "button";
  if (kasittelija) b.addEventListener("click", kasittelija);
  return b;
}
function ikoni(polku, koko = 22) {
  const svg = document.createElementNS("http://www.w3.org/2000/svg", "svg");
  svg.setAttribute("viewBox", "0 0 24 24");
  svg.setAttribute("fill", "none");
  svg.setAttribute("stroke", "currentColor");
  svg.setAttribute("stroke-width", "1.7");
  svg.setAttribute("stroke-linecap", "round");
  svg.setAttribute("stroke-linejoin", "round");
  svg.setAttribute("width", koko);
  svg.setAttribute("height", koko);
  svg.innerHTML = polku;
  return svg;
}
function sekoita(lista) {
  const kopio = lista.slice();
  for (let i = kopio.length - 1; i > 0; i--) {
    const j = Math.floor(Math.random() * (i + 1));
    [kopio[i], kopio[j]] = [kopio[j], kopio[i]];
  }
  return kopio;
}
function ilmoita(teksti) { $("#ilmoitus").textContent = teksti; }

const kevytLiike = window.matchMedia("(prefers-reduced-motion: reduce)");

/* ==========================================================================
   2. Jousi – liike alkaa aina nykyisestä arvosta ja on keskeytettävissä
   --------------------------------------------------------------------------
   Vaimennussuhde 1.0 = ei ylitystä (oletus kaikelle). Alle 1.0 vain silloin,
   kun eleessä itsessään oli liike-energiaa. "Vaste" on sekunteina se, kuinka
   nopeasti arvo saavuttaa kohteen – ei kesto, jousella ei ole kestoa.
   ========================================================================== */
class Jousi {
  constructor(arvo, { vaimennus = 1, vaste = 0.4, onPaivitys, onValmis } = {}) {
    this.arvo = arvo;
    this.kohde = arvo;
    this.nopeus = 0;
    this.vaimennus = vaimennus;
    this.vaste = vaste;
    this.onPaivitys = onPaivitys;
    this.onValmis = onValmis;
    this.kahva = null;
    this.viimeksi = 0;
  }
  /* Uusi kohde ei nollaa nopeutta: liike jatkuu saumatta myös suunnanvaihdossa. */
  kohti(kohde, nopeus) {
    this.kohde = kohde;
    if (nopeus !== undefined) this.nopeus = nopeus;
    if (kevytLiike.matches) {
      this.arvo = kohde; this.nopeus = 0;
      this.onPaivitys?.(this.arvo);
      this.onValmis?.();
      return;
    }
    if (!this.kahva) {
      this.viimeksi = performance.now();
      this.kahva = requestAnimationFrame(this.askel);
    }
  }
  aseta(arvo) {
    this.pysayta();
    this.arvo = this.kohde = arvo;
    this.nopeus = 0;
    this.onPaivitys?.(arvo);
  }
  pysayta() {
    if (this.kahva) cancelAnimationFrame(this.kahva);
    this.kahva = null;
  }
  askel = (nyt) => {
    const dt = Math.min((nyt - this.viimeksi) / 1000, 1 / 30);
    this.viimeksi = nyt;
    const w = (2 * Math.PI) / this.vaste;
    const k = w * w;
    const c = 2 * this.vaimennus * w;
    // Puolittainen aika-askel pitää integroinnin vakaana myös hitaalla ruudulla.
    const askeleita = Math.max(1, Math.ceil(dt / (1 / 240)));
    const h = dt / askeleita;
    for (let i = 0; i < askeleita; i++) {
      const kiihtyvyys = -k * (this.arvo - this.kohde) - c * this.nopeus;
      this.nopeus += kiihtyvyys * h;
      this.arvo += this.nopeus * h;
    }
    this.onPaivitys?.(this.arvo);
    if (Math.abs(this.arvo - this.kohde) < 0.0015 && Math.abs(this.nopeus) < 0.02) {
      this.arvo = this.kohde;
      this.nopeus = 0;
      this.kahva = null;
      this.onPaivitys?.(this.arvo);
      this.onValmis?.();
      return;
    }
    this.kahva = requestAnimationFrame(this.askel);
  };
}

/* ==========================================================================
   4. Vastausten hyväksyminen
   ========================================================================== */
function normalisoi(teksti) {
  return teksti
    .toLowerCase()
    .normalize("NFC")
    .replace(/\([^)]*\)/g, " ")
    .replace(/[.,!?;:…"'’„”]/g, " ")
    .replace(/\s+/g, " ")
    .trim();
}
function riisuTarkkeet(teksti) {
  return teksti.replace(/[åä]/g, "a").replace(/ö/g, "o")
               .replace(/é/g, "e").replace(/ü/g, "u").replace(/ø/g, "o");
}
const PAIVA = 86400000;

/* ==========================================================================
   Teema – vaalea, tumma tai järjestelmän mukaan
   --------------------------------------------------------------------------
   Valinta on sovelluksen tasolla eikä aineen sisällä: se ei muutu ainetta
   vaihtaessa eikä kuulu edistymisen varmuuskopioon. Sama ratkaisu tehdään
   myös index.html:n pienessä skriptissä, jotta tumma tila ei välähdä
   vaaleana ennen kuin moottori on ladattu.
   ========================================================================== */
const TEEMA_AVAIN = "abiappi.teema";
const TEEMAT = [
  { arvo: "jarjestelma", get nimi() { return aineTeksti("teemaJarjestelma", "Järjestelmä"); } },
  { arvo: "vaalea",      get nimi() { return aineTeksti("teemaVaalea", "Vaalea"); } },
  { arvo: "tumma",       get nimi() { return aineTeksti("teemaTumma", "Tumma"); } },
];
const jarjestelmanTeema = window.matchMedia("(prefers-color-scheme: dark)");

function teemavalinta() {
  try { return localStorage.getItem(TEEMA_AVAIN) || "jarjestelma"; }
  catch (virhe) { return "jarjestelma"; }
}

function kaytaTeema() {
  const valinta = teemavalinta();
  const tumma = valinta === "tumma"
    || (valinta === "jarjestelma" && jarjestelmanTeema.matches);
  document.documentElement.dataset.teema = tumma ? "tumma" : "vaalea";
  const meta = document.querySelector('meta[name="theme-color"]');
  if (meta) meta.content = tumma ? "#1a1713" : "#f4f1ea";
}

function asetaTeema(arvo) {
  try { localStorage.setItem(TEEMA_AVAIN, arvo); } catch (virhe) { /* yksityinen tila */ }
  kaytaTeema();
  piirra();
}

/* Järjestelmän vaihtuessa seurataan vain, jos valinta on "järjestelmä". */
jarjestelmanTeema.addEventListener("change", () => {
  if (teemavalinta() === "jarjestelma") kaytaTeema();
});

const oletusEdistyminen = () => ({
  versio: 1,
  kortit: {},
  virheloki: [],
  asetukset: { aani: true, aaninimi: null, suodatin: null, naytaLuokka: true,
               treeniSuunta: "molemmat", treeniMaara: "20" },
  istunto: { paiva: null, maara: 0 },
  /* Yo-tehtävien yritykset aikajärjestyksessä, uusin viimeisenä, ja
     keskeneräiset vastaukset tehtävätunnuksen mukaan. */
  yoYritykset: [],
  yoLuonnokset: {},
  yoKokeet: {},
  yoOmat: [],
  yoAikaSek: 0,
  /* Lukiessa maalatut sanat, odottavat kategorisointia sanastoon. */
  omatSanat: [],
});

let edistyminen = oletusEdistyminen();
let tallennusOdottaa = null;

function lataaEdistyminen() {
  try {
    const raaka = localStorage.getItem(aine.tallennusavain);
    if (!raaka) return;
    const data = JSON.parse(raaka);
    if (data && data.versio === 1) {
      edistyminen = Object.assign(oletusEdistyminen(), data);
      edistyminen.asetukset = Object.assign(oletusEdistyminen().asetukset, data.asetukset || {});
    }
  } catch (virhe) {
    console.warn("Edistymistä ei voitu lukea:", virhe);
  }
}
/* Kirjoittaa odottavan tallennuksen heti levylle. Tallennus on viivästetty
   250 ms, jottei jokainen näppäily kirjoittaisi koko varastoa, mutta
   sivun lataus tappaa odottavan ajastimen – ja sen mukana viimeisimmät
   muutokset. Ainetta vaihtaessa ne ovat juuri niitä, jotka haluttiin
   säilyttää. */
function tallennaHeti() {
  if (!edistyminen || !aine) return;
  /* Kirjoitetaan myös ilman odottavaa ajastinta: kello kasvattaa
     päivälokia joka sekunti mutta tallentaa vain kymmenen välein, joten
     muistissa voi olla yhdeksän sekuntia levyä enemmän. */
  clearTimeout(tallennusOdottaa);
  tallennusOdottaa = null;
  try {
    localStorage.setItem(aine.tallennusavain, JSON.stringify(edistyminen));
  } catch (virhe) {
    console.warn("Edistymistä ei voitu tallentaa:", virhe);
  }
}

function tallenna() {
  clearTimeout(tallennusOdottaa);
  tallennusOdottaa = setTimeout(() => {
    try {
      localStorage.setItem(aine.tallennusavain, JSON.stringify(edistyminen));
    } catch (virhe) {
      console.warn("Edistymistä ei voitu tallentaa:", virhe);
    }
    /* Paikallinen tallennus on totuus; synkronointi on sen perässä. */
    synkkaMuutos();
  }, 250);
}

const uusiTila = (kortinId) => ({
  cardId: kortinId, stage: 0, graduated: false,
  interval: 0, easeFactor: 2.5, repetitions: 0,
  nextReview: null, lapses: 0, virheita: 0, nahty: 0,
});

function tila(kortti) { return edistyminen.kortit[kortti.id] || null; }
function tilaTaiUusi(kortti) {
  let t = edistyminen.kortit[kortti.id];
  if (!t) { t = uusiTila(kortti.id); edistyminen.kortit[kortti.id] = t; }
  return t;
}
const onAloittamaton = (kortti) => !edistyminen.kortit[kortti.id];
const onValmistunut = (kortti) => Boolean(tila(kortti)?.graduated);

function tanaan() {
  const d = new Date();
  return new Date(d.getFullYear(), d.getMonth(), d.getDate()).getTime();
}
function erääntyy(kortti) {
  const t = tila(kortti);
  return Boolean(t?.graduated) && (t.nextReview == null || t.nextReview <= tanaan());
}

/* SM-2. Laatu: 5 = oikein, 2 = tarkkeet väärin, 0 = väärin. */
function paivitaValitoisto(t, laatu) {
  if (laatu >= 3) {
    t.repetitions += 1;
    if (t.repetitions === 1) t.interval = 1;
    else if (t.repetitions === 2) t.interval = 6;
    else t.interval = Math.round(t.interval * t.easeFactor);
  } else {
    t.repetitions = 0;
    t.interval = 1;
    t.lapses += 1;
  }
  const muutos = 0.1 - (5 - laatu) * (0.08 + (5 - laatu) * 0.02);
  t.easeFactor = Math.max(1.3, Math.round((t.easeFactor + muutos) * 1000) / 1000);
  t.nextReview = tanaan() + t.interval * PAIVA;
}

function kirjaaVirhe(kortti, kirjoitettu, oikea) {
  edistyminen.virheloki.unshift({
    aika: Date.now(), kortti: kortti.id,
    sana: kortti.sana.ruotsi, suunta: kortti.suunta,
    kirjoitettu: kirjoitettu.trim().slice(0, 80), oikea,
  });
  edistyminen.virheloki = edistyminen.virheloki.slice(0, 200);
}

const LEECH_RAJA = 5;
const onLeech = (kortti) => (tila(kortti)?.virheita || 0) >= LEECH_RAJA;

/* ==========================================================================
   6. Näkymän rungot – yhteiset palikat kaikille tehtävätyypeille
   ========================================================================== */
const naytto = $("#naytto");

function kysymysLohko(kehote, teksti, vihje, puhuttava, sana) {
  const lohko = el("div", "kysymys");
  const kehoterivi = el("p", "kehote t-nano haalein", kehote);
  const merkki = sana && aine.sanaMerkki ? aine.sanaMerkki(sana) : null;
  if (merkki) lisaa(kehoterivi, merkki);
  lisaa(lohko, kehoterivi);
  lisaa(lohko, el("p", "sana t-nayttava", teksti));
  if (vihje) lisaa(lohko, el("p", "vihje t-pieni haalea", vihje));
  const aani = puhuttava && aine.aaninappi ? aine.aaninappi(puhuttava) : null;
  if (aani) { aani.style.margin = "0.5rem auto 0"; lisaa(lohko, aani); }
  return lohko;
}

function tekstikentta(paikanpitaja) {
  const kentta = el("input", "kentta");
  kentta.type = "text";
  if (paikanpitaja) kentta.placeholder = paikanpitaja;
  kentta.autocomplete = "off";
  kentta.autocapitalize = "off";
  kentta.autocorrect = "off";
  kentta.spellcheck = false;
  kentta.enterKeyHint = "done";
  return kentta;
}

/* Yksi lomake kaikkeen kirjoittamiseen.

   Vastauskenttä ja palaute jakavat saman ruudun, ja toimintonappi pysyy koko
   ajan samassa kohdassa: se vain vaihtaa nimensä. Näin sormi ei osu tyhjään
   siinä hetkessä, kun palaute ilmestyy. Nappi on lukossa 320 ms vastauksen
   paljastuttua, jottei pohjaan jäänyt Enter ohita palautetta. */
function vastauslomake({ paikanpitaja, kentat, onTarkista, onJatka }) {
  const muoto = el("form");
  const alue = el("div", "vastausalue");
  const syotelohko = el("div", "syotteet");
  const syotteet = [];

  if (kentat) {
    for (const maaritys of kentat) {
      const rivi = el("label", "kenttarivi");
      lisaa(rivi, el("span", "t-nano haalein", maaritys.otsikko));
      const kentta = tekstikentta();
      lisaa(rivi, kentta);
      lisaa(syotelohko, rivi);
      syotteet.push(kentta);
    }
  } else {
    const kentta = tekstikentta(paikanpitaja);
    lisaa(syotelohko, kentta);
    syotteet.push(kentta);
  }
  lisaa(alue, syotelohko);

  const toiminto = nappi(aineTeksti("tarkista", "Tarkista"), "ensisijainen leve");
  toiminto.type = "submit";
  lisaa(muoto, alue, toiminto);

  let vaihe = "kysyy";
  muoto.addEventListener("submit", (tapahtuma) => {
    tapahtuma.preventDefault();
    if (vaihe === "kysyy") {
      const tulos = onTarkista(syotteet.map((k) => k.value));
      let palaute = palautelohko(tulos.tulos, tulos.oikea, tulos.lisatieto,
                                 tulos.kirjoitettu, tulos.taivutus);
      palaute.classList.add("saapuu");
      /* Tarkistus ei tunne kaikkia kelvollisia käännöksiä – "jotakin" ja
         "jotain" ovat kumpikin oikein. Käyttäjä saa kumota tuomion, jolloin
         kortin tila palautetaan ja arvostellaan uudestaan oikeana. */
      if (tulos.tulos !== "oikein" && tulos.onHyvaksy) {
        const hyvaksy = nappi(aineTeksti("hyvaksyOikeaksi", "Hyväksy oikeaksi"), "hiljainen leve", () => {
          tulos.onHyvaksy();
          const uusi = palautelohko("oikein", tulos.oikea, aineTeksti("merkittyOikeaksi", "Merkitty oikeaksi."),
                                    null, tulos.taivutus);
          uusi.classList.add("saapuu");
          palaute.replaceWith(uusi);
          palaute = uusi;
          if (!toiminto.disabled) toiminto.focus();
        });
        hyvaksy.style.marginTop = "0.6rem";
        lisaa(palaute, hyvaksy);
      }
      lisaa(alue, palaute);
      syotelohko.classList.add("poistuu");
      for (const kentta of syotteet) kentta.disabled = true;
      toiminto.textContent = aineTeksti("jatka", "Jatka");
      toiminto.disabled = true;
      vaihe = "lukossa";
      setTimeout(() => {
        vaihe = "jatkaa";
        toiminto.disabled = false;
        toiminto.focus();
      }, kevytLiike.matches ? 0 : 320);
    } else if (vaihe === "jatkaa") {
      onJatka();
    }
  });

  muoto._kentat = syotteet;
  return muoto;
}

/* Edistyspalkki lähtee aina siitä, mihin se viimeksi jäi. */
const edistysArvot = new Map();
function edistyspalkki(avain, osuus) {
  const palkki = el("div", "edistyspalkki");
  const tayte = el("i");
  const edellinen = edistysArvot.get(avain) ?? 0;
  edistysArvot.set(avain, osuus);
  tayte.style.transform = `scaleX(${edellinen})`;
  lisaa(palkki, tayte);
  if (kevytLiike.matches || Math.abs(osuus - edellinen) < 0.001) {
    tayte.style.transform = `scaleX(${osuus})`;
  } else {
    const jousi = new Jousi(edellinen, {
      vaimennus: 1, vaste: 0.45,
      onPaivitys: (arvo) => { tayte.style.transform = `scaleX(${arvo})`; },
    });
    requestAnimationFrame(() => jousi.kohti(osuus));
  }
  return palkki;
}

/* Pieni pomppu: ainoa paikka, jossa ylitys on ansaittu, koska jotain valmistui. */
function pomppaa(solmu) {
  if (kevytLiike.matches) return;
  const jousi = new Jousi(1.6, {
    vaimennus: 0.55, vaste: 0.32,
    onPaivitys: (arvo) => { solmu.style.transform = `scale(${arvo})`; },
    onValmis: () => { solmu.style.transform = ""; },
  });
  jousi.kohti(1);
}

function vaihtoehtolohko(vaihtoehdot, onValinta) {
  // Parillinen määrä asettuu ruudukkoon, pariton pysyy listana.
  const ruudukko = vaihtoehdot.length === 2 || vaihtoehdot.length === 4;
  const lohko = el("div", "vaihtoehdot" + (ruudukko ? " ruudukko" : ""));
  for (const teksti of vaihtoehdot) {
    const b = el("button", "vaihtoehto", teksti);
    b.type = "button";
    b.addEventListener("click", () => onValinta(teksti, lohko));
    lisaa(lohko, b);
  }
  return lohko;
}

function palautelohko(tulos, oikea, lisatieto, kirjoitettu, taivutus) {
  const lohko = el("div", "palaute " + tulos);
  const otsakkeet = {
    oikein: aineTeksti("palauteOikein", "Oikein"),
    melkein: aineTeksti("palauteMelkein", "Melkein – tarkista ä/ö/å"),
    vaarin: aineTeksti("palauteVaarin", "Väärin"),
  };
  lisaa(lohko, el("div", "otsake", otsakkeet[tulos]));
  if (tulos !== "oikein") {
    if (kirjoitettu && kirjoitettu.trim()) {
      const rivi = el("div", "t-pieni");
      const yli = el("del", null, kirjoitettu.trim());
      lisaa(rivi, yli);
      lisaa(lohko, rivi);
    }
    lisaa(lohko, el("div", "oikea-vastaus", oikea));
  }
  if (taivutus) {
    const rivi = el("div", "taivutus");
    lisaa(rivi, el("span", "t-nano haalein", aineTeksti("taivutus", "Taivutus") + " "));
    lisaa(rivi, el("span", null, taivutus));
    lisaa(lohko, rivi);
  }
  if (lisatieto) lisaa(lohko, el("div", "lisa t-pieni", lisatieto));
  return lohko;
}

function jatkaHetkenPaasta(osui, jatko) {
  // Oikea vastaus ei tarvitse lukuaikaa; väärä tarvitsee.
  setTimeout(jatko, osui ? 550 : 1400);
}

/* ==========================================================================
   9. Kertaa – välitoisto, aina kirjoittamalla
   ========================================================================== */
const ISTUNNON_PITUUS = 20;

/* Kynnykset näytetään vain jos aihepiirissä on enemmän sanoja kuin kynnys –
   pienessä alaluvussa "10 / 20 / Kaikki (6)" olisi kolme tapaa sanoa sama. */
function maaraVaihtoehdot(kokonaismaara) {
  const kynnykset = [10, 20].filter((n) => n < kokonaismaara);
  return [...kynnykset.map((n) => ({ arvo: String(n), nimi: String(n) })),
          { arvo: "kaikki",
            nimi: `${aineTeksti("kaikki", "Kaikki")} (${kokonaismaara})` }];
}
function valittuMaaraTunnus(kokonaismaara) {
  const vaihtoehdot = maaraVaihtoehdot(kokonaismaara);
  const tallennettu = edistyminen.asetukset.treeniMaara || "20";
  return vaihtoehdot.some((v) => v.arvo === tallennettu)
    ? tallennettu : vaihtoehdot[vaihtoehdot.length - 1].arvo;
}
function valittuMaaraLuku(kokonaismaara) {
  const arvo = valittuMaaraTunnus(kokonaismaara);
  return arvo === "kaikki" ? kokonaismaara : Math.min(Number(arvo), kokonaismaara);
}

function segmenttivalinta(vaihtoehdot, valittuArvo, ariaLabel, onValinta) {
  const valitsin = el("div", "suuntavalinta");
  valitsin.setAttribute("role", "group");
  valitsin.setAttribute("aria-label", ariaLabel);
  for (const vaihtoehto of vaihtoehdot) {
    const b = el("button", null, vaihtoehto.nimi ?? vaihtoehto.lyhyt);
    b.type = "button";
    if (vaihtoehto.pitka) b.setAttribute("aria-label", vaihtoehto.pitka);
    b.setAttribute("aria-pressed", String(vaihtoehto.arvo === valittuArvo));
    b.addEventListener("click", () => onValinta(vaihtoehto.arvo));
    lisaa(valitsin, b);
  }
  return valitsin;
}

/* Harvinainen hetki – erän tai istunnon päätös. Ainoa paikka sovelluksessa,
   jossa liikettä saa olla enemmän kuin välttämätön. */
function tyhjaNakyma(otsikko, teksti, toiminto, kuva) {
  const lohko = el("div", "tyhja");
  const portaat = [];
  if (kuva) {
    const kuori = el("div", "kuva");
    lisaa(kuori, kuva === "✓" ? valmisMerkki() : el("span", null, kuva));
    portaat.push(kuori);
  }
  portaat.push(el("h2", "t-otsikko", otsikko));
  portaat.push(el("p", "t-pieni", teksti));
  if (toiminto) { toiminto.style.marginTop = "1rem"; portaat.push(toiminto); }
  portaat.forEach((solmu, i) => {
    solmu.classList.add("porras");
    solmu.style.animationDelay = (i * 60) + "ms";
    lisaa(lohko, solmu);
  });
  return lohko;
}

function valmisMerkki() {
  const svg = ikoni('<circle cx="12" cy="12" r="9.5" opacity="0.28"/><path class="merkkiPiirto" d="m7.5 12.4 3.1 3.1 6-6.4"/>', 44);
  svg.setAttribute("stroke-width", "1.9");
  svg.style.color = "var(--oikein)";
  return svg;
}

function osastonOtsikko(osasto, maara) {
  const rivi = el("div", "osasto");
  rivi.style.setProperty("--laatanvari", osasto.vari);
  const merkki = el("span", "merkki-kuvake");
  lisaa(merkki, ikoni(osasto.kuvake, 18));
  lisaa(rivi, merkki, el("span", "nimi", osasto.nimi));
  /* Lukumäärä on valinnainen: osasto voi olla pelkkä väliotsikko, jolloin
     pilleriä ei piirretä lainkaan sen sijaan että siinä lukisi "undefined". */
  if (maara != null) lisaa(rivi, el("span", "pilleri", String(maara)));
  return rivi;
}

/* Kuvakkeet ovat jaettuja: sama viivatyyli kaikissa aineissa. */
const KUVAKKEET = {
  muodot:     '<path d="M4 7h16M4 12h10M4 17h13"/>',
  suku:       '<rect x="3.5" y="4.5" width="17" height="15" rx="2.5"/><path d="M12 4.5v15"/>',
  taivutus:   '<rect x="3.5" y="4.5" width="17" height="15" rx="2.2"/><path d="M3.5 9.4h17"/><path d="M12 9.4v10.1"/>',
  rektio:     '<path d="m9.6 14.4 4.8-4.8"/><path d="m11 7.6 1.8-1.8a3.6 3.6 0 0 1 5.1 5.1L16.1 12.7"/><path d="m13 16.4-1.8 1.8a3.6 3.6 0 0 1-5.1-5.1L7.9 11.3"/>',
  paikka:     '<path d="M12 21s6.4-5.9 6.4-10.4a6.4 6.4 0 1 0-12.8 0C5.6 15.1 12 21 12 21z"/><circle cx="12" cy="10.6" r="2.3"/>',
  vastakohta: '<path d="m7.5 8.5-3 3 3 3"/><path d="m16.5 8.5 3 3-3 3"/><path d="M4.5 11.5h15"/>',
  lause:      '<path d="M20 15.4a2.5 2.5 0 0 1-2.5 2.5H8.4L4.5 21V6.6A2.5 2.5 0 0 1 7 4.1h10.5A2.5 2.5 0 0 1 20 6.6z"/>',
  kortti:     '<rect x="3" y="6.5" width="14" height="11" rx="2"/><path d="M7.5 4.5h11a2 2 0 0 1 2 2v9"/>',
  kyna:       '<path d="M4 20h4l10.5-10.5a2.1 2.1 0 0 0-3-3L5 17v3z"/><path d="m14.5 6.5 3 3"/>',
  ruudukko:   '<rect x="3.5" y="3.5" width="7.5" height="7.5" rx="1.6"/><rect x="13" y="3.5" width="7.5" height="7.5" rx="1.6"/><rect x="3.5" y="13" width="7.5" height="7.5" rx="1.6"/><rect x="13" y="13" width="7.5" height="7.5" rx="1.6"/>',
  /* Matematiikan tehtävälajit: kuvake kertoo mitä tehtävässä kysytään, jotta
     lajit erottuvat listassa ilman että selitettä tarvitsee lukea. */
  risteys:    '<path d="M12 21v-6.2"/><path d="M12 14.8 6.4 9.2V5"/><path d="m12 14.8 5.6-5.6V5"/><path d="m4.4 7.1 2-2.2 2 2.2"/><path d="m15.6 7.1 2-2.2 2 2.2"/>',
  ehto:       '<circle cx="12" cy="12" r="7.4"/><path d="m6.8 17.2 10.4-10.4"/>',
  kirja:      '<path d="M12 7.2S9.8 5 4.4 5v12.4c5.4 0 7.6 2.1 7.6 2.1s2.2-2.1 7.6-2.1V5c-5.4 0-7.6 2.2-7.6 2.2z"/><path d="M12 7.2v12.3"/>',
  oivallus:   '<path d="M9.4 17.6h5.2"/><path d="M10.2 20.4h3.6"/><path d="M12 3.6a5.5 5.5 0 0 0-3.2 10c.5.4.9 1.1.9 1.8h4.6c0-.7.4-1.4.9-1.8A5.5 5.5 0 0 0 12 3.6z"/>',
  portaat:    '<path d="M3.6 19.4h4.6v-4h4.6v-4h4.6v-4h2.4"/>',
  kayra:      '<path d="M4.6 3.8v15.6h15"/><path d="M7 16.5c2.6 0 2.4-7.5 5-7.5s2.4 4.5 5 4.5"/>',
  kurssit:    '<path d="m12 3.4 8.4 4.1-8.4 4.1-8.4-4.1z"/><path d="m3.6 12 8.4 4.1 8.4-4.1"/><path d="m3.6 16.3 8.4 4.1 8.4-4.1"/>',
};

function laatta(vari, sisalto, numero) {
  const solmu = el("div", "laatta" + (numero ? " numero" : ""));
  solmu.style.setProperty("--laatanvari", vari || "var(--luokka-neutraali)");
  if (numero) solmu.textContent = sisalto;
  else lisaa(solmu, ikoni(sisalto, 21));
  return solmu;
}

/* ==========================================================================
   Brick-pikalinkki

   Puhelimen rajoitussovellus avataan tilannesivulta, jotta rajoituksen
   päälle laittaminen ei vaadi poistumista sovelluksesta – juuri se poistumi-
   nen on se hetki, jolloin tulee avattua jotain muuta.

   Osoite on brick://. Sitä ei ole Brickin dokumentaatiossa eikä sen
   tukisivuilla – se todettiin kokeilemalla Kallen puhelimella. Siksi se on
   myös vaihdettavissa: jos sovellus joskus vaihtaa skeemansa, uuden voi
   kirjoittaa yksityiseen oma.json-tiedostoon ilman että koodiin kosketaan:
   { "brick": { "url": "brick://", "nimi": "Brick my phone" } }
   Arvolla "" pilleri jää kokonaan pois.
   ========================================================================== */
const BRICK_OLETUS = "brick://";

function brickPilleri() {
  /* Vain puhelimessa: rajoitussovellus on puhelimessa, ei työpöydällä. */
  if (leveaRuutu.matches) return null;
  const asetus = (typeof omaTieto === "function" && omaTieto("brick")) || {};
  const osoite = asetus.url === undefined ? BRICK_OLETUS : asetus.url;
  if (!osoite) return null;

  const linkki = el("a", "brick-pilleri");
  linkki.href = osoite;
  /* Brickin oma tunnus: neljä kulmaraamia, jotka jättävät sivujen keskelle
     aukon. Piirretty viivoina, jotta se seuraa tekstin väriä. */
  lisaa(linkki, ikoni('<path d="M10 6H8a2 2 0 0 0-2 2v2"/>'
                    + '<path d="M14 6h2a2 2 0 0 1 2 2v2"/>'
                    + '<path d="M18 14v2a2 2 0 0 1-2 2h-2"/>'
                    + '<path d="M10 18H8a2 2 0 0 1-2-2v-2"/>', 15));
  lisaa(linkki, el("span", null, asetus.nimi || "Brick my phone"));
  return linkki;
}

/* ==========================================================================
   Poistomerkinnät

   Synkronoinnin yhdistäminen on unioni: kahden laitteen listat lasketaan
   yhteen, jottei toisella laitteella lisätty asia katoaisi. Unioni ei
   kuitenkaan osaa poistaa – poistettu sana löytyy yhä repon kopiosta ja
   palaa seuraavassa synkronoinnissa.

   Siksi poisto on oma tietonsa: merkintä siitä, että tämä on poistettu ja
   milloin. Yhdistäminen suodattaa merkityt pois molemmilta puolilta.
   ========================================================================== */
function merkitsePoistetuksi(avain) {
  edistyminen.poistetut = edistyminen.poistetut || {};
  edistyminen.poistetut[avain] = Date.now();
  /* Merkinnät eivät kasva rajatta: vanhimmat putoavat pois, kun niitä on
     paljon. Poistettu asia ei palaa, koska se on siihen mennessä jo
     poistunut kaikkien laitteiden kopioista. */
  const avaimet = Object.keys(edistyminen.poistetut);
  if (avaimet.length > 500) {
    const jarjestetty = avaimet
      .sort((a, b) => edistyminen.poistetut[b] - edistyminen.poistetut[a])
      .slice(0, 500);
    const uusi = {};
    for (const k of jarjestetty) uusi[k] = edistyminen.poistetut[k];
    edistyminen.poistetut = uusi;
  }
}

/* Muualla kuin sovelluksessa tehty työ. Oma ämpärinsä, jottei mitattu ja
   arvioitu aika sekoitu: sovelluksen kello tietää tarkalleen, tämä on
   ihmisen kirjaama. Kalenteri näyttää ne erikseen. */
function kirjaaMuuAika(sekunnit, aika) {
  if (!edistyminen || !sekunnit) return;
  edistyminen.aikalokiMuu = edistyminen.aikalokiMuu || {};
  const paiva = paivaAvain(aika || Date.now());
  const uusi = Math.max(0, (edistyminen.aikalokiMuu[paiva] || 0) + sekunnit);
  if (uusi) edistyminen.aikalokiMuu[paiva] = uusi;
  else delete edistyminen.aikalokiMuu[paiva];
}

/* Sanakorin sanan tunnus. Sama kaava kuin yhdistämisessä, jotta merkintä
   osuu samaan riviin. */
const sanakorinAvain = (sana) => `sana|${sana.sana}|${sana.aika}`;

/* Päivän tunnus paikallisessa ajassa. Ei ISO-muotoa, koska se olisi UTC ja
   illalla kymmenen jälkeen tehty työ kirjautuisi seuraavalle päivälle. */
const paivaAvain = (aika) => {
  const p = new Date(aika);
  return `${p.getFullYear()}-${p.getMonth() + 1}-${p.getDate()}`;
};

/* ==========================================================================
   Opiskeluajan päiväkirjanpito

   Kokonaissumma kertoo paljonko on tehty, muttei milloin. Päiväkohtainen
   loki on se, mistä kalenteri rakennetaan, ja se on aineen omassa
   edistymistiedostossa – kalenteri lukee aineet yhteen.
   ========================================================================== */
function kirjaaOpiskeluaika(sekunnit, aika) {
  if (!edistyminen || !sekunnit) return;
  edistyminen.aikaloki = edistyminen.aikaloki || {};
  /* Milloin päiväkohtainen kirjanpito alkoi. Sitä ennen kirjatut yritykset
     eivät ole lokissa, mutta niillä on oma aikaleimansa, joten kalenteri
     osaa sijoittaa ne päivilleen jälkikäteen. Ilman rajaa ne laskettaisiin
     kahdesti: kertaalleen lokista ja kertaalleen yrityksestä. */
  if (!edistyminen.aikalokiAlkoi) edistyminen.aikalokiAlkoi = Date.now();
  const paiva = paivaAvain(aika || Date.now());
  edistyminen.aikaloki[paiva] = Math.max(0,
    (edistyminen.aikaloki[paiva] || 0) + sekunnit);
}

let harjoitusIstunto = null;

/* ==========================================================================
   Harjoitteluun käytetty aika

   Yo-tehtävillä on oma kellonsa, mutta treenisivulla käytetty aika jäi
   kokonaan laskematta, vaikka se on yhtä lailla opiskelua. Tämä kerryttää
   sen samaan summaan.

   Toisin kuin yo-tehtävissä, tässä on tyhjäkäyntiraja. Yo-tehtävää voi
   ratkoa paperilla välilehden ollessa taustalla, joten siellä kello ei saa
   pysähtyä. Harjoittelu tapahtuu kokonaan sovelluksessa: kahden minuutin
   hiljaisuus tarkoittaa, ettei sitä juuri nyt tehdä, ja ilman rajaa auki
   unohtunut välilehti kirjaisi yön opiskeluksi.
   ========================================================================== */
const HARJOITTELUN_TYHJAKAYNTI_MS = 2 * 60 * 1000;
let viimeisinToiminta = Date.now();

for (const tapahtuma of ["pointerdown", "keydown"]) {
  document.addEventListener(tapahtuma, () => { viimeisinToiminta = Date.now(); },
                            { passive: true, capture: true });
}

function harjoittelussa() {
  if (harjoitusIstunto) return true;
  /* Aine voi kertoa omista istunnoistaan. Valintaruutu ei ole istunto:
     siinä selataan, ei harjoitella. */
  return Boolean(aine && aine.ajanotossa && aine.ajanotossa());
}

setInterval(() => {
  if (!edistyminen || !harjoittelussa()) return;
  if (Date.now() - viimeisinToiminta > HARJOITTELUN_TYHJAKAYNTI_MS) return;
  /* Yo-kello mittaa jo omaa tehtäväänsä: samaa sekuntia ei lasketa kahdesti. */
  if (typeof yoAjanotonTunnus === "function" && yoAjanotonTunnus()) return;
  edistyminen.yoAikaSek = (edistyminen.yoAikaSek || 0) + 1;
  kirjaaOpiskeluaika(1);
  if (edistyminen.yoAikaSek % 10 === 0) tallenna();
}, 1000);

function aloitaHarjoitus(maaritys, valmiitTehtavat) {
  edistysArvot.delete("harjoitus");
  const tehtavat = valmiitTehtavat
    ? sekoita(valmiitTehtavat)
    : sekoita(maaritys.tee()).slice(0, ISTUNNON_PITUUS);
  harjoitusIstunto = { maaritys, tehtavat, indeksi: 0, oikein: 0, vaarin: 0, vaarat: [] };
}

function harjoitusNakyma(tehtava, indeksi, kokonais, otsikko, onJatka, onTulos) {
  const lohko = el("div", "pino");

  lisaa(lohko, edistyspalkki("harjoitus", indeksi / kokonais));

  const yla = el("div", "rivi-vali t-nano haalein");
  lisaa(yla, el("span", null, otsikko));
  lisaa(yla, el("span", null, `${indeksi + 1} / ${kokonais}`));
  lisaa(lohko, yla);

  const kortti = el("div", "kortti");
  lisaa(kortti, kysymysLohko(tehtava.kehote, tehtava.kysymys, tehtava.vihje,
    null, tehtava.sana));

  /* Kirjaa tuloksen. Vain jo aloitetun kortin tilastoja päivitetään: harjoitus
     ei aloita sanaa eikä siis vie sitä pois Opi-välilehden uusista sanoista. */
  const kirjaa = (osui, oikeaTeksti, kirjoitettu) => {
    onTulos(osui);
    for (const kortti of (aine.kortitTehtavalle ? aine.kortitTehtavalle(tehtava) : [])) {
      const t = tila(kortti);
      if (!t) continue;
      t.nahty += 1;
      if (!osui) t.virheita += 1;
    }
    if (!osui) {
      kirjaaVirhe({ id: "harjoitus:" + tehtava.sana.id, sana: tehtava.sana, suunta: "harjoitus" },
                  kirjoitettu || "", oikeaTeksti);
      if (!harjoitusIstunto.vaarat.includes(tehtava)) harjoitusIstunto.vaarat.push(tehtava);
    }
    tallenna();
  };

  /* Kumoaa juuri kirjatun väärän vastauksen harjoituksessa. */
  const hyvaksy = () => {
    onTulos(true);
    harjoitusIstunto.vaarin = Math.max(0, harjoitusIstunto.vaarin - 1);
    harjoitusIstunto.vaarat = harjoitusIstunto.vaarat.filter((t) => t !== tehtava);
    for (const kortti of (aine.kortitTehtavalle ? aine.kortitTehtavalle(tehtava) : [])) {
      const t = tila(kortti);
      if (t && t.virheita > 0) t.virheita -= 1;
    }
    const i = edistyminen.virheloki.findIndex((v) => v.kortti === "harjoitus:" + tehtava.sana.id);
    if (i !== -1) edistyminen.virheloki.splice(i, 1);
    tallenna();
  };

  if (tehtava.tyyppi === "napit") {
    lisaa(kortti, vaihtoehtolohko(tehtava.napit, (valittu, palkkiSolmu) => {
      const osui = tehtava.vastaukset.includes(valittu);
      for (const b of palkkiSolmu.children) {
        b.disabled = true;
        if (tehtava.vastaukset.includes(b.textContent)) b.classList.add("oikein");
        else if (b.textContent === valittu) b.classList.add("vaarin");
      }
      const oikeaTeksti = tehtava.vastaukset[0] + " " + tehtava.sana.ruotsi;
      kirjaa(osui, oikeaTeksti, valittu);
      lisaa(kortti, palautelohko(osui ? "oikein" : "vaarin", oikeaTeksti, null, null,
                                 aineenLisatieto(tehtava)));
      const jatka = nappi(aineTeksti("jatka", "Jatka"), "ensisijainen leve", onJatka);
      lisaa(kortti, jatka);
      jatka.focus();
    }));
  } else if (tehtava.tyyppi === "kentat") {
    const muoto = vastauslomake({
      kentat: tehtava.kentat,
      onTarkista: (arvot) => {
        const kaikkiOikein = tehtava.kentat.every((maar, i) =>
          maar.vastaukset.some((v) => normalisoi(v) === normalisoi(arvot[i] || "")));
        const oikeaTeksti = tehtava.kentat.map((k) => k.vastaukset[0]).join(", ");
        kirjaa(kaikkiOikein, oikeaTeksti, arvot.filter(Boolean).join(", "));
        return {
          tulos: kaikkiOikein ? "oikein" : "vaarin", oikea: oikeaTeksti,
          kirjoitettu: arvot.filter(Boolean).join(", "), lisatieto: null,
          taivutus: aineenLisatieto(tehtava),
          onHyvaksy: kaikkiOikein ? null : hyvaksy,
        };
      },
      onJatka,
    });
    lisaa(kortti, muoto);
    queueMicrotask(() => muoto._kentat[0]?.focus());
  } else {
    const muoto = vastauslomake({
      paikanpitaja: tehtava.paikanpitaja || aineTeksti("vastaus", "vastaus"),
      onTarkista: ([arvo]) => {
        const osui = tehtava.vastaukset.some((v) => normalisoi(v) === normalisoi(arvo));
        const tarkkeet = !osui && tehtava.vastaukset.some(
          (v) => riisuTarkkeet(normalisoi(v)) === riisuTarkkeet(normalisoi(arvo)));
        const oikeaTeksti = tehtava.vastaukset.join(" / ");
        kirjaa(osui, oikeaTeksti, arvo);
        /* Kun hyväksyttyjä on useampi, ne näytetään myös oikean vastauksen
           jälkeen: muuten toinen vaihtoehto jää näkemättä juuri siltä, joka
           osasi ensimmäisen. */
        const muut = tehtava.vastaukset.filter((v) => normalisoi(v) !== normalisoi(arvo));
        const myosKay = osui && muut.length
          ? `${aineTeksti("myosKay", "Myös")} ${muut.join(" / ")}`
          : null;
        return {
          tulos: osui ? "oikein" : (tarkkeet ? "melkein" : "vaarin"),
          oikea: oikeaTeksti, kirjoitettu: arvo,
          lisatieto: tarkkeet
            ? aineTeksti("tarkkeetVirhe", "Kirjainmerkki ratkaisee: kokeessa tämä on virhe.")
            : myosKay,
          taivutus: aineenLisatieto(tehtava),
          onHyvaksy: osui ? null : hyvaksy,
        };
      },
      onJatka,
    });
    lisaa(kortti, muoto);
    queueMicrotask(() => muoto._kentat[0].focus());
  }

  lisaa(lohko, kortti);
  const linkki = tehtava.sana && aine.teoriaLinkki ? aine.teoriaLinkki(tehtava.sana) : null;
  if (linkki) lisaa(lohko, linkki);
  return lohko;
}

/* ==========================================================================
   12. Teoria – koko sanasto luettavana, haettavana ja harjoiteltavana
   ========================================================================== */
let teoriaHaku = "";
/* Onko työpöydän haku avattuna. Puhelimessa kenttä on aina auki, koska
   siellä palkissa ei ole välilehtiä sen tiellä. */
let hakuAuki = false;
const teoriaAuki = new Set();   // sisällysluettelossa avatut luvut
let teoriaKohdistus = null;
/* Luvun tunnusväri on sen aiheen väri, ei sisällön enemmistön – luvun 6 sanat
   ovat sanaluokaltaan kaikkea, mutta luku on prepositioita. */
// Järjestys ratkaisee: "adverbit" sisältää merkkijonon "verbi", joten
// tarkemmat osumat on testattava ennen väljempiä.
const LUKUVARIT = [
  [/adjektiivi/i, "var(--luokka-adjektiivi)"],
  [/substantiivi/i, "var(--luokka-substantiivi)"],
  [/prepositio/i, "var(--luokka-prepositio)"],
  [/ilmauk|sanont/i, "var(--luokka-ilmaus)"],
  [/sidosteisuus|pikkusan/i, "var(--luokka-adverbi)"],
  [/adverbi/i, "var(--luokka-adverbi)"],
  [/verbi/i, "var(--luokka-verbi)"],
];
function lukuVari(otsikko) {
  for (const [kuvio, vari] of LUKUVARIT) if (kuvio.test(otsikko)) return vari;
  return null;
}
function varineliö(vari, luokka = "luvunvari") {
  const merkki = el("i", luokka);
  merkki.style.setProperty("--luokkavari", vari || "var(--luokka-neutraali)");
  return merkki;
}

function korostaOsumat(teksti, haku) {
  if (!haku) return document.createTextNode(teksti);
  const pala = document.createDocumentFragment();
  const matala = teksti.toLowerCase();
  const kohde = haku.toLowerCase();
  let alku = 0;
  for (;;) {
    const osuma = matala.indexOf(kohde, alku);
    if (osuma === -1) break;
    if (osuma > alku) pala.appendChild(document.createTextNode(teksti.slice(alku, osuma)));
    pala.appendChild(el("mark", null, teksti.slice(osuma, osuma + kohde.length)));
    alku = osuma + kohde.length;
  }
  pala.appendChild(document.createTextNode(teksti.slice(alku)));
  return pala;
}

/* Ristiviittausten kartta: "5.4" → ankkurin id ja otsikko. Rakennetaan
   sanastosta, jotta viittaus muuttuu linkiksi vain kun kohde on olemassa –
   näin luvut voi numeroida uudestaan ilman että linkit osoittavat tyhjään. */
let lukuAnkkurit = new Map();
function paivitaLukuAnkkurit() {
  lukuAnkkurit = new Map();
  const rakenne = aine.rakenne ? aine.rakenne() : null;
  if (!rakenne) return;
  const merkitse = (otsikko) => {
    const numero = otsikko.split(" ")[0];
    if (/^\d+(\.\d+)?$/.test(numero)) {
      lukuAnkkurit.set(numero, { id: lukuTunniste(otsikko), otsikko });
    }
  };
  for (const luku of rakenne.luvut) {
    merkitse(luku.otsikko);
    for (const alaluku of luku.alaluvut) if (alaluku.otsikko) merkitse(alaluku.otsikko);
  }
}

function vieriKohtaan(id) {
  const vieri = () => {
    const solmu = document.getElementById(id);
    if (!solmu) return;
    // Teoria on kymmeniätuhansia pikseleitä pitkä. Pehmeä vieritys on
    // lyhyellä matkalla mukava mutta pitkällä pelkkää odottamista, joten
    // kauas hypätään suoraan.
    const matka = Math.abs(solmu.getBoundingClientRect().top);
    const pehmea = !kevytLiike.matches && matka < innerHeight * 2;
    solmu.scrollIntoView({ behavior: pehmea ? "smooth" : "auto", block: "start" });
    korostaHetkeksi(solmu);
  };
  // Haun aikana kohde ei ole piirrettynä – tyhjennetään haku ensin.
  if (teoriaHaku) {
    teoriaHaku = "";
    piirraYlapalkki();
    piirraSisalto();
    requestAnimationFrame(vieri);
  } else {
    vieri();
  }
}

function lukuTunniste(otsikko) {
  return "luku-" + otsikko.split(" ")[0].replace(/[.]/g, "-");
}

/* ==========================================================================
   13. Levy – materiaali saapuu, ja sen voi vetää pois
   ========================================================================== */
/* Kolmas parametri kertoo sulkeutumisesta: levyn voi sulkea myös rastista,
   taustaa painamalla, vetämällä tai Escapella, eikä kutsuja muuten tietäisi
   siitä mitään. */
function avaaLevy(otsikko, taytaSisalto, onSuljettu) {
  const juuri = $("#levyt");
  const himmennys = el("div", "himmennys");
  const levy = el("div", "levy");
  levy.setAttribute("role", "dialog");
  levy.setAttribute("aria-modal", "true");
  levy.setAttribute("aria-label", otsikko);

  const sisus = el("div", "levy-sisus pino");
  lisaa(sisus, el("div", "kahva"));
  const ylarivi = el("div", "rivi-vali");
  lisaa(ylarivi, el("h2", "t-otsikko", otsikko));
  const sulje = el("button", "kuvakenappi");
  sulje.type = "button";
  sulje.setAttribute("aria-label", "Sulje");
  lisaa(sulje, ikoni('<path d="M18 6 6 18M6 6l12 12"/>', 20));
  lisaa(ylarivi, sulje);
  lisaa(sisus, ylarivi);
  taytaSisalto(sisus, () => sulkeminen());
  lisaa(levy, sisus);
  lisaa(juuri, himmennys, levy);

  const korkeus = () => levy.offsetHeight || 1;
  const asetaSijainti = (osuus) => {
    levy.style.transform = `translate3d(0, ${osuus * 100}%, 0)`;
    himmennys.style.opacity = String(Math.max(0, 1 - osuus));
  };

  // Vaimennus 1.0: paneeli ei pomppaa auetessaan, koska mikään ele ei tuonut
  // siihen liike-energiaa. Vetämällä suljettaessa nopeus välitetään jouselle.
  const jousi = new Jousi(1, { vaimennus: 1, vaste: 0.36, onPaivitys: asetaSijainti });
  requestAnimationFrame(() => jousi.kohti(0));

  let suljettu = false;
  function sulkeminen(nopeus = 0) {
    if (suljettu) return;
    suljettu = true;
    if (onSuljettu) onSuljettu();
    document.removeEventListener("keydown", nappain);
    jousi.onValmis = () => { himmennys.remove(); levy.remove(); };
    jousi.kohti(1, nopeus);
    if (kevytLiike.matches) { himmennys.remove(); levy.remove(); }
  }
  function nappain(tapahtuma) { if (tapahtuma.key === "Escape") sulkeminen(); }
  document.addEventListener("keydown", nappain);
  himmennys.addEventListener("click", () => sulkeminen());
  sulje.addEventListener("click", () => sulkeminen());

  /* Vetäminen: 1:1 sormen kanssa, kumilenkki ylärajalla, heitto projisoidaan. */
  let veto = null;
  levy.addEventListener("pointerdown", (tapahtuma) => {
    if (tapahtuma.target.closest("button, input, select, textarea, a")) return;
    if (levy.scrollTop > 0) return;
    levy.setPointerCapture(tapahtuma.pointerId);
    jousi.pysayta();
    veto = { alkuY: tapahtuma.clientY, alkuOsuus: jousi.arvo, historia: [] };
  });
  levy.addEventListener("pointermove", (tapahtuma) => {
    if (!veto) return;
    const siirto = tapahtuma.clientY - veto.alkuY;
    let osuus = veto.alkuOsuus + siirto / korkeus();
    if (osuus < 0) osuus = -kumilenkki(-osuus * korkeus(), korkeus()) / korkeus();
    jousi.arvo = osuus;
    asetaSijainti(osuus);
    veto.historia.push({ y: tapahtuma.clientY, t: performance.now() });
    if (veto.historia.length > 5) veto.historia.shift();
  });
  const lopeta = (tapahtuma) => {
    if (!veto) return;
    const historia = veto.historia;
    veto = null;
    let nopeus = 0;
    if (historia.length >= 2) {
      const eka = historia[0];
      const vika = historia[historia.length - 1];
      const dt = (vika.t - eka.t) / 1000;
      if (dt > 0) nopeus = (vika.y - eka.y) / dt;   // px/s
    }
    // Projisoidaan lepopiste vauhdista, ei nykyisestä sijainnista.
    const projektio = jousi.arvo + projisoi(nopeus) / korkeus();
    if (projektio > 0.4) sulkeminen(nopeus / korkeus());
    else jousi.kohti(0, nopeus / korkeus());
  };
  levy.addEventListener("pointerup", lopeta);
  levy.addEventListener("pointercancel", lopeta);

  queueMicrotask(() => levy.querySelector("button, input, select")?.focus());
  return sulkeminen;
}

function kumilenkki(ylitys, mitta, vakio = 0.55) {
  return (ylitys * mitta * vakio) / (mitta + vakio * Math.abs(ylitys));
}
function projisoi(nopeus, hidastuvuus = 0.998) {
  return (nopeus / 1000) * hidastuvuus / (1 - hidastuvuus);
}

function vieEdistyminen() {
  const sisalto = JSON.stringify(edistyminen, null, 1);
  const paiva = new Date().toISOString().slice(0, 10);
  const nimi = `${aine.id}-edistyminen-${paiva}.json`;
  try {
    const linkki = el("a");
    linkki.href = URL.createObjectURL(new Blob([sisalto], { type: "application/json" }));
    linkki.download = nimi;
    document.body.appendChild(linkki);
    linkki.click();
    setTimeout(() => { URL.revokeObjectURL(linkki.href); linkki.remove(); }, 1000);
    ilmoita("Edistyminen viety tiedostoon " + nimi);
    return true;
  } catch (virhe) {
    return false;
  }
}

function tuoEdistyminen(teksti) {
  const data = JSON.parse(teksti);
  if (!data || data.versio !== 1 || typeof data.kortit !== "object") {
    throw new Error("Tiedosto ei ole tämän sovelluksen edistymistiedosto.");
  }
  edistyminen = Object.assign(oletusEdistyminen(), data);
  edistyminen.asetukset = Object.assign(oletusEdistyminen().asetukset, data.asetukset || {});
  harjoitusIstunto = null;
  if (aine.nollaaIstunnot) aine.nollaaIstunnot();
  tallenna();
}

function kytkinrivi(otsikko, selite, arvo, onMuutos) {
  const kuori = el("label", "kytkinrivi");
  const teksti = el("div", "kasvaa");
  lisaa(teksti, el("div", null, otsikko));
  if (selite) lisaa(teksti, el("div", "t-pieni haalea", selite));
  const kytkin = el("input");
  kytkin.type = "checkbox";
  kytkin.checked = Boolean(arvo);
  kytkin.addEventListener("change", () => onMuutos(kytkin.checked));
  lisaa(kuori, teksti, kytkin);
  return kuori;
}

/* ==========================================================================
   14b. Varmuuskopiot
   ========================================================================== */
function tekstilaatikko(arvo, vainLuku, rivit = 5) {
  const laatikko = el("textarea", "kentta laatikko");
  laatikko.rows = rivit;
  laatikko.spellcheck = false;
  laatikko.autocapitalize = "off";
  if (arvo != null) laatikko.value = arvo;
  if (vainLuku) laatikko.readOnly = true;
  return laatikko;
}

/* Vaakarivi valintoja. Jokainen siru on nappi, jolla on nimi ja määrä;
   valittu on täytetty. Pudotusvalikko piilottaisi sekä vaihtoehdot että
   niiden koon valikon taakse. */
function sirurivi(vaihtoehdot, valittuArvo, onValinta) {
  const rivi = el("div", "sirut");
  rivi.setAttribute("role", "group");
  for (const v of vaihtoehdot) {
    const siru = el("button", "siru");
    siru.type = "button";
    lisaa(siru, el("span", null, v.nimi));
    if (v.maara != null) lisaa(siru, el("span", "luku", String(v.maara)));
    siru.setAttribute("aria-pressed", String(v.arvo === valittuArvo));
    siru.addEventListener("click", () => onValinta(v.arvo));
    lisaa(rivi, siru);
  }
  return rivi;
}

function osio(otsikko, selite) {
  const lohko = el("div", "pino-tiivis osio");
  lisaa(lohko, el("p", "t-nano haalein", otsikko));
  if (selite) lisaa(lohko, el("p", "t-pieni haalea", selite));
  return lohko;
}

async function kopioiLeikepoydalle(teksti, palaute) {
  try {
    await navigator.clipboard.writeText(teksti);
    palaute("Kopioitu leikepöydälle.");
  } catch (virhe) {
    palaute("Selain ei antanut kopioida – valitse teksti ja kopioi käsin.");
  }
}

function naytaTeksti(otsikko, teksti) {
  avaaLevy(otsikko, (sisus) => {
    const kentta = el("textarea", "kentta");
    kentta.rows = 10;
    kentta.value = teksti;
    kentta.readOnly = true;
    lisaa(sisus, el("p", "t-pieni haalea", "Kopioi tämä talteen."), kentta);
    queueMicrotask(() => { kentta.focus(); kentta.select(); });
  });
}
/* Näkyy asetusvalikon alimmalla rivillä, jotta tietää mikä versio on käytössä.
   1.5 = sanasto ennen yo-listaa, 1.6 = ylioppilaskokeiden 2020–2026 sanasto,
   1.7 = jako moottoriin ja ainemoduuleihin, 2.0 = matematiikka ruotsin rinnalle.
   Päänumero vaihtui, koska sovellus ei ole enää yhden aineen sovellus. */
const VERSIO = "3.0";

/* Sovellus avautuu aina Teoriaan: sanakirja on se, mitä kesken lukemisen
   halutaan auki, eikä edellinen välilehti ole seuraavalla kerralla oikea. */
let valilehti = "teoria";
const sijainnit = {};

/* Asetukset on alapalkin viimeinen välilehti, ei päälle liukuva sivu. Niin
   siihen pätee sama paluu ja sama vieritysmuisti kuin muihinkin, eikä
   yläpalkkiin tarvita omaa nuolta pois asetuksista. */
/* Aineen kieli. Englantia opiskellaan englanniksi, kuten laudissa: kun
   koko tehtävä on englantia, suomenkielinen painike sen vieressä rikkoo
   kielen. Moottorin jaetut tekstit kysytään tämän läpi, jotta ne kääntyvät
   aineen mukana; aineen omat tiedostot kirjoittavat omalla kielellään
   suoraan eivätkä tarvitse tätä. */
function aineTeksti(avain, oletus) {
  return (aine && aine.tekstit && aine.tekstit[avain]) || oletus;
}

const ASETUSLEHTI = {
  id: "asetukset", get nimi() { return aineTeksti("asetukset", "Asetukset"); },
  piirra: asetustenSivu,
  kuvake: '<circle cx="12" cy="12" r="3.3"/>'
        + '<path d="M19.2 14.6a1.5 1.5 0 0 0 .3 1.65l.06.06a1.8 1.8 0 1 1-2.55 2.55l-.06-.06a1.5 1.5 0 0 0-1.65-.3 1.5 1.5 0 0 0-.9 1.37V20a1.8 1.8 0 0 1-3.6 0v-.1a1.5 1.5 0 0 0-.98-1.37 1.5 1.5 0 0 0-1.65.3l-.06.06a1.8 1.8 0 1 1-2.55-2.55l.06-.06a1.5 1.5 0 0 0 .3-1.65 1.5 1.5 0 0 0-1.37-.9H4a1.8 1.8 0 0 1 0-3.6h.1a1.5 1.5 0 0 0 1.37-.98 1.5 1.5 0 0 0-.3-1.65l-.06-.06a1.8 1.8 0 1 1 2.55-2.55l.06.06a1.5 1.5 0 0 0 1.65.3h.07a1.5 1.5 0 0 0 .9-1.37V4a1.8 1.8 0 0 1 3.6 0v.1a1.5 1.5 0 0 0 .9 1.37 1.5 1.5 0 0 0 1.65-.3l.06-.06a1.8 1.8 0 1 1 2.55 2.55l-.06.06a1.5 1.5 0 0 0-.3 1.65v.07a1.5 1.5 0 0 0 1.37.9H20a1.8 1.8 0 0 1 0 3.6h-.1a1.5 1.5 0 0 0-1.37.9z"/>',
};

/* Etusivulla ei ole ainetta eikä siten välilehtiä. Ilman tätä ruudun koon
   muutos etusivulla kaatuu, koska kokomuutoksen käsittelijä kysyy
   nykyistä lehteä. */
/* Opiskeluhistoria on sama sivu kaikissa aineissa, joten se on moottorin
   lehti eikä aineen. Piilossa palkista: sinne mennään tilannesivun
   aikakortista, ei välilehdeltä. */
const KALENTERILEHTI = {
  id: "kalenteri", piilossa: true,
  get nimi() { return aineTeksti("opiskeluhistoria", "Opiskeluhistoria"); },
  piirra: () => kalenteriSivu(), levea: true, omaOtsikko: true,
  kuvake: '<rect x="3.5" y="5" width="17" height="15.5" rx="2.2"/>'
        + '<path d="M3.5 9.5h17M8 3.5v3M16 3.5v3"/>',
};

function kaikkiValilehdet() {
  return aine ? aine.valilehdet.concat([KALENTERILEHTI, ASETUSLEHTI]) : [];
}

/* Välilehtipalkin paikka riippuu ruudun leveydestä: tietokoneen selaimessa
   se kuuluu yläpalkkiin otsikon viereen, puhelimessa peukalon ulottuville
   alas. Sama nav-elementti siirretään, jottei samoja painikkeita ole
   kahdesti DOM:ssa – ruudunlukija lukisi ne molemmat. */
const leveaRuutu = window.matchMedia("(min-width: 60rem)");

/* Sovelluksesta on kaksi kokoa. Puhelimessa näkyvät ne osat, joita
   puhelimella oikeasti tekee: kertaus ja teoria. Yo-tehtävät ja koesimulaatio
   vaativat näppäimistön, kaavaeditorin ja kaksi saraketta, joten ne ovat vain
   työpöydällä – puolivillainen kosketusversio niistä olisi huonompi kuin ei
   mitään. */
const sovelluksenNimi = () => (leveaRuutu.matches ? "Abiappi Desktop" : "Abiappi Mobile");

/* Välilehti voi olla piilossa joko aina tai vain toisessa koossa. */
function lehtiPiilossa(lehti) {
  return typeof lehti.piilossa === "function" ? lehti.piilossa() : Boolean(lehti.piilossa);
}

function sijoitaValilehdet() {
  const palkki = $("#alapalkki");
  const ylha = leveaRuutu.matches;
  const kohde = ylha ? document.querySelector(".ylapalkki") : document.body;
  const paikka = ylha ? document.getElementById("palkin-lisa") : null;
  if (palkki.parentElement !== kohde) kohde.insertBefore(palkki, paikka);
  else if (ylha && palkki.nextElementSibling !== paikka) kohde.insertBefore(palkki, paikka);
  document.body.dataset.palkki = ylha ? "ylha" : "alha";
}
/* Ikkunan koko voi muuttua kesken käytön, jolloin auki oleva välilehti voi
   kadota palkista. Silloin palataan oletukseen sen sijaan, että jäätäisiin
   sivulle, jota ei enää pääse vaihtamaan. */
leveaRuutu.addEventListener("change", () => {
  /* Etusivulla ei ole ainetta eikä välilehtiä, mutta sen otsikko kertoo
     kumpi koko on käytössä – se on piirrettävä uudelleen. */
  if (!aine) { piirraEtusivu(); return; }
  const lehti = nykyinenLehti();
  if (lehti && lehtiPiilossa(lehti) && lehti.id !== "opi") {
    valilehti = aine.oletusValilehti || aine.valilehdet[0].id;
    muistaLehti(aine.id, valilehti);
  }
  /* Palkki piirretään kokonaan uudelleen: välilehtijoukko eroaa kokojen
     välillä, joten pelkkä siirto jättäisi väärät painikkeet paikalleen. */
  piirra();
});

function piirraAlapalkki() {
  sijoitaValilehdet();
  const juuri = $("#alapalkki");
  juuri.textContent = "";
  const palkki = el("div", "valilehdet");
  lisaa(juuri, palkki);
  for (const lehti of kaikkiValilehdet()) {
    /* Piilotettu välilehti pysyy listassa, jotta siihen voi yhä siirtyä
       ohjelmallisesti – se ei vain näy palkissa. */
    if (lehtiPiilossa(lehti)) continue;
    const b = el("button", "valilehti");
    b.type = "button";
    const kuori = el("span");
    kuori.style.position = "relative";
    lisaa(kuori, ikoni(lehti.kuvake, 22));
    const maara = lehti.merkki ? lehti.merkki() : 0;
    if (maara) {
      lisaa(kuori, el("span", "merkki", maara > 99 ? "99+" : String(maara)));
    }
    lisaa(b, kuori, el("span", "teksti", lehti.nimi));
    if (lehti.id === valilehti) b.setAttribute("aria-current", "page");
    b.addEventListener("click", () => vaihdaValilehti(lehti.id));
    lisaa(palkki, b);
  }
}

/* Mihin paluunuoli vie kustakin tilasta. null = ei paluuta. */
function paluuToiminto() {
  /* Kalenterista palataan sinne, mistä tultiin: se ei ole minkään aineen
     oma sivu, joten aine ei osaa vastata tähän. */
  if (valilehti === "kalenteri") {
    return () => {
      if (kalenterinPaiva) { kalenterinPaiva = null; piirra(); return; }
      vaihdaValilehti(kalenterinPaluulehti || aine.oletusValilehti
                      || aine.valilehdet[0].id);
    };
  }
  if (valilehti === "harjoitukset" && harjoitusIstunto) {
    return () => { harjoitusIstunto = null; piirra(); };
  }
  return aine.paluuToiminto ? aine.paluuToiminto() : null;
}

/* Sivun iso otsikko, tai null jos yläpalkin nimi kertoo jotain muuta.
   Istunnon aikana ei otsikkoa: ruutu kuuluu tehtävälle. */
function isonOtsikonTeksti() {
  const lehti = kaikkiValilehdet().find((v) => v.id === valilehti);
  if (!lehti || harjoitusIstunto) return null;
  /* Hakusivulla otsikko on palkissa – paitsi työpöydällä, jossa palkissa on
     sovelluksen tunnus ja sivu tarvitsee oman otsikkonsa. */
  if (lehti.haku && !limesIho()) return null;
  if (aine.istunnossa && aine.istunnossa()) return null;
  if (aine.palkinOtsikko && aine.palkinOtsikko(lehti)) return null;
  return lehti.nimi;
}

/* Päivälaskuri aineen omaan kokeeseen. Jokaisella aineella on eri päivä,
   joten luku lasketaan aineesta eikä sovelluksesta. */
function laskurimerkki(moduuli, luokka = "palkin-laskuri") {
  if (!moduuli.laskuri) return null;
  /* Kirjoitettu koe ei tarvitse laskuria. Merkki on silti paikallaan, jotta
     aineiden rivi pysyy samanmuotoisena – mutta vaimeana, koska siinä ei ole
     enää mitään tehtävää. */
  if (moduuli.laskuri.tehty) {
    const merkki = el("span", luokka, "tehty");
    merkki.dataset.tila = "tehty";
    merkki.title = `${moduuli.laskuri.nimi} – koe kirjoitettu`;
    return merkki;
  }
  const paivia = Math.ceil((moduuli.laskuri.paiva.getTime() - Date.now()) / 86400000);
  const merkki = el("span", luokka, `${paivia} pv`);
  merkki.title = `${moduuli.laskuri.nimi} ${moduuli.laskuri.paiva.toLocaleDateString("fi-FI")}`;
  return merkki;
}

/* Aineen tunnus pikkuruutuna: liput kielille, oma merkki matematiikalle.
   Samat tunnukset kuin etusivulla, jotta aine tunnistetaan samasta kuvasta. */
function ainetunnus(moduuli) {
  const kuori = el("span", "ainetunnus");
  const sisus = moduuli.lippu ? lippulaatta(moduuli.lippu) : tunnuslaatta(moduuli);
  lisaa(kuori, sisus);
  return kuori;
}

/* Ainevalitsin: nykyinen aine ruutuna, ja painalluksesta muut aineet alle
   omine laskureineen. Näin aineen vaihtaminen ei vaadi käyntiä etusivulla. */
function ainevalitsin() {
  const kuori = el("div", "ainevalitsin");
  const nappi = el("button", "ainevalitsin-nappi");
  nappi.type = "button";
  nappi.setAttribute("aria-haspopup", "menu");
  nappi.setAttribute("aria-expanded", "false");
  nappi.setAttribute("aria-label", `Aine: ${aine.nimi}. Vaihda ainetta`);
  nappi.title = `${aine.nimi} – vaihda ainetta`;
  lisaa(nappi, ainetunnus(aine));
  lisaa(nappi, ikoni('<path d="m6 9 6 6 6-6"/>', 14));
  lisaa(kuori, nappi);

  const valikko = el("div", "ainevalikko");
  valikko.setAttribute("role", "menu");
  valikko.hidden = true;
  for (const moduuli of AINEET) {
    if (moduuli.id === aine.id) continue;
    const rivi = el("button", "ainevalikko-rivi");
    rivi.type = "button";
    rivi.setAttribute("role", "menuitem");
    /* Rivi kantaa oman aineensa värin: muuten se perisi auki olevan aineen
       aksentin ja englannin laskuri näkyisi matematiikan limellä. */
    rivi.dataset.aine = moduuli.id;
    lisaa(rivi, ainetunnus(moduuli));
    lisaa(rivi, el("span", "kasvaa", moduuli.nimi));
    const merkki = laskurimerkki(moduuli, "palkin-laskuri pieni");
    if (merkki) lisaa(rivi, merkki);
    rivi.addEventListener("click", () => vaihdaAine(moduuli.id));
    lisaa(valikko, rivi);
  }
  lisaa(kuori, valikko);

  const sulje = () => {
    valikko.hidden = true;
    nappi.setAttribute("aria-expanded", "false");
    document.removeEventListener("click", ulkopuolelta, true);
  };
  const ulkopuolelta = (e) => { if (!kuori.contains(e.target)) sulje(); };
  nappi.addEventListener("click", (e) => {
    e.stopPropagation();
    if (valikko.hidden) {
      valikko.hidden = false;
      nappi.setAttribute("aria-expanded", "true");
      document.addEventListener("click", ulkopuolelta, true);
    } else { sulje(); }
  });
  kuori.addEventListener("keydown", (e) => { if (e.key === "Escape") sulje(); });
  return kuori;
}

/* Sovelluksen tunnus SVG:nä eikä kuvana, jotta sen limenvihreät osat –
   tarkistusmerkki, kynän kärki ja tähti – voivat seurata aineen aksenttia.
   Kuvatiedostoa ei voi värittää CSS:llä. Muste ja valkoinen pysyvät aina
   samoina, koska ne ovat tunnuksen muoto eivätkä korostus. */
function tunnusmerkki(koko) {
  const svg = document.createElementNS("http://www.w3.org/2000/svg", "svg");
  svg.setAttribute("viewBox", "0 0 1024 1024");
  svg.setAttribute("width", koko);
  svg.setAttribute("height", koko);
  svg.setAttribute("aria-hidden", "true");
  svg.innerHTML =
      '<rect width="1024" height="1024" rx="224" fill="#111A2B"/>'
    + '<path d="M452 196 L572 196 L828 828 L700 828 L512 352 L324 828 L196 828 Z" fill="#F5F3EA" stroke="#F5F3EA" stroke-width="40" stroke-linejoin="round"/>'
    + '<circle cx="226" cy="566" r="74" fill="#111A2B"/>'
    + '<polyline points="226,566 402,716 760,388" fill="none" stroke="#111A2B" stroke-width="148" stroke-linejoin="round" stroke-linecap="butt"/>'
    + '<path d="M794 424 L726 351 L871 286 Z" fill="#111A2B" stroke="#111A2B" stroke-width="56" stroke-linejoin="round"/>'
    + '<circle cx="226" cy="566" r="50" fill="currentColor"/>'
    + '<polyline points="226,566 402,716 760,388" fill="none" stroke="currentColor" stroke-width="100" stroke-linejoin="round" stroke-linecap="butt"/>'
    + '<path d="M794 424 L726 351 L871 286 Z" fill="#F5F3EA" stroke="#F5F3EA" stroke-width="16" stroke-linejoin="round"/>'
    + '<path d="M848 328 L828 305 L871 286 Z" fill="currentColor" stroke="currentColor" stroke-width="10" stroke-linejoin="round"/>'
    + '<path d="M925 140 L936 179 L975 190 L936 201 L925 240 L914 201 L875 190 L914 179 Z" fill="currentColor" stroke="currentColor" stroke-width="14" stroke-linejoin="round"/>';
  return svg;
}

function piirraYlapalkki() {
  const paluupaikka = $("#palkin-paluu");
  paluupaikka.textContent = "";
  const paluu = paluuToiminto();
  if (paluu) {
    const b = el("button", "kuvakenappi paluunappi");
    b.type = "button";
    b.setAttribute("aria-label", "Takaisin");
    lisaa(b, ikoni('<path d="m14.5 5.5-6.5 6.5 6.5 6.5"/>', 22));
    b.addEventListener("click", paluu);
    lisaa(paluupaikka, b);
  }

  const nimi = $("#palkin-nimi");
  const lisa = $("#palkin-lisa");
  lisa.textContent = "";

  /* Tunnusmerkki näkyy vain työpöydällä, jossa palkki on sovelluksen oma
     ylärivi. Puhelimessa sama tila tarvitaan sivun otsikolle. */
  const vanhaMerkki = $(".palkin-merkki", nimi);
  if (vanhaMerkki) vanhaMerkki.remove();
  /* Tunnuksen kaksi osaa vievät eri paikkaan. Nimi on reitti aineen
     tilannesivulle, kuvake ainevalintaan – kuten sivustoilla, joissa
     logo vie etusivulle ja nimi kulloisenkin osion alkuun. Aiemmin koko
     tunnus vei ainevalintaan, jolloin tilannesivulle pääsi vain
     välilehdeltä. */
  nimi.onclick = null;
  nimi.onkeydown = null;
  if (limesIho() && AINEET.length > 1) {
    nimi.setAttribute("role", "button");
    nimi.tabIndex = 0;
    nimi.title = aineTeksti("palkinNimiVihje", "Tilannesivulle");
    nimi.classList.add("palkin-brandi");
    const tilanteeseen = () => vaihdaValilehti(aine.oletusValilehti || "koonti");
    nimi.onclick = tilanteeseen;
    nimi.onkeydown = (e) => {
      if (e.key === "Enter" || e.key === " ") { e.preventDefault(); tilanteeseen(); }
    };
  } else {
    nimi.removeAttribute("role");
    nimi.removeAttribute("tabindex");
    nimi.removeAttribute("title");
    nimi.classList.remove("palkin-brandi");
  }
  if (limesIho()) {
    /* Sama tunnus kuin välilehden ikonissa ja kotinäytöllä: sovellus
       tunnistetaan samasta kuvasta kaikkialla. Piirretty kuvake oli oma
       tulkintansa, ja kaksi eri tunnusta on yksi liikaa. */
    const merkki = tunnusmerkki(26);
    merkki.classList.add("palkin-merkki");
    /* Kuvake on oma painikkeensa, joka vie ainevalintaan. Klikkaus ei saa
       kuplia nimeen asti, joka veisi tilannesivulle. */
    if (AINEET.length > 1) {
      merkki.setAttribute("role", "button");
      merkki.tabIndex = 0;
      merkki.title = aineTeksti("palkinMerkkiVihje", "Päävalikkoon");
      merkki.classList.add("palkin-merkki-nappi");
      const valikkoon = (e) => { e.stopPropagation(); avaaEtusivu(); };
      merkki.onclick = valikkoon;
      merkki.onkeydown = (e) => {
        if (e.key === "Enter" || e.key === " ") { e.preventDefault(); valikkoon(e); }
      };
    }
    nimi.insertBefore(merkki, nimi.firstChild);
  }

  const lehti = kaikkiValilehdet().find((v) => v.id === valilehti);

  /* Brick palkin vasempaan laitaan tilannesivulla: valitsin on oikeassa
     laidassa, ja samalla rivillä ne ovat samalla korkeudella eivätkä vie
     tilaa sivun sisällöstä. Palkki on tilannesivulla muuten tyhjä, koska
     sivu piirtää oman otsikkonsa. */
  if (!limesIho() && valilehti === "koonti") {
    const brick = brickPilleri();
    if (brick) {
      /* Slotti on muuten työnnetty palkin oikeaan reunaan (margin-left:
         auto), koska siinä on yleensä sivun otsikko. Pilleriä varten se
         vapautetaan vasempaan laitaan. */
      lisa.style.marginLeft = "0";
      lisa.style.flex = "1";
      lisa.style.display = "flex";
      lisaa(lisa, brick);
    }
  }

  /* Ainevalitsin ja laskuri ovat palkin oikea reuna ja niillä on oma
     paikkansa: haku venyy koko vapaan tilan, joten samassa laatikossa ne
     menisivät päällekkäin.

     Puhelimessa valitsin korvaa entisen kotipainikkeen, joka näkyi vain
     asetuksissa. Etusivulle pääsee asetusten omasta napista, joten mökille
     ei ollut enää käyttöä – ja aineen vaihtaminen on asia, jota haluaa
     tehdä miltä tahansa sivulta, ei vain asetuksista. */
  const palkki = document.querySelector(".ylapalkki");
  $(".palkin-oikea", palkki)?.remove();
  if (AINEET.length > 1 || limesIho()) {
    const oikea = el("div", "palkin-oikea");
    if (AINEET.length > 1) lisaa(oikea, ainevalitsin());
    /* Laskuri on palkissa vain työpöydällä: puhelimessa se on tilannesivun
       otsikkona eikä sitä tarvitse toistaa kaikkialla. */
    if (limesIho()) {
      const merkki = laskurimerkki(aine);
      if (merkki) lisaa(oikea, merkki);
    }
    palkki.appendChild(oikea);
  }

  if (lehti && lehti.haku) {
    /* Työpöydällä tunnus pysyy paikallaan myös hakusivuilla: palkki on
       sovelluksen ylärivi, ei sivun otsikkopalkki. Teksti on asetettava
       tässäkin haarassa, muuten siihen jää edellisen sivun nimi. */
    nimi.hidden = !limesIho();
    if (limesIho()) $(".nimi", nimi).textContent = sovelluksenNimi();

    /* Työpöydällä haku on suljettuna pelkkä luuppi. Englannissa on
       seitsemän välilehteä, eivätkä ne ja hakukenttä mahdu samalle riville
       kapeassa ikkunassa: kenttä valui välilehtien päälle. Avattuna haku
       ottaa rivin ja välilehdet väistyvät, mikä on oikea järjestys –
       hakiessa ei vaihdeta välilehteä. */
    if (limesIho() && !hakuAuki && !teoriaHaku) {
      const avaa = el("button", "kuvakenappi palkin-hakunappi");
      avaa.type = "button";
      avaa.setAttribute("aria-label", lehti.hakuVihje || "Hae");
      avaa.title = lehti.hakuVihje || "Hae";
      lisaa(avaa, ikoni('<circle cx="11" cy="11" r="6.5"/><path d="m20 20-3.6-3.6"/>', 18));
      avaa.addEventListener("click", () => {
        hakuAuki = true;
        piirraYlapalkki();
        $(".hakupalkki input")?.focus();
      });
      lisa.style.flex = "";
      lisaa(lisa, avaa);
      return;
    }

    const haku = el("div", "hakupalkki");
    const luuppi = ikoni('<circle cx="11" cy="11" r="6.5"/><path d="m20 20-3.6-3.6"/>', 17);
    luuppi.classList.add("luuppi");
    const kentta = el("input");
    kentta.type = "search";
    kentta.placeholder = lehti.hakuVihje || "Hae";
    kentta.value = teoriaHaku;
    kentta.setAttribute("aria-label", lehti.hakuVihje || "Hae");
    let ajastin = null;
    kentta.addEventListener("input", () => {
      clearTimeout(ajastin);
      // Lyhyt viive vain siksi, ettei koko sanasto piirry joka näppäimestä.
      ajastin = setTimeout(() => { teoriaHaku = kentta.value; piirraSisalto(); }, 120);
    });
    lisaa(haku, luuppi, kentta);
    if (teoriaHaku) {
      const tyhjenna = el("button", "kuvakenappi tyhjenna");
      tyhjenna.type = "button";
      tyhjenna.setAttribute("aria-label", "Tyhjennä haku");
      lisaa(tyhjenna, ikoni('<path d="M18 6 6 18M6 6l12 12"/>', 16));
      tyhjenna.addEventListener("click", () => { teoriaHaku = ""; piirraYlapalkki(); piirraSisalto(); });
      lisaa(haku, tyhjenna);
    }
    /* Avattu haku saa koko jäljelle jäävän tilan, ja välilehdet kutistuvat
       sivuun. Sulkeminen palauttaa ne. */
    if (limesIho()) {
      const sulje = el("button", "kuvakenappi");
      sulje.type = "button";
      sulje.setAttribute("aria-label", aineTeksti("suljeHaku", "Sulje haku"));
      lisaa(sulje, ikoni('<path d="M18 6 6 18M6 6l12 12"/>', 18));
      sulje.addEventListener("click", () => {
        hakuAuki = false;
        teoriaHaku = "";
        piirraYlapalkki();
        piirraSisalto();
      });
      lisaa(haku, sulje);
      haku.dataset.auki = "1";
    }
    lisa.style.flex = "1";
    lisaa(lisa, haku);
  } else {
    lisa.style.flex = "";
    let teksti = lehti ? lehti.nimi : "";
    if (harjoitusIstunto) teksti = harjoitusIstunto.maaritys.nimi;
    else if (aine.palkinOtsikko) teksti = aine.palkinOtsikko(lehti) || teksti;
    /* Leveä välilehti piirtää oman otsikkonsa sivulle, joten palkissa lukee
       aineen nimi eikä sama sana kahdesti. */
    if (lehti && lehti.levea && teksti === lehti.nimi) teksti = aine.nimi;
    /* Työpöydällä palkki on sovelluksen tunnus, ei sivun otsikko: nimi on
       aina Abiappi, ja mistä ollaan kertoo valittu välilehti. */
    if (limesIho()) teksti = sovelluksenNimi();
    $(".nimi", nimi).textContent = teksti;
    /* Kun sisällön alussa on iso otsikko, palkissa ei toisteta samaa sanaa.
       Työpöydällä palkissa on sovelluksen tunnus, joka ei koskaan katoa. */
    nimi.hidden = !limesIho() && Boolean(isonOtsikonTeksti());
  }
}

/* Leveä välilehti käyttää koko ruudun leveyden ja Limesin ulkoasun. Tieto
   asetetaan ennen palkkien piirtoa, koska myös yläpalkin ilme riippuu siitä. */
function paivitaLeveys() {
  const lehti = nykyinenLehti();
  if (lehti && lehti.levea) {
    document.body.dataset.yolevea = lehti.leveampi && lehti.leveampi() ? "2" : "1";
  } else {
    delete document.body.dataset.yolevea;
  }
}

function nykyinenLehti() {
  return kaikkiValilehdet().find((v) => v.id === valilehti) || aine.valilehdet[0];
}

/* Ylärivi on sama kaikilla aineilla: sovelluksen tunnus, välilehdet ja
   laskuri. Sisältöalueen ulkoasu sen sijaan vaihtelee aineittain. */
const limesIho = () => leveaRuutu.matches;

function piirraSisalto() {
  const lehti = nykyinenLehti();
  const sisalto = lehti.piirra();

  naytto.textContent = "";
  const iso = lehti.omaOtsikko ? null : isonOtsikonTeksti();
  if (iso) naytto.appendChild(el("h2", "sivuotsikko", iso));
  naytto.appendChild(sisalto);

  if (teoriaKohdistus) {
    const kohde = document.getElementById((aine.kohdistusEtuliite || "sana-") + teoriaKohdistus);
    teoriaKohdistus = null;
    if (kohde) {
      kohde.scrollIntoView({ behavior: "auto", block: "center" });
      korostaHetkeksi(kohde);
    }
  }
}

function korostaHetkeksi(solmu) {
  if (kevytLiike.matches) return;
  const jousi = new Jousi(0, {
    vaimennus: 1, vaste: 0.5,
    onPaivitys: (arvo) => {
      const voima = Math.sin(Math.min(arvo, 1) * Math.PI);
      solmu.style.backgroundColor = `color-mix(in srgb, var(--korostus-pehmea) ${voima * 100}%, transparent)`;
    },
    onValmis: () => { solmu.style.backgroundColor = ""; },
  });
  jousi.kohti(1);
}

function piirra() {
  paivitaLeveys();
  piirraYlapalkki();
  piirraAlapalkki();
  piirraSisalto();
}

/* Onko lehti käytettävissä tässä ruutukoossa. Kalenteri on piilossa
   palkista mutta tarkoituksella avattavissa, joten se ei kuulu tähän. */
/* Piilossa tarkoittaa kahta eri asiaa, eikä niitä saa sekoittaa.

   Kiinteästi piilotettu lehti (piilossa: true) on tarkoituksella poissa
   palkista mutta saavutettavissa koodista: Opi aukeaa vain Harjoittele-
   napista ja kalenteri opiskeluajan kortista. Ehdollisesti piilotettu
   (piilossa: funktio) taas ei ole olemassa tällä ruudulla lainkaan.

   Vain jälkimmäiseen saa estää siirtymisen. Kun tämä esti molemmat,
   Harjoittele-nappi lakkasi toimimasta kaikissa aineissa ja kaikilla
   ruutukoilla, koska Opi-lehti on aina kiinteästi piilossa. */
function lehtiKaytettavissa(id) {
  const lehti = kaikkiValilehdet().find((v) => v.id === id);
  if (!lehti) return false;
  return typeof lehti.piilossa !== "function" || !lehti.piilossa();
}

function vaihdaValilehti(uusi) {
  /* Puhelimessa osa sivuista ei ole olemassa, mutta niille vievät linkit
     ovat: tilannesivun Seuraavaksi-kortti ja osataulukon rivit veivät
     työpöytäsivulle, jota alapalkissa ei ole – käyttäjä päätyi näkymään,
     josta ei ollut ulospääsyä. Tällainen siirtymä jätetään tekemättä. */
  if (!lehtiKaytettavissa(uusi)) return;
  if (uusi === valilehti) {
    // Jo valitun välilehden painallus kelaa alkuun – pitkässä teoriassa se on
    // nopein tapa palata sisällysluetteloon.
    sijainnit[valilehti] = 0;
    // Pehmeä kelaus kolmea ruutua pidemmältä matkalta kestäisi sekunteja ja
    // näyttäisi hidastelulta, joten pitkä matka hypätään.
    const pitka = window.scrollY > window.innerHeight * 3;
    window.scrollTo({ top: 0, behavior: (pitka || kevytLiike.matches) ? "auto" : "smooth" });
    return;
  }
  sijainnit[valilehti] = window.scrollY;
  valilehti = uusi;
  muistaLehti(aine && aine.id, uusi);
  // Kun tullaan tietyn sanan kohdalle, näkymä vierittää sinne itse. Tallennetun
  // sijainnin palauttaminen kumoaisi sen, joten se ohitetaan.
  const kohdistetaan = uusi === "teoria" && teoriaKohdistus;
  piirra();
  if (!kohdistetaan) window.scrollTo(0, sijainnit[uusi] || 0);
  naytto.focus({ preventScroll: true });
}
/* ==========================================================================
   Etusivu – sovelluksen ensimmäinen näkymä, kun ainetta ei ole valittu

   Oma näkymänsä eikä valintaikkuna: aineen valinta on iso päätös, jonka
   jälkeen koko sovellus näyttää erilaiselta. Aineistoa ei ladata vielä,
   joten etusivu avautuu heti.
   ========================================================================== */
/* Etusivun tunnuslause. Tyhjänä sitä ei piirretä lainkaan, jolloin lavalla on
   pelkkä tunnus – teksti kirjoitetaan tähän, ei koodiin eri paikkoihin. */
const TUNNUSLAUSE = "";

/* Kielten laatta on lippu eikä viivakuvake: kieli tunnistetaan lipusta
   nopeammin kuin puhekuplasta, ja matematiikka pitää oman merkkinsä. Liput
   piirretään täytettyinä muotoina, joten ne eivät kulje KUVAKKEET-taulussa
   muiden kanssa – se on viivakuvakkeiden taulu. */
const LIPUT = {
  ruotsi: '<rect width="16" height="10" fill="#005293"/>'
        + '<rect y="4" width="16" height="2" fill="#fecc02"/>'
        + '<rect x="5" width="2" height="10" fill="#fecc02"/>',
  /* Union Jack rakentuu neljästä kerroksesta: sininen pohja, valkoinen vino
     risti, punainen vino risti vuorotellen leikattuna, ja päälle pystyristi
     valkoisena ja punaisena. Leikkauspolku tekee vinoristin vuorottelun. */
  uk: '<clipPath id="lippu-uk-leikkaus">'
    + '<path d="M30,15 h30 v15 z v15 h-30 z h-30 v-15 z v-15 h30 z"/></clipPath>'
    + '<rect width="60" height="30" fill="#012169"/>'
    + '<path d="M0,0 60,30 M60,0 0,30" stroke="#fff" stroke-width="6"/>'
    + '<path d="M0,0 60,30 M60,0 0,30" clip-path="url(#lippu-uk-leikkaus)"'
    + ' stroke="#c8102a" stroke-width="4"/>'
    + '<path d="M30,0 v30 M0,15 h60" stroke="#fff" stroke-width="10"/>'
    + '<path d="M30,0 v30 M0,15 h60" stroke="#c8102a" stroke-width="6"/>',
};
const LIPUN_RAJAUS = { ruotsi: "0 0 16 10", uk: "0 0 60 30" };

/* Aineet, joita ei vielä ole. Etusivu näyttää ne harmaina, jotta näkee mitä
   on tulossa – ja jottei puuttuva aine näytä unohdukselta. */
const TULEVAT = [];

/* Etusivun tunnus aineelle, jolla ei ole lippua: täytetty laatta valkoisella
   kuvakkeella. Sävy tulee moduulin tunnusvarista, ei sanaluokkaväristä –
   jälkimmäinen on sävytettäväksi tarkoitettu ja jäisi lippujen alle. */
function tunnuslaatta(moduuli) {
  const solmu = laatta(moduuli.tunnusvari || moduuli.vari || "var(--korostus-kirkas)",
                       moduuli.kuvake || KUVAKKEET.muodot);
  if (moduuli.tunnusvari) solmu.classList.add("tayte");
  solmu.dataset.tunnus = moduuli.id;
  /* Laatta kantaa oman aineensa korostusvärin. Täytetyn laatan kuvake
     käyttää var(--aksentti), joka ilman tätä ratkeaisi avoinna olevaan
     aineeseen – matematiikan π näkyi englannin puolella punaisena. */
  solmu.dataset.aine = moduuli.id;
  return solmu;
}

function lippulaatta(tunnus) {
  /* Luokka on maalippu eikä lippu: .lippu on jo varattu teorian
     merkkipillereille, ja se toisi mukanaan pillerin pyöristyksen. */
  const solmu = el("div", "laatta maalippu");
  const svg = document.createElementNS("http://www.w3.org/2000/svg", "svg");
  svg.setAttribute("viewBox", LIPUN_RAJAUS[tunnus]);
  /* slice täyttää neliön ja rajaa sivuilta: risti pysyy keskellä kummassakin. */
  svg.setAttribute("preserveAspectRatio", "xMidYMid slice");
  svg.setAttribute("aria-hidden", "true");
  svg.innerHTML = LIPUT[tunnus];
  lisaa(solmu, svg);
  return solmu;
}

/* Etusivulla valittu aine. Ei tallennu: etusivu on paikka, jossa valitaan
   mihin mennään, ei tila jota muistetaan. */
let etusivunValinta = null;
/* Etusivun näppäinkuuntelija on dokumentissa, jotta nuolet toimivat heti
   eikä vasta kun jokin kortti on kohdistettu. Vanha irrotetaan ennen uutta,
   ettei uudelleenpiirto kerrytä niitä päällekkäin. */
let etusivunNappaimet = null;

function piirraEtusivu() {
  if (etusivunNappaimet) document.removeEventListener("keydown", etusivunNappaimet);
  document.body.classList.add("etusivulla");
  delete document.body.dataset.aine;
  if (!AINEET.some((a) => a.id === etusivunValinta)) {
    etusivunValinta = (AINEET.find((a) => a.id === tallennettuAine()) || AINEET[0]).id;
  }
  $("#palkin-nimi").hidden = true;
  $("#alapalkki").textContent = "";

  /* Etusivu on sovelluksen kansi, ei sen sivu: sama muste kuin yläpalkissa
     ja tunnuksessa, ja aineet kortteina samassa kielessä kuin kaikki muu.
     Aiempi versio oli sininen aaltotausta, joka oli kaunis mutta puhui eri
     kieltä kuin sovellus sen takana. */
  const juuri = el("div", "etusivu");
  const sisus = el("div", "etusivu-sisus");

  const merkki = tunnusmerkki(72);
  merkki.classList.add("etusivu-merkki");
  lisaa(sisus, merkki);
  lisaa(sisus, el("h1", "tunnus", sovelluksenNimi()));

  /* Kortti kertoo heti, montako päivää aineen kokeeseen on. Se on se tieto,
     jonka perusteella valinta oikeasti tehdään. */
  const kortit = el("div", "ainekortit");
  kortit.setAttribute("role", "radiogroup");
  kortit.setAttribute("aria-label", "Mitä opiskelet");
  const ruudut = [];
  for (const moduuli of AINEET) {
    const kortti = el("button", "ainekortti");
    kortti.type = "button";
    kortti.dataset.aine = moduuli.id;
    lisaa(kortti, moduuli.lippu ? lippulaatta(moduuli.lippu) : tunnuslaatta(moduuli));

    /* Vain nimi: päävalikossa valitaan aine, ei lueta sen kuvausta.
       Laskuri on aineen sisällä, missä sillä on merkitystä. */
    lisaa(kortti, el("span", "kasvaa ainekortti-nimi", moduuli.nimi));
    kortti.setAttribute("role", "radio");
    kortti.addEventListener("click", () => valitseAine(moduuli.id));
    ruudut.push([kortti, moduuli]);
    lisaa(kortit, kortti);
  }

  /* Valinta vaihtaa koko sivun värin ennen kuin aineeseen mennään: valinta
     tuntuu siirtymältä eikä vain napin korostukselta. Siksi tämä päivittää
     vain tilan eikä piirrä sivua uudelleen – uudet elementit eivät
     siirtyisi vaan ilmestyisivät valmiiseen väriin. */
  function valitseAine(id) {
    etusivunValinta = id;
    document.body.dataset.etusivuAine = id;
    for (const [kortti, moduuli] of ruudut) {
      const valittu = moduuli.id === id;
      kortti.setAttribute("aria-checked", String(valittu));
      /* Vaeltava tabindex: sarkain vie radioryhmään ja sieltä eteenpäin,
         ei korttien läpi yksitellen. Näin ryhmä käyttäytyy kuten
         radiopainikkeet muuallakin. */
      kortti.tabIndex = valittu ? 0 : -1;
    }
  }

  /* Nuolilla aineesta toiseen ja Enterillä eteenpäin: valinta on sivun
     ainoa tehtävä, joten sen pitää onnistua näppäimistöltä ilman
     sarkainta. Kierto on ympäripyörivä – kolmen kortin listassa reunaan
     pysähtyminen olisi vain este. */
  function siirraValintaa(askel) {
    const i = AINEET.findIndex((m) => m.id === etusivunValinta);
    const uusi = AINEET[(i + askel + AINEET.length) % AINEET.length];
    valitseAine(uusi.id);
    const kohta = ruudut.find(([, m]) => m.id === uusi.id);
    /* Kohdistus seuraa valintaa, jotta ruudunlukija kertoo vaihdoksesta
       ja Enter osuu samaan korttiin, joka näkyy valittuna. */
    if (kohta) kohta[0].focus({ preventScroll: true });
  }

  etusivunNappaimet = (e) => {
    if (e.defaultPrevented || e.metaKey || e.ctrlKey || e.altKey) return;
    if (e.key === "ArrowDown" || e.key === "ArrowRight") {
      e.preventDefault(); siirraValintaa(1);
    } else if (e.key === "ArrowUp" || e.key === "ArrowLeft") {
      e.preventDefault(); siirraValintaa(-1);
    } else if (e.key === "Enter") {
      /* Seuraava-nappi hoitaa oman Enterinsä itse: ilman tätä aine
         vaihtuisi kahdesti. */
      if (document.activeElement && document.activeElement.closest(".etusivu-nappi")) return;
      e.preventDefault();
      vaihdaAine(etusivunValinta);
    }
  };
  document.addEventListener("keydown", etusivunNappaimet);

  lisaa(sisus, kortit);
  valitseAine(etusivunValinta);
  lisaa(sisus, nappi("Seuraava", "ensisijainen leve etusivu-nappi",
                     () => vaihdaAine(etusivunValinta)));
  lisaa(sisus, el("p", "t-nano versiorivi", `Abiappi versio ${VERSIO}`));
  lisaa(juuri, sisus);

  naytto.textContent = "";
  naytto.appendChild(juuri);
}

/* ==========================================================================
   Asetukset – aineen valinta ja versio ympäröivät aineen omia rivejä
   ========================================================================== */
/* Asetukset on oma sivunsa eikä levy. Aineen vaihto on iso päätös ja
   aineasetuksia on rivikaupalla; levyn korkeus rajasi ne puolikkaaseen
   ruutuun ja vieritys jäi levyn sisään. */
function asetustenSivu() {
  const juuri = el("div", "pino asetussivu");
  /* Aine valitaan etusivulta, ei täältä: valinta on reitin alku, ei asetus.
     Etusivulle pääsee yläkulman kotikuvakkeesta. */
  const teema = el("div", "pino-tiivis");
  lisaa(teema, el("p", "t-nano haalein", aineTeksti("ulkoasu", "Ulkoasu")));
  lisaa(teema, sirurivi(TEEMAT, teemavalinta(), asetaTeema));
  lisaa(juuri, teema);

  /* Toinen parametri oli ennen "sulje asetukset". Asetukset on nyt oma
     välilehtensä eikä sitä suljeta, mutta moduulit kutsuvat sitä ennen
     levyn avaamista, joten se jää paikalleen tyhjänä. */
  if (aine.asetukset) aine.asetukset(juuri, () => {});
  lisaa(juuri, synkkaAsetussivu());
  /* Koesisältö on toistaiseksi vain englannissa. Matematiikan tehtävät
     tulevat sovelluksen mukana, joten siellä tätä ei tarvita. */
  if (aine.id === "englanti") lisaa(juuri, koesisaltoAsetussivu());
  if (AINEET.length > 1) {
    const paluu = osio(aineTeksti("aine", "Aine"));
    lisaa(paluu, nappi(aineTeksti("paavalikkoon", "Palaa päävalikkoon"), "leve", avaaEtusivu));
    lisaa(juuri, paluu);
  }
  lisaa(juuri, el("p", "t-nano haalein versiorivi", `Abiappi versio ${VERSIO}`));
  return juuri;
}

/* ==========================================================================
   Käynnistys
   ========================================================================== */
function kaynnista() {
  kaytaTeema();
  aine = AINEET.find((a) => a.id === tallennettuAine());
  /* Vain yksi aine: etusivulla ei olisi mitään valittavaa. */
  if (!aine && AINEET.length === 1) aine = AINEET[0];
  if (!aine) { piirraEtusivu(); return; }
  valilehti = muistettuLehti(aine);

  /* Latausteksti kertoo mitä ladataan. Sama teksti kaikille aineille olisi
     merkki siitä, ettei kenenkään ole tarvinnut odottaa matematiikan
     aineistoa – se on kuusinkertainen sanastoon nähden. */
  const lataus = document.getElementById("latausteksti");
  if (lataus && aine.latausteksti) lataus.textContent = aine.latausteksti;

  document.body.dataset.aine = aine.id;
  lataaAineisto();
  synkkaKaynnista();
}

function lataaAineisto() {
  fetch(aine.aineisto)
    .then((vastaus) => {
      if (!vastaus.ok) throw new Error("HTTP " + vastaus.status);
      return vastaus.json();
    })
    .then((data) => {
      aine.valmistele(data);
      piirra();
    })
    .catch((virhe) => {
      naytto.textContent = "";
      /* Virheellä on aina ulospääsy: uusi yritys riittää verkkokatkoon, ja
         aiempi edistyminen on tallessa riippumatta siitä onnistuuko lataus. */
      const uudelleen = nappi(aineTeksti("yritaUudelleen", "Yritä uudelleen"), "ensisijainen", () => {
        naytto.textContent = "";
        const odota = el("div", "tyhja");
        lisaa(odota, el("p", "haalea", aine.latausteksti || "Ladataan…"));
        lisaa(naytto, odota);
        lataaAineisto();
      });
      lisaa(naytto, tyhjaNakyma(
        aine.latausvirhe || "Aineistoa ei saatu ladattua",
        "Edistymisesi on tallessa. " + String(virhe)
          + ". Jos avasit sivun suoraan tiedostona, se pitää avata palvelimen kautta.",
        uudelleen, "!"));
    });
}

/* Ainemoduulit ovat ehtineet rekisteröityä, kun tämä laukeaa. */
document.addEventListener("DOMContentLoaded", () => {
  kaynnista();
  /* Poissaolon seuranta vasta käynnistyksen jälkeen: ennen sitä ei ole
     ainetta eikä kelloa, josta poissaolo voisi kertyä. */
  if (typeof aikakirjanpitoKaynnista === "function") aikakirjanpitoKaynnista();
});
