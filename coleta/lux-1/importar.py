"""Monta o pacote do campeonato luxemburguês (lux-1), 1909/10 a 2025/26, e o relatório docs/coleta/lux-1.md.

Escopo (Guilherme, 23/12/2026, opção A e identidade 1): ver coleta/lux-1/edicoes.py. A base dos jogos de 1910/11 a 1998/99
é a matriz de resultados da RSSSF (luxhist.html, de cada fase), conferida com a matriz da Wikipédia (en) desde que ela
existe (e as tabelas com os jogos de 1910/11 e 1911/12); de 1999/2000 a 2025/26, a matriz da Wikipédia de cada fase. Data,
hora, rodada e o código do jogo: o calendário do ogol desde 2006/07 e as rodadas da RSSSF (as páginas de temporada de
1910/11 a 1915/16 e desde 1996/97), casados pelo par e pelo placar dentro de cada fase; com o placar diferente, fica o que
fecha melhor com as tabelas publicadas (Wikipédia e RSSSF), e o empate fica com a maioria das fontes (a RSSSF é a 3ª fonte
desde 1999/2000). 1909/10: os jogos conhecidos das rodadas da RSSSF (lux1910.html, com as datas; decisão do Guilherme,
24/12/2026), com a classificação pela tabela (os jogos não são todos). Tabelas publicadas: Wikipédia (ordem oficial,
ajustes, notas) e RSSSF (luxhist.html até 1998/99 e as páginas de temporada desde 1999/2000), casadas pelo nome e pelos
números. Os desempates (título e queda entre clubes da 1ª divisão), o mata-mata do título de 1914/15 e a Coupe de la
Libération de 1944/45: a RSSSF (luxhist.html), conferida com as chaves da Wikipédia. Campeões: RSSSF (luxchamp.html);
artilheiros: RSSSF (luxtops.html, desde 1987/88); autores dos gols: as rodadas da RSSSF (2004/05 a 2009/10).
Sem a ESPN e sem o football-data (não têm a liga).

Uso: python coleta/lux-1/importar.py
"""
from __future__ import annotations

import json
import re
import sys
from collections import Counter, defaultdict
from datetime import date, datetime, timedelta
from fractions import Fraction
from pathlib import Path
from zoneinfo import ZoneInfo

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum-europa"))
sys.path.insert(0, str(AQUI))
sys.path.append(str(AQUI.parent / "gre-1"))   # seções da Wikipédia, no fim da busca
import clubes_lux as clubes  # noqa: E402
import casar_tabela  # noqa: E402
import fuso  # noqa: E402
import notas_wiki  # noqa: E402
import rsssf_lux  # noqa: E402
import intervalos  # noqa: E402  (D-246: a nota padrão do dia incerto, 26/12/2026)
import wiki_gre  # noqa: E402
from edicoes import (DADOS, MATA_MATA, OGOL_DESDE, PROXIMA, RAIZ, RSSSF_ATE, SO_TABELA, TEMPORADAS,  # noqa: E402
                     ano_fim, ano_inicio, nome_oficial, rsssf_nome, rsssf_url, wiki_titulo)
from pacote import gravar  # noqa: E402
from wiki_tabela import _fecha, limpar  # noqa: E402
from wiki_tabela import resultados as wiki_resultados  # noqa: E402
from wiki_tabela import tabelas as wiki_tabelas  # noqa: E402


PACOTE = DADOS / "pacote"
RELATORIO = RAIZ / "docs" / "coleta" / "lux-1.md"
SLUG = "lux-1"
# PE-T1 (Guilherme, 24/12/2026): a hora do pacote é a local (Luxemburgo). O ogol dá a hora no horário de Brasília: vai para
# o fuso da liga pelo fuso.hora_local. Nos jogos sem hora, o ogol mostra a meia-noite do dia seguinte na Europa Central ou
# em Lisboa, no horário de Brasília (19:00, 20:00, 21:00 ou 22:00, conforme os horários de verão): esses ficam sem hora.
BRASILIA = ZoneInfo("America/Sao_Paulo")
MEIA_NOITE_OGOL: set = set()   # códigos do ogol com a meia-noite no lugar da hora
OUTRO_DIA: dict[str, dict] = defaultdict(dict)   # temporada -> {código do ogol: aviso}, a hora local noutro dia


def meia_noite_ogol(data: str, hora: str) -> bool:
    d = date.fromisoformat(data[:10]) + timedelta(days=1)
    for z in ("Europe/Paris", "Europe/Madrid", "Europe/Lisbon"):
        b = datetime(d.year, d.month, d.day, tzinfo=ZoneInfo(z)).astimezone(BRASILIA)
        if (b.date().isoformat(), b.strftime("%H:%M")) == (data[:10], hora[:5]):
            return True
    return False


def hora_ogol(t: str, oid: str, data: str | None, hora: str | None) -> str | None:
    """A hora do ogol (Brasília) na hora local da liga; None sem data, sem hora ou com a meia-noite dos jogos sem hora."""
    if not hora or not data:
        return None
    try:
        date.fromisoformat(data[:10])
    except ValueError:
        return None
    if meia_noite_ogol(data, hora):
        MEIA_NOITE_OGOL.add(oid)
        return None
    local = fuso.hora_local(data, hora, "ogol", SLUG)
    if fuso.mudou_dia(data, hora, "ogol", SLUG):   # (não é a hora de um jogo do dia: fica sem hora, com o aviso)
        OUTRO_DIA[t][oid] = (f"hora do ogol noutro dia (ogol:{oid}, {data}): {hora} em Brasília é {local} do dia seguinte "
                             f"na hora local; o jogo fica sem hora")
        return None
    return local


def outro_dia(t: str, tab: dict) -> list[str]:
    """Os avisos da hora local noutro dia, dos jogos da temporada que estão no pacote."""
    ids = {i[5:] for x in tab["partidas"] if x["temporada"] == t for i in (x["fonte_id"] or "").split("|")
           if i.startswith("ogol:")}
    return [a for i, a in sorted(OUTRO_DIA.get(t, {}).items()) if i in ids]


DOIS, TRES = (2, 1, 0), (3, 1, 0)
URL_HIST = "https://www.rsssf.org/tablesl/luxhist.html"
URL_CHAMP = "https://www.rsssf.org/tablesl/luxchamp.html"
URL_TOPS = "https://www.rsssf.org/tablesl/luxtops.html"

ORDEM_FASES = {"Liga": 0, "Primeira fase": 1, "Grupo do título": 4, "Grupo de rebaixamento": 5, "Qualificação": 6,
               "Jogos do título": 7, "Quartas de final": 8, "Semifinal": 9, "Desempate": 20, "Final": 23}
DECISOES = ("Desempate", "Jogos do título", "Qualificação", "Quartas de final", "Semifinal", "Final")


def era_rsssf(t: str) -> bool:
    """A matriz da RSSSF (luxhist.html) é a base de 1910/11 a 1998/99."""
    return ano_inicio(t) <= ano_inicio(RSSSF_ATE)


# a fase final de 1987/88 a 1993/94: cada clube começa com a metade dos pontos da 1ª fase, sem arredondar ("Each team of
# finalround starts with half of the points conceded in the regular competition": RSSSF, luxhist.html; "adjust_points" na
# Wikipédia): regulamento, não punição
METADE: set = {f"{a}/{str(a + 1)[-2:]}" for a in range(1987, 1994)}
# o grupo de rebaixamento (1987/88 a 1993/94) com clubes da 2ª divisão: é uma barragem e fica fora do pacote, como o grupo
# misto do geo-1 (decisão do Guilherme, 24/12/2026); a classificação da 1ª divisão fica com os números da 1ª fase
GRUPO_COM_2A: set = set(METADE)

# W.O. ("awd" na matriz da RSSSF), pelas notas dela (luxhist.html, "NB:"): (temporada, mandante, visitante) -> (gols do
# pacote, gols de campo que as tabelas contam, motivo)
AWD: dict[tuple, tuple] = {
    ("1910/11", "US Hollerich Bonnevoie", "Red Boys Differdange"): (
        (0, 3), (2, 0), "vitória dada ao SC Differdange; as tabelas contam os gols de campo, 2-0 para o US Hollerich (RSSSF, "
                        "luxhist.html: \"US Hollerich vs. SC Differdange (2-0) awarded win to SC Differdange (goal records "
                        "unchanged)\")"),
    ("1910/11", "Sporting Club Luxembourg", "Mansfeldia Clausen"): (
        (3, 0), (0, 0), "vitória dada ao Sporting Club, sem gols, porque o Mansfeldia não apareceu (RSSSF, luxhist.html: "
                        "\"awarded 0-0 win to Sport. Cl. Luxembourg (forfeit Mansfeldia)\")"),
    ("1910/11", "Mansfeldia Clausen", "US Hollerich Bonnevoie"): (
        (0, 3), (0, 0), "vitória dada ao US Hollerich, sem gols, porque o Mansfeldia não apareceu (RSSSF, luxhist.html: "
                        "\"awarded 0-0 win to US Hollerich (forfeit Mansfeldia)\")"),
    ("1910/11", "US Hollerich Bonnevoie", "Mansfeldia Clausen"): (
        (2, 1), (2, 1), "interrompido com 2-1 e dado ao US Hollerich por 2-1 (RSSSF, luxhist.html: \"abandoned at 2-1, "
                        "awarded 2-1 win to US Hollerich\")"),
    ("1911/12", "US Hollerich Bonnevoie", "Sporting Club Luxembourg"): (
        (0, 3), (1, 1), "interrompido com 1-1 e dado ao Sporting Club; as tabelas contam o 1-1 (RSSSF, luxhist.html: "
                        "\"abandoned at 1-1, awarded 1-1 win to Sport. Cl. Luxembourg\")"),
    ("1913/14", "US Hollerich Bonnevoie", "Pétange"): (
        (3, 0), (0, 0), "vitória dada ao US Hollerich, sem gols, porque o CS Pétange não apareceu (RSSSF, luxhist.html: "
                        "\"awarded 0-0 win to US Hollerich (forfeit Pétange)\")"),
    ("1913/14", "Sporting Club Luxembourg", "Red Boys Differdange"): (
        (3, 0), (0, 0), "vitória dada ao Sporting Club, sem gols, porque o SC Differdange não apareceu (RSSSF, luxhist.html: "
                        "\"awarded 0-0 win to Sport. Cl. Luxembourg (forfeit Differdange)\")"),
    ("1914/15", "Sporting Club Luxembourg", "US Hollerich Bonnevoie"): (
        (0, 3), (3, 2), "vitória dada ao US Hollerich depois do protesto (o Sporting escalou Batty Meyer, inscrito na Suíça); "
                        "as tabelas contam os gols de campo, 3-2 para o Sporting (RSSSF, luxhist.html: \"(3-2) awarded win to "
                        "US Hollerich (goal records unchanged)\"; lux1915.html)"),
    ("1914/15", "Racing Club Luxembourg", "Sporting Club Luxembourg"): (
        (3, 0), (0, 0), "vitória dada ao Racing Club depois do protesto; as tabelas contam os gols de campo, 0-0 (RSSSF, "
                        "luxhist.html: \"(0-0) awarded win to Racing (goal records unchanged)\")"),
    ("1915/16", "US Hollerich Bonnevoie", "Fola Esch"): (
        (3, 0), (0, 0), "vitória dada ao US Hollerich, sem gols, porque o Fola não apareceu (RSSSF, luxhist.html: \"awarded "
                        "0-0 win to US Hollerich (Fola forfeited)\")"),
    ("1915/16", "Sporting Club Luxembourg", "Jeunesse Esch"): (
        (0, 3), (0, 0), "vitória dada ao Jeunesse, sem gols; em campo, 4-2 para o Sporting (RSSSF, luxhist.html: \"awarded 0-0 "
                        "win to Jeunesse (original score 4-2)\")"),
}
# derrota para os dois (o W.O. duplo): (temporada, mandante, visitante) -> (gols de campo que as tabelas contam, motivo)
DERROTA_DOIS: dict[tuple, tuple] = {
    ("1916/17", "Fola Esch", "Jeunesse Esch"): (
        (0, 3), "W.O. duplo, sem pontos para os dois (RSSSF, luxhist.html: \"Fola Esch/Alz. - Jeunesse Esch/Alz. Double "
                "forfait. No points awarded to both teams\"); as tabelas contam a derrota dos dois e os gols do 0-3 da "
                "matriz"),
}
# observação de um jogo da matriz da RSSSF (jogo refeito depois de protesto): (temporada, mandante, visitante) -> texto
NOTA_JOGO: dict[tuple, str] = {
    ("1920/21", "Red Boys Differdange", "Fola Esch"): ("jogo refeito depois de protesto: o 1º foi 3-4, e o placar é o do "
                                                      "jogo novo (RSSSF, luxhist.html: \"3-4, after protest replayed : "
                                                      "2-3\")"),
    ("1927/28", "Red Black Pfaffenthal", "Union Luxembourg"): ("jogo refeito depois de protesto: o 1º foi 2-5, e o placar é o "
                                                              "do jogo novo (RSSSF, luxhist.html: \"2-5, replay after "
                                                              "protest : 3-0\")"),
    ("1927/28", "Stade Dudelange", "Progrès Grund"): ("jogo refeito: o 1º (2-1) não terminou, e o placar é o do jogo novo "
                                                     "(RSSSF, luxhist.html: \"2-1 not fully played. Replay : 0-1\")"),
}
# o W.O. dado pela federação com o placar ("0a3", "3a0" na matriz da RSSSF, "forfait" nas notas): as tabelas contam os gols
# do placar dado (conferido em 1917/18: o Fola fecha com 28-11 só com o 3-0 do W.O.)
FORFAIT_TXT = ("o placar dado pela federação (\"forfait\" nas notas da RSSSF, luxhist.html; \"{0}a{1}\" na matriz), que as "
               "tabelas contam")
# clubes com os resultados anulados (fora das tabelas e do pacote): temporada -> (clubes, motivo)
ANULADOS: dict[str, tuple[set, str]] = {
    "1910/11": ({"Jeunesse Echternach"}, "o Jeunesse Echternach desistiu durante a temporada, e os resultados dele foram "
                                         "anulados (RSSSF, luxhist.html: \"Jeunesse Echternach withdrew, all results "
                                         "annulled\")"),
    "1911/12": ({"Red Boys Differdange"}, "o SC Differdange foi excluído durante a temporada, e os resultados dele foram "
                                          "anulados (RSSSF, luxhist.html: \"SC Differdange excluded and all results "
                                          "annulled\")"),
    "1913/14": ({"Stade Dudelange", "S.Vg. Esch"},
                "o Stade Dudelange e o S.Vg. Esch foram excluídos durante a temporada; a tabela oficial (a 2ª da RSSSF, "
                "\"probably should read as follows\") não tem os jogos deles, como nas temporadas de antes (RSSSF, "
                "luxhist.html e lux1914.html; os jornais deram W.O. nos jogos que faltavam)"),
}
# rótulos das linhas da matriz da RSSSF que não são os clubes da linha (o "***" de cada linha diz a coluna): (temporada,
# seção) -> [rótulo certo de cada linha, na ordem], motivo
ROTULOS_MATRIZ: dict[tuple, tuple[list, str]] = {
    ("1993/94", "Finalround"): (["Aris Bonnevoie", "Avenir Beggen", "F91 Dudelange", "CS Grevenmacher", "Jeunesse d'Esch",
                                 "Union Sp. Luxembourg"],
                                "os rótulos das linhas estão deslocados de uma linha (o 1º é \"Avenir Beggen\" com o \"***\" na "
                                "coluna do Aris, e o \"CS Fola Esch/Alzette\", que não jogou a fase final, aparece no lugar do "
                                "Grevenmacher); ficam os clubes das colunas (o cabeçalho \"Aris AvB Dud Grev Jeun UnL\")"),
}
# dois clubes com os rótulos trocados na matriz da RSSSF (linha e coluna): temporada -> [(clube, clube, motivo)]
TROCA_MATRIZ: dict[str, list[tuple]] = {
    "1946/47": [("US Dudelange", "Progrès Niederkorn",
                 "a matriz dá ao US Dudelange os jogos do Progrès e vice-versa: com os dois trocados, os números de cada um "
                 "fecham com as tabelas da RSSSF e da Wikipédia (13 vitórias e 48-36 do US Dudelange, 7 e 39-47 do "
                 "Progrès)")],
    "1996/97": [("Aris Bonnevoie", "Avenir Beggen",
                 "a matriz dá ao Aris os jogos do Avenir e vice-versa (o Aris, último com 2 vitórias, aparece com as do "
                 "Avenir): com os dois trocados, os números fecham com as tabelas e os placares, com as rodadas da RSSSF "
                 "(lux97.html)")],
}

# sem rebaixamento em campo até 1914/15
SEM_REBAIXAMENTO_ATE = "1914/15"
SEM_REBAIXAMENTO_TXT = ("até 1914/15 as fontes não dão rebaixamento em campo: em 1910/11 o Racing saiu antes do início em "
                        "protesto e voltou em 1911/12 (RSSSF, lux1911.html e lux1912.html); depois de 1912/13 (sem "
                        "campeonato), os clubes escolheram a divisão em que jogariam em 1913/14 (RSSSF, lux1914.html: \"clubs "
                        "were free to register for the division in which they wished to compete\"); em 1914/15 a liga foi em "
                        "séries regionais por causa da guerra (lux1915.html). Quem saiu da liga nesses anos não caiu em campo")
# a temporada seguinte para o rebaixamento (a 1944/45 foi um mata-mata, e a 2019/20 está fora do escopo, mas foi jogada)
PROXIMA_DE = {"1939/40": "1945/46", "2018/19": "2019/20"}
# clube que não está na temporada seguinte sem ter caído em campo (D-18): o motivo e a fonte
NAO_REBAIXADOS: dict[tuple, str] = {
    ("1959/60", "Alliance Dudelange"): ("rebaixado pela federação por punição disciplinar, não pela tabela (RSSSF, "
                                        "luxhist.html: \"Alliance Dudelange got relegated because of disciplinary measures of "
                                        "the Federation\"): não é queda em campo (D-18)"),
}
NOTA_EDICAO: dict[str, str] = {
    "1910/11": ("o Racing Club, campeão de 1909/10, saiu antes do início em protesto contra a entrada do Sporting Club e do "
                "SC Differdange (RSSSF, luxhist.html e lux1911.html)"),
    "1924/25": ("o livro da federação dá 20 pontos (e não 21) ao Stade Dudelange e 18 (e não 17) ao Jeunesse, talvez por um "
                "1-1 entre os dois com os pontos dados ao Jeunesse (RSSSF, luxhist.html: \"The book of the federation shows "
                "Stade Dudelange 20 PTS ... Possibly : Stade Dudelange - Jeunesse Esch/Alzette 1-1, Points given to Jeunesse "
                "Esch/Alzette\"); ficam a matriz e a tabela da RSSSF, que não mudam o campeão"),
    "1959/60": ("o Alliance Dudelange foi rebaixado pela federação por punição disciplinar, e o 11º (Fola) jogou uma barragem "
                "com o 3º da 2ª divisão (The Belval Belvaux: 1-1, 1-1 e 6-1), fora do pacote como as outras barragens com a "
                "2ª divisão (RSSSF, luxhist.html)"),
    "1990/91": ("no grupo A da fase de rebaixamento, o Red Boys (1ª divisão) e o Jeunesse Wasserbillig (2ª) jogaram um "
                "desempate pelo 2º lugar (Red Boys 3-2; RSSSF, luxhist.html: \"Playoff for 2nd place\"), fora do pacote como "
                "as barragens com a 2ª divisão"),
}
EXPLICACOES: dict[str, list[str]] = {
    "1987/88": ["a liga passou de 12 para 10 clubes em 1988/89: o Aris (3º do grupo de rebaixamento, \"consolidated\" na "
                "RSSSF) e o Jeunesse Wasserbillig (2º, \"prom\") ficaram na 2ª divisão (a RSSSF põe os dois na fase de "
                "rebaixamento de 1988/89 como clubes da Ehrenpromotion); pela regra (rebaixado = quem não está na seguinte), "
                "o Aris caiu"],
}
# campeão que não é o 1º da tabela publicada: temporada -> (campeão, motivo)
CAMPEAO_FEDERACAO: dict[str, tuple[str, str]] = {
    "1924/25": ("Spora Luxembourg",
                "campeão pela federação: as tabelas da RSSSF e da Wikipédia dão o Stade Dudelange em 1º, empatado com o Spora "
                "em 21 pontos e com o saldo melhor, mas o livro da federação dá 20 pontos ao Stade (RSSSF, luxhist.html: "
                "\"The book of the federation shows Stade Dudelange 20 PTS\"), e a lista de campeões da RSSSF e a "
                "Wikipédia (\"result2=C\") dão o título ao Spora; a classificação põe o Spora em 1º e o Stade em 2º, com os "
                "números dos jogos"),
}
# jogo do ogol fora do pacote: id -> motivo
IGNORA_OGOL: dict[str, str] = {
    "10214393": ("2024/25: o ogol repete na 22ª rodada o jogo da 8ª (SC Bettembourg 2-4 US Hostert, 25/09/2024, o mesmo "
                 "dia e o mesmo placar); o jogo da 22ª (Hostert 1-3 Bettembourg) fica com a data e a rodada da RSSSF "
                 "(lux2025.html: 30/03/2025)"),
    "11077347": ("2025/26: o ogol repete na 20ª rodada o jogo da 6ª (Dudelange 3-0 Rodange 91, 14/09/2025, o mesmo dia e o "
                 "mesmo placar); o jogo da 20ª (Rodange 91 1-2 F91 Dudelange, pela matriz da Wikipédia) fica sem data, "
                 "porque a RSSSF de 2025/26 só tem a tabela"),
}
# data da RSSSF que é erro (o mesmo clube com dois jogos no dia): (temporada, mandante, visitante) -> motivo
DATA_RSSSF_ERRADA: dict[tuple, str] = {
    ("2000/01", "Rodange 91", "Rumelange"): ("a RSSSF (lux01.html) dá 29/04/2001 ao jogo adiado da 14ª rodada, o dia em que o "
                                             "Rumelange jogou a 24ª (Avenir Beggen 3-0 Rumelange, no grupo de rebaixamento), "
                                             "e a 1ª fase acabou em 19/04: a data certa não está nas fontes"),
}

# os desempates depois da tabela, entre clubes da 1ª divisão (RSSSF, luxhist.html): temporada -> [(mandante, visitante,
# gols, gols, data, motivo, W.O., observação)]; o mando é a ordem da RSSSF
DESEMPATES: dict[str, list[tuple]] = {
    "1910/11": [("Sporting Club Luxembourg", "Red Boys Differdange", 3, 0, "1911-04-09", "título", False,
                 "no campo do Racing Club (RSSSF, luxhist.html: \"Playoff (Apr 9): Sporting Club Luxembourg - Sport-Club "
                 "Differdange 3-0 [at Racing Club]\")")],
    "1911/12": [("US Hollerich Bonnevoie", "Sporting Club Luxembourg", 3, 0, "1912-06-16", "título", True,
                 "W.O.: o Sporting Club se recusou a jogar, e o US Hollerich foi declarado campeão (RSSSF, luxhist.html: "
                 "\"Playoff (Jun 16): US Hollerich w/o Sporting Club Luxembourg [at Résidence Walferdange] Sporting Club "
                 "Luxembourg refused to play\"); sem jogo, o 3-0 é o placar do pacote para o W.O.")],
    "1930/31": [("Schifflange 95", "Stade Dudelange", 2, 0, None, "queda", False,
                 "RSSSF, luxhist.html: \"Playoff : The National Schifflange - Stade Dudelange 2 - 0\"")],
    "1931/32": [("Red Boys Differdange", "Progrès Niederkorn", 4, 1, None, "título", False,
                 "RSSSF, luxhist.html: \"Playoff for championship : Red Boys Differdange - Progres Niedercorn 4 - 1\""),
                ("Fola Esch", "US Dudelange", 5, 1, None, "queda", False,
                 "RSSSF, luxhist.html: \"Playoff for relegation : Fola Esch/Alzette - US Dudelange 5 - 1\"")],
    "1936/37": [("Progrès Niederkorn", "US Dudelange", 0, 1, None, "título", False, "1º triangular (RSSSF, luxhist.html)"),
                ("Jeunesse Esch", "Progrès Niederkorn", 0, 3, None, "título", False, "1º triangular (RSSSF, luxhist.html)"),
                ("US Dudelange", "Jeunesse Esch", 0, 4, None, "título", False, "1º triangular (RSSSF, luxhist.html)"),
                ("Jeunesse Esch", "Progrès Niederkorn", 4, 2, None, "título", False,
                 "2º triangular, depois do empate dos três no 1º (RSSSF, luxhist.html)"),
                ("US Dudelange", "Jeunesse Esch", 0, 5, None, "título", False,
                 "2º triangular, depois do empate dos três no 1º (RSSSF, luxhist.html)"),
                ("Progrès Niederkorn", "US Dudelange", 2, 1, None, "título", False,
                 "2º triangular, depois do empate dos três no 1º (RSSSF, luxhist.html)")],
    "1948/49": [("Union 05 Kayl-Tétange", "Oberkorn", 4, 3, None, "queda", False,
                 "RSSSF, luxhist.html: \"Playoff : SC Tétange - CS Obercorn 4-3\"")],
    "1952/53": [("Union 05 Kayl-Tétange", "Alliance Dudelange", 3, 2, None, "queda", False,
                 "RSSSF, luxhist.html: \"Playoff : SC Tétange - Alliance Dudelange 3-2\"")],
    "1960/61": [("Jeunesse Esch", "Spora Luxembourg", 0, 1, None, "título", False,
                 "RSSSF, luxhist.html: \"Playoff : Jeunesse Esch/Alzette - Spora Luxembourg 0-1\"")],
    "1961/62": [("Fola Esch", "Grevenmacher", 2, 2, None, "queda", False,
                 "1º jogo (RSSSF, luxhist.html: \"Playoff : Fola Esch/Alzette - CS Grevenmacher 2-2 and 4-2\")"),
                ("Fola Esch", "Grevenmacher", 4, 2, None, "queda", False,
                 "jogo extra, depois do empate no 1º (RSSSF, luxhist.html)")],
}

# 1914/15: os jogos do título depois das 5 séries (RSSSF, luxhist.html e lux1915.html): (fase, mandante, visitante, gols,
# gols, data, W.O., observação); os do Sporting (anulados depois do protesto) ficam de fora
JOGOS_1915: list[tuple] = [
    ("Jogos do título", "Jeunesse Esch", "Stade Dudelange", 4, 1, None, False, "no campo do Sporting Club"),
    ("Jogos do título", "Jeunesse Esch", "Pétange", 4, 0, None, False, "no campo do US Hollerich"),
    ("Jogos do título", "US Hollerich Bonnevoie", "Young Boys Diekirch", 3, 0, None, True,
     "W.O.: o Young Boys não apareceu (RSSSF, luxhist.html: \"US Hollerich - Young Boys Diekirch w/o (Young Boys "
     "forfeited)\"); sem jogo, o 3-0 é o placar do pacote para o W.O."),
    ("Final", "US Hollerich Bonnevoie", "Jeunesse Esch", 8, 1, "1915-07-25", False, "no campo do SC Differdange"),
]
# jogos das chaves da Wikipédia que a RSSSF anulou: (temporada, mandante, visitante, gols, gols) -> motivo
ONELEG_ANULADOS: dict[tuple, str] = {
    ("1914/15", "Sporting Club Luxembourg", "Young Boys Diekirch", 4, 2): "anulado depois do protesto do US Hollerich",
    ("1914/15", "Sporting Club Luxembourg", "Jeunesse Esch", 2, 1): "a final de 30/05, anulada depois do protesto do US "
                                                                   "Hollerich",
}
ANULADOS_1915 = ("o Sporting Club ganhou a série 1, o jogo com o Young Boys (4-2) e a final de 30/05 com o Jeunesse (2-1), "
                 "mas o protesto do US Hollerich foi aceito em 20/06/1915: o 3-2 do Sporting sobre o Hollerich virou W.O., e "
                 "os jogos do Sporting no mata-mata foram anulados e refeitos com o Hollerich (RSSSF, luxhist.html e "
                 "lux1915.html); a Wikipédia ainda dá o título ao Sporting")
# 1944/45: a qualificação regional e a Coupe de la Libération (RSSSF, luxhist.html; as quartas, as semifinais e a final
# também na Wikipédia), sem datas: (fase, grupo, mandante, visitante, gols, gols, observação)
JOGOS_1945: list[tuple] = [
    ("Qualificação", "Centro", "Swift Hesperange", "Avenir Beggen", 3, 4, None),
    ("Qualificação", "Centro", "Spora Luxembourg", "Avenir Beggen", 3, 0, None),
    ("Qualificação", "Centro", "Spora Luxembourg", "Swift Hesperange", 6, 2, None),
    ("Qualificação", "Bassin Minier", "Schifflange 95", "US Dudelange", 3, 2, None),
    ("Qualificação", "Bassin Minier", "Schifflange 95", "Progrès Niederkorn", 3, 1, None),
    ("Quartas de final", None, "Stade Dudelange", "Jeunesse Esch", 3, 1, None),
    ("Quartas de final", None, "Red Boys Differdange", "Spora Luxembourg", 2, 3, None),
    ("Quartas de final", None, "Schifflange 95", "Avenir Beggen", 5, 2, None),
    ("Semifinal", None, "Stade Dudelange", "Red Boys Differdange", 7, 1, "o Red Boys foi à semifinal como o melhor perdedor "
                                                                         "das quartas (RSSSF, luxhist.html)"),
    ("Semifinal", None, "Spora Luxembourg", "Schifflange 95", 3, 2, None),
    ("Final", None, "Stade Dudelange", "Spora Luxembourg", 6, 0, None),
]

COMPETICAO = {
    "slug": "lux-1", "nome": "Campeonato Luxemburguês", "nome_curto": "Luxemburguês", "tipo": "liga", "nivel": 1,
    "pais": "LUX", "pais_nome": "Luxemburgo", "regiao": None, "confederacao": "UEFA",
    "rotulo_painel": "Luxemburguês", "menu_painel": "Luxemburgo · 1ª divisão",
    "do_painel": "do Campeonato Luxemburguês", "o_painel": "o Campeonato Luxemburguês",
    "observacao": "A 1ª divisão de Luxemburgo desde 1909/10 (Division Nationale; BGL Ligue desde 2007/08). Os 111 títulos da "
                  "RSSSF, sem as temporadas não disputadas (1912/13 e 1940/41 a 1943/44) e sem a 2019/20 (abandonada sem "
                  "campeão); até 1995/96 os jogos só têm o placar.",
}

TEMPORADAS_ORDEM = {t: i for i, t in enumerate(sorted(set(TEMPORADAS + [PROXIMA, "2019/20"])))}


def faixa(rotulos) -> str:
    a = sorted(rotulos, key=TEMPORADAS_ORDEM.get)
    return f"{a[0]}-{a[-1]}" if a[0] != a[-1] else a[0]


def pontos(t: str) -> tuple:
    # 3 pontos por vitória desde 1995/96 (pesquisa de escopo, conferido nas tabelas: 1994/95 com 2, 1995/96 com 3)
    return TRES if ano_inicio(t) >= 1995 else DOIS


def _normal(s: str) -> str:
    return clubes._normal(s)


def base_nome(t: str) -> str:
    return "matriz da RSSSF" if era_rsssf(t) else "matriz da Wikipédia"


def troca_base(t: str, s: str | None) -> str | None:
    """Nos textos copiados do mlt-1, "matriz da Wikipédia" é a base dos jogos: até 1998/99, a matriz da RSSSF."""
    if s is None or not era_rsssf(t):
        return s
    return s.replace("matriz da Wikipédia", "matriz da RSSSF").replace("Wikipédia (matriz)", "RSSSF (matriz)")


# ------------------------------------------------------------------ Wikipédia
def texto_wiki(t: str) -> str:
    arq = DADOS / "wikipedia" / f"{wiki_titulo(t)}.wiki"
    return arq.read_text(encoding="utf-8") if arq.exists() else ""


def url_wiki(t: str) -> str:
    return f"https://en.wikipedia.org/wiki/{wiki_titulo(t).replace(' ', '_')}"


def _float(v: str | None) -> float | None:
    m = re.match(r"^\s*([+-−]?\d+(?:\.\d+)?)\s*$", limpar(v or "").replace("−", "-"))
    return float(m.group(1)) if m else None


def ler_wiki(t: str) -> dict:
    """Tabelas (clube pelo link) e matrizes (blocos; as tabelas com "show_matches" também) e o texto (copiado do mlt-1; o
    ajuste fracionário das fases finais de 1987/88 a 1993/94 em "ajuste_f")."""
    txt = re.sub(r"\{\{\s*nowrap\s*\|(.*?)\}\}", r"\1", texto_wiki(t), flags=re.I)
    txt = txt.replace("−", "–")
    txt = re.sub(r"(\d)\s*—\s*(\d)", r"\1–\2", txt)
    cod, vis = {}, {}
    for c, alvo, nome in re.findall(r"\|\s*name_([^=|\s]+)\s*=\s*[^\n|]*?\[\[([^\]|]+)(?:\|([^\]]*))?\]\]", txt):
        cod.setdefault(c, (alvo.strip(), (nome or alvo).strip()))
        vis.setdefault((nome or alvo).strip(), alvo.strip())

    def ident(alvo: str | None, nome: str) -> str:
        c = clubes.link(alvo, nome, t) if alvo else None
        c = c or clubes.link(vis.get((nome or "").strip()), nome, t)
        if c is None and not alvo:   # (o nome sem link)
            c = clubes.esd(nome or "", t)
        if c is None:
            return f"?{nome} ({alvo})"
        return c

    caminho = wiki_gre.secao_em(txt)
    tbs = []
    for tb in wiki_tabelas(txt):
        for x in tb["times"]:
            m = re.match(r"\s*(?:'+)?\[\[([^\]|]+)", x["nome_wiki"])
            alvo = m.group(1) if m else (cod.get(x["codigo"]) or (None,))[0]
            x["clube"] = ident(alvo, x["nome"])
            if x["vitorias"] is None and (x["empates"] is not None or x["derrotas"] is not None):
                x["vitorias"], x["empates"], x["derrotas"] = x["vitorias"] or 0, x["empates"] or 0, x["derrotas"] or 0
            x["ativo"] = (x["vitorias"] is not None and x["gols_pro"] is not None
                          and (x["vitorias"], x["empates"], x["derrotas"]) != (0, 0, 0)
                          and x["clube"] not in ANULADOS.get(t, (set(), ""))[0])
            x["ajuste_f"] = _float(tb["params"].get(f"adjust_points_{x['codigo']}")) or 0
            if t in METADE and x["ajuste_f"] > 0:   # (os pontos de partida da fase final: tratados à parte)
                x["partida"], x["ajuste"] = Fraction(x["ajuste_f"]).limit_denominator(2), 0
            x["bonus"] = 0
        tb["ativos"] = [x for x in tb["times"] if x["ativo"]]
        tb["caminho"] = caminho(tb["inicio"]) or []
        tb["url"] = url_wiki(t)
        tbs.append(tb)
    tbl_cod = {x["codigo"]: x["clube"] for tb in tbs for x in tb["times"]}
    blocos = []
    tm = re.sub(r"(?i)#invoke:\s*sports table", "#invoke:sports results", txt)
    for mm in re.finditer(r"\{\{\s*#invoke:\s*sports results\s*\|", tm, flags=re.I):
        bloco = tm[mm.start():_fecha(tm, mm.start())]
        limpo = re.sub(r"<sup>.*?</sup>", "", bloco, flags=re.S)
        notas_efn = {}
        for me in reversed(list(re.finditer(r"\{\{\s*(?:efn|refn)\s*\|", limpo, flags=re.I))):
            fim = _fecha(limpo, me.start())
            dentro = limpo[me.end():fim - 2]
            antes = limpo[:me.start()]
            mm_ = list(re.finditer(r"\|\s*match\d*_([^_|=\s]+)_([^_|=\s]+)\s*=", antes))
            if mm_ and "\n" not in antes[mm_[-1].end():]:
                txt_n = re.sub(r"<ref.*?(?:</ref>|/>)|\{\{.*?\}\}", "", dentro, flags=re.S)
                txt_n = re.sub(r"^\s*name\s*=\s*[^|]*\|?", "", txt_n).strip()
                if txt_n:
                    notas_efn[(mm_[-1].group(1), mm_[-1].group(2))] = limpar(txt_n)
            limpo = limpo[:me.start()] + limpo[fim:]
        limpo = re.sub(r"<ref[^>]*/>|<ref.*?</ref>", "", limpo, flags=re.S)
        limpo = re.sub(r"\{\{\s*(?:efn|refn|sfn|note|cref|ref label|abbr)[^{}]*\}\}", "", limpo, flags=re.I)
        wo = {(a, b): x for a, b, x in re.findall(r"\|\s*match_([^_|=\s]+)_([^_|=\s]+)\s*=\s*([+-])\s*:\s*[+–-]", limpo)}
        limpo = re.sub(r"(\|\s*match_[^_|=\s]+_[^_|=\s]+\s*=\s*)\+\s*:\s*[–-]", r"\g<1>3–0", limpo)
        limpo = re.sub(r"(\|\s*match_[^_|=\s]+_[^_|=\s]+\s*=\s*)[–-]\s*:\s*\+", r"\g<1>0–3", limpo)
        rr = wiki_resultados(limpo)
        if not rr:
            continue
        g = rr[0]
        alvos = dict(re.findall(r"\|\s*name_([^=|\s]+)\s*=\s*[^\n|]*?\[\[([^\]|]+)", bloco))
        notas = {(a, b): re.sub(r"\{\{.*$|<ref.*$", "", re.split(r"\|\s*[\w ]+=", v)[0]).strip()
                 for a, b, v in re.findall(r"\|\s*match_([^_|=\s]+)_([^_|=\s]+)_note\s*=([^\n]*)", bloco)}
        for k_, v_ in notas_efn.items():
            notas.setdefault(k_, v_)
        jogos = []
        for (a, b), pl in g["jogos"].items():
            ma = (ident(alvos[a], g["nomes"].get(a, a)) if a in alvos else
                  tbl_cod.get(a) or ident((cod.get(a) or (None,))[0], g["nomes"].get(a, a)))
            mb = (ident(alvos[b], g["nomes"].get(b, b)) if b in alvos else
                  tbl_cod.get(b) or ident((cod.get(b) or (None,))[0], g["nomes"].get(b, b)))
            for gm, gv in [x for x in pl if x[0] <= 40 and x[1] <= 40]:
                n = notas.get((a, b), "")
                k = tuple(n.split("_"))
                if len(k) == 2 and k in notas:   # (a nota que aponta para a de outro jogo: "DUD_JEU")
                    n = notas[k]
                jogos.append({"m": ma, "v": mb, "nm": g["nomes"].get(a, a), "nv": g["nomes"].get(b, b), "gm": gm, "gv": gv,
                              "nota": limpar(n) or None, "wo": (a, b) in wo})
        blocos.append({"clubes": {c for j in jogos for c in (j["m"], j["v"])}, "jogos": jogos, "inicio": mm.start(),
                       "caminho": caminho(mm.start()) or [], "usado": False})
    onelegs = []
    txt_ol = re.sub(r"<ref[^>]*/>|<ref.*?</ref>", "", txt, flags=re.S)
    for m in re.finditer(r"\{\{\s*OneLegResult\s*\|([^\n]*)\}\}", txt_ol):
        partes = [p.strip() for p in re.split(r"\|(?![^\[]*\]\])", m.group(1))]
        partes = [p for p in partes if p != ""]
        if len(partes) < 3:
            continue
        la, lb = re.search(r"\[\[([^\]|]+)(?:\|([^\]]*))?\]\]", partes[0]), re.search(r"\[\[([^\]|]+)(?:\|([^\]]*))?\]\]",
                                                                                     partes[-1])
        pl = re.search(r"(\d+)\s*[–-]\s*(\d+)", partes[1])
        if la and lb and pl:
            onelegs.append({"m": ident(la.group(1), la.group(2) or la.group(1)), "v": ident(lb.group(1), lb.group(2) or
                                                                                              lb.group(1)),
                            "gm": int(pl.group(1)), "gv": int(pl.group(2)), "caminho": wiki_gre.secao_em(txt_ol)(m.start()) or []})
    return {"tbs": tbs, "blocos": blocos, "texto": txt, "ident": ident, "caminho": caminho, "onelegs": onelegs}


def caiu_marca(x: dict) -> bool:
    return bool({s.strip() for s in (x["status"] or "").split(",")} & {"R", "REL"}) or x["resultado"] in ("R", "REL")


def fase_de(cam: list[str]) -> tuple[str, str | None]:
    """A fase de uma tabela pelo título da seção ("First phase", "Second phase / Championship stage", "Relegation/
    Promotion stage / Group A", "Relegation stage / Group 1", "Final phase / Relegation play-off"; 1914/15: "Group A" a
    "Group E", as séries)."""
    c = " / ".join(cam).lower()
    g = re.search(r"group ([a-e1-4])\b", c)
    grupo = {"1": "A", "2": "B", "3": "C", "4": "D"}.get(g.group(1), g.group(1).upper()) if g else None
    if re.search(r"championship", c):
        return "Grupo do título", None
    if re.search(r"relegation", c):
        return "Grupo de rebaixamento", grupo
    if re.search(r"first phase|regular phase", c):
        return "Primeira fase", None
    if grupo:   # (1914/15)
        return "Primeira fase", grupo
    return "Liga", None


# seções do artigo que não são fases da liga: as barragens com a 2ª divisão (desde 2005/06) e as de vaga europeia
FORA_SECAO = re.compile(r"(?i)^(relegation play-offs?|luxembourg national division play-offs|european qualification)$")


def tabelas_liga(W: dict, t: str) -> list[dict]:
    return [tb for tb in W["tbs"] if tb["ativos"] and not (tb["caminho"] and FORA_SECAO.match(tb["caminho"][0]))]


def blocos_da(W: dict, tb: dict) -> list[dict]:
    """Os blocos da matriz de uma tabela: os de clubes dela (um a menos: o excluído no meio da temporada), primeiro os da
    mesma seção de cima ("First phase"), depois os sem dono (copiado do mlt-1)."""
    cs = {x["clube"] for x in tb["ativos"]}
    cand = [b for b in W["blocos"] if not b["usado"] and b["clubes"] <= cs | {x["clube"] for x in tb["times"]}
            and len(b["clubes"] & cs) >= len(cs) - 1]
    mesma = [b for b in cand if b["caminho"][:1] == tb["caminho"][:1]]
    res = mesma or cand
    if len([t_ for t_ in W["tbs"] if {x["clube"] for x in t_["ativos"]} == cs]) > 1 and not mesma:
        res = []
    for b in res:
        b["usado"] = True
    return res


# ------------------------------------------------------------------ RSSSF
HIST: dict = {}


def hist() -> dict:
    if not HIST:
        HIST.update(rsssf_lux.hist(DADOS / "rsssf" / "luxhist.html"))
    return HIST


def pagina_rsssf(t: str) -> tuple[str, str] | None:
    n = rsssf_nome(t)
    arq = DADOS / "rsssf" / f"{n}.html" if n else None
    if not arq or not arq.exists():
        return None
    return rsssf_lux.texto(arq), rsssf_url(t)


def nome_rs_1(s: str, t: str | None = None) -> str | None:
    return clubes.esd(s or "", t)


def nome_rs_curto(nome: str, cs: set, t: str) -> set:
    """Nome curto da RSSSF ("Jeunesse", "Etz. Ettelbruck", "Alliance 01 Lux.", "RFCUL") entre os clubes da temporada: o do
    cadastro, ou os clubes cujo nome (ou nome de época) tem as palavras dele no começo das palavras, na ordem (copiado do
    mlt-1)."""
    c = nome_rs_1(nome, t)
    if c in cs:
        return {c}
    n = _normal(re.sub(r"\(.*?\)", "", nome)).split()
    n = [w for w in n if w not in ("fc", "sc", "cs", "us", "ca", "fa")]
    res = set()
    for c in sorted(cs):
        for alvo_ in sorted({c} | set(clubes.NOMES_EPOCA.get(c, []))):
            alvo = _normal(alvo_).split()
            k = 0
            for w in alvo:
                if k < len(n) and w.startswith(n[k]):
                    k += 1
            if n and k == len(n) and alvo[0].startswith(n[0]):
                res.add(c)
    return res


def tabelas_rsssf(t: str) -> tuple[list[dict], str]:
    """As tabelas da 1ª divisão na RSSSF: até 1998/99 as da luxhist.html (na seção com duas tabelas, a última: a "oficial"
    de 1913/14; sem as linhas dos excluídos); depois, a página da temporada (sem a "Halfway Table")."""
    if era_rsssf(t) or t in SO_TABELA:
        h = hist().get(t)
        res = {}
        for tb in (h or {}).get("tabelas", []):
            linhas = [dict(x) for x in tb["linhas"] if not x.get("excluido")]
            for x in linhas:
                mp = re.search(r"\(\s*(\d+(?:,5)?)\s*\)", x.get("resto") or "")
                if t in METADE and tb["secao"] == "Finalround" and mp:   # (os pontos de partida, entre parênteses)
                    x["partida"] = Fraction(mp.group(1).replace(",", ".")).limit_denominator(2)
                    x["pontos"] = int(Fraction(x["pontos"]).limit_denominator(2) - x["partida"])
            res[tb["secao"]] = {"secao": tb["secao"], "linhas": linhas}
        return list(res.values()), URL_HIST
    pg = pagina_rsssf(t)
    if pg:
        tbs = [b for b in rsssf_lux.tabelas(pg[0]) if "halfway" not in b["secao"].lower() and len(b["linhas"]) > 1]
        return tbs, pg[1]
    return [], ""


def campeoes_rsssf() -> dict[str, str]:
    return rsssf_lux.campeoes(DADOS / "rsssf" / "luxchamp.html")


def tb_de_rsssf(t: str, ocorr: list[str]) -> list[dict]:
    """As tabelas da RSSSF como as da Wikipédia (quando o artigo só tem os nomes, sem os números: 1909/10 e 1913/14)."""
    res = []
    tbs, url = tabelas_rsssf(t)
    for tb in tbs:
        times = []
        for x in tb["linhas"]:
            c = nome_rs_1(x["nome"], t)
            if c is None:
                raise SystemExit(f"{t}: clube da tabela da RSSSF sem cadastro: {x['nome']}")
            times.append({"posicao": x["posicao"], "codigo": c, "nome": x["nome"], "nome_wiki": x["nome"], "clube": c,
                          "vitorias": x["vitorias"], "empates": x["empates"], "derrotas": x["derrotas"],
                          "gols_pro": x["gols_pro"], "gols_contra": x["gols_contra"], "ajuste": 0, "ajuste_f": 0,
                          "resultado": "", "status": "", "nota": "", "hth": "", "ativo": True, "bonus": 0})
        res.append({"params": {}, "times": times, "ativos": times, "caminho": [tb["secao"]], "inicio": 0, "url": url,
                    "de_rsssf": True, "secao": tb["secao"]})
    ocorr.append("o artigo da Wikipédia só tem os nomes dos clubes, sem os números: a tabela oficial é a da RSSSF "
                 "(luxhist.html)")
    return res


def blocos_rsssf(t: str, ocorr: list[str]) -> list[dict]:
    """Os blocos da matriz da RSSSF (luxhist.html), como os da Wikipédia: o clube de cada linha pelo nome, o de cada coluna
    pela linha que tem o "***" nela; os W.O. pelas notas (AWD) e os placares dados ("0a3")."""
    h = hist().get(t) or {"matrizes": []}
    anul = ANULADOS.get(t, (set(), ""))[0]
    res = []
    n_anul = 0
    for k, mz in enumerate(h["matrizes"]):
        rot, motivo = ROTULOS_MATRIZ.get((t, mz["secao"]), (None, None))
        if rot:
            ocorr.append(f"matriz da RSSSF ({mz['secao'] or '1ª fase'}): {motivo}")
        linhas = mz["linhas"]
        diag = [next((c for c, v in sorted(r["celulas"].items()) if v == "***"), None) for r in linhas]
        col_clube, col_nome = {}, {}
        for i, r in enumerate(linhas):
            nome = rot[i] if rot else r["nome"]
            c = nome_rs_1(nome, t)
            if c is None:
                raise SystemExit(f"{t}: clube da matriz da RSSSF sem cadastro: {r['nome']}")
            col = diag[i] if diag[i] is not None else i
            col_clube[col], col_nome[col] = c, r["nome"]
        jogos = []
        for i, r in enumerate(linhas):
            cm = diag[i] if diag[i] is not None else i
            m = col_clube[cm]
            for col, tok in sorted(r["celulas"].items()):
                if col == cm or tok in ("***", "---", "abd"):
                    continue
                v = col_clube.get(col)
                if v is None:
                    raise SystemExit(f"{t}: célula da matriz da RSSSF sem o clube da coluna: {r['linha']!r}")
                if m in anul or v in anul:
                    n_anul += 1
                    continue
                j = {"m": m, "v": v, "nm": r["nome"], "nv": col_nome[col], "nota": None, "wo": False}
                if tok == "awd":
                    if (t, m, v) not in AWD:
                        raise SystemExit(f"{t}: W.O. da matriz da RSSSF sem a nota em AWD: {m} x {v}")
                    (j["gm"], j["gv"]), j["campo"], j["obs_wo"] = AWD[(t, m, v)]
                    j["wo"] = True
                elif "a" in tok:
                    a_, b_ = tok.split("a")
                    j["gm"], j["gv"], j["wo"] = int(a_), int(b_), True
                    j["campo"], j["obs_wo"] = (int(a_), int(b_)), FORFAIT_TXT.format(a_, b_)
                else:
                    a_, b_ = tok.split("-")
                    j["gm"], j["gv"] = int(a_), int(b_)
                if (t, m, v) in NOTA_JOGO:
                    j["nota_rs"] = NOTA_JOGO[(t, m, v)]
                if (t, m, v) in DERROTA_DOIS:
                    j["dois"], j["campo"] = True, DERROTA_DOIS[(t, m, v)][0]
                    j["nota_rs"] = f"derrota para os dois: {DERROTA_DOIS[(t, m, v)][1]}"
                jogos.append(j)
        for a_, b_, motivo in TROCA_MATRIZ.get(t, []):
            sw = {a_: b_, b_: a_}
            n_sw = 0
            for j in jogos:
                if {j["m"], j["v"]} & {a_, b_}:
                    j["m"], j["v"] = sw.get(j["m"], j["m"]), sw.get(j["v"], j["v"])
                    j["nota_rs"] = "; ".join(x for x in (j.get("nota_rs"), f"rótulos da matriz da RSSSF corrigidos: "
                                                                            f"{motivo}") if x)
                    n_sw += 1
            if n_sw:
                ocorr.append(f"rótulos da matriz da RSSSF corrigidos ({a_} e {b_}, {n_sw} jogos): {motivo}")
        res.append({"clubes": set(col_clube.values()) - anul, "jogos": jogos, "inicio": k,
                    "caminho": [mz["secao"]], "usado": False, "secao": mz["secao"]})
    if n_anul:
        ocorr.append(f"{n_anul} jogos da matriz da RSSSF de clubes com os resultados anulados, fora do pacote: "
                     f"{ANULADOS[t][1]}")
    return res


# ------------------------------------------------------------------ ogol
def carregar_ogol(t: str) -> list[dict]:
    arq = DADOS / "ogol" / f"lux1_{t.replace('/', '-')}.json"
    if not arq.exists():
        return []
    res = []
    for o in json.loads(arq.read_text(encoding="utf-8")):
        m = clubes.ogol(o["mandante_id"], t) or clubes.esd(o["mandante"], t)
        v = clubes.ogol(o["visitante_id"], t) or clubes.esd(o["visitante"], t)
        res.append({"m": m, "v": v, "nm": o["mandante"], "nv": o["visitante"], "gm": o["gols_mandante"],
                    "gv": o["gols_visitante"], "data": o["data"],
                    "hora": hora_ogol(t, str(o["id"]), o["data"], o.get("hora")), "rodada": o["rodada"],
                    "fase_og": o["fase"] if not o["rodada"] else "R", "id": str(o["id"]), "resultado": o["resultado"],
                    "ids": (o["mandante_id"], o["visitante_id"])})
    return res


# ------------------------------------------------------------------ tabela
def calcular(jogos: list[dict], pts) -> dict[str, list[int]]:
    """J V E D GP GC Pts Extra."""
    t = defaultdict(lambda: [0] * 8)
    for j in jogos:
        if j.get("dois"):   # (derrota para os dois: os gols de campo e a derrota de cada um)
            for c, gp, gc in ((j["m"], *j["campo"]), (j["v"], j["campo"][1], j["campo"][0])):
                x = t[c]
                x[0] += 1; x[3] += 1; x[4] += gp; x[5] += gc; x[6] += pts[2]
            continue
        if j["gm"] is None:
            continue
        cm, cv = j.get("campo") or (j["gm"], j["gv"])   # W.O.: as tabelas contam os gols de campo
        for c, gp, gc, gp_t, gc_t in ((j["m"], j["gm"], j["gv"], cm, cv), (j["v"], j["gv"], j["gm"], cv, cm)):
            x = t[c]
            x[0] += 1; x[4] += gp_t; x[5] += gc_t
            k = 1 if gp > gc else 2 if gp == gc else 3
            x[k] += 1
            x[6] += pts[k - 1]
    return t


def ordenar(t, ajuste, criterio, jogos, pts) -> list[str]:
    def p(c):
        return t[c][6] + t[c][7] + ajuste.get(c, 0)

    def geral(c):
        _, v, e, d, gp, gc, *_ = t[c]
        if criterio == "media":
            return (-(gp / gc if gc else float("inf")), -gp)
        return (-(gp - gc), -gp)
    if criterio != "confronto":
        return sorted(sorted(t), key=lambda c: (-p(c), *geral(c)))
    grupos = defaultdict(list)
    for c in sorted(t):
        grupos[p(c)].append(c)
    res = []
    for pt in sorted(grupos, reverse=True):
        g = grupos[pt]
        if len(g) > 1:
            mini = calcular([j for j in jogos if j["m"] in g and j["v"] in g], pts)
            g.sort(key=lambda c: (-(mini[c][6] + mini[c][7]), -(mini[c][4] - mini[c][5]), -mini[c][4], *geral(c)))
        else:
            g.sort(key=geral)
        res += g
    return res


def pub_wiki(x: dict, pts) -> list[int]:
    v, e, d = x["vitorias"] or 0, x["empates"] or 0, x["derrotas"] or 0
    p = pts[0] * v + pts[1] * e + pts[2] * d + (x["ajuste"] or 0)
    return [v + e + d, v, e, d, x["gols_pro"], x["gols_contra"], p]


def pub_rs(x: dict) -> list[int]:
    return [x["jogos"], x["vitorias"], x["empates"], x["derrotas"], x["gols_pro"], x["gols_contra"], x["pontos"]]


# ------------------------------------------------------------------ montagem das fases
def _jogo(m, v, gm, gv, fase, grupo=None, fonte="Wikipédia (matriz)", obs=None, nm=None, nv=None) -> dict:
    return {"m": m, "v": v, "nm": nm or m, "nv": nv or v, "gm": gm, "gv": gv, "fase": fase, "grupo": grupo, "rodada": None,
            "data": None, "hora": None, "fonte": fonte, "fonte_id": None, "especial": None, "pen": None, "pen_venc": None,
            "campo": None, "obs": obs, "autores_rs": None, "autores_fonte": None}


def etapas_wiki(t: str, W: dict, ocorr: list[str]) -> list[dict]:
    """Uma etapa por tabela publicada (a fase pelo título da seção), com os jogos da matriz dela (a da RSSSF até 1998/99)."""
    etapas = []
    fonte = "RSSSF (matriz)" if era_rsssf(t) else "Wikipédia (matriz)"
    for tb in tabelas_liga(W, t):
        fase, grupo = fase_de(tb["caminho"]) if not tb.get("de_rsssf") else fase_rsssf(tb["secao"])
        js = []
        for b in blocos_da(W, tb):
            for w in b["jogos"]:
                j = _jogo(w["m"], w["v"], w["gm"], w["gv"], fase, grupo, fonte=fonte, nm=w["nm"], nv=w["nv"])
                if w.get("nota"):
                    j["obs"] = f"nota da matriz da Wikipédia: {w['nota']}"
                if w.get("nota_rs"):
                    j["obs"] = "; ".join(x for x in (j["obs"], w["nota_rs"]) if x)
                if w.get("dois"):
                    j["dois"], j["campo"], j["especial"] = True, w["campo"], "awd"
                if w["wo"]:
                    venc = j["m"] if j["gm"] > j["gv"] else j["v"]
                    j["especial"], j["campo"] = "awd", w.get("campo", (0, 0))
                    txt_wo = (f"W.O.: {w['obs_wo']}" if w.get("obs_wo") else
                              f"W.O.: vitória dada ao {venc}, sem gols nas tabelas (\"+:-\" na matriz da Wikipédia; o 3-0 é o "
                              f"placar do pacote)")
                    j["obs"] = "; ".join(x for x in (j["obs"], txt_wo) if x)
                elif w.get("nota") and re.search(r"(?i)award|walk ?over|forfeit", w["nota"]):
                    j["especial"] = "awd"
                js.append(j)
        etapas.append({"fase": fase, "grupo": grupo, "tb": tb, "jogos": js, "base": [], "rs": None, "turno": "",
                       "sem_jogos": not js, "acumula": False})
        if not js:
            ocorr.append(f"tabela da fase {fase}{' · ' + grupo if grupo else ''} sem a {base_nome(t)}")
    for e in etapas:   # a base das fases finais: os jogos da 1ª fase dos clubes do grupo
        if e["fase"] not in ("Grupo do título", "Grupo de rebaixamento"):
            continue
        cs = {x["clube"] for x in e["tb"]["ativos"]}
        prim = [k for e2 in etapas if e2["fase"] == "Primeira fase" for k in e2["jogos"]]
        e["base"] = [k for k in prim if k["m"] in cs or k["v"] in cs]
    return etapas


def fase_rsssf(secao: str) -> tuple[str, str | None]:
    """A fase de uma seção da luxhist.html ("", "Finalround", "Relegation", "Playoff round / Group A", "Serie 1")."""
    s = secao.lower()
    if s.startswith("finalround"):
        return "Grupo do título", None
    if s.startswith(("relegation", "playoff round")):
        g = re.search(r"group ([ab])", s)
        return "Grupo de rebaixamento", g.group(1).upper() if g else None
    m = re.match(r"serie (\d)", s)
    if m:
        return "Primeira fase", "ABCDE"[int(m.group(1)) - 1]
    return "Liga", None


def dist_etapa(e: dict, pts, cs=None) -> int:
    """A distância dos jogos da fase às tabelas publicadas (a da Wikipédia e a da RSSSF; acumuladas com a 1ª fase quando é
    assim que vêm)."""
    c_ = calcular((e["base"] + e["jogos"]) if e["acumula"] else e["jogos"], pts)
    pares = [({x["clube"]: pub_wiki(x, pts)[:6] for x in e["tb"]["ativos"]}, c_)]
    if e["rs"]:
        c_rs = calcular(e["base"] + e["jogos"], pts) if e.get("rs_acum") else c_
        pares.append(({x["clube"]: pub_rs(x)[:6] for x in e["rs"]}, c_rs))
    return sum(abs(cc[c][q] - p_[c][q]) for p_, cc in pares for c in (cs or p_) if c in p_ for q in range(6)
               if p_[c][q] is not None)


def casar_rs_tabela(t: str, etapas: list[dict], pts, ocorr: list[str]) -> None:
    """A tabela da RSSSF de cada fase, casada pelo nome e, no que sobrar, pelos números (casar_tabela; copiado do mlt-1)."""
    livres, url = tabelas_rsssf(t)
    livres = list(livres)
    for e in sorted(etapas, key=lambda e: -len(e["tb"]["ativos"])):
        if e["sem_jogos"] and not e["tb"].get("de_rsssf"):
            pass
        if e["tb"].get("de_rsssf"):
            continue
        n = len(e["tb"]["ativos"])
        casadas = []
        for k, b in enumerate(livres):
            tr = b["linhas"]
            if len(tr) != n:
                continue
            pw = Counter(pub_wiki(y, pts)[0] for y in e["tb"]["ativos"])
            acum = Counter(calcular(e["base"] + e["jogos"], pts)[y["clube"]][0] for y in e["tb"]["ativos"])
            jr = Counter(x["jogos"] for x in tr)
            if sum((jr & pw).values()) < n / 2 and sum((jr & acum).values()) < n / 2:
                continue
            f_ = []
            ok = casar_tabela.casar(tr, e["tb"]["ativos"],
                                    lambda nm: set(clubes.familia(nome_rs_1(nm, t))) if nome_rs_1(nm, t) else set(),
                                    lambda x: pub_rs(x)[1:6], lambda y: pub_wiki(y, pts)[1:6], f_)
            if not ok:
                cs_ = {y["clube"] for y in e["tb"]["ativos"]}
                ok = []
                for x in tr:
                    c_ = nome_rs_curto(x["nome"], cs_, t)
                    if len(c_) != 1:
                        ok = []
                        break
                    ok.append(dict(x, clube=c_.pop(), casado_por="nome"))
                if len({x["clube"] for x in ok}) != n:
                    ok = []
            if ok:
                casadas.append((0 if sum((jr & pw).values()) >= n / 2 else 1, k, ok, sum((jr & pw).values()) < n / 2))
        if casadas:
            _, k, ok, acum_rs = min(casadas, key=lambda c_: c_[:2])
            e["rs"], e["fonte_rs"], e["rs_acum"] = ok, url, acum_rs
            livres.pop(k)
        elif e is max(etapas, key=lambda e: len(e["tb"]["ativos"])):
            ocorr.append("tabela da RSSSF sem casar com a da Wikipédia pelo nome nem pelos números (não conferida)")


# ------------------------------------------------------------------ fontes jogo a jogo (ogol, RSSSF, a matriz da Wikipédia)
def etapa_rs(secao: str, etapas: list[dict]) -> dict | None:
    """A fase da seção da página da RSSSF ("Championship Playoff", "Relegation Playoff, group A", "")."""
    s = secao.lower()
    grupo = None
    if "champion" in s or "title" in s:
        alvo = "Grupo do título"
    elif "relegation" in s or re.search(r"group [ab12]", s):
        alvo = "Grupo de rebaixamento"
        g = re.search(r"group ([ab12])", s)
        grupo = {"1": "A", "2": "B"}.get(g.group(1), g.group(1).upper()) if g else None
    else:
        alvo = "Primeira fase"
    for f in (alvo, "Liga"):
        es = [e for e in etapas if e["fase"] == f and (grupo is None or e["grupo"] == grupo)]
        if es:
            return es[0]
    return None


# D-228: as contas da regra do intervalo de datas, para o relatório
N_D228: Counter = Counter()


def externos_rsssf(t: str, etapas: list[dict], cs: set, ocorr: list[str]) -> list[dict]:
    """Os jogos das rodadas da página de temporada da RSSSF (a liga, por fase)."""
    pg = pagina_rsssf(t)
    if not pg:
        return []
    liga, sem_nome, anulados = [], [], 0
    n1 = max((len(e["tb"]["ativos"]) for e in etapas if e["fase"] in ("Primeira fase", "Liga")), default=0)
    for r in rsssf_lux.jogos(pg[0], t):
        sec = r["secao"]
        if re.search(r"(?i)annul", r.get("nota") or ""):   # (o jogo anulado e refeito: fica o novo)
            anulados += 1
            continue
        a_, b_ = nome_rs_curto(r["m"], cs, t), nome_rs_curto(r["v"], cs, t)
        if len(a_) != 1 or len(b_) != 1:
            sem_nome.append(f"{r['m']} x {r['v']}")
            continue
        x = dict(r, m=a_.pop(), v=b_.pop(), nm=r["m"], nv=r["v"])
        if len(etapas) > 1 and not sec and any(e["fase"] == "Grupo do título" for e in etapas):
            # (as rodadas da 2ª fase vêm sem o título da seção em algumas páginas: a fase pelos clubes)
            par = {x["m"], x["v"]}
            x["etapa"] = next((e for e in etapas if e["fase"] == "Primeira fase" and par <= {y["clube"] for y in
                                                                                             e["tb"]["ativos"]}), None)
        else:
            x["etapa"] = etapa_rs(sec, etapas)
        par = {x["m"], x["v"]}
        if len(etapas) > 1 and (x["etapa"] is None or not par <= {y["clube"] for y in x["etapa"]["tb"]["ativos"]} or
                                ((x["rodada"] or 0) > 2 * (n1 - 1) and x["etapa"]["fase"] in ("Primeira fase", "Liga"))):
            # (a fase pelos clubes: as rodadas da 2ª fase numeradas depois das da 1ª, sem o título da seção)
            fases2 = [e for e in etapas if e["fase"] in ("Grupo do título", "Grupo de rebaixamento")
                      and par <= {y["clube"] for y in e["tb"]["ativos"]}]
            fases1 = [e for e in etapas if e["fase"] in ("Primeira fase", "Liga") and par <= {y["clube"] for y in
                                                                                         e["tb"]["ativos"]}]
            tarde = (x["rodada"] or 0) > 2 * (n1 - 1) or bool(sec)
            x["etapa"] = (fases2 or fases1)[0] if tarde and (fases2 or fases1) else (fases1 or fases2 or [None])[0]
        liga.append(x)
    if anulados:
        ocorr.append(f"{anulados} jogos da RSSSF anulados e refeitos (\"annulled\" na página): fica o jogo refeito")
    if sem_nome:
        ocorr.append(f"{len(sem_nome)} jogos da RSSSF com clube fora da temporada ou sem cadastro (fora da conferência; ex.: "
                     f"{sem_nome[0]})")
    return liga


def externos_wiki(t: str, W: dict, etapas: list[dict]) -> list[dict]:
    """Os jogos da matriz da Wikipédia (até 1998/99, a 2ª fonte do placar), cada bloco na fase de clubes dele."""
    res = []
    for b in W.get("blocos_w", []):
        cand = [e for e in etapas if b["clubes"] <= {x["clube"] for x in e["tb"]["ativos"]}]
        e = min(cand, key=lambda e: len(e["tb"]["ativos"])) if cand else None
        for w in b["jogos"]:
            res.append({"m": w["m"], "v": w["v"], "nm": w["nm"], "nv": w["nv"], "gm": w["gm"], "gv": w["gv"],
                        "data": None, "rodada": None, "nota": w.get("nota"), "etapa": e, "wo": w["wo"]})
    return res


def etapa_ogol(o: dict, etapas: list[dict]) -> dict | None:
    if o["fase_og"] not in ("R",):
        return None
    for nome in ("Primeira fase", "Liga"):
        e = next((e for e in etapas if e["fase"] == nome), None)
        if e:
            return e
    return None


def casar(js: list[dict], xs: list[dict]) -> tuple[list[tuple], list[dict], list[dict]]:
    """Casa os jogos da base (js) com os de outra fonte (xs) na mesma fase, par a par (o par sem ordem): a combinação
    que mais casa o mesmo mando com o mesmo placar, depois o mando trocado com o mesmo resultado, depois o mesmo mando com
    outro placar (copiado do mlt-1)."""
    from itertools import permutations

    def nota(j, x):
        if (x["m"], x["v"], x["gm"], x["gv"]) == (j["m"], j["v"], j["gm"], j["gv"]):
            return 3, "igual"
        if (x["v"], x["m"], x["gv"], x["gm"]) == (j["m"], j["v"], j["gm"], j["gv"]):
            return 2, "mando"
        if (x["m"], x["v"]) == (j["m"], j["v"]):
            return 1, "placar"
        if (x["v"], x["m"]) == (j["m"], j["v"]):
            return 0.5, "mando_placar"
        return 0, None
    por_j, por_x = defaultdict(list), defaultdict(list)
    for j in js:
        por_j[frozenset((j["m"], j["v"]))].append(j)
    for x in xs:
        por_x[frozenset((x["m"], x["v"]))].append(x)
    pares, sem, livres = [], [], []
    for k in sorted(set(por_j) | set(por_x), key=lambda k: sorted(k)):
        a, b = por_j.get(k, []), por_x.get(k, [])
        if not a or not b:
            sem += a
            livres += b
            continue
        melhor = None
        if len(a) <= len(b):
            for perm in permutations(range(len(b)), len(a)):
                s_ = [nota(a[i], b[q]) for i, q in enumerate(perm)]
                tot = sum(n for n, _ in s_)
                if melhor is None or tot > melhor[0]:
                    melhor = (tot, [(i, q, tp) for i, (q, (n, tp)) in enumerate(zip(perm, s_))])
        else:
            for perm in permutations(range(len(a)), len(b)):
                s_ = [nota(a[i], b[q]) for q, i in enumerate(perm)]
                tot = sum(n for n, _ in s_)
                if melhor is None or tot > melhor[0]:
                    melhor = (tot, [(i, q, tp) for q, (i, (n, tp)) in enumerate(zip(perm, s_))])
        usados_a, usados_b = set(), set()
        for i, q, tp in melhor[1]:
            if tp is None:
                continue
            pares.append((a[i], b[q], tp))
            usados_a.add(i)
            usados_b.add(q)
        sem += [j for i, j in enumerate(a) if i not in usados_a]
        livres += [x for q, x in enumerate(b) if q not in usados_b]
    return pares, sem, livres


def esperados_fase(e: dict, pts) -> int:
    """Os jogos da fase pela tabela publicada (sem os da 1ª fase, quando ela acumula)."""
    tot = sum(pub_wiki(x, pts)[0] for x in e["tb"]["ativos"])
    if e["acumula"]:
        cs = {x["clube"] for x in e["tb"]["ativos"]}
        tot -= sum((j["m"] in cs) + (j["v"] in cs) for j in e["base"])
    return tot // 2


def _art(fonte: str) -> str:
    return "o" if fonte == "ogol" else "a"


def aplicar_externo(t: str, etapas: list[dict], xs: list[dict], fonte: str, pts, ocorr: list[str],
                    com_data: bool = True) -> list[dict]:
    """Os jogos de uma fonte (ogol, RSSSF ou a matriz da Wikipédia) nos da base, fase a fase: data, hora, rodada e código;
    o placar diferente fica o que fecha melhor com as tabelas (resolver_placares). Devolve os jogos da fonte sem par na
    base (copiado do mlt-1)."""
    sobras, mandos = [], []
    por_e = defaultdict(list)
    for x in xs:
        if x.get("etapa") is not None:
            por_e[id(x["etapa"])].append(x)
        else:
            sobras.append(x)
    for e in etapas:
        lista = por_e.get(id(e), [])
        if not lista:
            continue
        pares, sem_j, sem_x = casar(e["jogos"], lista)
        falta = esperados_fase(e, pts) - len(e["jogos"])
        if sem_x and 0 < len(sem_x) <= falta:
            for x in sorted(sem_x, key=lambda x: (x.get("data") or "", x["m"], x["v"])):
                j = _jogo(x["m"], x["v"], x["gm"], x["gv"], e["fase"], e["grupo"], fonte=fonte, nm=x["nm"], nv=x["nv"],
                          obs=f"jogo que a matriz da Wikipédia não tem: placar d{_art(fonte)} {fonte}")
                j["data"], j["rodada"] = x.get("data"), x.get("rodada")
                if fonte == "RSSSF" and x.get("intervalo"):
                    j["_iv"] = x["intervalo"]   # (D-228)
                if fonte == "RSSSF" and x.get("data_incerta") and j["data"]:
                    j["_d246"] = True   # (D-246: o dia com "?" da RSSSF)
                j["hora"] = x.get("hora") if fonte == "ogol" else None
                j["fonte_id"] = f"ogol:{x['id']}" if x.get("id") else None
                if x.get("wo") or (x.get("nota") and re.search(r"(?i)award", x["nota"])):
                    j["especial"] = "awd"
                if x.get("nota"):
                    j["obs"] += f"; {fonte}: {x['nota']}"
                j.setdefault("ext", {})[fonte] = (x["gm"], x["gv"], "igual")
                e["jogos"].append(j)
            ocorr.append(f"{len(sem_x)} jogos que a matriz da Wikipédia não tem na fase {e['fase']}"
                         f"{' · ' + e['grupo'] if e['grupo'] else ''} (ela tem {len(e['jogos']) - len(sem_x)} dos "
                         f"{esperados_fase(e, pts)}): entram pel{_art(fonte)} {fonte}")
        else:
            sobras += sem_x
        for j, x, tipo in pares:
            j.setdefault("ext", {})[fonte] = (x["gm"], x["gv"], tipo)
            if fonte == "RSSSF" and x.get("intervalo"):
                j["_iv"] = x["intervalo"]   # (D-228: a RSSSF dá só o intervalo de datas da rodada)
            if com_data:
                if x.get("data") and (not j["data"] or fonte == "ogol"):
                    if j["data"] and j["data"] != x["data"]:
                        j["data_outra"] = j["data"]
                    j["data"] = x["data"]
                    if fonte == "RSSSF" and x.get("data_incerta"):
                        j["_d246"] = True   # (D-246: o dia com "?" da RSSSF)
                    elif fonte == "ogol":
                        j.pop("_d246", None)
                if x.get("hora") and fonte == "ogol":
                    j["hora"] = x["hora"]
                if x.get("rodada") and (not j["rodada"] or fonte == "ogol"):
                    j["rodada"] = x["rodada"]
                if x.get("id"):
                    j["fonte_id"] = f"ogol:{x['id']}"
                if fonte == "ogol":
                    j["fonte"] = "ogol + Wikipédia (matriz)"
                elif "RSSSF" not in j["fonte"]:
                    j["fonte"] += " + RSSSF"
                elif x.get("data") and "rodadas" not in j["fonte"]:
                    j["fonte"] += " + RSSSF (rodadas)"
            if fonte == "RSSSF" and x.get("nota"):
                if re.search(r"(?i)award", x["nota"]):
                    j["especial"] = j["especial"] or "awd"
                    pa = re.search(r"(?i)awarded (\d+)-(\d+)", x["nota"])
                    if pa and (j["gm"], j["gv"]) != (int(pa.group(1)), int(pa.group(2))) and tipo in ("igual", "placar"):
                        # (o placar dado pela federação, que a RSSSF dá; o de campo fica na observação)
                        velho = (j["gm"], j["gv"])
                        j["gm"], j["gv"] = int(pa.group(1)), int(pa.group(2))
                        j["ext"]["RSSSF"] = (j["gm"], j["gv"], "igual")
                        j["obs"] = "; ".join(y for y in (j["obs"], f"o placar dado pela federação (RSSSF: \"{x['nota']}\"); "
                                                                   f"a {base_nome(t)} dá o de campo, {velho[0]}-{velho[1]}")
                                             if y)
                        ocorr.append(f"{j['m']} x {j['v']}: fica o placar dado pela federação, {j['gm']}-{j['gv']} (RSSSF: "
                                     f"\"{x['nota']}\"); a {base_nome(t)} dá o de campo, {velho[0]}-{velho[1]}")
                j["obs"] = "; ".join(y for y in (j["obs"], f"RSSSF: {x['nota']}") if y)
            if fonte == "RSSSF" and x.get("gols_txt") and tipo == "igual":
                au = rsssf_lux.autores(x["gols_txt"], j["gm"], j["gv"])
                if au:
                    j["autores_rs"], j["autores_fonte"] = au, "RSSSF"
            if tipo in ("mando", "mando_placar") and fonte == "RSSSF" and not era_rsssf(t):
                # o mando das rodadas da RSSSF (a lista dos jogos, com a rodada) vale sobre o da matriz da Wikipédia
                velho = f"{j['m']} {j['gm']}-{j['gv']} {j['v']}"
                j["m"], j["v"], j["nm"], j["nv"], j["gm"], j["gv"] = j["v"], j["m"], j["nv"], j["nm"], j["gv"], j["gm"]
                if j.get("campo"):
                    j["campo"] = (j["campo"][1], j["campo"][0])
                for f_, (g1, g2, tp) in list(j["ext"].items()):
                    if f_ != fonte:
                        j["ext"][f_] = (g1, g2, {"igual": "mando", "mando": "igual", "placar": "mando_placar",
                                                 "mando_placar": "placar"}.get(tp, tp))
                j["ext"][fonte] = (x["gm"], x["gv"], "igual" if tipo == "mando" else "placar")
                j["obs"] = "; ".join(y for y in (j["obs"], f"mando das rodadas da RSSSF (a matriz da Wikipédia dá {velho}, na "
                                                           f"outra casa)") if y)
                j["_mando_rs"] = velho
            elif tipo in ("mando", "mando_placar"):
                j["obs"] = "; ".join(y for y in (j["obs"], f"{_art(fonte)} {fonte} dá o jogo na outra casa ({x['nm']} x "
                                                           f"{x['nv']}); fica o mando da matriz da Wikipédia") if y)
                mandos.append(f"{j['m']} x {j['v']} ({j['gm']}-{j['gv']})")
        for j in sem_j:
            j.setdefault("sem_par", []).append(fonte)
    if mandos:
        ocorr.append(f"{len(mandos)} jogo(s) que {_art(fonte)} {fonte} dá na outra casa, com o mesmo resultado; fica o mando "
                     f"da matriz da Wikipédia (ex.: {'; '.join(mandos[:3])})")
    return sobras


def resolver_placares(t: str, etapas: list[dict], pts, ocorr: list[str]) -> None:
    """Placar diferente entre a base e as outras fontes: as trocas que diminuem a distância da fase inteira às tabelas
    publicadas, uma a uma e duas a duas; no empate, fica o placar das duas outras fontes quando elas concordam entre si, e
    a base nos outros casos (copiado do mlt-1)."""
    for e in etapas:
        pend = []
        for j in e["jogos"]:
            difs = {}
            for f, (gm, gv, tipo) in sorted(j.get("ext", {}).items()):
                pl = (gm, gv) if tipo not in ("mando", "mando_placar") else (gv, gm)
                if tipo in ("placar", "mando", "mando_placar") and pl != (j["gm"], j["gv"]):
                    difs[f] = pl
            for pl in dict.fromkeys(difs.values()):
                pend.append((j, pl, [f for f, x in difs.items() if x == pl], (j["gm"], j["gv"])))
        if not pend:
            continue
        feitos = set()
        while True:
            base = dist_etapa(e, pts)
            melhor = None
            cands = [[x] for x in pend] + [[a, b] for i, a in enumerate(pend) for b in pend[i + 1:] if a[0] is not b[0]]
            for grupo in cands:
                if any(id(x[0]) in feitos for x in grupo):
                    continue
                velhos = [(x[0]["gm"], x[0]["gv"]) for x in grupo]
                for x in grupo:
                    x[0]["gm"], x[0]["gv"] = x[1]
                d = dist_etapa(e, pts)
                for x, v in zip(grupo, velhos):
                    x[0]["gm"], x[0]["gv"] = v
                if d < base and (melhor is None or d < melhor[0]):
                    melhor = (d, grupo)
            if not melhor:
                break
            for j, pl, fontes, mz in melhor[1]:
                j["gm"], j["gv"] = pl
                if j.get("campo") and j["especial"] == "awd":
                    j["campo"] = None
                feitos.add(id(j))
                junto = " (junto com o outro jogo trocado)" if len(melhor[1]) > 1 else ""
                nome = " e ".join(fontes)
                j["obs"] = "; ".join(y for y in (j["obs"], f"placar d{_art(fontes[0])} {nome}, que fecha com "
                                                           f"as tabelas{junto}; a matriz da Wikipédia dá {mz[0]}-{mz[1]}") if y)
                ocorr.append(f"{j['m']} x {j['v']} ({j['data'] or 'sem data'}): fica {pl[0]}-{pl[1]} ({nome}), que fecha melhor "
                             f"com as tabelas{junto}; a matriz da Wikipédia dá {mz[0]}-{mz[1]}")
        for j, pl, fontes, mz in pend:
            if id(j) in feitos:
                continue
            base = dist_etapa(e, pts)
            j["gm"], j["gv"] = pl
            d = dist_etapa(e, pts)
            if len(fontes) >= 2 and d == base:
                feitos.add(id(j))
                j["obs"] = "; ".join(y for y in (j["obs"], f"placar do {' e da '.join(fontes)} (as duas concordam; as tabelas "
                                                           f"não decidem); a matriz da Wikipédia dá {mz[0]}-{mz[1]}") if y)
                ocorr.append(f"{j['m']} x {j['v']} ({j['data'] or 'sem data'}): fica {pl[0]}-{pl[1]} ({' e '.join(fontes)}, que "
                             f"concordam; as tabelas não decidem); a matriz da Wikipédia dá {mz[0]}-{mz[1]}")
                continue
            j["gm"], j["gv"] = mz
            como = "melhor" if d > base else "igual"
            ocorr.append(f"placar diferente — {j['m']} x {j['v']} ({j['data'] or 'sem data'}): matriz da Wikipédia "
                         f"{mz[0]}-{mz[1]}, {' e '.join(fontes)} {pl[0]}-{pl[1]} (fica a matriz, que fecha {como} com as "
                         f"tabelas)")


# ------------------------------------------------------------------ decisões, mata-mata
def conferir_onelegs(t: str, W: dict, jogos: list[dict], ocorr: list[str]) -> tuple[int, int]:
    """Os jogos das chaves da Wikipédia ({{OneLegResult}}: as finais, os desempates, o mata-mata de 1914/15 e de 1944/45)
    contra os do pacote: o mesmo par e o mesmo placar."""
    ok = dif = 0
    for o in W["onelegs"]:
        par = [j for j in jogos if {j["m"], j["v"]} == {o["m"], o["v"]}]
        pl = {x for j in par for x in ((j["gm"], j["gv"]), j.get("campo") or (j["gm"], j["gv"]))}
        pl = {x if j["m"] == o["m"] else (x[1], x[0]) for j in par for x in ((j["gm"], j["gv"]), j.get("campo") or
                                                                               (j["gm"], j["gv"]))}
        if (o["gm"], o["gv"]) in pl:
            ok += 1
        elif (t, o["m"], o["v"], o["gm"], o["gv"]) in ONELEG_ANULADOS:
            ocorr.append(f"chave da Wikipédia com o jogo anulado: {o['m']} {o['gm']}-{o['gv']} {o['v']} "
                         f"({ONELEG_ANULADOS[(t, o['m'], o['v'], o['gm'], o['gv'])]})")
        else:
            dif += 1
            ocorr.append(f"chave da Wikipédia ({' / '.join(o['caminho'][-1:]) or '—'}) sem o mesmo jogo no pacote: {o['m']} "
                         f"{o['gm']}-{o['gv']} {o['v']} (pacote: {', '.join(f'{a}-{b}' for a, b in sorted(pl)) or 'nenhum'})")
    if ok or dif:
        ocorr.append(f"chaves da Wikipédia ({{{{OneLegResult}}}}): {ok} jogos iguais aos do pacote, {dif} diferentes")
    return ok, dif


def decisoes(t: str, cs: set, pts, etapas, ocorr: list[str]) -> list[dict]:
    """Os desempates depois da tabela entre clubes da 1ª divisão (RSSSF, luxhist.html)."""
    res = []
    pos = {x["clube"]: x for e in etapas for x in e["tb"]["ativos"]}
    for m, v, gm, gv, data, motivo, wo, obs in DESEMPATES.get(t, []):
        if m not in cs or v not in cs:
            raise SystemExit(f"{t}: desempate com clube fora da tabela: {m} x {v}")
        j = _jogo(m, v, gm, gv, "Desempate", fonte="RSSSF")
        j["data"] = data
        txt = ["desempate pelo título" if motivo == "título" else "desempate pela queda (o perdedor caiu ou ficou na "
                                                                  "barragem)"]
        pa, pb = pos.get(m), pos.get(v)
        if pa and pb and pub_wiki(pa, pts)[6] == pub_wiki(pb, pts)[6]:
            txt.append(f"empatados com {pub_wiki(pa, pts)[6]} pontos")
        if wo:
            j["especial"], j["campo"] = "awd", (0, 0)
        txt.append(obs)
        if not data:
            txt.append("sem data; local e mando não informados (a ordem é a da RSSSF)")
        j["obs"] = "; ".join(txt)
        res.append(j)
    if res:
        ocorr.append(f"{len(res)} jogo(s) depois da tabela (fora dos números da liga): "
                     + "; ".join(f"{j['m']} {j['gm']}-{j['gv']} {j['v']}" + (f" ({j['data']})" if j["data"] else "")
                                 for j in res))
    return res


def vencedor(j: dict) -> str | None:
    if j["gm"] is None:
        return None
    if j["gm"] != j["gv"]:
        return j["m"] if j["gm"] > j["gv"] else j["v"]
    return j.get("pen_venc")


def ordem_final(t: str, etapas: list[dict], jogos: list[dict], pts, ocorr: list[str]) -> tuple[list[str], str]:
    """A classificação final: o grupo do título pela tabela dele; os outros clubes da 1ª divisão pela 1ª fase (1987/88 a
    1993/94, com os grupos de rebaixamento da 2ª fase com a 2ª divisão) ou pelos pontos oficiais das tabelas acumuladas
    dos grupos de rebaixamento (1999/2000 a 2005/06); o desempate pelo título (o vencedor à frente)."""
    tit = [e for e in etapas if e["fase"] == "Grupo do título"]
    prim = [e for e in etapas if e["fase"] in ("Primeira fase", "Liga") and not e["grupo"]]
    if tit and prim:
        ordem = [x["clube"] for x in tit[0]["tb"]["ativos"]]
        resto = [x["clube"] for x in prim[0]["tb"]["ativos"] if x["clube"] not in ordem]
        if t in GRUPO_COM_2A:
            fonte = "Wikipédia (o grupo do título pela tabela dele; os outros clubes da 1ª divisão pela 1ª fase)"
        else:
            reb = {x["clube"]: (pub_wiki(x, pts)[6], pub_wiki(x, pts)[4] - pub_wiki(x, pts)[5], pub_wiki(x, pts)[4])
                   for e in etapas if e["fase"] == "Grupo de rebaixamento" for x in e["tb"]["ativos"]}
            pos1 = {c: i for i, c in enumerate(resto)}
            resto.sort(key=lambda c: (-reb.get(c, (0, 0, 0))[0], -reb.get(c, (0, 0, 0))[1], -reb.get(c, (0, 0, 0))[2],
                                      pos1[c]))
            fonte = ("Wikipédia (o grupo do título pela tabela dele; os grupos de rebaixamento juntos pelos pontos das tabelas "
                     "acumuladas, depois o saldo e os gols)")
        ordem += resto
    else:
        ordem = [x["clube"] for x in etapas[0]["tb"]["ativos"]]
        fonte = ("RSSSF (luxhist.html: a ordem da tabela)" if etapas[0]["tb"].get("de_rsssf") else
                 "Wikipédia (ordem oficial)")
    des = [j for j in jogos if j["fase"] == "Desempate" and "título" in (j["obs"] or "")]
    if des:
        u = des[-1]
        venc = vencedor(u)
        perd = u["v"] if venc == u["m"] else u["m"]
        if venc in ordem and perd in ordem and ordem.index(perd) < ordem.index(venc):
            i, k = ordem.index(perd), ordem.index(venc)
            ordem[i], ordem[k] = venc, perd
            ocorr.append(f"{venc} à frente do {perd} pelo desempate do título")
    return ordem, fonte


def ordem_copa(jogos: list[dict], campeao: str, fases: list[str]) -> list[str]:
    """A classificação do mata-mata (como no fin-1, D-02): o campeão, o vice, depois a fase alcançada, os pontos, o saldo
    e os gols."""
    final = [j for j in jogos if j["fase"] == "Final"][-1]
    vice = final["v"] if final["m"] == campeao else final["m"]
    calc = calcular(jogos, (2, 1, 0))
    prof = defaultdict(int)
    for j in jogos:
        for c in (j["m"], j["v"]):
            prof[c] = max(prof[c], fases.index(j["fase"]))
    return sorted(prof, key=lambda c: (c != campeao, c != vice, -prof[c], -calc[c][6], -(calc[c][4] - calc[c][5]),
                                       -calc[c][4], c))


# ------------------------------------------------------------------ artilheiros
def artilheiros(ocorr, clubes_da: dict) -> list[dict]:
    """luxtops.html (desde 1987/88): "1987/88  Morocutti      Us Luxembourg   26", com os empatados na linha de baixo
    (sem a temporada); colunas fixas: o jogador até a 24ª, o clube até a 40ª, os gols no fim."""
    arq = DADOS / "rsssf" / "luxtops.html"
    if not arq.exists():
        return []
    res, temp = [], None
    for l in rsssf_lux.texto(arq).split("\n"):
        m = re.match(r"^(\d{4}/\d{2})?\s+\S", l)
        if not m or not re.search(r"\s(\d+)\s*$", l) or len(l) < 40:
            continue
        if m.group(1):
            temp = m.group(1)
        if temp not in TEMPORADAS_ORDEM or temp in ("2019/20", PROXIMA):
            continue
        jogador, clube_txt, gols = l[9:24].strip(), l[24:40].strip(), int(l[40:].strip())
        c = nome_rs_1(clube_txt, temp)
        if c not in clubes_da.get(temp, set()):
            cs = nome_rs_curto(clube_txt, clubes_da.get(temp, set()), temp)
            c = cs.pop() if len(cs) == 1 else None
        if c is None:
            ocorr[temp].append(f"artilheiro com o clube sem cadastro na RSSSF: {jogador} ({clube_txt})")
        res.append({"temporada": temp, "jogador": jogador, "clube": clubes.exibicao(c) if c else None, "gols": gols,
                    "fonte": f"RSSSF ({URL_TOPS})"})
    return res


# ------------------------------------------------------------------ formato
TURNOS = {1: "turno único", 2: "turno e returno", 3: "três turnos", 4: "quatro turnos"}
FORMATO: dict[str, str] = {
    "1909/10": ("jogos incompletos; pontos corridos (9 clubes inscritos, 6 até o fim: o Sporting, o Chiers e o Sparta "
                "desistiram, e os resultados deles foram anulados); os jogos conhecidos entre os 6, com as datas (RSSSF, "
                "lux1910.html), até o jogo final da última rodada (Racing 3-2 US Hollerich, 05/05/1910); a classificação é "
                "a tabela final da RSSSF (\"based on available data\", sem os gols)"),
    "1914/15": ("cinco séries regionais em turno e returno (2 ou 3 clubes) por causa da guerra; depois, os jogos do título "
                "entre os vencedores das séries e a final, em jogo único"),
    "1944/45": ("sem liga, por causa da guerra: séries regionais (sem os jogos nas fontes), a qualificação (Centro e Bassin "
                "Minier) e a Coupe de la Libération em mata-mata (quartas, semifinais e final, em jogo único); sem datas"),
}


def formato_edicao(t: str, etapas: list[dict], jogos: list[dict], pts) -> str:
    if t in FORMATO:
        txt = FORMATO[t]
    elif len(etapas) > 1:
        e1 = etapas[0]
        n = len(e1["tb"]["ativos"])
        jj = max((pub_wiki(x, pts)[0] for x in e1["tb"]["ativos"]), default=0)
        tit = [e for e in etapas if e["fase"] == "Grupo do título"]
        reb = [e for e in etapas if e["fase"] == "Grupo de rebaixamento"]
        txt = f"1ª fase em {TURNOS.get(round(jj / (n - 1)) if n > 1 else 0, f'{jj} jogos')} ({n} clubes); depois, "
        partes = []
        if tit:
            partes.append(f"o grupo do título ({len(tit[0]['tb']['ativos'])} clubes, turno e returno)")
        if reb:
            partes.append(f"{'os grupos' if len(reb) > 1 else 'o grupo'} de rebaixamento ("
                          + " e ".join(str(len(e['tb']['ativos'])) for e in reb) + " clubes, turno e returno)")
        txt += " e ".join(partes)
        if t in METADE:
            txt += ("; o grupo do título começa com a metade dos pontos da 1ª fase, sem arredondar (meio ponto, quando há, "
                    "fica na observação da linha); os outros clubes jogaram depois os grupos de rebaixamento com a 2ª divisão, fora do "
                    "pacote como as barragens")
        else:
            txt += "; os pontos e os jogos da 1ª fase continuam nos grupos (tabelas acumuladas)"
    else:
        tb = etapas[0]["tb"]["ativos"] if etapas else []
        n = len(tb)
        jj = max((pub_wiki(x, pts)[0] for x in tb), default=0)
        turnos = TURNOS.get(round(jj / (n - 1)) if n > 1 else 0, f"{jj} jogos por clube")
        txt = f"pontos corridos ({n} clubes, {turnos})"
    liga_ = [j for j in jogos if j["fase"] not in DECISOES]
    n_d = sum(1 for j in liga_ if j["data"])
    if t not in SO_TABELA:
        if not n_d:
            txt += "; sem datas (só a matriz de resultados)"
        elif n_d < len(liga_):
            txt += f"; a data só em {n_d} dos {len(liga_)} jogos"
    des = [j for j in jogos if j["fase"] == "Desempate"]
    if des:
        txt += "; desempate depois da tabela (" + ", ".join(dict.fromkeys(
            "pelo título" if "título" in (j["obs"] or "") else "pela queda" for j in des)) + ")"
    return txt


# ------------------------------------------------------------------ edições especiais
# 1909/10: os jogos conhecidos da página da RSSSF (lux1910.html, Division A), com as datas, além da tabela e do jogo final
# (decisão do Guilherme, 24/12/2026: PE-31 em docs/coleta/pendencias-europa.md). Nomes das rodadas -> chave (None: os que
# desistiram, com os resultados anulados, fora do pacote como em 1910/11)
NOMES_1910: dict[str, str | None] = {
    "Racing-Club Luxembourg": "Racing Club Luxembourg", "US Hollerich": "US Hollerich Bonnevoie",
    "Jeunesse Echternach": "Jeunesse Echternach", "Jeunesse de la Frontière": "Jeunesse Esch", "US Rumelange": "Rumelange",
    "The National Esch": "The National Esch",
    "Sporting-Club Luxembourg": None, "Chiers Rodange": None, "Sparta Dudelange": None}
# o W.O. de 1909/10 entre os que terminaram ("w/o" nas rodadas): (mandante, visitante) -> (gols do pacote, gols de campo que
# as tabelas contam, motivo), como os W.O. sem gols do AWD
WO_1910: dict[tuple, tuple] = {
    ("US Hollerich Bonnevoie", "The National Esch"): (
        (3, 0), (0, 0), "vitória dada ao US Hollerich, sem gols: o National apareceu sem as licenças, e os dois jogaram um "
                        "amistoso (4-0) no lugar (RSSSF, lux1910.html: \"awarded to Hollerich, National appeared without "
                        "licenses; a friendly (4-0) was played instead\"; na matriz: \"w/o: walkover win home team (no goals "
                        "awarded)\")"),
}
# as linhas das rodadas sem jogo (não entram): código da RSSSF -> (singular, plural)
SEM_JOGO_1910 = {"ppd": ("adiamento (\"ppd\"; o jogo remarcado, quando houve, está na data nova)",
                         "adiamentos (\"ppd\"; o jogo remarcado, quando houve, está na data nova)"),
                 "abd": ("jogo abandonado e anulado (\"abd\": Rumelange x Jeunesse de la Frontière, 19/12/1909)",
                         "jogos abandonados e anulados (\"abd\")"),
                 "n/p": ("jogo não disputado (\"n/p\")", "jogos não disputados (\"n/p\")"),
                 "-": ("jogo sem resultado conhecido (\"-\")", "jogos sem resultado conhecido (\"-\")")}


def nota_1910(nota: str) -> str:
    """A nota da rodada ("[refixtured from Dec 26]") em português, com o texto da RSSSF."""
    m_ = re.match(r"^refixtured from ([A-Z][a-z]{2}) (\d{1,2})$", nota)
    if m_:
        d = _data_1910(m_.group(1), m_.group(2))
        return f"jogo remarcado: era de {d[8:]}/{d[5:7]}/{d[:4]} (RSSSF: \"{nota}\")"
    return f"RSSSF: {nota}"


def _data_1910(mes: str, dia: str) -> str:
    m = {x: i for i, x in enumerate("Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split(), 1)}[mes]
    return f"{1909 if m >= 7 else 1910}-{m:02d}-{int(dia):02d}"


def jogos_1910(cs: set, ocorr: list[str]) -> list[dict]:
    """Os jogos da Division A em lux1910.html entre os 6 que terminaram: "Round 3 [Dec 26]" (ou "Round 4" e depois "[Jan
    1]") e, depois da 7ª rodada, só os blocos de data ("[Jan 30]"); o jogo: "US Hollerich              3-0 US Rumelange".
    Placar: entra; "bt": vitória sem placar conhecido (vit_m/vit_v); "w/o": W.O. (WO_1910); "abd", "ppd", "n/p" e "-":
    não entram (contados no relatório)."""
    txt = rsssf_lux.texto(DADOS / "rsssf" / "lux1910.html")
    i0 = txt.find("\nDivision A\n\nParticipants")
    i1 = txt.find("\nCross-Table (known results", i0)
    if i0 < 0 or i1 < 0:
        raise SystemExit("1909/10: a Division A não está onde se espera em lux1910.html")
    res, fora, sem = [], 0, Counter()
    rod = data = None
    for l in txt[i0:i1].split("\n"):
        if not l.strip() or l[0].isspace():   # (tabelas, notas de duas linhas, escalações, o amistoso de 03/04)
            continue
        m_ = re.match(r"^Round (\d+)\s*(?:\[([A-Z][a-z]{2}) (\d{1,2})\])?\s*$", l)
        if m_:
            rod = int(m_.group(1))
            data = _data_1910(m_.group(2), m_.group(3)) if m_.group(2) else None
            continue
        m_ = re.match(r"^\[([A-Z][a-z]{2}) (\d{1,2})\b", l)
        if m_:
            data = _data_1910(m_.group(1), m_.group(2))
            continue
        if re.match(r"^(Table|Reported Table|NB:|Probable)", l):   # (depois da 7ª rodada, só blocos de data, sem rodada)
            rod = None
            continue
        m_ = re.match(r"^(\S.*?)\s+(\d+-\d+|bt|w/o|abd|ppd|n/p|-)\s+(\S.*?)(?:\s{2,}(.*))?$", l)
        if not m_:
            continue
        a, tok, b, nota = m_.group(1).strip(), m_.group(2), m_.group(3).strip(), (m_.group(4) or "").strip()
        if a not in NOMES_1910 or b not in NOMES_1910:
            raise SystemExit(f"1909/10: nome da RSSSF sem chave em NOMES_1910: {l!r}")
        m, v = NOMES_1910[a], NOMES_1910[b]
        if m is None or v is None:   # (conta só os que têm resultado: placar, "bt" ou "w/o")
            fora += tok not in SEM_JOGO_1910
            continue
        if not {m, v} <= cs:
            raise SystemExit(f"1909/10: clube fora da tabela: {l!r}")
        if tok in SEM_JOGO_1910:
            sem[tok] += 1
            continue
        if not data:
            raise SystemExit(f"1909/10: jogo sem data: {l!r}")
        nota_rs = nota if nota.startswith("[") and nota.endswith("]") else ""
        if tok == "bt":
            j = _jogo(m, v, None, None, "Liga", fonte="RSSSF", nm=a, nv=b)
            j["especial"] = "vit_m"
            j["obs"] = (f"vitória do {clubes.exibicao(m)} sem placar conhecido (a RSSSF diz só quem venceu: \"bt\" na "
                        f"rodada, \"w-l\" na matriz)" + (f"; {nota_1910(nota_rs[1:-1])}" if nota_rs else ""))
        elif tok == "w/o":
            if (m, v) not in WO_1910:
                raise SystemExit(f"1909/10: W.O. sem o motivo em WO_1910: {l!r}")
            (gm, gv), campo, motivo = WO_1910[(m, v)]
            j = _jogo(m, v, gm, gv, "Liga", fonte="RSSSF", nm=a, nv=b)
            j["especial"], j["campo"], j["obs"] = "awd", campo, f"W.O.: {motivo}"
        else:
            gm, gv = (int(x) for x in tok.split("-"))
            j = _jogo(m, v, gm, gv, "Liga", fonte="RSSSF", nm=a, nv=b)
            if nota_rs:
                if re.search(r"(?i)annul", nota_rs):
                    raise SystemExit(f"1909/10: jogo anulado entre os que terminaram: {l!r}")
                j["obs"] = nota_1910(nota_rs[1:-1])
        j["data"], j["rodada"] = data, rod
        res.append(j)
    ocorr.append(f"{len(res)} jogos conhecidos entre os 6 que terminaram, pelas rodadas da RSSSF (lux1910.html, com as "
                 f"datas; a rodada só nas 7 primeiras): decisão do Guilherme, 24/12/2026. Ficam de fora {fora} jogos dos "
                 f"que desistiram (Sporting, Chiers e Sparta; os resultados deles foram anulados, como em 1910/11) e "
                 + "as linhas sem jogo entre os que terminaram: "
                 + ", ".join(f"{sem[k]} {SEM_JOGO_1910[k][sem[k] > 1]}" for k in SEM_JOGO_1910 if sem[k]))
    return res


def montar_1909(t: str, W: dict, ocorr: list[str]) -> tuple[list[dict], list[dict]]:
    """1909/10: a tabela da RSSSF (sem os gols), os jogos conhecidos das rodadas da RSSSF (lux1910.html, com as datas) e o
    jogo final da última rodada (Racing 3-2 US Hollerich, 05/05/1910). A classificação fica com a tabela: os jogos
    conhecidos não são todos."""
    tbs = tb_de_rsssf(t, ocorr)
    e = {"fase": "Liga", "grupo": None, "tb": tbs[0], "jogos": [], "base": [], "rs": None, "turno": "", "sem_jogos": True,
         "acumula": False}
    cs = {x["clube"] for x in tbs[0]["ativos"]}
    js = jogos_1910(cs, ocorr)
    final = [j for j in js if (j["m"], j["v"], j["data"]) == ("Racing Club Luxembourg", "US Hollerich Bonnevoie",
                                                               "1910-05-05")]
    if len(final) != 1 or (final[0]["gm"], final[0]["gv"]) != (3, 2):
        raise SystemExit("1909/10: o jogo final (Racing 3-2 US Hollerich, 05/05/1910) não está nas rodadas da lux1910.html")
    final[0]["obs"] = ("o último jogo da liga, entre os dois primeiros (RSSSF, luxhist.html: \"Final Match (May 5): Racing "
                       "Club Luxembourg - US Hollerich/Bonnevoie 3-2 ... this was the final match of the regular league "
                       "programme and not a playoff\"; a Wikipédia o põe como \"Final\")")
    # os jogos conhecidos x a tabela (sem os gols): quem fecha (jogos, vitórias, empates e derrotas)
    conta = {c: [0, 0, 0, 0] for c in cs}
    for j in js:
        vm = (j["especial"] == "vit_m" or j["gm"] is not None and j["gm"] > j["gv"])
        vv = (j["especial"] == "vit_v" or j["gm"] is not None and j["gm"] < j["gv"])
        for c, ganhou, perdeu in ((j["m"], vm, vv), (j["v"], vv, vm)):
            conta[c][0] += 1
            conta[c][1 if ganhou else 3 if perdeu else 2] += 1
    tb_ = {x["clube"]: pub_wiki(x, pontos(t))[:4] for x in tbs[0]["ativos"]}
    fecham = [c for c in sorted(cs, key=lambda c: [x["clube"] for x in tbs[0]["ativos"]].index(c)) if conta[c] == tb_[c]]
    faltam = [f"{c} ({conta[c][0]} de {tb_[c][0]})" for c in sorted(cs, key=lambda c: [x["clube"] for x in
                                                                                       tbs[0]["ativos"]].index(c))
              if conta[c] != tb_[c]]
    n_tb = sum(x[0] for x in tb_.values()) // 2
    ocorr.append(f"os {len(js)} jogos conhecidos não fecham com a tabela final da RSSSF ({n_tb} jogos, \"based on available "
                 f"data\", sem os gols): fecham {' e '.join(fecham) or 'nenhum'}; faltam jogos de {', '.join(faltam)}. A "
                 f"classificação fica com a tabela publicada; a Wikipédia lista os 9 inscritos sem os números (o Sporting, o "
                 f"Chiers e o Gallia/Sparta desistiram, com os resultados anulados)")
    return [e], js


# ------------------------------------------------------------------ principal
def main() -> None:
    sys.stdout.reconfigure(encoding="utf-8")
    camp_rs = campeoes_rsssf()
    nomes = defaultdict(lambda: defaultdict(set))
    ocorr = defaultdict(list)
    tab = defaultdict(list)
    linhas_rel, criterios = [], {}
    wikis = {t: ler_wiki(t) for t in TEMPORADAS}
    clubes_de = {}
    for t, w in wikis.items():
        if t in SO_TABELA:
            clubes_de[t] = {nome_rs_1(x["nome"], t) for tb in tabelas_rsssf(t)[0] for x in tb["linhas"]}
        elif t in MATA_MATA:
            clubes_de[t] = set()
        elif era_rsssf(t) and not tabelas_liga(w, t):
            clubes_de[t] = {nome_rs_1(x["nome"], t) for tb in tabelas_rsssf(t)[0] for x in tb["linhas"]}
        else:
            prim = [tb for tb in tabelas_liga(w, t) if fase_de(tb["caminho"])[0] in ("Liga", "Primeira fase")]
            clubes_de[t] = {x["clube"] for tb in prim for x in tb["ativos"]}
    for t_ in (PROXIMA, "2019/20"):
        og_ = carregar_ogol(t_)
        if og_:
            clubes_de[t_] = {c for o in og_ for c in (o["m"], o["v"]) if c}
    for t in TEMPORADAS:
        ocorr[t].extend(EXPLICACOES.get(t, []))
        W = wikis[t]
        pts = pontos(t)
        des: list[dict] = []
        extra: list[dict] = []
        og = []
        if t in SO_TABELA:
            etapas, extra = montar_1909(t, W, ocorr[t])
        elif t in MATA_MATA:
            etapas = []
        else:
            if era_rsssf(t):
                W["blocos_w"] = W["blocos"]
                W["blocos"] = blocos_rsssf(t, ocorr[t])
                if not tabelas_liga(W, t):
                    W["tbs"] = tb_de_rsssf(t, ocorr[t])
            etapas = etapas_wiki(t, W, ocorr[t])
        for e in etapas:
            for x in e["tb"]["ativos"]:
                if x["clube"].startswith("?"):
                    raise SystemExit(f"{t}: clube da Wikipédia sem cadastro numa tabela da 1ª divisão: {x['clube'][1:]}")
        cs = {x["clube"] for e in etapas for x in e["tb"]["ativos"]}
        if t not in SO_TABELA and t not in MATA_MATA:
            for e in etapas:   # a base acumulada (a 2ª fase com os jogos da 1ª) quando fecha melhor com a tabela
                if e["base"] and t not in METADE:   # (de 1987/88 a 1993/94 as fases finais não acumulam os jogos)
                    so = dist_etapa(e, pts)
                    e["acumula"] = True
                    if dist_etapa(e, pts) > so:
                        e["acumula"] = False
            casar_rs_tabela(t, etapas, pts, ocorr[t])
            # ---- até 1998/99: a matriz da Wikipédia, 2ª fonte do placar
            if era_rsssf(t) and W.get("blocos_w"):
                xs = externos_wiki(t, W, etapas)
                sobras_w = aplicar_externo(t, etapas, [x for x in xs if {x["m"], x["v"]} <= cs], "Wikipédia", pts,
                                           ocorr[t], com_data=False)
                n_c = sum(1 for e in etapas for j in e["jogos"] if "Wikipédia" in j.get("ext", {}))
                n_t = sum(len(e["jogos"]) for e in etapas)
                ocorr[t].append(f"matriz de resultados da Wikipédia (2ª fonte do placar): {n_c} de {n_t} jogos da base "
                                f"com par nela")
                fora_w = [x for x in xs if not {x["m"], x["v"]} <= cs]
                for x in (sobras_w + fora_w)[:6]:
                    ocorr[t].append(f"jogo da matriz de resultados da Wikipédia sem par na base: {x['m']} "
                                    f"{x['gm']}-{x['gv']} {x['v']}")
            elif era_rsssf(t):
                ocorr[t].append("o artigo da Wikipédia não tem a matriz de resultados: os jogos só pela base da RSSSF")
            # ---- ogol (desde 2006/07): data, hora, rodada e código
            og = carregar_ogol(t) if TEMPORADAS_ORDEM[t] >= TEMPORADAS_ORDEM[OGOL_DESDE] else []
            if og:
                for o in og:
                    if o["m"] is None or o["v"] is None:
                        raise SystemExit(f"{t}: clube do ogol sem cadastro: {o['nm']} ({o['ids'][0]}) x {o['nv']} "
                                         f"({o['ids'][1]})")
                for o in og:
                    for lado in ("m", "v"):
                        nomes[o[lado]][f"ogol:{o['n' + lado]}"].add(t)
                nao_jog = [o for o in og if o["gm"] is None]
                for o in og:
                    if o["id"] in IGNORA_OGOL:
                        ocorr[t].append(f"jogo do ogol fora do pacote (ogol:{o['id']}): {IGNORA_OGOL[o['id']]}")
                og = [o for o in og if o["gm"] is not None and o["id"] not in IGNORA_OGOL]
                if nao_jog:
                    ocorr[t].append(f"{len(nao_jog)} jogos do ogol sem placar (não disputados), fora do pacote")
                for o in og:
                    o["etapa"] = etapa_ogol(o, etapas)
                fora_og = [o for o in og if not ({o["m"], o["v"]} <= cs) or o["etapa"] is None]
                sobras = aplicar_externo(t, etapas, [o for o in og if o not in fora_og], "ogol", pts, ocorr[t])
                for o in sobras + fora_og:
                    ocorr[t].append(f"jogo do ogol sem par na matriz da Wikipédia (fora do pacote): {o['m']} {o['gm']}-"
                                    f"{o['gv']} {o['v']} ({o['data']}, fase \"{o['fase_og']}\")")
                n_c = sum(1 for e in etapas for j in e["jogos"] if "ogol" in j.get("ext", {}))
                n_t = sum(len(e["jogos"]) for e in etapas)
                ocorr[t].append(f"ogol: {n_c} de {n_t} jogos da matriz com par nele (data, hora, rodada)")
            # ---- RSSSF: as rodadas das páginas de temporada (a data e a rodada antes do ogol; o 3º placar)
            anul = ANULADOS.get(t, (set(), ""))[0]
            rs_liga = externos_rsssf(t, etapas, cs | anul, ocorr[t])
            if rs_liga:
                s_an = [x for x in rs_liga if {x["m"], x["v"]} & anul]
                if s_an:
                    ocorr[t].append(f"{len(s_an)} jogos da RSSSF de clubes com os resultados anulados, fora do pacote")
                com = [x for x in rs_liga if x not in s_an]
                sobras_rs = aplicar_externo(t, etapas, com, "RSSSF", pts, ocorr[t], com_data=True)
                for e in etapas:
                    for j in e["jogos"]:
                        k_ = (t, j["m"], j["v"])
                        if k_ in DATA_RSSSF_ERRADA and j["data"]:
                            ocorr[t].append(f"{j['m']} x {j['v']}: sem data ({DATA_RSSSF_ERRADA[k_]})")
                            j["obs"] = "; ".join(y for y in (j["obs"], f"sem data: {DATA_RSSSF_ERRADA[k_]}") if y)
                            j["data"] = None
                mando_rs = [j for e in etapas for j in e["jogos"] if j.get("_mando_rs")]
                if mando_rs:
                    ocorr[t].append(f"{len(mando_rs)} jogos com o mando das rodadas da RSSSF; a matriz da Wikipédia os dá "
                                    f"na outra casa, com o mesmo resultado (ex.: {mando_rs[0]['_mando_rs']})")
                for x in sobras_rs[:8]:
                    ocorr[t].append(f"jogo da RSSSF sem par na {base_nome(t)}: {x['m']} {x['gm']}-{x['gv']} {x['v']} "
                                    f"(rodada {x['rodada']}, {x['data'] or 'sem data'})")
                n_c = sum(1 for e in etapas for j in e["jogos"] if "RSSSF" in j.get("ext", {}))
                n_t = sum(len(e["jogos"]) for e in etapas)
                ocorr[t].append(f"RSSSF rodada a rodada ({rsssf_nome(t)}.html): {n_c} de {n_t} jogos da base com par nela"
                                + (" (a data e a rodada, quando ela dá)" if not og else " (3ª fonte do placar)"))
            resolver_placares(t, etapas, pts, ocorr[t])
            sem_data = [j for e in etapas for j in e["jogos"] if not j["data"]]
            if (og or rs_liga) and sem_data and len(sem_data) < sum(len(e["jogos"]) for e in etapas):
                ocorr[t].append(f"{len(sem_data)} jogos sem par datado no ogol ou na RSSSF: ficam sem data (ex.: "
                                f"{sem_data[0]['m']} x {sem_data[0]['v']} {sem_data[0]['gm']}-{sem_data[0]['gv']}, "
                                f"{sem_data[0]['fase']})")
            des = decisoes(t, cs, pts, etapas, ocorr[t])
        # ---- 1914/15 e 1944/45: o mata-mata
        if t == "1914/15":
            for fase, m, v, gm, gv, data, wo, obs in JOGOS_1915:
                j = _jogo(m, v, gm, gv, fase, fonte="RSSSF")
                j["data"], j["obs"] = data, obs + ("" if data else "; sem data")
                if wo:
                    j["especial"], j["campo"] = "awd", (0, 0)
                extra.append(j)
            ocorr[t].append(ANULADOS_1915)
        if t in MATA_MATA:
            for fase, grupo, m, v, gm, gv, obs in JOGOS_1945:
                j = _jogo(m, v, gm, gv, fase, grupo, fonte="RSSSF")
                j["obs"] = "; ".join(x for x in (obs, "sem data; local não informado (a ordem é a da RSSSF)") if x)
                extra.append(j)
        if t in GRUPO_COM_2A:   # o grupo de rebaixamento com a 2ª divisão é uma barragem: fora do pacote, como no geo-1
            fora = [e for e in etapas if e["fase"] == "Grupo de rebaixamento"]
            if fora:
                etapas = [e for e in etapas if e not in fora]
                ocorr[t].append(f"{'os grupos' if len(fora) > 1 else 'o grupo'} de rebaixamento com a 2ª divisão "
                                f"({sum(len(e['jogos']) for e in fora)} jogos) fora do pacote, como as barragens com a "
                                "2ª divisão (decisão do Guilherme, 24/12/2026)")
        jogos = [j for e in etapas for j in e["jogos"]] + des + extra
        conf_ol = conferir_onelegs(t, W, jogos, ocorr[t]) if W["onelegs"] else (0, 0)
        for j in jogos:
            for lado in ("m", "v"):
                fonte_n = "rsssf" if j["fonte"].startswith("RSSSF") else "wikipedia"
                nomes[j[lado]][f"{fonte_n}:{j['n' + lado]}"].add(t)
        # ---- tabelas publicadas x jogos, fase a fase
        conferidas = divergentes = 0
        punicao: dict[str, int] = {}
        partida: dict[str, Fraction] = {}
        for e in etapas:
            tb = e["tb"]
            for x in tb["ativos"]:
                nomes[x["clube"]][f"{'rsssf' if tb.get('de_rsssf') else 'wikipedia'}:{x['nome']}"].add(t)
                if x.get("partida") is not None:
                    partida[x["clube"]] = x["partida"]
                elif x["ajuste"]:
                    punicao[x["clube"]] = punicao.get(x["clube"], 0) + x["ajuste"]
            for x in e["rs"] or []:
                if x.get("partida") is not None and x["clube"] not in partida:
                    partida[x["clube"]] = x["partida"]
                if x.get("casado_por", "nome") in casar_tabela.APELIDO_OK:
                    nomes[x["clube"]][f"rsssf:{x['nome']}"].add(t)
            rot = f" ({e['fase']}{' · ' + e['grupo'] if e['grupo'] else ''})" if len(etapas) > 1 else ""
            if e["sem_jogos"]:
                for x in tb["ativos"]:
                    tab["tabelas_publicadas"].append({
                        "temporada": t, "fase": e["fase"], "grupo": e["grupo"], "posicao": x["posicao"],
                        "nome_fonte": x["nome"], "clube": clubes.exibicao(x["clube"]),
                        **dict(zip(("jogos", "vitorias", "empates", "derrotas", "gols_pro", "gols_contra", "pontos"),
                                   pub_wiki(x, pts))), "fonte": tb["url"]})
                continue
            calc = calcular((e["base"] + e["jogos"]) if e["acumula"] else e["jogos"], pts)
            calc_ac = calcular(e["base"] + e["jogos"], pts)
            aj_tb = {x["clube"]: x["ajuste"] or 0 for x in tb["ativos"]}
            pts_w = {x["clube"]: pub_wiki(x, pts)[6] for x in tb["ativos"]}
            erros = {}
            fonte_tb = "RSSSF" if tb.get("de_rsssf") else "Wikipédia"
            for fonte, url, linhas_, f_pub in ((fonte_tb, tb["url"], tb["ativos"], lambda x: pub_wiki(x, pts)),
                                               ("RSSSF", e.get("fonte_rs"), e["rs"] or [], pub_rs)):
                if not linhas_:
                    continue
                erro = []
                acum_rs = fonte == "RSSSF" and e.get("rs_acum")
                for x in linhas_:
                    c = (calc_ac if acum_rs else calc).get(x["clube"])
                    pub = f_pub(x)
                    if acum_rs:
                        meu = (c[:6] + [pts_w.get(x["clube"])]) if c else None
                    else:
                        meu = (c[:6] + [c[6] + c[7] + aj_tb.get(x["clube"], 0)]) if c else None
                    if pub != meu:
                        erro.append((x["clube"], pub, meu))
                    tab["tabelas_publicadas"].append({
                        "temporada": t, "fase": e["fase"], "grupo": e["grupo"], "posicao": x["posicao"],
                        "nome_fonte": x["nome"], "clube": clubes.exibicao(x["clube"]), "jogos": pub[0], "vitorias": pub[1],
                        "empates": pub[2], "derrotas": pub[3], "gols_pro": pub[4], "gols_contra": pub[5],
                        "pontos": pub[6], "fonte": url})
                erros[fonte] = erro
                if erro:
                    divergentes += 1
                else:
                    conferidas += 1
            for fonte, erro in erros.items():
                outra = [f_ for f_ in erros if f_ != fonte]
                for c, pub, meu in erro[:8]:
                    fecha = outra and c not in {x[0] for x in erros[outra[0]]}
                    ocorr[t].append(f"tabela{rot} da {fonte} x jogos — {c} tabela {pub} jogos {meu}"
                                    + (f" (a tabela da {outra[0]} fecha com os jogos)" if fecha else ""))
            ordem_tb = [x["clube"] for x in tb["ativos"]]
            so_tb = {c: calc[c] for c in ordem_tb}
            jogos_e = (e["base"] + e["jogos"]) if e["acumula"] else e["jogos"]
            aj_ord = {c: aj_tb.get(c, 0) + (float(partida[c]) if c in partida and e["fase"] == "Grupo do título" else 0)
                      for c in ordem_tb}
            tent = {cr: ordenar(so_tb, aj_ord, cr, jogos_e, pts) for cr in ("saldo", "confronto", "media")}
            ok = [cr for cr, o in tent.items() if o == ordem_tb]
            cr = ok[0] if ok else min(tent, key=lambda q: sum(a != b for a, b in zip(tent[q], ordem_tb)))
            if not ok:
                d_ = [c for c, d in zip(ordem_tb, tent[cr]) if c != d]
                pares_des = {frozenset((j["m"], j["v"])) for j in des}
                if len(d_) == 2 and frozenset(d_) in pares_des:
                    ocorr[t].append(f"a ordem oficial{rot} entre {d_[0]} e {d_[1]} (empatados) é a do desempate depois da "
                                    f"tabela; o critério calculado ({cr}) os inverte")
                else:
                    ocorr[t].append(f"nenhum critério calculado reproduz a ordem oficial{rot}; o mais próximo ({cr}) difere em "
                                    f"{len(d_)} posições (ex.: {d_[:2]})")
            criterios[(t, id(e))] = (cr, bool(ok))
            e["criterio"] = cr
            n_esp = sum(pub_wiki(x, pts)[0] for x in tb["ativos"]) // 2
            if not e["acumula"] and len(e["jogos"]) != n_esp:
                ocorr[t].append(f"{len(e['jogos'])} jogos{rot} para {len(tb['ativos'])} clubes (esperados {n_esp})")
        # os jogos da base que não fecham com as tabelas publicadas, sem outra fonte jogo a jogo: a classificação final
        # fica com os números publicados (as duas tabelas concordam), com a observação na linha (copiado do mlt-1)
        publicados = {}
        tem_3a = any(j.get("ext") for e in etapas for j in e["jogos"])
        if len(etapas) == 1 and not etapas[0]["sem_jogos"] and not tem_3a:
            e0 = etapas[0]
            calc0 = calcular(e0["jogos"], pts)
            rs0 = {y["clube"]: pub_rs(y)[:6] for y in e0["rs"] or []}
            for x in e0["tb"]["ativos"]:
                pub = pub_wiki(x, pts)[:6]
                if calc0[x["clube"]][:6] != pub and rs0.get(x["clube"], pub) == pub:
                    publicados[x["clube"]] = pub
            if publicados:
                ocorr[t].append(f"os jogos da matriz não fecham com as tabelas publicadas em {len(publicados)} clubes: a "
                                f"classificação final fica com os números publicados (observação na linha)")
        if len(etapas) == 1 and etapas[0]["sem_jogos"]:
            publicados = {x["clube"]: pub_wiki(x, pts)[:6] for x in etapas[0]["tb"]["ativos"]}
        # ---- classificação final
        liga_js = [j for j in jogos if j["fase"] not in DECISOES]
        numeros = calcular(liga_js, pts)
        if t == "1914/15" or t in MATA_MATA:
            fases = (["Primeira fase", "Jogos do título", "Final"] if t == "1914/15" else
                     ["Qualificação", "Quartas de final", "Semifinal", "Final"])
            camp_k = clubes.esd(camp_rs.get(t, ""), t)
            final = [j for j in jogos if j["fase"] == "Final"][-1]
            campeao = vencedor(final)
            ordem = ordem_copa(jogos, campeao, fases)
            numeros = calcular(jogos, pts)
            fonte_ordem = ("RSSSF (mata-mata: o campeão em 1º, o vice em 2º, depois a fase alcançada e a campanha; D-02)")
            if camp_k != campeao:
                ocorr[t].append(f"campeão diferente na lista de campeões da RSSSF: {camp_rs.get(t)} (mata-mata: {campeao})")
        else:
            ordem, fonte_ordem = ordem_final(t, etapas, jogos, pts, ocorr[t])
            if t in CAMPEAO_FEDERACAO:
                c_f, motivo = CAMPEAO_FEDERACAO[t]
                ordem.remove(c_f)
                ordem.insert(0, c_f)
                ocorr[t].append(motivo)
                fonte_ordem += "; o campeão pela federação (RSSSF, luxchamp.html)"
            campeao = ordem[0]
        # pontos oficiais: os das tabelas acumuladas das fases finais (1999/2000 a 2005/06) e, de 1987/88 a 1993/94, os
        # pontos de partida (a metade da 1ª fase) mais os da fase final
        oficial: dict[str, Fraction] = {}
        for e in etapas:
            if e["fase"] not in ("Grupo do título", "Grupo de rebaixamento"):
                continue
            calc_so = calcular(e["jogos"], pts)
            if t in METADE and e["fase"] == "Grupo do título":
                p1 = {x["clube"]: pub_wiki(x, pts)[6] for e2 in etapas if e2["fase"] == "Primeira fase"
                      for x in e2["tb"]["ativos"]}
                for x in e["tb"]["ativos"]:
                    c = x["clube"]
                    pt = partida.get(c)
                    if pt is None:
                        ocorr[t].append(f"{c}: sem os pontos de partida da fase final nas tabelas")
                        continue
                    if c in p1 and pt != Fraction(p1[c], 2):
                        ocorr[t].append(f"{c}: pontos de partida {float(pt):g} nas tabelas; a metade dos {p1[c]} da 1ª fase "
                                        f"é {p1[c] / 2:g}")
                    oficial[c] = pt + calc_so[c][6]
            elif e["acumula"] and t not in METADE:
                for x in e["tb"]["ativos"]:
                    oficial[x["clube"]] = Fraction(pub_wiki(x, pts)[6])
        ajuste_1 = defaultdict(int)
        for e in etapas:
            for x in e["tb"]["ativos"]:
                ajuste_1[x["clube"]] += x["ajuste"] or 0
        prox = PROXIMA_DE.get(t) or (TEMPORADAS[TEMPORADAS.index(t) + 1] if t != TEMPORADAS[-1] else PROXIMA)
        rebaixados = set()
        if TEMPORADAS_ORDEM[t] <= TEMPORADAS_ORDEM[SEM_REBAIXAMENTO_ATE]:
            saiu = [c for c in ordem if prox in clubes_de and c not in clubes_de[prox]]
            if saiu:
                ocorr[t].append(f"não estão na temporada seguinte, sem queda em campo ({', '.join(saiu)}): até "
                                f"{SEM_REBAIXAMENTO_ATE} as fontes não dão rebaixamento (ver as regras no começo)")
        elif t in MATA_MATA:
            pass
        elif prox in clubes_de:
            for c in ordem:
                if c not in clubes_de[prox]:
                    if (t, c) in NAO_REBAIXADOS:
                        ocorr[t].append(f"{c} não está na temporada seguinte, mas não caiu: {NAO_REBAIXADOS[(t, c)]}")
                    else:
                        rebaixados.add(c)
            marca = {x["clube"] for e in etapas for x in e["tb"]["ativos"] if caiu_marca(x)}
            marca |= {x["clube"] for e in etapas for x in e["rs"] or [] if re.search(r"(?i)\b(rel|relegated)\b",
                                                                                    x.get("resto") or "")}
            if marca and marca != rebaixados:
                ocorr[t].append(f"rebaixados ({', '.join(sorted(rebaixados)) or '—'}) diferentes da marca das tabelas "
                                f"({', '.join(sorted(marca))})")
        nome_c = camp_rs.get(t)
        if nome_rs_1(nome_c or "", t) != campeao and not (t == "1914/15" or t in MATA_MATA):
            ocorr[t].append(f"campeão diferente na lista de campeões da RSSSF: {nome_c} (classificação: {campeao})")
        notas_tb = {}
        finais_tb = [e["tb"] for e in etapas if e["fase"] in ("Grupo do título", "Grupo de rebaixamento")] or \
            [e["tb"] for e in etapas]
        for tb_n in sorted([e["tb"] for e in etapas], key=lambda tb_: tb_ not in finais_tb):
            for x in tb_n["ativos"]:
                txt_n = x["nota"] or (x["hth"] if tb_n in finais_tb else None)
                if txt_n:
                    try:
                        notas_tb.setdefault(x["clube"], notas_wiki.traduzir(txt_n))
                    except KeyError as k:
                        notas_tb.setdefault(x["clube"], None)
                        ocorr[t].append(f"nota da tabela sem tradução: {k}")
        frac = []
        for pos, c in enumerate(ordem, 1):
            j_, v_, e_, d_, gp, gc, p, b = numeros[c] if c in numeros else [0] * 8
            obs = []
            if c in publicados:
                if c in numeros and t not in SO_TABELA:
                    obs.append(f"números da tabela publicada; os jogos da matriz somam {j_} jogos, {v_}-{e_}-{d_} e "
                               f"{gp}-{gc} gols")
                j_, v_, e_, d_, gp, gc = publicados[c]
                p = pts[0] * v_ + pts[1] * e_ + pts[2] * d_
            if notas_tb.get(c):
                obs.append(notas_tb[c])
            if t in CAMPEAO_FEDERACAO and pos <= 2:
                obs.append(CAMPEAO_FEDERACAO[t][1])
            if (t, c) in NAO_REBAIXADOS:
                obs.append(f"não caiu: {NAO_REBAIXADOS[(t, c)]}")
            pontos_l, aj = p + ajuste_1.get(c, 0), ajuste_1.get(c, 0)
            if c in oficial:
                if t in METADE:
                    o_ = oficial[c]
                    if o_.denominator != 1:
                        pontos_l = aj = None
                        frac.append(c)
                        obs.append(f"pontos oficiais: {str(float(o_)).replace('.', ',')} (a metade dos pontos da 1ª fase, "
                                   f"{str(float(partida[c])).replace('.', ',')}, mais os da fase final; o banco só guarda "
                                   f"pontos inteiros: pontos e ajuste_pontos vazios)")
                    else:
                        pontos_l, aj = int(o_), int(o_) - p
                        obs.append("pontos oficiais: a metade dos pontos da 1ª fase mais os da fase final (a diferença em "
                                   "ajuste_pontos: regulamento, não punição)")
                else:
                    pontos_l, aj = int(oficial[c]), int(oficial[c]) - p
            elif t in GRUPO_COM_2A:
                obs.append("só os jogos da 1ª fase: depois, o grupo de rebaixamento com a 2ª divisão, fora do pacote como as "
                           "barragens")
            tab["classificacao_final"].append({
                "temporada": t, "posicao": pos, "clube": clubes.exibicao(c), "jogos": j_, "vitorias": v_, "empates": e_,
                "derrotas": d_, "gols_pro": gp, "gols_contra": gc, "pontos": pontos_l, "ajuste_pontos": aj,
                "situacao": "campeao" if c == campeao else "rebaixado" if c in rebaixados else None,
                "fonte": fonte_ordem, "observacao": troca_base(t, "; ".join(obs)) or None})
        if frac:
            ocorr[t].append(f"meio ponto na fase final ({', '.join(frac)}): pontos e ajuste_pontos vazios, com o valor na "
                            f"observação da linha (o banco só guarda pontos inteiros, como no chn-1)")
        # ---- partidas e gols
        if all(j["data"] for j in jogos):
            jogos.sort(key=lambda j: (j["data"], j["rodada"] or 0, ORDEM_FASES.get(j["fase"], 50), j["m"]))
        else:
            jogos.sort(key=lambda j: (ORDEM_FASES.get(j["fase"], 50), j["grupo"] or "", j["data"] or "9999",
                                      j["rodada"] or 99, j["m"], j["v"], j["gm"] if j["gm"] is not None else -1))
        gols_ano = autor_ano = 0
        rot_id = t.replace("/", "-")
        for i, j in enumerate(jogos, 1):
            pid = f"{rot_id}-{i:04d}"
            obs = j["obs"]
            if j.get("data_outra"):
                obs = "; ".join(x_ for x_ in (obs, f"a RSSSF dá a data {j['data_outra']}") if x_)
            if j.get("_d246") and j["data"]:   # D-246 (26/12/2026): "data incerta (a página: 29/11?)"
                obs = "; ".join(x_ for x_ in (obs, intervalos.nota_d246(j["data"])) if x_)
            iv = j.get("_iv")
            if iv:   # D-228 (Guilherme, 25/12/2026): a RSSSF dá só o intervalo de datas ("Round 5 [Oct 2,3]")
                N_D228["sob intervalo"] += 1
                if not j["data"]:
                    obs = "; ".join(x_ for x_ in (obs, rsssf_lux.texto_intervalo(iv)) if x_)
                    N_D228["sem data"] += 1
                else:
                    N_D228["data exata de outra fonte"] += 1
                    if not iv[0] <= j["data"] <= iv[1]:
                        N_D228["fora do intervalo"] += 1
                        obs = "; ".join(x_ for x_ in (obs, f"a RSSSF dá só o intervalo (entre {rsssf_lux.dias_intervalo(iv)}); "
                                                           "a data de outra fonte, que fica, cai fora dele") if x_)
            tab["partidas"].append({
                "id": pid, "temporada": t, "fase": j["fase"], "grupo": j["grupo"], "rodada": j["rodada"], "data": j["data"],
                "hora": j["hora"], "mandante": clubes.exibicao(j["m"]), "visitante": clubes.exibicao(j["v"]),
                "gols_mandante": None if j.get("dois") else j["gm"], "gols_visitante": None if j.get("dois") else j["gv"],
                "penaltis_mandante": j["pen"][0] if j.get("pen") else None,
                "penaltis_visitante": j["pen"][1] if j.get("pen") else None,
                "resultado_especial": j["especial"], "estadio": None, "cidade": None, "publico": None,
                "fonte": troca_base(t, j["fonte"]), "fonte_id": j["fonte_id"], "gols_texto": None,
                "observacao": troca_base(t, obs), "arbitro": None, "_derrota_dois": bool(j.get("dois"))})
            gols_ano += (j["gm"] or 0) + (j["gv"] or 0) if not j.get("dois") else 0
            if j.get("autores_rs") and not j["especial"]:
                for c, lista in zip((j["m"], j["v"]), j["autores_rs"]):
                    for nome, mi, ac, tipo in lista:
                        tab["gols"].append({"partida_id": pid, "clube": clubes.exibicao(c), "jogador": nome, "minuto": mi,
                                            "acrescimo": ac, "tipo": tipo, "fonte": j.get("autores_fonte") or "RSSSF"})
                autor_ano += j["gm"] + j["gv"]
        # ---- classificação rodada a rodada (liga de uma fase com todas as rodadas)
        if len(etapas) == 1 and etapas[0]["jogos"] and all(j["rodada"] for j in etapas[0]["jogos"]) and not extra:
            e0 = etapas[0]
            aj0 = {x["clube"]: x["ajuste"] or 0 for x in e0["tb"]["ativos"]}
            pos_reb = {p for p, c in enumerate(ordem, 1) if c in rebaixados}
            js0 = e0["jogos"]
            for r in sorted({j["rodada"] for j in js0}):
                ate = [j for j in js0 if j["rodada"] <= r]
                parcial = calcular(ate, pts)
                for pos, c in enumerate(ordenar(parcial, aj0, e0.get("criterio", "saldo"), ate, pts), 1):
                    jj, v_, e_, d_, gp, gc, p, b = parcial[c]
                    tab["classificacao_rodada"].append({
                        "temporada": t, "rodada": r, "clube": clubes.exibicao(c), "posicao": pos,
                        "pontos": p + b + aj0.get(c, 0), "jogos": jj, "vitorias": v_, "empates": e_, "derrotas": d_,
                        "gols_pro": gp, "gols_contra": gc,
                        "zona": "titulo" if pos == 1 else "rebaixamento" if pos in pos_reb else "meio"})
        # ---- edição, fases, conferência
        pun = "; ".join(f"{c} {v:+d} ponto{'s' if abs(v) > 1 else ''}" for c, v in sorted(punicao.items()))
        obs_ed = [x for x in (
            f"punições: {pun}" if pun else "",
            ("o grupo do título começou com a metade dos pontos da 1ª fase, sem arredondar: regulamento, não punição (a "
             "classificação traz os pontos oficiais; com meio ponto, pontos vazios e o valor na observação)") if t in METADE
            else "",
            NOTA_EDICAO.get(t, ""),
            ANULADOS[t][1] if t in ANULADOS else "",
            ANULADOS_1915 if t == "1914/15" else "",
        ) if x]
        vice = ordem[1] if len(ordem) > 1 else None
        tab["edicoes"].append({
            "temporada": t, "ano_inicio": ano_inicio(t), "ano_fim": ano_fim(t), "nome_oficial": nome_oficial(t),
            "num_clubes": len(ordem), "pontos_vitoria": pts[0], "pontos_empate": None, "pontos_derrota": None,
            "formato": formato_edicao(t, etapas, jogos, pts),
            "campeao": clubes.exibicao(campeao), "vice": clubes.exibicao(vice) if vice else None, "co_campeao": None,
            "fontes": " + ".join(x for x in ("RSSSF" if era_rsssf(t) or t in SO_TABELA else "Wikipédia",
                                             "Wikipédia" if era_rsssf(t) or t in SO_TABELA else "",
                                             "ogol" if og else "", "" if era_rsssf(t) or t in SO_TABELA else "RSSSF") if x),
            "observacao": troca_base(t, "; ".join(dict.fromkeys(obs_ed))) or None, "oficial": None})
        crit_txt = {"saldo": "pontos, saldo de gols, gols marcados", "media": "pontos, média de gols (goal average)",
                    "confronto": "pontos, confronto direto, saldo de gols"}
        fases_ed = {}
        for e in etapas:
            if e["fase"] not in fases_ed:
                n_g = sum(1 for x in etapas if x["fase"] == e["fase"])
                liga_ = e["fase"] in ("Liga", "Primeira fase") and not e["grupo"]
                fases_ed[e["fase"]] = {"temporada": t, "fase": e["fase"], "tipo": "liga" if liga_ else "grupos",
                                       "num_grupos": None if liga_ else n_g, "formato_serie": "pontos_corridos",
                                       "criterio": crit_txt[e.get("criterio", "saldo")] +
                                       ("; pontos acumulados com a 1ª fase" if e.get("acumula") else
                                        "; começa com a metade dos pontos da 1ª fase" if t in METADE and
                                        e["fase"] == "Grupo do título" else "")}
        for f in dict.fromkeys(j["fase"] for j in jogos):
            if f not in fases_ed:
                fases_ed[f] = {"temporada": t, "fase": f, "tipo": "grupos" if f == "Qualificação" else "mata_mata",
                               "num_grupos": 2 if f == "Qualificação" else None,
                               "formato_serie": "pontos_corridos" if f == "Qualificação" else "jogo_unico",
                               "criterio": "jogo único; empate, novo jogo" if f != "Qualificação" else
                               "turno único entre os da série (Centro) e jogos contra os segundos (Bassin Minier)"}
        ini_f = {f: min((j["data"] for j in jogos if j["fase"] == f and j["data"]), default=None) for f in fases_ed}
        com_datas = all(ini_f.values())
        for k, f in enumerate(sorted(fases_ed, key=lambda f: ((ini_f[f] if com_datas else ""), ORDEM_FASES.get(f, 50))), 1):
            tab["fases"].append({"ordem": k, **fases_ed[f]})
        esperados = (sum(pub_wiki(x, pts)[0] for x in etapas[0]["tb"]["ativos"]) // 2
                     if len(etapas) == 1 and not des and not extra and not etapas[0]["sem_jogos"] else None)
        tab["conferencia"].append({"temporada": t, "jogos": len(jogos), "jogos_esperados": esperados,
                                   "tabelas_conferidas": conferidas + conf_ol[0], "tabelas_divergentes": divergentes + conf_ol[1],
                                   "gols": gols_ano, "gols_com_autor": autor_ano,
                                   "observacao": f"campeão {clubes.exibicao(campeao)}; lista da RSSSF: {nome_c or '—'}"})
        ocorr[t] = [troca_base(t, o) for o in ocorr[t]]
        linhas_rel.append((t, len(ordem), len(jogos), gols_ano, autor_ano, conferidas + conf_ol[0],
                           divergentes + conf_ol[1], clubes.exibicao(campeao), pun))
        print(f"{t}: {len(jogos)} jogos, {len(ordem)} clubes, tabelas {conferidas} ok / {divergentes} div, autores {autor_ano}, "
              f"campeão {campeao}", flush=True)

    for x in tab["classificacao_final"]:
        if x["clube"] not in nomes:
            nomes[x["clube"]][f"wikipedia:{x['clube']}"].add(x["temporada"])
    usados = {x["mandante"] for x in tab["partidas"]} | {x["visitante"] for x in tab["partidas"]} | \
        {x["clube"] for x in tab["classificacao_final"]} | {x["clube"] for x in tab["tabelas_publicadas"]}
    for c, (cidade, pais) in sorted(clubes.CLUBES.items()):
        if clubes.exibicao(c) in usados:
            tab["clubes"].append({"clube": clubes.exibicao(c), "regiao": None, "cidade": cidade, "pais": pais,
                                  "nomes_fonte": "|".join(f"{k}:{faixa(v)}" for k, v in sorted(nomes[c].items()))})
    sem = sorted(usados - {x["clube"] for x in tab["clubes"]})
    if sem:
        raise SystemExit(f"clubes usados sem cadastro: {sem}")
    tab["paises"] = [{"codigo": "LUX", "nome": "Luxemburgo", "confederacao": "UEFA"}]
    clubes_da = defaultdict(set)
    for x in tab["classificacao_final"]:
        clubes_da[x["temporada"]].add(x["clube"])
    tab["artilheiros"] = artilheiros(ocorr, clubes_da)
    gravar(PACOTE, COMPETICAO, tab)
    relatorio(linhas_rel, ocorr, tab, criterios)


def hora_texto(tab: dict) -> str:
    """O parágrafo da hora no relatório (PE-T1)."""
    ids = [i[5:] for x in tab["partidas"] for i in (x["fonte_id"] or "").split("|") if i.startswith("ogol:")]
    n_meia = sum(1 for i in ids if i in MEIA_NOITE_OGOL)
    outro = sum(len(outro_dia(t, tab)) for t in sorted(OUTRO_DIA))
    return (f"**Hora:** a hora local de Luxemburgo (PE-T1), em {sum(1 for x in tab['partidas'] if x['hora'])} jogos: a "
            f"do ogol, que vem no horário de Brasília, passada para o fuso da liga (`coleta/comum-europa/fuso.py`). "
            f"{n_meia} jogos do ogol sem hora (o ogol mostra a meia-noite do dia seguinte na Europa Central, de 19:00 a "
            f"21:00 em Brasília) ficam sem hora. " + (f"{outro} jogos com a hora local noutro dia ficam sem hora (nas ocorrências da temporada)." if outro else
                                                     "Nenhum jogo muda de dia com a conversão."))


def relatorio(linhas, ocorr, tab, criterios) -> None:
    jogos = len(tab["partidas"])
    gols = sum(int(x["gols_mandante"] or 0) + int(x["gols_visitante"] or 0) for x in tab["partidas"])
    com_data = sum(1 for x in tab["partidas"] if x["data"])
    com_rodada = sum(1 for x in tab["partidas"] if x["rodada"])
    autores = len(tab["gols"])
    cr = Counter(c for c, _ in criterios.values())
    out = [
        "# Campeonato Luxemburguês — coleta de dados", "",
        "Gerado por `python coleta/lux-1/importar.py`. Pacote em `data/coleta/lux-1/pacote/`.", "",
        f"**Edições:** {len(linhas)}, de 1909/10 a 2025/26: os títulos da lista da RSSSF (luxchamp.html, \"111\"). Ficam de "
        "fora 1912/13 e 1940/41 a 1943/44 (não disputados; a Gauliga Moselland, liga alemã da ocupação, também), 2019/20 "
        "(abandonada pela covid, sem campeão, como no gib-1), as barragens com a 2ª divisão (e, de 1987/88 a 1993/94, os "
        "grupos de rebaixamento com a 2ª divisão: decisão do Guilherme, 24/12/2026) e 2026/27.", "",
        f"**Total:** {jogos} jogos ({com_data} com data, {com_rodada} com rodada), {gols} gols ({autores} com autor), "
        f"{len(tab['clubes'])} clubes. Sem a ESPN e sem o football-data: sem cartões.", "",
        hora_texto(tab), "",
        "**Fontes:**",
        "- RSSSF (tablesl): a matriz de resultados e as tabelas de 1910/11 a 1998/99 (luxhist.html: a base dos jogos até "
        "1998/99, com os W.O. pelas notas \"NB:\" e os placares dados \"0a3\"), as páginas de temporada (lux1910.html a "
        "lux1916.html: as rodadas datadas dos primeiros anos, e os jogos conhecidos de 1909/10; lux97.html a "
        "lux2026.html: as rodadas, com a data desde 1996/97, os autores dos gols de alguns anos e as tabelas), a lista de campeões (luxchamp.html) e os desempates, o "
        "mata-mata de 1914/15 e a Coupe de la Libération de 1944/45 (luxhist.html);",
        "- Wikipédia (en): a matriz de resultados (a 2ª fonte do placar até 1998/99, a base dos jogos de 1999/2000 a "
        "2025/26), as tabelas (ordem oficial, ajustes, notas, os pontos de partida das fases finais de 1987/88 a 1993/94) e "
        "as chaves ({{OneLegResult}}) das finais e dos mata-matas;",
        "- ogol (zerozero: \"liga-luxemburguesa\"): data, hora, rodada e o código dos jogos desde 2006/07, casados pelo par e "
        "pelo placar; calendários em `data/cache/ogol-lux-1/`; a 2019/20 e a 2026/27, para saber quem caiu em 2018/19 e "
        "em 2025/26.", "",
        "**Regras:** cada tabela publicada (Wikipédia e RSSSF, casadas pelo nome e pelos números) é comparada com a tabela "
        "calculada dos jogos. Placar da base diferente da outra fonte: fica o que fecha melhor com as tabelas da fase; no "
        "empate, o das mais fontes; a base incompleta ganha os jogos que faltam pela outra fonte quando eles cabem na "
        "tabela. Até 1998/99 a base é a matriz da RSSSF e a matriz da Wikipédia é a 2ª fonte; desde 1999/2000 a base é a "
        "matriz da Wikipédia, e o mando das rodadas da RSSSF vale sobre o dela. W.O.: `resultado_especial` \"awd\", com o "
        "placar do pacote (3-0 quando não houve jogo) e os gols de campo que as tabelas contam (as notas da RSSSF: \"goal "
        "records unchanged\", \"awarded 0-0 win\"). Os clubes que desistiram ou foram excluídos com os resultados anulados "
        "(1909/10, 1910/11, 1911/12, 1913/14) ficam fora das tabelas e do pacote, como na tabela oficial. Vitória sem placar "
        "conhecido (\"bt\" na RSSSF, 1909/10): `resultado_especial` \"vit_m\"/\"vit_v\", sem os gols. De 1987/88 a 1993/94 o "
        "grupo do título começa com a metade dos pontos da 1ª fase (sem arredondar), e os grupos de rebaixamento, com "
        "clubes da 2ª divisão, ficam fora do pacote como as barragens (como no geo-1): a classificação da 1ª divisão traz o "
        "grupo do título e depois os outros pela 1ª fase, com os números só da 1ª fase; com "
        "meio ponto, pontos e ajuste_pontos ficam vazios, com o valor na observação. De 1999/2000 a 2005/06 os grupos "
        "acumulam os jogos e os pontos da 1ª fase. Rebaixado = clube que não está na 1ª divisão na temporada seguinte, "
        f"depois de buscar o motivo (D-18); {SEM_REBAIXAMENTO_TXT}. Pontos: 2 por vitória até 1994/95, 3 desde 1995/96. "
        "Os desempates depois da tabela entre clubes da 1ª divisão ficam na fase \"Desempate\", fora dos números da liga; "
        "1914/15 e 1944/45, em mata-mata, têm a classificação do mata-mata (o campeão, o vice, depois a fase alcançada; "
        "D-02).", "",
        "**Formatos:** pontos corridos quase sempre (4 a 16 clubes). Cinco séries e o mata-mata do título em 1914/15; a "
        "Coupe de la Libération em 1944/45; 1ª fase e grupo do título de 1987/88 a 1993/94 (os grupos de rebaixamento, "
        "com a 2ª divisão, ficam fora); 1ª fase, grupo do título e grupos de rebaixamento de 1999/2000 a 2005/06.", "",
        f"**Desempate:** o critério calculado que reproduz a ordem oficial (saldo em {cr['saldo']} tabelas, confronto direto "
        f"em {cr['confronto']}, média de gols em {cr['media']}).", "",
        "| Temporada | Clubes | Jogos | Gols | Gols c/ autor | Tabelas ok / div. | Campeão | Punições |",
        "|---|---|---|---|---|---|---|---|",
    ]
    for t, n, j, g, au, ok, dv, camp, pun in sorted(linhas, key=lambda x: TEMPORADAS_ORDEM[x[0]]):
        out.append(f"| {t} | {n} | {j} | {g} | {au} | {ok} / {dv} | {camp} | {pun or '—'} |")
    out += ["", "## Conferência e ocorrências, temporada a temporada", ""]
    for t, *_ in sorted(linhas, key=lambda x: TEMPORADAS_ORDEM[x[0]]):
        out += [f"### {t}", ""] + [f"- {o}" for o in ocorr.get(t, []) + outro_dia(t, tab) or ["sem ocorrências"]] + [""]
    out += [
        "## Identidade dos clubes", "",
        "- Cadastro em `coleta/comum-europa/clubes_lux.py` (identidade 1, Guilherme, 23/12/2026): um clube por artigo da "
        "Wikipédia (em inglês), seguindo os redirecionamentos de 23/12/2026 (`data/coleta/lux-1/wikipedia/"
        "_redirecionamentos.json`), com as junções que a Wikipédia faz (AS Differdange no Differdange 03, SC Differdange "
        "no Red Boys, The National Schifflange no Schifflange 95, SC Tétange no Union 05 Kayl-Tétange, Olympique Eischen "
        "no Alliance Äischdall, Jeunesse Hautcharage no Käerjéng 97, RM Hamm Benfica no Luxembourg City).",
        "- A exceção aprovada: Alliance Dudelange e US Dudelange (links para o F91 Dudelange em algumas temporadas) e "
        "Chiers Rodange e Racing Rodange (links para o FC Rodange 91), que jogaram as mesmas temporadas, ficam separados "
        "pelo nome; o Sporting Mertzig (link para a lista de clubes do país) tem chave própria; os antecessores com artigo "
        "próprio (Racing Club, Sporting Club, US Hollerich Bonnevoie, Stade Dudelange, Red Boys, CS Pétange, Spora, Union) "
        "ficam separados dos sucessores; os clubes sem artigo ficam com o nome da tabela.",
        "- Nas fontes sem link (ogol, RSSSF): o código do ogol e os padrões do cadastro; os nomes curtos das rodadas da "
        "RSSSF entre os clubes da temporada (`nome_rs_curto`, com `NOMES_EPOCA`).",
        "- Os nomes de cada fonte, com as temporadas, estão em `nomes_fonte` do `clubes.csv`.", "",
        "## O que não deu para coletar", "",
        "- **1909/10:** só os jogos conhecidos entre os 6 que terminaram, das rodadas da RSSSF (lux1910.html, com as datas: "
        "decisão do Guilherme, 24/12/2026); faltam os gols de dois jogos (\"bt\", só o vencedor) e os jogos sem resultado "
        "conhecido. Os jogos não fecham com a tabela final da RSSSF (sem os gols), e a classificação fica com ela.",
        "- **Datas de 1916/17 a 1995/96:** nenhuma fonte tem a data jogo a jogo; esses jogos ficam só com o placar das "
        "matrizes. De 1910/11 a 1915/16 as datas vêm das rodadas das páginas da RSSSF (lux1911.html a lux1916.html), onde "
        "o par e o placar casam; em 1996/97 e 1997/98 a RSSSF dá os dias da rodada, e só parte dos jogos tem a data.",
        f"- **Intervalo de datas (D-228, Guilherme, 25/12/2026):** {N_D228['sob intervalo']} jogos de 1996/97 a 2000/01 com "
        "só os dias da rodada na RSSSF (\"Round 5 [Oct 2,3]\", \"Round 5 [Sep 18-20]\", \"Round 1 [Apr 30, May 1]\"): "
        f"{N_D228['sem data']} sem data, com \"data entre ... (a página dá só o intervalo)\" na observação (do 1º ao último "
        f"dia do colchete), e {N_D228['data exata de outra fonte']} com a data exata de outra fonte "
        f"({N_D228['fora do intervalo']} fora do intervalo); o ogol só tem a liga desde 2006/07. Os outros intervalos das "
        "páginas (lux05, lux07, lux2012, lux2018, lux2023) são da copa.",
        "- **Rodadas antes de 1996/97:** não há (a matriz não tem rodada), salvo as dos primeiros anos.",
        "- **Autores dos gols:** só onde as rodadas da RSSSF os dão (2004/05 a 2009/10); as fichas do ogol não foram "
        "baixadas. Artilheiros: só desde 1987/88 (luxtops.html).",
        "- **1944/45:** as séries regionais não têm os jogos nas fontes (só a colocação de quem se classificou).",
        "- **Cartões, estádio, público e árbitro:** não há fonte em lote.",
    ]
    RELATORIO.parent.mkdir(parents=True, exist_ok=True)
    RELATORIO.write_text("\n".join(out) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
