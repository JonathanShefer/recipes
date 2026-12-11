"""Build data.js from data/recipes.json. Run: python3 build.py"""
import json
R=json.load(open("data/recipes.json",encoding="utf-8"))
open("data.js","w",encoding="utf-8").write("const R="+json.dumps(R,ensure_ascii=False,separators=(",",":"))+";\n")
print(len(R),"recipes")
