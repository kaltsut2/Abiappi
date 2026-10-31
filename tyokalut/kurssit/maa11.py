# -*- coding: utf-8 -*-
"""MAA11 Analyysi ja jatkuva jakauma (2 op, valinnainen).

Aiheiden jaottelu noudattaa matikka.omaantahtiin.com-sivuston MAA12-kurssin
rakennetta; tekstit ja esimerkit on kirjoitettu itse.
"""
from .apu import S, K, V, H, L, E, T, K2, M, MIKSI, h, v, oikea, vaara

LUKU = {"otsikko": "MAA11 Analyysi ja jatkuva jakauma", "alaluvut": [

 {"otsikko": "11.1 Määrittely- ja arvojoukko", "sisalto": [
   K("Funktio on sääntö, joka liittää jokaiseen sallittuun lähtöarvoon täsmälleen "
     "yhden tuloksen. Kaksi joukkoa määrää, mitä funktio oikeastaan on: mistä "
     "luvuista se saa lähteä ja mitä lukuja se voi tuottaa."),
   S("maarittelyjoukko", "Määrittelyjoukko", r"M_f",
     selitys="Ne muuttujan arvot, joilla funktion lauseke on olemassa. Usein "
             "kaikki reaaliluvut, mutta nimittäjä, parillinen juuri ja logaritmi "
             "rajaavat joukkoa.",
     milloin="Ensimmäinen asia, joka selvitetään mistä tahansa lausekkeesta. "
             "Ilman sitä ratkaisujen joukossa voi olla lukuja, joilla funktiota "
             "ei ole edes olemassa."),
   S("arvojoukko", "Arvojoukko", r"A_f",
     selitys="Ne luvut, jotka funktio todella saa arvoikseen, kun muuttuja käy "
             "läpi koko määrittelyjoukon.",
     milloin="Kun kysytään, voiko funktio saada tietyn arvon, tai kun etsitään "
             "suurinta ja pienintä arvoa."),
   V("Kolme rajoittajaa"),
   K("Määrittelyjoukkoa kaventaa käytännössä vain kolme asiaa, ja ne kannattaa "
     "osata ulkoa. Nimittäjä ei saa olla nolla, parillisen juuren alla oleva "
     "lauseke ei saa olla negatiivinen, ja logaritmin sisus on oltava aidosti "
     "positiivinen."),
   L("Nimittäjä: $\\frac{1}{g(x)}$ vaatii $g(x) \\neq 0$",
     "Parillinen juuri: $\\sqrt{g(x)}$ vaatii $g(x) \\geq 0$",
     "Logaritmi: $\\ln g(x)$ vaatii $g(x) > 0$"),
   MIKSI("Miksi juuri nolla kelpaa juurelle muttei logaritmille? Neliöjuuri kysyy, "
         "mikä luku toiseen korotettuna antaa sisuksen – ja $0^2 = 0$, joten "
         "$\\sqrt{0} = 0$ on aivan kelvollinen. Logaritmi taas kysyy, mihin "
         "potenssiin kantaluku korotetaan. Mikään potenssi ei tuota nollaa, koska "
         "$a^x$ on aina aidosti positiivinen. Siksi logaritmin sisus ei saa "
         "yltää nollaan asti.",
     otsikko="Miksi juuressa ja logaritmissa on eri ehto?"),
   E(tehtava="Määritä funktion $f(x) = \\frac{\\sqrt{x-1}}{x-4}$ määrittelyjoukko.",
     vaiheet=[
       v("Juuri vaatii, ettei sisus ole negatiivinen.", r"x - 1 \geq 0 \Leftrightarrow x \geq 1"),
       v("Nimittäjä ei saa olla nolla.", r"x - 4 \neq 0 \Leftrightarrow x \neq 4"),
       v("Molempien on oltava voimassa yhtä aikaa, joten ehdot yhdistetään.",
         r"M_f = \{ x \in \mathbb{R} : x \geq 1 \text{ ja } x \neq 4 \}"),
     ],
     selitys="Huomaa, että luku 4 on muuten sallitulla alueella mutta putoaa pois "
             "nimittäjän takia. Määrittelyjoukkoon voi siis jäädä reikä."),
   H("Kun lausekkeessa on useampi rajoittaja, ehdot yhdistetään sanalla **ja**, "
     "eivät sanalla tai. Jokaisen ehdon on toteuduttava samanaikaisesti."),
 ]},

 {"otsikko": "11.2 Paloittain määritelty funktio", "sisalto": [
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
         "pallo, koska ehdossa on yhtäsuuruus.",
         r"y = x^2, \quad x \geq 1"),
       v("Kohdassa $x = 1$ ensimmäinen pala lähestyy arvoa 2 ja toinen alkaa "
         "arvosta 1. Kuvaajassa on siis hyppy.",
         r"1 + 1 = 2 \quad \text{mutta} \quad 1^2 = 1"),
     ],
     selitys="Hyppy tarkoittaa, ettei funktio ole jatkuva kohdassa $x = 1$. Juuri "
             "tätä seuraava alaluku tutkii."),
   H("Paloittain määritellyn funktion arvo lasketaan aina katsomalla ensin, mihin "
     "väliin $x$ kuuluu, ja vasta sitten sijoittamalla sen välin lausekkeeseen. "
     "Yleisin virhe on sijoittaa väärän palan lausekkeeseen."),
 ]},

 {"otsikko": "11.3 Raja-arvo ja jatkuvuus", "sisalto": [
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
   V("Jatkuvuus"),
   K("Arkikielessä jatkuva kuvaaja on sellainen, jonka voi piirtää nostamatta "
     "kynää paperista. Täsmällisesti jatkuvuus kohdassa $a$ vaatii kolme asiaa "
     "yhtä aikaa: funktion on oltava määritelty kohdassa $a$, raja-arvon on "
     "oltava olemassa, ja näiden on oltava sama luku."),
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
       v("Oikeanpuoleinen raja-arvo tulee toisesta palasta, ja se on myös funktion "
         "arvo kohdassa 2.", r"\lim_{x \to 2^+} x^2 = 4 = f(2)"),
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
   MIKSI("Miksi derivoituvuudesta seuraa jatkuvuus, muttei toisin päin? Derivaatta "
         "on erotusosamäärän raja-arvo. Jos funktio hyppäisi, osoittaja ei "
         "lähestyisi nollaa samalla kun nimittäjä lähestyy sitä, ja osamäärä "
         "kasvaisi rajatta – derivaattaa ei voisi olla olemassa. Toiseen suuntaan "
         "yksi vastaesimerkki riittää: $|x|$ on jatkuva muttei derivoituva nollassa."),
   H("Järjestys on kokeessa tärkeä. Tarkista ensin jatkuvuus, vasta sitten "
     "derivoituvuus. Jos aloitat derivaatoista ja ne sattuvat täsmäämään, vastaus "
     "on silti väärä, jos funktio hyppää liitoskohdassa."),
 ]},

 {"otsikko": "11.4 Derivoituvien ja jatkuvien funktioiden ominaisuuksia", "sisalto": [
   K("Jatkuvuus ei ole pelkkä tekninen ehto. Siitä seuraa kaksi tulosta, jotka "
     "ovat kokeessa jatkuvasti käytössä perusteluina. Molemmat kuulostavat "
     "itsestään selviltä, ja juuri siksi ne kannattaa muistaa nimeltä: "
     "nimeltä mainittu lause on pätevä perustelu, mutuntuntuma ei."),
   S("bolzano", "Bolzanon lause",
     r"f(a)f(b) < 0 \Rightarrow \exists c \in \,]a, b[ \,:\, f(c) = 0",
     selitys="Jos jatkuva funktio saa välin päissä erimerkkiset arvot, sillä on "
             "nollakohta jossakin välin sisällä.",
     milloin="Kun pitää perustella, että yhtälöllä on ratkaisu, vaikka sitä ei "
             "osata laskea. Myös puolitusmenetelmän perustelu.",
     viittaa=["puolitus", "jatkuvuus"]),
   MIKSI("Tulon merkki $f(a)f(b) < 0$ on vain kätevä tapa sanoa, että arvot ovat "
         "erimerkkiset: negatiivinen tulo syntyy täsmälleen silloin, kun toinen "
         "tekijä on positiivinen ja toinen negatiivinen. Jatkuvuutta tarvitaan, "
         "koska epäjatkuva funktio voi hypätä negatiiviselta puolelta "
         "positiiviselle käymättä koskaan nollassa."),
   E(tehtava="Osoita, että yhtälöllä $x^3 + x - 1 = 0$ on ratkaisu välillä $]0, 1[$.",
     vaiheet=[
       v("Merkitään vasen puoli funktioksi. Polynomifunktio on jatkuva kaikkialla, "
         "joten Bolzanon lauseen ehto täyttyy.", r"f(x) = x^3 + x - 1"),
       v("Lasketaan arvot välin päissä.", r"f(0) = -1 \quad \text{ja} \quad f(1) = 1"),
       v("Arvot ovat erimerkkiset, joten tulo on negatiivinen ja nollakohta on "
         "välissä.", r"f(0)f(1) = -1 < 0"),
     ],
     selitys="Huomaa, ettei ratkaisua tarvinnut laskea. Lause kertoo, että se on "
             "olemassa – ja juuri sitä tehtävässä kysyttiin."),
   S("suurin-pienin-lause", "Ääriarvolause",
     selitys="Suljetulla välillä jatkuva funktio saavuttaa sekä suurimman että "
             "pienimmän arvonsa. Ne löytyvät joko derivaatan nollakohdista tai "
             "välin päätepisteistä.",
     milloin="Kun etsitään suurinta tai pienintä arvoa suljetulla välillä. Lause "
             "takaa, että sellainen ylipäätään on olemassa.",
     viittaa=["aariarvokohta", "suurin-pienin"]),
   H("Molemmat lauseet vaativat jatkuvuutta ja ääriarvolause lisäksi suljetun "
     "välin. Avoimella välillä suurinta arvoa ei välttämättä saavuteta: funktio "
     "$f(x) = x$ välillä $]0,1[$ lähestyy ykköstä muttei saavuta sitä."),
 ]},

 {"otsikko": "11.5 Käänteisfunktio", "sisalto": [
   K("Funktio vie luvun toiseksi. Käänteisfunktio tekee saman takaperin: se "
     "palauttaa alkuperäisen luvun. Jos $f$ kertoo kahdella, käänteisfunktio "
     "jakaa kahdella. Jos $f$ on eksponenttifunktio, käänteisfunktio on logaritmi."),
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
             "suhteen. Määrittely- ja arvojoukko vaihtavat paikkaa.",
     milloin="Kun käänteisfunktio pitää hahmotella tai kun halutaan nähdä sen "
             "määrittelyjoukko ilman laskemista."),
   E(tehtava="Määritä funktion $f(x) = 2x + 3$ käänteisfunktio.",
     vaiheet=[
       v("Merkitään funktion arvo kirjaimella $y$.", r"y = 2x + 3"),
       v("Ratkaistaan $x$ tästä yhtälöstä.", r"x = \frac{y - 3}{2}"),
       v("Vaihdetaan kirjainten roolit, koska käänteisfunktiossakin muuttuja on "
         "tapana merkitä $x$:llä.", r"f^{-1}(x) = \frac{x - 3}{2}"),
     ],
     selitys="Tarkistus: $f^{-1}(f(1)) = f^{-1}(5) = 1$, kuten pitääkin."),
   S("kaanteisfunktion-derivaatta", "Käänteisfunktion derivaatta",
     r"(f^{-1})'(y_0) = \frac{1}{f'(x_0)}", r"y_0 = f(x_0),\ f'(x_0) \neq 0",
     "Käänteisfunktion derivaatta on alkuperäisen derivaatan käänteisluku – "
     "mutta laskettuna eri kohdassa.",
     milloin="Kun käänteisfunktion derivaattaa kysytään eikä käänteisfunktiota "
             "itseään saa ratkaistua lausekkeena.",
     viittaa=["d-yhdistetty"]),
   H("Merkintä $f^{-1}$ ei tarkoita potenssia $-1$ eli käänteislukua. "
     "$f^{-1}(x)$ ja $\\frac{1}{f(x)}$ ovat eri asioita."),
 ]},

 {"otsikko": "11.6 Raja-arvot äärettömyydessä", "sisalto": [
   K("Tähän asti raja-arvossa on lähestytty jotakin lukua. Yhtä hyvin voidaan "
     "kysyä, mitä funktiolle tapahtuu, kun muuttuja kasvaa rajatta. Vastaus "
     "kertoo kuvaajan käyttäytymisen kaukana origosta – ja siitä saadaan "
     "asymptootit."),
   S("raja-arvo-aareton", "Raja-arvo äärettömyydessä", r"\lim_{x \to \infty} f(x)",
     selitys="Mitä arvoa funktio lähestyy, kun muuttuja kasvaa rajatta. "
             "Vastaavasti $x \\to -\\infty$.",
     milloin="Kun tutkitaan kuvaajan käyttäytymistä kaukana tai etsitään "
             "vaakasuoraa asymptoottia.",
     viittaa=["geometrinen-sarja"]),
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
         "miljoona ja termi $3x$ on kolmetuhatta. Jälkimmäinen on kolme promillea "
         "edellisestä. Mitä suuremmaksi $x$ kasvaa, sitä pienempi osuus matalammilla "
         "termeillä on – ja raja-arvossa niiden osuus menee nollaan. Tämän näkee "
         "myös supistamalla sekä osoittaja että nimittäjä korkeimmalla potenssilla."),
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
   S("asymptootti-vaaka", "Vaakasuora asymptootti", r"y = a", r"\lim_{x \to \infty} f(x) = a",
     selitys="Suora, jota kuvaaja lähestyy kaukana. Kuvaaja saa leikata "
             "vaakasuoran asymptootin – se ei ole kielletty."),
   S("asymptootti-pysty", "Pystysuora asymptootti", r"x = a",
     selitys="Nimittäjän nollakohta, joka ei supistu pois. Lähestyttäessä sitä "
             "funktion arvot kasvavat tai vähenevät rajatta.",
     milloin="Löytyy ratkaisemalla nimittäjän nollakohdat ja tarkistamalla, "
             "supistuuko tekijä pois.",
     viittaa=["rationaalifunktio"]),
   H("Pystysuoraa asymptoottia kuvaaja ei koskaan leikkaa, koska siinä kohdassa "
     "funktiota ei ole määritelty. Vaakasuoran se saa leikata vapaasti."),
 ]},

 {"otsikko": "11.7 Epäoleelliset integraalit", "sisalto": [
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
             "$\\frac{1}{\\sqrt{x}}$ nollassa."),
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
         r"\lim_{b \to \infty} \left[ -\frac{1}{x} \right]_1^b = \lim_{b \to \infty} \left( -\frac{1}{b} + 1 \right)"),
       v("Kun $b$ kasvaa rajatta, $\\frac{1}{b}$ lähestyy nollaa.", r"= 0 + 1 = 1"),
     ],
     selitys="Raja-arvo on äärellinen, joten integraali suppenee ja sen arvo on 1. "
             "Äärettömän pitkän alueen pinta-ala voi siis olla äärellinen – se on "
             "tämän aiheen yllättävin tulos."),
   H("Vertailukohdaksi: $\\int_1^{\\infty} \\frac{1}{x} \\,\\mathrm{d}x$ hajaantuu, "
     "koska logaritmi kasvaa rajatta. Pieni ero eksponentissa ratkaisee, "
     "suppeneeko integraali vai ei."),
 ]},

 {"otsikko": "11.8 Jatkuva todennäköisyysjakauma", "sisalto": [
   K("Diskreetissä jakaumassa satunnaismuuttuja saa erillisiä arvoja ja jokaisella "
     "on oma todennäköisyytensä. Jatkuva satunnaismuuttuja voi saada minkä tahansa "
     "arvon väliltä – esimerkiksi ihmisen pituus. Silloin yksittäisen arvon "
     "todennäköisyys on nolla, ja mielekkäitä ovat vain välit."),
   MIKSI("Miksi yksittäisen arvon todennäköisyys on nolla? Jos kysytään "
         "todennäköisyyttä sille, että pituus on tasan 170,000000... cm, "
         "vaihtoehtoja on äärettömän monta ja jokaisen osuus kutistuu nollaan. "
         "Siksi jatkuvassa jakaumassa ei kysytä ”mikä on todennäköisyys arvolle "
         "170” vaan ”mikä on todennäköisyys välille 169,5–170,5”. Tästä seuraa "
         "myös, että $P(X < a)$ ja $P(X \\leq a)$ ovat sama luku."),
   S("tiheysfunktio", "Tiheysfunktio",
     r"f(x) \geq 0, \quad \int_{-\infty}^{\infty} f(x) \,\mathrm{d}x = 1",
     selitys="Tiheysfunktio ei anna todennäköisyyksiä vaan niiden tiheyden. "
             "Todennäköisyys on käyrän alle jäävä pinta-ala, ja koko pinta-ala "
             "on yksi.",
     milloin="Kun tehtävässä annetaan funktio ja kysytään, onko se tiheysfunktio: "
             "tarkista epänegatiivisuus ja että kokonaisintegraali on 1.",
     viittaa=["tn-jakauma", "maaratty-integraali"]),
   S("jatkuva-tn", "Todennäköisyys välillä",
     r"P(c \leq X \leq d) = \int_c^d f(x) \,\mathrm{d}x",
     selitys="Todennäköisyys on tiheysfunktion kuvaajan ja $x$-akselin väliin "
             "jäävä pinta-ala kyseisellä välillä.",
     milloin="Kaikissa jatkuvan jakauman todennäköisyyslaskuissa."),
   S("kertymafunktio", "Kertymäfunktio", r"F(x) = \int_{-\infty}^{x} f(t) \,\mathrm{d}t",
     selitys="Kertoo todennäköisyyden sille, että muuttuja saa korkeintaan arvon "
             "$x$. Kertymäfunktio on tiheysfunktion integraalifunktio.",
     milloin="Kun halutaan $P(X \\leq x)$ suoraan, tai kun taulukosta luetaan "
             "valmiita arvoja."),
   S("jatkuva-odotusarvo", "Odotusarvo",
     r"\mu = \int_{-\infty}^{\infty} x f(x) \,\mathrm{d}x",
     selitys="Diskreetin jakauman summa $\\sum p_i x_i$ muuttuu integraaliksi, "
             "kun arvoja on äärettömän monta.",
     viittaa=["odotusarvo"]),
   S("jatkuva-keskihajonta", "Keskihajonta",
     r"\sigma = \sqrt{\int_{-\infty}^{\infty} (x - \mu)^2 f(x) \,\mathrm{d}x}",
     selitys="Mittaa, kuinka kaukana arvot tyypillisesti ovat odotusarvosta.",
     viittaa=["jakauman-keskihajonta"]),
   H("Tiheysfunktion arvo voi olla suurempi kuin 1 – se ei ole todennäköisyys. "
     "Vain pinta-ala on todennäköisyys, ja se on aina välillä 0 ja 1."),
 ]},

 {"otsikko": "11.9 Normaalijakauma ja normittaminen", "sisalto": [
   K("Normaalijakauma on jatkuvista jakaumista tärkein. Se kuvaa hämmästyttävän "
     "monia luonnossa esiintyviä suureita: pituutta, mittausvirhettä, koetuloksia. "
     "Kuvaaja on symmetrinen kellokäyrä, jonka huippu on odotusarvon kohdalla ja "
     "jonka leveyden määrää keskihajonta."),
   S("normaalijakauma", "Normaalijakauma", r"X \sim N(\mu, \sigma)",
     selitys="Merkintä kertoo, että muuttuja noudattaa normaalijakaumaa "
             "odotusarvolla $\\mu$ ja keskihajonnalla $\\sigma$. Käyrä on "
             "symmetrinen odotusarvon suhteen.",
     milloin="Kun tehtävässä sanotaan suureen olevan normaalijakautunut."),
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
   MIKSI("Miksi normittaminen ylipäätään tarvitaan? Normaalijakaumia on "
         "äärettömän monta, yksi jokaiselle odotusarvon ja keskihajonnan "
         "yhdistelmälle. Taulukkoa ei voi tehdä niille kaikille. Normittaminen "
         "muuntaa minkä tahansa niistä samaksi standardijakaumaksi, jolloin yksi "
         "taulukko riittää. Vähennys $X - \\mu$ siirtää huipun nollaan ja jako "
         "$\\sigma$:llä venyttää tai kutistaa käyrän vakioleveyteen."),
   S("kertymafunktio-phi", "Kertymäfunktio", r"\Phi(z) = P(Z \leq z)",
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
   E(tehtava="Pituudet ovat normaalijakautuneita, $\\mu = 170$ cm ja "
             "$\\sigma = 8$ cm. Kuinka suuri osuus on yli 180 cm?",
     vaiheet=[
       v("Normitetaan raja-arvo.", r"z = \frac{180 - 170}{8} = 1{,}25"),
       v("Taulukko antaa osuuden, joka jää arvon alapuolelle.",
         r"\Phi(1{,}25) \approx 0{,}8944"),
       v("Yli jäävä osuus on loput ykkösestä.", r"1 - 0{,}8944 = 0{,}1056"),
     ],
     selitys="Noin 10,6 prosenttia on yli 180 cm. Huomaa, että taulukko antoi "
             "aina ”korkeintaan”-osuuden ja haluttu suunta saatiin vähentämällä."),
   H("Kaksi tavallista virhettä: taulukon arvo luetaan normittamattomalle luvulle, "
     "tai unohdetaan vähentää ykkösestä, kun kysytään ”yli”. Piirrä kellokäyrä ja "
     "varjosta haluttu alue – se estää molemmat."),
 ]},
]}

TEHTAVAT = [
 T("maa11-ehto-derivoituvuus", "maarittelyehto", "11.3 Raja-arvo ja jatkuvuus",
   "Liitoskohdassa vaaditaan sekä jatkuvuus että toispuoleisten derivaattojen yhtäsuuruus.",
   [oikea(kaava=r"\lim_{x \to a^-} f(x) = \lim_{x \to a^+} f(x) = f(a) \text{ ja } f'(a^-) = f'(a^+)"),
    vaara("Pelkkä jatkuvuus ei riitä: $|x|$ on jatkuva muttei derivoituva nollassa.", kaava=r"\lim_{x \to a^-} f(x) = \lim_{x \to a^+} f(x)"),
    vaara("Derivaattojen yhtäsuuruus ei auta, jos funktio hyppää liitoskohdassa.", kaava=r"f'(a^-) = f'(a^+)"),
    vaara("Funktion arvo yksin ei kerro mitään raja-arvoista.", kaava=r"f(a) \text{ on olemassa}")],
   kysymys="Milloin paloittain määritelty funktio on derivoituva liitoskohdassa $x = a$?",
   saanto="derivoituvuus"),

 T("maa11-perustelu-bolzano", "perustelu", "11.4 Derivoituvien ja jatkuvien funktioiden ominaisuuksia",
   "Jatkuva funktio ei voi vaihtaa merkkiä ohittamatta nollaa.",
   [oikea(teksti="Bolzanon lause: jatkuva funktio, joka vaihtaa merkkiä, saa arvon nolla välissä."),
    vaara("Derivaatan nollakohta liittyy ääriarvoihin, ei nollakohdan olemassaoloon.", teksti="Derivaatalla on nollakohta välillä."),
    vaara("Ääriarvolause takaa suurimman ja pienimmän arvon, ei nollakohtaa.", teksti="Ääriarvolause."),
    vaara("Monotonisuus ei ole tarpeen eikä sitä tiedetä.", teksti="Funktio on aidosti kasvava.")],
   kysymys="Funktio $f$ on jatkuva ja $f(1) = -2$, $f(3) = 5$. Millä perustellaan, että sillä on nollakohta välillä $]1,3[$?",
   saanto="bolzano"),

 T("maa11-saanto-normitus", "laskusaanto", "11.9 Normaalijakauma ja normittaminen",
   "Normittaminen vähentää keskiarvon ja jakaa keskihajonnalla.",
   [oikea(kaava=r"Z = \frac{X - \mu}{\sigma}"),
    vaara("Keskihajonta vähennetään vasta jakamisen jälkeen – järjestys on toinen.", kaava=r"Z = \frac{X - \sigma}{\mu}"),
    vaara("Kertominen kasvattaisi hajontaa eikä normittaisi.", kaava=r"Z = (X - \mu)\sigma"),
    vaara("Varianssilla jakaminen antaisi väärän mittakaavan.", kaava=r"Z = \frac{X - \mu}{\sigma^2}")],
   kysymys="Miten normaalijakautunut muuttuja normitetaan?", saanto="normittaminen"),

 T("maa11-saanto-phi", "laskusaanto", "11.9 Normaalijakauma ja normittaminen",
   "Taulukossa on vain positiiviset $z$-arvot, joten negatiiviset käännetään symmetrialla.",
   [oikea(kaava=r"\Phi(-z) = 1 - \Phi(z)"),
    vaara("Merkin vaihto ei riitä: kertymäfunktio ei ole pariton.", kaava=r"\Phi(-z) = -\Phi(z)"),
    vaara("Tämä antaisi aina saman arvon riippumatta merkistä.", kaava=r"\Phi(-z) = \Phi(z)"),
    vaara("Kertymäfunktion arvo ei ole käänteisluku.", kaava=r"\Phi(-z) = \frac{1}{\Phi(z)}")],
   kysymys="Taulukosta löytyy vain $\\Phi(z)$ positiivisille $z$. Miten saadaan $\\Phi(-z)$?",
   saanto="phi-symmetria"),

 T("maa11-valivaihe-rajaarvo", "valivaihe", "11.6 Raja-arvot äärettömyydessä",
   "Samat asteet osoittajassa ja nimittäjässä: raja-arvo on korkeimpien termien kerrointen suhde.",
   [oikea(kaava=r"\lim_{x \to \infty} \frac{2x^2 + 3}{x^2 - 1} = 2"),
    vaara("Vakiotermit häviävät äärettömyydessä eivätkä vaikuta raja-arvoon.", kaava=r"-3"),
    vaara("Raja-arvo on äärellinen, koska asteet ovat samat.", kaava=r"\infty"),
    vaara("Nolla saataisiin vain, jos osoittajan aste olisi pienempi.", kaava=r"0")],
   kysymys="Mikä on raja-arvo?", kaava=r"\lim_{x \to \infty} \frac{2x^2 + 3}{x^2 - 1}",
   saanto="rationaali-raja-arvo"),

 T("maa11-valivaihe-epaoleellinen", "valivaihe", "11.7 Epäoleelliset integraalit",
   "Ääretön raja korvataan muuttujalla ja otetaan raja-arvo.",
   [oikea(kaava=r"\lim_{b \to \infty} \int_1^b \frac{1}{x^2} \,\mathrm{d}x"),
    vaara("Äärettömyyttä ei voi sijoittaa integroimisrajaksi suoraan.", kaava=r"\int_1^{\infty} \frac{1}{x^2} \,\mathrm{d}x = F(\infty) - F(1)"),
    vaara("Raja-arvo otetaan ylärajasta, ei alarajasta.", kaava=r"\lim_{a \to 0} \int_a^1 \frac{1}{x^2} \,\mathrm{d}x"),
    vaara("Derivointi ei ratkaise integraalia.", kaava=r"\mathrm{D} \frac{1}{x^2}")],
   kysymys="Mikä on seuraava välivaihe?", kaava=r"\int_1^{\infty} \frac{1}{x^2} \,\mathrm{d}x",
   saanto="epaoleellinen-aareton"),

 T("maa11-kuvaaja-itseisarvo", "kuvaaja", "11.3 Raja-arvo ja jatkuvuus",
   "Itseisarvofunktio on jatkuva mutta sen kuvaajassa on kärki nollassa.",
   [oikea(lauseke="abs(x)"),
    vaara("Paraabeli on derivoituva kaikkialla, myös nollassa.", lauseke="x^2"),
    vaara("Suora on derivoituva kaikkialla.", lauseke="x"),
    vaara("Neliöjuuri ei ole määritelty negatiivisilla arvoilla.", lauseke="sqrt(x)")],
   kysymys="Mikä kuvaaja on jatkuva muttei derivoituva kohdassa $x = 0$?",
   ikkuna={"x0": -4, "x1": 4, "y0": -1, "y1": 5}, saanto="derivoituva-jatkuva"),
]

TEHTAVAT += [
 K2("maa11-kuvaaja-asymptootti", "11.6 Raja-arvot äärettömyydessä",
    "Mikä kuvaaja vastaa yhtälöä?", r"y = \\frac{1}{x-2}", "1/(x-2)",
    [h("vaaka", -4), h("peilaaX"), h("pysty", 2)],
    "Pystysuora asymptootti on nimittäjän nollakohdassa $x = 2$.",
    ikkuna={"x0": -3, "x1": 7, "y0": -5, "y1": 5}, saanto="asymptootti-pysty"),
]

TEHTAVAT += [
 M("maa11-miten-derivoituvuus", "11.3 Raja-arvo ja jatkuvuus",
   "Tutki, onko paloittain määritelty funktio derivoituva liitoskohdassa $x = 1$.",
   "Derivoituvuus edellyttää ensin jatkuvuutta ja sitten toispuoleisten derivaattojen yhtäsuuruutta.",
   [oikea(teksti="Tarkista ensin jatkuvuus toispuoleisilla raja-arvoilla ja vasta sitten toispuoleisten derivaattojen yhtäsuuruus."),
    vaara("Jatkuvuus ei riitä: $|x|$ on jatkuva muttei derivoituva nollassa.", teksti="Tarkista, että toispuoleiset raja-arvot ovat yhtä suuret."),
    vaara("Jos funktio hyppää liitoskohdassa, derivaattojen vertailu ei auta.", teksti="Derivoi molemmat palat ja vertaa derivaattoja."),
    vaara("Sijoittaminen kertoo funktion arvon muttei derivoituvuudesta.", teksti="Sijoita $x = 1$ molempiin lausekkeisiin ja vertaa tuloksia.")],
   saanto="derivoituvuus"),
 M("maa11-miten-normaali", "11.9 Normaalijakauma ja normittaminen",
   "Pituudet ovat normaalijakautuneita siten, että $\\mu = 170$ cm ja $\\sigma = 8$ cm. Kuinka suuri osuus on yli 180 cm?",
   "Taulukko on tehty normitetulle jakaumalle, joten arvo on ensin normitettava.",
   [oikea(teksti="Normita arvo kaavalla $z = \\frac{x-\\mu}{\\sigma}$ ja lue taulukosta $1 - \\Phi(z)$."),
    vaara("Taulukko antaa osuuden, joka jää arvon alapuolelle – yli jäävä osuus on sen komplementti.", teksti="Normita arvo ja lue taulukosta $\\Phi(z)$."),
    vaara("Taulukkoa ei voi käyttää normittamattomalle arvolle.", teksti="Lue taulukosta suoraan arvoa 180 vastaava kohta."),
    vaara("Erotus senttimetreinä ei ole normitettu arvo.", teksti="Laske erotus $180 - 170$ ja lue taulukosta kohta 10.")],
   saanto="normittaminen"),
]
