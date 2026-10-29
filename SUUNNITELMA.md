# Abisanakirja – monen aineen rakenne

Sovellus laajenee ruotsista kolmeen aineeseen: **ruotsi**, **matematiikka** ja
myöhemmin **englanti**. Tämä tiedosto kuvaa rakenteen ja rakennusjärjestyksen.
Ruotsin oma kuvaus on `README.md`:ssä, matikan aineisto `matikka/`-kansiossa.

## Lähtötilanne ja reunaehdot

| | |
|---|---|
| `index.html` | 3576 riviä: HTML, CSS ja koko sovelluslogiikka |
| Aineisto | `sanasto.json`, generoitu `lahde/sanasto.txt`:stä |
| Tallennus | `localStorage`, yksi avain: `ruotsi.edistyminen.v1` |
| Julkaistu | <https://kaltsut2.github.io/Abisanakirja/>, Pages haarasta `main` |
| Turvaverkko | tagi `v1.6` – ruotsi sellaisena kuin se oli kokeessa |

Reunaehdot, jotka eivät jousta:

1. **Ruotsin toiminta ei muutu.** Sama `localStorage`-avain, samat välilehdet,
   sama ulkoasu, samat kuusi harjoitustyyppiä.
2. **Ei riippuvuuksia eikä build-vaihetta.** Tavallisia `<script>`-tiedostoja,
   jotka Pages tarjoilee sellaisenaan.
3. **Aineisto repoon.** Matikan sisältö on committoituja tiedostoja, ei
   `localStorage`a, jotta se näkyy kaikilla laitteilla.
4. **Ei pushia ilman lupaa.**

## Kohderakenne

```
index.html      HTML-runko, CSS, <script>-tagit
moottori.js     aineesta riippumaton: tallennus, kuori, istunnot, liike
kaavat.js       LaTeX -> MathML
piirturi.js     lausekkeen jäsennys ja kuvaajan piirto SVG:nä
ruotsi.js       ruotsin moduuli  – sanat, 6 harjoitusta, ääntäminen
matikka.js      matikan moduuli  – säännöt, kaavat, tunnistustehtävät
sanasto.json    ruotsin aineisto (generoitu lahde/sanasto.txt:stä)
matikka.json    matikan aineisto (kirjoitetaan suoraan)
```

Lataus tässä järjestyksessä: moottori, apurit, ainemoduulit.

Tiedostot ladataan tavallisina skripteinä tässä järjestyksessä. Ne jakavat
saman globaalin näkyvyysalueen, joten koodin siirtäminen tiedostosta toiseen
ei muuta sen merkitystä – siksi jako voidaan tehdä ilman toiminnan muutosta.

### Moduulisopimus

Jokainen aine rekisteröi itsensä moottorille:

```js
rekisteroiAine({
  id: "ruotsi",
  nimi: "Ruotsi",
  tallennusavain: "ruotsi.edistyminen.v1",
  aineisto: "sanasto.json",
  oletusValilehti: "teoria",
  valilehdet: [ { id, nimi, kuvake, piirra } ],
  valmistele(data),      // aineisto -> kortit ja hakemistot
  nollaaIstunnot(),      // välilehteä tai ainetta vaihdettaessa
  asetukset(sisus, sulje),   // aineen omat asetusrivit, vapaaehtoinen
});
```

Moottori omistaa: aineen valinnan, `localStorage`n, SM-2-välitoiston, ylä- ja
alapalkin, levyn (asetukset), haun ankkurit, harjoitusistunnon rungon ja
`Jousi`-liikkeen. Se ei tiedä sanoista, kaavoista eikä ääntämisestä.

Aine omistaa: oman aineistonsa muodon, korttien johtamisen, välilehtensä ja
niiden piirron, vastauksen tarkistuksen ja omat harjoitustyyppinsä.

### Aineen valinta

Asetusvalikon ylimmäksi tulee **Aine**-valinta. Valinta talletetaan avaimeen
`abisanakirja.aine`. Jokaisella aineella on oma edistymisavaimensa, joten
ruotsin kortit eivät sekoitu matikan sääntöihin eikä kummankaan edistyminen
katoa ainetta vaihdettaessa.

Välilehdet tulevat aineelta. Ruotsilla niitä on neljä (Opi, Kertaa,
Harjoitukset, Teoria), matikalla aluksi kaksi (Teoria, Harjoitukset).

## Matematiikan moduuli

Pitkä matematiikka (MAA), uusin oppimäärä, koe keväällä 2027.

**Tavoite ei ole laskea monivaiheisia tehtäviä vaihe vaiheelta.** Tavoite on
tunnistaa tilanne ja valita oikea työkalu: mikä laskusääntö, mikä kaava, mikä
määrittelyehto, millä tämä perustellaan. Laskurutiini tulee kertauskurssilta
kuusi kertaa viikossa; tämä sovellus täydentää sitä.

### Aineiston rakenne

Jako on ensisijaisesti **kurssikohtainen** (MAA1, MAA2, …), ja kokoavia
aihepiirejä voi lisätä myöhemmin rinnalle. Sama kaksitasoinen luku/alaluku-
rakenne kuin ruotsissa, joten teorianäkymä ja "Harjoittele"-napit toimivat
muuttumattomina.

Teoriaan tulee ruotsin kielioppilistan kaltainen **sääntö- ja perustelulista**:
ulkoa opeteltavat perustelut, laskusäännöt ja määrittelyehdot.

### Kaavojen esittäminen

Kaavat kirjoitetaan **LaTeXina** – samalla syntaksilla kuin Abitin
matematiikkaruudussa – ja oma muunnin tekee niistä **MathML**ää, jonka Safari
ja Chrome piirtävät natiivisti. Ei kirjastoja. Muunnin tukee vain sitä
osajoukkoa, jota aineisto käyttää: murtoluvut, potenssit, juuret, indeksit,
summat, integraalit, raja-arvot, kreikkalaiset kirjaimet ja vertailumerkit.

### Tehtävätyypit

Nämä eivät ole ruotsin tehtävätyyppien kopioita. Ruotsista periytyy kuori,
ulkoasu ja helppous – ei sisältö eikä toimintatapa.

| Tyyppi | Mitä harjoitellaan |
|---|---|
| Valitse seuraava välivaihe | tunnistaa, mikä askel seuraa ja miksi |
| Valitse oikea määrittelyehto | milloin nimittäjä, juuri tai logaritmi rajoittaa |
| Valitse oikea laskusääntö | mikä sääntö sopii tähän sieventämiseen |
| Yhtälö ↔ kuvaaja | tunnistaa tavallisimmat käyrät ulkoa |
| Perustelu | millä tämä perustellaan kokeessa |

**Monivalinta vain sinne mihin se sopii.** Väärät vaihtoehdot kirjoitetaan
käsin ja ne ovat tyypillisiä virheitä: unohtunut etumerkki, väärin sovellettu
potenssisääntö, huomaamatta jäänyt nollalla jako. Väärän valinnan jälkeen
näytetään, miksi se on väärin.

Kuvaajatehtäviä varten moottoriin tulee pieni **SVG-piirturi**, joka piirtää
funktion kuvaajan annetusta lausekkeesta. Ei kirjastoa.

### Laskin ja kaavakirja

Kokeessa A-osassa on Abicus-laskin ilman symbolilaskentaa ja B-osassa
TI-Nspire sekä GeoGebra. Säännöt ja tehtävät voidaan merkitä sen mukaan,
kumpaan osaan ne kuuluvat, ja B-osan kohdalla voidaan kysyä myös työkalun
valintaa. Kaavat noudattavat MAOLia; vapaasti tarkistettavissa
<https://mafytaulukot.fi>.

## Rakennusjärjestys

| Vaihe | Sisältö | Tila |
|---|---|---|
| 1 | Jako moottoriin ja ainemoduuleihin ilman toiminnan muutosta | ✅ 1.7 |
| 2 | Aineen valinta asetuksiin, `abisanakirja.aine`, matikkamoduuli | ✅ 2.0 |
| 3 | LaTeX → MathML -muunnin ja sen testit | ✅ 2.0 |
| 4 | Matikan teorianäkymä ja aineiston muoto | ✅ 2.0 |
| 5 | Viisi tehtävätyyppiä | ✅ 2.0 |
| 6 | SVG-piirturi ja yhtälö ↔ kuvaaja | ✅ 2.0 |
| 7 | Englannin moduuli – rakenteeltaan ruotsin kaltainen | kesken |

Jokainen vaihe päättyy regressioon ja committiin. Pushataan vasta luvalla.
Testit: `sh tyokalut/testaa.sh`.

## Lähteet

| Mitä | Mistä |
|---|---|
| Kurssijako ja keskeiset sisällöt | Lukion opetussuunnitelman perusteet 2019 (OPH-2263-2019), haettu eperusteet-rajapinnasta; kopio `lahde/maa-moduulit.json` |
| Kaavojen muoto | <https://mafytaulukot.fi> – kaava kirjoitetaan siinä muodossa kuin se siellä on |

Pitkän matematiikan moduulit: MAY1 (yhteinen), MAA2–MAA9 pakollisia,
MAA10–MAA12 valinnaisia. Aineisto rakennetaan kurssi kerrallaan.

Kaikki kurssit on kirjoitettu. Aineisto on tiedostoissa
`tyokalut/kurssit/<kurssi>.py`, yksi tiedosto kurssia kohti.

| Kurssi | Alalukuja | Sääntöjä |
|---|---|---|
| MAY1 Luvut ja yhtälöt | 9 | 25 |
| MAA2 Funktiot ja yhtälöt 1 | 7 | 25 |
| MAA3 Geometria | 7 | 32 |
| MAA4 Analyyttinen geometria ja vektorit | 8 | 32 |
| MAA5 Funktiot ja yhtälöt 2 | 8 | 30 |
| MAA6 Derivaatta | 6 | 29 |
| MAA7 Integraalilaskenta | 6 | 28 |
| MAA8 Tilastot ja todennäköisyys | 8 | 30 |
| MAA9 Talousmatematiikka | 5 | 19 |
| MAA10 3D-geometria | 6 | 21 |
| MAA11 Algoritmit ja lukuteoria | 10 | 26 |
| MAA12 Analyysi ja jatkuva jakauma | 8 | 30 |

Yhteensä 88 alalukua, 327 sääntöä ja 98 tehtävää.

`tyokalut/rakenna_matikka.py` rakentaa `matikka.json`:in. Se on luettavampi
kuin käsin kirjoitettu JSON ja tarkistaa samalla, että jokaisella tehtävällä
on täsmälleen yksi oikea vaihtoehto, olemassa oleva alaluku ja sääntöviite
sekä jokaisella väärällä vaihtoehdolla oma `miksi`.

## Matikan aineiston muoto

`matikka.json` kirjoitetaan käsin. Kaavat ovat LaTeXia; tekstin seassa ne
merkitään dollarimerkein (`$x^2$`).

Luvun sisältökohdat: `kappale`, `valiotsikko`, `saanto`, `esimerkki`,
`huomio`, `lista`. Säännöllä on `id`, jotta tehtävä voi linkittää siihen.

```json
{ "tyyppi": "saanto", "id": "potenssi-tulo", "nimi": "Potenssien tulo",
  "kaava": "a^m \\cdot a^n = a^{m+n}", "ehto": "a \\neq 0",
  "selitys": "Sama kantaluku: eksponentit lasketaan yhteen." }
```

Tehtävä on aina monivalinta. `alaluku` sitoo sen teoriaan, `saanto`
tarjoaa linkin sääntöön, ja jokaisella väärällä vaihtoehdolla on `miksi`:

```json
{ "id": "m-ehto-1", "tyyppi": "maarittelyehto", "alaluku": "6.1 Määrittelyehdot",
  "kaava": "\\frac{1}{x-3}", "saanto": "ehto-nimittaja",
  "perustelu": "Nimittäjä ei saa olla nolla.",
  "vaihtoehdot": [
    { "kaava": "x \\neq 3", "oikein": true },
    { "kaava": "x > 3", "miksi": "Negatiiviset arvot kelpaavat hyvin." } ] }
```

Tehtävätyypit: `maarittelyehto`, `laskusaanto`, `perustelu`, `valivaihe`,
`kuvaaja`. Kuvaajatehtävässä vaihtoehdolla on `kaava`n sijaan `lauseke`
(esim. `"x^2-2"`) ja tehtävällä vapaaehtoinen `ikkuna`.
