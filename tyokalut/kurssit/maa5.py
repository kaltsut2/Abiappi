# -*- coding: utf-8 -*-
"""MAA5 Funktiot ja yhtälöt 2 (2 op)."""
from .apu import S, K, V, H, L, E, T, K2, M, h, oikea, vaara

LUKU = {"otsikko": "MAA5 Funktiot ja yhtälöt 2", "alaluvut": [
 {"otsikko": "5.1 Suunnattu kulma ja radiaani", "sisalto": [
   K("Suunnattu kulma voi olla mikä tahansa reaaliluku: positiivinen kierros on vastapäivään, negatiivinen myötäpäivään."),
   S("radiaani", "Radiaani", r"x = \frac{b}{r}",
     selitys="Kulma radiaaneina on kulmaa vastaavan kaaren pituuden ja ympyrän säteen suhde.",
     viittaa=["sektorin-kaari"]),
   S("radiaani-muunnos", "Asteet ja radiaanit", r"180^{\circ} = \pi"),
   L("$360^{\\circ} = 2\\pi$", "$180^{\\circ} = \\pi$", "$90^{\\circ} = \\frac{\\pi}{2}$",
     "$60^{\\circ} = \\frac{\\pi}{3}$", "$45^{\\circ} = \\frac{\\pi}{4}$", "$30^{\\circ} = \\frac{\\pi}{6}$"),
 ]},
 {"otsikko": "5.2 Yksikköympyrä", "sisalto": [
   S("yksikkoympyra", "Yksikköympyrä", r"x = \cos \alpha, \quad y = \sin \alpha",
     selitys="Kehäpisteen koordinaatit ovat suoraan kosini ja sini."),
   S("tan-yksikkoympyra", "Tangentti", r"\tan \alpha = \frac{\sin \alpha}{\cos \alpha}",
     r"\cos \alpha \neq 0"),
   S("trig-perusyhtalo", "Trigonometrian peruskaava", r"\sin^2 x + \cos^2 x = 1",
     selitys="Seuraa suoraan Pythagoraan lauseesta yksikköympyrässä.",
     viittaa=["pythagoras", "yksikkoympyra"]),
   H("Merkkikaavio kannattaa osata: sini on positiivinen ylemmissä neljänneksissä, kosini oikeanpuoleisissa."),
 ]},
 {"otsikko": "5.3 Sini- ja kosinifunktio", "sisalto": [
   S("sin-ominaisuudet", "Sinifunktio", r"f(x) = \sin x",
     selitys="Määrittelyjoukko $\\mathbb{R}$, arvojoukko $[-1, 1]$, jakso $2\\pi$, pariton.",
     viittaa=["d-sin", "int-sin"]),
   S("cos-ominaisuudet", "Kosinifunktio", r"f(x) = \cos x",
     selitys="Määrittelyjoukko $\\mathbb{R}$, arvojoukko $[-1, 1]$, jakso $2\\pi$, parillinen.",
     viittaa=["d-cos", "int-cos"]),
   S("tan-ominaisuudet", "Tangenttifunktio", r"f(x) = \tan x",
     r"x \neq \frac{\pi}{2} + n\pi,\ n \in \mathbb{Z}",
     "Arvojoukko $\\mathbb{R}$, jakso $\\pi$, pariton."),
   V("Palautuskaavoja"),
   S("palautus-sin", "Sinin parittomuus", r"\sin(-x) = -\sin x"),
   S("palautus-cos", "Kosinin parillisuus", r"\cos(-x) = \cos x"),
   S("palautus-taydennys", "Täydennyskulma",
     r"\sin x = \cos \left( \frac{\pi}{2} - x \right) = \sin(\pi - x)"),
   H("Jaksollisuus tarkoittaa, että ratkaisuja on äärettömän monta. Siksi vastauksessa on aina $n \\in \\mathbb{Z}$."),
 ]},
 {"otsikko": "5.4 Trigonometriset yhtälöt", "sisalto": [
   S("sin-yhtalo", "Siniyhtälö",
     r"\sin x = \sin y \Leftrightarrow x = y + n \cdot 2\pi \text{ tai } x = \pi - y + n \cdot 2\pi",
     r"n \in \mathbb{Z}", "Kaksi ratkaisuperhettä, koska sini saa saman arvon kahdessa neljänneksessä."),
   S("cos-yhtalo", "Kosiniyhtälö", r"\cos x = \cos y \Leftrightarrow x = \pm y + n \cdot 2\pi",
     r"n \in \mathbb{Z}", "Plus-miinus kattaa molemmat ratkaisut."),
   S("tan-yhtalo", "Tangenttiyhtälö", r"\tan x = \tan y \Leftrightarrow x = y + n\pi", r"n \in \mathbb{Z}",
     "Vain yksi ratkaisuperhe, koska jakso on $\\pi$."),
   S("kaksinkertainen", "Kaksinkertainen kulma",
     r"\sin 2x = 2 \sin x \cos x, \quad \cos 2x = \cos^2 x - \sin^2 x = 2\cos^2 x - 1 = 1 - 2\sin^2 x"),
   H("Siniyhtälössä unohtuu usein toinen ratkaisuperhe $\\pi - y$. Kosiniyhtälössä puolestaan plus-miinus."),
 ]},
 {"otsikko": "5.5 Murtopotenssi", "sisalto": [
   S("murtopotenssi", "Murtopotenssi",
     r"a^{\frac{m}{n}} = \sqrt[n]{a^m} = \left( \sqrt[n]{a} \right)^m",
     r"a > 0,\ m \in \mathbb{Z},\ n \in \mathbb{Z}_+",
     "Juuri ja potenssi ovat sama asia eri merkinnällä.",
     viittaa=["potenssi-tulo", "d-juuri"]),
   E(r"8^{\frac{2}{3}} = \left( \sqrt[3]{8} \right)^2 = 2^2 = 4",
     "Juuri kannattaa ottaa ensin, jolloin luvut pysyvät pieninä."),
 ]},
 {"otsikko": "5.6 Eksponenttifunktio ja -yhtälö", "sisalto": [
   S("eksponenttifunktio", "Eksponenttifunktio", r"f(x) = a^x", r"a > 0,\ a \neq 1",
     "Arvojoukko on positiiviset reaaliluvut: $a^x > 0$ aina.",
     viittaa=["d-exp", "koron-korko"]),
   S("eksponenttiyhtalo", "Eksponenttiyhtälö", r"a^x = a^y \Leftrightarrow x = y", r"a > 0,\ a \neq 1",
     "Kun kantaluvut saadaan samoiksi, eksponentit voi asettaa yhtä suuriksi."),
   S("eksponenttiyhtalo-log", "Ratkaisu logaritmilla", r"a^x = b \Leftrightarrow x = \log_a b", r"b > 0"),
   H("Yhtälöllä $a^x = 0$ ei ole ratkaisua, koska eksponenttifunktio ei saa koskaan arvoa nolla."),
 ]},
 {"otsikko": "5.7 Logaritmi ja logaritmin laskusäännöt", "sisalto": [
   S("logaritmi", "Logaritmin määritelmä", r"\log_a x = y \Leftrightarrow a^y = x",
     r"a > 0,\ a \neq 1,\ x > 0",
     "Logaritmi vastaa kysymykseen: mihin potenssiin kantaluku korotetaan.",
     viittaa=["eksponenttifunktio", "d-ln", "int-kaanteisluku"]),
   S("lg", "10-kantainen logaritmi", r"\log_{10} x = \lg x"),
   S("ln", "Luonnollinen logaritmi", r"\log_e x = \ln x"),
   V("Laskukaavoja"),
   S("log-tulo", "Tulon logaritmi", r"\log_a(xy) = \log_a x + \log_a y", r"x > 0,\ y > 0"),
   S("log-osamaara", "Osamäärän logaritmi",
     r"\log_a \left( \frac{x}{y} \right) = \log_a x - \log_a y", r"x > 0,\ y > 0"),
   S("log-potenssi", "Potenssin logaritmi", r"\log_a x^y = y \log_a x", r"x > 0",
     viittaa=["potenssi-potenssi"]),
   S("log-kannanvaihto", "Kantaluvun vaihto", r"\log_a x = \frac{\log_b x}{\log_b a}",
     r"x > 0,\ b > 0,\ b \neq 1"),
   S("log-ykkonen", "Luvun 1 logaritmi", r"\log_a 1 = 0"),
   S("log-kantaluku", "Kantaluvun logaritmi", r"\log_a a = 1"),
   H("Logaritmi on määritelty vain positiiviselle luvulle. Tästä tulee logaritmiyhtälöiden määrittelyehto ja valeratkaisut."),
 ]},
 {"otsikko": "5.8 Logaritmifunktio ja -yhtälö", "sisalto": [
   S("logaritmifunktio", "Logaritmifunktio", r"f(x) = \log_a x", r"x > 0",
     "Eksponenttifunktion käänteisfunktio."),
   S("logaritmiyhtalo", "Logaritmiyhtälö",
     r"\log_a f(x) = \log_a g(x) \Leftrightarrow f(x) = g(x)", r"f(x) > 0,\ g(x) > 0"),
   H("Ratkaisut on aina tarkistettava määrittelyehtoa vasten: logaritmin sisus ei saa olla nolla eikä negatiivinen."),
 ]},
]}


# ---------------------------------------------------------------------------
# Tehtävät. Jokaisessa alaluvussa useita, ja perustelu kertoo miksi vastaus on
# oikea – ei vain mikä se on. Ks. maa3.py, jossa tapa on kuvattu.
# ---------------------------------------------------------------------------

TEHTAVAT = [
 # --- 5.1 Suunnattu kulma ja radiaani -----------------------------------
 T("maa5-saanto-radiaani", "laskusaanto", "5.1 Suunnattu kulma ja radiaani",
   "Radiaani on kaaren pituuden ja säteen suhde, $x = \\frac{b}{r}$. Koska "
   "kumpikin on pituus, osamäärä on puhdas luku ilman yksikköä – siksi "
   "radiaaneja ei tarvitse merkitä mitenkään. Yhden radiaanin kulmassa kaari "
   "on tasan säteen mittainen. Koko kehän pituus on $2\\pi r$, joten täysi "
   "kierros on $\\frac{2\\pi r}{r} = 2\\pi$ radiaania.",
   [oikea(kaava=r"x = \frac{b}{r}"),
    vaara("Osamäärä on ylösalaisin. Tällöin suuri säde antaisi suuren kulman, vaikka kulma ei riipu ympyrän koosta lainkaan.", kaava=r"x = \frac{r}{b}"),
    vaara("Tämä on kaaren pituuden kaava asteista. Radiaanin määritelmässä ei esiinny astelukuja.", kaava=r"x = \frac{\alpha}{360^{\circ}} \cdot 2\pi r"),
    vaara("Tulo kasvaisi ympyrän koon mukana. Kulma on sama riippumatta siitä, kuinka suurta ympyrää katsotaan.", kaava=r"x = br")],
   kysymys="Miten kulma radiaaneina määritellään?",
   saanto="radiaani"),

 T("maa5-valivaihe-asteet-radiaaneiksi", "valivaihe", "5.1 Suunnattu kulma ja radiaani",
   "Muunnos perustuu yhtälöön $180^{\\circ} = \\pi$. Asteista radiaaneihin "
   "kerrotaan siis $\\frac{\\pi}{180^{\\circ}}$: $135^{\\circ} \\cdot "
   "\\frac{\\pi}{180^{\\circ}} = \\frac{135\\pi}{180} = \\frac{3\\pi}{4}$. "
   "Suunnan muistaa tarkistamalla suuruusluokan – radiaaniluvun pitää olla "
   "selvästi astelukua pienempi, koska täysi kierros on $2\\pi \\approx 6{,}28$ "
   "eikä $360$.",
   [oikea(kaava=r"135^{\circ} \cdot \frac{\pi}{180^{\circ}} = \frac{3\pi}{4}"),
    vaara("Kerroin on ylösalaisin. Tämä muuntaa radiaaneista asteiksi, jolloin tulos olisi valtava eikä vastaisi mitään kulmaa.", kaava=r"135 \cdot \frac{180}{\pi}"),
    vaara("Jakaja on $180$, ei $360$. Yhtälö on $180^{\\circ} = \\pi$, ei $360^{\\circ} = \\pi$.", kaava=r"135 \cdot \frac{\pi}{360} = \frac{3\pi}{8}"),
    vaara("Astelukua ei voi käyttää sellaisenaan radiaanina. Luku $135$ radiaania olisi yli 21 täyttä kierrosta.", kaava=r"135")],
   kysymys="Montako radiaania on $135^{\\circ}$?",
   saanto="radiaani-muunnos"),

 T("maa5-valivaihe-radiaanit-asteiksi", "valivaihe", "5.1 Suunnattu kulma ja radiaani",
   "Radiaaneista asteisiin kerrotaan $\\frac{180^{\\circ}}{\\pi}$, jolloin "
   "$\\frac{5\\pi}{6} \\cdot \\frac{180^{\\circ}}{\\pi} = \\frac{5 \\cdot "
   "180^{\\circ}}{6} = 150^{\\circ}$. Pii supistuu pois, mikä on hyvä "
   "tarkistus: jos vastaukseen jää $\\pi$, kerroin oli väärinpäin. Tuloksen "
   "järkevyyden näkee myös siitä, että $\\frac{5\\pi}{6}$ on hieman alle "
   "$\\pi$ eli hieman alle $180^{\\circ}$.",
   [oikea(kaava=r"\frac{5\pi}{6} \cdot \frac{180^{\circ}}{\pi} = 150^{\circ}"),
    vaara("Kerroin on ylösalaisin, jolloin pii ei supistu vaan jää vastaukseen neliöityneenä. Astelukuun ei kuulu piitä.", kaava=r"\frac{5\pi}{6} \cdot \frac{\pi}{180^{\circ}}"),
    vaara("Kertoja on $180^{\\circ}$, ei $360^{\\circ}$. Tämä antaisi $300^{\\circ}$, mikä on enemmän kuin puoli kierrosta – ristiriidassa sen kanssa että kulma on alle $\\pi$.", kaava=r"\frac{5\pi}{6} \cdot \frac{360^{\circ}}{\pi} = 300^{\circ}"),
    vaara("Piin tilalle ei sijoiteta lukuarvoa vaan se supistuu pois. Likiarvon käyttö tuottaisi tarpeetonta pyöristysvirhettä.", kaava=r"\frac{5 \cdot 3{,}14}{6} \approx 2{,}6^{\circ}")],
   kysymys="Montako astetta on $\\frac{5\\pi}{6}$ radiaania?",
   saanto="radiaani-muunnos"),

 T("maa5-perustelu-radiaani-yksikoton", "perustelu", "5.1 Suunnattu kulma ja radiaani",
   "Radiaani määritellään kahden pituuden suhteena: kaaren pituus jaettuna "
   "säteellä. Kun metrit jaetaan metreillä, ne supistuvat pois ja jäljelle "
   "jää puhdas luku. Tästä seuraa kaksi asiaa: radiaanille ei tarvita omaa "
   "merkkiä, ja kulma on sama riippumatta ympyrän koosta – kaksinkertainen "
   "säde tuottaa kaksinkertaisen kaaren, ja suhde pysyy samana.",
   [oikea(teksti="Radiaani on kahden pituuden suhde, jolloin yksiköt supistuvat pois."),
    vaara("Radiaani on hyvin määritelty suure, ei sopimuksenvarainen. Asteet sen sijaan ovat sopimus: ympyrä jaettiin aikoinaan 360 osaan.", teksti="Radiaani on sopimuksenvarainen eikä siksi tarvitse yksikköä."),
    vaara("Pienuus ei tee yksiköstä tarpeetonta. Millimetri on pieni mutta tarvitsee silti yksikön.", teksti="Radiaani on niin pieni yksikkö, ettei sitä merkitä."),
    vaara("Radiaani ei ole likiarvo asteelle vaan oma täsmällinen tapansa ilmaista kulma. Muunnos niiden välillä on tarkka.", teksti="Radiaani on asteen likiarvo.")],
   kysymys="Miksi radiaanille ei merkitä yksikköä?",
   saanto="radiaani"),

 T("maa5-ehto-suunnattu-kulma", "maarittelyehto", "5.1 Suunnattu kulma ja radiaani",
   "Suunnattu kulma voi olla mikä tahansa reaaliluku. Positiivinen tarkoittaa "
   "kiertoa vastapäivään ja negatiivinen myötäpäivään, eikä kierrosten "
   "määrälle ole ylärajaa: $5\\pi$ on kaksi ja puoli kierrosta vastapäivään. "
   "Tämä on olennaista trigonometrisissa yhtälöissä, joissa ratkaisuja on "
   "äärettömän monta – juuri siksi vastaukseen kuuluu $n \\in \\mathbb{Z}$.",
   [oikea(kaava=r"x \in \mathbb{R}"),
    vaara("Tämä rajaisi yhteen kierrokseen eikä sallisi negatiivisia kulmia. Suunnatun kulman koko idea on, että kiertää voi kumpaan suuntaan tahansa ja monta kierrosta.", kaava=r"0 \leq x < 2\pi"),
    vaara("Negatiivinen kulma on sallittu: se tarkoittaa kiertoa myötäpäivään. Esimerkiksi $-\\frac{\\pi}{2}$ on sama suunta kuin $\\frac{3\\pi}{2}$.", kaava=r"x \geq 0"),
    vaara("Kulman ei tarvitse olla kokonaisluku radiaaneina. Useimmat kulmat ovat murtolukuja piistä, kuten $\\frac{\\pi}{4}$.", kaava=r"x \in \mathbb{Z}")],
   kysymys="Mitä arvoja suunnattu kulma voi saada?",
   saanto="radiaani"),

 # --- 5.2 Yksikköympyrä --------------------------------------------------
 T("maa5-saanto-yksikkoympyra", "laskusaanto", "5.2 Yksikköympyrä",
   "Yksikköympyrässä säde on yksi, ja kehäpisteen koordinaatit ovat suoraan "
   "$(\\cos\\alpha, \\sin\\alpha)$. Tämä on itse asiassa sinin ja kosinin "
   "yleinen määritelmä: suorakulmaisessa kolmiossa ne määriteltäisiin vain "
   "teräville kulmille, mutta yksikköympyrä laajentaa ne kaikille kulmille. "
   "Muistisääntö: kosini on vaakasuunta eli $x$, sini pystysuunta eli $y$ – "
   "aakkosjärjestys auttaa.",
   [oikea(kaava=r"x = \cos \alpha, \quad y = \sin \alpha"),
    vaara("Koordinaatit ovat toisin päin. Kulmalla $0$ piste on kohdassa $(1,0)$, ja koska $\\cos 0 = 1$, kosinin on oltava $x$-koordinaatti.", kaava=r"x = \sin \alpha, \quad y = \cos \alpha"),
    vaara("Tangentti ei ole kehäpisteen koordinaatti vaan niiden osamäärä. Se voi kasvaa rajatta, kun koordinaatit pysyvät välillä $[-1,1]$.", kaava=r"x = \tan \alpha, \quad y = \cot \alpha"),
    vaara("Säde on yksikköympyrässä tasan yksi, joten sitä ei kirjoiteta näkyviin. Tämä kaava pätisi yleiselle ympyrälle.", kaava=r"x = r\cos \alpha, \quad y = r\sin \alpha")],
   kysymys="Mitkä ovat yksikköympyrän kehäpisteen koordinaatit kulmalla $\\alpha$?",
   saanto="yksikkoympyra"),

 T("maa5-perustelu-peruskaava", "perustelu", "5.2 Yksikköympyrä",
   "Yksikköympyrän kehäpiste on $(\\cos x, \\sin x)$, ja sen etäisyys "
   "origosta on säde eli $1$. Etäisyyskaava antaa $\\sqrt{\\cos^2 x + "
   "\\sin^2 x} = 1$, ja neliöimällä saadaan $\\sin^2 x + \\cos^2 x = 1$. "
   "Peruskaava on siis Pythagoraan lause yksikköympyrässä, ei erillinen "
   "muistettava sääntö. Tämän ymmärtäminen auttaa myös palauttamaan kaavan "
   "mieleen kokeessa, jos se unohtuu.",
   [oikea(teksti="Pythagoraan lause: kehäpisteen etäisyys origosta on säde eli 1."),
    vaara("Kolmion kulmasumma koskee kulmia, eikä siitä seuraa mitään sinin ja kosinin neliöiden summasta.", teksti="Kolmion kulmien summa on $180^{\\circ}$."),
    vaara("Kaksinkertaisen kulman kaavat johdetaan peruskaavasta, eivät toisin päin. Peruskaava on perustavampi tulos.", teksti="Kaksinkertaisen kulman kaava $\\cos 2x = \\cos^2 x - \\sin^2 x$."),
    vaara("Tangentin määritelmä on sinin ja kosinin osamäärä. Siitä ei seuraa niiden neliöiden summaa.", teksti="Tangentin määritelmä $\\tan x = \\frac{\\sin x}{\\cos x}$.")],
   kysymys="Millä perustellaan kaava $\\sin^2 x + \\cos^2 x = 1$?",
   saanto="trig-perusyhtalo"),

 T("maa5-valivaihe-peruskaava", "valivaihe", "5.2 Yksikköympyrä",
   "Peruskaavasta $\\sin^2 x + \\cos^2 x = 1$ saadaan $\\cos^2 x = 1 - "
   "\\left(\\frac{3}{5}\\right)^2 = 1 - \\frac{9}{25} = \\frac{16}{25}$, "
   "joten $\\cos x = \\pm\\frac{4}{5}$. Neliöjuuri tuottaa kaksi merkkiä, ja "
   "oikean valinta vaatii tiedon neljänneksestä: ensimmäisessä kosini on "
   "positiivinen, toisessa negatiivinen. Ilman lisätietoa molemmat ovat "
   "mahdollisia, ja merkin unohtaminen on tavallinen virhe.",
   [oikea(kaava=r"\cos x = \pm\sqrt{1 - \tfrac{9}{25}} = \pm\tfrac{4}{5}"),
    vaara("Vain positiivinen juuri on huomioitu. Kosini on negatiivinen vasemmanpuoleisissa neljänneksissä, joten toinenkin vaihtoehto on mahdollinen.", kaava=r"\cos x = \tfrac{4}{5}"),
    vaara("Peruskaavassa esiintyvät neliöt, ei luvut sellaisenaan. Suora vähennys antaisi $\\frac{2}{5}$, mikä ei toteuta peruskaavaa.", kaava=r"\cos x = 1 - \tfrac{3}{5} = \tfrac{2}{5}"),
    vaara("Neliöjuuri on jäänyt ottamatta: $\\frac{16}{25}$ on kosinin neliö, ei kosini.", kaava=r"\cos x = \tfrac{16}{25}")],
   kysymys="Tiedetään, että $\\sin x = \\frac{3}{5}$. Mikä on $\\cos x$?",
   saanto="trig-perusyhtalo"),

 T("maa5-valivaihe-merkkikaavio", "valivaihe", "5.2 Yksikköympyrä",
   "Kulma $\\frac{3\\pi}{4}$ on $135^{\\circ}$ eli toisessa neljänneksessä, "
   "jossa kehäpiste on vasemmalla ylhäällä. Koordinaateista $x$ on "
   "negatiivinen ja $y$ positiivinen, joten kosini on negatiivinen ja sini "
   "positiivinen. Merkkikaavion muistaa suoraan koordinaateista: sini on "
   "positiivinen ylemmissä neljänneksissä ja kosini oikeanpuoleisissa.",
   [oikea(teksti="$\\sin$ on positiivinen ja $\\cos$ negatiivinen."),
    vaara("Tämä pätee ensimmäisessä neljänneksessä eli kulmilla alle $\\frac{\\pi}{2}$. Kulma $\\frac{3\\pi}{4}$ on jo ohittanut pystyakselin.", teksti="Molemmat ovat positiivisia."),
    vaara("Merkit ovat toisin päin. Toisessa neljänneksessä piste on ylhäällä, joten $y$-koordinaatti eli sini on positiivinen.", teksti="$\\sin$ on negatiivinen ja $\\cos$ positiivinen."),
    vaara("Molemmat ovat negatiivisia kolmannessa neljänneksessä, eli välillä $\\pi$ ja $\\frac{3\\pi}{2}$. Kulma $\\frac{3\\pi}{4}$ on sitä ennen.", teksti="Molemmat ovat negatiivisia.")],
   kysymys="Mitkä ovat sinin ja kosinin merkit kulmalla $\\frac{3\\pi}{4}$?",
   saanto="yksikkoympyra"),

 T("maa5-ehto-tan-yksikkoympyra", "maarittelyehto", "5.2 Yksikköympyrä",
   "Tangentti määritellään osamääränä $\\tan\\alpha = \\frac{\\sin\\alpha}"
   "{\\cos\\alpha}$, joten nimittäjä ei saa olla nolla. Kosini on nolla "
   "silloin kun kehäpiste on pystyakselilla eli kulmilla "
   "$\\frac{\\pi}{2} + n\\pi$. Näissä kohdissa tangenttia ei ole määritelty, "
   "ja juuri siksi tangenttifunktion kuvaajassa on pystysuorat asymptootit "
   "näillä kohdilla.",
   [oikea(kaava=r"\cos \alpha \neq 0"),
    vaara("Sini saa olla nolla. Silloin tangentti on nolla, mikä on täysin kelvollinen arvo – esimerkiksi $\\tan 0 = 0$.", kaava=r"\sin \alpha \neq 0"),
    vaara("Kumpikaan ei tarvitse olla nollasta eroava yhtä aikaa. Vain nimittäjä rajoittaa, ja osoittaja saa olla nolla.", kaava=r"\sin \alpha \neq 0 \text{ ja } \cos \alpha \neq 0"),
    vaara("Kulmalle ei ole väliehtoa. Tangentti on määritelty kaikilla kulmilla paitsi niillä, joissa kosini nollautuu.", kaava=r"0 < \alpha < \frac{\pi}{2}")],
   kysymys="Milloin $\\tan\\alpha$ on määritelty?",
   saanto="tan-yksikkoympyra"),

 M("maa5-miten-peruskaava", "5.2 Yksikköympyrä",
   "Tiedetään, että $\\cos x = -\\frac{12}{13}$ ja $x$ on toisessa neljänneksessä. Määritä $\\sin x$ ja $\\tan x$.",
   "Peruskaava antaa sinin neliön: $\\sin^2 x = 1 - \\frac{144}{169} = "
   "\\frac{25}{169}$, joten $\\sin x = \\pm\\frac{5}{13}$. Merkin valinta "
   "tulee neljänneksestä: toisessa neljänneksessä kehäpiste on ylhäällä, "
   "joten sini on positiivinen ja $\\sin x = \\frac{5}{13}$. Tangentti "
   "saadaan osamääränä $\\frac{5/13}{-12/13} = -\\frac{5}{12}$. Juuri "
   "neljänneksen antama merkkitieto on tässä ratkaiseva – ilman sitä "
   "vastauksia olisi kaksi.",
   [oikea(teksti="Ratkaise sini peruskaavasta, valitse merkki neljänneksen perusteella ja laske tangentti osamääränä."),
    vaara("Pelkkä peruskaava jättää merkin auki. Molemmat vaihtoehdot toteuttavat kaavan, joten neljännes tarvitaan valintaan.", teksti="Ratkaise sini peruskaavasta ja valitse positiivinen juuri aina."),
    vaara("Käänteisfunktio antaa kulman, mikä on kiertotie ja tuottaa pyöristysvirhettä. Peruskaava antaa tarkat murtoluvut suoraan.", teksti="Laske ensin kulma käänteisfunktiolla ja sijoita se siniin ja tangenttiin."),
    vaara("Sini ja kosini eivät ole toistensa vastalukuja. Peruskaava sitoo niiden neliöt, ei niitä itseään.", teksti="Päättele, että $\\sin x = \\frac{12}{13}$, koska kosini on negatiivinen.")],
   saanto="trig-perusyhtalo"),
]

TEHTAVAT += [
 # --- 5.3 Sini- ja kosinifunktio ----------------------------------------
 T("maa5-ehto-tan", "maarittelyehto", "5.3 Sini- ja kosinifunktio",
   "Tangentti on osamäärä $\\frac{\\sin x}{\\cos x}$, joten se on "
   "määrittelemätön siellä missä kosini on nolla. Kosini nollautuu "
   "pystyakselilla eli kohdissa $\\frac{\\pi}{2}$, $\\frac{3\\pi}{2}$ ja "
   "niin edelleen – kaikki nämä saadaan muodosta $\\frac{\\pi}{2} + n\\pi$. "
   "Väli on $\\pi$ eikä $2\\pi$, koska kosini nollautuu kahdesti kierroksen "
   "aikana. Näissä kohdissa tangenttifunktion kuvaajassa on asymptootti.",
   [oikea(kaava=r"x \neq \frac{\pi}{2} + n\pi,\ n \in \mathbb{Z}"),
    vaara("Väli on $\\pi$, ei $2\\pi$. Kosini nollautuu kaksi kertaa kierroksella, kohdissa $\\frac{\\pi}{2}$ ja $\\frac{3\\pi}{2}$, joten tämä jättäisi puolet pois.", kaava=r"x \neq \frac{\pi}{2} + n \cdot 2\pi"),
    vaara("Nämä ovat sinin nollakohdat. Siellä tangentti on nolla eikä määrittelemätön – osoittajan nollautuminen on eri asia kuin nimittäjän.", kaava=r"x \neq n\pi"),
    vaara("Tangentti on määritelty myös negatiivisilla kulmilla. Rajoitus koskee vain kosinin nollakohtia, ei kulman etumerkkiä.", kaava=r"x > 0")],
   kysymys="Mikä on tangenttifunktion määrittelyjoukko?",
   saanto="tan-ominaisuudet"),

 T("maa5-saanto-arvojoukko", "laskusaanto", "5.3 Sini- ja kosinifunktio",
   "Sini ja kosini ovat yksikköympyrän kehäpisteen koordinaatteja, ja koska "
   "säde on yksi, kumpikaan koordinaatti ei voi ylittää yhtä eikä alittaa "
   "miinus yhtä. Arvojoukko on siis $[-1, 1]$. Tästä seuraa käytännön "
   "tarkistus: jos yhtälöksi tulee vaikka $\\sin x = 2$, ratkaisuja ei ole "
   "lainkaan. Tangentilla vastaavaa rajaa ei ole, koska osamäärä voi kasvaa "
   "rajatta kosinin lähestyessä nollaa.",
   [oikea(kaava=r"[-1, 1]"),
    vaara("Negatiiviset arvot kuuluvat mukaan: sini on negatiivinen alemmissa neljänneksissä ja kosini vasemmanpuoleisissa.", kaava=r"[0, 1]"),
    vaara("Tämä on tangenttifunktion arvojoukko. Sini ja kosini ovat rajoitettuja, koska ne ovat yksikköympyrän koordinaatteja.", kaava=r"\mathbb{R}"),
    vaara("Luvut $-1$ ja $1$ kuuluvat arvojoukkoon: $\\sin\\frac{\\pi}{2} = 1$ ja $\\cos\\pi = -1$. Väli on siis suljettu.", kaava=r"(-1, 1)")],
   kysymys="Mikä on sini- ja kosinifunktion arvojoukko?",
   saanto="sin-ominaisuudet"),

 T("maa5-valivaihe-palautuskaava", "valivaihe", "5.3 Sini- ja kosinifunktio",
   "Sini on pariton funktio, eli $\\sin(-x) = -\\sin x$. Tämän näkee "
   "yksikköympyrästä: kulman vaihtaminen vastakkaiseksi peilaa kehäpisteen "
   "$x$-akselin suhteen, jolloin $y$-koordinaatti vaihtaa merkkiä mutta "
   "$x$-koordinaatti ei. Siksi kosini on parillinen: $\\cos(-x) = \\cos x$. "
   "Parillisuuden ja parittomuuden sekoittaminen on tavallinen virhe, ja "
   "peilausajattelu auttaa muistamaan kumpi on kumpi.",
   [oikea(kaava=r"\sin(-x) = -\sin x, \quad \cos(-x) = \cos x"),
    vaara("Merkit ovat toisin päin. Peilaus $x$-akselin suhteen muuttaa pystykoordinaattia eli siniä, ei vaakakoordinaattia eli kosinia.", kaava=r"\sin(-x) = \sin x, \quad \cos(-x) = -\cos x"),
    vaara("Kumpikaan ei säily muuttumattomana. Sini vaihtaa merkkinsä, vaikka kosini ei.", kaava=r"\sin(-x) = \sin x, \quad \cos(-x) = \cos x"),
    vaara("Molemmat eivät vaihda merkkiä. Kosini on parillinen funktio, joten se säilyy ennallaan.", kaava=r"\sin(-x) = -\sin x, \quad \cos(-x) = -\cos x")],
   kysymys="Miten $\\sin(-x)$ ja $\\cos(-x)$ palautetaan positiiviseen kulmaan?",
   saanto="palautus-sin"),

 T("maa5-valivaihe-jakso", "valivaihe", "5.3 Sini- ja kosinifunktio",
   "Sinin perusjakso on $2\\pi$, mutta kerroin muuttujan edessä puristaa "
   "kuvaajaa. Funktiolle $\\sin(kx)$ jakso on $\\frac{2\\pi}{k}$, joten "
   "$\\sin 3x$ käy koko kierroksensa läpi kolme kertaa nopeammin: jakso on "
   "$\\frac{2\\pi}{3}$. Kerroin siis lyhentää jaksoa eikä pidennä sitä – "
   "suunnan muistaa siitä, että suuri kerroin tarkoittaa nopeaa heilahtelua.",
   [oikea(kaava=r"\frac{2\pi}{3}"),
    vaara("Kerroin jakaa jakson, ei kerro sitä. Tämä antaisi kolme kertaa hitaamman heilahtelun, kun kerroin 3 nimenomaan nopeuttaa sitä.", kaava=r"6\pi"),
    vaara("Tämä on perusjakso ilman kerrointa. Kerroin 3 muuttaa sitä.", kaava=r"2\pi"),
    vaara("Jakso $\\pi$ kuuluu tangenttifunktiolle. Sinin perusjakso on $2\\pi$, josta kerroin jakaa.", kaava=r"\pi")],
   kysymys="Mikä on funktion $f(x) = \\sin 3x$ jakso?",
   saanto="sin-ominaisuudet"),

 T("maa5-kuvaaja-sin", "kuvaaja", "5.3 Sini- ja kosinifunktio",
   "Sinin ja kosinin erottaa helpoiten kohdasta $x = 0$: sini kulkee origon "
   "kautta ja lähtee nousemaan, kun kosini on huipussaan arvossa $1$. "
   "Lisäksi kannattaa tarkistaa amplitudi: perusmuodossa arvot pysyvät "
   "välillä $[-1,1]$, joten kuvaaja ei saa nousta ykköstä korkeammalle. "
   "Nousevan ja laskevan erottaa suunnasta origon jälkeen.",
   [oikea(lauseke="sin(x)"),
    vaara("Kosini saa arvon $1$ kohdassa $x = 0$, kun sinin on oltava siinä nolla. Tämä on nopein tapa erottaa funktiot toisistaan.", lauseke="cos(x)"),
    vaara("Tämä on peilattu sini: se kulkee origon kautta oikein, mutta lähtee laskemaan eikä nousemaan.", lauseke="-sin(x)"),
    vaara("Muoto on oikea mutta amplitudi kaksinkertainen. Perusmuotoisen sinin arvojoukko on $[-1,1]$, ei $[-2,2]$.", lauseke="2*sin(x)")],
   kysymys="Mikä kuvaaja on sinifunktio?", kaava=r"f(x) = \sin x",
   ikkuna={"x0": -6.3, "x1": 6.3, "y0": -2.5, "y1": 2.5}, saanto="sin-ominaisuudet"),
]

TEHTAVAT += [
 K2("maa5-kuvaaja-cos", "5.3 Sini- ja kosinifunktio",
    "Mikä kuvaaja vastaa yhtälöä?", r"y = \cos x", "cos(x)",
    [h("peilaaX"), h("venyta", 2), h("pysty", 1)],
    "Kosinin tunnistaa kohdasta $x = 0$, jossa se saa suurimman arvonsa $1$ "
    "– sini olisi siinä nolla. Jakso on $2\\pi$, eli käyrä toistaa itsensä "
    "täyden kierroksen välein, ja arvot pysyvät välillä $[-1,1]$. Kosini on "
    "lisäksi parillinen funktio, joten kuvaaja on symmetrinen $y$-akselin "
    "suhteen.",
    ikkuna={"x0": -6.3, "x1": 6.3, "y0": -2.5, "y1": 2.5}, saanto="cos-ominaisuudet"),
 K2("maa5-kuvaaja-amplitudi", "5.3 Sini- ja kosinifunktio",
    "Mikä kuvaaja vastaa yhtälöä?", r"y = 2 \sin x", "2*sin(x)",
    [h("loivenna", 2), h("peilaaX"), h("pysty", 2)],
    "Kerroin funktion edessä venyttää kuvaajaa pystysuunnassa: $2\\sin x$ "
    "saa arvot väliltä $[-2,2]$ eikä $[-1,1]$. Jakso ei muutu lainkaan, "
    "koska kerroin on funktion edessä eikä muuttujan vieressä – "
    "$\\sin 2x$ puolittaisi jakson mutta jättäisi amplitudin ennalleen. "
    "Nämä kaksi menevät helposti sekaisin, ja ero näkyy suoraan kuvaajasta: "
    "toinen muuttaa korkeutta, toinen leveyttä.",
    ikkuna={"x0": -6.3, "x1": 6.3, "y0": -3, "y1": 3}, saanto="sin-ominaisuudet"),
]

TEHTAVAT += [
 # --- 5.4 Trigonometriset yhtälöt ---------------------------------------
 T("maa5-saanto-sinyhtalo", "laskusaanto", "5.4 Trigonometriset yhtälöt",
   "Siniyhtälöllä on kaksi ratkaisuperhettä, koska sini saa saman arvon "
   "kahdessa eri neljänneksessä – esimerkiksi $\\sin\\frac{\\pi}{6} = "
   "\\sin\\frac{5\\pi}{6}$. Yksikköympyrässä nämä pisteet ovat peilikuvia "
   "pystyakselin suhteen, mistä tulee toinen perhe $\\pi - y$. Jaksollisuus "
   "lisää kumpaankin monikerran $n \\cdot 2\\pi$. Toisen perheen unohtaminen "
   "on siniyhtälöiden yleisin virhe.",
   [oikea(kaava=r"x = y + n \cdot 2\pi \text{ tai } x = \pi - y + n \cdot 2\pi"),
    vaara("Toinen ratkaisuperhe puuttuu. Puolet ratkaisuista jäisi löytymättä – esimerkiksi $\\sin x = \\frac{1}{2}$ antaisi vain $\\frac{\\pi}{6}$ eikä $\\frac{5\\pi}{6}$.", kaava=r"x = y + n \cdot 2\pi"),
    vaara("Plus-miinus kuuluu kosiniyhtälölle. Kosini on parillinen, joten sen ratkaisut ovat symmetrisiä vaaka-akselin suhteen – sinillä symmetria on pystyakselin suhteen.", kaava=r"x = \pm y + n \cdot 2\pi"),
    vaara("Jakso $\\pi$ kuuluu tangentille. Sinin jakso on $2\\pi$, joten monikerta on $n \\cdot 2\\pi$.", kaava=r"x = y + n\pi")],
   kysymys="Miten yhtälön $\\sin x = \\sin y$ kaikki ratkaisut esitetään?",
   saanto="sin-yhtalo"),

 T("maa5-saanto-cosyhtalo", "laskusaanto", "5.4 Trigonometriset yhtälöt",
   "Kosiniyhtälön ratkaisut ovat $x = \\pm y + n \\cdot 2\\pi$. Plus-miinus "
   "kattaa molemmat perheet kerralla, koska kosini on parillinen: "
   "$\\cos(-y) = \\cos y$. Yksikköympyrässä samat kosinin arvot ovat "
   "peilikuvia vaaka-akselin suhteen, kun sinillä ne olivat pystyakselin "
   "suhteen. Tämä on tarkka ero siniyhtälöön, ja se kannattaa opetella "
   "parillisuuden kautta eikä ulkoa.",
   [oikea(kaava=r"x = \pm y + n \cdot 2\pi"),
    vaara("Tämä on siniyhtälön muoto. Kosinin symmetria on vaaka-akselin suhteen, joten toinen perhe on $-y$ eikä $\\pi - y$.", kaava=r"x = y + n \cdot 2\pi \text{ tai } x = \pi - y + n \cdot 2\pi"),
    vaara("Plus-miinus puuttuu, jolloin puolet ratkaisuista jää pois. Esimerkiksi $\\cos x = \\frac{1}{2}$ antaisi vain $\\frac{\\pi}{3}$ eikä $-\\frac{\\pi}{3}$.", kaava=r"x = y + n \cdot 2\pi"),
    vaara("Jakso $\\pi$ kuuluu tangentille. Kosinin jakso on $2\\pi$.", kaava=r"x = \pm y + n\pi")],
   kysymys="Miten yhtälön $\\cos x = \\cos y$ kaikki ratkaisut esitetään?",
   saanto="cos-yhtalo"),

 T("maa5-valivaihe-kaksinkertainen", "valivaihe", "5.4 Trigonometriset yhtälöt",
   "Yhtälössä esiintyy sekä $\\sin 2x$ että $\\sin x$, joten kaksinkertainen "
   "kulma on ensin purettava: $\\sin 2x = 2\\sin x\\cos x$. Sijoitus antaa "
   "$2\\sin x\\cos x = \\sin x$, josta siirtämällä $\\sin x(2\\cos x - 1) = "
   "0$. Nyt tulon nollasääntö jakaa yhtälön kahteen osaan. Tärkeä "
   "varoitus: $\\sin x$:llä ei saa jakaa, koska se voi olla nolla – juuri "
   "siinä menetettäisiin osa ratkaisuista.",
   [oikea(kaava=r"2\sin x \cos x = \sin x \ \Rightarrow\ \sin x(2\cos x - 1) = 0"),
    vaara("Jakaminen $\\sin x$:llä hävittää ratkaisut, joissa $\\sin x = 0$. Tuntemattomalla lausekkeella ei saa jakaa, ellei ole varmistettu ettei se ole nolla.", kaava=r"2\cos x = 1"),
    vaara("Kaksinkertaisen kulman kaava ei ole kertolasku kahdella. $\\sin 2x \\neq 2\\sin x$ – esimerkiksi $\\sin\\pi = 0$ mutta $2\\sin\\frac{\\pi}{2} = 2$.", kaava=r"2\sin x = \sin x"),
    vaara("Tämä on kosinin kaksinkertaisen kulman kaava. Yhtälössä on sini, joten tarvitaan sen oma kaava.", kaava=r"\cos^2 x - \sin^2 x = \sin x")],
   kysymys="Mikä on seuraava välivaihe yhtälössä $\\sin 2x = \\sin x$?",
   saanto="kaksinkertainen"),

 T("maa5-ehto-ratkaisuperheet", "maarittelyehto", "5.4 Trigonometriset yhtälöt",
   "Trigonometriset funktiot ovat jaksollisia, joten sama arvo toistuu "
   "äärettömän monta kertaa. Yhtälöllä on siksi äärettömän monta ratkaisua, "
   "ja ne esitetään perheinä, joissa $n$ käy läpi kaikki kokonaisluvut: "
   "$n \\in \\mathbb{Z}$. Jos tehtävässä rajataan väli, perheistä poimitaan "
   "vain sille osuvat – mutta ilman rajausta kaikki kuuluvat vastaukseen. "
   "Merkinnän $n \\in \\mathbb{Z}$ puuttuminen on tavallinen pistemenetys.",
   [oikea(kaava=r"n \in \mathbb{Z}"),
    vaara("Myös negatiiviset kokonaisluvut kelpaavat. Ne vastaavat kiertoa myötäpäivään, mikä on yhtä kelvollinen ratkaisu.", kaava=r"n \in \mathbb{N}"),
    vaara("Kerroin $n$ on kierrosten lukumäärä, joten sen on oltava kokonaisluku. Murto-osainen kierros ei palauttaisi samaan kohtaan.", kaava=r"n \in \mathbb{R}"),
    vaara("Tämä antaisi vain yhden ratkaisun kummastakin perheestä. Jaksollisuuden vuoksi niitä on äärettömän monta.", kaava=r"n = 0")],
   kysymys="Mitä arvoja kerroin $n$ saa trigonometrisen yhtälön ratkaisuperheissä?",
   saanto="sin-yhtalo"),

 M("maa5-miten-trigyhtalo", "5.4 Trigonometriset yhtälöt",
   "Ratkaise yhtälö $\\sin x = \\frac{1}{2}$ välillä $[0, 2\\pi]$.",
   "Perusratkaisu on $\\frac{\\pi}{6}$, koska $\\sin\\frac{\\pi}{6} = "
   "\\frac{1}{2}$. Siniyhtälöllä on kaksi perhettä, joten toinen on "
   "$\\pi - \\frac{\\pi}{6} = \\frac{5\\pi}{6}$, ja kumpaankin lisätään "
   "$n \\cdot 2\\pi$. Annettu väli $[0, 2\\pi]$ rajaa näistä kaksi: "
   "$\\frac{\\pi}{6}$ ja $\\frac{5\\pi}{6}$. Rajaus tehdään vasta lopuksi – "
   "perheet kirjoitetaan ensin kokonaan, muuten jokin ratkaisu jää "
   "huomaamatta.",
   [oikea(teksti="Etsi perusratkaisu, kirjoita molemmat ratkaisuperheet ja poimi niistä annetulle välille osuvat."),
    vaara("Käänteisfunktio antaa vain perusratkaisun $\\frac{\\pi}{6}$. Sini saa saman arvon myös toisessa neljänneksessä, joten $\\frac{5\\pi}{6}$ jäisi löytymättä.", teksti="Laske $\\arcsin \\frac{1}{2}$ ja ilmoita se vastauksena."),
    vaara("Plus-miinus kuuluu kosiniyhtälölle. Sinillä toinen perhe on $\\pi - y$, ei $-y$ – tämä antaisi ratkaisuksi $-\\frac{\\pi}{6}$, joka ei edes osu annetulle välille.", teksti="Kirjoita ratkaisuksi $x = \\pm \\arcsin \\frac{1}{2} + n \\cdot 2\\pi$."),
    vaara("Jakso $\\pi$ kuuluu tangentille. Sinin jakso on $2\\pi$, ja $\\pi$:n välein lisääminen tuottaisi kohtia joissa sini on $-\\frac{1}{2}$.", teksti="Lisää perusratkaisuun monikerta $n\\pi$.")],
   saanto="sin-yhtalo"),
]

TEHTAVAT += [
 # --- 5.5 Murtopotenssi --------------------------------------------------
 T("maa5-saanto-murtopotenssi", "laskusaanto", "5.5 Murtopotenssi",
   "Murtopotenssissa nimittäjä kertoo juuren asteen ja osoittaja potenssin: "
   "$a^{\\frac{m}{n}} = \\sqrt[n]{a^m}$. Muistisääntö on, että nimittäjä "
   "menee juuren alle – se on alhaalla molemmissa merkinnöissä. "
   "Järjestyksellä ei ole väliä, eli $\\sqrt[n]{a^m} = (\\sqrt[n]{a})^m$, "
   "mutta käytännössä juuri kannattaa ottaa ensin, jolloin luvut pysyvät "
   "pieninä.",
   [oikea(kaava=r"a^{\frac{m}{n}} = \sqrt[n]{a^m}"),
    vaara("Osoittaja ja nimittäjä ovat vaihtaneet paikkaa. Tällä $8^{2/3}$ olisi $\\sqrt{8^3} = \\sqrt{512}$, kun oikea vastaus on $4$.", kaava=r"a^{\frac{m}{n}} = \sqrt[m]{a^n}"),
    vaara("Murtopotenssi ei ole osamäärä vaan juuri. Tämä antaisi $8^{2/3}$:lle arvon $\\frac{64}{3}$, mikä on aivan eri luku.", kaava=r"a^{\frac{m}{n}} = \frac{a^m}{n}"),
    vaara("Neliöjuuri on vain erikoistapaus, jossa nimittäjä on 2. Yleisessä muodossa juuren aste on nimittäjä, oli se mikä tahansa.", kaava=r"a^{\frac{m}{n}} = \sqrt{a^m}")],
   kysymys="Miten murtopotenssi kirjoitetaan juurimuodossa?",
   saanto="murtopotenssi"),

 T("maa5-valivaihe-murtopotenssi", "valivaihe", "5.5 Murtopotenssi",
   "Nimittäjä $3$ tarkoittaa kuutiojuurta ja osoittaja $2$ toista potenssia, "
   "joten $8^{\\frac{2}{3}} = \\left(\\sqrt[3]{8}\\right)^2 = 2^2 = 4$. "
   "Juuri kannattaa ottaa ensin: toisin päin laskettuna olisi ensin "
   "$8^2 = 64$ ja sitten $\\sqrt[3]{64} = 4$ – sama tulos, mutta suuremmilla "
   "luvuilla. Tarkistuksena $8 = 2^3$, joten $8^{2/3} = (2^3)^{2/3} = 2^2$.",
   [oikea(kaava=r"8^{\frac{2}{3}} = \left(\sqrt[3]{8}\right)^2 = 4"),
    vaara("Osoittaja ja nimittäjä menivät ristiin: tämä laskee neliöjuuren kuutiosta. Nimittäjä kertoo juuren asteen.", kaava=r"8^{\frac{2}{3}} = \sqrt{8^3} = \sqrt{512}"),
    vaara("Murtopotenssi ei ole jakolasku. Potenssimerkintä tarkoittaa juurta, ei osamäärää.", kaava=r"8^{\frac{2}{3}} = \frac{8^2}{3} = \frac{64}{3}"),
    vaara("Eksponentti on murtoluku, ei kokonaisluku. Luku $64$ olisi $8^2$ ilman kolmijuurta.", kaava=r"8^{\frac{2}{3}} = 64")],
   kysymys="Mikä on $8^{\\frac{2}{3}}$?", saanto="murtopotenssi"),

 T("maa5-ehto-murtopotenssi", "maarittelyehto", "5.5 Murtopotenssi",
   "Murtopotenssi määritellään positiiviselle kantaluvulle, $a > 0$. Syy on "
   "parillisissa juurissa: $(-8)^{\\frac{1}{2}}$ olisi negatiivisen luvun "
   "neliöjuuri, jota ei ole reaalilukuna. Vaikka kuutiojuuri negatiivisesta "
   "onkin olemassa, murtopotenssin yleinen määritelmä rajataan positiivisiin "
   "kantalukuihin, jotta potenssisäännöt pätevät poikkeuksetta. Nollalla "
   "negatiivinen eksponentti taas tarkoittaisi nollalla jakamista.",
   [oikea(kaava=r"a > 0"),
    vaara("Nolla ei kelpaa negatiivisilla eksponenteilla, koska $0^{-1}$ tarkoittaisi jakamista nollalla.", kaava=r"a \geq 0"),
    vaara("Kantaluku saa olla mikä tahansa positiivinen reaaliluku, ei vain kokonaisluku. Esimerkiksi $2{,}5^{1/2}$ on hyvin määritelty.", kaava=r"a \in \mathbb{Z}"),
    vaara("Negatiiviset kantaluvut ovat juuri se tapaus, joka rajataan pois parillisten juurten takia.", kaava=r"a \in \mathbb{R}")],
   kysymys="Mitä murtopotenssin $a^{\\frac{m}{n}}$ määritelmä edellyttää kantaluvulta?",
   saanto="murtopotenssi"),

 T("maa5-valivaihe-juuri-potenssiksi", "valivaihe", "5.5 Murtopotenssi",
   "Juurimuoto muutetaan potenssiksi samalla säännöllä toiseen suuntaan: "
   "juuren aste menee nimittäjään ja sisällä oleva potenssi osoittajaan. "
   "Siis $\\sqrt[4]{x^3} = x^{\\frac{3}{4}}$. Muunnos on tarpeen esimerkiksi "
   "derivoinnissa, jossa potenssisääntö toimii mutta juurimerkintä ei – "
   "juurilausekkeet kirjoitetaan siksi lähes aina ensin potensseiksi.",
   [oikea(kaava=r"\sqrt[4]{x^3} = x^{\frac{3}{4}}"),
    vaara("Luvut ovat ylösalaisin. Juuren aste 4 kuuluu nimittäjään, koska se pienentää lukua – neljäsjuuri on pienempi kuin luku itse.", kaava=r"x^{\frac{4}{3}}"),
    vaara("Juuren aste ei ole kerroin vaan nimittäjä. Tämä olisi $x$ korotettuna kahdenteentoista potenssiin.", kaava=r"x^{3 \cdot 4} = x^{12}"),
    vaara("Sisällä oleva potenssi ei säily sellaisenaan. Juuri pienentää eksponenttia, ei jätä sitä ennalleen.", kaava=r"x^3")],
   kysymys="Miten $\\sqrt[4]{x^3}$ kirjoitetaan potenssimuodossa?",
   saanto="murtopotenssi"),

 M("maa5-miten-juuriyhtalo", "5.5 Murtopotenssi",
   "Ratkaise yhtälö $x^{\\frac{3}{4}} = 8$.",
   "Murtopotenssin kumoaa sen käänteisluku: korotetaan molemmat puolet "
   "potenssiin $\\frac{4}{3}$, jolloin vasemmalle jää "
   "$x^{\\frac{3}{4} \\cdot \\frac{4}{3}} = x^1 = x$. Oikealle tulee "
   "$8^{\\frac{4}{3}} = \\left(\\sqrt[3]{8}\\right)^4 = 2^4 = 16$. "
   "Käänteisluvun käyttö on sama idea kuin neliöjuuren poistaminen "
   "neliöimällä – vain yleisemmässä muodossa.",
   [oikea(teksti="Korota molemmat puolet potenssiin $\\frac{4}{3}$, joka on eksponentin käänteisluku."),
    vaara("Kolmella jakaminen ei kumoa potenssia. Eksponentit eivät poistu jakolaskulla vaan toisella potenssiinkorotuksella.", teksti="Jaa molemmat puolet kolmella ja korota neljänteen."),
    vaara("Logaritmi toimisi, mutta se on tässä turha mutka: tuntematon on kantaluvussa eikä eksponentissa, joten potenssiinkorotus riittää.", teksti="Ota puolittain logaritmi ja ratkaise $x$."),
    vaara("Käänteisluku on $\\frac{4}{3}$, ei $\\frac{3}{4}$. Samaan potenssiin korottaminen antaisi eksponentiksi $\\frac{9}{16}$, mikä ei poista potenssia.", teksti="Korota molemmat puolet potenssiin $\\frac{3}{4}$.")],
   saanto="murtopotenssi"),

 # --- 5.6 Eksponenttifunktio ja -yhtälö ---------------------------------
 T("maa5-saanto-eksponenttiyhtalo", "laskusaanto", "5.6 Eksponenttifunktio ja -yhtälö",
   "Eksponenttifunktio on aidosti monotoninen, eli se ei saa samaa arvoa "
   "kahdesti. Siksi $a^x = a^y$ voi päteä vain kun $x = y$ – kunhan kantaluku "
   "on positiivinen eikä yksi. Tämä on eksponenttiyhtälöiden perustyökalu: "
   "kun molemmat puolet saadaan samaan kantaan, eksponentit voi asettaa "
   "yhtä suuriksi ja yhtälö muuttuu tavalliseksi.",
   [oikea(kaava=r"a^x = a^y \Leftrightarrow x = y"),
    vaara("Kantaluvut eivät ole yhtä suuria vaan eksponentit. Kantaluku on tässä sama molemmilla puolilla jo valmiiksi.", kaava=r"a^x = b^x \Leftrightarrow a = b"),
    vaara("Eksponentit eivät laske yhteen vaan ovat yhtä suuret. Yhteenlasku liittyy potenssien kertomiseen, ei yhtälöön.", kaava=r"a^x = a^y \Leftrightarrow x + y = 0"),
    vaara("Tämä pätisi vain erikoistapauksessa. Yhtälö $a^x = a^y$ ei kerro mitään siitä, olisiko tulo yksi.", kaava=r"a^x = a^y \Leftrightarrow xy = 1")],
   kysymys="Mikä on eksponenttiyhtälön perussääntö?",
   saanto="eksponenttiyhtalo"),

 T("maa5-valivaihe-eksponentti", "valivaihe", "5.6 Eksponenttifunktio ja -yhtälö",
   "Molemmat puolet kirjoitetaan samaan kantaan: $27 = 3^3$, joten yhtälö on "
   "$3^{2x} = 3^3$. Nyt eksponentit voi asettaa yhtä suuriksi, $2x = 3$, "
   "josta $x = \\frac{3}{2}$. Tämä tie antaa tarkan murtoluvun, kun "
   "logaritmilla tulisi desimaaliluku ja pyöristysvirhettä. Samaan kantaan "
   "kirjoittaminen kannattaa aina tarkistaa ensin.",
   [oikea(kaava=r"3^{2x} = 3^3 \ \Rightarrow\ 2x = 3 \ \Rightarrow\ x = \tfrac{3}{2}"),
    vaara("Eksponenttia ei voi siirtää kertoimeksi jakamalla. Kolmella jakaminen vaikuttaisi kantalukuun, ei eksponenttiin.", kaava=r"\frac{3^{2x}}{3} = 9 \ \Rightarrow\ x = 9"),
    vaara("Kantaluvut on jo saatu samoiksi, joten eksponentit asetetaan yhtä suuriksi. Luku $27$ ei ole eksponentti vaan kokonainen potenssi.", kaava=r"2x = 27 \ \Rightarrow\ x = 13{,}5"),
    vaara("Neliöjuuri poistaisi kiinteän eksponentin kaksi, mutta tässä eksponentissa on muuttuja. Juuri ei pure muuttujaan eksponentissa.", kaava=r"3^x = \sqrt{27}")],
   kysymys="Ratkaise $3^{2x} = 27$.", saanto="eksponenttiyhtalo"),

 T("maa5-ehto-eksponenttifunktio", "maarittelyehto", "5.6 Eksponenttifunktio ja -yhtälö",
   "Eksponenttifunktion $f(x) = a^x$ kantaluvun on oltava positiivinen ja "
   "eri kuin yksi. Negatiivinen kantaluku tuottaisi määrittelemättömiä "
   "arvoja murtopotensseilla, esimerkiksi $(-2)^{0{,}5}$. Kantaluku yksi "
   "taas antaisi vakiofunktion $1^x = 1$, joka ei ole aidosti monotoninen – "
   "silloin yhtälön $a^x = a^y$ ratkaiseminen eksponenteista ei toimisi, "
   "koska kaikki eksponentit kelpaisivat.",
   [oikea(kaava=r"a > 0,\ a \neq 1"),
    vaara("Kantaluku yksi on suljettava pois. Funktio $1^x$ on vakio, eikä sillä ole eksponenttifunktion ominaisuuksia.", kaava=r"a > 0"),
    vaara("Kantaluku saa olla myös ykköstä pienempi, kunhan se on positiivinen. Esimerkiksi $0{,}5^x$ on vähenevä eksponenttifunktio.", kaava=r"a > 1"),
    vaara("Negatiiviset kantaluvut on rajattava pois, koska murtopotenssit eivät silloin ole määriteltyjä.", kaava=r"a \neq 0")],
   kysymys="Mitä eksponenttifunktio $f(x) = a^x$ edellyttää kantaluvulta?",
   saanto="eksponenttifunktio"),

 T("maa5-perustelu-logaritmi", "perustelu", "5.6 Eksponenttifunktio ja -yhtälö",
   "Eksponenttifunktio $a^x$ saa vain positiivisia arvoja: positiivisen "
   "luvun potenssi ei voi olla nolla eikä negatiivinen, olipa eksponentti "
   "mikä tahansa. Suurilla negatiivisilla eksponenteilla arvo lähestyy "
   "nollaa mutta ei koskaan saavuta sitä – $x$-akseli on vaakasuora "
   "asymptootti. Siksi yhtälöllä $a^x = 0$ ei ole ratkaisua, ja samasta "
   "syystä logaritmi on määritelty vain positiivisille luvuille.",
   [oikea(teksti="Eksponenttifunktio saa vain positiivisia arvoja, joten se ei koskaan leikkaa $x$-akselia."),
    vaara("Nolla ei ole liian pieni luku vaan saavuttamaton: arvot lähestyvät sitä rajatta mutta pysyvät positiivisina.", teksti="Nolla on liian pieni luku eksponenttifunktiolle."),
    vaara("Kantaluvulla ei ole tässä merkitystä. Yhtälöllä $a^x = 0$ ei ole ratkaisua millään sallitulla kantaluvulla.", teksti="Ratkaisu riippuu kantaluvusta."),
    vaara("Ratkaisu ei ole nolla: $a^0 = 1$, ei $0$. Sekoittaa eksponentin ja funktion arvon.", teksti="Ratkaisu on $x = 0$.")],
   kysymys="Miksi yhtälöllä $a^x = 0$ ei ole ratkaisua?",
   saanto="eksponenttifunktio"),

 M("maa5-miten-eksponentti", "5.6 Eksponenttifunktio ja -yhtälö",
   "Ratkaise yhtälö $3^{2x} = 27$.",
   "Ensimmäinen kysymys eksponenttiyhtälössä on aina sama: saadaanko "
   "molemmat puolet samaan kantaan? Tässä saadaan, koska $27 = 3^3$. "
   "Silloin yhtälö on $3^{2x} = 3^3$, ja koska eksponenttifunktio ei saa "
   "samaa arvoa kahdesti, eksponenttien on oltava yhtä suuret: $2x = 3$ ja "
   "$x = \\frac{3}{2}$. Logaritmi toimisi myös, mutta antaisi "
   "desimaaliluvun – samaan kantaan kirjoittaminen on tarkempi ja nopeampi, "
   "kun se onnistuu.",
   [oikea(teksti="Kirjoita oikea puoli samaan kantaan ja aseta eksponentit yhtä suuriksi."),
    vaara("Logaritmi antaa oikean vastauksen mutta desimaalilukuna. Kun luvut ovat saman kantaluvun potensseja, tarkka murtoluku saadaan suoraan ilman logaritmia.", teksti="Ota puolittain kymmenkantainen logaritmi ja ratkaise desimaalilukuna."),
    vaara("Jakaminen vaikuttaa kantalukuun, ei eksponenttiin. Eksponentti puretaan vain logaritmilla tai saattamalla kannat samoiksi.", teksti="Jaa molemmat puolet kolmella."),
    vaara("Neliöjuuri kumoaa kiinteän eksponentin kaksi, mutta tässä eksponentti on $2x$ eli muuttuja. Juuri ei pure siihen.", teksti="Ota puolittain neliöjuuri.")],
   saanto="eksponenttiyhtalo"),
]

TEHTAVAT += [
 # --- 5.7 Logaritmi ja logaritmin laskusäännöt --------------------------
 T("maa5-saanto-logaritmi", "laskusaanto", "5.7 Logaritmi ja logaritmin laskusäännöt",
   "Logaritmi vastaa kysymykseen: mihin potenssiin kantaluku on korotettava, "
   "jotta saadaan luku $x$? Määritelmä on siis $\\log_a x = y \\Leftrightarrow "
   "a^y = x$. Logaritmi ja eksponenttifunktio ovat toistensa "
   "käänteisfunktioita, ja tämä määritelmä on koko luvun perusta – kaikki "
   "laskusäännöt johdetaan siitä.",
   [oikea(kaava=r"\log_a x = y \Leftrightarrow a^y = x"),
    vaara("Kantaluku ja eksponentti ovat vaihtaneet paikkaa. Logaritmi kertoo eksponentin, ei kantalukua.", kaava=r"\log_a x = y \Leftrightarrow y^a = x"),
    vaara("Logaritmi ei ole osamäärä. Tämä sekoittaa logaritmin jakolaskuun.", kaava=r"\log_a x = \frac{x}{a}"),
    vaara("Tulo ei vastaa logaritmia. Logaritmin arvo on eksponentti, joka on yleensä paljon pienempi kuin luvut itse.", kaava=r"\log_a x = ax")],
   kysymys="Mikä on logaritmin määritelmä?",
   saanto="logaritmi"),

 T("maa5-saanto-logtulo", "laskusaanto", "5.7 Logaritmi ja logaritmin laskusäännöt",
   "Tulon logaritmi on logaritmien summa: $\\log_a(xy) = \\log_a x + "
   "\\log_a y$. Sääntö seuraa suoraan potenssisäännöstä $a^m \\cdot a^n = "
   "a^{m+n}$ – logaritmi muuntaa kertolaskun yhteenlaskuksi, koska "
   "potensseja kerrottaessa eksponentit lasketaan yhteen. Tämä on logaritmin "
   "koko hyöty: se madaltaa laskutoimituksen astetta.",
   [oikea(kaava=r"\log_a(xy) = \log_a x + \log_a y"),
    vaara("Logaritmit eivät kerro keskenään. Tämä antaisi aivan eri suuruusluokan – esimerkiksi $\\lg 100 = 2$, mutta $\\lg 10 \\cdot \\lg 10 = 1$.", kaava=r"\log_a(xy) = \log_a x \cdot \log_a y"),
    vaara("Vähennys kuuluu osamäärälle. Tulon logaritmissa termit lasketaan yhteen.", kaava=r"\log_a(xy) = \log_a x - \log_a y"),
    vaara("Summan logaritmi ei sievene lainkaan. Sääntö koskee tuloa, ei summaa – juuri tämä sekoitetaan usein.", kaava=r"\log_a(x+y) = \log_a x + \log_a y")],
   kysymys="Mikä on tulon logaritmi?", saanto="log-tulo"),

 T("maa5-valivaihe-logpotenssi", "valivaihe", "5.7 Logaritmi ja logaritmin laskusäännöt",
   "Potenssin logaritmissa eksponentti siirtyy kertoimeksi: $\\log_a x^y = "
   "y\\log_a x$. Tämä on logaritmiyhtälöiden tärkein työkalu, koska se "
   "tuo tuntemattoman alas eksponentista. Esimerkiksi yhtälössä $2^x = 10$ "
   "puolittainen logaritmi antaa $x\\lg 2 = \\lg 10$, josta "
   "$x = \\frac{\\lg 10}{\\lg 2}$. Sääntö seuraa siitä, että potenssiin "
   "korottaminen on toistuvaa kertolaskua.",
   [oikea(kaava=r"\log_a x^y = y \log_a x"),
    vaara("Eksponentti siirtyy kertoimeksi, ei jää paikalleen logaritmin eksponentiksi. Lauseke $(\\log_a x)^y$ on eri asia kuin $\\log_a x^y$.", kaava=r"\log_a x^y = (\log_a x)^y"),
    vaara("Eksponentti ei siirry kantaluvun paikalle. Kantaluku pysyy samana koko ajan.", kaava=r"\log_a x^y = \log_{a^y} x"),
    vaara("Logaritmi ja eksponentti eivät kumoa toisiaan näin. Sääntö koskee kerrointa, ei jakamista.", kaava=r"\log_a x^y = \frac{\log_a x}{y}")],
   kysymys="Miten potenssin logaritmi sievenee?",
   saanto="log-potenssi"),

 T("maa5-valivaihe-log-yhdistaminen", "valivaihe", "5.7 Logaritmi ja logaritmin laskusäännöt",
   "Sovelletaan sääntöjä järjestyksessä. Potenssisääntö siirtää kertoimen "
   "eksponentiksi: $2\\lg 3 = \\lg 3^2 = \\lg 9$. Sitten tulon sääntö "
   "yhdistää: $\\lg 9 + \\lg 4 = \\lg 36$. Yhdistäminen yhdeksi logaritmiksi "
   "on logaritmiyhtälöiden vakiovaihe, koska vasta silloin voi käyttää "
   "sääntöä $\\log_a f(x) = \\log_a g(x) \\Leftrightarrow f(x) = g(x)$.",
   [oikea(kaava=r"2\lg 3 + \lg 4 = \lg 9 + \lg 4 = \lg 36"),
    vaara("Kerroin $2$ kuuluu eksponentiksi, ei kertoimeksi logaritmin sisällä. Lauseke $\\lg 6$ vastaisi lauseketta $\\lg(2 \\cdot 3)$, mikä on eri asia kuin $2\\lg 3$.", kaava=r"\lg 6 + \lg 4 = \lg 24"),
    vaara("Logaritmien summa on tulon logaritmi, ei summan. Luku $13$ syntyisi laskemalla $9 + 4$, mutta säännön mukaan ne kerrotaan.", kaava=r"\lg 9 + \lg 4 = \lg 13"),
    vaara("Kerroin on kahdella kertominen, ei neliöön korotus koko lausekkeesta. Tässä on neliöity myös nelonen, joka ei kuulu kertoimen vaikutuspiiriin.", kaava=r"\lg(3 \cdot 4)^2 = \lg 144")],
   kysymys="Miten lauseke $2\\lg 3 + \\lg 4$ kirjoitetaan yhtenä logaritmina?",
   saanto="log-tulo"),

 T("maa5-ehto-logaritmi", "maarittelyehto", "5.7 Logaritmi ja logaritmin laskusäännöt",
   "Logaritmi $\\log_a x$ on määritelty vain positiiviselle luvulle $x$. Syy "
   "näkyy määritelmästä: $\\log_a x = y$ tarkoittaa $a^y = x$, ja koska "
   "positiivisen kantaluvun potenssi on aina positiivinen, $x$ ei voi olla "
   "nolla eikä negatiivinen. Tämä on logaritmiyhtälöiden määrittelyehto, ja "
   "sen laiminlyönti tuottaa valeratkaisuja – siksi ratkaisut on aina "
   "tarkistettava ehtoa vasten.",
   [oikea(kaava=r"x > 0"),
    vaara("Nolla ei kelpaa. Yhtälöllä $a^y = 0$ ei ole ratkaisua, koska eksponenttifunktio ei saa koskaan arvoa nolla.", kaava=r"x \geq 0"),
    vaara("Logaritmi on määritelty myös ykköstä pienemmille positiivisille luvuille. Esimerkiksi $\\lg 0{,}1 = -1$, mikä on täysin kelvollinen.", kaava=r"x > 1"),
    vaara("Negatiiviset luvut on rajattava pois, eikä ehto koske kantalukua vaan logaritmoitavaa lukua.", kaava=r"x \in \mathbb{R}")],
   kysymys="Mitä logaritmi $\\log_a x$ edellyttää luvulta $x$?",
   saanto="logaritmi"),

 M("maa5-miten-eksponentti-logaritmilla", "5.7 Logaritmi ja logaritmin laskusäännöt",
   "Ratkaise yhtälö $5^x = 40$.",
   "Nyt kantoja ei saa samoiksi, koska $40$ ei ole viiden potenssi. "
   "Silloin otetaan puolittain logaritmi – kanta saa olla mikä tahansa, "
   "yleensä $\\lg$ tai $\\ln$. Potenssisääntö tuo tuntemattoman alas: "
   "$x\\lg 5 = \\lg 40$, josta $x = \\frac{\\lg 40}{\\lg 5} \\approx 2{,}29$. "
   "Tuloksen järkevyyden voi tarkistaa päässä: $5^2 = 25$ ja $5^3 = 125$, "
   "joten vastauksen kuuluu olla näiden välissä.",
   [oikea(teksti="Ota puolittain logaritmi, siirrä eksponentti kertoimeksi potenssisäännöllä ja ratkaise $x$."),
    vaara("Kantoja ei saa samoiksi, koska $40$ ei ole viiden potenssi. Tämä tapa toimii vain kun molemmat puolet ovat saman luvun potensseja.", teksti="Kirjoita oikea puoli viiden potenssina ja aseta eksponentit yhtä suuriksi."),
    vaara("Jakaminen vaikuttaa kantalukuun, ei eksponenttiin. Eksponentissa olevaan tuntemattomaan pääsee käsiksi vain logaritmilla.", teksti="Jaa molemmat puolet viidellä."),
    vaara("Logaritmi ei ole osamäärä. Lauseke $\\frac{40}{5} = 8$ ei liity ratkaisuun mitenkään – tarkistus $5^8$ on valtava luku.", teksti="Laske $\\frac{40}{5}$ ja ota siitä logaritmi.")],
   saanto="log-potenssi"),

 # --- 5.8 Logaritmifunktio ja -yhtälö -----------------------------------
 T("maa5-saanto-logaritmifunktio", "laskusaanto", "5.8 Logaritmifunktio ja -yhtälö",
   "Logaritmifunktio on eksponenttifunktion käänteisfunktio, joten niiden "
   "määrittely- ja arvojoukot vaihtavat paikkaa. Eksponenttifunktio on "
   "määritelty kaikilla reaaliluvuilla ja saa vain positiivisia arvoja; "
   "logaritmifunktio on määritelty vain positiivisille luvuille ja saa "
   "kaikki reaaliarvot. Kuvaajat ovat toistensa peilikuvia suoran $y = x$ "
   "suhteen.",
   [oikea(kaava=r"x > 0, \quad f(x) \in \mathbb{R}"),
    vaara("Määrittely- ja arvojoukko ovat toisin päin. Tämä kuvaa eksponenttifunktiota, ei logaritmifunktiota.", kaava=r"x \in \mathbb{R}, \quad f(x) > 0"),
    vaara("Logaritmi saa myös negatiivisia arvoja: $\\lg 0{,}1 = -1$. Rajoitus koskee määrittelyjoukkoa, ei arvojoukkoa.", kaava=r"x > 0, \quad f(x) > 0"),
    vaara("Logaritmia ei ole määritelty negatiivisille luvuille eikä nollalle, joten määrittelyjoukko ei ole koko reaalilukujen joukko.", kaava=r"x \in \mathbb{R}, \quad f(x) \in \mathbb{R}")],
   kysymys="Mitkä ovat logaritmifunktion $f(x) = \\log_a x$ määrittely- ja arvojoukko?",
   saanto="logaritmifunktio"),

 T("maa5-valivaihe-logyhtalo", "valivaihe", "5.8 Logaritmifunktio ja -yhtälö",
   "Kun molemmilla puolilla on samankantainen logaritmi, sisällöt voidaan "
   "asettaa yhtä suuriksi: $\\log_a f(x) = \\log_a g(x) \\Leftrightarrow "
   "f(x) = g(x)$. Tässä $2x - 1 = x + 4$, josta $x = 5$. Vaihe on sallittu, "
   "koska logaritmifunktio on aidosti kasvava eikä saa samaa arvoa kahdesti. "
   "Ratkaisu on silti tarkistettava: molempien sisältöjen on oltava "
   "positiivisia, ja $x = 5$ antaa $9$ ja $9$, joten se kelpaa.",
   [oikea(kaava=r"2x - 1 = x + 4 \ \Rightarrow\ x = 5"),
    vaara("Logaritmeja ei vähennetä pois vaan sisällöt asetetaan yhtä suuriksi. Tämä lauseke on osamäärän logaritmi, mikä ei auta eteenpäin.", kaava=r"\log_a \frac{2x-1}{x+4} = 0"),
    vaara("Lukuja ei lasketa yhteen vaan yhtälö ratkaistaan. Logaritmien poistaminen ei tarkoita sisältöjen summaamista.", kaava=r"(2x-1) + (x+4) = 0"),
    vaara("Kantaluku ei siirry kertoimeksi. Logaritmin poisto perustuu funktion injektiivisyyteen, ei kantalukuun.", kaava=r"a(2x-1) = a(x+4)")],
   kysymys="Mikä on seuraava vaihe yhtälössä $\\log_a(2x-1) = \\log_a(x+4)$?",
   saanto="logaritmiyhtalo"),

 T("maa5-ehto-logyhtalo", "maarittelyehto", "5.8 Logaritmifunktio ja -yhtälö",
   "Logaritmiyhtälössä on aina kirjoitettava määrittelyehdot: jokaisen "
   "logaritmin sisällön on oltava aidosti positiivinen. Ehdot kirjoitetaan "
   "ennen ratkaisemista ja ratkaisut tarkistetaan niitä vasten lopuksi. "
   "Syy on käytännöllinen: yhtälön muokkaaminen voi tuottaa ratkaisuja, "
   "jotka eivät kelpaa alkuperäiseen yhtälöön. Esimerkiksi "
   "$\\ln x + \\ln(x-3) = \\ln 4$ johtaa toisen asteen yhtälöön, jonka "
   "toinen juuri on negatiivinen eikä siis kelpaa.",
   [oikea(kaava=r"f(x) > 0 \text{ ja } g(x) > 0"),
    vaara("Nolla ei kelpaa logaritmin sisällöksi, joten ehdon on oltava aito epäyhtälö.", kaava=r"f(x) \geq 0 \text{ ja } g(x) \geq 0"),
    vaara("Kummankin sisällön on oltava positiivinen, ei vain toisen. Yksikin negatiivinen tekee yhtälöstä määrittelemättömän.", kaava=r"f(x) > 0"),
    vaara("Ehto koskee logaritmien sisältöjä erikseen, ei niiden tuloa. Kahden negatiivisen tulo olisi positiivinen, vaikka kumpikaan logaritmi ei olisi määritelty.", kaava=r"f(x) \cdot g(x) > 0")],
   kysymys="Mitkä määrittelyehdot yhtälölle $\\log_a f(x) = \\log_a g(x)$ on kirjoitettava?",
   saanto="logaritmiyhtalo"),

 T("maa5-perustelu-valeratkaisu", "perustelu", "5.8 Logaritmifunktio ja -yhtälö",
   "Logaritmien yhdistäminen laajentaa yhtälön määrittelyjoukkoa. Lauseke "
   "$\\ln x + \\ln(x-3)$ vaatii, että sekä $x > 0$ että $x > 3$, kun taas "
   "yhdistetty $\\ln(x(x-3))$ on määritelty myös silloin kun molemmat "
   "tekijät ovat negatiivisia – esimerkiksi $x = -1$. Yhdistäminen siis "
   "tuottaa ratkaisuja, jotka eivät kelpaa alkuperäiseen yhtälöön. Siksi "
   "määrittelyehdot kirjoitetaan alkuperäisestä muodosta ja ratkaisut "
   "tarkistetaan niitä vasten.",
   [oikea(teksti="Logaritmien yhdistäminen laajentaa määrittelyjoukkoa, joten osa ratkaisuista ei kelpaa alkuperäiseen yhtälöön."),
    vaara("Kyse ei ole laskuvirheestä. Toisen asteen yhtälö ratkeaa oikein – ongelma on siinä, ettei molempia juuria voi hyväksyä.", teksti="Toisen asteen yhtälön ratkaisemisessa on tapahtunut virhe."),
    vaara("Logaritmiyhtälöllä voi hyvin olla kaksi kelvollista ratkaisua. Määrittelyehdot ratkaisevat tapauskohtaisesti, montako kelpaa.", teksti="Logaritmiyhtälöllä voi olla vain yksi ratkaisu."),
    vaara("Negatiivinen ratkaisu voi olla kelvollinen, jos logaritmien sisällöt ovat silti positiivisia – esimerkiksi $\\ln(x+5)$ sallii arvon $x = -1$.", teksti="Logaritmiyhtälön ratkaisu ei voi olla negatiivinen.")],
   kysymys="Miksi logaritmiyhtälöstä saatu ratkaisu voi osoittautua valeratkaisuksi?",
   saanto="logaritmiyhtalo"),

 M("maa5-miten-logaritmi", "5.8 Logaritmifunktio ja -yhtälö",
   "Ratkaise yhtälö $\\ln x + \\ln(x-3) = \\ln 4$.",
   "Ensin määrittelyehdot alkuperäisestä muodosta: $x > 0$ ja $x - 3 > 0$, "
   "joten $x > 3$. Sitten vasen puoli yhdistetään tulon säännöllä muotoon "
   "$\\ln(x(x-3)) = \\ln 4$, josta sisällöt yhtä suuriksi: "
   "$x^2 - 3x - 4 = 0$. Juuret ovat $x = 4$ ja $x = -1$. Ehto $x > 3$ "
   "karsii jälkimmäisen, joten ainoa ratkaisu on $x = 4$. Jos ehtoja ei "
   "olisi kirjoitettu, mukaan olisi jäänyt valeratkaisu.",
   [oikea(teksti="Kirjoita määrittelyehdot, yhdistä vasen puoli tulon logaritmiksi ja tarkista ratkaisut ehtoja vasten."),
    vaara("Ilman määrittelyehtoja mukaan jää $x = -1$, jolla $\\ln x$ ei ole määritelty. Yhdistäminen piilottaa tämän, koska $\\ln(x(x-3))$ on määritelty myös negatiivisella $x$:llä.", teksti="Yhdistä logaritmit ja ratkaise syntyvä toisen asteen yhtälö."),
    vaara("Logaritmien summa on tulon logaritmi, ei summan. Tämä sekoittaa säännön $\\log(xy) = \\log x + \\log y$ toisin päin.", teksti="Kirjoita vasen puoli muotoon $\\ln(x + x - 3)$."),
    vaara("Eksponenttifunktio ei jakaudu summan yli: $e^{a+b} = e^a \\cdot e^b$, ei $e^a + e^b$. Termeittäin korottaminen antaisi väärän yhtälön.", teksti="Korota $e$:n potenssiin kumpikin termi erikseen.")],
   saanto="logaritmiyhtalo"),
]
