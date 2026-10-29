# -*- coding: utf-8 -*-
"""Rakentaa matikka.json:in MAY1- ja MAA2-osuuden.

Kaavat on otettu mafytaulukot.fi:stä siinä muodossa kuin ne siellä ovat.
Sisältöjaottelu noudattaa LOPS 2019 -perusteita (eperusteet, peruste 6828810).
"""
import json, pathlib

S = lambda id, nimi, kaava=None, ehto=None, selitys=None: {
    k: v for k, v in
    (("tyyppi", "saanto"), ("id", id), ("nimi", nimi), ("kaava", kaava),
     ("ehto", ehto), ("selitys", selitys)) if v is not None}
K = lambda t: {"tyyppi": "kappale", "teksti": t}
E = lambda kaava, selitys=None: {k: v for k, v in
    (("tyyppi", "esimerkki"), ("kaava", kaava), ("selitys", selitys)) if v is not None}
H = lambda t: {"tyyppi": "huomio", "teksti": t}
V = lambda t: {"tyyppi": "valiotsikko", "teksti": t}
L = lambda *rivit: {"tyyppi": "lista", "rivit": list(rivit)}

may1 = {"otsikko": "MAY1 Luvut ja yhtälöt", "alaluvut": [
 {"otsikko": "1.1 Lukujoukot ja peruslaskutoimitukset", "sisalto": [
   K("Lukujoukot sisältyvät toisiinsa: jokainen luonnollinen luku on myös kokonaisluku, jokainen kokonaisluku rationaaliluku ja jokainen rationaaliluku reaaliluku."),
   S("lukujoukot", "Lukujoukot", r"\mathbb{N} \subset \mathbb{Z} \subset \mathbb{Q} \subset \mathbb{R}",
     selitys="$\\mathbb{N}$ luonnolliset, $\\mathbb{Z}$ kokonais-, $\\mathbb{Q}$ rationaali- ja $\\mathbb{R}$ reaaliluvut."),
   S("rationaaliluku", "Rationaaliluku", r"q = \frac{m}{n}", r"m \in \mathbb{Z},\ n \in \mathbb{Z},\ n \neq 0",
     "Jokainen rationaaliluku voidaan kirjoittaa kahden kokonaisluvun osamääränä."),
   H("Irrationaaliluku, kuten $\\sqrt{2}$ tai $\\pi$, ei ole minkään kahden kokonaisluvun osamäärä. Reaaliluvut ovat rationaali- ja irrationaalilukujen yhdiste."),
   S("laskujarjestys", "Laskujärjestys", r"(\ )\ \rightarrow\ a^n\ \rightarrow\ \cdot\ /\ \rightarrow\ +\ -",
     selitys="Sulut ensin, sitten potenssit, sitten kerto- ja jakolaskut, viimeisenä yhteen- ja vähennyslaskut."),
 ]},
 {"otsikko": "1.2 Vastaluku, käänteisluku ja itseisarvo", "sisalto": [
   S("vastaluku", "Vastaluku", r"a + (-a) = 0", selitys="Luvun ja sen vastaluvun summa on nolla."),
   S("kaanteisluku", "Käänteisluku", r"a \cdot \frac{1}{a} = 1", r"a \neq 0",
     "Luvun ja sen käänteisluvun tulo on yksi. Nollalla ei ole käänteislukua."),
   S("itseisarvo", "Itseisarvo",
     r"|a| = \begin{cases} a, & a \geq 0 \\ -a, & a < 0 \end{cases}",
     selitys="Luvun itseisarvo on sen etäisyys nollasta, joten se ei ole koskaan negatiivinen."),
   S("itseisarvo-etaisyys", "Lukujen etäisyys", r"|a - b|",
     selitys="Kahden luvun etäisyys toisistaan on niiden erotuksen itseisarvo."),
   E(r"|{-5}| = 5, \quad |3 - 8| = |{-5}| = 5"),
 ]},
 {"otsikko": "1.3 Potenssin laskusäännöt", "sisalto": [
   K("Potenssi $a^n$ tarkoittaa, että kantaluku $a$ kerrotaan itsellään $n$ kertaa. Laskusäännöt pätevät vain samalle kantaluvulle."),
   S("potenssi-maaritelma", "Potenssi", r"a^n = \underbrace{a \cdot a \cdot \ldots \cdot a}_{n \text{ kpl}}",
     r"a \in \mathbb{R},\ n \in \mathbb{Z}_+"),
   V("Laskusääntöjä"),
   S("potenssi-tulo", "Samankantaisten potenssien tulo", r"a^m a^n = a^{m+n}",
     selitys="Eksponentit lasketaan yhteen. Kantaluku ei muutu."),
   S("potenssi-osamaara", "Samankantaisten potenssien osamäärä", r"\frac{a^m}{a^n} = a^{m-n}", r"a \neq 0"),
   S("potenssi-tulon", "Tulon potenssi", r"(ab)^n = a^n b^n"),
   S("potenssi-osamaaran", "Osamäärän potenssi", r"\left( \frac{a}{b} \right)^n = \frac{a^n}{b^n}", r"b \neq 0"),
   S("potenssi-potenssi", "Potenssin potenssi", r"(a^m)^n = a^{mn}",
     selitys="Tässä eksponentit kerrotaan – tämä sekoittuu helposti tulon sääntöön."),
   S("potenssi-negatiivinen", "Negatiivinen eksponentti", r"a^{-n} = \frac{1}{a^n}",
     r"a \neq 0,\ n \in \mathbb{Z}_+"),
   S("potenssi-nolla", "Nolla eksponenttina", r"a^0 = 1", r"a \neq 0"),
   E(r"2^3 \cdot 2^4 = 2^{7} = 128", "Sama kantaluku 2, joten eksponentit yhteen."),
   H("Yleisin virhe on muuttaa kantalukua: $2^3 \\cdot 2^4 \\neq 4^7$. Kantaluku pysyy samana joka säännössä."),
 ]},
 {"otsikko": "1.4 Neliö- ja kuutiojuuri", "sisalto": [
   S("neliojuuri", "Neliöjuuri", r"\sqrt{a} = b \Leftrightarrow b^2 = a,\ b \geq 0", r"a \geq 0",
     "$\\sqrt{a}$ on se ei-negatiivinen luku, jonka neliö on $a$."),
   S("kuutiojuuri", "Kuutiojuuri", r"\sqrt[3]{a}",
     selitys="Luku, jonka kuutio on $a$. Kuutiojuuri on määritelty myös negatiivisille luvuille."),
   V("Juuren laskusääntöjä"),
   S("juuri-tulo", "Tulon juuri", r"\sqrt[n]{ab} = \sqrt[n]{a} \sqrt[n]{b}"),
   S("juuri-osamaara", "Osamäärän juuri", r"\sqrt[n]{\frac{a}{b}} = \frac{\sqrt[n]{a}}{\sqrt[n]{b}}", r"b \neq 0"),
   H("Parillinen juuri on määritelty vain ei-negatiiviselle luvulle, pariton kaikille reaaliluvuille. Tästä tulee suurin osa juurilausekkeiden määrittelyehdoista."),
 ]},
 {"otsikko": "1.5 Prosenttilaskenta", "sisalto": [
   S("prosentti", "Prosentti", r"p\ \% = \frac{p}{100}"),
   S("prosenttiosuus", "Prosenttiosuus", r"\frac{\text{osa}}{\text{kokonaisuus}} \cdot 100\ \%"),
   S("muutoskerroin", "Muutoskerroin", r"k = 1 + \frac{p}{100}",
     selitys="Kasvu $p$ prosenttia vastaa kertomista luvulla $k$. Vähennyksessä merkki on miinus."),
   H("Prosenttiyksikkö ja prosentti ovat eri asia: 20 %:sta 25 %:iin on nousu 5 prosenttiyksikköä mutta 25 prosenttia."),
 ]},
 {"otsikko": "1.6 Verrannollisuus", "sisalto": [
   S("suoraan-verrannollinen", "Suoraan verrannolliset", r"\frac{y}{x} = k \Leftrightarrow y = kx",
     selitys="Osamäärä on vakio: kun toinen kaksinkertaistuu, niin toinenkin."),
   S("kaanteen-verrannollinen", "Kääntäen verrannolliset", r"xy = k \Leftrightarrow y = \frac{k}{x}", r"x \neq 0",
     "Tulo on vakio: kun toinen kaksinkertaistuu, toinen puolittuu."),
 ]},
 {"otsikko": "1.7 Funktio ja kuvaaja", "sisalto": [
   K("Funktio liittää jokaiseen määrittelyjoukon alkioon täsmälleen yhden arvon. Kuvaaja on niiden pisteiden joukko, joissa $y = f(x)$."),
   S("nollakohta", "Funktion nollakohta", r"f(x) = 0",
     selitys="Kohta, jossa kuvaaja leikkaa $x$-akselin."),
   S("suora", "Suoran yhtälö", r"y = kx + b",
     selitys="$k$ on kulmakerroin ja $b$ kohta, jossa suora leikkaa $y$-akselin."),
 ]},
 {"otsikko": "1.8 Ensimmäisen asteen yhtälö ja yhtälöpari", "sisalto": [
   K("Yhtälö on väite, jonka mukaan kaksi lauseketta ovat arvoltaan yhtä suuret. Lukua, jolla yhtälö on tosi, kutsutaan yhtälön ratkaisuksi eli juureksi."),
   S("ensimmaisen-asteen-yhtalo", "Ensimmäisen asteen polynomiyhtälö", r"ax + b = 0", r"a \neq 0"),
   S("yhtalon-muokkaus", "Yhtälön muokkaaminen", r"a = b \Leftrightarrow a + c = b + c",
     selitys="Yhtälön molemmille puolille saa tehdä saman laskutoimituksen. Nollalla ei saa kertoa eikä jakaa."),
   H("Yhtälöparin voi ratkaista sijoitus- tai yhteenlaskumenetelmällä. Ratkaisu on se piste, jossa suorat leikkaavat."),
 ]},
 {"otsikko": "1.9 Potenssifunktio ja potenssiyhtälö", "sisalto": [
   S("potenssifunktio", "Potenssifunktio", r"f(x) = x^n", r"n \in \mathbb{Z}_+"),
   S("potenssiyhtalo-parillinen", "Potenssiyhtälö, parillinen aste", r"x^n = a \Leftrightarrow x = \pm \sqrt[n]{a}",
     r"a \geq 0,\ n \text{ parillinen}",
     "Kaksi ratkaisua, koska parillinen potenssi hävittää merkin."),
   S("potenssiyhtalo-pariton", "Potenssiyhtälö, pariton aste", r"x^n = a \Leftrightarrow x = \sqrt[n]{a}",
     r"n \text{ pariton}", "Yksi ratkaisu kaikilla $a$:n arvoilla."),
   H("Merkki $\\pm$ unohtuu helposti parillisen asteen yhtälöstä. $x^2 = 9$ ratkaisut ovat $x = 3$ ja $x = -3$."),
 ]},
]}

maa2 = {"otsikko": "MAA2 Funktiot ja yhtälöt 1", "alaluvut": [
 {"otsikko": "2.1 Polynomit ja polynomifunktio", "sisalto": [
   S("polynomi", "Polynomifunktio", r"P(x) = a_n x^n + a_{n-1} x^{n-1} + \ldots + a_1 x + a_0", r"a_n \neq 0",
     "Polynomin aste on korkeimman termin eksponentti $n$."),
   S("polynomiyhtalo", "Polynomiyhtälö", r"P(x) = 0", selitys="$P(x)$ on polynomi."),
   S("juurten-lukumaara", "Juurten lukumäärä",
     r"\text{ratkaisuja} \leq \text{polynomin aste}",
     selitys="Polynomiyhtälön $P(x)=0$ ratkaisujen lukumäärä on pienempi tai yhtä suuri kuin polynomin aste."),
 ]},
 {"otsikko": "2.2 Muistikaavat ja sulkeiden poistaminen", "sisalto": [
   S("yhteinen-tekija", "Yhteisen tekijän ottaminen", r"ab + ac = a(b + c)"),
   S("ryhmittely", "Ryhmittely",
     r"(a+b)(c+d) = a(c+d) + b(c+d) = ac + ad + bc + bd"),
   V("Muistikaavat"),
   S("summan-nelio", "Summan neliö", r"(a+b)^2 = a^2 + 2ab + b^2",
     selitys="Keskimmäinen termi $2ab$ unohtuu useammin kuin mikään muu."),
   S("erotuksen-nelio", "Erotuksen neliö", r"(a-b)^2 = a^2 - 2ab + b^2"),
   S("summan-ja-erotuksen-tulo", "Summan ja erotuksen tulo", r"(a+b)(a-b) = a^2 - b^2"),
   E(r"(x+3)^2 = x^2 + 2 \cdot x \cdot 3 + 3^2 = x^2 + 6x + 9"),
   H("Summalle $a^2 + b^2$ ei ole vastaavaa tekijöihinjakoa reaaliluvuilla."),
 ]},
 {"otsikko": "2.3 Polynomin tekijöihin jako", "sisalto": [
   K("Tekijöihin jaossa etsitään ensin yhteinen tekijä, sitten muistikaava, ja vasta viimeisenä nollakohdat."),
   S("tekijoihin-nollakohdat", "Jako nollakohtien avulla",
     r"a_n(x - x_1)(x - x_2) \ldots (x - x_n) = 0",
     selitys="$x_1, x_2, \\ldots$ ovat ne muuttujan arvot, joilla yhtälö on tosi."),
   S("tulon-nollasaanto", "Tulon nollasääntö", r"ab = 0 \Leftrightarrow a = 0 \text{ tai } b = 0",
     selitys="Toimii vain, kun yhtälön toisella puolella on nolla."),
   L("Yhteinen tekijä: $6x^2 + 9x = 3x(2x+3)$",
     "Muistikaava: $x^2 - 9 = (x+3)(x-3)$",
     "Nollakohdat: $x^2 - 5x + 6 = (x-2)(x-3)$"),
 ]},
 {"otsikko": "2.4 Toisen asteen yhtälö", "sisalto": [
   S("toisen-asteen-yhtalo", "Toisen asteen polynomiyhtälö", r"ax^2 + bx + c = 0", r"a \neq 0"),
   S("ratkaisukaava", "Ratkaisukaava", r"x = \frac{-b \pm \sqrt{b^2-4ac}}{2a}", r"a \neq 0"),
   S("diskriminantti", "Diskriminantti", r"D = b^2 - 4ac",
     selitys="Juurilausekkeen sisus. Sen merkki kertoo ratkaisujen lukumäärän."),
   L("Kaksi ratkaisua, jos $D > 0$",
     "Yksi ratkaisu, jos $D = 0$",
     "Ei ratkaisua, jos $D < 0$"),
   E(r"x^2 + 2x + 5 = 0,\quad D = 2^2 - 4 \cdot 1 \cdot 5 = -16 < 0",
     "Reaalijuuria ei ole, koska diskriminantti on negatiivinen."),
 ]},
 {"otsikko": "2.5 Polynomiepäyhtälö", "sisalto": [
   K("Polynomiepäyhtälö ratkaistaan etsimällä ensin nollakohdat ja päättelemällä sitten merkki kullakin välillä."),
   S("epayhtalon-merkki", "Epäyhtälön kääntyminen", r"a < b \Leftrightarrow -a > -b",
     selitys="Epäyhtälömerkki kääntyy, kun molemmat puolet kerrotaan tai jaetaan negatiivisella luvulla."),
   S("paraabelin-merkki", "Toisen asteen lausekkeen merkki", r"a > 0",
     selitys="Kun $a > 0$, lauseke on negatiivinen nollakohtien välissä ja positiivinen niiden ulkopuolella."),
 ]},
 {"otsikko": "2.6 Rationaalifunktiot ja -yhtälöt", "sisalto": [
   S("rationaalifunktio", "Rationaalifunktio", r"f(x) = \frac{P(x)}{Q(x)}", r"Q(x) \neq 0",
     "Kahden polynomin osamäärä. Nimittäjän nollakohdat eivät kuulu määrittelyjoukkoon."),
   S("rationaaliyhtalo", "Rationaaliyhtälön ratkaiseminen",
     r"\frac{P(x)}{Q(x)} = 0 \Leftrightarrow P(x) = 0,\ Q(x) \neq 0",
     selitys="Osamäärä on nolla vain, jos osoittaja on nolla eikä nimittäjä."),
   H("Nimittäjän nollakohta on tarkistettava aina lopuksi: ratkaisu, joka nollaa nimittäjän, ei kelpaa."),
 ]},
 {"otsikko": "2.7 Juurifunktiot ja -yhtälöt", "sisalto": [
   S("juurifunktio", "Juurifunktio", r"f(x) = \sqrt{g(x)}", r"g(x) \geq 0"),
   S("juuriyhtalo", "Juuriyhtälön ratkaiseminen",
     r"\sqrt{g(x)} = h(x) \Rightarrow g(x) = h(x)^2",
     selitys="Neliöinti ei ole yhtäpitävä muunnos, joten ratkaisut on tarkistettava alkuperäisessä yhtälössä."),
   H("Neliöinti voi tuottaa valeratkaisuja. Lisäksi $h(x) \\geq 0$, koska neliöjuuri ei ole koskaan negatiivinen."),
 ]},
]}

tehtavat = [
 # --- Määrittelyehdot ---
 {"id": "may1-ehto-juuri", "tyyppi": "maarittelyehto", "alaluku": "1.4 Neliö- ja kuutiojuuri",
  "kaava": r"\sqrt{x-2}", "saanto": "neliojuuri",
  "perustelu": "Parillisen juuren alla oleva lauseke ei saa olla negatiivinen: $x - 2 \\geq 0$.",
  "vaihtoehdot": [
    {"kaava": r"x \geq 2", "oikein": True},
    {"kaava": r"x > 2", "miksi": "Nolla kelpaa juuren alle, koska $\\sqrt{0} = 0$. Tämä ehto kuuluu logaritmille."},
    {"kaava": r"x \neq 2", "miksi": "Juuri ei ole nimittäjä – ongelma on negatiivinen sisus, ei nolla."},
    {"kaava": r"x \leq 2", "miksi": "Epäyhtälö on väärinpäin: $x-2 \\geq 0$ antaa $x \\geq 2$."}]},
 {"id": "maa2-ehto-rationaali", "tyyppi": "maarittelyehto", "alaluku": "2.6 Rationaalifunktiot ja -yhtälöt",
  "kaava": r"\frac{1}{x-3}", "saanto": "rationaalifunktio",
  "perustelu": "Nimittäjä ei saa olla nolla, joten $x - 3 \\neq 0$.",
  "vaihtoehdot": [
    {"kaava": r"x \neq 3", "oikein": True},
    {"kaava": r"x > 3", "miksi": "Negatiiviset ja nollaa pienemmät arvot kelpaavat. Vain nimittäjän nollakohta on kielletty."},
    {"kaava": r"x \geq 3", "miksi": "Tämä sulkisi pois liikaa ja päästäisi silti nollakohdan mukaan."},
    {"kaava": r"x \neq -3", "miksi": "Merkkivirhe: $x - 3 = 0$ ratkeaa arvoon $x = 3$."}]},
 {"id": "maa2-ehto-yhdistetty", "tyyppi": "maarittelyehto", "alaluku": "2.7 Juurifunktiot ja -yhtälöt",
  "kaava": r"\frac{\sqrt{x}}{x-4}", "saanto": "juurifunktio",
  "perustelu": "Juuri vaatii $x \\geq 0$ ja nimittäjä $x \\neq 4$. Molempien on oltava voimassa.",
  "vaihtoehdot": [
    {"kaava": r"x \geq 0 \text{ ja } x \neq 4", "oikein": True},
    {"kaava": r"x \geq 0", "miksi": "Juuren ehto on oikein, mutta nimittäjä nollautuu kohdassa $x = 4$."},
    {"kaava": r"x \neq 4", "miksi": "Nimittäjän ehto on oikein, mutta juuri ei ole määritelty negatiivisille arvoille."},
    {"kaava": r"x > 0 \text{ ja } x \neq 4", "miksi": "Nolla kelpaa juuren alle eikä nollaa nimittäjää, joten se on mukana."}]},
 {"id": "maa2-ehto-kaanteisluku", "tyyppi": "maarittelyehto", "alaluku": "1.2 Vastaluku, käänteisluku ja itseisarvo",
  "kaava": r"\frac{1}{x^2-9}", "saanto": "rationaalifunktio",
  "perustelu": "$x^2 - 9 = (x+3)(x-3)$, joten nimittäjä nollautuu kahdessa kohdassa.",
  "vaihtoehdot": [
    {"kaava": r"x \neq 3 \text{ ja } x \neq -3", "oikein": True},
    {"kaava": r"x \neq 3", "miksi": "Toinen nollakohta jäi huomaamatta: myös $x = -3$ nollaa nimittäjän."},
    {"kaava": r"x \neq 9", "miksi": "Nimittäjä on $x^2 - 9$, ei $x - 9$. Nollakohdat ratkaistaan yhtälöstä $x^2 = 9$."},
    {"kaava": r"x \geq 3", "miksi": "Rationaalilauseke rajoittaa vain nollakohdissa, ei välillä."}]},

 # --- Laskusäännöt ---
 {"id": "may1-saanto-tulo", "tyyppi": "laskusaanto", "alaluku": "1.3 Potenssin laskusäännöt",
  "kysymys": "Mikä sääntö sieventää tämän?", "kaava": r"a^5 a^2", "saanto": "potenssi-tulo",
  "perustelu": "Sama kantaluku ja kertolasku, joten eksponentit lasketaan yhteen.",
  "vaihtoehdot": [
    {"kaava": r"a^m a^n = a^{m+n}", "oikein": True},
    {"kaava": r"(a^m)^n = a^{mn}", "miksi": "Eksponentit kerrotaan vain potenssin potenssissa, ei tulossa."},
    {"kaava": r"\frac{a^m}{a^n} = a^{m-n}", "miksi": "Vähennyslasku kuuluu osamäärälle."},
    {"kaava": r"(ab)^n = a^n b^n", "miksi": "Tämä koskee eri kantalukujen tuloa, ei samankantaisia potensseja."}]},
 {"id": "may1-saanto-potenssi", "tyyppi": "laskusaanto", "alaluku": "1.3 Potenssin laskusäännöt",
  "kysymys": "Mikä sääntö sieventää tämän?", "kaava": r"(x^3)^4", "saanto": "potenssi-potenssi",
  "perustelu": "Potenssin potenssissa eksponentit kerrotaan: $(x^3)^4 = x^{12}$.",
  "vaihtoehdot": [
    {"kaava": r"(a^m)^n = a^{mn}", "oikein": True},
    {"kaava": r"a^m a^n = a^{m+n}", "miksi": "Yhteenlasku antaisi $x^7$. Sulkujen sisältö kerrotaan itsellään neljä kertaa, ei kerran lisää."},
    {"kaava": r"(ab)^n = a^n b^n", "miksi": "Suluissa ei ole tuloa vaan yksi potenssi."},
    {"kaava": r"a^{-n} = \frac{1}{a^n}", "miksi": "Eksponentit ovat positiivisia, joten käänteisluvulle ei ole tarvetta."}]},
 {"id": "maa2-saanto-neliot", "tyyppi": "laskusaanto", "alaluku": "2.2 Muistikaavat ja sulkeiden poistaminen",
  "kysymys": "Millä kaavalla tämä jaetaan tekijöihin?", "kaava": r"x^2 - 25",
  "saanto": "summan-ja-erotuksen-tulo",
  "perustelu": "Kahden neliön erotus: $x^2 - 5^2 = (x+5)(x-5)$.",
  "vaihtoehdot": [
    {"kaava": r"(a+b)(a-b) = a^2 - b^2", "oikein": True},
    {"kaava": r"(a-b)^2 = a^2 - 2ab + b^2", "miksi": "Lausekkeessa ei ole keskimmäistä termiä $-2ab$."},
    {"kaava": r"(a+b)^2 = a^2 + 2ab + b^2", "miksi": "Summan neliö tuottaa kolme termiä, ei kahden neliön erotusta."},
    {"teksti": "Yhteisen tekijän ottaminen", "miksi": "Termeillä $x^2$ ja $25$ ei ole yhteistä tekijää."}]},
 {"id": "maa2-saanto-rationaali", "tyyppi": "laskusaanto", "alaluku": "2.6 Rationaalifunktiot ja -yhtälöt",
  "kysymys": "Milloin tämä osamäärä on nolla?", "kaava": r"\frac{x-2}{x+1}", "saanto": "rationaaliyhtalo",
  "perustelu": "Osamäärä on nolla vain, kun osoittaja on nolla eikä nimittäjä.",
  "vaihtoehdot": [
    {"kaava": r"x - 2 = 0 \text{ ja } x + 1 \neq 0", "oikein": True},
    {"kaava": r"x + 1 = 0", "miksi": "Nimittäjän nollakohdassa lauseke ei ole edes määritelty."},
    {"kaava": r"x - 2 = 0 \text{ tai } x + 1 = 0", "miksi": "Nimittäjän nollakohta ei kelpaa ratkaisuksi missään tilanteessa."},
    {"kaava": r"x - 2 = x + 1", "miksi": "Tämä etsisi kohtaa, jossa osamäärä on yksi, ei nolla."}]},

 # --- Perustelut ---
 {"id": "maa2-perustelu-diskriminantti", "tyyppi": "perustelu", "alaluku": "2.4 Toisen asteen yhtälö",
  "kysymys": "Millä perustellaan, ettei yhtälöllä ole reaalijuuria?", "kaava": r"x^2 + 2x + 5 = 0",
  "saanto": "diskriminantti",
  "perustelu": "$D = 2^2 - 4 \\cdot 1 \\cdot 5 = -16 < 0$, joten juurilauseke ei ole määritelty reaaliluvuissa.",
  "vaihtoehdot": [
    {"teksti": "Diskriminantti on negatiivinen: $D = b^2 - 4ac < 0$.", "oikein": True},
    {"teksti": "Kerroin $a$ on positiivinen.", "miksi": "Kertoimen merkki kertoo aukeamissuunnan, ei juurten olemassaoloa."},
    {"teksti": "Kuvaaja ei leikkaa $y$-akselia.", "miksi": "Juuret ovat $x$-akselin leikkauskohtia, ja paraabeli leikkaa $y$-akselin aina."},
    {"teksti": "Vakiotermi on positiivinen.", "miksi": "Esimerkiksi $x^2 - 2x + 1 = 0$ on vakiotermiltään positiivinen ja sillä on juuri."}]},
 {"id": "maa2-perustelu-tulonnolla", "tyyppi": "perustelu", "alaluku": "2.3 Polynomin tekijöihin jako",
  "kysymys": "Millä perustellaan siirtymä $(x-2)(x-3)=0 \\Rightarrow x=2$ tai $x=3$?",
  "saanto": "tulon-nollasaanto",
  "perustelu": "Tulon nollasääntö: tulo on nolla täsmälleen silloin, kun jokin tekijöistä on nolla.",
  "vaihtoehdot": [
    {"teksti": "Tulon nollasääntö.", "oikein": True},
    {"teksti": "Ratkaisukaava.", "miksi": "Ratkaisukaavaa ei tarvita, kun yhtälö on jo tekijöissä."},
    {"teksti": "Summan neliön kaava.", "miksi": "Lauseke ei ole neliö vaan kahden eri tekijän tulo."},
    {"teksti": "Diskriminantin merkki.", "miksi": "Diskriminantti kertoo juurten lukumäärän, ei perustele tätä siirtymää."}]},
 {"id": "may1-perustelu-itseisarvo", "tyyppi": "perustelu",
  "alaluku": "1.2 Vastaluku, käänteisluku ja itseisarvo",
  "kysymys": "Millä perustellaan, että $|a| \\geq 0$ kaikilla reaaliluvuilla?",
  "saanto": "itseisarvo",
  "perustelu": "Itseisarvo on määritelty paloittain niin, että negatiivisesta luvusta otetaan vastaluku.",
  "vaihtoehdot": [
    {"teksti": "Itseisarvon määritelmä: negatiivisesta luvusta otetaan vastaluku.", "oikein": True},
    {"teksti": "Neliöjuuri ei ole koskaan negatiivinen.", "miksi": "Tämä pätee, mutta itseisarvoa ei ole määritelty juuren avulla tällä kurssilla."},
    {"teksti": "Luvun ja vastaluvun summa on nolla.", "miksi": "Tämä on vastaluvun määritelmä eikä kerro itseisarvon merkistä."},
    {"teksti": "Nollalla ei voi jakaa.", "miksi": "Ei liity itseisarvoon."}]},

 # --- Seuraava välivaihe ---
 {"id": "maa2-valivaihe-tekijat", "tyyppi": "valivaihe", "alaluku": "2.3 Polynomin tekijöihin jako",
  "kysymys": "Mikä on seuraava välivaihe?", "kaava": r"x^2 - 5x + 6 = 0", "saanto": "tulon-nollasaanto",
  "perustelu": "Tulon nollasääntöä varten toisella puolella on oltava nolla ja toisella tulo.",
  "vaihtoehdot": [
    {"kaava": r"(x-2)(x-3) = 0", "oikein": True},
    {"kaava": r"x(x-5) = -6", "miksi": "Tulon nollasääntöä ei voi käyttää, kun toisella puolella ei ole nollaa."},
    {"kaava": r"x^2 = 5x - 6", "miksi": "Sama yhtälö toisin kirjoitettuna – ratkaisu ei etene."},
    {"kaava": r"x = 5 \pm \sqrt{6}", "miksi": "Ratkaisukaavaa sovellettu väärin: diskriminanttia ei ole laskettu."}]},
 {"id": "maa2-valivaihe-nelio", "tyyppi": "valivaihe", "alaluku": "2.2 Muistikaavat ja sulkeiden poistaminen",
  "kysymys": "Mihin tämä sievenee?", "kaava": r"(x+3)^2", "saanto": "summan-nelio",
  "perustelu": "$(a+b)^2 = a^2 + 2ab + b^2$, jossa $a = x$ ja $b = 3$.",
  "vaihtoehdot": [
    {"kaava": r"x^2 + 6x + 9", "oikein": True},
    {"kaava": r"x^2 + 9", "miksi": "Keskimmäinen termi $2 \\cdot x \\cdot 3 = 6x$ jäi pois. Tämä on kokeiden yleisin yksittäinen virhe."},
    {"kaava": r"x^2 + 3x + 9", "miksi": "Keskimmäinen termi on $2ab$, ei $ab$."},
    {"kaava": r"x^2 - 6x + 9", "miksi": "Miinusmerkki kuuluu erotuksen neliölle $(x-3)^2$."}]},
 {"id": "maa2-valivaihe-juuri", "tyyppi": "valivaihe", "alaluku": "2.7 Juurifunktiot ja -yhtälöt",
  "kysymys": "Mikä on seuraava välivaihe?", "kaava": r"\sqrt{x+1} = 3", "saanto": "juuriyhtalo",
  "perustelu": "Molemmat puolet neliöidään, minkä jälkeen ratkaisu on tarkistettava.",
  "vaihtoehdot": [
    {"kaava": r"x + 1 = 9", "oikein": True},
    {"kaava": r"x + 1 = 3", "miksi": "Juurta ei saa poistaa ilman neliöintiä."},
    {"kaava": r"x = 9", "miksi": "Neliöinti koskee koko juuren sisusta $x+1$, ei pelkkää $x$:ää."},
    {"kaava": r"\sqrt{x} = 2", "miksi": "Juuren sisältä ei voi vähentää termiä erikseen."}]},
 {"id": "may1-valivaihe-potenssiyhtalo", "tyyppi": "valivaihe", "alaluku": "1.9 Potenssifunktio ja potenssiyhtälö",
  "kysymys": "Mitkä ovat ratkaisut?", "kaava": r"x^2 = 16", "saanto": "potenssiyhtalo-parillinen",
  "perustelu": "Parillisen asteen potenssiyhtälöllä on kaksi ratkaisua, koska $(-4)^2 = 16$ myös.",
  "vaihtoehdot": [
    {"kaava": r"x = 4 \text{ tai } x = -4", "oikein": True},
    {"kaava": r"x = 4", "miksi": "Negatiivinen juuri unohtui: parillinen potenssi hävittää merkin."},
    {"kaava": r"x = 8", "miksi": "Tämä olisi jakolasku kahdella, ei neliöjuuri."},
    {"kaava": r"x = \pm 256", "miksi": "Lauseke korotettiin toiseen sen sijaan että siitä otettiin juuri."}]},
 {"id": "may1-valivaihe-rationaali", "tyyppi": "valivaihe", "alaluku": "2.6 Rationaalifunktiot ja -yhtälöt",
  "kysymys": "Mikä on seuraava välivaihe?", "kaava": r"\frac{2}{x} + \frac{1}{3} = 1",
  "perustelu": "Lavennetaan samannimisiksi tai kerrotaan koko yhtälö nimittäjien tulolla $3x$.",
  "vaihtoehdot": [
    {"kaava": r"6 + x = 3x", "oikein": True},
    {"kaava": r"2 + 1 = x + 3", "miksi": "Murtolukuja ei voi laskea yhteen laskemalla osoittajat ja nimittäjät erikseen."},
    {"kaava": r"\frac{3}{x} = 1", "miksi": "Eri nimittäjillä olevia murtolukuja ei voi yhdistää näin."},
    {"kaava": r"2x + \frac{x}{3} = x", "miksi": "Kertominen tehtiin vain osalle termeistä."}]},

 # --- Yhtälö ja kuvaaja ---
 {"id": "maa2-kuvaaja-paraabeli", "tyyppi": "kuvaaja", "alaluku": "2.4 Toisen asteen yhtälö",
  "kysymys": "Mikä kuvaaja vastaa yhtälöä?", "kaava": r"y = x^2 - 2",
  "perustelu": "Paraabeli aukeaa ylöspäin ja huippu on kohdassa $(0, -2)$.",
  "ikkuna": {"x0": -4, "x1": 4, "y0": -4, "y1": 6},
  "vaihtoehdot": [
    {"lauseke": "x^2-2", "oikein": True},
    {"lauseke": "x^2+2", "miksi": "Vakiotermi siirtää huippua pystysuunnassa: $+2$ nostaa, $-2$ laskee."},
    {"lauseke": "2-x^2", "miksi": "Miinusmerkki $x^2$:n edessä kääntäisi paraabelin aukeamaan alaspäin."},
    {"lauseke": "(x-2)^2", "miksi": "Tämä siirtäisi huippua vaakasuunnassa, ei pystysuunnassa."}]},
 {"id": "maa2-kuvaaja-hyperbeli", "tyyppi": "kuvaaja", "alaluku": "2.6 Rationaalifunktiot ja -yhtälöt",
  "kysymys": "Mikä kuvaaja vastaa yhtälöä?", "kaava": r"y = \frac{1}{x}",
  "perustelu": "Hyperbeli, joka ei ole määritelty kohdassa $x = 0$.",
  "ikkuna": {"x0": -5, "x1": 5, "y0": -5, "y1": 5},
  "vaihtoehdot": [
    {"lauseke": "1/x", "oikein": True},
    {"lauseke": "-1/x", "miksi": "Miinusmerkki peilaa käyrän toisiin neljänneksiin."},
    {"lauseke": "1/(x^2)", "miksi": "Neliö nimittäjässä tekee arvoista aina positiivisia."},
    {"lauseke": "x", "miksi": "Suora on määritelty kaikkialla, hyperbelillä on katkos nollassa."}]},
 {"id": "may1-kuvaaja-suora", "tyyppi": "kuvaaja", "alaluku": "1.7 Funktio ja kuvaaja",
  "kysymys": "Mikä kuvaaja vastaa yhtälöä?", "kaava": r"y = 2x - 1", "saanto": "suora",
  "perustelu": "Kulmakerroin 2 on positiivinen ja suora leikkaa $y$-akselin kohdassa $-1$.",
  "ikkuna": {"x0": -4, "x1": 4, "y0": -5, "y1": 5},
  "vaihtoehdot": [
    {"lauseke": "2x-1", "oikein": True},
    {"lauseke": "-2x-1", "miksi": "Kulmakertoimen merkki määrää, nouseeko vai laskeeko suora."},
    {"lauseke": "2x+1", "miksi": "Vakiotermi kertoo $y$-akselin leikkauskohdan."},
    {"lauseke": "0.5x-1", "miksi": "Kulmakerroin on loivempi kuin yhtälössä."}]},
 {"id": "may1-kuvaaja-juuri", "tyyppi": "kuvaaja", "alaluku": "1.4 Neliö- ja kuutiojuuri",
  "kysymys": "Mikä kuvaaja vastaa yhtälöä?", "kaava": r"y = \sqrt{x}", "saanto": "neliojuuri",
  "perustelu": "Juurifunktio on määritelty vain, kun $x \\geq 0$, joten kuvaaja alkaa origosta.",
  "ikkuna": {"x0": -4, "x1": 6, "y0": -3, "y1": 4},
  "vaihtoehdot": [
    {"lauseke": "sqrt(x)", "oikein": True},
    {"lauseke": "x^2", "miksi": "Paraabeli on juurifunktion käänteisfunktio, ei sama käyrä."},
    {"lauseke": "abs(x)", "miksi": "Itseisarvo on määritelty myös negatiivisilla arvoilla."},
    {"lauseke": "x/2", "miksi": "Suora kasvaa tasaisesti, juurifunktion kasvu hidastuu."}]},
]

data = {
  "nimi": "Pitkä matematiikka",
  "lahteet": [
    "Sisältöjaottelu: Lukion opetussuunnitelman perusteet 2019 (OPH-2263-2019), eperusteet.opintopolku.fi",
    "Kaavojen muoto: mafytaulukot.fi",
  ],
  "luvut": [may1, maa2],
  "tehtavat": tehtavat,
}
pathlib.Path('matikka.json').write_text(
    json.dumps(data, ensure_ascii=False, indent=1), encoding='utf-8')

otsikot = {a["otsikko"] for l in data["luvut"] for a in l["alaluvut"]}
saannot = {k["id"] for l in data["luvut"] for a in l["alaluvut"]
           for k in a["sisalto"] if k["tyyppi"] == "saanto"}
for t in tehtavat:
    assert sum(1 for v in t["vaihtoehdot"] if v.get("oikein")) == 1, t["id"]
    assert t["alaluku"] in otsikot, (t["id"], t["alaluku"])
    assert t.get("saanto") in saannot or "saanto" not in t, (t["id"], t.get("saanto"))
    for v in t["vaihtoehdot"]:
        assert v.get("oikein") or v.get("miksi"), (t["id"], v)
print(f"luvut {len(data['luvut'])}, alaluvut {len(otsikot)}, säännöt {len(saannot)}, tehtävät {len(tehtavat)}")
import collections
print(collections.Counter(t["tyyppi"] for t in tehtavat))
