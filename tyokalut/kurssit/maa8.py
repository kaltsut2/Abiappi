# -*- coding: utf-8 -*-
"""MAA8 Talousmatematiikka"""
from .apu import S, K, V, H, L, E, T, K2, M, h, oikea, vaara

LUKU = {"otsikko": "MAA8 Talousmatematiikka", "alaluvut": [
 {"otsikko": "8.1 Aritmeettinen lukujono ja summa", "sisalto": [
   K("Aritmeettisessa lukujonossa peräkkäisten termien erotus on vakio."),
   S("aritmeettinen-jono", "Aritmeettinen lukujono", r"a_1, \ a_1 + d, \ a_1 + 2d, \ldots",
     selitys="$a_1$ on ensimmäinen termi ja $d$ erotusluku."),
   S("aritmeettinen-termi", "Yleinen termi", r"a_n = a_1 + (n-1)d", r"n = 1, 2, 3, \ldots",
     "Kerroin on $n-1$, ei $n$ – ensimmäiseen termiin ei lisätä erotuslukua kertaakaan."),
   S("aritmeettinen-summa", "Aritmeettinen summa",
     r"\sum_{i=1}^{n} a_i = n \cdot \frac{a_1 + a_n}{2}",
     selitys="Termien lukumäärä kertaa ensimmäisen ja viimeisen keskiarvo.",
     viittaa=["suorakaidesaanto"]),
   H("Yleisimmässä virheessä käytetään kerrointa $n$ eikä $n-1$. Tarkista aina sijoittamalla $n = 1$."),
 ]},
 {"otsikko": "8.2 Geometrinen lukujono, summa ja sarja", "sisalto": [
   K("Geometrisessa lukujonossa peräkkäisten termien suhde on vakio."),
   S("geometrinen-jono", "Geometrinen lukujono", r"a_1, \ a_1 q, \ a_1 q^2, \ldots",
     selitys="$q$ on suhdeluku."),
   S("geometrinen-termi", "Yleinen termi", r"a_n = a_1 q^{n-1}", r"n = 1, 2, 3, \ldots",
     viittaa=["koron-korko", "eksponenttifunktio"]),
   S("geometrinen-summa", "Geometrinen summa",
     r"\sum_{i=1}^{n} a_i = \frac{a_1(1 - q^n)}{1 - q}", r"q \neq 1"),
   S("geometrinen-summa-yksi", "Geometrinen summa, kun $q = 1$",
     r"\sum_{i=1}^{n} a_i = n a_1",
     selitys="Kaikki termit ovat samat, joten summa on pelkkä kertolasku."),
   S("geometrinen-sarja", "Geometrinen sarja",
     r"\sum_{i=1}^{\infty} a_i = \frac{a_1}{1 - q}", r"|q| < 1",
     "Suppenee vain, kun suhdeluvun itseisarvo on alle yksi.",
     viittaa=["raja-arvo-aareton"]),
   H("Jos $|q| \\geq 1$, sarja hajaantuu eikä summalla ole äärellistä arvoa."),
 ]},
 {"otsikko": "8.3 Korkolaskut", "sisalto": [
   S("korkokanta", "Korkokanta", r"i = \frac{p}{100}", selitys="$p$ on korkoprosentti korkokaudelta."),
   S("yksinkertainen-korko", "Yksinkertainen korko", r"r = kit", r"0 \leq t \leq 1",
     "$k$ on alkuperäinen pääoma ja $t$ korkoaika korkokausina."),
   S("korkotekija", "Korkotekijä", r"q = 1 + \frac{p}{100}"),
   S("koron-korko", "Koron korko", r"K_n = K q^n",
     selitys="$n$ on korkokausien lukumäärä. Tämä on geometrinen lukujono.",
     viittaa=["geometrinen-termi", "jatkuva-korko"]),
   S("korkokausi", "Korkokausi vuoden sisällä",
     r"p = \frac{\text{vuotuinen korkoprosentti}}{m}",
     selitys="Kun vuodessa on $m$ korkokautta."),
   S("jatkuva-korko", "Jatkuva korko", r"K_t = K e^{\frac{p}{100} t}",
     selitys="$t$ on aika vuosina ja $p$ vuotuinen korkoprosentti."),
   H("Koron korko on geometrinen lukujono: pääoma kerrotaan joka kaudella samalla korkotekijällä."),
 ]},
 {"otsikko": "8.4 Nykyarvo ja diskonttaus", "sisalto": [
   S("nykyarvo", "Nykyarvo", r"K = \frac{K_n}{q^n}",
     selitys="Mikä pääoma tänään kasvaa summaksi $K_n$ $n$ kauden kuluttua.",
     viittaa=["potenssi-negatiivinen"]),
   S("diskonttaus", "Diskonttaus", r"K = K_n q^{-n}",
     selitys="Sama asia negatiivisella eksponentilla kirjoitettuna."),
   H("Nykyarvo on koron koron käänteisoperaatio: siinä missä kasvatetaan kertomalla, nykyarvossa jaetaan."),
 ]},
 {"otsikko": "8.5 Talletukset ja lainat", "sisalto": [
   S("annuiteetti", "Annuiteetti eli tasaerä",
     r"A = K q^n \cdot \frac{1 - q}{1 - q^n}",
     selitys="$K$ on lainapääoma, $q$ korkotekijä ja $n$ maksuerien lukumäärä."),
   S("annuiteetti-korkotekija", "Annuiteetin korkotekijä", r"q = 1 + \frac{p/m}{100}",
     selitys="$p$ on korkoprosentti korkokaudelta ja $m$ maksuerien määrä korkokaudessa."),
   S("tasaerien-summa", "Toistuvien talletusten loppuarvo",
     r"S_n = a \cdot \frac{q^n - 1}{q - 1}",
     selitys="Kun sama summa $a$ talletetaan joka kauden lopussa."),
 ]},
]}


# ---------------------------------------------------------------------------
# Tehtävät. Jokaisessa alaluvussa useita, ja perustelu kertoo miksi vastaus on
# oikea – ei vain mikä se on. Ks. maa3.py, jossa tapa on kuvattu.
# ---------------------------------------------------------------------------

TEHTAVAT = [
 # --- 8.1 Aritmeettinen lukujono ja summa -------------------------------
 T("maa8-saanto-aritmeettinen", "laskusaanto", "8.1 Aritmeettinen lukujono ja summa",
   "Aritmeettisessa jonossa peräkkäisten termien erotus on vakio $d$. "
   "Päästäkseen ensimmäisestä termistä $n$:nteen on otettava $n-1$ askelta, "
   "joten $a_n = a_1 + (n-1)d$. Kerroin on $n-1$ eikä $n$, koska ensimmäiseen "
   "termiin ei ole lisätty erotuslukua kertaakaan. Tarkistus käy sijoittamalla "
   "$n = 1$: kaavan on annettava $a_1$.",
   [oikea(kaava=r"a_n = a_1 + (n-1)d"),
    vaara("Kerroin on $n-1$, ei $n$. Sijoitus $n = 1$ antaisi tällä $a_1 + d$, vaikka ensimmäisen termin pitäisi olla $a_1$.", kaava=r"a_n = a_1 + nd"),
    vaara("Tämä on geometrinen jono, jossa kerrotaan suhdeluvulla. Aritmeettisessa lisätään erotusluku.", kaava=r"a_n = a_1 q^{n-1}"),
    vaara("Erotuslukua ei kerrota ensimmäisellä termillä vaan lisätään siihen. Tämä sekoittaa yhteen- ja kertolaskun.", kaava=r"a_n = a_1 \cdot (n-1)d")],
   kysymys="Mikä kaava antaa aritmeettisen lukujonon yleisen termin?",
   saanto="aritmeettinen-termi"),

 T("maa8-valivaihe-aritmeettinen-termi", "valivaihe", "8.1 Aritmeettinen lukujono ja summa",
   "Erotusluku on peräkkäisten termien erotus: $d = 11 - 7 = 4$. "
   "Sijoitetaan yleisen termin kaavaan: $a_{20} = 7 + (20-1) \\cdot 4 = "
   "7 + 76 = 83$. Huomaa kerroin $19$, ei $20$ – ensimmäisestä "
   "kahdenteenkymmenenteen termiin otetaan $19$ askelta.",
   [oikea(kaava=r"a_{20} = 7 + 19 \cdot 4 = 83"),
    vaara("Kerroin on $n-1 = 19$, ei $20$. Tämä antaa yhden askeleen liikaa eli $87$.", kaava=r"a_{20} = 7 + 20 \cdot 4 = 87"),
    vaara("Ensimmäinen termi on unohtunut. Kaavassa erotusluvut lisätään alkuarvoon, eivät korvaa sitä.", kaava=r"a_{20} = 19 \cdot 4 = 76"),
    vaara("Termit kerrottiin erotusluvun sijaan. Aritmeettisessa jonossa edetään yhteenlaskulla.", kaava=r"a_{20} = 7 \cdot 4^{19}")],
   kysymys="Aritmeettisen jonon alku on $7, 11, 15, \\ldots$. Mikä on 20. termi?",
   saanto="aritmeettinen-termi"),

 T("maa8-valivaihe-aritmeettinen-summa", "valivaihe", "8.1 Aritmeettinen lukujono ja summa",
   "Aritmeettinen summa on termien lukumäärä kertaa ensimmäisen ja viimeisen "
   "keskiarvo: $S_n = n \\cdot \\frac{a_1 + a_n}{2}$. Tässä $S_{10} = "
   "10 \\cdot \\frac{3 + 30}{2} = 10 \\cdot 16{,}5 = 165$. Kaavan idea on "
   "se, että jono on tasaisesti jakautunut, joten sen keskiarvo on "
   "päätepisteiden keskiarvo – tämä pätee vain aritmeettiselle jonolle.",
   [oikea(kaava=r"S_{10} = 10 \cdot \frac{3+30}{2} = 165"),
    vaara("Jako kahdella puuttuu. Tämä laskisi kymmenen kertaa päätearvojen summan, mikä on kaksinkertainen oikeaan nähden.", kaava=r"S_{10} = 10 \cdot (3+30) = 330"),
    vaara("Termien lukumäärällä kertominen puuttuu. Tämä on vain jonon keskiarvo, ei summa.", kaava=r"S_{10} = \frac{3+30}{2} = 16{,}5"),
    vaara("Tässä on käytetty pelkkää ensimmäistä termiä. Summaan vaikuttavat kaikki termit, joten myös viimeinen tarvitaan.", kaava=r"S_{10} = 10 \cdot 3 = 30")],
   kysymys="Aritmeettisen jonon ensimmäinen termi on $3$, kymmenes $30$. Mikä on kymmenen termin summa?",
   saanto="aritmeettinen-summa"),

 T("maa8-valivaihe-erotusluku", "valivaihe", "8.1 Aritmeettinen lukujono ja summa",
   "Kaavaa käytetään takaperin. Yleisestä termistä $a_8 = a_1 + 7d$ saadaan "
   "$38 = 10 + 7d$, josta $7d = 28$ ja $d = 4$. Kerroin on $8-1 = 7$, mikä "
   "on tässä ratkaisevaa: kahdeksalla jaettaessa vastaus olisi $3{,}5$ ja "
   "väärä. Tarkistus: $10 + 7 \\cdot 4 = 38$.",
   [oikea(kaava=r"38 = 10 + 7d \ \Rightarrow\ d = 4"),
    vaara("Kerroin on $n-1 = 7$, ei $8$. Ensimmäisestä kahdeksanteen termiin otetaan seitsemän askelta, ei kahdeksaa.", kaava=r"38 = 10 + 8d \ \Rightarrow\ d = 3{,}5"),
    vaara("Ensimmäinen termi on jäänyt vähentämättä. Erotusluvut kattavat vain matkan $10$:stä $38$:aan eli $28$, ei koko lukua $38$.", kaava=r"d = \frac{38}{7}"),
    vaara("Termien erotus jaetaan askelten määrällä, ei termien numeroiden erotuksella kerrottuna. Tämä sekoittaa suuruudet ja järjestysluvut.", kaava=r"d = 38 - 10 = 28")],
   kysymys="Aritmeettisen jonon ensimmäinen termi on $10$ ja kahdeksas $38$. Mikä on erotusluku?",
   saanto="aritmeettinen-termi"),

 T("maa8-perustelu-n-miinus-yksi", "perustelu", "8.1 Aritmeettinen lukujono ja summa",
   "Erotusluku kuvaa yhtä askelta termistä seuraavaan. Ensimmäinen termi on "
   "lähtöpiste, johon ei ole vielä otettu yhtään askelta, joten siihen ei "
   "lisätä $d$:tä kertaakaan. Toiseen termiin on otettu yksi askel, "
   "kolmanteen kaksi ja $n$:nteen siis $n-1$. Tarkistuskeino on aina sama: "
   "sijoita $n = 1$ ja katso, palauttaako kaava $a_1$:n.",
   [oikea(teksti="Ensimmäiseen termiin ei ole otettu yhtään askelta, joten askelia on yksi vähemmän kuin termejä."),
    vaara("Kyse ei ole indeksoinnin aloituskohdasta vaan siitä, montako askelta otetaan. Vaikka numerointi alkaisi nollasta, askelia olisi yhä yksi vähemmän kuin termejä.", teksti="Koska indeksointi alkaa ykkösestä eikä nollasta."),
    vaara("Kaava ei ole likiarvo vaan täsmällinen. Se antaa jokaisen termin tarkalleen oikein.", teksti="Koska kaava on likiarvo, joka toimii paremmin näin."),
    vaara("Erotusluku on vakio koko jonossa – juuri se tekee jonosta aritmeettisen. Muuttuva erotus tarkoittaisi jotain muuta jonoa.", teksti="Koska erotusluku muuttuu jonon edetessä.")],
   kysymys="Miksi yleisen termin kaavassa on kerroin $n-1$ eikä $n$?",
   saanto="aritmeettinen-termi"),

 M("maa8-miten-saastot", "8.1 Aritmeettinen lukujono ja summa",
   "Henkilö säästää ensimmäisenä kuukautena 50 euroa ja kasvattaa summaa 10 eurolla joka kuukausi. Paljonko hän on säästänyt kahden vuoden jälkeen?",
   "Kuukausisummat muodostavat aritmeettisen jonon, jossa $a_1 = 50$ ja "
   "$d = 10$. Kysytty on näiden summa 24 kuukaudelta, ei viimeinen termi. "
   "Viimeinen termi tarvitaan kuitenkin ensin: $a_{24} = 50 + 23 \\cdot 10 = "
   "280$. Sen jälkeen summakaava antaa $S_{24} = 24 \\cdot \\frac{50+280}{2} "
   "= 24 \\cdot 165 = 3960$ euroa. Kaksivaiheisuus on tässä olennaista – "
   "summakaava tarvitsee viimeisen termin, joka ei ole annettu.",
   [oikea(teksti="Laske ensin 24. termi yleisen termin kaavalla ja sijoita sitten aritmeettisen summan kaavaan."),
    vaara("Tämä antaa vain viimeisen kuukauden säästön, ei kertynyttä kokonaissummaa. Kysymys koskee koko kahden vuoden säästöä.", teksti="Laske 24. termi yleisen termin kaavalla."),
    vaara("Säästö kasvaa kuukausittain, joten kaikki kuukaudet eivät ole samansuuruisia. Tämä aliarvioisi summan reilusti.", teksti="Kerro ensimmäinen kuukausisumma 24:llä."),
    vaara("Summa kasvaa tasaisesti lisäämällä, ei kertomalla, joten kyseessä on aritmeettinen eikä geometrinen jono.", teksti="Käytä geometrisen summan kaavaa suhdeluvulla $\\frac{60}{50}$.")],
   saanto="aritmeettinen-summa"),
]

TEHTAVAT += [
 # --- 8.2 Geometrinen lukujono, summa ja sarja --------------------------
 T("maa8-saanto-geometrinen", "laskusaanto", "8.2 Geometrinen lukujono, summa ja sarja",
   "Geometrisessa jonossa peräkkäisten termien suhde on vakio $q$, eli "
   "edellinen kerrotaan aina samalla luvulla. Ensimmäisestä $n$:nteen "
   "termiin kerrotaan $n-1$ kertaa, joten $a_n = a_1 q^{n-1}$. Eksponentti on "
   "siis sama kuin askelten määrä – täysin samasta syystä kuin aritmeettisen "
   "jonon kerroin $n-1$, vain yhteenlasku on vaihtunut kertolaskuksi.",
   [oikea(kaava=r"a_n = a_1 q^{n-1}"),
    vaara("Aritmeettisessa jonossa lisätään vakio. Geometrisessa kerrotaan, mikä tuottaa aivan eri kasvuvauhdin.", kaava=r"a_n = a_1 + (n-1)d"),
    vaara("Eksponentti on $n-1$, ei $n$. Sijoitus $n=1$ antaisi tällä $a_1 q$, vaikka ensimmäisen termin pitäisi olla $a_1$.", kaava=r"a_n = a_1 q^n"),
    vaara("Toistuva kertominen on potenssi, ei kertolasku. Tämä kasvaisi lineaarisesti, ei geometrisesti.", kaava=r"a_n = a_1 \cdot n q")],
   kysymys="Mikä kaava antaa geometrisen lukujonon yleisen termin?", saanto="geometrinen-termi"),

 T("maa8-valivaihe-geometrinen-termi", "valivaihe", "8.2 Geometrinen lukujono, summa ja sarja",
   "Suhdeluku on peräkkäisten termien osamäärä: $q = \\frac{12}{4} = 3$. "
   "Sijoitus yleiseen termiin antaa $a_6 = 4 \\cdot 3^{6-1} = 4 \\cdot 243 = "
   "972$. Eksponentti on $5$, koska ensimmäisestä kuudenteen termiin "
   "kerrotaan viisi kertaa.",
   [oikea(kaava=r"a_6 = 4 \cdot 3^5 = 972"),
    vaara("Eksponentti on $n-1 = 5$, ei $6$. Tämä kertoo yhden kerran liikaa ja antaa kolminkertaisen tuloksen.", kaava=r"a_6 = 4 \cdot 3^6 = 2916"),
    vaara("Suhdeluku on osamäärä, ei erotus. Geometrisessa jonossa termit kerrotaan, eikä $12 - 4 = 8$ ole suhdeluku.", kaava=r"a_6 = 4 \cdot 8^5"),
    vaara("Tämä on aritmeettinen kaava, joka lisäisi vakion. Jonossa $4, 12, 36$ erotus ei ole vakio vaan suhde on.", kaava=r"a_6 = 4 + 5 \cdot 3 = 19")],
   kysymys="Geometrisen jonon alku on $4, 12, 36, \\ldots$. Mikä on kuudes termi?",
   saanto="geometrinen-termi"),

 T("maa8-valivaihe-geometrinen-summa", "valivaihe", "8.2 Geometrinen lukujono, summa ja sarja",
   "Geometrinen summa lasketaan kaavalla $S_n = \\frac{a_1(1-q^n)}{1-q}$. "
   "Sijoitus antaa $S_5 = \\frac{2(1-3^5)}{1-3} = \\frac{2(1-243)}{-2} = "
   "\\frac{-484}{-2} = 242$. Negatiiviset merkit kumoavat toisensa, mikä on "
   "tavallista kun $q > 1$ – tuloksen on silti oltava positiivinen, mikä "
   "toimii tarkistuksena.",
   [oikea(kaava=r"S_5 = \frac{2(1-3^5)}{1-3} = 242"),
    vaara("Merkki on väärin: nimittäjä on $1-q$, ei $q-1$, ellei samalla käännetä osoittajaa. Sekaisin mennessä tulos on negatiivinen, mikä on mahdotonta positiivisille termeille.", kaava=r"S_5 = \frac{2(1-3^5)}{3-1} = -242"),
    vaara("Tämä on viides termi, ei viiden termin summa. Summa on selvästi suurempi kuin yksikään yksittäinen termi.", kaava=r"a_5 = 2 \cdot 3^4 = 162"),
    vaara("Tämä on aritmeettisen summan kaava, joka olettaa tasaisen kasvun. Geometrisessa jonossa termit kasvavat kiihtyvästi.", kaava=r"S_5 = 5 \cdot \frac{2+162}{2} = 410")],
   kysymys="Geometrisen jonon ensimmäinen termi on $2$ ja suhdeluku $3$. Mikä on viiden termin summa?",
   saanto="geometrinen-summa"),

 T("maa8-ehto-sarja", "maarittelyehto", "8.2 Geometrinen lukujono, summa ja sarja",
   "Ääretön geometrinen sarja suppenee vain kun $|q| < 1$. Silloin termit "
   "pienenevät kohti nollaa ja summa lähestyy äärellistä arvoa "
   "$\\frac{a_1}{1-q}$. Jos $|q| \\geq 1$, termit eivät pienene – ne pysyvät "
   "samankokoisina tai kasvavat – joten summa kasvaa rajatta. Itseisarvo on "
   "olennainen: myös negatiivinen suhdeluku kelpaa, kunhan se on "
   "itseisarvoltaan alle yksi, jolloin termit vuorottelevat merkiltään mutta "
   "kutistuvat silti.",
   [oikea(kaava=r"|q| < 1"),
    vaara("Negatiivinen suhdeluku kelpaa. Esimerkiksi $q = -\\frac{1}{2}$ tuottaa suppenevan sarjan, jonka termit vuorottelevat positiivisten ja negatiivisten välillä mutta pienenevät.", kaava=r"q > 0"),
    vaara("Tämä on juuri hajaantumisen ehto. Termit kasvavat, joten summalla ei ole äärellistä arvoa.", kaava=r"|q| > 1"),
    vaara("Ehto $q \\neq 1$ riittää äärelliselle summalle, muttei äärettömälle sarjalle. Esimerkiksi $q = 2$ täyttää tämän mutta sarja hajaantuu.", kaava=r"q \neq 1")],
   kysymys="Millä ehdolla geometrinen sarja suppenee?", saanto="geometrinen-sarja"),

 T("maa8-valivaihe-sarja-summa", "valivaihe", "8.2 Geometrinen lukujono, summa ja sarja",
   "Ensin tarkistetaan suppeneminen: $|q| = 0{,}5 < 1$, joten sarjalla on "
   "äärellinen summa. Kaava antaa $S = \\frac{a_1}{1-q} = \\frac{8}{1-0{,}5} "
   "= \\frac{8}{0{,}5} = 16$. Tulos on järkevä: summa on kaksinkertainen "
   "ensimmäiseen termiin nähden, koska jokainen termi on edellisen puolikas.",
   [oikea(kaava=r"S = \frac{8}{1-0{,}5} = 16"),
    vaara("Nimittäjä on $1-q$, ei $q$. Pelkällä suhdeluvulla jakaminen antaisi täysin eri tuloksen eikä vastaisi mitään.", kaava=r"S = \frac{8}{0{,}5} \cdot 0{,}5"),
    vaara("Merkki on väärinpäin: $1-0{,}5 = 0{,}5$, mutta $0{,}5-1 = -0{,}5$ antaisi negatiivisen summan, mikä on mahdotonta positiivisille termeille.", kaava=r"S = \frac{8}{0{,}5-1} = -16"),
    vaara("Tämä on äärellisen summan kaava, joka vaatisi termien lukumäärän $n$. Äärettömässä sarjassa termejä ei ole rajallista määrää.", kaava=r"S = \frac{8(1-0{,}5^n)}{1-0{,}5}")],
   kysymys="Geometrisen sarjan ensimmäinen termi on $8$ ja suhdeluku $0{,}5$. Mikä on sarjan summa?",
   saanto="geometrinen-sarja"),
]

TEHTAVAT += [
 K2("maa8-kuvaaja-geometrinen", "8.2 Geometrinen lukujono, summa ja sarja",
    "Mikä kuvaaja vastaa yhtälöä?", r"y = 2 \cdot 1{,}5^x", "2*1.5^x",
    [h("venyta", 3), h("pysty", 3), h("peilaaY")],
    "Eksponenttifunktion kaksi lukua näkyvät kuvaajassa eri tavoin. "
    "Kerroin $2$ on alkuarvo: kun $x = 0$, niin $1{,}5^0 = 1$ ja $y = 2$, "
    "joten käyrä lähtee kohdasta $2$. Kantaluku $1{,}5$ kertoo kasvuvauhdin: "
    "jokainen yksikön askel kertoo arvon puolitoistakertaiseksi, joten käyrä "
    "nousee kiihtyvästi eikä tasaisesti. Koska kantaluku on ykköstä suurempi, "
    "käyrä kasvaa – alle ykkösen kantaluvulla se laskisi.",
    ikkuna={"x0": 0, "x1": 8, "y0": 0, "y1": 30}, saanto="geometrinen-termi"),
]

TEHTAVAT += [
 # --- 8.3 Korkolaskut ----------------------------------------------------
 T("maa8-saanto-korko", "laskusaanto", "8.3 Korkolaskut",
   "Koron korossa pääoma kerrotaan joka korkokaudella samalla korkotekijällä "
   "$q = 1 + \\frac{p}{100}$. Kahden kauden jälkeen kerrotaan kahdesti, "
   "$n$ kauden jälkeen $n$ kertaa, joten $K_n = Kq^n$. Kaava on siis "
   "geometrinen lukujono: toistuva kertominen tuottaa potenssin. Huomaa ero "
   "aritmeettiseen jonoon – yksinkertaisessa korossa lisättäisiin sama summa "
   "joka kerta, jolloin kasvu olisi lineaarista.",
   [oikea(kaava=r"K_n = K q^n"),
    vaara("Tämä on yksinkertainen korko, jossa korkoa kertyy vain alkuperäiselle pääomalle. Koron korossa myös kertynyt korko kasvaa korkoa.", kaava=r"K_n = K(1 + ni)"),
    vaara("Toistuva kertominen on potenssi, ei kertolasku kausien määrällä. Kahden kauden jälkeen pääoma on $Kq \\cdot q$, ei $K \\cdot 2q$.", kaava=r"K_n = K q n"),
    vaara("Jatkuva korko on oma mallinsa, jossa korkoa kertyy koko ajan eikä kausittain. Se antaa hieman suuremman tuloksen samalla korkoprosentilla.", kaava=r"K_n = K e^{qn}")],
   kysymys="Mikä kaava antaa kasvaneen pääoman koron korolla?", saanto="koron-korko"),

 T("maa8-valivaihe-korkotekija", "valivaihe", "8.3 Korkolaskut",
   "Korkotekijä on $q = 1 + \\frac{p}{100} = 1 + \\frac{4}{100} = 1{,}04$. "
   "Ykkönen säilyttää alkuperäisen pääoman ja $\\frac{p}{100}$ lisää koron, "
   "joten kertominen $1{,}04$:llä kasvattaa summaa neljä prosenttia. Pelkkä "
   "$0{,}04$ antaisi vain koron määrän ilman pääomaa – virhe, joka kutistaa "
   "tuloksen murto-osaan.",
   [oikea(kaava=r"q = 1 + \frac{4}{100} = 1{,}04"),
    vaara("Ykkönen puuttuu, joten pääoma katoaisi ja jäljelle jäisi pelkkä korko. Tällä kertoimella 1000 euroa kutistuisi 40 euroon.", kaava=r"q = \frac{4}{100} = 0{,}04"),
    vaara("Korkoprosenttia ei jaeta sadalla, jolloin kerroin on moninkertainen. Tämä viisinkertaistaisi pääoman joka kaudella.", kaava=r"q = 1 + 4 = 5"),
    vaara("Tämä vähentäisi neljä prosenttia. Miinus kuuluisi arvonalennukseen, ei koron kertymiseen.", kaava=r"q = 1 - \frac{4}{100} = 0{,}96")],
   kysymys="Korkoprosentti on $4\\,\\%$. Mikä on korkotekijä?",
   saanto="korkotekija"),

 T("maa8-valivaihe-korko-luku", "valivaihe", "8.3 Korkolaskut",
   "Korkotekijä on $q = 1{,}05$ ja korkokausia kolme, joten "
   "$K_3 = 2000 \\cdot 1{,}05^3 = 2000 \\cdot 1{,}157625 = 2315{,}25$ euroa. "
   "Tulos on hieman suurempi kuin yksinkertaisella korolla laskettu "
   "$2000 + 3 \\cdot 100 = 2300$, ja ero $15{,}25$ euroa on juuri se korko, "
   "joka on kertynyt korolle.",
   [oikea(kaava=r"K_3 = 2000 \cdot 1{,}05^3 = 2315{,}25"),
    vaara("Tämä on yksinkertainen korko, josta puuttuu korolle kertyvä korko. Ero on pieni kolmessa vuodessa mutta kasvaa nopeasti pidemmällä ajalla.", kaava=r"K_3 = 2000 + 3 \cdot 100 = 2300"),
    vaara("Eksponentin paikalla on kerroin. Kolmella kertominen antaisi $6300$ euroa, mikä olisi yli kolminkertainen alkupääomaan nähden.", kaava=r"K_3 = 2000 \cdot 1{,}05 \cdot 3 = 6300"),
    vaara("Korkotekijästä puuttuu ykkönen, jolloin pääoma katoaa laskusta ja jäljelle jää häviävän pieni luku.", kaava=r"K_3 = 2000 \cdot 0{,}05^3 = 0{,}25")],
   kysymys="Paljonko 2000 euroa on kasvanut kolmessa vuodessa $5\\,\\%$ vuosikorolla?",
   saanto="koron-korko"),

 T("maa8-ehto-korkokausi", "maarittelyehto", "8.3 Korkolaskut",
   "Kaavassa $K_n = Kq^n$ eksponentti $n$ on korkokausien lukumäärä, ei "
   "välttämättä vuosien. Jos korko lasketaan kuukausittain, korkoprosentti "
   "jaetaan kahdellatoista ja kausia on $12$ vuodessa. Kaavan käyttö "
   "edellyttää siis, että korkoprosentti ja kausien määrä on ilmoitettu "
   "samassa yksikössä – vuosikorko vuosikausille, kuukausikorko "
   "kuukausikausille. Tämän sekoittaminen on tyypillinen virhe "
   "lainatehtävissä.",
   [oikea(teksti="Korkoprosentti ja kausien lukumäärä on ilmoitettava samaa korkokautta kohti."),
    vaara("Korkokauden ei tarvitse olla vuosi. Pankit laskevat koron usein kuukausittain tai neljännesvuosittain, ja kaava toimii silloinkin.", teksti="Korkokauden on oltava yksi vuosi."),
    vaara("Korkoprosentti saa olla mikä tahansa positiivinen luku. Kaava ei aseta sille ylärajaa.", teksti="Korkoprosentin on oltava alle $10\\,\\%$."),
    vaara("Kausien lukumäärän ei tarvitse olla kokonaisluku – murto-osaisella eksponentilla kaava antaa välivaiheen arvon. Kokonaisluku on vain tavallisin tapaus.", teksti="Kausien lukumäärän on oltava kokonaisluku.")],
   kysymys="Mitä kaavan $K_n = Kq^n$ käyttö edellyttää?",
   saanto="korkokausi"),

 T("maa8-perustelu-korko", "perustelu", "8.3 Korkolaskut",
   "Geometrisen lukujonon tunnusmerkki on, että peräkkäisten termien suhde on "
   "vakio – eli edellinen kerrotaan aina samalla luvulla. Koron korossa "
   "pääoma kerrotaan joka kaudella korkotekijällä $q$, joten peräkkäisten "
   "pääomien suhde on aina $q$. Tämä on täsmälleen geometrisen jonon "
   "määritelmä, ja siksi kaava $K_n = Kq^n$ on sama kuin yleisen termin kaava "
   "$a_n = a_1 q^{n-1}$ – ero on vain siinä, että $K$ on nollas termi eikä "
   "ensimmäinen.",
   [oikea(teksti="Koron korossa pääoma kerrotaan joka kaudella samalla korkotekijällä."),
    vaara("Saman summan lisääminen tuottaisi aritmeettisen jonon ja lineaarisen kasvun. Niin käy yksinkertaisessa korossa, jossa korko lasketaan vain alkupääomalle.", teksti="Pääomaan lisätään joka kaudella sama summa."),
    vaara("Korkoprosentti pysyy samana koko ajan. Kasvava on euromääräinen korko, koska se lasketaan yhä suuremmasta pääomasta.", teksti="Korkoprosentti kasvaa joka kaudella."),
    vaara("Jatkuva korko on eri malli, jossa korkoa kertyy koko ajan eikä kausittain. Se johtaa eksponenttifunktioon $e$-kantaisena, ei geometriseen lukujonoon.", teksti="Korkoa kertyy jatkuvasti.")],
   kysymys="Millä perustellaan, että koron korolla kasvava pääoma muodostaa geometrisen lukujonon?",
   saanto="koron-korko"),

 T("maa8-kuvaaja-korko", "kuvaaja", "8.3 Korkolaskut",
   "Koron korolla pääoma kerrotaan joka vuosi samalla luvulla, mikä tuottaa "
   "eksponentiaalisen kasvun: muuttuja on eksponentissa, ei kantalukuna. "
   "Kuvaaja lähtee alkupääomasta $1000$ ja nousee kiihtyvästi – alussa ero "
   "lineaariseen kasvuun on pieni, mutta vuosien myötä se kasvaa. Juuri tämä "
   "kiihtyminen erottaa koron koron yksinkertaisesta korosta.",
   [oikea(lauseke="1000*1.05^x"),
    vaara("Tämä on yksinkertainen korko: sama 50 euroa lisätään joka vuosi, jolloin kuvaaja on suora. Koron korossa lisäys kasvaa vuosi vuodelta.", lauseke="1000+50*x"),
    vaara("Neliöjuuri kasvaa yhä hitaammin, mutta korkoa kertyy yhä nopeammin. Käyrän kaarevuus on väärinpäin.", lauseke="1000*sqrt(x)"),
    vaara("Muuttuja ja kantaluku ovat vaihtaneet paikkaa. Potenssifunktiossa $x^{1{,}05}$ kasvu on lähes lineaarista, kun eksponenttifunktiossa $1{,}05^x$ se kiihtyy.", lauseke="1000*x^1.05")],
   kysymys="Mikä kuvaaja esittää 1000 euron pääomaa 5 %:n koron korolla?",
   ikkuna={"x0": 0, "x1": 20, "y0": 900, "y1": 2800}, saanto="koron-korko"),

 # --- 8.4 Nykyarvo ja diskonttaus ---------------------------------------
 T("maa8-saanto-nykyarvo", "laskusaanto", "8.4 Nykyarvo ja diskonttaus",
   "Nykyarvo on koron koron käänteisoperaatio. Koska pääoma kasvaa "
   "kertomalla, $K_n = Kq^n$, niin taaksepäin mentäessä jaetaan: "
   "$K = \\frac{K_n}{q^n}$. Sama asia voidaan kirjoittaa negatiivisella "
   "eksponentilla muodossa $K = K_n q^{-n}$ – ne ovat sama kaava. Nykyarvo "
   "on aina pienempi kuin tuleva summa, mikä toimii tarkistuksena.",
   [oikea(kaava=r"K = \frac{K_n}{q^n}"),
    vaara("Tämä kasvattaa summaa eteenpäin ajassa. Nykyarvossa liikutaan toiseen suuntaan, joten jaetaan.", kaava=r"K = K_n q^n"),
    vaara("Kausien määrä kuuluu eksponenttiin, ei kertoimeksi. Tämä aliarvioisi koron vaikutuksen rajusti pitkillä ajoilla.", kaava=r"K = \frac{K_n}{qn}"),
    vaara("Koron vähentäminen summasta ei vastaa diskonttausta, koska korko lasketaan nykyarvosta eikä tulevasta summasta.", kaava=r"K = K_n - K_n \cdot \frac{p}{100}")],
   kysymys="Millä lasketaan tulevan summan $K_n$ nykyarvo?",
   saanto="nykyarvo"),

 T("maa8-valivaihe-nykyarvo", "valivaihe", "8.4 Nykyarvo ja diskonttaus",
   "Haetaan summaa, joka viidessä vuodessa kolmen prosentin korolla kasvaa "
   "kymmeneentuhanteen. Koron korosta $10000 = K \\cdot 1{,}03^5$, josta "
   "$K = \\frac{10000}{1{,}03^5} \\approx 8626$ euroa. Jakolasku on oikea "
   "suunta, koska liikutaan ajassa taaksepäin. Tulos on pienempi kuin "
   "$10000$, kuten pitääkin.",
   [oikea(kaava=r"K = \frac{10000}{1{,}03^5}"),
    vaara("Tämä kasvattaisi kymmentätuhatta vielä viisi vuotta eteenpäin. Vastaus olisi suurempi kuin tavoite, mikä on väärin päin.", kaava=r"K = 10000 \cdot 1{,}03^5"),
    vaara("Korkotekijä on $1{,}03$, ei $0{,}03$. Ykkönen edustaa alkuperäistä pääomaa, ja ilman sitä tulos kasvaa valtavaksi.", kaava=r"K = \frac{10000}{0{,}03^5}"),
    vaara("Kausien määrä on eksponentti, ei kerroin. Tämä olettaisi koron kertyvän lineaarisesti.", kaava=r"K = \frac{10000}{1{,}03 \cdot 5}")],
   kysymys="Paljonko on tänään talletettava, jotta 3 %:n vuosikorolla saadaan 5 vuodessa 10 000 €?",
   saanto="nykyarvo"),

 T("maa8-perustelu-diskonttaus", "perustelu", "8.4 Nykyarvo ja diskonttaus",
   "Potenssisääntö $a^{-n} = \\frac{1}{a^n}$ tekee näistä saman kaavan: "
   "$K_n q^{-n} = \\frac{K_n}{q^n}$. Kirjoitustapa on siis makuasia, ei "
   "matemaattinen ero. Negatiivinen eksponentti on käytännöllinen, koska se "
   "näyttää suunnan: positiivinen $n$ vie ajassa eteenpäin ja negatiivinen "
   "taaksepäin. Samalla se tekee laskimen käytöstä sujuvampaa, kun koko "
   "lauseke on yhtä tuloa.",
   [oikea(teksti="Ne ovat sama kaava: potenssisäännön $a^{-n} = \\frac{1}{a^n}$ nojalla jakaminen ja negatiivinen eksponentti tarkoittavat samaa."),
    vaara("Kaavat antavat täsmälleen saman tuloksen, eivät eri tarkkuuksia. Kyse on vain kirjoitustavasta.", teksti="Diskonttaus on likimääräinen, nykyarvo tarkka."),
    vaara("Kumpikin käy mihin tahansa aikaväliin. Kausien määrä ei vaikuta siihen, kumpaa merkintää käytetään.", teksti="Diskonttaus toimii vain lyhyille ajoille."),
    vaara("Korkotekijä on molemmissa sama $q$. Negatiivinen eksponentti ei muuta korkotekijää vaan kertoo laskusuunnan.", teksti="Diskonttauksessa käytetään eri korkotekijää.")],
   kysymys="Mitä eroa on kaavoilla $K = \\frac{K_n}{q^n}$ ja $K = K_n q^{-n}$?",
   saanto="diskonttaus"),

 T("maa8-valivaihe-nykyarvo-vertailu", "valivaihe", "8.4 Nykyarvo ja diskonttaus",
   "Eri aikoina maksettavia summia ei voi verrata suoraan, koska raha "
   "kasvaa korkoa. Vertailu tehdään siirtämällä molemmat samaan hetkeen, "
   "yleensä nykyhetkeen. Tuhannen euron nykyarvo kahden vuoden päästä "
   "viiden prosentin korolla on $\\frac{1000}{1{,}05^2} \\approx 907$ euroa, "
   "mikä on vähemmän kuin tänään saatava $950$. Tänään maksettava summa on "
   "siis arvokkaampi.",
   [oikea(kaava=r"\frac{1000}{1{,}05^2} \approx 907 < 950"),
    vaara("Suora vertailu jättää huomiotta ajan arvon. Tuhat euroa kahden vuoden päästä ei ole sama asia kuin tuhat euroa tänään.", kaava=r"1000 > 950"),
    vaara("Tässä tuleva summa on kasvatettu entisestään eteenpäin. Vertailuun molemmat on siirrettävä samaan hetkeen, ei eri suuntiin.", kaava=r"1000 \cdot 1{,}05^2 \approx 1103"),
    vaara("Korkoa ei vähennetä prosentteina summasta, koska korko lasketaan nykyarvolle. Oikea tapa on jakaa korkotekijän potenssilla.", kaava=r"1000 - 2 \cdot 50 = 900")],
   kysymys="Kumpi on arvokkaampi: $950$ euroa tänään vai $1000$ euroa kahden vuoden päästä, kun korko on $5\\,\\%$?",
   saanto="nykyarvo"),

 # --- 8.5 Talletukset ja lainat -----------------------------------------
 T("maa8-saanto-tasaerat", "laskusaanto", "8.5 Talletukset ja lainat",
   "Kun sama summa $a$ talletetaan joka kauden lopussa, jokainen talletus "
   "ehtii kasvaa eri ajan: ensimmäinen pisimpään, viimeinen ei lainkaan. "
   "Loppuarvot muodostavat siis geometrisen jonon, jonka summa on "
   "$S_n = a \\cdot \\frac{q^n-1}{q-1}$. Kaava on geometrisen summan kaava "
   "toisin päin kirjoitettuna – kumpikin muoto antaa saman tuloksen, mutta "
   "tämä on kätevämpi kun $q > 1$, koska merkit pysyvät positiivisina.",
   [oikea(kaava=r"S_n = a \cdot \frac{q^n - 1}{q - 1}"),
    vaara("Pelkkä kertolasku olettaisi, ettei talletuksille kerry korkoa. Silloin kyseessä olisi sukanvarsi, ei tili.", kaava=r"S_n = a \cdot n"),
    vaara("Tämä kasvattaa vain yhtä talletusta $n$ kautta. Talletuksia on $n$ kappaletta, ja ne ovat kertyneet eri aikoina.", kaava=r"S_n = a q^n"),
    vaara("Tämä on annuiteetti eli lainan tasaerä, joka vastaa päinvastaiseen kysymykseen: paljonko on maksettava, jotta velka tulee maksetuksi.", kaava=r"A = K q^n \cdot \frac{1-q}{1-q^n}")],
   kysymys="Millä lasketaan toistuvien yhtä suurten talletusten loppuarvo?",
   saanto="tasaerien-summa"),

 T("maa8-ehto-annuiteetti", "maarittelyehto", "8.5 Talletukset ja lainat",
   "Annuiteettikaavassa $q$ on korkotekijä yhtä maksukautta kohti, ja $n$ on "
   "maksuerien lukumäärä. Jos erät maksetaan kuukausittain mutta korko on "
   "annettu vuodessa, kumpikin on muunnettava kuukausitasolle: korkoprosentti "
   "jaetaan kahdellatoista ja vuodet kerrotaan kahdellatoista. Pelkän toisen "
   "muuntaminen on tavallisin virhe lainatehtävissä, ja se vääristää "
   "tuloksen moninkertaisesti.",
   [oikea(teksti="Korkotekijä ja erien lukumäärä on muunnettava samaa maksukautta kohti."),
    vaara("Laina-ajan pituudella ei ole ylärajaa. Kaava toimii yhtä hyvin viiden kuin kolmenkymmenen vuoden lainalle.", teksti="Laina-ajan on oltava korkeintaan 20 vuotta."),
    vaara("Korkoprosentti saa vaihdella eri lainoissa, ja kaava käyttää sitä mikä kulloinkin on. Vakioisuus koskee laina-aikaa, ei kaavan käyttökelpoisuutta.", teksti="Korkoprosentin on oltava sama kaikissa lainoissa."),
    vaara("Erien ei tarvitse olla vuosittaisia. Tavallisin tapaus on juuri kuukausierä, jolloin kausi on kuukausi.", teksti="Maksuerien on oltava vuosittaisia.")],
   kysymys="Mitä annuiteettikaavan käyttö edellyttää, kun erät maksetaan kuukausittain?",
   saanto="annuiteetti-korkotekija"),

 T("maa8-valivaihe-kuukausikorko", "valivaihe", "8.5 Talletukset ja lainat",
   "Vuotuinen korkoprosentti jaetaan korkokausien määrällä: kuukausikorko on "
   "$\\frac{6}{12} = 0{,}5\\,\\%$, joten korkotekijä on $q = 1 + "
   "\\frac{0{,}5}{100} = 1{,}005$. Erien määrä muunnetaan samalla: viisi "
   "vuotta on $5 \\cdot 12 = 60$ kuukausierää. Molemmat muunnokset on "
   "tehtävä, muuten korko ja aika puhuvat eri yksiköissä.",
   [oikea(kaava=r"q = 1 + \frac{6/12}{100} = 1{,}005"),
    vaara("Tässä on käytetty vuosikorkoa sellaisenaan kuukausierille. Korko kertyisi kaksitoistakertaisena, ja laina maksettaisiin moninkertaisesti takaisin.", kaava=r"q = 1 + \frac{6}{100} = 1{,}06"),
    vaara("Jako on tehty kahdellatoista korkotekijän jälkeen, ei korkoprosentille. Tämä kutistaisi koko pääoman murto-osaan.", kaava=r"q = \frac{1{,}06}{12}"),
    vaara("Ykkönen puuttuu, jolloin pääoma häviää laskusta ja jäljelle jää pelkkä koron osuus.", kaava=r"q = \frac{0{,}5}{100} = 0{,}005")],
   kysymys="Vuosikorko on $6\\,\\%$ ja erät maksetaan kuukausittain. Mikä on korkotekijä?",
   saanto="annuiteetti-korkotekija"),

 T("maa8-perustelu-annuiteetti", "perustelu", "8.5 Talletukset ja lainat",
   "Tasaerälainassa jokainen maksuerä on yhtä suuri, mutta sen jakautuminen "
   "muuttuu: alussa suurin osa erästä on korkoa, koska velkaa on paljon "
   "jäljellä. Kun pääomaa lyhennetään, korkoa kertyy vähemmän ja yhä suurempi "
   "osa erästä menee lyhennykseen. Tasalyhennyslainassa on päinvastoin: "
   "lyhennys on vakio ja erän kokonaissumma pienenee ajan myötä, koska korko "
   "vähenee.",
   [oikea(teksti="Erä pysyy samana, mutta koron osuus pienenee ja lyhennyksen osuus kasvaa ajan myötä."),
    vaara("Tasaerälainassa nimenomaan erä on vakio ja lyhennys muuttuu. Vakio lyhennys kuuluu tasalyhennyslainaan, jossa erän suuruus taas vaihtelee.", teksti="Lyhennys pysyy samana ja korko muuttuu."),
    vaara("Korkoprosentti ei muutu, ellei lainassa ole erikseen vaihtuvaa korkoa. Muuttuva on euromääräinen korko, koska velkapääoma pienenee.", teksti="Korkoprosentti laskee laina-ajan kuluessa."),
    vaara("Korkoa kertyy koko laina-ajan, mutta yhä vähemmän pääoman pienentyessä. Viimeisessäkin erässä on korko-osuus.", teksti="Korkoa kertyy vain laina-ajan alussa.")],
   kysymys="Miten tasaerälainan maksuerä jakautuu korkoon ja lyhennykseen laina-ajan kuluessa?",
   saanto="annuiteetti"),

 M("maa8-miten-laina", "8.5 Talletukset ja lainat",
   "Laina on 200 000 €, korko 3 % vuodessa ja laina-aika 20 vuotta tasaerin. Määritä kuukausierä.",
   "Tasaerä tarkoittaa annuiteettia, joten kaava on $A = Kq^n \\cdot "
   "\\frac{1-q}{1-q^n}$. Ratkaisevaa on yksiköiden yhteensovitus: koska erät "
   "maksetaan kuukausittain, korkokausi on kuukausi. Korkoprosentti on siis "
   "$\\frac{3}{12} = 0{,}25\\,\\%$ eli $q = 1{,}0025$, ja erien määrä "
   "$20 \\cdot 12 = 240$. Jos vuosikorkoa käyttäisi kuukausierille, tulos "
   "olisi moninkertainen – tämä on lainatehtävien yleisin virhe.",
   [oikea(teksti="Käytä annuiteettikaavaa ja muunna sekä korkoprosentti että erien määrä kuukausitasolle."),
    vaara("Yksiköt eivät täsmää: vuosikorko kuukausierien kanssa laskisi koron kaksitoistakertaisena, ja 20 erää vastaisi 20 kuukautta eikä 20 vuotta.", teksti="Sijoita annuiteettikaavaan vuosikorko ja 20 erää."),
    vaara("Tasajako jättäisi koron kokonaan huomiotta. Erä olisi 833 euroa, kun todellisuudessa korko nostaa sen reiluun 1100 euroon.", teksti="Jaa lainapääoma kuukausien lukumäärällä."),
    vaara("Koron korko kertoo, paljonko pääoma kasvaisi ilman maksuja. Lainassa pääomaa lyhennetään koko ajan, joten se ei kasva vapaasti.", teksti="Laske koron korolla pääoman loppuarvo ja jaa se erien määrällä.")],
   saanto="annuiteetti"),
]
