# Menetelmä: englannin pitkän oppimäärän yo-sanasto K2020–S2026

Laadittu 30.11.2026. Tuotos: `englanti.txt` (1 070 sanaa tai ilmausta, UTF-8).

## 1. Koekerrat

Kaikki 14 koekertaa saatiin käsiin, mutta vain osittain (ks. kohta 2). Yhtään koekertaa ei jäänyt kokonaan puuttumaan.

| Koekerta | Koepäivä | Lähde, joka toimi | Muoto | Sanoja listalla |
|---|---|---|---|---|
| K2020 | 20.3.2020 | info.ylioppilastutkinto.fi/hvp/final/2020_k_ea.pdf | PDF | 121 |
| S2020 | 16.9.2020 | info.ylioppilastutkinto.fi/hvp/final/2020_s_ea.pdf | PDF | 82 |
| K2021 | 22.3.2021 | info.ylioppilastutkinto.fi/hvp/final/2021_k_ea.pdf | PDF | 79 |
| S2021 | 17.9.2021 | tiedostot.ylioppilastutkinto.fi/kokeet/2021-09-17_EA_fi/2021_s_ea.pdf | PDF | 124 |
| K2022 | 21.3.2022 | tiedostot.ylioppilastutkinto.fi/kokeet/2022-03-21_EA_fi/grading-instructions.html | HTML | 87 |
| S2022 | 16.9.2022 | …/2022-09-16_EA_fi/grading-instructions.html | HTML | 101 |
| K2023 | 20.3.2023 | …/2023-03-20_EA_fi/grading-instructions.html | HTML | 76 |
| S2023 | 15.9.2023 | …/2023-09-15_EA_fi/grading-instructions.html | HTML | 121 |
| K2024 | 18.3.2024 | …/2024-03-18_EA_fi/grading-instructions.html | HTML | 108 |
| S2024 | 20.9.2024 | …/2024-09-20_EA_fi/grading-instructions.html | HTML | 104 |
| K2025 | 17.3.2025 | …/2025-03-17_EA_fi/grading-instructions.html | HTML | 92 |
| S2025 | 19.9.2025 | …/2025-09-19_EA_fi/grading-instructions.html | HTML | 87 |
| K2026 | 16.3.2026 | …/2026-03-16_EA_fi/grading-instructions.html | HTML | 112 |
| S2026 | 18.9.2026 | …/2026-09-18_EA_fi/grading-instructions.html | HTML | 76 |

Sanoja listalla = kuinka monta lopullisen listan sanaa on peräisin kyseiseltä koekerralta. Sama sana voi olla usean koekerran rivillä.

Koekertojen luettelo ja koepäivät tarkistettiin Yle Abitreenien englannin sivulta (yle.fi/abitreenit/englanti) ja Laran kokoamasta taulukosta (lara.fi/artikkelit/englannin-vanhat-yo-kokeet). Taulukko linkittää jokaisen kokeen Abitreenien sivulle ja YTL:n piirteisiin.

## 2. Mistä aineisto saatiin ja mikä jäi puuttumaan

**Suunniteltu ensisijainen lähde ei toiminut.** Abitreenien koesivut (esim. yle.fi/a/74-20233202) avautuivat, mutta itse kokeiden katseluversiot ja Ylen PDF:t ovat osoitteissa `yle.fi/plus/abitreenit/<vuosi>/<kausi>/englanti_pitka/…`. Ne palauttivat hakutyökalulle virheen (client error). Samoin kävi YTL:n materiaalisivuille (`…/attachments/index.html`), joilla ovat luku- ja kuuntelutekstit. Näitä ei yritetty hakea kiertoteitse.

**Käytetty lähde: YTL:n hyvän vastauksen piirteet** (lopulliset versiot, ylioppilastutkinto.fi). Ne kattavat kaikki neljä osiota ja sisältävät:

- kysymysten tehtävänannot
- monivalintojen **oikeat** vastaukset
- aukkotehtävien vastaukset ja hyväksytyt vaihtoehdot
- sanastotehtävien alleviivatut sanat ja oikeat synonyymit
- virheentunnistustehtävien korjaukset
- osin kuuntelutekstien otteita
- kirjoitelmatehtävien ohjeet

**Puuttuu kaikilta koekerroilta:**

- luetun ymmärtämisen kokonaiset tekstit
- kuuntelutallenteet (vain otteita niistä tehtävistä, joihin vastataan suomeksi)
- monivalintojen **väärät** vaihtoehdot. Siksi luku 9 perustuu oikeisiin vastauksiin, ei kaikkiin vaihtoehtoihin.

**Koekertakohtaiset aukot:**

| Koekerta | Puute |
|---|---|
| K2020, S2020, S2021 | Kirjoitelmatehtävien ohjeet puuttuvat PDF:stä. |
| K2022 | Kirjoitelmatehtävistä vain otsikot. |
| S2020 | Osa vastauksista on pelkkiä kirjaimia tai kuvia. |
| Kaikki paitsi K2021 ja S2026 | Kohteliaisuus- ja repliikkitehtävissä vain "Option A/B/C", ei repliikkien tekstiä. |
| K2026 | Ei synonyymi-, virheentunnistus- eikä repliikkitehtävää. |

**Seuraus:** esiintymismäärät ovat alarajoja. Sana, joka on toistunut kahden kokeen lukuteksteissä mutta ei kummankaan piirteissä, ei näy listalla.

## 3. Miten sanat poimittiin

1. **Poiminta koekerroittain.** Jokainen piirreasiakirja käytiin läpi kokonaan, ja siitä tehtiin taulukko: perusmuoto, sanaluokka, osio (KU/LU/RA/KI), rooli ja määrä kokeessa. Roolit:
   - avain: oikea vastaus, aukon vastaus, sanastotehtävän sana tai korjattava sana
   - kysymys: tehtävänannon sana
   - teksti: tallenneote
   - ohje: kirjoitelmatehtävän ohje

   Sanastotehtävistä kirjattiin sekä alleviivattu sana että sen oikea korvaaja omina riveinään. Poimintaan tuli yhteensä 2 291 riviä ja 1 998 eri sanaa tai ilmausta.
2. **Yhdistäminen.** Rivit yhdistettiin perusmuodon mukaan. Kirjainkoko, *to*-infinitiivin merkki ja brittiläinen/amerikkalainen kirjoitusasu (-ise/-ize) yhdistettiin. Duplikaatit (esim. *end up being* → *end up*, *wellbeing* → *well-being*) yhdistettiin niin, että niiden koevuodet säilyivät.
3. **Esiintymien laskenta.**
   - *Koevuodet* = koekerrat, joiden piirteissä sana esiintyy.
   - *Esiintymiä* = esiintymiskertojen summa kaikilta koekerroilta. Saman kokeen sisäinen määrä on laskettu piirreasiakirjasta.
4. **Mukaanottokriteeri** (tehtävänannon mukaisesti):
   - sana esiintyy vähintään kahdessa koekerrassa, tai
   - se esiintyy kerran mutta on ratkaisun kannalta ratkaiseva (rooli *avain*).

   Tällä rajauksella jäi 1 100 sanaa.
5. **Rajaukset.** Pois jätettiin:
   - englannin 1 000 yleisimmän sanan joukkoon kuuluvat sanat tavallisessa merkityksessään (esim. *change, allow, difficult, probably*)
   - erisnimet, numerot, kirjojen nimet ja pelkät välimerkki- tai heittomerkkikorjaukset
   - samaa tarkoittavat päällekkäiset rivit

   Yleinen sana otettiin mukaan, jos sen merkitys kokeessa on erikoinen (esim. *run* 'pyörittää yritystä', *tell* 'erottaa toisistaan', *league* ilmauksessa *play in a different league*). Näissä on huomautus "erikoismerkitys". Rajausten jälkeen listalle jäi **1 070** sanaa.
6. **Luokittelu.** Ensin sanaluokka (luvut 1–6 ja 9), sen sisällä aihepiiri. Luvun 9 alalukuihin (tunne, luonne, sävy, repliikit) siirrettiin adjektiivit ja ilmaukset, jotka kuvaavat tunnetta, luonnetta tai sävyä tai ovat repliikkejä, eli tyypillisiä monivalintojen vastauksia. Yhdyssanamaiset substantiivi-ilmaukset (*supply chain, root cause*) on sijoitettu substantiiveihin.
7. **Järjestys alaluvun sisällä:** ensin koekertojen määrä (eniten toistuneet ensin), sitten aakkosjärjestys.

## 4. Tiedoston muoto

- Sanarivi: `sana, taivutusmuodot  (luokka)  –  suomennos ★`. Erotin on kaksi välilyöntiä, ajatusviiva (U+2013) ja kaksi välilyöntiä. Tarkistettiin skriptillä, että jokaisella 1 070 sanarivillä on täsmälleen yksi erotin ja ★ rivin lopussa.
- Taivutusmuodot on merkitty vain, kun ne ovat epäsäännölliset:
  - epäsäännölliset verbit, myös fraasiverbeissä (*give up, gave up, given up*)
  - epäsäännölliset monikot (*phenomenon, phenomena*)
  - epäsäännölliset vertailumuodot (*far, further/farther, furthest*)

  Jos epäsäännöllinen verbi ei ole ilmauksen alussa (*be held accountable for*), muodot ovat lisätietorivillä.
- Luokka on sulkeissa vain silloin, kun se tuo tietoa: (fraasiverbi), (idiomi), (epäsäänn.).
- Lisätietorivit on sisennetty neljällä välilyönnillä: Koevuodet, Esiintymiä ja tarvittaessa huomautus, esim. "synonyymitehtävä: X ≈ Y".
- Esimerkkilause on lisätty 55 sanaan, jotka ovat esiintyneet vähintään kolmessa koekerrassa. **Lauseet on kirjoitettu itse.** Ne eivät ole koetekstejä.
- ★ on kaikilla riveillä, koska jokainen sana on poimittu ylioppilaskokeesta.

## 5. Tekijänoikeus

Koetekstejä ei ole kopioitu. Listalla on vain perusmuotoja, suomennoksia ja lyhyitä huomautuksia. Huomautuksissa on muutamia kollokaatioita, esim. *have an impact on*. Esimerkkilauseet ovat omia.

## 6. Työtiedostot

Kansiossa `_tyo/` ovat koekertakohtaiset poimintataulukot (`K2020.tsv` … `S2026.tsv`) sekä yhdistämisen ja luokittelun välivaiheet ja skriptit (`_tyo/merge/`). Niiden avulla laskennan voi tarkistaa tai ajaa uudelleen, kun uusia koekertoja tulee.

## 7. Jos haluat parantaa kattavuutta

Jos saat kokeiden katseluversiot auki selaimessa (yle.fi/plus/abitreenit/…), lukutekstit ja monivalintojen kaikki vaihtoehdot voi lisätä samaan taulukkomuotoon. Silloin "vähintään kahdessa koekerrassa" -kriteeri löytää paljon enemmän toistuvaa sanastoa kuin pelkät piirteet.

---

## Muutos luvun 5 rakenteeseen 2.12.2026

Tämä kuvaus kertoo, missä rakenteessa poiminta tuotettiin. Sovelluksessa
rakenne on sen jälkeen muuttunut yhdessä kohdassa: **luvun 5 alaluku
*5.1 Konnektorit* (17 sanaa) siirrettiin lukuun 7 Sidosteisuus**
merkitysryhmiensä mukaan, ja luku 5 sai nimen *Määrän ilmaukset ja
pikkusanat* (alaluvut 5.1 ja 5.2).

Syy: luku 7 on koulun sidosteisuuslista, ja 5.1 oli täsmälleen samaa
asiaa. Kaksi erillistä kategoriaa samalle ilmiölle olisi jakanut
opiskelun kahtia ilman syytä. Sanat säilyttivät tähtensä ja
esiintymislukunsa, joten yo-alkuperä näkyy edelleen sanakohtaisesti.

Poiminnan voi silti tarkistaa tätä kuvausta vasten: siirretyt 17 sanaa
ovat *despite, moreover, additionally, as such, as well as, even though,
furthermore, in addition, in turn, in view of the fact that, not only …
but also, not to mention, once, otherwise, seeing as, such as, that is*.
