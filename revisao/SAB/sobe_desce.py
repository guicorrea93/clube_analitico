"""Revisão SAB: acessos e rebaixamentos entre a 1ª e a 2ª divisão do banco (só leitura).

Para cada edição da 2ª divisão: quem estava na 1ª no ano anterior (caiu) e quem está na 1ª no ano seguinte (subiu),
pela mesma regra do painel (movimentos(): ano_inicio, menor nível, nome do clube). Compara com o campeão e com os
rebaixados marcados na 1ª. Uso: python -I revisao/SAB/sobe_desce.py <pais> (arg|col|ecu|uru) > saida
"""
import sqlite3, sys
sys.stdout.reconfigure(encoding="utf-8")
from collections import defaultdict

pais = sys.argv[1]
con = sqlite3.connect("file:db/futebol.db?mode=ro", uri=True)


def eds(slug):
    return con.execute("""SELECT e.edicao_id, e.temporada, e.ano_inicio, e.ano_fim, e.campeao_id, e.vice_id
                          FROM edicao e JOIN competicao k USING (competicao_id) WHERE k.slug = ?
                          ORDER BY e.ano_inicio, e.edicao_id""", (slug,)).fetchall()


nome = dict(con.execute("SELECT clube_id, nome FROM clube"))
cls = defaultdict(dict)   # edicao -> clube -> situacao
for ed, cl, sit in con.execute("SELECT edicao_id, clube_id, situacao FROM classificacao_final"):
    cls[ed][cl] = sit
jog = defaultdict(set)    # edicao -> clubes com jogos
for ed, m, v in con.execute("SELECT p.edicao_id, mandante_id, visitante_id FROM partida p JOIN fase f USING (fase_id) WHERE f.nome NOT LIKE 'Desempate%'"):
    jog[ed].update((m, v))

n1, n2 = eds(f"{pais}-1"), eds(f"{pais}-2")
por_ano = {1: defaultdict(set), 2: defaultdict(set)}
for niv, lst in ((1, n1), (2, n2)):
    for e in lst:
        por_ano[niv][e[2]] |= set(cls[e[0]])
anos = sorted(set(por_ano[1]) | set(por_ano[2]))
reb1 = defaultdict(set)
for e in n1:
    for c, s in cls[e[0]].items():
        if s == "rebaixado":
            reb1[e[2]].add(c)

N = lambda s: ", ".join(sorted(nome[c] for c in s)) or "-"
for e in n2:
    ed, temp, a0, a1, camp, vice = e
    tab = set(cls[ed])
    ant = max((a for a in anos if a < a0), default=None)
    seg = min((a for a in anos if a > a0), default=None)
    subiu = {c for c in tab if seg in por_ano[1] and c in por_ano[1][seg]}
    caiu = {c for c in tab if ant in por_ano[1] and c in por_ano[1][ant]}
    # quem estava na 1ª em ant, saiu dela em a0 e não aparece em nenhuma divisão
    sumiu1 = set()
    if ant in por_ano[1] and a0 in por_ano[1]:
        sumiu1 = {c for c in por_ano[1][ant] - por_ano[1][a0] if c not in por_ano[2].get(a0, set())}
    # quem entrou na 1ª em seg sem estar na 1ª em a0 nem na 2ª em a0
    novos1 = set()
    if seg in por_ano[1] and a0 in por_ano[1]:
        novos1 = {c for c in por_ano[1][seg] - por_ano[1][a0] if c not in por_ano[2].get(a0, set())}
    alerta = []
    if camp and seg in por_ano[1] and camp not in por_ano[1][seg]:
        alerta.append(f"CAMPEÃO {nome[camp]} não está na 1ª em {seg}")
    if camp and camp not in tab and tab:
        alerta.append(f"CAMPEÃO {nome[camp]} fora da tabela")
    so_jogos = jog[ed] - tab
    if so_jogos and tab:
        alerta.append(f"com jogos e fora da tabela: {N(so_jogos)}")
    print(f"{temp:16s} | subiu: {N(subiu)} | veio da 1ª: {N(caiu)} | 1ª->sumiu: {N(sumiu1)} | 1ª novos sem 2ª: {N(novos1)}"
          + (" | " + " ; ".join(alerta) if alerta else ""))
