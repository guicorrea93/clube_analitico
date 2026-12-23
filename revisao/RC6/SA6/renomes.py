"""RC6/SA6: confere se a troca de nomes de clube é só renome (8c2778dd x atual): aplica o mapa ao pacote antigo e compara
partidas (sem id) e classificacao_final. Uso: PYTHONIOENCODING=utf-8 python -I revisao/RC6/SA6/renomes.py <slug> velho=novo ..."""
import csv, io, subprocess, sys
from collections import Counter
slug, mapa = sys.argv[1], dict(a.split("=", 1) for a in sys.argv[2:])
def ref(arq):
    r = subprocess.run(["git", "show", f"8c2778dd:data/coleta/{slug}/pacote/{arq}.csv"], capture_output=True)
    return list(csv.DictReader(io.StringIO(r.stdout.decode("utf-8"))))
def atu(arq):
    return list(csv.DictReader(open(f"data/coleta/{slug}/pacote/{arq}.csv", encoding="utf-8")))
CP = ["temporada", "fase", "grupo", "rodada", "data", "mandante", "visitante", "gols_mandante", "gols_visitante",
      "penaltis_mandante", "penaltis_visitante", "resultado_especial", "estadio", "cidade"]
def jogos(ps, m):
    return Counter(tuple(m.get(p[c], p[c]) if c in ("mandante", "visitante") else p[c] for c in CP) for p in ps)
a, r = jogos(atu("partidas"), {}), jogos(ref("partidas"), mapa)
print("partidas: só no antigo (com o mapa):", sum((r - a).values()), "só no atual:", sum((a - r).values()))
for k in list((r - a))[:30]:
    print("  ANTIGO", k)
for k in list((a - r))[:30]:
    print("  ATUAL ", k)
CC = ["temporada", "posicao", "clube", "jogos", "vitorias", "empates", "derrotas", "gols_pro", "gols_contra", "pontos", "situacao"]
ca = Counter(tuple(x[c] for c in CC) for x in atu("classificacao_final"))
cr = Counter(tuple(mapa.get(x[c], x[c]) if c == "clube" else x[c] for c in CC) for x in ref("classificacao_final"))
print("classificação: só no antigo:", sum((cr - ca).values()), "só no atual:", sum((ca - cr).values()))
for k in list(cr - ca)[:30]:
    print("  ANTIGO", k)
for k in list(ca - cr)[:30]:
    print("  ATUAL ", k)
