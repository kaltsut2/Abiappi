"use strict";

/* ==========================================================================
   LaTeX → MathML

   Kaavat kirjoitetaan aineistoon LaTeXina – samalla syntaksilla kuin Abitin
   matematiikkaruudussa – ja piirretään MathMLnä, jonka selain osaa itse.
   Ei kirjastoa: tuettuna on se osajoukko, jota lukion pitkä matematiikka
   tarvitsee, ei enempää.

   Tuntematon komento ei kaadu vaan näkyy sellaisenaan punaisena, jotta
   puuttuva tuki huomataan aineistoa kirjoittaessa eikä vasta kokeessa.
   ========================================================================== */

const KREIKKA = {
  alpha: "α", beta: "β", gamma: "γ", delta: "δ", epsilon: "ε", varepsilon: "ε",
  zeta: "ζ", eta: "η", theta: "θ", vartheta: "ϑ", iota: "ι", kappa: "κ",
  lambda: "λ", mu: "μ", nu: "ν", xi: "ξ", rho: "ρ", sigma: "σ", tau: "τ",
  upsilon: "υ", phi: "φ", varphi: "φ", chi: "χ", psi: "ψ", omega: "ω", pi: "π",
  Gamma: "Γ", Delta: "Δ", Theta: "Θ", Lambda: "Λ", Xi: "Ξ", Pi: "Π",
  Sigma: "Σ", Phi: "Φ", Psi: "Ψ", Omega: "Ω",
};

const OPERAATTORIT = {
  cdot: "⋅", times: "×", div: "÷", pm: "±", mp: "∓", ast: "∗",
  leq: "≤", le: "≤", geq: "≥", ge: "≥", neq: "≠", ne: "≠",
  approx: "≈", equiv: "≡", sim: "∼", propto: "∝",
  to: "→", rightarrow: "→", leftarrow: "←", Rightarrow: "⇒",
  Leftrightarrow: "⇔", iff: "⇔", implies: "⇒", mapsto: "↦",
  in: "∈", notin: "∉", ni: "∋", subset: "⊂", subseteq: "⊆",
  supset: "⊃", supseteq: "⊇", cup: "∪", cap: "∩", setminus: "∖",
  emptyset: "∅", varnothing: "∅", infty: "∞", partial: "∂", nabla: "∇",
  angle: "∠", perp: "⊥", parallel: "∥", triangle: "△",
  cdots: "⋯", ldots: "…", dots: "…", vdots: "⋮",
  circ: "∘", degree: "°", forall: "∀", exists: "∃", nexists: "∄",
  land: "∧", wedge: "∧", lor: "∨", vee: "∨", neg: "¬", lnot: "¬",
  therefore: "∴", because: "∵", mid: "∣", colon: ":", prime: "′",
  square: "□", star: "⋆", leadsto: "⇝", measuredangle: "∡",
  vert: "|", lvert: "|", rvert: "|", lfloor: "⌊", rfloor: "⌋",
  lceil: "⌈", rceil: "⌉",
  leqslant: "⩽", geqslant: "⩾", ll: "≪", gg: "≫",
  nmid: "∤", nleq: "≰", ngeq: "≱", nsubset: "⊄", ncong: "≇",
  nparallel: "∦",
};

/* \not kääntää seuraavan merkin. Valmis kieltomerkki on luettavampi kuin
   päälle ladottu vinoviiva, joten ne ovat tässä taulukossa. */
const KIELLOT = { "=": "≠", "<": "≮", ">": "≯", "∈": "∉", "≡": "≢",
                  "∣": "∤", "≤": "≰", "≥": "≱", "⊂": "⊄", "≈": "≉" };

/* Funktionimet ladotaan pystyyn: sin x ei ole s·i·n·x. */
const FUNKTIOT = ["arcsin", "arccos", "arctan", "sinh", "cosh", "tanh",
  "sin", "cos", "tan", "cot", "sec", "csc", "log", "ln", "lg", "exp",
  "max", "min", "det", "dim", "gcd", "deg", "mod"];

const ON_FUNKTIO = new RegExp(`^<mi>(?:${FUNKTIOT.join("|")})</mi>$`);
const FUNKTIOKUORI = '<mrow class="funktio">';
const OHUT_VALI = '<mspace width="0.17em"/>';
/* Sulkeva sulku ja itseisarvoviiva päättävät lausekkeen: niiden jäljessä
   miinus on taas vähennyslasku, vaikka edellä onkin <mo>. */
const SULKEVA = /^<mo[ >][^>]*>[)\]}|‖⟩]<\/mo>$/;
/* Tarkistus on <mo> eikä pelkkä alkuosa "<mo": muuten se osuisi myös
   <mover>-elementtiin, jolloin yläviivallisen vektorin jälkeinen miinus
   luettaisiin etumerkiksi ja menettäisi välinsä. */
const ON_OPERAATTORI = /^<mo[ >]/;
const ETUMERKIT = {
  "<mo>−</mo>": '<mo form="prefix">−</mo>',
  "<mo>+</mo>": '<mo form="prefix">+</mo>',
  "<mo>±</mo>": '<mo form="prefix">±</mo>',
  "<mo>∓</mo>": '<mo form="prefix">∓</mo>',
};

const ISOT = { sum: "∑", prod: "∏", int: "∫", iint: "∬", oint: "∮",
               bigcup: "⋃", bigcap: "⋂", lim: "lim" };

const SULUT = { "(": "(", ")": ")", "[": "[", "]": "]", "|": "|",
                "\\{": "{", "\\}": "}", "\\langle": "⟨", "\\rangle": "⟩",
                "\\lvert": "|", "\\rvert": "|", "\\|": "‖", ".": "" };

/* Määreitä, joille MathML tekee saman päätöksen rakenteesta: latoja ei
   tarvitse kuunnella niitä. \hline kuuluu taulukkoon, jonka viivat tulevat
   tyylistä. */
const INFIKSIT = {
  over:   { viiva: true,  sulut: false },
  atop:   { viiva: false, sulut: false },
  choose: { viiva: false, sulut: true },
};

const OHITETTAVAT = ["displaystyle", "textstyle", "scriptstyle",
                     "scriptscriptstyle", "limits", "nolimits", "hline"];

const VALIT = { ",": "0.17em", ";": "0.28em", ":": "0.22em", " ": "0.25em",
                quad: "1em", qquad: "2em", "!": "-0.17em" };

function suojaa(teksti) {
  return String(teksti).replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;");
}

/* --------------------------------------------------------------------------
   Lukija – pilkkoo LaTeXin paloiksi, joista jäsennin rakentaa puun.
   -------------------------------------------------------------------------- */
class Lukija {
  constructor(teksti) { this.teksti = teksti; this.kohta = 0; }

  get loppu() { return this.kohta >= this.teksti.length; }

  /* Katsoo seuraavan palan kuluttamatta sitä. */
  kurkista() {
    const tila = this.kohta;
    const pala = this.ota();
    this.kohta = tila;
    return pala;
  }

  ota() {
    while (!this.loppu && /\s/.test(this.teksti[this.kohta])) this.kohta++;
    if (this.loppu) return { laji: "loppu" };
    const merkki = this.teksti[this.kohta];

    if (merkki === "\\") {
      const loput = this.teksti.slice(this.kohta + 1);
      const nimi = (loput.match(/^[A-Za-zÄÖäö]+/) || [])[0];
      if (nimi) { this.kohta += 1 + nimi.length; return { laji: "komento", arvo: nimi }; }
      /* Lähdeaineistossa on rivinloppuisia irrallisia kenoviivoja. Ilman tätä
         niistä tulisi komento nimeltä undefined. */
      if (!loput.length) { this.kohta++; return { laji: "loppu" }; }
      // \{ \} \\ \, \; \! ja muut yksimerkkiset
      this.kohta += 2;
      return { laji: "komento", arvo: loput[0], yksimerkkinen: true };
    }
    if (merkki === "{") { this.kohta++; return { laji: "alku" }; }
    if (merkki === "}") { this.kohta++; return { laji: "loppumerkki" }; }
    if (merkki === "^") { this.kohta++; return { laji: "yla" }; }
    if (merkki === "_") { this.kohta++; return { laji: "ala" }; }
    if (merkki === "&") { this.kohta++; return { laji: "sarake" }; }

    const luku = this.teksti.slice(this.kohta).match(/^\d+(?:[.,]\d+)?/);
    if (luku) { this.kohta += luku[0].length; return { laji: "luku", arvo: luku[0] }; }

    if (/[A-Za-zÄÖäö]/.test(merkki)) { this.kohta++; return { laji: "kirjain", arvo: merkki }; }
    this.kohta++;
    return { laji: "merkki", arvo: merkki };
  }
}

/* --------------------------------------------------------------------------
   Jäsennin
   -------------------------------------------------------------------------- */
function kaavaMathML(latex, asetukset) {
  const lohko = Boolean(asetukset && asetukset.lohko);
  let sisus;
  try {
    const lukija = new Lukija(String(latex == null ? "" : latex));
    sisus = kaari(jasennaJono(lukija));
  } catch (virhe) {
    sisus = `<mtext class="kaavavirhe">${suojaa(String(latex))}</mtext>`;
  }
  return `<math xmlns="http://www.w3.org/1998/Math/MathML"`
       + ` display="${lohko ? "block" : "inline"}">${sisus}</math>`;
}

function kaari(osat) {
  return osat.length === 1 ? osat[0] : `<mrow>${osat.join("")}</mrow>`;
}

/* Lukee paloja, kunnes tulee } tai teksti loppuu. */
function jasennaJono(lukija, lopettajat) {
  const osat = [];
  for (;;) {
    const pala = lukija.kurkista();
    if (pala.laji === "loppu") break;
    if (pala.laji === "loppumerkki") { lukija.ota(); break; }
    if (lopettajat && pala.laji === "komento" && lopettajat.includes(pala.arvo)) break;
    if (pala.laji === "sarake" || (pala.laji === "komento" && pala.arvo === "\\")) break;
    /* TeXin infix-muodot: {a \over b}, {n \choose k}, {a \atop b}. Ne eivät
       ota argumentteja vaan jakavat ympäröivän ryhmän kahtia, joten ne on
       käsiteltävä täällä – komentokohtaisesti osia ei näkisi. */
    if (pala.laji === "komento" && INFIKSIT[pala.arvo]) {
      lukija.ota();
      const muoto = INFIKSIT[pala.arvo];
      const ylin = kaari(osat.splice(0, osat.length));
      const alin = kaari(jasennaJono(lukija, lopettajat));
      const jako = `<mfrac${muoto.viiva ? "" : ' linethickness="0"'}>${ylin}${alin}</mfrac>`;
      return [muoto.sulut
        ? `<mrow><mo>(</mo>${jako}<mo>)</mo></mrow>`
        : jako];
    }
    let osa = jasennaKorotettu(lukija);
    const edella = osat.length ? osat[osat.length - 1] : null;
    /* Lausekkeen alussa tai operaattorin jäljessä miinus on etumerkki eikä
       vähennyslasku. Ilman tätä selain väljentää sen molemmin puolin ja
       lopputulos on "n ≠ − 1". */
    if (ETUMERKIT[osa] && (!edella || (ON_OPERAATTORI.test(edella) && !SULKEVA.test(edella)))) {
      osa = ETUMERKIT[osa];
    } else if (osa.startsWith(FUNKTIOKUORI) && edella && !ON_OPERAATTORI.test(edella)) {
      /* Funktionimen edestä väli tulee vasta tässä, koska vasta tässä tiedetään
         mitä sen edellä on: x \ln a on "x ln a", mutta = \ln a ei ole
         "=  ln a" – operaattori väljentää jo itse. */
      osat.push(OHUT_VALI);
    }
    osat.push(osa);
  }
  return osat.length ? osat : ["<mrow></mrow>"];
}

/* Atomi ja sen mahdolliset ylä- ja alaindeksit. */
function jasennaKorotettu(lukija) {
  const pohja = jasennaAtomi(lukija);
  let ala = null, yla = null;
  for (;;) {
    const pala = lukija.kurkista();
    if (pala.laji === "ala" && ala === null) { lukija.ota(); ala = jasennaAtomi(lukija); }
    else if (pala.laji === "yla" && yla === null) { lukija.ota(); yla = jasennaAtomi(lukija); }
    else break;
  }
  let tulos = pohja;
  if (ala !== null && yla !== null) tulos = `<msubsup>${pohja}${ala}${yla}</msubsup>`;
  else if (ala !== null) tulos = `<msub>${pohja}${ala}</msub>`;
  else if (yla !== null) tulos = `<msup>${pohja}${yla}</msup>`;
  /* Funktionimen ja argumentin väliin kuuluu ohut väli: sin x, ei sinx. Väli
     tulee vasta indeksien jälkeen, jotta sin^2 x pysyy kasassa, ja mrow pitää
     parin yhtenä atomina, jottei se hajota murtoviivan osoittajaa. Luokasta
     jäsennin tunnistaa funktion myöhemmin, kun se laskee välit sen eteen. */
  if (ON_FUNKTIO.test(pohja)) tulos = `${FUNKTIOKUORI}${tulos}${OHUT_VALI}</mrow>`;
  return tulos;
}

/* Yksi ryhmä {...} tai yksi atomi – jäljempänä indeksien sisällöksi. */
function jasennaRyhma(lukija) {
  const pala = lukija.kurkista();
  if (pala.laji === "alku") { lukija.ota(); return kaari(jasennaJono(lukija)); }
  return jasennaAtomi(lukija);
}

/* Raaka teksti aaltosulkeiden sisältä – \text ja \begin tarvitsevat sen. */
function otaRaakaRyhma(lukija) {
  while (!lukija.loppu && /\s/.test(lukija.teksti[lukija.kohta])) lukija.kohta++;
  if (lukija.teksti[lukija.kohta] !== "{") return "";
  let syvyys = 0, alku = ++lukija.kohta;
  while (!lukija.loppu) {
    const merkki = lukija.teksti[lukija.kohta];
    if (merkki === "\\") { lukija.kohta += 2; continue; }
    if (merkki === "{") syvyys++;
    if (merkki === "}") { if (!syvyys) break; syvyys--; }
    lukija.kohta++;
  }
  const sisus = lukija.teksti.slice(alku, lukija.kohta);
  lukija.kohta++;
  return sisus;
}

function jasennaAtomi(lukija) {
  const pala = lukija.ota();
  switch (pala.laji) {
    case "loppu": return "<mrow></mrow>";
    case "alku": return ryhmaAtomi(kaari(jasennaJono(lukija)));
    case "luku": return `<mn>${pala.arvo.replace(".", ",")}</mn>`;
    case "kirjain": return `<mi>${pala.arvo}</mi>`;
    case "merkki": return merkkiAtomi(pala.arvo);
    case "komento": return komentoAtomi(lukija, pala.arvo);
    default: return "<mrow></mrow>";
  }
}

/* Itseisarvoviiva on sulku eikä operaattori. Ilman tätä selain lukee sen
   MathMLn operaattoritaulusta "tai"-merkkinä ja väljentää molemmilta puolilta,
   jolloin |x| latoutuu muotoon | x |. */
function viiva(merkki) {
  return `<mo fence="true" stretchy="false" lspace="0em" rspace="0em">${merkki}</mo>`;
}

/* Aaltosulkeet tekevät merkistä tavallisen: LaTeXissa desimaalipilkku
   kirjoitetaan 0{,}5, jottei pilkku saisi luettelopilkun väljyyttä. */
function ryhmaAtomi(sisus) {
  const yksin = sisus.match(/^<mo>([^<]*)<\/mo>$/);
  return yksin ? `<mo lspace="0em" rspace="0em">${yksin[1]}</mo>` : sisus;
}

function merkkiAtomi(merkki) {
  if (merkki === "|") return viiva("|");
  if (merkki === "-") return "<mo>−</mo>";
  if (merkki === "*") return "<mo>⋅</mo>";
  if (merkki === "'") return "<mo>′</mo>";
  if (merkki === "(" || merkki === "[") return `<mo stretchy="false">${merkki}</mo>`;
  if (merkki === ")" || merkki === "]") return `<mo stretchy="false">${merkki}</mo>`;
  return `<mo>${suojaa(merkki)}</mo>`;
}

function komentoAtomi(lukija, nimi) {
  if (nimi === "frac" || nimi === "dfrac" || nimi === "tfrac") {
    return `<mfrac>${jasennaRyhma(lukija)}${jasennaRyhma(lukija)}</mfrac>`;
  }
  if (nimi === "binom") {
    return `<mrow><mo>(</mo><mfrac linethickness="0">`
         + `${jasennaRyhma(lukija)}${jasennaRyhma(lukija)}</mfrac><mo>)</mo></mrow>`;
  }
  if (nimi === "sqrt") {
    // \sqrt[3]{x} – juuren aste on hakasuluissa
    while (!lukija.loppu && /\s/.test(lukija.teksti[lukija.kohta])) lukija.kohta++;
    if (lukija.teksti[lukija.kohta] === "[") {
      const loppu = lukija.teksti.indexOf("]", lukija.kohta);
      const aste = lukija.teksti.slice(lukija.kohta + 1, loppu);
      lukija.kohta = loppu + 1;
      return `<mroot>${jasennaRyhma(lukija)}${kaavaSisus(aste)}</mroot>`;
    }
    return `<msqrt>${jasennaRyhma(lukija)}</msqrt>`;
  }
  if (nimi === "operatorname" || nimi === "mathrm") {
    /* Yksikirjaiminen <mi> latoutuisi kursiiviksi, mutta esimerkiksi
       derivointimerkintä D on taulukkokirjassa pystyssä. Siksi sisus
       luetaan raakana. Jos siinä kuitenkin on komentoja – \mathrm{\frac12} –
       raaka teksti näkyisi kenoviivoineen, joten se jäsennetään. */
    const sisus = otaRaakaRyhma(lukija);
    if (sisus.includes("\\")) return `<mrow>${kaavaSisus(sisus)}</mrow>`;
    return `<mi mathvariant="normal">${suojaa(sisus)}</mi>`;
  }
  if (nimi === "text" || nimi === "textrm") {
    /* Selain tiivistää <mtext>:n reunavälilyönnit pois, jolloin \text{ ja }
       liimautuisi kiinni viereiseen kaavaan. Sitova välilyönti säilyy. */
    const teksti = otaRaakaRyhma(lukija)
      .replace(/^ +/, (v) => "\u00A0".repeat(v.length))
      .replace(/ +$/, (v) => "\u00A0".repeat(v.length));
    return `<mtext>${suojaa(teksti)}</mtext>`;
  }
  if (nimi === "mathbb") {
    const kirjain = otaRaakaRyhma(lukija).trim();
    const taulu = { R: "ℝ", N: "ℕ", Z: "ℤ", Q: "ℚ", C: "ℂ" };
    return `<mi>${taulu[kirjain] || suojaa(kirjain)}</mi>`;
  }
  if (nimi === "overline" || nimi === "bar") {
    return `<mover accent="true">${jasennaRyhma(lukija)}<mo>‾</mo></mover>`;
  }
  if (nimi === "underline") {
    return `<munder accentunder="true">${jasennaRyhma(lukija)}<mo>_</mo></munder>`;
  }
  if (nimi === "vec") return `<mover accent="true">${jasennaRyhma(lukija)}<mo>→</mo></mover>`;
  if (nimi === "underbrace" || nimi === "overbrace") {
    /* Selite kuuluu kaarisulkeen alle keskelle, ei alaindeksiksi oikealle –
       siksi \underbrace syö seuraavan _{...}:n itse. */
    const alla = nimi === "underbrace";
    const sisus = jasennaRyhma(lukija);
    const kaari = `<m${alla ? "under" : "over"} accent${alla ? "under" : ""}="true">`
                + `${sisus}<mo stretchy="true">${alla ? "⏟" : "⏞"}</mo></m${alla ? "under" : "over"}>`;
    const merkki = alla ? "ala" : "yla";
    if (lukija.kurkista().laji === merkki) {
      lukija.ota();
      return `<m${alla ? "under" : "over"}>${kaari}${jasennaRyhma(lukija)}</m${alla ? "under" : "over"}>`;
    }
    return kaari;
  }
  /* Sijoitusviiva on suomalaisen lukion merkintä määrätyn integraalin
     sijoitukselle: alaraja viivan vasemmassa alakulmassa, yläraja oikeassa
     yläkulmassa. mmultiscripts on ainoa MathML-elementti, joka osaa
     etuindeksin – msubsup asettaisi molemmat oikealle. */
  if (nimi === "sijoitus") {
    const ala = jasennaRyhma(lukija);
    const yla = jasennaRyhma(lukija);
    return '<mmultiscripts><mo class="sijoitusviiva" lspace="0.1em" rspace="0.2em">/</mo>'
         + `<none/>${yla}<mprescripts/>${ala}<none/></mmultiscripts>`;
  }
  if (nimi === "hat") return `<mover accent="true">${jasennaRyhma(lukija)}<mo>^</mo></mover>`;
  if (nimi === "abs") return `<mrow>${viiva("|")}${jasennaRyhma(lukija)}${viiva("|")}</mrow>`;

  if (nimi === "not") {
    const seuraava = jasennaAtomi(lukija);
    const merkki = (seuraava.match(/^<mo[^>]*>(.*)<\/mo>$/) || [])[1];
    if (merkki && KIELLOT[merkki]) return `<mo>${KIELLOT[merkki]}</mo>`;
    return seuraava.replace(/(<\/m[oi]>)$/, "\u0338$1");
  }
  if (nimi === "pmod") {
    /* Moduli erotetaan lausekkeesta välillä, kuten taulukkokirjassa. */
    return `<mspace width="0.8em"/><mo stretchy="false">(</mo><mi>mod</mi>`
         + `<mspace width="0.25em"/>${jasennaRyhma(lukija)}<mo stretchy="false">)</mo>`;
  }
  if (nimi === "bmod") return `<mi>mod</mi>`;
  /* Kokomääreet \big( \Bigl[ \bigg\{ ohitetaan: MathML venyttää sulut itse
     sisältönsä mukaan, joten käsin annettu koko olisi vain ristiriita. Sulku
     jää jäljelle ja latoutuu normaalisti. */
  if (/^(?:b|B)ig{1,2}[lrm]?$/.test(nimi)) return "";
  /* Tyyli- ja latomismääreet, joilla ei ole vastinetta: MathML tekee saman
     päätöksen rakenteesta. */
  if (OHITETTAVAT.includes(nimi)) return "";
  if (nimi === "mathbf") {
    return `<mi mathvariant="bold">${suojaa(otaRaakaRyhma(lukija))}</mi>`;
  }
  if (nimi === "texttt") {
    return `<mtext class="kaavakoodi">${suojaa(otaRaakaRyhma(lukija))}</mtext>`;
  }
  if (nimi === "verb") {
    /* \verb$teksti$ – erotin on mikä tahansa merkki, tässä aineistossa $. */
    const erotin = lukija.teksti[lukija.kohta];
    const loppu = lukija.teksti.indexOf(erotin, lukija.kohta + 1);
    const teksti = loppu < 0 ? "" : lukija.teksti.slice(lukija.kohta + 1, loppu);
    lukija.kohta = loppu < 0 ? lukija.teksti.length : loppu + 1;
    return `<mtext class="kaavakoodi">${suojaa(teksti)}</mtext>`;
  }
  if (nimi === "left") return venyvaPari(lukija);
  if (nimi === "right") return sulkumerkki(lukija, "right");
  if (nimi === "begin") return ymparisto(lukija, otaRaakaRyhma(lukija));
  if (nimi === "end") { otaRaakaRyhma(lukija); return ""; }

  if (Object.prototype.hasOwnProperty.call(ISOT, nimi)) {
    const merkki = nimi === "lim"
      ? `<mo movablelimits="false">lim</mo>`
      : `<mo largeop="true">${ISOT[nimi]}</mo>`;
    // Summalla ja tulolla rajat ylle ja alle, integraalilla sivuun.
    const alleYlle = nimi !== "int" && nimi !== "iint" && nimi !== "oint";
    let ala = null, yla = null;
    for (;;) {
      const seuraava = lukija.kurkista();
      if (seuraava.laji === "ala" && ala === null) { lukija.ota(); ala = jasennaRyhma(lukija); }
      else if (seuraava.laji === "yla" && yla === null) { lukija.ota(); yla = jasennaRyhma(lukija); }
      else break;
    }
    if (ala !== null && yla !== null) {
      return alleYlle ? `<munderover>${merkki}${ala}${yla}</munderover>`
                      : `<msubsup>${merkki}${ala}${yla}</msubsup>`;
    }
    if (ala !== null) return alleYlle ? `<munder>${merkki}${ala}</munder>`
                                      : `<msub>${merkki}${ala}</msub>`;
    if (yla !== null) return alleYlle ? `<mover>${merkki}${yla}</mover>`
                                      : `<msup>${merkki}${yla}</msup>`;
    return merkki;
  }

  if (FUNKTIOT.includes(nimi)) return `<mi>${nimi}</mi>`;
  if (Object.prototype.hasOwnProperty.call(KREIKKA, nimi)) return `<mi>${KREIKKA[nimi]}</mi>`;
  if (Object.prototype.hasOwnProperty.call(OPERAATTORIT, nimi)) return `<mo>${OPERAATTORIT[nimi]}</mo>`;
  if (Object.prototype.hasOwnProperty.call(VALIT, nimi)) return `<mspace width="${VALIT[nimi]}"/>`;
  if (nimi === "{" || nimi === "}") return `<mo stretchy="false">${nimi}</mo>`;
  if (nimi === "%" || nimi === "$" || nimi === "#" || nimi === "&") return `<mo>${suojaa(nimi)}</mo>`;

  /* Tuntematon komento näkyy, jotta sen huomaa aineistoa kirjoittaessa. */
  return `<mtext class="kaavavirhe">\\${suojaa(nimi)}</mtext>`;
}

/* \left( ... \right) – sulut venyvät sisältönsä mukaan. */
/* \left( ... \right) luetaan yhtenä ryhmänä eikä kahtena irrallisena
   merkkinä. Syy on venyminen: MathML venyttää sulun sen rinnakkaisten
   elementtien korkeuteen, joten sulun on oltava samassa mrow:ssa sisuksen
   kanssa. Jos \right] jää omaksi atomikseen ja sille tulee indeksit – kuten
   sijoitusmerkinnässä $\left[ F(x) \right]_a^b$ – se päätyy msubsup:n
   kantaosaksi, jolloin se ei enää venyisi ja pari jäisi eri mittaiseksi.
   Ryhmänä indeksit osuvat koko ryhmään, ja molemmat sulut venyvät yhdessä. */
function venyvaPari(lukija) {
  const avaava = sulkumerkki(lukija, "left");
  const sisus = kaari(jasennaJono(lukija, ["right"]));
  const pala = lukija.kurkista();
  let sulkeva = "";
  if (pala.laji === "komento" && pala.arvo === "right") {
    lukija.ota();
    sulkeva = sulkumerkki(lukija, "right");
  }
  return `<mrow>${avaava}${sisus}${sulkeva}</mrow>`;
}

function sulkumerkki(lukija, nimi) {
  while (!lukija.loppu && /\s/.test(lukija.teksti[lukija.kohta])) lukija.kohta++;
  let merkki = lukija.teksti[lukija.kohta];
  if (merkki === "\\") {
    const sana = lukija.teksti.slice(lukija.kohta).match(/^\\[A-Za-z]+|^\\./)[0];
    lukija.kohta += sana.length;
    merkki = SULUT[sana] != null ? SULUT[sana] : "";
  } else {
    lukija.kohta++;
    merkki = SULUT[merkki] != null ? SULUT[merkki] : merkki;
  }
  if (!merkki) return "";
  return `<mo fence="true" form="${nimi === "left" ? "prefix" : "postfix"}">${suojaa(merkki)}</mo>`;
}

/* \begin{cases} ... \\ ... \end{cases} – määrittelyehdot ja paloittain
   määritellyt funktiot ovat se kohta, jossa tätä oikeasti tarvitaan. */
function ymparisto(lukija, nimi) {
  const rivit = [[]];
  for (;;) {
    const osat = jasennaJono(lukija, ["end"]);
    rivit[rivit.length - 1].push(kaari(osat));
    const pala = lukija.kurkista();
    if (pala.laji === "sarake") { lukija.ota(); continue; }
    if (pala.laji === "komento" && pala.arvo === "\\") { lukija.ota(); rivit.push([]); continue; }
    if (pala.laji === "komento" && pala.arvo === "end") { lukija.ota(); otaRaakaRyhma(lukija); break; }
    if (pala.laji === "loppu") break;
    lukija.ota();
  }
  const taulu = rivit.filter((r) => r.length)
    .map((solut) => `<mtr>${solut.map((s) => `<mtd>${s}</mtd>`).join("")}</mtr>`).join("");
  const SULKEET = { cases: ["{", ""], vmatrix: ["|", "|"], pmatrix: ["(", ")"],
                    bmatrix: ["[", "]"], Vmatrix: ["‖", "‖"] };
  const taulukko = `<mtable columnalign="${nimi === "cases" ? "left" : "center"}">${taulu}</mtable>`;
  const sulut = SULKEET[nimi];
  if (!sulut) return taulukko;
  return `<mrow><mo>${sulut[0]}</mo>${taulukko}`
       + (sulut[1] ? `<mo>${sulut[1]}</mo>` : "") + `</mrow>`;
}

/* Apuri: pieni kaava ilman <math>-kuorta (juuren aste). */
function kaavaSisus(latex) {
  return kaari(jasennaJono(new Lukija(String(latex))));
}

/* --------------------------------------------------------------------------
   Selainpuoli
   -------------------------------------------------------------------------- */
function kaava(latex, asetukset) {
  const kuori = document.createElement("span");
  kuori.className = "kaava" + (asetukset && asetukset.lohko ? " lohko" : "");
  kuori.innerHTML = kaavaMathML(latex, asetukset);
  /* Ruudunlukijalle ja hakutoiminnolle alkuperäinen merkintä. */
  kuori.dataset.latex = String(latex == null ? "" : latex);
  return kuori;
}

if (typeof module !== "undefined" && module.exports) {
  module.exports = { kaavaMathML, Lukija };
}
