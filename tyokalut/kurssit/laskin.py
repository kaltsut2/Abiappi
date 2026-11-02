# -*- coding: utf-8 -*-
"""Laskinkomennot – kokoava luku kurssien jälkeen.

Tämä luku ei kirjoita komentoja uudestaan vaan kerää ne kurssien omista
alaluvuista. Komento on aineistossa yhdessä paikassa mutta näkyy kahdessa:
aiheensa kohdalla ja täällä. Viittaukset kulkevat molempiin suuntiin ja
syntyvät tässä automaattisesti, joten uusi komento ilmestyy tänne heti kun se
lisätään kurssille – mitään ei tarvitse muistaa päivittää.
"""
import copy, importlib

from .apu import K, H, MIKSI

# Järjestys on kurssijärjestys; sama lista kuin rakenna_matikka.py:ssä, mutta
# ilman tätä lukua itseään.
LAHTEET = ["may1", "maa2", "maa3", "maa4", "maa5", "maa6",
           "maa7", "maa8", "maa9", "maa10", "maa11"]

# Alaluvun otsikko aiheen mukaan. Ilman merkintää käytetään kurssin otsikkoa.
AIHEET = {"maa9": "Vektorikomennot"}

# Aiheen oma saate ja loppuhuomio. Nämä ovat ainoat käsin kirjoitetut osat.
SAATTEET = {
    "maa9": [
        K("Kokeen B-osassa laskin tekee vektorilaskut, eikä niitä kannata "
          "tehdä käsin. Komennot ottavat vektorin joko nimenä tai suoraan "
          "hakasulkeissa; nimeäminen kannattaa, koska sama vektori esiintyy "
          "yleensä useassa komennossa."),
    ],
}
LOPUT = {
    "maa9": [
        MIKSI("Komennoista kolme on sellaisia, joita ei voi johtaa muista: "
              "pistetulo, ristitulo ja pituus. Yksikkövektori on pituusjako ja "
              "kulma on kahden edellisen yhdistelmä. Jos muistaa vain kolme "
              "ensimmäistä, loput saa rakennettua itse – ja juuri siksi "
              "kulmalle ei ole omaa komentoa."),
        H("Tarkista kulmayksikkö. Laskin antaa arkuskosinin radiaaneina, jos "
          "sitä ei ole asetettu asteisiin, ja $1{,}19$ näyttää uskottavalta "
          "vastaukselta vaikka se tarkoittaa $68{,}2^{\\circ}$."),
    ],
}


def _kurssit():
    for nimi in LAHTEET:
        try:
            yield nimi, importlib.import_module(f"tyokalut.kurssit.{nimi}")
        except ModuleNotFoundError:
            continue


def _komennot(moduuli):
    """Kurssin komennot siinä järjestyksessä kuin ne opetetaan."""
    for luku in (getattr(moduuli, "LUVUT", None) or [moduuli.LUKU]):
        for alaluku in luku["alaluvut"]:
            for kohta in alaluku.get("sisalto", []):
                if kohta.get("komento"):
                    yield kohta


def _kokoa():
    alaluvut = []
    for nimi, moduuli in _kurssit():
        komennot = list(_komennot(moduuli))
        if not komennot:
            continue
        kurssi = (getattr(moduuli, "LUVUT", None) or [moduuli.LUKU])[0]["otsikko"]
        tunnus = kurssi.split(" ", 1)[0]
        sisalto = list(SAATTEET.get(nimi, []))
        for kohta in komennot:
            kopio = copy.deepcopy(kohta)
            kopio["id"] = "laskin-" + kohta["id"]
            # Kopio viittaa alkuperäiseen ja alkuperäinen takaisin kopioon.
            # Kopio perii myös alkuperäisen viittaukset, jotta täältä pääsee
            # suoraan aiheen sääntöön eikä vain komennon omalle paikalle.
            kopio["viittaa"] = [kohta["id"]] + list(kohta.get("viittaa") or [])
            kohta.setdefault("viittaa", []).append(kopio["id"])
            sisalto.append(kopio)
        sisalto.extend(LOPUT.get(nimi, []))
        alaluvut.append({"otsikko": f"{AIHEET.get(nimi, kurssi)} ({tunnus})",
                         "sisalto": sisalto})
    return alaluvut


# CAS on luvun "kurssinumero": sovellus lukee tunnuksen otsikon ensimmäisestä
# sanasta, ja laskinluvulla ei ole kurssinumeroa vaan tunnus.
LUKU = {"otsikko": "CAS Laskinkomennot", "alaluvut": _kokoa()}
TEHTAVAT = []
