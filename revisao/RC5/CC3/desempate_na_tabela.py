# RC5 / CC3: a classificação conta jogos de fases "Desempate..." (fora da tabela, plano 2.2)? Só leitura.
# Para cada clube da classificação com J preenchido: compara J com o nº de jogos com placar (com e sem as fases Desempate).
import csv, io, subprocess, sys
from collections import Counter

LIGAS = ["pan-1", "jam-1", "tri-1", "sur-1", "hai-1"]


def ler(slug, arq, rev=None):
    caminho = f"data/coleta/{slug}/pacote/{arq}.csv"
    if rev:
        txt = subprocess.run(["git", "show", f"{rev}:{caminho}"], capture_output=True).stdout.decode("utf-8-sig")
    else:
        txt = open(caminho, encoding="utf-8-sig").read()
    return list(csv.DictReader(io.StringIO(txt)))


out = []
for rev in (None, "fd10782e"):
    out.append(f"##### pacote {'atual' if rev is None else rev}")
    for s in LIGAS:
        com, sem = Counter(), Counter()
        temps_desemp = set()
        for p in ler(s, "partidas", rev):
            if p["gols_mandante"] == "" or p["resultado_especial"]:
                continue
            d = p["fase"].startswith("Desempate")
            if d:
                temps_desemp.add(p["temporada"])
            for c in (p["mandante"], p["visitante"]):
                com[(p["temporada"], c)] += 1
                if not d:
                    sem[(p["temporada"], c)] += 1
        n = 0
        for r in ler(s, "classificacao_final", rev):
            t, c = r["temporada"], r["clube"]
            if t not in temps_desemp or not r["jogos"]:
                continue
            j = int(r["jogos"])
            if j == com[(t, c)] and j != sem[(t, c)]:
                n += 1
                out.append(f"{s} {t} {r['posicao']}. {c}: J={j} conta {j - sem[(t, c)]} jogo(s) de Desempate (fonte: {r['fonte']})")
        out.append(f"{s}: {n} linhas")
txt = "\n".join(out)
open("revisao/RC5/CC3/desempate_na_tabela_saida.txt", "w", encoding="utf-8").write(txt)
print(txt)
