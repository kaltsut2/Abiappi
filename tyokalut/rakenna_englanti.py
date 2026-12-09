#!/usr/bin/env python3
"""Muuntaa lahde/englanti.txt -> englanti.json (sama lukurakenne kuin ruotsissa).

Lahteen muoto on se, jonka tyokalut/yo-sanaston-keruu.md maarittelee:

  1 Verbit                               luvun otsikko
  1.1 Ajattelu ja mielipide              alaluku
  Valiotsikko                            lyhyt rivi ilman erotinta
  assume  –  olettaa ★                   sana, erotin = kaksi valilyontia,
                                         ajatusviiva, kaksi valilyontia
  go, went, gone  (epasaann.)  –  mennä  taivutusmuodot pilkuilla, luokka suluissa
  depend on  –  riippua jostakin         fraasiverbi tai rektio kokonaisena
  <sisennys> We assume … = Oletamme …    esimerkki
  <sisennys> Koevuodet: K2021, S2023     huomio (myos Esiintymia, Vrt., Huom.)

Ruotsista poiketen: ei sukua, taivutus vain kun se on epasaannollinen, ja
luku 6 on prepositiot ja fraasiverbit.
"""
import json
import re
import sys
from pathlib import Path

JUURI = Path(__file__).resolve().parent.parent
LAHDE = JUURI / "lahde" / "englanti.txt"
KOHDE = JUURI / "englanti.json"

OTSIKKO = "Englannin sanasto"
ALAOTSIKKO = "Ylioppilaskokeissa toistuva sanasto – sanaluokittain ja aihepiireittäin"

EROTIN = "  –  "          # kaksi valilyontia, ajatusviiva, kaksi valilyontia
YO_MERKKI = "★"
VALIOTSIKON_RAJA = 60     # tata pidempi rivi ilman erotinta on kappale, ei otsikko

# Luvun numero kertoo sanaluokan, kun luokkamerkintaa ei ole.
LUVUN_SANALUOKKA = {1: "verbi", 2: "substantiivi", 3: "adjektiivi",
                    4: "ilmaus", 5: "ilmaus", 6: "prepositio",
                    7: "sidosteisuus", 8: "synonyymi", 9: "ilmaus"}

VERBILUOKAT = {"epäsäänn.", "epäsäänn. verbi", "säänn.", "verbi"}
ADJLUOKAT = {"adj.", "adj. (epäsäänn.)", "part.", "taipumaton"}
ADVLUOKAT = {"adv."}
SUBSTLUOKAT = {"subst.", "mon.", "epäsäänn. mon."}
ILMAUSLUOKAT = {"idiomi", "sanonta", "fraasi"}
# Sidossana on sidosteisuutta riippumatta siita, mista lista se tulee.
SIDESANALUOKAT = {"konnektori", "sidesana", "konjunktio"}
FRAASIVERBI = "fraasiverbi"

# Partikkelit ja prepositiot, jotka voivat olla fraasiverbin tai rektion osa.
PARTIKKELIT = {
    "about", "across", "after", "against", "along", "among", "around", "at",
    "away", "back", "between", "by", "down", "for", "forward", "from", "in",
    "into", "of", "off", "on", "onto", "out", "over", "round", "through", "to",
    "together", "towards", "under", "up", "upon", "with", "within", "without",
    # "than" ei ole prepositio, mutta se esiintyy rektion vaihtoehtona:
    # "different from/to/than".
    "than",
}

# Naista voi alkaa rektio keskella ilmausta ("accuse sb of sth"). Mukana eivat
# ole puhtaat adverbipartikkelit (back, up, out), jotka eivat ota taydennysta:
# muuten "think back to" antaisi rektioksi "back".
PREPOSITIOT = (PARTIKKELIT - {"away", "back", "down", "forward", "out", "round",
                              "together", "up"}) | {"as"}

# Paikanpitajat, jotka merkitsevat taydennysta: "accuse sb of sth".
PAIKANPITAJAT = {"sb", "sth", "sb's", "sth's", "oneself", "somebody", "something"}

# Sisennetyt rivit, jotka alkavat naista, ovat huomioita eivatka esimerkkeja.
HUOMION_ALUT = ("Koevuodet", "Esiintymiä", "Esiintymia", "Vrt.", "Huom.",
                "Huomaa", "Muistisääntö", "Sääntö", "Vastakohtapari")

# Kallen omat prepositiolistat. Avain on alaluvun otsikko ilman numeroa.
KOULUN_LISTAT = {
    "substantiivi + prepositio": "rektio",
    "verbi + prepositio": "rektio",
    "adjektiivi + prepositio": "rektio",
    "prepositioilmaukset": "prepositioilmaus",
}

varoitukset = []


def jaa_pilkuilla(teksti):
    """Jakaa pilkuista ja puolipisteista, mutta ei sulkeiden sisalta."""
    osat, nyk, syvyys = [], [], 0
    for merkki in teksti:
        if merkki == "(":
            syvyys += 1
        elif merkki == ")":
            syvyys = max(0, syvyys - 1)
        if merkki in ",;" and syvyys == 0:
            osat.append("".join(nyk).strip())
            nyk = []
        else:
            nyk.append(merkki)
    osat.append("".join(nyk).strip())
    return [o for o in osat if o]


# Suomennoksen pilkku ei aina erota kahta merkitysta: "sen sijaan, etta" on
# yksi ilmaus. Tunnistus on tarkka eika yleinen – "koska, kun kerran" on
# aidosti kaksi merkitysta, joten vain paljas sidesana liitetaan takaisin.
JATKOSANAT = re.compile(r"^(että|jotta|mutta|vaan|kuin)(\s*…)?$")


def yhdista_sidesanat(osat):
    tulos = []
    for osa in osat:
        if tulos and JATKOSANAT.match(osa):
            tulos[-1] = tulos[-1] + ", " + osa
        else:
            tulos.append(osa)
    return tulos


def irrota_loppusulut(teksti):
    """Palauttaa (teksti ilman loppusulkuja, sulkujen sisalto tai None)."""
    teksti = teksti.rstrip()
    if not teksti.endswith(")"):
        return teksti, None
    syvyys = 0
    for i in range(len(teksti) - 1, -1, -1):
        if teksti[i] == ")":
            syvyys += 1
        elif teksti[i] == "(":
            syvyys -= 1
            if syvyys == 0:
                return teksti[:i].rstrip(), teksti[i + 1:-1].strip()
    return teksti, None


def erota_luokka(raaka):
    """Erottaa lopun suluista luokkamerkinnan. Taivutusmuodot jaavat sanaan."""
    runko, sulut = irrota_loppusulut(raaka)
    if sulut is None:
        return raaka.strip(), None
    if sulut in {"–", "-", ""}:
        return runko, None
    # (went, gone) on taivutus, ei luokka.
    if "," in sulut:
        return raaka.strip(), None
    return runko, sulut


def tee_tunnus(sana, kaytetyt):
    perus = re.sub(r"[^0-9a-z]+", "-", sana.lower()).strip("-") or "sana"
    tunnus, n = perus, 2
    while tunnus in kaytetyt:
        tunnus = f"{perus}-{n}"
        n += 1
    kaytetyt.add(tunnus)
    return tunnus


def jaa_muodot(raaka, luku_nro=0):
    """Palauttaa (perusmuoto, [taivutusmuodot]).

    Taivutus merkitaan vain epasaannollisille: go, went, gone.
    """
    teksti = raaka.strip()
    if "→" in teksti or "↔" in teksti:
        return teksti, []
    # Luku 7 on kokonaisia ilmauksia, joissa pilkku kuuluu ilmaukseen
    # ("granted, …", "take, for example, …") eika erota taivutusmuotoja.
    if luku_nro in (4, 7):
        return teksti, []
    osat = jaa_pilkuilla(teksti)
    return osat[0], osat[1:]


def kaikki_joukossa(merkinta, joukko):
    """Onko "at/with" kokonaan joukossa? Vaihtoehdot erotetaan kauttaviivalla."""
    palat = merkinta.split("/")
    return bool(palat) and all(pala in joukko for pala in palat)


def poimi_partikkeli(perusmuoto, luku_nro=0):
    """Fraasiverbin tai rektion partikkeli: depend on -> "on"."""
    runko, sulut = irrota_loppusulut(perusmuoto)
    if sulut is not None:
        palat = [p.strip() for p in re.split(r"[/,]", sulut)]
        if palat and all(p in PARTIKKELIT for p in palat):
            return runko, "/".join(palat)
    osat = perusmuoto.split()
    if len(osat) < 2 or osat[0] in PARTIKKELIT:
        return perusmuoto, None
    # Viimeinen sana voi olla vaihtoehtoja: "anger at/with". Kaikkien
    # vaihtoehtojen on oltava partikkeleita, jotta koko merkinta kelpaa.
    if kaikki_joukossa(osat[-1], PARTIKKELIT):
        return perusmuoto, osat[-1]
    # Luvussa 6 rektio voi olla keskella: "accuse sb of sth" -> "of".
    # Ensimmainen prepositio on se, jonka ymparille aukko rakennetaan; muut
    # jaavat nakyviin, joten tehtava pysyy yksiselitteisena.
    if luku_nro == 6:
        for osa in osat[1:]:
            if kaikki_joukossa(osa, PREPOSITIOT):
                return perusmuoto, osa
    return perusmuoto, None


def paattele_sanaluokka(luokka, ctx):
    # Luku 8 ennen luokkamerkintoja: siella luokka kertoo mika sana on
    # ("verbi", "adj."), mutta opeteltava asia on synonyymipari, ei sanaluokka.
    # Jos tama olisi alempana, (verbi)-merkinta kaappaisi sanaluokan.
    if ctx["luku_nro"] == 8:
        return "synonyymi"
    if luokka == FRAASIVERBI or luokka in VERBILUOKAT:
        return "verbi"
    if luokka in ADVLUOKAT:
        return "adverbi"
    if luokka in ADJLUOKAT:
        return "adjektiivi"
    if luokka in SUBSTLUOKAT:
        return "substantiivi"
    if luokka in ILMAUSLUOKAT:
        return "ilmaus"
    if luokka in SIDESANALUOKAT:
        return "sidosteisuus"
    otsikko = (ctx["alaluku"] or "").lower()
    # Koulun rektiolistat pidetaan omana sanaluokkanaan. Muuten niiden
    # substantiivit ja verbit sekoittuisivat yo-sanaston joukkoon
    # sanaluokkasuodattimessa, varilegendassa ja muototehtavissa.
    #
    # Tasmays on tasmallinen eika osittainen: yo-sanaston oma alaluku
    # "Prepositiot ja prepositioilmaukset" ei saa osua tahan.
    nimi = re.sub(r"^\d+\.\d+\s+", "", otsikko).strip()
    if nimi in KOULUN_LISTAT:
        return KOULUN_LISTAT[nimi]
    # Luku 7 on kokonaan koulun sidosteisuuslista – oma lajinsa, ei sanaluokka.
    if ctx["luku_nro"] == 7:
        return "sidosteisuus"
    # Jarjestys ratkaisee. "adverbit" sisaltaa merkkijonon "verbi", joten
    # adverbi on tutkittava ensin; sama koskee fraasiverbia. "prepositio" on
    # viimeisena, jotta "Verbi + prepositio" luokittuu verbiksi.
    for avain, arvo in (("adverbi", "adverbi"), ("fraasiverbi", "verbi"),
                        ("substantiivi", "substantiivi"), ("adjektiivi", "adjektiivi"),
                        ("verbi", "verbi"), ("prepositio", "prepositio")):
        if avain in otsikko:
            return arvo
    return LUVUN_SANALUOKKA.get(ctx["luku_nro"], "ilmaus")


def jasenna_esimerkki(rivi):
    palat = rivi.split(" / ") if " / " in rivi else [rivi]
    if not all(" = " in p for p in palat):
        palat = [rivi]
    tulos = []
    for pala in palat:
        if " = " in pala:
            en, fi = pala.split(" = ", 1)
            tulos.append({"en": en.strip(), "fi": fi.strip()})
        else:
            tulos.append({"en": pala.strip(), "fi": None})
    return tulos


def irrota_yo(teksti):
    siisti = teksti.rstrip()
    if siisti.endswith(YO_MERKKI):
        return siisti[:-len(YO_MERKKI)].rstrip(), True
    return teksti, False


def tee_sana(englanti_raaka, luokka, suomi_raaka, ctx, kaytetyt):
    perusmuoto, taivutus = jaa_muodot(englanti_raaka, ctx["luku_nro"])
    # Luvun 6 verbilistat on kirjoitettu infinitiivin kanssa ("to depend on").
    # Infinitiivin merkki ei kuulu rektioon, joten se riisutaan tassa – niin
    # listan voi liittaa lahteeseen sellaisenaan.
    #
    # Ehto "jaljelle jaa viela prepositio" erottaa verbin prepositioilmauksesta:
    # "to depend on" -> "depend on", mutta "to my mind" jaa ennalleen.
    if ctx["luku_nro"] in (4, 6) and perusmuoto.startswith("to "):
        loppu = perusmuoto[3:].split()
        if len(loppu) > 1 and any(kaikki_joukossa(o, PREPOSITIOT) for o in loppu):
            perusmuoto = " ".join(loppu)
    perusmuoto, rektio = poimi_partikkeli(perusmuoto, ctx["luku_nro"])
    # Luvun 7 ilmaukset eivat ole rektioita, vaikka ne paattyisivat prepositioon
    # ("turning to", "rather than"). Ilman tata ne valuisivat Rektioaukkoihin,
    # jonne ne eivat kuulu, ja aukko olisi lisaksi arvattava ("rather ___").
    if ctx["luku_nro"] == 7:
        rektio = None
    sanaluokka = paattele_sanaluokka(luokka, ctx)
    # Luku 6 on prepositioita ja fraasiverbejä sekaisin. Monisanainen merkintä,
    # jonka ensimmäinen sana ei ole partikkeli, on rektio tai fraasiverbi –
    # eli pääsanaltaan verbi, ei prepositio.
    if sanaluokka == "prepositio" and len(perusmuoto.split()) > 1:
        sanaluokka = "verbi"
    if not perusmuoto or not suomi_raaka.strip():
        varoitukset.append(f"rivi {ctx['rivi']}: tyhjä sana tai käännös: {englanti_raaka!r}")
    return {
        "tyyppi": "sana",
        "id": tee_tunnus(perusmuoto, kaytetyt),
        "sanaluokka": sanaluokka,
        "englanti": perusmuoto,
        "suomi": yhdista_sidesanat(jaa_pilkuilla(suomi_raaka)),
        "taivutus": taivutus,
        "luokka": luokka,
        "kategoria": ctx["luku"],
        "alakategoria": ctx["alaluku"],
        "valiotsikko": ctx["valiotsikko"],
        "vastakohta": None,
        "rektio": rektio,
        "esimerkit": [],
        "esiintymia": None,
        "muistiinpano": None,
        "paallekkainen": False,
        "yo": ctx["yo"],
    }


def jasenna_merkinta(englanti_raaka, luokka, suomi_raaka, ctx, kaytetyt):
    """Palauttaa listan sanoja: 1 kpl, tai 2 kun rivilla on vastakohtapari."""
    if "↔" in englanti_raaka and "↔" in suomi_raaka:
        en_osat = [o.strip() for o in englanti_raaka.split("↔")]
        fi_osat = [o.strip() for o in suomi_raaka.split("↔")]
        if len(en_osat) == len(fi_osat) == 2:
            a = tee_sana(en_osat[0], luokka, fi_osat[0], ctx, kaytetyt)
            b = tee_sana(en_osat[1], luokka, fi_osat[1], ctx, kaytetyt)
            a["vastakohta"], b["vastakohta"] = b["id"], a["id"]
            return [a, b]
    return [tee_sana(englanti_raaka, luokka, suomi_raaka, ctx, kaytetyt)]


def rakenna():
    if not LAHDE.exists():
        print(f"Lähdettä ei ole: {LAHDE}", file=sys.stderr)
        sys.exit(1)
    rivit = LAHDE.read_text(encoding="utf-8").split("\n")
    doc = {"otsikko": OTSIKKO, "alaotsikko": ALAOTSIKKO, "johdanto": [], "luvut": []}
    kaytetyt = set()
    luku = alaluku = None
    ctx = {"luku": None, "luku_nro": 0, "alaluku": None, "valiotsikko": None,
           "rivi": 0, "yo": False}
    viime_sana = None

    def sisalto():
        nonlocal alaluku
        if luku is None:
            return doc["johdanto"]
        if alaluku is None:
            alaluku = {"otsikko": None, "sisalto": []}
            luku["alaluvut"].append(alaluku)
            ctx["alaluku"] = None
        return alaluku["sisalto"]

    for numero, raaka in enumerate(rivit):
        rivi = raaka.rstrip()
        ctx["rivi"] = numero + 1
        if not rivi.strip():
            continue

        sisennetty = raaka[:1] in ("\t", " ")
        teksti = rivi.strip()

        if sisennetty:
            # Esimerkkilause alkaa isolla kirjaimella. Sisennetyt rivit, joissa
            # on yhtasuuruusmerkki mutta jotka alkavat pienella ("consult with
            # sb = neuvotella jonkun kanssa"), ovat kollokaatioselityksia:
            # ne ovat huomioita, eivat kaannettavia lauseita.
            if (" = " in teksti and not teksti.startswith(HUOMION_ALUT)
                    and teksti[:1].isupper()):
                esimerkit = jasenna_esimerkki(teksti)
                if viime_sana is not None:
                    viime_sana["esimerkit"].extend(esimerkit)
                else:
                    sisalto().append({"tyyppi": "esimerkki", "esimerkit": esimerkit})
            else:
                # "Esiintymiä: 4" ei ole huomio vaan luku, joka nakyy
                # tahtimerkinnan vieressa. Siksi se ei paady tekstiksi.
                maara = re.fullmatch(r"Esiintymi[aä]:\s*(\d+)", teksti)
                if maara and viime_sana is not None:
                    viime_sana["esiintymia"] = int(maara.group(1))
                    continue
                sisalto().append({"tyyppi": "huomio", "teksti": teksti,
                                  "liittyy": viime_sana["id"] if viime_sana else None})
            continue

        osui_alaluku = re.match(r"^(\d+)\.(\d+)\s+(.*)$", teksti)
        if osui_alaluku and luku is not None:
            alaluku = {"otsikko": teksti, "sisalto": []}
            luku["alaluvut"].append(alaluku)
            viime_sana = None
            ctx["alaluku"] = teksti
            ctx["valiotsikko"] = None
            continue

        osui_luku = re.match(r"^(\d+)\s+(\S.*)$", teksti)
        if osui_luku:
            luku = {"otsikko": teksti, "alaluvut": []}
            doc["luvut"].append(luku)
            alaluku = None
            viime_sana = None
            ctx.update(luku=teksti, luku_nro=int(osui_luku.group(1)),
                       alaluku=None, valiotsikko=None)
            continue

        if EROTIN in teksti:
            teksti, ctx["yo"] = irrota_yo(teksti)
            englanti_raaka, suomi_raaka = teksti.split(EROTIN, 1)
            englanti_raaka, luokka = erota_luokka(englanti_raaka)
            sanat = jasenna_merkinta(englanti_raaka, luokka, suomi_raaka, ctx, kaytetyt)
            sisalto().extend(sanat)
            viime_sana = sanat[0]
            continue

        # Jaljelle jaa valiotsikko tai kappale.
        viime_sana = None
        if len(teksti) > VALIOTSIKON_RAJA or teksti.endswith("."):
            sisalto().append({"tyyppi": "teksti", "teksti": teksti})
        else:
            ctx["valiotsikko"] = teksti
            sisalto().append({"tyyppi": "otsikko", "teksti": teksti})

    return doc


def merkitse_paallekkaiset(doc):
    """Sama sana useassa luvussa: teoriassa kaikki, kortteja vain ensimmaisesta."""
    nahdyt, maara = set(), 0
    for luku in doc["luvut"]:
        for alaluku in luku["alaluvut"]:
            for kohta in alaluku["sisalto"]:
                if kohta["tyyppi"] != "sana":
                    continue
                avain = kohta["englanti"].lower()
                if avain in nahdyt:
                    kohta["paallekkainen"] = True
                    maara += 1
                else:
                    nahdyt.add(avain)
    return maara


if __name__ == "__main__":
    doc = rakenna()
    paallekkaisia = merkitse_paallekkaiset(doc)
    KOHDE.write_text(json.dumps(doc, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")

    sanat = [k for l in doc["luvut"] for a in l["alaluvut"]
             for k in a["sisalto"] if k["tyyppi"] == "sana"]
    laskuri = {}
    for s in sanat:
        laskuri[s["sanaluokka"]] = laskuri.get(s["sanaluokka"], 0) + 1
    print(f"Kirjoitettu {KOHDE.name}: {len(doc['luvut'])} lukua, {len(sanat)} sanaa")
    for k in sorted(laskuri, key=lambda x: -laskuri[x]):
        print(f"  {k:14} {laskuri[k]}")
    print(f"  taivutuksia   {sum(1 for s in sanat if s['taivutus'])}")
    print(f"  partikkeleja  {sum(1 for s in sanat if s['rektio'])}")
    print(f"  vastakohtia   {sum(1 for s in sanat if s['vastakohta'])}")
    print(f"  esimerkkejä   {sum(len(s['esimerkit']) for s in sanat)}")
    print(f"  päällekkäisiä {paallekkaisia} (ei kortteja)")
    print(f"  yo-sanoja     {sum(1 for s in sanat if s['yo'])}")
    print(f"  -> kortteja   {(len(sanat) - paallekkaisia) * 2}")
    if doc["luvut"]:
        print("\nLuvut:")
        for l in doc["luvut"]:
            n = sum(1 for a in l["alaluvut"] for k in a["sisalto"] if k["tyyppi"] == "sana")
            print(f"  {l['otsikko']:34} {len(l['alaluvut']):2} alalukua, {n:3} sanaa")
    if varoitukset:
        print(f"\nVaroitukset ({len(varoitukset)}):", file=sys.stderr)
        for v in varoitukset:
            print("  " + v, file=sys.stderr)
