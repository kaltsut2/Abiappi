# -*- coding: utf-8 -*-
"""MAA4 Analyyttinen geometria ja vektorit (3 op)."""
from .apu import S, K, V, H, L, E, T, K2, M, h, oikea, vaara

LUKU = {"otsikko": "MAA4 Analyyttinen geometria ja vektorit", "alaluvut": [
 {"otsikko": "4.1 Pisteet ja jana", "sisalto": [
   S("janan-pituus", "Janan pituus", r"d = \sqrt{(x_2-x_1)^2 + (y_2-y_1)^2}",
     selitys="Pythagoraan lause koordinaatistossa."),
   S("janan-keskipiste", "Janan keskipiste",
     r"M = \left( \frac{x_1+x_2}{2}, \frac{y_1+y_2}{2} \right)"),
   S("janan-jakopiste", "Janan jakopiste",
     r"P = \left( \frac{bx_1 + ax_2}{a+b}, \frac{by_1 + ay_2}{a+b} \right)",
     selitys="Jakaa janan suhteessa $a:b$."),
 ]},
 {"otsikko": "4.2 Suoran yhtälö", "sisalto": [
   S("suora-piste", "Yhden pisteen kaava", r"y - y_0 = k(x - x_0)",
     selitys="Käytetään, kun tiedetään yksi piste ja kulmakerroin."),
   S("suora-normaalimuoto", "Normaalimuoto", r"ax + by + c = 0",
     selitys="Kattaa myös pystysuorat, joilla kulmakerrointa ei ole."),
   S("suora-kulmakerroin-ab", "Kulmakerroin normaalimuodosta", r"k = -\frac{a}{b}", r"b \neq 0"),
   S("suora-akselit", "Akselien suuntaiset suorat", r"y = a \quad \text{ja} \quad x = b",
     selitys="$y = a$ on $x$-akselin suuntainen, $x = b$ on $y$-akselin suuntainen."),
   S("suora-parametri", "Parametrimuoto",
     r"\begin{cases} x = x_0 + t \\ y = y_0 + kt \end{cases}", r"t \in \mathbb{R}"),
 ]},
 {"otsikko": "4.3 Kulmakerroin, yhdensuuntaisuus ja kohtisuoruus", "sisalto": [
   S("kulmakerroin", "Kulmakerroin",
     r"k = \tan \alpha = \frac{\Delta y}{\Delta x} = \frac{y_2 - y_1}{x_2 - x_1}",
     selitys="$\\alpha$ on suoran suuntakulma.",
     viittaa=["derivaatta-kohdassa", "tangentti-yhtalo"]),
   L("$k > 0 \\Leftrightarrow$ nouseva suora",
     "$k < 0 \\Leftrightarrow$ laskeva suora",
     "$k = 0 \\Leftrightarrow$ suora on $x$-akselin suuntainen",
     "$k$ ei ole määritelty $\\Leftrightarrow$ suora on $y$-akselin suuntainen"),
   S("yhdensuuntaisuus", "Yhdensuuntaisuusehto", r"s_1 \parallel s_2 \Leftrightarrow k_1 = k_2",
     selitys="Tai molemmat ovat $y$-akselin suuntaisia."),
   S("kohtisuoruus", "Kohtisuoruusehto", r"s_1 \perp s_2 \Leftrightarrow k_1 k_2 = -1",
     selitys="Tai toinen on $x$- ja toinen $y$-akselin suuntainen.",
     viittaa=["normaali-yhtalo", "vektori-kohtisuoruus"]),
   S("suorien-kulma", "Suorien välinen kulma",
     r"\tan \varphi = \left| \frac{k_1 - k_2}{1 + k_1 k_2} \right|", r"\varphi \in [0^{\circ}, 90^{\circ}]"),
   S("pisteen-etaisyys", "Pisteen etäisyys suorasta",
     r"d = \frac{|ax_0 + by_0 + c|}{\sqrt{a^2 + b^2}}",
     selitys="Suora on normaalimuodossa $ax + by + c = 0$.",
     viittaa=["pisteen-etaisyys-tasosta"]),
   H("Etäisyyskaavassa suoran on oltava normaalimuodossa. Muodosta $y = kx + b$ pitää ensin siirtää kaikki samalle puolelle."),
 ]},
 {"otsikko": "4.4 Ympyrän ja paraabelin yhtälö", "sisalto": [
   S("ympyra-keskipiste", "Ympyrä, keskipistemuoto", r"(x - x_0)^2 + (y - y_0)^2 = r^2",
     selitys="Keskipiste $(x_0, y_0)$ ja säde $r$."),
   S("ympyra-origo", "Origokeskinen ympyrä", r"x^2 + y^2 = r^2"),
   S("ympyra-normaali", "Ympyrä, normaalimuoto", r"x^2 + y^2 + ax + by + c = 0",
     selitys="Keskipistemuotoon päästään täydentämällä neliöksi.",
     viittaa=["summan-nelio"]),
   S("paraabeli-huippu", "Paraabeli, huippumuoto", r"y - y_0 = a(x - x_0)^2",
     selitys="Huippu on pisteessä $(x_0, y_0)$."),
   S("paraabeli-yleinen", "Paraabeli, yleinen muoto", r"y = ax^2 + bx + c",
     selitys="$a > 0$ aukeaa ylöspäin, $a < 0$ alaspäin.",
     viittaa=["toisen-asteen-yhtalo", "diskriminantti"]),
   H("Normaalimuodosta ei näe keskipistettä eikä sädettä. Neliöksi täydentäminen on se välivaihe, jota kokeessa odotetaan."),
 ]},
 {"otsikko": "4.5 Itseisarvoyhtälö", "sisalto": [
   S("itseisarvoyhtalo", "Itseisarvoyhtälö", r"|f(x)| = a \Leftrightarrow f(x) = a \text{ tai } f(x) = -a", r"a \geq 0",
     "Itseisarvomerkit puretaan kahdeksi tapaukseksi.",
     viittaa=["itseisarvo"]),
   S("itseisarvo-negatiivinen", "Ei ratkaisua", r"|f(x)| = a, \ a < 0",
     selitys="Itseisarvo ei voi olla negatiivinen, joten ratkaisuja ei ole."),
   S("itseisarvo-etaisyytena", "Itseisarvo etäisyytenä", r"|x - a| = d",
     selitys="Pisteen $x$ etäisyys pisteestä $a$ on $d$."),
 ]},
 {"otsikko": "4.6 Vektorin käsite", "sisalto": [
   S("vektori-pituus", "Vektorin pituus", r"|\overline{a}| = \sqrt{a_x^2 + a_y^2}",
     selitys="Avaruudessa mukaan tulee $a_z^2$.",
     viittaa=["avaruusvektori-pituus", "pythagoras"]),
   S("vektori-kanta", "Kantavektoriesitys", r"\overline{a} = a_x \overline{i} + a_y \overline{j}",
     selitys="$\\overline{i}$ ja $\\overline{j}$ ovat akselien suuntaiset yksikkövektorit."),
   S("yksikkovektori", "Yksikkövektori", r"\overline{a}^{\,0} = \frac{\overline{a}}{|\overline{a}|}",
     r"\overline{a} \neq \overline{0}", "Samansuuntainen, pituus 1."),
   S("vastavektori", "Vastavektori", r"-\overline{a}",
     selitys="Samanpituinen ja vastakkaissuuntainen."),
   S("nollavektori", "Nollavektori", r"\overline{0}",
     selitys="Pituus 0 ja suunta ei ole määritelty."),
 ]},
 {"otsikko": "4.7 Vektoreiden laskutoimitukset", "sisalto": [
   S("vektori-summa", "Summa ja erotus",
     r"\overline{a} + \overline{b}, \quad \overline{a} - \overline{b}",
     selitys="Komponenteittain: $x$-osat yhteen, $y$-osat yhteen."),
   S("vektori-skalaari", "Kertominen luvulla", r"|k\overline{a}| = |k| |\overline{a}|",
     selitys="$k > 0$ säilyttää suunnan, $k < 0$ kääntää sen."),
   S("vektori-yhdensuuntaisuus", "Yhdensuuntaisuus",
     r"\overline{b} = k\overline{a} \Rightarrow \overline{b} \parallel \overline{a}",
     selitys="Yhdensuuntaiset vektorit ovat toistensa monikertoja."),
 ]},
 {"otsikko": "4.8 Pistetulo ja vektoreiden välinen kulma", "sisalto": [
   S("pistetulo", "Pistetulo", r"\overline{a} \cdot \overline{b} = a_x b_x + a_y b_y",
     selitys="Tulos on luku, ei vektori.",
     viittaa=["avaruus-pistetulo", "ristitulo"]),
   S("pistetulo-kulma", "Vektoreiden välinen kulma",
     r"\cos \alpha = \frac{\overline{a} \cdot \overline{b}}{|\overline{a}| |\overline{b}|}"),
   S("vektori-kohtisuoruus", "Kohtisuoruusehto",
     r"\overline{a} \perp \overline{b} \Leftrightarrow \overline{a} \cdot \overline{b} = 0",
     selitys="Tämä on vektorilaskennan käytetyin yksittäinen tulos."),
   H("Pistetulon tulos on luku. Jos vastaukseksi tulee vektori, jossain on mennyt väärin."),
 ]},
]}


# ---------------------------------------------------------------------------
# Tehtävät. Jokaisessa alaluvussa useita, ja perustelu kertoo miksi vastaus
# on oikea – ei vain mikä se on. Ks. maa3.py, jossa sama tapa on kuvattu.
# ---------------------------------------------------------------------------

TEHTAVAT = [
 # --- 4.1 Pisteet ja jana -----------------------------------------------
 T("maa4-saanto-janan-pituus", "laskusaanto", "4.1 Pisteet ja jana",
   "Kahden pisteen välinen jana on suorakulmaisen kolmion hypotenuusa, jonka "
   "kateetit ovat vaakasuora ero $x_2-x_1$ ja pystysuora ero $y_2-y_1$. "
   "Pythagoras antaa siis $d = \\sqrt{(x_2-x_1)^2 + (y_2-y_1)^2}$. Erotusten "
   "järjestyksellä ei ole väliä, koska ne korotetaan neliöön: $(3-7)^2$ ja "
   "$(7-3)^2$ ovat molemmat $16$.",
   [oikea(kaava=r"d = \sqrt{(x_2-x_1)^2 + (y_2-y_1)^2}"),
    vaara("Koordinaattien erotukset eivät laske yhteen suoraan. Tämä antaisi reittiä pitkin kuljetun matkan ruudukossa, ei suoraa etäisyyttä – sama virhe kuin jos kolmion hypotenuusa laskettaisiin kateettien summana.", kaava=r"d = (x_2-x_1) + (y_2-y_1)"),
    vaara("Neliöjuurta ei voi ottaa termeittäin: $\\sqrt{a^2+b^2} \\neq a + b$. Esimerkiksi $\\sqrt{9+16} = 5$, ei $7$.", kaava=r"d = \sqrt{(x_2-x_1)^2} + \sqrt{(y_2-y_1)^2}"),
    vaara("Tämä on janan keskipiste, eli piste – ei pituus. Vastaus olisi koordinaattipari, ei luku.", kaava=r"d = \left(\frac{x_1+x_2}{2}, \frac{y_1+y_2}{2}\right)")],
   kysymys="Millä lasketaan pisteiden $(x_1,y_1)$ ja $(x_2,y_2)$ etäisyys?",
   saanto="janan-pituus"),

 T("maa4-valivaihe-janan-pituus", "valivaihe", "4.1 Pisteet ja jana",
   "Lasketaan koordinaattien erotukset: $x$-suunnassa $5 - 1 = 4$ ja $y$-suunnassa "
   "$7 - 4 = 3$. Nämä ovat suorakulmaisen kolmion kateetit, joten jana on "
   "hypotenuusa: $d = \\sqrt{4^2 + 3^2} = \\sqrt{25} = 5$. Luvut $3$, $4$ ja $5$ "
   "ovat tuttu Pythagoraan kolmikko, mistä tunnistaa että tehtävä on laadittu "
   "menemään tasan.",
   [oikea(kaava=r"d = \sqrt{4^2 + 3^2} = \sqrt{25} = 5"),
    vaara("Tämä on kateettien summa eli ruudukkoa pitkin kuljettu matka. Suora reitti on aina lyhyempi kuin mutka kahden kateetin kautta.", kaava=r"d = 4 + 3 = 7"),
    vaara("Erotukset on laskettu ristiin: $x$ vähennetään $x$:stä ja $y$ $y$:stä, ei toisistaan.", kaava=r"d = \sqrt{(5-4)^2 + (7-1)^2}"),
    vaara("Neliöjuuri puuttuu. $25$ on etäisyyden neliö, ei etäisyys.", kaava=r"d = 4^2 + 3^2 = 25")],
   kysymys="Mikä on pisteiden $(1,4)$ ja $(5,7)$ etäisyys?",
   saanto="janan-pituus"),

 T("maa4-valivaihe-keskipiste", "valivaihe", "4.1 Pisteet ja jana",
   "Keskipiste on molempien koordinaattien keskiarvo erikseen: "
   "$x$-koordinaatti $\\frac{-2+6}{2} = 2$ ja $y$-koordinaatti "
   "$\\frac{3+(-1)}{2} = 1$. Keskipiste on siis $(2, 1)$. Tulosta voi tarkistaa "
   "päättelemällä: sen pitää olla päätepisteiden välissä molemmissa suunnissa.",
   [oikea(kaava=r"M = \left(\frac{-2+6}{2}, \frac{3+(-1)}{2}\right) = (2, 1)"),
    vaara("Keskiarvossa lasketaan yhteen ja jaetaan kahdella, ei vähennetä. Erotus kertoo etäisyyden suunnittain, ei keskikohtaa.", kaava=r"M = \left(\frac{6-(-2)}{2}, \frac{-1-3}{2}\right) = (4, -2)"),
    vaara("Jako kahdella puuttuu: tämä on koordinaattien summa, joka on keskipisteestä kaksinkertaisesti origosta katsoen.", kaava=r"M = (-2+6, \ 3+(-1)) = (4, 2)"),
    vaara("Koordinaatit menivät ristiin: $x$-koordinaatti lasketaan $x$-arvoista ja $y$ $y$-arvoista.", kaava=r"M = \left(\frac{-2+3}{2}, \frac{6+(-1)}{2}\right)")],
   kysymys="Mikä on pisteiden $(-2,3)$ ja $(6,-1)$ määräämän janan keskipiste?",
   saanto="janan-keskipiste"),

 T("maa4-valivaihe-paatepiste", "valivaihe", "4.1 Pisteet ja jana",
   "Keskipistekaavaa käytetään takaperin. Jos $M = \\frac{A+B}{2}$, niin "
   "$B = 2M - A$ kummallekin koordinaatille erikseen: "
   "$x_B = 2 \\cdot 4 - 1 = 7$ ja $y_B = 2 \\cdot 5 - 2 = 8$. Tarkistus käy "
   "laskemalla keskipiste takaisin: $\\frac{1+7}{2} = 4$ ja $\\frac{2+8}{2} = 5$.",
   [oikea(kaava=r"B = (2 \cdot 4 - 1, \ 2 \cdot 5 - 2) = (7, 8)"),
    vaara("Tämä on $A$:n ja $M$:n erotus, eli siirtymä keskipisteeseen. Toinen päätepiste on vielä saman matkan päässä sen takana, joten siirtymä on laskettava kahdesti.", kaava=r"B = (4-1, \ 5-2) = (3, 3)"),
    vaara("Keskipisteen koordinaattien kaksinkertaistaminen unohtaa, että $A$ on vähennettävä. Tämä olisi oikein vain jos $A$ olisi origo.", kaava=r"B = (2 \cdot 4, \ 2 \cdot 5) = (8, 10)"),
    vaara("Keskipiste ei ole päätepiste. Jos $B = M$, jana kutistuisi puoleen alkuperäisestä.", kaava=r"B = (4, 5)")],
   kysymys="Janan $AB$ keskipiste on $(4,5)$ ja $A = (1,2)$. Mikä on $B$?",
   saanto="janan-keskipiste"),

 T("maa4-perustelu-pythagoras-koordinaatisto", "perustelu", "4.1 Pisteet ja jana",
   "Etäisyyskaava ei ole oma itsenäinen sääntönsä vaan Pythagoraan lause "
   "koordinaatistossa. Kahden pisteen välille piirretty jana on hypotenuusa "
   "suorakulmaisessa kolmiossa, jonka toinen kateetti on akselien suuntainen "
   "vaakamatka ja toinen pystymatka. Koska akselit ovat kohtisuorassa, kulma "
   "niiden välissä on $90^{\\circ}$, ja Pythagoras pätee.",
   [oikea(teksti="Koordinaattierot muodostavat suorakulmaisen kolmion kateetit, koska akselit ovat kohtisuorassa."),
    vaara("Yhdenmuotoisuus vertaa kahta kuviota keskenään. Tässä on vain yksi kolmio, eikä mitään verrattavaa.", teksti="Yhdenmuotoisten kolmioiden vastinsivujen suhde on vakio."),
    vaara("Kosinilause pätee kyllä, mutta se on yleisempi kuin tarpeen. Koska kulma on tasan $90^{\\circ}$, kosinitermi häviää ja jäljelle jää juuri Pythagoras.", teksti="Kosinilause kaikille kolmioille."),
    vaara("Kulmakerroin kertoo suoran jyrkkyyden, ei kahden pisteen etäisyyttä. Sama kulmakerroin voi olla janoilla, jotka ovat hyvin eri pituisia.", teksti="Suoran kulmakertoimen määritelmä.")],
   kysymys="Millä perustellaan etäisyyskaava $d = \\sqrt{(x_2-x_1)^2+(y_2-y_1)^2}$?",
   saanto="janan-pituus"),

 M("maa4-miten-kolmion-laji", "4.1 Pisteet ja jana",
   "Kolmion kärjet ovat $A=(0,0)$, $B=(4,0)$ ja $C=(0,3)$. Onko kolmio suorakulmainen?",
   "Kun kärjet on annettu koordinaatteina, sivujen pituudet saadaan "
   "etäisyyskaavalla: $AB = 4$, $AC = 3$ ja $BC = \\sqrt{4^2+3^2} = 5$. "
   "Suorakulmaisuus tarkistetaan Pythagoraan käänteislauseella: jos kahden "
   "lyhyemmän sivun neliöiden summa on pisimmän neliö, kulma on suora. Tässä "
   "$3^2 + 4^2 = 25 = 5^2$, joten kolmio on suorakulmainen ja suora kulma on "
   "pisimmän sivun vastaisessa kärjessä $A$. Vaihtoehtoisesti sen näkee "
   "vektoreista: $\\overline{AB} \\cdot \\overline{AC} = 0$.",
   [oikea(teksti="Laske sivujen pituudet etäisyyskaavalla ja tarkista, toteutuuko $a^2+b^2=c^2$."),
    vaara("Kulmien summa on $180^{\\circ}$ kaikissa kolmioissa, joten se ei erottele suorakulmaista muista. Se ei myöskään anna yksittäisen kulman suuruutta.", teksti="Laske kulmien summa ja tarkista, onko se $180^{\\circ}$."),
    vaara("Pinta-ala ei kerro kulmista. Samalla alalla on äärettömän monta erimuotoista kolmiota, joista vain osa on suorakulmaisia.", teksti="Laske pinta-ala ja päättele siitä kulma."),
    vaara("Keskipisteet eivät liity kulmien suuruuteen. Ne kertovat vain sivujen puolivälin sijainnin.", teksti="Laske sivujen keskipisteet ja vertaa niitä.")],
   saanto="janan-pituus"),

 # --- 4.2 Suoran yhtälö --------------------------------------------------
 T("maa4-saanto-suora-piste", "laskusaanto", "4.2 Suoran yhtälö",
   "Kun tiedetään yksi piste $(x_0,y_0)$ ja kulmakerroin $k$, suora saadaan "
   "muodosta $y - y_0 = k(x - x_0)$. Kaava sanoo suoraan sen, mitä kulmakerroin "
   "tarkoittaa: kun $x$ muuttuu määrän $x - x_0$, niin $y$ muuttuu $k$-kertaisesti. "
   "Muoto $y = kx + b$ toimisi myös, mutta siinä vakio $b$ olisi laskettava "
   "erikseen sijoittamalla – yhden pisteen kaava säästää sen välivaiheen.",
   [oikea(kaava=r"y - y_0 = k(x - x_0)"),
    vaara("Merkit ovat väärinpäin. Sijoitus $x = x_0$ antaisi tällä $y = -y_0$, vaikka pisteen pitäisi toteuttaa yhtälö eli antaa $y = y_0$.", kaava=r"y + y_0 = k(x + x_0)"),
    vaara("Kulmakerroin kertoo $x$:n muutoksen, ei $y$:n. Tällä kaavalla $k$ vaikuttaisi väärään suuntaan: suuri $k$ tuottaisi loivan suoran.", kaava=r"x - x_0 = k(y - y_0)"),
    vaara("Tämä on kulmakertoimen määritelmä kahdesta pisteestä, ei suoran yhtälö. Siinä on kaksi pistettä, tässä yksi.", kaava=r"k = \frac{y_2-y_1}{x_2-x_1}")],
   kysymys="Tunnetaan piste $(x_0,y_0)$ ja kulmakerroin $k$. Millä muodostetaan suoran yhtälö?",
   saanto="suora-piste"),

 T("maa4-valivaihe-suora-kahdesta", "valivaihe", "4.2 Suoran yhtälö",
   "Kahdesta pisteestä suora muodostetaan kahdessa vaiheessa. Ensin "
   "kulmakerroin: $k = \\frac{7-1}{4-2} = \\frac{6}{2} = 3$. Sitten yhden pisteen "
   "kaava kumman tahansa pisteen kanssa: $y - 1 = 3(x - 2)$. Pisteen valinnalla ei "
   "ole väliä – molemmat antavat saman suoran, mikä on hyvä tarkistuskeino.",
   [oikea(kaava=r"k = \frac{7-1}{4-2} = 3 \ \Rightarrow\ y - 1 = 3(x-2)"),
    vaara("Kulmakerroin on laskettu ylösalaisin: osoittajaan kuuluu $y$:n muutos ja nimittäjään $x$:n. Tämä antaisi suoran, joka on peilikuva $y=x$-suoran suhteen.", kaava=r"k = \frac{4-2}{7-1} = \tfrac{1}{3} \ \Rightarrow\ y - 1 = \tfrac{1}{3}(x-2)"),
    vaara("Erotukset on laskettu ristiin eri pisteistä. Osoittajaan ja nimittäjään on otettava koordinaatit samassa järjestyksessä.", kaava=r"k = \frac{7-2}{4-1} \ \Rightarrow\ y - 1 = \tfrac{5}{3}(x-2)"),
    vaara("Kulmakerroin on oikein, mutta pisteen sijoituksessa on merkkivirhe: kaavassa on $x - x_0$, joten kahdesta tulee miinus kaksi.", kaava=r"y - 1 = 3(x+2)")],
   kysymys="Mikä on pisteiden $(2,1)$ ja $(4,7)$ kautta kulkevan suoran yhtälö?",
   saanto="suora-piste"),

 T("maa4-valivaihe-normaalimuoto", "valivaihe", "4.2 Suoran yhtälö",
   "Normaalimuodossa kaikki termit ovat samalla puolella ja oikealla on nolla. "
   "Yhtälöstä $y = 3x - 5$ siirretään oikean puolen termit vasemmalle merkki "
   "vaihtaen: $-3x + y + 5 = 0$, tai yhtä hyvin $3x - y - 5 = 0$. Molemmat "
   "kelpaavat, koska yhtälön saa kertoa luvulla $-1$. Tätä muotoa tarvitaan "
   "etäisyyskaavassa, joka ei toimi muodolla $y = kx + b$.",
   [oikea(kaava=r"3x - y - 5 = 0"),
    vaara("Termejä siirrettäessä merkki vaihtuu. Tässä $y$ ja $-5$ on siirretty merkkiä muuttamatta, joten yhtälö ei enää vastaa alkuperäistä: sijoitus $x=2, y=1$ ei toteuta sitä.", kaava=r"3x + y + 5 = 0"),
    vaara("Tämä on yhä ratkaistu muoto, ei normaalimuoto. Normaalimuodossa oikealla puolella on nolla.", kaava=r"y - 3x = -5"),
    vaara("Vakiotermin merkki jäi muuttamatta. Kun $-5$ siirretään vasemmalle, siitä tulee $+5$ – mutta tässä koko yhtälö on kerrottu $-1$:llä vain osittain.", kaava=r"3x - y + 5 = 0")],
   kysymys="Mihin normaalimuotoon suora $y = 3x - 5$ saatetaan?",
   saanto="suora-normaalimuoto"),

 T("maa4-ehto-kulmakerroin", "maarittelyehto", "4.2 Suoran yhtälö",
   "Normaalimuodosta kulmakerroin saadaan kaavalla $k = -\\frac{a}{b}$, ja "
   "jakolasku vaatii nollasta eroavan nimittäjän. Tapauksella on myös suora "
   "geometrinen merkitys: jos $b = 0$, yhtälö on muotoa $ax + c = 0$ eli "
   "$x = -\\frac{c}{a}$, mikä on pystysuora. Pystysuoralla $\\Delta x = 0$, joten "
   "kulmakerrointa ei voi laskea – siinä ei ole kyse laskuteknisestä esteestä "
   "vaan siitä, ettei pystysuoralla ole kulmakerrointa lainkaan.",
   [oikea(kaava=r"b \neq 0"),
    vaara("Kerroin $a$ saa olla nolla. Silloin yhtälö on $by + c = 0$ eli vaakasuora, jonka kulmakerroin on $0$ – täysin kelvollinen arvo.", kaava=r"a \neq 0"),
    vaara("Vakiotermi $c$ siirtää suoraa, muttei muuta sen jyrkkyyttä. Suora $y = 2x$ ja $y = 2x + 7$ ovat yhdensuuntaisia.", kaava=r"c \neq 0"),
    vaara("Vain nimittäjän on oltava nollasta eroava. Ehto $a \\neq 0$ sulkisi turhaan pois kaikki vaakasuorat.", kaava=r"a \neq 0 \text{ ja } b \neq 0")],
   kysymys="Milloin suoralla $ax+by+c=0$ on kulmakerroin?", saanto="suora-kulmakerroin-ab"),

 T("maa4-perustelu-pystysuora", "perustelu", "4.2 Suoran yhtälö",
   "Kulmakerroin määritellään osamääränä $k = \\frac{\\Delta y}{\\Delta x}$. "
   "Pystysuoralla kaikilla pisteillä on sama $x$-koordinaatti, joten "
   "$\\Delta x = 0$ ja osamäärä jäisi nollalla jaoksi. Siksi pystysuoralla ei "
   "ole kulmakerrointa – ei siksi, että se olisi äärettömän suuri, vaan siksi "
   "ettei sitä ole määritelty. Juuri tämän takia normaalimuoto $ax+by+c=0$ on "
   "yleisempi kuin $y = kx + b$: se kattaa myös pystysuorat.",
   [oikea(teksti="Kulmakerroin on osamäärä $\\frac{\\Delta y}{\\Delta x}$, ja pystysuoralla $\\Delta x = 0$."),
    vaara("Kulmakerroin ei ole ääretön vaan määrittelemätön. Ääretön ei ole luku, eikä nollalla jakamisesta synny mitään arvoa.", teksti="Kulmakerroin on ääretön."),
    vaara("Pystysuora on yhtä lailla suora kuin mikä tahansa muukin. Sen yhtälö on $x = b$, joka on täysin kelvollinen suoran yhtälö normaalimuodossa.", teksti="Pystysuora ei ole suora."),
    vaara("Kulmakerroin $0$ kuuluu vaakasuoralle, joka on pystysuoran vastakohta. Vaakasuoralla $\\Delta y = 0$, mikä on eri asia kuin $\\Delta x = 0$.", teksti="Pystysuoran kulmakerroin on nolla.")],
   kysymys="Miksi pystysuoralla $x = 3$ ei ole kulmakerrointa?",
   saanto="suora-kulmakerroin-ab"),

 M("maa4-miten-suora-ehdoilla", "4.2 Suoran yhtälö",
   "Määritä suoran yhtälö, joka kulkee pisteen $(2,-1)$ kautta ja on yhdensuuntainen suoran $2x - 4y + 3 = 0$ kanssa.",
   "Yhdensuuntaisuus tarkoittaa samaa kulmakerrointa, joten se on haettava "
   "annetusta suorasta ensin. Normaalimuodosta $k = -\\frac{a}{b} = "
   "-\\frac{2}{-4} = \\frac{1}{2}$. Nyt tiedetään piste ja kulmakerroin, joten "
   "yhden pisteen kaava viimeistelee: $y + 1 = \\frac{1}{2}(x - 2)$. Huomaa "
   "merkki: $y - (-1)$ on $y + 1$.",
   [oikea(teksti="Ratkaise annetun suoran kulmakerroin, käytä samaa kerrointa ja sijoita piste yhden pisteen kaavaan."),
    vaara("Kulmakertoimien tulo $-1$ on kohtisuoruuden ehto. Yhdensuuntaisilla suorilla kulmakertoimet ovat yhtä suuret, eivät toistensa negatiivisia käänteislukuja.", teksti="Ota kulmakertoimeksi annetun suoran kulmakertoimen negatiivinen käänteisluku."),
    vaara("Kertoimet $2$ ja $-4$ eivät ole kulmakerroin sellaisenaan. Normaalimuodosta kulmakerroin saadaan osamääränä $-\\frac{a}{b}$.", teksti="Ota kulmakertoimeksi suoraan luku $2$."),
    vaara("Pisteen etäisyys ei liity suoran muodostamiseen. Se vastaisi eri kysymykseen: kuinka kaukana piste on annetusta suorasta.", teksti="Laske pisteen etäisyys annetusta suorasta.")],
   saanto="yhdensuuntaisuus"),
]

TEHTAVAT += [
 # --- 4.3 Kulmakerroin, yhdensuuntaisuus ja kohtisuoruus ----------------
 T("maa4-saanto-etaisyys", "laskusaanto", "4.3 Kulmakerroin, yhdensuuntaisuus ja kohtisuoruus",
   "Pisteen etäisyys suorasta on lyhin matka eli kohtisuora etäisyys. Kaavassa "
   "$d = \\frac{|ax_0+by_0+c|}{\\sqrt{a^2+b^2}}$ osoittaja saadaan sijoittamalla "
   "pisteen koordinaatit suoran yhtälön vasemmalle puolelle. Itseisarvo tarvitaan, "
   "koska etäisyys ei voi olla negatiivinen – merkki kertoisi vain, kummalla "
   "puolella suoraa piste on. Nimittäjä $\\sqrt{a^2+b^2}$ normittaa tuloksen, "
   "koska saman suoran yhtälön saa kertoa millä tahansa luvulla.",
   [oikea(kaava=r"d = \frac{|ax_0 + by_0 + c|}{\sqrt{a^2+b^2}}"),
    vaara("Tämä on kahden pisteen etäisyys. Suora ei ole piste, eikä siinä ole yhtä koordinaattiparia johon verrata.", kaava=r"d = \sqrt{(x_2-x_1)^2+(y_2-y_1)^2}"),
    vaara("Sekä itseisarvo että nimittäjä puuttuvat. Ilman nimittäjää tulos muuttuisi, jos yhtälö kerrottaisiin kahdella – vaikka suora olisi sama.", kaava=r"d = ax_0 + by_0 + c"),
    vaara("Tämä on kulmakerroin, joka kertoo suoran jyrkkyyden. Se ei riipu pisteestä lainkaan.", kaava=r"d = -\frac{a}{b}")],
   kysymys="Millä lasketaan pisteen $(x_0,y_0)$ etäisyys suorasta $ax+by+c=0$?",
   saanto="pisteen-etaisyys"),

 T("maa4-valivaihe-etaisyys-luku", "valivaihe", "4.3 Kulmakerroin, yhdensuuntaisuus ja kohtisuoruus",
   "Suora on jo normaalimuodossa, joten kertoimet ovat $a=3$, $b=-4$ ja $c=5$. "
   "Sijoitetaan piste osoittajaan: $|3 \\cdot 1 + (-4) \\cdot 2 + 5| = |3-8+5| = 0$. "
   "Nimittäjä on $\\sqrt{3^2+(-4)^2} = 5$. Etäisyys on siis $0$, mikä tarkoittaa "
   "että piste on suoralla – ja niinhän se on, sillä sijoitus toteuttaa yhtälön. "
   "Nolla on tässä oikea vastaus, ei virhe.",
   [oikea(kaava=r"d = \frac{|3 \cdot 1 - 4 \cdot 2 + 5|}{\sqrt{3^2+(-4)^2}} = \frac{0}{5} = 0"),
    vaara("Nimittäjä on laskettu kertoimien summana. Kaavassa on neliöjuuri neliöiden summasta: $\\sqrt{9+16}=5$, ei $3+(-4)=-1$.", kaava=r"d = \frac{|3-8+5|}{3+(-4)}"),
    vaara("Kerroin $b$ on $-4$, ei $4$. Merkki on osa kerrointa ja se tulee mukaan sijoitukseen.", kaava=r"d = \frac{|3 \cdot 1 + 4 \cdot 2 + 5|}{5} = \frac{16}{5}"),
    vaara("Neliöjuuri puuttuu nimittäjästä. $a^2+b^2 = 25$ on etäisyyden nimittäjän neliö, ei nimittäjä.", kaava=r"d = \frac{0}{25}")],
   kysymys="Mikä on pisteen $(1,2)$ etäisyys suorasta $3x - 4y + 5 = 0$?",
   saanto="pisteen-etaisyys"),

 T("maa4-valivaihe-kohtisuora-kerroin", "valivaihe", "4.3 Kulmakerroin, yhdensuuntaisuus ja kohtisuoruus",
   "Kohtisuoruusehto on $k_1 k_2 = -1$, josta $k_2 = -\\frac{1}{k_1}$. Kyseessä "
   "on siis negatiivinen käänteisluku: ensin käännetään ylösalaisin, sitten "
   "vaihdetaan merkki. Kun $k_1 = \\frac{3}{4}$, saadaan $k_2 = -\\frac{4}{3}$. "
   "Tarkistus: $\\frac{3}{4} \\cdot \\left(-\\frac{4}{3}\\right) = -1$. Huomaa "
   "myös, että toisen suoran on oltava laskeva, jos toinen on nouseva.",
   [oikea(kaava=r"k_2 = -\frac{4}{3}"),
    vaara("Pelkkä merkin vaihto ei riitä: $\\frac{3}{4} \\cdot \\left(-\\frac{3}{4}\\right) = -\\frac{9}{16}$, ei $-1$. Myös käänteisluku tarvitaan.", kaava=r"k_2 = -\frac{3}{4}"),
    vaara("Käänteisluku ilman merkin vaihtoa antaa tulon $1$, ei $-1$. Silloin molemmat suorat olisivat nousevia eivätkä voisi olla kohtisuorassa.", kaava=r"k_2 = \frac{4}{3}"),
    vaara("Yhtä suuret kulmakertoimet tarkoittavat yhdensuuntaisia suoria. Ne eivät leikkaa lainkaan, saati kohtisuorasti.", kaava=r"k_2 = \frac{3}{4}")],
   kysymys="Suoran kulmakerroin on $\\frac{3}{4}$. Mikä on sitä vastaan kohtisuoran suoran kulmakerroin?",
   saanto="kohtisuoruus"),

 T("maa4-valivaihe-suorien-kulma", "valivaihe", "4.3 Kulmakerroin, yhdensuuntaisuus ja kohtisuoruus",
   "Suorien välinen kulma saadaan kaavasta $\\tan\\varphi = \\left|"
   "\\frac{k_1-k_2}{1+k_1k_2}\\right|$. Sijoitus $k_1=1$, $k_2=0$ antaa "
   "$\\tan\\varphi = \\left|\\frac{1-0}{1+0}\\right| = 1$, joten "
   "$\\varphi = 45^{\\circ}$. Tulos on järkevä: suora $y=x$ nousee $45^{\\circ}$:n "
   "kulmassa ja $y=2$ on vaakasuora. Itseisarvo takaa, että vastaus on aina "
   "terävä kulma – suorat muodostavat kaksi kulmaa, ja sovitusti ilmoitetaan "
   "pienempi.",
   [oikea(kaava=r"\tan\varphi = \left|\frac{1-0}{1+1 \cdot 0}\right| = 1 \ \Rightarrow\ \varphi = 45^{\circ}"),
    vaara("Nimittäjässä on $1 + k_1k_2$, ei $k_1k_2$. Pelkällä tulolla nimittäjä olisi tässä nolla, eikä jakolasku onnistuisi.", kaava=r"\tan\varphi = \left|\frac{1-0}{1 \cdot 0}\right|"),
    vaara("Kulmakertoimien erotus ei ole kulma vaan tangentin arvo. Siitä on vielä otettava käänteisfunktio.", kaava=r"\varphi = 1 - 0 = 1^{\circ}"),
    vaara("Tämä on kulmakertoimien summa, jolla ei ole geometrista merkitystä. Kaavassa on erotus osoittajassa.", kaava=r"\tan\varphi = |1 + 0| = 1")],
   kysymys="Mikä on suorien $y = x$ ja $y = 2$ välinen kulma?",
   saanto="suorien-kulma"),

 T("maa4-ehto-yhdensuuntaisuus", "maarittelyehto", "4.3 Kulmakerroin, yhdensuuntaisuus ja kohtisuoruus",
   "Yhdensuuntaisuusehto $k_1 = k_2$ edellyttää, että kummallakin suoralla on "
   "kulmakerroin. Pystysuorilla sitä ei ole, joten ehtoa ei voi käyttää – "
   "vaikka kaksi pystysuoraa on selvästi yhdensuuntaista. Siksi säännössä on "
   "erillinen lisäys: tai molemmat ovat $y$-akselin suuntaisia. Tämä on "
   "tyypillinen kokeen ansa, jossa muuten oikea päättely kaatuu unohtuneeseen "
   "erikoistapaukseen.",
   [oikea(teksti="Kumpikaan suora ei ole pystysuora, eli molemmilla on kulmakerroin."),
    vaara("Leikkaaminen on nimenomaan se, mitä yhdensuuntaiset suorat eivät tee. Ehto tutkii juuri sitä, leikkaavatko ne.", teksti="Suorat leikkaavat toisensa."),
    vaara("Normaalimuoto on vain esitystapa. Kulmakerroin saadaan kummastakin muodosta, kunhan suora ei ole pystysuora.", teksti="Suorat on annettu normaalimuodossa."),
    vaara("Vakiotermit saavat olla erisuuret – itse asiassa niiden on oltava, muuten kyseessä on sama suora eikä kaksi yhdensuuntaista.", teksti="Suorien vakiotermit ovat yhtä suuret.")],
   kysymys="Mitä ehto $k_1 = k_2$ edellyttää, jotta sitä voi käyttää yhdensuuntaisuuden tutkimiseen?",
   saanto="yhdensuuntaisuus"),

 T("maa4-perustelu-kohtisuoruus", "perustelu", "4.3 Kulmakerroin, yhdensuuntaisuus ja kohtisuoruus",
   "Kohtisuoruusehto on $k_1 k_2 = -1$. Tarkistus: $2 \\cdot \\left(-\\frac{1}{2}"
   "\\right) = -1$, joten suorat ovat kohtisuorassa. Ehto tulee siitä, että "
   "$90^{\\circ}$:n kierto vaihtaa $\\Delta x$:n ja $\\Delta y$:n paikkaa ja "
   "kääntää toisen merkin, jolloin kulmakertoimesta tulee negatiivinen "
   "käänteisluku. Miinusmerkki on olennainen: ilman sitä suorat olisivat "
   "peilikuvia, eivät kohtisuorassa.",
   [oikea(teksti="Kohtisuoruusehto $k_1 k_2 = -1$."),
    vaara("Yhtä suuret kulmakertoimet tarkoittavat yhdensuuntaisia suoria, jotka eivät leikkaa toisiaan lainkaan.", teksti="Kulmakertoimet ovat yhtä suuret."),
    vaara("Summa $2 + \\left(-\\frac{1}{2}\\right) = \\frac{3}{2}$, ei nolla – eikä summalla olisi merkitystä vaikka se olisikin. Kohtisuoruus näkyy tulossa.", teksti="Kulmakertoimien summa on nolla."),
    vaara("Pistetulo on vektorien työkalu. Suorille vastaava ehto on juuri kulmakertoimien tulo $-1$, joka on sama asia eri kielellä.", teksti="Pistetulo on nolla.")],
   kysymys="Suoran $y = 2x + 1$ normaali on $y = -\\frac{1}{2}x + 3$. Millä se perustellaan?",
   saanto="kohtisuoruus"),

 T("maa4-kuvaaja-suora", "kuvaaja", "4.3 Kulmakerroin, yhdensuuntaisuus ja kohtisuoruus",
   "Kohtisuoran kulmakerroin on negatiivinen käänteisluku: kun $k_1 = 2$, niin "
   "$k_2 = -\\frac{1}{2}$. Kuvaajasta sen tunnistaa kahdesta asiasta: suora on "
   "laskeva, koska kerroin on negatiivinen, ja selvästi loivempi kuin "
   "alkuperäinen, koska käänteisluku on itseisarvoltaan pienempi. Jyrkkä nouseva "
   "ja loiva laskeva kohtaavat suorassa kulmassa.",
   [oikea(lauseke="-0.5*x+1"),
    vaara("Tämä on sama kulmakerroin eli yhdensuuntainen suora. Yhdensuuntaiset suorat eivät leikkaa toisiaan, joten ne eivät voi olla kohtisuorassa.", lauseke="2*x+1"),
    vaara("Merkki on vaihdettu mutta käänteisluku puuttuu. Tulo olisi $2 \\cdot (-2) = -4$, ei $-1$ – suorat leikkaavat, mutta eivät suorassa kulmassa.", lauseke="-2*x+1"),
    vaara("Käänteisluku ilman merkin vaihtoa antaa tulon $1$. Molemmat suorat nousevat, joten kulma niiden välissä on terävä.", lauseke="0.5*x+1")],
   kysymys="Mikä kuvaaja on kohtisuorassa suoraa $y = 2x + 1$ vastaan?",
   kaava=r"y = 2x + 1", ikkuna={"x0": -4, "x1": 4, "y0": -4, "y1": 5},
   saanto="kohtisuoruus"),

 # --- 4.4 Ympyrän ja paraabelin yhtälö ----------------------------------
 T("maa4-saanto-ympyra", "laskusaanto", "4.4 Ympyrän ja paraabelin yhtälö",
   "Keskipistemuoto $(x-x_0)^2 + (y-y_0)^2 = r^2$ sanoo suoraan, mitä ympyrä on: "
   "niiden pisteiden joukko, joiden etäisyys keskipisteestä on $r$. Vasen puoli "
   "on nimittäin etäisyyden neliö keskipisteeseen. Merkit ovat se, mikä menee "
   "helposti väärin: keskipiste $(3,-2)$ antaa $(x-3)^2 + (y+2)^2$, koska "
   "$y - (-2) = y + 2$. Sulkeissa oleva merkki on siis aina vastakkainen "
   "keskipisteen koordinaatin merkille.",
   [oikea(kaava=r"(x - x_0)^2 + (y - y_0)^2 = r^2"),
    vaara("Oikealla puolella on säteen neliö, ei säde. Vasen puoli on etäisyyden neliö, joten molempien on oltava neliöitä.", kaava=r"(x-x_0)^2 + (y-y_0)^2 = r"),
    vaara("Merkit ovat väärinpäin. Tällä yhtälöllä keskipiste olisi $(-x_0,-y_0)$, eli peilattu origon suhteen.", kaava=r"(x + x_0)^2 + (y + y_0)^2 = r^2"),
    vaara("Neliöjuuri ei jakaannu termeittäin, eikä tämä ole ympyrän yhtälö vaan kahden itseisarvon summa – se piirtäisi vinoneliön.", kaava=r"|x - x_0| + |y - y_0| = r")],
   kysymys="Mikä on ympyrän yhtälö keskipistemuodossa?",
   saanto="ympyra-keskipiste"),

 T("maa4-valivaihe-ympyra", "valivaihe", "4.4 Ympyrän ja paraabelin yhtälö",
   "Neliöksi täydentäminen tehdään muuttujittain. Termi $x^2 - 6x$ täydentyy "
   "lisäämällä ja vähentämällä $\\left(\\frac{6}{2}\\right)^2 = 9$: "
   "$x^2-6x = (x-3)^2 - 9$. Vastaavasti $y^2+4y = (y+2)^2 - 4$. Sijoitus antaa "
   "$(x-3)^2 - 9 + (y+2)^2 - 4 + 4 = 0$, josta $(x-3)^2+(y+2)^2 = 9$. Keskipiste "
   "on siis $(3,-2)$ ja säde $3$. Puolitettavan kertoimen merkki ratkaisee "
   "sulkeiden merkin: $-6x$ antaa $(x-3)$ ja $+4y$ antaa $(y+2)$.",
   [oikea(kaava=r"(x-3)^2 + (y+2)^2 = 9"),
    vaara("Merkit ovat väärinpäin. Termistä $x^2-6x$ tulee $(x-3)^2$, koska $(x-3)^2 = x^2-6x+9$ – sulkeissa on miinus, kun $x$-termin kerroin on negatiivinen.", kaava=r"(x+3)^2 + (y-2)^2 = 9"),
    vaara("Oikea puoli on laskettu väärin. Täydennykset tuovat $-9$ ja $-4$, ja alkuperäinen vakio on $+4$, joten oikealle siirtyy $9+4-4 = 9$.", kaava=r"(x-3)^2 + (y+2)^2 = 4"),
    vaara("Täydentämistä ei ole tehty lainkaan: termit on vain siirretty puolelta toiselle. Keskipistettä ei tästä muodosta näe.", kaava=r"x^2 + y^2 = 9 + 6x - 4y")],
   kysymys="Mihin muotoon tämä saatetaan?", kaava=r"x^2 + y^2 - 6x + 4y + 4 = 0",
   saanto="ympyra-normaali"),

 T("maa4-valivaihe-ympyra-sade", "valivaihe", "4.4 Ympyrän ja paraabelin yhtälö",
   "Keskipistemuodossa oikea puoli on $r^2$, ei $r$. Yhtälöstä "
   "$(x-1)^2+(y+3)^2 = 20$ saadaan siis $r = \\sqrt{20} = 2\\sqrt{5}$. "
   "Keskipiste luetaan sulkeista merkki vaihtaen: $(1,-3)$. Tavallinen virhe on "
   "ilmoittaa säteeksi $20$, mutta silloin ympyrä olisi aivan eri kokoinen – "
   "$\\sqrt{20} \\approx 4{,}5$.",
   [oikea(kaava=r"r = \sqrt{20} = 2\sqrt{5}"),
    vaara("Luku $20$ on säteen neliö. Vasen puoli on etäisyyden neliö, joten oikea puoli on myös neliö, ja säde saadaan neliöjuurella.", kaava=r"r = 20"),
    vaara("Puolittaminen ei kumoa neliöön korotusta. Neliön vastatoimitus on neliöjuuri, ja $\\sqrt{20} \\neq 10$.", kaava=r"r = \frac{20}{2} = 10"),
    vaara("Tämä on keskipisteen koordinaatti, ei säde. Keskipiste ja säde ovat eri suureita: toinen on paikka, toinen pituus.", kaava=r"r = 1")],
   kysymys="Ympyrän yhtälö on $(x-1)^2+(y+3)^2 = 20$. Mikä on säde?",
   saanto="ympyra-keskipiste"),

 T("maa4-ehto-ympyra-olemassa", "maarittelyehto", "4.4 Ympyrän ja paraabelin yhtälö",
   "Kun normaalimuoto täydennetään neliöksi, oikealle puolelle jää jokin luku, "
   "jonka pitäisi olla $r^2$. Ympyrä on olemassa vain jos tämä luku on aidosti "
   "positiivinen. Jos se on nolla, ainoa ratkaisu on keskipiste itse eli yksi "
   "piste; jos se on negatiivinen, yhtälöllä ei ole yhtään reaalista ratkaisua, "
   "koska neliöiden summa ei voi olla negatiivinen. Kokeessa tämä tulee vastaan "
   "parametritehtävissä, joissa kysytään millä vakion arvoilla ympyrä on olemassa.",
   [oikea(teksti="Neliöksi täydentämisen jälkeen oikean puolen on oltava aidosti positiivinen."),
    vaara("Nolla antaa vain yhden pisteen, ei ympyrää. Säde $0$ tarkoittaisi, että kehä on kutistunut keskipisteeseen.", teksti="Oikean puolen on oltava vähintään nolla."),
    vaara("Keskipiste saa olla missä tahansa – origo ei ole mitenkään erityinen. Siirto ei vaikuta siihen, onko ympyrä olemassa.", teksti="Keskipisteen on oltava origossa."),
    vaara("Kertoimet $a$ ja $b$ vain siirtävät keskipistettä. Ne saavat olla nollia, jolloin ympyrä on origokeskinen.", teksti="Kertoimien $a$ ja $b$ on oltava nollasta eroavia.")],
   kysymys="Milloin yhtälö $x^2+y^2+ax+by+c=0$ esittää ympyrää?",
   saanto="ympyra-normaali"),

 T("maa4-kuvaaja-paraabeli", "kuvaaja", "4.4 Ympyrän ja paraabelin yhtälö",
   "Huippumuoto $y - y_0 = a(x-x_0)^2$ kertoo huipun paikan suoraan, kun merkit "
   "luetaan oikein. Yhtälöstä $y + 1 = (x-2)^2$ nähdään $x_0 = 2$ ja $y_0 = -1$, "
   "eli huippu on $(2,-1)$. Sulkeissa oleva merkki on vastakkainen siirron "
   "suunnalle: $(x-2)$ siirtää oikealle, ei vasemmalle. Pystysuunnassa taas "
   "$y+1$ tarkoittaa $y-(-1)$, joten siirto on alaspäin.",
   [oikea(lauseke="(x-2)^2-1"),
    vaara("Sulkeiden merkki siirtää vastakkaiseen suuntaan kuin miltä näyttää. Muoto $(x+2)^2$ vastaa huippua kohdassa $x=-2$, eli vasemmalla.", lauseke="(x+2)^2-1"),
    vaara("Pystysuuntainen siirto on väärään suuntaan. Yhtälössä $y+1$ siirretään vasemmalta oikealle muodossa $y = (x-2)^2 - 1$, joten huippu on origon alapuolella.", lauseke="(x-2)^2+1"),
    vaara("Ilman siirtoja huippu olisi origossa. Yhtälössä on kuitenkin molemmat siirrot mukana.", lauseke="x^2")],
   kysymys="Mikä kuvaaja vastaa yhtälöä?", kaava=r"y + 1 = (x - 2)^2",
   ikkuna={"x0": -2, "x1": 6, "y0": -3, "y1": 6}, saanto="paraabeli-huippu"),

 M("maa4-miten-ympyra", "4.4 Ympyrän ja paraabelin yhtälö",
   "Määritä ympyrän $x^2 + y^2 - 4x + 2y - 4 = 0$ keskipiste ja säde.",
   "Normaalimuodosta ei näe keskipistettä eikä sädettä, joten yhtälö on "
   "muokattava keskipistemuotoon. Se tehdään täydentämällä neliöksi "
   "muuttujittain: $x^2-4x = (x-2)^2-4$ ja $y^2+2y = (y+1)^2-1$. Sijoitus antaa "
   "$(x-2)^2 + (y+1)^2 = 9$, josta luetaan keskipiste $(2,-1)$ ja säde $3$. "
   "Neliöksi täydentäminen on juuri se välivaihe, jota kokeessa odotetaan "
   "näkyviin.",
   [oikea(teksti="Täydennä $x$- ja $y$-termit neliöiksi ja lue keskipiste ja säde keskipistemuodosta."),
    vaara("Kertoimet eivät ole koordinaatteja sellaisenaan. Keskipisteen koordinaatti on kertoimen puolikas vastamerkkisenä: $-4$ antaa $x_0 = 2$, ei $-4$.", teksti="Lue keskipiste suoraan kertoimista $-4$ ja $2$."),
    vaara("Vakiotermi $-4$ ei ole säteen neliö ennen täydentämistä, koska täydennykset muuttavat sitä. Keskipistekään ei ole origossa, sillä yhtälössä on $x$- ja $y$-termit.", teksti="Ota säteeksi $\\sqrt{4}$ ja keskipisteeksi origo."),
    vaara("Derivointi etsii ääriarvoja funktiolta. Ympyrä ei ole funktion kuvaaja, eikä keskipiste ole ääriarvokohta.", teksti="Derivoi yhtälö ja etsi ääriarvokohdat.")],
   saanto="ympyra-normaali"),
]

TEHTAVAT += [
 K2("maa4-kuvaaja-huippumuoto", "4.4 Ympyrän ja paraabelin yhtälö",
    "Mikä kuvaaja vastaa yhtälöä?", r"y = -(x+1)^2 + 3", "-((x+1)^2)+3",
    [h("peilaaX"), h("vaaka", 2), h("pysty", -4)],
    "Kaksi asiaa luetaan yhtälöstä. Miinusmerkki sulkeiden edessä kääntää "
    "paraabelin aukeamaan alaspäin, joten huippu on korkein kohta. Huipun paikka "
    "saadaan huippumuodosta: $(x+1)$ tarkoittaa $x-(-1)$, joten $x_0 = -1$, ja "
    "vakio $+3$ antaa $y_0 = 3$. Huippu on siis $(-1, 3)$ ja käyrä laskee siitä "
    "molempiin suuntiin.",
    ikkuna={"x0": -5, "x1": 3, "y0": -4, "y1": 5}, saanto="paraabeli-huippu"),
]

TEHTAVAT += [
 # --- 4.5 Itseisarvoyhtälö ----------------------------------------------
 T("maa4-valivaihe-itseisarvo", "valivaihe", "4.5 Itseisarvoyhtälö",
   "Itseisarvo tarkoittaa etäisyyttä nollasta, ja etäisyys $5$ saavutetaan "
   "kahdessa kohdassa: $5$ ja $-5$. Siksi yhtälö $|2x-1| = 5$ hajoaa kahdeksi "
   "tapaukseksi, $2x-1 = 5$ tai $2x-1 = -5$, joista ratkeaa $x = 3$ tai $x = -2$. "
   "Molemmat on käytävä läpi, sillä kumpikin on kelvollinen ratkaisu. Merkki "
   "koskee koko sulkeissa olevaa lauseketta, ei vain yhtä sen termiä.",
   [oikea(kaava=r"2x - 1 = 5 \text{ tai } 2x - 1 = -5"),
    vaara("Vain toinen tapaus on huomioitu, joten ratkaisu $x = -2$ jää löytymättä. Sijoitus tarkistaa sen: $|2 \\cdot (-2) - 1| = |-5| = 5$, joten se kelpaa.", kaava=r"2x - 1 = 5"),
    vaara("Neliöiminen toimisi teknisesti, mutta se on työläämpi tie ja tuo mukanaan riskin valeratkaisuista. Itseisarvon luonteva purku on jako kahteen tapaukseen.", kaava=r"(2x-1)^2 = 5"),
    vaara("Miinusmerkki kuuluu koko lausekkeelle, ei vain ensimmäiselle termille. Oikea toinen tapaus on $-(2x-1) = 5$ eli $-2x+1 = 5$.", kaava=r"-2x - 1 = 5")],
   kysymys="Mikä on seuraava välivaihe?", kaava=r"|2x - 1| = 5", saanto="itseisarvoyhtalo"),

 T("maa4-ehto-itseisarvo-negatiivinen", "maarittelyehto", "4.5 Itseisarvoyhtälö",
   "Itseisarvo on etäisyys nollasta, eikä etäisyys voi olla negatiivinen. Siksi "
   "yhtälöllä $|f(x)| = a$ ei ole yhtään ratkaisua, kun $a < 0$ – riippumatta "
   "siitä, mikä funktio $f$ on. Tämän huomaa ennen kuin alkaa purkaa yhtälöä, "
   "mikä säästää koko työn. Kun $a = 0$, ratkaisuja on tasan yksi tapaus: "
   "$f(x) = 0$, koska $+0$ ja $-0$ ovat sama luku.",
   [oikea(teksti="Yhtälöllä ei ole ratkaisuja."),
    vaara("Ratkaisuja ei ole yhtään, ei kahta. Kahden tapauksen jako pätee vain kun oikea puoli on positiivinen.", teksti="Yhtälöllä on kaksi ratkaisua."),
    vaara("Kaikki reaaliluvut toteuttaisivat yhtälön vain jos molemmat puolet olisivat aina yhtä suuret. Itseisarvo ei ole koskaan negatiivinen, joten yksikään $x$ ei kelpaa.", teksti="Kaikki reaaliluvut ovat ratkaisuja."),
    vaara("Yksi ratkaisu syntyy tapauksessa $a = 0$. Negatiivisella $a$:lla ei synny yhtään.", teksti="Yhtälöllä on tasan yksi ratkaisu.")],
   kysymys="Mitä voidaan sanoa yhtälöstä $|f(x)| = a$, kun $a < 0$?",
   saanto="itseisarvo-negatiivinen"),

 T("maa4-valivaihe-itseisarvo-etaisyys", "valivaihe", "4.5 Itseisarvoyhtälö",
   "Lauseke $|x-a|$ on pisteen $x$ etäisyys pisteestä $a$ lukusuoralla. Yhtälö "
   "$|x-4| = 3$ kysyy siis, mitkä pisteet ovat etäisyydellä $3$ pisteestä $4$. "
   "Niitä on kaksi, yksi kummallakin puolella: $4-3 = 1$ ja $4+3 = 7$. Tämä "
   "tulkinta on usein nopeampi kuin tapausjako, ja se auttaa myös "
   "epäyhtälöissä: $|x-4| < 3$ tarkoittaa väliä $(1,7)$.",
   [oikea(kaava=r"x = 4 - 3 = 1 \ \text{ tai } \ x = 4 + 3 = 7"),
    vaara("Vain toinen puoli on huomioitu. Etäisyys mitataan molempiin suuntiin, joten ratkaisuja on kaksi.", kaava=r"x = 7"),
    vaara("Luvut on laskettu yhteen väärin päin: etäisyys lisätään ja vähennetään keskipisteestä $4$, ei luvusta $3$.", kaava=r"x = 3 - 4 = -1 \ \text{ tai } \ x = 3 + 4 = 7"),
    vaara("Tämä olisi ratkaisu yhtälölle $|x| = 3$. Lauseke $x-4$ siirtää keskipisteen nollasta neloseen.", kaava=r"x = -3 \ \text{ tai } \ x = 3")],
   kysymys="Mitkä luvut toteuttavat yhtälön $|x-4| = 3$?",
   saanto="itseisarvo-etaisyytena"),

 T("maa4-perustelu-itseisarvo-kaksi", "perustelu", "4.5 Itseisarvoyhtälö",
   "Itseisarvo poistaa merkin: sekä $5$ että $-5$ antavat itseisarvoksi $5$. "
   "Kun yhtälössä lukee $|f(x)| = a$, sisällä oleva lauseke voi siis olla joko "
   "$a$ tai $-a$, ja molemmat johtavat kelvolliseen ratkaisuun. Tästä syntyy "
   "kaksi tapausta. Perustelu ei ole se, että yhtälö olisi toisen asteen – "
   "$|2x-1| = 5$ on ensimmäisen asteen yhtälö, ja silti sillä on kaksi ratkaisua.",
   [oikea(teksti="Itseisarvo saa saman arvon vastaluvuilla, joten sisällä oleva lauseke voi olla $a$ tai $-a$."),
    vaara("Yhtälön aste ei ratkaise ratkaisujen määrää tässä. Itseisarvoyhtälö $|2x-1|=5$ on ensimmäistä astetta mutta sillä on kaksi ratkaisua.", teksti="Yhtälö on toista astetta, joten ratkaisuja on kaksi."),
    vaara("Neliöiminen on vaihtoehtoinen ratkaisutapa, ei syy kahteen ratkaisuun. Kaksi tapausta on olemassa riippumatta siitä, miten yhtälö ratkaistaan.", teksti="Molemmat puolet neliöidään, jolloin syntyy kaksi juurta."),
    vaara("Ratkaisuja ei ole aina kaksi: jos oikea puoli on nolla, niitä on yksi, ja jos negatiivinen, ei yhtään.", teksti="Itseisarvoyhtälöllä on aina kaksi ratkaisua.")],
   kysymys="Miksi itseisarvoyhtälö $|f(x)| = a$ jakautuu kahteen tapaukseen, kun $a > 0$?",
   saanto="itseisarvoyhtalo"),

 M("maa4-miten-itseisarvo", "4.5 Itseisarvoyhtälö",
   "Ratkaise yhtälö $|x - 2| = |2x + 1|$.",
   "Kun itseisarvo on yhtälön molemmilla puolilla, tapausjako tehdään suhteessa "
   "toisiinsa: sisällöt ovat joko samat tai vastaluvut, eli $x-2 = 2x+1$ tai "
   "$x-2 = -(2x+1)$. Tämä riittää, koska $|A| = |B|$ täsmälleen silloin kun "
   "$A = B$ tai $A = -B$. Neljää tapausta ei tarvita. Ratkaisuista saadaan "
   "$x = -3$ ja $x = \\frac{1}{3}$, ja molemmat kannattaa tarkistaa "
   "sijoittamalla.",
   [oikea(teksti="Jaa kahteen tapaukseen: $x-2 = 2x+1$ tai $x-2 = -(2x+1)$."),
    vaara("Itseisarvomerkkejä ei voi vain poistaa. Silloin löytyisi vain toinen ratkaisuista, ja $x = -3$ jäisi huomaamatta.", teksti="Poista itseisarvomerkit molemmilta puolilta ja ratkaise $x-2 = 2x+1$."),
    vaara("Neliöiminen toimii tässä ja antaa saman tuloksen, mutta se johtaa toisen asteen yhtälöön ja on tarpeettoman työläs. Kahden tapauksen jako riittää.", teksti="Neliöi molemmat puolet ja ratkaise syntyvä toisen asteen yhtälö."),
    vaara("Lausekkeiden nollakohdat ovat tapausjaon rajat epäyhtälöissä, mutta yhtälössä niitä ei tarvita. Suora jako kahteen tapaukseen on lyhyempi.", teksti="Etsi lausekkeiden nollakohdat ja tutki väleittäin.")],
   saanto="itseisarvoyhtalo"),

 # --- 4.6 Vektorin käsite ------------------------------------------------
 T("maa4-saanto-vektorin-pituus", "laskusaanto", "4.6 Vektorin käsite",
   "Vektorin pituus on sama asia kuin origosta sen kärkeen piirretyn janan "
   "pituus, joten kaava on Pythagoras: $|\\overline{a}| = \\sqrt{a_x^2+a_y^2}$. "
   "Komponentit ovat suorakulmaisen kolmion kateetit ja vektori hypotenuusa. "
   "Tulos on aina epänegatiivinen luku, vaikka komponentit olisivat negatiivisia "
   "– neliöön korotus hoitaa sen.",
   [oikea(kaava=r"|\overline{a}| = \sqrt{a_x^2 + a_y^2}"),
    vaara("Komponentit eivät laske yhteen suoraan. Vektorilla $(3,4)$ tämä antaisi $7$, vaikka pituus on $5$.", kaava=r"|\overline{a}| = a_x + a_y"),
    vaara("Neliöjuuri puuttuu: tämä on pituuden neliö. Se on sama kuin vektorin pistetulo itsensä kanssa.", kaava=r"|\overline{a}| = a_x^2 + a_y^2"),
    vaara("Itseisarvojen summa antaa niin sanotun ruudukkoetäisyyden, ei suoraa pituutta. Se on aina vähintään yhtä suuri kuin todellinen pituus.", kaava=r"|\overline{a}| = |a_x| + |a_y|")],
   kysymys="Millä lasketaan vektorin $\\overline{a} = (a_x, a_y)$ pituus?",
   saanto="vektori-pituus"),

 T("maa4-valivaihe-pituus-luku", "valivaihe", "4.6 Vektorin käsite",
   "Sijoitetaan komponentit kaavaan: $|\\overline{a}| = \\sqrt{(-5)^2 + 12^2} = "
   "\\sqrt{25+144} = \\sqrt{169} = 13$. Negatiivinen komponentti ei haittaa, "
   "koska neliöön korotus poistaa merkin – pituus on sama kuin vektorilla "
   "$(5,12)$, vain suunta on eri. Luvut $5$, $12$ ja $13$ muodostavat "
   "Pythagoraan kolmikon.",
   [oikea(kaava=r"|\overline{a}| = \sqrt{(-5)^2 + 12^2} = \sqrt{169} = 13"),
    vaara("Negatiivisen luvun neliö on positiivinen: $(-5)^2 = 25$, ei $-25$. Pituus ei voi myöskään olla pienempi kuin suurin komponentti.", kaava=r"|\overline{a}| = \sqrt{-25+144} = \sqrt{119}"),
    vaara("Tämä on komponenttien summa, joka sattuu tässä olemaan pienempi kuin pituus. Yhteenlasku ei vastaa Pythagoraan lausetta.", kaava=r"|\overline{a}| = -5 + 12 = 7"),
    vaara("Neliöjuuri puuttuu. $169$ on pituuden neliö.", kaava=r"|\overline{a}| = 169")],
   kysymys="Mikä on vektorin $\\overline{a} = (-5, 12)$ pituus?",
   saanto="vektori-pituus"),

 T("maa4-valivaihe-yksikkovektori", "valivaihe", "4.6 Vektorin käsite",
   "Yksikkövektori on samansuuntainen mutta pituudeltaan $1$. Se saadaan "
   "jakamalla vektori omalla pituudellaan: $\\overline{a}^{\\,0} = "
   "\\frac{\\overline{a}}{|\\overline{a}|}$. Tässä pituus on "
   "$\\sqrt{3^2+4^2} = 5$, joten $\\overline{a}^{\\,0} = "
   "\\left(\\frac{3}{5}, \\frac{4}{5}\\right)$. Tarkistus: "
   "$\\sqrt{(0{,}6)^2+(0{,}8)^2} = 1$. Jakaminen koskee molempia komponentteja, "
   "koska vain silloin suunta säilyy.",
   [oikea(kaava=r"\overline{a}^{\,0} = \left(\frac{3}{5}, \frac{4}{5}\right)"),
    vaara("Jakaminen vain toisella komponentilla muuttaisi suuntaa. Yksikkövektorin on osoitettava samaan suuntaan kuin alkuperäisen.", kaava=r"\overline{a}^{\,0} = \left(\frac{3}{4}, 1\right)"),
    vaara("Jakaja on vektorin pituus $5$, ei jokin komponenteista. Tämä vektori ei ole pituudeltaan yksi.", kaava=r"\overline{a}^{\,0} = \left(1, \frac{4}{3}\right)"),
    vaara("Pituuden neliöllä jakaminen kutistaa vektorin liian lyhyeksi: tuloksen pituus olisi $\\frac{1}{5}$, ei $1$.", kaava=r"\overline{a}^{\,0} = \left(\frac{3}{25}, \frac{4}{25}\right)")],
   kysymys="Mikä on vektorin $\\overline{a} = (3,4)$ suuntainen yksikkövektori?",
   saanto="yksikkovektori"),

 T("maa4-ehto-yksikkovektori", "maarittelyehto", "4.6 Vektorin käsite",
   "Yksikkövektori muodostetaan jakamalla vektori pituudellaan, joten pituus ei "
   "saa olla nolla. Ainoa vektori, jonka pituus on nolla, on nollavektori. "
   "Sillä ei muutenkaan ole suuntaa, joten samansuuntaista yksikkövektoria ei "
   "voisi edes olla olemassa – ehto ei siis ole pelkkä laskutekninen varaus "
   "vaan seuraa asian luonteesta.",
   [oikea(kaava=r"\overline{a} \neq \overline{0}"),
    vaara("Pituuden ei tarvitse olla yksi – jos olisi, vektori olisi jo valmiiksi yksikkövektori eikä muunnosta tarvittaisi.", kaava=r"|\overline{a}| = 1"),
    vaara("Komponenttien ei tarvitse olla positiivisia. Vektori $(-3,-4)$ osoittaa kolmanteen neljännekseen, ja sillä on täysin kelvollinen yksikkövektori.", kaava=r"a_x > 0 \text{ ja } a_y > 0"),
    vaara("Kumpikin komponentti saa olla nolla erikseen. Esimerkiksi $(0,5)$ on pystysuora vektori, jonka yksikkövektori on $(0,1)$.", kaava=r"a_x \neq 0 \text{ ja } a_y \neq 0")],
   kysymys="Mitä yksikkövektorin $\\overline{a}^{\\,0} = \\frac{\\overline{a}}{|\\overline{a}|}$ muodostaminen edellyttää?",
   saanto="yksikkovektori"),

 T("maa4-perustelu-nollavektori", "perustelu", "4.6 Vektorin käsite",
   "Vektorin suunta määräytyy siitä, mihin se osoittaa – eli komponenttien "
   "suhteesta. Nollavektorilla molemmat komponentit ovat nollia, joten mitään "
   "osoittavaa suuntaa ei synny eikä suhdetta voi muodostaa. Pituus on nolla, "
   "mutta suunta ei ole nolla vaan määrittelemätön. Ero on sama kuin "
   "kulmakertoimessa: pystysuoran kulmakerroin ei ole suuri vaan olematon.",
   [oikea(teksti="Komponentit ovat nollia, joten mitään osoittavaa suuntaa ei synny."),
    vaara("Suunta ei ole nolla asteen suuntainen. Nolla astetta olisi $x$-akselin suunta, joka kuuluu esimerkiksi vektorille $(1,0)$.", teksti="Nollavektorin suunta on $0^{\\circ}$."),
    vaara("Nollavektori on olemassa ja sitä tarvitaan: se on vektorien yhteenlaskun neutraalialkio, ja esimerkiksi kohtisuoruustarkasteluissa se esiintyy tuloksena.", teksti="Nollavektoria ei ole olemassa."),
    vaara("Pituus on nolla, mikä on totta, mutta kysymys koskee suuntaa. Nämä ovat vektorin kaksi eri ominaisuutta.", teksti="Nollavektorin pituus on nolla.")],
   kysymys="Miksi nollavektorilla ei ole suuntaa?",
   saanto="nollavektori"),
]

TEHTAVAT += [
 # --- 4.7 Vektoreiden laskutoimitukset -----------------------------------
 T("maa4-saanto-vektori-summa", "laskusaanto", "4.7 Vektoreiden laskutoimitukset",
   "Vektorit lasketaan yhteen komponenteittain: $x$-osat keskenään ja $y$-osat "
   "keskenään. Geometrisesti tämä vastaa vektorien asettamista peräkkäin, "
   "jolloin summa on reitti alkupisteestä loppupisteeseen. Komponenttimuoto on "
   "sama asia laskennallisesti: vaakasuorat siirtymät summautuvat keskenään ja "
   "pystysuorat keskenään.",
   [oikea(kaava=r"\overline{a} + \overline{b} = (a_x + b_x, \ a_y + b_y)"),
    vaara("Komponentit menivät ristiin. $x$-komponentti lasketaan $x$-komponenteista, ei $y$:stä – muuten vektori kiertyisi.", kaava=r"\overline{a} + \overline{b} = (a_x + b_y, \ a_y + b_x)"),
    vaara("Tämä on pistetulo, jonka tulos on luku eikä vektori. Summan on oltava vektori.", kaava=r"\overline{a} + \overline{b} = a_x b_x + a_y b_y"),
    vaara("Komponentteja ei kerrota keskenään. Kertolasku ei vastaa vektorien peräkkäin asettamista.", kaava=r"\overline{a} + \overline{b} = (a_x b_x, \ a_y b_y)")],
   kysymys="Miten vektorit lasketaan yhteen komponenttimuodossa?",
   saanto="vektori-summa"),

 T("maa4-valivaihe-vektori-erotus", "valivaihe", "4.7 Vektoreiden laskutoimitukset",
   "Erotus lasketaan komponenteittain, ja järjestys ratkaisee: "
   "$\\overline{a}-\\overline{b} = (2-5, \\ 7-3) = (-3, 4)$. Geometrisesti "
   "$\\overline{a}-\\overline{b}$ on vektori, joka osoittaa $\\overline{b}$:n "
   "kärjestä $\\overline{a}$:n kärkeen. Juuri tätä käytetään, kun muodostetaan "
   "vektori kahdesta pisteestä: $\\overline{AB} = B - A$, eli loppupiste miinus "
   "alkupiste.",
   [oikea(kaava=r"\overline{a} - \overline{b} = (2-5, \ 7-3) = (-3, 4)"),
    vaara("Vähennys on tehty väärinpäin. Tulos $(3,-4)$ on vastavektori oikealle, eli se osoittaa täysin päinvastaiseen suuntaan.", kaava=r"(5-2, \ 3-7) = (3, -4)"),
    vaara("Tämä on summa, ei erotus. Erotuksessa jälkimmäisen vektorin komponentit vähennetään.", kaava=r"(2+5, \ 7+3) = (7, 10)"),
    vaara("Komponentit menivät ristiin: $x$ vähennetään $x$:stä ja $y$ $y$:stä.", kaava=r"(2-3, \ 7-5) = (-1, 2)")],
   kysymys="Olkoon $\\overline{a} = (2,7)$ ja $\\overline{b} = (5,3)$. Mikä on $\\overline{a} - \\overline{b}$?",
   saanto="vektori-summa"),

 T("maa4-valivaihe-vektori-kahdesta-pisteesta", "valivaihe", "4.7 Vektoreiden laskutoimitukset",
   "Kahden pisteen määräämä vektori on loppupiste miinus alkupiste: "
   "$\\overline{AB} = B - A = (6-1, \\ 2-(-3)) = (5, 5)$. Järjestyksen muistaa "
   "siitä, että vektorin on osoitettava $A$:sta $B$:hen – jos se laskettaisiin "
   "toisin päin, suunta kääntyisi. Varo merkkejä: $2 - (-3) = 5$, ei $-1$.",
   [oikea(kaava=r"\overline{AB} = (6-1, \ 2-(-3)) = (5, 5)"),
    vaara("Vähennys on väärinpäin: tämä on $\\overline{BA}$, joka osoittaa vastakkaiseen suuntaan.", kaava=r"\overline{AB} = (1-6, \ -3-2) = (-5, -5)"),
    vaara("Miinusmerkki jäi huomaamatta: $2 - (-3)$ on $2+3 = 5$, ei $2-3 = -1$.", kaava=r"\overline{AB} = (5, -1)"),
    vaara("Pisteiden koordinaatit lasketaan yhteen vain keskipistettä haettaessa. Vektori on erotus.", kaava=r"\overline{AB} = (1+6, \ -3+2) = (7, -1)")],
   kysymys="Pisteet ovat $A = (1,-3)$ ja $B = (6,2)$. Mikä on vektori $\\overline{AB}$?",
   saanto="vektori-summa"),

 T("maa4-valivaihe-skalaarikerroin", "valivaihe", "4.7 Vektoreiden laskutoimitukset",
   "Luvulla kerrottaessa molemmat komponentit kerrotaan: $-2 \\cdot (3,-1) = "
   "(-6, 2)$. Pituus kertautuu luvun itseisarvolla, tässä kahdella, ja "
   "negatiivinen kerroin kääntää suunnan vastakkaiseksi. Kaava "
   "$|k\\overline{a}| = |k||\\overline{a}|$ sanoo juuri tämän: pituuteen "
   "vaikuttaa vain itseisarvo, suuntaan merkki.",
   [oikea(kaava=r"-2 \cdot (3,-1) = (-6, 2)"),
    vaara("Kerroin on kohdistettu vain ensimmäiseen komponenttiin. Silloin vektorin suunta muuttuisi, vaikka skalaarilla kertominen säilyttää suoran jolla vektori on.", kaava=r"(-6, -1)"),
    vaara("Merkki on jäänyt huomiotta jälkimmäisessä komponentissa: $-2 \\cdot (-1) = 2$, ei $-2$.", kaava=r"(-6, -2)"),
    vaara("Tämä on yhteenlasku, ei kertolasku. Luvun lisääminen komponentteihin ei säilytä suuntaa.", kaava=r"(3-2, \ -1-2) = (1, -3)")],
   kysymys="Mikä on $-2\\overline{a}$, kun $\\overline{a} = (3,-1)$?",
   saanto="vektori-skalaari"),

 T("maa4-ehto-yhdensuuntaiset-vektorit", "maarittelyehto", "4.7 Vektoreiden laskutoimitukset",
   "Vektorit ovat yhdensuuntaiset, kun toinen on toisen monikerta eli "
   "$\\overline{b} = k\\overline{a}$ jollakin luvulla $k$. Komponenteista sen "
   "näkee suhteina: $\\frac{b_x}{a_x} = \\frac{b_y}{a_y}$. Huomaa, että myös "
   "negatiivinen $k$ kelpaa – vastakkaissuuntaiset vektorit ovat yhä samalla "
   "suoralla ja siten yhdensuuntaisia. Nollavektori on erikoistapaus, joka "
   "jätetään yleensä tarkastelun ulkopuolelle, koska sillä ei ole suuntaa.",
   [oikea(kaava=r"\overline{b} = k\overline{a}"),
    vaara("Pistetulon nollaus on kohtisuoruuden ehto, eli täsmälleen päinvastainen tilanne.", kaava=r"\overline{a} \cdot \overline{b} = 0"),
    vaara("Yhtä pitkät vektorit voivat osoittaa aivan eri suuntiin. Pituus ei kerro suunnasta mitään.", kaava=r"|\overline{a}| = |\overline{b}|"),
    vaara("Tämä vaatisi kertoimen olevan tasan $1$, eli vektorien olisi oltava samat. Yhdensuuntaisuus sallii minkä tahansa kertoimen.", kaava=r"\overline{a} = \overline{b}")],
   kysymys="Milloin vektorit $\\overline{a}$ ja $\\overline{b}$ ovat yhdensuuntaiset?",
   saanto="vektori-yhdensuuntaisuus"),

 M("maa4-miten-kolmion-sivut", "4.7 Vektoreiden laskutoimitukset",
   "Kolmion kärjet ovat $A$, $B$ ja $C$. Osoita, että sivun $AB$ keskipisteen ja sivun $AC$ keskipisteen yhdistävä jana on yhdensuuntainen sivun $BC$ kanssa.",
   "Keskijanalause todistetaan vektoreilla. Merkitään $\\overline{AB} = "
   "\\overline{u}$ ja $\\overline{AC} = \\overline{v}$. Keskipisteisiin "
   "päästään puolikkailla, joten keskipisteiden välinen vektori on "
   "$\\frac{1}{2}\\overline{v} - \\frac{1}{2}\\overline{u} = \\frac{1}{2}"
   "(\\overline{v}-\\overline{u})$. Koska $\\overline{BC} = \\overline{v} - "
   "\\overline{u}$, keskijana on tasan puolet siitä – siis yhdensuuntainen ja "
   "puolet pituudesta. Yhdensuuntaisuus seuraa suoraan siitä, että vektori on "
   "toisen monikerta.",
   [oikea(teksti="Esitä keskipisteiden välinen vektori sivuvektoreilla ja osoita, että se on $\\overline{BC}$:n monikerta."),
    vaara("Pistetulon nollaus osoittaisi kohtisuoruuden, ei yhdensuuntaisuutta. Nämä ovat vastakkaiset ominaisuudet.", teksti="Osoita, että keskijanan ja sivun $BC$ pistetulo on nolla."),
    vaara("Pituuksien vertailu ei riitä. Kaksi yhtä pitkää janaa voi osoittaa mihin suuntaan tahansa – yhdensuuntaisuus vaatii saman suunnan.", teksti="Laske molempien janojen pituudet ja vertaa niitä."),
    vaara("Kulmakertoimet toimisivat koordinaateilla, mutta kärkiä ei ole annettu lukuina. Lisäksi pystysuora sivu kaataisi päättelyn – vektorit eivät kärsi siitä.", teksti="Laske kummankin janan kulmakerroin ja osoita, että ne ovat samat.")],
   saanto="vektori-yhdensuuntaisuus"),

 # --- 4.8 Pistetulo ja vektoreiden välinen kulma ------------------------
 T("maa4-saanto-pistetulo", "laskusaanto", "4.8 Pistetulo ja vektoreiden välinen kulma",
   "Pistetulo lasketaan komponenteista: $\\overline{a} \\cdot \\overline{b} = "
   "a_x b_x + a_y b_y$. Vastinkomponentit kerrotaan ja tulot lasketaan yhteen, "
   "jolloin tulos on yksi luku – ei vektori. Tämä on tärkein tarkistus: jos "
   "vastaukseksi tulee koordinaattipari, laskussa on mennyt jotain pieleen. "
   "Luku kertoo, kuinka paljon vektorit osoittavat samaan suuntaan: positiivinen "
   "tarkoittaa terävää kulmaa, negatiivinen tylppää ja nolla suoraa.",
   [oikea(kaava=r"\overline{a} \cdot \overline{b} = a_x b_x + a_y b_y"),
    vaara("Tämä on vektorien summa, jonka tulos on vektori. Pistetulon tulos on luku.", kaava=r"\overline{a} \cdot \overline{b} = (a_x + b_x, \ a_y + b_y)"),
    vaara("Komponentit menivät ristiin. Pistetulossa kerrotaan vastinkomponentit keskenään: $x$ kertaa $x$ ja $y$ kertaa $y$.", kaava=r"\overline{a} \cdot \overline{b} = a_x b_y + a_y b_x"),
    vaara("Tulos olisi vektori, ei luku. Komponenteittain kertominen ei ole pistetulo eikä sillä ole geometrista tulkintaa.", kaava=r"\overline{a} \cdot \overline{b} = (a_x b_x, \ a_y b_y)")],
   kysymys="Miten pistetulo lasketaan komponenttimuodossa?",
   saanto="pistetulo"),

 T("maa4-saanto-kohtisuora", "laskusaanto", "4.8 Pistetulo ja vektoreiden välinen kulma",
   "Kulmakaavasta $\\cos\\alpha = \\frac{\\overline{a} \\cdot \\overline{b}}"
   "{|\\overline{a}||\\overline{b}|}$ nähdään, että pistetulo on nolla "
   "täsmälleen silloin kun kosini on nolla, eli kun kulma on $90^{\\circ}$. "
   "Siksi kohtisuoruus tarkistetaan laskemalla pistetulo: jos se on nolla, "
   "vektorit ovat kohtisuorassa. Tämä on vektorilaskennan käytetyin yksittäinen "
   "tulos, ja se toimii myös avaruudessa, missä kulmakertoimia ei ole.",
   [oikea(kaava=r"\overline{a} \cdot \overline{b} = 0"),
    vaara("Monikertaisuus on yhdensuuntaisuuden ehto eli juuri päinvastainen tilanne: silloin kulma on $0^{\\circ}$ tai $180^{\\circ}$.", kaava=r"\overline{b} = k\overline{a}"),
    vaara("Pituuksien yhtäsuuruus ei kerro suunnista mitään. Kaksi yhtä pitkää vektoria voi olla samansuuntaisia, kohtisuorassa tai missä tahansa kulmassa.", kaava=r"|\overline{a}| = |\overline{b}|"),
    vaara("Tämä on suorien kohtisuoruusehto kulmakertoimille. Se tarkoittaa samaa asiaa, mutta koskee suoria eikä vektoreita – eikä se toimi pystysuorille.", kaava=r"k_1 k_2 = -1")],
   kysymys="Milloin vektorit ovat kohtisuorassa toisiaan vastaan?", saanto="vektori-kohtisuoruus"),

 T("maa4-valivaihe-pistetulo-luku", "valivaihe", "4.8 Pistetulo ja vektoreiden välinen kulma",
   "Lasketaan pistetulo: $(4)(-3) + (6)(2) = -12 + 12 = 0$. Koska tulos on "
   "nolla, vektorit ovat kohtisuorassa toisiaan vastaan. Nolla ei siis ole "
   "merkki virheestä vaan nimenomaan se tulos, jota kohtisuoruustehtävissä "
   "haetaan. Tulosta voi tarkistaa kulmakertoimilla: $\\frac{6}{4} = "
   "\\frac{3}{2}$ ja $\\frac{2}{-3} = -\\frac{2}{3}$, joiden tulo on $-1$.",
   [oikea(kaava=r"\overline{a} \cdot \overline{b} = 4(-3) + 6 \cdot 2 = -12 + 12 = 0"),
    vaara("Tulot on laskettu ristiin. Pistetulossa kerrotaan $x$ kertaa $x$ ja $y$ kertaa $y$, ei ristiin.", kaava=r"4 \cdot 2 + 6 \cdot (-3) = -10"),
    vaara("Pistetulossa tulot lasketaan yhteen, ei vähennetä. Vähennys kuuluu ristituloon, joka on avaruuden työkalu.", kaava=r"4(-3) - 6 \cdot 2 = -24"),
    vaara("Tulos on vektori, mutta pistetulon tulos on aina luku. Komponenteittain kertominen ei ole pistetulo.", kaava=r"(-12, 12)")],
   kysymys="Mikä on vektorien $\\overline{a} = (4,6)$ ja $\\overline{b} = (-3,2)$ pistetulo?",
   saanto="pistetulo"),

 T("maa4-valivaihe-vektorien-kulma", "valivaihe", "4.8 Pistetulo ja vektoreiden välinen kulma",
   "Kulma saadaan kaavasta $\\cos\\alpha = \\frac{\\overline{a} \\cdot "
   "\\overline{b}}{|\\overline{a}||\\overline{b}|}$. Osoittaja on pistetulo "
   "$3 \\cdot 1 + 0 \\cdot 1 = 3$, ja nimittäjä pituuksien tulo "
   "$3 \\cdot \\sqrt{2}$. Siis $\\cos\\alpha = \\frac{3}{3\\sqrt{2}} = "
   "\\frac{1}{\\sqrt{2}}$, josta $\\alpha = 45^{\\circ}$. Tulos on järkevä: "
   "$(3,0)$ on $x$-akselin suuntainen ja $(1,1)$ nousee $45^{\\circ}$:n kulmassa.",
   [oikea(kaava=r"\cos\alpha = \frac{3}{3\sqrt{2}} = \frac{1}{\sqrt{2}} \ \Rightarrow\ \alpha = 45^{\circ}"),
    vaara("Nimittäjä puuttuu. Pelkkä pistetulo ei ole kosini – kosinin on oltava välillä $-1$ ja $1$, eikä $3$ kelpaa.", kaava=r"\cos\alpha = 3"),
    vaara("Nimittäjässä on pituuksien tulo, ei summa. Summalla $3+\\sqrt{2}$ tulos ei vastaisi mitään geometrista suuretta.", kaava=r"\cos\alpha = \frac{3}{3+\sqrt{2}}"),
    vaara("Kosinin arvo ei ole kulma. Siitä on vielä otettava käänteisfunktio, jotta saadaan asteet.", kaava=r"\alpha = \frac{1}{\sqrt{2}} \approx 0{,}71^{\circ}")],
   kysymys="Mikä on vektorien $\\overline{a} = (3,0)$ ja $\\overline{b} = (1,1)$ välinen kulma?",
   saanto="pistetulo-kulma"),

 T("maa4-perustelu-pistetulo-merkki", "perustelu", "4.8 Pistetulo ja vektoreiden välinen kulma",
   "Kulmakaavassa $\\overline{a} \\cdot \\overline{b} = |\\overline{a}|"
   "|\\overline{b}|\\cos\\alpha$ pituudet ovat aina positiivisia, joten "
   "pistetulon merkki tulee kokonaan kosinista. Terävällä kulmalla kosini on "
   "positiivinen, suoralla nolla ja tylpällä negatiivinen. Negatiivinen "
   "pistetulo kertoo siis, että vektorit osoittavat enemmän vastakkaisiin kuin "
   "samoihin suuntiin – kulma on yli $90^{\\circ}$.",
   [oikea(teksti="Kulma on tylppä, koska pituudet ovat positiivisia ja merkki tulee kosinista."),
    vaara("Terävällä kulmalla kosini on positiivinen, jolloin myös pistetulo on positiivinen. Negatiivinen tulos sulkee tämän pois.", teksti="Kulma on terävä."),
    vaara("Suora kulma antaa pistetuloksi tasan nolla, koska $\\cos 90^{\\circ} = 0$. Negatiivinen tulos tarkoittaa jotain muuta.", teksti="Vektorit ovat kohtisuorassa."),
    vaara("Negatiivinen pistetulo on täysin mahdollinen eikä merkki virheestä. Esimerkiksi vastakkaissuuntaisilla vektoreilla se on aina negatiivinen.", teksti="Laskussa on virhe, koska pistetulo ei voi olla negatiivinen.")],
   kysymys="Vektorien pistetulo on negatiivinen. Mitä se kertoo niiden välisestä kulmasta?",
   saanto="pistetulo-kulma"),

 M("maa4-miten-kohtisuoruus", "4.8 Pistetulo ja vektoreiden välinen kulma",
   "Nelikulmion kärjet ovat $A$, $B$, $C$ ja $D$. Osoita, että lävistäjät $AC$ ja $BD$ ovat kohtisuorassa toisiaan vastaan.",
   "Kohtisuoruus osoitetaan vektoreilla, koska se toimii aina: muodostetaan "
   "lävistäjävektorit $\\overline{AC} = C - A$ ja $\\overline{BD} = D - B$, ja "
   "näytetään että niiden pistetulo on nolla. Kulmakerroinehto $k_1k_2 = -1$ "
   "antaisi saman tuloksen, mutta se kaatuu jos jompikumpi lävistäjä sattuu "
   "olemaan pystysuora – silloin kulmakerrointa ei ole. Pistetulo ei tunne tätä "
   "erikoistapausta, joten se on turvallisempi valinta.",
   [oikea(teksti="Muodosta lävistäjävektorit kärkipisteistä ja osoita, että niiden pistetulo on nolla."),
    vaara("Kulmakerroinehto toimii useimmiten, mutta pystysuoralla lävistäjällä kulmakerrointa ei ole lainkaan ja päättely katkeaa. Vektorit välttävät tämän ansan.", teksti="Laske molempien lävistäjien kulmakertoimet ja osoita, että tulo on $-1$."),
    vaara("Ristitulo on avaruuden työkalu, eikä se mittaa kohtisuoruutta vaan yhdensuuntaisuutta: ristitulo on nollavektori juuri silloin kun vektorit ovat samansuuntaiset.", teksti="Laske lävistäjävektoreiden ristitulo ja osoita, että se on nollavektori."),
    vaara("Yhtä pitkät lävistäjät eivät ole kohtisuorassa sen enempää kuin erimittaisetkaan. Pituus ja kulma ovat toisistaan riippumattomia.", teksti="Osoita, että lävistäjät ovat yhtä pitkät.")],
   saanto="vektori-kohtisuoruus"),
]
