# -*- coding: utf-8 -*-
"""RC6/AS12: cartões repetidos e nomes com lixo no pacote de um commit (aus-1 RC5-313/314, uzb-1 RC5-317/318).
Uso: python -I -X utf8 revisao/RC6/AS12/cartoes_nomes.py <slug> <commit>   Só leitura (git show)."""
import csv, io, re, subprocess, sys
from collections import Counter, defaultdict

slug, com = sys.argv[1:3]


def ler(a):
    r = subprocess.run(["git", "show", f"{com}:data/coleta/{slug}/pacote/{a}.csv"], capture_output=True)
    return list(csv.DictReader(io.StringIO(r.stdout.decode("utf-8-sig"))))


C = ler("cartoes")
G = ler("gols")
P = ler("partidas")
print(f"### {slug} @ {com}: cartões {len(C)}, gols {len(G)}, partidas {len(P)}")


def mi(x):
    try:
        return int(x["minuto"] or -99) + 0
    except ValueError:
        return -99


grupo = defaultdict(list)
for c in C:
    grupo[(c["partida_id"], c["jogador"], c["cor"])].append(c)
exato = Counter((c["partida_id"], c["jogador"], c["cor"], c["minuto"], c["acrescimo"]) for c in C)
print("cartões iguais (jogo, jogador, cor, minuto, acréscimo):", sum(n - 1 for n in exato.values() if n > 1))
for k, n in exato.items():
    if n > 1:
        print("   ", k, n)
perto = []
for k, l in grupo.items():
    m = sorted(mi(x) for x in l)
    for a, b in zip(m, m[1:]):
        if 0 < b - a <= 1:
            perto.append((k, m))
print("mesmo jogador/cor a 1 minuto:", len(perto))
for k, m in perto[:20]:
    print("   ", k, m)
v2 = [(k, len(l)) for k, l in grupo.items() if k[2] == "vermelho" and len(l) > 1]
print("2+ vermelhos do mesmo jogador no jogo:", len(v2), v2[:10])
a3 = [(k, len(l)) for k, l in grupo.items() if k[2] == "amarelo" and len(l) > 2]
print("3+ amarelos do mesmo jogador no jogo:", len(a3), a3[:10])
a2 = [(k, sorted(mi(x) for x in l)) for k, l in grupo.items() if k[2] == "amarelo" and len(l) == 2
      and not grupo.get((k[0], k[1], "vermelho"))]
print("2 amarelos sem vermelho:", len(a2))
for k, m in a2[:15]:
    print("   ", k, m)

lixo = re.compile(r"&[a-z]+;|&#\d+;|^\s*-\s|�|\s{2,}|^\s|\s$")
for nome, rows, campo in [("cartões", C, "jogador"), ("gols", G, "jogador")]:
    ruins = Counter(r[campo] for r in rows if r[campo] and lixo.search(r[campo]))
    print(f"nomes com lixo em {nome}:", sum(ruins.values()), ruins.most_common(10))
m0 = [g for g in G if g["minuto"] == "0"]
print("gols com minuto 0:", len(m0), [(g["partida_id"], g["jogador"]) for g in m0[:10]])
est = Counter(p["estadio"] for p in P if re.search(r"\bTB[CAD]\b|\w\.\s\w", p["estadio"] or ""))
print("estádios TBC/TBA/TBD ou 'X. Cidade':", est.most_common(10))
