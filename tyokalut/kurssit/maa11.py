# -*- coding: utf-8 -*-
"""MAA11 Analyysi ja jatkuva jakauma (2 op, valinnainen).

Alalukujen ryhmittely ja järjestys noudattavat Kallen oppimateriaalin
sisällysluetteloa. Tekstit ja esimerkit on kirjoitettu itse.
"""
from .apu import S, K, V, H, L, E, T, K2, M, MIKSI, h, v, oikea, vaara

LUKU = {"otsikko": "MAA11 Analyysi ja jatkuva jakauma", "alaluvut": [

 {"otsikko": "11.1 Paloittain määritelty funktio", "sisalto": [
   K("Funktio on kuvaus, joka liittää jokaiseen määrittelyjoukon alkioon "
     "täsmälleen yhden arvon. Merkintä $f \\colon A \\to B$ kertoo, että funktio "
     "vie joukon $A$ alkioita joukkoon $B$. Lähtöjoukkoa sanotaan "
     "määrittelyjoukoksi ja maalijoukkoa $B$ se joukko, johon arvot kuuluvat."),
   S("maarittelyjoukko", "Määrittelyjoukko", r"M_f",
     selitys="Ne muuttujan arvot, joilla funktion lauseke on olemassa. Nimittäjä, "
             "parillinen juuri ja logaritmi ovat ainoat asiat, jotka sitä "
             "käytännössä rajaavat.",
     milloin="Ensimmäinen asia, joka selvitetään mistä tahansa lausekkeesta."),
   S("arvojoukko", "Arvojoukko", r"A_f",
     selitys="Ne luvut, jotka funktio todella saa arvoikseen. Arvojoukko sisältyy "
             "maalijoukkoon, mutta ne eivät ole sama asia: maalijoukko voi olla "
             "laajempi kuin se, mitä funktio oikeasti saavuttaa.",
     milloin="Kun kysytään, voiko funktio saada tietyn arvon."),
   L("Nimittäjä: $\\frac{1}{g(x)}$ vaatii $g(x) \\neq 0$",
     "Parillinen juuri: $\\sqrt{g(x)}$ vaatii $g(x) \\geq 0$",
     "Logaritmi: $\\ln g(x)$ vaatii $g(x) > 0$"),
   S("joukot-kuvaajasta", "Joukot kuvaajasta",
     selitys="Määrittelyjoukko luetaan vaaka-akselilta: ne kohdat, joiden "
             "yläpuolella tai alapuolella kuvaajaa on. Arvojoukko luetaan "
             "pystyakselilta samalla tavalla.",
     milloin="Kun funktio annetaan kuvana eikä lausekkeena. Tämä on kokeen "
             "tavallisin tapa kysyä joukkoja."),
   V("Paloittain määritelty funktio"),
   K("Useimmat funktiot annetaan yhdellä lausekkeella: $f(x) = x^2$ tarkoittaa "
     "samaa joka puolella lukusuoraa. Aina tämä ei riitä. Jos puhelinliittymä "
     "maksaa kiinteän kuukausimaksun viiteen gigatavuun asti ja sen jälkeen "
     "lisähinnan jokaisesta gigasta, hinta ei noudata yhtä kaavaa vaan kahta: "
     "yhtä ennen rajaa ja toista sen jälkeen."),
   K("Tällaista funktiota sanotaan paloittain määritellyksi. Se ei ole uusi "
     "funktiotyyppi vaan tapa koota funktio useasta lausekkeesta niin, että "
     "jokaisella osavälillä on oma sääntönsä. Määritelmässä kerrotaan sekä "
     "lauseke että se, millä välillä lauseke on voimassa."),
   S("paloittain", "Paloittain määritelty funktio",
     r"f(x) = \begin{cases} f_1(x), & x < a \\ f_2(x), & x \geq a \end{cases}",
     selitys="Aaltosulje kokoaa osat yhdeksi funktioksi. Oikealla puolella "
             "kerrotaan, millä muuttujan arvoilla kukin lauseke on voimassa.",
     milloin="Kun sääntö vaihtuu jossakin kohdassa: hinnoittelu, verotus, "
             "itseisarvo tai mikä tahansa tilanne, jossa ”siihen asti” ja ”sen "
             "jälkeen” käyttäytyvät eri tavoin."),
   K("Rajakohta $a$ kuuluu täsmälleen yhteen palaan. Yllä se kuuluu jälkimmäiseen, "
     "koska ehdossa lukee $x \\geq a$. Jos molemmissa lukisi $\\geq$, funktiolla "
     "olisi kaksi arvoa samassa kohdassa eikä kyseessä olisi funktio lainkaan. Jos "
     "kummassakaan ei lukisi yhtäsuuruutta, funktio ei olisi määritelty kohdassa $a$."),
   S("itseisarvo-paloittain", "Itseisarvo paloittain",
     r"|x| = \begin{cases} x, & x \geq 0 \\ -x, & x < 0 \end{cases}",
     selitys="Tunnetuin paloittain määritelty funktio. Positiiviset luvut jätetään "
             "ennalleen, negatiivisista otetaan vastaluku.",
     milloin="Aina kun lausekkeessa on itseisarvomerkit ja niistä halutaan eroon: "
             "merkit puretaan jakamalla tarkastelu kahteen tapaukseen.",
     viittaa=["itseisarvo"]),
   MIKSI("Miinusmerkki jälkimmäisessä palassa näyttää siltä kuin se tekisi arvosta "
         "negatiivisen, mutta tekee päinvastoin. Kun $x$ on negatiivinen, esimerkiksi "
         "$x = -3$, niin $-x = -(-3) = 3$. Vastaluvun ottaminen kääntää merkin, ja "
         "koska lähdettiin negatiivisesta, lopputulos on positiivinen. Juuri tätä "
         "itseisarvolta halutaan: tulos ei ole koskaan negatiivinen."),
   E(tehtava="Hahmottele funktion kuvaaja, kun $f(x) = x + 1$, kun $x < 1$, ja "
             "$f(x) = x^2$, kun $x \\geq 1$.",
     vaiheet=[
       v("Piirretään suora $y = x+1$ vain siihen asti kun $x < 1$. Kohtaan $x = 1$ "
         "tulee avoin pallo, koska tämä pala ei ulotu sinne asti.",
         r"y = x + 1, \quad x < 1"),
       v("Sitten paraabeli $y = x^2$ alkaen kohdasta $x = 1$. Tähän tulee suljettu "
         "pallo, koska ehdossa on yhtäsuuruus.", r"y = x^2, \quad x \geq 1"),
       v("Kohdassa $x = 1$ ensimmäinen pala lähestyy arvoa 2 ja toinen alkaa "
         "arvosta 1, joten kuvaajassa on hyppy.",
         r"1 + 1 = 2 \quad \text{mutta} \quad 1^2 = 1"),
     ],
     selitys="Hyppy tarkoittaa, ettei funktio ole jatkuva kohdassa $x = 1$."),
   S("kuvaajasta-lausekkeeksi", "Kuvaajasta lausekkeeksi",
     selitys="Jokainen suora pala luetaan erikseen: kulmakerroin kahdesta "
             "pisteestä ja vakiotermi akselin leikkauskohdasta. Lopuksi "
             "kirjoitetaan kumpikin lauseke oman ehtonsa kanssa.",
     milloin="Kun kuvaaja on annettu ja funktio pitää ilmaista algebrallisesti.",
     viittaa=["kulmakerroin", "suora-piste"]),
   H("Paloittain määritellyn funktion arvo lasketaan aina katsomalla ensin, mihin "
     "väliin $x$ kuuluu, ja vasta sitten sijoittamalla sen välin lausekkeeseen. "
     "Yleisin virhe on sijoittaa väärän palan lausekkeeseen."),
 ]},

 {"otsikko": "11.2 Käänteisfunktio", "sisalto": [
   K("Funktio vie luvun toiseksi. Käänteisfunktio tekee saman takaperin: se "
     "palauttaa alkuperäisen luvun. Jos $f$ kertoo kahdella, käänteisfunktio jakaa "
     "kahdella. Jos $f$ on eksponenttifunktio, käänteisfunktio on logaritmi."),
   V("Milloin käänteisfunktio on olemassa"),
   S("kaanteisfunktio-ehto", "Olemassaolon ehto",
     selitys="Käänteisfunktio on olemassa täsmälleen silloin, kun funktio saa "
             "jokaisen arvonsa tasan kerran. Aidosti monotoninen funktio täyttää "
             "tämän aina.",
     milloin="Kun kysytään, onko käänteisfunktiota olemassa. Perustelu kulkee "
             "derivaatan merkin kautta: jos $f'(x) > 0$ kaikkialla, funktio on "
             "aidosti kasvava ja käänteisfunktio on olemassa.",
     viittaa=["aidosti-monotoninen"]),
   H("Jaksollisella funktiolla, kuten sinillä, ei ole käänteisfunktiota: se saa "
     "saman arvon äärettömän monta kertaa. Käänteisfunktio saadaan vasta, kun "
     "määrittelyjoukko rajataan yhteen monotoniseen jaksoon."),
   S("kaanteisfunktio", "Käänteisfunktio", r"f^{-1}(f(x)) = x",
     selitys="Käänteisfunktio kumoaa alkuperäisen funktion vaikutuksen. Se on "
             "olemassa vain, jos funktio on aidosti monotoninen eli joko aidosti "
             "kasvava tai aidosti vähenevä koko määrittelyjoukossaan.",
     milloin="Kun yhtälöstä $y = f(x)$ halutaan ratkaista $x$, tai kun kysytään "
             "onko funktiolla käänteisfunktiota.",
     viittaa=["logaritmifunktio", "eksponenttifunktio"]),
   MIKSI("Miksi monotonisuutta vaaditaan? Käänteisfunktion on oltava funktio, eli "
         "jokaiselle arvolle saa löytyä vain yksi alkuperäinen luku. Paraabeli "
         "$f(x) = x^2$ saa arvon 4 sekä kohdassa $x = 2$ että $x = -2$. "
         "Käänteisfunktion pitäisi palauttaa molemmat, mikä on mahdotonta. "
         "Rajaamalla määrittelyjoukoksi $x \\geq 0$ funktiosta tulee aidosti "
         "kasvava ja käänteisfunktio $\\sqrt{x}$ on olemassa."),
   S("kaanteisfunktio-kuvaaja", "Käänteisfunktion kuvaaja",
     selitys="Käänteisfunktion kuvaaja on alkuperäisen peilikuva suoran $y = x$ "
             "suhteen. Määrittely- ja arvojoukko vaihtavat paikkaa: $M_{f^{-1}} = A_f$ "
             "ja $A_{f^{-1}} = M_f$.",
     milloin="Kun käänteisfunktio pitää hahmotella tai kun halutaan sen "
             "määrittelyjoukko ilman laskemista."),
   E(tehtava="Määritä funktion $f(x) = 2x + 3$ käänteisfunktio.",
     vaiheet=[
       v("Merkitään funktion arvo kirjaimella $y$.", r"y = 2x + 3"),
       v("Ratkaistaan $x$ tästä yhtälöstä.", r"x = \frac{y - 3}{2}"),
       v("Vaihdetaan kirjainten roolit, koska käänteisfunktiossakin muuttuja "
         "merkitään $x$:llä.", r"f^{-1}(x) = \frac{x - 3}{2}"),
     ],
     selitys="Tarkistus: $f^{-1}(f(1)) = f^{-1}(5) = 1$, kuten pitääkin."),
   S("kaanteisfunktion-derivaatta", "Käänteisfunktion derivaatta",
     r"(f^{-1})'(y_0) = \frac{1}{f'(x_0)}", r"y_0 = f(x_0),\ f'(x_0) \neq 0",
     "Käänteisfunktion derivaatta on alkuperäisen derivaatan käänteisluku, mutta "
     "laskettuna eri kohdassa.",
     milloin="Kun käänteisfunktion derivaattaa kysytään eikä käänteisfunktiota "
             "itseään saa ratkaistua lausekkeena.",
     viittaa=["d-yhdistetty"]),
   H("Merkintä $f^{-1}$ ei tarkoita potenssia $-1$ eli käänteislukua. "
     "$f^{-1}(x)$ ja $\\frac{1}{f(x)}$ ovat eri asioita."),
 ]},

 {"otsikko": "11.3 Toispuoleiset raja-arvot ja epäoleellinen raja-arvo", "sisalto": [
   K("Raja-arvo vastaa kysymykseen: mitä kohti funktion arvot menevät, kun "
     "muuttuja lähestyy jotakin kohtaa? Olennaista on, ettei kysymys koske "
     "funktion arvoa siinä kohdassa. Funktio voi olla kyseisessä kohdassa "
     "määrittelemätön ja silti sillä voi olla raja-arvo."),
   S("raja-arvo-maaritelma", "Raja-arvo", r"\lim_{x \to a} f(x) = L",
     selitys="Funktion arvot lähestyvät lukua $L$, kun $x$ lähestyy kohtaa $a$. "
             "Funktion arvo kohdassa $a$ ei vaikuta asiaan.",
     milloin="Kun lauseke menee kohdassa muotoon $\\frac{0}{0}$ tai kun tutkitaan "
             "paloittain määritellyn funktion liitoskohtaa.",
     viittaa=["raja-arvo"]),
   V("Toispuoleiset raja-arvot"),
   K("Liitoskohtaa tutkittaessa on voitava puhua erikseen siitä, mihin funktio on "
     "menossa vasemmalta ja mihin oikealta. Merkintä $x \\to a^-$ tarkoittaa, että "
     "$x$ lähestyy kohtaa $a$ pienemmistä arvoista, ja $x \\to a^+$ suuremmista."),
   S("toispuoleiset", "Toispuoleiset raja-arvot",
     r"\lim_{x \to a^-} f(x) \quad \text{ja} \quad \lim_{x \to a^+} f(x)",
     selitys="Vasemmanpuoleinen ja oikeanpuoleinen raja-arvo. Varsinainen "
             "raja-arvo on olemassa vain, jos molemmat ovat olemassa ja yhtä suuret.",
     milloin="Aina liitoskohdassa ja aina silloin, kun funktio on määritelty eri "
             "tavoin kohdan eri puolilla."),
   MIKSI("Miksi molempia tarvitaan? Jos funktio hyppää, vasemmalta ja oikealta "
         "päädytään eri lukuun. Silloin ei ole mitään yhtä arvoa, jota funktio "
         "lähestyisi, eikä raja-arvoa ole olemassa. Tavallisella funktiolla kuten "
         "$x^2$ molemmat puolet antavat saman luvun, joten erottelua ei tarvita – "
         "siksi se tulee vastaan vasta paloittain määritellyissä funktioissa."),
   S("raja-arvo-kuvasta", "Raja-arvo kuvaajasta",
     selitys="Toispuoleiset raja-arvot luetaan seuraamalla kuvaajaa kohti "
             "tarkastelukohtaa vasemmalta ja oikealta. Avoin pallo kertoo, ettei "
             "funktion arvoa siinä kohdassa ole – raja-arvo voi silti olla.",
     milloin="Kun funktio annetaan kuvana. Kokeen tavallisin raja-arvotehtävä."),
   E(otsikko="Esimerkki: itseisarvolausekkeen raja-arvo",
     tehtava="Tutki, onko funktiolla $f(x) = \\frac{|x|}{x}$ raja-arvoa kohdassa 0.",
     vaiheet=[
       v("Puretaan itseisarvo paloittain. Positiivisella puolella $|x| = x$.",
         r"\frac{|x|}{x} = \frac{x}{x} = 1, \quad x > 0"),
       v("Negatiivisella puolella $|x| = -x$.",
         r"\frac{|x|}{x} = \frac{-x}{x} = -1, \quad x < 0"),
       v("Toispuoleiset raja-arvot ovat eri suuret, joten raja-arvoa ei ole.",
         r"\lim_{x \to 0^-} f(x) = -1 \neq 1 = \lim_{x \to 0^+} f(x)"),
     ],
     selitys="Itseisarvolausekkeen raja-arvo tutkitaan aina purkamalla "
             "itseisarvo ensin paloittain. Suora sijoitus ei kerro mitään."),
   V("Epäoleellinen raja-arvo"),
   K("Joskus funktion arvot eivät lähesty mitään lukua vaan kasvavat tai vähenevät "
     "rajatta. Silloin puhutaan epäoleellisesta raja-arvosta ja merkitään "
     "$\\infty$ tai $-\\infty$. Tämä ei tarkoita, että raja-arvo olisi olemassa "
     "lukuna – merkintä vain kertoo, mihin suuntaan arvot karkaavat."),
   S("epaoleellinen-raja-arvo", "Epäoleellinen raja-arvo",
     r"\lim_{x \to a} f(x) = \infty",
     selitys="Funktion arvot kasvavat rajatta, kun muuttuja lähestyy kohtaa $a$. "
             "Varsinaista raja-arvoa ei ole olemassa.",
     milloin="Rationaalifunktion nimittäjän nollakohdassa, joka ei supistu pois. "
             "Tästä seuraa pystysuora asymptootti.",
     viittaa=["asymptootti-pysty"]),
   E(tehtava="Tutki funktion $f(x) = \\frac{1}{x-2}$ toispuoleisia raja-arvoja "
             "kohdassa $x = 2$.",
     vaiheet=[
       v("Vasemmalta lähestyttäessä nimittäjä on pieni negatiivinen luku, joten "
         "osamäärä on suuri negatiivinen.", r"\lim_{x \to 2^-} \frac{1}{x-2} = -\infty"),
       v("Oikealta nimittäjä on pieni positiivinen luku ja osamäärä kasvaa rajatta.",
         r"\lim_{x \to 2^+} \frac{1}{x-2} = \infty"),
       v("Toispuoleiset raja-arvot eroavat, joten varsinaista raja-arvoa ei ole.",
         r"\lim_{x \to 2} \frac{1}{x-2} \text{ ei ole olemassa}"),
     ],
     selitys="Kohdassa $x = 2$ on pystysuora asymptootti. Merkin päättely "
             "kannattaa tehdä juuri näin: mieti onko nimittäjä pieni positiivinen "
             "vai pieni negatiivinen."),
   S("muoto-a-per-nolla", "Muoto $\\frac{a}{0}$",
     selitys="Jos sijoituksen jälkeen osoittaja on nollasta eroava ja nimittäjä "
             "nolla, raja-arvoa ei ole. Merkki päätellään tutkimalla, onko "
             "nimittäjä pieni positiivinen vai pieni negatiivinen.",
     milloin="Heti sijoituksen jälkeen. Erotuksena muoto $\\frac{0}{0}$, jossa "
             "raja-arvo voi hyvin olla olemassa – silloin lauseke sievennetään."),
   H("Merkintä $\\lim f(x) = \\infty$ on vakiintunut, mutta se tarkoittaa "
     "nimenomaan sitä, ettei raja-arvoa ole olemassa. Ääretön ei ole luku."),
 ]},

 {"otsikko": "11.4 Raja-arvo äärettömyydessä", "sisalto": [
   K("Edellä lähestyttiin jotakin kohtaa. Yhtä hyvin voidaan kysyä, mitä "
     "funktiolle tapahtuu, kun muuttuja itse kasvaa rajatta. Vastaus kertoo "
     "kuvaajan käyttäytymisen kaukana origosta, ja siitä saadaan vaakasuorat "
     "asymptootit."),
   S("raja-arvo-aareton", "Raja-arvo äärettömyydessä", r"\lim_{x \to \infty} f(x)",
     selitys="Mitä arvoa funktio lähestyy, kun muuttuja kasvaa rajatta. "
             "Vastaavasti $x \\to -\\infty$.",
     milloin="Kun tutkitaan kuvaajan käyttäytymistä kaukana tai etsitään "
             "vaakasuoraa asymptoottia.",
     viittaa=["geometrinen-sarja"]),
   V("Perusfunktioiden raja-arvot"),
   K("Rationaalifunktion sääntö nojaa muutamaan perustulokseen, jotka kannattaa "
     "tuntea erikseen. Potenssi kasvaa rajatta, sen käänteisluku menee nollaan, "
     "ja eksponenttifunktion käytös riippuu kantaluvusta."),
   S("potenssi-raja-arvo", "Potenssifunktio",
     r"\lim_{x \to \infty} x^n = \infty \quad \text{ja} \quad \lim_{x \to \infty} \frac{1}{x^n} = 0",
     r"n \in \mathbb{Z}_+",
     "Kun $x \\to -\\infty$, parillinen eksponentti antaa $+\\infty$ ja pariton "
     "$-\\infty$."),
   S("eksponentti-raja-arvo", "Eksponenttifunktio",
     r"a > 1: \lim_{x \to \infty} a^x = \infty, \quad 0 < a < 1: \lim_{x \to \infty} a^x = 0",
     selitys="Kantaluku ratkaisee suunnan. Molemmissa tapauksissa raja-arvo "
             "kohdassa $x \\to -\\infty$ on päinvastainen.",
     milloin="Kun lausekkeessa on eksponenttifunktio ja muuttuja kasvaa rajatta.",
     viittaa=["eksponenttifunktio"]),
   S("juuri-raja-arvo", "Juurilauseke",
     selitys="Juurilausekkeen raja-arvo saadaan usein laventamalla "
             "liittolausekkeella tai supistamalla korkeimmalla potenssilla, "
             "jolloin muoto $\\infty - \\infty$ purkautuu.",
     milloin="Kun lausekkeessa on juuri ja suora sijoitus antaa muodon "
             "$\\infty - \\infty$."),
   V("Rationaalifunktion raja-arvo"),
   K("Rationaalifunktiolla raja-arvo äärettömyydessä ratkeaa pelkästään "
     "vertaamalla osoittajan ja nimittäjän korkeimpia asteita. Vakiotermit ja "
     "alemmat potenssit häviävät merkityksettömiksi, kun muuttuja kasvaa."),
   S("rationaali-raja-arvo", "Rationaalifunktion raja-arvo",
     selitys="Jos osoittajan aste on pienempi, raja-arvo on 0. Jos asteet ovat "
             "samat, raja-arvo on korkeimpien termien kerrointen suhde. Jos "
             "osoittajan aste on suurempi, raja-arvoa ei ole äärellisenä.",
     milloin="Aina kun rationaalifunktiosta kysytään raja-arvoa äärettömyydessä "
             "tai vaakasuoraa asymptoottia."),
   MIKSI("Miksi vain korkeimmat asteet merkitsevät? Kun $x = 1000$, termi $x^2$ on "
         "miljoona ja termi $3x$ on kolmetuhatta eli kolme promillea edellisestä. "
         "Mitä suuremmaksi $x$ kasvaa, sitä pienempi osuus matalammilla termeillä "
         "on – ja raja-arvossa niiden osuus menee nollaan. Saman näkee "
         "supistamalla sekä osoittaja että nimittäjä korkeimmalla potenssilla."),
   E(tehtava="Määritä raja-arvo $\\lim_{x \\to \\infty} \\frac{2x^2 + 3}{x^2 - 1}$.",
     vaiheet=[
       v("Supistetaan osoittaja ja nimittäjä korkeimmalla potenssilla $x^2$.",
         r"\frac{2 + \frac{3}{x^2}}{1 - \frac{1}{x^2}}"),
       v("Kun $x$ kasvaa rajatta, murto-osat lähestyvät nollaa.",
         r"\frac{3}{x^2} \to 0 \quad \text{ja} \quad \frac{1}{x^2} \to 0"),
       v("Jäljelle jää korkeimpien termien kerrointen suhde.", r"\frac{2}{1} = 2"),
     ],
     selitys="Sama tulos saadaan suoraan säännöstä: asteet ovat samat, joten "
             "raja-arvo on kerrointen suhde."),
   S("asymptootti-vaaka", "Vaakasuora asymptootti", r"y = a",
     r"\lim_{x \to \infty} f(x) = a",
     selitys="Suora, jota kuvaaja lähestyy kaukana. Kuvaaja saa leikata "
             "vaakasuoran asymptootin – se ei ole kielletty."),
   S("asymptootti-pysty", "Pystysuora asymptootti", r"x = a",
     selitys="Nimittäjän nollakohta, joka ei supistu pois. Lähestyttäessä sitä "
             "funktion arvot kasvavat tai vähenevät rajatta.",
     milloin="Löytyy ratkaisemalla nimittäjän nollakohdat ja tarkistamalla, "
             "supistuuko tekijä pois.",
     viittaa=["rationaalifunktio"]),
   MIKSI("Asymptootit eivät ole oma käsitteensä vaan pelkkä nimi raja-arvolle. "
         "Pystysuora asymptootti $x = a$ tarkoittaa, että funktiolla on kohdassa "
         "$a$ epäoleellinen raja-arvo. Vaakasuora asymptootti $y = a$ tarkoittaa, "
         "että raja-arvo äärettömyydessä on $a$. Siksi asymptootit löytyvät aina "
         "laskemalla raja-arvoja, ei katsomalla kuvaajaa.",
     otsikko="Asymptootti on raja-arvon toinen nimi"),
   H("Pystysuoraa asymptoottia kuvaaja ei koskaan leikkaa, koska siinä kohdassa "
     "funktiota ei ole määritelty. Vaakasuoran se saa leikata vapaasti."),
 ]},

 {"otsikko": "11.5 Jatkuvuuden ja derivoituvuuden tutkiminen", "sisalto": [
   K("Arkikielessä jatkuva kuvaaja on sellainen, jonka voi piirtää nostamatta "
     "kynää paperista. Täsmällisesti jatkuvuus kohdassa $a$ vaatii kolme asiaa "
     "yhtä aikaa: funktion on oltava määritelty kohdassa $a$, raja-arvon on "
     "oltava olemassa, ja näiden on oltava sama luku."),
   S("epajatkuvuuden-tavat", "Kaksi tapaa olla epäjatkuva",
     selitys="Joko toispuoleiset raja-arvot ovat eri suuret, jolloin raja-arvoa "
             "ei ole lainkaan, tai raja-arvo on olemassa mutta eri kuin funktion "
             "arvo siinä kohdassa.",
     milloin="Kun perustellaan epäjatkuvuutta: kerro kumpi näistä on kyseessä."),
   S("jatkuvuus-liitoskohta", "Jatkuvuus kohdassa",
     r"\lim_{x \to a^-} f(x) = \lim_{x \to a^+} f(x) = f(a)",
     selitys="Kaikkien kolmen on oltava yhtä suuret: vasemmalta tullaan samaan "
             "lukuun kuin oikealta, ja funktion arvo siinä kohdassa on sama.",
     milloin="Ensimmäinen tarkistus aina, kun paloittain määritellystä funktiosta "
             "kysytään jotain liitoskohdassa.",
     viittaa=["jatkuvuus"]),
   E(tehtava="Millä vakion $c$ arvolla funktio on jatkuva, kun $f(x) = x + c$, kun "
             "$x < 2$, ja $f(x) = x^2$, kun $x \\geq 2$?",
     vaiheet=[
       v("Vasemmanpuoleinen raja-arvo tulee ensimmäisestä palasta.",
         r"\lim_{x \to 2^-} (x + c) = 2 + c"),
       v("Oikeanpuoleinen raja-arvo tulee toisesta palasta, ja se on myös "
         "funktion arvo kohdassa 2.", r"\lim_{x \to 2^+} x^2 = 4 = f(2)"),
       v("Jatkuvuus vaatii, että nämä ovat yhtä suuret. Siitä ratkeaa $c$.",
         r"2 + c = 4 \Leftrightarrow c = 2"),
     ],
     selitys="Vakiolla $c = 2$ palat kohtaavat samassa pisteessä eikä hyppyä synny."),
   V("Derivoituvuus"),
   K("Jatkuvuus takaa, ettei kuvaajassa ole hyppyä, mutta ei sitä, että se olisi "
     "sileä. Itseisarvofunktio on hyvä esimerkki: $|x|$ on jatkuva kaikkialla, "
     "mutta origossa siinä on terävä kärki. Vasemmalta tultaessa kulmakerroin on "
     "$-1$ ja oikealta $+1$, joten mitään yhtä tangenttia ei ole olemassa."),
   S("derivoituvuus", "Derivoituvuus liitoskohdassa", r"f'(a^-) = f'(a^+)",
     selitys="Toispuoleiset derivaatat eli vasemmalta ja oikealta mitatut "
             "kulmakertoimet ovat yhtä suuret.",
     milloin="Vasta sen jälkeen, kun jatkuvuus on todettu. Epäjatkuva funktio ei "
             "voi olla derivoituva.",
     viittaa=["derivaatta-kohdassa"]),
   S("derivoituva-jatkuva", "Derivoituvuus ja jatkuvuus",
     selitys="Derivoituva funktio on aina jatkuva, mutta jatkuva funktio ei "
             "välttämättä ole derivoituva. Toinen suunta siis pätee, toinen ei.",
     milloin="Perustelutehtävissä: jos funktio todetaan epäjatkuvaksi, siitä "
             "seuraa suoraan, ettei se ole derivoituva."),
   S("toispuoleinen-derivaatta", "Toispuoleinen derivaatta",
     r"f'(a^-) = \lim_{h \to 0^-} \frac{f(a+h) - f(a)}{h}",
     selitys="Erotusosamäärän toispuoleinen raja-arvo. Oikeanpuoleinen saadaan "
             "vastaavasti rajalla $h \\to 0^+$.",
     milloin="Kun liitoskohdan derivoituvuutta tutkitaan täsmällisesti. "
             "Käytännössä riittää usein derivoida kumpikin pala ja sijoittaa.",
     viittaa=["erotusosamaara"]),
   S("juuri-ei-derivoituva", "Juurifunktio nollassa",
     r"f(x) = \sqrt{x}",
     selitys="Jatkuva kohdassa $x = 0$, mutta ei derivoituva: tangentti on "
             "pystysuora eikä pystysuoralla ole kulmakerrointa.",
     milloin="Toinen vakiovastaesimerkki itseisarvofunktion rinnalla, kun "
             "kysytään jatkuvaa muttei derivoituvaa funktiota.",
     viittaa=["d-juuri"]),
   S("parametrin-ratkaisu", "Parametrin ratkaiseminen",
     selitys="Jos funktiossa on tuntematon vakio ja funktion pitää olla jatkuva "
             "tai derivoituva, ehto antaa yhtälön, josta vakio ratkeaa. "
             "Derivoituvuus vaatii kaksi ehtoa: jatkuvuus ja derivaattojen "
             "yhtäsuuruus, siis kaksi yhtälöä kahdelle tuntemattomalle.",
     milloin="Kun tehtävässä kysytään ”millä vakion arvolla funktio on jatkuva / "
             "derivoituva”."),
   MIKSI("Miksi derivoituvuudesta seuraa jatkuvuus, muttei toisin päin? Derivaatta "
         "on erotusosamäärän raja-arvo. Jos funktio hyppäisi, osoittaja ei "
         "lähestyisi nollaa samalla kun nimittäjä lähestyy sitä, ja osamäärä "
         "kasvaisi rajatta – derivaattaa ei voisi olla olemassa. Toiseen suuntaan "
         "yksi vastaesimerkki riittää: $|x|$ on jatkuva muttei derivoituva nollassa."),
   H("Järjestys on kokeessa tärkeä. Tarkista ensin jatkuvuus, vasta sitten "
     "derivoituvuus. Jos aloitat derivaatoista ja ne sattuvat täsmäämään, vastaus "
     "on silti väärä, jos funktio hyppää liitoskohdassa."),
 ]},

 {"otsikko": "11.6 Jatkuvien ja derivoituvien funktioiden yleisiä ominaisuuksia",
  "sisalto": [
   K("Jatkuvuus ja derivoituvuus eivät ole pelkkiä teknisiä ehtoja. Niistä seuraa "
     "joukko tuloksia, joilla kokeessa perustellaan asioita, joita ei voi laskea: "
     "että yhtälöllä on ratkaisu, että ratkaisuja on tasan yksi, tai että "
     "epäyhtälö pätee kaikilla muuttujan arvoilla. Tämä alaluku kokoaa ne "
     "työkalut."),
   V("Arvojoukon määrittäminen"),
   K("Arvojoukko kertoo, mitä lukuja funktio todella saa arvoikseen. Jatkuvalla "
     "funktiolla se löytyy kulkua tutkimalla: derivaatan nollakohdat kertovat "
     "ääriarvot, ja jatkuvuus takaa, että kaikki väliin jäävät arvot saadaan."),
   S("arvojoukon-maaritys", "Arvojoukko kulkukaavion avulla",
     selitys="Derivoi, etsi derivaatan nollakohdat, laadi kulkukaavio ja laske "
             "funktion arvot ääriarvokohdissa. Jatkuvana funktiona funktio saa "
             "kaikki arvot löydettyjen ääriarvojen väliltä.",
     milloin="Kun kysytään arvojoukkoa tai sitä, voiko funktio saada jonkin "
             "tietyn arvon.",
     viittaa=["merkkikaavio", "aariarvokohta"]),
   MIKSI("Miksi jatkuvuutta tarvitaan arvojoukon päättelyyn? Kulkukaavio kertoo "
         "vain ääriarvot. Se, että funktio saa myös kaikki niiden väliin jäävät "
         "arvot, on jatkuvuuden seuraus: jatkuva funktio ei voi hypätä arvon yli. "
         "Epäjatkuvalla funktiolla arvojoukkoon voi jäädä reikiä."),
   K("Suljetulla välillä tarkastelu on helpompi: ääriarvoehdokkaita ovat "
     "derivaatan nollakohdat **ja** välin päätepisteet. Avoimella tai "
     "rajoittamattomalla välillä on lisäksi tutkittava, mitä funktiolle tapahtuu "
     "välin reunoilla tai äärettömyydessä."),
   S("suurin-pienin-lause", "Ääriarvolause",
     selitys="Suljetulla välillä jatkuva funktio saavuttaa sekä suurimman että "
             "pienimmän arvonsa. Ne löytyvät joko derivaatan nollakohdista tai "
             "välin päätepisteistä.",
     milloin="Kun etsitään suurinta tai pienintä arvoa suljetulla välillä. Lause "
             "takaa, että sellainen ylipäätään on olemassa.",
     viittaa=["suurin-pienin"]),
   E(otsikko="Esimerkki: arvojoukko",
     tehtava="Määritä funktion $f(x) = x^2 - 4x + 1$ arvojoukko.",
     vaiheet=[
       v("Derivoidaan ja etsitään derivaatan nollakohta.",
         r"f'(x) = 2x - 4 = 0 \Leftrightarrow x = 2"),
       v("Kulkukaaviosta: derivaatta vaihtaa merkin miinuksesta plussaksi, joten "
         "kohdassa $x = 2$ on minimi.", r"f(2) = 4 - 8 + 1 = -3"),
       v("Funktio kasvaa rajatta molempiin suuntiin, ja jatkuvana se saa kaikki "
         "arvot minimistä ylöspäin.", r"A_f = [-3, \infty["),
     ],
     selitys="Huomaa perustelun kaksi osaa: kulkukaavio antaa minimin, jatkuvuus "
             "takaa kaikki sitä suuremmat arvot."),
   V("Nollakohtien lukumäärä"),
   K("Kokeen klassinen tehtävä on osoittaa, että yhtälöllä on tasan yksi ratkaisu. "
     "Sitä ei yleensä voi laskea. Vastaus kootaan kahdesta erillisestä "
     "perustelusta: Bolzanon lause antaa **ainakin yhden** nollakohdan ja aito "
     "monotonisuus rajaa niitä **korkeintaan yhteen**. Yhdessä nämä antavat tasan "
     "yhden."),
   S("bolzano", "Bolzanon lause",
     r"f(a)f(b) < 0 \Rightarrow \exists c \in \,]a, b[ \,:\, f(c) = 0",
     selitys="Jos jatkuva funktio saa välin päissä erimerkkiset arvot, sillä on "
             "ainakin yksi nollakohta välin sisällä.",
     milloin="Kun pitää perustella, että ratkaisu on olemassa, vaikka sitä ei "
             "osata laskea. Myös puolitusmenetelmän perustelu.",
     viittaa=["puolitus", "jatkuvuus"]),
   MIKSI("Tulon merkki $f(a)f(b) < 0$ on vain kätevä tapa sanoa, että arvot ovat "
         "erimerkkiset: negatiivinen tulo syntyy täsmälleen silloin, kun toinen "
         "tekijä on positiivinen ja toinen negatiivinen. Jatkuvuutta tarvitaan, "
         "koska epäjatkuva funktio voi hypätä negatiiviselta puolelta "
         "positiiviselle käymättä koskaan nollassa."),
   S("aidosti-monotoninen", "Aito monotonisuus ja nollakohdat",
     r"f'(x) > 0 \text{ kaikilla } x \Rightarrow \text{korkeintaan yksi nollakohta}",
     selitys="Aidosti kasvava tai aidosti vähenevä funktio ei voi palata samaan "
             "arvoon kahdesti, joten nollakohtia on korkeintaan yksi.",
     milloin="Toinen puolisko ”tasan yksi nollakohta” -perustelusta. Osoitetaan "
             "derivaatan merkki vakioksi koko välillä.",
     viittaa=["kasvava", "merkkikaavio"]),
   S("nollakohtien-lukumaara", "Tasan yksi nollakohta",
     selitys="Bolzanon lause antaa ainakin yhden nollakohdan, aito monotonisuus "
             "korkeintaan yhden. Molemmat perustelut tarvitaan – kumpikaan ei "
             "yksin riitä.",
     milloin="Aina kun tehtävässä lukee ”osoita, että yhtälöllä on tasan yksi "
             "ratkaisu”."),
   E(otsikko="Esimerkki: tasan yksi nollakohta",
     tehtava="Osoita, että yhtälöllä $x^3 + x - 1 = 0$ on tasan yksi ratkaisu.",
     vaiheet=[
       v("Merkitään vasen puoli funktioksi. Polynomifunktio on jatkuva ja "
         "derivoituva kaikkialla.", r"f(x) = x^3 + x - 1"),
       v("Ainakin yksi: arvot välin päissä ovat erimerkkiset, joten Bolzanon "
         "lauseen mukaan nollakohta on välissä.",
         r"f(0) = -1 < 0 \quad \text{ja} \quad f(1) = 1 > 0"),
       v("Korkeintaan yksi: derivaatta on aidosti positiivinen kaikkialla, joten "
         "funktio on aidosti kasvava.", r"f'(x) = 3x^2 + 1 > 0"),
       v("Yhdessä nämä antavat vastauksen.",
         r"\text{ainakin yksi} + \text{korkeintaan yksi} = \text{tasan yksi}"),
     ],
     selitys="Huomaa, ettei ratkaisua tarvinnut laskea. Molemmat puoliskot on "
             "kirjoitettava näkyviin – pelkkä Bolzano ei kerro lukumäärää."),
   V("Epäyhtälön todistaminen ääriarvon avulla"),
   K("Jos pitää osoittaa, että $f(x) \\geq 0$ kaikilla muuttujan arvoilla, ei "
     "riitä kokeilla muutamaa lukua. Oikea työkalu on globaali ääriarvo: jos "
     "funktion pienin arvo on ei-negatiivinen, väite pätee kaikkialla."),
   S("epayhtalo-aariarvolla", "Epäyhtälö pienimmän arvon avulla",
     selitys="Etsi derivaatan avulla funktion pienin arvo. Jos se on "
             "ei-negatiivinen, funktio on ei-negatiivinen kaikkialla.",
     milloin="Kun tehtävänä on osoittaa epäyhtälö todeksi kaikilla muuttujan "
             "arvoilla.",
     viittaa=["aariarvokohta"]),
   MIKSI("Miksi pienin arvo riittää? Jos funktio ei missään alita nollaa, se on "
         "kaikkialla vähintään nolla – muuta väite ei vaadikaan. Jatkuvuutta "
         "tarvitaan vielä siihen, että merkki voi vaihtua vain nollakohdassa: "
         "jatkuva funktio ei voi hypätä positiiviselta puolelta negatiiviselle."),
   H("Suljetulla välillä päätepisteet ovat ääriarvoehdokkaita siinä missä "
     "derivaatan nollakohdatkin, ja juuri ne unohtuvat useimmin. Avoimella "
     "välillä taas suurinta arvoa ei välttämättä saavuteta lainkaan: $f(x) = x$ "
     "välillä $]0,1[$ lähestyy ykköstä muttei saavuta sitä."),
 ]},

 {"otsikko": "11.7 Määrätty integraali ja paloittain määritelty funktio", "sisalto": [
   K("Määrätty integraali laskee käyrän alle jäävän pinta-alan. Jos funktio on "
     "paloittain määritelty, integroitava lauseke vaihtuu kesken välin. Silloin "
     "integraalia ei voi laskea yhtenä palana, vaan väli on jaettava "
     "liitoskohdassa osiin ja jokainen osa integroitava omalla lausekkeellaan."),
   S("integraali-paloittain", "Paloittain määritellyn funktion integraali",
     r"\int_a^b f(x) \,\mathrm{d}x = \int_a^c f_1(x) \,\mathrm{d}x + \int_c^b f_2(x) \,\mathrm{d}x",
     r"a < c < b",
     "Väli katkaistaan liitoskohdassa $c$ ja kummallekin osalle käytetään sen "
     "oman palan lauseketta.",
     milloin="Aina kun integroimisväli ylittää kohdan, jossa funktion lauseke "
             "vaihtuu – myös itseisarvoa sisältävissä integraaleissa.",
     viittaa=["int-osittaminen", "paloittain"]),
   MIKSI("Miksi jakaminen on pakollista? Integraalifunktio on eri funktio eri "
         "paloissa. Jos sijoittaisi ylärajan toisen palan integraalifunktioon ja "
         "alarajan samaan, laskettaisiin pinta-alaa funktiolle, joka ei ole se "
         "funktio, jota tehtävässä tarkastellaan. Jako liitoskohdassa on ainoa "
         "tapa saada kumpikin pala laskettua omana itsenään."),
   E(tehtava="Laske $\\int_0^3 f(x) \\,\\mathrm{d}x$, kun $f(x) = x$, kun $x < 1$, "
             "ja $f(x) = 2$, kun $x \\geq 1$.",
     vaiheet=[
       v("Liitoskohta on $x = 1$, joten väli jaetaan siinä.",
         r"\int_0^1 x \,\mathrm{d}x + \int_1^3 2 \,\mathrm{d}x"),
       v("Ensimmäinen osa potenssisäännöllä.",
         r"\sijoitus{0}{1} \frac{x^2}{2} = \frac{1}{2}"),
       v("Toinen osa on suorakaide: vakio kertaa välin pituus.",
         r"\sijoitus{1}{3} 2x = 6 - 2 = 4"),
       v("Osat lasketaan yhteen.", r"\frac{1}{2} + 4 = \frac{9}{2}"),
     ],
     selitys="Jakokohta on aina siellä, missä lauseke vaihtuu – ei siellä, missä "
             "integroimisrajat ovat."),
   S("integraalifunktio-paloittain", "Integraalifunktio paloittain",
     selitys="Kumpikin pala integroidaan erikseen, jolloin syntyy kaksi "
             "integroimisvakiota. Ne sidotaan toisiinsa vaatimalla, että "
             "integraalifunktio on jatkuva liitoskohdassa.",
     milloin="Kun paloittain määritellylle funktiolle pitää muodostaa "
             "integraalifunktio, ei pelkkä määrätty integraali.",
     viittaa=["integroimisvakio", "jatkuvuus-liitoskohta"]),
   S("pinta-ala-osissa", "Pinta-ala osissa",
     selitys="Kun kuvaaja koostuu paloista tai leikkaa $x$-akselin, pinta-ala "
             "lasketaan osa kerrallaan ja osat summataan. Jokaisen osan rajat "
             "haetaan leikkauskohdista.",
     milloin="Aina kun alue ei ole yhtenäinen tai funktio vaihtaa merkkiä.",
     viittaa=["pinta-ala-itseisarvo"]),
   V("Kaaren pituus ja pyörähdyspinta"),
   K("Määrättyä integraalia käytetään myös pituuden ja pinta-alan laskemiseen "
     "kaarevasta käyrästä. Molemmissa kaavoissa esiintyy sama lauseke "
     "$\\sqrt{1 + (f'(x))^2}$, joka on käyrän pienen palan pituus suhteessa "
     "$x$-akselin pätkään."),
   S("kaaren-pituus", "Käyrän kaaren pituus",
     r"s = \int_a^b \sqrt{1 + (f'(x))^2} \,\mathrm{d}x",
     selitys="Derivaattafunktion on oltava jatkuva koko välillä.",
     milloin="Kun kysytään matkaa käyrää pitkin, ei suoraa etäisyyttä.",
     viittaa=["maaratty-integraali"]),
   S("pyorahdyspinta", "Pyörähdyspinnan ala",
     r"A = 2\pi \int_a^b |f(x)| \sqrt{1 + (f'(x))^2} \,\mathrm{d}x",
     selitys="Käyrän pyörähtäessä $x$-akselin ympäri syntyvän vaipan pinta-ala.",
     milloin="Kun kysytään kappaleen pintaa, ei tilavuutta.",
     viittaa=["pyorahdys-vaippa"]),
   MIKSI("Miksi juuri $\\sqrt{1 + (f'(x))^2}$? Pieni pätkä käyrää on lähes suora, "
         "jonka vaakasuora sivu on $\\mathrm{d}x$ ja pystysuora $f'(x)\\,\\mathrm{d}x$. "
         "Pythagoraan lauseella pätkän pituus on "
         "$\\sqrt{1 + (f'(x))^2}\\,\\mathrm{d}x$. Integrointi laskee nämä pätkät yhteen.",
     otsikko="Mistä juurilauseke tulee?"),
   H("Itseisarvointegraalissa jakokohta on lausekkeen nollakohta, ei "
     "itseisarvomerkin paikka. Esimerkiksi $\\int_{-1}^{2} |x| \\,\\mathrm{d}x$ "
     "jaetaan kohdassa $x = 0$."),
 ]},

 {"otsikko": "11.8 Epäoleelliset integraalit", "sisalto": [
   K("Määrätty integraali on tähän asti laskettu äärellisellä välillä funktiosta, "
     "joka on määritelty koko välillä. Kumpikin ehto voi pettää: integroimisväli "
     "voi jatkua äärettömyyteen, tai funktio voi kasvaa rajatta välin päässä. "
     "Tällaista integraalia sanotaan epäoleelliseksi."),
   K("Ratkaisu on sama molemmissa tapauksissa: ongelmallinen raja korvataan "
     "muuttujalla, integraali lasketaan tavalliseen tapaan, ja lopuksi otetaan "
     "raja-arvo. Epäoleellinen integraali ei siis ole uusi laskutoimitus vaan "
     "tavallinen integraali ja raja-arvo peräkkäin."),
   S("epaoleellinen-aareton", "Ääretön integroimisväli",
     r"\int_a^{\infty} f(x) \,\mathrm{d}x = \lim_{b \to \infty} \int_a^b f(x) \,\mathrm{d}x",
     selitys="Yläraja korvataan muuttujalla $b$ ja lopuksi annetaan sen kasvaa "
             "rajatta.",
     milloin="Kun integroimisrajana on $\\infty$ tai $-\\infty$.",
     viittaa=["maaratty-integraali"]),
   S("epaoleellinen-katkos", "Katkos integroimisvälillä",
     r"\int_a^b f(x) \,\mathrm{d}x = \lim_{t \to b^-} \int_a^t f(x) \,\mathrm{d}x",
     selitys="Kun funktio ei ole määritelty välin päätepisteessä, rajaa "
             "lähestytään toispuoleisesti.",
     milloin="Kun integroitava funktio kasvaa rajatta välin reunassa, esimerkiksi "
             "$\\frac{1}{\\sqrt{x}}$ nollassa.",
     viittaa=["toispuoleiset"]),
   S("epaoleellinen-sisalla", "Katkos välin sisällä",
     selitys="Jos funktio kasvaa rajatta jossakin välin sisäpisteessä, "
             "integraali jaetaan siinä kahteen osaan ja kumpikin tutkitaan "
             "erikseen. Koko integraali suppenee vain, jos molemmat osat "
             "suppenevat.",
     milloin="Kun nimittäjän nollakohta osuu integroimisvälin sisään – tätä ei "
             "huomaa ilman määrittelyjoukon tarkistusta.",
     viittaa=["int-osittaminen"]),
   S("suppeneminen", "Suppeneminen ja hajaantuminen",
     selitys="Integraali suppenee, jos raja-arvo on olemassa ja äärellinen. "
             "Muuten se hajaantuu eikä sillä ole arvoa.",
     milloin="Kokeessa kysytään usein juuri tätä: suppeneeko integraali. Vastaus "
             "ratkeaa raja-arvosta, ei integroinnista."),
   E(tehtava="Tutki, suppeneeko integraali $\\int_1^{\\infty} \\frac{1}{x^2} \\,\\mathrm{d}x$.",
     vaiheet=[
       v("Korvataan ääretön yläraja muuttujalla.",
         r"\lim_{b \to \infty} \int_1^b x^{-2} \,\mathrm{d}x"),
       v("Integroidaan potenssisäännöllä ja sijoitetaan rajat.",
         r"\lim_{b \to \infty} \sijoitus{1}{b} \left( -\frac{1}{x} \right) = \lim_{b \to \infty} \left( -\frac{1}{b} + 1 \right)"),
       v("Kun $b$ kasvaa rajatta, $\\frac{1}{b}$ lähestyy nollaa.", r"= 0 + 1 = 1"),
     ],
     selitys="Raja-arvo on äärellinen, joten integraali suppenee ja sen arvo on 1. "
             "Äärettömän pitkän alueen pinta-ala voi siis olla äärellinen."),
   H("Vertailukohdaksi: $\\int_1^{\\infty} \\frac{1}{x} \\,\\mathrm{d}x$ hajaantuu, "
     "koska logaritmi kasvaa rajatta. Pieni ero eksponentissa ratkaisee, "
     "suppeneeko integraali vai ei."),
 ]},

 {"otsikko": "11.9 Tiheysfunktio ja odotusarvo", "sisalto": [
   K("Diskreetissä jakaumassa satunnaismuuttuja saa erillisiä arvoja ja jokaisella "
     "on oma todennäköisyytensä. Jatkuva satunnaismuuttuja voi saada minkä tahansa "
     "arvon väliltä – esimerkiksi ihmisen pituus. Silloin yksittäisen arvon "
     "todennäköisyys on nolla, ja mielekkäitä ovat vain välit."),
   MIKSI("Miksi yksittäisen arvon todennäköisyys on nolla? Jos kysytään "
         "todennäköisyyttä sille, että pituus on tasan 170,000000… cm, "
         "vaihtoehtoja on äärettömän monta ja jokaisen osuus kutistuu nollaan. "
         "Siksi jatkuvassa jakaumassa ei kysytä ”mikä on todennäköisyys arvolle "
         "170” vaan ”mikä on todennäköisyys välille 169,5–170,5”. Tästä seuraa "
         "myös, että $P(X < a)$ ja $P(X \\leq a)$ ovat sama luku."),
   S("tiheysfunktio", "Tiheysfunktio",
     r"f(x) \geq 0, \quad \int_{-\infty}^{\infty} f(x) \,\mathrm{d}x = 1",
     selitys="Tiheysfunktio ei anna todennäköisyyksiä vaan niiden tiheyden. "
             "Todennäköisyys on käyrän alle jäävä pinta-ala, ja koko pinta-ala "
             "on yksi.",
     milloin="Kun tehtävässä annetaan funktio ja kysytään, onko se tiheysfunktio, "
             "tai kun vakio pitää ratkaista niin että kokonaisintegraali on 1.",
     viittaa=["tn-jakauma", "maaratty-integraali"]),
   S("tiheysfunktio-ominaisuudet", "Tiheysfunktion kolme ominaisuutta",
     selitys="1) $f(x) \\geq 0$ kaikilla $x$. 2) Koko integraali on yksi. "
             "3) Todennäköisyys välillä on integraali kyseisen välin yli.",
     milloin="Kun pitää osoittaa, että annettu funktio on tiheysfunktio: "
             "tarkistetaan ensin epänegatiivisuus ja sitten kokonaisintegraali."),
   S("tiheysfunktio-parametri", "Parametrin määrittäminen",
     selitys="Tuntematon vakio ratkaistaan vaatimuksesta, että kokonaisintegraali "
             "on yksi. Lopuksi on vielä tarkistettava, ettei saatu arvo riko "
             "epänegatiivisuutta.",
     milloin="Kun tehtävässä kysytään, millä vakion arvolla funktio on "
             "tiheysfunktio."),
   S("tn-kuvaajasta", "Todennäköisyys kuvaajasta",
     selitys="Kun tiheysfunktion kuvaaja on annettu kuvana, todennäköisyys "
             "saadaan suoraan geometrisen kuvion pinta-alana – usein "
             "suorakulmiona, kolmiona tai puolisuunnikkaana.",
     milloin="Kuvaajatehtävissä: laske pinta-ala geometrisesti äläkä integroi."),
   S("jatkuva-tn", "Todennäköisyys välillä",
     r"P(c \leq X \leq d) = \int_c^d f(x) \,\mathrm{d}x",
     selitys="Todennäköisyys on tiheysfunktion kuvaajan ja $x$-akselin väliin "
             "jäävä pinta-ala kyseisellä välillä.",
     milloin="Kaikissa jatkuvan jakauman todennäköisyyslaskuissa."),
   E(tehtava="Millä vakion $c$ arvolla funktio $f(x) = cx$ välillä $[0, 2]$ ja "
             "nolla muualla on tiheysfunktio?",
     vaiheet=[
       v("Tiheysfunktion kokonaisintegraalin on oltava yksi.",
         r"\int_0^2 cx \,\mathrm{d}x = 1"),
       v("Integroidaan ja sijoitetaan rajat.",
         r"\sijoitus{0}{2} \frac{cx^2}{2} = 2c"),
       v("Ratkaistaan vakio yhtälöstä $2c = 1$.", r"c = \frac{1}{2}"),
     ],
     selitys="Lisäksi on tarkistettava, ettei funktio saa negatiivisia arvoja – "
             "tässä $c > 0$ ja $x \\geq 0$, joten ehto täyttyy."),
   S("jatkuva-odotusarvo", "Odotusarvo",
     r"\mu = \int_{-\infty}^{\infty} x f(x) \,\mathrm{d}x",
     selitys="Diskreetin jakauman summa $\\sum p_i x_i$ muuttuu integraaliksi, "
             "kun arvoja on äärettömän monta. Painotettu keskiarvo, jossa paino "
             "on tiheys.",
     milloin="Kun kysytään jatkuvan jakauman keskimääräistä arvoa.",
     viittaa=["odotusarvo"]),
   S("jatkuva-keskihajonta", "Keskihajonta",
     r"\sigma = \sqrt{\int_{-\infty}^{\infty} (x - \mu)^2 f(x) \,\mathrm{d}x}",
     selitys="Mittaa, kuinka kaukana arvot tyypillisesti ovat odotusarvosta.",
     viittaa=["jakauman-keskihajonta"]),
   H("Tiheysfunktion arvo voi olla suurempi kuin 1 – se ei ole todennäköisyys. "
     "Vain pinta-ala on todennäköisyys, ja se on aina välillä 0 ja 1."),
 ]},

 {"otsikko": "11.10 Kertymäfunktio", "sisalto": [
   K("Tiheysfunktiosta todennäköisyys saadaan integroimalla joka kerta erikseen. "
     "Kertymäfunktio tekee tämän työn etukäteen: se kertoo suoraan, millä "
     "todennäköisyydellä muuttuja jää korkeintaan annettuun arvoon."),
   S("kertymafunktio", "Kertymäfunktio",
     r"F(x) = \int_{-\infty}^{x} f(t) \,\mathrm{d}t",
     selitys="Kertoo todennäköisyyden $P(X \\leq x)$. Kertymäfunktio on "
             "tiheysfunktion integraalifunktio, ja käänteisesti tiheysfunktio on "
             "kertymäfunktion derivaatta.",
     milloin="Kun halutaan ”korkeintaan”-todennäköisyys suoraan, tai kun "
             "taulukosta luetaan valmiita arvoja.",
     viittaa=["integraalifunktio"]),
   MIKSI("Miksi integroimisraja on $-\\infty$? Kertymä tarkoittaa kaikkea, mikä on "
         "kertynyt kyseiseen kohtaan mennessä. Koska jatkuva muuttuja voi "
         "periaatteessa saada minkä tahansa arvon, kertyminen alkaa "
         "äärettömyydestä. Käytännössä alaraja on siellä, mistä tiheysfunktio "
         "lakkaa olemasta nolla."),
   S("kertyma-derivaatta", "Kertymäfunktiosta tiheysfunktioksi", r"F'(x) = f(x)",
     selitys="Tiheysfunktio saadaan kertymäfunktiosta derivoimalla – integroinnin "
             "käänteistoimituksena. Yhteys toimii molempiin suuntiin.",
     milloin="Kun kertymäfunktio on annettu ja tiheysfunktiota kysytään. "
             "Derivointi tehdään paloittain, ja liitoskohtien yksittäiset arvot "
             "eivät vaikuta tulokseen.",
     viittaa=["integraalifunktio"]),
   S("kertyma-muodostus", "Tiheysfunktiosta kertymäfunktioksi",
     selitys="Integroidaan tiheysfunktio alarajasta muuttujaan $x$ asti. Tulos "
             "on paloittain määritelty: nolla ennen jakauman alkua, kasvava "
             "lauseke välillä ja yksi jakauman jälkeen.",
     milloin="Kun kertymäfunktion lauseke pitää muodostaa tiheysfunktiosta."),
   L("$F$ on kasvava: todennäköisyys ei voi vähetä, kun rajaa siirretään oikealle",
     "$F(x) \\to 0$, kun $x \\to -\\infty$ ja $F(x) \\to 1$, kun $x \\to \\infty$",
     "$P(a \\leq X \\leq b) = F(b) - F(a)$",
     "$P(X > a) = 1 - F(a)$"),
   E(tehtava="Satunnaismuuttujan kertymäfunktio on $F(x) = \\frac{x^2}{4}$ välillä "
             "$[0,2]$. Määritä $P(1 \\leq X \\leq 2)$.",
     vaiheet=[
       v("Välin todennäköisyys on kertymien erotus.", r"P(1 \leq X \leq 2) = F(2) - F(1)"),
       v("Sijoitetaan arvot kertymäfunktioon.",
         r"F(2) = \frac{4}{4} = 1, \quad F(1) = \frac{1}{4}"),
       v("Lasketaan erotus.", r"1 - \frac{1}{4} = \frac{3}{4}"),
     ],
     selitys="Kertymäfunktion kanssa ei tarvinnut integroida lainkaan – työ oli "
             "tehty jo valmiiksi."),
   H("Kertymäfunktio antaa aina ”korkeintaan”-todennäköisyyden. Jos kysytään "
     "”vähintään” tai ”yli”, vastaus on $1 - F(a)$."),
 ]},

 {"otsikko": "11.11 Normaalijakauma", "sisalto": [
   K("Normaalijakauma on jatkuvista jakaumista tärkein. Se kuvaa hämmästyttävän "
     "monia luonnossa esiintyviä suureita: pituutta, mittausvirhettä, koetuloksia. "
     "Syy on se, että kun satunnaisuus syntyy monen pienen riippumattoman tekijän "
     "summana, lopputulos asettuu lähes aina normaalijakaumaksi."),
   S("normaalijakauma", "Normaalijakauma", r"X \sim N(\mu, \sigma)",
     selitys="Merkintä kertoo, että muuttuja noudattaa normaalijakaumaa "
             "odotusarvolla $\\mu$ ja keskihajonnalla $\\sigma$.",
     milloin="Kun tehtävässä sanotaan suureen olevan normaalijakautunut.",
     viittaa=["binomijakauma"]),
   S("normaali-tiheysfunktio", "Normaalijakauman tiheysfunktio",
     r"f(x) = \frac{1}{\sigma \sqrt{2\pi}} e^{-\frac{(x-\mu)^2}{2\sigma^2}}",
     selitys="Tätä ei tarvitse muistaa ulkoa eikä integroida käsin. Kaava "
             "kannattaa kuitenkin tunnistaa, koska siitä näkee symmetrian: "
             "eksponentissa on $(x-\\mu)^2$, joka on sama kohdan $\\mu$ "
             "molemmin puolin."),
   V("Kuvaajan muoto"),
   K("Kuvaaja on symmetrinen kellokäyrä. Huippu on odotusarvon $\\mu$ kohdalla, ja "
     "keskihajonta $\\sigma$ määrää leveyden: pieni hajonta tekee käyrästä kapean "
     "ja korkean, suuri hajonta matalan ja leveän. Pinta-ala on aina yksi, joten "
     "leveneminen madaltaa käyrää väistämättä."),
   L("Noin 68 % arvoista on välillä $\\mu \\pm \\sigma$",
     "Noin 95 % arvoista on välillä $\\mu \\pm 2\\sigma$",
     "Noin 99,7 % arvoista on välillä $\\mu \\pm 3\\sigma$"),
   MIKSI("Symmetria on normaalijakauman käytetyin ominaisuus. Koska käyrä on "
         "symmetrinen odotusarvon suhteen, puolet massasta on sen vasemmalla ja "
         "puolet oikealla puolella. Siksi $P(X \\leq \\mu) = 0{,}5$ aina, "
         "riippumatta siitä mitä $\\mu$ ja $\\sigma$ ovat."),
   S("normaali-kaanteinen", "Satunnaismuuttujan arvon selvittäminen",
     selitys="Joskus tunnetaan todennäköisyys ja etsitään sitä vastaava "
             "muuttujan arvo, esimerkiksi raja, jonka alle jää 20 prosenttia. "
             "Taulukosta tai laskimesta haetaan ensin $z$ ja siitä ratkaistaan "
             "$x = \\mu + z\\sigma$.",
     milloin="Kun tehtävässä annetaan prosenttiosuus ja kysytään rajaa – "
             "esimerkiksi ”kuinka paljon vähintään”.",
     viittaa=["normittaminen"]),
   H("Normaalijakauman tiheysfunktiota ei voi integroida alkeisfunktioilla. Juuri "
     "siksi todennäköisyydet luetaan taulukosta tai laskimesta – eikä siksi, että "
     "integrointi olisi liian työlästä."),
 ]},

 {"otsikko": "11.12 Normittaminen", "sisalto": [
   K("Normaalijakaumia on äärettömän monta, yksi jokaiselle odotusarvon ja "
     "keskihajonnan yhdistelmälle. Taulukkoa ei voi tehdä niille kaikille. "
     "Normittaminen muuntaa minkä tahansa niistä samaksi standardijakaumaksi, "
     "jolloin yksi taulukko riittää."),
   S("normitettu", "Normitettu normaalijakauma", r"Z \sim N(0, 1)",
     selitys="Normaalijakauma, jonka odotusarvo on 0 ja keskihajonta 1. Vain "
             "tälle on olemassa taulukko."),
   S("normittaminen", "Normittaminen", r"Z = \frac{X - \mu}{\sigma}",
     selitys="Normitettu arvo kertoo, kuinka monen keskihajonnan päässä "
             "keskiarvosta havainto on. Vähennys siirtää keskikohdan nollaan ja "
             "jako skaalaa hajonnan ykköseksi.",
     milloin="Aina ennen taulukon käyttöä, ja aina kun eri jakaumista tulevia "
             "arvoja vertaillaan keskenään.",
     viittaa=["keskihajonta", "keskiarvo"]),
   MIKSI("Kaava on kaksivaiheinen muunnos. Vähennys $X - \\mu$ siirtää kellokäyrän "
         "huipun nollaan, jolloin odotusarvoksi tulee 0. Jako $\\sigma$:llä "
         "venyttää tai kutistaa käyrän vakioleveyteen, jolloin keskihajonnaksi "
         "tulee 1. Tuloksena on dimensioton luku: se kertoo etäisyyden "
         "keskihajonnoissa, ei senttimetreissä tai kilogrammoissa. Juuri siksi eri "
         "suureista tulevia arvoja voi vertailla vasta normittamisen jälkeen."),
   S("kertymafunktio-phi", "Normitetun jakauman kertymäfunktio",
     r"\Phi(z) = P(Z \leq z)",
     selitys="Taulukosta luettava arvo: todennäköisyys sille, että normitettu "
             "muuttuja jää korkeintaan arvoon $z$.",
     milloin="Taulukko antaa aina ”korkeintaan”-todennäköisyyden. Muut muodot "
             "johdetaan siitä."),
   S("phi-symmetria", "Symmetria", r"\Phi(-z) = 1 - \Phi(z)",
     selitys="Taulukossa on vain positiiviset $z$-arvot. Negatiiviset saadaan "
             "symmetrian avulla.",
     milloin="Kun normitettu arvo on negatiivinen."),
   MIKSI("Symmetriakaava seuraa suoraan kellokäyrän muodosta. Koska käyrä on "
         "symmetrinen nollan suhteen, arvon $-z$ vasemmalle puolelle jäävä "
         "pinta-ala on yhtä suuri kuin arvon $z$ oikealle puolelle jäävä. "
         "Jälkimmäinen on $1 - \\Phi(z)$, koska koko pinta-ala on yksi."),
   V("Eri jakaumien vertailu"),
   K("Normitettu arvo on dimensioton: se kertoo etäisyyden keskihajonnoissa, ei "
     "senttimetreissä tai pisteissä. Juuri siksi se on ainoa tapa verrata "
     "suorituksia, jotka tulevat eri jakaumista. Suurempi $z$ tarkoittaa "
     "parempaa suhteellista sijoitusta riippumatta siitä, mitä mitattiin."),
   S("normitettu-vertailu", "Suoritusten vertailu",
     selitys="Normita molemmat arvot omissa jakaumissaan ja vertaa saatuja "
             "$z$-lukuja. Suurempi $z$ on parempi suhteessa muihin.",
     milloin="Kun kysytään ”kummassa pärjäsi paremmin” ja kokeiden keskiarvot "
             "tai hajonnat eroavat."),
   V("Binomijakauman normaaliapproksimaatio"),
   S("normaaliapproksimaatio", "Binomijakauman approksimointi",
     r"X \sim \text{Bin}(n, p) \approx N\left( np, \sqrt{np(1-p)} \right)",
     selitys="Kun toistoja on paljon, binomijakaumaa voidaan arvioida "
             "normaalijakaumalla, jolla on sama odotusarvo ja keskihajonta. "
             "Approksimaatio tarkentuu toistojen määrän kasvaessa.",
     milloin="Kun binomijakauman toistomäärä on niin suuri, ettei summaa voi "
             "laskea käsin.",
     viittaa=["binomijakauma", "binomi-keskihajonta"]),
   E(tehtava="Pituudet ovat normaalijakautuneita, $\\mu = 170$ cm ja "
             "$\\sigma = 8$ cm. Kuinka suuri osuus on yli 180 cm?",
     vaiheet=[
       v("Normitetaan raja-arvo.", r"z = \frac{180 - 170}{8} = 1{,}25"),
       v("Taulukko antaa osuuden, joka jää arvon alapuolelle.",
         r"\Phi(1{,}25) \approx 0{,}8944"),
       v("Yli jäävä osuus on loput ykkösestä.", r"1 - 0{,}8944 = 0{,}1056"),
     ],
     selitys="Noin 10,6 prosenttia on yli 180 cm. Taulukko antoi "
             "”korkeintaan”-osuuden, ja haluttu suunta saatiin vähentämällä."),
   H("Kaksi tavallista virhettä: taulukon arvo luetaan normittamattomalle luvulle, "
     "tai unohdetaan vähentää ykkösestä, kun kysytään ”yli”. Piirrä kellokäyrä ja "
     "varjosta haluttu alue – se estää molemmat."),
 ]},
]}

TEHTAVAT = [
 T("maa11-ehto-derivoituvuus", "maarittelyehto", "11.5 Jatkuvuuden ja derivoituvuuden tutkiminen",
   "Liitoskohdassa vaaditaan sekä jatkuvuus että toispuoleisten derivaattojen yhtäsuuruus.",
   [oikea(kaava=r"\lim_{x \to a^-} f(x) = \lim_{x \to a^+} f(x) = f(a) \text{ ja } f'(a^-) = f'(a^+)"),
    vaara("Pelkkä jatkuvuus ei riitä: $|x|$ on jatkuva muttei derivoituva nollassa.", kaava=r"\lim_{x \to a^-} f(x) = \lim_{x \to a^+} f(x)"),
    vaara("Derivaattojen yhtäsuuruus ei auta, jos funktio hyppää liitoskohdassa.", kaava=r"f'(a^-) = f'(a^+)"),
    vaara("Funktion arvo yksin ei kerro mitään raja-arvoista.", kaava=r"f(a) \text{ on olemassa}")],
   kysymys="Milloin paloittain määritelty funktio on derivoituva liitoskohdassa $x = a$?",
   saanto="derivoituvuus"),

 T("maa11-perustelu-bolzano", "perustelu", "11.6 Jatkuvien ja derivoituvien funktioiden yleisiä ominaisuuksia",
   "Jatkuva funktio ei voi vaihtaa merkkiä ohittamatta nollaa.",
   [oikea(teksti="Bolzanon lause: jatkuva funktio, joka vaihtaa merkkiä, saa arvon nolla välissä."),
    vaara("Derivaatan nollakohta liittyy ääriarvoihin, ei nollakohdan olemassaoloon.", teksti="Derivaatalla on nollakohta välillä."),
    vaara("Ääriarvolause takaa suurimman ja pienimmän arvon, ei nollakohtaa.", teksti="Ääriarvolause."),
    vaara("Monotonisuus ei ole tarpeen eikä sitä tiedetä.", teksti="Funktio on aidosti kasvava.")],
   kysymys="Funktio $f$ on jatkuva ja $f(1) = -2$, $f(3) = 5$. Millä perustellaan, että sillä on nollakohta välillä $]1,3[$?",
   saanto="bolzano"),

 T("maa11-saanto-normitus", "laskusaanto", "11.12 Normittaminen",
   "Normittaminen vähentää keskiarvon ja jakaa keskihajonnalla.",
   [oikea(kaava=r"Z = \frac{X - \mu}{\sigma}"),
    vaara("Keskihajonta vähennetään vasta jakamisen jälkeen – järjestys on toinen.", kaava=r"Z = \frac{X - \sigma}{\mu}"),
    vaara("Kertominen kasvattaisi hajontaa eikä normittaisi.", kaava=r"Z = (X - \mu)\sigma"),
    vaara("Varianssilla jakaminen antaisi väärän mittakaavan.", kaava=r"Z = \frac{X - \mu}{\sigma^2}")],
   kysymys="Miten normaalijakautunut muuttuja normitetaan?", saanto="normittaminen"),

 T("maa11-saanto-phi", "laskusaanto", "11.12 Normittaminen",
   "Taulukossa on vain positiiviset $z$-arvot, joten negatiiviset käännetään symmetrialla.",
   [oikea(kaava=r"\Phi(-z) = 1 - \Phi(z)"),
    vaara("Merkin vaihto ei riitä: kertymäfunktio ei ole pariton.", kaava=r"\Phi(-z) = -\Phi(z)"),
    vaara("Tämä antaisi aina saman arvon riippumatta merkistä.", kaava=r"\Phi(-z) = \Phi(z)"),
    vaara("Kertymäfunktion arvo ei ole käänteisluku.", kaava=r"\Phi(-z) = \frac{1}{\Phi(z)}")],
   kysymys="Taulukosta löytyy vain $\\Phi(z)$ positiivisille $z$. Miten saadaan $\\Phi(-z)$?",
   saanto="phi-symmetria"),

 T("maa11-valivaihe-rajaarvo", "valivaihe", "11.4 Raja-arvo äärettömyydessä",
   "Samat asteet osoittajassa ja nimittäjässä: raja-arvo on korkeimpien termien kerrointen suhde.",
   [oikea(kaava=r"\lim_{x \to \infty} \frac{2x^2 + 3}{x^2 - 1} = 2"),
    vaara("Vakiotermit häviävät äärettömyydessä eivätkä vaikuta raja-arvoon.", kaava=r"-3"),
    vaara("Raja-arvo on äärellinen, koska asteet ovat samat.", kaava=r"\infty"),
    vaara("Nolla saataisiin vain, jos osoittajan aste olisi pienempi.", kaava=r"0")],
   kysymys="Mikä on raja-arvo?", kaava=r"\lim_{x \to \infty} \frac{2x^2 + 3}{x^2 - 1}",
   saanto="rationaali-raja-arvo"),

 T("maa11-valivaihe-epaoleellinen", "valivaihe", "11.8 Epäoleelliset integraalit",
   "Ääretön raja korvataan muuttujalla ja otetaan raja-arvo.",
   [oikea(kaava=r"\lim_{b \to \infty} \int_1^b \frac{1}{x^2} \,\mathrm{d}x"),
    vaara("Äärettömyyttä ei voi sijoittaa integroimisrajaksi suoraan.", kaava=r"\int_1^{\infty} \frac{1}{x^2} \,\mathrm{d}x = F(\infty) - F(1)"),
    vaara("Raja-arvo otetaan ylärajasta, ei alarajasta.", kaava=r"\lim_{a \to 0} \int_a^1 \frac{1}{x^2} \,\mathrm{d}x"),
    vaara("Derivointi ei ratkaise integraalia.", kaava=r"\mathrm{D} \frac{1}{x^2}")],
   kysymys="Mikä on seuraava välivaihe?", kaava=r"\int_1^{\infty} \frac{1}{x^2} \,\mathrm{d}x",
   saanto="epaoleellinen-aareton"),

 T("maa11-kuvaaja-itseisarvo", "kuvaaja", "11.5 Jatkuvuuden ja derivoituvuuden tutkiminen",
   "Itseisarvofunktio on jatkuva mutta sen kuvaajassa on kärki nollassa.",
   [oikea(lauseke="abs(x)"),
    vaara("Paraabeli on derivoituva kaikkialla, myös nollassa.", lauseke="x^2"),
    vaara("Suora on derivoituva kaikkialla.", lauseke="x"),
    vaara("Neliöjuuri ei ole määritelty negatiivisilla arvoilla.", lauseke="sqrt(x)")],
   kysymys="Mikä kuvaaja on jatkuva muttei derivoituva kohdassa $x = 0$?",
   ikkuna={"x0": -4, "x1": 4, "y0": -1, "y1": 5}, saanto="derivoituva-jatkuva"),
]

TEHTAVAT += [
 K2("maa11-kuvaaja-asymptootti", "11.4 Raja-arvo äärettömyydessä",
    "Mikä kuvaaja vastaa yhtälöä?", r"y = \\frac{1}{x-2}", "1/(x-2)",
    [h("vaaka", -4), h("peilaaX"), h("pysty", 2)],
    "Pystysuora asymptootti on nimittäjän nollakohdassa $x = 2$.",
    ikkuna={"x0": -3, "x1": 7, "y0": -5, "y1": 5}, saanto="asymptootti-pysty"),
]

TEHTAVAT += [
 M("maa11-miten-derivoituvuus", "11.5 Jatkuvuuden ja derivoituvuuden tutkiminen",
   "Tutki, onko paloittain määritelty funktio derivoituva liitoskohdassa $x = 1$.",
   "Derivoituvuus edellyttää ensin jatkuvuutta ja sitten toispuoleisten derivaattojen yhtäsuuruutta.",
   [oikea(teksti="Tarkista ensin jatkuvuus toispuoleisilla raja-arvoilla ja vasta sitten toispuoleisten derivaattojen yhtäsuuruus."),
    vaara("Jatkuvuus ei riitä: $|x|$ on jatkuva muttei derivoituva nollassa.", teksti="Tarkista, että toispuoleiset raja-arvot ovat yhtä suuret."),
    vaara("Jos funktio hyppää liitoskohdassa, derivaattojen vertailu ei auta.", teksti="Derivoi molemmat palat ja vertaa derivaattoja."),
    vaara("Sijoittaminen kertoo funktion arvon muttei derivoituvuudesta.", teksti="Sijoita $x = 1$ molempiin lausekkeisiin ja vertaa tuloksia.")],
   saanto="derivoituvuus"),
 M("maa11-miten-normaali", "11.12 Normittaminen",
   "Pituudet ovat normaalijakautuneita siten, että $\\mu = 170$ cm ja $\\sigma = 8$ cm. Kuinka suuri osuus on yli 180 cm?",
   "Taulukko on tehty normitetulle jakaumalle, joten arvo on ensin normitettava.",
   [oikea(teksti="Normita arvo kaavalla $z = \\frac{x-\\mu}{\\sigma}$ ja lue taulukosta $1 - \\Phi(z)$."),
    vaara("Taulukko antaa osuuden, joka jää arvon alapuolelle – yli jäävä osuus on sen komplementti.", teksti="Normita arvo ja lue taulukosta $\\Phi(z)$."),
    vaara("Taulukkoa ei voi käyttää normittamattomalle arvolle.", teksti="Lue taulukosta suoraan arvoa 180 vastaava kohta."),
    vaara("Erotus senttimetreinä ei ole normitettu arvo.", teksti="Laske erotus $180 - 170$ ja lue taulukosta kohta 10.")],
   saanto="normittaminen"),
]

TEHTAVAT += [
 M("maa11-miten-arvojoukko", "11.6 Jatkuvien ja derivoituvien funktioiden yleisiä ominaisuuksia",
   "Määritä funktion $f(x) = x^2 - 6x + 5$ arvojoukko.",
   "Arvojoukko löytyy kulkukaaviosta: ääriarvo antaa rajan, ja jatkuvuus takaa "
   "kaikki sen toisella puolella olevat arvot.",
   [oikea(teksti="Derivoi, etsi derivaatan nollakohdat, laadi kulkukaavio ja päättele arvojoukko ääriarvosta."),
    vaara("Määrittelyjoukko kertoo sallitut lähtöarvot, ei sitä mitä funktio saa arvoikseen.", teksti="Määritä määrittelyjoukko ja ilmoita se arvojoukkona."),
    vaara("Yksittäiset sijoitukset eivät kerro, mitä kaikkea funktio saa – ja ne jättävät ääriarvon löytymättä.", teksti="Sijoita muutama luku ja kerää saadut arvot joukoksi."),
    vaara("Nollakohdat kertovat missä funktio leikkaa $x$-akselin, eivät arvojoukkoa.", teksti="Ratkaise funktion nollakohdat ja käytä niitä arvojoukon rajoina.")],
   saanto="arvojoukon-maaritys"),
 M("maa11-miten-nollakohdat", "11.6 Jatkuvien ja derivoituvien funktioiden yleisiä ominaisuuksia",
   "Osoita, että yhtälöllä $e^x + x = 2$ on tasan yksi ratkaisu.",
   "”Tasan yksi” vaatii kaksi erillistä perustelua: Bolzano antaa ainakin yhden, "
   "aito monotonisuus korkeintaan yhden.",
   [oikea(teksti="Osoita Bolzanon lauseella ainakin yksi nollakohta ja derivaatan merkillä, että funktio on aidosti monotoninen – siis korkeintaan yksi."),
    vaara("Bolzanon lause kertoo vain, että ratkaisu on olemassa. Se ei rajaa lukumäärää.", teksti="Käytä Bolzanon lausetta ja totea, että ratkaisu on olemassa."),
    vaara("Monotonisuus yksin kertoo korkeintaan yhden, muttei sitä että yksi on olemassa.", teksti="Osoita, että funktio on aidosti kasvava."),
    vaara("Yhtälöä ei saa ratkaistua alkeisfunktioilla, ja tehtävä kysyykin perustelua eikä ratkaisua.", teksti="Ratkaise yhtälö ja laske juurten lukumäärä.")],
   saanto="nollakohtien-lukumaara"),
 M("maa11-miten-epayhtalo", "11.6 Jatkuvien ja derivoituvien funktioiden yleisiä ominaisuuksia",
   "Osoita, että $e^x \\geq x + 1$ kaikilla reaaliluvuilla $x$.",
   "Siirretään kaikki samalle puolelle ja osoitetaan, ettei syntyvä funktio alita nollaa.",
   [oikea(teksti="Tarkastele erotusfunktiota $f(x) = e^x - x - 1$ ja osoita derivaatan avulla, että sen pienin arvo on nolla."),
    vaara("Muutama sijoitus ei todista mitään kaikista reaaliluvuista.", teksti="Sijoita useita lukuja ja totea epäyhtälön pätevän."),
    vaara("Epäyhtälöä ei saa ratkaistua kuten yhtälöä, koska $e^x$ ja $x$ eivät yhdisty.", teksti="Ratkaise epäyhtälö suoraan muuttujan suhteen."),
    vaara("Logaritmi ei ole monotoninen muunnos molemmille puolille, kun oikea puoli voi olla negatiivinen.", teksti="Ota puolittain luonnollinen logaritmi.")],
   saanto="epayhtalo-aariarvolla"),
 M("maa11-miten-paloittain-integraali", "11.7 Määrätty integraali ja paloittain määritelty funktio",
   "Laske $\\int_{-1}^{2} |x| \\,\\mathrm{d}x$.",
   "Itseisarvo vaihtaa lauseketta nollakohdassaan, joten väli on jaettava siinä.",
   [oikea(teksti="Jaa integroimisväli kohdassa $x = 0$ ja integroi kummallakin osalla sen oma lauseke."),
    vaara("Itseisarvomerkkejä ei voi vain jättää pois – negatiivisella puolella lauseke on $-x$.", teksti="Poista itseisarvomerkit ja integroi $x$ koko välillä."),
    vaara("Integraalin tulos ei ole koskaan negatiivinen tässä tilanteessa, mutta merkin kääntäminen jälkikäteen ei korjaa väärää lauseketta.", teksti="Integroi $x$ koko välillä ja ota lopuksi tuloksesta itseisarvo."),
    vaara("Jakokohta on lausekkeen nollakohta, ei integroimisvälin keskipiste.", teksti="Jaa väli keskeltä kohdassa $x = 0{,}5$.")],
   saanto="integraali-paloittain"),
]
