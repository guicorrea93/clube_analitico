"""AS6 (RC6): autores do transfermarkt (pacote chn-1, f4b32e486) contra as caixas de jogo da Wikipédia zh (2020 e 2024;
fonte independente, já no cache da 1ª revisão data/cache/revisao/CHN1/). Casa por data e placar; compara os minutos dos
gols de cada lado (o nome em chinês não se compara).
Uso: python -I revisao/RC6/AS6/autores_zh.py > revisao/RC6/AS6/autores_zh.txt
"""
import csv
import io
import json
import re
import subprocess
import sys
from collections import Counter, defaultdict

P = "data/coleta/chn-1/pacote/"


def ler(arq):
    t = subprocess.run(["git", "show", f"f4b32e486:{P}{arq}"], capture_output=True, check=True).stdout.decode("utf-8")
    return list(csv.DictReader(io.StringIO(t)))


def caixas(ano):
    d = json.load(open(f"data/cache/revisao/CHN1/zh_{ano}年中国足球超级联赛.json", encoding="utf-8"))
    w = d["parse"]["wikitext"]["*"] if "parse" in d else json.dumps(d, ensure_ascii=False)
    for b in re.split(r"\{\{\s*footballbox", w)[1:]:
        def campo(n):
            m = re.search(r"\|\s*" + n + r"\s*=(.*?)(?=\n\s*\||\n\}\})", b, re.S)
            return m.group(1).strip() if m else ""
        dt = re.search(r"Start date\|(\d{4})\|(\d{1,2})\|(\d{1,2})", campo("date"))
        sc = re.search(r"(\d+)\s*[-–]\s*(\d+)", campo("score"))
        if not dt or not sc:
            continue
        def mins(txt):
            out = []
            for g in re.findall(r"\{\{goal\|([^}]*)\}\}", txt):
                for m in re.findall(r"(\d+)(?:\+(\d+))?", g.replace("|pen", "").replace("|og", "")):
                    out.append(int(m[0]))
            return sorted(out)
        yield (f"{int(dt.group(1)):04d}-{int(dt.group(2)):02d}-{int(dt.group(3)):02d}",
               int(sc.group(1)), int(sc.group(2)), mins(campo("goals1")), mins(campo("goals2")), campo("team1"), campo("team2"))


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    pa = ler("partidas.csv")
    gs = defaultdict(list)
    for g in ler("gols.csv"):
        gs[g["partida_id"]].append(g)
    tot = Counter()
    for ano in (2020, 2024):
        jogos = [r for r in pa if r["temporada"] == str(ano)]
        for d, a, b, m1, m2, t1, t2 in caixas(ano):
            cand = [r for r in jogos if r["data"] == d and int(r["gols_mandante"]) == a and int(r["gols_visitante"]) == b]
            if len(cand) != 1:
                tot[f"{ano} sem casar"] += 1
                continue
            j = cand[0]
            g = gs.get(j["id"], [])
            if not g:
                tot[f"{ano} sem autor no pacote"] += 1
                continue
            pm = sorted(int(x["minuto"]) for x in g if x["clube"] == j["mandante"])
            pv = sorted(int(x["minuto"]) for x in g if x["clube"] == j["visitante"])
            if len(m1) + len(m2) != a + b:
                tot[f"{ano} caixa zh incompleta"] += 1
                continue
            tot[f"{ano} conferidos"] += 1
            if (pm, pv) == (m1, m2):
                tot[f"{ano} iguais"] += 1
            else:
                dif = sum((Counter(pm) - Counter(m1)).values()) + sum((Counter(pv) - Counter(m2)).values())
                tot[f"{ano} diferem"] += 1
                print(ano, j["id"], d, j["mandante"], a, "-", b, j["visitante"], "| pacote", pm, pv, "| zh", m1, m2, t1, t2, "| dif", dif)
    print(dict(tot))


if __name__ == "__main__":
    main()
