# -*- coding: utf-8 -*-
"""RC6/AS28 (cópia do AS20): confere a ordem dos eliminados da mesma fase contra a D-02 A / D-295 (sem isento: a campanha toda).
Dentro de cada bloco de linhas seguidas com a mesma fase na observação (e fora do pódio decidido no campo), procura
pares (a acima de b) em que b tem mais pontos na campanha toda (mesmos jogos) ou mais pontos por jogo e mais pontos
crus (jogos diferentes). Quem "saiu no meio" fica de fora (vai abaixo pela regra).
Uso: python revisao/RC6/AS28/ordem_d295.py <slug> <commit>  (só leitura, git show)"""
import csv, io, re, subprocess, sys
from collections import defaultdict

slug, commit = sys.argv[1:3]
r = subprocess.run(["git", "show", f"{commit}:data/coleta/{slug}/pacote/classificacao_final.csv"], capture_output=True)
rows = list(csv.DictReader(io.StringIO(r.stdout.decode("utf-8"))))
FASES = ("primeira fase", "segunda fase", "terceira fase", "fase de elite", "fase de grupos", "fase final", "fase regional",
         "quartas de final", "oitavas de final", "semifinalista", "grupo do título", "grupo do rebaixamento")
por = defaultdict(list)
for x in rows:
    por[x["temporada"]].append(x)


def fase(x):
    o = x["observacao"].split(";")[0]
    f = o.split(",")[0].strip()
    f = re.sub(r"\s*\(.*", "", f)
    return f if f in FASES else None


def num(v):
    try:
        return int(v)
    except (TypeError, ValueError):
        return None


tot = 0
for t in sorted(por):
    ls = sorted(por[t], key=lambda x: num(x["posicao"]) or 999)
    blocos = defaultdict(list)
    for x in ls:
        f = fase(x)
        if f and "saiu no meio" not in x["observacao"] and "excluído" not in x["observacao"]:
            blocos[f].append(x)
    for f, b in blocos.items():
        for i in range(len(b)):
            for k in range(i + 1, len(b)):
                a, c = b[i], b[k]
                pa, pc, ja, jc = num(a["pontos"]), num(c["pontos"]), num(a["jogos"]), num(c["jogos"])
                if None in (pa, pc, ja, jc) or not ja or not jc:
                    continue
                if ja == jc:
                    inv = pc > pa
                else:
                    inv = pc / jc > pa / ja and pc > pa
                    amb = (pc / jc > pa / ja) != (pc > pa)
                if inv:
                    tot += 1
                    print(f"{t} [{f}] {a['posicao']} {a['clube']} ({ja} j, {pa}) acima de {c['posicao']} {c['clube']} ({jc} j, {pc})"
                          f"{' | situações: ' + a['situacao'] + '/' + c['situacao'] if (a['situacao'] or c['situacao']) else ''}")
print("total de pares invertidos:", tot)
