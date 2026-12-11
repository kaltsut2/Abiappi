"use strict";

/* ==========================================================================
   Pikatallennus: sana talteen lukiessa

   Tekstistä maalattu kohta tallentuu yhdellä painalluksella omaan koriinsa
   ympäröivän lauseen kanssa. Konteksti on se, mikä tekee sanasta
   myöhemmin käyttökelpoisen: pelkkä "account for" ei kerro kummasta
   merkityksestä on kyse, lause kertoo.

   Kori on tarkoituksella erillään kuratoidusta sanastosta. Sanasto
   rakennetaan lahde/*.txt-tiedostoista ja kategorisoidaan käsin; tänne
   kertyvät sanat odottavat sitä työtä. Siksi täällä on myös kopiointi:
   koko kori saadaan ulos yhtenä listana, kategorisoidaan, ja kori
   tyhjennetään.
   ========================================================================== */

const PIKAVALINNAN_MAKSIMI = 80;

function omatSanat() {
  edistyminen.omatSanat = edistyminen.omatSanat || [];
  return edistyminen.omatSanat;
}

/* Maalatun kohdan ympäriltä lause. Rajoina pisteet, huutomerkit ja
   rivinvaihdot; jos lause on hyvin pitkä, siitä otetaan vain ympäristö. */
function sanaKonteksti(valinta) {
  const solmu = valinta.anchorNode;
  const teksti = solmu?.textContent || "";
  if (!teksti) return "";
  const kohta = valinta.anchorOffset;
  const alku = Math.max(0, teksti.lastIndexOf(".", kohta - 1) + 1,
                        teksti.lastIndexOf("\n", kohta - 1) + 1);
  let loppu = teksti.length;
  for (const merkki of [".", "!", "?", "\n"]) {
    const i = teksti.indexOf(merkki, kohta);
    if (i !== -1 && i + 1 < loppu) loppu = i + 1;
  }
  const lause = teksti.slice(alku, loppu).trim();
  return lause.length > 240 ? lause.slice(0, 240).trim() + "…" : lause;
}

function tallennaOmaSana(sana, konteksti) {
  const siisti = sana.trim().replace(/^[^\p{L}]+|[^\p{L})\]]+$/gu, "");
  if (!siisti) return null;
  omatSanat().push({
    sana: siisti,
    konteksti: konteksti || "",
    mista: aine.nimi,
    aika: Date.now(),
  });
  tallenna();
  return siisti;
}

/* ==========================================================================
   Pyyhkäisy poistoksi

   Kosketuksella rivin vetäminen vasemmalle poistaa sanan, kuten
   sähköpostissa. Hiirellä ei: hiirellä raahaaminen on tekstin maalausta,
   ja juuri maalaamalla sanat koriin tulevat – vahinkopoisto olisi liian
   helppo. Työpöydällä poisto on rivin oma painike.
   ========================================================================== */
const PYYHKAISYN_RAJA = 96;

function sanakorinPyyhkaisy(rivi, poista) {
  let alkuX = 0;
  let alkuY = 0;
  let vetaa = false;
  let suunta = null;
  let siirto = 0;

  rivi.addEventListener("pointerdown", (tapahtuma) => {
    if (tapahtuma.pointerType !== "touch") return;
    alkuX = tapahtuma.clientX;
    alkuY = tapahtuma.clientY;
    vetaa = true;
    suunta = null;
    siirto = 0;
    rivi.style.transition = "none";
  });

  rivi.addEventListener("pointermove", (tapahtuma) => {
    if (!vetaa) return;
    const dx = tapahtuma.clientX - alkuX;
    const dy = tapahtuma.clientY - alkuY;
    /* Suunta päätetään kerran: pystysuora liike on sivun vieritystä, eikä
       sitä saa kaapata kesken kaiken. */
    if (!suunta) {
      if (Math.abs(dx) < 8 && Math.abs(dy) < 8) return;
      if (Math.abs(dy) >= Math.abs(dx)) { vetaa = false; return; }
      suunta = "vaaka";
      rivi.setPointerCapture(tapahtuma.pointerId);
    }
    /* Vain vasemmalle: oikealle vetämiselle ei ole toimintoa, eikä rivi saa
       jäädä roikkumaan väärään suuntaan. */
    siirto = Math.min(0, dx);
    rivi.style.transform = `translateX(${siirto}px)`;
    rivi.dataset.vedetaan = siirto < -PYYHKAISYN_RAJA ? "yli" : "1";
  });

  const paata = () => {
    if (!vetaa) return;
    vetaa = false;
    delete rivi.dataset.vedetaan;
    rivi.style.transition = "";
    if (siirto < -PYYHKAISYN_RAJA) {
      /* Rivi liukuu ulos ennen poistoa, jottei lista hyppää käden alla. */
      rivi.style.transform = "translateX(-100%)";
      /* Varmistin siltä varalta, ettei siirtymä pääty: kumpikin reitti
         poistaa, mutta vain ensimmäinen saa tehdä sen. */
      let tehty = false;
      const kerran = () => { if (!tehty) { tehty = true; poista(); } };
      rivi.addEventListener("transitionend", kerran, { once: true });
      setTimeout(kerran, 400);
      return;
    }
    rivi.style.transform = "";
  };
  rivi.addEventListener("pointerup", paata);
  rivi.addEventListener("pointercancel", paata);
}

/* Kelluva painike maalauksen viereen. Painike eikä automaattinen tallennus:
   tekstiä maalataan myös lukemisen apuna, eikä jokainen maalaus ole sana
   jonka haluaa muistaa. */
let pikaNappi = null;

function piilotaPikanappi() {
  if (pikaNappi) { pikaNappi.remove(); pikaNappi = null; }
}

function naytaPikanappi(valinta, teksti) {
  piilotaPikanappi();
  const alue = valinta.getRangeAt(0).getBoundingClientRect();
  if (!alue.width && !alue.height) return;

  pikaNappi = el("button", "pikatallennus");
  pikaNappi.type = "button";
  const lyhyt = teksti.length > 22 ? `${teksti.slice(0, 20)}…` : teksti;
  lisaa(pikaNappi, ikoni('<path d="M12 5.5v13M5.5 12h13"/>', 15));
  lisaa(pikaNappi, el("span", null, `${aineTeksti("koriTallenna", "Tallenna")} "${lyhyt}"`));
  pikaNappi.style.top = `${alue.bottom + window.scrollY + 8}px`;
  pikaNappi.style.left = `${alue.left + window.scrollX}px`;

  pikaNappi.addEventListener("mousedown", (e) => e.preventDefault());
  pikaNappi.addEventListener("click", () => {
    const tallennettu = tallennaOmaSana(teksti, sanaKonteksti(valinta));
    piilotaPikanappi();
    window.getSelection()?.removeAllRanges();
    if (tallennettu) naytaKuittaus(`"${tallennettu}" tallennettu sanakoriin`);
  });
  document.body.appendChild(pikaNappi);
}

function naytaKuittaus(teksti) {
  const vanha = document.querySelector(".pikakuittaus");
  if (vanha) vanha.remove();
  const kuittaus = el("div", "pikakuittaus", teksti);
  document.body.appendChild(kuittaus);
  setTimeout(() => kuittaus.remove(), 2600);
}

/* Maalaus kuunnellaan koko sisältöalueelta. Painikkeet ja kentät jätetään
   rauhaan: niissä maalaus tarkoittaa muokkaamista, ei poimimista. */
document.addEventListener("mouseup", (e) => {
  if (pikaNappi && pikaNappi.contains(e.target)) return;
  setTimeout(() => {
    const valinta = window.getSelection();
    const teksti = valinta ? valinta.toString().trim() : "";
    if (!teksti || teksti.length > PIKAVALINNAN_MAKSIMI || !valinta.rangeCount) {
      piilotaPikanappi();
      return;
    }
    const kohde = valinta.anchorNode?.parentElement;
    if (!kohde || !kohde.closest("main")
        || kohde.closest("input, textarea, button, [contenteditable='true']")) {
      piilotaPikanappi();
      return;
    }
    naytaPikanappi(valinta, teksti);
  }, 0);
});
document.addEventListener("scroll", piilotaPikanappi, true);
document.addEventListener("keydown", (e) => { if (e.key === "Escape") piilotaPikanappi(); });

/* ==========================================================================
   Sanakori sanaston omana lukuna

   Kori on sanastossa eikä erillisellä sivulla, koska se on sanastoa – vain
   lajittelematonta. Oma luku pitää sen erossa kuratoidusta aineistosta
   sekoittamatta sitä muuhun näkymään.
   ========================================================================== */
const SANAKORIN_TUNNISTE = "sanakori";

/* Rivi sisällysluetteloon, muiden lukujen perään. */
function sanakorinSisallysrivi() {
  const sanat = omatSanat();
  const rivi = el("button", "rivi");
  rivi.type = "button";
  lisaa(rivi, el("span", "lukutunnus pitka", "·"));
  const kasvaa = el("div", "kasvaa");
  lisaa(kasvaa, el("div", "t-vali", aineTeksti("kori", "Sanakori")));
  lisaa(rivi, kasvaa);
  if (sanat.length) lisaa(rivi, el("span", "maara t-pieni", String(sanat.length)));
  const nuoli = ikoni('<path d="m9 6 6 6-6 6"/>', 18);
  nuoli.classList.add("nuoli");
  lisaa(rivi, nuoli);
  rivi.addEventListener("click", () => {
    const kohde = document.getElementById(SANAKORIN_TUNNISTE);
    if (kohde) kohde.scrollIntoView({ behavior: "smooth", block: "start" });
  });
  return rivi;
}

/* Luku itse: otsikko ja sanat konteksteineen, lopussa kopiointi ja tyhjennys. */
function sanakorinOsio() {
  const palasia = document.createDocumentFragment();
  const sanat = omatSanat().slice().reverse();

  const otsikko = el("h2", "luku t-otsikko");
  otsikko.id = SANAKORIN_TUNNISTE;
  lisaa(otsikko, el("span", "kasvaa", aineTeksti("kori", "Sanakori")));
  lisaa(palasia, otsikko);

  if (!sanat.length) {
    lisaa(palasia, el("p", "t-pieni haalea",
      aineTeksti("koriOhje",
        "Maalaa sana mistä tahansa tekstistä, niin se tallentuu tänne "
        + "ympäröivän lauseen kanssa. Korin sanat eivät ole vielä sanastossa: "
        + "ne odottavat, että ne lajitellaan sanaluokkiin ja aiheisiin.")));
    return palasia;
  }

  lisaa(palasia, el("p", "t-pieni haalea",
    aineTeksti("koriOdottaa", "{n} sanaa odottaa lajittelua sanastoon.")
      .replace("{n}", String(sanat.length))));

  /* Rivit yhteen listaan: pyyhkäisy vaatii riville oman taustan, ja ilman
     kuorta ne piirtyivät valkoisena, teräväkulmaisena laatikkona keskelle
     sivua. Lista on sama kortti kuin muuallakin. */
  const lista = el("div", "sanakorin-lista");
  for (const sana of sanat) {
    const poistaSana = () => {
      /* Merkintä poistosta, muuten synkronoinnin unioni palauttaisi sanan
         repon kopiosta seuraavalla kerralla. */
      merkitsePoistetuksi(sanakorinAvain(sana));
      edistyminen.omatSanat = omatSanat().filter((s) => s !== sana);
      tallenna();
      piirraSisalto();
    };

    /* Kuori pitää sisällään rivin ja sen alta paljastuvan taustan. Rivi
       liikkuu, kuori ei, jolloin tausta näkyy vasta pyyhkäistäessä. */
    const kuori = el("div", "sanakorin-kuori");
    const tausta = el("div", "sanakorin-tausta");
    lisaa(tausta, ikoni('<path d="M4 7h16M10 11v6M14 11v6"/>'
                      + '<path d="M6 7l1 13h10l1-13M9 7V4h6v3"/>', 18));
    lisaa(tausta, el("span", null, aineTeksti("koriPoista", "Poista")));
    lisaa(kuori, tausta);

    const rivi = el("div", "sanakorin-rivi");
    const teksti = el("div", "kasvaa");
    lisaa(teksti, el("div", "t-vali", sana.sana));
    if (sana.konteksti) {
      lisaa(teksti, el("div", "t-pieni haalea", sana.konteksti));
    }
    lisaa(rivi, teksti);

    const poista = el("button", "kuvakenappi sanakorin-poisto");
    poista.type = "button";
    poista.setAttribute("aria-label",
      `${aineTeksti("koriPoista", "Poista")} ${sana.sana}`);
    lisaa(poista, ikoni('<path d="M18 6 6 18M6 6l12 12"/>', 16));
    poista.addEventListener("click", poistaSana);
    lisaa(rivi, poista);

    sanakorinPyyhkaisy(rivi, poistaSana);
    lisaa(kuori, rivi);
    lisaa(lista, kuori);
  }
  lisaa(palasia, lista);

  /* Kopiointi on se kohta, jossa kori tyhjenee oikeasti: lista viedään
     keskusteluun, lajitellaan sanastoon ja vasta sitten tyhjennetään. */
  const napit = el("div", "napit");
  lisaa(napit, nappi(aineTeksti("koriKopioi", "Kopioi kaikki"), "ensisijainen", async () => {
    const teksti = omatSanat()
      .map((s) => (s.konteksti ? `${s.sana}  —  ${s.konteksti}` : s.sana))
      .join("\n");
    try {
      await navigator.clipboard.writeText(teksti);
      naytaKuittaus(`${omatSanat().length} ${aineTeksti("koriKopioitu", "sanaa kopioitu leikepöydälle")}`);
    } catch {
      naytaKuittaus(aineTeksti("koriEiLeikepoytaa", "Leikepöytä ei ole käytössä"));
    }
  }));
  lisaa(napit, nappi(aineTeksti("koriTyhjenna", "Tyhjennä kori"), null, () => {
    if (!confirm(aineTeksti("koriVarmistus",
      `Tyhjennetäänkö kori? ${omatSanat().length} sanaa poistuu. `
      + "Kopioi ne ensin, jos niitä ei ole vielä lisätty sanastoon."))) return;
    for (const sana of omatSanat()) merkitsePoistetuksi(sanakorinAvain(sana));
    edistyminen.omatSanat = [];
    tallenna();
    piirraSisalto();
  }));
  lisaa(palasia, napit);
  return palasia;
}
