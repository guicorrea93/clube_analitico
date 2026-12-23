"""Compara os jogos do pacote (arg-copa-liga e supercopas) com a ESPN (cache da coleta arg-1, data/coleta/arg-1/espn/, só
leitura; a coleta da copa da liga NÃO usou a ESPN). Casamento: o mesmo par de clubes com data a até 1 dia (a ESPN dá a hora
em UTC). Saída: SCRATCH/RC6/ARGCL/espn_<slug>.csv
Uso: python -I revisao/ARGCL/espn.py <slug> <pasta_saida>"""
import csv, json, sys, datetime as dt
from pathlib import Path
RAIZ = Path(__file__).resolve().parents[2]
MAPA = {"Arsenal Sarandi": "Arsenal de Sarandí", "Belgrano (Córdoba)": "Belgrano",
        "Central Córdoba (Santiago del Estero)": "Central Córdoba de Santiago del Estero", "Colón (Santa Fe)": "Colón",
        "Estudiantes de La Plata": "Estudiantes", "Godoy Cruz Antonio Tomba": "Godoy Cruz", "Instituto (Córdoba)": "Instituto",
        "San Martín (San Juan)": "San Martín de San Juan", "San Martín (Tucumán)": "San Martín de Tucumán",
        "Sarmiento (Junín)": "Sarmiento", "Talleres (Córdoba)": "Talleres", "Unión (Santa Fe)": "Unión"}
def nm(n): return MAPA.get(n, n)
def main(slug, saida):
    espn = []
    for f in sorted((RAIZ / "data/coleta/arg-1/espn").glob("arg1_*.json")):
        for x in json.load(open(f, encoding="utf-8")):
            t = dt.datetime.strptime(x["data_hora"], "%Y-%m-%dT%H:%MZ") - dt.timedelta(hours=3)   # hora da Argentina
            espn.append(dict(x, d=t.date(), m=nm(x["mandante"]), v=nm(x["visitante"]), arq=f.name))
    por_par = {}
    for e in espn: por_par.setdefault(frozenset((e["m"], e["v"])), []).append(e)
    linhas, cont = [], {}
    for p in csv.DictReader(open(RAIZ / "data/coleta" / slug / "pacote/partidas.csv", encoding="utf-8")):
        d = dt.date.fromisoformat(p["data"])
        cands = [e for e in por_par.get(frozenset((p["mandante"], p["visitante"])), []) if abs((e["d"] - d).days) <= 1]
        if not cands:
            # mesmo par a até 400 dias: data errada?
            perto = sorted(por_par.get(frozenset((p["mandante"], p["visitante"])), []), key=lambda e: abs((e["d"] - d).days))
            perto = [e for e in perto if abs((e["d"] - d).days) <= 400][:1]
            st = "sem_par" if not perto else "data_diferente"
            e = perto[0] if perto else None
        else:
            e = cands[0]; st = "igual"
            if e["m"] != p["mandante"]:
                gm, gv = e["gols_visitante"], e["gols_mandante"]; inv = True
            else:
                gm, gv = e["gols_mandante"], e["gols_visitante"]; inv = False
            if (str(gm), str(gv)) != (p["gols_mandante"], p["gols_visitante"]): st = "placar_diferente"
            elif inv: st = "mando_invertido"
            elif e["d"] != d: st = "data_1_dia"
        cont[st] = cont.get(st, 0) + 1
        linhas.append({"temporada": p["temporada"], "fase": p["fase"], "data": p["data"], "mandante": p["mandante"],
                       "placar": f'{p["gols_mandante"]}-{p["gols_visitante"]}', "visitante": p["visitante"], "status": st,
                       "espn_data": e["d"].isoformat() if e else "", "espn": f'{e["m"]} {e["gols_mandante"]}-{e["gols_visitante"]} {e["v"]}' if e else "",
                       "espn_situacao": e["situacao"] if e else "", "espn_estadio": f'{e["estadio"]}, {e["cidade"]}' if e else "",
                       "espn_id": e["id"] if e else "", "obs_pacote": p["observacao"]})
    Path(saida).mkdir(parents=True, exist_ok=True)
    with open(Path(saida) / f"espn_{slug}.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(linhas[0])); w.writeheader(); w.writerows(linhas)
    porano = {}
    for l in linhas: porano.setdefault(l["temporada"], {}).setdefault(l["status"], 0); porano[l["temporada"]][l["status"]] += 1
    print(slug, cont); [print(" ", k, v) for k, v in porano.items()]
if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8"); main(sys.argv[1], sys.argv[2])
