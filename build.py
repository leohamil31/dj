"""Gera o index.html a partir de src/template.html, embutindo imagens e logos.
Uso:  python3 build.py
"""
import json, re, base64, pathlib
ROOT = pathlib.Path(__file__).parent
t = (ROOT / "src/template.html").read_text(encoding="utf-8")
imgs = json.loads((ROOT / "assets/images/imagens.json").read_text())
svg = lambda f: "data:image/svg+xml;base64," + base64.b64encode((ROOT / f).read_bytes()).decode()
t = t.replace("{{LOGO_D}}", "assets/logo/logo_dark.svg").replace("{{LOGO_L}}", "assets/logo/logo_light.svg")  # arquivo externo: baixa uma vez e fica em cache
mark = svg("assets/logo/mark_dark.svg")
t = t.replace("{{FAVICON}}", mark).replace("{{LOGO_MARK}}", mark)
t = re.sub(r"\{\{IMG:(\w+)\}\}", lambda m: imgs[m.group(1)], t)
t = t.replace("{{IMGS_JSON}}", json.dumps({k: v for k, v in imgs.items() if k != "hero" and not k.startswith("post_")}))
assert "{{" not in t, "placeholder sem substituir"
(ROOT / "index.html").write_text(t, encoding="utf-8")
print("index.html gerado:", len(t) // 1024, "KB")

# ---- dados-base para o painel admin (data/base.json) ----
src = (ROOT / "src/template.html").read_text(encoding="utf-8")
a = src.index("const P=["); b = src.index("\n].map(p=>", a)
rows = [json.loads(l.strip().rstrip(",")) for l in src[a+len("const P=["):b].splitlines() if l.strip().startswith("[")]
lit = lambda name: dict(re.findall(r"(\w+):'([^']*)'", re.search(r"const %s=\{([^}]*)\}" % name, src).group(1)))
base = {"products": [{"id": r[0], "name": r[1], "cat": r[2], "desc": r[3], "tag": r[4], "marca": r[5],
                      "vopts": r[6] if len(r) > 6 and r[6] else None, "off": bool(r[7]) if len(r) > 7 else False,
                      "img": imgs.get(r[0], "")} for r in rows],
        "cats": lit("CAT"), "marcas": lit("MARCAS"), "price": 5.55}
(ROOT / "data").mkdir(exist_ok=True)
(ROOT / "data/base.json").write_text(json.dumps(base, ensure_ascii=False), encoding="utf-8")
print("data/base.json:", len(base["products"]), "produtos")
