import sys
from pac import ler, BASE
slug=sys.argv[1]; temps=sys.argv[2].split(";"); commit=sys.argv[3] if len(sys.argv)>3 else None
C=ler(slug,"classificacao_final",commit)
for t in temps:
    print("==",t, commit or "ATUAL")
    for r in C:
        if r["temporada"]==t:
            print(f'  {r["posicao"]:>3} {r["clube"]:28} j{r["jogos"]:>3} p{r["pontos"]:>3} {r["gols_pro"]}-{r["gols_contra"]} aj{r["ajuste_pontos"]} {r["situacao"]:10} | {r["observacao"][:120]}')
