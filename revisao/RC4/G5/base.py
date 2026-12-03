import csv, json, sqlite3, re, os
RAIZ = r"C:\Users\guilhermecorrea\Downloads\Gui\GitHub\clube_analitico"
def pac(slug, arq):
    with open(os.path.join(RAIZ, "data", "coleta", slug, "pacote", arq + ".csv"), encoding="utf-8") as f:
        return list(csv.DictReader(f))
def site(slug):
    t = open(os.path.join(RAIZ, "data", "cache", "revisao", "RC4", "site", slug + ".js"), encoding="utf-8").read()
    i = t.index("window.DADOS_COMP")
    j = t.index("=", i) + 1
    s = t[j:].strip()
    if s.endswith(";"): s = s[:-1]
    dec = json.JSONDecoder()
    obj, end = dec.raw_decode(s)
    return obj
def db():
    return sqlite3.connect("file:" + os.path.join(RAIZ, "db", "futebol.db").replace("\\", "/") + "?mode=ro", uri=True)
