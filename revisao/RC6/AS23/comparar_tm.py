# -*- coding: utf-8 -*-
"""RC6/AS23 (02/01/2027): compara os jogos do pacote NO COMMIT com a página "gesamtspielplan" do transfermarkt (fonte
que a coleta não usou nessas temporadas). Os nomes se ligam por votos (mesma data, ou 1 dia, e mesmo placar); depois cada
jogo do transfermarkt é procurado no pacote pelo par de clubes (em qualquer mando) e pela data mais perto.
Saída: casados, placar igual, mando igual, data igual, e a lista das diferenças.
Uso (raiz): python -I revisao/RC6/AS23/comparar_tm.py <slug> <commit> <temporada> <arquivo do cache> [mais pares temporada arquivo] [nome_tm=nome_pacote ...]"""
import collections, csv, datetime, io, subprocess, sys
from pathlib import Path
sys.path.insert(0, "coleta/comum-asia")
import transfermarkt as tm  # noqa: E402  (só o leitor da página)
sys.stdout.reconfigure(encoding="utf-8")
slug, commit = sys.argv[1:3]
pares = [a for a in sys.argv[3:] if "=" not in a]
ALIAS = dict(a.split("=", 1) for a in sys.argv[3:] if "=" in a)  # nome do transfermarkt=nome do pacote (aliases à mão)
r = subprocess.run(["git", "show", f"{commit}:data/coleta/{slug}/pacote/partidas.csv"], capture_output=True)
todos = list(csv.DictReader(io.StringIO(r.stdout.decode("utf-8"))))


def d(s):
    return datetime.date.fromisoformat(s) if s else None


tot = collections.Counter()
global_mapa = {}
for i in range(0, len(pares), 2):
    temp, arq = pares[i], pares[i + 1]
    pk = [x for x in todos if x["temporada"] == temp and x["gols_mandante"] != ""]
    t = [x for x in tm.ler(Path(arq)) if x["gm"] is not None]
    for x in t:
        x["m"] = ALIAS.get(x["m"], x["m"]); x["v"] = ALIAS.get(x["v"], x["v"])
    mapa_fixo = {v: v for v in ALIAS.values()}
    votos = collections.Counter()
    for a in t:
        for b in pk:
            if b["data"] and a["data"] and abs((d(b["data"]) - d(a["data"])).days) <= 1:
                if (int(b["gols_mandante"]), int(b["gols_visitante"])) == (a["gm"], a["gv"]):
                    votos[(a["m"], b["mandante"])] += 1; votos[(a["v"], b["visitante"])] += 1
                elif (int(b["gols_mandante"]), int(b["gols_visitante"])) == (a["gv"], a["gm"]):
                    votos[(a["m"], b["visitante"])] += 1; votos[(a["v"], b["mandante"])] += 1
    mapa, usados = {}, set()
    for (n, p), v in votos.most_common():
        if n not in mapa and p not in usados and v >= 2:
            mapa[n] = p; usados.add(p)
    for k, v in global_mapa.items():
        if k not in mapa and v not in usados:
            mapa[k] = v
    for k, v in mapa_fixo.items():
        mapa.setdefault(k, v)
    global_mapa.update(mapa)
    c = collections.Counter(); difs = []; ja = set()
    for a in t:
        m, v = mapa.get(a["m"]), mapa.get(a["v"])
        if not m or not v:
            c["sem nome"] += 1; difs.append(f"  sem nome: {a}"); continue
        cand = [b for b in pk if {b["mandante"], b["visitante"]} == {m, v}]
        if not cand:
            c["sem jogo"] += 1; difs.append(f"  sem jogo no pacote: {a['data']} {m} {a['gm']}-{a['gv']} {v}"); continue
        def chave(b):
            dias = abs((d(b["data"]) - d(a["data"])).days) if b["data"] and a["data"] else 999
            mesmo = b["mandante"] == m
            igual = mesmo and (int(b["gols_mandante"]), int(b["gols_visitante"])) == (a["gm"], a["gv"])
            return (dias, not igual, not mesmo, b["id"] in ja)
        b = min(cand, key=chave)
        ja.add(b["id"])
        c["casados"] += 1
        mesmo_mando = b["mandante"] == m
        gm, gv = (int(b["gols_mandante"]), int(b["gols_visitante"])) if mesmo_mando else (int(b["gols_visitante"]), int(b["gols_mandante"]))
        if (gm, gv) == (a["gm"], a["gv"]):
            c["placar"] += 1
        else:
            difs.append(f"  PLACAR {b['id']} {b['data']} pacote {b['mandante']} {b['gols_mandante']}-{b['gols_visitante']} {b['visitante']} | tm {a['data']} {a['m']} {a['gm']}-{a['gv']} {a['v']}")
        if mesmo_mando:
            c["mando"] += 1
        else:
            difs.append(f"  MANDO {b['id']} {b['data']} pacote {b['mandante']} x {b['visitante']} | tm {a['m']} x {a['v']}")
        if b["data"] == a["data"]:
            c["data"] += 1
        else:
            difs.append(f"  DATA {b['id']} pacote {b['data'] or '(sem)'} | tm {a['data']} ({m} x {v})")
    print(f"== {slug} {temp}: tm {len(t)} jogos, pacote {len(pk)}; casados {c['casados']}, placar {c['placar']}, mando {c['mando']}, data {c['data']}; sem nome {c['sem nome']}, sem jogo {c['sem jogo']}")
    for x in difs[:60]:
        print(x)
    tot.update(c)
print(f"TOTAL: casados {tot['casados']}, placar {tot['placar']}, mando {tot['mando']}, data {tot['data']}")
