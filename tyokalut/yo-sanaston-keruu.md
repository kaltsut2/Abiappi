# Yo-sanaston keruu

Ruotsin sanastoon yhdistettiin syyskuussa 2026 vuosien 2020–2026
ylioppilaskokeissa toistuva sanasto (commit `65fc08d`). Lähde oli docx-lista,
jota ei säilytetty, joten **se miten lista tuotettiin katosi** – jäljelle jäi
vain tieto siitä, miten se sulautettiin (README, *Yo-sanasto ja tähtimerkintä*).

Tämä tiedosto on olemassa, jottei niin käy toista kertaa. Alla on prompti,
jolla saman tutkimuksen saa tehtyä mille tahansa kielelle. Kun tutkimus on
tehty, **säilytä tuloslista `lahde/`-kansiossa** – älä sulauta ja heitä pois.

Prompti on kahdessa muodossa. `yo-sanaston-keruu.json` on sama asia
koneluettavana; siinä erotin on kentässä `muoto.erotin` merkki merkiltä, joten
kaksi välilyöntiä ei katoa kopioitaessa.

---

## Prompti

> Kokoa suomalaisen ylioppilaskokeen **englannin pitkän oppimäärän (A-taso)**
> kokeissa toistuva sanasto vuosilta 2020–2026 yhdeksi sanalistaksi.
>
> **Lähteet.** Kokeet ja vastaukset julkaistaan koepäivän jälkeen Ylen
> Abitreeneissä (yle.fi/abitreenit); tarkista myös ylioppilastutkinto.fi.
> Käy läpi sekä kevään että syksyn koe joka vuodelta, eli 14 koekertaa.
> Ota mukaan kaikki osiot: kuullun ymmärtäminen, luetun ymmärtäminen,
> sanaston ja rakenteiden hallinta sekä kirjoitelmatehtävien ohjeistukset.
> **Kirjaa ylös mitkä koekerrat sait käsiisi ja mitkä jäivät puuttumaan.**
> Älä kopioi koetekstejä – tuotos on sanalista, ei koemateriaalia.
>
> **Mitä poimitaan.** Sanat ja ilmaukset, jotka
> 1. esiintyvät vähintään kahdessa eri koekerrassa, **tai**
> 2. esiintyvät kerran mutta ovat tehtävän ratkaisun kannalta ratkaisevia
>    (monivalinnan vastausvaihtoehto, aukkotehtävän kohta, sanastotehtävän
>    kysytty sana).
>
> Jätä pois 1000 yleisintä englannin sanaa, erisnimet ja numerot. Jos sana on
> yleinen mutta sen **merkitys kokeessa on erikoinen** (esim. fraasiverbin osa),
> ota se mukaan ja merkitse se huomautuksella.
>
> **Ryhmittely.** Jaa sanat ensin sanaluokkaan ja sen sisällä aihepiiriin.
> Käytä tätä lukujakoa ja numeroi alaluvut muodossa `1.1`, `1.2`, …:
>
> | Luku | Sisältö |
> |---|---|
> | 1 Verbit | aihepiireittäin (ajattelu, muutos, viestintä, …) |
> | 2 Substantiivit | aihepiireittäin (yhteiskunta, ympäristö, teknologia, …) |
> | 3 Adjektiivit ja adverbit | myös vertailumuodot jos epäsäännölliset |
> | 4 Ilmaukset ja sanonnat | idiomit, kirjoitelman vakiofraasit |
> | 5 Sidesanat ja pikkusanat | konnektorit, määrän ilmaukset |
> | 6 Prepositiot ja fraasiverbit | rektiot ja partikkeliverbit omina alalukuinaan |
> | 9 Monivalintojen vastausvaihtoehdot | tunne, luonne, sävy, repliikit |
>
> **Tuotoksen muoto.** Yksi UTF-8-tekstitiedosto. Jokainen sanarivi:
>
> ```
> sana, taivutusmuodot  (luokka)  –  suomennos ★
> ```
>
> - Erotin on **kaksi välilyöntiä, ajatusviiva, kaksi välilyöntiä**. Yksi
>   välilyönti ei riitä, koska ajatusviiva esiintyy myös sanojen sisällä.
> - Taivutusmuodot vain kun ne eivät ole säännölliset: epäsäännölliset verbit
>   kolmena muotona (`go, went, gone`), epäsäännölliset vertailumuodot
>   (`good, better, best`). Muuten pelkkä perusmuoto.
> - `(luokka)` vain kun se tuo tietoa: `(fraasiverbi)`, `(idiomi)`,
>   `(epäsäänn.)`. Muuten jätä pois sulkeineen.
> - Fraasiverbit ja rektiot kokonaisina: `depend on  –  riippua jostakin`.
> - **Rivin lopussa `★`** merkitsee, että sana kuuluu yo-sanastoon. Merkitse
>   kaikki poimimasi sanat tähdellä.
>
> Luvun ja alaluvun otsikot omille riveilleen ilman erotinta:
>
> ```
> 1 Verbit
>
> 1.1 Ajattelu ja mielipide
> assume  –  olettaa ★
> ```
>
> **Lisätiedot sisennettyinä riveinä** sanan alle, yksi per rivi:
>
> ```
> assume  –  olettaa ★
>     Koevuodet: K2021, S2023, K2026
>     Esiintymiä: 4
>     Vrt. presume – edellyttää vahvempaa näyttöä.
> ```
>
> Esimerkkilause merkitään yhtäsuuruusmerkillä:
> `    We assume you are right. = Oletamme että olet oikeassa.`
>
> **Toimita lopuksi kaksi asiaa:**
> 1. Sanalista yllä kuvatussa muodossa (`englanti.txt`).
> 2. Lyhyt menetelmäkuvaus: mitkä koekerrat käytiin läpi, mistä ne saatiin,
>    miten esiintymät laskettiin, ja mitä rajattiin pois. Tämä on se osa, joka
>    ruotsin kohdalla katosi.

---

## Kun lista on valmis

1. Tallenna se `lahde/englanti.txt`:ksi **ja säilytä menetelmäkuvaus** samassa
   kansiossa.
2. Aja muunnin: `python3 tyokalut/rakenna_englanti.py`.
3. Tarkista varoitukset – muunnin kertoo rivit joita se ei ymmärtänyt.
4. `sh tyokalut/testaa.sh`.

Jos sanastoa yhdistetään olemassa olevaan, noudata README:n osiota
*Yo-sanasto ja tähtimerkintä*: vertailuavain jättää huomiotta artikkelin,
paikanpitäjät, sulkeissa olevan rektion ja taivutusmuodot, jottei synny
duplikaatteja. Jo olemassa oleva sana saa pelkän tähden.
