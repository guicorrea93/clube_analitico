"""BR26: jogos citados dentro do gols_texto de outro jogo: existem no pacote (mesma temporada, clubes parecidos, placar)?"""
import sys
sys.stdout.reconfigure(encoding="utf-8"); sys.path.insert(0, "revisao/RC6/BR26")
from comum import *
C = [("bra-ba-1", "2009", "Madre", "Poç", "2", "2"), ("bra-ce-1", "1928", "Fortaleza", "Fluminense", "6", "0"),
     ("bra-ce-1", "2002", "Ceará", "Boa Viagem", "4", "2"), ("bra-mg-1", "1957", "Asas", "Atlético", "3", "4"),
     ("bra-mg-1", "2004", "Social", "Caldense", "1", "2"), ("bra-pi-1", "1989", "Caiçara", "Quatro", "", ""),
     ("bra-pr-1", "1941", "Coritiba", "Athletico", "1", "0"), ("bra-pr-1", "2005", "Rio Branco", "Paraná", "0", "2"),
     ("bra-pr-1", "2005", "Nacional", "Londrina", "2", "0"), ("bra-pr-1", "2005", "Malutrom", "Iraty", "2", "0"),
     ("bra-rj-1", "1953", "Botafogo", "Bangu", "6", "0"), ("bra-rj-1", "1973", "Olaria", "América", "", ""),
     ("bra-ro-1", "2005", "Pimentense", "Ji-Paraná", "1", "1"), ("bra-se-1", "2006", "Riachuelo", "Guarany", "3", "0")]
for slug, t, m, v, gm, gv in C:
    ach = [r for r in show(ATUAL, slug, "partidas.csv") if r["temporada"] == t and r["mandante"].startswith(m) and r["visitante"].startswith(v)]
    print(slug, t, m, gm + "-" + gv, v, "=>", [(r["id"], r["data"], r["gols_mandante"] + "-" + r["gols_visitante"], r["resultado_especial"], r["fase"]) for r in ach])
