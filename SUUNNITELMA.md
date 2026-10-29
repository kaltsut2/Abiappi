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
ruotsi.js       ruotsin moduuli  – sanat, 6 harjoitusta, ääntäminen
matikka.js      matikan moduuli  – säännöt, kaavat, tunnistustehtävät
matikka/*.json  matikan aineisto kursseittain
sanasto.json    ruotsin aineisto
```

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

| Vaihe | Sisältö | Versio |
|---|---|---|
| 1 | **Jako kolmeen tiedostoon ilman toiminnan muutosta.** Sama regressio läpi: Opi, Kertaa, kaikki 6 harjoitusta, Teoria, ★-suodatin, hakutulos → teoria. | 1.7 |
| 2 | Aineen valinta asetuksiin, `abisanakirja.aine`, tyhjä matikkamoduuli | 1.8 |
| 3 | LaTeX → MathML -muunnin ja sen testit | 1.9 |
| 4 | Matikan teorianäkymä ja ensimmäisen kurssin aineisto | 1.10 |
| 5 | Tehtävätyypit yksi kerrallaan, alkaen määrittelyehdoista | 1.11– |
| 6 | SVG-piirturi ja yhtälö ↔ kuvaaja | |
| 7 | Englannin moduuli – rakenteeltaan ruotsin kaltainen | |

Jokainen vaihe päättyy regressioon ja committiin. Pushataan vasta luvalla.
