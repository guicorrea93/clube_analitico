"""Copa de la Liga de Chile (chi-copa-liga): a "Copa de la Liga Marathon 2026", 1 edição, 53 jogos. Fase 4 do plano único,
letra b; escopo aprovado pelo Guilherme em 23/12/2026 (uma competição por troféu, como a arg-copa-liga).

Competição oficial da ANFP, aprovada no Conselho de Presidentes de 13/10/2025: os 16 clubes da Liga de Primera 2026 em
quatro grupos de quatro (turno e returno, 48 jogos); os 1ºs de cada grupo nas semifinais (ida e volta; o 1º colocado com o
mando da volta) e a final em jogo único em campo neutro. O campeão vai à Libertadores e (desde 2027) à Supercopa.

Fontes (o importador comum das copas: coleta/comum-sulamerica/copa_rsssf.py, caminho `extras`):
- Wikipédia em espanhol (data/coleta/chi-copa-liga/wikipedia/): os anexos "Fase de grupos" (48 {{Partido}}), "Semifinales"
  (4) e "Final" (1) da Copa de la Liga de Chile 2026, com data, autores dos gols, estádio e público; o artigo da edição
  (es_2026.txt) traz as tabelas dos grupos (módulo Football table), conferidas com os jogos (conferir_tabelas.py), e o
  resumo (53 jogos, 145 gols); o artigo da competição (es_palmares.txt) dá o campeão;
- campeonatochileno.cl (site da ANFP; data/coleta/chi-copa-liga/oficial/2026_final.txt): a ficha da final confirma a data
  (14/11/2026), o estádio (Santa Laura) e o placar (3-0). A final, marcada para 18/07, foi adiada pelo sistema frontal.
- a RSSSF ainda não tem a temporada chilena de 2026: uma fonte só para os jogos (cada {{Partido}} leva o link da súmula
  oficial no campo "reporte").

O leitor do {{Partido}} com os autores dos gols é o da Supercopa (coleta/chi-supercopa/wiki_partido.py); o autor leva o nome
do artigo do jogador na Wikipédia (o alvo do link: "Luis Riveros Valenzuela", não o "Riveros" que a página mostra), para não
juntar dois jogadores de mesmo sobrenome no mesmo clube nos artilheiros. Os clubes são os do chi-1 (clubes_chi.py); nenhum
clube novo.

Uso: python coleta/chi-copa-liga/importar.py
"""
from __future__ import annotations

import importlib.util
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parent.parent
sys.path.insert(0, str(AQUI))
sys.path.insert(0, str(AQUI.parent / "comum-sulamerica"))
sys.path.insert(1, str(AQUI.parent / "chi-1"))
import autores  # noqa: E402  (o do chi-1)
import ler_rsssf  # noqa: E402  (o do chi-1)
from clubes_chi import CLUBES, clube  # noqa: E402
from copa_rsssf import Copa, EdicaoCopa, importar  # noqa: E402

_spec = importlib.util.spec_from_file_location("wiki_partido", AQUI.parent / "chi-supercopa" / "wiki_partido.py")
wiki_partido = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(wiki_partido)

SLUG = "chi-copa-liga"
RELATORIO = RAIZ / "docs" / "coleta" / f"{SLUG}.md"
WIKI = RAIZ / "data" / "coleta" / SLUG / "wikipedia"
GRU, SEM, FIN = "Fase de grupos", "Semifinal", "Final"
FASES = [(r"^NUNCA$", GRU), (r"^NUNCA$", SEM), (r"^NUNCA$", FIN)]
JOGOS_ESPERADOS = {GRU: 48, SEM: 4, FIN: 1}   # resumo do artigo da edição: 53 jogos, 145 gols


def jogos_2026() -> list:
    """Os 53 jogos dos três anexos da Wikipédia; a final em campo neutro (o estádio vai para a observação)."""
    js = (wiki_partido.partidos(WIKI / "es_2026_grupos.txt", "2026_grupos", GRU, completo=True)
          + wiki_partido.partidos(WIKI / "es_2026_semifinais.txt", "2026_semifinais", SEM, completo=True)
          + wiki_partido.partidos(WIKI / "es_2026_final.txt", "2026_final", FIN, neutro=True,
                                       completo=True))
    for f, n in JOGOS_ESPERADOS.items():
        assert sum(j.fase == f for j in js) == n, (f, sum(j.fase == f for j in js))
    assert sum(j.gm + j.gv for j in js) == 145, sum(j.gm + j.gv for j in js)
    assert all(j.data for j in js), [j for j in js if not j.data]
    assert all(j.grupo in "ABCD" and j.grupo for j in js if j.fase == GRU)
    for j in js:
        if j.fase == FIN:
            j.nota += ("; marcada para 18/07/2026 e adiada pelo sistema frontal daquela semana; a ficha oficial do "
                       "campeonatochileno.cl confirma a data, o estádio e o placar")
    return js


EDICOES = [
    EdicaoCopa("2026", 2026, 2026, "Copa de la Liga 2026 (Copa de la Liga Marathon)", [], fase_padrao=GRU, extras=jogos_2026,
               obs="1ª edição, de 20/03 a 14/11/2026: os 16 clubes da Liga de Primera 2026 em quatro grupos de quatro (turno "
                   "e returno); semifinais Unión La Calera 0-1 Coquimbo Unido e Coquimbo Unido 0-1 Unión La Calera "
                   "(Coquimbo 5-4 nos pênaltis), Ñublense 2-1 O'Higgins e O'Higgins 1-0 Ñublense (O'Higgins 4-2 nos "
                   "pênaltis); final Coquimbo Unido 3-0 O'Higgins em "
                   "14/11/2026 no Santa Laura (marcada para 18/07 e adiada pelo sistema frontal). Uma fonte só para os jogos "
                   "(os anexos da Wikipédia em espanhol; a RSSSF ainda não tem 2026); as tabelas dos grupos do artigo da "
                   "edição batem com os jogos; a data e o placar da final, com a ficha oficial do campeonatochileno.cl"),
]

COMPETICAO = {
    "slug": SLUG, "nome": "Copa de la Liga de Chile", "nome_curto": "Copa de la Liga", "tipo": "copa", "nivel": None,
    "pais": "CHI", "pais_nome": "Chile", "regiao": None, "confederacao": "CONMEBOL", "rotulo_painel": "Copa de la Liga de Chile",
    "menu_painel": "Chile · Copa de la Liga", "do_painel": "da Copa de la Liga de Chile", "o_painel": "a Copa de la Liga de Chile",
    "observacao": "Copa da liga oficial da ANFP desde 2026 (aprovada em 13/10/2025): os 16 clubes da Liga de Primera em quatro "
                  "grupos de quatro, semifinais em ida e volta e final em jogo único em campo neutro; o campeão vai à "
                  "Libertadores e, desde 2027, à Supercopa. A edição de 2026 vem da Wikipédia em espanhol (a RSSSF ainda não "
                  "a publicou); a de 2027 ainda não foi jogada."}

# Wikipédia em espanhol, "Copa de la Liga de Chile" (Historial)
CAMPEOES_WIKI = {"2026": "Coquimbo Unido"}

COPA = Copa(slug=SLUG, competicao=COMPETICAO, edicoes=EDICOES, fases=FASES, linhas=ler_rsssf.linhas, clube=clube,
            clubes=CLUBES, autores=autores, campeoes_wiki=CAMPEOES_WIKI, fases_pontos=[GRU],
            fonte_pagina="https://www.rsssf.org/tablesc/{pagina}.html")

if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    importar(COPA, RELATORIO)
    import conferir_tabelas   # noqa: E402  (as tabelas dos grupos do artigo da edição x os jogos do pacote)
    conferir_tabelas.anexar(RELATORIO)
