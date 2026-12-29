# -*- coding: utf-8 -*-
"""RC6/AS12: D-252 (kor-1). Rodada do pacote do commit (1984 a 2012) contra o transfermarkt (gesamtspielplan RSK1 do
cache data/cache/revisao/ASI: 2000, 2003, 2006, 2009, 2012) e contra as páginas ko (leitor do AS9, não o da coleta);
e varreduras: clube 2 vezes na mesma rodada, jogo que perdeu a rodada, rodada que mudou depois de 2012.
Uso: python -I -X utf8 revisao/RC6/AS12/d252_rodada.py <base> <commit>   Só leitura."""
import collections, csv, datetime, io, subprocess, sys, random
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "AS9"))
sys.dont_write_bytecode = True
import kor_rodada as K   # ko() e tm() do AS9 (só funções de leitura)

base, com = sys.argv[1:3]


def ler(r):
    return list(csv.DictReader(io.StringIO(subprocess.run(["git", "show", f"{r}:data/coleta/kor-1/pacote/partidas.csv"],
                                                          capture_output=True).stdout.decode("utf-8-sig"))))


B = {p["id"]: p for p in ler(base)}
A = ler(com)
print(f"### kor-1 rodada: {base} -> {com}")
mud = collections.Counter(); ganhou = collections.Counter(); perdeu = []; depois = []
for p in A:
    b = B[p["id"]]
    if b["rodada"] != p["rodada"]:
        if not b["rodada"]:
            ganhou[p["temporada"]] += 1
        elif not p["rodada"]:
            perdeu.append(p["id"])
        else:
            mud[p["temporada"]] += 1
        if int(p["temporada"][:4]) > 2012:
            depois.append(p["id"])
print("ganharam rodada:", sum(ganhou.values()), dict(sorted(ganhou.items())))
print("mudaram de rodada:", sum(mud.values()), dict(sorted(mud.items())))
print("perderam a rodada:", perdeu)
print("mudança depois de 2012:", depois[:10], len(depois))
sem = collections.Counter(p["temporada"] for p in A if not p["rodada"] and int(p["temporada"][:4]) <= 2012)
print("sem rodada de 1984 a 2012 (commit):", dict(sem))
rep = collections.Counter()
for p in A:
    for c in (p["mandante"], p["visitante"]):
        rep[(p["temporada"], p["fase"], p["grupo"], p["rodada"], c)] += 1
r2 = [k for k, n in rep.items() if n > 1 and k[3]]
print("clube 2+ vezes na mesma (temporada, fase, grupo, rodada):", len(r2), r2[:10])

print("\n## contra o transfermarkt (jogo casado por data ±1 e placar, único)")
for ano in sorted(K.TM):
    t = K.tm(ano)
    tt = collections.defaultdict(list)
    for d, a, b, r in t:
        tt[(d, a, b)].append(r)
    c = collections.Counter(); ex = []
    for p in A:
        if p["temporada"] != str(ano) or p["gols_mandante"] == "":
            continue
        d0 = datetime.date.fromisoformat(p["data"])
        cand = [x for dd in (0, -1, 1) for x in tt.get((d0 + datetime.timedelta(dd), int(p["gols_mandante"]), int(p["gols_visitante"])), [])]
        if len(set(cand)) != 1:
            c["sem casar"] += 1; continue
        ok = str(cand[0]) == p["rodada"]
        c["igual" if ok else "diferente"] += 1
        if not ok:
            ex.append(f"{p['id']} {p['data']} {p['fase']} {p['mandante']} {p['gols_mandante']}-{p['gols_visitante']} {p['visitante']}: "
                      f"pacote {p['rodada'] or '-'} (base {B[p['id']]['rodada'] or '-'}), transfermarkt {cand[0]}")
    print(f"{ano}: tm {len(t)} jogos; {dict(c)}")
    for e in ex[:8]:
        print("    ", e)

print("\n## contra a ko (leitor do AS9: jogo casado por data e placar, único na página)")
tot = collections.Counter(); exs = []
for ano in range(1984, 2013):
    try:
        k = K.ko(ano)
    except FileNotFoundError:
        continue
    kk = collections.defaultdict(list)
    for d, a, b, r in k:
        kk[(d, a, b)].append(r)
    c = collections.Counter()
    for p in A:
        if p["temporada"] != str(ano) or p["gols_mandante"] == "":
            continue
        rs = kk.get((p["data"], int(p["gols_mandante"]), int(p["gols_visitante"])), [])
        if len(set(rs)) != 1:
            c["sem casar"] += 1; continue
        ok = str(rs[0]) == p["rodada"]
        c["igual" if ok else "diferente"] += 1
        if not ok:
            exs.append(f"{p['id']} {p['data']} {p['mandante']} {p['gols_mandante']}-{p['gols_visitante']} {p['visitante']}: pacote {p['rodada']}, ko {rs[0]}")
    if c:
        print(f"{ano}: {dict(c)}")
    tot.update(c)
print("TOTAL:", dict(tot))
for e in exs[:20]:
    print("    ", e)
