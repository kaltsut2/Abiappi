# -*- coding: utf-8 -*-
"""Lyhenteet, joilla kurssiaineisto pysyy luettavana.

Kaavat kirjoitetaan LaTeXina siinä muodossa kuin ne ovat mafytaulukot.fi:ssä.
Tekstin seassa kaava merkitään dollarimerkein.
"""

def S(id, nimi, kaava=None, ehto=None, selitys=None, milloin=None, viittaa=None):
    """Sääntö – se, mikä kokeessa pitää muistaa.

    selitys: mitä sääntö sanoo ja mistä se tulee.
    milloin: missä tilanteessa juuri tähän sääntöön tartutaan.
    viittaa: muiden sääntöjen tunnuksia, usein toiselta kurssilta."""
    return {k: x for k, x in (("tyyppi", "saanto"), ("id", id), ("nimi", nimi),
                              ("kaava", kaava), ("ehto", ehto), ("selitys", selitys),
                              ("milloin", milloin), ("viittaa", viittaa))
            if x is not None}

def R(syote, tulos=None):
    """Yksi rivi laskimen ruudulla: mita kirjoitetaan ja mita tulee ulos.

    Molemmat ovat LaTeXia, koska laskin latoo nekin kaavoina – jakolasku
    nakyy paallekkaisena jakoviivana eika kauttaviivana."""
    return {k: v for k, v in (("syote", syote), ("tulos", tulos)) if v is not None}

def N(id, nimi, komento, naytto=None, selitys=None, milloin=None, viittaa=None):
    """TI-Nspiren laskinkomento.

    Palauttaa saannon, jotta tunnukset, ristiviittaukset ja haku toimivat
    samoin kuin muillakin saannoilla – vain ilme on oma.

    komento: syntaksi LaTeXina, sellaisena kuin se ruudulla nakyy.
    naytto:  lista R()-riveja."""
    return {k: x for k, x in (("tyyppi", "saanto"), ("id", id), ("nimi", nimi),
                              ("komento", komento), ("naytto", naytto),
                              ("selitys", selitys), ("milloin", milloin),
                              ("viittaa", viittaa))
            if x is not None}

def K(teksti):      return {"tyyppi": "kappale", "teksti": teksti}
def V(teksti):      return {"tyyppi": "valiotsikko", "teksti": teksti}
def H(teksti):      return {"tyyppi": "huomio", "teksti": teksti}
def L(*rivit):      return {"tyyppi": "lista", "rivit": list(rivit)}

def E(kaava=None, selitys=None, tehtava=None, vaiheet=None, otsikko=None):
    """Esimerkki. vaiheet: [{"kaava": ..., "teksti": miksi näin}, ...]"""
    return {k: v for k, v in (("tyyppi", "esimerkki"), ("otsikko", otsikko),
                              ("tehtava", tehtava), ("kaava", kaava),
                              ("vaiheet", vaiheet), ("selitys", selitys))
            if v is not None}

def v(teksti, kaava=None):
    """Yksi ratkaisun vaihe: mitä tehdään ja miksi."""
    return {k: x for k, x in (("kaava", kaava), ("teksti", teksti)) if x is not None}

def MIKSI(teksti, kaava=None, otsikko=None):
    """Perustelu sille, miksi sääntö on sellainen kuin on."""
    return {k: x for k, x in (("tyyppi", "miksi"), ("otsikko", otsikko),
                              ("teksti", teksti), ("kaava", kaava)) if x is not None}

def T(id, tyyppi, alaluku, perustelu, vaihtoehdot, kysymys=None, kaava=None,
      teksti=None, saanto=None, ikkuna=None):
    """Tehtävä. Vaihtoehdot: (sisältö, oikein|miksi) -pareja."""
    ulos = {"id": id, "tyyppi": tyyppi, "alaluku": alaluku,
            "perustelu": perustelu, "vaihtoehdot": vaihtoehdot}
    for avain, arvo in (("kysymys", kysymys), ("kaava", kaava), ("teksti", teksti),
                        ("saanto", saanto), ("ikkuna", ikkuna)):
        if arvo is not None: ulos[avain] = arvo
    return ulos

def oikea(kaava=None, teksti=None, lauseke=None):
    v = {"oikein": True}
    for a, b in (("kaava", kaava), ("teksti", teksti), ("lauseke", lauseke)):
        if b is not None: v[a] = b
    return v

def vaara(miksi, kaava=None, teksti=None, lauseke=None):
    v = {"miksi": miksi}
    for a, b in (("kaava", kaava), ("teksti", teksti), ("lauseke", lauseke)):
        if b is not None: v[a] = b
    return v


MUUNNOKSET = ("pysty", "vaaka", "peilaaX", "peilaaY", "venyta", "loivenna")

def h(muunnos, kerroin=None, miksi=None):
    """Harhautus kuvaajatehtävään: muunnos oikeasta lausekkeesta."""
    assert muunnos in MUUNNOKSET, muunnos
    ulos = {"muunnos": muunnos}
    if kerroin is not None: ulos["kerroin"] = kerroin
    if miksi is not None: ulos["miksi"] = miksi
    return ulos

def K2(id, alaluku, kysymys, kaava, lauseke, harhautukset, perustelu,
       ikkuna=None, saanto=None):
    """Kuvaajatehtävä, jonka vaihtoehdot johdetaan lausekkeesta."""
    ulos = {"id": id, "tyyppi": "kuvaaja", "alaluku": alaluku, "kysymys": kysymys,
            "kaava": kaava, "lauseke": lauseke, "harhautukset": harhautukset,
            "perustelu": perustelu}
    if ikkuna is not None: ulos["ikkuna"] = ikkuna
    if saanto is not None: ulos["saanto"] = saanto
    return ulos


def M(id, alaluku, tehtavananto, perustelu, vaihtoehdot, saanto=None,
      kysymys="Miten etenet?"):
    """Miten etenet? – kokeen tehtävänanto ja työkalun valinta.

    Sovelluksen tärkein tehtävätyyppi: ei lasketa, vaan tunnistetaan mitä
    tehtävässä kysytään ja millä se ratkeaa."""
    ulos = {"id": id, "tyyppi": "lahestymistapa", "alaluku": alaluku,
            "tehtavananto": tehtavananto, "kysymys": kysymys,
            "perustelu": perustelu, "vaihtoehdot": vaihtoehdot}
    if saanto is not None: ulos["saanto"] = saanto
    return ulos
