"""Merge research results into data/recipes.json.

Usage: python3 merge.py <dir with updates.json, chicken.json, other.json, sweet.json>
Existing recipes keep their data unless updates.json lists changes for them.
"""
import json, os, re, sys

d = sys.argv[1]
R = json.load(open("data/recipes.json", encoding="utf-8"))
by = {r["id"]: r for r in R}
CATS = {"chicken", "other", "carb", "sweet"}
METHODS = {"none", "pan", "ninja", "oven", "deep", "shallow", "pot"}
NEED = ["id", "cat", "m", "n", "hl", "prep", "cook", "lvl", "kcal", "p", "c", "serv", "ing", "st", "img", "src"]


def load(name):
    p = os.path.join(d, name)
    return json.load(open(p, encoding="utf-8")) if os.path.exists(p) else []


def check(r):
    errs = [k for k in NEED if k not in r]
    if r.get("cat") not in CATS:
        errs.append("cat=" + str(r.get("cat")))
    bad = [m for m in r.get("m", []) if m not in METHODS]
    if bad:
        errs.append("m=" + ",".join(bad))
    if not re.match(r"^[a-z0-9-]+$", r.get("id", "")):
        errs.append("id")
    for g in r.get("ing", []):
        if not (isinstance(g, list) and len(g) == 2 and isinstance(g[1], list)):
            errs.append("ing shape")
            break
    for s in r.get("st", []):
        if not (isinstance(s, list) and 2 <= len(s) <= 3):
            errs.append("st shape")
            break
    return errs


for u in load("updates.json"):
    r = by.get(u["id"])
    if not r:
        print("update for unknown id", u["id"])
        continue
    if u.get("img"):
        r["img"] = u["img"]
    if u.get("src"):
        r["src"] = u["src"]
    r.update(u.get("changes") or {})

for i in load("mp_existing.json"):
    if i in by:
        by[i]["mp"] = 1

added = 0
for f in ["chicken.json", "other.json", "sweet.json", "mealprep.json", "asian.json", "western.json"]:
    for r in load(f):
        r.pop("wait", None) if not r.get("wait") else None
        r.pop("combo", None) if not r.get("combo") else None
        r.pop("mp", None) if not r.get("mp") else None
        if r.get("id") in by:
            r["id"] = r["id"] + "-2"
        e = check(r)
        if e:
            print("SKIP", f, r.get("id"), e)
            continue
        R.append(r)
        by[r["id"]] = r
        added += 1

for r in R:
    e = check(r)
    if e:
        print("WARN", r["id"], e)

json.dump(R, open("data/recipes.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(f"added {added}, total {len(R)}")
