# -*- coding: utf-8 -*-
"""MAA9 3D-geometria (2 op).

Alalukujen jako ja järjestys noudattavat Kallen oppimateriaalin
sisällysluetteloa (kirjan luvut 2–5). Vektorimerkintä on materiaalin oma:
yläviiva, ei lihavointia eikä nuolta. Tekstit ja esimerkit on kirjoitettu itse.
"""
from .apu import S, N, K, V, H, L, E, T, M, MIKSI, v, oikea, vaara

LUKU = {"otsikko": "MAA9 3D-geometria", "alaluvut": [

 {"otsikko": "9.1 xyz-koordinaatisto", "sisalto": [
   K("Tasossa piste tarvitsee kaksi lukua, avaruudessa kolme. Kolmas akseli "
     "$z$ asetetaan kohtisuoraan $xy$-tasoa vastaan, ja akselit valitaan "
     "oikeakätisiksi: kun etusormi osoittaa $x$-akselin ja keskisormi "
     "$y$-akselin suuntaan, peukalo osoittaa $z$-akselin suuntaan."),
   S("xyz-piste", "Avaruuden piste", r"P = (x, y, z)",
     selitys="Kolme koordinaattia kertovat, kuinka pitkälle kuljetaan kunkin "
             "akselin suuntaan origosta.",
     milloin="Kaikki kurssin laskut alkavat tästä."),
   K("Akselit jakavat avaruuden kahdeksaan oktanttiin samaan tapaan kuin "
     "tasossa neljään neljännekseen. Koordinaattitasot ovat $xy$-taso "
     "($z = 0$), $xz$-taso ($y = 0$) ja $yz$-taso ($x = 0$)."),
   S("pisteiden-etaisyys-3d", "Pisteiden etäisyys",
     r"d = \sqrt{(x_2-x_1)^2 + (y_2-y_1)^2 + (z_2-z_1)^2}",
     selitys="Pythagoraan lause kahdesti: ensin $xy$-tasossa, sitten "
             "pystysuunnassa. Siksi kaavaan tulee vain yksi termi lisää.",
     milloin="Kun kysytään kahden pisteen etäisyyttä tai janan pituutta.",
     viittaa=["pythagoras", "pisteen-etaisyys"]),
   MIKSI("Kolmas termi ei ole uusi sääntö vaan sama Pythagoras toistettuna. "
         "Piirrä pisteiden väliin suorakulmainen särmiö, jonka särmät ovat "
         "akselien suuntaiset. Pohjan lävistäjä saadaan tasossa: "
         "$\\sqrt{\\Delta x^2 + \\Delta y^2}$. Avaruuslävistäjä on sitten "
         "suorakulmaisen kolmion hypotenuusa, jonka kateetit ovat tuo "
         "pohjalävistäjä ja korkeus $\\Delta z$. Neliöjuuren alle kertyy kolme "
         "neliötä."),
   H("Koordinaatiston piirtäminen käsin kannattaa harjoitella: $z$ ylös, $y$ "
     "oikealle ja $x$ vinosti katsojaa kohti. Väärin päin piirretty "
     "koordinaatisto kääntää ristitulon suunnan."),
 ]},

 {"otsikko": "9.2 Vektorit avaruudessa", "sisalto": [
   K("Avaruusvektori toimii täsmälleen kuten tasovektori, mutta komponentteja "
     "on kolme. Kaikki tasossa opitut säännöt – yhteenlasku, vakiolla "
     "kertominen, komponenttiesitys – siirtyvät sellaisinaan."),
   S("avaruusvektori", "Kantavektoriesitys",
     r"\overline{a} = a_1 \overline{i} + a_2 \overline{j} + a_3 \overline{k}",
     selitys="Kantavektorit $\\overline{i}$, $\\overline{j}$ ja "
             "$\\overline{k}$ ovat akselien suuntaiset yksikkövektorit. "
             "Kertoimet ovat vektorin komponentit.",
     milloin="Vakiomuoto, jossa vektorit kirjoitetaan koko kurssin ajan."),
   S("avaruusvektori-pituus", "Vektorin pituus",
     r"|\overline{a}| = \sqrt{a_1^2 + a_2^2 + a_3^2}",
     selitys="Sama kaava kuin pisteiden etäisyydessä: vektori on origosta "
             "lähtevä jana.",
     milloin="Aina kun tarvitaan pituutta, yksikkövektoria tai kulmakaavaa.",
     viittaa=["vektori-pituus", "pisteiden-etaisyys-3d"]),
   S("paikkavektori", "Pisteiden välinen vektori",
     r"\overline{AB} = (x_2-x_1) \overline{i} + (y_2-y_1) \overline{j}"
     r" + (z_2-z_1) \overline{k}",
     selitys="Loppupiste miinus alkupiste, komponentti kerrallaan.",
     milloin="Ensimmäinen askel melkein jokaisessa tehtävässä, jossa on "
             "annettu pisteitä."),
   S("yksikkovektori-3d", "Yksikkövektori",
     r"\overline{e} = \frac{\overline{a}}{|\overline{a}|}",
     ehto=r"\overline{a} \neq \overline{0}",
     selitys="Vektori jaettuna omalla pituudellaan. Suunta säilyy, pituudeksi "
             "tulee yksi.",
     milloin="Kun tarvitaan pelkkä suunta, esimerkiksi tason "
             "normaalivektoria siistittäessä."),
   E(tehtava="Laske vektorin $\\overline{AB}$ pituus, kun $A = (1, 0, 2)$ ja "
             "$B = (3, 4, 2)$.",
     vaiheet=[
       v("Vektori on loppupiste miinus alkupiste.",
         r"\overline{AB} = 2 \overline{i} + 4 \overline{j} + 0 \overline{k}"),
       v("Pituus komponenttien neliöiden summan neliöjuurena.",
         r"|\overline{AB}| = \sqrt{2^2 + 4^2 + 0^2} = \sqrt{20}"),
       v("Sievennetään juuri.", r"\sqrt{20} = 2\sqrt{5}"),
     ],
     selitys="Kolmas komponentti on nolla, joten vektori on $xy$-tason "
             "suuntainen."),
   H("Piste ja vektori kirjoitetaan eri tavoin: piste on $(1, 0, 2)$, vektori "
     "$\\overline{i} + 2\\overline{k}$. Sekaannus näkyy heti siinä, että "
     "pisteelle yritetään laskea pituus."),
   N("nspire-vektori", "Vektorin kirjoittaminen laskimeen",
     "nimi := [k₁  k₂  k₃]",
     naytto="a := [2  -1  3]  ▸  [2  -1  3]",
     selitys="Vektorille ei ole omaa pohjaa, vaan käytetään matriisia: valitse "
             "$n \\times n$-matriisi, vaihda rivien määräksi yksi ja kirjoita "
             "ruutuihin kantavektoreiden kertoimet samassa järjestyksessä. "
             "Nimeäminen kannattaa aina – muuten koko vektori on kirjoitettava "
             "uudestaan joka komentoon.",
     milloin="Ensimmäinen askel jokaisessa laskimella tehtävässä "
             "vektoritehtävässä.",
     viittaa=["avaruusvektori", "laskinkomennot-vektorit"]),
   N("nspire-norm", "Vektorin pituus", "norm(vektori)",
     naytto="norm(a)  ▸  √14",
     selitys="Sulkeisiin joko vektorin lauseke tai tallennetun vektorin nimi. "
             "Tulos tulee tarkkana arvona, ei desimaalilukuna.",
     milloin="Pituus, etäisyys ja kulmakaavan nimittäjä.",
     viittaa=["avaruusvektori-pituus", "laskinkomennot-vektorit"]),
   N("nspire-unitv", "Yksikkövektori", "unitV(vektori)",
     naytto="unitV(a)  ▸  [√14/7   -√14/14   3·√14/14]",
     selitys="Antaa samansuuntaisen vektorin, jonka pituus on yksi. Sama kuin "
             "jakaisi vektorin sen pituudella, mutta laskin sieventää juuret "
             "valmiiksi.",
     milloin="Kun tarvitaan pelkkä suunta, esimerkiksi normaalivektoria "
             "siistittäessä.",
     viittaa=["yksikkovektori-3d", "laskinkomennot-vektorit"]),
 ]},

 {"otsikko": "9.3 Pistetulo ja vektorien välinen kulma", "sisalto": [
   K("Pistetulo on kahden vektorin välinen laskutoimitus, jonka tulos on "
     "luku eikä vektori. Se kertoo, kuinka samansuuntaisia vektorit ovat: "
     "positiivinen kun kulma on terävä, nolla kun kohtisuorat, negatiivinen "
     "kun tylppä."),
   S("avaruus-pistetulo", "Pistetulo avaruudessa",
     r"\overline{a} \cdot \overline{b} = a_1 b_1 + a_2 b_2 + a_3 b_3",
     selitys="Komponentit kerrotaan pareittain ja tulot lasketaan yhteen. "
             "Tulos on luku.",
     milloin="Kun tarvitaan kulma, kohtisuoruusehto tai projektio.",
     viittaa=["pistetulo"]),
   S("pistetulo-kulma-muoto", "Pistetulon kulmamuoto",
     r"\overline{a} \cdot \overline{b} = |\overline{a}| |\overline{b}| \cos \alpha",
     selitys="Sama pistetulo ilmaistuna pituuksien ja välisen kulman avulla. "
             "Kaksi muotoa yhdessä antavat kulmakaavan.",
     milloin="Tätä muotoa ei yleensä lasketa, vaan siitä ratkaistaan kulma."),
   S("vektoreiden-kulma-3d", "Vektoreiden välinen kulma",
     r"\cos \alpha = \frac{\overline{a} \cdot \overline{b}}"
     r"{|\overline{a}| |\overline{b}|}",
     selitys="Pistetulon kaksi muotoa yhdistettynä. Osoittaja lasketaan "
             "komponenteista, nimittäjä pituuksista.",
     milloin="Aina kun kysytään kahden vektorin, suoran tai särmän välistä "
             "kulmaa.",
     viittaa=["avaruus-pistetulo"]),
   S("vektori-kohtisuoruus-3d", "Kohtisuoruusehto",
     r"\overline{a} \cdot \overline{b} = 0",
     ehto=r"\overline{a} \neq \overline{0},\ \overline{b} \neq \overline{0}",
     selitys="Nollasta poikkeavat vektorit ovat kohtisuorassa täsmälleen "
             "silloin, kun pistetulo häviää.",
     milloin="Nopein tapa tarkistaa kohtisuoruus – kulmaa ei tarvitse laskea.",
     viittaa=["vektori-kohtisuoruus"]),
   MIKSI("Miksi kohtisuoruus näkyy juuri nollana? Kulmamuodossa pistetulo on "
         "$|\\overline{a}||\\overline{b}| \\cos \\alpha$. Pituudet eivät ole "
         "nollia, joten tulo on nolla vain jos $\\cos \\alpha = 0$ eli "
         "$\\alpha = 90^{\\circ}$. Kohtisuoruusehto ei siis ole erillinen "
         "sääntö vaan kulmakaavan erikoistapaus."),
   E(tehtava="Määritä vektoreiden $\\overline{a} = 2\\overline{i}$ ja "
             "$\\overline{b} = \\overline{i} + \\overline{j}$ välinen kulma.",
     vaiheet=[
       v("Pistetulo komponenteista.",
         r"\overline{a} \cdot \overline{b} = 2 \cdot 1 + 0 \cdot 1 + 0 \cdot 0 = 2"),
       v("Molempien pituudet.",
         r"|\overline{a}| = 2, \quad |\overline{b}| = \sqrt{2}"),
       v("Kulmakaavaan.", r"\cos \alpha = \frac{2}{2\sqrt{2}} = \frac{1}{\sqrt{2}}"),
       v("Kulma arkuskosinilla.", r"\alpha = 45^{\circ}"),
     ],
     selitys="Vastaus on kulma, ei kosinin arvo – viimeinen askel unohtuu "
             "helposti."),
   H("Kulma on aina väliltä $0^{\\circ}$–$180^{\\circ}$. Jos laskin antaa "
     "negatiivisen kosinin, kulma on tylppä eikä laskussa ole vikaa."),
   N("nspire-dotp", "Pistetulo", "dotP(vektori1, vektori2)",
     naytto="dotP(a,b)  ▸  9",
     selitys="Tulos on luku. Jos laskin antaa virheilmoituksen, vektoreissa on "
             "eri määrä komponentteja.",
     milloin="Pistetulo, kohtisuoruuden tarkistus ja kulmakaavan osoittaja.",
     viittaa=["avaruus-pistetulo", "laskinkomennot-vektorit"]),
   N("nspire-kulma", "Vektorien välinen kulma",
     "cos⁻¹( dotP(vektori1,vektori2) / (norm(vektori1)·norm(vektori2)) )",
     naytto="dotP(a,b)/(norm(a)·norm(b))  ▸  3·√3/14\n"
            "cos⁻¹(3·√3/14)  ▸  1.19055",
     selitys="Kulmakaavalle ei ole omaa komentoa, vaan se rakennetaan: "
             "murtolausekkeen osoittajaan dotP ja nimittäjään norm-komentojen "
             "tulo, ja koko lauseke arkuskosinin sisään.",
     milloin="Vektorien, suorien ja särmien välinen kulma.",
     viittaa=["vektoreiden-kulma-3d", "laskinkomennot-vektorit"]),
   H("Yllä oleva $1{,}19055$ on radiaaneja, ei asteita. Tarkista laskimen "
     "kulmayksikkö ennen kuin kirjoitat vastauksen – asteina kulma on noin "
     "$68{,}2^{\\circ}$. Tämä on vektoritehtävien tavallisin "
     "huolimattomuusvirhe."),
 ]},

 {"otsikko": "9.4 Ristitulo", "sisalto": [
   K("Ristitulo on avaruuden oma laskutoimitus, jolle ei ole vastinetta "
     "tasossa. Kahdesta vektorista syntyy kolmas vektori, joka on kohtisuorassa "
     "molempia vastaan. Juuri tätä tarvitaan tason normaalivektorin "
     "löytämiseen."),
   S("ristitulo-maaritelma", "Ristitulon määritelmä",
     r"\overline{a} \times \overline{b} = |\overline{a}| |\overline{b}|"
     r" \sin \alpha \, \overline{n}",
     selitys="Pituus on $|\\overline{a}||\\overline{b}| \\sin \\alpha$ ja "
             "suunta on yksikkövektori $\\overline{n}$, joka on kohtisuorassa "
             "molempia vastaan. Suunta valitaan oikean käden säännöllä: "
             "etusormi ensimmäisen vektorin suuntaan, keskisormi toisen, "
             "peukalo osoittaa ristitulon suunnan.",
     milloin="Kun suunta pitää päätellä kuvasta eikä komponenteista."),
   S("ristitulo", "Ristitulo komponenteista",
     r"\overline{a} \times \overline{b} = (a_2 b_3 - a_3 b_2) \overline{i}"
     r" - (a_1 b_3 - a_3 b_1) \overline{j} + (a_1 b_2 - a_2 b_1) \overline{k}",
     selitys="Jokainen komponentti on 2×2-determinantti niistä riveistä, "
             "jotka jäävät jäljelle. Keskimmäisen merkki on miinus.",
     milloin="Käytännön laskutapa aina kun komponentit tunnetaan.",
     viittaa=["determinantti-2x2", "ristitulo-maaritelma"]),
   S("determinantti-2x2", "2×2-determinantti",
     r"\begin{vmatrix} a & b \\ c & d \end{vmatrix} = ad - bc",
     selitys="Päälävistäjän tulo miinus sivulävistäjän tulo.",
     milloin="Ristitulon komponenttien laskemiseen."),
   S("ristitulo-pituus", "Ristitulon pituus",
     r"|\overline{a} \times \overline{b}| = |\overline{a}| |\overline{b}| \sin \alpha",
     selitys="Tämä luku on vektoreiden virittämän suunnikkaan pinta-ala. "
             "Kolmion ala on siitä puolet.",
     milloin="Kun kysytään kolmion tai suunnikkaan alaa avaruudessa, jossa "
             "korkeutta ei saa suoraan mitattua.",
     viittaa=["kolmion-ala"]),
   S("ristitulo-nolla", "Yhdensuuntaisuusehto",
     r"\overline{a} \times \overline{b} = \overline{0}",
     selitys="Ristitulo häviää täsmälleen silloin, kun vektorit ovat "
             "yhdensuuntaiset – silloin $\\sin \\alpha = 0$ eikä suunnikkaalla "
             "ole alaa.",
     milloin="Yhdensuuntaisuuden tarkistamiseen, samaan tapaan kuin pistetulo "
             "tarkistaa kohtisuoruuden.",
     viittaa=["ristitulo-pituus"]),
   MIKSI("Pistetulo ja ristitulo ovat toistensa vastaparit, ja ne on helpointa "
         "muistaa sitä kautta. Pistetulossa on kosini, ristitulossa sini. "
         "Pistetulo häviää kun vektorit ovat kohtisuorassa, ristitulo kun ne "
         "ovat yhdensuuntaiset. Pistetulon tulos on luku, ristitulon vektori. "
         "Jos tehtävässä kysytään kulmaa tai kohtisuoruutta, tarvitaan "
         "pistetuloa; jos pinta-alaa tai kohtisuoraa suuntaa, ristituloa."),
   E(tehtava="Laske $\\overline{a} \\times \\overline{b}$, kun "
             "$\\overline{a} = 2\\overline{i}$ ja "
             "$\\overline{b} = \\overline{i} + \\overline{j}$.",
     vaiheet=[
       v("Komponentit ovat $\\overline{a} = (2, 0, 0)$ ja "
         "$\\overline{b} = (1, 1, 0)$.",
         r"a_1 = 2,\ a_2 = 0,\ a_3 = 0, \quad b_1 = 1,\ b_2 = 1,\ b_3 = 0"),
       v("Ensimmäinen komponentti.", r"a_2 b_3 - a_3 b_2 = 0 \cdot 0 - 0 \cdot 1 = 0"),
       v("Toinen komponentti, muista miinusmerkki.",
         r"-(a_1 b_3 - a_3 b_1) = -(2 \cdot 0 - 0 \cdot 1) = 0"),
       v("Kolmas komponentti.", r"a_1 b_2 - a_2 b_1 = 2 \cdot 1 - 0 \cdot 1 = 2"),
       v("Tulos osoittaa $z$-akselin suuntaan, kuten oikean käden sääntö "
         "lupaa.", r"\overline{a} \times \overline{b} = 2\overline{k}"),
     ],
     selitys="Molemmat vektorit olivat $xy$-tasossa, joten ristitulon on "
             "oltava $z$-akselin suuntainen."),
   N("nspire-crossp", "Ristitulo", "crossP(vektori1, vektori2)",
     naytto="crossP(a,b)  ▸  [-13  13  13]",
     selitys="Tulos on vektori, ja se tulee samassa muodossa kuin syöte eli "
             "yhden rivin matriisina. Järjestys ratkaisee: crossP(b,a) antaa "
             "vastavektorin.",
     milloin="Normaalivektori, suunnikkaan ala ja kahden tason leikkaussuunta.",
     viittaa=["ristitulo", "laskinkomennot-vektorit"]),
   H("Ristitulo ei ole vaihdannainen: järjestyksen vaihto kääntää suunnan, "
     "eli $\\overline{b} \\times \\overline{a} = -(\\overline{a} \\times "
     "\\overline{b})$. Pituus ja siten pinta-ala pysyvät samana."),
 ]},

 {"otsikko": "9.5 Suora avaruudessa", "sisalto": [
   K("Tasossa suora annetaan yhtälöllä $y = kx + b$. Avaruudessa tämä ei "
     "toimi: yksi yhtälö kolmen muuttujan välillä määrää tason, ei suoraa. "
     "Siksi avaruussuora kuvataan pisteen ja suuntavektorin avulla."),
   S("suora-3d-vektori", "Suoran vektorimuoto",
     r"\overline{r} = \overline{r_0} + t \overline{s}",
     selitys="Lähdetään suoran tunnetusta pisteestä $\\overline{r_0}$ ja "
             "kuljetaan suuntavektorin $\\overline{s}$ monikerran verran. "
             "Parametri $t$ käy läpi kaikki reaaliluvut.",
     milloin="Kun suora pitää esittää ja siltä halutaan pisteitä.",
     viittaa=["suora-parametri"]),
   S("suora-3d-parametri", "Parametrimuoto",
     r"\begin{cases} x = x_0 + t s_1 \\ y = y_0 + t s_2 \\ z = z_0 + t s_3 \end{cases}",
     selitys="Sama asia komponenteittain kirjoitettuna. Tämä muoto "
             "sijoitetaan tason yhtälöön, kun etsitään leikkauspistettä.",
     milloin="Laskumuoto; vektorimuoto on ajattelumuoto."),
   K("Suuntavektori saadaan kahdesta suoran pisteestä vähentämällä. Sama "
     "suora voidaan esittää monella tavalla: mikä tahansa suoran piste kelpaa "
     "lähtöpisteeksi ja mikä tahansa suuntavektorin monikerta suunnaksi."),
   V("Kahden suoran keskinäinen asema"),
   K("Tasossa kaksi suoraa joko leikkaavat tai ovat yhdensuuntaiset. "
     "Avaruudessa on kolmas mahdollisuus: suorat voivat ohittaa toisensa eri "
     "korkeuksilla olematta yhdensuuntaiset. Tällaisia sanotaan "
     "ristikkäisiksi."),
   S("suorien-asema", "Suorien keskinäinen asema",
     selitys="Vertaa ensin suuntavektoreita. Jos ne ovat toistensa "
             "monikertoja, suorat ovat yhdensuuntaiset tai samat. Muuten "
             "muodosta yhtälöryhmä: jos sillä on ratkaisu, suorat leikkaavat; "
             "jos ei, ne ovat ristikkäiset.",
     milloin="Kun kysytään, leikkaavatko suorat.",
     viittaa=["suora-3d-parametri"]),
   S("suorien-kulma-3d", "Suorien välinen kulma",
     r"\cos \alpha = \frac{|\overline{s_1} \cdot \overline{s_2}|}"
     r"{|\overline{s_1}| |\overline{s_2}|}",
     selitys="Kulma lasketaan suuntavektoreista. Osoittajan itseisarvo "
             "varmistaa, että vastaus on terävä kulma.",
     milloin="Myös ristikkäisillä suorilla on kulma, vaikka ne eivät kohtaa.",
     viittaa=["vektoreiden-kulma-3d"]),
   E(tehtava="Leikkaavatko suorat $\\overline{r} = t(\\overline{i})$ ja "
             "$\\overline{r} = \\overline{k} + u(\\overline{j})$?",
     vaiheet=[
       v("Suuntavektorit ovat $\\overline{i}$ ja $\\overline{j}$. Ne eivät ole "
         "monikertoja, joten suorat eivät ole yhdensuuntaiset.",
         r"\overline{s_1} = (1,0,0), \quad \overline{s_2} = (0,1,0)"),
       v("Asetetaan koordinaatit yhtä suuriksi.",
         r"\begin{cases} t = 0 \\ 0 = u \\ 0 = 1 \end{cases}"),
       v("Kolmas yhtälö on mahdoton, joten yhtälöryhmällä ei ole ratkaisua.",
         r"0 \neq 1"),
       v("Suorat eivät leikkaa eivätkä ole yhdensuuntaiset: ne ovat "
         "ristikkäiset."),
     ],
     selitys="Toinen suora kulkee origon kautta, toinen korkeudella $z = 1$."),
   H("Kummallekin suoralle on käytettävä omaa parametriaan. Sama kirjain "
     "molemmissa pakottaisi suorat kulkemaan samaa tahtia ja antaisi väärän "
     "vastauksen."),
 ]},

 {"otsikko": "9.6 Taso avaruudessa", "sisalto": [
   K("Taso voidaan määrätä kahdella tavalla, ja kumpikin tapa vastaa omaa "
     "yhtälömuotoaan. Joko annetaan piste ja kaksi tason suuntaista vektoria, "
     "tai piste ja yksi kohtisuora vektori."),
   S("tason-suuntavektorit", "Tason suuntavektorit",
     r"\overline{r} = \overline{r_0} + s \overline{u} + t \overline{v}",
     ehto=r"\overline{u} \nparallel \overline{v}",
     selitys="Kaksi eri suuntaista tasonsuuntaista vektoria virittää tason. "
             "Kahdella parametrilla päästään mihin tahansa tason pisteeseen.",
     milloin="Kun taso annetaan kolmen pisteen avulla: kaksi suuntavektoria "
             "saadaan kärjistä vähentämällä."),
   S("tason-normaali", "Normaalivektori",
     r"\overline{n} = \overline{u} \times \overline{v}",
     selitys="Normaalivektori on kohtisuorassa tasoa vastaan. Se ei ole "
             "yksikäsitteinen: mikä tahansa monikerta kelpaa, myös "
             "vastakkaissuuntainen.",
     milloin="Normaali on tason käyttökelpoisin tieto – siitä saadaan yhtälö, "
             "kulmat ja etäisyydet.",
     viittaa=["ristitulo"]),
   S("tason-normaalimuoto", "Tason yhtälö",
     r"ax + by + cz + d = 0",
     selitys="Kertoimet $a$, $b$ ja $c$ ovat normaalivektorin komponentit. "
             "Tason yhtälöstä näkee normaalin suoraan lukemalla.",
     milloin="Vakiomuoto, johon taso lopulta kirjoitetaan.",
     viittaa=["tason-normaali"]),
   S("tason-piste-normaali", "Pisteen ja normaalin kautta",
     r"a(x - x_0) + b(y - y_0) + c(z - z_0) = 0",
     selitys="Piste $(x_0, y_0, z_0)$ on tasolla ja $(a, b, c)$ on normaali. "
             "Sulut auki ja termit kokoon, niin saadaan normaalimuoto.",
     milloin="Käytännön reitti tason yhtälöön aina kun normaali on tiedossa.",
     viittaa=["tason-normaalimuoto"]),
   MIKSI("Miksi normaalin komponentit ovat juuri yhtälön kertoimet? Piste "
         "$(x, y, z)$ on tasolla täsmälleen silloin, kun siitä tasopisteeseen "
         "$(x_0, y_0, z_0)$ piirretty vektori on kohtisuorassa normaalia "
         "vastaan. Kohtisuoruus tarkoittaa, että pistetulo on nolla: "
         "$a(x-x_0) + b(y-y_0) + c(z-z_0) = 0$. Tason yhtälö on siis "
         "kohtisuoruusehto kirjoitettuna auki."),
   E(tehtava="Määritä tason yhtälö, kun taso kulkee pisteen $(1, 2, 0)$ kautta "
             "ja sen normaali on $2\\overline{i} + 3\\overline{j} - "
             "\\overline{k}$.",
     vaiheet=[
       v("Sijoitetaan piste ja normaali pisteen ja normaalin kaavaan.",
         r"2(x - 1) + 3(y - 2) - 1(z - 0) = 0"),
       v("Sulut auki.", r"2x - 2 + 3y - 6 - z = 0"),
       v("Vakiotermit yhteen.", r"2x + 3y - z - 8 = 0"),
     ],
     selitys="Yhtälöstä näkee normaalin suoraan: kertoimet $2$, $3$ ja $-1$."),
   H("Normaalivektorin merkki ja pituus saa valita vapaasti, mutta yhtälön "
     "kertoimet on pidettävä keskenään samassa suhteessa. Jos normaali "
     "kerrotaan kahdella, koko yhtälö on kerrottava kahdella."),
 ]},

 {"otsikko": "9.7 Suoran ja tason leikkaaminen", "sisalto": [
   K("Leikkaustehtävissä on yksi toistuva kaava: kirjoita suora "
     "parametrimuodossa, sijoita koordinaatit tason yhtälöön ja ratkaise "
     "parametri. Parametrin arvo kertoo, missä kohtaa suoraa leikkaus "
     "tapahtuu."),
   S("suora-tason-leikkaus", "Suoran ja tason leikkauspiste",
     selitys="Sijoita suoran parametrimuodon $x$, $y$ ja $z$ tason yhtälöön. "
             "Syntyy yhden tuntemattoman yhtälö parametrille. Ratkaistu "
             "parametri sijoitetaan takaisin suoran yhtälöön.",
     milloin="Vakiomenettely aina kun suora ja taso kohtaavat.",
     viittaa=["suora-3d-parametri", "tason-normaalimuoto"]),
   L("Yksi ratkaisu $\\rightarrow$ suora lävistää tason yhdessä pisteessä",
     "Ei ratkaisua $\\rightarrow$ suora on tason suuntainen eikä kohtaa sitä",
     "Äärettömän monta ratkaisua $\\rightarrow$ suora on kokonaan tasossa"),
   MIKSI("Kolme tapausta eivät ole erikoistapauksia vaan sama lasku eri "
         "lopputuloksin. Sijoituksen jälkeen jäljelle jää muotoa $At + B = 0$ "
         "oleva yhtälö. Jos $A \\neq 0$, parametri ratkeaa ja leikkauspiste on "
         "yksi. Jos $A = 0$ mutta $B \\neq 0$, yhtälö on mahdoton eikä "
         "leikkausta ole. Jos molemmat ovat nollia, yhtälö toteutuu kaikilla "
         "parametrin arvoilla ja koko suora on tasossa. Kerroin $A$ on itse "
         "asiassa suuntavektorin ja normaalin pistetulo."),
   S("tason-leikkaus-taso", "Kahden tason leikkaus",
     selitys="Kaksi eri tasoa leikkaavat suoraa pitkin, paitsi jos ne ovat "
             "yhdensuuntaiset. Leikkaussuoran suuntavektori saadaan tasojen "
             "normaalien ristitulona.",
     milloin="Kun kysytään kahden tason leikkaussuoraa.",
     viittaa=["ristitulo", "tason-normaali"]),
   E(tehtava="Missä pisteessä suora $x = t$, $y = t$, $z = 1$ leikkaa tason "
             "$x + y + z - 4 = 0$?",
     vaiheet=[
       v("Sijoitetaan suoran koordinaatit tason yhtälöön.",
         r"t + t + 1 - 4 = 0"),
       v("Ratkaistaan parametri.", r"2t - 3 = 0 \iff t = \frac{3}{2}"),
       v("Sijoitetaan parametri takaisin suoran yhtälöön.",
         r"\left( \frac{3}{2}, \frac{3}{2}, 1 \right)"),
     ],
     selitys="Parametri ei ole vastaus – se on väline, jolla piste löydetään."),
   H("Yleisin virhe on jättää vastaus parametrin arvoksi. Kysyttiin pistettä, "
     "joten parametri on sijoitettava takaisin."),
 ]},

 {"otsikko": "9.8 Etäisyydet avaruudessa", "sisalto": [
   K("Etäisyys tarkoittaa aina lyhintä matkaa, ja lyhin matka kulkee "
     "kohtisuoraan. Siksi jokainen etäisyyskaava on jollakin tavalla "
     "kohtisuoruuden ilmaus."),
   S("pisteen-etaisyys-tasosta", "Pisteen etäisyys tasosta",
     r"d = \frac{|ax_0 + by_0 + cz_0 + d_0|}{\sqrt{a^2 + b^2 + c^2}}",
     selitys="Sijoita piste tason yhtälön vasempaan puoleen, ota itseisarvo ja "
             "jaa normaalivektorin pituudella.",
     milloin="Kun piste ja taso on annettu. Tason yhtälön on oltava "
             "normaalimuodossa eli nolla oikealla puolella.",
     viittaa=["tason-normaalimuoto", "pisteen-etaisyys"]),
   MIKSI("Nimittäjä näyttää tekniseltä mutta on välttämätön. Tason yhtälön "
         "saa kertoa millä tahansa luvulla: $2x + 3y - z - 8 = 0$ ja "
         "$4x + 6y - 2z - 16 = 0$ ovat sama taso. Pelkkä osoittaja "
         "kaksinkertaistuisi jälkimmäisessä. Jako normaalin pituudella "
         "kumoaa skaalauksen, joten etäisyys on sama riippumatta siitä, missä "
         "muodossa taso on kirjoitettu."),
   S("pisteen-etaisyys-suorasta", "Pisteen etäisyys suorasta",
     r"d = \frac{|\overline{AP} \times \overline{s}|}{|\overline{s}|}",
     selitys="Vektori $\\overline{AP}$ kulkee suoran pisteestä $A$ "
             "tarkasteltavaan pisteeseen $P$ ja $\\overline{s}$ on suoran "
             "suuntavektori. Ristitulon pituus on suunnikkaan ala, ja kun ala "
             "jaetaan kannalla, jäljelle jää korkeus.",
     milloin="Kun piste ja suora on annettu avaruudessa.",
     viittaa=["ristitulo-pituus"]),
   S("suorien-etaisyys", "Yhdensuuntaisten suorien etäisyys",
     selitys="Valitse piste toiselta suoralta ja laske sen etäisyys toisesta "
             "suorasta. Yhdensuuntaisilla suorilla etäisyys on sama joka "
             "kohdassa, joten pisteen valinnalla ei ole väliä.",
     milloin="Kun suuntavektorit ovat monikertoja.",
     viittaa=["pisteen-etaisyys-suorasta"]),
   E(tehtava="Laske pisteen $(1, 2, 0)$ etäisyys tasosta $2x + 3y - z - 4 = 0$.",
     vaiheet=[
       v("Sijoitetaan piste tason yhtälön vasempaan puoleen.",
         r"2 \cdot 1 + 3 \cdot 2 - 1 \cdot 0 - 4 = 4"),
       v("Otetaan itseisarvo osoittajaksi.", r"|4| = 4"),
       v("Nimittäjäksi normaalivektorin pituus.",
         r"\sqrt{2^2 + 3^2 + (-1)^2} = \sqrt{14}"),
       v("Jaetaan.", r"d = \frac{4}{\sqrt{14}}"),
     ],
     selitys="Jos tuloksesta halutaan desimaaliluku, se on noin $1{,}07$."),
   H("Itseisarvo ei ole koriste: ilman sitä etäisyys olisi negatiivinen aina "
     "kun piste on normaalin vastakkaisella puolella tasoa."),
 ]},

 {"otsikko": "9.9 Kulmat avaruuskappaleissa", "sisalto": [
   K("Avaruuskappaleen kulmat palautuvat aina vektorien välisiksi kulmiksi. "
     "Työ on siinä, että valitaan oikeat vektorit – itse laskussa toistuu "
     "sama kulmakaava."),
   S("tasojen-kulma", "Tasojen välinen kulma",
     r"\cos \alpha = \frac{|\overline{n_1} \cdot \overline{n_2}|}"
     r"{|\overline{n_1}| |\overline{n_2}|}",
     selitys="Tasojen välinen kulma on sama kuin niiden normaalien välinen "
             "kulma. Itseisarvo valitsee terävän kulman.",
     milloin="Esimerkiksi särmiön tahkojen tai pyramidin sivutahkon ja pohjan "
             "välinen kulma.",
     viittaa=["tason-normaali", "vektoreiden-kulma-3d"]),
   S("suoran-ja-tason-kulma", "Suoran ja tason välinen kulma",
     r"\varphi = 90^{\circ} - \alpha",
     selitys="Laske ensin suuntavektorin ja normaalin välinen kulma "
             "$\\alpha$. Suoran ja tason kulma on sen komplementti, koska "
             "normaali on tasoa vastaan kohtisuorassa.",
     milloin="Esimerkiksi avaruuslävistäjän ja pohjan välinen kulma.",
     viittaa=["tasojen-kulma"]),
   MIKSI("Komplementti hämmentää, kunnes piirtää kuvan. Normaali seisoo "
         "pystyssä tasoa vastaan. Jos suora on melkein tason suuntainen, se on "
         "melkein kohtisuorassa normaalia vastaan: $\\alpha$ on lähellä "
         "$90^{\\circ}$, mutta suoran ja tason kulma on lähellä nollaa. Kun "
         "suora on kohtisuorassa tasoa vastaan, $\\alpha = 0$ ja kulma tason "
         "kanssa on $90^{\\circ}$. Kulmat liikkuvat vastakkaisiin suuntiin, "
         "ja niiden summa on aina suora kulma."),
   E(tehtava="Kuution särmä on 1. Mikä on avaruuslävistäjän ja pohjan välinen "
             "kulma?",
     vaiheet=[
       v("Asetetaan kuutio origoon. Avaruuslävistäjä on vektori kärjestä "
         "kärkeen.", r"\overline{d} = \overline{i} + \overline{j} + \overline{k}"),
       v("Pohja on $xy$-taso, jonka normaali on $\\overline{k}$.",
         r"\overline{n} = \overline{k}"),
       v("Lävistäjän ja normaalin välinen kulma kulmakaavalla.",
         r"\cos \alpha = \frac{1}{\sqrt{3} \cdot 1} \Rightarrow \alpha \approx 54{,}7^{\circ}"),
       v("Kysyttiin kulmaa pohjan kanssa, joten otetaan komplementti.",
         r"\varphi = 90^{\circ} - 54{,}7^{\circ} \approx 35{,}3^{\circ}"),
     ],
     selitys="Kuvasta näkee, että lävistäjä nousee loivasti – vastauksen on "
             "oltava alle $45^{\\circ}$."),
   H("Tarkista vastaus kuvasta. Jos laskettu kulma näyttää olevan väärällä "
     "puolella $45^{\\circ}$:tta, komplementti on todennäköisesti unohtunut "
     "tai otettu turhaan."),
 ]},

 {"otsikko": "9.10 Ääriarvosovelluksia", "sisalto": [
   K("Avaruuskappaleen mitoitustehtävä ratkeaa samalla kaavalla kuin tason "
     "ääriarvotehtävä: optimoitava suure yhden muuttujan funktioksi, derivaatta "
     "nollaksi, merkkikaavio. Uutta on vain se, että sidosehto tulee "
     "kolmiulotteisesta kappaleesta."),
   S("avaruus-aariarvo", "Avaruuskappaleen ääriarvotehtävä",
     selitys="Nimeä mitta muuttujaksi, kirjoita tilavuus tai pinta-ala sen "
             "avulla, poista muut mitat kappaleen omalla sidosehdolla, "
             "päättele sallittu väli ja derivoi.",
     milloin="Suurin tilavuus annetulla pinta-alalla, pienin materiaalimenekki "
             "annetulla tilavuudella ja muut vastaavat.",
     viittaa=["aariarvosovellus", "derivaattafunktio"]),
   L("Sidosehto on yleensä annettu tilavuus, pinta-ala tai särmien summa",
     "Sallittu väli tulee mitoista: pituus on positiivinen",
     "Pyörähdyskappaleilla sidosehto voi olla kappaleen korkeus tai säde"),
   MIKSI("Kolmiulotteisuus ei tuo uutta matematiikkaa mutta lisää yhden "
         "virhemahdollisuuden: kappaleessa on useampi mitta, ja ne on "
         "sidottava toisiinsa ennen derivointia. Jos lausekkeeseen jää kaksi "
         "muuttujaa, derivointi antaa osittaisderivaatan eikä vastausta "
         "kysyttyyn. Sidosehdon etsiminen on siis tehtävän varsinainen työ."),
   E(tehtava="Lieriön tilavuus on $V$. Millä säteellä vaipan ja pohjien "
             "yhteispinta-ala on pienin?",
     vaiheet=[
       v("Tilavuus antaa sidosehdon, josta korkeus ratkaistaan.",
         r"V = \pi r^2 h \Rightarrow h = \frac{V}{\pi r^2}"),
       v("Pinta-ala säteen funktiona, kun korkeus on korvattu.",
         r"A(r) = 2\pi r^2 + 2\pi r h = 2\pi r^2 + \frac{2V}{r}"),
       v("Sallittu väli tulee tilanteesta: säde on positiivinen.", r"r > 0"),
       v("Derivoidaan ja etsitään nollakohta.",
         r"A'(r) = 4\pi r - \frac{2V}{r^2} = 0"),
       v("Ratkaistaan säde.", r"r = \sqrt[3]{\frac{V}{2\pi}}"),
     ],
     selitys="Merkkikaaviosta nähdään, että derivaatta vaihtaa merkin "
             "miinuksesta plussaan, joten kyseessä on minimi."),
   H("Vastaa kysyttyyn mittaan. Jos kysytään sädettä, vastaus on säde; jos "
     "pienintä pinta-alaa, vastaus on $A(r)$ löydetyllä säteellä."),
 ]},

 {"otsikko": "9.11 Integraalilaskennan sovelluksia", "sisalto": [
   K("Kun kappaleen poikkileikkaus muuttuu tasaisesti, tilavuus saadaan "
     "integroimalla poikkileikkauksen ala. Tämä on sama ajatus kuin "
     "pinta-alassa: summataan äärettömän ohuita viipaleita."),
   S("tilavuus-poikkileikkaus", "Tilavuus poikkileikkauksen avulla",
     r"V = \int_a^b A(x) \,\mathrm{d}x",
     selitys="$A(x)$ on poikkileikkauksen pinta-ala kohdassa $x$. Integroidaan "
             "yli kappaleen pituuden.",
     milloin="Kun poikkileikkaus tunnetaan jokaisessa kohdassa, esimerkiksi "
             "kartiolla tai muuttuvapaksuisella kappaleella.",
     viittaa=["tilavuusintegraali"]),
   S("pyorahdys-3d", "Pyörähdyskappaleen tilavuus",
     r"V = \pi \int_a^b (f(x))^2 \,\mathrm{d}x",
     selitys="Poikkileikkaus on ympyrä, jonka säde on $f(x)$, joten "
             "$A(x) = \\pi (f(x))^2$. Edellinen sääntö erikoistapauksena.",
     milloin="Kun käyrä pyörähtää akselin ympäri.",
     viittaa=["pyorahdyskappale", "tilavuus-poikkileikkaus"]),
   MIKSI("Pyörähdyskappaleen kaava ei ole erillinen muistettava asia. Jos "
         "muistaa, että tilavuus on poikkileikkauksen alan integraali, riittää "
         "kysyä: millainen poikkileikkaus tästä kappaleesta tulee? "
         "Pyörähdyksessä se on ympyrä, jonka säde on käyrän etäisyys "
         "akselista. Ympyrän ala on $\\pi r^2$, ja siitä kaava syntyy itsestään."),
   E(tehtava="Suora $y = x$ pyörähtää $x$-akselin ympäri välillä $[0, 2]$. "
             "Laske syntyvän kappaleen tilavuus.",
     vaiheet=[
       v("Poikkileikkaus on ympyrä, jonka säde on $f(x) = x$.",
         r"A(x) = \pi x^2"),
       v("Integroidaan yli välin.", r"V = \pi \int_0^2 x^2 \,\mathrm{d}x"),
       v("Integraalifunktio ja sijoitus.",
         r"V = \pi \sijoitus{0}{2} \frac{x^3}{3} = \pi \cdot \frac{8}{3}"),
       v("Kappale on kartio, ja tulos täsmää kartion tilavuuskaavaan.",
         r"V = \frac{8\pi}{3}"),
     ],
     selitys="Tarkistus kartion kaavalla: "
             "$\\frac{1}{3}\\pi r^2 h = \\frac{1}{3}\\pi \\cdot 4 \\cdot 2$."),
   H("Säde on käyrän etäisyys pyörähdysakselista. Jos akseli ei ole "
     "$x$-akseli, säde ei ole $f(x)$ vaan etäisyys akseliin."),
 ]},

 {"otsikko": "9.12 Kahden muuttujan funktio", "sisalto": [
   K("Yhden muuttujan funktio piirtyy käyräksi tasoon. Kahden muuttujan "
     "funktio $f(x, y)$ antaa jokaiselle tason pisteelle korkeuden, joten sen "
     "kuvaaja on pinta avaruudessa."),
   S("kahden-muuttujan-funktio", "Kahden muuttujan funktio",
     r"z = f(x, y)",
     selitys="Kaksi muuttujaa sisään, yksi luku ulos. Kuvaaja on pinta, jonka "
             "korkeus kohdassa $(x, y)$ on $f(x, y)$.",
     milloin="Kun suure riippuu kahdesta toisistaan riippumattomasta "
             "tekijästä."),
   K("Pintaa on vaikea piirtää käsin, joten sitä tutkitaan leikkauksilla. "
     "Yleisin tapa on katsoa, missä pinta on tietyllä korkeudella – samalla "
     "tavalla kuin kartassa korkeuskäyrät kuvaavat maastoa."),
   S("tasa-arvokayra", "Tasa-arvokäyrä",
     r"f(x, y) = c",
     selitys="Ne tason pisteet, joissa funktio saa saman arvon $c$. Käyrä "
             "piirretään $xy$-tasoon, ei avaruuteen.",
     milloin="Kun pinnan muotoa halutaan hahmottaa tai kysytään, millä "
             "arvoilla funktio saa tietyn arvon.",
     viittaa=["kahden-muuttujan-funktio"]),
   L("$f(x,y) = x^2 + y^2$: tasa-arvokäyrät ovat origokeskisiä ympyröitä",
     "$f(x,y) = x + y$: tasa-arvokäyrät ovat yhdensuuntaisia suoria",
     "$f(x,y) = x^2 - y^2$: tasa-arvokäyrät ovat hyperbeleitä"),
   MIKSI("Tasa-arvokäyrä on sama asia kuin kartan korkeuskäyrä. Tiheässä "
         "olevat käyrät tarkoittavat jyrkkää rinnettä, harvassa olevat "
         "loivaa. Käyrien muodosta näkee pinnan luonteen ilman että pintaa "
         "tarvitsee piirtää: sisäkkäiset ympyrät kertovat huipusta tai "
         "kuopasta, toisiaan lähestyvät hyperbelit satulapisteestä."),
   E(tehtava="Millainen on funktion $f(x, y) = x^2 + y^2$ tasa-arvokäyrä, kun "
             "$c = 4$?",
     vaiheet=[
       v("Asetetaan funktio arvoon $c$.", r"x^2 + y^2 = 4"),
       v("Tunnistetaan yhtälö: origokeskinen ympyrä, jonka säde on kaksi.",
         r"r = \sqrt{4} = 2"),
       v("Negatiivisilla arvoilla $c$ käyrää ei ole, koska neliöiden summa ei "
         "voi olla negatiivinen.", r"c \geq 0"),
     ],
     selitys="Pinta on paraboloidi: origossa pohja, ja korkeus kasvaa joka "
             "suuntaan."),
   H("Tasa-arvokäyrä piirretään $xy$-tasoon, vaikka se kuvaa korkeutta. Käyrän "
     "yhtälössä ei esiinny $z$:aa lainkaan."),
 ]},

 {"otsikko": "9.13 Osittaisderivaatta ja kriittiset pisteet", "sisalto": [
   K("Kahden muuttujan funktiota derivoidaan jomman kumman muuttujan suhteen "
     "kerrallaan, ja toista käsitellään vakiona. Mitään uusia "
     "derivointisääntöjä ei tarvita – käytetään samoja kuin yhden muuttujan "
     "funktioilla."),
   S("osittaisderivaatta", "Osittaisderivaatta",
     r"\partial_x f(x, y) = \lim_{h \to 0} \frac{f(x+h, y) - f(x, y)}{h}",
     selitys="Muuttujaa $y$ ei liikuteta lainkaan, joten erotusosamäärässä "
             "muuttuu vain $x$. Käytännössä $y$ käsitellään vakiona ja "
             "derivoidaan tavalliseen tapaan.",
     milloin="Kun funktiossa on kaksi muuttujaa ja halutaan tietää, miten "
             "arvo muuttuu toisen suhteen.",
     viittaa=["derivaattafunktio"]),
   L("Merkintöjä: $\\partial_x f(x,y)$, $\\frac{\\partial}{\\partial x} f(x,y)$, "
     "$f_x(x,y)$, $f_x$ ja $\\mathrm{D}_x f(x,y)$",
     "Kaikki tarkoittavat samaa: derivaatta $x$:n suhteen",
     "Vastaavat merkinnät $y$:n suhteen alaindeksillä $y$"),
   MIKSI("Osittaisderivaatan geometrinen tulkinta: leikkaa pinta pystytasolla, "
         "joka on $x$-akselin suuntainen ja kulkee tarkasteltavan pisteen "
         "kautta. Leikkausviiva on tavallinen yhden muuttujan käyrä, ja "
         "$\\partial_x f$ on sen tangentin kulmakerroin. Toinen "
         "osittaisderivaatta kertoo saman $y$-suunnassa. Pinnan jyrkkyys "
         "riippuu siis suunnasta, ja nämä kaksi lukua kertovat sen kahdessa "
         "akselin suunnassa."),
   S("kriittinen-piste", "Kriittinen piste",
     r"\partial_x f(x, y) = 0 \ \text{ ja } \ \partial_y f(x, y) = 0",
     selitys="Molempien osittaisderivaattojen on hävittävä samaan aikaan. "
             "Pinnan tangenttitaso on silloin vaakasuora.",
     milloin="Ensimmäinen askel, kun etsitään kahden muuttujan funktion "
             "ääriarvoja.",
     viittaa=["osittaisderivaatta", "aariarvokohta"]),
   K("Kriittinen piste on ehdokas, aivan kuten derivaatan nollakohta yhden "
     "muuttujan tapauksessa. Se voi olla huippu, kuoppa tai satulapiste – "
     "kohta, joka on toiseen suuntaan maksimi ja toiseen minimi."),
   E(tehtava="Määritä funktion $f(x, y) = x^2 + y^2 - 4x$ kriittiset pisteet.",
     vaiheet=[
       v("Derivoidaan $x$:n suhteen, jolloin $y^2$ on vakio ja häviää.",
         r"\partial_x f = 2x - 4"),
       v("Derivoidaan $y$:n suhteen, jolloin $x^2$ ja $-4x$ ovat vakioita.",
         r"\partial_y f = 2y"),
       v("Asetetaan molemmat nolliksi ja ratkaistaan yhtälöpari.",
         r"\begin{cases} 2x - 4 = 0 \\ 2y = 0 \end{cases}"),
       v("Kriittinen piste.", r"(x, y) = (2, 0)"),
     ],
     selitys="Pinta on paraboloidi, jonka pohja on kohdassa $(2, 0)$, joten "
             "kyseessä on minimi."),
   H("Kummankin osittaisderivaatan on oltava nolla samassa pisteessä. "
     "Pelkästään toisen häviäminen ei riitä: silloin pinta on vaakasuora vain "
     "yhteen suuntaan."),
 ]},

 {"otsikko": "9.14 Laskinkomennot", "sisalto": [
   K("Kokeen B-osassa laskin tekee vektorilaskut, eikä niitä kannata tehdä "
     "käsin. Tässä ovat kurssin komennot yhdessä paikassa; kukin niistä on "
     "selitetty myös oman aiheensa kohdalla."),
   K("Kaikki komennot ottavat vektorin joko nimenä tai suoraan hakasulkeissa. "
     "Nimeäminen kannattaa: $a \\mathrm{:=} [2\\ {-1}\\ 3]$ kirjoitetaan kerran, ja "
     "sen jälkeen riittää $a$."),
   S("laskinkomennot-vektorit", "Vektorikomennot yhdellä silmäyksellä",
     selitys="Laskimessa ei ole omaa vektoripohjaa: vektori kirjoitetaan "
             "yhden rivin matriisina. Pistetulolle, ristitulolle, pituudelle "
             "ja yksikkövektorille on omat komentonsa, mutta kulmalle ei – se "
             "rakennetaan kahdesta muusta.",
     milloin="Tähän lukuun kannattaa palata ennen koetta ja tarkistaa, että "
             "jokainen komento on sormissa.",
     viittaa=["nspire-vektori", "nspire-norm", "nspire-unitv",
              "nspire-dotp", "nspire-crossp", "nspire-kulma"]),
   L("$a \\mathrm{:=} [2\\ {-1}\\ 3]$ – vektori yhden rivin matriisina",
     "$\\mathrm{dotP}(a,b)$ – pistetulo, tulos on luku",
     "$\\mathrm{crossP}(a,b)$ – ristitulo, tulos on vektori",
     "$\\mathrm{norm}(a)$ – pituus",
     "$\\mathrm{unitV}(a)$ – yksikkövektori",
     "$\\cos^{-1}(\\mathrm{dotP}(a,b) / (\\mathrm{norm}(a) \\cdot "
     "\\mathrm{norm}(b)))$ – vektorien välinen kulma"),
   MIKSI("Komennoista kolme on sellaisia, joita ei voi johtaa muista: "
         "pistetulo, ristitulo ja pituus. Yksikkövektori on pituusjako ja "
         "kulma on kahden edellisen yhdistelmä. Jos muistaa vain kolme "
         "ensimmäistä, loput saa rakennettua itse – ja juuri siksi kulmalle "
         "ei ole omaa komentoa."),
   H("Tarkista kulmayksikkö. Laskin antaa arkuskosinin radiaaneina, jos sitä "
     "ei ole asetettu asteisiin, ja $1{,}19$ näyttää uskottavalta vastaukselta "
     "vaikka se tarkoittaa $68{,}2^{\\circ}$."),
 ]},
]}
TEHTAVAT = [
 T("maa9-saanto-normaali", "laskusaanto", "9.6 Taso avaruudessa",
   "Tason normaalivektori saadaan kahden tason suuntaisen vektorin ristitulona.",
   [oikea(kaava=r"\overline{n} = \overline{u} \times \overline{v}"),
    vaara("Pistetulo antaa luvun, ei vektoria.", kaava=r"\overline{n} = \overline{u} \cdot \overline{v}"),
    vaara("Summa on tason suuntainen, ei kohtisuorassa sitä vastaan.", kaava=r"\overline{n} = \overline{u} + \overline{v}"),
    vaara("Erotus on nekin tason suuntainen.", kaava=r"\overline{n} = \overline{u} - \overline{v}")],
   kysymys="Taso kulkee vektoreiden $\\overline{u}$ ja $\\overline{v}$ suuntaisesti. Miten normaalivektori saadaan?",
   saanto="ristitulo"),

 T("maa9-saanto-ristitulo-pituus", "laskusaanto", "9.4 Ristitulo",
   "Ristitulon pituus on vektoreiden virittämän suunnikkaan pinta-ala.",
   [oikea(kaava=r"|\overline{a} \times \overline{b}|"),
    vaara("Pistetulo liittyy kosiniin ja projektioon, ei pinta-alaan.", kaava=r"\overline{a} \cdot \overline{b}"),
    vaara("Tämä olisi kolmion ala, ei suunnikkaan.", kaava=r"\frac{1}{2} |\overline{a} \times \overline{b}|"),
    vaara("Pituuksien tulo ei huomioi vektoreiden välistä kulmaa.", kaava=r"|\overline{a}| |\overline{b}|")],
   kysymys="Mikä on vektoreiden $\\overline{a}$ ja $\\overline{b}$ virittämän suunnikkaan pinta-ala?",
   saanto="ristitulo-pituus"),

 T("maa9-perustelu-ristikkaiset", "perustelu", "9.5 Suora avaruudessa",
   "Avaruudessa suorat voivat olla ristikkäisiä: ei leikkaa eikä yhdensuuntainen.",
   [oikea(teksti="Suorat ovat ristikkäiset: ne eivät ole samassa tasossa."),
    vaara("Yhdensuuntaisilla suorilla suuntavektorit olisivat toistensa monikertoja.", teksti="Suorat ovat yhdensuuntaiset."),
    vaara("Leikkaavilla suorilla yhtälöryhmällä olisi ratkaisu.", teksti="Suorat leikkaavat yhdessä pisteessä."),
    vaara("Sama suora tarkoittaisi, että kaikki pisteet ovat yhteisiä.", teksti="Suorat ovat sama suora.")],
   kysymys="Kahden avaruussuoran suuntavektorit eivät ole yhdensuuntaiset, mutta yhtälöryhmällä ei ole ratkaisua. Mitä tästä seuraa?",
   saanto="suora-3d-vektori"),

 T("maa9-valivaihe-kulma", "valivaihe", "9.9 Kulmat avaruuskappaleissa",
   "Suoran ja tason kulma saadaan vähentämällä normaalin kanssa laskettu kulma yhdeksästäkymmenestä.",
   [oikea(kaava=r"\varphi = 90^{\circ} - \alpha"),
    vaara("Suuntavektorin ja normaalin kulma ei ole suoraan suoran ja tason kulma.", kaava=r"\varphi = \alpha"),
    vaara("Täydennys tehdään yhdeksäänkymmeneen, ei sataankahdeksaankymmeneen.", kaava=r"\varphi = 180^{\circ} - \alpha"),
    vaara("Kaksinkertaistaminen ei liity tähän.", kaava=r"\varphi = 2\alpha")],
   kysymys="Suuntavektorin ja tason normaalin välinen kulma on $\\alpha$. Mikä on suoran ja tason välinen kulma?",
   saanto="suoran-ja-tason-kulma"),

 T("maa9-ehto-ristitulo", "maarittelyehto", "9.4 Ristitulo",
   "Ristitulo on nollavektori täsmälleen silloin, kun vektorit ovat yhdensuuntaiset.",
   [oikea(kaava=r"\overline{a} \parallel \overline{b}"),
    vaara("Kohtisuoruudessa pistetulo on nolla, ei ristitulo.", kaava=r"\overline{a} \perp \overline{b}"),
    vaara("Pituuksien yhtäsuuruus ei vaikuta ristituloon.", kaava=r"|\overline{a}| = |\overline{b}|"),
    vaara("Ristitulo voi olla nollavektori, vaikka kumpikaan vektori ei ole nollavektori.", kaava=r"\overline{a} = \overline{0}")],
   kysymys="Milloin $\\overline{a} \\times \\overline{b} = \\overline{0}$?", saanto="ristitulo-nolla"),

 T("maa9-valivaihe-etaisyys", "valivaihe", "9.8 Etäisyydet avaruudessa",
   "Pisteen etäisyys tasosta lasketaan tason normaalimuodosta.",
   [oikea(kaava=r"d = \frac{|2 \cdot 1 + 3 \cdot 2 - 1 \cdot 0 - 4|}{\sqrt{2^2 + 3^2 + (-1)^2}}"),
    vaara("Itseisarvo kuuluu osoittajaan ja nimittäjässä on normaalivektorin pituus.", kaava=r"d = 2 \cdot 1 + 3 \cdot 2 - 4"),
    vaara("Nimittäjässä on neliöjuuri, ei neliösumma sellaisenaan.", kaava=r"d = \frac{|2 + 6 - 4|}{2^2+3^2+1^2}"),
    vaara("Tämä on kahden pisteen etäisyys, ei pisteen etäisyys tasosta.", kaava=r"d = \sqrt{1^2 + 2^2 + 0^2}")],
   kysymys="Mikä on pisteen $(1, 2, 0)$ etäisyys tasosta $2x + 3y - z - 4 = 0$?",
   saanto="pisteen-etaisyys-tasosta"),
]

TEHTAVAT += [
 M("maa9-miten-taso", "9.6 Taso avaruudessa",
   "Määritä sen tason yhtälö, joka kulkee pisteiden $A$, $B$ ja $C$ kautta.",
   "Normaalivektori saadaan ristitulona kahdesta tason suuntaisesta vektorista.",
   [oikea(teksti="Muodosta kaksi tasonsuuntaista vektoria kärjistä, laske niiden ristitulo normaaliksi ja käytä pisteen ja normaalin kaavaa."),
    vaara("Pistetulo antaa luvun, josta ei saa normaalivektoria.", teksti="Laske vektoreiden pistetulo ja käytä sitä normaalina."),
    vaara("Kolme yhtälöä neljälle kertoimelle ei määrää tasoa yksikäsitteisesti ilman lisäehtoa.", teksti="Sijoita kaikki kolme pistettä yhtälöön $ax+by+cz+d=0$ ja ratkaise kertoimet."),
    vaara("Keskipiste ei määrää tason suuntaa.", teksti="Laske pisteiden keskipiste ja aseta taso kulkemaan sen kautta.")],
   saanto="tason-piste-normaali"),
]

# Uusia tehtäviä vain sinne, missä valinta on tunnistamista eikä laskemista:
# työkalun valinta, menettelyn aloitus ja vakion tunnistaminen derivoinnissa.
TEHTAVAT += [
 M("maa9-miten-pistetulo", "9.3 Pistetulo ja vektorien välinen kulma",
   "Laske kuution kahden avaruuslävistäjän välinen kulma.",
   "Kulma tarvitsee pistetuloa: ristitulo antaisi vektorin, ei kulmaa.",
   [oikea(teksti="Kirjoita lävistäjät vektoreina, laske niiden pistetulo ja "
                 "pituudet ja ratkaise kulma kulmakaavasta."),
    vaara("Ristitulo antaa kohtisuoran vektorin, ei kulmaa – sen pituudesta "
          "saisi sinin, mutta kulmakaava on suorempi tie.",
          teksti="Laske lävistäjien ristitulo ja ota siitä arkussini."),
    vaara("Lävistäjät eivät ole kohtisuorassa, joten Pythagoras ei päde "
          "niiden muodostamaan kolmioon.",
          teksti="Käytä Pythagoraan lausetta lävistäjien muodostamaan "
                 "kolmioon."),
    vaara("Pituudet ovat samat molemmilla lävistäjillä, joten niiden "
          "vertailu ei kerro kulmasta mitään.",
          teksti="Vertaa lävistäjien pituuksia keskenään.")],
   saanto="vektoreiden-kulma-3d"),

 M("maa9-miten-leikkaus", "9.7 Suoran ja tason leikkaaminen",
   "Missä pisteessä suora $\\overline{r} = \\overline{r_0} + t\\overline{s}$ "
   "leikkaa tason $ax + by + cz + d = 0$?",
   "Suoran koordinaatit sijoitetaan tason yhtälöön, jolloin jäljelle jää "
   "yhden tuntemattoman yhtälö parametrille.",
   [oikea(teksti="Kirjoita suora parametrimuotoon, sijoita $x$, $y$ ja $z$ "
                 "tason yhtälöön, ratkaise parametri ja sijoita se takaisin "
                 "suoran yhtälöön."),
    vaara("Parametri on väline, ei vastaus – kysyttiin pistettä.",
          teksti="Sijoita suoran koordinaatit tason yhtälöön ja ilmoita "
                 "parametrin arvo vastauksena."),
    vaara("Normaalin ja suuntavektorin pistetulo kertoo vain, leikkaavatko "
          "ne ylipäätään, ei leikkauskohtaa.",
          teksti="Laske suuntavektorin ja normaalin pistetulo ja päättele "
                 "siitä piste."),
    vaara("Ristitulo antaisi kahden tason leikkaussuoran suunnan, ei suoran "
          "ja tason leikkauspistettä.",
          teksti="Laske suuntavektorin ja normaalin ristitulo.")],
   saanto="suora-tason-leikkaus"),

 T("maa9-saanto-osittaisderivaatta", "laskusaanto",
   "9.13 Osittaisderivaatta ja kriittiset pisteet",
   "Kun derivoidaan $x$:n suhteen, $y$ on vakio – ja vakion derivaatta on "
   "nolla.",
   [oikea(kaava=r"\partial_x f = 2xy"),
    vaara("Myös $y$ on derivoitu, vaikka se on tässä vakio.",
          kaava=r"\partial_x f = 2xy + x^2"),
    vaara("Tämä on derivaatta $y$:n suhteen, ei $x$:n.",
          kaava=r"\partial_x f = x^2"),
    vaara("Molempia muuttujia ei deriboida samaan aikaan.",
          kaava=r"\partial_x f = 2x + 1")],
   kysymys="Mikä on $\\partial_x f$, kun $f(x, y) = x^2 y$?",
   saanto="osittaisderivaatta"),

 T("maa9-perustelu-tasa-arvokayra", "perustelu",
   "9.12 Kahden muuttujan funktio",
   "Tasa-arvokäyrä kokoaa ne pisteet, joissa funktio saa saman arvon. "
   "Neliöiden summa ei voi olla negatiivinen.",
   [oikea(teksti="Neliöiden summa ei voi olla negatiivinen, joten yhtälöllä "
                 "ei ole ratkaisuja."),
    vaara("Käyrä olisi ympyrä, jos $c$ olisi positiivinen.",
          teksti="Käyrä on ympyrä, jonka säde on $\\sqrt{c}$."),
    vaara("Origo kuuluu tasa-arvokäyrälle vain arvolla $c = 0$.",
          teksti="Käyrä kutistuu origoksi."),
    vaara("Hyperbeli syntyy neliöiden erotuksesta, ei summasta.",
          teksti="Käyrä on hyperbeli.")],
   kysymys="Millainen on funktion $f(x,y) = x^2 + y^2$ tasa-arvokäyrä, kun "
           "$c = -1$?",
   saanto="tasa-arvokayra"),
]
