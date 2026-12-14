"use strict";

/* ==========================================================================
   Edistymisen synkronointi GitHubiin

   Sovellus tallentaa edistymisen selaimen muistiin, joka on laitekohtainen:
   kotikoneella tehty työ ei näy koululäppärillä. Synkronointi kirjoittaa
   saman tiedon yksityiseen GitHub-repoon ja lukee sen takaisin, jolloin
   molemmat laitteet näkevät saman.

   Palvelinta ei ole eikä tule. GitHub on tässä pelkkä tiedostopaikka, johon
   selain kirjoittaa suoraan käyttäjän omalla tokenilla.

   Yhdistäminen on tehtävä kunnolla, koska molemmilla laitteilla voi olla
   tietoa, jota toisella ei ole. Pelkkä "uusin voittaa" hukkaisi sen
   laitteen työn, joka synkronoi ensin.
   ========================================================================== */

const SYNKKA_AVAIN = "abiappi.synkka";
const SYNKKA_VIIVE_MS = 4000;

/* Asetukset pidetään erillään edistymisestä, jotta token ei päädy
   varmuuskopioon eikä synkronoitavaan tiedostoon. */
/* Yksi repo riittää kaikille aineille: jokainen kirjoittaa omaan
   tiedostoonsa ja englannin koesisältö on omassa kansiossaan. Tiedostonimi
   ei ole säädettävissä, koska yhteinen nimi tarkoittaisi että aineet
   kirjoittavat toistensa päälle. "viimeksi" on ainekohtainen, jottei
   toisen aineen synkronointi näytä tämän aineen ajankohdalta. */
let synkkaAsetukset = { repo: "", token: "", auto: true, viimeksi: {} };
let synkkaTila = { tila: "pois", virhe: "", odottaa: false };
let synkkaAjossa = null;
let synkkaAjastin = null;
let synkkaTuodaan = false;   // tosi kun etäistä dataa luetaan sisään

function lataaSynkkaAsetukset() {
  try {
    const teksti = localStorage.getItem(SYNKKA_AVAIN);
    if (teksti) Object.assign(synkkaAsetukset, JSON.parse(teksti));
    /* Vanha asetus: yksi aikaleima ja käsin kirjoitettu tiedostonimi. */
    if (typeof synkkaAsetukset.viimeksi !== "object") synkkaAsetukset.viimeksi = {};
    delete synkkaAsetukset.polku;
  } catch { /* rikkinäinen asetus ei saa estää sovelluksen käynnistymistä */ }
  synkkaTila.tila = synkkaValmis() ? "valmis" : "pois";
}

function tallennaSynkkaAsetukset() {
  try {
    localStorage.setItem(SYNKKA_AVAIN, JSON.stringify(synkkaAsetukset));
  } catch (virhe) {
    console.warn("Synkronointiasetuksia ei voitu tallentaa:", virhe);
  }
}

const synkkaValmis = () =>
  Boolean(synkkaAsetukset.repo && synkkaAsetukset.token);

const synkkaPolku = () => `${aine.id}-edistyminen.json`;

/* ==========================================================================
   GitHubin Contents-rajapinta
   ========================================================================== */

/* btoa ei osaa UTF-8:aa, ja koko merkkijonon levittäminen argumenteiksi
   kaatuisi isolla aineistolla. Siksi tavut paloitellaan. */
function synkkaBase64(teksti) {
  const tavut = new TextEncoder().encode(teksti);
  let merkit = "";
  for (let i = 0; i < tavut.length; i += 32768) {
    merkit += String.fromCharCode(...tavut.subarray(i, i + 32768));
  }
  return btoa(merkit);
}

function synkkaTekstiksi(base64) {
  const merkit = atob(String(base64).replace(/\s+/g, ""));
  return new TextDecoder().decode(
    Uint8Array.from(merkit, (m) => m.charCodeAt(0)));
}

function synkkaPyynto(metodi, runko, hyvaksy = "application/vnd.github+json") {
  const polku = synkkaPolku().split("/").map(encodeURIComponent).join("/");
  const osoite = `https://api.github.com/repos/${synkkaAsetukset.repo}/contents/${polku}`;
  return fetch(metodi === "GET" ? `${osoite}?t=${Date.now()}` : osoite, {
    method: metodi,
    headers: {
      Authorization: `Bearer ${synkkaAsetukset.token}`,
      Accept: hyvaksy,
      "X-GitHub-Api-Version": "2022-11-28",
      ...(runko ? { "Content-Type": "application/json" } : {}),
    },
    body: runko ? JSON.stringify(runko) : undefined,
    cache: "no-store",
  });
}

/* Toisen aineen edistyminen suoraan reposta.

   Kalenteri näyttää kaikki aineet, mutta avoin aine on ainoa, joka
   synkronoituu. Muiden aineiden tiedot luetaan laitteen omasta varastosta,
   joka on sitä vanhempi mitä kauemmin aine on ollut avaamatta – toisella
   laitteella tehty matikka ei näy englannin puolella ennen kuin matikka
   avataan siinä laitteessa. Tämä hakee ne suoraan, jotta kalenteri kertoo
   saman riippumatta siitä, mistä aineesta se avataan.

   Vain luku: toisen aineen tietoja ei kirjoiteta takaisin, koska niitä ei
   ole tässä istunnossa muokattu. */
async function synkkaHaeAine(aineId) {
  if (!synkkaValmis()) return null;
  const polku = `${aineId}-edistyminen.json`;
  const osoite = `https://api.github.com/repos/${synkkaAsetukset.repo}`
               + `/contents/${encodeURIComponent(polku)}?t=${Date.now()}`;
  try {
    const vastaus = await fetch(osoite, {
      headers: {
        Authorization: `Bearer ${synkkaAsetukset.token}`,
        Accept: "application/vnd.github.raw+json",
        "X-GitHub-Api-Version": "2022-11-28",
      },
      cache: "no-store",
    });
    if (!vastaus.ok) return null;
    return JSON.parse(await vastaus.text());
  } catch {
    return null;   /* verkko poikki: laitteen oma varasto kelpaa */
  }
}

/* Virheilmoitus kertoo mitä tehdä, ei vain mikä meni pieleen. */
function synkkaVirhe(koodi, teksti) {
  if (koodi === 401) {
    return "GitHub hylkäsi tokenin (401). Se on voinut vanhentua tai se on peruttu.";
  }
  if (koodi === 403 && /rate limit/i.test(teksti)) {
    return "GitHubin pyyntöraja tuli täyteen. Yritä hetken päästä.";
  }
  if (koodi === 403) {
    return "Ei oikeutta (403). Tokenilla pitää olla Contents: Read and write tähän repoon.";
  }
  if (koodi === 404) {
    return "Repoa ei löytynyt (404). Tarkista muoto käyttäjä/repo ja että token näkee sen.";
  }
  return `GitHub-virhe ${koodi}.`;
}

async function synkkaHae() {
  const vastaus = await synkkaPyynto("GET");
  if (vastaus.status === 404) return { sha: null, data: null };
  if (!vastaus.ok) throw new Error(synkkaVirhe(vastaus.status, await vastaus.text()));
  const tiedot = await vastaus.json();
  let sisalto;
  if (tiedot.content) {
    sisalto = synkkaTekstiksi(tiedot.content);
  } else {
    /* Yli megatavun tiedostoille GitHub ei palauta sisältöä JSONissa. */
    const raaka = await synkkaPyynto("GET", undefined, "application/vnd.github.raw+json");
    if (!raaka.ok) throw new Error(synkkaVirhe(raaka.status, await raaka.text()));
    sisalto = await raaka.text();
  }
  return { sha: tiedot.sha, data: JSON.parse(sisalto) };
}

/* ==========================================================================
   Yhdistäminen

   Jokaiselle tietolajille oma sääntö. Yhteinen "uusin voittaa" ei kelpaa:
   yritykset ovat tapahtumia, joita ei saa kadota, kun taas koeistunnosta on
   mielekästä pitää vain tuorein versio.
   ========================================================================== */

const synkkaAvain = (y) => `${y.tehtava}|${y.aika}`;

function yhdistaEdistyminen(paikallinen, etainen) {
  if (!etainen || typeof etainen !== "object") return paikallinen;
  const tulos = { ...paikallinen };

  /* Yritykset ovat tapahtumia: molempien laitteiden kaikki yritykset
     säilyvät, eikä samaa kirjata kahdesti. */
  const yritykset = new Map();
  for (const y of (etainen.yoYritykset || [])) yritykset.set(synkkaAvain(y), y);
  for (const y of (paikallinen.yoYritykset || [])) yritykset.set(synkkaAvain(y), y);
  tulos.yoYritykset = [...yritykset.values()].sort((a, b) => a.aika - b.aika);

  /* Koeistunnosta pidetään tuorein: sama koe ei ole kahta eri suoritusta,
     vaan yksi, jota on jatkettu jommallakummalla laitteella. */
  tulos.yoKokeet = { ...(etainen.yoKokeet || {}) };
  for (const [koe, oma] of Object.entries(paikallinen.yoKokeet || {})) {
    const toinen = tulos.yoKokeet[koe];
    const omaAika = oma.muokattu || oma.aloitettu || 0;
    const toisenAika = toinen ? (toinen.muokattu || toinen.aloitettu || 0) : -1;
    if (omaAika >= toisenAika) tulos.yoKokeet[koe] = oma;
  }

  /* Luonnos on kesken oleva teksti: tuorein versio voittaa. */
  tulos.yoLuonnokset = { ...(etainen.yoLuonnokset || {}) };
  for (const [id, oma] of Object.entries(paikallinen.yoLuonnokset || {})) {
    const toinen = tulos.yoLuonnokset[id];
    if (!toinen || (oma?.muokattu || 0) >= (toinen?.muokattu || 0)) {
      tulos.yoLuonnokset[id] = oma;
    }
  }

  /* Kertauskorteilla ei ole muokkausaikaa, mutta nähtyjen kertojen määrä
     kasvaa monotonisesti: enemmän nähnyt laite tietää kortista enemmän. */
  tulos.kortit = { ...(etainen.kortit || {}) };
  for (const [id, oma] of Object.entries(paikallinen.kortit || {})) {
    const toinen = tulos.kortit[id];
    if (!toinen
        || (oma.nahty || 0) > (toinen.nahty || 0)
        || ((oma.nahty || 0) === (toinen.nahty || 0)
            && (oma.repetitions || 0) >= (toinen.repetitions || 0))) {
      tulos.kortit[id] = oma;
    }
  }

  /* Omat tehtävät ovat muokattavia asiakirjoja: tuorein versio voittaa,
     mutta toisella laitteella luotu tehtävä ei katoa. */
  const omat = new Map();
  for (const o of (etainen.yoOmat || [])) omat.set(o.id, o);
  for (const o of (paikallinen.yoOmat || [])) {
    const toinen = omat.get(o.id);
    if (!toinen || (o.muokattu || 0) >= (toinen.muokattu || 0)) omat.set(o.id, o);
  }
  tulos.yoOmat = [...omat.values()];

  /* Tekoaika on kertyvä luku. Kahden laitteen aikoja ei voi laskea yhteen,
     koska molemmat sisältävät saman jo synkronoidun ajan; suurempi on
     lähempänä totuutta kuin kumpikaan muu valinta. */
  tulos.yoAikaSek = Math.max(paikallinen.yoAikaSek || 0, etainen.yoAikaSek || 0);

  /* Päiväloki päivä kerrallaan samalla perusteella: kahden laitteen samaa
     päivää ei voi laskea yhteen, koska molemmat sisältävät saman jo
     synkronoidun ajan. Suurempi on lähempänä totuutta. */
  /* Aikaisin alkamishetki voittaa: se kertoo, mistä asti loki on
     luotettava, eikä kahdella laitteella saa syntyä eri rajaa. */
  const alut = [paikallinen.aikalokiAlkoi, etainen.aikalokiAlkoi].filter(Boolean);
  tulos.aikalokiAlkoi = alut.length ? Math.min(...alut) : 0;

  tulos.aikaloki = { ...(etainen.aikaloki || {}) };
  for (const [paiva, oma] of Object.entries(paikallinen.aikaloki || {})) {
    tulos.aikaloki[paiva] = Math.max(oma || 0, tulos.aikaloki[paiva] || 0);
  }

  /* Muualla tehty aika on käsin kirjattua, joten suurempi ei ole
     automaattisesti oikeampi: korjaus voi myös vähentää. Tuorein kirjaus
     voittaa, ja sen aika kulkee lokin rinnalla. */
  tulos.aikalokiMuu = { ...(etainen.aikalokiMuu || {}) };
  const omaMuokattu = paikallinen.aikalokiMuuMuokattu || {};
  const etainenMuokattu = etainen.aikalokiMuuMuokattu || {};
  tulos.aikalokiMuuMuokattu = { ...etainenMuokattu };
  for (const [paiva, oma] of Object.entries(paikallinen.aikalokiMuu || {})) {
    if ((omaMuokattu[paiva] || 0) >= (etainenMuokattu[paiva] || 0)) {
      tulos.aikalokiMuu[paiva] = oma;
      tulos.aikalokiMuuMuokattu[paiva] = omaMuokattu[paiva] || 0;
    }
  }

  /* Käynnissä oleva kello: tuorein käynnistys voittaa, eikä pysäytetty
     kello herää toisen laitteen vanhasta tiedosta. */
  const omaKello = paikallinen.muuKello, etainenKello = etainen.muuKello;
  tulos.muuKello = (omaKello?.muokattu || 0) >= (etainenKello?.muokattu || 0)
    ? omaKello : etainenKello;

  /* Poistomerkinnät yhdistetään ensin: molempien laitteiden poistot
     pätevät, ja ne suodattavat alla olevat listat. Ilman tätä unioni
     palauttaisi poistetun rivin repon kopiosta. */
  tulos.poistetut = { ...(etainen.poistetut || {}) };
  for (const [avain, aika] of Object.entries(paikallinen.poistetut || {})) {
    tulos.poistetut[avain] = Math.max(aika || 0, tulos.poistetut[avain] || 0);
  }
  const poistettu = (avain, lisatty) => {
    const aika = tulos.poistetut[avain];
    /* Saman tunnuksen uudelleen lisääminen on mahdollista vain jos se on
       tehty poiston jälkeen – muuten poisto voittaa. */
    return aika !== undefined && aika >= (lisatty || 0);
  };

  /* Sanakori on tapahtumalista kuten yrityksetkin: lukiessa poimitut sanat
     eivät saa kadota siksi, että toinen laite synkronoi ensin. */
  const sanat = new Map();
  for (const x of (etainen.omatSanat || [])) sanat.set(`${x.sana}|${x.aika}`, x);
  for (const x of (paikallinen.omatSanat || [])) sanat.set(`${x.sana}|${x.aika}`, x);
  tulos.omatSanat = [...sanat.values()]
    .filter((x) => !poistettu(`sana|${x.sana}|${x.aika}`, x.aika))
    .sort((a, b) => a.aika - b.aika);

  /* Esseet ovat tapahtumia kuten yrityksetkin: toisella laitteella
     kirjoitettu essee ei saa kadota siksi, että tämä laite synkronoi
     ensin. Tunnus sisältää kirjoitusajan, joten se on jo yksilöivä. */
  const esseet = new Map();
  for (const x of (etainen.esseet || [])) esseet.set(x.id, x);
  for (const x of (paikallinen.esseet || [])) esseet.set(x.id, x);
  tulos.esseet = [...esseet.values()]
    .filter((x) => !poistettu(`essee|${x.id}`, x.aika))
    .sort((a, b) => a.aika - b.aika);

  /* Esseeluonnos on kesken oleva teksti: tuorein versio voittaa. */
  tulos.esseeLuonnokset = { ...(etainen.esseeLuonnokset || {}) };
  for (const [id, oma] of Object.entries(paikallinen.esseeLuonnokset || {})) {
    const toinen = tulos.esseeLuonnokset[id];
    if (!toinen || (oma?.muokattu || 0) >= (toinen?.muokattu || 0)) {
      tulos.esseeLuonnokset[id] = oma;
    }
  }

  const loki = new Map();
  for (const v of (etainen.virheloki || [])) loki.set(`${v.kortti}|${v.aika}`, v);
  for (const v of (paikallinen.virheloki || [])) loki.set(`${v.kortti}|${v.aika}`, v);
  tulos.virheloki = [...loki.values()]
    .sort((a, b) => (b.aika || 0) - (a.aika || 0)).slice(0, 200);

  /* Asetukset ja päivän istuntolaskuri ovat laitekohtaisia: äänivalinta tai
     tämän päivän treenimäärä ei kuulu toiselle koneelle. */
  return tulos;
}

/* Synkronoitava osa: asetukset ja päivälaskuri jätetään pois. */
function synkkaRunko(e) {
  return {
    versio: e.versio,
    kortit: e.kortit,
    virheloki: e.virheloki,
    yoYritykset: e.yoYritykset || [],
    yoKokeet: e.yoKokeet || {},
    yoLuonnokset: e.yoLuonnokset || {},
    yoOmat: e.yoOmat || [],
    yoAikaSek: e.yoAikaSek || 0,
    omatSanat: e.omatSanat || [],
    esseet: e.esseet || [],
    esseeLuonnokset: e.esseeLuonnokset || {},
    aikaloki: e.aikaloki || {},
    aikalokiMuu: e.aikalokiMuu || {},
    muuKello: e.muuKello || null,
    poistetut: e.poistetut || {},
    aikalokiAlkoi: e.aikalokiAlkoi || 0,
  };
}

const synkkaSisalto = (e) => JSON.stringify(synkkaRunko(e));

/* Commit-viesti kertoo mitä tiedostossa on. Sama repo sisältää kolmen
   aineen tiedostot, joten pelkkä "abiappi" ei erottaisi niitä toisistaan. */
function synkkaMuutosTiivistelma() {
  const osat = [];
  const yrityksia = (edistyminen.yoYritykset || []).length;
  const kortteja = Object.keys(edistyminen.kortit || {}).length;
  const sanoja = (edistyminen.omatSanat || []).length;
  if (yrityksia) osat.push(`${yrityksia} yritystä`);
  if (kortteja) osat.push(`${kortteja} korttia`);
  if (sanoja) osat.push(`${sanoja} sanaa korissa`);
  return osat.join(", ") || "ei vielä edistymistä";
}

/* ==========================================================================
   Synkronointi
   ========================================================================== */
function paivitaSynkkaTila(muutos) {
  Object.assign(synkkaTila, muutos);
  if (valilehti === "asetukset") piirraSisalto();
}

async function synkronoi() {
  if (!synkkaValmis()) return;
  if (synkkaAjossa) return synkkaAjossa;

  synkkaAjossa = (async () => {
    paivitaSynkkaTila({ tila: "kaynnissa", virhe: "" });
    try {
      /* Luetaan, yhdistetään, kirjoitetaan. Jos toinen laite ehti kirjoittaa
         välissä, GitHub hylkää vanhentuneen sha:n ja koko kierros tehdään
         kerran uudelleen tuoreella tiedolla. */
      for (let kierros = 0; kierros < 2; kierros++) {
        const etainen = await synkkaHae();
        if (etainen.data) {
          const ennen = synkkaSisalto(edistyminen);
          synkkaTuodaan = true;
          try {
            edistyminen = yhdistaEdistyminen(edistyminen, etainen.data);
            tallenna();
          } finally { synkkaTuodaan = false; }
          /* Piirretään uudelleen vain jos etäältä tuli jotain uutta, eikä
             koskaan kesken kirjoittamisen: näkymän rakentaminen uudelleen
             veisi kirjoituskohdan keskeltä vastausta. Tieto on jo
             muistissa, ja se näkyy seuraavalla piirrolla. */
          const kirjoittaa = ["TEXTAREA", "INPUT"]
            .includes(document.activeElement?.tagName);
          if (synkkaSisalto(edistyminen) !== ennen && !kirjoittaa) piirra();
        }
        if (etainen.data && synkkaSisalto(edistyminen) === JSON.stringify(synkkaRunko(etainen.data))) {
          break;
        }
        const vastaus = await synkkaPyynto("PUT", {
          message: `abiappi/${aine.id}: ${synkkaMuutosTiivistelma()}`,
          content: synkkaBase64(JSON.stringify(synkkaRunko(edistyminen), null, 1)),
          ...(etainen.sha ? { sha: etainen.sha } : {}),
        });
        if ((vastaus.status === 409 || vastaus.status === 422) && kierros === 0) continue;
        if (!vastaus.ok) throw new Error(synkkaVirhe(vastaus.status, await vastaus.text()));
        break;
      }
      synkkaAsetukset.viimeksi[aine.id] = Date.now();
      tallennaSynkkaAsetukset();
      paivitaSynkkaTila({ tila: "valmis", virhe: "", odottaa: false });
    } catch (virhe) {
      const teksti = virhe instanceof Error ? virhe.message : String(virhe);
      paivitaSynkkaTila({
        tila: "virhe",
        virhe: teksti.startsWith("GitHub") || teksti.includes("(")
          ? teksti : `Synkronointi epäonnistui: ${teksti}`,
      });
    } finally { synkkaAjossa = null; }
  })();
  return synkkaAjossa;
}

/* Muutoksen jälkeen odotetaan hetki: kirjoittaessa ei synkronoida joka
   näppäimestä, vaan kun tauko tulee. */
function synkkaMuutos() {
  if (synkkaTuodaan || !synkkaValmis() || !synkkaAsetukset.auto) return;
  synkkaTila.odottaa = true;
  clearTimeout(synkkaAjastin);
  synkkaAjastin = setTimeout(synkronoi, SYNKKA_VIIVE_MS);
}

function synkkaKaynnista() {
  lataaSynkkaAsetukset();
  if (!synkkaValmis() || !synkkaAsetukset.auto) return;
  synkronoi();
  /* Välilehteä vaihdettaessa työ tallennetaan heti, ja palatessa haetaan
     mitä toisella laitteella on sillä välin tehty. */
  document.addEventListener("visibilitychange", () => {
    if (!synkkaValmis() || !synkkaAsetukset.auto) return;
    if (document.visibilityState === "hidden" && synkkaTila.odottaa) synkronoi();
    if (document.visibilityState === "visible"
        && Date.now() - (synkkaAsetukset.viimeksi[aine.id] || 0) > 60000) synkronoi();
  });
  window.addEventListener("online", () => {
    if (synkkaValmis() && synkkaAsetukset.auto) synkronoi();
  });
}

function synkkaSitten(aika) {
  if (!aika) return "ei vielä koskaan";
  const min = Math.round((Date.now() - aika) / 60000);
  if (min < 1) return "juuri nyt";
  if (min < 60) return `${min} min sitten`;
  const tunnit = Math.round(min / 60);
  if (tunnit < 24) return `${tunnit} h sitten`;
  return `${Math.round(tunnit / 24)} pv sitten`;
}

function synkkaTilanTeksti() {
  if (!synkkaValmis()) return aineTeksti("synkkaEiKaytossa", "Ei käytössä");
  if (synkkaTila.tila === "kaynnissa") return "Synkronoidaan…";
  if (synkkaTila.tila === "virhe") return "Synkronointivirhe";
  if (synkkaTila.odottaa) return "Muutoksia odottaa";
  return `Synkronoitu ${synkkaSitten(synkkaAsetukset.viimeksi[aine.id])}`;
}

/* ==========================================================================
   Asetusosio
   ========================================================================== */
function synkkaKenttarivi(otsikko, selite, kentta) {
  const kuori = el("label", "pino-tiivis");
  lisaa(kuori, el("div", null, otsikko));
  if (selite) lisaa(kuori, el("div", "t-pieni haalea", selite));
  lisaa(kuori, kentta);
  return kuori;
}

function synkkaTekstikentta(arvo, paikanpitaja, tyyppi = "text") {
  const kentta = el("input", "kentta");
  kentta.type = tyyppi;
  kentta.value = arvo || "";
  kentta.placeholder = paikanpitaja;
  kentta.spellcheck = false;
  kentta.autocapitalize = "off";
  kentta.autocomplete = "off";
  return kentta;
}

function synkkaAsetussivu() {
  const lohko = osio(aineTeksti("synkka", "Edistyminen toisella laitteella"),
    aineTeksti("synkkaKuvaus",
      "Edistyminen tallentuu tämän selaimen muistiin. Jos haluat saman tiedon "
      + "myös toiselle koneelle, sovellus voi pitää sitä yksityisessä "
      + "GitHub-repossa."));

  const tilarivi = el("div", "synkkatila");
  const pallo = el("span", "synkkapallo");
  pallo.dataset.tila = synkkaValmis() ? synkkaTila.tila : "pois";
  lisaa(tilarivi, pallo);
  lisaa(tilarivi, el("span", "t-pieni", synkkaTilanTeksti()));
  lisaa(lohko, tilarivi);
  if (synkkaTila.virhe) {
    const virhe = el("p", "t-pieni synkkavirhe", synkkaTila.virhe);
    lisaa(lohko, virhe);
  }

  const repo = synkkaTekstikentta(synkkaAsetukset.repo, "kayttaja/abiappi-data");
  lisaa(lohko, synkkaKenttarivi("Repo", aineTeksti("synkkaRepo",
    "Muodossa käyttäjä/repo. Tee siitä yksityinen. Sama repo riittää "
    + "kaikille aineille ja englannin koesisällölle."), repo));

  const token = synkkaTekstikentta(synkkaAsetukset.token, "github_pat_…", "password");
  lisaa(lohko, synkkaKenttarivi("Token", aineTeksti("synkkaToken",
    "Fine-grained token, jolla on oikeus vain tähän repoon."), token));

  lisaa(lohko, kytkinrivi(aineTeksti("synkkaAuto", "Synkronoi automaattisesti"),
    aineTeksti("synkkaAutoKuvaus",
      "Muutokset viedään hetken kuluttua ja haetaan sovellusta avatessa."),
    synkkaAsetukset.auto, (arvo) => {
      synkkaAsetukset.auto = arvo;
      tallennaSynkkaAsetukset();
    }));

  const napit = el("div", "napit");
  const tallennaNappi = nappi(aineTeksti("synkkaTallenna", "Tallenna ja synkronoi nyt"), "ensisijainen", () => {
    synkkaAsetukset.repo = repo.value.trim().replace(/^https?:\/\/github\.com\//, "");
    synkkaAsetukset.token = token.value.trim();
    tallennaSynkkaAsetukset();
    if (!synkkaValmis()) {
      paivitaSynkkaTila({ tila: "pois", virhe: "Repo ja token tarvitaan molemmat." });
      return;
    }
    synkronoi();
  });
  lisaa(napit, tallennaNappi);

  if (synkkaValmis()) {
    lisaa(napit, nappi(aineTeksti("synkkaPois", "Poista käytöstä"), null, () => {
      if (!confirm("Poistetaanko synkronointi käytöstä? Token unohdetaan tästä "
                 + "selaimesta. Edistyminen säilyy sekä täällä että GitHubissa.")) return;
      synkkaAsetukset = { repo: "", token: "", auto: true, viimeksi: {} };
      tallennaSynkkaAsetukset();
      paivitaSynkkaTila({ tila: "pois", virhe: "", odottaa: false });
    }));
  }
  lisaa(lohko, napit);

  const ohje = el("details", "synkkaohje");
  lisaa(ohje, el("summary", "t-pieni", aineTeksti("synkkaOhje", "Miten token tehdään")));
  const askeleet = el("ol", "t-pieni");
  for (const teksti of [
    "Tee GitHubiin uusi yksityinen repo, esimerkiksi abiappi-data.",
    "Avaa Settings → Developer settings → Personal access tokens → Fine-grained tokens.",
    "Only select repositories: valitse se yksi repo.",
    "Repository permissions → Contents: Read and write. Muuta ei tarvita.",
    "Kirjoita repo yllä olevaan kenttään, liitä token ja paina Tallenna ja synkronoi nyt.",
    "Tee sama toisella koneella: sama repo ja sama token.",
  ]) lisaa(askeleet, el("li", null, teksti));
  lisaa(ohje, askeleet);
  lisaa(ohje, el("p", "t-pieni haalea",
    "Token tallentuu vain tämän selaimen muistiin, ei varmuuskopioon, ja se "
    + "lähetetään vain osoitteeseen api.github.com. Koska se pääsee vain tähän "
    + "yhteen repoon, vuotanut token paljastaisi korkeintaan harjoituslokisi. "
    + "Älä käytä tokenia, jolla on oikeuksia muualle."));
  lisaa(lohko, ohje);
  return lohko;
}
