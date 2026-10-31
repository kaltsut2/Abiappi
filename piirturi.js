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
   Lausekkeen muunnokset

   Yhdestä oikeasta lausekkeesta saadaan harhautukset, jotka ovat juuri niitä
   sekaannuksia, joita kuvaajatehtävissä oikeasti tehdään: siirto väärään
   suuntaan, peilaus, väärä kerroin.
   -------------------------------------------------------------------------- */

/* Korvaa muuttujan x koskematta funktionimiin (exp, max) tai vakioihin. */
const MUUTTUJA = /(?<![A-Za-z])x(?![A-Za-z])/g;

const MUUNNOKSET = {
  pysty:        (l, k) => `(${l})${k < 0 ? "-" : "+"}${Math.abs(k)}`,
  vaaka:        (l, k) => l.replace(MUUTTUJA, `(x${k < 0 ? "+" : "-"}${Math.abs(k)})`),
  peilaaX:      (l)    => `-(${l})`,
  peilaaY:      (l)    => l.replace(MUUTTUJA, "(-x)"),
  venyta:       (l, k) => `${k}*(${l})`,
  loivenna:     (l, k) => `(${l})/${k}`,
};

function muunnaLauseke(lauseke, muunnos, kerroin) {
  const tee = MUUNNOKSET[muunnos];
  return tee ? tee(String(lauseke), kerroin) : null;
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
  const akseliY = Math.min(Math.max(py(0), 0), a.korkeus);   // pysy ruudun sisällä
  const akseliX = Math.min(Math.max(px(0), 0), a.leveys);
  akselit.appendChild(svg("line", { x1: 0, y1: akseliY, x2: a.leveys, y2: akseliY }));
  akselit.appendChild(svg("line", { x1: akseliX, y1: 0, x2: akseliX, y2: a.korkeus }));
  juuri.appendChild(akselit);

  /* Asteikko: lukuja vain sen verran kuin mahtuu luettavasti. Pienessä
     ruudussa harvennetaan, jottei numeroista tule harmaata massaa. */
  const merkinnat = svg("g", { class: "asteikko" });
  const vali = (rajat, pituus) => {
    const askeleet = [1, 2, 5, 10, 20, 50, 100, 200, 500, 1000];
    const vahintaan = 34;                       // pikseliä merkinnän välein
    return askeleet.find((v) => v / (rajat[1] - rajat[0]) * pituus >= vahintaan)
        || askeleet[askeleet.length - 1];
  };
  const lukuteksti = (n) => String(Math.round(n * 100) / 100).replace(".", ",");

  const dx = vali([a.x0, a.x1], a.leveys);
  for (let x = Math.ceil(a.x0 / dx) * dx; x <= a.x1; x += dx) {
    if (Math.abs(x) < 1e-9) continue;
    merkinnat.appendChild(svg("line", { class: "piirto", x1: px(x), y1: akseliY - 3,
                                        x2: px(x), y2: akseliY + 3 }));
    const t = svg("text", { x: px(x), y: akseliY + 13, "text-anchor": "middle" });
    t.textContent = lukuteksti(x);
    merkinnat.appendChild(t);
  }
  const dy = vali([a.y0, a.y1], a.korkeus);
  for (let y = Math.ceil(a.y0 / dy) * dy; y <= a.y1; y += dy) {
    if (Math.abs(y) < 1e-9) continue;
    merkinnat.appendChild(svg("line", { class: "piirto", x1: akseliX - 3, y1: py(y),
                                        x2: akseliX + 3, y2: py(y) }));
    const t = svg("text", { x: akseliX - 5, y: py(y) + 3.5, "text-anchor": "end" });
    t.textContent = lukuteksti(y);
    merkinnat.appendChild(t);
  }
  juuri.appendChild(merkinnat);

  /* Akselien nimet kulmiin, kärkikolmiot suuntaa näyttämään. */
  const nimet = svg("g", { class: "akselinimet" });
  nimet.appendChild(svg("polygon", {
    points: `${a.leveys},${akseliY} ${a.leveys - 6},${akseliY - 3} ${a.leveys - 6},${akseliY + 3}` }));
  nimet.appendChild(svg("polygon", {
    points: `${akseliX},0 ${akseliX - 3},6 ${akseliX + 3},6` }));
  const nimiX = svg("text", { x: a.leveys - 4, y: akseliY - 7, "text-anchor": "end" });
  nimiX.textContent = a.nimiX || "x";
  const nimiY = svg("text", { x: akseliX + 7, y: 11 });
  nimiY.textContent = a.nimiY || "y";
  nimet.appendChild(nimiX);
  nimet.appendChild(nimiY);
  juuri.appendChild(nimet);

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
  module.exports = { lausekeFunktioksi, palat, jalkiliite, muunnaLauseke, MUUNNOKSET };
}
