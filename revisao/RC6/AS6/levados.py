"""AS6 (RC6): os "levados" do ler_zuqiuziliao (par com o mesmo placar num quadro anterior). Para cada quadro que entrou,
lista os pares que já se enfrentaram num quadro anterior da página: mesmo placar (o leitor pula ou marca "levado") e placar
diferente (jogo de novo). Se no mesmo quadro há pares que jogaram de novo, o "levado" é suspeito (o grupo não levava
resultados). Só leitura: usa o leitor da coleta (coleta/chn-1/ler_zuqiuziliao.py) e o cache dela.
Uso: python revisao/RC6/AS6/levados.py 1960 1961 ...
"""
import sys
sys.stdout.reconfigure(encoding="utf-8")
sys.path.insert(0, "coleta/chn-1")
import ler_zuqiuziliao as z  # noqa: E402

for ano in map(int, sys.argv[1:]):
    bl = z.blocos(z.linhas(ano))
    for i, b in enumerate(bl):
        n, nomes, cel = len(b["nomes"]), b["nomes"], b["celulas"]
        igual, novo = [], []
        for k in range(n):
            for c in range(k + 1, n):
                if len(cel[k][c]) != 1:
                    continue
                (x, y), = cel[k][c]
                for j in range(i):
                    a = bl[j]
                    if nomes[k] in a["nomes"] and nomes[c] in a["nomes"]:
                        kk, cc = a["nomes"].index(nomes[k]), a["nomes"].index(nomes[c])
                        ant = a["celulas"][kk][cc]
                        (igual if ant == [(x, y)] else novo).append(f"{nomes[k]}-{nomes[c]} {x}:{y} (antes {ant}, quadro {j})")
        if igual:
            print(ano, "quadro", i, nomes[:4], "| mesmo placar:", igual, "| jogaram de novo:", len(novo), novo[:3])
