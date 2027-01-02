"""Build foods.json from the German food composition table BLS 4.0 (CC BY 4.0, https://www.blsdb.de).

Reads dist/index.mjs of the npm package @thereforejs/foods as text. Nothing in the package is executed.
Usage: python3 -I tools/build_foods.py path/to/dist/index.mjs foods.json
"""
import json, re, sys

KEYS = ["protein", "carbohydrate", "fat", "fibre", "alcohol"]  # carbohydrate excludes fibre in BLS
TRACE = {"<LOD", "<LOQ", "TR", "trace"}
text = open(sys.argv[1], encoding="utf-8").read()
foods, skipped, seen = [], 0, set()
for m in re.finditer(r"^const \w+ = (\{\n.*?^\});", text, re.S | re.M):
    try:
        d = json.loads(m.group(1))
    except ValueError:
        continue
    if "per100g" not in d or {s["source"] for s in d["sources"]} != {"bls-4.0"}:
        continue
    name = d["name"]["en"].strip()
    values = []
    for k in KEYS:
        v = d["per100g"].get(k)
        if v is None and d["marks"].get(k) in TRACE:
            v = 0
        values.append(None if v is None else round(float(v), 1))
    if None in values or name.lower() in seen:
        skipped += 1
        continue
    seen.add(name.lower())
    foods.append([name, *[int(v) if v == int(v) else v for v in values]])
foods.sort(key=lambda f: (len(f[0]), f[0]))
json.dump(foods, open(sys.argv[2], "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
print(len(foods), "foods,", skipped, "skipped")
