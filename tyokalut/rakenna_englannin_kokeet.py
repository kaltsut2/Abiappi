#!/usr/bin/env python3
"""Rakentaa englannin yo-kokeet lahde/laud/-aineistosta.

Aineisto on Alex Niemisen laud-sovelluksen koesisältö: 11 pitkän englannin
yo-koetta YTL:n kokeista Yle Abitreeneissä. Tämä skripti ei muunna rakennetta
vaan tarkistaa sen ja jakaa sen sovelluksen lataamaan muotoon.

Miksi jako kahteen tasoon: koko aineisto on yli megatavun. Luettelo,
suodattimet ja tunnusluvut tarvitsevat vain tehtävien otsikkotiedot, joten
ne ovat omassa kevyessä tiedostossaan. Yhden kokeen koko sisältö haetaan
vasta kun sen tehtävä avataan – kuten laud itse tekee.

Media ei tule mukaan: kuvat, äänitteet ja videot soitetaan suoraan Ylestä
niiden omista osoitteista. data-times kertoo montako kertaa äänitteen saa
kuunnella, ja se on osa aineistoa eikä sovelluksen keksimä sääntö.

    python3 tyokalut/rakenna_englannin_kokeet.py
"""
import json
import re
import sys
from pathlib import Path

JUURI = Path(__file__).resolve().parent.parent
LAHDE = JUURI / "lahde" / "laud"
KOHDE = JUURI / "englanti-kokeet"

OSAT = {"listening", "reading", "grammar", "production"}
LAJIT = {"text", "choice", "dropdown", "scored"}


def puhdas(html):
    """HTML-otsikosta pelkkä teksti. Otsikoissa on kieltä merkitseviä
    span-elementtejä, jotka eivät kuulu listaan."""
    return re.sub(r"\s+", " ", re.sub(r"<[^>]*>", "", html)).strip()


def virhe(viesti):
    print(f"VIRHE: {viesti}", file=sys.stderr)
    sys.exit(1)


def tarkista_tehtava(t, koe):
    """Tehtävän on oltava ehjä: puuttuva kysymys näkyisi sovelluksessa
    tyhjänä kohtana eikä virheenä, joten se on löydettävä täällä."""
    if t["part"] not in OSAT:
        virhe(f"{t['id']}: tuntematon osa {t['part']!r}")
    jarjestys = list(t["order"])
    if sorted(jarjestys) != sorted(t["questions"].keys()):
        virhe(f"{t['id']}: order ja questions eivät vastaa toisiaan")
    summa = 0
    for num in jarjestys:
        q = t["questions"][num]
        if q["kind"] not in LAJIT:
            virhe(f"{t['id']} {num}: tuntematon kysymystyyppi {q['kind']!r}")
        summa += int(q["points"])
        if q["kind"] in ("choice", "dropdown") and not q.get("options"):
            virhe(f"{t['id']} {num}: {q['kind']} ilman vaihtoehtoja")
        if q["kind"] == "scored" and not q.get("accepted"):
            virhe(f"{t['id']} {num}: scored ilman hyväksyttyjä vastauksia")
    """Osatehtävien pisteiden summa saa olla enemmän kuin tehtävän maksimi:
    osa kokeista antaa valita, mihin kysymyksiin vastaa (maxAnswers)."""
    if not t.get("maxAnswers") and summa != int(t["maxPoints"]):
        print(f"  huom: {t['id']} osapisteet {summa} != {t['maxPoints']}")
    return summa


def main():
    indeksi = json.loads((LAHDE / "index.json").read_text(encoding="utf-8"))
    KOHDE.mkdir(exist_ok=True)

    kokeet = []
    tehtavia = kysymyksia = koneellisia = 0
    osalaskuri = {}

    for tunnus in sorted(indeksi["exams"]):
        polku = LAHDE / f"{tunnus}.json"
        if not polku.exists():
            virhe(f"koetta {tunnus} ei löydy: {polku}")
        koe = json.loads(polku.read_text(encoding="utf-8"))
        if koe["exam"] != tunnus:
            virhe(f"{polku.name}: sisältö on koetta {koe['exam']}")

        kevyet = []
        for t in koe["tasks"]:
            tarkista_tehtava(t, tunnus)
            tehtavia += 1
            osalaskuri[t["part"]] = osalaskuri.get(t["part"], 0) + 1
            for q in t["questions"].values():
                kysymyksia += 1
                if q["kind"] in ("choice", "dropdown", "scored"):
                    koneellisia += 1
            kevyet.append({
                "id": t["id"],
                "koe": tunnus,
                "numero": t["number"],
                "osa": t["part"],
                "otsikko": t["title"],
                "pisteet": int(t["maxPoints"]),
                "kysymyksia": len(t["questions"]),
                "esseita": sum(1 for q in t["questions"].values() if q.get("essay")),
                # Esseiden otsikot luetteloon, jotta esseepankin lista aukeaa
                # ilman yhdentoista koetiedoston latausta. Vain otsikko ja
                # numero: itse tehtävänanto haetaan vasta kun se avataan.
                "esseet": [
                    {"num": q["num"], "otsikko": puhdas(q.get("titleHtml") or "")}
                    for q in t["questions"].values() if q.get("essay")
                ],
                "aanitteita": t["html"].count("lm-audio")
                              + sum(m.get("html", "").count("lm-audio")
                                    for m in t.get("materials") or []),
            })

        # Koko koe omaan tiedostoonsa sellaisenaan: rakennetta ei muuteta,
        # jotta päivitetyn aineiston voi tuoda uudelleen ilman työtä.
        (KOHDE / f"{tunnus}.json").write_text(
            json.dumps(koe, ensure_ascii=False, separators=(",", ":")),
            encoding="utf-8")

        kokeet.append({
            "koe": tunnus,
            "paiva": koe["date"],
            "pisteet": koe["maxScore"],
            "osat": koe["sections"],
            "vastausavain": koe.get("answerKey"),
            "lahteet": {"yle": koe.get("yleUrl"), "hvp": koe.get("hvpUrl")},
            "tehtavat": kevyet,
        })

    (KOHDE / "index.json").write_text(
        json.dumps({"kokeet": kokeet}, ensure_ascii=False, indent=1),
        encoding="utf-8")

    luettelo = (KOHDE / "index.json").stat().st_size
    yhteensa = sum(p.stat().st_size for p in KOHDE.glob("*.json"))
    print(f"Kirjoitettu {KOHDE.relative_to(JUURI)}/: {len(kokeet)} koetta, "
          f"{tehtavia} tehtävää, {kysymyksia} kysymystä")
    print(f"  osat: {osalaskuri}")
    print(f"  koneellisesti tarkistettavia {koneellisia} "
          f"({round(100 * koneellisia / kysymyksia)} %)")
    print(f"  luettelo {luettelo // 1024} kt, koko aineisto {yhteensa // 1024} kt")


if __name__ == "__main__":
    main()
