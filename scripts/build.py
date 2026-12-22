"""Build food supply per person per day (calories, protein, fat, and calories by food group) for every country and
region since 1961 from the two FAO Food Balances bulk files.

FAO changed its method in 2010 and publishes two series that overlap in 2010-2013. They are kept apart in the
`series` column (historic: 1961-2013, current: 2010 on) and never joined.

Writes data/food-supply.csv and data/calories-by-food-group.csv. Standard library only.
Run: python3 scripts/build.py            downloads about 53 MB
     python3 scripts/build.py <folder>   uses zips already in <folder>
"""
import csv
import io
import re
import sys
import urllib.request
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BASE = "https://bulks-faostat.fao.org/production/"
FILES = {"historic": "FoodBalanceSheetsHistoric_E_All_Data", "current": "FoodBalanceSheets_E_All_Data"}
MEASURES = {"664": "calories", "674": "protein_g", "684": "fat_g"}  # all per person per day
TOTAL = "2901"
GROUPS = {"2905": "cereals", "2907": "starchy_roots", "2908": "sugar_crops", "2909": "sugar_and_sweeteners",
          "2911": "pulses", "2912": "tree_nuts", "2913": "oilcrops", "2914": "vegetable_oils", "2918": "vegetables",
          "2919": "fruits", "2922": "stimulants", "2923": "spices", "2924": "alcoholic_drinks", "2943": "meat",
          "2945": "offal", "2946": "animal_fats", "2949": "eggs", "2948": "milk", "2960": "fish_and_seafood",
          "2961": "other_aquatic_products", "2928": "miscellaneous"}
HALVES = {"2903": "plant_total", "2941": "animal_total"}
FORMER = {"15", "51", "62", "151", "186", "206", "228", "248"}  # Belgium-Luxembourg, Czechoslovakia, USSR and so on
CHINA_TOTAL = "351"  # mainland + Hong Kong + Macao + Taiwan, each also listed on its own


def raw(name, folder):
    if folder:
        return (Path(folder) / f"{name}.zip").read_bytes()
    req = urllib.request.Request(BASE + name + ".zip", headers={"User-Agent": "DataHub (+https://datahub.io)"})
    return urllib.request.urlopen(req, timeout=600).read()


def num(s):
    s = s.strip()
    return "" if not s else f"{float(s):.2f}".rstrip("0").rstrip(".")


def area_type(code):
    if int(code) >= 5000 or code == CHINA_TOTAL:
        return "region"
    return "former country" if code in FORMER else "country"


def main():
    folder = sys.argv[1] if len(sys.argv) > 1 else None
    with open(ROOT / "scripts" / "m49-iso3.csv", encoding="utf-8") as f:
        iso = {r["m49"]: r["iso3"] for r in csv.DictReader(f)}
    names, m49, val = {}, {}, {}
    for series, name in FILES.items():
        z = zipfile.ZipFile(io.BytesIO(raw(name, folder)))
        rows = csv.reader(io.TextIOWrapper(z.open(f"{name}_NOFLAG.csv"), encoding="utf-8", newline=""))
        head = [h.strip() for h in next(rows)]
        assert head[:9] == ["Area Code", "Area Code (M49)", "Area", "Item Code", "Item Code (FBS)", "Item",
                            "Element Code", "Element", "Unit"], head[:9]
        years = [h[1:] for h in head[9:]]
        assert all(re.fullmatch(r"Y\d{4}", h) for h in head[9:]) and years == sorted(years), head[9:]
        assert years[0] == {"historic": "1961", "current": "2010"}[series], years[0]
        assert series == "current" and years[-1] >= "2024" or years[-1] == "2013", years[-1]
        units = {"664": "kcal/cap/d", "674": "g/cap/d", "684": "g/cap/d"}
        for r in rows:
            code, item, el = r[0].strip(), r[3].strip(), r[6].strip()
            if el not in MEASURES or item not in GROUPS and item not in HALVES and item != TOTAL:
                continue
            assert r[8].strip() == units[el], r[:9]
            names[code], m49[code] = r[2].strip(), r[1].strip().lstrip("'")
            for y, v in zip(years, r[9:]):
                if v.strip():
                    k = (code, series, y, item, el)
                    assert k not in val, k
                    val[k] = num(v)

    keys = sorted({k[:3] for k in val if k[3] == TOTAL and k[4] == "664"},
                  key=lambda k: (area_type(k[0]) == "region", names[k[0]], k[0], k[1] != "historic", k[2]))
    supply, groups = [], []
    for k in keys:
        code, series, y = k
        kind = area_type(code)
        iso3 = iso.get(m49[code], "") if kind == "country" else ""
        assert iso3 or kind != "country", (code, names[code], m49[code])
        base = {"area": names[code], "iso3": iso3, "area_code": code, "area_type": kind, "series": series, "year": y}
        supply.append({**base, **{c: val.get((*k, TOTAL, e), "") for e, c in MEASURES.items()},
                       "animal_protein_g": val.get((*k, "2941", "674"), "")})
        g = {c: val.get((*k, i, "664"), "") for i, c in {**GROUPS, **HALVES}.items()}
        g["total"] = val[(*k, TOTAL, "664")]
        parts = sum(float(g[c] or 0) for c in GROUPS.values())
        assert abs(parts - float(g["total"])) < 0.2, (names[code], series, y, parts, g["total"])
        assert abs(float(g["plant_total"]) + float(g["animal_total"]) - float(g["total"])) < 0.05, (k, g)
        groups.append({**base, **g})
    assert all(1000 < float(r["calories"]) < 4500 for r in supply), "calories outside the plausible range"
    assert all(r["protein_g"] and r["fat_g"] and r["animal_protein_g"] for r in supply)
    assert all(float(r["animal_protein_g"]) <= float(r["protein_g"]) for r in supply)
    assert len(supply) > 13500 and len({r["area_code"] for r in supply if r["area_type"] == "country"}) >= 180
    # No former country is counted in the same series and year as the countries that replaced it
    have = {(r["area_code"], r["series"], r["year"]) for r in supply}
    for old, new in {"15": "255", "51": "167", "62": "238", "186": "272", "206": "276", "228": "185", "248": "98"}.items():
        assert not any((new, s, y) in have for c, s, y in have if c == old), (names[old], names[new])

    for name, rows in [("food-supply", supply), ("calories-by-food-group", groups)]:
        with open(ROOT / "data" / f"{name}.csv", "w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=list(rows[0]), lineterminator="\n")
            w.writeheader()
            w.writerows(rows)
    print(f"{len(supply)} area-years, {min(k[2] for k in keys)}-{max(k[2] for k in keys)}")


if __name__ == "__main__":
    main()
