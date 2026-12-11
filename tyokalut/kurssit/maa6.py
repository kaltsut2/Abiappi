# -*- coding: utf-8 -*-
"""MAA6 Derivaatta ja integraalilaskenta (5 op).

Koulun kurssijaossa derivaatta ja integraalilaskenta ovat yhtä ja samaa viiden
opintopisteen kurssia, toisin kuin valtakunnallisissa perusteissa, joissa ne
ovat MAA6 ja MAA7. Jälkipuolisko on siksi tässä tiedostossa omana lohkonaan."""
from .apu import S, K, V, H, L, E, T, K2, M, MIKSI, h, v, oikea, vaara

LUKU = {"otsikko": "MAA6 Derivaatta ja integraalilaskenta", "alaluvut": [

 {"otsikko": "6.1 Raja-arvo", "sisalto": [
   K("Nopeusmittari näyttää lukeman joka hetki, vaikka hetkellä ei ole pituutta "
     "eikä matkaa ehdi kertyä. Lukema saadaan katsomalla, mitä keskinopeus "
     "lähestyy, kun aikaväli kutistuu yhä pienemmäksi. Raja-arvo on tämän "
     "ajatuksen täsmällinen muoto."),
   K("Raja-arvo vastaa kysymykseen: mitä kohti funktion arvot menevät, kun "
     "muuttuja lähestyy jotakin kohtaa? Olennaista on, ettei kysymys koske "
     "funktion arvoa siinä kohdassa. Funktio voi olla kohdassa määrittelemätön "
     "ja silti sillä voi olla siinä raja-arvo – juuri tätä derivaatassa "
     "tarvitaan, koska derivaatan lauseke menee kohdassa muotoon "
     "$\\frac{0}{0}$."),
   S("raja-arvo", "Raja-arvo", r"\lim_{x \to x_0} f(x) = a",
     selitys="Funktion arvot lähestyvät lukua $a$, kun $x$ lähestyy kohtaa "
             "$x_0$ kummalta puolelta tahansa. Luku $a$ ei ole funktion arvo "
             "vaan se, mitä kohti arvot menevät.",
     milloin="Aina kun lauseke menee suoralla sijoituksella määrittelemättömään "
             "muotoon mutta kysymys arvojen käyttäytymisestä on silti mielekäs.",
     viittaa=["raja-arvo-aareton"]),
   V("Raja-arvon laskeminen"),
   K("Raja-arvon laskeminen on kolmen tapauksen tunnistamista. Ensimmäinen on "
     "helppo: jos lausekkeeseen voi sijoittaa, raja-arvo on sijoituksen tulos. "
     "Kaksi muuta vaativat työtä."),
   S("raja-arvo-sijoittamalla", "Raja-arvo sijoittamalla",
     r"\lim_{x \to x_0} f(x) = f(x_0)",
     ehto=r"f \text{ jatkuva kohdassa } x_0",
     selitys="Jatkuvalla funktiolla raja-arvo on sama kuin funktion arvo. "
             "Polynomit ovat jatkuvia kaikkialla, joten niillä sijoitus riittää "
             "aina.",
     milloin="Kokeile tätä ensin. Vasta jos sijoitus tuottaa nollan "
             "nimittäjään, tarvitaan muuta.",
     viittaa=["jatkuvuus"]),
   L("Sijoitus onnistuu $\\rightarrow$ se on vastaus",
     "Sijoitus antaa $\\frac{0}{0}$ $\\rightarrow$ sievennä ensin",
     "Sijoitus antaa nollasta poikkeavan luvun jaettuna nollalla "
     "$\\rightarrow$ raja-arvoa ei ole"),
   MIKSI("Muoto $\\frac{0}{0}$ ei ole vastaus eikä virhe. Se kertoo, että "
         "osoittaja ja nimittäjä menevät nollaan samaa tahtia, ja juuri niiden "
         "keskinäinen nopeus ratkaisee raja-arvon. Osamäärä $\\frac{2x}{x}$ on "
         "koko ajan $2$, vaikka molemmat menevät nollaan; $\\frac{x^2}{x}$ "
         "menee nollaan. Sieventäminen poistaa yhteisen tekijän ja paljastaa, "
         "kumpi tilanne on käsillä."),
   E(tehtava="Laske $\\lim_{x \\to 3} \\frac{x^2 - 9}{x - 3}$.",
     vaiheet=[
       v("Sijoitus antaa $\\frac{0}{0}$, joten lauseke on sievennettävä. Tämä "
         "on merkki jaollisuudesta, ei este.",
         r"\frac{3^2 - 9}{3 - 3} = \frac{0}{0}"),
       v("Osoittaja on kahden neliön erotus, joten se jakautuu tekijöihin.",
         r"x^2 - 9 = (x-3)(x+3)"),
       v("Yhteinen tekijä $x - 3$ supistuu. Supistaminen on luvallista, koska "
         "raja-arvossa $x$ lähestyy kolmea mutta ei ole kolme.",
         r"\frac{(x-3)(x+3)}{x-3} = x + 3"),
       v("Jäljelle jäi polynomi, johon voi sijoittaa.",
         r"\lim_{x \to 3} (x+3) = 6"),
     ],
     selitys="Sievennys on raja-arvotehtävän koko työ. Lopussa sijoitetaan."),
   H("Supistaminen on sallittua vain raja-arvon sisällä. Funktiot "
     "$\\frac{x^2-9}{x-3}$ ja $x+3$ eivät ole sama funktio: edellinen ei ole "
     "määritelty kohdassa $x = 3$. Raja-arvo ei välitä tästä, koska se ei "
     "koske kohtaa itseään."),
 ]},

 {"otsikko": "6.2 Jatkuvuus", "sisalto": [
   K("Arkikielessä jatkuva kuvaaja on sellainen, jonka voi piirtää nostamatta "
     "kynää paperista. Määritelmä sanoo saman täsmällisesti ja yhdessä "
     "kohdassa kerrallaan: funktio on jatkuva kohdassa, jos sen arvo siinä "
     "kohdassa on sama kuin se, mitä kohti arvot lähestyvät."),
   S("jatkuvuus", "Jatkuvuus kohdassa", r"\lim_{x \to x_0} f(x) = f(x_0)",
     selitys="Kolme asiaa on oltava kunnossa: funktion arvo $f(x_0)$ on "
             "olemassa, raja-arvo on olemassa, ja ne ovat sama luku.",
     milloin="Kun funktiossa on liitoskohta tai nimittäjän nollakohta ja "
             "kysytään, katkeaako kuvaaja siinä.",
     viittaa=["jatkuvuus-liitoskohta", "bolzano-maa6"]),
   L("Polynomifunktio on jatkuva kaikkialla",
     "Rationaalifunktio on jatkuva siellä missä nimittäjä ei ole nolla",
     "Juuri-, eksponentti- ja logaritmifunktiot ovat jatkuvia "
     "määrittelyjoukossaan",
     "Sini ja kosini ovat jatkuvia kaikkialla"),
   MIKSI("Jatkuvuus vaikuttaa itsestäänselvyydeltä, mutta se on juuri se "
         "ominaisuus, joka tekee loput kurssista mahdolliseksi. Raja-arvon saa "
         "laskea sijoittamalla vain jatkuvalle funktiolle. Bolzanon lause "
         "edellyttää jatkuvuutta. Suljetun välin suurin ja pienin arvo ovat "
         "olemassa vain jatkuvalle funktiolle. Jokainen näistä menee rikki, "
         "jos kuvaajassa on hyppy."),
   E(tehtava="Onko funktio $f(x) = \\frac{x^2-1}{x-1}$ jatkuva kohdassa "
             "$x = 1$?",
     vaiheet=[
       v("Funktion arvoa kohdassa $x = 1$ ei ole: nimittäjä on nolla.",
         r"f(1) = \frac{0}{0} \quad \text{ei määritelty}"),
       v("Raja-arvo sen sijaan on olemassa, sillä lauseke sievenee.",
         r"\lim_{x \to 1} \frac{(x-1)(x+1)}{x-1} = 2"),
       v("Kolmesta ehdosta ensimmäinen pettää, joten funktio ei ole jatkuva "
         "kohdassa $x = 1$. Kuvaajassa on siinä aukko."),
     ],
     selitys="Raja-arvon olemassaolo ei siis riitä jatkuvuuteen."),
   H("Jatkuvuus ja derivoituvuus eivät ole sama asia. Funktio $|x|$ on jatkuva "
     "kaikkialla mutta ei derivoituva kohdassa $x = 0$, koska kuvaajassa on "
     "siinä kärki. Derivoituvuus on vahvempi vaatimus: jokainen derivoituva "
     "funktio on jatkuva, mutta ei päinvastoin."),
 ]},

 {"otsikko": "6.3 Muutosnopeus ja derivaatan määritelmä", "sisalto": [
   K("Kun auto ajaa 180 kilometriä kolmessa tunnissa, keskinopeus on 60 km/h. "
     "Se ei kerro, mitä mittari näytti millä hetkellä. Keskimääräinen "
     "muutosnopeus lasketaan kahden kohdan välillä, hetkellinen yhdessä "
     "kohdassa – ja jälkimmäinen on se, mitä derivaatta tarkoittaa."),
   S("erotusosamaara", "Erotusosamäärä",
     r"\frac{f(x) - f(x_0)}{x - x_0}",
     selitys="Funktion arvon muutos jaettuna muuttujan muutoksella. Kuvaajassa "
             "tämä on kahden pisteen kautta kulkevan suoran eli sekantin "
             "kulmakerroin.",
     milloin="Kun kysytään keskimääräistä muutosnopeutta välillä."),
   V("Määritelmä"),
   K("Hetkellistä muutosnopeutta ei voi laskea suoraan: yhdessä kohdassa sekä "
     "osoittaja että nimittäjä olisivat nolla. Ratkaisu on antaa toisen kohdan "
     "lähestyä ensimmäistä ja katsoa, mitä erotusosamäärä lähestyy. Sekantti "
     "kääntyy tangentiksi."),
   S("derivaatta-kohdassa", "Derivaatta kohdassa",
     r"f'(x_0) = \lim_{x \to x_0} \frac{f(x) - f(x_0)}{x - x_0}"
     r" = \lim_{h \to 0} \frac{f(x_0+h) - f(x_0)}{h}",
     selitys="Erotusosamäärän raja-arvo. Kaksi muotoa ovat sama asia: "
             "jälkimmäisessä on merkitty $h = x - x_0$.",
     milloin="Kun derivaatta pyydetään laskemaan määritelmän avulla – "
             "muulloin käytetään derivointisääntöjä.",
     viittaa=["kulmakerroin", "erotusosamaara"]),
   S("derivaattafunktio", "Derivaattafunktio",
     r"f'(x) = \lim_{h \to 0} \frac{f(x+h) - f(x)}{h}",
     selitys="Kun sama lasku tehdään yleisessä kohdassa $x$, tuloksena ei ole "
             "luku vaan funktio. Se antaa jokaiselle kohdalle sen tangentin "
             "kulmakertoimen.",
     milloin="Derivaattafunktio on se, mitä derivointisäännöt tuottavat."),
   MIKSI("Derivaatan kolme tulkintaa ovat sama asia eri sanoin, ja kokeessa "
         "kysytään mitä tahansa niistä: derivaatta on hetkellinen "
         "muutosnopeus, tangentin kulmakerroin ja se luku, jota erotusosamäärä "
         "lähestyy. Jos tehtävässä puhutaan nopeudesta, kasvuvauhdista tai "
         "jyrkkyydestä, kyse on derivaatasta."),
   E(tehtava="Laske funktion $f(x) = x^2$ derivaatta kohdassa $x_0 = 3$ "
             "määritelmän avulla.",
     vaiheet=[
       v("Kirjoitetaan erotusosamäärä muodossa, jossa muutos on $h$.",
         r"\frac{f(3+h) - f(3)}{h} = \frac{(3+h)^2 - 9}{h}"),
       v("Sulut auki ja sievennys. Vakiotermit kumoavat toisensa – näin käy "
         "aina, ja se on koko tempun ydin.",
         r"\frac{9 + 6h + h^2 - 9}{h} = \frac{6h + h^2}{h}"),
       v("Supistetaan $h$. Tämä on luvallista, koska $h$ lähestyy nollaa mutta "
         "ei ole nolla.", r"\frac{h(6+h)}{h} = 6 + h"),
       v("Nyt raja-arvon saa sijoittamalla.", r"\lim_{h \to 0} (6+h) = 6"),
     ],
     selitys="Sama tulos kuin potenssisäännöllä: $\\mathrm{D} x^2 = 2x$ ja "
             "$2 \\cdot 3 = 6$."),
   H("Määritelmällä derivoidaan vain silloin, kun tehtävässä niin vaaditaan. "
     "Muulloin se on hidas tapa saada sama tulos, jonka derivointisääntö antaa "
     "yhdellä rivillä."),
 ]},

 {"otsikko": "6.4 Derivointisäännöt", "sisalto": [
   K("Määritelmällä derivointi on työlästä, eikä sitä tarvitse tehdä kuin "
     "kerran kutakin funktiotyyppiä kohti. Säännöt ovat valmiiksi laskettuja "
     "tuloksia, ja niistä kootaan minkä tahansa lausekkeen derivaatta pala "
     "palalta."),
   S("d-vakio", "Vakio", r"\mathrm{D} k = 0",
     selitys="Vakiofunktion kuvaaja on vaakasuora, eikä sen arvo muutu. "
             "Muutosnopeus on nolla.",
     milloin="Muista tämä erityisesti summan lopussa: vakiotermi häviää."),
   S("d-potenssifunktio", "Potenssifunktio", r"\mathrm{D} x^n = n x^{n-1}",
     selitys="Eksponentti tulee kertoimeksi eteen ja pienenee yhdellä. Sääntö "
             "pätee kaikille eksponenteille, myös negatiivisille ja "
             "murtoluvuille.",
     milloin="Kurssin eniten käytetty sääntö.",
     viittaa=["int-potenssi", "potenssifunktio", "murtopotenssi"]),
   S("d-vakiokerroin", "Vakiolla kerrottu funktio",
     r"\mathrm{D} k f(x) = k f'(x)",
     selitys="Kerroin kulkee derivoinnin läpi muuttumattomana."),
   S("d-summa", "Funktioiden summa",
     r"\mathrm{D} (f(x) + g(x)) = f'(x) + g'(x)",
     selitys="Summa derivoidaan termi kerrallaan. Sama koskee erotusta.",
     milloin="Polynomin derivointi on tämä sääntö ja potenssisääntö yhdessä."),
   V("Tulo ja osamäärä"),
   K("Summalle derivointi menee termeittäin, mutta tulolle ei. Kahden funktion "
     "tulon derivaatta ei ole derivaattojen tulo – tämä on niin houkutteleva "
     "oletus, että se kannattaa tarkistaa kerran itse."),
   S("d-tulo", "Funktioiden tulo",
     r"\mathrm{D} (f(x) g(x)) = f'(x) g(x) + f(x) g'(x)",
     selitys="Ensimmäisen derivaatta kertaa toinen, plus ensimmäinen kertaa "
             "toisen derivaatta.",
     milloin="Kun lausekkeessa on kahden $x$:stä riippuvan tekijän tulo, "
             "esimerkiksi $x^2 \\sin x$."),
   S("d-osamaara", "Funktioiden osamäärä",
     r"\mathrm{D} \frac{f(x)}{g(x)} = \frac{f'(x) g(x) - f(x) g'(x)}{(g(x))^2}",
     ehto=r"g(x) \neq 0",
     selitys="Osoittajassa on miinus ja termien järjestys on kiinteä. "
             "Nimittäjään tulee alkuperäisen nimittäjän neliö.",
     milloin="Kun lausekkeessa on jakoviiva ja nimittäjässä on $x$."),
   MIKSI("Tulon derivaatan muodon näkee suorakulmiosta, jonka sivut ovat "
         "$f(x)$ ja $g(x)$. Kun $x$ kasvaa hitusen, molemmat sivut kasvavat ja "
         "pinta-ala kasvaa kahdella liuskalla: toinen on leveyden kasvu kertaa "
         "korkeus, toinen leveys kertaa korkeuden kasvu. Kulmaan jäävä pikku "
         "neliö on kahden pienen luvun tulo ja häviää raja-arvossa. Jäljelle "
         "jäävät juuri ne kaksi termiä."),
   E(tehtava="Derivoi $f(x) = x^3 \\sin x$.",
     vaiheet=[
       v("Lausekkeessa on tulo, joten valitaan tulon sääntö.",
         r"f(x) = x^3 \cdot \sin x"),
       v("Ensimmäisen derivaatta kertaa toinen.", r"3x^2 \cdot \sin x"),
       v("Plus ensimmäinen kertaa toisen derivaatta.", r"+ \; x^3 \cos x"),
       v("Yhteensä. Yhteistä tekijää $x^2$ voi halutessaan ottaa esiin.",
         r"f'(x) = 3x^2 \sin x + x^3 \cos x"),
     ]),
   H("Osamäärän derivaatassa järjestys ratkaisee: jos termit vaihtaa, merkki "
     "kääntyy ja vastaus on väärä. Tulon derivaatassa järjestyksellä ei ole "
     "väliä, koska välissä on plus."),
 ]},

 {"otsikko": "6.5 Yhdistetty funktio ja sen derivaatta", "sisalto": [
   K("Lausekkeessa $\\sin(3x^2)$ on funktio funktion sisällä: ensin lasketaan "
     "$3x^2$ ja vasta sitten otetaan siitä sini. Tällaista sanotaan "
     "yhdistetyksi funktioksi. Ulkofunktio on se, joka lasketaan viimeisenä."),
   S("yhdistetty-funktio", "Yhdistetty funktio", r"g(f(x))",
     selitys="Sisäfunktio $f$ lasketaan ensin, ulkofunktio $g$ sen tulokselle. "
             "Järjestys ei ole vaihdettavissa.",
     milloin="Tunnistus onnistuu kysymällä: mikä laskettaisiin laskimella "
             "viimeisenä? Se on ulkofunktio."),
   L("$\\sin(3x^2)$: sisällä $3x^2$, ulkona sini",
     "$(2x+1)^5$: sisällä $2x+1$, ulkona viides potenssi",
     "$e^{-x^2}$: sisällä $-x^2$, ulkona eksponenttifunktio",
     "$\\sqrt{x^2+1}$: sisällä $x^2+1$, ulkona neliöjuuri"),
   S("d-yhdistetty", "Yhdistetyn funktion derivaatta eli ketjusääntö",
     r"\mathrm{D} g(f(x)) = g'(f(x)) \cdot f'(x)",
     selitys="Derivoidaan ulkofunktio niin kuin sisus olisi pelkkä muuttuja, "
             "ja kerrotaan sisäfunktion derivaatalla.",
     milloin="Aina kun sulkeiden, juuren, sinin tai eksponentin sisällä on "
             "muutakin kuin pelkkä $x$."),
   S("d-potenssi", "Funktion potenssi",
     r"\mathrm{D} (f(x))^n = n (f(x))^{n-1} f'(x)",
     selitys="Ketjusääntö potenssifunktiolle. Yleisin erikoistapaus.",
     viittaa=["d-potenssifunktio", "d-yhdistetty"]),
   MIKSI("Kerroin $f'(x)$ ei ole koriste vaan yksikkömuunnos. Jos sisäfunktio "
         "kasvaa kaksi kertaa nopeammin kuin $x$, myös ulkofunktion arvo ehtii "
         "muuttua kaksi kertaa enemmän samalla $x$:n muutoksella. Siksi "
         "ulkofunktion muutosnopeus kerrotaan sillä, kuinka nopeasti sisus "
         "liikkuu. Tämä kerroin on ketjusäännön ainoa vaikea kohta ja samalla "
         "sen ainoa sisältö."),
   E(tehtava="Derivoi $f(x) = (2x+1)^3$.",
     vaiheet=[
       v("Sisällä on $2x+1$, ulkona kolmas potenssi.", r"f(x) = (2x+1)^3"),
       v("Derivoidaan ulkofunktio niin kuin sisus olisi muuttuja: potenssi "
         "eteen kertoimeksi, eksponentti yhtä pienemmäksi.", r"3(2x+1)^2"),
       v("Kerrotaan sisäfunktion derivaatalla. Tämä on se askel, joka "
         "unohtuu.", r"\mathrm{D}(2x+1) = 2"),
       v("Lopputulos.", r"f'(x) = 6(2x+1)^2"),
     ],
     selitys="Jos sisus olisi pelkkä $x$, kerroin olisi $1$ eikä sitä "
             "huomaisi. Juuri siksi se unohtuu, kun sisus on jotain muuta."),
   H("Ketjusäännön yleisin virhe on jättää sisäfunktion derivaatta pois. "
     "Tarkistus on nopea: derivoi sisus erikseen ja katso, näkyykö se "
     "vastauksessa."),
 ]},

 {"otsikko": "6.6 Alkeisfunktioiden derivaatat", "sisalto": [
   K("Nämä ovat taulukkokirjan rivit, jotka on osattava ulkoa tai löydettävä "
     "nopeasti. Jokainen niistä on kerran johdettu määritelmästä; kokeessa "
     "niitä käytetään sellaisenaan ja yhdistetään ketjusäännöllä."),
   S("d-juuri", "Neliöjuuri", r"\mathrm{D} \sqrt{x} = \frac{1}{2\sqrt{x}}",
     ehto=r"x > 0",
     selitys="Seuraa potenssisäännöstä, kun kirjoitetaan "
             "$\\sqrt{x} = x^{\\frac{1}{2}}$.",
     milloin="Huomaa ehto: nollassa neliöjuuri ei ole derivoituva, vaikka se "
             "on siinä määritelty.",
     viittaa=["murtopotenssi", "d-potenssifunktio"]),
   S("d-sin", "Sinifunktio", r"\mathrm{D} \sin x = \cos x",
     selitys="Sinin kuvaajan jyrkkyys jokaisessa kohdassa on kosinin arvo "
             "siinä kohdassa."),
   S("d-cos", "Kosinifunktio", r"\mathrm{D} \cos x = -\sin x",
     selitys="Miinusmerkki on juuri tässä, ei sinin derivaatassa.",
     milloin="Jos merkki unohtuu, koko trigonometrinen ääriarvotehtävä menee "
             "väärin."),
   S("d-tan", "Tangenttifunktio",
     r"\mathrm{D} \tan x = \frac{1}{\cos^2 x} = 1 + \tan^2 x",
     ehto=r"x \neq \frac{\pi}{2} + n\pi,\ n \in \mathbb{Z}",
     selitys="Kaksi muotoa ovat sama asia; valitse se, joka sopii "
             "lausekkeeseen."),
   S("d-exp", "Eksponenttifunktio, kantaluku $e$", r"\mathrm{D} e^x = e^x",
     selitys="Ainoa funktio, joka on oma derivaattansa. Tämä on koko luvun $e$ "
             "olemassaolon syy.",
     viittaa=["d-exp-yleinen"]),
   S("d-exp-yleinen", "Yleinen eksponenttifunktio",
     r"\mathrm{D} a^x = a^x \ln a", ehto=r"a > 0",
     selitys="Muulla kantaluvulla tulee kerroin $\\ln a$. Kun $a = e$, kerroin "
             "on $\\ln e = 1$ ja sääntö palautuu edelliseen."),
   S("d-ln", "Luonnollinen logaritmi",
     r"\mathrm{D} \ln |x| = \frac{1}{x}", ehto=r"x \neq 0",
     selitys="Itseisarvo laajentaa säännön negatiivisille luvuille. Derivaatta "
             "on sama kummallakin puolella.",
     viittaa=["logaritmi", "int-kaanteisluku"]),
   S("d-log", "Yleinen logaritmifunktio",
     r"\mathrm{D} \log_a |x| = \frac{1}{x \ln a}",
     ehto=r"x \neq 0,\ a > 0,\ a \neq 1"),
   MIKSI("Luku $e$ ei ole keksitty kauneuden vuoksi. Eksponenttifunktion $a^x$ "
         "derivaatta on aina muotoa $a^x$ kerrottuna jollakin vakiolla, joka "
         "riippuu kantaluvusta. Luku $e$ on täsmälleen se kantaluku, jolla "
         "tämä vakio on $1$. Siksi $e^x$ on oma derivaattansa, ja siksi se on "
         "kaikkien kasvu- ja vähenemismallien luonnollinen kantaluku."),
   E(tehtava="Derivoi $f(x) = e^{-x^2}$.",
     vaiheet=[
       v("Ulkona eksponenttifunktio, sisällä $-x^2$. Tarvitaan ketjusääntöä.",
         r"f(x) = e^{-x^2}"),
       v("Ulkofunktion derivaatta on se itse.", r"e^{-x^2}"),
       v("Kerrotaan sisäfunktion derivaatalla.",
         r"\mathrm{D}(-x^2) = -2x"),
       v("Lopputulos.", r"f'(x) = -2x e^{-x^2}"),
     ],
     selitys="Tämä funktio on normaalijakauman tiheysfunktion ydin."),
   H("Taulukkokirjan rivit on kirjoitettu muuttujalle $x$. Jos sisällä on "
     "muuta, rivi ei kelpaa sellaisenaan vaan ketjusääntö on pakollinen."),
 ]},

 {"otsikko": "6.7 Funktion kulku", "sisalto": [
   K("Derivaatta on tangentin kulmakerroin, ja kulmakertoimen merkki kertoo, "
     "nouseeko vai laskeeko suora. Tästä seuraa koko luvun idea: derivaatan "
     "merkki kertoo, kasvaako vai väheneekö funktio."),
   S("kasvava", "Kasvava funktio", r"f'(x) > 0",
     selitys="Jos derivaatta on positiivinen koko välillä, funktio on kasvava "
             "sillä välillä.",
     milloin="Kun kysytään, millä välillä funktio kasvaa."),
   S("vahenevä", "Vähenevä funktio", r"f'(x) < 0",
     selitys="Negatiivinen derivaatta koko välillä tarkoittaa vähenevää "
             "funktiota."),
   V("Merkkikaavio"),
   K("Derivaatan merkki voi vaihtua vain siellä, missä derivaatta on nolla tai "
     "määrittelemätön. Niiden kohtien välissä merkki pysyy samana, joten "
     "riittää testata yksi luku kultakin väliltä. Tämä on merkkikaavio, ja se "
     "on kurssin tärkein yksittäinen työkalu."),
   S("merkkikaavio", "Merkkikaavio",
     selitys="Etsi derivaatan nollakohdat, merkitse ne lukusuoralle ja "
             "päättele derivaatan merkki kullakin välillä. Merkistä luetaan "
             "funktion kulku ja merkin vaihtumisesta ääriarvolaji: plussasta "
             "miinukseen on maksimi, miinuksesta plussaan minimi.",
     milloin="Lähes jokaisessa kulku- ja ääriarvotehtävässä. Kokeessa "
             "merkkikaavio myös kelpaa perusteluksi.",
     viittaa=["paraabelin-merkki", "pinta-ala-itseisarvo"]),
   E(tehtava="Millä välillä funktio $f(x) = x^3 - 3x$ on kasvava?",
     vaiheet=[
       v("Derivoidaan.", r"f'(x) = 3x^2 - 3"),
       v("Etsitään derivaatan nollakohdat. Ne jakavat lukusuoran väleihin.",
         r"3x^2 - 3 = 0 \iff x = \pm 1"),
       v("Testataan yksi luku kultakin väliltä. Riittää merkki, ei arvo.",
         r"f'(-2) = 9 > 0, \quad f'(0) = -3 < 0, \quad f'(2) = 9 > 0"),
       v("Derivaatta on positiivinen kahdella uloimmalla välillä, joten "
         "funktio kasvaa niillä.", r"x \leq -1 \text{ tai } x \geq 1"),
     ],
     selitys="Päätepisteet otetaan mukaan, koska funktio on niissä jatkuva."),
   H("Merkkikaavio piirretään derivaatalle, ei funktiolle. Yleinen virhe on "
     "merkitä lukusuoralle funktion nollakohdat – ne eivät kerro kulusta "
     "mitään."),
 ]},

 {"otsikko": "6.8 Ääriarvot", "sisalto": [
   K("Ääriarvokohta on kohta, jossa funktio lakkaa kasvamasta ja alkaa vähetä "
     "tai päinvastoin. Juuri siinä tangentti on vaakasuora, eli derivaatta on "
     "nolla. Tämä ehto on välttämätön muttei riittävä."),
   S("aariarvokohta", "Ääriarvokohdan välttämätön ehto", r"f'(x_0) = 0",
     selitys="Derivaatan nollakohta on ääriarvokohdan ehdokas. Ehdokkaista "
             "seulotaan oikeat merkkikaavion avulla.",
     milloin="Ensimmäinen askel jokaisessa ääriarvotehtävässä.",
     viittaa=["merkkikaavio", "suurin-pienin-lause"]),
   MIKSI("Nollakohta ei yksin riitä, koska derivaatta voi koskettaa nollaa "
         "vaihtamatta merkkiä. Funktiolla $f(x) = x^3$ on $f'(0) = 0$, mutta "
         "derivaatta $3x^2$ on positiivinen nollan molemmin puolin: funktio "
         "vain hidastaa hetkeksi ja jatkaa kasvuaan. Ääriarvo syntyy vasta "
         "merkin vaihtumisesta, ei nollasta."),
   S("suurin-pienin", "Suurin ja pienin arvo suljetulla välillä",
     selitys="Jatkuvalla funktiolla suljetulla välillä on sekä suurin että "
             "pienin arvo. Ehdokkaita ovat derivaatan nollakohdat väliltä ja "
             "välin päätepisteet. Lasketaan funktion arvo jokaisessa ja "
             "verrataan.",
     milloin="Kun tehtävässä sanotaan välillä $[a, b]$. Juuri tällöin "
             "päätepisteet on muistettava.",
     viittaa=["aariarvokohta"]),
   S("aariarvo-trig", "Trigonometristen funktioiden ääriarvot",
     selitys="Derivaatan nollakohtia on äärettömän monta ja ne toistuvat "
             "jaksoittain. Ratkaisut kirjoitetaan yleisessä muodossa, ja "
             "rajatulta väliltä poimitaan ne, jotka siihen osuvat.",
     milloin="Kun lausekkeessa on sini tai kosini ja väli on annettu.",
     viittaa=["merkkikaavio"]),
   E(tehtava="Määritä funktion $f(x) = x^3 - 3x$ suurin ja pienin arvo välillä "
             "$[0, 2]$.",
     vaiheet=[
       v("Derivaatan nollakohdat ovat $x = \\pm 1$, mutta vain toinen osuu "
         "välille.", r"f'(x) = 3x^2 - 3 = 0 \iff x = \pm 1"),
       v("Ehdokkaat ovat välille osuva nollakohta ja välin molemmat "
         "päätepisteet.", r"x = 1, \quad x = 0, \quad x = 2"),
       v("Lasketaan funktion arvo jokaisessa ehdokkaassa.",
         r"f(0) = 0, \quad f(1) = -2, \quad f(2) = 2"),
       v("Verrataan. Suurin arvo on välin oikeassa päässä, pienin "
         "nollakohdassa.", r"\max = 2, \quad \min = -2"),
     ],
     selitys="Suurin arvo löytyi päätepisteestä, ei derivaatan nollakohdasta. "
             "Juuri siksi päätepisteet on laskettava."),
   H("Ääriarvo tarkoittaa funktion arvoa, ääriarvokohta sitä muuttujan arvoa, "
     "jossa se saavutetaan. Jos tehtävässä kysytään suurinta arvoa, vastaus on "
     "$f(x_0)$ eikä $x_0$."),
 ]},

 {"otsikko": "6.9 Tangentti ja normaali", "sisalto": [
   K("Tangentti on suora, joka sivuaa käyrää yhdessä pisteessä ja jolla on "
     "siinä sama suunta kuin käyrällä. Koska derivaatta on tangentin "
     "kulmakerroin, tangentin yhtälö saadaan suoraan suoran yhtälöstä."),
   S("tangentti-yhtalo", "Tangentin yhtälö", r"y - f(x_0) = f'(x_0)(x - x_0)",
     selitys="Yhden pisteen ja kulmakertoimen kaava, jossa piste on "
             "$(x_0, f(x_0))$ ja kulmakerroin derivaatan arvo siinä kohdassa.",
     milloin="Kun kysytään tangenttia tai käyrän suuntaa jossakin pisteessä.",
     viittaa=["suora-piste", "derivaatta-kohdassa"]),
   S("normaali-yhtalo", "Normaalin yhtälö",
     r"y - f(x_0) = -\frac{1}{f'(x_0)}(x - x_0)", ehto=r"f'(x_0) \neq 0",
     selitys="Normaali on tangenttia vastaan kohtisuora suora samassa "
             "pisteessä. Kohtisuoruusehdosta kulmakertoimien tulo on $-1$, "
             "joten normaalin kulmakerroin on derivaatan käänteisluvun "
             "vastaluku.",
     milloin="Kun tehtävässä mainitaan normaali tai kohtisuoruus.",
     viittaa=["kohtisuoruus", "tangentti-yhtalo"]),
   S("normaali-pysty", "Pystysuora normaali", r"x = x_0", ehto=r"f'(x_0) = 0",
     selitys="Kun tangentti on vaakasuora, normaali on pystysuora eikä sille "
             "ole kulmakerrointa. Yhtälö kirjoitetaan silloin suoraan.",
     milloin="Juuri ääriarvokohdissa, joissa derivaatta on nolla."),
   E(tehtava="Määritä käyrän $y = x^2$ tangentin ja normaalin yhtälöt "
             "kohdassa $x_0 = 2$.",
     vaiheet=[
       v("Pisteen $y$-koordinaatti funktiosta.", r"f(2) = 4"),
       v("Kulmakerroin derivaatasta.", r"f'(x) = 2x, \quad f'(2) = 4"),
       v("Tangentti yhden pisteen kaavalla.", r"y - 4 = 4(x - 2)"),
       v("Normaalin kulmakerroin on käänteisluvun vastaluku.",
         r"y - 4 = -\frac{1}{4}(x - 2)"),
     ],
     selitys="Piste on kummallekin suoralle sama; vain kulmakerroin vaihtuu."),
   H("Kulmakerroin on derivaatan arvo, ei funktion arvo. Nämä sekoittuvat "
     "helposti, koska molemmat lasketaan samassa kohdassa."),
 ]},

 {"otsikko": "6.10 Bolzanon lause ja yhtälön ratkaisujen lukumäärä",
  "sisalto": [
   K("Jos jatkuva funktio on välin alussa negatiivinen ja lopussa "
     "positiivinen, sen kuvaaja on jossakin kohdassa ylittänyt vaaka-akselin. "
     "Kynää ei ole nostettu, joten akselin yli ei ole voitu hypätä. Tämä "
     "ilmeiseltä kuulostava havainto on Bolzanon lause, ja sillä todistetaan "
     "nollakohdan olemassaolo ilman että sitä lasketaan."),
   S("bolzano-maa6", "Bolzanon lause", r"f(a) \cdot f(b) < 0",
     ehto=r"f \text{ jatkuva välillä } [a, b]",
     selitys="Jos jatkuva funktio saa välin päissä erimerkkiset arvot, sillä "
             "on välillä ainakin yksi nollakohta. Tulon negatiivisuus on vain "
             "lyhyt tapa sanoa erimerkkiset.",
     milloin="Kun pitää osoittaa, että ratkaisu on olemassa, mutta yhtälöä ei "
             "osata tai tarvitse ratkaista.",
     viittaa=["jatkuvuus", "bolzano"]),
   MIKSI("Jatkuvuus on lauseessa pakollinen eikä muotoseikka. Funktio "
         "$f(x) = \\frac{1}{x}$ saa arvon $-1$ kohdassa $x = -1$ ja arvon $1$ "
         "kohdassa $x = 1$, mutta sillä ei ole nollakohtaa välissä: kuvaaja "
         "hyppää akselin yli kohdassa $x = 0$, jossa funktio ei ole "
         "määritelty. Ilman jatkuvuutta lause ei pidä."),
   V("Ratkaisujen lukumäärä"),
   K("Bolzanon lause kertoo, että nollakohtia on ainakin yksi. Kun se "
     "yhdistetään kulkutietoon, saadaan tarkka lukumäärä: jos funktio on "
     "välillä aidosti monotoninen, nollakohtia on siellä täsmälleen yksi."),
   S("ratkaisujen-lukumaara", "Yhtälön ratkaisujen lukumäärä",
     selitys="Siirretään kaikki samalle puolelle, jolloin kysymys on funktion "
             "nollakohdista. Merkkikaaviosta nähdään, millä väleillä funktio "
             "kasvaa ja vähenee, ja ääriarvojen merkeistä päätellään, "
             "monestiko kuvaaja ylittää akselin.",
     milloin="Kun kysytään montako ratkaisua yhtälöllä on, eikä mitä ne ovat.",
     viittaa=["merkkikaavio", "bolzano-maa6"]),
   E(tehtava="Osoita, että yhtälöllä $x^3 + x - 1 = 0$ on täsmälleen yksi "
             "ratkaisu.",
     vaiheet=[
       v("Merkitään vasen puoli funktioksi. Se on polynomi, joten se on "
         "jatkuva kaikkialla – ehto täyttyy.", r"f(x) = x^3 + x - 1"),
       v("Lasketaan funktion arvot kahdessa kohdassa.",
         r"f(0) = -1, \quad f(1) = 1"),
       v("Arvot ovat erimerkkiset, joten Bolzanon lauseen nojalla välillä on "
         "nollakohta.", r"f(0) \cdot f(1) = -1 < 0"),
       v("Derivaatta on aidosti positiivinen kaikkialla, joten funktio on "
         "aidosti kasvava eikä se voi palata akselille toista kertaa.",
         r"f'(x) = 3x^2 + 1 > 0"),
     ],
     selitys="Kahdella havainnolla saatiin sekä olemassaolo että "
             "yksikäsitteisyys, eikä ratkaisua tarvinnut laskea."),
   H("Bolzanon lause ei kerro, missä nollakohta on eikä montako niitä on. Se "
     "kertoo vain, että ainakin yksi on olemassa. Lukumäärään tarvitaan "
     "kulkutieto."),
 ]},

 {"otsikko": "6.11 Ääriarvosovellukset", "sisalto": [
   K("Ääriarvosovellus on sanallinen tehtävä, jossa jokin suure halutaan "
     "mahdollisimman suureksi tai pieneksi: suurin tilavuus, pienin "
     "materiaalimenekki, halvin hinta. Matematiikka on sama kuin edellä; työ "
     "on siinä, että tilanteesta saadaan yhden muuttujan funktio."),
   S("aariarvosovellus", "Ääriarvotehtävän kulku",
     selitys="Nimeä muuttuja, kirjoita optimoitava suure sen avulla, poista "
             "ylimääräiset muuttujat sidosehdolla, päättele muuttujan sallittu "
             "väli, derivoi ja etsi ääriarvokohdat, ja vastaa siihen mitä "
             "kysyttiin.",
     milloin="Jokaisessa sanallisessa suurin- tai pienin-tehtävässä.",
     viittaa=["aariarvokohta", "suurin-pienin"]),
   L("1. Nimeä muuttuja ja piirrä kuva",
     "2. Kirjoita optimoitava suure lausekkeena",
     "3. Poista toinen muuttuja sidosehdon avulla",
     "4. Päättele sallittu väli tilanteesta, ei lausekkeesta",
     "5. Derivoi ja etsi ääriarvokohdat",
     "6. Vastaa kysyttyyn suureeseen oikeassa yksikössä"),
   MIKSI("Sallittu väli on sovellustehtävän se kohta, joka erottaa sen "
         "mekaanisesta derivointitehtävästä. Lauseke saattaa olla määritelty "
         "kaikilla reaaliluvuilla, mutta sivun pituus ei voi olla "
         "negatiivinen eikä suurempi kuin käytettävissä oleva materiaali. Väli "
         "tulee tilanteesta, ja se on usein suljettu – jolloin päätepisteet on "
         "tarkistettava."),
   E(tehtava="Suorakulmion piiri on 20. Milloin sen pinta-ala on suurin?",
     vaiheet=[
       v("Nimetään sivut. Piiri antaa sidosehdon, josta toinen sivu "
         "ratkaistaan.", r"2x + 2y = 20 \Rightarrow y = 10 - x"),
       v("Pinta-ala yhden muuttujan funktiona.",
         r"A(x) = x(10 - x) = 10x - x^2"),
       v("Sallittu väli tulee tilanteesta: molempien sivujen on oltava "
         "positiivisia.", r"0 < x < 10"),
       v("Derivoidaan ja etsitään nollakohta.",
         r"A'(x) = 10 - 2x = 0 \iff x = 5"),
       v("Merkkikaavio: derivaatta vaihtaa merkin plussasta miinukseen, joten "
         "kyseessä on maksimi. Toinen sivu on myös $5$.", r"y = 10 - 5 = 5"),
     ],
     selitys="Suurin pinta-ala saadaan neliöllä. Tulos on yleinen: annetulla "
             "piirillä neliö on aina suurin suorakulmio."),
   H("Vastaa siihen, mitä kysyttiin. Jos kysytään suurinta pinta-alaa, vastaus "
     "on $A(5) = 25$ eikä $x = 5$. Jos kysytään mitat, vastaus on sivut."),
 ]},
]}
TEHTAVAT = [







]

TEHTAVAT += [
 K2("maa6-kuvaaja-aariarvot", "6.8 Ääriarvot",
    "Mikä kuvaaja vastaa yhtälöä?", r"y = x^3 - 3x", "x^3-3*x",
    [h("peilaaX"), h("pysty", 3), h("vaaka", 2)],
    "Kuvaajasta ääriarvot tunnistaa kohdista, joissa käyrä kääntyy ja "
    "tangentti on vaakasuora. Derivaatta $3x^2-3 = 3(x-1)(x+1)$ nollautuu "
    "kohdissa $x = \\pm 1$, ja merkkikaavio kertoo järjestyksen: derivaatta on "
    "positiivinen välin ulkopuolella ja negatiivinen sisällä, joten funktio "
    "nousee, laskee ja nousee. Vasemmanpuoleinen kohta on siis maksimi ja "
    "oikeanpuoleinen minimi – tämä on kolmannen asteen funktion tyypillinen "
    "muoto, kun derivaatalla on kaksi nollakohtaa.",
    ikkuna={"x0": -3, "x1": 3, "y0": -5, "y1": 5}, saanto="merkkikaavio"),
]

TEHTAVAT += [
]


# Uudet alaluvut saavat tehtävän vain siellä, missä monivalinta oikeasti
# opettaa: tilanteen tunnistus ja työkalun valinta kyllä, laskeminen ei.
# Siksi 6.4 Derivointisäännöille ja 6.6 Alkeisfunktioille ei tule lisää.
TEHTAVAT += [
 M("maa6-miten-raja-arvo", "6.1 Raja-arvo",
   "Laske $\\lim_{x \\to 2} \\frac{x^2 - 4}{x - 2}$.",
   "Sijoitus antaa $\\frac{0}{0}$. Se ei ole vastaus vaan merkki siitä, että "
   "osoittaja ja nimittäjä menevät nollaan samaa tahtia – yhteinen tekijä on "
   "poistettava.",
   [oikea(teksti="Jaa osoittaja tekijöihin, supista yhteinen tekijä ja sijoita "
                 "vasta sitten."),
    vaara("Sijoitus on jo kokeiltu ja se antoi määrittelemättömän muodon.",
          teksti="Sijoita $x = 2$ suoraan lausekkeeseen."),
    vaara("Raja-arvo on olemassa; muoto $\\frac{0}{0}$ ei tarkoita, ettei sitä "
          "olisi.", teksti="Totea, ettei raja-arvoa ole olemassa."),
    vaara("Osoittajaa ja nimittäjää ei derivoida erikseen tällä kurssilla.",
          teksti="Derivoi osoittaja ja nimittäjä erikseen ja sijoita.")],
   saanto="raja-arvo-sijoittamalla"),

 T("maa6-ehto-jatkuvuus", "maarittelyehto", "6.2 Jatkuvuus",
   "Jatkuvuus kohdassa vaatii kolme asiaa yhtä aikaa: funktion on oltava "
   "määritelty siinä, raja-arvon on oltava olemassa, ja näiden on oltava sama "
   "luku. Tässä ensimmäinen ehto pettää, koska nimittäjä nollautuu eikä "
   "funktiota ole kohdassa olemassa. Raja-arvo voi silti olla olemassa – "
   "lauseke sievenee supistamalla – mutta se ei tee funktiosta jatkuvaa. "
   "Tällaista kohtaa sanotaan poistuvaksi epäjatkuvuudeksi, koska funktion "
   "voisi määritellä siinä erikseen ja tehdä siitä jatkuvan.",
   [oikea(teksti="Funktion arvoa $f(1)$ ei ole olemassa."),
    vaara("Raja-arvo on olemassa ja se on $2$ – lauseke sievenee.",
          teksti="Raja-arvoa kohdassa $x = 1$ ei ole olemassa."),
    vaara("Lauseke on osamäärä, mutta se ei yksin riko jatkuvuutta.",
          teksti="Funktio on osamäärä."),
    vaara("Funktio on jatkuva kaikkialla muualla kuin kohdassa $x = 1$.",
          teksti="Funktio ei ole jatkuva missään.")],
   kysymys="Miksi funktio $f(x) = \\frac{x^2-1}{x-1}$ ei ole jatkuva "
           "kohdassa $x = 1$?",
   saanto="jatkuvuus"),

 T("maa6-valivaihe-maaritelma", "valivaihe",
   "6.3 Muutosnopeus ja derivaatan määritelmä",
   "Erotusosamäärässä $f(x+h)-f(x)$ kaikki termit, joissa $h$ ei esiinny, "
   "kumoavat toisensa – myös vakiotermi. Jäljelle jää pelkkiä termejä, joissa "
   "$h$ on tekijänä, joten sen voi ottaa yhteiseksi tekijäksi ja supistaa "
   "nimittäjän kanssa. Juuri tämä supistus tekee rajankäynnistä mahdollisen: "
   "ennen sitä lauseke on muotoa $\\frac{0}{0}$, mutta supistuksen jälkeen "
   "sijoitus $h = 0$ onnistuu suoraan.",
   [oikea(kaava=r"\frac{6h + h^2}{h} = 6 + h"),
    vaara("Nollalla ei voi jakaa; $h$ supistetaan ennen kuin se asetetaan "
          "nollaksi.", kaava=r"\frac{6 \cdot 0 + 0^2}{0}"),
    vaara("Raja-arvoa ei saa ottaa osoittajasta ja nimittäjästä erikseen.",
          kaava=r"\frac{\lim_{h \to 0}(6h + h^2)}{\lim_{h \to 0} h}"),
    vaara("Neliötermi ei häviä tässä vaiheessa vaan vasta raja-arvossa.",
          kaava=r"\frac{6h}{h} = 6")],
   kysymys="Funktion $f(x) = x^2$ erotusosamäärä kohdassa $x_0 = 3$ on "
           "sievennetty muotoon $\\frac{6h + h^2}{h}$. Mikä on seuraava "
           "välivaihe?",
   saanto="derivaatta-kohdassa"),


]

# ---------------------------------------------------------------------------
# Integraalilaskennan puolisko: alaluvut 6.7–6.12
# ---------------------------------------------------------------------------
LUKU_INTEGRAALI = {"alaluvut": [
 {"otsikko": "6.12 Integraalifunktio", "sisalto": [
   K("Derivointi vie funktiosta sen muutosnopeuteen. Integrointi kulkee samaa "
     "tietä takaisin: tunnetaan muutosnopeus ja etsitään funktio, jolla se on. "
     "Siksi integrointia sanotaan derivoinnin käänteistoimitukseksi, ja siksi "
     "jokainen integroimiskaava on luettavissa derivointikaavasta oikealta "
     "vasemmalle."),
   S("integraalifunktio", "Integraalifunktio", r"\mathrm{D} F(x) = f(x)",
     selitys="$F$ on funktion $f$ integraalifunktio, jos sen derivaatta on "
             "$f$. Tarkistus on siis aina derivointi: derivoi vastauksesi ja "
             "katso, tuleeko alkuperäinen.",
     milloin="Jokaisen integroinnin määritelmä ja samalla sen tarkistuskeino.",
     viittaa=["d-potenssifunktio"]),
   V("Miksi vakio tulee mukaan"),
   K("Integraalifunktioita ei ole yksi vaan ääretön määrä. Jos $F$ kelpaa, "
     "kelpaa myös $F + 5$ ja $F - 17$, sillä vakion derivaatta on nolla eikä "
     "se näy derivaatassa mitenkään. Kaikki integraalifunktiot eroavat "
     "toisistaan vain vakiolla."),
   S("integroimisvakio", "Integroimisvakio",
     r"\int f(x) \,\mathrm{d}x = F(x) + C",
     selitys="Määräämätön integraali ei ole yksi funktio vaan funktioperhe. "
             "Vakio $C$ kuuluu vastaukseen aina.",
     milloin="Joka kerta kun integroidaan ilman rajoja.",
     viittaa=["integraalifunktio", "d-vakio"]),
   MIKSI("Kuvaajina koko perhe on sama käyrä siirrettynä pystysuunnassa eri "
         "korkeuksille. Jokaisessa kohdassa niillä on sama kulmakerroin, koska "
         "pystysiirto ei muuta jyrkkyyttä. Derivaatta ei siis erota niitä "
         "toisistaan – ja juuri siksi integrointi ei voi palauttaa yhtä ainoaa "
         "funktiota ilman lisätietoa. Jos tehtävässä annetaan yksi funktion "
         "arvo, vakio ratkeaa siitä."),
   S("int-vakiokerroin", "Vakiolla kerrottu funktio",
     r"\int k f(x) \,\mathrm{d}x = k \int f(x) \,\mathrm{d}x",
     selitys="Vakiokerroin saa kulkea integraalimerkin ohi kumpaankin "
             "suuntaan.",
     milloin="Sieventämiseen: kertoimet eteen, jolloin integroitavaksi jää "
             "pelkkä perusmuoto."),
   S("int-summa", "Funktioiden summa",
     r"\int (f(x) + g(x)) \,\mathrm{d}x = \int f(x) \,\mathrm{d}x + \int g(x) \,\mathrm{d}x",
     selitys="Summa integroidaan termi kerrallaan, kuten derivoitaessakin.",
     milloin="Polynomin integrointi on tämä sääntö ja potenssisääntö yhdessä."),
   E(tehtava="Määritä funktio $f$, kun $f'(x) = 6x$ ja $f(1) = 10$.",
     vaiheet=[
       v("Integroidaan derivaatta. Vakio on mukana, koska sitä ei vielä "
         "tiedetä.", r"f(x) = \int 6x \,\mathrm{d}x = 3x^2 + C"),
       v("Käytetään annettua arvoa vakion ratkaisemiseen.",
         r"f(1) = 3 \cdot 1^2 + C = 10"),
       v("Vakio ratkeaa.", r"C = 7"),
       v("Vastaus on yksi funktio, ei perhe.", r"f(x) = 3x^2 + 7"),
     ],
     selitys="Annettu arvo on se lisätieto, joka valitsee perheestä yhden "
             "jäsenen."),
   H("Unohtunut $+C$ on kokeen tavallisin yksittäinen pistemenetys "
     "integroinnissa. Määrätyssä integraalissa sitä ei tarvita, koska se "
     "kumoutuu – mutta määräämättömässä se on osa vastausta."),
 ]},

 {"otsikko": "6.13 Integroimiskaavat", "sisalto": [
   K("Nämä ovat derivointikaavat luettuna toisinpäin. Sen takia niitä ei "
     "tarvitse opetella erikseen, jos derivointikaavat ovat hallussa: kysy "
     "aina, minkä funktion derivaatta integroitava on."),
   S("int-vakio", "Vakio", r"\int k \,\mathrm{d}x = kx + C",
     selitys="Vakion integraalifunktio on suora, jonka kulmakerroin on se "
             "vakio."),
   S("int-potenssi", "Potenssifunktio",
     r"\int x^n \,\mathrm{d}x = \frac{x^{n+1}}{n+1} + C", ehto=r"n \neq -1",
     selitys="Eksponenttia kasvatetaan yhdellä ja jaetaan uudella "
             "eksponentilla. Täsmälleen päinvastoin kuin derivoitaessa.",
     milloin="Kurssin eniten käytetty integroimiskaava.",
     viittaa=["d-potenssifunktio", "potenssi-nolla"]),
   S("int-juuri", "Juurifunktio",
     r"\int \sqrt{x} \,\mathrm{d}x = \frac{2}{3} x \sqrt{x} + C", ehto=r"x \geq 0",
     selitys="Ei oma sääntönsä vaan potenssisääntö, kun juuri kirjoitetaan "
             "murtopotenssiksi $x^{\\frac{1}{2}}$.",
     milloin="Aina kun integroitavassa on juuri: muuta ensin potenssiksi.",
     viittaa=["int-potenssi", "murtopotenssi"]),
   S("int-kaanteisluku", "Käänteislukufunktio",
     r"\int \frac{1}{x} \,\mathrm{d}x = \ln |x| + C", ehto=r"x \neq 0",
     selitys="Tämä on se ainoa tapaus, jota potenssisääntö ei kata.",
     milloin="Kun nimittäjässä on pelkkä $x$.",
     viittaa=["d-ln", "logaritmi"]),
   MIKSI("Potenssisääntö kaatuu kohdassa $n = -1$, koska silloin $n + 1 = 0$ "
         "ja jaettaisiin nollalla. Luonto ei jätä tähän aukkoa: juuri siinä "
         "kohdassa integraalifunktioksi tulee logaritmi. Tämä on sama asia "
         "kuin se, että $\\mathrm{D} \\ln |x| = \\frac{1}{x}$ – "
         "logaritmifunktio täyttää potenssisäännön jättämän raon."),
   V("Trigonometriset ja eksponenttifunktiot"),
   S("int-sin", "Sinifunktio", r"\int \sin x \,\mathrm{d}x = -\cos x + C",
     selitys="Miinusmerkki tulee tähän. Derivoinnissa se on kosinilla – "
             "käänteistoimituksessa se vaihtaa paikkaa.",
     milloin="Tarkista merkki derivoimalla: $\\mathrm{D}(-\\cos x) = \\sin x$.",
     viittaa=["d-sin"]),
   S("int-cos", "Kosinifunktio", r"\int \cos x \,\mathrm{d}x = \sin x + C",
     selitys="Tässä ei ole miinusmerkkiä.",
     viittaa=["d-cos"]),
   S("int-exp", "Eksponenttifunktio", r"\int e^x \,\mathrm{d}x = e^x + C",
     selitys="Oma derivaattansa on myös oma integraalifunktionsa.",
     viittaa=["d-exp"]),
   S("int-exp-yleinen", "Yleinen eksponenttifunktio",
     r"\int a^x \,\mathrm{d}x = \frac{a^x}{\ln a} + C",
     ehto=r"a > 0,\ a \neq 1",
     selitys="Derivoinnissa tulee kerroin $\\ln a$, joten integroinnissa "
             "sillä jaetaan.",
     viittaa=["d-exp-yleinen"]),
   V("Yhdistetty funktio"),
   K("Ketjusäännölle ei ole yleistä käänteissääntöä: mielivaltaista "
     "yhdistettyä funktiota ei lukiossa osata integroida. Kaksi tapausta "
     "kuitenkin tunnistetaan, ja molemmissa tunnusmerkki on sama – "
     "integroitavassa näkyy sisäfunktion derivaatta tekijänä."),
   S("int-yhdistetty-potenssi", "Yhdistetty potenssifunktio",
     r"\int f'(x)(f(x))^n \,\mathrm{d}x = \frac{(f(x))^{n+1}}{n+1} + C",
     ehto=r"n \neq -1",
     selitys="Potenssisääntö sisäfunktiolle. Kerroin $f'(x)$ on se, joka "
             "ketjusäännössä syntyi – nyt se kuluu pois.",
     milloin="Kun sulkeiden potenssin edessä sattuu olemaan juuri sulkeiden "
             "derivaatta.",
     viittaa=["d-potenssi", "d-yhdistetty"]),
   S("int-logaritmimuoto", "Osamäärä, jonka osoittaja on derivaatta",
     r"\int \frac{f'(x)}{f(x)} \,\mathrm{d}x = \ln |f(x)| + C",
     ehto=r"f(x) \neq 0",
     selitys="Edellisen erikoistapaus eksponentilla $-1$. Tunnistat sen "
             "siitä, että osoittaja on nimittäjän derivaatta.",
     milloin="Rationaalifunktion integroinnissa kokeile aina ensin tätä.",
     viittaa=["int-kaanteisluku"]),
   E(tehtava="Laske $\\int 2x(x^2+1)^3 \\,\\mathrm{d}x$.",
     vaiheet=[
       v("Tunnistetaan sisäfunktio ja sen derivaatta.",
         r"f(x) = x^2 + 1, \quad f'(x) = 2x"),
       v("Integroitava on juuri muotoa $f'(x)(f(x))^n$, joten sääntö sopii "
         "sellaisenaan.", r"\int f'(x)(f(x))^3 \,\mathrm{d}x"),
       v("Eksponentti yhdellä ylös ja jako uudella eksponentilla.",
         r"\frac{(x^2+1)^4}{4} + C"),
     ],
     selitys="Tarkistus derivoimalla: ketjusääntö tuottaa takaisin kertoimen "
             "$2x$."),
   H("Jos sisäfunktion derivaatta ei ole valmiina kertoimena, vakiokertoimen "
     "voi järjestää itse – mutta vain vakion. Lauseketta ei saa siirtää "
     "integraalimerkin ohi: $\\int x^2 f(x) \\,\\mathrm{d}x$ ei ole "
     "$x^2 \\int f(x) \\,\\mathrm{d}x$."),
 ]},

 {"otsikko": "6.14 Määrätty integraali", "sisalto": [
   K("Määräämätön integraali tuotti funktion. Määrätty integraali tuottaa "
     "luvun: se on käyrän ja vaaka-akselin väliin jäävä merkillinen pinta-ala "
     "välillä $[a, b]$. Idea syntyy siitä, että ala arvioidaan suorakaiteilla "
     "ja suorakaiteita kavennetaan."),
   S("ala-ylasumma", "Ala- ja yläsumma",
     selitys="Väli jaetaan osiin ja kullekin osalle piirretään suorakaide, "
             "jonka korkeus on funktion pienin arvo osavälillä (alasumma) tai "
             "suurin arvo (yläsumma). Oikea ala jää näiden väliin.",
     milloin="Perustelutehtävissä: tästä määrätty integraali on määritelty.",
     viittaa=["suorakaidesaanto"]),
   K("Kun osavälejä lisätään, alasumma kasvaa ja yläsumma pienenee. Ne "
     "lähestyvät samaa lukua, ja se luku on määrätty integraali. Tämä on "
     "määritelmä; laskeminen tapahtuu aivan toista reittiä."),
   S("maaratty-integraali", "Määrätty integraali",
     r"\int_a^b f(x) \,\mathrm{d}x = F(b) - F(a)",
     selitys="Tulos on luku, ei funktio. Integroimisvakio kumoutuu "
             "vähennyslaskussa, joten sitä ei tarvitse kirjoittaa.",
     milloin="Aina kun integraalimerkissä on rajat.",
     viittaa=["epaoleellinen-aareton", "analyysin-peruslause"]),
   S("analyysin-peruslause", "Analyysin peruslause",
     r"\int_a^b f(x) \,\mathrm{d}x = F(b) - F(a)",
     ehto=r"f \text{ jatkuva välillä } [a, b]",
     selitys="Lause, joka yhdistää kurssin kaksi puoliskoa: pinta-alan "
             "laskeminen palautuu integraalifunktion löytämiseen. Ilman tätä "
             "jokainen ala olisi laskettava summien raja-arvona.",
     milloin="Tämä on syy siihen, miksi derivointi ja integrointi ovat samalla "
             "kurssilla.",
     viittaa=["maaratty-integraali", "integraalifunktio"]),
   S("sijoitusmerkinta", "Sijoitusmerkintä",
     r"\int_a^b f(x) \,\mathrm{d}x = \sijoitus{a}{b} F(x) = F(b) - F(a)",
     selitys="Sijoitusviiva on muistilappu: se kertoo, että integraalifunktio "
             "on löydetty ja rajat sijoitetaan seuraavaksi. Alaraja tulee "
             "viivan vasempaan alakulmaan ja yläraja oikeaan yläkulmaan.",
     milloin="Laskun keskivaiheilla, kun integraalifunktio on kirjoitettu "
             "mutta rajoja ei ole vielä sijoitettu. Kansainvälisissä "
             "lähteissä sama merkitään hakasulkeilla.",
     viittaa=["maaratty-integraali"]),
   MIKSI("Integroimisvakio kumoutuu, koska se on molemmissa sijoituksissa "
         "sama: $(F(b) + C) - (F(a) + C) = F(b) - F(a)$. Tämä on syy siihen, "
         "miksi määrätyssä integraalissa vakiota ei kirjoiteta – ei siksi, "
         "että se unohdettaisiin, vaan siksi että se häviää joka tapauksessa."),
   V("Laskusäännöt"),
   S("int-osittaminen", "Integroimisvälin osittaminen",
     r"\int_a^b f(x) \,\mathrm{d}x = \int_a^c f(x) \,\mathrm{d}x"
     r" + \int_c^b f(x) \,\mathrm{d}x",
     selitys="Väli saa katkaista mistä tahansa kohdasta.",
     milloin="Pakollinen silloin, kun lauseke vaihtuu kesken välin tai käyrä "
             "ylittää akselin.",
     viittaa=["pinta-ala-itseisarvo"]),
   S("int-samat-rajat", "Samat rajat", r"\int_a^a f(x) \,\mathrm{d}x = 0",
     selitys="Nollan levyisellä välillä ei ole alaa."),
   S("int-rajojen-vaihto", "Rajojen vaihtaminen",
     r"\int_a^b f(x) \,\mathrm{d}x = -\int_b^a f(x) \,\mathrm{d}x",
     selitys="Rajojen järjestyksen vaihto kääntää merkin."),
   S("int-parillinen", "Parillinen funktio",
     r"\int_{-a}^{a} f(x) \,\mathrm{d}x = 2\int_0^a f(x) \,\mathrm{d}x",
     ehto=r"f(-x) = f(x)",
     selitys="Symmetrinen kuvaaja antaa yhtä suuret alat akselin molemmin "
             "puolin, joten riittää laskea toinen ja kaksinkertaistaa.",
     milloin="Säästää puolet työstä, kun rajat ovat vastalukuja."),
   S("int-pariton", "Pariton funktio",
     r"\int_{-a}^{a} f(x) \,\mathrm{d}x = 0", ehto=r"f(-x) = -f(x)",
     selitys="Puolikkaat ovat yhtä suuret mutta erimerkkiset ja kumoavat "
             "toisensa. Huomaa: integraali on nolla, mutta pinta-ala ei ole.",
     milloin="Tarkista symmetria ennen laskemista – vastaus voi olla valmis."),
   V("Kun integraalifunktiota ei löydy"),
   K("Kaikilla funktioilla ei ole integraalifunktiota, joka osattaisiin "
     "kirjoittaa. Silloin palataan alkuperäiseen ideaan ja arvioidaan ala "
     "suorakaiteilla."),
   S("suorakaidesaanto", "Suorakaidesääntö",
     r"\int_a^b f(x) \,\mathrm{d}x \approx h \left( f(x_1) + f(x_2)"
     r" + \ldots + f(x_n) \right) = h \sum_{i=1}^{n} f(x_i)",
     selitys="Väli jaetaan $n$ yhtä leveään osaan ja kullekin piirretään "
             "suorakaide. Mitä suurempi $n$, sitä tarkempi arvio.",
     milloin="Kun integroitavaa ei osata integroida – kokeessa tyypillisesti "
             "mittausdatasta tai annetusta taulukosta.",
     viittaa=["aritmeettinen-summa", "ala-ylasumma"]),
   S("suorakaide-leveys", "Osavälin leveys", r"h = \frac{b-a}{n}",
     selitys="Välin pituus jaettuna osien lukumäärällä."),
   E(tehtava="Laske $\\int_0^2 3x^2 \\,\\mathrm{d}x$.",
     vaiheet=[
       v("Etsitään integraalifunktio potenssisäännöllä.",
         r"\int 3x^2 \,\mathrm{d}x = x^3"),
       v("Kirjoitetaan sijoitusviiva. Vakiota ei tarvita, koska se kumoutuu.",
         r"\sijoitus{0}{2} x^3"),
       v("Sijoitetaan yläraja ja alaraja ja vähennetään.",
         r"2^3 - 0^3 = 8"),
     ],
     selitys="Vastaus on luku: käyrän ja akselin väliin jäävä ala välillä "
             "$[0, 2]$."),
   H("Tarkista aina kumpi raja on ylhäällä. Vaihtuneet rajat kääntävät "
     "vastauksen merkin, ja negatiivinen pinta-ala paljastaa virheen heti."),
 ]},

 {"otsikko": "6.15 Pinta-ala", "sisalto": [
   K("Määrätty integraali ei ole pinta-ala vaan merkillinen ala: akselin "
     "alapuolella se antaa negatiivisia arvoja. Pinta-alatehtävässä on siksi "
     "aina kaksi vaihetta: selvitä missä käyrä kulkee, ja vasta sitten "
     "integroi."),
   S("pinta-ala-ylapuoli", "Käyrän ja $x$-akselin väliin jäävä ala",
     r"A = \int_a^b f(x) \,\mathrm{d}x", ehto=r"f(x) \geq 0",
     selitys="Kun käyrä on akselin yläpuolella koko välillä, integraali on "
             "suoraan pinta-ala.",
     milloin="Yksinkertaisin tapaus – mutta ehto on tarkistettava."),
   S("pinta-ala-alapuoli", "Kun käyrä on akselin alapuolella",
     r"A = -\int_a^b f(x) \,\mathrm{d}x", ehto=r"f(x) \leq 0",
     selitys="Integraali on negatiivinen, mutta pinta-ala ei voi olla. "
             "Etumerkki käännetään."),
   S("pinta-ala-itseisarvo", "Kun käyrä vaihtaa merkkiä",
     r"A = \int_a^b |f(x)| \,\mathrm{d}x",
     selitys="Väli on jaettava funktion nollakohdissa osiin ja osat "
             "laskettava erikseen. Itseisarvomerkkiä ei integroida "
             "sellaisenaan.",
     milloin="Aina kun käyrä ylittää akselin tarkasteluvälillä.",
     viittaa=["merkkikaavio", "int-osittaminen"]),
   MIKSI("Jos merkin vaihtumista ei huomaa, integraali antaa alojen erotuksen "
         "eikä summaa. Pariton funktio välillä $[-a, a]$ on ääritapaus: "
         "integraali on tasan nolla, vaikka kuvaajan ja akselin väliin jää "
         "selvästi alaa. Nollakohtien etsiminen ei siis ole varmuuden vuoksi "
         "tehtävä lisätyö vaan osa ratkaisua."),
   S("pinta-ala-kahden-valissa", "Kahden käyrän väliin jäävä ala",
     r"A = \int_a^b (f(x) - g(x)) \,\mathrm{d}x", ehto=r"f(x) \geq g(x)",
     selitys="Ylempi miinus alempi. Rajat ovat käyrien leikkauspisteiden "
             "$x$-koordinaatit.",
     milloin="Kun alue on kahden käyrän välissä. Akselin puoli ei tällöin "
             "vaikuta mitään: erotus on positiivinen, vaikka molemmat käyrät "
             "olisivat akselin alapuolella.",
     viittaa=["pinta-ala-ylapuoli"]),
   S("pinta-ala-y-akseli", "Käyrän ja $y$-akselin väliin jäävä ala",
     r"A = \int_c^d g(y) \,\mathrm{d}y",
     selitys="Käyrä kirjoitetaan muotoon $x = g(y)$ ja integroidaan $y$:n "
             "suhteen. Rajat luetaan pystyakselilta.",
     milloin="Kun alue rajautuu pystyakseliin. Sama lasku kierrettynä "
             "yhdeksänkymmentä astetta.",
     viittaa=["pinta-ala-ylapuoli"]),
   E(tehtava="Laske käyrien $y = x^2$ ja $y = x$ väliin jäävä pinta-ala.",
     vaiheet=[
       v("Rajat ovat leikkauspisteet, joten ratkaistaan ne ensin.",
         r"x^2 = x \iff x(x-1) = 0 \iff x = 0 \text{ tai } x = 1"),
       v("Välillä $]0, 1[$ suora on paraabelin yläpuolella, esimerkiksi "
         "kohdassa $x = \\frac{1}{2}$.",
         r"\tfrac{1}{2} > \left( \tfrac{1}{2} \right)^2"),
       v("Ylempi miinus alempi ja integrointi.",
         r"A = \int_0^1 (x - x^2) \,\mathrm{d}x"),
       v("Integraalifunktio ja sijoitus.",
         r"\sijoitus{0}{1} \left( \frac{x^2}{2} - \frac{x^3}{3} \right)"
         r" = \frac{1}{2} - \frac{1}{3} = \frac{1}{6}"),
     ],
     selitys="Kumpi on ylempänä selviää testaamalla yksi piste väliltä – "
             "kuvaa ei tarvitse piirtää tarkasti."),
   H("Rajoja ei anneta pinta-alatehtävässä yleensä valmiina. Ne ovat "
     "nollakohtia tai leikkauspisteitä, ja ne on ratkaistava ensin."),
 ]},

 {"otsikko": "6.16 Tilavuus", "sisalto": [
   K("Pinta-ala saatiin summaamalla äärettömän kapeita suorakaiteita. "
     "Tilavuus saadaan samalla ajatuksella: kappale viipaloidaan ja "
     "viipaleiden pinta-alat summataan. Ainoa uusi asia on se, että nyt "
     "integroidaan pinta-alaa eikä korkeutta."),
   S("tilavuusintegraali", "Tilavuus poikkileikkauksen avulla",
     r"V = \int_a^b A(x) \,\mathrm{d}x",
     selitys="$A(x)$ on poikkileikkauksen pinta-ala kohdassa $x$. Tämä on "
             "koko luvun ainoa sääntö; loput ovat sen erikoistapauksia.",
     milloin="Kun poikkileikkaus tunnetaan jokaisessa kohdassa.",
     viittaa=["pinta-ala-ylapuoli"]),
   S("pyorahdyskappale", "Pyörähdyskappaleen tilavuus",
     r"V = \pi \int_a^b (f(x))^2 \,\mathrm{d}x",
     selitys="Kun käyrä pyörähtää $x$-akselin ympäri, poikkileikkaus on "
             "ympyrä, jonka säde on $f(x)$. Ympyrän alasta $\\pi r^2$ tulee "
             "$\\pi (f(x))^2$.",
     milloin="Tavallisin tilavuustehtävä.",
     viittaa=["ympyran-ala", "pallon-tilavuus", "tilavuusintegraali"]),
   MIKSI("Pyörähdyskappaleen kaavaa ei tarvitse opetella erikseen. Jos "
         "muistaa, että tilavuus on poikkileikkauksen alan integraali, riittää "
         "kysyä: millainen poikkileikkaus tästä kappaleesta tulee? "
         "Pyörähdyksessä se on ympyrä, jonka säde on käyrän etäisyys "
         "akselista. Loput on ympyrän pinta-alan kaava. Samasta syystä "
         "neliön muotoinen poikkileikkaus antaisi $\\int (f(x))^2$ ilman "
         "piitä."),
   S("pyorahdys-erotus", "Kahden käyrän rajaama pyörähdyskappale",
     r"V = \pi \int_a^b \left( (f(x))^2 - (g(x))^2 \right) \,\mathrm{d}x",
     ehto=r"f(x) \geq g(x) \geq 0",
     selitys="Poikkileikkaus on rengas: ulompi ympyrä miinus sisempi. Sama "
             "kuin laskisi kaksi pyörähdyskappaletta ja vähentäisi.",
     milloin="Kun kahden käyrän välinen alue pyörähtää akselin ympäri.",
     viittaa=["pyorahdyskappale", "pinta-ala-kahden-valissa"]),
   H("Erotus otetaan neliöistä, ei ennen neliöintiä. Lauseke "
     "$(f(x) - g(x))^2$ on eri asia kuin $(f(x))^2 - (g(x))^2$, ja se on "
     "tämän luvun tavallisin virhe."),
   S("pyorahdys-vaippa", "Pyörähdyspinnan ala",
     r"A = 2\pi \int_a^b |f(x)| \sqrt{1 + (f'(x))^2} \,\mathrm{d}x",
     selitys="Vaipan ala, ei tilavuus. Neliöjuuritermi ottaa huomioon sen, "
             "että vino pinta on pidempi kuin sen vaakasuora varjo.",
     milloin="Harvinainen; tarkista taulukkokirjasta."),
   E(tehtava="Käyrä $y = \\sqrt{x}$ pyörähtää $x$-akselin ympäri välillä "
             "$[0, 4]$. Laske tilavuus.",
     vaiheet=[
       v("Poikkileikkaus on ympyrä, jonka säde on $\\sqrt{x}$.",
         r"A(x) = \pi (\sqrt{x})^2 = \pi x"),
       v("Neliöinti siistii juuren pois – tämä on tavallista "
         "pyörähdystehtävissä.", r"V = \pi \int_0^4 x \,\mathrm{d}x"),
       v("Integraalifunktio ja sijoitus.",
         r"V = \pi \sijoitus{0}{4} \frac{x^2}{2} = \pi \cdot 8"),
       v("Tilavuus.", r"V = 8\pi"),
     ],
     selitys="Neliöinti tekee juurifunktioista helppoja juuri "
             "pyörähdystehtävissä."),
   H("Säde on käyrän etäisyys pyörähdysakselista. Jos akseli ei ole "
     "$x$-akseli vaan esimerkiksi suora $y = 1$, säde on $f(x) - 1$."),
 ]},
]}

TEHTAVAT_INTEGRAALI = [







]

TEHTAVAT_INTEGRAALI += [
]

TEHTAVAT_INTEGRAALI += [



]

LUKU["alaluvut"] += LUKU_INTEGRAALI["alaluvut"]
TEHTAVAT += TEHTAVAT_INTEGRAALI


# ===========================================================================
# Lisätehtävät
#
# Kurssin 16 alaluvusta yhdessätoista oli vain yksi tehtävä, joten yhden
# aiheen harjoittelu teoriasivun napista ei tuottanut toistoa lainkaan.
# Tässä osassa jokainen alaluku nostetaan useaan tehtävään, ja samaa asiaa
# kysytään monesta suunnasta. Perustelut kirjoitetaan niin, että ne
# seisovat yksin: mikä sääntö, mistä tilanteen tunnistaa ja miten
# vastaukseen päädytään. Ks. maa3.py, jossa tapa on kuvattu.
# ===========================================================================

TEHTAVAT += [
 # --- 6.1 Raja-arvo ------------------------------------------------------
 T("maa6-lisa-saanto-raja-arvo", "laskusaanto", "6.1 Raja-arvo",
   "Jos funktio on jatkuva tarkasteltavassa kohdassa, raja-arvo saadaan "
   "yksinkertaisesti sijoittamalla: $\\lim_{x \\to a} f(x) = f(a)$. "
   "Polynomit, sinit, kosinit ja eksponenttifunktiot ovat jatkuvia kaikkialla, "
   "joten niillä sijoitus riittää aina. Vasta kun sijoitus tuottaa "
   "epämääräisen muodon kuten $\\frac{0}{0}$, tarvitaan sieventämistä.",
   [oikea(kaava=r"\lim_{x \to a} f(x) = f(a)"),
    vaara("Raja-arvo ei ole funktion arvojen keskiarvo molemmin puolin. Jatkuvalla funktiolla se on täsmälleen funktion arvo kyseisessä kohdassa.", kaava=r"\lim_{x \to a} f(x) = \frac{f(a^-) + f(a^+)}{2}"),
    vaara("Derivaatta kertoo muutosnopeuden, ei funktion lähestymää arvoa. Nämä ovat eri suureita.", kaava=r"\lim_{x \to a} f(x) = f'(a)"),
    vaara("Raja-arvo ei ole aina nolla. Se on se arvo, jota funktio lähestyy, ja se voi olla mikä tahansa luku.", kaava=r"\lim_{x \to a} f(x) = 0")],
   kysymys="Miten jatkuvan funktion raja-arvo kohdassa $a$ lasketaan?",
   saanto="raja-arvo-sijoittamalla"),

 T("maa6-lisa-valivaihe-nolla-per-nolla", "valivaihe", "6.1 Raja-arvo",
   "Sijoitus antaa $\\frac{0}{0}$, joka on epämääräinen muoto – se ei "
   "tarkoita ettei raja-arvoa ole, vaan että lauseketta on sievennettävä. "
   "Osoittaja jakautuu tekijöihin: $x^2 - 4 = (x-2)(x+2)$. Tekijä $x-2$ "
   "supistuu, jolloin jäljelle jää $x + 2$, ja sijoitus antaa $4$. "
   "Supistaminen on sallittua, koska raja-arvossa $x$ lähestyy kakkosta "
   "muttei ole koskaan tasan kaksi.",
   [oikea(kaava=r"\lim_{x \to 2} \frac{(x-2)(x+2)}{x-2} = \lim_{x \to 2} (x+2) = 4"),
    vaara("Muoto $\\frac{0}{0}$ ei tarkoita, ettei raja-arvoa olisi. Se on merkki siitä, että lauseke vaatii sieventämistä – tässä tekijöihin jaon.", kaava=r"\text{raja-arvoa ei ole}"),
    vaara("Osoittajan ja nimittäjän nollautuminen ei tee tuloksesta nollaa. Osamäärä $\\frac{0}{0}$ voi lähestyä mitä tahansa lukua.", kaava=r"\lim_{x \to 2} \frac{x^2-4}{x-2} = 0"),
    vaara("Termejä ei voi supistaa yksitellen: $\\frac{x^2-4}{x-2}$ ei ole $\\frac{x^2}{x} - \\frac{4}{2}$. Supistaminen vaatii yhteisen tekijän koko osoittajasta.", kaava=r"\lim_{x \to 2} \left(x - 2\right) = 0")],
   kysymys="Mikä on raja-arvo $\\lim_{x \\to 2} \\frac{x^2-4}{x-2}$?",
   saanto="raja-arvo"),

 T("maa6-lisa-ehto-raja-arvo", "maarittelyehto", "6.1 Raja-arvo",
   "Raja-arvo on olemassa vain jos funktio lähestyy samaa arvoa molemmilta "
   "puolilta: vasemmanpuoleisen ja oikeanpuoleisen raja-arvon on oltava "
   "yhtä suuret. Jos ne eroavat, funktio hyppää kohdassa eikä raja-arvoa "
   "ole. Olennaista on, ettei funktion arvolla kohdassa $a$ ole mitään "
   "merkitystä – funktio voi olla siinä määrittelemätön ja silti sillä voi "
   "olla raja-arvo, kuten edellisessä supistustehtävässä.",
   [oikea(teksti="Vasemman- ja oikeanpuoleinen raja-arvo ovat yhtä suuret."),
    vaara("Funktion ei tarvitse olla määritelty kohdassa $a$. Juuri siksi raja-arvo on hyödyllinen käsite – se kertoo mitä kohti arvot menevät, vaikka itse kohta puuttuisi.", teksti="Funktio on määritelty kohdassa $a$."),
    vaara("Jatkuvuus on vahvempi ehto kuin raja-arvon olemassaolo. Jatkuvuus vaatii lisäksi, että raja-arvo on sama kuin funktion arvo.", teksti="Funktio on jatkuva kohdassa $a$."),
    vaara("Derivoituvuus on vielä vahvempi ehto. Funktiolla voi olla raja-arvo kohdassa, jossa se ei ole derivoituva – esimerkiksi itseisarvofunktion kärki.", teksti="Funktio on derivoituva kohdassa $a$.")],
   kysymys="Milloin funktiolla on raja-arvo kohdassa $a$?",
   saanto="raja-arvo"),

 T("maa6-lisa-perustelu-raja-arvo-maarittely", "perustelu", "6.1 Raja-arvo",
   "Raja-arvo kysyy, mitä kohti funktion arvot menevät kun muuttuja lähestyy "
   "kohtaa – ei sitä, mikä arvo kohdassa on. Juuri tämä tekee käsitteestä "
   "hyödyllisen: lauseke $\\frac{x^2-4}{x-2}$ ei ole määritelty kohdassa "
   "$x = 2$, koska nimittäjä nollautuu, mutta arvot lähestyvät nelosta "
   "molemmilta puolilta. Ilman tätä erottelua derivaatan määritelmää ei "
   "voisi edes kirjoittaa, sillä siinä erotusosamäärä on muotoa "
   "$\\frac{0}{0}$ rajalla.",
   [oikea(teksti="Raja-arvo kuvaa funktion käyttäytymistä kohdan ympärillä, ei sen arvoa kohdassa."),
    vaara("Raja-arvo ei ole likiarvo vaan täsmällinen luku. Se määritellään tarkasti, vaikka funktio ei kyseistä arvoa saavuttaisikaan.", teksti="Raja-arvo on likiarvo funktion arvolle."),
    vaara("Sijoittaminen toimii vain jatkuville funktioille. Jos se aina toimisi, raja-arvoa ei tarvittaisi erillisenä käsitteenä.", teksti="Raja-arvo on sama kuin sijoittamalla saatu arvo."),
    vaara("Raja-arvo ei koske vain määrittelemättömiä kohtia. Se on määritelty kaikkialla, missä funktio lähestyy samaa arvoa molemmilta puolilta.", teksti="Raja-arvoa tarvitaan vain, kun funktio on määrittelemätön.")],
   kysymys="Miksi funktiolla voi olla raja-arvo kohdassa, jossa se ei ole määritelty?",
   saanto="raja-arvo"),

 # --- 6.2 Jatkuvuus ------------------------------------------------------
 T("maa6-lisa-saanto-jatkuvuus", "laskusaanto", "6.2 Jatkuvuus",
   "Jatkuvuus kohdassa $a$ vaatii kolme asiaa yhtä aikaa: funktion on oltava "
   "määritelty kohdassa, raja-arvon on oltava olemassa, ja näiden on oltava "
   "sama luku. Tiiviisti $\\lim_{x \\to a} f(x) = f(a)$. Jos jokin kolmesta "
   "puuttuu, funktio on epäjatkuva – kuvaajaan tulee reikä, hyppy tai "
   "asymptootti. Havainnollisesti jatkuva funktio voidaan piirtää nostamatta "
   "kynää paperista.",
   [oikea(kaava=r"\lim_{x \to a} f(x) = f(a)"),
    vaara("Pelkkä raja-arvon olemassaolo ei riitä. Funktio voi lähestyä arvoa, vaikka sen oma arvo kohdassa olisi aivan toinen – silloin kuvaajassa on irrallinen piste.", kaava=r"\lim_{x \to a} f(x) \text{ on olemassa}"),
    vaara("Pelkkä määrittely ei takaa jatkuvuutta. Porrasfunktio on määritelty kaikkialla mutta hyppää, eikä ole hyppykohdassaan jatkuva.", kaava=r"f(a) \text{ on olemassa}"),
    vaara("Derivoituvuus on jatkuvuutta vahvempi ehto. Jatkuva funktio ei välttämättä ole derivoituva – itseisarvofunktio on jatkuva nollassa muttei derivoituva.", kaava=r"f'(a) \text{ on olemassa}")],
   kysymys="Milloin funktio on jatkuva kohdassa $a$?",
   saanto="jatkuvuus"),

 T("maa6-lisa-valivaihe-jatkuvuus", "valivaihe", "6.2 Jatkuvuus",
   "Paloittain määritellyn funktion jatkuvuus tarkistetaan liitoskohdassa. "
   "Vasemmalta lähestyttäessä arvot menevät kohti $2 \\cdot 1 + 1 = 3$ ja "
   "oikealta kohti $1^2 + a = 1 + a$. Jatkuvuus vaatii näiden yhtäsuuruutta, "
   "joten $1 + a = 3$ ja $a = 2$. Liitoskohta on ainoa paikka, jossa ongelma "
   "voi syntyä – kummallakin puolella on polynomi, ja ne ovat jatkuvia "
   "kaikkialla.",
   [oikea(kaava=r"1 + a = 3 \ \Rightarrow\ a = 2"),
    vaara("Lausekkeet asetetaan yhtä suuriksi liitoskohdassa, ei vähennetä toisistaan. Erotuksen nollaaminen antaa saman yhtälön, mutta tässä sijoitus on tehty väärin päin.", kaava=r"3 - (1+a) = 1 \ \Rightarrow\ a = 1"),
    vaara("Liitoskohta on $x = 1$, ei $x = 0$. Sijoitus on tehtävä siihen kohtaan, jossa määrittely vaihtuu.", kaava=r"a = 1"),
    vaara("Derivaattojen yhtäsuuruus takaisi sileyden, ei jatkuvuutta. Jatkuvuuteen riittää, että funktion arvot kohtaavat.", kaava=r"2 = 2 \cdot 1 \ \Rightarrow\ a \text{ vapaa}")],
   kysymys="Funktio on $f(x) = 2x+1$, kun $x \\leq 1$, ja $f(x) = x^2 + a$, kun $x > 1$. Millä $a$:n arvolla funktio on jatkuva?",
   saanto="jatkuvuus"),

 T("maa6-lisa-perustelu-jatkuvuus-derivoituvuus", "perustelu", "6.2 Jatkuvuus",
   "Derivoituvuus on jatkuvuutta vahvempi ominaisuus: jokainen derivoituva "
   "funktio on jatkuva, muttei toisin päin. Vastaesimerkki on "
   "$f(x) = |x|$ kohdassa $x = 0$. Se on jatkuva, koska arvot lähestyvät "
   "nollaa molemmilta puolilta ja $f(0) = 0$. Derivoituva se ei ole, koska "
   "vasemmalta kulmakerroin on $-1$ ja oikealta $+1$ – erotusosamäärän "
   "raja-arvo on eri puolilta eri, eikä derivaattaa siksi ole. Kärki "
   "kuvaajassa on juuri tämän merkki.",
   [oikea(teksti="Jatkuvuus ei takaa derivoituvuutta: kuvaajassa voi olla kärki, jossa kulmakerroin vaihtuu äkisti."),
    vaara("Suunta on päinvastainen: derivoituvuudesta seuraa jatkuvuus, ei jatkuvuudesta derivoituvuus. Tämä on vahvempaan ehtoon vetoamista.", teksti="Jatkuvuus takaa derivoituvuuden, joten väite pätee."),
    vaara("Itseisarvofunktio on jatkuva nollassa: $\\lim_{x \\to 0}|x| = 0 = |0|$. Kuvaajassa ei ole katkosta vaan kärki.", teksti="Itseisarvofunktio ei ole jatkuva nollassa."),
    vaara("Määrittelemättömyys ei ole syy. Funktio $|x|$ on määritelty kaikkialla – ongelma on kulmakertoimen hyppäys, ei puuttuva arvo.", teksti="Funktio ei ole derivoituva, koska se on määrittelemätön.")],
   kysymys="Onko jatkuva funktio aina derivoituva?",
   saanto="jatkuvuus"),

 T("maa6-lisa-ehto-jatkuvuus-polynomi", "maarittelyehto", "6.2 Jatkuvuus",
   "Polynomit, sini, kosini ja eksponenttifunktio ovat jatkuvia kaikkialla. "
   "Rationaalifunktio on jatkuva kaikkialla paitsi nimittäjän nollakohdissa, "
   "joissa sitä ei ole määritelty. Tämä on käytännössä tärkein tapaus: "
   "epäjatkuvuuskohdat löytyvät ratkaisemalla, milloin nimittäjä nollautuu. "
   "Esimerkiksi $\\frac{1}{x-3}$ on jatkuva kaikkialla paitsi kohdassa "
   "$x = 3$.",
   [oikea(teksti="Kaikkialla paitsi nimittäjän nollakohdissa."),
    vaara("Rationaalifunktio on jatkuva lähes kaikkialla. Vain nimittäjän nollakohdat ovat ongelmallisia, ja niitä on tyypillisesti vain muutama.", teksti="Ei missään, koska nimittäjä voi nollautua."),
    vaara("Osoittajan nollakohdat eivät aiheuta epäjatkuvuutta. Siellä funktio saa vain arvon nolla, mikä on täysin kelvollista.", teksti="Kaikkialla paitsi osoittajan nollakohdissa."),
    vaara("Rationaalifunktio voi olla jatkuva myös negatiivisilla arvoilla. Merkki ei liity jatkuvuuteen mitenkään.", teksti="Vain siellä, missä funktio saa positiivisia arvoja.")],
   kysymys="Missä rationaalifunktio on jatkuva?",
   saanto="jatkuvuus"),

 # --- 6.3 Muutosnopeus ja derivaatan määritelmä -------------------------
 T("maa6-lisa-saanto-erotusosamaara", "laskusaanto", "6.3 Muutosnopeus ja derivaatan määritelmä",
   "Erotusosamäärä $\\frac{f(x+h)-f(x)}{h}$ on keskimääräinen muutosnopeus "
   "välillä pituudeltaan $h$ – geometrisesti sekantin kulmakerroin. "
   "Derivaatta syntyy, kun väli kutistetaan nollaan: "
   "$f'(x) = \\lim_{h \\to 0} \\frac{f(x+h)-f(x)}{h}$. Raja-arvo tarvitaan, "
   "koska sijoitus $h = 0$ antaisi suoraan $\\frac{0}{0}$. Sekantista tulee "
   "tangentti, ja keskimääräisestä nopeudesta hetkellinen.",
   [oikea(kaava=r"f'(x) = \lim_{h \to 0} \frac{f(x+h)-f(x)}{h}"),
    vaara("Nimittäjässä on $h$, ei $x$. Osamäärässä jaetaan sillä matkalla, jonka muuttuja kulkee, ja se on $h$.", kaava=r"f'(x) = \lim_{h \to 0} \frac{f(x+h)-f(x)}{x}"),
    vaara("Raja-arvo otetaan $h$:n suhteen, ei $x$:n. Muuttuja $x$ on se kohta, jossa derivaatta lasketaan, ja se pysyy kiinteänä.", kaava=r"f'(x) = \lim_{x \to 0} \frac{f(x+h)-f(x)}{h}"),
    vaara("Erotuksen järjestys on väärin päin, jolloin derivaatan merkki kääntyisi: nouseva funktio saisi negatiivisen derivaatan.", kaava=r"f'(x) = \lim_{h \to 0} \frac{f(x)-f(x+h)}{h}")],
   kysymys="Mikä on derivaatan määritelmä?",
   saanto="erotusosamaara"),

 T("maa6-lisa-valivaihe-erotusosamaara", "valivaihe", "6.3 Muutosnopeus ja derivaatan määritelmä",
   "Lasketaan erotusosamäärä funktiolle $f(x) = x^2$. Osoittaja on "
   "$(x+h)^2 - x^2 = x^2 + 2xh + h^2 - x^2 = 2xh + h^2$. Jakamalla $h$:lla "
   "saadaan $2x + h$, ja kun $h \\to 0$, tulos on $2x$. Olennaista on, että "
   "$h$ supistuu pois ennen rajankäyntiä – juuri siksi $\\frac{0}{0}$ ei jää "
   "ongelmaksi. Tulos vastaa potenssisääntöä $(x^2)' = 2x$.",
   [oikea(kaava=r"\frac{2xh+h^2}{h} = 2x + h, \quad \lim_{h \to 0}(2x+h) = 2x"),
    vaara("Binomin neliö on laskettu väärin: $(x+h)^2 = x^2 + 2xh + h^2$, ei $x^2 + h^2$. Ristitermi $2xh$ on juuri se, josta derivaatta syntyy.", kaava=r"\frac{x^2+h^2-x^2}{h} = h, \quad \lim_{h \to 0} h = 0"),
    vaara("Termi $h$ jäi jäljelle rajankäynnissä. Kun $h$ lähestyy nollaa, $2x + h$ lähestyy arvoa $2x$.", kaava=r"2x + h"),
    vaara("Supistaminen on tehty vain osittain: molemmat osoittajan termit sisältävät tekijän $h$, joten kumpikin supistuu.", kaava=r"\frac{2xh+h^2}{h} = 2xh + h")],
   kysymys="Mikä on funktion $f(x) = x^2$ derivaatta määritelmän avulla?",
   saanto="erotusosamaara"),

 T("maa6-lisa-perustelu-derivaatta-tulkinta", "perustelu", "6.3 Muutosnopeus ja derivaatan määritelmä",
   "Derivaatta on erotusosamäärän raja-arvo, ja erotusosamäärä on sekantin "
   "kulmakerroin. Kun $h$ pienenee, sekantin toinen piste liukuu kohti "
   "ensimmäistä ja sekantti kääntyy kohti tangenttia. Rajalla saadaan siis "
   "tangentin kulmakerroin kohdassa $x$. Tästä seuraa derivaatan kaksi "
   "tulkintaa, jotka ovat sama asia: geometrisesti kuvaajan jyrkkyys ja "
   "fysikaalisesti hetkellinen muutosnopeus.",
   [oikea(teksti="Tangentin kulmakerroin kohdassa $x$, eli funktion hetkellinen muutosnopeus."),
    vaara("Sekantin kulmakerroin on erotusosamäärä ennen rajankäyntiä. Derivaatta syntyy vasta kun $h \\to 0$ ja sekantti kääntyy tangentiksi.", teksti="Sekantin kulmakerroin välillä $[x, x+h]$."),
    vaara("Funktion arvo ja sen muutosnopeus ovat eri asioita. Funktio voi olla suuri mutta muuttua hitaasti, tai pieni ja muuttua nopeasti.", teksti="Funktion arvo kohdassa $x$."),
    vaara("Pinta-ala liittyy integraaliin, ei derivaattaan. Ne ovat käänteisiä operaatioita.", teksti="Kuvaajan ja $x$-akselin väliin jäävä pinta-ala.")],
   kysymys="Mitä derivaatta $f'(x)$ kertoo geometrisesti?",
   saanto="derivaatta-kohdassa"),

 T("maa6-lisa-ehto-derivoituvuus", "maarittelyehto", "6.3 Muutosnopeus ja derivaatan määritelmä",
   "Derivaatta on erotusosamäärän raja-arvo, joten se on olemassa vain jos "
   "tuo raja-arvo on olemassa – eli vasemmalta ja oikealta lähestyttäessä "
   "saadaan sama luku. Kuvaajassa tämä näkyy siten, ettei käyrässä ole "
   "kärkeä eikä katkosta. Kärjessä kulmakerroin hyppää, kuten "
   "itseisarvofunktiolla nollassa, eikä yhtä tangenttia voi piirtää.",
   [oikea(teksti="Erotusosamäärän raja-arvo on olemassa, eli sama molemmilta puolilta."),
    vaara("Jatkuvuus on välttämätön muttei riittävä ehto. Jatkuva funktio voi silti olla derivoitumaton kärkikohdassa.", teksti="Funktio on jatkuva kohdassa."),
    vaara("Derivaatta voi hyvin olla nolla – se tarkoittaa vaakasuoraa tangenttia, kuten ääriarvokohdassa. Nolla on kelvollinen derivaatan arvo.", teksti="Derivaatta on nollasta eroava."),
    vaara("Funktion ei tarvitse olla kasvava. Vähenevällä funktiolla derivaatta on negatiivinen, mikä on yhtä lailla olemassa.", teksti="Funktio on kasvava kohdassa.")],
   kysymys="Milloin funktio on derivoituva kohdassa?",
   saanto="derivaattafunktio"),

 T("maa6-lisa-valivaihe-muutosnopeus", "valivaihe", "6.3 Muutosnopeus ja derivaatan määritelmä",
   "Keskimääräinen muutosnopeus on erotusosamäärä ilman rajankäyntiä: "
   "$\\frac{f(5)-f(2)}{5-2} = \\frac{25-4}{3} = 7$. Se on sekantin "
   "kulmakerroin välin päätepisteiden kautta. Hetkellinen muutosnopeus "
   "olisi eri asia – se vaatisi derivaatan tietyssä kohdassa, esimerkiksi "
   "$f'(2) = 4$. Kysymyssanat erottavat nämä: keskimääräinen viittaa väliin, "
   "hetkellinen yksittäiseen kohtaan.",
   [oikea(kaava=r"\frac{f(5)-f(2)}{5-2} = \frac{25-4}{3} = 7"),
    vaara("Tämä on derivaatta kohdassa $5$ eli hetkellinen muutosnopeus. Kysymys koskee keskimääräistä nopeutta koko välillä.", kaava=r"f'(5) = 10"),
    vaara("Nimittäjästä puuttuu välin pituus. Erotus on jaettava sillä matkalla, jonka muuttuja kulkee, eli kolmella.", kaava=r"f(5) - f(2) = 21"),
    vaara("Arvot on laskettu keskiarvona, ei muutosnopeutena. Keskimääräinen muutosnopeus on erotus jaettuna välin pituudella.", kaava=r"\frac{25+4}{2} = 14{,}5")],
   kysymys="Mikä on funktion $f(x) = x^2$ keskimääräinen muutosnopeus välillä $[2, 5]$?",
   saanto="erotusosamaara"),
]

TEHTAVAT += [
 # --- 6.4 Derivointisäännöt ---------------------------------------------
 T("maa6-lisa-saanto-potenssi", "laskusaanto", "6.4 Derivointisäännöt",
   "Potenssisääntö on $\\left(x^n\\right)' = nx^{n-1}$: eksponentti tulee "
   "kertoimeksi eteen ja pienenee yhdellä. Sääntö pätee kaikille "
   "eksponenteille, myös negatiivisille ja murtoluvuille – siksi myös "
   "$\\frac{1}{x} = x^{-1}$ ja $\\sqrt{x} = x^{1/2}$ derivoidaan sillä, "
   "kunhan ne ensin kirjoitetaan potenssimuotoon. Tarkistus: $n = 1$ antaa "
   "$(x)' = 1$, mikä on oikein.",
   [oikea(kaava=r"\left(x^n\right)' = nx^{n-1}"),
    vaara("Eksponentti pienenee yhdellä, ei kasva. Kasvava eksponentti kuuluu integroimiseen, joka on derivoinnin käänteisoperaatio.", kaava=r"\left(x^n\right)' = nx^{n+1}"),
    vaara("Kerroin puuttuu. Pelkkä eksponentin pienentäminen antaisi $(x^2)' = x$, kun oikea vastaus on $2x$.", kaava=r"\left(x^n\right)' = x^{n-1}"),
    vaara("Eksponentti ei säily ennallaan. Tämä antaisi $(x^3)' = 3x^3$, joka kasvaa paljon liian nopeasti.", kaava=r"\left(x^n\right)' = nx^n")],
   kysymys="Mikä on potenssifunktion derivointisääntö?",
   saanto="d-potenssifunktio"),

 T("maa6-lisa-saanto-tulo", "laskusaanto", "6.4 Derivointisäännöt",
   "Tulon derivaatta ei ole derivaattojen tulo. Oikea sääntö on "
   "$(fg)' = f'g + fg'$: kumpikin tekijä derivoidaan vuorollaan toisen "
   "pysyessä ennallaan, ja tulokset lasketaan yhteen. Tämän voi tarkistaa "
   "esimerkillä: $(x \\cdot x)' = (x^2)' = 2x$, ja sääntö antaa "
   "$1 \\cdot x + x \\cdot 1 = 2x$. Derivaattojen tulo antaisi $1$, mikä on "
   "väärin.",
   [oikea(kaava=r"(fg)' = f'g + fg'"),
    vaara("Derivaattojen tulo on väärä sääntö. Testi $(x \\cdot x)'$ paljastaa sen: oikea vastaus on $2x$, mutta tämä antaisi $1 \\cdot 1 = 1$.", kaava=r"(fg)' = f'g'"),
    vaara("Merkki on väärä. Vähennys kuuluu osamäärän sääntöön, jossa osoittajassa on $f'g - fg'$.", kaava=r"(fg)' = f'g - fg'"),
    vaara("Vain toinen tekijä on derivoitu. Molemmat on käytävä läpi vuorollaan, muuten sääntö ei ole symmetrinen – $(fg)'$ ja $(gf)'$ antaisivat eri tuloksen.", kaava=r"(fg)' = f'g")],
   kysymys="Mikä on tulon derivointisääntö?",
   saanto="d-tulo"),

 T("maa6-lisa-saanto-osamaara", "laskusaanto", "6.4 Derivointisäännöt",
   "Osamäärän sääntö on $\\left(\\frac{f}{g}\\right)' = \\frac{f'g - fg'}"
   "{g^2}$. Kaksi asiaa menee helposti pieleen: osoittajan järjestys ja "
   "merkki. Osoittajassa derivoidaan ensin osoittaja, ja termit "
   "vähennetään – toisin kuin tulon säännössä, jossa ne lasketaan yhteen. "
   "Järjestys on olennainen juuri siksi, että vähennyslasku ei ole "
   "vaihdannainen. Nimittäjään tulee $g^2$.",
   [oikea(kaava=r"\left(\frac{f}{g}\right)' = \frac{f'g - fg'}{g^2}"),
    vaara("Osoittajan termit ovat väärässä järjestyksessä, jolloin koko derivaatan merkki kääntyy. Vähennyslasku ei ole vaihdannainen.", kaava=r"\frac{fg' - f'g}{g^2}"),
    vaara("Merkki on väärä: osamäärän säännössä vähennetään, tulon säännössä lasketaan yhteen. Tämä on tulon sääntö väärään paikkaan sijoitettuna.", kaava=r"\frac{f'g + fg'}{g^2}"),
    vaara("Derivaattojen osamäärä on väärä sääntö. Testi $\\left(\\frac{x^2}{x}\\right)' = (x)' = 1$ paljastaa sen: tämä antaisi $\\frac{2x}{1} = 2x$.", kaava=r"\frac{f'}{g'}")],
   kysymys="Mikä on osamäärän derivointisääntö?",
   saanto="d-osamaara"),

 T("maa6-saanto-osamaara", "laskusaanto", "6.4 Derivointisäännöt",
   "Osamäärän säännössä $\\left(\\frac{f}{g}\\right)' = \\frac{f'g-fg'}{g^2}$ "
   "nimittäjä korotetaan neliöön. Syyn näkee johtamalla säännön tulon "
   "säännöstä: $\\frac{f}{g} = f \\cdot g^{-1}$, ja ketjusääntö tuottaa "
   "$g^{-2}$:n, josta yhteinen nimittäjä $g^2$. Käytännössä riittää muistaa "
   "kolme asiaa: osoittaja ensin, miinus, ja nimittäjä neliöön.",
   [oikea(kaava=r"\frac{f'g - fg'}{g^2}"),
    vaara("Nimittäjä jää neliöimättä. Yksiköistäkin virheen näkee: osoittajassa on kahden funktion tulo, joten nimittäjässä on oltava vastaava aste.", kaava=r"\frac{f'g - fg'}{g}"),
    vaara("Osoittajan järjestys on käänteinen, mikä kääntää derivaatan merkin. Oikein päin derivoidaan ensin osoittaja.", kaava=r"\frac{fg' - f'g}{g^2}"),
    vaara("Derivaattojen osamäärä ei ole osamäärän derivaatta. Tämä sekoittaa saman virheen kuin tulon säännössä.", kaava=r"\frac{f'}{g'}")],
   kysymys="Mikä on osamäärän $\\frac{f}{g}$ derivaatta?", saanto="d-osamaara"),

 T("maa6-lisa-valivaihe-polynomi", "valivaihe", "6.4 Derivointisäännöt",
   "Polynomi derivoidaan termeittäin summan säännön nojalla. Termi $3x^4$ "
   "antaa $3 \\cdot 4x^3 = 12x^3$, termi $-5x^2$ antaa $-10x$, termi $7x$ "
   "antaa $7$ ja vakio $-2$ antaa nollan. Yhteensä $f'(x) = 12x^3 - 10x + 7$. "
   "Vakion häviäminen on olennaista: vakio ei muutu, joten sen "
   "muutosnopeus on nolla – siksi integroitaessa tarvitaan "
   "integroimisvakio.",
   [oikea(kaava=r"f'(x) = 12x^3 - 10x + 7"),
    vaara("Vakiotermi $-2$ on jäänyt mukaan. Vakion derivaatta on nolla, koska vakio ei muutu.", kaava=r"f'(x) = 12x^3 - 10x + 7 - 2"),
    vaara("Kertoimia ei ole kerrottu eksponenteilla. Potenssisäännössä eksponentti tulee kertoimeksi: $3x^4$ antaa $12x^3$, ei $3x^3$.", kaava=r"f'(x) = 3x^3 - 5x + 7"),
    vaara("Termi $7x$ derivoituu vakioksi $7$, ei nollaksi. Vain vakiotermi häviää, ei ensimmäisen asteen termi.", kaava=r"f'(x) = 12x^3 - 10x")],
   kysymys="Derivoi $f(x) = 3x^4 - 5x^2 + 7x - 2$.",
   saanto="d-summa"),

 T("maa6-lisa-valivaihe-tulo", "valivaihe", "6.4 Derivointisäännöt",
   "Tulon sääntö: $f = x^2$ ja $g = \\sin x$, joten $f' = 2x$ ja "
   "$g' = \\cos x$. Sijoitus antaa $(fg)' = 2x\\sin x + x^2\\cos x$. "
   "Molemmat termit tarvitaan – pelkkä $2x\\cos x$ olisi derivaattojen "
   "tulo, mikä on eri sääntö ja väärä. Tulon sääntöä tarvitaan aina kun "
   "kaksi $x$:stä riippuvaa tekijää kerrotaan keskenään; vakiokerroin sen "
   "sijaan kulkee mukana sellaisenaan.",
   [oikea(kaava=r"(x^2 \sin x)' = 2x\sin x + x^2 \cos x"),
    vaara("Tämä on derivaattojen tulo, ei tulon derivaatta. Sääntö on $f'g + fg'$, ei $f'g'$.", kaava=r"2x \cos x"),
    vaara("Merkki on väärä: tulon säännössä termit lasketaan yhteen. Vähennys kuuluu osamäärän sääntöön.", kaava=r"2x\sin x - x^2 \cos x"),
    vaara("Vain toinen tekijä on derivoitu. Myös $\\sin x$ on $x$:stä riippuva, joten sekin on derivoitava vuorollaan.", kaava=r"2x \sin x")],
   kysymys="Derivoi $f(x) = x^2 \\sin x$.", saanto="d-tulo"),

 T("maa6-lisa-perustelu-vakio", "perustelu", "6.4 Derivointisäännöt",
   "Derivaatta mittaa muutosnopeutta, ja vakiofunktio ei muutu lainkaan – "
   "sen kuvaaja on vaakasuora. Vaakasuoran kulmakerroin on nolla, joten "
   "$f'(x) = 0$. Saman näkee määritelmästä: erotusosamäärän osoittaja "
   "$f(x+h) - f(x) = c - c = 0$, joten koko osamäärä on nolla ennen "
   "rajankäyntiäkin. Tästä seuraa myös integroinnin integroimisvakio: koska "
   "kaikki vakiot häviävät derivoitaessa, niitä ei voi palauttaa "
   "yksikäsitteisesti.",
   [oikea(teksti="Vakiofunktio ei muutu, joten sen muutosnopeus on nolla."),
    vaara("Vakio ei katoa sääntönä vaan siksi, että se ei muutu. Tämä on havainto, ei perustelu – kysymys on juuri siitä miksi sääntö pätee.", teksti="Derivoinnissa vakiot jätetään aina pois."),
    vaara("Derivaatan arvo ei riipu vakion suuruudesta. Myös suuren vakion derivaatta on nolla, koska sekään ei muutu.", teksti="Vakio on niin pieni, ettei sillä ole vaikutusta."),
    vaara("Potenssisääntö selittää vakion derivaatan vain muodossa $cx^0$, mutta varsinainen syy on muuttumattomuus. Sääntöön vetoaminen ei vastaa kysymykseen miksi.", teksti="Potenssisäännön mukaan $x^0$ derivoituu nollaksi.")],
   kysymys="Miksi vakiofunktion derivaatta on nolla?",
   saanto="d-vakio"),

 # --- 6.5 Yhdistetty funktio ja sen derivaatta --------------------------
 T("maa6-saanto-ketju", "laskusaanto", "6.5 Yhdistetty funktio ja sen derivaatta",
   "Ketjusääntö on $\\left(f(g(x))\\right)' = f'(g(x)) \\cdot g'(x)$: ensin "
   "derivoidaan ulkofunktio sisäfunktion paikalla, sitten kerrotaan "
   "sisäfunktion derivaatalla. Jälkimmäinen tekijä on se, joka useimmiten "
   "unohtuu. Tarkistuksen voi tehdä helpolla tapauksella: $(2x)^2 = 4x^2$ "
   "derivoituu suoraan $8x$:ksi, ja ketjusääntö antaa "
   "$2(2x) \\cdot 2 = 8x$ – ilman sisäderivaattaa tulos olisi $4x$.",
   [oikea(kaava=r"\left(f(g(x))\right)' = f'(g(x)) \cdot g'(x)"),
    vaara("Sisäfunktion derivaatta puuttuu. Tämä on ketjusäännön yleisin virhe, ja sen huomaa helposta testitapauksesta: $(2x)^2$ antaisi $4x$ eikä $8x$.", kaava=r"\left(f(g(x))\right)' = f'(g(x))"),
    vaara("Derivaattojen tulo ilman sijoitusta ei ole ketjusääntö. Ulkofunktion derivaatta lasketaan sisäfunktion kohdalla, ei muuttujan $x$ kohdalla.", kaava=r"\left(f(g(x))\right)' = f'(x) \cdot g'(x)"),
    vaara("Ulko- ja sisäfunktio ovat vaihtaneet paikkaa. Ulkofunktio derivoidaan ja sisäfunktio jää sen sisälle, ei toisin päin.", kaava=r"\left(f(g(x))\right)' = g'(f(x)) \cdot f'(x)")],
   kysymys="Mikä on yhdistetyn funktion derivointisääntö?", saanto="d-yhdistetty"),

 T("maa6-lisa-valivaihe-ketju-potenssi", "valivaihe", "6.5 Yhdistetty funktio ja sen derivaatta",
   "Ulkofunktio on potenssi ja sisäfunktio $3x^2 - 1$. Potenssisääntö "
   "ulkofunktiolle antaa $5(3x^2-1)^4$, ja sisäfunktion derivaatta on "
   "$6x$. Tulos on näiden tulo: $30x(3x^2-1)^4$. Sisäfunktiota ei kosketa "
   "ulkoderivoinnissa – se kopioituu sellaisenaan sulkeiden sisään – ja "
   "vasta erillinen tekijä $g'(x)$ huomioi sen muuttumisen.",
   [oikea(kaava=r"5(3x^2-1)^4 \cdot 6x = 30x(3x^2-1)^4"),
    vaara("Sisäderivaatta $6x$ puuttuu. Ilman sitä tulos on sama kuin jos sisällä olisi pelkkä $x$, mikä ei pidä paikkaansa.", kaava=r"5(3x^2-1)^4"),
    vaara("Sisäfunktio on derivoitu myös sulkeiden sisällä. Ulkoderivoinnissa sisältö kopioituu muuttumattomana, ja sen muutos huomioidaan erillisenä kertoimena.", kaava=r"5(6x)^4 \cdot 6x"),
    vaara("Eksponentti on pienennettävä yhdellä. Tämä jättää potenssin ennalleen, jolloin lausekkeen aste kasvaa yhdellä liikaa.", kaava=r"5(3x^2-1)^5 \cdot 6x")],
   kysymys="Derivoi $f(x) = (3x^2-1)^5$.", saanto="d-potenssi"),

 T("maa6-lisa-valivaihe-ketju-sin", "valivaihe", "6.5 Yhdistetty funktio ja sen derivaatta",
   "Ulkofunktio on sini, sisäfunktio $5x$. Sinin derivaatta on kosini, "
   "joten ulkoderivaatta on $\\cos 5x$, ja sisäderivaatta on $5$. Tulos on "
   "$5\\cos 5x$. Kerroin $5$ on juuri se, mikä unohtuu ketjusäännössä "
   "useimmin – ja sen puuttumisen huomaa siitä, että $\\sin 5x$ heilahtelee "
   "viisi kertaa nopeammin kuin $\\sin x$, joten myös sen muutosnopeuden "
   "kuuluu olla suurempi.",
   [oikea(kaava=r"(\sin 5x)' = 5\cos 5x"),
    vaara("Sisäderivaatta $5$ puuttuu. Funktio $\\sin 5x$ muuttuu viisi kertaa nopeammin kuin $\\sin x$, joten kerroin on välttämätön.", kaava=r"\cos 5x"),
    vaara("Sisäfunktio on derivoitu kosinin sisällä. Ketjusäännössä sisältö pysyy ennallaan ulkoderivaatassa.", kaava=r"5\cos 5"),
    vaara("Sinin derivaatta on kosini, ei miinus kosini. Miinusmerkki kuuluu kosinin derivaattaan.", kaava=r"-5\cos 5x")],
   kysymys="Derivoi $f(x) = \\sin 5x$.", saanto="d-yhdistetty"),

 T("maa6-lisa-ehto-ketju-tunnistus", "maarittelyehto", "6.5 Yhdistetty funktio ja sen derivaatta",
   "Yhdistetyn funktion tunnistaa siitä, että muuttujalle tehdään kaksi "
   "peräkkäistä operaatiota: ensin jotain $x$:lle, sitten jotain "
   "tulokselle. Lauseke $\\sin(x^2)$ on yhdistetty, koska $x$ ensin "
   "neliöidään ja sitten otetaan sini. Sen sijaan $x^2 \\sin x$ ei ole "
   "yhdistetty vaan tulo – siinä kaksi funktiota kerrotaan rinnakkain, ei "
   "ketjuteta peräkkäin. Säännön valinta ratkeaa juuri tästä erosta.",
   [oikea(teksti="Muuttujalle tehdään kaksi peräkkäistä operaatiota, joista toinen vaikuttaa ensimmäisen tulokseen."),
    vaara("Kahden funktion esiintyminen ei riitä. Myös tulossa ja osamäärässä on kaksi funktiota, mutta ne ovat rinnakkain eivätkä sisäkkäin.", teksti="Lausekkeessa esiintyy kaksi eri funktiota."),
    vaara("Sulkeet ovat usein vihje muttei ehto. Lauseke $(x+1)(x+2)$ sisältää sulkeet mutta on tulo, ei yhdistetty funktio.", teksti="Lausekkeessa on sulkeet."),
    vaara("Aste ei ratkaise. Yhdistetty funktio voi olla mitä astetta tahansa, ja korkea-asteinen polynomi ei ole yhdistetty.", teksti="Lauseke on vähintään toista astetta.")],
   kysymys="Mistä yhdistetyn funktion tunnistaa?",
   saanto="yhdistetty-funktio"),

 M("maa6-miten-ketju", "6.5 Yhdistetty funktio ja sen derivaatta",
   "Derivoi funktio $f(x) = \\sqrt{x^2+1}$.",
   "Lauseke on yhdistetty: sisällä $x^2+1$ ja ulkona neliöjuuri. Juuri "
   "kannattaa kirjoittaa ensin potenssimuotoon, $f(x) = (x^2+1)^{1/2}$, "
   "jolloin potenssisääntö toimii. Ulkoderivaatta on "
   "$\\frac{1}{2}(x^2+1)^{-1/2}$ ja sisäderivaatta $2x$, joten tulos on "
   "$\\frac{2x}{2\\sqrt{x^2+1}} = \\frac{x}{\\sqrt{x^2+1}}$. "
   "Potenssimuotoon kirjoittaminen on tässä se vaihe, joka tekee "
   "derivoinnista suoraviivaista.",
   [oikea(teksti="Kirjoita juuri potenssina $(x^2+1)^{1/2}$ ja käytä ketjusääntöä potenssisäännön kanssa."),
    vaara("Sisäderivaatta puuttuu. Pelkkä juurifunktion derivaatta olettaisi, että sisällä on $x$ eikä $x^2+1$.", teksti="Käytä juurifunktion derivaattaa $\\frac{1}{2\\sqrt{x}}$ sellaisenaan."),
    vaara("Neliöjuuri ei jakaudu summan yli: $\\sqrt{x^2+1} \\neq x + 1$. Esimerkiksi $x = 0$ antaisi $1$ ja $1$, mutta $x = 3$ antaisi $\\sqrt{10} \\approx 3{,}16$ eikä $4$.", teksti="Jaa juuri termeittäin ja derivoi $x$ ja $1$ erikseen."),
    vaara("Tulon sääntö koskee kahta rinnakkaista tekijää. Tässä funktiot ovat sisäkkäin, joten tarvitaan ketjusääntö.", teksti="Käytä tulon derivointisääntöä.")],
   saanto="d-yhdistetty"),
]

TEHTAVAT += [
 # --- 6.6 Alkeisfunktioiden derivaatat ----------------------------------
 T("maa6-lisa-saanto-sin", "laskusaanto", "6.6 Alkeisfunktioiden derivaatat",
   "Sinin derivaatta on kosini ja kosinin derivaatta on miinus sini. "
   "Miinusmerkki kuuluu nimenomaan kosinille, ja sen paikan muistaa "
   "kuvaajasta: kohdassa $x = 0$ sini nousee jyrkimmillään, joten sen "
   "derivaatan kuuluu olla suurimmillaan – ja $\\cos 0 = 1$. Kosini taas on "
   "kohdassa $x = 0$ huipussaan ja kääntyy laskuun, joten sen derivaatan on "
   "oltava nolla ja sen jälkeen negatiivinen.",
   [oikea(kaava=r"(\sin x)' = \cos x"),
    vaara("Miinusmerkki kuuluu kosinin derivaattaan, ei sinin. Kohdassa $x = 0$ sini nousee, joten sen derivaatan on oltava positiivinen.", kaava=r"(\sin x)' = -\cos x"),
    vaara("Sini ei derivoidu itsekseen. Tämä ominaisuus on eksponenttifunktiolla $e^x$, joka on ainoa itsensä derivaatta.", kaava=r"(\sin x)' = \sin x"),
    vaara("Tämä on kosinin derivaatta, ei sinin. Funktiot menevät helposti ristiin, ja kuvaajan kulku auttaa tarkistamaan.", kaava=r"(\sin x)' = -\sin x")],
   kysymys="Mikä on sinin derivaatta?", saanto="d-sin"),

 T("maa6-saanto-cos", "laskusaanto", "6.6 Alkeisfunktioiden derivaatat",
   "Kosinin derivaatta on $-\\sin x$. Miinusmerkki on tässä olennainen ja "
   "se unohtuu helposti. Sen voi perustella kuvaajasta: kohdassa $x = 0$ "
   "kosini on huipussaan arvossa $1$ ja alkaa laskea, joten derivaatan on "
   "oltava siinä nolla ja heti sen jälkeen negatiivinen. Juuri niin "
   "$-\\sin x$ käyttäytyy, kun taas $+\\sin x$ olisi positiivinen.",
   [oikea(kaava=r"(\cos x)' = -\sin x"),
    vaara("Miinusmerkki puuttuu. Kosini laskee origon oikealla puolella, joten sen derivaatan on oltava siellä negatiivinen – $\\sin x$ on siinä positiivinen.", kaava=r"(\cos x)' = \sin x"),
    vaara("Tämä on sinin derivaatta. Funktiot ovat vaihtaneet paikkaa.", kaava=r"(\cos x)' = \cos x"),
    vaara("Kosini ei derivoidu itsensä vastaluvuksi. Derivaatta on toinen trigonometrinen funktio, ei sama funktio.", kaava=r"(\cos x)' = -\cos x")],
   kysymys="Mikä on kosinin derivaatta?", saanto="d-cos"),

 T("maa6-lisa-saanto-exp-ln", "laskusaanto", "6.6 Alkeisfunktioiden derivaatat",
   "Eksponenttifunktio $e^x$ on ainoa funktio, joka on oma derivaattansa: "
   "$(e^x)' = e^x$. Juuri tämä tekee luvusta $e$ erityisen. Yleisellä "
   "kantaluvulla tulee kerroin: $(a^x)' = a^x \\ln a$, ja koska "
   "$\\ln e = 1$, erikoistapaus seuraa siitä. Luonnollisen logaritmin "
   "derivaatta taas on $\\frac{1}{x}$ – se on käänteisfunktion derivaatta, "
   "ja siksi $\\frac{1}{x}$:n integraali on logaritmi.",
   [oikea(kaava=r"(e^x)' = e^x, \quad (\ln x)' = \frac{1}{x}"),
    vaara("Potenssisääntö ei päde eksponenttifunktioon. Siinä muuttuja on kantaluvussa, tässä eksponentissa – $x^2$ ja $2^x$ ovat eri asioita.", kaava=r"(e^x)' = xe^{x-1}"),
    vaara("Logaritmin derivaatta on $\\frac{1}{x}$, ei logaritmi itse. Vain eksponenttifunktio on oma derivaattansa.", kaava=r"(e^x)' = e^x, \quad (\ln x)' = \ln x"),
    vaara("Logaritmin derivaatassa ei ole miinusmerkkiä. Logaritmi on kasvava funktio, joten sen derivaatan on oltava positiivinen siellä missä se on määritelty.", kaava=r"(e^x)' = e^x, \quad (\ln x)' = -\frac{1}{x}")],
   kysymys="Mitkä ovat $e^x$:n ja $\\ln x$:n derivaatat?", saanto="d-exp"),

 T("maa6-lisa-valivaihe-juuri", "valivaihe", "6.6 Alkeisfunktioiden derivaatat",
   "Juuri kirjoitetaan ensin potenssiksi: $\\sqrt{x} = x^{1/2}$. "
   "Potenssisääntö antaa $\\frac{1}{2}x^{-1/2} = \\frac{1}{2\\sqrt{x}}$. "
   "Negatiivinen eksponentti siirtää $x$:n nimittäjään, ja $x^{1/2}$ on "
   "juuri. Huomaa, ettei derivaatta ole määritelty kohdassa $x = 0$, vaikka "
   "funktio itse on – nimittäjä nollautuisi. Tämä on tyypillinen "
   "juurifunktion piirre.",
   [oikea(kaava=r"\left(\sqrt{x}\right)' = \tfrac{1}{2}x^{-1/2} = \frac{1}{2\sqrt{x}}"),
    vaara("Juuri ei derivoidu itsekseen. Potenssisääntö pienentää eksponenttia, jolloin $\\frac{1}{2}$:sta tulee $-\\frac{1}{2}$.", kaava=r"\left(\sqrt{x}\right)' = \sqrt{x}"),
    vaara("Eksponenttia on kasvatettu pienentämisen sijaan. Derivoinnissa eksponentti vähenee yhdellä: $\\frac{1}{2} - 1 = -\\frac{1}{2}$.", kaava=r"\left(\sqrt{x}\right)' = \tfrac{1}{2}x^{3/2}"),
    vaara("Kerroin $\\frac{1}{2}$ puuttuu. Potenssisäännössä eksponentti tulee kertoimeksi eteen.", kaava=r"\left(\sqrt{x}\right)' = \frac{1}{\sqrt{x}}")],
   kysymys="Derivoi $f(x) = \\sqrt{x}$.", saanto="d-juuri"),

 T("maa6-lisa-valivaihe-ln-yhdistetty", "valivaihe", "6.6 Alkeisfunktioiden derivaatat",
   "Tässä on yhdistetty funktio: ulkona logaritmi, sisällä $x^2+1$. "
   "Ulkoderivaatta on $\\frac{1}{x^2+1}$ ja sisäderivaatta $2x$, joten "
   "tulos on $\\frac{2x}{x^2+1}$. Yleinen muoto kannattaa huomata: "
   "$(\\ln g(x))' = \\frac{g'(x)}{g(x)}$ – sisäfunktion derivaatta "
   "osoittajaan ja funktio itse nimittäjään. Tätä muotoa tarvitaan myös "
   "integroinnissa toiseen suuntaan.",
   [oikea(kaava=r"\left(\ln(x^2+1)\right)' = \frac{2x}{x^2+1}"),
    vaara("Sisäderivaatta puuttuu osoittajasta. Ilman sitä tulos olisi sama kuin jos sisällä olisi pelkkä $x$.", kaava=r"\frac{1}{x^2+1}"),
    vaara("Logaritmi ei jakaudu summan yli: $\\ln(x^2+1) \\neq \\ln x^2 + \\ln 1$. Sääntö koskee tuloa, ei summaa.", kaava=r"\frac{2}{x} + 0"),
    vaara("Osoittaja ja nimittäjä ovat vaihtaneet paikkaa. Logaritmin derivaatassa funktio itse on nimittäjässä.", kaava=r"\frac{x^2+1}{2x}")],
   kysymys="Derivoi $f(x) = \\ln(x^2+1)$.", saanto="d-ln"),

 T("maa6-lisa-ehto-ln-derivaatta", "maarittelyehto", "6.6 Alkeisfunktioiden derivaatat",
   "Logaritmi on määritelty vain positiivisille luvuille, joten myös sen "
   "derivaatta $\\frac{1}{x}$ on käytössä vain kun $x > 0$. Vaikka lauseke "
   "$\\frac{1}{x}$ olisi laskettavissa negatiivisillekin luvuille, se ei "
   "ole funktion $\\ln x$ derivaatta siellä – alkuperäistä funktiota ei "
   "yksinkertaisesti ole. Tämä tulee vastaan integroitaessa: "
   "$\\frac{1}{x}$:n integraali kirjoitetaan $\\ln|x|$, jotta se kattaa "
   "myös negatiivisen puolen.",
   [oikea(kaava=r"x > 0"),
    vaara("Nolla ei kelpaa: $\\ln 0$ ei ole määritelty, eikä $\\frac{1}{0}$ ole luku.", kaava=r"x \geq 0"),
    vaara("Negatiivisilla luvuilla logaritmia ei ole, joten sen derivaattaakaan ei ole. Lausekkeen laskettavuus ei riitä.", kaava=r"x \neq 0"),
    vaara("Logaritmi on määritelty myös ykköstä pienemmille positiivisille luvuille, esimerkiksi $\\ln 0{,}5 \\approx -0{,}69$.", kaava=r"x > 1")],
   kysymys="Millä ehdolla $(\\ln x)' = \\frac{1}{x}$ pätee?", saanto="d-ln"),

 # --- 6.7 Funktion kulku -------------------------------------------------
 T("maa6-lisa-saanto-kulku", "laskusaanto", "6.7 Funktion kulku",
   "Derivaatta on tangentin kulmakerroin, joten sen merkki kertoo "
   "funktion kulkusuunnan: positiivinen derivaatta tarkoittaa nousevaa "
   "tangenttia ja siten kasvavaa funktiota. Negatiivinen derivaatta "
   "tarkoittaa vähenevää ja nolla vaakasuoraa tangenttia. Tämä on "
   "kulkukaavion koko perusta – derivaatan merkki ratkaistaan ja siitä "
   "luetaan, missä funktio kasvaa ja missä vähenee.",
   [oikea(kaava=r"f'(x) > 0 \Rightarrow f \text{ on kasvava}"),
    vaara("Merkit ovat toisin päin. Negatiivinen kulmakerroin tarkoittaa laskevaa tangenttia ja siten vähenevää funktiota.", kaava=r"f'(x) < 0 \Rightarrow f \text{ on kasvava}"),
    vaara("Funktion oma arvo ei kerro kulkusuunnasta. Funktio voi olla positiivinen ja silti vähenevä, kuten $f(x) = 10 - x$ kohdassa $x = 1$.", kaava=r"f(x) > 0 \Rightarrow f \text{ on kasvava}"),
    vaara("Nollakohdissa tangentti on vaakasuora, eli funktio ei kasva eikä vähene. Ne ovat ääriarvokohtien ehdokkaita.", kaava=r"f'(x) = 0 \Rightarrow f \text{ on kasvava}")],
   kysymys="Mitä derivaatan merkki kertoo funktion kulusta?", saanto="kasvava"),

 T("maa6-lisa-valivaihe-merkkikaavio", "valivaihe", "6.7 Funktion kulku",
   "Derivaatta on $f'(x) = 3x^2 - 12x = 3x(x-4)$, ja sen nollakohdat ovat "
   "$x = 0$ ja $x = 4$. Nämä jakavat lukusuoran kolmeen väliin, joissa "
   "merkki testataan sijoittamalla: $f'(-1) = 15 > 0$, $f'(1) = -9 < 0$ ja "
   "$f'(5) = 15 > 0$. Funktio siis kasvaa, vähenee ja kasvaa. "
   "Tekijöihinjako nopeuttaa merkin päättelyä – tulon merkin näkee "
   "tekijöistä ilman laskemista.",
   [oikea(kaava=r"f'(x) = 3x(x-4), \quad \text{nollakohdat } x = 0 \text{ ja } x = 4"),
    vaara("Derivaatta on laskettu väärin: $6x^2$ olisi funktion $2x^3$ derivaatta, mutta tässä on $x^3$. Potenssisääntö antaa $3x^2$.", kaava=r"f'(x) = 6x^2 - 12x"),
    vaara("Termin $-6x^2$ derivaatta on $-12x$, ei $-6x$. Kerroin ja eksponentti kerrotaan keskenään.", kaava=r"f'(x) = 3x^2 - 6x"),
    vaara("Nollakohdat ratkaistaan derivaatasta, ei funktiosta. Funktion nollakohdat kertovat missä kuvaaja leikkaa akselin, eivät missä se kääntyy.", kaava=r"x^3 - 6x^2 = 0 \ \Rightarrow\ x = 0 \text{ tai } x = 6")],
   kysymys="Mitkä ovat funktion $f(x) = x^3 - 6x^2$ derivaatan nollakohdat?",
   saanto="merkkikaavio"),

 T("maa6-lisa-perustelu-kulku", "perustelu", "6.7 Funktion kulku",
   "Derivaatan nollakohta tarkoittaa vaakasuoraa tangenttia, mutta se ei "
   "yksin tee kohdasta ääriarvoa. Funktio voi myös vain tasaantua hetkeksi "
   "ja jatkaa samaan suuntaan – näin käy funktiolle $f(x) = x^3$ "
   "kohdassa $x = 0$, jossa $f'(0) = 0$ mutta funktio on kasvava koko "
   "ajan. Ääriarvo edellyttää, että derivaatan merkki vaihtuu kohdan yli. "
   "Siksi pelkkä nollakohtien ratkaiseminen ei riitä, vaan merkkikaavio on "
   "tarpeen.",
   [oikea(teksti="Ääriarvo vaatii, että derivaatan merkki vaihtuu kohdassa – pelkkä nollakohta ei riitä."),
    vaara("Nollakohta on ääriarvon välttämätön ehto muttei riittävä. Funktio $x^3$ on vastaesimerkki: derivaatta nollautuu, mutta ääriarvoa ei ole.", teksti="Jokainen derivaatan nollakohta on ääriarvokohta."),
    vaara("Toinen derivaatta on yksi tapa tutkia asiaa, mutta lukiossa käytetään merkkikaaviota – ja se vastaa kysymykseen suoraan.", teksti="Ääriarvo tunnistetaan vain toisen derivaatan avulla."),
    vaara("Funktion arvo nollakohdassa ei kerro mitään siitä, onko kyseessä ääriarvo. Ääriarvo voi olla millä korkeudella tahansa.", teksti="Ääriarvo tunnistetaan funktion arvosta kyseisessä kohdassa.")],
   kysymys="Miksi derivaatan nollakohta ei aina ole ääriarvokohta?",
   saanto="merkkikaavio"),

 T("maa6-kuvaaja-derivaatta", "kuvaaja", "6.7 Funktion kulku",
   "Derivaatan kuvaaja kertoo alkuperäisen funktion kulun. Kun "
   "$f(x) = x^2$, derivaatta on $f'(x) = 2x$ – nouseva suora, joka leikkaa "
   "$x$-akselin origossa. Tämä vastaa kuvaajan käyttäytymistä: paraabeli "
   "laskee kun $x < 0$ (derivaatta negatiivinen), kääntyy origossa "
   "(derivaatta nolla) ja nousee kun $x > 0$ (derivaatta positiivinen). "
   "Derivaatan nollakohta on siis täsmälleen funktion ääriarvokohta.",
   [oikea(lauseke="2*x"),
    vaara("Tämä on alkuperäinen funktio, ei sen derivaatta. Paraabeli ei voi olla oma derivaattansa – derivointi laskee asteen yhdellä.", lauseke="x^2"),
    vaara("Kerroin puuttuu. Potenssisääntö tuo eksponentin kertoimeksi, joten $x^2$ derivoituu $2x$:ksi eikä $x$:ksi.", lauseke="x"),
    vaara("Vakiofunktio olisi derivaatta vain jos alkuperäinen olisi suora. Paraabelin jyrkkyys muuttuu, joten derivaatan on muututtava.", lauseke="2")],
   kysymys="Mikä kuvaaja on funktion $f(x) = x^2$ derivaatta?",
   kaava=r"f(x) = x^2", ikkuna={"x0": -4, "x1": 4, "y0": -5, "y1": 8},
   saanto="kasvava"),

 T("maa6-lisa-ehto-kulku-vali", "maarittelyehto", "6.7 Funktion kulku",
   "Kasvavuus ja vähenevyys ovat välin ominaisuuksia, eivät yksittäisen "
   "pisteen. Siksi vastauksessa ilmoitetaan aina väli, ei pelkkä kohta: "
   "funktio on kasvava välillä, jolla derivaatta on positiivinen. "
   "Derivaatan nollakohdat ovat välien rajoja, ja ne otetaan yleensä mukaan "
   "välin päätepisteinä, koska funktio on niissä yhä kasvava tai vähenevä "
   "laajassa mielessä.",
   [oikea(teksti="Välinä, jolla derivaatta on positiivinen."),
    vaara("Yksittäinen piste ei riitä. Kasvavuus määritellään vertaamalla funktion arvoja eri kohdissa, mikä vaatii välin.", teksti="Yksittäisenä kohtana, jossa derivaatta on positiivinen."),
    vaara("Funktion arvon merkki ei kerro kulkusuunnasta. Negatiivinenkin funktio voi olla kasvava.", teksti="Välinä, jolla funktio saa positiivisia arvoja."),
    vaara("Nollakohdat ovat välien rajoja, eivät itse vastaus. Niiden välissä olevat alueet muodostavat vastauksen.", teksti="Derivaatan nollakohtina.")],
   kysymys="Miten funktion kasvavuus ilmoitetaan vastauksessa?",
   saanto="kasvava"),
]

TEHTAVAT += [
 # --- 6.8 Ääriarvot ------------------------------------------------------
 T("maa6-lisa-saanto-aariarvo", "laskusaanto", "6.8 Ääriarvot",
   "Ääriarvokohdassa tangentti on vaakasuora, joten derivaatta on nolla. "
   "Tämä on välttämätön ehto, muttei riittävä: lisäksi derivaatan merkin "
   "on vaihduttava kohdan yli. Jos merkki vaihtuu plussasta miinukseen, "
   "kyseessä on maksimi; miinuksesta plussaan taas minimi. Jos merkki ei "
   "vaihdu, kohta on pelkkä tasaantuma – kuten $x^3$:n origossa.",
   [oikea(kaava=r"f'(x) = 0 \text{ ja merkki vaihtuu}"),
    vaara("Pelkkä nollakohta ei riitä. Funktiolla $x^3$ derivaatta nollautuu origossa, mutta funktio vain tasaantuu ja jatkaa kasvuaan.", kaava=r"f'(x) = 0"),
    vaara("Funktion arvo ei kerro ääriarvosta. Ääriarvo voi olla millä korkeudella tahansa, myös nollasta poikkeavalla.", kaava=r"f(x) = 0"),
    vaara("Derivaatta ei saa olla nollasta eroava ääriarvokohdassa – silloin tangentti olisi vino ja funktio jatkaisi nousuaan tai laskuaan.", kaava=r"f'(x) \neq 0")],
   kysymys="Mikä on ääriarvokohdan ehto?", saanto="aariarvokohta"),

 T("maa6-valivaihe-aariarvo", "valivaihe", "6.8 Ääriarvot",
   "Ääriarvokohdat haetaan derivaatan nollakohdista. Derivaatta on "
   "$f'(x) = 3x^2 - 6x = 3x(x-2)$, joten nollakohdat ovat $x = 0$ ja "
   "$x = 2$. Tekijöihinjako on tässä nopein tie – toisen asteen "
   "ratkaisukaava toimisi myös, mutta yhteinen tekijä $3x$ näkyy suoraan. "
   "Nollakohdat ovat vasta ehdokkaita: merkkikaavio ratkaisee, kumpi on "
   "maksimi ja kumpi minimi.",
   [oikea(kaava=r"f'(x) = 3x(x-2) = 0 \ \Rightarrow\ x = 0 \text{ tai } x = 2"),
    vaara("Nollakohdat on ratkaistu funktiosta, ei derivaatasta. Funktion nollakohdat kertovat missä kuvaaja leikkaa $x$-akselin, eivät missä se kääntyy.", kaava=r"x^3 - 3x^2 = 0 \ \Rightarrow\ x = 0 \text{ tai } x = 3"),
    vaara("Derivaatta on laskettu väärin: termin $-3x^2$ derivaatta on $-6x$, ei $-3x$. Kerroin ja eksponentti kerrotaan.", kaava=r"f'(x) = 3x^2 - 3x"),
    vaara("Tulon nollasääntö antaa kaksi ratkaisua, ei yhtä. Myös tekijä $x-2$ voi olla nolla.", kaava=r"x = 0")],
   kysymys="Mitkä ovat funktion $f(x) = x^3 - 3x^2$ ääriarvokohtien ehdokkaat?",
   saanto="aariarvokohta"),

 T("maa6-perustelu-aariarvo", "perustelu", "6.8 Ääriarvot",
   "Suljetulla välillä funktion suurin ja pienin arvo voi löytyä kahdesta "
   "paikasta: sisäpuolisesta ääriarvokohdasta tai välin päätepisteestä. "
   "Päätepisteissä derivaatta ei välttämättä ole nolla – funktio voi olla "
   "siellä yhä nousussa – joten pelkkä derivaatan nollakohtien tutkiminen "
   "jättäisi ne huomaamatta. Siksi kaikkien ehdokkaiden arvot lasketaan ja "
   "verrataan keskenään. Avoimella välillä päätepisteitä ei ole, eikä "
   "suurinta arvoa välttämättä saavuteta lainkaan.",
   [oikea(teksti="Suurin arvo voi olla myös välin päätepisteessä, jossa derivaatta ei ole nolla."),
    vaara("Päätepisteet eivät ole ääriarvokohtia derivaatan mielessä, mutta ne voivat silti antaa suurimman arvon. Juuri siksi ne on tutkittava erikseen.", teksti="Päätepisteet ovat aina ääriarvokohtia."),
    vaara("Derivaatta ei yleensä ole nolla päätepisteessä. Jos se olisi, päätepisteet löytyisivät jo nollakohtien joukosta eikä erillistä tarkastelua tarvittaisi.", teksti="Derivaatta on aina nolla päätepisteissä."),
    vaara("Funktio on määritelty myös päätepisteissä, kun väli on suljettu. Avoimella välillä tilanne olisi toinen.", teksti="Funktio ei ole määritelty päätepisteissä.")],
   kysymys="Miksi suljetulla välillä on tutkittava myös päätepisteet?",
   saanto="suurin-pienin"),

 T("maa6-lisa-valivaihe-suurin-pienin", "valivaihe", "6.8 Ääriarvot",
   "Suljetulla välillä verrataan kaikkien ehdokkaiden arvoja. Derivaatta "
   "$f'(x) = 2x - 4$ nollautuu kohdassa $x = 2$, joka osuu välille. "
   "Ehdokkaat ovat siis $x = 0$, $x = 2$ ja $x = 3$, ja niiden arvot ovat "
   "$f(0) = 1$, $f(2) = -3$ ja $f(3) = -2$. Suurin arvo on $1$ "
   "päätepisteessä ja pienin $-3$ sisäpisteessä. Huomaa, että suurin arvo "
   "löytyi päätepisteestä, jossa derivaatta ei ole nolla.",
   [oikea(kaava=r"f(0) = 1, \ f(2) = -3, \ f(3) = -2 \ \Rightarrow\ \max = 1, \ \min = -3"),
    vaara("Päätepisteet on jätetty tutkimatta, jolloin suurin arvo jää löytymättä. Sisäpisteestä löytyi vain minimi.", kaava=r"\min = -3, \ \max \text{ ei löydy}"),
    vaara("Suurin ja pienin ovat vaihtaneet paikkaa. Luku $1$ on suurempi kuin $-3$.", kaava=r"\max = -3, \ \min = 1"),
    vaara("Arvot on laskettu derivaatasta, ei funktiosta. Ääriarvot ovat funktion arvoja, ja derivaattaa tarvitaan vain kohtien etsimiseen.", kaava=r"f'(0) = -4, \ f'(3) = 2")],
   kysymys="Mitkä ovat funktion $f(x) = x^2 - 4x + 1$ suurin ja pienin arvo välillä $[0, 3]$?",
   saanto="suurin-pienin"),

 M("maa6-miten-aariarvot", "6.8 Ääriarvot",
   "Määritä funktion $f(x) = x^3 - 3x + 2$ ääriarvot.",
   "Ääriarvotehtävä etenee aina samassa järjestyksessä. Ensin derivaatta: "
   "$f'(x) = 3x^2 - 3 = 3(x^2-1) = 3(x-1)(x+1)$. Sitten nollakohdat, "
   "$x = -1$ ja $x = 1$. Sen jälkeen merkkikaavio, joka kertoo kumpi on "
   "maksimi ja kumpi minimi: derivaatta on positiivinen välin ulkopuolella "
   "ja negatiivinen sisällä, joten $x = -1$ on maksimi ja $x = 1$ minimi. "
   "Lopuksi arvot sijoittamalla alkuperäiseen funktioon: $f(-1) = 4$ ja "
   "$f(1) = 0$. Merkkikaaviota ei voi ohittaa – ilman sitä ei tiedetä, "
   "kumpi kohta on kumpi.",
   [oikea(teksti="Derivoi, ratkaise nollakohdat, tee merkkikaavio ja laske funktion arvot ääriarvokohdissa."),
    vaara("Ilman merkkikaaviota ei tiedä, onko kohta maksimi, minimi vai pelkkä tasaantuma. Myös $x^3$:n origossa derivaatta nollautuu ilman ääriarvoa.", teksti="Derivoi ja ratkaise nollakohdat, jotka ovat suoraan ääriarvokohdat."),
    vaara("Funktion nollakohdat kertovat missä kuvaaja leikkaa $x$-akselin. Ääriarvot ovat eri asia ja löytyvät derivaatasta.", teksti="Ratkaise funktion nollakohdat ja laske niiden arvot."),
    vaara("Ääriarvokohdat ovat $x$-arvoja, mutta ääriarvot ovat funktion arvoja niissä kohdissa. Sijoitus alkuperäiseen funktioon puuttuu.", teksti="Ratkaise derivaatan nollakohdat ja ilmoita ne ääriarvoina.")],
   saanto="aariarvokohta"),
]

TEHTAVAT += [
 # --- 6.9 Tangentti ja normaali ------------------------------------------
 T("maa6-lisa-saanto-tangentti", "laskusaanto", "6.9 Tangentti ja normaali",
   "Tangentti on suora, joka sivuaa käyrää pisteessä, joten sillä on sama "
   "kulmakerroin kuin käyrällä – eli derivaatan arvo siinä kohdassa. "
   "Suoran yhtälö saadaan yhden pisteen kaavalla: "
   "$y - f(x_0) = f'(x_0)(x - x_0)$. Sivuamispiste on käyrällä, joten sen "
   "$y$-koordinaatti on $f(x_0)$ – tätä ei saa unohtaa, sillä pelkkä "
   "$x_0$ ei riitä pisteeksi.",
   [oikea(kaava=r"y - f(x_0) = f'(x_0)(x - x_0)"),
    vaara("Kulmakerroin ja $y$-koordinaatti ovat vaihtaneet paikkaa. Derivaatta antaa kulmakertoimen, funktio itse antaa pisteen korkeuden.", kaava=r"y - f'(x_0) = f(x_0)(x - x_0)"),
    vaara("Tämä on normaalin yhtälö, jossa kulmakerroin on tangentin kulmakertoimen negatiivinen käänteisluku.", kaava=r"y - f(x_0) = -\frac{1}{f'(x_0)}(x-x_0)"),
    vaara("Merkit ovat väärin päin. Sijoitus $x = x_0$ antaisi tällä $y = -f(x_0)$, vaikka tangentin kuuluu kulkea pisteen $(x_0, f(x_0))$ kautta.", kaava=r"y + f(x_0) = f'(x_0)(x + x_0)")],
   kysymys="Mikä on tangentin yhtälö pisteessä $x_0$?", saanto="tangentti-yhtalo"),

 T("maa6-valivaihe-tangentti", "valivaihe", "6.9 Tangentti ja normaali",
   "Kolme vaihetta. Sivuamispiste: $f(2) = 4$, joten piste on $(2, 4)$. "
   "Kulmakerroin: $f'(x) = 2x$, joten $f'(2) = 4$. Yhtälö yhden pisteen "
   "kaavalla: $y - 4 = 4(x - 2)$ eli $y = 4x - 4$. Tarkistus kannattaa "
   "tehdä sijoittamalla $x = 2$: tangentin on annettava $y = 4$, mikä "
   "täsmää käyrän pisteeseen.",
   [oikea(kaava=r"y - 4 = 4(x-2) \ \Rightarrow\ y = 4x - 4"),
    vaara("Kulmakerroin on derivaatan arvo $f'(2) = 4$, ei funktion arvo. Tässä on käytetty väärää lukua kulmakertoimena – sattumalta ne ovat tässä samat, mutta kaava on väärä.", kaava=r"y - 2 = 4(x - 4)"),
    vaara("Pisteen koordinaatit ovat $(2, 4)$, ei $(2, 2)$. Sivuamispisteen $y$-koordinaatti saadaan sijoittamalla funktioon.", kaava=r"y - 2 = 4(x-2)"),
    vaara("Kulmakerroin on derivaatta kyseisessä kohdassa, ei derivaattafunktio. Tangentti on suora, joten sen kulmakerroin on luku eikä lauseke.", kaava=r"y - 4 = 2x(x-2)")],
   kysymys="Mikä on käyrän $f(x) = x^2$ tangentti pisteessä $x = 2$?",
   saanto="tangentti-yhtalo"),

 T("maa6-ehto-normaali", "maarittelyehto", "6.9 Tangentti ja normaali",
   "Normaali on tangenttia vastaan kohtisuora suora, joten sen "
   "kulmakerroin on tangentin kulmakertoimen negatiivinen käänteisluku: "
   "$-\\frac{1}{f'(x_0)}$. Jakolasku vaatii, ettei $f'(x_0)$ ole nolla. "
   "Tapauksella on selvä geometrinen merkitys: jos derivaatta on nolla, "
   "tangentti on vaakasuora ja normaali siten pystysuora – pystysuoralla "
   "ei ole kulmakerrointa, joten sen yhtälö kirjoitetaan muodossa "
   "$x = x_0$.",
   [oikea(kaava=r"f'(x_0) \neq 0"),
    vaara("Funktion arvo saa olla nolla. Se tarkoittaa vain, että piste on $x$-akselilla, mikä ei estä normaalin muodostamista.", kaava=r"f(x_0) \neq 0"),
    vaara("Derivaatta saa olla negatiivinen. Silloin tangentti laskee ja normaali nousee – molemmat ovat täysin kelvollisia suoria.", kaava=r"f'(x_0) > 0"),
    vaara("Kohta $x_0$ saa olla mikä tahansa määrittelyjoukon piste, myös nolla tai negatiivinen.", kaava=r"x_0 \neq 0")],
   kysymys="Millä ehdolla normaalin kulmakerroin $-\\frac{1}{f'(x_0)}$ on määritelty?",
   saanto="normaali-yhtalo"),

 T("maa6-lisa-valivaihe-normaali", "valivaihe", "6.9 Tangentti ja normaali",
   "Tangentin kulmakerroin on $f'(1) = 3 \\cdot 1^2 = 3$, joten normaalin "
   "kulmakerroin on sen negatiivinen käänteisluku $-\\frac{1}{3}$. Piste "
   "on $(1, 1)$, joten normaalin yhtälö on $y - 1 = -\\frac{1}{3}(x-1)$. "
   "Kohtisuoruuden tarkistaa kertomalla kulmakertoimet: "
   "$3 \\cdot \\left(-\\frac{1}{3}\\right) = -1$.",
   [oikea(kaava=r"y - 1 = -\tfrac{1}{3}(x-1)"),
    vaara("Tämä on tangentin yhtälö, ei normaalin. Normaali on kohtisuorassa tangenttia vastaan, joten kulmakertoimen on oltava negatiivinen käänteisluku.", kaava=r"y - 1 = 3(x-1)"),
    vaara("Pelkkä merkin vaihto ei riitä: $3 \\cdot (-3) = -9$, ei $-1$. Myös käänteisluku tarvitaan.", kaava=r"y - 1 = -3(x-1)"),
    vaara("Käänteisluku ilman merkin vaihtoa antaa kulmakertoimien tuloksi $1$, ei $-1$. Suorat eivät olisi kohtisuorassa.", kaava=r"y - 1 = \tfrac{1}{3}(x-1)")],
   kysymys="Mikä on käyrän $f(x) = x^3$ normaali pisteessä $x = 1$?",
   saanto="normaali-yhtalo"),

 M("maa6-miten-tangentti", "6.9 Tangentti ja normaali",
   "Määritä käyrän $f(x) = \\ln x$ tangentti pisteessä $x = e$.",
   "Tangentti vaatii kaksi tietoa: sivuamispisteen ja kulmakertoimen. "
   "Piste saadaan sijoittamalla funktioon, $f(e) = \\ln e = 1$, joten se on "
   "$(e, 1)$. Kulmakerroin on derivaatan arvo: $f'(x) = \\frac{1}{x}$, "
   "joten $f'(e) = \\frac{1}{e}$. Yhden pisteen kaava viimeistelee: "
   "$y - 1 = \\frac{1}{e}(x - e)$, joka sievenee muotoon "
   "$y = \\frac{x}{e}$. Järjestys on aina sama – piste ensin, "
   "kulmakerroin sitten.",
   [oikea(teksti="Laske $f(e)$ pisteeksi ja $f'(e)$ kulmakertoimeksi, sijoita yhden pisteen kaavaan."),
    vaara("Derivaattafunktio ei ole kulmakerroin, vaan sen arvo kyseisessä kohdassa. Tangentti on suora, joten kulmakertoimen on oltava luku.", teksti="Käytä kulmakertoimena derivaattafunktiota $\\frac{1}{x}$."),
    vaara("Sivuamispisteen $y$-koordinaatti puuttuu. Piste on käyrällä, joten se on $(e, f(e))$ eikä $(e, 0)$.", teksti="Käytä pisteenä $(e, 0)$ ja kulmakertoimena $\\frac{1}{e}$."),
    vaara("Normaali on kohtisuorassa tangenttia vastaan. Kysymys koskee tangenttia, jonka kulmakerroin on derivaatta sellaisenaan.", teksti="Käytä kulmakertoimena $-e$, joka on derivaatan negatiivinen käänteisluku.")],
   saanto="tangentti-yhtalo"),
]

TEHTAVAT += [
 # --- 6.10 Bolzanon lause ------------------------------------------------
 T("maa6-lisa-saanto-bolzano", "laskusaanto", "6.10 Bolzanon lause ja yhtälön ratkaisujen lukumäärä",
   "Bolzanon lause sanoo: jos funktio on jatkuva välillä $[a,b]$ ja "
   "$f(a)$ ja $f(b)$ ovat erimerkkiset, välillä on ainakin yksi nollakohta. "
   "Ajatus on havainnollinen – jatkuva käyrä ei voi siirtyä akselin "
   "alapuolelta yläpuolelle leikkaamatta sitä. Lause antaa olemassaolon "
   "muttei kohtaa: se kertoo että nollakohta on, ei missä se on. "
   "Jatkuvuus on välttämätön, sillä hyppäävä funktio voi vaihtaa merkkiä "
   "ilman nollakohtaa.",
   [oikea(kaava=r"f(a) \cdot f(b) < 0"),
    vaara("Samanmerkkisyys ei takaa nollakohtaa eikä sulje sitä pois. Funktio voi käydä akselin alapuolella ja palata, jolloin nollakohtia on kaksi.", kaava=r"f(a) \cdot f(b) > 0"),
    vaara("Jos tulo on nolla, jompikumpi päätepiste on itse nollakohta. Silloin Bolzanon lausetta ei tarvita – nollakohta on jo tiedossa.", kaava=r"f(a) \cdot f(b) = 0"),
    vaara("Derivaatan merkki kertoo kulkusuunnasta, ei nollakohdan olemassaolosta. Bolzanon lause koskee funktion arvoja.", kaava=r"f'(a) \cdot f'(b) < 0")],
   kysymys="Mikä ehto takaa Bolzanon lauseen nojalla nollakohdan välillä $[a,b]$?",
   saanto="bolzano-maa6"),

 T("maa6-perustelu-bolzano", "perustelu", "6.10 Bolzanon lause ja yhtälön ratkaisujen lukumäärä",
   "Bolzanon lause edellyttää jatkuvuutta, ja syy näkyy vastaesimerkistä. "
   "Funktio $f(x) = \\frac{1}{x}$ saa välillä $[-1, 1]$ arvot $f(-1) = -1$ "
   "ja $f(1) = 1$, jotka ovat erimerkkiset – mutta nollakohtaa ei ole, "
   "koska funktio ei koskaan saa arvoa nolla. Se hyppää miinus "
   "äärettömästä plus äärettömään kohdassa $x = 0$, jossa se ei ole "
   "määritelty. Jatkuvuus on juuri se, mikä pakottaa käyrän kulkemaan "
   "akselin läpi eikä hyppäämään sen yli.",
   [oikea(teksti="Epäjatkuva funktio voi vaihtaa merkkiä hyppäämällä akselin yli ilman nollakohtaa."),
    vaara("Lause ei vaadi derivoituvuutta, vain jatkuvuutta. Jatkuva mutta derivoitumaton funktio, kuten $|x|-1$, käy lauseeseen hyvin.", teksti="Funktion on oltava derivoituva, jotta nollakohta voidaan laskea."),
    vaara("Lause ei kerro nollakohtien määrää vaan vain sen, että ainakin yksi on olemassa. Niitä voi olla useampikin.", teksti="Ilman jatkuvuutta nollakohtia olisi liian monta."),
    vaara("Lause ei ole likimääräinen vaan täsmällinen olemassaolotulos. Se ei kerro nollakohdan paikkaa, mutta sen olemassaolo on varma.", teksti="Jatkuvuus tekee tuloksesta tarkemman.")],
   kysymys="Miksi Bolzanon lause edellyttää funktion jatkuvuutta?",
   saanto="bolzano-maa6"),

 T("maa6-lisa-valivaihe-bolzano", "valivaihe", "6.10 Bolzanon lause ja yhtälön ratkaisujen lukumäärä",
   "Lasketaan päätepisteiden arvot: $f(1) = 1 - 3 + 1 = -1$ ja "
   "$f(2) = 8 - 6 + 1 = 3$. Ne ovat erimerkkiset, ja polynomi on jatkuva "
   "kaikkialla, joten Bolzanon lauseen nojalla välillä $(1,2)$ on ainakin "
   "yksi nollakohta. Lause ei kerro sen tarkkaa arvoa – siihen tarvittaisiin "
   "numeerinen menetelmä tai laskin.",
   [oikea(kaava=r"f(1) = -1 < 0, \ f(2) = 3 > 0 \ \Rightarrow\ \text{nollakohta välillä } (1,2)"),
    vaara("Sijoitus on tehty derivaattaan, ei funktioon. Bolzanon lause koskee funktion arvoja päätepisteissä.", kaava=r"f'(1) = 0, \ f'(2) = 9"),
    vaara("Arvo $f(1)$ on laskettu väärin: $1^3 - 3 \\cdot 1 + 1 = 1 - 3 + 1 = -1$, ei $1$. Merkki on ratkaiseva koko päättelylle.", kaava=r"f(1) = 1 > 0, \ f(2) = 3 > 0 \ \Rightarrow\ \text{ei nollakohtaa}"),
    vaara("Bolzanon lause ei anna nollakohdan arvoa vaan vain sen olemassaolon. Välin keskikohta ei ole ratkaisu.", kaava=r"x = 1{,}5")],
   kysymys="Onko funktiolla $f(x) = x^3 - 3x + 1$ nollakohta välillä $[1, 2]$?",
   saanto="bolzano-maa6"),

 T("maa6-lisa-ehto-ratkaisujen-maara", "maarittelyehto", "6.10 Bolzanon lause ja yhtälön ratkaisujen lukumäärä",
   "Ratkaisujen lukumäärä päätellään kulkukaaviosta. Funktio voi leikata "
   "$x$-akselin korkeintaan kerran jokaisella välillä, jolla se on aidosti "
   "monotoninen – kasvava tai vähenevä. Siksi ääriarvokohdat jakavat "
   "lukusuoran osiin, ja jokaisesta osasta etsitään enintään yksi "
   "nollakohta. Ääriarvojen merkit ratkaisevat, montako leikkausta "
   "todella tulee: jos maksimi on akselin alapuolella, siinä kohtaa ei "
   "leikata lainkaan.",
   [oikea(teksti="Jokaisella monotonisella välillä on korkeintaan yksi nollakohta."),
    vaara("Ääriarvokohtien määrä ei suoraan anna nollakohtien määrää. Funktiolla voi olla kaksi ääriarvoa mutta vain yksi nollakohta, jos molemmat ääriarvot ovat akselin samalla puolella.", teksti="Nollakohtia on aina yhtä monta kuin ääriarvokohtia."),
    vaara("Aste antaa ylärajan, muttei todellista määrää. Kolmannen asteen yhtälöllä voi olla yksi, kaksi tai kolme reaalijuurta.", teksti="Nollakohtia on aina yhtä monta kuin polynomin aste."),
    vaara("Bolzanon lause takaa vähintään yhden nollakohdan tietyllä välillä, muttei kerro kokonaismäärää. Monotonisuus on se, joka rajaa määrän.", teksti="Bolzanon lause kertoo nollakohtien tarkan lukumäärän.")],
   kysymys="Miten yhtälön ratkaisujen lukumäärä päätellään kulkukaaviosta?",
   saanto="ratkaisujen-lukumaara"),

 # --- 6.11 Ääriarvosovellukset -------------------------------------------
 M("maa6-miten-sovellus", "6.11 Ääriarvosovellukset",
   "Suorakulmaisen aitauksen piiri on 40 metriä. Määritä suurin mahdollinen pinta-ala.",
   "Sovellustehtävässä on kaksi vaihetta ennen derivointia. Ensin "
   "muodostetaan lauseke optimoitavalle suureelle: $A = xy$. Siinä on "
   "kaksi muuttujaa, joten tarvitaan sidosehto – piiri antaa "
   "$2x + 2y = 40$ eli $y = 20 - x$. Sijoitus tekee alasta yhden muuttujan "
   "funktion: $A(x) = x(20-x) = 20x - x^2$. Vasta nyt derivoidaan: "
   "$A'(x) = 20 - 2x = 0$ antaa $x = 10$, jolloin $y = 10$ ja ala on $100$. "
   "Neliö on siis optimi. Lopuksi on syytä tarkistaa, että ratkaisu on "
   "mielekäs: sivujen on oltava positiivisia.",
   [oikea(teksti="Muodosta pinta-alan lauseke, käytä sidosehtoa yhden muuttujan eliminointiin ja derivoi."),
    vaara("Kahden muuttujan funktiota ei voi derivoida lukion keinoin. Sidosehto on käytettävä ensin, jotta jäljelle jää yksi muuttuja.", teksti="Derivoi suoraan lauseke $A = xy$ muuttujan $x$ suhteen."),
    vaara("Piiri on annettu vakio, ei optimoitava suure. Tehtävä kysyy suurinta pinta-alaa annetulla piirillä.", teksti="Derivoi piirin lauseke ja etsi sen ääriarvo."),
    vaara("Vastaus sattuu olemaan neliö, mutta sitä ei voi olettaa – se on tehtävän tulos eikä lähtökohta. Perusteluksi tarvitaan derivointi.", teksti="Oleta aitaus neliöksi, koska neliöllä on suurin pinta-ala.")],
   saanto="aariarvosovellus"),

 T("maa6-lisa-saanto-sovellus", "laskusaanto", "6.11 Ääriarvosovellukset",
   "Sovellustehtävässä optimoitava suure on usein kahden muuttujan "
   "lauseke, eikä sellaista voi derivoida lukion keinoin. Sidosehto – "
   "annettu piiri, tilavuus tai materiaalin määrä – antaa yhtälön, josta "
   "toinen muuttuja ratkaistaan ja sijoitetaan. Vasta yhden muuttujan "
   "funktio derivoidaan. Tämä vaihe on tehtävätyypin ydin, ja ilman sitä "
   "tehtävä ei etene lainkaan.",
   [oikea(teksti="Eliminoi toinen muuttuja sidosehdon avulla ennen derivointia."),
    vaara("Kahden muuttujan funktion derivointi vaatii osittaisderivaattoja, joita lukiossa ei käsitellä. Sidosehto on tarkoitettu juuri tämän välttämiseen.", teksti="Derivoi lauseke molempien muuttujien suhteen erikseen."),
    vaara("Sidosehto ei ole optimoitava suure vaan rajoite. Se kertoo mikä pysyy vakiona, ei mitä maksimoidaan.", teksti="Derivoi sidosehto ja etsi sen ääriarvo."),
    vaara("Arvojen kokeileminen ei ole todistus. Derivointi antaa täsmällisen optimin ja perustelun sille, miksi se on optimi.", teksti="Kokeile eri arvoja ja valitse paras.")],
   kysymys="Mikä on ääriarvosovelluksen ratkaisemisen avainvaihe?",
   saanto="aariarvosovellus"),

 T("maa6-lisa-valivaihe-sovellus", "valivaihe", "6.11 Ääriarvosovellukset",
   "Sidosehto $2x + 2y = 40$ ratkaistaan muuttujan $y$ suhteen: "
   "$y = 20 - x$. Sijoitus pinta-alaan antaa $A(x) = x(20-x) = 20x - x^2$, "
   "joka on yhden muuttujan funktio ja siten derivoitavissa. Sijoituksen "
   "jälkeen kannattaa tarkistaa, millä välillä $x$ on mielekäs: molempien "
   "sivujen on oltava positiivisia, joten $0 < x < 20$.",
   [oikea(kaava=r"y = 20 - x \ \Rightarrow\ A(x) = 20x - x^2"),
    vaara("Sidosehto on ratkaistu väärin: $2x + 2y = 40$ jaettuna kahdella antaa $x + y = 20$, joten $y = 20 - x$ eikä $40 - 2x$.", kaava=r"y = 40 - 2x \ \Rightarrow\ A(x) = 40x - 2x^2"),
    vaara("Sijoitusta ei ole tehty, joten lausekkeessa on yhä kaksi muuttujaa eikä sitä voi derivoida.", kaava=r"A = xy"),
    vaara("Piiri ja pinta-ala ovat eri suureita. Tässä on sijoitettu piirin lauseke pinta-alan paikalle.", kaava=r"A(x) = 2x + 2(20-x) = 40")],
   kysymys="Aitauksen piiri on $40$ ja sivut $x$ ja $y$. Miten pinta-ala saadaan yhden muuttujan funktioksi?",
   saanto="aariarvosovellus"),

 T("maa6-lisa-ehto-sovellus-jarkevyys", "maarittelyehto", "6.11 Ääriarvosovellukset",
   "Sovellustehtävässä muuttujalla on usein luonnollinen rajoitus, joka ei "
   "näy itse funktiossa. Pituus ei voi olla negatiivinen, ja aitausesimerkissä "
   "sidosehto rajaa lisäksi ylhäältä: jos $x \\geq 20$, niin $y \\leq 0$ "
   "eikä aitausta ole. Mielekäs väli on siis $0 < x < 20$. Jos derivaatan "
   "nollakohta osuisi tämän ulkopuolelle, se olisi hylättävä – ja silloin "
   "optimi löytyisi välin reunalta.",
   [oikea(kaava=r"0 < x < 20"),
    vaara("Yläraja puuttuu. Jos $x \\geq 20$, toinen sivu olisi nolla tai negatiivinen, eikä suorakulmiota muodostu.", kaava=r"x > 0"),
    vaara("Nolla ei kelpaa sivun pituudeksi, koska silloin pinta-ala olisi nolla eikä kyseessä olisi aitaus. Myös yläraja puuttuu.", kaava=r"x \geq 0"),
    vaara("Funktio $20x - x^2$ on kyllä määritelty kaikilla reaaliluvuilla, mutta negatiivinen sivu ei vastaa mitään aitausta. Tehtävän konteksti rajaa enemmän kuin matematiikka.", kaava=r"x \in \mathbb{R}")],
   kysymys="Millä välillä muuttuja $x$ on mielekäs, kun aitauksen piiri on $40$?",
   saanto="aariarvosovellus"),
]

TEHTAVAT += [
 # --- 6.12 Integraalifunktio ---------------------------------------------
 T("maa6-lisa-saanto-integraalifunktio", "laskusaanto", "6.12 Integraalifunktio",
   "Integraalifunktio $F$ on funktio, jonka derivaatta on alkuperäinen "
   "funktio: $F'(x) = f(x)$. Integrointi on siis derivoinnin "
   "käänteisoperaatio. Tästä seuraa suoraan tapa tarkistaa integrointi – "
   "derivoi vastaus ja katso, saatko lähtöfunktion takaisin. Tarkistus on "
   "nopea ja kannattaa tehdä aina, koska integroinnissa virheet ovat "
   "tavallisia.",
   [oikea(kaava=r"F'(x) = f(x)"),
    vaara("Suunta on päinvastainen. Integraalifunktion derivaatta on alkuperäinen funktio, ei toisin päin – muuten $F$ olisi $f$:n derivaatta.", kaava=r"f'(x) = F(x)"),
    vaara("Integraalifunktio ei ole alkuperäisen funktion ja muuttujan tulo. Se on kokonaan oma funktionsa.", kaava=r"F(x) = x f(x)"),
    vaara("Integraalifunktio ei ole sama funktio. Poikkeuksena on $e^x$, mutta se on erikoistapaus eikä määritelmä.", kaava=r"F(x) = f(x)")],
   kysymys="Mikä on integraalifunktion määritelmä?",
   saanto="integraalifunktio"),

 T("maa6-int-perustelu-vakio", "perustelu", "6.12 Integraalifunktio",
   "Vakion derivaatta on nolla, joten funktiot $x^2$, $x^2 + 5$ ja "
   "$x^2 - 100$ derivoituvat kaikki samaksi lausekkeeksi $2x$. "
   "Integroitaessa ei siis voi tietää, mikä vakio alkuperäisessä "
   "funktiossa oli – tieto hävisi derivoinnissa. Siksi vastaukseen "
   "kirjoitetaan $+C$, joka edustaa niitä kaikkia. Kyse ei ole "
   "epätarkkuudesta vaan siitä, että integraalifunktioita on äärettömän "
   "monta ja ne eroavat toisistaan vain vakiolla.",
   [oikea(teksti="Vakion derivaatta on nolla, joten alkuperäisen vakion arvoa ei voi päätellä."),
    vaara("Vakio ei ole likiarvo eikä arvio. Se on täsmällinen merkintä siitä, että ratkaisuja on äärettömän monta.", teksti="Integrointi on likimääräistä, ja $C$ kuvaa virhettä."),
    vaara("Vakio ei liity integroimisrajoihin. Määrätyssä integraalissa $C$ itse asiassa supistuu pois, koska se esiintyy molemmissa sijoituksissa.", teksti="Vakio tulee integroimisrajoista."),
    vaara("Vakio ei ole sopimus vaan matemaattinen välttämättömyys. Ilman sitä vastaus olisi epätäydellinen.", teksti="Vakio on pelkkä merkintätapa ilman sisältöä.")],
   kysymys="Miksi integroitaessa lisätään integroimisvakio $C$?",
   saanto="integroimisvakio"),

 T("maa6-lisa-valivaihe-integraalifunktio", "valivaihe", "6.12 Integraalifunktio",
   "Integrointi on derivoinnin käänteisoperaatio, joten potenssisääntö "
   "kääntyy: eksponenttia kasvatetaan yhdellä ja jaetaan uudella "
   "eksponentilla. Funktiolle $f(x) = 6x^2$ saadaan "
   "$F(x) = 6 \\cdot \\frac{x^3}{3} + C = 2x^3 + C$. Tarkistus "
   "derivoimalla: $(2x^3 + C)' = 6x^2$, mikä täsmää.",
   [oikea(kaava=r"F(x) = 2x^3 + C"),
    vaara("Tämä on derivaatta, ei integraalifunktio. Integroinnissa eksponentti kasvaa, derivoinnissa pienenee.", kaava=r"F(x) = 12x + C"),
    vaara("Jako uudella eksponentilla puuttuu. Tarkistus paljastaa virheen: $(6x^3)' = 18x^2$, ei $6x^2$.", kaava=r"F(x) = 6x^3 + C"),
    vaara("Integroimisvakio puuttuu. Ilman sitä vastaus on vain yksi integraalifunktio monen joukosta.", kaava=r"F(x) = 2x^3")],
   kysymys="Mikä on funktion $f(x) = 6x^2$ integraalifunktio?",
   saanto="integraalifunktio"),

 T("maa6-int-kuvaaja-integraalifunktio", "kuvaaja", "6.12 Integraalifunktio",
   "Integraalifunktion kuvaajan tunnistaa siitä, että sen kulmakerroin "
   "jokaisessa kohdassa on alkuperäisen funktion arvo. Kun $f(x) = 2x$, "
   "integraalifunktio on $x^2$: paraabelin jyrkkyys kasvaa lineaarisesti, "
   "mikä vastaa suoraa $2x$. Tarkistuksen voi tehdä nollakohdasta – "
   "alkuperäinen funktio on nolla origossa, joten integraalifunktiolla on "
   "siinä vaakasuora tangentti eli ääriarvo.",
   [oikea(lauseke="x^2"),
    vaara("Tämä on alkuperäinen funktio, ei sen integraalifunktio. Integrointi nostaa asteen yhdellä.", lauseke="2*x"),
    vaara("Kerroin on väärin. Tarkistus derivoimalla: $(2x^2)' = 4x$, ei $2x$.", lauseke="2*x^2"),
    vaara("Vakiofunktion derivaatta on nolla, ei $2x$. Integraalifunktion on oltava sellainen, joka derivoituu takaisin alkuperäiseksi.", lauseke="2")],
   kysymys="Mikä kuvaaja on funktion $f(x) = 2x$ integraalifunktio, kun $C = 0$?",
   kaava=r"f(x) = 2x", ikkuna={"x0": -3, "x1": 3, "y0": -2, "y1": 9},
   saanto="integraalifunktio"),

 T("maa6-lisa-ehto-integroimisvakio", "maarittelyehto", "6.12 Integraalifunktio",
   "Integroimisvakio määräytyy, jos tiedetään funktion arvo jossakin "
   "kohdassa. Esimerkiksi jos $F(0) = 3$ ja $F(x) = x^2 + C$, niin "
   "$0 + C = 3$ ja $C = 3$. Tällaista tietoa kutsutaan alkuehdoksi, ja se "
   "poimii äärettömän monesta integraalifunktiosta yhden. Ilman alkuehtoa "
   "vakio jää avoimeksi, ja vastaus kirjoitetaan muodossa $+C$.",
   [oikea(teksti="Kun tiedetään integraalifunktion arvo jossakin kohdassa."),
    vaara("Integroimisrajat eivät määrää vakiota vaan poistavat sen: määrätyssä integraalissa $C$ supistuu pois vähennyslaskussa.", teksti="Kun integraalille annetaan rajat."),
    vaara("Alkuperäisen funktion nollakohta ei kerro integraalifunktion arvosta. Se kertoo vain, missä integraalifunktiolla on vaakasuora tangentti.", teksti="Kun alkuperäisen funktion nollakohta tunnetaan."),
    vaara("Vakio määräytyy annetusta tiedosta, ei oletuksesta. Nolla on vain yksi mahdollinen arvo muiden joukossa.", teksti="Vakio on aina nolla, ellei toisin mainita.")],
   kysymys="Milloin integroimisvakion arvo voidaan määrittää?",
   saanto="integroimisvakio"),

 # --- 6.13 Integroimiskaavat ---------------------------------------------
 T("maa6-int-saanto-potenssi", "laskusaanto", "6.13 Integroimiskaavat",
   "Integroinnin potenssisääntö on derivoinnin käänteisoperaatio: "
   "$\\int x^n \\, dx = \\frac{x^{n+1}}{n+1} + C$. Eksponentti kasvaa "
   "yhdellä ja jaetaan uudella eksponentilla – juuri päinvastoin kuin "
   "derivoitaessa. Jakaminen on se vaihe, joka unohtuu helpoiten, ja sen "
   "huomaa tarkistamalla: $\\left(\\frac{x^3}{3}\\right)' = x^2$, kun taas "
   "$(x^3)' = 3x^2$.",
   [oikea(kaava=r"\int x^n \, dx = \frac{x^{n+1}}{n+1} + C"),
    vaara("Jako uudella eksponentilla puuttuu. Tarkistus derivoimalla paljastaa virheen heti: $(x^{n+1})' = (n+1)x^n$, ei $x^n$.", kaava=r"\int x^n \, dx = x^{n+1} + C"),
    vaara("Tämä on derivointisääntö. Integroinnissa eksponentti kasvaa, ei pienene.", kaava=r"\int x^n \, dx = nx^{n-1} + C"),
    vaara("Jakajana on uusi eksponentti $n+1$, ei vanha $n$. Ero näkyy tarkistuksessa.", kaava=r"\int x^n \, dx = \frac{x^{n+1}}{n} + C")],
   kysymys="Mikä on potenssifunktion integroimissääntö?",
   saanto="int-potenssi"),

 T("maa6-int-ehto-potenssisaanto", "maarittelyehto", "6.13 Integroimiskaavat",
   "Potenssisäännössä jaetaan luvulla $n+1$, joten se ei saa olla nolla – "
   "eli $n \\neq -1$. Tapaus $n = -1$ tarkoittaa funktiota "
   "$\\frac{1}{x}$, jonka integraali ei ole potenssi vaan logaritmi: "
   "$\\int \\frac{1}{x} \\, dx = \\ln|x| + C$. Tämä on integroimiskaavojen "
   "tunnetuin poikkeus, ja itseisarvo on siinä olennainen, jotta kaava "
   "kattaa myös negatiiviset $x$:n arvot.",
   [oikea(kaava=r"n \neq -1"),
    vaara("Nolla kelpaa: $\\int x^0 \\, dx = \\int 1 \\, dx = x + C$, mikä on täysin kunnossa.", kaava=r"n \neq 0"),
    vaara("Negatiiviset eksponentit kelpaavat lukuun ottamatta arvoa $-1$. Esimerkiksi $\\int x^{-2} dx = -x^{-1} + C$ toimii hyvin.", kaava=r"n > 0"),
    vaara("Eksponentin ei tarvitse olla kokonaisluku. Murtopotenssit integroituvat samalla säännöllä, esimerkiksi $\\int \\sqrt{x} \\, dx$.", kaava=r"n \in \mathbb{Z}")],
   kysymys="Millä ehdolla potenssisääntö $\\int x^n dx = \\frac{x^{n+1}}{n+1} + C$ pätee?",
   saanto="int-potenssi"),

 T("maa6-int-saanto-sin", "laskusaanto", "6.13 Integroimiskaavat",
   "Sinin integraali on $-\\cos x + C$. Miinusmerkki tulee siitä, että "
   "kosinin derivaatta on $-\\sin x$: jotta derivointi palauttaisi "
   "sinin, integraalifunktiossa on oltava miinus. Tarkistus: "
   "$(-\\cos x)' = -(-\\sin x) = \\sin x$. Merkit menevät "
   "trigonometrisissa integraaleissa helposti sekaisin, ja tarkistus "
   "derivoimalla on tässä erityisen hyödyllinen.",
   [oikea(kaava=r"\int \sin x \, dx = -\cos x + C"),
    vaara("Miinusmerkki puuttuu. Tarkistus paljastaa virheen: $(\\cos x)' = -\\sin x$, ei $\\sin x$.", kaava=r"\int \sin x \, dx = \cos x + C"),
    vaara("Tämä on kosinin integraali. Funktiot ovat vaihtaneet paikkaa.", kaava=r"\int \sin x \, dx = \sin x + C"),
    vaara("Sinin integraali on kosini, ei miinus sini. Tämä sekoittaa integroinnin ja derivoinnin.", kaava=r"\int \sin x \, dx = -\sin x + C")],
   kysymys="Mikä on sinin integraali?", saanto="int-sin"),

 T("maa6-lisa-valivaihe-integroi-polynomi", "valivaihe", "6.13 Integroimiskaavat",
   "Polynomi integroidaan termeittäin. Termi $4x^3$ antaa "
   "$4 \\cdot \\frac{x^4}{4} = x^4$, termi $-6x$ antaa "
   "$-6 \\cdot \\frac{x^2}{2} = -3x^2$ ja vakio $2$ antaa $2x$. Yhteensä "
   "$F(x) = x^4 - 3x^2 + 2x + C$. Vakion integraali on olennainen: "
   "$\\int 2 \\, dx = 2x$, koska $2$ on oikeastaan $2x^0$ ja sääntö "
   "nostaa eksponentin ykköseksi.",
   [oikea(kaava=r"F(x) = x^4 - 3x^2 + 2x + C"),
    vaara("Vakiotermin integraali on $2x$, ei $2$. Jokainen termi integroituu, myös vakio.", kaava=r"F(x) = x^4 - 3x^2 + 2 + C"),
    vaara("Jako uudella eksponentilla on jäänyt tekemättä. Tarkistus derivoimalla antaisi $16x^3 - 18x^2 + 2$, ei alkuperäistä.", kaava=r"F(x) = 4x^4 - 6x^2 + 2x + C"),
    vaara("Tämä on derivaatta, ei integraalifunktio. Suunta on väärä.", kaava=r"F(x) = 12x^2 - 6 + C")],
   kysymys="Integroi $f(x) = 4x^3 - 6x + 2$.", saanto="int-summa"),

 T("maa6-int-saanto-yhdistetty", "laskusaanto", "6.13 Integroimiskaavat",
   "Yhdistetyn funktion integroinnissa sisäfunktion on oltava "
   "ensimmäisen asteen, eli muotoa $ax+b$. Silloin sisäderivaatta on "
   "vakio $a$, ja se korjataan jakamalla: $\\int (ax+b)^n dx = "
   "\\frac{(ax+b)^{n+1}}{a(n+1)} + C$. Jakaja $a$ on se, mikä unohtuu "
   "useimmin. Jos sisäfunktio olisi korkeampaa astetta, sen derivaatta "
   "riippuisi $x$:stä eikä tätä kaavaa voisi käyttää – silloin "
   "tarvittaisiin sijoitusmenetelmä, jota lukiossa ei käsitellä.",
   [oikea(kaava=r"\int (ax+b)^n dx = \frac{(ax+b)^{n+1}}{a(n+1)} + C"),
    vaara("Sisäderivaatan korjaus $a$ puuttuu nimittäjästä. Tarkistus derivoimalla tuottaisi ylimääräisen kertoimen $a$.", kaava=r"\int (ax+b)^n dx = \frac{(ax+b)^{n+1}}{n+1} + C"),
    vaara("Nimittäjässä on $a(n+1)$, ei $a+n+1$. Kyseessä on kahden korjauksen tulo, ei summa.", kaava=r"\int (ax+b)^n dx = \frac{(ax+b)^{n+1}}{a+n+1} + C"),
    vaara("Sisäfunktion derivaatta jaetaan pois, ei kerrota. Derivoitaessa se tulisi kertoimeksi, joten integroitaessa se kumotaan jakamalla.", kaava=r"\int (ax+b)^n dx = \frac{a(ax+b)^{n+1}}{n+1} + C")],
   kysymys="Miten yhdistetty potenssi $(ax+b)^n$ integroidaan?",
   saanto="int-yhdistetty-potenssi"),

 T("maa6-lisa-valivaihe-int-kaanteisluku", "valivaihe", "6.13 Integroimiskaavat",
   "Funktio $\\frac{1}{x}$ on potenssisäännön poikkeus, koska eksponentti "
   "on $-1$ ja jakaja olisi nolla. Sen integraali on logaritmi: "
   "$\\int \\frac{1}{x} dx = \\ln|x| + C$. Itseisarvo on tarpeen, koska "
   "$\\frac{1}{x}$ on määritelty myös negatiivisilla $x$:n arvoilla mutta "
   "logaritmi ei – itseisarvo laajentaa kaavan kattamaan molemmat "
   "puolet. Tarkistus positiivisella puolella: $(\\ln x)' = \\frac{1}{x}$.",
   [oikea(kaava=r"\int \frac{1}{x} \, dx = \ln|x| + C"),
    vaara("Potenssisääntö ei päde eksponentilla $-1$, koska jakaja $n+1$ olisi nolla. Tämä on juuri säännön poikkeus.", kaava=r"\int \frac{1}{x} \, dx = \frac{x^0}{0} + C"),
    vaara("Itseisarvo puuttuu. Ilman sitä kaava ei kata negatiivisia $x$:n arvoja, vaikka alkuperäinen funktio on niillä määritelty.", kaava=r"\int \frac{1}{x} \, dx = \ln x + C"),
    vaara("Tämä on derivaatta, ei integraali. Funktion $\\frac{1}{x}$ derivaatta on $-\\frac{1}{x^2}$.", kaava=r"\int \frac{1}{x} \, dx = -\frac{1}{x^2} + C")],
   kysymys="Mikä on funktion $\\frac{1}{x}$ integraali?", saanto="int-kaanteisluku"),
]

TEHTAVAT += [
 # --- 6.14 Määrätty integraali -------------------------------------------
 T("maa6-lisa-saanto-peruslause", "laskusaanto", "6.14 Määrätty integraali",
   "Analyysin peruslause yhdistää integroinnin ja derivoinnin: "
   "$\\int_a^b f(x)\\,dx = F(b) - F(a)$, missä $F$ on mikä tahansa "
   "integraalifunktio. Vähennys tehdään ylärajasta alarajaan, ei toisin "
   "päin – järjestyksen vaihtaminen kääntäisi tuloksen merkin. "
   "Integroimisvakio supistuu pois, koska se esiintyy molemmissa "
   "sijoituksissa: $(F(b)+C) - (F(a)+C) = F(b)-F(a)$. Siksi määrätyssä "
   "integraalissa $C$:tä ei tarvitse kirjoittaa.",
   [oikea(kaava=r"\int_a^b f(x)\,dx = F(b) - F(a)"),
    vaara("Vähennys on väärin päin, jolloin tulos saa väärän merkin. Yläraja sijoitetaan ensin.", kaava=r"\int_a^b f(x)\,dx = F(a) - F(b)"),
    vaara("Sijoitukset lasketaan yhteen vain virheellisesti. Määrätty integraali on nimenomaan erotus, mikä tekee siitä pinta-alan.", kaava=r"\int_a^b f(x)\,dx = F(b) + F(a)"),
    vaara("Sijoitus tehdään integraalifunktioon $F$, ei alkuperäiseen funktioon $f$. Tämä on peruslauseen koko sisältö.", kaava=r"\int_a^b f(x)\,dx = f(b) - f(a)")],
   kysymys="Mikä on analyysin peruslause?", saanto="analyysin-peruslause"),

 T("maa6-int-valivaihe-maaratty", "valivaihe", "6.14 Määrätty integraali",
   "Ensin integraalifunktio: $\\int x^2 dx = \\frac{x^3}{3}$. Sitten "
   "sijoitus rajoihin: $\\frac{3^3}{3} - \\frac{1^3}{3} = 9 - \\frac{1}{3} "
   "= \\frac{26}{3}$. Integroimisvakiota ei tarvita, koska se supistuisi "
   "pois vähennyslaskussa. Tuloksen järkevyyden voi arvioida: funktio saa "
   "välillä arvoja $1$ ja $9$ väliltä, ja välin pituus on $2$, joten "
   "pinta-alan kuuluu olla suunnilleen tuolla haarukalla.",
   [oikea(kaava=r"\Big/_1^3 \frac{x^3}{3} = 9 - \frac{1}{3} = \frac{26}{3}"),
    vaara("Sijoitus on tehty väärin päin, jolloin tulos on negatiivinen. Positiivisen funktion integraalin kuuluu olla positiivinen.", kaava=r"\frac{1}{3} - 9 = -\frac{26}{3}"),
    vaara("Sijoitus on tehty alkuperäiseen funktioon eikä integraalifunktioon. Peruslauseen mukaan sijoitetaan $F$:ään.", kaava=r"3^2 - 1^2 = 8"),
    vaara("Jako kolmella puuttuu integraalifunktiosta. Tarkistus derivoimalla: $(x^3)' = 3x^2$, ei $x^2$.", kaava=r"3^3 - 1^3 = 26")],
   kysymys="Laske $\\int_1^3 x^2 \\, dx$.", saanto="maaratty-integraali"),

 T("maa6-int-perustelu-pariton", "perustelu", "6.14 Määrätty integraali",
   "Pariton funktio toteuttaa $f(-x) = -f(x)$, eli sen kuvaaja on "
   "symmetrinen origon suhteen. Symmetrisellä välillä $[-a, a]$ akselin "
   "yläpuolinen ja alapuolinen pinta-ala ovat yhtä suuret mutta "
   "vastamerkkiset, joten ne kumoavat toisensa ja integraali on nolla. "
   "Tämä on hyödyllinen oikotie kokeessa: jos tunnistaa funktion "
   "parittomaksi ja rajat symmetrisiksi, vastaus on nolla ilman "
   "laskemista. Huomaa ettei pinta-ala ole nolla – vain integraali.",
   [oikea(teksti="Pariton funktio on symmetrinen origon suhteen, joten akselin eri puolilla olevat alat kumoavat toisensa."),
    vaara("Funktio ei ole nolla, vaan sen integraali on. Esimerkiksi $x^3$ saa välillä $[-1,1]$ nollasta poikkeavia arvoja.", teksti="Pariton funktio saa arvon nolla symmetrisellä välillä."),
    vaara("Tämä koskee parillisia funktioita, joiden integraali on kaksi kertaa puolikas. Pariton funktio käyttäytyy päinvastoin.", teksti="Integraali on kaksi kertaa puolikkaan välin integraali."),
    vaara("Pinta-ala ei ole nolla vaan positiivinen. Integraali on nolla, koska merkit kumoavat toisensa – pinta-ala laskettaisiin itseisarvolla.", teksti="Pinta-ala on nolla, koska funktio ei rajaa alaa.")],
   kysymys="Miksi parittoman funktion integraali välillä $[-a, a]$ on nolla?",
   saanto="int-pariton"),

 T("maa6-lisa-ehto-rajojen-vaihto", "maarittelyehto", "6.14 Määrätty integraali",
   "Integroimisrajojen vaihtaminen kääntää integraalin merkin: "
   "$\\int_a^b f(x)dx = -\\int_b^a f(x)dx$. Tämä seuraa suoraan "
   "peruslauseesta, sillä $F(b)-F(a) = -(F(a)-F(b))$. Sama päättely "
   "selittää, miksi $\\int_a^a f(x)dx = 0$ – sijoitukset ovat identtiset "
   "ja kumoavat toisensa. Kumpikaan ei riipu funktiosta mitenkään.",
   [oikea(kaava=r"\int_a^b f(x)\,dx = -\int_b^a f(x)\,dx"),
    vaara("Integraali ei säily samana. Merkki kääntyy, koska vähennyslaskun järjestys vaihtuu.", kaava=r"\int_a^b f(x)\,dx = \int_b^a f(x)\,dx"),
    vaara("Rajojen vaihto ei nollaa integraalia. Nolla tulee vain jos rajat ovat samat.", kaava=r"\int_a^b f(x)\,dx = 0"),
    vaara("Rajojen vaihto ei kaksinkertaista integraalia. Kahden integraalin summa olisi nolla, ei kaksinkertainen.", kaava=r"\int_a^b f(x)\,dx = 2\int_b^a f(x)\,dx")],
   kysymys="Mitä tapahtuu, kun integroimisrajat vaihdetaan keskenään?",
   saanto="int-rajojen-vaihto"),

 T("maa6-lisa-valivaihe-parillinen", "valivaihe", "6.14 Määrätty integraali",
   "Parillinen funktio toteuttaa $f(-x) = f(x)$ ja on symmetrinen "
   "$y$-akselin suhteen. Symmetrisellä välillä puoliskot ovat "
   "samansuuruiset ja samanmerkkiset, joten integraali on kaksi kertaa "
   "puolikas: $\\int_{-a}^{a} f(x)dx = 2\\int_0^a f(x)dx$. Tämä "
   "yksinkertaistaa laskua, ja ero parittomaan on olennainen: parillisella "
   "alat summautuvat, parittomalla ne kumoavat toisensa.",
   [oikea(kaava=r"\int_{-2}^{2} x^2 dx = 2\int_0^2 x^2 dx = 2 \cdot \frac{8}{3} = \frac{16}{3}"),
    vaara("Tämä pätee parittomille funktioille, joilla alat kumoavat toisensa. Funktio $x^2$ on parillinen ja saa vain positiivisia arvoja, joten integraali ei voi olla nolla.", kaava=r"\int_{-2}^{2} x^2 dx = 0"),
    vaara("Kerroin kaksi puuttuu. Puolikas väli antaa vain puolet pinta-alasta.", kaava=r"\int_{-2}^{2} x^2 dx = \frac{8}{3}"),
    vaara("Rajat on sijoitettu väärin: $\\frac{(-2)^3}{3} = -\\frac{8}{3}$, joten erotus on $\\frac{8}{3}-\\left(-\\frac{8}{3}\\right) = \\frac{16}{3}$. Tässä on laskettu väärin merkein.", kaava=r"\int_{-2}^{2} x^2 dx = \frac{8}{3} - \frac{8}{3} = 0")],
   kysymys="Laske $\\int_{-2}^{2} x^2 \\, dx$ symmetriaa hyödyntäen.",
   saanto="int-parillinen"),

 # --- 6.15 Pinta-ala ------------------------------------------------------
 T("maa6-lisa-saanto-pinta-ala", "laskusaanto", "6.15 Pinta-ala",
   "Kun funktio on akselin yläpuolella välillä $[a,b]$, pinta-ala on "
   "suoraan integraali $\\int_a^b f(x)\\,dx$. Jos funktio on akselin "
   "alapuolella, integraali on negatiivinen – pinta-ala saadaan silloin "
   "vastaluvusta tai itseisarvosta. Tämä on pinta-alatehtävien tärkein "
   "erottelu: integraali on etumerkillinen suure, pinta-ala ei. Siksi "
   "nollakohdat on aina selvitettävä ensin.",
   [oikea(kaava=r"A = \int_a^b f(x)\,dx, \quad f(x) \geq 0"),
    vaara("Ehto puuttuu. Jos funktio käy akselin alapuolella, integraali vähentää alaa sen sijaan että lisäisi, eikä tulos ole pinta-ala.", kaava=r"A = \int_a^b f(x)\,dx \text{ aina}"),
    vaara("Derivaatta kertoo kulmakertoimesta, ei pinta-alasta. Pinta-ala saadaan integroimalla.", kaava=r"A = f'(b) - f'(a)"),
    vaara("Tämä on keskimääräinen arvo kerrottuna välin pituudella vain erikoistapauksessa. Pinta-ala vaatii integroinnin.", kaava=r"A = \frac{f(a)+f(b)}{2} \cdot (b-a)")],
   kysymys="Miten pinta-ala lasketaan, kun funktio on akselin yläpuolella?",
   saanto="pinta-ala-ylapuoli"),

 T("maa6-int-valivaihe-pinta-ala", "valivaihe", "6.15 Pinta-ala",
   "Pinta-ala kahden käyrän välissä on ylemmän ja alemman erotuksen "
   "integraali: $A = \\int_a^b (ylempi - alempi)\\,dx$. Järjestys on "
   "olennainen – väärin päin tulos olisi negatiivinen. Rajat ovat "
   "käyrien leikkauspisteet, jotka ratkaistaan asettamalla funktiot yhtä "
   "suuriksi. Kumpi käyrä on ylempänä selviää sijoittamalla jokin välin "
   "piste molempiin.",
   [oikea(kaava=r"A = \int_a^b \left(f(x) - g(x)\right) dx, \quad f \geq g"),
    vaara("Erotus on väärin päin, jolloin tulos on negatiivinen. Pinta-ala ei voi olla negatiivinen.", kaava=r"A = \int_a^b \left(g(x) - f(x)\right) dx"),
    vaara("Summa laskisi yhteen molempien käyrien alat akseliin nähden, ei niiden väliin jäävää aluetta.", kaava=r"A = \int_a^b \left(f(x) + g(x)\right) dx"),
    vaara("Integraalien erotus on sama asia kuin erotuksen integraali, mutta tässä itseisarvo on väärässä paikassa – se ei korjaa tilannetta, jossa käyrät vaihtavat järjestystä välin sisällä.", kaava=r"A = \left| \int_a^b f(x) dx \right| - \left| \int_a^b g(x) dx \right|")],
   kysymys="Miten lasketaan kahden käyrän väliin jäävä pinta-ala?",
   saanto="pinta-ala-kahden-valissa"),

 T("maa6-int-saanto-y-akseli", "laskusaanto", "6.15 Pinta-ala",
   "Kun ala rajataan $y$-akselin suuntaan, osat vaihtavat rooleja: "
   "funktio ratkaistaan muodossa $x = g(y)$ ja integroidaan $y$:n "
   "suhteen, $A = \\int_c^d g(y)\\,dy$. Rajat ovat tällöin $y$-arvoja, "
   "eivät $x$-arvoja. Tämä on sama idea käännettynä 90 astetta, ja "
   "tunnusmerkki tehtävänannossa on, että alue rajataan $y$-akselista "
   "eikä $x$-akselista.",
   [oikea(kaava=r"A = \int_c^d g(y)\,dy"),
    vaara("Tämä on tavallinen $x$-akselin suuntainen integrointi. Jos alue rajataan $y$-akselista, muuttujan on vaihduttava.", kaava=r"A = \int_a^b f(x)\,dx"),
    vaara("Integroimismuuttuja ja funktio eivät täsmää: jos integroidaan $y$:n suhteen, funktion on oltava $y$:n funktio.", kaava=r"A = \int_c^d f(x)\,dy"),
    vaara("Rajat ovat $y$-arvoja, kun integroidaan $y$:n suhteen. $x$-rajat kuuluvat $x$:n suhteen integroimiseen.", kaava=r"A = \int_a^b g(y)\,dy")],
   kysymys="Miten lasketaan $y$-akselin suuntaan rajattu pinta-ala?",
   saanto="pinta-ala-y-akseli"),

 M("maa6-int-miten-merkinvaihto", "6.15 Pinta-ala",
   "Laske funktion $f(x) = x^2 - 4$ ja $x$-akselin väliin jäävä pinta-ala välillä $[0, 3]$.",
   "Funktio vaihtaa merkkiä välillä, joten suora integrointi antaisi "
   "väärän tuloksen – negatiivinen osa vähentäisi positiivista. Ensin "
   "nollakohdat: $x^2 - 4 = 0$ antaa $x = 2$ välille osuvana. Välillä "
   "$[0,2]$ funktio on akselin alapuolella ja välillä $[2,3]$ yläpuolella. "
   "Pinta-ala lasketaan osissa ja alapuolinen osa itseisarvona: "
   "$A = \\left|\\int_0^2 f\\right| + \\int_2^3 f$. Nollakohtien "
   "etsiminen on tämän tehtävätyypin ratkaiseva vaihe.",
   [oikea(teksti="Etsi nollakohdat, jaa väli osiin ja laske akselin alapuoliset osat itseisarvona."),
    vaara("Suora integrointi antaa integraalin arvon, ei pinta-alaa. Negatiivinen osa vähentäisi positiivista, jolloin tulos olisi liian pieni.", teksti="Integroi suoraan välillä $[0,3]$ ja ilmoita tulos pinta-alana."),
    vaara("Koko integraalin itseisarvo ei riitä. Jos osat kumoavat toisensa ennen itseisarvon ottoa, tieto on jo menetetty.", teksti="Integroi välillä $[0,3]$ ja ota tuloksesta itseisarvo."),
    vaara("Funktion itseisarvon integrointi on periaatteessa oikein, mutta käytännössä se vaatii saman jaon osiin – nollakohdat on joka tapauksessa etsittävä.", teksti="Integroi funktio $|x^2-4|$ suoraan ilman nollakohtien etsimistä.")],
   saanto="pinta-ala-itseisarvo"),

 M("maa6-int-miten-pinta-ala", "6.15 Pinta-ala",
   "Laske käyrien $y = x^2$ ja $y = x + 2$ väliin jäävä pinta-ala.",
   "Rajoja ei ole annettu, joten ne ovat käyrien leikkauspisteet. "
   "Yhtälöstä $x^2 = x + 2$ saadaan $x^2 - x - 2 = 0$ eli $(x-2)(x+1) = 0$, "
   "joten rajat ovat $-1$ ja $2$. Seuraavaksi selvitetään kumpi on "
   "ylempänä: sijoitus $x = 0$ antaa suoralle $2$ ja paraabelille $0$, "
   "joten suora on ylempänä. Ala on siis "
   "$\\int_{-1}^{2} \\left((x+2) - x^2\\right) dx$. Kaksi vaihetta ennen "
   "integrointia – rajat ja järjestys – ovat tässä se, mikä ratkaisee.",
   [oikea(teksti="Ratkaise leikkauspisteet rajoiksi, selvitä kumpi käyrä on ylempänä ja integroi erotus."),
    vaara("Järjestys on väärä: paraabeli on alempana tällä välillä, joten tämä antaisi negatiivisen tuloksen.", teksti="Integroi erotus $x^2 - (x+2)$ leikkauspisteiden välillä."),
    vaara("Rajoja ei ole annettu tehtävässä, joten ne on ratkaistava. Mielivaltaiset rajat antaisivat eri alueen.", teksti="Integroi erotus välillä $[0, 2]$."),
    vaara("Erillisten integraalien erotus ei anna käyrien väliin jäävää alaa, ellei kumpikin käyrä ole akselin yläpuolella koko välillä. Paraabeli ja suora leikkaavat negatiivisella puolella.", teksti="Laske kummankin käyrän ja $x$-akselin väliset alat ja vähennä ne toisistaan.")],
   saanto="pinta-ala-kahden-valissa"),

 # --- 6.16 Tilavuus -------------------------------------------------------
 T("maa6-lisa-saanto-tilavuus", "laskusaanto", "6.16 Tilavuus",
   "Kun käyrä pyörähtää $x$-akselin ympäri, syntyvä kappale koostuu "
   "ympyränmuotoisista kiekoista, joiden säde on $f(x)$ ja paksuus $dx$. "
   "Yhden kiekon tilavuus on $\\pi f(x)^2 dx$, ja integrointi laskee ne "
   "yhteen: $V = \\pi \\int_a^b f(x)^2 dx$. Neliö on tässä olennainen – "
   "se tulee ympyrän pinta-alan kaavasta $\\pi r^2$, eikä sitä saa "
   "unohtaa.",
   [oikea(kaava=r"V = \pi \int_a^b f(x)^2 \, dx"),
    vaara("Neliö puuttuu. Se tulee ympyrän pinta-alasta $\\pi r^2$, jossa säde on $f(x)$.", kaava=r"V = \pi \int_a^b f(x) \, dx"),
    vaara("Kerroin $\\pi$ puuttuu. Poikkileikkaus on ympyrä, jonka alassa $\\pi$ on mukana.", kaava=r"V = \int_a^b f(x)^2 \, dx"),
    vaara("Integraalin neliö ei ole sama kuin neliön integraali. Neliöinti tehdään ennen integrointia, kiekko kerrallaan.", kaava=r"V = \pi \left( \int_a^b f(x) \, dx \right)^2")],
   kysymys="Miten lasketaan $x$-akselin ympäri pyörähtäneen kappaleen tilavuus?",
   saanto="pyorahdyskappale"),

 T("maa6-lisa-valivaihe-tilavuus", "valivaihe", "6.16 Tilavuus",
   "Sijoitetaan kaavaan: $V = \\pi \\int_0^1 (x^2)^2 dx = "
   "\\pi \\int_0^1 x^4 dx$. Neliöinti tehdään ensin, ja potenssien "
   "kertolaskussa eksponentit lasketaan yhteen: $(x^2)^2 = x^4$. "
   "Integrointi antaa $\\pi \\Big/_0^1 \\frac{x^5}{5} = \\frac{\\pi}{5}$. "
   "Tavallisin virhe on unohtaa neliöinti tai tehdä se väärin – "
   "$(x^2)^2$ on $x^4$, ei $x^3$.",
   [oikea(kaava=r"V = \pi \int_0^1 x^4 dx = \frac{\pi}{5}"),
    vaara("Neliöinti puuttuu, jolloin integroidaan pelkkä funktio. Tulos olisi $\\frac{\\pi}{3}$, mikä on liian suuri.", kaava=r"V = \pi \int_0^1 x^2 dx = \frac{\pi}{3}"),
    vaara("Potenssien kertolaskussa eksponentit lasketaan yhteen, ei kerrota muuttujaa: $(x^2)^2 = x^{2+2} = x^4$, ei $x^3$.", kaava=r"V = \pi \int_0^1 x^3 dx = \frac{\pi}{4}"),
    vaara("Kerroin $\\pi$ puuttuu lopputuloksesta. Se kulkee integraalin ulkopuolella koko ajan mukana.", kaava=r"V = \frac{1}{5}")],
   kysymys="Käyrä $y = x^2$ pyörähtää $x$-akselin ympäri välillä $[0,1]$. Mikä on tilavuus?",
   saanto="pyorahdyskappale"),

 T("maa6-lisa-perustelu-tilavuus", "perustelu", "6.16 Tilavuus",
   "Pyörähdyskappale ajatellaan ohuiksi kiekoiksi, jotka ovat kohtisuorassa "
   "pyörähdysakselia vastaan. Jokainen kiekko on ympyrä, jonka säde on "
   "funktion arvo $f(x)$ kyseisessä kohdassa – pyörähdys vie käyrän "
   "pisteen ympyrän kehälle, ja etäisyys akselista on juuri $f(x)$. "
   "Ympyrän ala on $\\pi r^2$, joten kiekon tilavuus on "
   "$\\pi f(x)^2 \\, dx$. Integrointi on näiden kiekkojen summaaminen "
   "rajalla, kun paksuus menee nollaan.",
   [oikea(teksti="Poikkileikkaus on ympyrä, jonka säde on $f(x)$, ja ympyrän ala on $\\pi r^2$."),
    vaara("Neliö ei tule integroinnista vaan ympyrän pinta-alasta. Integrointi summaa kiekot, muttei itse tuota neliötä.", teksti="Neliö syntyy integroinnissa potenssisäännön nojalla."),
    vaara("Funktion neliöiminen ei liity symmetriaan. Neliö tulee siitä, että poikkileikkaus on kaksiulotteinen ympyrä.", teksti="Neliö tulee kappaleen symmetriasta akselin suhteen."),
    vaara("Kyse ei ole kahdesta puolikkaasta. Pyörähdys tuottaa täyden ympyrän jokaisessa kohdassa, ja sen ala sisältää neliön.", teksti="Neliö tulee siitä, että kappale muodostuu kahdesta puolikkaasta.")],
   kysymys="Miksi pyörähdystilavuuden kaavassa funktio korotetaan neliöön?",
   saanto="pyorahdyskappale"),

 M("maa6-int-miten-tilavuus", "6.16 Tilavuus",
   "Käyrä $y = \\sqrt{x}$ pyörähtää $x$-akselin ympäri välillä $[0, 4]$. Määritä syntyvän kappaleen tilavuus.",
   "Kaava on $V = \\pi \\int_a^b f(x)^2 dx$. Neliöinti sieventää tässä "
   "mukavasti: $\\left(\\sqrt{x}\\right)^2 = x$, joten integroitavaksi jää "
   "pelkkä $x$. Tulos on $\\pi \\int_0^4 x \\, dx = \\pi \\Big/_0^4 "
   "\\frac{x^2}{2} = 8\\pi$. Juurifunktion neliöinti on yleinen "
   "tehtävätyyppi juuri siksi, että se yksinkertaistaa laskun – mutta "
   "neliöinti on silti tehtävä, ei ohitettava.",
   [oikea(teksti="Sijoita kaavaan $V = \\pi \\int_0^4 \\left(\\sqrt{x}\\right)^2 dx$ ja sievennä neliö ensin."),
    vaara("Neliöinti puuttuu. Ilman sitä integroitaisiin $\\sqrt{x}$, mikä antaisi aivan eri tuloksen.", teksti="Integroi $\\pi \\int_0^4 \\sqrt{x} \\, dx$."),
    vaara("Pinta-ala ja tilavuus ovat eri suureita. Pyörähdyskappaleen tilavuus vaatii neliöinnin ja kertoimen $\\pi$.", teksti="Laske käyrän ja akselin väliin jäävä pinta-ala."),
    vaara("Neliöinti tehdään funktiolle ennen integrointia, ei integraalin tulokselle. Integraalin neliö on eri luku kuin neliön integraali.", teksti="Integroi ensin ja korota tulos neliöön.")],
   saanto="pyorahdyskappale"),

 M("maa6-int-miten-rengas", "6.16 Tilavuus",
   "Alue käyrien $y = x$ ja $y = x^2$ välissä pyörähtää $x$-akselin ympäri. Määritä tilavuus.",
   "Kun pyörähtävä alue ei ulotu akseliin asti, syntyy renkaanmuotoinen "
   "poikkileikkaus. Sen ala on ulkoympyrän ala miinus sisäympyrän ala, "
   "joten tilavuus on $V = \\pi \\int_a^b \\left(ulompi^2 - sisempi^2"
   "\\right) dx$. Rajat ovat leikkauspisteet $0$ ja $1$, ja välillä "
   "$x \\geq x^2$, joten suora on ulompana. Olennaista on, että neliöt "
   "vähennetään toisistaan – ei funktiot ennen neliöintiä, sillä "
   "$(f-g)^2 \\neq f^2 - g^2$.",
   [oikea(teksti="Integroi neliöiden erotus $\\pi \\int_0^1 \\left(x^2 - (x^2)^2\\right) dx$."),
    vaara("Erotus on neliöitävä väärässä järjestyksessä: $(f-g)^2$ ei ole sama kuin $f^2-g^2$. Renkaan ala on ympyröiden alojen erotus, ei säteiden erotuksen ala.", teksti="Integroi $\\pi \\int_0^1 (x - x^2)^2 dx$."),
    vaara("Tämä antaisi vain ulomman kappaleen tilavuuden. Sisempi osa on ontto eikä kuulu mukaan.", teksti="Integroi $\\pi \\int_0^1 x^2 dx$."),
    vaara("Pinta-ala ja tilavuus ovat eri suureita. Tämä laskisi alueen pinta-alan ennen pyörähdystä.", teksti="Laske pinta-ala $\\int_0^1 (x - x^2) dx$ ja kerro se $2\\pi$:llä.")],
   saanto="pyorahdys-erotus"),
]
