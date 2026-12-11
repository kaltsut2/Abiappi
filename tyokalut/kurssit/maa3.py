# -*- coding: utf-8 -*-
"""MAA3 Geometria (2 op)."""
from .apu import S, K, V, H, L, E, T, M, oikea, vaara

LUKU = {"otsikko": "MAA3 Geometria", "alaluvut": [
 {"otsikko": "3.1 Yhdenmuotoisuus ja yhtenevyys", "sisalto": [
   K("Yhdenmuotoisissa kuvioissa vastinkulmat ovat yhtä suuret ja vastinsivujen suhde on vakio. Yhtenevissä kuvioissa myös sivut ovat yhtä pitkät."),
   S("yhdenmuotoisuus", "Yhdenmuotoisuussuhde", r"k = \frac{a'}{a} = \frac{b'}{b} = \frac{c'}{c}",
     selitys="Kaikkien vastinsivujen suhde on sama luku $k$."),
   S("yhdenmuotoisuus-ala", "Pinta-alojen suhde", r"\frac{A'}{A} = k^2",
     selitys="Pinta-ala kasvaa suhteen neliössä."),
   S("yhdenmuotoisuus-tilavuus", "Tilavuuksien suhde", r"\frac{V'}{V} = k^3",
     selitys="Tilavuus kasvaa suhteen kuutiossa.",
     viittaa=["tilavuusintegraali"]),
   H("Tämä on kokeiden klassikko: jos mitat kaksinkertaistuvat, pinta-ala nelinkertaistuu ja tilavuus kahdeksankertaistuu."),
 ]},
 {"otsikko": "3.2 Kolmion perusteet", "sisalto": [
   S("kulmien-summa", "Kolmion kulmien summa", r"\alpha + \beta + \gamma = 180^{\circ}"),
   S("kolmion-ala", "Kolmion pinta-ala", r"A = \frac{ah}{2} = \frac{1}{2} ab \sin \gamma",
     selitys="Jälkimmäinen muoto toimii, kun tiedetään kaksi sivua ja niiden välinen kulma.",
     viittaa=["ristitulo-pituus"]),
   S("pythagoras", "Pythagoraan lause", r"a^2 + b^2 = c^2",
     selitys="Vain suorakulmaisessa kolmiossa. $a$ ja $b$ ovat kateetit, $c$ hypotenuusa.",
     viittaa=["janan-pituus", "pisteiden-etaisyys-3d", "ympyrakartio"]),
   S("heron", "Heronin kaava",
     r"A = \sqrt{p(p-a)(p-b)(p-c)}", r"p = \frac{a+b+c}{2}",
     "Pinta-ala pelkistä sivujen pituuksista."),
   H("Pythagoraan lause pätee vain suorakulmaisessa kolmiossa. Muissa tarvitaan kosinilausetta."),
 ]},
 {"otsikko": "3.3 Sini- ja kosinilause", "sisalto": [
   S("sinilause", "Sinilause",
     r"\frac{a}{\sin \alpha} = \frac{b}{\sin \beta} = \frac{c}{\sin \gamma}",
     selitys="Sivu ja sen vastaisen kulman sini ovat samassa suhteessa."),
   S("kosinilause", "Kosinilause", r"c^2 = a^2 + b^2 - 2ab \cos \gamma",
     selitys="Pythagoraan lauseen yleistys: kun $\\gamma = 90^{\\circ}$, kosinitermi häviää.",
     viittaa=["pistetulo-kulma"]),
   V("Kumpaa käytetään"),
   L("Sinilause: tiedossa kaksi kulmaa ja yksi sivu, tai kaksi sivua ja toisen vastainen kulma",
     "Kosinilause: tiedossa kolme sivua, tai kaksi sivua ja niiden välinen kulma"),
   H("Sinilauseessa on kaksi ratkaisua, kun tunnettu kulma on terävä ja sen vastainen sivu lyhyempi. Tarkista aina, mahtuuko toinen ratkaisu kolmioon."),
 ]},
 {"otsikko": "3.4 Monikulmiot", "sisalto": [
   S("monikulmion-kulmasumma", "Kulmien summa", r"(n-2) \cdot 180^{\circ}",
     r"n \geq 3", "Monikulmio jakautuu $n-2$ kolmioon."),
   S("saannollinen-kulma", "Säännöllisen monikulmion kulma",
     r"\frac{(n-2) \cdot 180^{\circ}}{n}"),
   S("nelikulmion-ala", "Nelikulmion pinta-ala", r"A = \frac{1}{2} d_1 d_2 \sin \delta",
     selitys="$d_1$ ja $d_2$ ovat lävistäjät ja $\\delta$ niiden välinen kulma."),
   S("suorakulmion-ala", "Suorakulmio", r"A = ab", selitys="Lävistäjä $d = \\sqrt{a^2+b^2}$."),
   S("nelion-ala", "Neliö", r"A = a^2", selitys="Lävistäjä $d = a\\sqrt{2}$."),
 ]},
 {"otsikko": "3.5 Ympyrä ja sen osat", "sisalto": [
   S("ympyran-ala", "Ympyrän pinta-ala", r"A = \pi r^2",
     viittaa=["ympyra-keskipiste"]),
   S("ympyran-piiri", "Kehän pituus eli piiri", r"p = 2\pi r"),
   S("sektorin-kaari", "Sektorin kaaren pituus", r"b = \frac{\alpha}{360^{\circ}} \cdot 2\pi r"),
   S("sektorin-ala", "Sektorin pinta-ala",
     r"A = \frac{\alpha}{360^{\circ}} \cdot \pi r^2 = \frac{br}{2}"),
   S("segmentin-ala", "Segmentin pinta-ala",
     selitys="Kun $0^{\\circ} < \\alpha < 180^{\\circ}$, segmentti on sektorin pinta-ala miinus keskuskolmion pinta-ala."),
   H("Osuus $\\frac{\\alpha}{360^{\\circ}}$ on sama sekä kaarelle että sektorille – sektori on vain siivu koko ympyrästä."),
 ]},
 {"otsikko": "3.6 Ympyrään liittyvät suorat ja kulmat", "sisalto": [
   S("kehakulmalause", "Kehäkulmalause", r"\text{kehäkulma} = \frac{1}{2} \cdot \text{keskuskulma}",
     selitys="Samaa kaarta vastaavat kehäkulmat ovat yhtä suuret."),
   S("thales", "Thaleen lause", r"90^{\circ}",
     selitys="Halkaisijaa vastaava kehäkulma on suora kulma."),
   S("tangentti", "Tangentti", selitys="Tangentti sivuaa ympyrää yhdessä pisteessä ja on kohtisuorassa sivuamispisteeseen piirrettyä sädettä vastaan."),
   H("Thaleen lause on kehäkulmalauseen erikoistapaus: halkaisijan keskuskulma on $180^{\\circ}$, joten kehäkulma on puolet eli $90^{\\circ}$."),
 ]},
 {"otsikko": "3.7 Lieriö, kartio ja pallo", "sisalto": [
   V("Lieriö"),
   S("lierion-tilavuus", "Lieriön tilavuus", r"V = A_{\text{pohja}} h"),
   S("ympyralieriÖ", "Suora ympyrälieriö",
     r"V = \pi r^2 h, \quad A_{\text{vaippa}} = 2\pi r h"),
   V("Kartio"),
   S("kartion-tilavuus", "Kartion tilavuus", r"V = \frac{1}{3} A_{\text{pohja}} h",
     selitys="Kolmasosa vastaavasta lieriöstä."),
   S("ympyrakartio", "Suora ympyräkartio",
     r"V = \frac{1}{3} \pi r^2 h, \quad A_{\text{vaippa}} = \pi r s",
     selitys="$s$ on sivujana."),
   V("Pallo"),
   S("pallon-ala", "Pallon pinta-ala", r"A = 4\pi r^2"),
   S("pallon-tilavuus", "Pallon tilavuus", r"V = \frac{4}{3} \pi r^3",
     viittaa=["pyorahdyskappale"]),
   S("pallokalotti", "Pallokalotin pinta-ala", r"A = 2\pi r h", r"0 < h \leq 2r"),
   H("Kartion vaipassa käytetään sivujanaa $s$, ei korkeutta $h$. Ne liittyvät toisiinsa Pythagoraan lauseella: $s^2 = r^2 + h^2$."),
 ]},
]}


# ---------------------------------------------------------------------------
# Tehtävät
#
# Kaksi sääntöä, jotka tulivat käytöstä:
#
# 1. Samasta asiasta on useita tehtäviä. Yksi kysymys aiheesta menee oikein
#    kerran ja unohtuu; kun samaa asiaa lähestytään monesta suunnasta – mikä
#    kaava, mikä välivaihe, miksi näin, miten etenet – kuvio jää mieleen.
#
# 2. Perustelu kertoo, miksi vastaus on oikea, ei vain mikä se on. Oikein
#    vastatessa se on ainoa teksti, joka näkyy, joten sen on seisottava
#    yksin: mikä sääntö, mistä sen tunnistaa, ja miten siitä päästään
#    vastaukseen. Pelkkä säännön nimi ei riitä.
# ---------------------------------------------------------------------------

TEHTAVAT = [
 # --- 3.1 Yhdenmuotoisuus ja yhtenevyys ---------------------------------
 T("maa3-saanto-ala-suhde", "laskusaanto", "3.1 Yhdenmuotoisuus ja yhtenevyys",
   "Pinta-ala syntyy aina kahden pituuden tulona: suorakulmiossa $ab$, kolmiossa "
   "$\\frac{ah}{2}$, ympyrässä $\\pi r \\cdot r$. Kun kuvio suurennetaan suhteessa "
   "$k$, molemmat pituudet kertautuvat $k$:lla, joten tulo kertautuu $k \\cdot k = "
   "k^2$:lla. Tästä syystä kaksinkertaiset mitat nelinkertaistavat alan, eivät "
   "kaksinkertaista sitä.",
   [oikea(kaava=r"\frac{A'}{A} = k^2"),
    vaara("Tämä on pituuksien suhde. Pinta-alassa kerrotaan kaksi pituutta keskenään, joten se kasvaa nopeammin kuin yksittäinen pituus.", kaava=r"\frac{A'}{A} = k"),
    vaara("Kuutio kuuluu tilavuudelle, jossa kerrotaan kolme pituutta. Pinta-alassa niitä on kaksi.", kaava=r"\frac{A'}{A} = k^3"),
    vaara("Neliöjuuri pienentäisi suhdetta, kun $k > 1$. Suurennettaessa pinta-ala kasvaa enemmän kuin pituus, ei vähemmän.", kaava=r"\frac{A'}{A} = \sqrt{k}")],
   kysymys="Kuviot ovat yhdenmuotoiset suhteessa $k$. Mikä on pinta-alojen suhde?",
   saanto="yhdenmuotoisuus-ala"),

 T("maa3-saanto-tilavuus-suhde", "laskusaanto", "3.1 Yhdenmuotoisuus ja yhtenevyys",
   "Tilavuus on kolmen pituuden tulo: särmiössä $abc$, lieriössä pohjan ala kertaa "
   "korkeus eli taas kolme pituutta. Suurennus kertoo jokaisen niistä $k$:lla, "
   "joten tulo kertautuu $k^3$:lla. Sama idea kuin pinta-alassa, yksi ulottuvuus "
   "vain enemmän: potenssi kertoo, montako pituutta kaavassa kerrotaan.",
   [oikea(kaava=r"\frac{V'}{V} = k^3"),
    vaara("Neliö kuuluu pinta-alalle, jossa kerrotaan kaksi pituutta. Tilavuudessa niitä on kolme.", kaava=r"\frac{V'}{V} = k^2"),
    vaara("Tämä on pituuksien suhde. Tilavuus kasvaa paljon nopeammin kuin yksittäinen mitta.", kaava=r"\frac{V'}{V} = k"),
    vaara("Kolmella kertominen ja kolmanteen korottaminen ovat eri asia: $k=2$ antaisi tässä $6$, kun oikea vastaus on $8$.", kaava=r"\frac{V'}{V} = 3k")],
   kysymys="Kappaleet ovat yhdenmuotoiset suhteessa $k$. Mikä on tilavuuksien suhde?",
   saanto="yhdenmuotoisuus-tilavuus"),

 T("maa3-valivaihe-yhdenmuotoinen-sivu", "valivaihe", "3.1 Yhdenmuotoisuus ja yhtenevyys",
   "Yhdenmuotoisuus tarkoittaa, että kaikki vastinsivut ovat samassa suhteessa. "
   "Suhde selvitetään siitä sivuparista, joka tunnetaan kokonaan: $k = \\frac{12}{8} "
   "= 1{,}5$. Koska sama $k$ pätee jokaiseen vastinsivupariin, tuntematon sivu "
   "saadaan kertomalla sen vastinsivu tällä luvulla: $b' = 1{,}5 \\cdot 5 = 7{,}5$. "
   "Suunta kannattaa tarkistaa järkeilemällä: suurempi kuvio, suurempi sivu.",
   [oikea(kaava=r"k = \frac{12}{8} = 1{,}5 \quad\Rightarrow\quad b' = 1{,}5 \cdot 5 = 7{,}5"),
    vaara("Yhdenmuotoisuudessa säilyy suhde, ei erotus. Jos sivuihin lisättäisiin sama luku, kuvion muoto muuttuisi eivätkä kulmat pysyisi samoina.", kaava=r"b' = 5 + (12-8) = 9"),
    vaara("Suhde on laskettu väärinpäin. Kun haetaan suuremman kuvion sivua, kertoimen on oltava ykköstä suurempi – tämä pienentäisi sivua.", kaava=r"k = \frac{8}{12} \quad\Rightarrow\quad b' = 5 \cdot \tfrac{2}{3}"),
    vaara("Neliöön korotus kuuluu pinta-aloille. Sivu on pituus, joten siihen käytetään suhdetta $k$ sellaisenaan.", kaava=r"b' = 1{,}5^2 \cdot 5")],
   kysymys="Kolmioiden vastinsivut ovat $8$ ja $12$. Pienemmän toinen sivu on $5$. Mikä on vastinsivu suuremmassa?",
   saanto="yhdenmuotoisuus"),

 T("maa3-valivaihe-tilavuus-kasvu", "valivaihe", "3.1 Yhdenmuotoisuus ja yhtenevyys",
   "Ensin tunnistetaan suhde: kun kaikki mitat kolminkertaistuvat, $k = 3$. "
   "Tilavuuksien suhde on $k^3$, joten kerroin on $3^3 = 27$. Luvun voi tarkistaa "
   "ajattelemalla kuutiota: sivu $1$ antaa tilavuuden $1$, sivu $3$ antaa $27$. "
   "Tämä yllättää usein kokeessa, koska 27-kertaisuus kuulostaa liian suurelta "
   "kolminkertaisille mitoille.",
   [oikea(kaava=r"\frac{V'}{V} = 3^3 = 27"),
    vaara("Tämä on pinta-alan kerroin. Pinta kasvaa $9$-kertaiseksi, mutta tilavuudessa on kolmas ulottuvuus mukana.", kaava=r"3^2 = 9"),
    vaara("Tämä on pituuksien kerroin. Jos tilavuus kasvaisi samassa suhteessa kuin mitat, kuution tilavuus olisi sama kuin sen särmä.", kaava=r"3"),
    vaara("$3 \\cdot 3$ on $3^2$, ei $3^3$. Kolminkertaistuvia mittoja on kolme, joten kertoimia tarvitaan kolme.", kaava=r"3 \cdot 3 = 9")],
   kysymys="Kappaleen kaikki mitat kolminkertaistetaan. Monellako tilavuus kertautuu?",
   saanto="yhdenmuotoisuus-tilavuus"),

 T("maa3-perustelu-yhdenmuotoisuus", "perustelu", "3.1 Yhdenmuotoisuus ja yhtenevyys",
   "Kysymys on perustelusta, eli siitä mihin sääntöön vedotaan. Oikea vetoaa "
   "yhdenmuotoisten kuvioiden pinta-alasääntöön: suhde on $k^2$. Kun mitat "
   "kaksinkertaistuvat, $k = 2$ ja $k^2 = 4$, mistä nelinkertaistuminen seuraa. "
   "Sääntö itse tulee siitä, että pinta-ala on kahden pituuden tulo ja molemmat "
   "pituudet kertautuvat $k$:lla.",
   [oikea(teksti="Yhdenmuotoisten kuvioiden pinta-alojen suhde on $k^2$."),
    vaara("Tämä pätisi vain pituuksiin. Jos pinta-ala kasvaisi suhteessa $k$, kaksinkertaiset mitat kaksinkertaistaisivat alan – mutta jo paperiarkkia katsomalla näkee, ettei näin ole.", teksti="Pinta-alojen suhde on sama kuin sivujen suhde $k$."),
    vaara("Kuutio koskee tilavuuksia. Kaksinkertaiset mitat kahdeksankertaistaisivat tilavuuden, mutta kysymys koskee pinta-alaa.", teksti="Pinta-alojen suhde on $k^3$."),
    vaara("Sääntö on riippumaton muodosta: se pätee kolmiolle, ympyrälle ja mille tahansa kuviolle, koska pinta-ala on aina kahden pituuden tulo.", teksti="Suhde riippuu kuvion muodosta.")],
   kysymys="Kuvion kaikki mitat kaksinkertaistetaan. Millä perustellaan, että pinta-ala nelinkertaistuu?",
   saanto="yhdenmuotoisuus-ala"),

 T("maa3-perustelu-yhtenevyys", "perustelu", "3.1 Yhdenmuotoisuus ja yhtenevyys",
   "Yhdenmuotoisuus vaatii, että vastinkulmat ovat yhtä suuret ja vastinsivut "
   "samassa suhteessa $k$. Yhtenevyys on tämän erikoistapaus, jossa $k = 1$: "
   "silloin vastinsivut eivät ole vain verrannollisia vaan yhtä pitkät, ja "
   "kuviot ovat samaa kokoa. Kaikki yhtenevät kuviot ovat siis yhdenmuotoisia, "
   "muttei toisinpäin.",
   [oikea(teksti="Yhtenevissä kuvioissa suhde on $k = 1$, joten vastinsivut ovat yhtä pitkät."),
    vaara("Vastinkulmien yhtäsuuruus kuuluu jo yhdenmuotoisuuteen, joten se ei erota näitä kahta. Kaikilla yhdenmuotoisilla kuvioilla on samat kulmat koosta riippumatta.", teksti="Vastinkulmat ovat yhtä suuret."),
    vaara("Sama pinta-ala ei takaa samaa muotoa: $2 \\times 8$ -suorakulmiolla ja $4 \\times 4$ -neliöllä on sama ala, mutta ne eivät ole edes yhdenmuotoisia.", teksti="Pinta-alat ovat yhtä suuret."),
    vaara("Asento ei vaikuta: kierretty tai peilattu kuvio on yhä yhtenevä alkuperäisen kanssa, koska mitat eivät muutu.", teksti="Kuviot ovat samassa asennossa.")],
   kysymys="Mikä erottaa yhtenevät kuviot pelkästään yhdenmuotoisista?",
   saanto="yhdenmuotoisuus"),

 M("maa3-miten-varjo", "3.1 Yhdenmuotoisuus ja yhtenevyys",
   "Kaksi metriä pitkä keppi heittää 1,5 metrin varjon. Samaan aikaan tornin varjo on 18 metriä. Kuinka korkea torni on?",
   "Aurinko on niin kaukana, että sen säteet osuvat kumpaankin kohteeseen samassa "
   "kulmassa. Keppi varjoineen ja torni varjoineen muodostavat siis kolmiot, joilla "
   "on samat kulmat – ja samat kulmat tarkoittaa yhdenmuotoisuutta. Silloin "
   "korkeuden ja varjon suhde on kummassakin sama, mistä saadaan verranto "
   "$\\frac{2}{1{,}5} = \\frac{h}{18}$ ja siitä $h = 24$ metriä.",
   [oikea(teksti="Merkitse verranto $\\frac{2}{1{,}5} = \\frac{h}{18}$ ja ratkaise $h$."),
    vaara("Pythagoraan lause laskisi auringonsäteen pituuden eli kolmion hypotenuusan. Tehtävässä kysytään pystysuoraa korkeutta, joka on kateetti, ja se saadaan yhdenmuotoisuudesta ilman hypotenuusaa.", teksti="Käytä Pythagoraan lausetta kepin ja varjon pituuksiin."),
    vaara("Yhdenmuotoisuudessa säilyy suhde, ei erotus. Jos varjo pitenee 12-kertaiseksi, myös kohde on 12-kertainen – erotuksen lisääminen antaisi aivan liian pienen tornin.", teksti="Laske erotus $18 - 1{,}5$ ja lisää se kepin pituuteen."),
    vaara("Sinilause tarvitsisi tunnetun kulman, mutta auringon korkeuskulmaa ei ole annettu. Yhdenmuotoisuus ratkaisee tehtävän ilman sitä.", teksti="Käytä sinilausetta auringon kulman avulla.")],
   saanto="yhdenmuotoisuus"),

 # --- 3.2 Kolmion perusteet ---------------------------------------------
 T("maa3-saanto-ala-sivut-kulma", "laskusaanto", "3.2 Kolmion perusteet",
   "Peruskaava $A = \\frac{ah}{2}$ vaatii korkeuden, jota ei tässä ole. Korkeus "
   "saadaan kuitenkin kulmasta: jos $b$ on kanta ja $\\gamma$ sivujen $a$ ja $b$ "
   "välinen kulma, niin korkeus on $h = a \\sin \\gamma$. Sijoitus antaa "
   "$A = \\frac{1}{2} ab \\sin \\gamma$. Kaava on siis sama peruskaava, jossa "
   "korkeus on korvattu sillä, mitä tiedetään.",
   [oikea(kaava=r"A = \frac{1}{2} ab \sin \gamma"),
    vaara("Korkeutta $h$ ei ole annettu eikä se ole mikään kolmion sivuista. Juuri siksi kulmasta johdettu sinimuoto tarvitaan.", kaava=r"A = \frac{ah}{2}"),
    vaara("Heronin kaava tarvitsee kaikki kolme sivua. Tässä tunnetaan kaksi sivua ja kulma, joten kolmas sivu olisi laskettava ensin kosinilauseella – turha mutka.", kaava=r"A = \sqrt{p(p-a)(p-b)(p-c)}"),
    vaara("Korkeus on kulman vastainen kateetti, joten siihen tulee sini. Kosini antaisi kannan suuntaisen osuuden, eikä suorakulmaisessa kolmiossa $\\gamma = 90^{\\circ}$ edes tuottaisi oikeaa alaa: $\\cos 90^{\\circ} = 0$.", kaava=r"A = \frac{1}{2} ab \cos \gamma")],
   kysymys="Tunnetaan sivut $a$ ja $b$ sekä niiden välinen kulma $\\gamma$. Millä lasketaan pinta-ala?",
   saanto="kolmion-ala"),

 T("maa3-saanto-heron", "laskusaanto", "3.2 Kolmion perusteet",
   "Kun kulmia ei tunneta lainkaan, sinimuotoa ei voi käyttää eikä korkeutta "
   "tiedetä. Heronin kaava on tehty juuri tähän: se antaa alan pelkistä sivujen "
   "pituuksista. Ensin lasketaan puolipiiri $p = \\frac{a+b+c}{2}$, sitten "
   "$A = \\sqrt{p(p-a)(p-b)(p-c)}$. Tunnusmerkki kokeessa: kolme sivua annettu, "
   "ei yhtään kulmaa, ja kysytään pinta-alaa.",
   [oikea(kaava=r"A = \sqrt{p(p-a)(p-b)(p-c)}"),
    vaara("Sinimuoto tarvitsee kulman, eikä yhtään kulmaa ole annettu. Kulman voisi toki laskea kosinilauseella ensin, mutta Heron antaa vastauksen suoraan.", kaava=r"A = \frac{1}{2} ab \sin \gamma"),
    vaara("Korkeus ei ole mikään annetuista sivuista, ellei kolmio satu olemaan suorakulmainen. Sivuista ei siis voi lukea korkeutta suoraan.", kaava=r"A = \frac{ah}{2}"),
    vaara("Tämä on kosinilause, ja se antaa sivun tai kulman – ei pinta-alaa. Yksiköistäkin sen näkee: oikea puoli on pituuden neliö, ei ala.", kaava=r"A = a^2+b^2-2ab\cos\gamma")],
   kysymys="Kolmiosta tunnetaan vain kolme sivua. Millä lasketaan pinta-ala?",
   saanto="heron"),

 T("maa3-valivaihe-pythagoras-kateetti", "valivaihe", "3.2 Kolmion perusteet",
   "Pythagoraan lauseessa $a^2 + b^2 = c^2$ hypotenuusa $c$ on yksin yhtälön "
   "toisella puolella, ja se on aina pisin sivu. Kun hypotenuusa tunnetaan ja "
   "haetaan kateettia, yhtälö ratkaistaan muotoon $b^2 = c^2 - a^2$, siis "
   "vähentämällä. Tässä $b = \\sqrt{13^2 - 5^2} = \\sqrt{169 - 25} = \\sqrt{144} "
   "= 12$. Tarkista lopuksi, että tulos on hypotenuusaa pienempi – muuten "
   "vähennys meni väärinpäin.",
   [oikea(kaava=r"b = \sqrt{13^2 - 5^2} = \sqrt{144} = 12"),
    vaara("Yhteenlasku antaa hypotenuusan kateeteista. Tässä hypotenuusa on jo tiedossa, ja tulos $\\sqrt{194} \\approx 13{,}9$ olisi hypotenuusaa pidempi, mikä on mahdotonta.", kaava=r"b = \sqrt{13^2 + 5^2}"),
    vaara("Neliöiden erotus ei ole sama kuin lukujen erotus: $\\sqrt{169-25} = 12$, kun taas $13-5 = 8$. Juuren alta ei voi ottaa lukuja ulos yksitellen.", kaava=r"b = 13 - 5 = 8"),
    vaara("Järjestys on väärin päin: $25 - 169$ on negatiivinen, eikä negatiivisesta luvusta saa neliöjuurta. Hypotenuusan neliö on aina suurempi.", kaava=r"b = \sqrt{5^2 - 13^2}")],
   kysymys="Suorakulmaisen kolmion hypotenuusa on $13$ ja toinen kateetti $5$. Mikä on toinen kateetti?",
   saanto="pythagoras"),

 T("maa3-valivaihe-kolmas-kulma", "valivaihe", "3.2 Kolmion perusteet",
   "Jokaisen kolmion kulmien summa on $180^{\\circ}$ riippumatta kolmion muodosta. "
   "Kun kaksi kulmaa tunnetaan, kolmas on se, mikä summasta jää jäljelle: "
   "$\\gamma = 180^{\\circ} - 47^{\\circ} - 61^{\\circ} = 72^{\\circ}$. Tarkistus "
   "käy yhteenlaskulla: $47 + 61 + 72 = 180$.",
   [oikea(kaava=r"\gamma = 180^{\circ} - 47^{\circ} - 61^{\circ} = 72^{\circ}"),
    vaara("$360^{\\circ}$ on nelikulmion kulmasumma tai täysi kierros. Kolmiossa summa on puolet siitä, ja $252^{\\circ}$ olisi yksinään jo suurempi kuin koko kolmion kulmasumma.", kaava=r"\gamma = 360^{\circ} - 47^{\circ} - 61^{\circ}"),
    vaara("Tämä on kahden tunnetun kulman summa, ei kolmas kulma. Kolmas saadaan vähentämällä tämä luku $180^{\\circ}$:sta.", kaava=r"\gamma = 47^{\circ} + 61^{\circ} = 108^{\circ}"),
    vaara("Tehtävässä ei kerrota, että kolmio olisi suorakulmainen, eikä kummankaan annetun kulman tarvitse liittyä suoraan kulmaan. Kulmasumma $180^{\\circ}$ pätee silti aina.", kaava=r"\gamma = 90^{\circ} - 47^{\circ}")],
   kysymys="Kolmion kaksi kulmaa ovat $47^{\\circ}$ ja $61^{\\circ}$. Mikä on kolmas?",
   saanto="kulmien-summa"),

 T("maa3-ehto-kolmioepayhtalo", "maarittelyehto", "3.2 Kolmion perusteet",
   "Ajattele kahta lyhyempää sivua saranoituna pisimmän sivun päihin. Jotta ne "
   "kohtaisivat jossain, niiden yhteispituuden on ylitettävä pisin sivu. Ehto on "
   "siis $a + b > c$, kun $c$ on pisin. Jos $a + b = c$, sivut asettuvat suoraksi "
   "janaksi eikä kolmiota synny; jos $a + b < c$, ne eivät ylety toisiinsa "
   "lainkaan. Kokeessa tämä tulee vastaan, kun kysytään voiko kolmio olla olemassa.",
   [oikea(kaava=r"a + b > c"),
    vaara("Yhtäsuuruudella sivut asettuvat samalle suoralle: kolmio litistyy janaksi, jonka pinta-ala on nolla. Siksi ehdossa on aito epäyhtälö.", kaava=r"a + b = c"),
    vaara("Tämä kuvaa tasasivuista kolmiota, joka on vain yksi erikoistapaus. Kolmion sivut saavat olla keskenään eri pituisia, kunhan kaksi lyhyintä yhdessä ylittävät pisimmän.", kaava=r"a = b = c"),
    vaara("Pythagoras kertoo, onko kolmio suorakulmainen, ei sitä onko kolmiota olemassa. Esimerkiksi sivut $4$, $5$ ja $6$ muodostavat kelvollisen kolmion, vaikka $4^2+5^2 \\neq 6^2$.", kaava=r"a^2 + b^2 = c^2")],
   kysymys="Milloin pituuksista $a$, $b$ ja $c$ voi muodostaa kolmion, kun $c$ on pisin?",
   saanto="kulmien-summa"),

 T("maa3-perustelu-pythagoras-rajaus", "perustelu", "3.2 Kolmion perusteet",
   "Kosinilause $c^2 = a^2 + b^2 - 2ab\\cos\\gamma$ pätee kaikissa kolmioissa. "
   "Kun $\\gamma = 90^{\\circ}$, niin $\\cos 90^{\\circ} = 0$, jolloin viimeinen "
   "termi häviää ja jäljelle jää $c^2 = a^2 + b^2$. Pythagoras on siis "
   "kosinilauseen erikoistapaus, ja juuri termi $-2ab\\cos\\gamma$ on se, mikä "
   "muissa kolmioissa korjaa eron. Tylpässä kulmassa kosini on negatiivinen, "
   "jolloin $c^2$ on suurempi kuin $a^2+b^2$.",
   [oikea(teksti="Kosinilauseessa $c^2 = a^2+b^2-2ab\\cos\\gamma$ termi $\\cos 90^{\\circ} = 0$, jolloin jäljelle jää Pythagoras."),
    vaara("Kulmasumma koskee kulmia, eikä siitä seuraa mitään sivujen neliöiden välisestä yhteydestä. Se pätee myös kaikissa kolmioissa, joten se ei voi selittää miksi Pythagoras ei päde.", teksti="Kolmion kulmien summa on $180^{\\circ}$."),
    vaara("Pinta-alan kaava kertoo alasta, ei sivujen neliöiden summasta. Se ei myöskään erottele suorakulmaista kolmiota muista.", teksti="Pinta-ala on $\\frac{1}{2}ab\\sin\\gamma$."),
    vaara("Yhdenmuotoisuus vertaa kahta eri kuviota keskenään. Tässä kysymys koskee yhden kolmion omien sivujen suhdetta toisiinsa.", teksti="Yhdenmuotoisten kolmioiden vastinsivujen suhde on vakio.")],
   kysymys="Millä perustellaan, että Pythagoraan lause pätee vain suorakulmaisessa kolmiossa?",
   saanto="pythagoras"),

 M("maa3-miten-ala-kolme-sivua", "3.2 Kolmion perusteet",
   "Kolmion sivut ovat 6, 8 ja 11. Määritä kolmion pinta-ala.",
   "Tunnusmerkit: kolme sivua annettu, ei yhtään kulmaa, kysytään pinta-alaa. "
   "Tämä on Heronin kaavan tilanne. Puolipiiri on $p = \\frac{6+8+11}{2} = 12{,}5$, "
   "jolloin $A = \\sqrt{12{,}5 \\cdot 6{,}5 \\cdot 4{,}5 \\cdot 1{,}5}$. Huomaa "
   "myös, ettei kolmio ole suorakulmainen: $6^2 + 8^2 = 100$, mutta $11^2 = 121$. "
   "Jos luku olisi ollut $10$, kolmio olisi suorakulmainen ja ala saataisiin "
   "suoraan kateeteista.",
   [oikea(teksti="Laske puolipiiri $p = \\frac{6+8+11}{2}$ ja sijoita Heronin kaavaan."),
    vaara("Sinimuoto tarvitsee kulman, eikä yhtään kulmaa ole annettu. Kulman saisi kosinilauseella, mutta se on turha välivaihe kun Heron antaa alan suoraan sivuista.", teksti="Käytä kaavaa $A = \\frac{1}{2}ab\\sin\\gamma$."),
    vaara("Tämä olettaisi kolmion suorakulmaiseksi, jolloin 6 ja 8 olisivat kateetteja. Pythagoras ei kuitenkaan toteudu: $6^2+8^2 = 100 \\neq 121 = 11^2$, joten kulma ei ole suora eikä 6 ole korkeus.", teksti="Käytä kaavaa $A = \\frac{ah}{2}$ kateeteilla 6 ja 8."),
    vaara("Kosinilause toimisi ja antaisi kulman, jolla ala laskettaisiin sinimuodolla. Lopputulos olisi oikea, mutta tie on pitkä: kaikkien kolmen kulman laskeminen on turhaa työtä, kun yksikin riittäisi ja Heron ei tarvitse yhtään.", teksti="Ratkaise ensin kaikki kolme kulmaa kosinilauseella.")],
   saanto="heron"),

 # --- 3.3 Sini- ja kosinilause ------------------------------------------
 T("maa3-saanto-kosini", "laskusaanto", "3.3 Sini- ja kosinilause",
   "Kosinilause $c^2 = a^2 + b^2 - 2ab\\cos\\gamma$ sitoo yhteen kolme sivua ja "
   "yhden kulman. Kulma $\\gamma$ on nimenomaan sivujen $a$ ja $b$ välissä, ja "
   "ratkaistava sivu $c$ on sitä vastapäätä. Tilanne tunnistetaan siitä, että "
   "tiedossa on kaksi sivua ja niiden väliin jäävä kulma – sinilause ei tähän "
   "pysty, koska siinä tarvittaisiin sivu ja sen vastainen kulma parina.",
   [oikea(kaava=r"c^2 = a^2 + b^2 - 2ab\cos\gamma"),
    vaara("Sinilause tarvitsee sivun ja sen vastaisen kulman parina. Tässä ainoa tunnettu kulma on sivujen välissä, ei kummankaan vastapäätä, joten paria ei synny.", kaava=r"\frac{a}{\sin \alpha} = \frac{b}{\sin \beta}"),
    vaara("Pythagoras on kosinilauseen erikoistapaus, jossa $\\gamma = 90^{\\circ}$. Mielivaltaisella kulmalla jäisi huomiotta korjaustermi $-2ab\\cos\\gamma$.", kaava=r"a^2 + b^2 = c^2"),
    vaara("Tämä antaa pinta-alan samoista lähtötiedoista. Oikeat tiedot, väärä kysymys: haussa on sivun pituus.", kaava=r"A = \frac{1}{2}ab \sin \gamma")],
   kysymys="Kolmiossa tunnetaan sivut $a$ ja $b$ sekä niiden välinen kulma $\\gamma$. Millä lasketaan sivu $c$?",
   saanto="kosinilause"),

 T("maa3-saanto-sini", "laskusaanto", "3.3 Sini- ja kosinilause",
   "Sinilause sanoo, että sivun ja sen vastaisen kulman sinin suhde on sama "
   "kaikille kolmelle sivulle. Käyttökelpoinen se on silloin, kun tiedossa on "
   "yksi täysi pari – sivu ja sen vastainen kulma – sekä yksi lisätieto. Tässä "
   "pari on $a$ ja $\\alpha$, ja koska myös $\\beta$ tunnetaan, verrannosta "
   "$\\frac{a}{\\sin\\alpha} = \\frac{b}{\\sin\\beta}$ ratkeaa $b$.",
   [oikea(kaava=r"\frac{a}{\sin \alpha} = \frac{b}{\sin \beta}"),
    vaara("Kosinilause tarvitsee kaksi sivua ja niiden välisen kulman. Tässä sivuja on tiedossa vain yksi, joten yhtälöön jäisi kaksi tuntematonta.", kaava=r"c^2 = a^2+b^2-2ab\cos\gamma"),
    vaara("Kulmasummasta saa kyllä kolmannen kulman, mutta pelkät kulmat eivät määrää sivujen pituuksia: samoilla kulmilla on äärettömän monta erikokoista yhdenmuotoista kolmiota.", kaava=r"\alpha+\beta+\gamma = 180^{\circ}"),
    vaara("Heronin kaava tarvitsee kaikki kolme sivua ja antaa pinta-alan. Tässä sivuja on yksi ja haussa on sivun pituus.", kaava=r"A = \sqrt{p(p-a)(p-b)(p-c)}")],
   kysymys="Tunnetaan $a$, $\\alpha$ ja $\\beta$. Millä lasketaan sivu $b$?", saanto="sinilause"),

 T("maa3-valivaihe-kosini-kulma", "valivaihe", "3.3 Sini- ja kosinilause",
   "Kosinilauseesta $c^2 = a^2 + b^2 - 2ab\\cos\\gamma$ ratkaistaan kulma "
   "siirtämällä termejä: ensin $2ab\\cos\\gamma = a^2 + b^2 - c^2$, sitten "
   "jakamalla $\\cos\\gamma = \\frac{a^2+b^2-c^2}{2ab}$. Kulma saadaan lopuksi "
   "käänteisfunktiolla. Huomaa merkki: osoittajaan jää miinus $c^2$, koska se "
   "siirtyi yhtälön toiselle puolelle. Jos osoittaja on negatiivinen, kosini on "
   "negatiivinen ja kulma tylppä – se on kelvollinen tulos, ei virhe.",
   [oikea(kaava=r"\cos \gamma = \frac{a^2 + b^2 - c^2}{2ab}"),
    vaara("Merkki on väärin. Kosinilauseessa $c^2$ on omalla puolellaan, joten siirrettäessä se vaihtaa merkkiä ja osoittajaan tulee miinus. Plussalla kosini voisi ylittää ykkösen, mikä on mahdotonta.", kaava=r"\cos \gamma = \frac{a^2 + b^2 + c^2}{2ab}"),
    vaara("Nimittäjästä puuttuu kakkonen. Kosinilauseen termi on $2ab\\cos\\gamma$, joten jaettaessa jakajaksi tulee koko $2ab$.", kaava=r"\cos \gamma = \frac{a^2+b^2-c^2}{ab}"),
    vaara("Tämä on sinilause, ja se tarvitsisi jo tunnetun kulman $\\alpha$. Tehtävässä tunnetaan vain sivut, joten kulmaa ei ole mistä aloittaa.", kaava=r"\sin \gamma = \frac{c \sin \alpha}{a}")],
   kysymys="Kolmion kaikki sivut tunnetaan. Mihin muotoon kosinilause ratkaistaan kulmalle $\\gamma$?",
   saanto="kosinilause"),

 T("maa3-valivaihe-sini-sivu", "valivaihe", "3.3 Sini- ja kosinilause",
   "Sinilauseen verrannosta $\\frac{a}{\\sin\\alpha} = \\frac{b}{\\sin\\beta}$ "
   "ratkaistaan $b$ kertomalla ristiin: $b \\sin\\alpha = a \\sin\\beta$, joten "
   "$b = \\frac{a\\sin\\beta}{\\sin\\alpha}$. Muistisääntö: osoittajaan tulee "
   "haettavan sivun oma kulma, nimittäjään tunnetun sivun kulma. Tuloksen voi "
   "tarkistaa järkeilemällä: suurempaa kulmaa vastaa pidempi sivu, joten jos "
   "$\\beta > \\alpha$, pitää $b$ olla suurempi kuin $a$.",
   [oikea(kaava=r"b = \frac{a \sin \beta}{\sin \alpha}"),
    vaara("Sinit ovat väärinpäin. Jokainen sivu on verrannollinen oman vastaisen kulmansa siniin, joten $b$:n kaavaan kuuluu osoittajaan $\\sin\\beta$. Tällä kaavalla suurempaa kulmaa vastaisi lyhyempi sivu.", kaava=r"b = \frac{a \sin \alpha}{\sin \beta}"),
    vaara("Sinilause on verranto, ei tulo. Sinit ovat ykköstä pienempiä lukuja, joten kertominen kutistaisi sivun aina lyhyemmäksi kuin $a$ – riippumatta kulmista.", kaava=r"b = a \sin \alpha \sin \beta"),
    vaara("Tämä on kosinilause, joka tarvitsisi kaksi sivua. Tiedossa on vain $a$, joten $c$ jäisi tuntemattomaksi.", kaava=r"b = \sqrt{a^2 + c^2 - 2ac\cos\beta}")],
   kysymys="Tunnetaan $a$, $\\alpha$ ja $\\beta$. Mihin muotoon sinilause ratkaistaan sivulle $b$?",
   saanto="sinilause"),

 T("maa3-ehto-sinilause-kaksi", "maarittelyehto", "3.3 Sini- ja kosinilause",
   "Sini saa saman arvon kulmalla $\\theta$ ja kulmalla $180^{\\circ} - \\theta$, "
   "esimerkiksi $\\sin 30^{\\circ} = \\sin 150^{\\circ} = 0{,}5$. Kun sinilauseella "
   "ratkaistaan kulma, molemmat ovat laskennallisesti kelvollisia, ja kumpikin voi "
   "johtaa oikeaan kolmioon. Näin käy, kun tunnettu kulma on terävä ja sen vastainen "
   "sivu on lyhyempi kuin toinen tunnettu sivu: sivu ikään kuin ylettyy kantaan "
   "kahdessa eri kohdassa. Tarkista aina, mahtuuko tylppä vaihtoehto kolmioon – "
   "kulmien summa ei saa ylittää $180^{\\circ}$:tta.",
   [oikea(teksti="Kun tunnettu kulma on terävä ja sen vastainen sivu on lyhyempi kuin toinen tunnettu sivu."),
    vaara("Kolme sivua on kosinilauseen tilanne. Kosini erottaa terävän ja tylpän kulman merkillään, joten ratkaisu on aina yksikäsitteinen – kaksiselitteisyys on nimenomaan sinilauseen ongelma.", teksti="Kun tunnetaan kaikki kolme sivua."),
    vaara("Kaksi kulmaa määrää kolmannen kulmasummasta, jolloin kolmion muoto on lukossa ja yksi sivu määrää koon. Kahta eri kolmiota ei voi syntyä.", teksti="Kun tunnetaan kaksi kulmaa ja yksi sivu."),
    vaara("Kolmiossa voi olla korkeintaan yksi tylppä kulma. Jos tunnettu kulma on jo tylppä, toinen ei voi olla sitä, joten vaihtoehtoinen ratkaisu karsiutuu heti.", teksti="Kun tunnettu kulma on tylppä.")],
   kysymys="Milloin sinilause voi antaa kaksi kelvollista kolmiota?",
   saanto="sinilause"),

 M("maa3-miten-kolmio", "3.3 Sini- ja kosinilause",
   "Kolmion sivujen pituudet ovat 5, 7 ja 9. Määritä kolmion suurin kulma.",
   "Kolme sivua tunnetaan ja kulma haetaan: tämä on kosinilauseen tilanne, koska "
   "sinilause vaatisi jonkin kulman jo valmiiksi. Suurin kulma on aina pisimmän "
   "sivun vastainen, tässä siis sivun $9$ vastainen. Sijoitetaan $9^2 = 5^2 + 7^2 "
   "- 2 \\cdot 5 \\cdot 7 \\cos\\gamma$, josta $\\cos\\gamma = \\frac{25+49-81}{70} "
   "= -\\frac{7}{70}$. Negatiivinen kosini kertoo, että kulma on tylppä – juuri "
   "sitä suurimmalta kulmalta voi odottaakin.",
   [oikea(teksti="Käytä kosinilausetta ja ratkaise pisintä sivua vastaava kulma."),
    vaara("Sinilause tarvitsee sivun ja sen vastaisen kulman parina, mutta yhtään kulmaa ei ole annettu. Ensimmäinen kulma on saatava kosinilauseella.", teksti="Käytä sinilausetta."),
    vaara("Pythagoras pätee vain suorakulmaisessa kolmiossa. Tässä $5^2 + 7^2 = 74$, mutta $9^2 = 81$, joten suurin kulma on tylppä eikä suora.", teksti="Käytä Pythagoraan lausetta."),
    vaara("Heron antaa pinta-alan. Alasta pääsisi kulmaan kiertotietä kaavalla $A = \\frac{1}{2}ab\\sin\\gamma$, mutta sini ei erota terävää ja tylppää kulmaa toisistaan – juuri tässä tehtävässä se johtaisi väärään vastaukseen.", teksti="Laske pinta-ala Heronin kaavalla ja päättele kulma siitä.")],
   saanto="kosinilause"),

 M("maa3-miten-kaksi-kulmaa", "3.3 Sini- ja kosinilause",
   "Kolmion kulmat ovat 40° ja 75°, ja niiden välinen sivu on 9. Määritä lyhin sivu.",
   "Kaksi kulmaa ja yksi sivu: kolmas kulma saadaan kulmasummasta, "
   "$180^{\\circ} - 40^{\\circ} - 75^{\\circ} = 65^{\\circ}$. Annettu sivu on "
   "kulmien $40^{\\circ}$ ja $75^{\\circ}$ välissä, joten se on kulman "
   "$65^{\\circ}$ vastainen – nyt on täysi pari ja sinilause toimii. Lyhin sivu on "
   "pienimmän kulman vastainen, koska sivut ja kulmat kasvavat yhdessä: tässä "
   "siis kulman $40^{\\circ}$ vastainen sivu.",
   [oikea(teksti="Laske kolmas kulma kulmasummasta ja käytä sitten sinilausetta pienimmän kulman vastaiseen sivuun."),
    vaara("Kosinilause tarvitsee kaksi sivua ja niiden välisen kulman. Tässä sivuja on annettu vain yksi, joten yhtälöön jäisi kaksi tuntematonta sivua.", teksti="Käytä kosinilausetta annettuun sivuun ja kulmaan."),
    vaara("Pythagoras edellyttää suoraa kulmaa. Kulmat ovat $40^{\\circ}$, $75^{\\circ}$ ja $65^{\\circ}$, joten yhtään suoraa kulmaa ei ole.", teksti="Käytä Pythagoraan lausetta."),
    vaara("Menetelmä on oikea mutta kohde väärä: suurimman kulman vastainen sivu on pisin, ei lyhin. Sivujen ja kulmien suuruusjärjestys on sama.", teksti="Käytä sinilausetta suurimman kulman vastaiseen sivuun.")],
   saanto="sinilause"),

 # --- 3.4 Monikulmiot ----------------------------------------------------
 T("maa3-saanto-kulmasumma-n", "laskusaanto", "3.4 Monikulmiot",
   "Valitse monikulmiosta yksi kärki ja vedä siitä lävistäjät kaikkiin muihin "
   "kärkiin. Monikulmio jakautuu kolmioihin, ja niitä tulee aina $n-2$ "
   "kappaletta – nelikulmiosta kaksi, viisikulmiosta kolme. Jokainen kolmio tuo "
   "kulmasummaan $180^{\\circ}$, joten yhteensä summa on $(n-2) \\cdot "
   "180^{\\circ}$. Tarkistus: $n = 3$ antaa $180^{\\circ}$, $n = 4$ antaa "
   "$360^{\\circ}$.",
   [oikea(kaava=r"(n-2) \cdot 180^{\circ}"),
    vaara("Kolmioita syntyy $n-2$, ei $n$. Lävistäjien lähtökärki ja sen kaksi naapuria eivät tuota omaa kolmiota. Kolmiolle tämä antaisi $540^{\\circ}$, mikä on selvästi väärin.", kaava=r"n \cdot 180^{\circ}"),
    vaara("Tämä on säännöllisen monikulmion yksi kulma: kulmien summa jaettuna kulmien lukumäärällä. Kysymys koskee koko summaa.", kaava=r"\frac{(n-2) \cdot 180^{\circ}}{n}"),
    vaara("$360^{\\circ}$ on nelikulmion kulmasumma ja myös minkä tahansa monikulmion ulkokulmien summa. Sisäkulmien summa sen sijaan kasvaa sivuluvun mukana.", kaava=r"360^{\circ}")],
   kysymys="Mikä on $n$-kulmion kulmien summa?",
   saanto="monikulmion-kulmasumma"),

 T("maa3-valivaihe-saannollinen-kulma", "valivaihe", "3.4 Monikulmiot",
   "Kaksi vaihetta. Ensin kulmien summa: $(8-2) \\cdot 180^{\\circ} = "
   "1080^{\\circ}$. Säännöllisessä monikulmiossa kaikki kulmat ovat yhtä suuret, "
   "joten yksi kulma on summa jaettuna kulmien lukumäärällä: $\\frac{1080^{\\circ}}"
   "{8} = 135^{\\circ}$. Tulosta voi arvioida: mitä enemmän sivuja, sitä "
   "lähempänä kulma on $180^{\\circ}$:tta, koska monikulmio alkaa muistuttaa "
   "ympyrää.",
   [oikea(kaava=r"\frac{(8-2) \cdot 180^{\circ}}{8} = \frac{1080^{\circ}}{8} = 135^{\circ}"),
    vaara("Tämä on kaikkien kahdeksan kulman summa. Yksittäinen kulma saadaan jakamalla se vielä kahdeksalla – muuten vastaus olisi suurempi kuin täysi kierros.", kaava=r"(8-2) \cdot 180^{\circ} = 1080^{\circ}"),
    vaara("Kolmioita on $n-2 = 6$, ei kahdeksan. Tämä antaisi jokaiselle kulmalle $180^{\\circ}$, eli kuvio olisi suora viiva.", kaava=r"\frac{8 \cdot 180^{\circ}}{8} = 180^{\circ}"),
    vaara("Tämä on keskuskulma: kulma, jonka yksi sivu näkyy monikulmion keskipisteestä. Monikulmion oma kulma on eri asia ja paljon suurempi.", kaava=r"\frac{360^{\circ}}{8} = 45^{\circ}")],
   kysymys="Mikä on säännöllisen kahdeksankulmion yhden kulman suuruus?",
   saanto="saannollinen-kulma"),

 T("maa3-valivaihe-sivuluku", "valivaihe", "3.4 Monikulmiot",
   "Tässä kaavaa käytetään takaperin: summa tiedetään, sivuluku haetaan. "
   "Yhtälöstä $(n-2) \\cdot 180^{\\circ} = 1440^{\\circ}$ jaetaan ensin "
   "$180^{\\circ}$:lla, jolloin $n - 2 = 8$, ja lopuksi lisätään kaksi: $n = 10$. "
   "Viimeinen vaihe unohtuu helposti, joten tarkista sijoittamalla: "
   "$(10-2) \\cdot 180^{\\circ} = 1440^{\\circ}$.",
   [oikea(kaava=r"(n-2) \cdot 180^{\circ} = 1440^{\circ} \ \Rightarrow\ n - 2 = 8 \ \Rightarrow\ n = 10"),
    vaara("Jako meni oikein, mutta tulos $8$ on $n-2$, ei $n$. Kahden lisäys puuttuu lopusta – sijoitustarkistus paljastaa virheen: $(8-2) \\cdot 180^{\\circ} = 1080^{\\circ}$, ei $1440^{\\circ}$.", kaava=r"n = \frac{1440^{\circ}}{180^{\circ}} = 8"),
    vaara("Kulmasumman kaavassa kerroin on $180^{\\circ}$, ei $360^{\\circ}$. Jälkimmäinen liittyy ulkokulmiin tai täyteen kierrokseen.", kaava=r"n = \frac{1440^{\circ}}{360^{\circ}} + 2"),
    vaara("Kakkonen kuuluu sivulukuun, ei astelukuun. Asteiden ja kappalemäärän yhteenlasku ei ole mielekästä: yksiköt eivät täsmää.", kaava=r"n = \frac{1440^{\circ} + 2}{180^{\circ}}")],
   kysymys="Monikulmion kulmien summa on $1440^{\\circ}$. Montako sivua siinä on?",
   saanto="monikulmion-kulmasumma"),

 T("maa3-saanto-nelikulmio-lavistajat", "laskusaanto", "3.4 Monikulmiot",
   "Lävistäjät jakavat nelikulmion neljään kolmioon, joiden alat voi laskea "
   "sinimuodolla lävistäjien osista. Kun ne lasketaan yhteen, tulos sievenee "
   "muotoon $A = \\frac{1}{2} d_1 d_2 \\sin\\delta$. Kaava pätee mille tahansa "
   "nelikulmiolle, jonka lävistäjät leikkaavat. Erikoistapaus kannattaa huomata: "
   "jos lävistäjät ovat kohtisuorassa, $\\sin 90^{\\circ} = 1$ ja ala on tasan "
   "puolet lävistäjien tulosta.",
   [oikea(kaava=r"A = \frac{1}{2} d_1 d_2 \sin \delta"),
    vaara("Puolikas ja sini puuttuvat. Pelkkä lävistäjien tulo on liian suuri – neliössä, jonka sivu on $1$, lävistäjät ovat $\\sqrt{2}$ ja tulo olisi $2$, vaikka ala on $1$.", kaava=r"A = d_1 d_2"),
    vaara("Tämä on suorakulmion ala sivuista. Lävistäjät eivät ole sivuja, eivätkä ne ole kohtisuorassa toisiaan vastaan kuin erikoistapauksissa.", kaava=r"A = ab"),
    vaara("Kosinilla kohtisuorat lävistäjät antaisivat alaksi nollan, koska $\\cos 90^{\\circ} = 0$. Neliöllä on kohtisuorat lävistäjät ja selvästi positiivinen ala, joten kaava ei voi olla oikein.", kaava=r"A = \frac{1}{2} d_1 d_2 \cos \delta")],
   kysymys="Nelikulmion lävistäjät ovat $d_1$ ja $d_2$ ja niiden välinen kulma $\\delta$. Millä lasketaan pinta-ala?",
   saanto="nelikulmion-ala"),

 M("maa3-miten-saannollinen-ala", "3.4 Monikulmiot",
   "Säännöllisen kuusikulmion sivu on 4. Määritä sen pinta-ala.",
   "Säännöllinen monikulmio kannattaa jakaa keskipisteestä kolmioihin: kuusikulmio "
   "jakautuu kuuteen samanlaiseen kolmioon, joiden huippukulma on "
   "$\\frac{360^{\\circ}}{6} = 60^{\\circ}$. Koska kaksi muuta kulmaa jakavat "
   "loput tasan, nekin ovat $60^{\\circ}$ – kolmiot ovat tasasivuisia ja niiden "
   "sivu on sama kuin monikulmion sivu $4$. Yhden ala on $\\frac{1}{2} \\cdot 4 "
   "\\cdot 4 \\cdot \\sin 60^{\\circ}$, ja koko ala on kuusi kertaa se. Juuri "
   "kuusikulmiossa tämä toimii näin siististi; muissa monikulmioissa kolmiot ovat "
   "tasakylkisiä mutteivät tasasivuisia.",
   [oikea(teksti="Jaa kuusikulmio kuuteen tasasivuiseen kolmioon ja laske yhden ala kaavalla $\\frac{1}{2}a^2\\sin 60^{\\circ}$."),
    vaara("Sivun neliö on neliön pinta-ala. Kuusikulmio on selvästi suurempi kuin samasivuinen neliö, joten vastaus olisi liian pieni.", teksti="Laske $A = a^2$ sivun pituudesta."),
    vaara("Heronin kaava laskee yhden kolmion alan kolmesta sivusta. Kuusikulmiolla on kuusi sivua, joten kaavaan ei ole mitä sijoittaa ennen kuin kuvio on jaettu kolmioihin.", teksti="Käytä Heronin kaavaa sivuun 4."),
    vaara("Kulmien summa on asteluku, ei pituus eikä ala. Asteiden kertominen metreillä ei tuota pinta-alaa.", teksti="Laske kulmien summa ja kerro se sivun pituudella.")],
   saanto="nelion-ala"),

 # --- 3.5 Ympyrä ja sen osat --------------------------------------------
 T("maa3-saanto-kaari", "laskusaanto", "3.5 Ympyrä ja sen osat",
   "Kaari on osa kehää, ja osuus on sama kuin keskuskulman osuus täydestä "
   "kierroksesta. Jos keskuskulma on $\\alpha$, osuus on "
   "$\\frac{\\alpha}{360^{\\circ}}$, ja koko kehä on $2\\pi r$. Kaari on siis "
   "näiden tulo. Sama osuusajattelu toimii sektorin pinta-alalle, jolloin kehän "
   "tilalla on koko ympyrän ala $\\pi r^2$ – kaava on sama, vain kerrottava "
   "suure vaihtuu.",
   [oikea(kaava=r"b = \frac{\alpha}{360^{\circ}} \cdot 2\pi r"),
    vaara("Tämä on sektorin pinta-ala. Yksiköistä sen näkee: $r^2$ antaa alan, kun kaaren pituuteen tarvitaan $r$ ensimmäisessä potenssissa.", kaava=r"A = \frac{\alpha}{360^{\circ}} \cdot \pi r^2"),
    vaara("Tämä on koko kehän pituus eli kaari, kun $\\alpha = 360^{\\circ}$. Osuutta ei ole otettu huomioon lainkaan.", kaava=r"b = 2\pi r"),
    vaara("Säde supistuu tästä pois, jolloin jäljelle jää pelkkä kulmasta riippuva luku ilman säteen vaikutusta. Kaaren pituus kuitenkin kasvaa säteen mukana.", kaava=r"b = 2\pi \cdot \frac{r\alpha}{360^{\circ}} \cdot \frac{1}{r}")],
   kysymys="Millä lasketaan kaaren pituus, kun keskuskulma on $\\alpha$?",
   saanto="sektorin-kaari"),

 T("maa3-valivaihe-sektori", "valivaihe", "3.5 Ympyrä ja sen osat",
   "Sektori on siivu koko ympyrästä, ja siivun osuus on keskuskulman osuus "
   "täydestä kierroksesta: $\\frac{60^{\\circ}}{360^{\\circ}} = \\frac{1}{6}$. "
   "Koko ympyrän ala on $\\pi r^2$, joten sektorin ala on kuudesosa siitä eli "
   "$\\frac{\\pi r^2}{6}$. Olennaista on, että osuus otetaan valmiista "
   "pinta-alasta – sädettä itseään ei jaeta.",
   [oikea(kaava=r"A = \frac{60^{\circ}}{360^{\circ}} \cdot \pi r^2 = \frac{\pi r^2}{6}"),
    vaara("Tässä on jaettu säde, ei pinta-ala. Koska säde esiintyy neliössä, kuudesosa säteestä antaisi $\\frac{1}{36}$ koko alasta – paljon liian vähän.", kaava=r"A = \pi \left(\frac{r}{6}\right)^2"),
    vaara("Tämä on kaaren pituus, ei pinta-ala. Kaavassa on $2\\pi r$ eikä $\\pi r^2$, joten tulos on pituus.", kaava=r"A = \frac{60^{\circ}}{360^{\circ}} \cdot 2\pi r"),
    vaara("Astelukua ei voi vähentää pinta-alasta: yksiköt eivät täsmää. Kulma vaikuttaa osuutena eli kertoimena, ei vähennyksenä.", kaava=r"A = \pi r^2 - 60^{\circ}")],
   kysymys="Mikä on sektorin pinta-ala, kun keskuskulma on $60^{\\circ}$?", saanto="sektorin-ala"),

 T("maa3-valivaihe-sektori-kaaresta", "valivaihe", "3.5 Ympyrä ja sen osat",
   "Kun kaari tunnetaan, kulmaa ei tarvitse laskea lainkaan. Sektorin alalle on "
   "muoto $A = \\frac{br}{2}$, joka saadaan sijoittamalla osuus "
   "$\\frac{\\alpha}{360^{\\circ}} = \\frac{b}{2\\pi r}$ pinta-alan kaavaan. "
   "Tässä $A = \\frac{10 \\cdot 6}{2} = 30$. Kaava muistuttaa kolmion alaa "
   "$\\frac{ah}{2}$, ja syystä: sektori on kuin kolmio, jonka kanta on kaari ja "
   "korkeus säde.",
   [oikea(kaava=r"A = \frac{br}{2} = \frac{10 \cdot 6}{2} = 30"),
    vaara("Puolikas puuttuu. Tulos olisi kaksinkertainen – sektori ei voi olla kaaren ja säteen muodostaman suorakulmion kokoinen, koska se kaartuu sisäänpäin.", kaava=r"A = br = 60"),
    vaara("Tämä on koko ympyrän ala, eikä kaarta käytetä lainkaan. Sektori on vain osa ympyrästä.", kaava=r"A = \pi r^2"),
    vaara("Kaari $10$ on pituus, ei astelukuna annettu kulma. Sitä ei voi jakaa $360^{\\circ}$:lla, koska yksiköt eivät täsmää.", kaava=r"A = \frac{10}{360^{\circ}} \cdot \pi \cdot 6^2")],
   kysymys="Sektorin kaari on $10$ ja säde $6$. Mikä on sektorin pinta-ala?",
   saanto="sektorin-ala"),

 T("maa3-valivaihe-segmentti", "valivaihe", "3.5 Ympyrä ja sen osat",
   "Segmentti on jänteen ja kaaren rajaama alue. Sektori taas on kahden säteen ja "
   "kaaren rajaama. Ero näiden välillä on keskuskolmio, jonka kärkinä ovat "
   "keskipiste ja jänteen päät. Segmentti saadaan siis vähentämällä: sektorin ala "
   "miinus kolmion ala. Kolmion kaksi sivua ovat säteitä ja niiden välinen kulma "
   "on $\\alpha$, joten sen ala on $\\frac{1}{2} r^2 \\sin\\alpha$.",
   [oikea(kaava=r"A_{\text{segmentti}} = \frac{\alpha}{360^{\circ}} \pi r^2 - \frac{1}{2} r^2 \sin \alpha"),
    vaara("Kolmio sisältyy sektoriin, joten se vähennetään. Lisääminen antaisi alan, joka on suurempi kuin sektori – mahdotonta, koska segmentti on sektorin osa.", kaava=r"A = \frac{\alpha}{360^{\circ}} \pi r^2 + \frac{1}{2} r^2 \sin \alpha"),
    vaara("Tämä on pelkkä sektori. Se sisältää myös keskuskolmion, joka ei kuulu segmenttiin.", kaava=r"A = \frac{\alpha}{360^{\circ}} \pi r^2"),
    vaara("Kolmion ala on laskettu väärin. Säteet ovat kolmion sivuja, eivät kanta ja korkeus, joten tarvitaan sinimuoto $\\frac{1}{2}r^2\\sin\\alpha$. Tämä kaava pätisi vain kun $\\alpha = 90^{\\circ}$.", kaava=r"A = \frac{\alpha}{360^{\circ}} \pi r^2 - \frac{r \cdot r}{2}")],
   kysymys="Miten segmentin pinta-ala lasketaan, kun keskuskulma on $\\alpha$ ja säde $r$?",
   saanto="segmentin-ala"),

 T("maa3-ehto-sektori-yksikko", "maarittelyehto", "3.5 Ympyrä ja sen osat",
   "Kaavan idea on osuus: kuinka suuri siivu koko ympyrästä otetaan. Osuus "
   "lasketaan jakamalla kulma täydellä kierroksella, ja täysi kierros on "
   "$360^{\\circ}$ vain asteissa. Radiaaneissa täysi kierros on $2\\pi$, jolloin "
   "osuus olisi $\\frac{\\alpha}{2\\pi}$ ja koko kaava sievenisi muotoon "
   "$A = \\frac{1}{2} r^2 \\alpha$. Jakaja kertoo siis, missä yksikössä kulma "
   "on – sekaannus tästä on tavallinen virhe kokeessa.",
   [oikea(teksti="Kulma on asteina, jolloin täysi kierros on $360^{\\circ}$."),
    vaara("Radiaaneilla jakaja olisi $2\\pi \\approx 6{,}28$, ei $360$. Tällä kaavalla radiaanikulma antaisi noin 57 kertaa liian pienen alan.", teksti="Kulma on radiaaneina."),
    vaara("Säteen yksiköllä ei ole merkitystä: osuus on kahden kulman suhde, joka on puhdas luku. Ala tulee vain samassa yksikössä neliöitynä kuin säde.", teksti="Säde on annettu senttimetreinä."),
    vaara("Kaava toimii millä tahansa kulmalla välillä $0^{\\circ}$ ja $360^{\\circ}$, myös tylpillä. Terävyys ei ole ehto.", teksti="Keskuskulma on terävä.")],
   kysymys="Mitä kaava $A = \\frac{\\alpha}{360^{\\circ}} \\pi r^2$ edellyttää kulmalta $\\alpha$?",
   saanto="sektorin-ala"),

 M("maa3-miten-segmentti", "3.5 Ympyrä ja sen osat",
   "Ympyrän säde on 5 ja jänne erottaa siitä segmentin, jonka keskuskulma on 120°. Määritä segmentin pinta-ala.",
   "Segmentti ei ole oma peruskuvionsa, vaan se lasketaan erotuksena: sektori "
   "miinus keskuskolmio. Sektorin ala on osuus koko ympyrästä, "
   "$\\frac{120^{\\circ}}{360^{\\circ}} \\cdot \\pi \\cdot 5^2 = \\frac{25\\pi}{3}$. "
   "Keskuskolmion sivut ovat kaksi sädettä ja niiden välinen kulma $120^{\\circ}$, "
   "joten sen ala on $\\frac{1}{2} \\cdot 5^2 \\cdot \\sin 120^{\\circ}$. Vastaus "
   "on näiden erotus. Huomaa, että tylppä keskuskulma ei haittaa: sini on "
   "positiivinen myös tylpillä kulmilla.",
   [oikea(teksti="Laske sektorin ala osuutena $\\frac{120^{\\circ}}{360^{\\circ}}$ ja vähennä siitä kolmion ala $\\frac{1}{2}r^2\\sin 120^{\\circ}$."),
    vaara("Sektori sisältää myös keskuskolmion, joka jää jänteen toiselle puolelle. Vastaus olisi liian suuri juuri kolmion verran.", teksti="Laske pelkkä sektorin pinta-ala."),
    vaara("Kolmio on se osa, joka vähennetään, ei vastaus. Segmentti on kolmion ja kaaren väliin jäävä alue.", teksti="Laske pelkkä keskuskolmion pinta-ala."),
    vaara("Kaari on pituus. Kaaren ja säteen tulo antaisi kyllä pinta-alan yksiköissä, mutta tulos olisi kaksinkertainen sektori – ja segmentti vaatii vielä kolmion vähennyksen.", teksti="Laske kaaren pituus ja kerro se säteellä.")],
   saanto="segmentin-ala"),

 # --- 3.6 Ympyrään liittyvät suorat ja kulmat ---------------------------
 T("maa3-saanto-kehakulma", "laskusaanto", "3.6 Ympyrään liittyvät suorat ja kulmat",
   "Keskuskulman kärki on ympyrän keskipisteessä, kehäkulman kärki kehällä. Kun "
   "molemmat avautuvat samaa kaarta kohti, kehäkulma on aina tasan puolet "
   "keskuskulmasta. Tämä pätee riippumatta siitä, missä kohtaa kehää kehäkulman "
   "kärki on. Suunta kannattaa painaa mieleen: kehäkulma on pienempi, koska sen "
   "kärki on kauempana kaaresta.",
   [oikea(kaava=r"\text{kehäkulma} = \frac{1}{2} \cdot \text{keskuskulma}"),
    vaara("Suhde on toisin päin. Keskuskulma on kaksinkertainen kehäkulmaan nähden, koska sen kärki on lähempänä kaarta.", kaava=r"\text{kehäkulma} = 2 \cdot \text{keskuskulma}"),
    vaara("Kulmat eivät ole yhtä suuret – jos olisivat, koko kehäkulmalausetta ei tarvittaisi. Halkaisijalla keskuskulma on $180^{\\circ}$ mutta kehäkulma $90^{\\circ}$.", kaava=r"\text{kehäkulma} = \text{keskuskulma}"),
    vaara("Tämä pätee vain Thaleen tapauksessa, jossa kaari on puoliympyrä. Yleisellä kaarella kehäkulma on mitä tahansa väliltä $0^{\\circ}$–$180^{\\circ}$.", kaava=r"\text{kehäkulma} = 90^{\circ}")],
   kysymys="Mikä on kehäkulman ja samaa kaarta vastaavan keskuskulman suhde?",
   saanto="kehakulmalause"),

 T("maa3-valivaihe-kehakulma-luku", "valivaihe", "3.6 Ympyrään liittyvät suorat ja kulmat",
   "Kehäkulmalauseen mukaan kehäkulma on puolet keskuskulmasta, joten "
   "$\\frac{110^{\\circ}}{2} = 55^{\\circ}$. Suunnan voi tarkistaa päättelemällä: "
   "kehäkulman on oltava pienempi, koska sen kärki on kauempana kaaresta. Jos "
   "tulos on suurempi kuin keskuskulma, laskutoimitus meni väärinpäin.",
   [oikea(kaava=r"\frac{110^{\circ}}{2} = 55^{\circ}"),
    vaara("Kertominen kahdella kulkee toiseen suuntaan: siten saadaan keskuskulma kehäkulmasta. Lisäksi $220^{\\circ}$ on mahdoton kehäkulma kolmiossa.", kaava=r"2 \cdot 110^{\circ} = 220^{\circ}"),
    vaara("Kulmat eivät ole yhtä suuret. Kehäkulmalauseen koko sisältö on juuri se, että ne eroavat kertoimella kaksi.", kaava=r"110^{\circ}"),
    vaara("Täydestä kierroksesta vähentäminen antaa toista kaarta vastaavan keskuskulman, ei kehäkulmaa. Siitä kehäkulma olisi $125^{\\circ}$, mutta se vastaa eri kaarta.", kaava=r"360^{\circ} - 110^{\circ} = 250^{\circ}")],
   kysymys="Keskuskulma on $110^{\\circ}$. Mikä on samaa kaarta vastaava kehäkulma?",
   saanto="kehakulmalause"),

 T("maa3-valivaihe-tangentti", "valivaihe", "3.6 Ympyrään liittyvät suorat ja kulmat",
   "Tangentti on kohtisuorassa sivuamispisteeseen piirrettyä sädettä vastaan. "
   "Niinpä keskipiste, sivuamispiste ja ulkopuolinen piste muodostavat "
   "suorakulmaisen kolmion, jossa suora kulma on sivuamispisteessä. Hypotenuusa on "
   "etäisyys $d$ keskipisteeseen, kateetit ovat säde $r$ ja tangentin pituus $t$. "
   "Pythagoras antaa $t^2 = d^2 - r^2$, siis $t = \\sqrt{d^2-r^2}$. Hypotenuusan "
   "tunnistaa siitä, että se on suoran kulman vastainen sivu – tässä $d$.",
   [oikea(kaava=r"t = \sqrt{d^2 - r^2}"),
    vaara("Yhteenlasku olettaisi $d$:n kateetiksi. Suora kulma on sivuamispisteessä, joten $d$ on hypotenuusa ja siten pisin sivu – tangentti ei voi olla sitä pidempi.", kaava=r"t = \sqrt{d^2 + r^2}"),
    vaara("Pituuksien erotus ei ole sama kuin neliöiden erotuksen juuri. Esimerkiksi $d=5$, $r=3$ antaa $t=4$, ei $2$.", kaava=r"t = d - r"),
    vaara("Tangentin pituus riippuu siitä, kuinka kaukaa katsotaan. Mitä kauempaa, sitä pidempi tangentti – se ei ole sama kuin säde.", kaava=r"t = r")],
   kysymys="Ympyrän ulkopuolisen pisteen etäisyys keskipisteestä on $d$ ja säde $r$. Mikä on tangentin pituus sivuamispisteeseen?",
   saanto="tangentti"),

 T("maa3-perustelu-thales", "perustelu", "3.6 Ympyrään liittyvät suorat ja kulmat",
   "Halkaisija jakaa ympyrän kahteen puolikkaaseen, joten sitä vastaava "
   "keskuskulma on oikaistu kulma eli $180^{\\circ}$. Kehäkulmalauseen mukaan "
   "kehäkulma on puolet samaa kaarta vastaavasta keskuskulmasta, tässä siis "
   "$\\frac{180^{\\circ}}{2} = 90^{\\circ}$. Thaleen lause ei ole oma erillinen "
   "sääntönsä vaan kehäkulmalauseen erikoistapaus, ja juuri siihen perustelussa "
   "vedotaan.",
   [oikea(teksti="Kehäkulmalause: kehäkulma on puolet samaa kaarta vastaavasta keskuskulmasta."),
    vaara("Pythagoras kertoo sivujen pituuksien välisen yhteyden suorakulmaisessa kolmiossa. Se olettaa suoran kulman tunnetuksi, mutta tässä juuri sitä ollaan todistamassa.", teksti="Pythagoraan lause."),
    vaara("Kulmasumma pätee kaikissa kolmioissa, joten se ei erota tätä tapausta muista. Se ei kerro, että yksi kulmista olisi suora.", teksti="Kolmion kulmien summa on $180^{\\circ}$."),
    vaara("Tangenttiominaisuus koskee ympyrää sivuavaa suoraa ja sädettä. Tässä kolmion kaikki kärjet ovat kehällä eikä yhtään tangenttia esiinny.", teksti="Tangentti on kohtisuorassa sädettä vastaan.")],
   kysymys="Millä perustellaan, että halkaisijaa vastaava kehäkulma on $90^{\\circ}$?",
   saanto="kehakulmalause"),

 T("maa3-perustelu-kehakulmat-yhta", "perustelu", "3.6 Ympyrään liittyvät suorat ja kulmat",
   "Keskuskulma on kiinteä: samalla kaarella on vain yksi keskuskulma. "
   "Kehäkulmalause sitoo jokaisen kehäkulman tähän samaan lukuun puolittamalla "
   "sen. Koska kaikki samaa kaarta vastaavat kehäkulmat saavat arvonsa samasta "
   "keskuskulmasta, ne ovat väistämättä keskenään yhtä suuret riippumatta siitä, "
   "missä kohtaa kehää niiden kärjet ovat.",
   [oikea(teksti="Jokainen niistä on puolet samasta keskuskulmasta."),
    vaara("Symmetria ei ole tarpeen: kärjet voivat olla missä tahansa kaaren vastakkaisella puolella, ja kulma on silti sama. Juuri tämä tekee lauseesta hyödyllisen.", teksti="Kärjet sattuvat olemaan symmetrisesti."),
    vaara("Thaleen lause koskee vain halkaisijaa, jolloin kulmat ovat $90^{\\circ}$. Yleinen kaari voi olla mikä tahansa, eikä kulma silloin ole suora.", teksti="Thaleen lauseen mukaan ne ovat kaikki $90^{\\circ}$."),
    vaara("Kulmasumma koskee yhden kolmion sisäisiä kulmia. Se ei kerro mitään siitä, miten eri kolmioiden kulmat suhtautuvat toisiinsa.", teksti="Kolmion kulmien summa on aina $180^{\\circ}$.")],
   kysymys="Millä perustellaan, että samaa kaarta vastaavat kehäkulmat ovat yhtä suuret?",
   saanto="kehakulmalause"),

 # --- 3.7 Lieriö, kartio ja pallo ---------------------------------------
 T("maa3-saanto-kartion-tilavuus", "laskusaanto", "3.7 Lieriö, kartio ja pallo",
   "Kaikkien kärkeen kapenevien kappaleiden tilavuus on kolmasosa vastaavasta "
   "pohjaltaan ja korkeudeltaan samasta pilarista. Kartiolle tämä tarkoittaa "
   "$V = \\frac{1}{3} A_{\\text{pohja}} h$, ja kun pohja on ympyrä, "
   "$A_{\\text{pohja}} = \\pi r^2$. Siitä seuraa $V = \\frac{1}{3}\\pi r^2 h$. "
   "Huomaa, että tilavuudessa käytetään korkeutta $h$, ei sivujanaa $s$ – "
   "jälkimmäinen kuuluu vaipan pinta-alaan.",
   [oikea(kaava=r"V = \frac{1}{3} \pi r^2 h"),
    vaara("Tämä on lieriön tilavuus. Kartio mahtuu samaan lieriöön ja täyttää siitä tasan kolmasosan, joten vastaus on kolminkertainen.", kaava=r"V = \pi r^2 h"),
    vaara("Tämä on pallon tilavuus. Siinä ei esiinny korkeutta lainkaan, koska pallon muoto määräytyy pelkästä säteestä.", kaava=r"V = \frac{4}{3}\pi r^3"),
    vaara("Tämä on vaipan pinta-ala, ei tilavuus. Yksiköistä sen näkee: kaavassa on vain kaksi pituutta, joten tulos on ala.", kaava=r"V = \pi r s")],
   kysymys="Millä lasketaan suoran ympyräkartion tilavuus?",
   saanto="ympyrakartio"),

 T("maa3-saanto-pallon-ala", "laskusaanto", "3.7 Lieriö, kartio ja pallo",
   "Pallolla on kaksi kaavaa, jotka menevät helposti sekaisin: pinta-ala "
   "$A = 4\\pi r^2$ ja tilavuus $V = \\frac{4}{3}\\pi r^3$. Ne erottaa potenssista: "
   "pinta-ala on aina kahden pituuden tulo, joten säde on neliössä, kun taas "
   "tilavuudessa kolmannessa. Muistisääntönä pallon pinta-ala on tasan nelinkertainen "
   "sen poikkileikkausympyrään $\\pi r^2$ nähden.",
   [oikea(kaava=r"A = 4\pi r^2"),
    vaara("Tämä on tilavuus. Potenssi kolme kertoo, että kyseessä on tilavuus eikä pinta-ala.", kaava=r"A = \frac{4}{3}\pi r^3"),
    vaara("Tämä on pallon poikkileikkauksen eli isoympyrän ala. Pallon pinta on nelinkertainen siihen nähden.", kaava=r"A = \pi r^2"),
    vaara("Tämä on ympyrän kehän pituus. Siinä säde on ensimmäisessä potenssissa, joten tulos on pituus eikä ala.", kaava=r"A = 2\pi r")],
   kysymys="Millä lasketaan pallon pinta-ala?",
   saanto="pallon-ala"),

 T("maa3-valivaihe-pallon-sade", "valivaihe", "3.7 Lieriö, kartio ja pallo",
   "Lähdetään kaavasta $V = \\frac{4}{3}\\pi r^3$ ja ratkaistaan $r$. Ensin "
   "kerrotaan kolmella ja jaetaan $4\\pi$:llä: $r^3 = \\frac{3V}{4\\pi}$. Koska "
   "säde on kolmannessa potenssissa, viimeinen vaihe on kuutiojuuri: "
   "$r = \\sqrt[3]{\\frac{3V}{4\\pi}}$. Juuren asteluku seuraa aina potenssia – "
   "pinta-alasta ratkaistaessa potenssi olisi kaksi ja juuri neliöjuuri.",
   [oikea(kaava=r"r = \sqrt[3]{\frac{3V}{4\pi}}"),
    vaara("Neliöjuuri kumoaa toisen potenssin, mutta tilavuudessa säde on kolmannessa. Neliöjuuri jättäisi jäljelle $r^{3/2}$, mikä ei ole $r$.", kaava=r"r = \sqrt{\frac{3V}{4\pi}}"),
    vaara("Kerroin on käännetty väärinpäin. Kun $\\frac{4}{3}$ siirretään toiselle puolelle, siitä tulee $\\frac{3}{4}$, joten osoittajaan tulee $3V$ ja nimittäjään $4\\pi$.", kaava=r"r = \sqrt[3]{\frac{4V}{3\pi}}"),
    vaara("Tämä on $r^3$, ei $r$. Kuutiojuuri puuttuu viimeisestä vaiheesta.", kaava=r"r = \frac{3V}{4\pi}")],
   kysymys="Pallon tilavuus on $V$. Miten säde ratkaistaan?",
   saanto="pallon-tilavuus"),

 T("maa3-valivaihe-lierion-korkeus", "valivaihe", "3.7 Lieriö, kartio ja pallo",
   "Lieriön tilavuus on pohjan pinta-ala kertaa korkeus, $V = A_{\\text{pohja}} h$. "
   "Kun pohja on ympyrä, $A_{\\text{pohja}} = \\pi r^2$, joten $V = \\pi r^2 h$. "
   "Korkeus ratkeaa jakamalla tilavuus pohjan alalla: $h = \\frac{V}{\\pi r^2}$. "
   "Tavallinen virhe on jakaa pelkällä säteellä – pohja on kuitenkin ympyrä, ei "
   "jana.",
   [oikea(kaava=r"h = \frac{V}{\pi r^2}"),
    vaara("Jakajana on pohjan pinta-ala $\\pi r^2$, ei säde. Yksiköt paljastavat virheen: tilavuus jaettuna pituudella antaa pinta-alan, ei korkeutta.", kaava=r"h = \frac{V}{r}"),
    vaara("Kolmasosa kuuluu kartiolle. Lieriön tilavuudessa ei ole kerrointa, joten kolmella kertominen antaisi kolminkertaisen korkeuden.", kaava=r"h = \frac{3V}{\pi r^2}"),
    vaara("$2\\pi r$ on pohjaympyrän kehän pituus, ei sen pinta-ala. Kehä on pituus ja ala on $\\pi r^2$.", kaava=r"h = \frac{V}{2\pi r}")],
   kysymys="Suoran ympyrälieriön tilavuus on $V$ ja pohjan säde $r$. Mikä on korkeus?",
   saanto="lierion-tilavuus"),

 T("maa3-valivaihe-kartio", "valivaihe", "3.7 Lieriö, kartio ja pallo",
   "Vaipan kaavassa $A = \\pi r s$ esiintyy sivujana $s$, joka kulkee pohjan "
   "reunalta huippuun kartion kylkeä pitkin. Se ei ole sama kuin korkeus $h$, "
   "joka kulkee pohjan keskeltä suoraan ylös. Korkeus, säde ja sivujana "
   "muodostavat suorakulmaisen kolmion, jossa sivujana on hypotenuusa, koska se "
   "on suoran kulman vastainen sivu. Siksi $s = \\sqrt{r^2 + h^2}$.",
   [oikea(kaava=r"s = \sqrt{r^2 + h^2}"),
    vaara("Sivujana kulkee vinosti kylkeä pitkin ja korkeus suoraan ylös. Ne ovat samat vain jos säde olisi nolla, eli kartio olisi litistynyt janaksi.", kaava=r"s = h"),
    vaara("Vähennys olettaisi sivujanan kateetiksi. Hypotenuusa on suoran kulman vastainen sivu, ja suora kulma on pohjan keskellä korkeuden ja säteen välissä – joten $s$ on hypotenuusa ja neliöt lasketaan yhteen.", kaava=r"s = \sqrt{h^2 - r^2}"),
    vaara("Tämä on pohjaympyrän kehän pituus, ei sivujana. Se ei liity korkeuteen mitenkään.", kaava=r"s = 2\pi r")],
   kysymys="Suoran ympyräkartion vaipan pinta-ala on $A = \\pi r s$. Mikä on $s$, kun tiedetään $r$ ja $h$?",
   saanto="ympyrakartio"),

 T("maa3-kuvaaja-pallo", "kuvaaja", "3.7 Lieriö, kartio ja pallo",
   "Tilavuuden kaavassa $V = \\frac{4}{3}\\pi r^3$ säde on kolmannessa potenssissa, "
   "joten kuvaaja on kolmannen asteen käyrä: aluksi loiva, sitten jyrkästi "
   "kiihtyvä. Juuri tästä johtuu, että pienikin säteen kasvu suurentaa tilavuutta "
   "paljon. Kuvaajan tunnistaa kasvuvauhdista – neliöllinen käyrä kaartuu "
   "loivemmin ja lineaarinen ei kaarru lainkaan.",
   [oikea(lauseke="4/3*3.14159*x^3"),
    vaara("Tämä kasvaa säteen neliössä, mikä on pallon pinta-alan käyttäytyminen. Tilavuudessa potenssi on yhtä suurempi, joten käyrä kaartuu jyrkemmin.", lauseke="4*3.14159*x^2"),
    vaara("Suora kasvu tarkoittaisi, että säteen kaksinkertaistaminen kaksinkertaistaa tilavuuden. Todellisuudessa se kahdeksankertaistaa sen.", lauseke="4*x"),
    vaara("Neliöjuuri kasvaa yhä hitaammin, mutta tilavuus kasvaa yhä nopeammin. Käyrän kaarevuus on väärinpäin.", lauseke="4*sqrt(x)")],
   kysymys="Mikä kuvaaja esittää pallon tilavuutta säteen funktiona?",
   kaava=r"V = \frac{4}{3}\pi r^3", ikkuna={"x0": 0, "x1": 3, "y0": 0, "y1": 100},
   saanto="pallon-tilavuus"),

 M("maa3-miten-kartio", "3.7 Lieriö, kartio ja pallo",
   "Suoran ympyräkartion pohjan säde on 3 ja sivujana 5. Määritä kartion tilavuus.",
   "Tilavuuden kaava $V = \\frac{1}{3}\\pi r^2 h$ tarvitsee korkeuden, mutta "
   "annettu on sivujana. Ne eivät ole sama asia: sivujana kulkee kylkeä pitkin, "
   "korkeus suoraan ylös. Säde, korkeus ja sivujana muodostavat suorakulmaisen "
   "kolmion, jossa sivujana on hypotenuusa, joten $h = \\sqrt{5^2 - 3^2} = 4$. "
   "Vasta sitten sijoitetaan tilavuuden kaavaan. Luvut 3, 4 ja 5 ovat tuttu "
   "Pythagoraan kolmikko, mikä on vihje siitä, että näin tehtävä on tarkoitettu "
   "ratkaistavaksi.",
   [oikea(teksti="Ratkaise korkeus Pythagoraan lauseella sivujanasta ja säteestä, sijoita sitten tilavuuden kaavaan."),
    vaara("Sivujana on kartion kyljen pituus, ei korkeus. Se on aina korkeutta pidempi, joten tilavuus tulisi liian suureksi – tässä viidesosan verran.", teksti="Sijoita sivujana suoraan korkeuden paikalle tilavuuden kaavaan."),
    vaara("Vaipan pinta-ala on ala, ei tilavuus. Kysymys koskee sitä, kuinka paljon kartioon mahtuu, ei sitä kuinka suuri sen kylki on.", teksti="Laske vaipan pinta-ala kaavalla $A = \\pi r s$."),
    vaara("Kartion tilavuus on kolmasosa samapohjaisesta lieriöstä, joten tämä antaisi kolminkertaisen tuloksen. Korkeuskin olisi vielä ratkaistava ensin.", teksti="Laske lieriön tilavuus $\\pi r^2 h$ samoilla mitoilla.")],
   saanto="ympyrakartio"),

 M("maa3-miten-yhdistelma", "3.7 Lieriö, kartio ja pallo",
   "Säiliö muodostuu lieriöstä, jonka päälle on asetettu puolipallo. Lieriön säde on 2 ja korkeus 5, ja puolipallon säde on sama. Määritä säiliön tilavuus.",
   "Yhdistelmäkappaletta ei lasketa yhdellä kaavalla vaan paloina, jotka lopuksi "
   "lasketaan yhteen. Lieriön osuus on $\\pi r^2 h = \\pi \\cdot 2^2 \\cdot 5 = "
   "20\\pi$. Puolipallo on tasan puolet pallosta, joten sen tilavuus on "
   "$\\frac{1}{2} \\cdot \\frac{4}{3}\\pi r^3 = \\frac{2}{3}\\pi \\cdot 8$. "
   "Yhteensä $20\\pi + \\frac{16\\pi}{3}$. Huomaa, että puolipallon korkeus on "
   "sen säde eikä sitä tarvitse laskea erikseen.",
   [oikea(teksti="Laske lieriön tilavuus $\\pi r^2 h$ ja lisää siihen puolet pallon tilavuudesta $\\frac{1}{2} \\cdot \\frac{4}{3}\\pi r^3$."),
    vaara("Päällä on puolipallo, ei kartio. Kartio kapenee kärkeen ja sen tilavuus on kolmasosa lieriöstä, kun puolipallo pullistuu ulospäin – muodot ja tilavuudet ovat eri.", teksti="Laske lieriön tilavuus ja lisää kartion tilavuus samoilla mitoilla."),
    vaara("Koko pallo on kaksinkertainen puolipalloon nähden. Lieriön päällä on vain yläpuolisko, joten pallon tilavuus on puolitettava.", teksti="Laske lieriön tilavuus ja lisää koko pallon tilavuus."),
    vaara("Pinta-alat kertovat kappaleen pinnasta, eivät siitä paljonko sisään mahtuu. Kahden pinta-alan tulo ei myöskään ole tilavuus: yksiköistä tulisi neljäs potenssi.", teksti="Laske kummankin osan pinta-ala ja kerro ne keskenään.")],
   saanto="pallon-tilavuus"),
]
