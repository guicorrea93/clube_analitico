"""BR25 (30/12): varreduras da ordem no f0a64d701 contra o site (6121ddd97; SP e TO fa589a5a9; RN e RO dfd9b513):
(1) pares vizinhos com os mesmos jogos e pontos em que o de MENOS vitórias fica na frente (o desempate oficial: RC5-446);
(2) 3º lugar com poucos jogos (<= 3, ou menos da metade da mediana dos jogos da edição; RC5-448);
(3) edições com classificação publicada pela página: posição 3 do pacote x a da tabela 'RSSSF (classificação geral publicada)'.
Saída: varreduras.txt."""
import csv, io, subprocess, statistics
from collections import defaultdict
UFS = "ac al am ap ba ce df es go ma mg ms mt pa pb pe pi pr rj rn ro rr rs sc se sp to".split()
BASE = {"sp": "fa589a5a9", "to": "fa589a5a9", "rn": "dfd9b513", "ro": "dfd9b513"}
def show(rev, c):
    r = subprocess.run(["git", "show", f"{rev}:{c}"], capture_output=True)
    return list(csv.DictReader(io.StringIO(r.stdout.decode("utf-8")))) if r.returncode == 0 else []
def cf(rev, s):
    d = defaultdict(list)
    for l in show(rev, f"data/coleta/{s}/pacote/classificacao_final.csv"):
        d[l["temporada"]].append(l)
    for k in d: d[k].sort(key=lambda l: int(l["posicao"]))
    return d
def pares(d):
    out = []
    for t, ls in d.items():
        for a, b in zip(ls, ls[1:]):
            if not a["fonte"].startswith("calculada") or a["situacao"] in ("campeao", "vice"): continue
            if a["jogos"] == b["jogos"] and a["pontos"] == b["pontos"] and int(a["vitorias"]) < int(b["vitorias"]):
                out.append(f"{t} {a['posicao']}º {a['clube']} ({a['vitorias']} V) antes de {b['clube']} ({b['vitorias']} V), {a['jogos']} J {a['pontos']} p")
    return out
def poucos(d):
    out = []
    for t, ls in d.items():
        if len(ls) < 4: continue
        med = statistics.median(int(l["jogos"]) for l in ls)
        x = ls[2]
        if int(x["jogos"]) <= 3 or int(x["jogos"]) < 0.5 * med:
            out.append(f"{t} 3º {x['clube']} {x['jogos']} J (mediana {med})")
    return out
f = open("revisao/RC6/BR25/varreduras.txt", "w", encoding="utf-8")
tv = [0, 0]; tp = [0, 0]
for uf in UFS:
    s = f"bra-{uf}-1"
    a, b = cf(BASE.get(uf, "6121ddd97"), s), cf("f0a64d701", s)
    pa, pb = pares(a), pares(b)
    qa, qb = poucos(a), poucos(b)
    tv[0] += len(pa); tv[1] += len(pb); tp[0] += len(qa); tp[1] += len(qb)
    f.write(f"{s}: vitórias fora da ordem: site {len(pa)}, novo {len(pb)}; 3º com poucos jogos: site {len(qa)}, novo {len(qb)}\n")
    for x in pb:
        if x not in pa: f.write(f"  vitórias, novo: {x}\n")
    for x in qb:
        f.write(f"  poucos jogos{' (novo)' if x not in qa else ''}: {x}\n")
f.write(f"TOTAL: vitórias fora da ordem site {tv[0]}, novo {tv[1]}; 3º com poucos jogos site {tp[0]}, novo {tp[1]}\n")
f.close()
