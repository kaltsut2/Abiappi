"use strict";

/* ==========================================================================
   Vastauskenttä

   Sama editori kuin Abitissa ja oikeassa yo-kokeessa: YTL:n rich-text-editor.
   Kaavan saa Ctrl+E:llä tai työkalupalkin "Σ Lisää kaava" -napista, ja palkki
   tarjoaa samat erikoismerkit kuin koetilanteessa.

   Nippu on 2,4 Mt, joten sitä ei ladata sovelluksen mukana vaan vasta kun
   ensimmäinen vastauskenttä avataan. Ruotsin ja englannin puoli ei maksa
   siitä mitään.

   Vastaus talletetaan HTML:nä, koska kaavat ovat <img>-elementtejä joiden
   alt-attribuutissa on LaTeX. Claude-promptiin se muunnetaan tekstiksi
   niin, että kaavat tulevat dollarimerkkien väliin.
   ========================================================================== */

let editorinLataus = null;

function lataaEditori() {
  if (editorinLataus) return editorinLataus;
  editorinLataus = new Promise((valmis, virhe) => {
    const tyylit = document.createElement("link");
    tyylit.rel = "stylesheet";
    tyylit.href = "kirjastot/abitti-editori.css";
    document.head.appendChild(tyylit);

    const skripti = document.createElement("script");
    skripti.src = "kirjastot/abitti-editori.js";
    skripti.addEventListener("load", () => valmis(window.AbittiEditori));
    skripti.addEventListener("error", () => virhe(new Error("editoria ei saatu ladattua")));
    document.head.appendChild(skripti);
  });
  return editorinLataus;
}

const onHtmlia = (teksti) => /<[a-z/]/i.test(teksti || "");

function tekstiHtmlksi(teksti) {
  const kuori = document.createElement("div");
  kuori.textContent = teksti || "";
  return kuori.innerHTML;
}

/* Palauttaa { solmu, html(), teksti() }. Kutsuja piirtää solmun ja lukee
   sisällön vasta tallennettaessa, joten näppäily ei aiheuta uudelleenpiirtoa. */
function vastauskentta(alkuarvo, vihje) {
  const kuori = el("div", "vastauskentta");
  const palkki = el("div", "vastauskentan-palkki");
  lisaa(kuori, palkki);
  const paikka = el("div");
  lisaa(kuori, paikka);

  const alkuHtml = onHtmlia(alkuarvo) ? alkuarvo : tekstiHtmlksi(alkuarvo);
  let nykyinen = { html: alkuHtml, teksti: alkuarvo || "" };
  let varakentta = null;

  lataaEditori().then((editori) => {
    editori.liita(paikka, {
      alkuarvo: alkuHtml,
      tyokalupalkki: palkki,
      onMuutos: (vastaus) => {
        nykyinen = { html: vastaus.answerHtml, teksti: vastaus.answerText };
      },
    });
  }).catch(() => {
    /* Ilman editoria vastaaminen onnistuu yhä tavallisella kentällä: se on
       parempi kuin tyhjä laatikko ja virheilmoitus. */
    varakentta = el("textarea");
    varakentta.rows = 10;
    varakentta.value = nykyinen.teksti;
    varakentta.placeholder = vihje || "Kirjoita vastauksesi.";
    lisaa(paikka, varakentta);
    lisaa(kuori, el("p", "yo-pieni yo-haalea",
      "Kaavaeditoria ei saatu ladattua. Kirjoita kaavat LaTeXina $…$-merkkien väliin."));
  });

  return {
    solmu: kuori,
    html: () => (varakentta ? tekstiHtmlksi(varakentta.value) : nykyinen.html),
    teksti: () => (varakentta ? varakentta.value : yoTekstiksi(nykyinen.html)),
  };
}
