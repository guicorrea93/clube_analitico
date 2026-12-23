"""Lista os {{Football box}} / {{footballbox collapsible}} das páginas da Wikipédia em inglês baixadas
(data/cache/revisao/<PREFIXO>/wiki/en_*.json). Uso: python -I revisao/ARGCL/footballbox_en.py <PREFIXO> [filtro] [--csv arq]"""
import json, re, sys, csv
from pathlib import Path
RAIZ = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(RAIZ / "revisao/ARGSC"))
from partidos_wiki import limpa
sys.stdout.reconfigure(encoding="utf-8")
def caixas(t):
    for m in re.finditer(r"\{\{\s*(?:Football ?box(?: collapsible)?|footballbox(?:_collapsible)?)\s*\n?\|", t, re.I):
        i, n = m.end(), 1
        while n and i < len(t):
            if t.startswith("{{", i): n += 1; i += 2
            elif t.startswith("}}", i): n -= 1; i += 2
            else: i += 1
        campos = {}
        for c in re.split(r"\n\s*\|", "\n|" + t[m.end():i - 2]):
            if "=" in c:
                k, v = c.split("=", 1); campos[k.strip().lower()] = v.strip()
        yield campos
def data(s):
    m = re.search(r"\{\{\s*start date\s*\|\s*(\d{4})\s*\|\s*(\d{1,2})\s*\|\s*(\d{1,2})", s, re.I)
    return f"{int(m.group(1)):04d}-{int(m.group(2)):02d}-{int(m.group(3)):02d}" if m else limpa(s)
if __name__ == "__main__":
    pref = sys.argv[1]; filtro = sys.argv[2] if len(sys.argv) > 2 and not sys.argv[2].startswith("--") else ""
    saida = []
    for f in sorted((RAIZ / "data/cache/revisao" / pref / "wiki").glob("en_*.json")):
        if filtro not in f.name: continue
        d = json.loads(f.read_text(encoding="utf-8"))
        if "parse" not in d: continue
        for c in caixas(d["parse"]["wikitext"]):
            r = dict(pagina=f.stem, data=data(c.get("date", "")), t1=limpa(re.sub(r"\{\{[^}]*\}\}", "", c.get("team1", ""))),
                     placar=limpa(re.sub(r"\{\{[^}]*\}\}", "", c.get("score", ""))), t2=limpa(re.sub(r"\{\{[^}]*\}\}", "", c.get("team2", ""))),
                     pen=limpa(c.get("penaltyscore", "")), aet=limpa(c.get("aet", "")), estadio=limpa(c.get("stadium", "")),
                     local=limpa(re.sub(r"\{\{[^}]*\}\}", "", c.get("location", ""))))
            saida.append(r)
            if "--csv" not in sys.argv: print(" | ".join(r.values()))
    if "--csv" in sys.argv:
        with open(sys.argv[sys.argv.index("--csv") + 1], "w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=list(saida[0])); w.writeheader(); w.writerows(saida)
        print(len(saida), "caixas")
