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
 T("maa6-saanto-osamaara", "laskusaanto", "6.4 Derivointisäännöt",
   "Osamäärän derivaatassa osoittajassa on miinus ja nimittäjässä nimittäjän neliö.",
   [oikea(kaava=r"\frac{f'(x)g(x) - f(x)g'(x)}{(g(x))^2}"),
    vaara("Termien järjestys on väärinpäin, jolloin merkki kääntyy.", kaava=r"\frac{f(x)g'(x) - f'(x)g(x)}{(g(x))^2}"),
    vaara("Osamäärää ei derivoida derivoimalla osoittaja ja nimittäjä erikseen.", kaava=r"\frac{f'(x)}{g'(x)}"),
    vaara("Tämä on tulon derivaatta, ei osamäärän.", kaava=r"f'(x)g(x) + f(x)g'(x)")],
   kysymys="Mikä on osamäärän derivaatta?", kaava=r"\mathrm{D} \frac{f(x)}{g(x)}", saanto="d-osamaara"),

 T("maa6-saanto-ketju", "laskusaanto", "6.5 Yhdistetty funktio ja sen derivaatta",
   "Yhdistetyn funktion derivaatassa kerrotaan sisäfunktion derivaatalla.",
   [oikea(kaava=r"3(2x+1)^2 \cdot 2 = 6(2x+1)^2"),
    vaara("Sisäfunktion derivaatta jäi pois – tämä on yleisin ketjusäännön virhe.", kaava=r"3(2x+1)^2"),
    vaara("Sulkeet on derivoitu sisältä mutta ulkofunktio unohtui.", kaava=r"2"),
    vaara("Potenssia ei pudoteta kertoimeksi näin.", kaava=r"(2x+1)^3 \cdot 2")],
   kysymys="Mikä on derivaatta?", kaava=r"\mathrm{D} (2x+1)^3", saanto="d-yhdistetty"),

 T("maa6-saanto-cos", "laskusaanto", "6.6 Alkeisfunktioiden derivaatat",
   "Kosinin derivaatta on miinus sini.",
   [oikea(kaava=r"-\sin x"),
    vaara("Miinusmerkki kuuluu kosinin derivaattaan, ei sinin.", kaava=r"\sin x"),
    vaara("Tämä on sinin derivaatta.", kaava=r"\cos x"),
    vaara("Tangentin derivaatta on eri asia.", kaava=r"\frac{1}{\cos^2 x}")],
   kysymys="Mikä on derivaatta?", kaava=r"\mathrm{D} \cos x", saanto="d-cos"),

 T("maa6-valivaihe-tangentti", "valivaihe", "6.9 Tangentti ja normaali",
   "Tangentin kulmakerroin on derivaatan arvo kyseisessä kohdassa.",
   [oikea(kaava=r"y - 4 = 4(x - 2)"),
    vaara("Kulmakertoimeksi on otettu funktion arvo eikä derivaatan arvo.", kaava=r"y - 4 = 2(x - 2)"),
    vaara("Piste ja kulmakerroin ovat vaihtaneet paikkaa.", kaava=r"y - 2 = 4(x - 4)"),
    vaara("Tämä on normaalin yhtälö, ei tangentin.", kaava=r"y - 4 = -\frac{1}{4}(x - 2)")],
   kysymys="Käyrälle $f(x) = x^2$ piirretään tangentti kohtaan $x_0 = 2$. Mikä on sen yhtälö?",
   saanto="tangentti-yhtalo"),

 T("maa6-valivaihe-aariarvo", "valivaihe", "6.8 Ääriarvot",
   "Ääriarvokohdat haetaan derivaatan nollakohdista.",
   [oikea(kaava=r"f'(x) = 3x^2 - 12 = 0"),
    vaara("Ääriarvoa ei etsitä funktion nollakohdista vaan derivaatan.", kaava=r"f(x) = 0"),
    vaara("Derivaatta on laskettu väärin: vakiotermin derivaatta on nolla.", kaava=r"f'(x) = 3x^2 - 12x = 0"),
    vaara("Toinen derivaatta kertoo ääriarvon lajin, ei sen paikkaa.", kaava=r"f''(x) = 0")],
   kysymys="Mikä on seuraava välivaihe, kun etsitään funktion $f(x) = x^3 - 12x + 5$ ääriarvokohdat?",
   saanto="aariarvokohta"),

 T("maa6-perustelu-aariarvo", "perustelu", "6.8 Ääriarvot",
   "Derivaatan nollakohta on vasta ehdokas; laji ratkeaa merkin vaihtumisesta.",
   [oikea(teksti="Derivaatan merkki ei vaihdu kyseisessä kohdassa."),
    vaara("Derivaatta on nolla – juuri siksi kohta on ehdokas.", teksti="Derivaatta ei ole nolla."),
    vaara("Funktio on jatkuva ja derivoituva kaikkialla.", teksti="Funktio ei ole derivoituva siinä kohdassa."),
    vaara("Nollakohta on olemassa, mutta se ei yksin riitä.", teksti="Derivaatalla ei ole nollakohtaa.")],
   kysymys="Funktiolla $f(x) = x^3$ on $f'(0) = 0$, mutta kohdassa $x = 0$ ei ole ääriarvoa. Miksi?",
   saanto="merkkikaavio"),

 T("maa6-ehto-normaali", "maarittelyehto", "6.9 Tangentti ja normaali",
   "Normaalin kulmakertoimessa jaetaan derivaatalla.",
   [oikea(kaava=r"f'(x_0) \neq 0"),
    vaara("Funktion arvo saa olla nolla – se vain siirtää pistettä.", kaava=r"f(x_0) \neq 0"),
    vaara("Kohta saa olla origossa.", kaava=r"x_0 \neq 0"),
    vaara("Derivaatan merkillä ei ole väliä, vain sillä ettei se ole nolla.", kaava=r"f'(x_0) > 0")],
   kysymys="Milloin normaalin yhtälö $y - f(x_0) = -\\frac{1}{f'(x_0)}(x-x_0)$ on käytettävissä?",
   saanto="normaali-yhtalo"),

 T("maa6-kuvaaja-derivaatta", "kuvaaja", "6.7 Funktion kulku",
   "Funktion $f(x) = x^2$ derivaatta on $2x$, joka on origon kautta kulkeva suora.",
   [oikea(lauseke="2*x"),
    vaara("Tämä on alkuperäinen funktio, ei sen derivaatta.", lauseke="x^2"),
    vaara("Potenssia ei pudoteta kertoimeksi näin.", lauseke="x"),
    vaara("Derivaatta ei ole vakio, koska kulmakerroin muuttuu kohdasta toiseen.", lauseke="2")],
   kysymys="Mikä kuvaaja on funktion $f(x) = x^2$ derivaatta?",
   ikkuna={"x0": -4, "x1": 4, "y0": -5, "y1": 8}, saanto="d-potenssifunktio"),
]

TEHTAVAT += [
 K2("maa6-kuvaaja-aariarvot", "6.8 Ääriarvot",
    "Mikä kuvaaja vastaa yhtälöä?", r"y = x^3 - 3x", "x^3-3*x",
    [h("peilaaX"), h("pysty", 3), h("vaaka", 2)],
    "Derivaatan $3x^2-3$ nollakohdat ovat $x = \\pm 1$: maksimi vasemmalla, minimi oikealla.",
    ikkuna={"x0": -3, "x1": 3, "y0": -5, "y1": 5}, saanto="merkkikaavio"),
]

TEHTAVAT += [
 M("maa6-miten-aariarvot", "6.8 Ääriarvot",
   "Määritä funktion $f(x) = x^3 - 3x$ suurin ja pienin arvo välillä $[0, 3]$.",
   "Suljetulla välillä ehdokkaita ovat derivaatan nollakohdat **ja** välin päätepisteet.",
   [oikea(teksti="Derivoi, etsi derivaatan nollakohdat väliltä ja vertaa funktion arvoja niissä sekä välin päätepisteissä."),
    vaara("Päätepisteet unohtuvat – suljetulla välillä ääriarvo voi olla juuri reunalla.", teksti="Derivoi, etsi nollakohdat ja laske funktion arvot niissä."),
    vaara("Pelkät päätepisteet eivät riitä, koska välissä voi olla ääriarvo.", teksti="Sijoita välin päätepisteet ja valitse suurempi ja pienempi."),
    vaara("Toinen derivaatta kertoo ääriarvon lajin, muttei vertaa arvoja keskenään.", teksti="Laske toinen derivaatta ja päättele siitä suurin arvo.")],
   saanto="suurin-pienin"),
 M("maa6-miten-tangentti", "6.9 Tangentti ja normaali",
   "Määritä käyrän $y = x^2$ tangentin yhtälö siinä pisteessä, jossa $x = 2$.",
   "Tangentin kulmakerroin on derivaatan arvo kyseisessä kohdassa.",
   [oikea(teksti="Laske derivaatan arvo kohdassa $x = 2$, laske pisteen $y$-koordinaatti ja sijoita yhden pisteen kaavaan."),
    vaara("Funktion arvo ei ole kulmakerroin – ne ovat eri asia.", teksti="Käytä kulmakertoimena funktion arvoa kohdassa $x = 2$."),
    vaara("Normaali on kohtisuorassa tangenttia vastaan, eli eri suora.", teksti="Käytä kulmakertoimena derivaatan käänteisluvun vastalukua."),
    vaara("Kahden pisteen kautta kulkeva suora olisi sekantti, ei tangentti.", teksti="Valitse käyrältä kaksi pistettä ja laske niiden kautta kulkeva suora.")],
   saanto="tangentti-yhtalo"),
 M("maa6-miten-ketju", "6.5 Yhdistetty funktio ja sen derivaatta",
   "Derivoi funktio $f(x) = \\sin(3x^2)$.",
   "Sisällä on oma funktionsa, joten tarvitaan ketjusääntöä.",
   [oikea(teksti="Derivoi ulkofunktio sisäfunktion paikalla ja kerro sisäfunktion derivaatalla."),
    vaara("Sisäfunktion derivaatta jää pois – tämä on ketjusäännön yleisin virhe.", teksti="Derivoi sini ja jätä sisus ennalleen."),
    vaara("Tulon derivaatta koskee kahden funktion tuloa, eikä tässä ole tuloa.", teksti="Käytä tulon derivointisääntöä."),
    vaara("Osamäärän sääntö ei sovi, koska lausekkeessa ei ole osamäärää.", teksti="Käytä osamäärän derivointisääntöä.")],
   saanto="d-yhdistetty"),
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
   "Jatkuvuus vaatii kolme asiaa: funktion arvon, raja-arvon ja sen että ne "
   "ovat sama luku. Tässä funktion arvoa ei ole, koska nimittäjä on nolla.",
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
   "Erotusosamäärässä vakiotermit kumoavat toisensa, minkä jälkeen osoittajasta "
   "voi ottaa $h$:n yhteiseksi tekijäksi ja supistaa.",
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

 T("maa6-perustelu-bolzano", "perustelu",
   "6.10 Bolzanon lause ja yhtälön ratkaisujen lukumäärä",
   "Bolzanon lause edellyttää jatkuvuutta koko välillä. Funktio "
   "$\\frac{1}{x}$ ei ole määritelty kohdassa $x = 0$, joten lausetta ei saa "
   "käyttää välillä $[-1, 1]$.",
   [oikea(teksti="Funktio ei ole jatkuva koko välillä."),
    vaara("Arvot ovat erimerkkiset, ja juuri siksi lausetta haluttaisiin "
          "käyttää.", teksti="Välin päissä olevat arvot ovat samanmerkkiset."),
    vaara("Väli on suljettu, kuten lause vaatii.",
          teksti="Väli ei ole suljettu."),
    vaara("Lause ei edellytä derivoituvuutta, pelkkä jatkuvuus riittää.",
          teksti="Funktio ei ole derivoituva koko välillä.")],
   kysymys="Funktiolle $f(x) = \\frac{1}{x}$ pätee $f(-1) = -1$ ja $f(1) = 1$, "
           "mutta sillä ei ole nollakohtaa välillä $[-1, 1]$. Miksi Bolzanon "
           "lause ei ole ristiriidassa tämän kanssa?",
   saanto="bolzano-maa6"),

 M("maa6-miten-sovellus", "6.11 Ääriarvosovellukset",
   "Suorakulmaisen laatikon pohja on neliö ja sen tilavuus on 32. Millaisilla "
   "mitoilla pinta-ala on pienin?",
   "Sovellustehtävässä optimoitava suure on ensin saatava yhden muuttujan "
   "funktioksi. Sidosehto – tässä tilavuus – on se, millä toinen muuttuja "
   "poistetaan.",
   [oikea(teksti="Merkitse pohjan sivu ja korkeus, kirjoita pinta-ala niiden "
                 "avulla, poista korkeus tilavuusehdolla ja derivoi."),
    vaara("Pinta-alaa ei voi derivoida ennen kuin siinä on vain yksi muuttuja.",
          teksti="Derivoi pinta-alan lauseke suoraan kahden muuttujan "
                 "suhteen."),
    vaara("Tilavuus on annettu vakio, joten sitä ei optimoida.",
          teksti="Etsi tilavuuden suurin arvo derivaatan nollakohdasta."),
    vaara("Neliöpohja on annettu lähtötieto, ei päätelmä – ja kuution "
          "muotoisuus pitäisi perustella.",
          teksti="Päättele suoraan, että pienin pinta-ala saadaan kuutiolla.")],
   saanto="aariarvosovellus"),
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
 T("maa6-int-saanto-potenssi", "laskusaanto", "6.13 Integroimiskaavat",
   "Potenssisäännössä eksponentti kasvaa yhdellä ja jaetaan uudella eksponentilla.",
   [oikea(kaava=r"\frac{1}{n+1} x^{n+1} + C"),
    vaara("Tämä on derivointisääntö, ei integrointi.", kaava=r"n x^{n-1} + C"),
    vaara("Eksponentti kasvaa oikein, mutta jakajaa ei ole.", kaava=r"x^{n+1} + C"),
    vaara("Jakaja on uusi eksponentti $n+1$, ei vanha.", kaava=r"\frac{1}{n} x^{n+1} + C")],
   kysymys="Mikä on integraali?", kaava=r"\int x^n \,\mathrm{d}x", saanto="int-potenssi"),

 T("maa6-int-saanto-sin", "laskusaanto", "6.13 Integroimiskaavat",
   "Sinin integraali on miinus kosini.",
   [oikea(kaava=r"-\cos x + C"),
    vaara("Miinusmerkki kuuluu sinin integraaliin, ei kosinin.", kaava=r"\cos x + C"),
    vaara("Tämä on kosinin integraali.", kaava=r"\sin x + C"),
    vaara("Tämä on kosinin derivaatta, ei sinin integraali.", kaava=r"-\sin x + C")],
   kysymys="Mikä on integraali?", kaava=r"\int \sin x \,\mathrm{d}x", saanto="int-sin"),

 T("maa6-int-ehto-potenssisaanto", "maarittelyehto", "6.13 Integroimiskaavat",
   "Potenssisäännössä jaetaan luvulla $n+1$, joka ei saa olla nolla.",
   [oikea(kaava=r"n \neq -1"),
    vaara("Nolla kelpaa hyvin: $\\int x^0 \\,\\mathrm{d}x = x + C$.", kaava=r"n \neq 0"),
    vaara("Negatiiviset eksponentit kelpaavat, paitsi $-1$.", kaava=r"n > 0"),
    vaara("Kokonaisluvun vaatimus ei liity tähän ehtoon.", kaava=r"n \in \mathbb{Z}")],
   kysymys="Millä ehdolla potenssisääntö pätee?",
   kaava=r"\int x^n \,\mathrm{d}x = \frac{1}{n+1} x^{n+1} + C", saanto="int-potenssi"),

 T("maa6-int-valivaihe-pinta-ala", "valivaihe", "6.15 Pinta-ala",
   "Kun funktio vaihtaa merkkiä, väli on jaettava nollakohdissa.",
   [oikea(kaava=r"A = \left| \int_{-1}^{0} f \,\mathrm{d}x \right| + \int_{0}^{2} f \,\mathrm{d}x"),
    vaara("Suoraan integroimalla alojen erotus kumoaa osan pinta-alasta.", kaava=r"A = \int_{-1}^{2} f(x) \,\mathrm{d}x"),
    vaara("Rajojen vaihtaminen ei poista merkkiongelmaa.", kaava=r"A = \int_{2}^{-1} f(x) \,\mathrm{d}x"),
    vaara("Neliöinti muuttaisi laskettavaa suuretta.", kaava=r"A = \int_{-1}^{2} (f(x))^2 \,\mathrm{d}x")],
   kysymys="Funktio $f$ on negatiivinen välillä $[-1,0]$ ja positiivinen välillä $[0,2]$. Miten pinta-ala lasketaan?",
   saanto="pinta-ala-itseisarvo"),

 T("maa6-int-valivaihe-maaratty", "valivaihe", "6.14 Määrätty integraali",
   "Määrätty integraali on integraalifunktion arvojen erotus ylärajalla ja alarajalla.",
   [oikea(kaava=r"F(2) - F(0), \text{ kun } F(x) = \frac{x^3}{3}"),
    vaara("Rajat on sijoitettu väärinpäin, jolloin merkki kääntyy.", kaava=r"F(0) - F(2)"),
    vaara("Integroimisvakio ei kuulu määrättyyn integraaliin – se kumoutuu erotuksessa.", kaava=r"F(2) - F(0) + C"),
    vaara("Derivointi on päinvastainen toimitus kuin tässä tarvitaan.", kaava=r"\mathrm{D} x^2 = 2x")],
   kysymys="Mikä on seuraava välivaihe?", kaava=r"\int_0^2 x^2 \,\mathrm{d}x",
   saanto="maaratty-integraali"),

 T("maa6-int-perustelu-vakio", "perustelu", "6.12 Integraalifunktio",
   "Vakion derivaatta on nolla, joten vakio ei näy derivoitaessa.",
   [oikea(teksti="Vakion derivaatta on nolla, joten integraalifunktioita on äärettömän monta."),
    vaara("Integrointi on hyvin määritelty – vakio kertoo vain, että funktioita on monta.", teksti="Integrointi ei ole yksikäsitteinen toimitus."),
    vaara("Raja-arvo ei liity integroimisvakioon.", teksti="Raja-arvo ei ole olemassa."),
    vaara("Määrätyssä integraalissa vakio kumoutuu eikä sitä kirjoiteta.", teksti="Määrätyssä integraalissakin tarvitaan vakio.")],
   kysymys="Miksi määräämättömään integraaliin kuuluu $+C$?", saanto="integroimisvakio"),

 T("maa6-int-perustelu-pariton", "perustelu", "6.14 Määrätty integraali",
   "Parittomalla funktiolla akselin ylä- ja alapuoliset alat ovat yhtä suuret ja kumoavat toisensa.",
   [oikea(teksti="Funktio on pariton: $f(-x) = -f(x)$."),
    vaara("Parillisella funktiolla integraali olisi kaksinkertainen, ei nolla.", teksti="Funktio on parillinen."),
    vaara("Jaksollisuus ei takaa, että integraali symmetrisellä välillä on nolla.", teksti="Funktio on jaksollinen."),
    vaara("Jatkuvuus ei yksin kerro integraalin arvoa.", teksti="Funktio on jatkuva.")],
   kysymys="Millä perustellaan, että $\\int_{-a}^{a} x^3 \\,\\mathrm{d}x = 0$?", saanto="int-pariton"),

 T("maa6-int-kuvaaja-integraalifunktio", "kuvaaja", "6.12 Integraalifunktio",
   "Vakiofunktion $f(x) = 2$ integraalifunktio on suora, jonka kulmakerroin on 2.",
   [oikea(lauseke="2*x"),
    vaara("Tämä on alkuperäinen vakiofunktio.", lauseke="2"),
    vaara("Vakion integraali on ensimmäisen asteen funktio, ei toisen.", lauseke="x^2"),
    vaara("Kulmakerroin on 2, ei 1.", lauseke="x")],
   kysymys="Mikä kuvaaja on funktion $f(x) = 2$ integraalifunktio, kun $C = 0$?",
   ikkuna={"x0": -4, "x1": 4, "y0": -5, "y1": 8}, saanto="int-vakio"),
]

TEHTAVAT_INTEGRAALI += [
 M("maa6-int-miten-pinta-ala", "6.15 Pinta-ala",
   "Laske käyrien $y = x^2$ ja $y = x$ rajaaman alueen pinta-ala.",
   "Kahden käyrän väliin jäävä ala on ylemmän ja alemman erotuksen integraali leikkauskohtien välillä.",
   [oikea(teksti="Ratkaise leikkauskohdat, päättele kumpi käyrä on ylempänä ja integroi erotus niiden välillä."),
    vaara("Ilman leikkauskohtia integroimisrajat jäävät arvaukseksi.", teksti="Integroi molemmat funktiot välillä $[0, 1]$ ja laske tulokset yhteen."),
    vaara("Summa ei anna väliin jäävää alaa vaan jotain muuta.", teksti="Integroi funktioiden summa leikkauskohtien välillä."),
    vaara("Erotuksen järjestys ratkaisee merkin: alempi miinus ylempi antaa negatiivisen alan.", teksti="Integroi erotus $x^2 - x$ ja ilmoita tulos sellaisenaan.")],
   saanto="pinta-ala-kahden-valissa"),
 M("maa6-int-miten-tilavuus", "6.16 Tilavuus",
   "Käyrä $y = \\sqrt{x}$ pyörähtää $x$-akselin ympäri välillä $[0, 4]$. Määritä syntyvän kappaleen tilavuus.",
   "Pyörähdyskappaleen poikkileikkaus on ympyrä, jonka säde on funktion arvo.",
   [oikea(teksti="Sijoita pyörähdystilavuuden kaavaan $V = \\pi \\int (f(x))^2 \\,\\mathrm{d}x$ ja integroi."),
    vaara("Ilman neliöintiä ja $\\pi$-kerrointa tulos on pinta-ala, ei tilavuus.", teksti="Integroi funktio välillä ja kerro tulos korkeudella."),
    vaara("Kaaren pituuden kaava vastaa eri kysymykseen.", teksti="Käytä kaaren pituuden kaavaa."),
    vaara("Lieriön kaava olettaisi säteen vakioksi, mutta se muuttuu.", teksti="Laske lieriön tilavuus säteellä $\\sqrt{4}$.")],
   saanto="pyorahdyskappale"),
]

TEHTAVAT_INTEGRAALI += [
 T("maa6-int-saanto-yhdistetty", "laskusaanto", "6.13 Integroimiskaavat",
   "Tunnusmerkki on se, että sulkeiden edessä on juuri sulkeiden derivaatta.",
   [oikea(kaava=r"\frac{(x^2+1)^4}{4} + C"),
    vaara("Kerroin $2x$ ei jää vastaukseen – se kuluu ketjusäännön käänteisessä.",
          kaava=r"\frac{2x(x^2+1)^4}{4} + C"),
    vaara("Sulkeita ei integroida jättämällä sisus ennalleen.",
          kaava=r"2x \cdot \frac{(x^2+1)^4}{4} + C"),
    vaara("Tämä on derivaatta, ei integraalifunktio.",
          kaava=r"6x(x^2+1)^2 + C")],
   kysymys="Mikä on $\\int 2x(x^2+1)^3 \\,\\mathrm{d}x$?",
   saanto="int-yhdistetty-potenssi"),

 M("maa6-int-miten-merkinvaihto", "6.15 Pinta-ala",
   "Laske käyrän $f(x) = x^3 - x$ ja $x$-akselin väliin jäävä pinta-ala "
   "välillä $[-1, 1]$.",
   "Funktio on pariton, joten integraali on nolla – mutta pinta-alaa on. "
   "Käyrä ylittää akselin kesken välin.",
   [oikea(teksti="Etsi nollakohdat, jaa väli niissä osiin ja laske osien "
                 "alat erikseen itseisarvoina."),
    vaara("Integraali välillä on nolla, koska osat kumoavat toisensa – se ei "
          "ole pinta-ala.",
          teksti="Integroi suoraan välin yli ja ilmoita tulos."),
    vaara("Parittoman funktion sääntö koskee integraalia, ei pinta-alaa.",
          teksti="Totea funktio parittomaksi ja vastaa nolla."),
    vaara("Kaksinkertaistaminen pätee parilliselle funktiolle, ei "
          "parittomalle.",
          teksti="Laske ala välillä $[0,1]$ ja kerro kahdella ilman "
                 "itseisarvoa.")],
   saanto="pinta-ala-itseisarvo"),

 T("maa6-int-saanto-y-akseli", "laskusaanto", "6.15 Pinta-ala",
   "Kun alue rajautuu pystyakseliin, käyrä kirjoitetaan muotoon $x = g(y)$ ja "
   "integroidaan $y$:n suhteen.",
   [oikea(kaava=r"A = \int_c^d g(y) \,\mathrm{d}y"),
    vaara("Tämä laskisi alan vaaka-akselin suhteen, eli väärän alueen.",
          kaava=r"A = \int_a^b f(x) \,\mathrm{d}x"),
    vaara("Muuttuja ja integroimisdifferentiaali eivät voi olla eri.",
          kaava=r"A = \int_c^d g(y) \,\mathrm{d}x"),
    vaara("Kahden käyrän erotus koskee eri tilannetta.",
          kaava=r"A = \int_c^d (g(y) - h(y)) \,\mathrm{d}y")],
   kysymys="Miten lasketaan käyrän ja $y$-akselin väliin jäävä ala?",
   saanto="pinta-ala-y-akseli"),

 M("maa6-int-miten-rengas", "6.16 Tilavuus",
   "Käyrien $f(x) = \\sqrt{x} + 1$ ja $g(x) = \\sqrt{x}$ rajaama alue "
   "pyörähtää $x$-akselin ympäri välillä $[0, 3]$. Määritä tilavuus.",
   "Poikkileikkaus on rengas, joten erotus otetaan säteiden neliöistä – ei "
   "säteistä ennen neliöintiä.",
   [oikea(teksti="Laske $\\pi \\int ((f(x))^2 - (g(x))^2) "
                 "\\,\\mathrm{d}x$ eli ulomman ja sisemmän "
                 "pyörähdyskappaleen erotus."),
    vaara("Erotus on otettava neliöistä: $(f-g)^2$ ei ole $f^2 - g^2$.",
          teksti="Laske $\\pi \\int (f(x) - g(x))^2 \\,\\mathrm{d}x$."),
    vaara("Tämä antaisi pinta-alan, ei tilavuutta.",
          teksti="Laske $\\int (f(x) - g(x)) \\,\\mathrm{d}x$."),
    vaara("Pelkkä ulompi kappale sisältää myös sisemmän, joka ei kuulu "
          "alueeseen.",
          teksti="Laske $\\pi \\int (f(x))^2 \\,\\mathrm{d}x$.")],
   saanto="pyorahdys-erotus"),
]

LUKU["alaluvut"] += LUKU_INTEGRAALI["alaluvut"]
TEHTAVAT += TEHTAVAT_INTEGRAALI
