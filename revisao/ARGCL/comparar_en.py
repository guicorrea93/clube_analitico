"""Compara os jogos do pacote com os {{Football box}} da Wikipédia em inglês (mata-mata e 1ª fase de 2019 da copa da liga;
finais das supercopas): mesmo par de clubes, data a até 1 dia. Uso: python -I revisao/ARGCL/comparar_en.py <PREFIXO> <slug> [filtro]"""
import csv, json, re, sys, datetime as dt
from pathlib import Path
RAIZ = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(Path(__file__).parent))
from footballbox_en import caixas, data
sys.path.insert(0, str(RAIZ / "revisao/ARGSC")); from partidos_wiki import limpa
sys.stdout.reconfigure(encoding="utf-8")
EN = {"Gimnasia y Esgrima (LP)": "Gimnasia La Plata", "San Martín (SJ)": "San Martín de San Juan", "Talleres (C)": "Talleres",
      "San Martín (T)": "San Martín de Tucumán", "Estudiantes (LP)": "Estudiantes", "Racing": "Racing Club",
      "Central Córdoba (SdE)": "Central Córdoba de Santiago del Estero", "Arsenal": "Arsenal de Sarandí"}
def nm(s): s = re.sub(r"\s*\((a|aet)\)\s*$", "", s.strip()); return EN.get(s, s)
pref, slug = sys.argv[1], sys.argv[2]; filtro = sys.argv[3] if len(sys.argv) > 3 else ""
wiki = []
for f in sorted((RAIZ / "data/cache/revisao" / pref / "wiki").glob("en_*.json")):
    if filtro not in f.name: continue
    d = json.loads(f.read_text(encoding="utf-8"))
    if "parse" not in d: continue
    for c in caixas(d["parse"]["wikitext"]):
        dd = data(c.get("date", ""))
        if not re.match(r"\d{4}-\d\d-\d\d$", dd): continue
        pl = limpa(re.sub(r"\{\{[^}]*\}\}", "", c.get("score", "")))
        m = re.match(r"(\d+)\s*[–-]\s*(\d+)", pl)
        if not m: continue
        wiki.append(dict(pag=f.stem, d=dt.date.fromisoformat(dd), m=nm(limpa(re.sub(r"\{\{[^}]*\}\}", "", c.get("team1", "")))),
                         v=nm(limpa(re.sub(r"\{\{[^}]*\}\}", "", c.get("team2", "")))), gm=int(m.group(1)), gv=int(m.group(2)),
                         pen=limpa(c.get("penaltyscore", "")), aet=limpa(c.get("aet", "")), est=limpa(c.get("stadium", "")),
                         loc=limpa(re.sub(r"\{\{[^}]*\}\}", "", c.get("location", "")))))
cont = {}
for p in csv.DictReader(open(RAIZ / "data/coleta" / slug / "pacote/partidas.csv", encoding="utf-8")):
    d = dt.date.fromisoformat(p["data"])
    c = [w for w in wiki if {w["m"], w["v"]} == {p["mandante"], p["visitante"]} and abs((w["d"] - d).days) <= 1]
    if not c: continue
    w = c[0]; inv = w["m"] != p["mandante"]
    gm, gv = (w["gv"], w["gm"]) if inv else (w["gm"], w["gv"])
    pen = w["pen"]; pm = re.match(r"(\d+)\s*[–-]\s*(\d+)", pen)
    pen_w = ((pm.group(2), pm.group(1)) if inv else (pm.group(1), pm.group(2))) if pm else ("", "")
    dif = []
    if (str(gm), str(gv)) != (p["gols_mandante"], p["gols_visitante"]): dif.append(f"placar en {gm}-{gv}")
    if pen_w != (p["penaltis_mandante"], p["penaltis_visitante"]): dif.append(f"pên. en {pen_w}")
    if w["d"] != d: dif.append(f"data en {w['d']}")
    if inv: dif.append("mando invertido")
    st = "igual" if not dif else ";".join(x.split(" ")[0] for x in dif)
    cont[st] = cont.get(st, 0) + 1
    if dif: print(p["temporada"], p["fase"], p["data"], p["mandante"], p["gols_mandante"], p["gols_visitante"], p["visitante"], p["penaltis_mandante"], p["penaltis_visitante"], "|", "; ".join(dif), "|", w["est"], w["loc"], "|", p["observacao"])
print(slug, "pareados", sum(cont.values()), cont)
