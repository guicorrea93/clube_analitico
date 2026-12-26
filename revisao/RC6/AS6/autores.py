"""AS6 (RC6): os autores de gols novos da chn-1 (transfermarkt, commit f4b32e486).

- por jogo: nº de gols com autor x placar, por lado (clube do gol = time que marcou; gol contra: o clube do gol é o
  que ganhou o gol, como nos da RSSSF? conferimos as duas convenções);
- clube do gol fora do jogo; minutos fora de 1..130; o mesmo gol duas vezes; nomes com lixo (dígitos, parênteses, "?",
  caracteres de controle, só maiúsculas);
- jogos com parte dos gols (o recado diz que só entra quando o placar parcial fecha).
- os gols da base (RSSSF, 2001 a 2010) que mudaram.
Uso: python -I revisao/RC6/AS6/autores.py > revisao/RC6/AS6/autores.txt
"""
import csv
import io
import re
import subprocess
import sys
from collections import Counter, defaultdict

P = "data/coleta/chn-1/pacote/"


def ler(c, arq):
    t = subprocess.run(["git", "show", f"{c}:{P}{arq}"], capture_output=True, check=True).stdout.decode("utf-8")
    return list(csv.DictReader(io.StringIO(t)))


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    pa = {r["id"]: r for r in ler("f4b32e486", "partidas.csv")}
    go = ler("f4b32e486", "gols.csv")
    gb = ler("994407802", "gols.csv")
    por = defaultdict(list)
    for g in go:
        por[g["partida_id"]].append(g)
    tot = Counter()
    casos = defaultdict(list)
    for pid, gs in por.items():
        j = pa.get(pid)
        if not j:
            casos["gol de jogo que não existe"].append(pid)
            continue
        fonte = {g["fonte"] for g in gs}
        if "transfermarkt" not in fonte:
            continue
        tot["jogos_tm"] += 1
        gm, gv = int(j["gols_mandante"]), int(j["gols_visitante"])
        m = sum(1 for g in gs if g["clube"] == j["mandante"])
        v = sum(1 for g in gs if g["clube"] == j["visitante"])
        fora = [g["clube"] for g in gs if g["clube"] not in (j["mandante"], j["visitante"])]
        if fora:
            casos["clube fora do jogo"].append(f"{pid} {fora}")
        if len(gs) != gm + gv:
            casos["nº de gols != placar"].append(f"{pid} {j['mandante']} {gm}-{gv} {j['visitante']}: {len(gs)} gols")
        elif (m, v) != (gm, gv):
            casos["lado errado (convenção clube = quem ganhou o gol)"].append(
                f"{pid} {j['data']} {j['mandante']} {gm}-{gv} {j['visitante']}: autores {m}-{v} " +
                "; ".join(f"{g['jogador']} {g['minuto']} {g['tipo']} ({g['clube']})" for g in gs))
        if len(fonte) > 1:
            casos["jogo com autores de duas fontes"].append(pid)
        vistos = Counter((g["jogador"], g["minuto"], g["clube"]) for g in gs)
        for k, n in vistos.items():
            if n > 1 and k[1]:
                casos["mesmo autor e minuto 2 vezes"].append(f"{pid} {k}")
        for g in gs:
            nome = g["jogador"]
            if not nome or re.search(r"[\d()\[\]?/\\;:|@#*_=+<>\"]|\s{2}|^\W|\W$", nome) or nome.isupper():
                casos["nome suspeito"].append(f"{pid} {nome!r}")
            try:
                mi = int(g["minuto"]) if g["minuto"] else None
            except ValueError:
                casos["minuto não numérico"].append(f"{pid} {g['minuto']!r}")
                mi = None
            if mi is not None and not 1 <= mi <= 130:
                casos["minuto fora"].append(f"{pid} {mi}")
            tot["gol_" + g["tipo"]] += 1
    # convenção do gol contra (RSSSF e transfermarkt)
    for g in go:
        if g["tipo"] == "contra":
            tot[f"contra_{g['fonte']}"] += 1
    print(dict(tot))
    for k, v in casos.items():
        print(f"\n== {k}: {len(v)}")
        for x in v[:40]:
            print("  ", x)
    # base x novo nos gols da RSSSF
    kb = Counter(tuple(sorted(g.items())) for g in gb)
    kn = Counter(tuple(sorted(g.items())) for g in go if g["fonte"] != "transfermarkt")
    print("\ngols da base que sumiram:", sum((kb - kn).values()), list((kb - kn).items())[:5])
    print("gols não-TM novos:", sum((kn - kb).values()), list((kn - kb).items())[:5])


if __name__ == "__main__":
    main()
