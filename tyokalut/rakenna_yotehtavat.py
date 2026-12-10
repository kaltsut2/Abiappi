#!/usr/bin/env python3
"""Muuntaa lahde/limes/*.json -> yotehtavat.json (pitkän matematiikan yo-tehtävät).

Lähde on irrotettu Alex Niemisen Limes-sovelluksesta; irrotus on kuvattu
tiedostossa muistiinpanot/limes-analyysi.md.

Tärkein työ on kurssinumeroiden muunnos. Limes käyttää valtakunnallista
LOPS2019-numerointia, Abiappi koulun omaa, ja ne eroavat MAA6:sta alkaen:
koulu yhdistää derivaatan ja integraalilaskennan yhdeksi kurssiksi, joten
kaikki sen jälkeiset siirtyvät yhdellä. Ilman muunnosta 87 tehtävää 143:sta
menisi väärälle kurssille.
"""
import json
import re
import sys
from pathlib import Path

JUURI = Path(__file__).resolve().parent.parent
LAHDE = JUURI / "lahde" / "limes"
KOHDE = JUURI / "yotehtavat.json"
KUVAT = JUURI / "kuvat" / "yo"

# Valtakunnallinen moduuli -> koulun kurssi. Kaksi ensimmäistä riviä ovat
# yhdistyminen, loput siirtymä.
KURSSIT = {
    "MAY1": "MAY1", "MAA2": "MAA2", "MAA3": "MAA3", "MAA4": "MAA4",
    "MAA5": "MAA5",
    "MAA6": "MAA6",    # Derivaatta
    "MAA7": "MAA6",    # Integraalilaskenta -> sama kurssi
    "MAA8": "MAA7",    # Tilastot ja todennäköisyys
    "MAA9": "MAA8",    # Talousmatematiikka
    "MAA10": "MAA9",   # 3D-geometria
    "MAA11": "MAA10",  # Algoritmit ja lukuteoria
    "MAA12": "MAA11",  # Analyysi ja jatkuva jakauma
}

varoitukset = []


def kurssit(moduulit, tehtava):
    """Muuntaa moduulit koulun numerointiin ja poistaa kaksoiskappaleet.

    MAA6 ja MAA7 osuvat samaan kurssiin, joten järjestys on säilytettävä
    mutta toistot karsittava.
    """
    ulos = []
    for m in moduulit:
        k = KURSSIT.get(m)
        if k is None:
            varoitukset.append(f"{tehtava}: tuntematon moduuli {m}")
            continue
        if k not in ulos:
            ulos.append(k)
    if not ulos:
        varoitukset.append(f"{tehtava}: ei yhtään kurssia")
    return ulos


SANALUVUT = {"yhteen": 1, "kahteen": 2, "kolmeen": 3, "neljään": 4,
             "viiteen": 5, "kuuteen": 6, "seitsemään": 7}


def vastausraja(ohje):
    """Montako tehtävää osasta arvostellaan, esim. 'Vastaa neljään tehtävään.' -> 4.

    Raja ei ole vakio: syksystä 2024 alkaen A-osasta vastataan viiteen ja
    B2-osasta kahteen, kun aiemmin ne olivat neljä ja kolme. Jos rajaa ei
    tunnisteta, se jää tyhjäksi eikä koesimulaatio rajoita valintaa – se on
    parempi kuin arvattu luku.
    """
    osuma = re.search(r"vastaa\s+(\S+)\s+tehtävään", ohje.lower())
    return SANALUVUT.get(osuma.group(1)) if osuma else None


def korjaa_kuvat(html, tehtava):
    """Limesin kuvapolut ovat /content-assets/…; omat ovat kuvat/yo/…"""
    def vaihda(m):
        polku = m.group(1)
        if not (KUVAT / polku).exists():
            varoitukset.append(f"{tehtava}: kuva puuttuu {polku}")
        return f'src="kuvat/yo/{polku}"'
    return re.sub(r'src="/content-assets/([^"]+)"', vaihda, html)


def rakenna():
    kokeet = json.loads((LAHDE / "limes-kokeet.json").read_text(encoding="utf-8"))
    meta = json.loads((LAHDE / "limes-metatiedot.json").read_text(encoding="utf-8"))
    rajat = json.loads((LAHDE / "limes-pisterajat.json").read_text(encoding="utf-8"))

    ulos = {"kokeet": [], "pisterajat": rajat}
    tunnukset = set()
    for koe in kokeet:
        tehtavat = []
        for p in koe["problems"]:
            tunnus = p["id"]
            if tunnus in tunnukset:
                varoitukset.append(f"{tunnus}: sama tunnus kahdesti")
            tunnukset.add(tunnus)
            m = meta.get(tunnus)
            if m is None:
                varoitukset.append(f"{tunnus}: metatieto puuttuu")
                m = {"modules": [], "topics": [], "difficulty": None}
            tehtavat.append({
                "id": tunnus,
                "koe": p["exam"],
                "numero": p["number"],
                "osa": p["part"],
                "otsikko": p["title"],
                "pisteet": p["maxPoints"],
                "vastaustapa": p["answerType"],
                "kurssit": kurssit(m["modules"], tunnus),
                "aiheet": m["topics"],
                "vaikeus": m["difficulty"],
                "tehtavaHtml": korjaa_kuvat(p["statementHtml"], tunnus),
                "ohjeHtml": korjaa_kuvat(p.get("rubricHtml", ""), tunnus),
                "liitteet": p.get("attachments", []),
                "mafySivu": p.get("mafyPage"),
            })
        ulos["kokeet"].append({
            "koe": koe["exam"],
            "paiva": koe["date"],
            "lahteet": koe["source"],
            "osat": [{"osa": s["part"], "otsikko": s["title"], "ohje": s["instruction"],
                      "raja": vastausraja(s["instruction"])}
                     for s in koe["sections"]],
            "tehtavat": tehtavat,
        })
    return ulos


if __name__ == "__main__":
    data = rakenna()
    KOHDE.write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")

    tehtavat = [t for k in data["kokeet"] for t in k["tehtavat"]]
    from collections import Counter
    print(f"Kirjoitettu {KOHDE.name}: {len(data['kokeet'])} koetta, {len(tehtavat)} tehtävää")
    print(f"  pisteitä yhteensä {sum(t['pisteet'] for t in tehtavat)}")
    print(f"  vastaustavat   {dict(Counter(t['vastaustapa'] for t in tehtavat))}")
    print(f"  vaikeusasteet  {dict(sorted(Counter(t['vaikeus'] for t in tehtavat).items()))}")
    print(f"  liitteitä      {sum(len(t['liitteet']) for t in tehtavat)}")
    print(f"  eri aiheita    {len({a for t in tehtavat for a in t['aiheet']})}")
    print("\nKurssijakauma (koulun numerointi):")
    laskuri = Counter(k for t in tehtavat for k in t["kurssit"])
    for k in sorted(laskuri, key=lambda x: (len(x), x)):
        print(f"  {k:6} {laskuri[k]:3} tehtävää")
    if varoitukset:
        print(f"\nVaroitukset ({len(varoitukset)}):", file=sys.stderr)
        for v in varoitukset[:40]:
            print("  " + v, file=sys.stderr)
