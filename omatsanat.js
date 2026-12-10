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
  lisaa(pikaNappi, el("span", null, `Tallenna "${lyhyt}"`));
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
   Sanakori Tilanne-sivulla
   ========================================================================== */
function omatSanatLohko() {
  const sanat = omatSanat().slice().reverse();
  const kortti = el("div", "yo-kortti");
  const ylarivi = el("div", "yo-otsake");
  lisaa(ylarivi, el("h2", "yo-kortin-otsikko", "Sanakori"));
  lisaa(ylarivi, el("span", "yo-pieni yo-haalea",
    sanat.length ? `${sanat.length} sanaa odottaa kategorisointia`
                 : "Maalaa sana tekstistä, niin se tallentuu tähän"));
  lisaa(kortti, ylarivi);

  if (!sanat.length) {
    lisaa(kortti, el("p", "yo-pieni yo-haalea",
      "Lukiessa vastaan tulevat sanat kertyvät tänne ympäröivän lauseen "
      + "kanssa. Ne eivät mene suoraan sanastoon, vaan odottavat että ne "
      + "lajitellaan sanaluokkiin ja aiheisiin."));
    return kortti;
  }

  for (const sana of sanat.slice(0, 40)) {
    const rivi = el("div", "sanakorin-rivi");
    const teksti = el("div", "kasvaa");
    lisaa(teksti, el("div", "t-vali", sana.sana));
    if (sana.konteksti) {
      lisaa(teksti, el("div", "yo-pieni yo-haalea", sana.konteksti));
    }
    lisaa(rivi, teksti);
    const poista = el("button", "kuvakenappi");
    poista.type = "button";
    poista.setAttribute("aria-label", `Poista ${sana.sana}`);
    lisaa(poista, ikoni('<path d="M18 6 6 18M6 6l12 12"/>', 16));
    poista.addEventListener("click", () => {
      edistyminen.omatSanat = omatSanat().filter((s) => s !== sana);
      tallenna();
      piirra();
    });
    lisaa(rivi, poista);
    lisaa(kortti, rivi);
  }
  if (sanat.length > 40) {
    lisaa(kortti, el("p", "yo-pieni yo-haalea",
      `…ja ${sanat.length - 40} muuta. Kopioi kaikki alta.`));
  }

  /* Kopiointi on se kohta, jossa kori tyhjenee oikeasti: lista viedään
     keskusteluun, kategorisoidaan sanastoon ja vasta sitten tyhjennetään. */
  const napit = el("div", "napit");
  lisaa(napit, nappi("Kopioi kaikki", "ensisijainen", async () => {
    const teksti = omatSanat()
      .map((s) => (s.konteksti ? `${s.sana}  —  ${s.konteksti}` : s.sana))
      .join("\n");
    try {
      await navigator.clipboard.writeText(teksti);
      naytaKuittaus(`${omatSanat().length} sanaa kopioitu leikepöydälle`);
    } catch {
      naytaKuittaus("Leikepöytä ei ole käytössä");
    }
  }));
  lisaa(napit, nappi("Tyhjennä kori", null, () => {
    if (!confirm(`Tyhjennetäänkö kori? ${omatSanat().length} sanaa poistuu. `
               + "Kopioi ne ensin, jos niitä ei ole vielä lisätty sanastoon.")) return;
    edistyminen.omatSanat = [];
    tallenna();
    piirra();
  }));
  lisaa(kortti, napit);
  return kortti;
}
