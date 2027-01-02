# -*- coding: utf-8 -*-
"""RC6/AS28: varreduras simples no pacote do commit (git show, só leitura): clube contra ele mesmo, jogo repetido
(mesmo dia e clubes), clube com 2 jogos no dia, vice sem campeão, data fora de ano_inicio..ano_fim+1, nomes com caractere
de controle ou só dígitos, ano 0000. Uso: python revisao/RC6/AS28/varredura.py <slug> <commit>"""
import csv, io, re, subprocess, sys
from collections import Counter
sys.stdout.reconfigure(encoding="utf-8")
slug, c = sys.argv[1:3]
def ler(a):
    r = subprocess.run(["git", "show", f"{c}:data/coleta/{slug}/pacote/{a}.csv"], capture_output=True)
    return list(csv.DictReader(io.StringIO(r.stdout.decode("utf-8")))) if r.returncode == 0 else []
ed = {e["temporada"]: e for e in ler("edicoes")}
P = ler("partidas")
out = []
par = Counter((p["data"], frozenset((p["mandante"], p["visitante"]))) for p in P if p["data"])
dia = Counter()
for p in P:
    if p["mandante"] == p["visitante"]:
        out.append(f"contra ele mesmo: {p['id']}")
    if p["data"]:
        dia[(p["data"], p["mandante"])] += 1; dia[(p["data"], p["visitante"])] += 1
        e = ed.get(p["temporada"])
        if e and not (int(e["ano_inicio"]) <= int(p["data"][:4]) <= int(e["ano_fim"]) + 1):
            out.append(f"data fora: {p['id']} {p['data']}")
        if p["data"].startswith("0000"):
            out.append(f"ano 0000: {p['id']}")
out += [f"jogo repetido: {k[0]} {sorted(k[1])} x{n}" for k, n in par.items() if n > 1]
out += [f"2 jogos no dia: {k} x{n}" for k, n in dia.items() if n > 1]
out += [f"vice sem campeão: {t}" for t, e in ed.items() if e["vice"] and not e["campeao"]]
ruim = re.compile(r"[\x00-\x1f\x7f-\x9f�]|^\d+$")
for arq, campos in (("partidas", ("mandante", "visitante")), ("gols", ("jogador", "clube")), ("classificacao_final", ("clube",)),
                    ("artilheiros", ("jogador",)), ("clubes", ("clube",))):
    for r in ler(arq):
        for f in campos:
            if ruim.search(r.get(f, "")):
                out.append(f"nome com caractere ruim ({arq}.{f}): {r.get(f)!r} | {r.get('partida_id', r.get('temporada', ''))}")
print("==", slug, c, "achados:", len(out))
for x in out[:40]:
    print("  ", x)
