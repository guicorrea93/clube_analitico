"""RC6/CC10: linhas "drw" das páginas x jogos com o empate sem placar (emp) ou 2-2 (CORRIGE) no pacote atual.
Para cada linha "A drw B" de uma página usada pelo pacote, procura o jogo pelo fonte_id (página:linha).
Uso: python revisao/RC6/CC10/drw.py <slug> [<slug>...]"""
import csv, glob, os, re, sys
sys.stdout.reconfigure(encoding="utf-8")
for slug in sys.argv[1:]:
    js = list(csv.DictReader(open(f"data/coleta/{slug}/pacote/partidas.csv", encoding="utf-8")))
    por_id = {}
    for j in js:
        for f in j["fonte_id"].split():
            if f.startswith("rsssf:"):
                por_id[f[6:]] = j
    paginas = {f.split(":")[0] for f in por_id}
    tot = ach = 0
    for pg in sorted(paginas):
        cam = glob.glob(f"data/coleta/{slug}/rsssf/{pg}.html")
        if not cam:
            continue
        for n, lin in enumerate(open(cam[0], encoding="utf-8", errors="replace"), 1):
            if re.search(r"\S\s+drw\s+\S", lin):
                tot += 1
                j = por_id.get(f"{pg}:{n}")
                if j:
                    ach += 1
                    if j["resultado_especial"] != "emp":
                        print(f"  {slug} {pg}:{n} no pacote como {j['gols_mandante']}-{j['gols_visitante']} {j['resultado_especial']!r} ({j['temporada']} {j['mandante']} x {j['visitante']})")
                else:
                    print(f"  {slug} {pg}:{n} SEM jogo no pacote: {lin.strip()[:90]}")
    emp = sum(1 for j in js if j["resultado_especial"] == "emp")
    print(f"{slug}: linhas drw nas páginas {tot}, com jogo no pacote {ach}; jogos 'emp' no pacote {emp}")
