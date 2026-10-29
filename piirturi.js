"use strict";

/* ==========================================================================
   Kuvaajapiirturi

   Piirtää funktion kuvaajan lausekkeesta SVG:nä. Ei kirjastoa eikä eval():ia:
   lauseke puretaan paloiksi ja lasketaan omalla pinokoneella, jolloin
   aineistoon kirjoitettu teksti ei voi koskaan suorittaa koodia.

   Käytetään tehtävätyypissä, jossa annetaan yhtälö ja valitaan neljästä
   kuvaajasta oikea.
   ========================================================================== */

const VAKIOT = { pi: Math.PI, e: Math.E };
const YKSIPAIKKAISET = {
  sin: Math.sin, cos: Math.cos, tan: Math.tan,
  asin: Math.asin, acos: Math.acos, atan: Math.atan,
  sqrt: Math.sqrt, abs: Math.abs, exp: Math.exp,
  ln: Math.log, log: (x) => Math.log10(x), lg: (x) => Math.log10(x),
  floor: Math.floor, ceil: Math.ceil,
};
const LASKUT = {
  "+": { aste: 1, laske: (a, b) => a + b },
  "-": { aste: 1, laske: (a, b) => a - b },
  "*": { aste: 2, laske: (a, b) => a * b },
  "/": { aste: 2, laske: (a, b) => a / b },
  "^": { aste: 3, laske: (a, b) => Math.pow(a, b), oikealle: true },
};

/* Pilkkoo lausekkeen paloiksi. Kertomerkin saa jättää pois: 2x ja x(x+1). */
function palat(lauseke) {
  const ulos = [];
  const teksti = String(lauseke).replace(/\s+/g, "");
  let i = 0;
  const kertoaEdellinen = () => {
    const edellinen = ulos[ulos.length - 1];
    return edellinen && (edellinen.laji === "luku" || edellinen.laji === "muuttuja"
                         || edellinen.arvo === ")");
  };
  while (i < teksti.length) {
    const merkki = teksti[i];
    const luku = teksti.slice(i).match(/^\d+(?:[.,]\d+)?/);
    if (luku) {
      if (kertoaEdellinen()) ulos.push({ laji: "laskin", arvo: "*" });
      ulos.push({ laji: "luku", arvo: parseFloat(luku[0].replace(",", ".")) });
      i += luku[0].length; continue;
    }
    const sana = teksti.slice(i).match(/^[A-Za-z]+/);
    if (sana) {
      const nimi = sana[0];
      if (kertoaEdellinen()) ulos.push({ laji: "laskin", arvo: "*" });
      if (YKSIPAIKKAISET[nimi]) ulos.push({ laji: "funktio", arvo: nimi });
      else if (VAKIOT[nimi] !== undefined) ulos.push({ laji: "luku", arvo: VAKIOT[nimi] });
      else if (nimi === "x") ulos.push({ laji: "muuttuja" });
      else return null;                       // tuntematon nimi
      i += nimi.length; continue;
    }
    if (merkki === "(") {
      if (kertoaEdellinen()) ulos.push({ laji: "laskin", arvo: "*" });
      ulos.push({ laji: "sulku", arvo: "(" }); i++; continue;
    }
    if (merkki === ")") { ulos.push({ laji: "sulku", arvo: ")" }); i++; continue; }
    if (LASKUT[merkki]) { ulos.push({ laji: "laskin", arvo: merkki }); i++; continue; }
    return null;
  }
  return ulos;
}

/* Infix -> jälkiliite (shunting-yard), jotta laskeminen on pelkkä pino. */
function jalkiliite(osat) {
  const ulos = [], pino = [];
  let edellinen = null;
  for (const osa of osat) {
    if (osa.laji === "luku" || osa.laji === "muuttuja") ulos.push(osa);
    else if (osa.laji === "funktio") pino.push(osa);
    else if (osa.laji === "laskin") {
      // Etumerkki: -x ja (-3) ovat nolla miinus jotain.
      const etumerkki = (osa.arvo === "-" || osa.arvo === "+")
        && (!edellinen || edellinen.laji === "laskin"
            || (edellinen.laji === "sulku" && edellinen.arvo === "("));
      if (etumerkki) ulos.push({ laji: "luku", arvo: 0 });
      const tama = LASKUT[osa.arvo];
      while (pino.length) {
        const paalla = pino[pino.length - 1];
        if (paalla.laji === "funktio") { ulos.push(pino.pop()); continue; }
        if (paalla.laji !== "laskin") break;
        const ylempi = LASKUT[paalla.arvo];
        if (ylempi.aste > tama.aste || (ylempi.aste === tama.aste && !tama.oikealle)) {
          ulos.push(pino.pop());
        } else break;
      }
      pino.push(osa);
    } else if (osa.arvo === "(") pino.push(osa);
    else {
      while (pino.length && pino[pino.length - 1].arvo !== "(") ulos.push(pino.pop());
      if (!pino.length) return null;
      pino.pop();
      if (pino.length && pino[pino.length - 1].laji === "funktio") ulos.push(pino.pop());
    }
    edellinen = osa;
  }
  while (pino.length) {
    const osa = pino.pop();
    if (osa.laji === "sulku") return null;
    ulos.push(osa);
  }
  return ulos;
}

/* Lauseke -> funktio f(x). Palauttaa null, jos lauseketta ei ymmärretty. */
function lausekeFunktioksi(lauseke) {
  const osat = palat(lauseke);
  if (!osat) return null;
  const ohjelma = jalkiliite(osat);
  if (!ohjelma) return null;
  return function (x) {
    const pino = [];
    for (const osa of ohjelma) {
      if (osa.laji === "luku") pino.push(osa.arvo);
      else if (osa.laji === "muuttuja") pino.push(x);
      else if (osa.laji === "funktio") {
        if (!pino.length) return NaN;
        pino.push(YKSIPAIKKAISET[osa.arvo](pino.pop()));
      } else {
        if (pino.length < 2) return NaN;
        const b = pino.pop(), a = pino.pop();
        pino.push(LASKUT[osa.arvo].laske(a, b));
      }
    }
    return pino.length === 1 ? pino[0] : NaN;
  };
}

/* --------------------------------------------------------------------------
   Piirto
   -------------------------------------------------------------------------- */
const SVG_NS = "http://www.w3.org/2000/svg";
function svg(nimi, maareet) {
  const solmu = document.createElementNS(SVG_NS, nimi);
  for (const avain in maareet) solmu.setAttribute(avain, maareet[avain]);
  return solmu;
}

/* Piirtää yhden tai useamman lausekkeen samaan koordinaatistoon. */
function piirraKuvaaja(lausekkeet, asetukset) {
  const a = Object.assign({ x0: -5, x1: 5, y0: -5, y1: 5, leveys: 220, korkeus: 220 },
                          asetukset || {});
  const lista = Array.isArray(lausekkeet) ? lausekkeet : [lausekkeet];
  const juuri = svg("svg", {
    viewBox: `0 0 ${a.leveys} ${a.korkeus}`, class: "kuvaaja",
    role: "img", "aria-label": a.kuvaus || "Funktion kuvaaja",
  });

  const px = (x) => (x - a.x0) / (a.x1 - a.x0) * a.leveys;
  const py = (y) => a.korkeus - (y - a.y0) / (a.y1 - a.y0) * a.korkeus;

  /* Ruudukko kokonaisluvuin – lukija tarvitsee mittakaavan, ei numeroita. */
  const ruudukko = svg("g", { class: "ruudukko" });
  for (let x = Math.ceil(a.x0); x <= a.x1; x++) {
    ruudukko.appendChild(svg("line", { x1: px(x), y1: 0, x2: px(x), y2: a.korkeus }));
  }
  for (let y = Math.ceil(a.y0); y <= a.y1; y++) {
    ruudukko.appendChild(svg("line", { x1: 0, y1: py(y), x2: a.leveys, y2: py(y) }));
  }
  juuri.appendChild(ruudukko);

  const akselit = svg("g", { class: "akselit" });
  akselit.appendChild(svg("line", { x1: 0, y1: py(0), x2: a.leveys, y2: py(0) }));
  akselit.appendChild(svg("line", { x1: px(0), y1: 0, x2: px(0), y2: a.korkeus }));
  juuri.appendChild(akselit);

  for (const lauseke of lista) {
    const f = lausekeFunktioksi(lauseke);
    if (!f) continue;
    /* Katkos (nimittäjä nollassa, määrittelyjoukon reuna) aloittaa uuden
       polun – muuten viiva hyppäisi äärettömyyden yli suorana. */
    const polut = [];
    let nykyinen = [];
    let edellinenY = null;
    const askeleita = a.leveys * 2;
    for (let i = 0; i <= askeleita; i++) {
      const x = a.x0 + (a.x1 - a.x0) * i / askeleita;
      const y = f(x);
      const kelpaa = Number.isFinite(y) && y >= a.y0 - (a.y1 - a.y0) && y <= a.y1 + (a.y1 - a.y0);
      const hyppy = edellinenY !== null && Math.abs(y - edellinenY) > (a.y1 - a.y0);
      if (!kelpaa || hyppy) {
        if (nykyinen.length > 1) polut.push(nykyinen);
        nykyinen = [];
      }
      if (kelpaa) nykyinen.push(`${px(x).toFixed(1)},${py(y).toFixed(1)}`);
      edellinenY = Number.isFinite(y) ? y : null;
    }
    if (nykyinen.length > 1) polut.push(nykyinen);
    for (const polku of polut) {
      juuri.appendChild(svg("polyline", { class: "kayra", points: polku.join(" ") }));
    }
  }
  return juuri;
}

if (typeof module !== "undefined" && module.exports) {
  module.exports = { lausekeFunktioksi, palat, jalkiliite };
}
