import sys
from pac import ler, BASE
def cl(slug, temp, commit=None):
    return [r for r in ler(slug,"classificacao_final",commit) if r["temporada"]==temp]
def show(slug,temp,commit=None):
    for r in cl(slug,temp,commit):
        print("  ",r["posicao"],r["clube"],r["jogos"],r["pontos"],r["ajuste_pontos"],r["situacao"],"|",r["observacao"][:110])
for slug,temp in [("civ-1","2000"),("civ-1","2001")]:
    for c in (BASE[slug],None):
        print(slug,temp,c or "ATUAL")
        show(slug,temp,c)
    for c in (BASE[slug],None):
        print(" fases",c or "ATUAL",[ (r["ordem"],r["fase"],r["tipo"]) for r in ler(slug,"fases",c) if r["temporada"]==temp])
        print(" edicao",[ (r["campeao"],r["vice"],r["formato"]) for r in ler(slug,"edicoes",c) if r["temporada"]==temp])
