"""Promotion d'Honneur da Nova Caledônia (ncl-2): o 2º nível, abaixo da Division d'Honneur / Super Ligue (ncl-1). Grava o
pacote em data/coleta/ncl-2/pacote/ e o relatório em docs/coleta/ncl-2.md.

Escopo aprovado pelo Guilherme em 23/12/2026 (a recomendação da pesquisa de 22/12, coleta/comum-oceania/
pesquisa-fase3-2026-12-22.md, seção "Nova Caledônia", inclusive as decisões menores):
- nunca houve 2ª divisão nacional única: a Promotion d'Honneur (PH) é regional e em paralelo. Uma edição por temporada,
  com os nomes da ncl-1 ("2002", "2002/03" ... "2008/09", "2009", "2010", depois o ano civil), de 2002 a 2026, sem 2011,
  2012, 2021, 2024 e 2025 (nenhuma fonte tem a PH desses anos);
- a PH Nord e a PH Sud da Grande Terre (a PH Grande Terre única em 2013-2015) e, desde 2012, o Championnat des Îles (o
  torneio entre os campeões das PH de Lifou, Maré e Ouvéa) são grupos da 1ª fase ("Promotion d'Honneur"); as PH de
  Lifou, Maré e Ouvéa entram como grupos só onde há tabela ou jogos (2022 e 2026); de 2002 a 2011 as ligas de Lifou ficam
  fora (eram do 1º nível, na ncl-1);
- a barragem com os clubes do fim da Super Ligue (Promotion/Relegation Playoff: 2016, 2018, 2019, 2022 e 2023) entra como
  fase final ("Barragem"); a de 2017 foi cancelada (só na observação);
- os playoffs de 2020 (semifinais e final na PH Nord, quadrangular na PH Sud) entram como 2ª fase ("Playoff das PH"),
  sem a fase regular, que não tem fonte;
- 2013 (só os promovidos), 2015 (só os promovidos), 2019 e 2023 (só os campeões e a barragem) entram assim;
- sem campeão em todas as edições (D-31): não houve decisão entre os grupos (a barragem tem clubes da Super Ligue e não
  é decisão de título). O 1º de cada grupo vai na tabela do grupo e na observação; o promovido, na observação. Sem vice
  e sem classificação;
- pontuação 4-2-1 (vitória, empate, derrota), salvo a PH Nord de 2022 e 2026 (3-1-0); as deduções de pontos ficam nas
  tabelas publicadas como a RSSSF dá; as tabelas só com o topo ("Top of Table", 2003/04-2007/08) entram como a página traz,
  sem conferência;
- times B e de vila são clubes à parte; os nomes vêm da ncl-copa (clubes_ncl2.py), que já tem os da ncl-1.
Fora: tudo antes de 2002 (ligas de distrito, posição na pirâmide incerta), o 3º nível (Première Division) e as copas.

Parte 1 = 2002 a 2010 (10 edições); parte 2 = 2013 a 2026 (11 edições), no mesmo pacote.

Fontes: RSSSF (tablesn/newcal02 ... newcal2026; Les Nouvelles Calédoniennes até 2010, foot-nc.com e footnc.fr depois),
copiadas de data/coleta/ncl-1/rsssf/ para data/coleta/ncl-2/rsssf/; a newcal2026 baixada de novo em 23/12/2026 (a versão
de 9/12/2026, com a PH 2026; a cópia da ncl-1 é anterior). Linhas = numeração de rsssf_oce.texto(), começando em 1.

Uso: python coleta/ncl-2/importar.py
"""
from __future__ import annotations

import csv
import json
import re
import sys
from collections import defaultdict
from pathlib import Path

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parent.parent
sys.path.insert(0, str(AQUI.parent / "comum-oceania"))
sys.path.insert(0, str(AQUI))
import rsssf_oce  # noqa: E402
import clubes_ncl2  # noqa: E402

SLUG = "ncl-2"
PASTA = RAIZ / "data" / "coleta" / SLUG
PACOTE = PASTA / "pacote"
RSSSF = PASTA / "rsssf"
RELATORIO = RAIZ / "docs" / "coleta" / f"{SLUG}.md"
F1, PLAY, BARR = "Promotion d'Honneur", "Playoff das PH", "Barragem"
NORD, SUD, GT, ILES = "PH Nord", "PH Sud", "PH Grande Terre", "Championnat des Îles"
LIFOU, MARE, OUVEA = "PH Lifou", "PH Maré", "PH Ouvéa"

# Edições: temporada, ano_inicio, ano_fim, parte, trechos de jogos (página, linha inicial, final, fase, grupo) e tabelas
# (grupo, página, linhas, tipo): tipo "final" (tabela final completa), "topo" (só o topo, como a página dá: entra, sem
# conferência), "parcial" (do meio da temporada: só para a conferência, não entra no pacote). MANUAL = linhas digitadas
# da página (tabelas só com pontos, clubes excluídos com "-."), (pos, nome, j, v, e, d, gp, gc, pts).
E = dict
EDICOES = [
    E(t="2002", a0=2002, a1=2002, parte=1,
      jogos=[("newcal02", 391, 512, F1, NORD), ("newcal02", 530, 677, F1, SUD)],
      tabs=[(NORD, "newcal02", 514, 523, "final"), (SUD, "newcal02", 680, 690, "final")]),
    E(t="2002/03", a0=2002, a1=2003, parte=1,
      jogos=[("newcal03", 384, 500, F1, NORD), ("newcal03", 523, 653, F1, SUD)],
      tabs=[(NORD, "newcal03", 503, 512, "final"), (SUD, "newcal03", 656, 665, "final")]),
    E(t="2003/04", a0=2003, a1=2004, parte=1,
      jogos=[("newcal04", 459, 586, F1, SUD), ("newcal04", 601, 725, F1, NORD)],
      tabs=[(SUD, "newcal04", 589, 598, "topo"), (NORD, "newcal04", 728, 739, "topo")]),
    E(t="2004/05", a0=2004, a1=2005, parte=1,
      jogos=[("newcal05", 406, 537, F1, SUD), ("newcal05", 553, 649, F1, NORD)],
      tabs=[(SUD, "newcal05", 540, 549, "final"), (NORD, "newcal05", 652, 658, "final")]),
    E(t="2005/06", a0=2005, a1=2006, parte=1,
      jogos=[("newcal06", 504, 646, F1, SUD), ("newcal06", 664, 753, F1, NORD)],
      tabs=[(SUD, "newcal06", 649, 660, "topo"), (NORD, "newcal06", 756, 762, "topo")]),
    E(t="2006/07", a0=2006, a1=2007, parte=1,
      jogos=[("newcal07", 428, 613, F1, SUD), ("newcal07", 628, 780, F1, NORD)],
      tabs=[(SUD, "newcal07", 616, 625, "topo"), (NORD, None, 0, 0, "topo")]),
    E(t="2007/08", a0=2007, a1=2008, parte=1,
      jogos=[("newcal08", 579, 730, F1, NORD), ("newcal08", 735, 903, F1, SUD)],
      tabs=[(NORD, None, 0, 0, "topo"), (SUD, "newcal08", 906, 907, "topo")]),
    E(t="2008/09", a0=2008, a1=2009, parte=1,
      jogos=[("newcal09", 712, 908, F1, NORD), ("newcal09", 956, 1104, F1, SUD)],
      tabs=[(NORD, "newcal09", 697, 708, "final"), (SUD, "newcal09", 931, 942, "final")]),
    E(t="2009", a0=2009, a1=2009, parte=1,
      jogos=[("newcal2009", 320, 416, F1, NORD), ("newcal2009", 434, 569, F1, SUD)],
      tabs=[(NORD, "newcal2009", 419, 428, "final"), (SUD, "newcal2009", 572, 583, "final")]),
    E(t="2010", a0=2010, a1=2010, parte=1,
      jogos=[("newcal2010", 390, 413, F1, NORD), ("newcal2010", 443, 496, F1, SUD)],
      tabs=[(NORD, "newcal2010", 381, 388, "parcial"), (SUD, "newcal2010", 429, 439, "parcial")]),
    E(t="2013", a0=2013, a1=2013, parte=2, jogos=[], tabs=[(GT, None, 0, 0, "topo"), (ILES, None, 0, 0, "topo")]),
    E(t="2014", a0=2014, a1=2014, parte=2, jogos=[("newcal2014", 368, 373, F1, ILES)],
      tabs=[(GT, "newcal2014", 348, 359, "final")]),
    E(t="2015", a0=2015, a1=2015, parte=2, jogos=[], tabs=[(GT, None, 0, 0, "topo"), (ILES, None, 0, 0, "topo")]),
    E(t="2016", a0=2016, a1=2017, parte=2, jogos=[("newcal2016", 475, 494, F1, ILES), ("newcal2016", 370, 380, BARR, "")],
      tabs=[(NORD, None, 0, 0, "topo"), (SUD, None, 0, 0, "topo")]),
    E(t="2017", a0=2017, a1=2017, parte=2, jogos=[("newcal2017", 396, 404, F1, ILES)],
      tabs=[(NORD, "newcal2017", 355, 367, "final"), (SUD, "newcal2017", 377, 389, "final")]),
    E(t="2018", a0=2018, a1=2019, parte=2, jogos=[("newcal2018", 397, 411, F1, ILES), ("newcal2018", 338, 349, BARR, "")],
      tabs=[(NORD, None, 0, 0, "topo"), (SUD, None, 0, 0, "topo")]),
    E(t="2019", a0=2019, a1=2019, parte=2, jogos=[("newcal2019", 211, 222, BARR, "")],
      tabs=[(NORD, None, 0, 0, "topo"), (SUD, None, 0, 0, "topo"), (ILES, None, 0, 0, "topo")]),
    E(t="2020", a0=2020, a1=2021, parte=2,
      jogos=[("newcal2020", 301, 307, F1, ILES), ("newcal2020", 259, 267, PLAY, NORD), ("newcal2020", 268, 283, PLAY, SUD)],
      tabs=[(SUD, "newcal2020", 286, 289, "final")]),
    E(t="2022", a0=2022, a1=2022, parte=2,
      jogos=[("newcal2022", 490, 498, F1, LIFOU), ("newcal2022", 527, 548, F1, ILES), ("newcal2022", 291, 303, BARR, "")],
      tabs=[(NORD, "newcal2022", 429, 441, "final"), (SUD, "newcal2022", 449, 464, "final"),
            (LIFOU, "newcal2022", 474, 484, "final"), (OUVEA, "newcal2022", 517, 520, "final")]),
    E(t="2023", a0=2023, a1=2023, parte=2, jogos=[("newcal2023", 282, 299, BARR, "")],
      tabs=[(NORD, None, 0, 0, "topo"), (SUD, None, 0, 0, "topo"), (ILES, None, 0, 0, "topo")]),
    E(t="2026", a0=2026, a1=2026, parte=2,
      jogos=[("newcal2026", 354, 440, F1, LIFOU), ("newcal2026", 466, 518, F1, MARE), ("newcal2026", 542, 592, F1, OUVEA),
             ("newcal2026", 605, 620, F1, ILES)],
      tabs=[(NORD, "newcal2026", 309, 320, "final"), (SUD, "newcal2026", 326, 339, "final"),
            (LIFOU, "newcal2026", 444, 451, "final"), (MARE, "newcal2026", 522, 527, "final"),
            (OUVEA, "newcal2026", 596, 601, "final"), (ILES, "newcal2026", 623, 626, "final")]),
]
# linhas de tabela que o leitor comum não lê (só pontos, clube excluído com "-.", só o nome): (temporada, grupo) -> linhas
_ = None
MANUAL = {
    ("2003/04", SUD): [(1, "CA Saint-Louis", 18, 13, 3, 2, _, _, 60), (2, "Thio Sport", 18, _, _, _, _, _, 56),
                       (3, "ASC Boulouparis", 17, 11, 2, 4, _, _, 52), (4, "AS Wet", _, _, _, _, _, _, _),
                       (5, "CS Traput", _, _, _, _, _, _, _), (9, "CMO La Foa", 18, _, _, _, _, _, 29),
                       (10, "ESN", 18, _, _, _, _, _, 26)],
    ("2003/04", NORD): [(1, "RS Koumac", 16, _, _, _, _, _, 52), (2, "FC Koh", 16, 14, 2, 0, 60, 18, 51),
                        (3, "Stade Koniambo", 16, _, _, _, _, _, 43), (4, "JS Tiéta (Voh)", 16, _, _, _, _, _, 43),
                        (5, "SC Ponérihouen", 15, _, _, _, _, _, 37), (6, "AO Nepoui", 15, _, _, _, _, _, 33),
                        (7, "JS Amoa", 16, _, _, _, _, _, 27), (8, "AS Diahot-Bondé", 16, _, _, _, _, _, 24),
                        (9, "Méhoué", 16, _, _, _, _, _, 23)],
    ("2005/06", SUD): [(1, "AS Lössi", 17, 14, 1, 2, 81, 26, 60), (2, "Gaïtcha FCN", 17, 13, 4, 2, _, _, 54),
                       (3, "JS Ny", _, _, _, _, _, _, _), (4, "AS Kunié", _, _, _, _, _, _, _),
                       (5, "CA Saint-Louis", _, _, _, _, _, _, _), (6, "ASC Boulouparis", _, _, _, _, _, _, _),
                       (7, "Tiga Sport", _, _, _, _, _, _, _), (8, "AS Wet", _, _, _, _, _, _, _),
                       (9, "Olympique", _, _, _, _, _, _, _), (_, "AS Auteuil", _, _, _, _, _, _, _)],
    ("2005/06", NORD): [(1, "AS Témala Ouélisse", 13, 9, 2, 2, 33, 19, 42), (2, "Hienghène Sports", 13, 8, 0, 5, 55, _, 37),
                        (3, "SC Ponérihouen", 12, 6, 3, 3, _, _, 32), (7, "JS Tiéta", _, _, _, _, _, _, _),
                        (_, "AS Paouta", _, _, _, _, _, _, _)],
    ("2006/07", SUD): [(1, "Gaïtcha FCN", 18, 12, 3, 3, _, _, 57), (2, "Mouli Sport", 18, 10, 4, 4, _, _, 52),
                       (3, "JS Ny", 18, _, _, _, _, _, 51), (4, "AS Kunié", 18, 9, 3, 6, _, _, 48),
                       (8, "JS Maré", _, _, _, _, _, _, _), (9, "Tiga Sport", _, _, _, _, _, _, _),
                       (10, "Olympique", _, _, _, _, _, _, _)],
    ("2006/07", NORD): [(1, "Hienghène Sports", _, _, _, _, _, _, 57)],
    ("2007/08", NORD): [(1, "Hienghène Sport", _, _, _, _, _, _, _)],
    ("2008/09", SUD): [(_, "JS Maré", 8, 3, 3, 2, 22, 18, 20)],
    ("2010", SUD): [(_, "FC Thuahaïck", 5, 0, 0, 5, 7, 40, 5)],
    ("2013", GT): [(_, "FC Auteuil", _, _, _, _, _, _, _), (_, "AGJP", _, _, _, _, _, _, _)],
    ("2013", ILES): [(1, "AS Kirikitr", _, _, _, _, _, _, _)],
    ("2014", GT): [(_, "JS Maré", 9, 0, 0, 9, 17, 44, 0)],
    ("2015", GT): [(_, "RC Poindimié", _, _, _, _, _, _, _), (_, "USC", _, _, _, _, _, _, _)],
    ("2015", ILES): [(1, "Horizon Patho", _, _, _, _, _, _, _)],
    ("2016", NORD): [(_, "JS Baco", _, _, _, _, _, _, _)],
    ("2016", SUD): [(_, "AGJP", _, _, _, _, _, _, _)],
    ("2017", NORD): [(_, "AS Goa", 11, 8, 0, 3, 48, 28, 0), (_, "FC Mahamate", 11, 1, 0, 10, 23, 55, 0)],
    ("2018", NORD): [(1, "JS Baco", _, _, _, _, _, _, _)],
    ("2018", SUD): [(1, "Dumbéa FC", _, _, _, _, _, _, _)],
    ("2019", NORD): [(1, "JS Baco", _, _, _, _, _, _, _)],
    ("2019", SUD): [(1, "AS Kunié", _, _, _, _, _, _, _)],
    ("2019", ILES): [(1, "AS Qanono", _, _, _, _, _, _, _)],
    ("2022", NORD): [(_, "US Gélima", 8, 1, 1, 6, 21, 29, 3), (_, "AS Grand Nord", _, _, _, _, _, _, _)],
    ("2022", SUD): [(_, "SC IAAI Dumbéa", 23, 3, 2, 18, 26, 113, 30)],
    ("2023", NORD): [(1, "RC Poindimié", _, _, _, _, _, _, _)],
    ("2023", SUD): [(1, "CA Saint-Louis", _, _, _, _, _, _, _)],
    ("2023", ILES): [(1, "Waguelilo Kapital", _, _, _, _, _, _, _)],
    ("2026", NORD): [(_, "Vook Olympique (Voh)", 9, 1, 2, 6, 14, 42, 5)],
    ("2026", SUD): [(_, "Mouli Sports", 11, 2, 3, 6, 30, 33, 14), (_, "CMO La Foa", 11, 0, 0, 11, 8, 122, 9)],
}
# grupos sem conferência: a PH Lifou de 2022 só tem os jogos do playoff do 2º lugar, não os da tabela
SEM_CONF = {("2022", LIFOU)}
# erros e quebras da página (linha -> (trecho antigo, novo)), cada um com o motivo
CONSERTA = {
    ("newcal04", 475): ("Ropund 6", "Round 6"),                     # erro de digitação
    ("newcal04", 611): ("Round ?", "Round 99"),                     # rodada desconhecida (vira vazia)
    ("newcal06", 586): ("forfait Auteuil;", "forfait Auteuil; later annulled]"),   # a nota continua na linha de baixo
    ("newcal06", 587): ("     later annulled]", ""),
    ("newcal09", 737): ("[between Jan 24 and Feb 21?]", "[date unknown, between Jan 24 and Feb 21?]"),
    ("newcal07", 478): ("Round 6 - ppd", "Round 6"),
    ("newcal08", 646): ("Hienghène port", "Hienghène Sport"),
    ("newcal2022", 539): ("[Nov ?]", "[date unknown, Nov]"),
    ("newcal03", 572): ("[postponed matches, rescheduled Jan 25]", "[Jan 25, postponed matches, rescheduled]"),
    ("newcal2009", 576): ("18  9  2 10 39-39", "18  9  2  7 39-39"),   # 9+2+10 = 21: a conta (pontos e jogos) dá 7 derrotas
    ("newcal2026", 527): ("Horizon Patho 2 ", "Horizon Patho II"),     # nome com número quebra a linha da tabela
    # NCL2-002 (revisão de 23/12/2026): o Thio Sport jogava a 1ª divisão em 2007/08 (ncl-1); o "AS Wet 2-0 Thio Sport [?]"
    # não é jogo da PH Sud (a tabela não o tem; amistoso ou copa): sai, com a nota na edição
    ("newcal08", 758): ("AS Wet              2-0 Thio Sport            [?]", ""),
}
# jogos sem rodada conhecida no meio de uma rodada (2007/08, PH Sud: resultados soltos do AS Kunié e do AS Wet)
SEM_RODADA = {("newcal08", n) for n in range(747, 762)}
OBS = {
    "2002": "PH Nord: 1º AS Poum (\"Champions, Promoted\" na tabela; a nota da RSSSF diz que subiu o FC Koh, \"que terminou "
            "em 2º\", mas a tabela põe o FC Koh em 3º e o Sporting Ponérihouen em 2º); PH Sud: 1º USC Nouméa, que subiu com o "
            "Olympique Nouméa (3º, \"promovido no lugar do JS Ouvéa\", 2º)",
    "2002/03": "PH Nord: 1º e promovido ASLN Kouaoua (todos os clubes perderam 9 pontos por falta de técnico diplomado); "
               "PH Sud: 1º CA Saint-Louis na tabela, mas a RSSSF dá como campeão e promovido o Gaïtcha FC (2º, com um "
               "jogo a menos); muitas rodadas só com o calendário",
    "2003/04": "PH Sud: 1º e promovido CA Saint-Louis; ESN rebaixado; PH Nord: 1º e promovido RS Koumac (o FC Koh, 2º com "
               "9 pontos a menos, e o AO Népoui e o AS Diahot-Bondé foram rebaixados à força, com o AS Méhoué); o JS "
               "Paouta desistiu antes do começo; as tabelas finais só têm parte dos números",
    "2004/05": "PH Sud: 1º Thio Sport; PH Nord: 1º Hienghène Sport, mas nem ele nem o JS Tiéta (2º) cumpriam as condições "
               "para a Division d'Honneur, e o Stade Koniambo (3º) foi convidado a subir; a tabela da PH Nord não tem os "
               "gols da 5ª rodada",
    "2005/06": "PH Sud: 1º e promovido AS Lössi (o AS Auteuil foi excluído depois de 3 faltas e os jogos dele do 2º turno "
               "foram anulados); PH Nord: 1º e promovido AS Témala-Ouélisse (o AS Paouta foi excluído); só o topo das "
               "tabelas finais",
    "2006/07": "PH Sud: 1º e promovido Gaïtcha FC (Tiga Sport e Olympique rebaixados); PH Nord: campeão e promovido Hienghène "
               "Sport (57 pontos; o Stade Koniambo desistiu antes do começo e o JS Tiéta foi rebaixado por W.O.); a PH Nord "
               "não tem tabela final (a última é de 25/03)",
    "2007/08": "PH Nord: campeão Hienghène Sport (sem tabela final; o RS Koumac virou AS Grand Nord); PH Sud: 1º e promovido "
               "AS Mouli (Mouli Sport), AS Wet rebaixado; a PH Sud só tem o topo da tabela final; fica fora o \"AS Wet 2-0 Thio "
               "Sport [?]\" de 20/10/2007, que a RSSSF põe entre os jogos da PH Sud com \"?\": o Thio Sport jogava a 1ª "
               "divisão (NCL2-002)",
    "2008/09": "PH Nord: 1º e promovido RC Poindimié; PH Sud: 1º e promovido Gaïtcha FC (o JS Maré foi excluído por dívidas "
               "e todos os jogos dele anulados); deduções de pontos por falta de treinadores e de times de base",
    "2009": "PH Nord: 1º e promovido JS Baco (US Gélima rebaixado); PH Sud: 1º e promovido AS Kunié (o JS Ny caiu no lugar "
            "do FC Thuahaïck); deduções por falta de árbitros e de times de base",
    "2010": "só as primeiras rodadas (PH Nord até a 3ª, PH Sud até a 6ª); sem o 1º de cada grupo; o FC Thuahaïck foi "
            "excluído da PH Sud e os jogos dele anulados; em 2010 os campeões das PH jogavam um \"play-in\" com os dois "
            "últimos da Super Ligue (Wikipédia em francês), sem fonte dos jogos",
    "2013": "PH Grande Terre única: subiram os dois primeiros, FC Auteuil e AGJP (a RSSSF não diz a ordem); Championnat "
            "des Îles: AS Kirikitr (campeão e promovido); sem jogos nem tabela",
    "2014": "PH Grande Terre única: 1º e promovido JS Baco, 2º e promovido FC Bélep (o JS Maré saiu depois do 1º turno; "
            "a tabela tem as deduções decididas depois do fim); Championnat des Îles: só a final (ES Wacaélé 3-1 FC "
            "Lito, a RSSSF escreve \"AS Lito\")",
    "2015": "só os promovidos: RC Poindimié e USC Nouméa (Grande Terre; a RSSSF não diz se a PH foi única ou em Nord e Sud) e "
            "AS Horizon Patho (campeão do Championnat des Îles); sem jogos nem tabela",
    "2016": "PH Nord: promovido JS Baco; PH Sud: promovido AGJP (sem tabela); Championnat des Îles: ES Wacaélé (semifinais, "
            "3º lugar e final em Lifou); barragem em ida e volta (março de 2017) entre o ES Wacaélé e o AS Horizon Patho "
            "(pior clube das ilhas na Super Ligue): os dois ficaram onde estavam",
    "2017": "PH Nord: 1º AS Grand Nord (o AS Goa e o FC Mahamaté desistiram no meio e perderam todos os pontos); PH Sud: 1º "
            "Thio Sport; Championnat des Îles: Trio Kedeigne; a barragem (FC Bélep, Thio Sport, AS Grand Nord e Trio "
            "Kedeigne) foi cancelada porque o FC Bélep e o AS Grand Nord não tiveram licença: subiram Thio Sport e Trio "
            "Kedeigne; deduções enormes por falta de árbitros e de times de base",
    "2018": "PH Nord: campeão JS Baco; PH Sud: campeão Dumbéa FC (sem tabela); Championnat des Îles: ES Wacaélé; barragem "
            "em 09/03/2019 (semifinais; só o ES Wacaélé subiu)",
    "2019": "PH Nord: campeão JS Baco; PH Sud: campeão AS Kunié; Championnat des Îles: AS Qanono (a RSSSF tem a "
            "classificação de Lifou sem números, o playoff de Lifou e o calendário de Maré, que ficam de fora); barragem "
            "em 14/12 (semifinais): subiram JS Baco e AS Kunié, o Trio Kedeigne caiu",
    "2020": "só os playoffs: PH Nord, campeão e promovido RC Poindimié (semifinais e final); PH Sud, promovido Dumbéa FC "
            "(quadrangular); Championnat des Îles 2020/21 (janeiro de 2021): AS Qanono, promovido; os jogos das ilhas "
            "antes dele (Qanono 5-0 Trio Sport em Lifou; Étoile de Banoutr 3-1 Perruches na final de Ouvéa) só aqui",
    "2022": "PH Nord (3-1-0, com bônus administrativos): 1º SC Ponérihouen (US Gélima e AS Grand Nord excluídos); PH Sud: 1º "
            "ASC Gaïca (o SC IAAI Dumbéa excluído e os jogos dele anulados); PH Lifou: 1º Trio Kedeigne (o Drehu AC ficou "
            "com a 2ª vaga pelo playoff); PH Maré: ES Wacaélé e Central Sport (só os nomes dos 4 clubes, fora: sem tabela "
            "nem jogos); PH Ouvéa: 1º Étoile de Banoutr; Championnat des Îles: Trio Kedeigne; barragem em dezembro: o ASC "
            "Gaïca subiu",
    "2023": "PH Nord: campeão RC Poindimié; PH Sud: campeão CA Saint-Louis; Championnat des Îles: Waguelilo Kapital (sem "
            "tabelas nem jogos); barragem em 11 e 12/11 em Nouméa: subiu o CA Saint-Louis, caiu o AS Wetr",
    "2026": "PH Nord (3-1-0): 1º e promovido Frégate Nakéty (o Vook Olympique saiu depois do 1º turno); PH Sud: 1º e "
            "promovido FC Bélep (tabela de 01/12/2026, pode faltar rodada; CMO La Foa e AS Mouli saíram depois do 1º "
            "turno); PH Lifou: 1º AS Qanono; PH Maré: 1º ES Wacaélé; PH Ouvéa: 1º Inter Bounatcha; Championnat des Îles: "
            "AS Qanono, promovido (fonte: footnc.fr)",
}
CRIT = {
    F1: "as Promotion d'Honneur regionais em paralelo, abaixo da Division d'Honneur / Super Ligue (a PH Nord e a PH Sud da "
        "Grande Terre, ou a PH Grande Terre única; desde 2012 também o Championnat des Îles entre os campeões das PH de "
        "Lifou, Maré e Ouvéa); o 1º de cada uma sobe (ou joga a barragem); não há decisão entre elas",
    PLAY: "playoff de cada PH depois da fase regular (sem fonte): semifinais e final na PH Nord, quadrangular na PH Sud",
    BARR: "barragem (Promotion/Relegation Playoff) entre os campeões das PH e os últimos da Super Ligue; quem vence fica "
          "(ou sobe) na Super Ligue",
}


def linhas(pag: str) -> list[str]:
    ls = [l.replace("–", "-").replace("—", "-") for l in rsssf_oce.texto(RSSSF / f"{pag}.html")]
    for (pg, n), (antes, depois) in CONSERTA.items():
        if pg == pag:
            assert antes in ls[n - 1], (pg, n, ls[n - 1])
            ls[n - 1] = ls[n - 1].replace(antes, depois)
    return ls


_SEM_DATA = re.compile(r"later|ppd|date\?|advance|postponed|^[A-Z][a-z]{2}$")


def prep(l: str) -> str:
    """bt/lt (só o vencedor), drw (empate sem placar) e "lt?"/"drw?": o leitor comum não lê (como na tuv-1). Linha só com
    "[played later]", "[later]", "[ppd]", "[date?]", "[Mar]": os jogos de baixo ficam sem data (sem isso herdavam a data
    de cima, e o texto ia para os autores do jogo de cima)."""
    s = l.strip()
    so_colchete = s.startswith("[") and s.endswith("]") and s.count("[") == 1 and not s.startswith("[*")
    com_data = rsssf_oce._linha_de_data(s) or ((dt := rsssf_oce._data_com_texto(s)) and dt[1])
    if so_colchete and not com_data and _SEM_DATA.search(s[1:-1]):
        return f"[date unknown, {s[1:-1]}]"
    m = re.match(r"^(\S.*?)\s+(bt|lt|drw)(\?)?\s+(\S.*?)\s*$", l)
    if not m:
        return l
    a, op, duv, b = m[1], m[2], m[3], m[4]
    marca = f"[{op}{'?' if duv else ''}]"
    if "[" in b:
        b = b.replace("[", marca[:-1] + "; ", 1)
    else:
        b = f"{b}  {marca}"
    placar = {"bt": "w-l", "lt": "l-w", "drw": "0-0"}[op]
    return f"{a}  {placar}  {b}"


def tabela(pag: str, ini: int, fim: int) -> list[dict]:
    ls = linhas(pag)
    out = []
    for l in ls[ini - 1:fim]:
        r = rsssf_oce.linha_tabela(l)
        if r and not r["nome"].lower().startswith("record"):
            out.append(r)
    return out


def _quem(txt: str, j, ed: str) -> str | None:
    """Clube que não compareceu / perdeu os pontos, pela nota ("forfait X", "X forfeited", "forfeit X", "X dns")."""
    m = re.search(r"forfait\s+([A-Z][\w'. -]*?)(?:[,;\]]|$)|forfeit\s+([A-Z][\w'. -]*?)(?:[,;\]]|$)|"
                  r"([A-Z][\w'. -]*?)\s+(?:forfeited|dns|forfait)\b", txt)
    if not m:
        return None
    nome = (m[1] or m[2] or m[3]).strip()
    k = rsssf_oce.chave(nome)
    for lado, n in (("m", j.mandante), ("v", j.visitante)):
        kk = rsssf_oce.chave(n)
        if k and (k in kk or kk in k or k.split()[-1] in kk.split()):
            return lado
    return None


def resultado(j, cm: str, cv: str) -> tuple:
    """(gm, gv, resultado_especial, observações, conta): conta = como a conferência soma o jogo ("placar", "v_m", "v_v",
    "emp", "derrota_ambos" ou None)."""
    nota = j.nota or ""
    obs = []
    # notas que o leitor comum acrescenta (data aproximada ou desconhecida): à parte da nota da página
    extra = re.findall(r"data aproximada \(RSSSF\)|data desconhecida \(RSSSF: [^)]*\)|"
                       r"data entre [^()]*\(a página dá só o intervalo\)(?:; data incerta \(a página: \"[^\"]*\"\))?", nota)   # o intervalo: D-228
    for x in extra:
        nota = nota.replace(x, "")
    nota = re.sub(r"^[;\s]+|[;\s]+$", "", re.sub(r";\s*;", ";", nota))
    gm, gv = j.gm, j.gv
    if j.especial == "wo_m" and re.search(r"\sw/o\s", j.texto):
        j.especial = "awd"   # "A w/o B": o leitor comum dá W.O. do A desde 23/12; aqui o ramo "awd" lê o placar dado e o "forfait"
    duv = "?" in (re.search(r"\[(bt|lt|drw)\?\]|(bt|lt|drw)\?", nota) or [""])[0]
    marca = re.search(r"\b(bt|lt|drw)\??(?=;|\]|$)", nota)
    resto = re.sub(r"\b(bt|lt|drw)\??(;\s*)?", "", nota).strip(" ;")
    if resto:
        obs.append(f"RSSSF: [{resto}]")
    obs += [x.replace("date unknown, ", "") for x in extra]
    if re.search(r"annul", nota, re.I) or (j.especial == "n/p" and re.search(r"annul|origin", nota, re.I)):
        obs.insert(0, "anulado" + (f" (placar em campo {gm}-{gv})" if gm is not None else "") + "; não vale na tabela")
        return None, None, "n/p", obs, None
    if j.especial == "n/p":
        if j.gm_of is not None and not re.search(r"probabl", nota, re.I):
            obs.insert(0, "não jogado: placar dado fora de campo")
            return j.gm_of, j.gv_of, "awd", obs, "placar"
        obs.insert(0, "não jogado")
        return None, None, "n/p", obs, None
    if j.especial == "abd":
        obs.insert(0, "abandonado; não vale na tabela")
        return None, None, "abd", obs, None
    if marca and marca[1] == "drw":
        if (m := re.search(r"later awarded to ([A-Z][\w'. -]+)", nota)):
            lado = "m" if rsssf_oce.chave(m[1]) in rsssf_oce.chave(j.mandante) else "v"
            obs.insert(0, f"empate em campo, sem placar conhecido; vitória dada depois ao {cm if lado == 'm' else cv}")
            return None, None, "wo", obs, "v_" + lado
        obs.insert(0, "empate sem placar conhecido (a RSSSF diz só que foi empate" + (", com \"?\")" if duv else ")"))
        return None, None, "emp", obs, "emp"
    if j.especial in rsssf_oce.COM_VENCEDOR:
        venc = cm if j.especial[-1] == "m" else cv
        if marca:   # "bt"/"lt": vitória sem placar conhecido, jogo disputado (código próprio desde a revisão de 23/12, NCL2-003)
            obs.insert(0, f"vitória do {venc} sem placar conhecido (a RSSSF diz só quem venceu" + (", com \"?\")" if duv else ")"))
            return None, None, "vit_" + j.especial[-1], obs, "v_" + j.especial[-1]
        obs.insert(0, f"W.O.: vitória do {venc} sem placar")
        return None, None, "wo", obs, "v_" + j.especial[-1]
    if j.especial == "awd":
        if j.gm_of is not None:
            obs.insert(0, f"W.O. / decisão fora de campo: placar dado {j.gm_of}-{j.gv_of}" +
                       (f" (em campo {gm}-{gv})" if gm is not None and (gm, gv) != (j.gm_of, j.gv_of) else ""))
            return j.gm_of, j.gv_of, "awd", obs, "placar"
        if re.search(r"both", nota, re.I):
            obs.insert(0, "derrota para os dois clubes (os dois não compareceram)")
            return None, None, "awd", obs, "derrota_ambos"
        perdeu = _quem(nota, j, "")
        lado = "v" if perdeu == "m" else "m"   # "A w/o B" sem nota: vitória do da esquerda
        venc = cm if lado == "m" else cv
        obs.insert(0, f"W.O.: vitória do {venc} sem placar")
        return None, None, "wo", obs, "v_" + lado
    if j.gm_of is not None and (j.gm_of, j.gv_of) != (gm, gv):
        obs.insert(0, f"placar dado {j.gm_of}-{j.gv_of} (em campo {gm}-{gv})")
        return j.gm_of, j.gv_of, "awd", obs, "placar"
    if gm is None:
        return None, None, None, obs, None
    return gm, gv, "", obs, "placar"


_ETAPA = [(r"third place", "3º lugar"), (r"semi", "semifinal"), (r"final", "final"), (r"first leg", "ida"),
          (r"second leg", "volta"), (r"round 1|^\[nov", "1ª fase")]


def etapa(secao: str) -> str:
    for rx, nome in _ETAPA:
        if re.search(rx, secao or "", re.I):
            return nome
    return ""


def ler_jogos(ed: dict) -> list[dict]:
    out = []
    for pag, ini, fim, fase, grupo in ed["jogos"]:
        ls = linhas(pag)
        trecho = [prep(l) for l in ls[ini - 1:fim]]
        jogos, _t = rsssf_oce.ler(trecho, ed["a0"], ed["a1"])
        for j in jogos:
            n = ini + j.linha
            clubes_ncl2.grupo_lifou[0] = grupo == LIFOU
            cm, cv = clubes_ncl2.clube(j.mandante, ed["a0"], ed["t"]), clubes_ncl2.clube(j.visitante, ed["a0"], ed["t"])
            clubes_ncl2.grupo_lifou[0] = False
            gm, gv, esp, obs, conta = resultado(j, cm, cv)
            if esp is None:
                continue   # sem placar nem resultado
            data = j.data or ""
            if data and ed["a1"] > ed["a0"]:   # temporada que cruza o ano: julho a dezembro no 1º ano (como na ncl-1)
                data = f"{ed['a0'] if int(data[5:7]) >= 7 else ed['a1']}{data[4:]}"
            rodada = None if j.rodada == 99 or (pag, n) in SEM_RODADA else j.rodada
            et = etapa(j.secao) if grupo in (ILES, "") or fase == PLAY and grupo == NORD or \
                (grupo == LIFOU and ed["t"] == "2022") else ""
            if grupo == LIFOU and ed["t"] == "2022":
                et = "playoff do 2º lugar de Lifou (vaga no Championnat des Îles): " + et
            if et:
                obs.insert(0, et)
                rodada = None
            out.append(dict(fase=fase, grupo=grupo, rodada=rodada, data=data, m=cm, v=cv, nm=j.mandante, nv=j.visitante,
                            gm=gm, gv=gv, esp=esp, obs=obs, conta=conta, pag=pag, linha=n, gols=j.gols_texto,
                            pen=(j.pen_m, j.pen_v)))
    return out


def soma(jogos: list[dict]) -> dict:
    s = defaultdict(lambda: dict(j=0, v=0, e=0, d=0, gp=0, gc=0))
    for x in jogos:
        c = x["conta"]
        if c is None:
            continue
        m, v = s[x["m"]], s[x["v"]]
        m["j"] += 1
        v["j"] += 1
        if c == "placar":
            m["gp"] += x["gm"]; m["gc"] += x["gv"]; v["gp"] += x["gv"]; v["gc"] += x["gm"]
            k = "e" if x["gm"] == x["gv"] else ("m" if x["gm"] > x["gv"] else "v")
        elif c == "emp":
            k = "e"
        elif c == "derrota_ambos":
            m["d"] += 1; v["d"] += 1
            continue
        else:
            k = c[-1]
        if k == "e":
            m["e"] += 1; v["e"] += 1
        else:
            (m if k == "m" else v)["v"] += 1
            (v if k == "m" else m)["d"] += 1
    return s


def _csv(arq: str, cab: list[str], ls: list[list]) -> None:
    with open(PACOTE / arq, "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(cab)
        w.writerows(ls)


def main() -> None:
    sys.stdout.reconfigure(encoding="utf-8")
    PACOTE.mkdir(parents=True, exist_ok=True)
    ed_l, fa_l, pa_l, tp_l, co_l, resumo, faltam = [], [], [], [], [], [], []
    nomes: dict[str, dict[str, list[int]]] = defaultdict(lambda: defaultdict(list))
    conf_txt = []
    for ed in EDICOES:
        t, a0 = ed["t"], ed["a0"]
        jogos = ler_jogos(ed)
        for x in jogos:
            for c, n in ((x["m"], x["nm"]), (x["v"], x["nv"])):
                if c is None:
                    faltam.append((t, n))
                else:
                    nomes[c][f"rsssf:{clubes_ncl2.limpa(n)}"].append(a0)
        # tabelas
        tabs_final, tabs_conf = [], {}
        for grupo, pag, ini, fim, tipo in ed["tabs"]:
            rows = []
            if pag:
                for r in tabela(pag, ini, fim):
                    rows.append((r["pos"], r["nome"], r["j"], r["v"], r["e"], r["d"], r["gp"], r["gc"], r["pts"]))
            if tipo == "topo" and (t, grupo) in MANUAL:
                rows = []   # só o topo: as linhas digitadas da página (o leitor comum lê só parte delas)
            if tipo != "parcial":
                rows += MANUAL.get((t, grupo), [])
            cl_rows = []
            for r in rows:
                clubes_ncl2.grupo_lifou[0] = grupo == LIFOU
                c = clubes_ncl2.clube(r[1], a0, t)
                clubes_ncl2.grupo_lifou[0] = False
                if c is None:
                    faltam.append((t, r[1]))
                    continue
                nomes[c][f"rsssf:{clubes_ncl2.limpa(r[1])}"].append(a0)
                cl_rows.append((r, c))
            if tipo == "parcial":
                tabs_conf[grupo] = (cl_rows, f"tabela parcial ({pag}:{ini})")
                continue
            if tipo == "final" and (t, grupo) not in SEM_CONF and any(r[2] is not None and r[6] is not None for r, _c in cl_rows):
                tabs_conf.setdefault(grupo, (cl_rows, f"tabela final ({pag}:{ini})"))
            tabs_final.append((grupo, cl_rows, pag, tipo))
        # partidas
        tid = t.replace("/", "-")
        n_j = gols = 0
        for x in jogos:
            n_j += 1
            gols += (x["gm"] or 0) + (x["gv"] or 0)
            pm, pv = x["pen"]
            pa_l.append([f"{tid}-{n_j:04d}", t, x["fase"], x["grupo"], x["rodada"] or "", x["data"], "", x["m"], x["v"],
                         "" if x["gm"] is None else x["gm"], "" if x["gv"] is None else x["gv"],
                         "" if pm is None else pm, "" if pv is None else pv, x["esp"], "", "", "", "RSSSF",
                         f"rsssf:{x['pag']}:{x['linha']}", x["gols"], "; ".join(x["obs"])])
        # tabelas publicadas
        for grupo, cl_rows, pag, tipo in tabs_final:
            fonte = f"RSSSF ({pag})" if pag else f"RSSSF (newcal{t[:4]}: só o campeão ou os promovidos)"
            if tipo == "topo" and pag:
                fonte = f"RSSSF ({pag}; só o topo da tabela final)"
            if t == "2026" and grupo == SUD:
                fonte = "RSSSF (newcal2026; tabela de 01/12/2026)"
            for r, c in cl_rows:
                tp_l.append([t, F1 if not (t == "2020" and grupo == SUD) else PLAY, grupo, "" if r[0] is None else r[0], r[1], c,
                             *["" if v is None else v for v in r[2:9]], fonte])
        # conferência: soma dos jogos x tabela, por grupo
        n_conf = n_dif = 0
        esperados = 0
        difs = []
        grupos_jogos = {(x["fase"], x["grupo"]) for x in jogos if x["fase"] != BARR}
        for grupo, (cl_rows, desc) in tabs_conf.items():
            fase = PLAY if (t == "2020") else F1
            js = [x for x in jogos if x["grupo"] == grupo and x["fase"] == fase]
            com_num = [(r, c) for r, c in cl_rows if r[2] is not None and r[6] is not None and r[0] is not None]
            esperados += sum(r[2] for r, _c in com_num) // 2
            if not js:
                continue
            n_conf += 1
            s = soma(js)
            dd = []
            for r, c in com_num:
                q = s.get(c, dict(j=0, v=0, e=0, d=0, gp=0, gc=0))
                tab = dict(j=r[2], v=r[3], e=r[4], d=r[5], gp=r[6], gc=r[7])
                if q != tab:
                    so_gols = all(q[k] == tab[k] for k in "jved") and any(
                        x["conta"] in ("v_m", "v_v", "emp") and c in (x["m"], x["v"]) for x in js)
                    dd.append(f"{c}: jogos {q['j']} {q['v']}-{q['e']}-{q['d']} {q['gp']}-{q['gc']} x tabela "
                              f"{tab['j']} {tab['v']}-{tab['e']}-{tab['d']} {tab['gp']}-{tab['gc']}" +
                              (" (só os gols: jogos sem placar, \"bt\"/\"lt\"/\"drw\")" if so_gols else ""))
            if dd:
                n_dif += 1
                difs.append(f"{grupo} ({desc}): " + "; ".join(dd))
            conf_txt.append((t, grupo, desc, len(js), dd))
        # fases
        fases_ed = []
        grupos_f1 = sorted({x["grupo"] for x in jogos if x["fase"] == F1} | {g for g, _r, _p, _tp in tabs_final
                                                                             if not (t == "2020" and g == SUD)},
                           key=lambda g: [NORD, SUD, GT, LIFOU, MARE, OUVEA, ILES].index(g))
        fa_l.append([t, 1, F1, "grupos", len(grupos_f1), "pontos_corridos", CRIT[F1]])
        fases_ed.append(F1)
        if any(x["fase"] == PLAY for x in jogos):
            fa_l.append([t, 2, PLAY, "grupos", 2, "mata_mata", CRIT[PLAY]])
        if any(x["fase"] == BARR for x in jogos):
            fa_l.append([t, len([f for f in fa_l if f[0] == t]) + 1, BARR, "mata_mata", "",
                         "ida_volta" if t == "2016" else "jogo_unico", CRIT[BARR]])
        # clubes da edição (sem os da Super Ligue que só jogam a barragem)
        cl_ed = {x["m"] for x in jogos if x["fase"] != BARR} | {x["v"] for x in jogos if x["fase"] != BARR} | \
                {c for _g, rows, _p, _tp in tabs_final for _r, c in rows}
        cl_ed.discard(None)
        por_grupo = []
        for g in grupos_f1:
            n = len({c for gg, rows, _p, _tp in tabs_final if gg == g for _r, c in rows} |
                    {x["m"] for x in jogos if x["grupo"] == g and x["fase"] == F1} |
                    {x["v"] for x in jogos if x["grupo"] == g and x["fase"] == F1})
            por_grupo.append(f"{g} {n}")
        completo = bool(jogos)
        for g in grupos_f1:
            rows, desc = tabs_conf.get(g, ([], "parcial"))
            exp = sum(r[2] for r, _c in rows if r[2] is not None and r[0] is not None) // 2
            fase_g = PLAY if t == "2020" and g == SUD else F1
            got = sum(1 for x in jogos if x["grupo"] == g and x["fase"] == fase_g and x["conta"] is not None)
            if g == ILES and not rows:
                continue   # mata-mata entre os campeões das ilhas: sem tabela
            if "parcial" in desc or not exp or got != exp:
                print("   incompleto:", t, g, desc, "esperados", exp, "lidos", got)
                completo = False
        if any(x["fase"] == PLAY for x in jogos):
            completo = False   # 2020: só os playoffs, sem a fase regular
        partes = [f"Promotion d'Honneur em {len(grupos_f1)} grupo{'s' if len(grupos_f1) > 1 else ''} ({', '.join(por_grupo)} clubes)"]
        if any(x["fase"] == PLAY for x in jogos):
            partes.append("playoffs da PH Nord e da PH Sud")
        if any(x["fase"] == BARR for x in jogos):
            partes.append("barragem com a Super Ligue")
        pts = "; 4 pontos por vitória, 2 por empate e 1 por derrota" + \
              (" (PH Nord: 3-1-0)" if t in ("2022", "2026") else "")
        if not jogos and any(any(r[2] is not None for r, _c in rows) for _g, rows, _p, _tp in tabs_final):
            formato = "só a tabela final (sem jogos): " + " + ".join(partes) + pts
        elif not jogos:
            formato = "só os campeões ou os promovidos (sem jogos nem tabela): " + " + ".join(partes) + pts
        elif completo:
            formato = " + ".join(partes) + pts
        else:
            formato = "jogos incompletos: " + " + ".join(partes) + pts
        a_fim = max([ed["a1"]] + [int(x["data"][:4]) for x in jogos if x["data"]])
        ed_l.append([t, a0, a_fim, f"Promotion d'Honneur {t}", len(cl_ed), 4, 2, 1, formato, "", "", "", "RSSSF",
                     OBS[t] + "; sem campeão: não houve decisão entre os grupos (D-31)", ""])
        co_l.append([t, n_j, esperados or "", n_conf, n_dif, gols, 0, "; ".join(difs) if difs else
                     ("sem jogos para conferir" if not jogos else "tabelas com jogos fecham" if n_conf else
                      "tabelas sem os jogos do grupo (nada a conferir)" if esperados else "sem tabela com números")])
        resumo.append(dict(t=t, parte=ed["parte"], jogos=n_j, gols=gols, clubes=cl_ed, formato=formato,
                           primeiros="; ".join(f"{g}: {rows[0][1]}" for g, rows, _p, _tp in tabs_final
                                               if rows and rows[0][0][0] == 1)))
    if faltam:
        for f in sorted(set(faltam)):
            print("SEM CLUBE:", f)
        raise SystemExit(1)
    _csv("edicoes.csv", ["temporada", "ano_inicio", "ano_fim", "nome_oficial", "num_clubes", "pontos_vitoria", "pontos_empate",
                         "pontos_derrota", "formato", "campeao", "vice", "co_campeao", "fontes", "observacao", "oficial"], ed_l)
    _csv("fases.csv", ["temporada", "ordem", "fase", "tipo", "num_grupos", "formato_serie", "criterio"], fa_l)
    _csv("partidas.csv", ["id", "temporada", "fase", "grupo", "rodada", "data", "hora", "mandante", "visitante", "gols_mandante",
                          "gols_visitante", "penaltis_mandante", "penaltis_visitante", "resultado_especial", "estadio", "cidade",
                          "publico", "fonte", "fonte_id", "gols_texto", "observacao"], pa_l)
    _csv("gols.csv", ["partida_id", "clube", "jogador", "minuto", "acrescimo", "tipo", "fonte"], [])
    _csv("cartoes.csv", ["partida_id", "clube", "jogador", "minuto", "acrescimo", "cor", "fonte"], [])
    _csv("classificacao_final.csv", ["temporada", "posicao", "clube", "jogos", "vitorias", "empates", "derrotas", "gols_pro",
                                     "gols_contra", "pontos", "ajuste_pontos", "situacao", "fonte", "observacao"], [])
    _csv("tabelas_publicadas.csv", ["temporada", "fase", "grupo", "posicao", "nome_fonte", "clube", "jogos", "vitorias",
                                    "empates", "derrotas", "gols_pro", "gols_contra", "pontos", "fonte"], tp_l)
    _csv("artilheiros.csv", ["temporada", "jogador", "clube", "gols", "fonte"], [])
    _csv("conferencia.csv", ["temporada", "jogos", "jogos_esperados", "tabelas_conferidas", "tabelas_divergentes", "gols",
                             "gols_com_autor", "observacao"], co_l)
    clubes_l = []
    for c in sorted(nomes):
        nf = "|".join(f"{k}:{min(a)}" + (f"-{max(a)}" if max(a) != min(a) else "") for k, a in sorted(nomes[c].items()))
        cidade, regiao = clubes_ncl2.CLUBES.get(c, ("", ""))
        clubes_l.append([c, regiao, cidade, "NCL", nf])
    _csv("clubes.csv", ["clube", "regiao", "cidade", "pais", "nomes_fonte"], clubes_l)
    comp = {"slug": SLUG, "nome": "Promotion d'Honneur da Nova Caledônia", "nome_curto": "Neocaledônio 2ª div.", "tipo": "liga",
            "nivel": 2, "pais": "NCL", "pais_nome": "Nova Caledônia", "regiao": None, "confederacao": "OFC",
            "rotulo_painel": "Neocaledônio 2ª divisão", "menu_painel": "Nova Caledônia · 2ª divisão",
            "do_painel": "da Promotion d'Honneur da Nova Caledônia", "o_painel": "a Promotion d'Honneur da Nova Caledônia",
            "observacao": "2º nível da Nova Caledônia, abaixo da Division d'Honneur / Super Ligue: a Promotion d'Honneur, "
                          "sempre regional e em paralelo (PH Nord e PH Sud da Grande Terre, ou a PH Grande Terre única em "
                          "2013-2015; desde 2012 o Championnat des Îles entre os campeões das PH de Lifou, Maré e Ouvéa), "
                          "que aqui são os grupos de uma edição por temporada, de 2002 a 2026 (sem 2011, 2012, 2021, 2024 e "
                          "2025), com a barragem com a Super Ligue quando houve. Sem campeão (não há decisão entre os grupos): "
                          "o 1º de cada um está na tabela do grupo. Jogos e tabelas da RSSSF; muitas edições com parte dos "
                          "jogos ou só os promovidos. Pontuação de 4 pontos por vitória, 2 por empate e 1 por derrota."}
    (PACOTE / "competicao.json").write_text(json.dumps(comp, ensure_ascii=False, indent=1), encoding="utf-8")
    # relatório
    novos = [c for c in sorted(nomes) if c not in clubes_ncl2.clubes_copa.CLUBES]
    def tot(p=None):
        rs = [r for r in resumo if p is None or r["parte"] == p]
        cl = set().union(*[r["clubes"] for r in rs]) if rs else set()
        return len(rs), sum(r["jogos"] for r in rs), sum(r["gols"] for r in rs), len(cl)
    out = ["# Coleta: Promotion d'Honneur da Nova Caledônia, o 2º nível (`ncl-2`)", "",
           "Gerado por `python coleta/ncl-2/importar.py`. Pacote em `data/coleta/ncl-2/pacote/`.", "", "## Resumo", "",
           "- {} edições, {} jogos, {} gols, {} clubes na PH (".format(*tot()) + f"{len(clubes_l)} no pacote, com os da Super "
           f"Ligue que só jogam a barragem; {len(novos)} que não estão na ncl-copa nem na ncl-1).",
           "- Parte 1 (2002-2010): {} edições, {} jogos, {} gols, {} clubes.".format(*tot(1)),
           "- Parte 2 (2013-2026): {} edições, {} jogos, {} gols, {} clubes.".format(*tot(2)),
           "- Sem campeão em todas (D-31): o 1º de cada grupo está na tabela do grupo e na observação.",
           "- Escopo aprovado pelo Guilherme em 23/12/2026 (docstring de `coleta/ncl-2/importar.py`).", "",
           "## Fontes", "",
           "- **RSSSF** (`data/coleta/ncl-2/rsssf/`): as seções \"Second Level\" / \"Promotion d'Honneur\" das páginas de "
           "temporada newcal02 a newcal2026 (Les Nouvelles Calédoniennes até 2010; foot-nc.com e footnc.fr depois). As páginas "
           "são as da ncl-1, copiadas; a newcal2026 foi baixada de novo em 23/12/2026 (versão de 9/12/2026, com a PH 2026).",
           "", "## Edição a edição", "", "| Temporada | Jogos | Gols | Clubes | 1º de cada grupo (tabela) | Formato |",
           "|---|---|---|---|---|---|"]
    out += [f"| {r['t']} | {r['jogos']} | {r['gols']} | {len(r['clubes'])} | {r['primeiros'] or '-'} | {r['formato']} |" for r in resumo]
    out += ["", "## Observação de cada edição", "", *[f"- **{t}**: {o}." for t, o in OBS.items()], "",
            "## Conferência (soma dos jogos x tabela de cada grupo)", "",
            "Quase todas as edições têm parte dos jogos (\"-\", \"ppd\" e rodadas sem resultado na página), então a soma "
            "quase nunca fecha; onde fecha, está aqui como \"fecha\".", ""]
    for t, g, desc, nj, dd in conf_txt:
        out.append(f"- {t} {g} ({desc}; {nj} jogos): " + ("fecha" if not dd else f"{len(dd)} clubes diferentes: " + "; ".join(dd)))
    out += ["", "## Clubes novos (não estão na ncl-copa nem na ncl-1)", "", ", ".join(novos) or "nenhum", "",
            "## O que não deu para coletar", "",
            "- 2011, 2012, 2021, 2024 e 2025: nenhuma fonte tem a PH (2021: ninguém subiu; 2024: temporada abandonada).",
            "- Jogos sem placar na página (\"-\", \"ppd\") de quase todas as edições de 2002 a 2010; as rodadas 4 a 18 de 2010.",
            "- Jogos de 2013 a 2025 (só barragens, Championnat des Îles e os playoffs de 2020) e da PH Nord e da PH Sud de 2026.",
            "- Tabelas finais completas de 2003/04, 2005/06, 2006/07 e 2007/08 (só o topo) e de 2013, 2015, 2016, 2018, "
            "2019 e 2023 (só os campeões ou os promovidos).",
            "- As PH das ilhas fora de 2022 e 2026 (2019: classificação de Lifou sem números e o calendário de Maré; 2020: "
            "o playoff de Lifou e a final de Ouvéa); a PH Maré de 2022 (só os nomes).",
            "- Gols com autor, cartões, público e estádio.", ""]
    RELATORIO.write_text("\n".join(out), encoding="utf-8")
    for r in resumo:
        print(r["t"], r["parte"], r["jogos"], r["gols"], len(r["clubes"]), r["formato"][:70])
    print("total", tot(), "parte1", tot(1), "parte2", tot(2), "clubes no pacote", len(clubes_l), "novos", len(novos))


if __name__ == "__main__":
    main()
