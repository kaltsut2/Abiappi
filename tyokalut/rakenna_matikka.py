# -*- coding: utf-8 -*-
"""Kokoaa matikka.json:in kurssikohtaisista moduuleista.

    python3 tyokalut/rakenna_matikka.py

Sisältöjaottelu noudattaa Lukion opetussuunnitelman perusteita 2019
(OPH-2263-2019, voimassa 1.8.2021 alkaen) – kopio perusteiden moduulisisällöistä
on tiedostossa lahde/maa-moduulit.json. Kaavat on kirjoitettu siinä muodossa
kuin ne ovat mafytaulukot.fi:ssä.
"""
import importlib, json, pathlib, sys, collections

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent))

# Järjestys on kurssijärjestys, ei tekotahti.
# Koulun oma kurssijako: MAA6 yhdistää derivaatan ja integraalilaskennan, joten
# numerointi eroaa valtakunnallisesta perusteasiakirjasta MAA7:stä alkaen.
KURSSIT = ["may1", "maa2", "maa3", "maa4", "maa5", "maa6",
           "maa7", "maa8", "maa9", "maa10", "maa11",
           # Kokoava luku viimeisenä: se lukee komennot muista kursseista,
           # joten se on tuotava vasta niiden jälkeen.
           "laskin"]

luvut, tehtavat, puuttuu = [], [], []
for nimi in KURSSIT:
    try:
        moduuli = importlib.import_module(f"tyokalut.kurssit.{nimi}")
    except ModuleNotFoundError:
        puuttuu.append(nimi)
        continue
    luvut.extend(getattr(moduuli, "LUVUT", None) or [moduuli.LUKU])
    tehtavat.extend(moduuli.TEHTAVAT)

data = {
    "nimi": "Pitkä matematiikka",
    "lahteet": [
        "Sisältöjaottelu: Lukion opetussuunnitelman perusteet 2019 (OPH-2263-2019), "
        "voimassa 1.8.2021 alkaen – eperusteet.opintopolku.fi",
        "Kaavojen muoto: mafytaulukot.fi",
    ],
    "luvut": luvut,
    "tehtavat": tehtavat,
}

# --- Tarkistukset: virheellinen aineisto ei saa päästä sovellukseen ----------
otsikot = {a["otsikko"] for l in luvut for a in l["alaluvut"]}
saannot = {k["id"] for l in luvut for a in l["alaluvut"]
           for k in a["sisalto"] if k["tyyppi"] == "saanto"}
virheet = []
nahdyt = set()
MUUNNOKSET = {"pysty", "vaaka", "peilaaX", "peilaaY", "venyta", "loivenna"}
for t in tehtavat:
    if t["id"] in nahdyt: virheet.append(f"{t['id']}: sama tunnus kahdesti")
    nahdyt.add(t["id"])
    if t["alaluku"] not in otsikot: virheet.append(f"{t['id']}: tuntematon alaluku {t['alaluku']}")
    if t.get("saanto") and t["saanto"] not in saannot:
        virheet.append(f"{t['id']}: tuntematon sääntö {t['saanto']}")

    if "vaihtoehdot" in t:
        oikeita = sum(1 for v in t["vaihtoehdot"] if v.get("oikein"))
        if oikeita != 1: virheet.append(f"{t['id']}: {oikeita} oikeaa vaihtoehtoa")
        if len(t["vaihtoehdot"]) < 2: virheet.append(f"{t['id']}: alle kaksi vaihtoehtoa")
        for v in t["vaihtoehdot"]:
            if not v.get("oikein") and not v.get("miksi"):
                virheet.append(f"{t['id']}: väärältä vaihtoehdolta puuttuu perustelu")
    elif "lauseke" in t:
        # Vaihtoehdot johdetaan lausekkeesta latausvaiheessa.
        harhat = t.get("harhautukset") or []
        if len(harhat) < 2: virheet.append(f"{t['id']}: alle kaksi harhautusta")
        for harha in harhat:
            if harha.get("muunnos") not in MUUNNOKSET:
                virheet.append(f"{t['id']}: tuntematon muunnos {harha.get('muunnos')}")
    else:
        virheet.append(f"{t['id']}: ei vaihtoehtoja eikä lauseketta")
for id in saannot:
    if not id: virheet.append("säännöltä puuttuu tunnus")
for luku in luvut:
    for alaluku in luku["alaluvut"]:
        for kohta in alaluku["sisalto"]:
            for viite in kohta.get("viittaa", []):
                if viite not in saannot:
                    virheet.append(f"{kohta.get('id')}: tuntematon viittaus {viite}")
                elif viite == kohta.get("id"):
                    virheet.append(f"{kohta.get('id')}: viittaa itseensä")

if virheet:
    for v in virheet: print("VIRHE:", v)
    sys.exit(1)

pathlib.Path("matikka.json").write_text(
    json.dumps(data, ensure_ascii=False, indent=1), encoding="utf-8")

print(f"{len(luvut)} kurssia, {len(otsikot)} alalukua, {len(saannot)} sääntöä, "
      f"{len(tehtavat)} tehtävää")
print("  tehtävälajit:", dict(collections.Counter(t["tyyppi"] for t in tehtavat)))
if puuttuu: print("  vielä tekemättä:", ", ".join(puuttuu))
