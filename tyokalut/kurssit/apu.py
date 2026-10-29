# -*- coding: utf-8 -*-
"""Lyhenteet, joilla kurssiaineisto pysyy luettavana.

Kaavat kirjoitetaan LaTeXina siinä muodossa kuin ne ovat mafytaulukot.fi:ssä.
Tekstin seassa kaava merkitään dollarimerkein.
"""

def S(id, nimi, kaava=None, ehto=None, selitys=None):
    """Sääntö – se, mikä kokeessa pitää muistaa."""
    return {k: v for k, v in (("tyyppi", "saanto"), ("id", id), ("nimi", nimi),
                              ("kaava", kaava), ("ehto", ehto), ("selitys", selitys))
            if v is not None}

def K(teksti):      return {"tyyppi": "kappale", "teksti": teksti}
def V(teksti):      return {"tyyppi": "valiotsikko", "teksti": teksti}
def H(teksti):      return {"tyyppi": "huomio", "teksti": teksti}
def L(*rivit):      return {"tyyppi": "lista", "rivit": list(rivit)}

def E(kaava=None, selitys=None):
    return {k: v for k, v in (("tyyppi", "esimerkki"), ("kaava", kaava),
                              ("selitys", selitys)) if v is not None}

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
