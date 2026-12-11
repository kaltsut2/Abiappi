# -*- coding: utf-8 -*-
"""MAA7 Tilastot ja todennäköisyys"""
from .apu import S, K, V, H, L, E, T, M, oikea, vaara

LUKU = {"otsikko": "MAA7 Tilastot ja todennäköisyys", "alaluvut": [
 {"otsikko": "7.1 Keskiluvut", "sisalto": [
   S("keskiarvo", "Keskiarvo",
     r"\overline{x} = \frac{\sum_{i=1}^{n} x_i}{n} = \frac{\sum_{i=1}^{k} f_i x_i}{\sum_{i=1}^{k} f_i}",
     selitys="Jälkimmäinen muoto on frekvensseillä painotettu keskiarvo.",
     viittaa=["odotusarvo", "jatkuva-odotusarvo"]),
   S("mediaani", "Mediaani", r"\mathrm{Md}",
     selitys="Suuruusjärjestykseen järjestetyistä havainnoista keskimmäinen. Parillisella määrällä kahden keskimmäisen keskiarvo."),
   S("moodi", "Moodi", r"\mathrm{Mo}", selitys="Havaintoarvo, jolla on suurin frekvenssi."),
   S("vaihteluvali", "Vaihteluvälin pituus", r"\Delta",
     selitys="Jakauman suurimman ja pienimmän luvun erotus."),
   H("Mediaani kestää poikkeavat havainnot, keskiarvo ei. Siksi tulotilastoissa käytetään mediaania."),
 ]},
 {"otsikko": "7.2 Hajonta", "sisalto": [
   S("keskihajonta", "Keskihajonta",
     r"s_n = \sqrt{\frac{\sum_{i=1}^{n} (x_i - \overline{x})^2}{n}}",
     selitys="Koko perusjoukon keskihajonta.",
     viittaa=["jakauman-keskihajonta", "normittaminen"]),
   S("otoskeskihajonta", "Otoskeskihajonta",
     r"s_{n-1} = \sqrt{\frac{\sum_{i=1}^{n} (x_i - \overline{x})^2}{n-1}}",
     selitys="Käytetään, kun aineisto on otos suuremmasta joukosta."),
   S("varianssi", "Varianssi", r"s_n^2", selitys="Keskihajonnan neliö."),
   H("Laskimessa on molemmat: $\\sigma_x$ eli $s_n$ ja $s_x$ eli $s_{n-1}$. Tehtävänanto ratkaisee kumpaa käytetään."),
 ]},
 {"otsikko": "7.3 Korrelaatio ja regressio", "sisalto": [
   S("korrelaatiokerroin", "Korrelaatiokerroin", r"r = \frac{s_{xy}}{s_x s_y}",
     selitys="$s_{xy}$ on kovarianssi, $s_x$ ja $s_y$ keskihajonnat."),
   S("kovarianssi", "Kovarianssi",
     r"s_{xy} = \frac{\sum_{i=1}^{n} (x_i - \overline{x})(y_i - \overline{y})}{n}"),
   S("korrelaatio-tulkinta", "Korrelaation tulkinta", r"-1 \leq r \leq 1",
     selitys="Lähellä $\\pm 1$ on voimakas lineaarinen yhteys, lähellä nollaa ei lineaarista yhteyttä."),
   S("regressiosuora", "Lineaarinen regressiosuora", r"y = kx + b",
     selitys="Pienimmän neliösumman suora. Laskin antaa kertoimet suoraan."),
   H("Korrelaatio ei ole syy-yhteys. Tätä kysytään kokeessa toistuvasti, ja vastaus on aina sama."),
 ]},
 {"otsikko": "7.4 Todennäköisyyden käsite", "sisalto": [
   S("klassinen-tn", "Klassinen todennäköisyys",
     r"P(A) = \frac{\text{suotuisat alkeistapaukset}}{\text{kaikki alkeistapaukset}}",
     selitys="Edellyttää, että alkeistapaukset ovat yhtä todennäköisiä."),
   S("tilastollinen-tn", "Tilastollinen todennäköisyys",
     r"P(A) \approx \frac{f}{n}",
     selitys="Suhteellinen frekvenssi suuressa toistomäärässä."),
   S("tn-rajat", "Todennäköisyyden rajat", r"0 \leq P(A) \leq 1"),
   S("vastatapahtuma", "Vastatapahtuma", r"P(\overline{A}) = 1 - P(A)",
     selitys="Usein helpompi laskea kuin itse tapahtuma – etenkin sanassa ”ainakin yksi”."),
 ]},
 {"otsikko": "7.5 Kombinatoriikka", "sisalto": [
   S("kertoma", "Kertoma", r"n! = 1 \cdot 2 \cdot \ldots \cdot n", selitys="Sovitaan, että $0! = 1$."),
   S("permutaatio", "Permutaatiot", r"n!",
     selitys="Kuinka monella tavalla $n$ alkiota voidaan järjestää."),
   S("variaatio", "Variaatiot", r"(n)_k = \frac{n!}{(n-k)!}",
     selitys="$k$ alkiota $n$:stä, järjestys merkitsee. Laskimessa nPr."),
   S("kombinaatio", "Kombinaatiot", r"\binom{n}{k} = \frac{n!}{k! \, (n-k)!}",
     selitys="$k$ alkiota $n$:stä, järjestyksellä ei väliä. Laskimessa nCr.",
     viittaa=["binomikaava", "binomijakauma"]),
   S("binomikaava", "Newtonin binomikaava",
     r"(a+b)^n = \sum_{k=0}^{n} \binom{n}{k} a^{n-k} b^k",
     viittaa=["summan-nelio"]),
   H("Ratkaiseva kysymys on aina sama: merkitseekö järjestys? Jos merkitsee, variaatio; jos ei, kombinaatio."),
 ]},
 {"otsikko": "7.6 Todennäköisyyden laskusäännöt", "sisalto": [
   S("yhteenlaskusaanto", "Yhteenlaskusääntö",
     r"P(A \cup B) = P(A) + P(B) - P(A \cap B)",
     selitys="Leikkaus vähennetään, jottei sitä lasketa kahdesti."),
   S("erilliset", "Erilliset tapahtumat",
     r"P(A \cup B) = P(A) + P(B)", r"P(A \cap B) = 0"),
   S("tulosaanto", "Tulosääntö riippumattomille",
     r"P(A \cap B) = P(A) \cdot P(B)",
     selitys="Pätee vain, kun tapahtumat ovat riippumattomia."),
   S("ehdollinen-tn", "Ehdollinen todennäköisyys",
     r"P(A \mid B) = \frac{P(A \cap B)}{P(B)}", r"P(B) > 0"),
   H("Tulosääntö ilman riippumattomuutta on kokeiden klassinen virhe. Nostoissa ilman takaisinpanoa tapahtumat eivät ole riippumattomia."),
 ]},
 {"otsikko": "7.7 Diskreetti jakauma ja odotusarvo", "sisalto": [
   S("tn-jakauma", "Diskreetti todennäköisyysjakauma",
     r"p_1 + p_2 + \ldots + p_n = 1",
     selitys="Kaikkien arvojen todennäköisyyksien summa on yksi.",
     viittaa=["tiheysfunktio"]),
   S("odotusarvo", "Odotusarvo", r"E(X) = \mu = \sum_{i=1}^{n} p_i x_i",
     selitys="Pitkän ajan keskiarvo.",
     viittaa=["jatkuva-odotusarvo"]),
   S("jakauman-keskihajonta", "Keskihajonta",
     r"D(X) = \sigma = \sqrt{\sum_{i=1}^{n} p_i (x_i - \mu)^2}"),
 ]},
 {"otsikko": "7.8 Binomijakauma", "sisalto": [
   K("Binomijakauma kuvaa onnistumisten määrää, kun sama koe toistetaan $n$ kertaa riippumattomasti ja onnistumisen todennäköisyys on joka kerta $p$."),
   S("binomijakauma", "Binomijakauma",
     r"P(X = k) = \binom{n}{k} p^k (1-p)^{n-k}",
     viittaa=["normaalijakauma"]),
   S("binomi-odotusarvo", "Odotusarvo", r"\mu = np"),
   S("binomi-keskihajonta", "Keskihajonta", r"\sigma = \sqrt{np(1-p)}"),
   H("Binomijakauman neljä ehtoa: toistojen määrä kiinteä, toistot riippumattomia, kaksi tulosvaihtoehtoa, sama $p$ joka kerta."),
 ]},
]}


# ---------------------------------------------------------------------------
# Tehtävät. Jokaisessa alaluvussa useita, ja perustelu kertoo miksi vastaus on
# oikea – ei vain mikä se on. Ks. maa3.py, jossa tapa on kuvattu.
# ---------------------------------------------------------------------------

TEHTAVAT = [
 # --- 7.1 Keskiluvut -----------------------------------------------------
 T("maa7-saanto-keskiluku-valinta", "laskusaanto", "7.1 Keskiluvut",
   "Keskiarvo lasketaan kaikista havainnoista, joten yksikin poikkeava arvo "
   "vetää sitä mukanaan: miljardöörin muutto kylään nostaa keskituloa, vaikka "
   "kenenkään muun tulot eivät muutu. Mediaani on järjestyksen keskimmäinen "
   "havainto, joten sen siirtämiseen tarvitsee muuttaa havaintojen määrää "
   "keskikohdan ympärillä – yksittäisen arvon suuruus ei vaikuta siihen "
   "lainkaan. Siksi tulotilastoissa raportoidaan mediaani.",
   [oikea(teksti="Mediaani, koska se ei reagoi yksittäisiin poikkeaviin havaintoihin."),
    vaara("Keskiarvo on juuri se tunnusluku, jota poikkeava havainto siirtää. Se lasketaan summasta, johon suuri arvo vaikuttaa koko painollaan.", teksti="Keskiarvo, koska se käyttää kaikkia havaintoja."),
    vaara("Moodi on yleisin arvo, ja se voi olla mitä tahansa – pienessä aineistossa sitä ei välttämättä ole lainkaan tai niitä on useita.", teksti="Moodi, koska se on yleisin arvo."),
    vaara("Vaihteluväli on suurimman ja pienimmän erotus, joten poikkeava havainto vaikuttaa siihen enemmän kuin mihinkään muuhun tunnuslukuun.", teksti="Vaihteluvälin pituus, koska se kuvaa koko aineistoa.")],
   kysymys="Aineistossa on yksi hyvin suuri poikkeava havainto. Mikä keskiluku kuvaa tyypillistä arvoa parhaiten?",
   saanto="mediaani"),

 T("maa7-valivaihe-mediaani", "valivaihe", "7.1 Keskiluvut",
   "Mediaani on järjestetyn aineiston keskimmäinen havainto, joten ensin on "
   "järjestettävä: $2, 3, 5, 7, 8, 11$. Havaintoja on kuusi eli parillinen "
   "määrä, jolloin yhtä keskimmäistä ei ole. Silloin mediaani on kahden "
   "keskimmäisen keskiarvo: $\\frac{5+7}{2} = 6$. Huomaa, että mediaanin ei "
   "tarvitse olla mikään aineiston arvoista.",
   [oikea(kaava=r"\mathrm{Md} = \frac{5+7}{2} = 6"),
    vaara("Järjestäminen on jäänyt tekemättä. Mediaani luetaan järjestetystä aineistosta, ei siinä järjestyksessä jossa luvut sattuvat olemaan.", kaava=r"\mathrm{Md} = \frac{3+8}{2} = 5{,}5"),
    vaara("Tämä on keskiarvo, ei mediaani. Keskiarvo $\\frac{36}{6} = 6$ sattuu tässä olemaan sama luku, mutta se on eri tunnusluku ja lasketaan eri tavalla.", kaava=r"\overline{x} = \frac{5+3+8+2+11+7}{6}"),
    vaara("Parillisella havaintomäärällä yksi keskimmäinen ei riitä: kumpi kahdesta keskimmäisestä valittaisiin? Siksi otetaan niiden keskiarvo.", kaava=r"\mathrm{Md} = 5")],
   kysymys="Mikä on aineiston $5, 3, 8, 2, 11, 7$ mediaani?",
   saanto="mediaani"),

 T("maa7-valivaihe-painotettu-keskiarvo", "valivaihe", "7.1 Keskiluvut",
   "Kun sama arvo esiintyy useasti, jokaista ei tarvitse kirjoittaa erikseen: "
   "arvo kerrotaan frekvenssillään. Summa on $3 \\cdot 2 + 4 \\cdot 5 + "
   "5 \\cdot 3 = 6 + 20 + 15 = 41$, ja havaintoja on yhteensä $2+5+3 = 10$. "
   "Keskiarvo on siis $\\frac{41}{10} = 4{,}1$. Jakajana on havaintojen "
   "kokonaismäärä, ei eri arvojen lukumäärä – tämä on yleisin virhe "
   "frekvenssitaulukoissa.",
   [oikea(kaava=r"\overline{x} = \frac{3 \cdot 2 + 4 \cdot 5 + 5 \cdot 3}{2+5+3} = \frac{41}{10} = 4{,}1"),
    vaara("Jakajana on eri arvojen määrä, ei havaintojen määrä. Tämä olisi oikein vain jos jokainen arvo esiintyisi kerran.", kaava=r"\overline{x} = \frac{3+4+5}{3} = 4"),
    vaara("Frekvenssit on unohdettu osoittajasta mutta otettu nimittäjään. Painotus on tehtävä molemmissa tai ei kummassakaan.", kaava=r"\overline{x} = \frac{3+4+5}{10} = 1{,}2"),
    vaara("Nimittäjään on laskettu frekvenssien sijaan arvot. Jakajan on oltava havaintojen lukumäärä $10$.", kaava=r"\overline{x} = \frac{41}{12}")],
   kysymys="Arvo $3$ esiintyy $2$ kertaa, arvo $4$ viisi kertaa ja arvo $5$ kolme kertaa. Mikä on keskiarvo?",
   saanto="keskiarvo"),

 T("maa7-valivaihe-vaihteluvali", "valivaihe", "7.1 Keskiluvut",
   "Vaihteluvälin pituus on suurimman ja pienimmän havainnon erotus: "
   "$19 - 4 = 15$. Se kertoo, kuinka leveälle alueelle havainnot levittäytyvät, "
   "muttei mitään siitä miten ne jakautuvat sen sisällä. Kaksi hyvin erilaista "
   "aineistoa voi saada saman vaihteluvälin, minkä vuoksi hajontaa kuvataan "
   "yleensä keskihajonnalla.",
   [oikea(kaava=r"\Delta = 19 - 4 = 15"),
    vaara("Vaihteluvälin pituus on erotus, ei summa. Summalla ei ole tulkintaa aineiston levinneisyydelle.", kaava=r"\Delta = 19 + 4 = 23"),
    vaara("Tämä on suurin havainto, ei havaintojen etäisyys toisistaan. Yksinään se ei kerro mitään aineiston leveydestä.", kaava=r"\Delta = 19"),
    vaara("Erotus on laskettu väärinpäin. Pituus ei voi olla negatiivinen, joten suuremmasta vähennetään pienempi.", kaava=r"\Delta = 4 - 19 = -15")],
   kysymys="Aineiston pienin havainto on $4$ ja suurin $19$. Mikä on vaihteluvälin pituus?",
   saanto="vaihteluvali"),

 T("maa7-perustelu-mediaani-kestavyys", "perustelu", "7.1 Keskiluvut",
   "Keskiarvo lasketaan kaavasta $\\frac{\\sum x_i}{n}$, jossa jokainen "
   "havainto vaikuttaa suuruutensa mukaan: yhden arvon kasvattaminen "
   "miljoonalla kasvattaa keskiarvoa $\\frac{1\\,000\\,000}{n}$. Mediaani sen "
   "sijaan määräytyy pelkästä järjestyksestä. Suurimman havainnon "
   "kasvattaminen ei muuta sen asemaa järjestyksessä – se on yhä suurin – "
   "joten keskimmäinen havainto pysyy samana.",
   [oikea(teksti="Mediaani riippuu vain havaintojen järjestyksestä, ei niiden suuruudesta."),
    vaara("Mediaani kyllä käyttää kaikkia havaintoja järjestyksen muodostamiseen. Ero on siinä, että se ei käytä niiden lukuarvoja vaan paikkoja.", teksti="Mediaani ei käytä kaikkia havaintoja."),
    vaara("Mediaani on hyvin määritelty myös parillisella havaintomäärällä: silloin se on kahden keskimmäisen keskiarvo.", teksti="Mediaani on määritelty vain parittomalle havaintomäärälle."),
    vaara("Mediaani ei ole keskiarvoa tarkempi tai epätarkempi – ne mittaavat eri asioita. Kyse ei ole tarkkuudesta vaan herkkyydestä poikkeaville arvoille.", teksti="Mediaani on keskiarvoa tarkempi tunnusluku.")],
   kysymys="Miksi aineiston suurimman havainnon kasvattaminen ei muuta mediaania?",
   saanto="mediaani"),

 M("maa7-miten-keskiluku", "7.1 Keskiluvut",
   "Yrityksen kymmenen työntekijän palkat ovat 2500–3200 euroa, paitsi toimitusjohtajan, joka saa 25 000 euroa. Mikä tunnusluku kuvaa tyypillistä palkkaa?",
   "Aineistossa on yksi selvästi poikkeava havainto, joka on lähes "
   "kymmenkertainen muihin nähden. Keskiarvo nousisi sen takia yli 5 000 "
   "euroon, vaikka yhdeksän kymmenestä ansaitsee alle 3 200. Mediaani jää "
   "kahden keskimmäisen palkan väliin eli noin 2 800 euroon, mikä kuvaa "
   "tyypillistä työntekijää todenmukaisesti. Juuri tästä syystä "
   "palkkatilastoissa käytetään mediaania.",
   [oikea(teksti="Mediaani, koska poikkeava havainto ei siirrä sitä."),
    vaara("Keskiarvo olisi yli 5 000 euroa, jota kukaan kymmenestä ei ansaitse – yhdeksän alittaa sen reilusti ja yksi ylittää moninkertaisesti.", teksti="Keskiarvo, koska se huomioi kaikki palkat."),
    vaara("Vaihteluväli kertoo pienimmän ja suurimman erotuksen eli noin 22 500 euroa. Se kuvaa hajontaa, ei tyypillistä arvoa.", teksti="Vaihteluvälin pituus, koska se näyttää palkkojen erot."),
    vaara("Keskihajonta mittaa sitä, kuinka paljon havainnot poikkeavat keskiarvosta. Se on hajontaluku eikä vastaa kysymykseen tyypillisestä palkasta.", teksti="Keskihajonta, koska se kertoo palkkojen vaihtelusta.")],
   saanto="mediaani"),

 # --- 7.2 Hajonta --------------------------------------------------------
 T("maa7-saanto-keskihajonta", "laskusaanto", "7.2 Hajonta",
   "Keskihajonta mittaa, kuinka kaukana havainnot keskimäärin ovat "
   "keskiarvosta. Poikkeamat $x_i - \\overline{x}$ korotetaan neliöön kahdesta "
   "syystä: muuten positiiviset ja negatiiviset kumoaisivat toisensa ja summa "
   "olisi aina nolla, ja neliöinti painottaa suuria poikkeamia. Lopuksi "
   "otetaan neliöjuuri, jotta tulos olisi samassa yksikössä kuin alkuperäiset "
   "havainnot – ilman sitä kyseessä olisi varianssi.",
   [oikea(kaava=r"s_n = \sqrt{\frac{\sum (x_i - \overline{x})^2}{n}}"),
    vaara("Ilman neliöintiä poikkeamien summa on aina tasan nolla, koska keskiarvo on määritelmänsä mukaan juuri se piste, jossa ne kumoavat toisensa.", kaava=r"s_n = \frac{\sum (x_i - \overline{x})}{n}"),
    vaara("Tämä on varianssi eli keskihajonnan neliö. Se on käyttökelpoinen suure, mutta sen yksikkö on alkuperäisen neliö – euroja neliössä ei voi tulkita.", kaava=r"s_n^2 = \frac{\sum (x_i - \overline{x})^2}{n}"),
    vaara("Itseisarvoilla saisi kyllä mielekkään hajontaluvun, mutta se ei ole keskihajonta. Keskihajonnan määritelmässä käytetään neliöitä.", kaava=r"s_n = \frac{\sum |x_i - \overline{x}|}{n}")],
   kysymys="Millä lasketaan perusjoukon keskihajonta?",
   saanto="keskihajonta"),

 T("maa7-ehto-otoskeskihajonta", "maarittelyehto", "7.2 Hajonta",
   "Jakajan valinta riippuu siitä, mitä aineisto edustaa. Jos havainnot "
   "kattavat koko tutkittavan joukon, käytetään $n$:ää. Jos ne ovat otos "
   "suuremmasta joukosta ja halutaan arvioida koko joukon hajontaa, käytetään "
   "$n-1$:tä. Syy on se, että otoksen oma keskiarvo on laskettu samoista "
   "havainnoista, jolloin poikkeamat jäävät systemaattisesti liian pieniksi – "
   "pienempi jakaja korjaa tämän. Laskimessa nämä ovat $\\sigma_x$ ja $s_x$.",
   [oikea(teksti="Kun aineisto on otos suuremmasta perusjoukosta."),
    vaara("Koko perusjoukolle käytetään jakajaa $n$. Silloin keskiarvo on todellinen eikä arviota tarvitse korjata.", teksti="Kun aineisto kattaa koko perusjoukon."),
    vaara("Havaintojen määrä ei ratkaise jakajaa. Sekä pienelle että suurelle otokselle käytetään $n-1$:tä – suurella $n$:llä ero vain käy merkityksettömäksi.", teksti="Kun havaintoja on vähän."),
    vaara("Poikkeavat havainnot eivät vaikuta jakajan valintaan. Ne kasvattavat keskihajontaa riippumatta siitä, kumpaa kaavaa käytetään.", teksti="Kun aineistossa on poikkeavia havaintoja.")],
   kysymys="Milloin käytetään otoskeskihajontaa $s_{n-1}$ eikä $s_n$:ää?",
   saanto="otoskeskihajonta"),

 T("maa7-valivaihe-varianssi", "valivaihe", "7.2 Hajonta",
   "Varianssi on keskihajonnan neliö, joten keskihajonta saadaan varianssin "
   "neliöjuurena: $s_n = \\sqrt{16} = 4$. Suunnan muistaa yksiköistä: jos "
   "havainnot ovat senttimetrejä, varianssi on neliösenttimetrejä ja "
   "keskihajonta taas senttimetrejä. Vain keskihajontaa voi siis verrata "
   "suoraan havaintoihin.",
   [oikea(kaava=r"s_n = \sqrt{16} = 4"),
    vaara("Varianssi on keskihajonnan neliö, joten suunta on päinvastainen: neliöinti veisi keskihajonnasta varianssiin, ei toisin päin.", kaava=r"s_n = 16^2 = 256"),
    vaara("Puolittaminen ei kumoa neliöön korotusta. Neliön vastatoimitus on neliöjuuri.", kaava=r"s_n = \frac{16}{2} = 8"),
    vaara("Varianssi ja keskihajonta ovat eri suureita eri yksiköissä, joten ne eivät voi olla sama luku – paitsi jos arvo on $0$ tai $1$.", kaava=r"s_n = 16")],
   kysymys="Aineiston varianssi on $16$. Mikä on keskihajonta?",
   saanto="varianssi"),

 T("maa7-perustelu-nelioonkorotus", "perustelu", "7.2 Hajonta",
   "Keskiarvo on määritelmänsä mukaan se luku, jonka ympärillä poikkeamat "
   "tasapainottuvat: $\\sum (x_i - \\overline{x}) = 0$ aina, oli aineisto mikä "
   "tahansa. Pelkkien poikkeamien summa ei siis voisi mitata hajontaa, koska "
   "se on vakio. Neliöinti tekee kaikista termeistä positiivisia, jolloin ne "
   "eivät kumoa toisiaan, ja samalla se painottaa suuria poikkeamia enemmän "
   "kuin pieniä.",
   [oikea(teksti="Poikkeamien summa on aina nolla, joten neliöinti estää positiivisia ja negatiivisia kumoamasta toisiaan."),
    vaara("Neliöinti ei tee laskusta helpompaa – päinvastoin, se lisää vaiheen ja vaatii lopuksi neliöjuuren. Syy on matemaattinen, ei käytännöllinen.", teksti="Neliöinti tekee laskusta helpomman."),
    vaara("Neliöinti ei poista poikkeavia havaintoja vaan korostaa niitä: kaksinkertainen poikkeama saa nelinkertaisen painon.", teksti="Neliöinti poistaa poikkeavien havaintojen vaikutuksen."),
    vaara("Yksikkö nimenomaan muuttuu neliöinnissä, ja juuri siksi lopuksi otetaan neliöjuuri – jotta päästään takaisin alkuperäiseen yksikköön.", teksti="Neliöinti pitää yksikön samana kuin havainnoilla.")],
   kysymys="Miksi keskihajonnassa poikkeamat korotetaan neliöön?",
   saanto="keskihajonta"),

 M("maa7-miten-hajonta-vertailu", "7.2 Hajonta",
   "Kahden koeryhmän pistekeskiarvot ovat samat, mutta ryhmän A keskihajonta on 3 ja ryhmän B 12. Mitä tästä voi päätellä?",
   "Sama keskiarvo tarkoittaa, että ryhmät ovat keskimäärin yhtä hyviä. "
   "Keskihajonta kertoo erikseen, kuinka kaukana yksittäiset tulokset ovat "
   "keskiarvosta. Ryhmässä A hajonta on pieni, joten tulokset ovat tiiviisti "
   "keskiarvon ympärillä; ryhmässä B hajonta on nelinkertainen, joten siellä "
   "on sekä selvästi parempia että selvästi heikompia suorituksia. Keskiarvo "
   "yksin ei paljastaisi tätä eroa lainkaan.",
   [oikea(teksti="Ryhmän B tulokset ovat levinneet laajemmalle, vaikka keskitaso on sama."),
    vaara("Keskiarvot ovat samat, joten kumpikaan ryhmä ei ole keskimäärin parempi. Hajonta kertoo vaihtelusta, ei tasosta.", teksti="Ryhmä B on keskimäärin parempi, koska sen hajonta on suurempi."),
    vaara("Hajonta ei kerro ryhmän koosta mitään. Pieni ryhmä voi olla yhtenäinen tai hajanainen, samoin suuri.", teksti="Ryhmässä B on enemmän opiskelijoita."),
    vaara("Suuri hajonta on aineiston ominaisuus, ei merkki virheestä. Se kuvaa todellista vaihtelua tuloksissa.", teksti="Ryhmän B tuloksissa on laskuvirhe, koska hajonta ei voi olla näin suuri.")],
   saanto="keskihajonta"),
]

TEHTAVAT += [
 # --- 7.3 Korrelaatio ja regressio --------------------------------------
 T("maa7-saanto-korrelaatio", "laskusaanto", "7.3 Korrelaatio ja regressio",
   "Korrelaatiokerroin on kovarianssi jaettuna keskihajontojen tulolla: "
   "$r = \\frac{s_{xy}}{s_x s_y}$. Jako normittaa tuloksen välille $[-1, 1]$, "
   "jolloin eri yksiköissä mitattuja aineistoja voi verrata keskenään. "
   "Pelkkä kovarianssi kertoisi saman suunnan mutta sen suuruus riippuisi "
   "siitä, mitataanko pituus senttimetreinä vai metreinä.",
   [oikea(kaava=r"r = \frac{s_{xy}}{s_x s_y}"),
    vaara("Tämä on kovarianssi ilman normitusta. Sen arvo riippuu mittayksiköistä, joten sitä ei voi tulkita suoraan eikä verrata toiseen aineistoon.", kaava=r"r = s_{xy}"),
    vaara("Nimittäjässä on keskihajontojen tulo, ei summa. Summalla tulos ei rajoittuisi välille $[-1,1]$.", kaava=r"r = \frac{s_{xy}}{s_x + s_y}"),
    vaara("Tämä on regressiosuoran yhtälö, joka kuvaa yhteyden muotoa. Korrelaatiokerroin on luku, joka kuvaa yhteyden voimakkuutta.", kaava=r"r = kx + b")],
   kysymys="Millä lasketaan korrelaatiokerroin?",
   saanto="korrelaatiokerroin"),

 T("maa7-ehto-korrelaatio-rajat", "maarittelyehto", "7.3 Korrelaatio ja regressio",
   "Normitus takaa, että korrelaatiokerroin on aina välillä $-1 \\leq r \\leq 1$. "
   "Arvo $1$ tarkoittaa täydellistä nousevaa suoraa yhteyttä, $-1$ täydellistä "
   "laskevaa ja $0$ sitä, ettei lineaarista yhteyttä ole. Tämän välin "
   "ulkopuolinen tulos on aina laskuvirhe. Huomaa myös, että $r = 0$ ei "
   "tarkoita ettei yhteyttä olisi lainkaan – se voi olla vahva mutta "
   "epälineaarinen, esimerkiksi paraabelin muotoinen.",
   [oikea(kaava=r"-1 \leq r \leq 1"),
    vaara("Korrelaatio voi hyvin olla negatiivinen: se tarkoittaa, että toisen muuttujan kasvaessa toinen pienenee. Negatiivinen arvo on yhtä informatiivinen kuin positiivinen.", kaava=r"0 \leq r \leq 1"),
    vaara("Yläraja on $1$, ei $100$. Prosenttiluvut liittyvät selitysasteeseen $r^2$, joka sekin on korkeintaan $1$ eli $100\\,\\%$.", kaava=r"0 \leq r \leq 100"),
    vaara("Korrelaatiokerroin on rajattu. Rajaamaton suure olisi kovarianssi, jonka arvo riippuu yksiköistä.", kaava=r"r \in \mathbb{R}")],
   kysymys="Millä välillä korrelaatiokerroin $r$ on?",
   saanto="korrelaatio-tulkinta"),

 T("maa7-perustelu-korrelaatio", "perustelu", "7.3 Korrelaatio ja regressio",
   "Korrelaatio mittaa vain sitä, kulkevatko kaksi muuttujaa yhdessä. Se ei "
   "kerro mitään siitä, kumpi vaikuttaa kumpaan vai vaikuttaako kumpikaan. "
   "Jäätelön myynti ja hukkumiset korreloivat, koska molempien takana on sama "
   "kolmas tekijä: helteinen sää. Tällaista tekijää kutsutaan sekoittavaksi "
   "muuttujaksi. Muita selityksiä korrelaatiolle ovat käänteinen syysuunta ja "
   "pelkkä sattuma. Syy-yhteys voidaan osoittaa vain kokeellisella "
   "asetelmalla, ei havaintoaineistosta laskemalla.",
   [oikea(teksti="Korrelaatio ei osoita syy-seuraussuhdetta."),
    vaara("Kerroin on päinvastoin suuri – juuri se tekee esimerkistä havainnollisen. Vahvakaan korrelaatio ei silti todista syy-yhteyttä.", teksti="Korrelaatiokerroin on liian pieni."),
    vaara("Otoskoon kasvattaminen tekee korrelaatiosta luotettavamman mutta ei muuta sitä syy-yhteydeksi. Miljoonankin havainnon aineistossa sää olisi yhä todellinen syy.", teksti="Otos on liian pieni."),
    vaara("Regressiosuoran voi laskea, ja se kuvaisi yhteyden muotoa. Sekään ei kerro suunnasta: suoran voi sovittaa kumpaan tahansa järjestykseen.", teksti="Regressiosuoraa ei ole laskettu.")],
   kysymys="Jäätelön myynti ja hukkumiskuolemat korreloivat voimakkaasti. Miksi tästä ei voi päätellä syy-yhteyttä?",
   saanto="korrelaatio-tulkinta"),

 T("maa7-valivaihe-regressio-ennuste", "valivaihe", "7.3 Korrelaatio ja regressio",
   "Regressiosuora on tavallinen suoran yhtälö, joten ennuste saadaan "
   "sijoittamalla: $y = 2{,}5 \\cdot 10 + 12 = 37$. Suora kuvaa aineiston "
   "keskimääräistä kulkua, joten tulos on arvio eikä tarkka arvo. Ennuste on "
   "luotettavimmillaan aineiston sisällä – kaukana sen ulkopuolella "
   "ekstrapolointi on epävarmaa, koska yhteys voi muuttua.",
   [oikea(kaava=r"y = 2{,}5 \cdot 10 + 12 = 37"),
    vaara("Vakiotermi on unohtunut. Suora ei kulje origon kautta, vaan leikkaa $y$-akselin kohdassa $12$.", kaava=r"y = 2{,}5 \cdot 10 = 25"),
    vaara("Kulmakerroin ja vakiotermi ovat vaihtaneet paikkaa. Yhtälössä $y = kx + b$ kerroin $k$ kertoo $x$:n, ei vakion.", kaava=r"y = 12 \cdot 10 + 2{,}5"),
    vaara("Luvut on laskettu yhteen kertomisen sijaan. Kulmakerroin kertoo, paljonko $y$ muuttuu kun $x$ kasvaa yhdellä, joten se kerrotaan.", kaava=r"y = 2{,}5 + 10 + 12")],
   kysymys="Regressiosuora on $y = 2{,}5x + 12$. Mikä on ennuste, kun $x = 10$?",
   saanto="regressiosuora"),

 T("maa7-kuvaaja-regressio", "kuvaaja", "7.3 Korrelaatio ja regressio",
   "Korrelaatiokertoimen merkki kertoo suoran suunnan: negatiivinen $r$ "
   "tarkoittaa, että toisen muuttujan kasvaessa toinen pienenee, eli "
   "regressiosuora laskee. Arvo $-0{,}9$ on itseisarvoltaan lähellä ykköstä, "
   "joten yhteys on voimakas ja pisteet asettuvat tiiviisti suoran ympärille. "
   "Regressiosuora on aina suora – käyrä ei tule kysymykseen, vaikka yhteys "
   "olisi epälineaarinen.",
   [oikea(lauseke="-0.8*x+3"),
    vaara("Nouseva suora vastaisi positiivista korrelaatiota. Miinusmerkki kertoimessa $r$ tarkoittaa, että suunta on laskeva.", lauseke="0.8*x+3"),
    vaara("Vaakasuora tarkoittaisi, ettei $x$ vaikuta $y$:hyn lainkaan eli $r = 0$. Arvo $-0{,}9$ kertoo päinvastoin hyvin voimakkaasta yhteydestä.", lauseke="3"),
    vaara("Lineaarinen regressio sovittaa aineistoon suoran. Paraabeli olisi toisen asteen sovite, eikä korrelaatiokerroin kuvaa sitä.", lauseke="-x^2+3")],
   kysymys="Aineiston korrelaatiokerroin on $r = -0{,}9$. Millainen on regressiosuora?",
   ikkuna={"x0": -4, "x1": 4, "y0": -3, "y1": 7}, saanto="regressiosuora"),

 # --- 7.4 Todennäköisyyden käsite ---------------------------------------
 T("maa7-saanto-klassinen", "laskusaanto", "7.4 Todennäköisyyden käsite",
   "Klassinen todennäköisyys on suotuisien alkeistapausten osuus kaikista: "
   "$P(A) = \\frac{\\text{suotuisat}}{\\text{kaikki}}$. Kaava edellyttää, että "
   "alkeistapaukset ovat yhtä todennäköisiä – noppa ja korttipakka täyttävät "
   "ehdon, mutta esimerkiksi sää ei. Juuri tämä ehto unohtuu helposti, ja "
   "silloin kaava antaa väärän tuloksen.",
   [oikea(kaava=r"P(A) = \frac{\text{suotuisat}}{\text{kaikki}}"),
    vaara("Osamäärä on ylösalaisin. Tällä tavoin tulos olisi ykköstä suurempi aina kun suotuisia on vähemmän kuin kaikkia – mahdotonta todennäköisyydelle.", kaava=r"P(A) = \frac{\text{kaikki}}{\text{suotuisat}}"),
    vaara("Erotus ei ole osuus eikä se rajoitu välille $[0,1]$. Todennäköisyys on nimenomaan suhdeluku.", kaava=r"P(A) = \text{kaikki} - \text{suotuisat}"),
    vaara("Tämä on epäsuotuisten osuus eli vastatapahtuman todennäköisyys $P(\\overline{A})$.", kaava=r"P(A) = \frac{\text{kaikki} - \text{suotuisat}}{\text{kaikki}}")],
   kysymys="Miten klassinen todennäköisyys lasketaan?",
   saanto="klassinen-tn"),

 T("maa7-valivaihe-vastatapahtuma", "valivaihe", "7.4 Todennäköisyyden käsite",
   "Ilmaus ”ainakin yksi” kattaa monta tapausta: täsmälleen yksi, täsmälleen "
   "kaksi ja niin edelleen. Niiden laskeminen erikseen olisi työlästä. "
   "Vastatapahtuma ”ei yhtään” on sen sijaan yksi ainoa tapaus, ja koska "
   "nämä kaksi kattavat yhdessä kaiken, pätee $P(\\text{ainakin yksi}) = "
   "1 - P(\\text{ei yhtään})$. Tunnusmerkki kokeessa: sanat ”ainakin”, "
   "”vähintään yksi” tai ”ei yksikään” kannattaa lukea kehotuksena siirtyä "
   "vastatapahtumaan.",
   [oikea(kaava=r"P(\text{ainakin yksi}) = 1 - P(\text{ei yhtään})"),
    vaara("Todennäköisyyksien suora kertominen toistomäärällä voi antaa ykköstä suuremman luvun: kuudella nopanheitolla saataisiin $6 \\cdot \\frac{1}{6} = 1$, eli varmuus – mikä on selvästi väärin.", kaava=r"P(\text{ainakin yksi}) = n \cdot p"),
    vaara("Tämä on todennäköisyys, että kaikki onnistuvat. Se on paljon pienempi kuin ”ainakin yksi”.", kaava=r"P(\text{ainakin yksi}) = p^n"),
    vaara("Vastatapahtuma on ”ei yhtään”, ei ”täsmälleen yksi”. Täsmälleen yksi sisältyy itse asiassa tapahtumaan ”ainakin yksi”.", kaava=r"P(\text{ainakin yksi}) = 1 - P(\text{täsmälleen yksi})")],
   kysymys="Mikä on tehokkain tapa laskea ”ainakin yksi onnistuu”?", saanto="vastatapahtuma"),

 T("maa7-valivaihe-klassinen-luku", "valivaihe", "7.4 Todennäköisyyden käsite",
   "Pakassa on $52$ korttia ja niistä $4$ on ässiä, joten suotuisia "
   "alkeistapauksia on $4$ ja kaikkia $52$. Todennäköisyys on "
   "$\\frac{4}{52} = \\frac{1}{13}$. Kaava pätee, koska korttipakka on "
   "sekoitettu eli jokainen kortti on yhtä todennäköinen – juuri tämä ehto "
   "klassinen todennäköisyys vaatii.",
   [oikea(kaava=r"P = \frac{4}{52} = \frac{1}{13}"),
    vaara("Maita on neljä, mutta kysymys koskee ässiä. Osamäärä $\\frac{1}{4}$ olisi todennäköisyys saada tietyn maan kortti.", kaava=r"P = \frac{1}{4}"),
    vaara("Osamäärä on ylösalaisin, jolloin tulos on $13$ – todennäköisyys ei voi olla ykköstä suurempi.", kaava=r"P = \frac{52}{4} = 13"),
    vaara("Ässiä on neljä, ei yksi. Jokaisessa maassa on oma ässänsä.", kaava=r"P = \frac{1}{52}")],
   kysymys="Sekoitetusta korttipakasta nostetaan yksi kortti. Mikä on todennäköisyys saada ässä?",
   saanto="klassinen-tn"),

 T("maa7-ehto-tn-rajat", "maarittelyehto", "7.4 Todennäköisyyden käsite",
   "Todennäköisyys on osuus, joten se on aina välillä $0 \\leq P(A) \\leq 1$. "
   "Nolla tarkoittaa mahdotonta tapahtumaa ja yksi varmaa. Tämän välin "
   "ulkopuolinen tulos on merkki laskuvirheestä, ja se on hyödyllinen "
   "tarkistus kokeessa: jos vastaukseksi tulee $1{,}3$ tai negatiivinen luku, "
   "virhe kannattaa etsiä heti. Tavallisin syy on todennäköisyyksien "
   "laskeminen yhteen silloin kun tapahtumat eivät ole erillisiä.",
   [oikea(kaava=r"0 \leq P(A) \leq 1"),
    vaara("Nolla on sallittu arvo: se tarkoittaa mahdotonta tapahtumaa, kuten seiskan saamista tavallisella nopalla.", kaava=r"0 < P(A) \leq 1"),
    vaara("Prosentit ovat eri asteikko. Todennäköisyys ilmoitetaan yleensä lukuna välillä $0$–$1$, ja $100\\,\\%$ vastaa lukua $1$.", kaava=r"0 \leq P(A) \leq 100"),
    vaara("Negatiivinen todennäköisyys ei tarkoita mitään. Osuus kaikista tapauksista ei voi olla nollaa pienempi.", kaava=r"-1 \leq P(A) \leq 1")],
   kysymys="Millä välillä todennäköisyys $P(A)$ on?",
   saanto="tn-rajat"),

 M("maa7-miten-vahintaan", "7.4 Todennäköisyyden käsite",
   "Noppaa heitetään 10 kertaa. Mikä on todennäköisyys saada vähintään yksi kuutonen?",
   "”Vähintään yksi” kattaa kymmenen eri tapausta: yksi kuutonen, kaksi "
   "kuutosta ja niin edelleen kymmeneen asti. Niiden laskeminen erikseen olisi "
   "pitkä urakka. Vastatapahtuma on sen sijaan yksi tapaus: ei yhtään "
   "kuutosta, jonka todennäköisyys on $\\left(\\frac{5}{6}\\right)^{10}$, "
   "koska jokaisen heiton on osuttava johonkin muuhun kuin kuutoseen. Vastaus "
   "on siis $1 - \\left(\\frac{5}{6}\\right)^{10} \\approx 0{,}84$.",
   [oikea(teksti="Laske vastatapahtuman ”ei yhtään kuutosta” todennäköisyys ja vähennä se ykkösestä."),
    vaara("Täsmälleen yksi on vain yksi niistä kymmenestä tapauksesta, jotka ”vähintään yksi” sisältää. Vastaus jäisi selvästi liian pieneksi.", teksti="Laske binomijakaumalla todennäköisyys saada täsmälleen yksi kuutonen."),
    vaara("Kertominen antaisi $10 \\cdot \\frac{1}{6} = 1{,}67$, mikä on ykköstä suurempi eikä siis kelpaa todennäköisyydeksi. Virhe syntyy, koska päällekkäiset tapaukset lasketaan moneen kertaan.", teksti="Kerro yhden heiton todennäköisyys heittojen määrällä."),
    vaara("Tämä on todennäköisyys, että kaikki kymmenen heittoa ovat kuutosia – häviävän pieni luku, noin $1{,}7 \\cdot 10^{-8}$.", teksti="Laske $\\left(\\frac{1}{6}\\right)^{10}$.")],
   saanto="vastatapahtuma"),
]

TEHTAVAT += [
 # --- 7.5 Kombinatoriikka ------------------------------------------------
 T("maa7-saanto-kombinaatio", "laskusaanto", "7.5 Kombinatoriikka",
   "Ratkaiseva kysymys on aina sama: merkitseekö järjestys? Jos ei merkitse, "
   "kyse on kombinaatioista ja kaava on $\\binom{n}{k} = \\frac{n!}{k!(n-k)!}$. "
   "Nimittäjän $k!$ on juuri se, mikä poistaa järjestykset: jokainen $k$:n "
   "alkion joukko voidaan järjestää $k!$ eri tavalla, ja ne kaikki ovat sama "
   "valinta. Variaatiosta kombinaatioon päästään siis jakamalla $k!$:lla.",
   [oikea(kaava=r"\binom{n}{k} = \frac{n!}{k!\,(n-k)!}"),
    vaara("Variaatio laskee myös järjestykset, joten tulos on $k!$-kertainen. Kolmen alkion valinnassa jokainen joukko tulisi mukaan kuusi kertaa.", kaava=r"(n)_k = \frac{n!}{(n-k)!}"),
    vaara("Permutaatio järjestää kaikki $n$ alkiota. Tässä valitaan vain $k$ niistä, eikä loppuja järjestetä lainkaan.", kaava=r"n!"),
    vaara("Potenssi vastaa valintaa takaisinpanolla, jolloin sama alkio voi tulla valituksi uudestaan. Ryhmää valitessa näin ei ole.", kaava=r"n^k")],
   kysymys="Joukosta valitaan $k$ alkiota, eikä järjestyksellä ole väliä. Mikä kaava?",
   saanto="kombinaatio"),

 T("maa7-saanto-variaatio", "laskusaanto", "7.5 Kombinatoriikka",
   "Kun järjestys merkitsee, kyse on variaatioista: $(n)_k = "
   "\\frac{n!}{(n-k)!}$. Kaavan voi johtaa suoraan ajattelemalla: "
   "ensimmäiselle paikalle on $n$ vaihtoehtoa, toiselle $n-1$ ja niin "
   "edelleen $k$ paikan verran. Tunnusmerkkejä kokeessa ovat sanat kuten "
   "kilpailun sijoitukset, tehtävänjako tai salasana – kaikissa on väliä, "
   "mikä tulee mihinkin kohtaan.",
   [oikea(kaava=r"(n)_k = \frac{n!}{(n-k)!}"),
    vaara("Kombinaatio jättää järjestyksen huomiotta, joten tulos olisi $k!$ kertaa liian pieni. Kilpailussa kulta ja hopea eri henkilöillä on eri lopputulos.", kaava=r"\binom{n}{k} = \frac{n!}{k!(n-k)!}"),
    vaara("Permutaatio järjestää koko joukon. Tässä valitaan ja järjestetään vain osa.", kaava=r"n!"),
    vaara("Potenssi sallisi saman alkion toistumisen. Variaatiossa alkiot valitaan ilman takaisinpanoa.", kaava=r"n^k")],
   kysymys="Joukosta valitaan $k$ alkiota ja järjestyksellä on väliä. Mikä kaava?",
   saanto="variaatio"),

 T("maa7-valivaihe-kombinaatio-luku", "valivaihe", "7.5 Kombinatoriikka",
   "Kolmen hengen ryhmässä järjestyksellä ei ole merkitystä, joten lasketaan "
   "kombinaatio: $\\binom{10}{3} = \\frac{10!}{3! \\cdot 7!} = "
   "\\frac{10 \\cdot 9 \\cdot 8}{3 \\cdot 2 \\cdot 1} = 120$. Laskun voi "
   "lyhentää huomaamalla, että $\\frac{10!}{7!}$ supistuu tuloksi "
   "$10 \\cdot 9 \\cdot 8$ – koko kertomaa ei tarvitse laskea auki.",
   [oikea(kaava=r"\binom{10}{3} = \frac{10 \cdot 9 \cdot 8}{3 \cdot 2 \cdot 1} = 120"),
    vaara("Tämä on variaatio, joka laskee myös järjestykset. Jokainen ryhmä tulisi mukaan $3! = 6$ kertaa, joten tulos on kuusinkertainen.", kaava=r"(10)_3 = 10 \cdot 9 \cdot 8 = 720"),
    vaara("Potenssi sallisi saman henkilön valitsemisen useaan kertaan. Ryhmään kukin kuuluu vain kerran.", kaava=r"10^3 = 1000"),
    vaara("Tämä järjestäisi kaikki kymmenen henkilöä jonoon. Tehtävässä valitaan vain kolme.", kaava=r"10! = 3\,628\,800")],
   kysymys="Kymmenestä henkilöstä valitaan kolmen hengen ryhmä. Monellako tavalla?",
   saanto="kombinaatio"),

 T("maa7-valivaihe-variaatio-luku", "valivaihe", "7.5 Kombinatoriikka",
   "Kilpailussa sijoitukset ovat eri asemassa, joten järjestys merkitsee ja "
   "kyse on variaatiosta: $(8)_3 = 8 \\cdot 7 \\cdot 6 = 336$. Päättelyn voi "
   "tehdä myös suoraan: kultamitalille on kahdeksan ehdokasta, hopealle "
   "jäljelle jääneistä seitsemän ja pronssille kuusi.",
   [oikea(kaava=r"(8)_3 = 8 \cdot 7 \cdot 6 = 336"),
    vaara("Kombinaatio jättää järjestyksen huomiotta, jolloin kulta ja hopea eri henkilöillä laskettaisiin samaksi tulokseksi. Kilpailussa ne ovat eri asia.", kaava=r"\binom{8}{3} = 56"),
    vaara("Potenssi sallisi saman kilpailijan saada useamman mitalin. Jokainen saa korkeintaan yhden.", kaava=r"8^3 = 512"),
    vaara("Luvut on laskettu yhteen kertomisen sijaan. Peräkkäiset valinnat kerrotaan keskenään, koska jokainen ensimmäinen vaihtoehto voidaan yhdistää jokaiseen toiseen.", kaava=r"8 + 7 + 6 = 21")],
   kysymys="Kahdeksan kilpailijan joukosta jaetaan kulta, hopea ja pronssi. Monellako tavalla?",
   saanto="variaatio"),

 T("maa7-perustelu-jarjestys", "perustelu", "7.5 Kombinatoriikka",
   "Variaatio laskee valinnat järjestyksineen, kombinaatio ilman. Sama "
   "$k$:n alkion joukko voidaan järjestää $k!$ eri tavalla, ja variaatio "
   "laskee ne kaikki erikseen, kun taas kombinaatio laskee ne yhdeksi. Siksi "
   "variaatioita on tasan $k!$ kertaa enemmän, ja kaavoissa ero on juuri "
   "jakaja $k!$. Tämän ymmärtäminen auttaa valitsemaan oikean kaavan: riittää "
   "kysyä, tuottaako järjestyksen vaihtaminen eri lopputuloksen.",
   [oikea(teksti="Sama joukko voidaan järjestää $k!$ tavalla, ja variaatio laskee jokaisen järjestyksen erikseen."),
    vaara("Kumpikin valitsee alkiot ilman takaisinpanoa. Ero ei ole siinä, montako alkiota valitaan, vaan siinä lasketaanko järjestykset.", teksti="Variaatiossa alkioita valitaan enemmän kuin kombinaatiossa."),
    vaara("Takaisinpano ei liity kumpaankaan: molemmat olettavat, ettei samaa alkiota voi valita kahdesti. Takaisinpano johtaisi potenssiin $n^k$.", teksti="Variaatiossa sama alkio voidaan valita useasti."),
    vaara("Kombinaatio ei ole approksimaatio vaan tarkka luku. Molemmat kaavat antavat täsmällisen tuloksen omaan kysymykseensä.", teksti="Kombinaatio on likiarvo variaatiosta.")],
   kysymys="Miksi variaatioita on aina enemmän kuin kombinaatioita samoilla luvuilla $n$ ja $k$?",
   saanto="variaatio"),

 M("maa7-miten-ryhma", "7.5 Kombinatoriikka",
   "Kurssilla on 20 opiskelijaa. Kuinka monella tavalla heistä voidaan valita kolmen hengen ryhmä?",
   "Ensimmäinen kysymys on aina järjestys: muuttuuko lopputulos, jos samat "
   "kolme henkilöä valitaan eri järjestyksessä? Ryhmässä ei muutu – kyseessä "
   "on sama ryhmä – joten lasketaan kombinaatio $\\binom{20}{3} = "
   "\\frac{20 \\cdot 19 \\cdot 18}{3 \\cdot 2 \\cdot 1} = 1140$. Jos "
   "tehtävässä olisi kysytty puheenjohtajaa, sihteeriä ja rahastonhoitajaa, "
   "roolit tekisivät järjestyksestä merkitsevän ja vastaus olisi variaatio.",
   [oikea(teksti="Laske kombinaatioiden lukumäärä: valitaan 3 alkiota 20:stä ilman järjestystä."),
    vaara("Variaatio laskisi myös järjestykset, jolloin jokainen ryhmä tulisi mukaan $3! = 6$ kertaa ja tulos olisi $6840$ eikä $1140$.", teksti="Laske variaatioiden lukumäärä, koska valittavia on kolme."),
    vaara("Permutaatio järjestäisi kaikki 20 opiskelijaa jonoon. Tehtävässä valitaan vain kolme eikä loppuja järjestetä.", teksti="Laske permutaatioiden lukumäärä $20!$."),
    vaara("Potenssi vastaisi valintaa takaisinpanolla, jolloin sama henkilö voisi tulla valituksi kolmesti. Ryhmään kukin kuuluu kerran.", teksti="Laske $20^3$.")],
   saanto="kombinaatio"),

 # --- 7.6 Todennäköisyyden laskusäännöt ---------------------------------
 T("maa7-saanto-yhteenlasku", "laskusaanto", "7.6 Todennäköisyyden laskusäännöt",
   "Yhdiste $A \\cup B$ tarkoittaa, että ainakin toinen tapahtuu. Jos vain "
   "lasketaan $P(A) + P(B)$, leikkausalue tulee mukaan kahdesti – kerran "
   "kummankin tapahtuman osana. Siksi se vähennetään: $P(A \\cup B) = P(A) + "
   "P(B) - P(A \\cap B)$. Venn-kaaviossa tämän näkee suoraan: päällekkäinen "
   "alue on maalattu kahteen kertaan. Jos tapahtumat ovat erillisiä, "
   "leikkaus on tyhjä ja korjaustermi häviää.",
   [oikea(kaava=r"P(A) + P(B) - P(A \cap B)"),
    vaara("Ilman korjausta yhteinen osa lasketaan kahdesti, jolloin tulos on liian suuri – joskus jopa ykköstä suurempi, mikä paljastaa virheen heti.", kaava=r"P(A) + P(B)"),
    vaara("Tulo antaa leikkauksen todennäköisyyden riippumattomille tapahtumille, ei yhdistettä. Yhdiste on suurempi kuin kumpikaan osa, tulo pienempi.", kaava=r"P(A) \cdot P(B)"),
    vaara("Leikkaus vähennetään, koska se on laskettu kahdesti. Lisääminen tekisi virheestä vielä suuremman.", kaava=r"P(A) + P(B) + P(A \cap B)")],
   kysymys="Mikä on $P(A \\cup B)$?", saanto="yhteenlaskusaanto"),

 T("maa7-valivaihe-yhteenlasku-luku", "valivaihe", "7.6 Todennäköisyyden laskusäännöt",
   "Sijoitetaan yhteenlaskusääntöön: $P(A \\cup B) = 0{,}5 + 0{,}4 - 0{,}2 = "
   "0{,}7$. Leikkauksen vähentäminen on olennaista: ilman sitä tulos olisi "
   "$0{,}9$, mikä laskisi yhteisen osan kahdesti. Tuloksen järkevyyden voi "
   "tarkistaa siitä, että yhdisteen on oltava vähintään yhtä suuri kuin "
   "suurempi osista ($0{,}5$) ja korkeintaan yksi.",
   [oikea(kaava=r"P(A \cup B) = 0{,}5 + 0{,}4 - 0{,}2 = 0{,}7"),
    vaara("Leikkaus on jäänyt vähentämättä, jolloin yhteinen osa on laskettu kahdesti ja tulos on liian suuri.", kaava=r"0{,}5 + 0{,}4 = 0{,}9"),
    vaara("Tämä on leikkauksen todennäköisyys riippumattomille tapahtumille, mutta se on annettu tehtävässä eri arvona $0{,}2$ – tapahtumat eivät siis ole riippumattomia.", kaava=r"0{,}5 \cdot 0{,}4 = 0{,}2"),
    vaara("Leikkaus vähennetään kerran, ei kahdesti. Yhdisteen on oltava vähintään yhtä suuri kuin kumpikin osa erikseen.", kaava=r"0{,}5 + 0{,}4 - 2 \cdot 0{,}2 = 0{,}5")],
   kysymys="Olkoon $P(A) = 0{,}5$, $P(B) = 0{,}4$ ja $P(A \\cap B) = 0{,}2$. Mikä on $P(A \\cup B)$?",
   saanto="yhteenlaskusaanto"),

 T("maa7-perustelu-riippumattomuus", "perustelu", "7.6 Todennäköisyyden laskusäännöt",
   "Tulosääntö $P(A \\cap B) = P(A)P(B)$ pätee vain riippumattomille "
   "tapahtumille, eli silloin kun ensimmäisen toteutuminen ei muuta toisen "
   "todennäköisyyttä. Ilman takaisinpanoa nostettaessa ensimmäinen pallo "
   "poistuu pussista, jolloin sekä jäljellä olevien kokonaismäärä että "
   "suotuisien määrä muuttuvat – toisen noston todennäköisyys on siis eri "
   "riippuen siitä, mitä ensin nostettiin. Oikea työkalu on silloin "
   "ehdollinen todennäköisyys: $P(A \\cap B) = P(A) \\cdot P(B \\mid A)$.",
   [oikea(teksti="Tapahtumat eivät ole riippumattomia, koska nosto tehdään ilman takaisinpanoa."),
    vaara("Tulosääntö on täysin pätevä sääntö – se vain edellyttää riippumattomuutta. Ongelma on oletuksessa, ei säännössä.", teksti="Tulosääntö ei koske todennäköisyyksiä."),
    vaara("Erillisyys tarkoittaa, etteivät tapahtumat voi sattua yhtä aikaa. Tässä molemmat nostot tapahtuvat varmasti, joten ne eivät ole erillisiä.", teksti="Tapahtumat ovat erillisiä."),
    vaara("Alkeistapaukset ovat kyllä yhtä todennäköisiä: jokainen pallo on yhtä todennäköinen nostaa. Ongelma on nostojen välisessä riippuvuudessa.", teksti="Alkeistapaukset eivät ole yhtä todennäköisiä.")],
   kysymys="Miksi $P(A \\cap B) = P(A)P(B)$ ei päde, kun pussista nostetaan kaksi palloa ilman takaisinpanoa?",
   saanto="tulosaanto"),

 T("maa7-ehto-ehdollinen", "maarittelyehto", "7.6 Todennäköisyyden laskusäännöt",
   "Ehdollisessa todennäköisyydessä $P(A \\mid B) = \\frac{P(A \\cap B)}{P(B)}$ "
   "jaetaan ehdon todennäköisyydellä, joten se ei saa olla nolla. Tällä on "
   "myös merkitys: $P(B) = 0$ tarkoittaisi, ettei $B$ voi tapahtua, jolloin "
   "kysymys ”mikä on $A$:n todennäköisyys, kun $B$ on tapahtunut” ei "
   "tarkoittaisi mitään. Jakolaskun este ja asian mielekkyys loppuvat siis "
   "samassa kohdassa.",
   [oikea(kaava=r"P(B) > 0"),
    vaara("Tapahtuman $A$ todennäköisyys saa olla nolla. Silloin myös leikkaus on nolla ja ehdollinen todennäköisyys on nolla – täysin kelvollinen tulos.", kaava=r"P(A) > 0"),
    vaara("Leikkaus saa olla tyhjä. Silloin $A$ ja $B$ eivät voi sattua yhdessä ja $P(A \\mid B) = 0$, mikä on mielekäs vastaus.", kaava=r"P(A \cap B) > 0"),
    vaara("Riippumattomuutta ei vaadita – päinvastoin, ehdollista todennäköisyyttä tarvitaan nimenomaan silloin kun tapahtumat ovat riippuvia. Riippumattomilla $P(A \\mid B) = P(A)$.", kaava=r"P(A \cap B) = P(A)P(B)")],
   kysymys="Millä ehdolla $P(A \\mid B) = \\frac{P(A \\cap B)}{P(B)}$ on määritelty?", saanto="ehdollinen-tn"),

 M("maa7-miten-nostot", "7.6 Todennäköisyyden laskusäännöt",
   "Pussissa on 5 punaista ja 3 sinistä palloa. Nostetaan kaksi palloa ilman takaisinpanoa. Mikä on todennäköisyys, että molemmat ovat punaisia?",
   "Ilman takaisinpanoa nostot ovat riippuvia, joten tulosääntöä ei voi "
   "käyttää sellaisenaan. Oikea muoto on $P(A \\cap B) = P(A) \\cdot "
   "P(B \\mid A)$: ensimmäisen noston todennäköisyys on $\\frac{5}{8}$, ja "
   "sen jälkeen pussissa on $7$ palloa joista $4$ punaista, joten toinen "
   "nosto on $\\frac{4}{7}$. Tulos on $\\frac{5}{8} \\cdot \\frac{4}{7} = "
   "\\frac{5}{14}$. Huomaa, että sekä osoittaja että nimittäjä pienenivät "
   "yhdellä – juuri tämä tekee tapahtumista riippuvia.",
   [oikea(teksti="Kerro ensimmäisen noston todennäköisyys toisen ehdollisella todennäköisyydellä, jossa pussin sisältö on muuttunut."),
    vaara("Tämä olettaisi nostot riippumattomiksi, mikä pätisi vain takaisinpanolla. Tulos $\\frac{25}{64}$ olisi liian suuri, koska punaisia on toisella nostolla suhteessa vähemmän.", teksti="Kerro $\\frac{5}{8} \\cdot \\frac{5}{8}$, koska kummallakin nostolla on sama todennäköisyys."),
    vaara("Yhteenlaskusääntö koskee yhdistettä eli tapausta ”ainakin toinen”. Tässä kysytään molempia yhtä aikaa, mikä on leikkaus.", teksti="Laske $P(A) + P(B) - P(A \\cap B)$."),
    vaara("Vastatapahtuma ”ei kumpikaan punainen” ei ole sama kuin ”molemmat punaisia” käännettynä: väliin jää tapaus, jossa toinen on punainen ja toinen sininen.", teksti="Laske vastatapahtuman todennäköisyys ja vähennä ykkösestä.")],
   saanto="tulosaanto"),
]

TEHTAVAT += [
 # --- 7.7 Diskreetti jakauma ja odotusarvo ------------------------------
 T("maa7-saanto-odotusarvo", "laskusaanto", "7.7 Diskreetti jakauma ja odotusarvo",
   "Odotusarvo on todennäköisyyksillä painotettu keskiarvo: jokainen arvo "
   "kerrotaan sen todennäköisyydellä ja tulot lasketaan yhteen, "
   "$E(X) = \\sum p_i x_i$. Se kuvaa pitkän ajan keskiarvoa: jos koe "
   "toistetaan tuhansia kertoja, havaintojen keskiarvo lähestyy odotusarvoa. "
   "Painotus on olennainen – tavallinen keskiarvo olettaisi kaikki arvot yhtä "
   "todennäköisiksi.",
   [oikea(kaava=r"E(X) = \sum_{i=1}^{n} p_i x_i"),
    vaara("Tämä on arvojen tavallinen keskiarvo, joka olettaa kaikki yhtä todennäköisiksi. Painotettu arpajaisvoitto olisi aivan eri luku kuin voittojen keskiarvo.", kaava=r"E(X) = \frac{\sum x_i}{n}"),
    vaara("Todennäköisyyksien summa on aina $1$, joten tämä antaisi pelkän arvojen summan riippumatta jakaumasta.", kaava=r"E(X) = \sum x_i \cdot \sum p_i"),
    vaara("Jako todennäköisyyksien summalla on turhaa, koska summa on $1$. Lisäksi osoittajasta puuttuu painotus.", kaava=r"E(X) = \frac{\sum x_i}{\sum p_i}")],
   kysymys="Millä lasketaan diskreetin satunnaismuuttujan odotusarvo?",
   saanto="odotusarvo"),

 T("maa7-valivaihe-odotusarvo-luku", "valivaihe", "7.7 Diskreetti jakauma ja odotusarvo",
   "Kerrotaan jokainen arvo todennäköisyydellään ja lasketaan yhteen: "
   "$0 \\cdot 0{,}2 + 1 \\cdot 0{,}5 + 2 \\cdot 0{,}3 = 0 + 0{,}5 + 0{,}6 = "
   "1{,}1$. Odotusarvo ei ole mikään mahdollisista arvoista, eikä sen "
   "tarvitsekaan olla – se on pitkän ajan keskiarvo. Tarkista aina ensin, "
   "että todennäköisyydet summautuvat ykköseen: $0{,}2+0{,}5+0{,}3 = 1$.",
   [oikea(kaava=r"E(X) = 0 \cdot 0{,}2 + 1 \cdot 0{,}5 + 2 \cdot 0{,}3 = 1{,}1"),
    vaara("Tämä on arvojen keskiarvo ilman painotusta. Se olisi oikein vain jos kaikki arvot olisivat yhtä todennäköisiä eli todennäköisyydet olisivat kaikki $\\frac{1}{3}$.", kaava=r"E(X) = \frac{0+1+2}{3} = 1"),
    vaara("Todennäköisyydet on laskettu yhteen arvojen sijaan. Summa on aina $1$, joten tämä ei riipu arvoista lainkaan.", kaava=r"E(X) = 0{,}2+0{,}5+0{,}3 = 1"),
    vaara("Arvot ja todennäköisyydet menivät ristiin: arvo kerrotaan omalla todennäköisyydellään, ei toisen arvon todennäköisyydellä.", kaava=r"E(X) = 0 \cdot 0{,}3 + 1 \cdot 0{,}5 + 2 \cdot 0{,}2 = 0{,}9")],
   kysymys="Satunnaismuuttuja saa arvot $0$, $1$ ja $2$ todennäköisyyksillä $0{,}2$, $0{,}5$ ja $0{,}3$. Mikä on odotusarvo?",
   saanto="odotusarvo"),

 T("maa7-ehto-jakauma-summa", "maarittelyehto", "7.7 Diskreetti jakauma ja odotusarvo",
   "Todennäköisyysjakaumassa luetellaan kaikki mahdolliset arvot, joten "
   "jonkin niistä on varmasti toteuduttava. Siksi todennäköisyyksien summan "
   "on oltava tasan $1$. Tämä on nopein tarkistus jakaumatehtävissä: jos "
   "summa ei ole yksi, joko jokin arvo puuttuu tai laskussa on virhe. Ehtoa "
   "käytetään myös toisin päin – tuntematon todennäköisyys ratkaistaan "
   "siitä, että summan on oltava yksi.",
   [oikea(kaava=r"p_1 + p_2 + \ldots + p_n = 1"),
    vaara("Summa on tasan yksi, ei korkeintaan. Jos se jäisi alle, osa todennäköisyysmassasta olisi kadonnut eikä jakauma kattaisi kaikkia tapauksia.", kaava=r"p_1 + p_2 + \ldots + p_n \leq 1"),
    vaara("Todennäköisyyksien ei tarvitse olla yhtä suuria. Epätasainen jakauma on täysin kelvollinen – esimerkiksi painotettu noppa.", kaava=r"p_1 = p_2 = \ldots = p_n"),
    vaara("Tulo ei kerro mitään jakauman kelvollisuudesta. Jos yksikin todennäköisyys on nolla, tulo on nolla, vaikka jakauma olisi kunnossa.", kaava=r"p_1 \cdot p_2 \cdot \ldots \cdot p_n = 1")],
   kysymys="Mikä ehto diskreetin todennäköisyysjakauman on täytettävä?",
   saanto="tn-jakauma"),

 T("maa7-valivaihe-puuttuva-tn", "valivaihe", "7.7 Diskreetti jakauma ja odotusarvo",
   "Koska todennäköisyyksien summan on oltava tasan $1$, puuttuva arvo "
   "saadaan vähentämällä: $p = 1 - (0{,}3 + 0{,}25 + 0{,}15) = 1 - 0{,}7 = "
   "0{,}3$. Tätä käytetään jatkuvasti jakaumatehtävissä, ja tulos kannattaa "
   "tarkistaa laskemalla kaikki yhteen – summan on oltava yksi.",
   [oikea(kaava=r"p = 1 - (0{,}3 + 0{,}25 + 0{,}15) = 0{,}3"),
    vaara("Tämä on tunnettujen todennäköisyyksien summa, ei puuttuva arvo. Se on vähennettävä ykkösestä.", kaava=r"p = 0{,}3 + 0{,}25 + 0{,}15 = 0{,}7"),
    vaara("Arvoja ei jaeta tasan. Puuttuva todennäköisyys määräytyy siitä, paljonko ykkösestä jää jäljelle, ei arvojen lukumäärästä.", kaava=r"p = \frac{1}{4} = 0{,}25"),
    vaara("Vähennys on tehty väärinpäin, jolloin tulos on negatiivinen. Todennäköisyys ei voi olla nollaa pienempi.", kaava=r"p = 0{,}7 - 1 = -0{,}3")],
   kysymys="Jakauman kolme todennäköisyyttä ovat $0{,}3$, $0{,}25$ ja $0{,}15$. Mikä on neljäs?",
   saanto="tn-jakauma"),

 T("maa7-perustelu-odotusarvo-tulkinta", "perustelu", "7.7 Diskreetti jakauma ja odotusarvo",
   "Odotusarvo on painotettu keskiarvo, ja keskiarvon ei tarvitse olla mikään "
   "havaituista arvoista – samoin kuin suomalaisen perheen keskimääräinen "
   "lapsiluku voi olla $1{,}8$, vaikka kenelläkään ei ole $0{,}8$ lasta. "
   "Odotusarvo kuvaa sitä, mihin tulosten keskiarvo asettuu pitkällä "
   "aikavälillä, ei sitä mitä yksittäisellä kerralla tapahtuu. Nopanheiton "
   "odotusarvo on $3{,}5$, vaikka nopassa ei ole sellaista silmälukua.",
   [oikea(teksti="Odotusarvo on painotettu keskiarvo, eikä keskiarvon tarvitse kuulua mahdollisiin arvoihin."),
    vaara("Laskussa ei ole virhettä. Odotusarvo on määritelmänsä mukaan painotettu summa, ja se voi hyvin osua mahdollisten arvojen väliin.", teksti="Laskussa on virhe, koska odotusarvon on oltava mahdollinen arvo."),
    vaara("Pyöristäminen hävittäisi tietoa eikä ole oikein. Odotusarvo ilmoitetaan sellaisenaan, koska juuri desimaalit kertovat painotuksesta.", teksti="Tulos on pyöristettävä lähimpään mahdolliseen arvoon."),
    vaara("Jakauma voi olla täysin kelvollinen. Odotusarvon osuminen arvojen väliin on tavallista, ei merkki viallisesta jakaumasta.", teksti="Jakauma on määritelty väärin.")],
   kysymys="Odotusarvoksi saadaan $1{,}1$, vaikka satunnaismuuttuja saa vain arvoja $0$, $1$ ja $2$. Mitä tästä pitäisi päätellä?",
   saanto="odotusarvo"),

 M("maa7-miten-peli", "7.7 Diskreetti jakauma ja odotusarvo",
   "Pelissä maksetaan 2 euroa osallistumisesta. Voitto on 10 euroa todennäköisyydellä 0,15 ja muuten ei mitään. Kannattaako peliä pelata?",
   "Kysymys ratkaistaan odotusarvolla. Voiton odotusarvo on "
   "$10 \\cdot 0{,}15 + 0 \\cdot 0{,}85 = 1{,}50$ euroa, ja osallistuminen "
   "maksaa $2$ euroa. Nettotulos on siis $1{,}50 - 2 = -0{,}50$ euroa "
   "pelikertaa kohti, joten pitkällä aikavälillä peli on tappiollinen. "
   "Odotusarvo ei kerro mitään yksittäisestä kerrasta – yhdellä pelillä voi "
   "hyvin voittaa – vaan siitä, mihin keskiarvo asettuu monen kerran jälkeen.",
   [oikea(teksti="Laske voiton odotusarvo ja vertaa sitä osallistumismaksuun."),
    vaara("Pelkkä voittosumma ei kerro kannattavuudesta, koska se toteutuu vain joskus. Painotus todennäköisyydellä on välttämätön.", teksti="Vertaa voittosummaa 10 euroa osallistumismaksuun 2 euroa."),
    vaara("Voittotodennäköisyys yksin ei riitä: pieni todennäköisyys voi silti kannattaa, jos voitto on tarpeeksi suuri. Molemmat on yhdistettävä.", teksti="Vertaa voittotodennäköisyyttä 0,15 lukuun 0,5."),
    vaara("Vastatapahtuma kertoo häviön todennäköisyyden $0{,}85$, mutta ei sitä paljonko rahaa liikkuu. Kannattavuus ratkeaa euroissa, ei todennäköisyyksissä.", teksti="Laske vastatapahtuman todennäköisyys ja päättele siitä.")],
   saanto="odotusarvo"),

 # --- 7.8 Binomijakauma --------------------------------------------------
 T("maa7-saanto-binomi", "laskusaanto", "7.8 Binomijakauma",
   "Binomitodennäköisyys koostuu kolmesta osasta. Potenssi $p^k$ on "
   "todennäköisyys, että $k$ tiettyä toistoa onnistuu, ja $(1-p)^{n-k}$ se, "
   "että loput epäonnistuvat. Kerroin $\\binom{n}{k}$ kertoo, monessako eri "
   "kohdassa onnistumiset voivat sijaita – ilman sitä laskettaisiin vain yksi "
   "mahdollinen järjestys. Siksi kaava on $P(X=k) = \\binom{n}{k} p^k "
   "(1-p)^{n-k}$.",
   [oikea(kaava=r"P(X=k) = \binom{n}{k} p^k (1-p)^{n-k}"),
    vaara("Kombinaatiokerroin puuttuu, joten tämä laskee vain yhden järjestyksen – esimerkiksi että juuri kaksi ensimmäistä onnistuvat. Onnistumiset voivat osua mihin tahansa kohtaan.", kaava=r"p^k (1-p)^{n-k}"),
    vaara("Epäonnistumisen todennäköisyys on $1-p$, ei $p$. Tällä kaavalla sekä onnistumiset että epäonnistumiset saisivat saman todennäköisyyden.", kaava=r"\binom{n}{k} p^k p^{n-k}"),
    vaara("Eksponentit ovat vaihtaneet paikkaa: onnistumisia on $k$ ja epäonnistumisia $n-k$, joten potenssit kuuluvat näin päin.", kaava=r"\binom{n}{k} p^{n-k} (1-p)^k")],
   kysymys="Mikä on binomijakauman pistetodennäköisyys $P(X=k)$?",
   saanto="binomijakauma"),

 T("maa7-valivaihe-binomi", "valivaihe", "7.8 Binomijakauma",
   "Tunnistetaan luvut: toistoja $n = 5$, onnistumisia $k = 2$ ja "
   "onnistumisen todennäköisyys $p = \\frac{1}{6}$. Sijoitus antaa "
   "$\\binom{5}{2} \\left(\\frac{1}{6}\\right)^2 \\left(\\frac{5}{6}\\right)^3$. "
   "Kerroin $\\binom{5}{2} = 10$ tulee siitä, että kaksi kuutosta voi osua "
   "kymmeneen eri heittoparin kohtaan. Epäonnistumisen todennäköisyys on "
   "$\\frac{5}{6}$ ja niitä on $5-2 = 3$ kappaletta.",
   [oikea(kaava=r"\binom{5}{2} \left( \frac{1}{6} \right)^2 \left( \frac{5}{6} \right)^3"),
    vaara("Kombinaatiokerroin puuttuu. Tämä laskisi vain todennäköisyyden, että kuutoset osuvat juuri tiettyihin kahteen heittoon – tulos on kymmenesosa oikeasta.", kaava=r"\left( \frac{1}{6} \right)^2 \left( \frac{5}{6} \right)^3"),
    vaara("Eksponentit ovat vaihtaneet paikkaa. Kuutosia halutaan kaksi ja muita kolme, joten potenssit kuuluvat toisin päin.", kaava=r"\binom{5}{2} \left( \frac{1}{6} \right)^3 \left( \frac{5}{6} \right)^2"),
    vaara("Epäonnistumisen osuus puuttuu kokonaan. Kolmen muun heiton on osuttava johonkin muuhun kuin kuutoseen, mikä ei ole varmaa vaan todennäköisyydeltään $\\frac{5}{6}$ kukin.", kaava=r"\binom{5}{2} \left( \frac{1}{6} \right)^5")],
   kysymys="Noppaa heitetään 5 kertaa. Mikä on todennäköisyys saada täsmälleen 2 kuutosta?",
   saanto="binomijakauma"),

 T("maa7-valivaihe-binomi-odotusarvo", "valivaihe", "7.8 Binomijakauma",
   "Binomijakauman odotusarvo on $\\mu = np = 40 \\cdot 0{,}25 = 10$. Kaava "
   "on intuitiivinen: jos neljäsosa onnistuu ja yrityksiä on neljäkymmentä, "
   "onnistumisia tulee keskimäärin kymmenen. Kaavaa ei tarvitse johtaa "
   "summaamalla koko jakaumaa – binomille se on aina tämä yksinkertainen tulo.",
   [oikea(kaava=r"\mu = np = 40 \cdot 0{,}25 = 10"),
    vaara("Tämä on keskihajonnan kaavan osa, ei odotusarvo. Keskihajonta on $\\sqrt{np(1-p)} = \\sqrt{7{,}5} \\approx 2{,}7$.", kaava=r"\mu = \sqrt{40 \cdot 0{,}25 \cdot 0{,}75}"),
    vaara("Jakaminen antaisi $160$, mikä on suurempi kuin toistojen määrä. Onnistumisia ei voi olla enempää kuin yrityksiä.", kaava=r"\mu = \frac{40}{0{,}25} = 160"),
    vaara("Luvut on laskettu yhteen kertomisen sijaan. Odotusarvo on osuus toistoista, joten kyse on kertolaskusta.", kaava=r"\mu = 40 + 0{,}25")],
   kysymys="Binomijakaumassa $n = 40$ ja $p = 0{,}25$. Mikä on odotusarvo?",
   saanto="binomi-odotusarvo"),

 T("maa7-ehto-binomi", "maarittelyehto", "7.8 Binomijakauma",
   "Binomijakauma vaatii neljä asiaa: toistojen määrä on etukäteen kiinteä, "
   "toistot ovat riippumattomia, jokaisella on kaksi tulosvaihtoehtoa ja "
   "onnistumisen todennäköisyys on joka kerta sama. Riippumattomuus on se, "
   "joka kokeessa useimmin pettää: nostot ilman takaisinpanoa eivät täytä "
   "sitä, koska pussin sisältö muuttuu joka nostolla ja $p$ vaihtuu matkan "
   "varrella.",
   [oikea(teksti="Toistot ovat riippumattomia ja onnistumisen todennäköisyys on joka kerta sama."),
    vaara("Toistojen määrän ei tarvitse olla suuri. Binomijakauma toimii yhtä hyvin kolmella kuin kolmellasadalla toistolla.", teksti="Toistoja on riittävän monta."),
    vaara("Onnistumisen todennäköisyys saa olla mikä tahansa välillä $0$ ja $1$. Se ei tarvitse olla puolet – esimerkiksi nopan kuutonen on $\\frac{1}{6}$.", teksti="Onnistumisen todennäköisyys on $0{,}5$."),
    vaara("Onnistumisten määrä $k$ on se, mitä lasketaan – sitä ei tiedetä etukäteen. Kiinteä on toistojen määrä $n$.", teksti="Onnistumisten määrä tiedetään etukäteen.")],
   kysymys="Mitä binomijakauman käyttö edellyttää toistoilta?",
   saanto="binomijakauma"),

 M("maa7-miten-binomi-valinta", "7.8 Binomijakauma",
   "Laatikossa on 100 osaa, joista 8 on viallisia. Poimitaan 5 osaa ilman takaisinpanoa. Voiko todennäköisyyden laskea binomijakaumalla?",
   "Binomijakauma edellyttää, että onnistumisen todennäköisyys on joka "
   "toistolla sama. Ilman takaisinpanoa se ei päde tarkasti: ensimmäisellä "
   "poiminnalla viallisen todennäköisyys on $\\frac{8}{100}$, toisella jo "
   "$\\frac{8}{99}$ tai $\\frac{7}{99}$ riippuen edellisestä. Tarkka laskenta "
   "vaatisi hypergeometrisen jakauman. Käytännössä binomi kelpaa hyväksi "
   "likiarvoksi, koska otos $5$ on pieni suhteessa joukkoon $100$ – "
   "todennäköisyys muuttuu matkan varrella vain vähän. Olennaista on tietää, "
   "että kyse on approksimaatiosta eikä tarkasta tuloksesta.",
   [oikea(teksti="Vain likimäärin: todennäköisyys muuttuu poiminnoittain, mutta pieni otos suuresta joukosta tekee virheestä vähäisen."),
    vaara("Ilman takaisinpanoa toistot eivät ole riippumattomia eikä $p$ pysy samana, joten binomijakauman ehdot eivät täyty tarkasti.", teksti="Kyllä, koska poimintoja on kiinteä määrä ja tuloksia kaksi."),
    vaara("Ehtojen rikkoutuminen ei tee laskennasta mahdotonta. Binomi on tässä käyttökelpoinen likiarvo, ja tarkan tuloksen antaa hypergeometrinen jakauma.", teksti="Ei lainkaan, koska nostot eivät ole riippumattomia."),
    vaara("Otoskoko vaikuttaa approksimaation tarkkuuteen, mutta pieni otos tekee siitä paremman eikä huonomman. Suurella otoksella virhe kasvaisi.", teksti="Ei, koska otos on liian pieni luotettavaan tulokseen.")],
   saanto="binomijakauma"),
]
