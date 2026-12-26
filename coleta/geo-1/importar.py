"""Monta o pacote do campeonato georgiano (geo-1), 1990 a 2026, e o relatório docs/coleta/geo-1.md.

Escopo (Guilherme, 23/12/2026, opção A e identidade 1): ver coleta/geo-1/edicoes.py. Pelo calendário do ogol (data, hora e
rodada) desde que ele tem os jogos (2005/06; o ogol não tem 2016), conferido com a matriz de resultados da Wikipédia (en);
antes (e em 2016), a matriz, com a rodada, a data, os autores dos gols e o 3º placar das rodadas da RSSSF (casar_rsssf) e,
de 1990 a 1994/95, as matrizes da RSSSF ("Crosstable", casar_cruzada). As trocas pela matriz só ficam quando melhoram a
conferência da temporada inteira (trava do isr-1). 1993/94 e 1999/2000: dois grupos e depois o grupo do título e o de
rebaixamento (a base é a matriz); 2000/01 a 2003/04 e 2011/12 a 2013/14: a 1ª fase e os grupos finais; 2016: os grupos
Red e White e os play-offs (as fichas da Wikipédia).
Tabelas publicadas: Wikipédia (ordem oficial, punições, bônus) e RSSSF (a página de cada temporada), casadas pelo nome e
pelos números. Campeões: RSSSF (georchamp.html). Sem a ESPN e sem o football-data (não têm a liga georgiana).
Revisão de 26/12/2026 (parecer do lote 1 da ex-URSS, achados GEO1): o mando de 1990 a 1993/94 pela matriz da RSSSF e pela da
Wikipédia ru (mando_ru, GEO1-003); as datas do transfermarkt e da RSSSF no lugar das do ogol (datas_tm_rs, GEO1-001); a D-74
em 1999/2000 a 2003/04 e 2011/12 (ULTIMA_FASE); a D-02 e a D-247 em 2016 (ordem_playoffs, GEO1-002); os nomes de época pelo
epocas.py comum (GEO1-004); o W.O. pela nota da matriz (fora_de_campo); a D-228 e a D-246 nas datas da RSSSF (intervalos);
o 2 contra 1 pela troca de mando antes da de placar (datas.corrigir_par); a trava da D-18 (ZONA_QUEDA); a D-240 e a D-241
no cadastro (clubes_geo.py).

O importador veio do do kaz-1 (que veio do da arm-1 e do da srb-1; as funções que só eles usavam ficaram, vazias).

Pontos: 3-1-0 desde 1990 (a Wikipédia e a RSSSF).

Uso: python coleta/geo-1/importar.py
"""
from __future__ import annotations

import csv
import html
import json
import re
import sys
import unicodedata
from collections import Counter, defaultdict
from datetime import date, datetime, timedelta
from pathlib import Path
from zoneinfo import ZoneInfo

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum-europa"))
sys.path.insert(0, str(AQUI))
from fuso import hora_local, mudou_dia  # noqa: E402  (PE-T1: hora local)
sys.path.append(str(AQUI.parent / "gre-1"))   # fichas e seções da Wikipédia, no fim da busca
import clubes_geo as clubes  # noqa: E402
import casar_tabela  # noqa: E402
import datas as datas_comum  # noqa: E402
import epocas as epocas_comum  # noqa: E402
import fora_de_campo  # noqa: E402
import intervalos  # noqa: E402
import ordem as ordem_comum  # noqa: E402
import transfermarkt  # noqa: E402
import wiki_ru  # noqa: E402
import notas_wiki  # noqa: E402
import wiki_gre  # noqa: E402
from edicoes import (DADOS, GRUPOS, INTERROMPIDA, OGOL_DESDE, RAIZ, TEMPORADAS, ano_fim, ano_inicio,  # noqa: E402
                     janela, nome_oficial, rsssf_nome, rsssf_url, wiki_titulo)
from pacote import gravar  # noqa: E402
from wiki_tabela import _fecha, _num, limpar  # noqa: E402
from wiki_tabela import resultados as wiki_resultados  # noqa: E402
from wiki_tabela import tabelas as wiki_tabelas  # noqa: E402


PACOTE = DADOS / "pacote"
RELATORIO = RAIZ / "docs" / "coleta" / "geo-1.md"
OSLO = ZoneInfo("Asia/Tbilisi")   # fuso dos jogos (o nome vem do importador do nor-1; sem uso: a hora é a do ogol)
LONDRES = ZoneInfo("Europe/London")
DOIS, TRES = (2, 1, 0), (3, 1, 0)
PENALTIS: set = set()
PROXIMA = "2027"   # a temporada depois da última do escopo (ainda sem jogos: os rebaixados de 2026 pela marca)
FINAL_GRUPOS: set = set()
# os grupos finais começam com a metade dos pontos da 1ª fase (1999/2000 a 2003/04: o bônus em "adjust_points" na
# Wikipédia e entre colchetes na RSSSF)
METADE: set = {"1999/00", "2000/01", "2001/02", "2002/03", "2003/04"}
PLAYOFF_EUROPA: set = set()
DESEMPATE_OGOL: dict[tuple, str] = {}

ORDEM_FASES = {"Liga": 0, "Fase regular": 0, "Primeira fase": 0, "Grupo do título": 4, "Grupo intermediário": 5, "Grupo de rebaixamento": 6,
               "Desempate": 7, "Semifinal do 3º lugar": 8, "Desempate do rebaixamento": 9, "Disputa do 3º lugar": 10,
               "Final": 11, "Desempate da final": 12}   # (2016: na ordem das datas de começo)
# jogo do ogol com data ou placar errados, pelo código: id -> (data, gols, gols, motivo)
_GAGRA = ("o ogol repete na 24ª rodada (16/05/2025) o Gagra 1-1 Dinamo Tbilisi da 15ª; a RSSSF (geor2025.html, 24ª rodada, "
          "13/09/2025: \"Dinamo Tb 0-1 Gagra GU\", com o autor do gol) dá Dinamo Tbilisi 0-1 Gagra, e com ele as tabelas da "
          "Wikipédia e da RSSSF fecham")
CORRIGE_OGOL: dict[str, tuple] = {
    "10745393": ("2025-09-13", 1, 1, _GAGRA),
    "2856320": ("2013-09-13", 2, 0, "o ogol dá 21/09/2013, o dia da 6ª rodada, em que o Zestaponi e o Dila também jogaram; a "
                                    "RSSSF (geor2014.html: \"Round 5 [Sep 13]\", \"Zestaponi 2-0 Dila\") dá a 5ª rodada, "
                                    "13/09"),
    "219211": ("2006-03-29", 1, 2, "o ogol e a matriz da Wikipédia dão Kakheti 0-2 Sioni (21ª rodada); a RSSSF (geor06.html, 21ª "
                                   "rodada: \"Kakheti 1-2 Sioni\", com os autores dos gols) dá 1-2, que fecha com as tabelas da "
                                   "Wikipédia e da RSSSF (o Kakheti com 33 gols e o Sioni com 17 sofridos)"),
    "755319": ("2009-05-23", 0, 1, "o ogol dá Olimpi 0-0 Sioni (33ª rodada); a RSSSF (geor09.html, 33ª rodada: \"Olimpi 0-1 "
                                   "Sioni\") e a matriz da Wikipédia (3º turno) dão 0-1, que fecha com as tabelas"),
    "905572": ("2010-04-17", 0, 0, "o ogol dá Gagra 0-1 Zestaponi (30ª rodada); a RSSSF (geor2010.html, 30ª rodada: \"Gagra 0-0 "
                                   "Zestaponi\") e a matriz da Wikipédia (2ª metade) dão 0-0, que fecha com as tabelas"),
}
# jogo do ogol que valeu derrota para os dois (W.O. duplo, 0-3 para cada um): id -> motivo e fonte
DOIS_OGOL: dict[str, str] = {
    "905550": ("Zestaponi x Olimpi, interrompido em 1-1 e dado como 0-3 para os dois (RSSSF, geor2010.html, 26ª rodada: "
               "\"awarded 0-3 against both; abandoned at 1-1\" e \"2 more losses than wins and overall goal difference of -6 "
               "due to award of one match as 0-3 loss against both clubs\")"),
}
# jogo que o ogol dá como adiado ("ADI"), sem placar, mas que foi jogado no dia: id -> (gols, gols, motivo)
PLACAR_ADI_OGOL: dict[str, tuple[int, int, str]] = {}
# mando e placar do ogol trocados: id -> (mandante, visitante, gols, gols, motivo)
CORRIGE_MANDO: dict[str, tuple] = {
    "10745393": ("Dinamo Tbilisi", "Gagra", 0, 1, _GAGRA),
    # (o ogol põe no campo do outro clube um jogo da 1ª fase, e o par fica com dois jogos no mesmo campo: o separador das fases
    # mandava o 2º para o grupo final)
    "2322023": ("Sioni Bolnisi", "Dinamo Batumi", 2, 2, "a RSSSF (geor2013.html, 1ª rodada, 10/08/2012: \"Sioni 2-2 Dinamo Bt\") "
                                                        "e a matriz da Wikipédia dão o Sioni como mandante; o ogol dá Dinamo "
                                                        "Batumi 2-2 Sioni"),
    "2856332": ("Torpedo Kutaisi", "WIT Georgia", 4, 1, "a RSSSF (geor2014.html, 7ª rodada, 30/09/2013: \"Torpedo 4-1 WIT "
                                                        "Georgia\") e a matriz da Wikipédia dão o Torpedo como mandante; o ogol "
                                                        "dá WIT Georgia 4-1 Torpedo"),
    "2729297": ("Kolkheti-1913 Poti", "Torpedo Kutaisi", 1, 0, "o ogol põe os dois jogos do par no grupo do título no campo do "
                                                               "Torpedo; a matriz da Wikipédia e a da RSSSF (geor2012.html, "
                                                               "\"Championship Playoff\", \"Cross-Table\") dão Kolkheti 1-0 "
                                                               "Torpedo, e com ele a tabela da RSSSF fecha"),
}
# jogo do ogol cujo mando a matriz da Wikipédia inverte, mas que outra fonte confirma (fica o do ogol): id -> motivo
MANDO_OGOL_CERTO: dict[str, str] = {
    "10745351": "a RSSSF (geor2025.html, 15ª rodada, 16/05/2025: \"Gagra GU 1-1 Dinamo Tb\") dá o mando do ogol",
    "10745439": "a RSSSF (geor2025.html, 33ª rodada, 21/11/2025: \"Dinamo Tb 2-4 Gagra GU\") dá o mando do ogol",
}
# avisos da leitura do ogol (jogos corrigidos ou deixados de fora), para o relatório: temporada -> [texto]
OGOL_AVISOS: dict[str, list[str]] = defaultdict(list)
# jogos que o ogol tem sem placar ("ANU" anulado, "ADI" adiado), fora do calendário: temporada -> [jogo]
SEM_PLACAR_OGOL: dict[str, list[dict]] = defaultdict(list)
# clube trocado pelo ogol numa temporada: (temporada, código do ogol) -> (chave certa, motivo)
_RUSTAVI = ("o ogol dá o FC Rustavi com o código e o nome do Metalurgi Rustavi (9454, \"FC Metalurgi Rustavi\"); a Wikipédia "
            "liga o \"Rustavi\" da temporada ao artigo FC Rustavi, que não tem ligação legal com o Metalurgi (\"Rustavi have no "
            "legal connections with any of the football clubs previously existing in the city\")")
OGOL_CLUBE_ERRADO: dict[tuple, tuple[str, str]] = {(t, "9454"): ("Rustavi", _RUSTAVI) for t in ("2018", "2019", "2026")}
_MERANI = ("o ogol dá o Merani Martvili com o código e o nome do Merani Tbilisi (1909, \"Merani Tbilisi\"); a Wikipédia e a "
           "RSSSF têm o Merani Martvili na temporada, e o Merani Tbilisi foi dissolvido em 2009")
OGOL_CLUBE_ERRADO.update({(t, "1909"): ("Merani Martvili", _MERANI) for t in ("2011/12", "2012/13", "2013/14")})
# clube trocado num jogo do ogol: id -> (lado, chave certa, motivo)
CLUBE_OGOL_JOGO: dict[str, tuple[str, str, str]] = {}
# rodada do ogol trocada: id -> (rodada, motivo)
CORRIGE_RODADA: dict[str, tuple[int, str]] = {}
COMPLETA_FD: set = set()
TRIANGULAR: set = set()
# clube excluído no meio da temporada: os jogos que fez valem para os adversários; ele fica sem números na tabela
EXCLUI_CLUBE: dict[str, tuple] = {}
# jogos que o ogol não traz: temporada -> [(data, mandante, visitante, gols, gols, fase, observação, fonte, pênaltis,
# autores dos gols ([(jogador, minuto, acréscimo, tipo)] de cada lado))]
EXTRAS_OGOL: dict[str, list[tuple]] = {}
# jogos de desempate pelo título nos anos antes do ogol (entram na edição, na fase "Desempate", como no kaz-1):
# temporada -> [(data, mandante, visitante, gols, gols, observação, fonte, autores)]
DESEMPATE_MATRIZ: dict[str, list[tuple]] = {}
# códigos de fase do ogol fora da fase regular e dos grupos: os jogos de desempate e as barragens com a 2ª divisão
FASES_OGOL = {"1R", "2R", "1E", "QF", "SF", "F"}
FASE_PLAYOFF: dict[str, str] = {}
PLAYOFF: set = set()
ARTILHEIROS_NOME: dict[str, str] = {}
# nome da lista de campeões da RSSSF -> chave (quando o cadastro não o reconhece sozinho)
CAMPEAO_RSSSF: dict[str, str] = {}
# clube que desistiu no meio da temporada, com os jogos restantes dados por 3-0 aos adversários ("DA" no ogol, sem placar):
# temporada -> (clube, motivo e fonte)
WO_DA: dict[str, tuple[str, str]] = {
    "2014/15": ("Zestaponi", "o Zestaponi desistiu no fim de abril de 2015 e os jogos restantes foram dados por 0-3 contra ele "
                             "(RSSSF, geor2015.html: \"Zestaponi withdrew and had all remaining matches awarded 0-3 losses "
                             "against them\"; Wikipédia: \"Zestaponi were officially withdrawn from the league on 20 April "
                             "2015\")"),
}
# (temporada, mandante, visitante, data) -> (gols, gols, motivo): placar oficial de jogo decidido fora de campo
DECIDIDOS: dict[tuple, tuple] = {}
# clube que não está na temporada seguinte sem ter caído em campo (D-18; regra HUN1-004): o motivo e a fonte
NAO_REBAIXADOS: dict[tuple, str] = {
    ("1990", "Tskhinvali"): ("o Liakhvi desistiu depois da 24ª rodada, pela guerra da Ossétia do Sul, e os jogos restantes foram "
                             "dados por 0-3 contra ele (Wikipédia: \"Liakhvi Tskhinvali withdrew after Round 24 due to South "
                             "Ossetia War\"; RSSSF, geor90.html: \"* - match no played\")"),
    ("1991/92", "Mziuri Gali"): ("desistiu antes de 1992/93, pela guerra da Abecásia (Wikipédia, 1991/92: \"Apparently withdrew "
                                 "due to War in Abkhazia\"; RSSSF, geor93.html: \"Withdrew: Kolheti Hobi, Amirani Ochamchira, "
                                 "and Mziuri Gali\")"),
    ("1991/92", "Amirani Ochamchire"): ("desistiu antes de 1992/93, pela guerra da Abecásia (Wikipédia, 1991/92: \"Apparently "
                                        "withdrew due to War in Abkhazia\"; RSSSF, geor93.html: \"Withdrew: Kolheti Hobi, "
                                        "Amirani Ochamchira, and Mziuri Gali\")"),
    ("1991/92", "Kolkheti Khobi"): ("desistiu antes de 1992/93 (Wikipédia, 1991/92: \"Apparently withdrew\"; RSSSF, geor93.html: "
                                    "\"Withdrew: Kolheti Hobi, Amirani Ochamchira, and Mziuri Gali\")"),
    ("1992/93", "Tskhumi Sokhumi"): ("desistiu, pela situação da Abecásia (Wikipédia, 1992/93: \"Apparently withdrew due to "
                                     "Abkhazia status\", com a marca \"Withdrew from the league\"; RSSSF, geor94.html: "
                                     "\"(Tskhumi Sukhumi, Mziuri Gali, and Amirani Ochamchira withdrew.)\")"),
    ("2005/06", "Tbilisi"): ("o FC Tbilisi fundiu-se com o Olimpi e foi para Rustavi como Olimpi Rustavi (RSSSF, geor07.html: "
                             "\"FC Tbilisi were renamed Olimpi (officially, they merged with Olimpi Tbilisi ...) and moved to "
                             "Rustavi\"; Wikipédia: \"After the season, FC Tbilisi were merged with FC Rustavi and in the "
                             "following season they were competed as Olimpi Rustavi\"), que a Wikipédia liga ao Metalurgi Rustavi"),
    ("2005/06", "Kolkheti-1913 Poti"): ("desistiu antes de 2006/07, sem o apoio do governo regional, que as novas regras da liga "
                                        "proibiam (RSSSF, geor07.html: \"Kolkheti 1913 Poti and FC Tskhinvali withdrew after "
                                        "they did not longer obtain support from their regional government\"; Wikipédia: "
                                        "\"Kolkheti-1913 Poti were originally staying up, but were relegated due to financial "
                                        "irregularities\")"),
    ("2005/06", "Tskhinvali"): ("desistiu antes de 2006/07, sem o apoio do governo regional (RSSSF, geor07.html: \"Kolkheti 1913 "
                                "Poti and FC Tskhinvali withdrew after they did not longer obtain support from their regional "
                                "government\"; Wikipédia: \"Tskhinvali were relegated due to financial reasons despite winning the "
                                "relegation playoffs\")"),
    ("2006/07", "Torpedo Kutaisi"): ("rebaixado à 2ª divisão por não juntar o capital de participação (RSSSF, geor08.html: "
                                     "\"Torpedo Kutaisi and Chikhura Sachkhere demoted to second level for failure to raise "
                                     "participation capital\")"),
    ("2006/07", "Chikhura Sachkhere"): ("rebaixado à 2ª divisão por não juntar o capital de participação (RSSSF, geor08.html: "
                                        "\"Torpedo Kutaisi and Chikhura Sachkhere demoted to second level for failure to raise "
                                        "participation capital\")"),
    ("2008/09", "Meskheti Akhaltsikhe"): ("desistiu depois da temporada, por razões financeiras (Wikipédia: \"Meskheti withdrew "
                                          "from the league after the season concluded due to financial reasons\"; RSSSF, "
                                          "geor09.html: \"apparently Meskheti Akhaltsikhe were disqualified or withdrew\")"),
    ("2014/15", "Zestaponi"): ("desistiu no meio da temporada, com os jogos restantes dados por 0-3 contra ele (RSSSF, "
                               "geor2015.html: \"Zestaponi withdrew and had all remaining matches awarded 0-3 losses against "
                               "them\"; Wikipédia: \"Zestaponi were officially withdrawn from the league on 20 April 2015\")"),
    ("1995/96", "Shevardeni-1906 Tbilisi"): ("fundiu-se com o Universiteti Tbilisi e jogou a temporada seguinte como TSU Tbilisi "
                                             "(Wikipédia, 1995/96: \"Shevardeni were merged with Universiteti Tbilisi and from "
                                             "the following season played as TSU Tbilisi\"), que a Wikipédia não liga ao mesmo "
                                             "artigo; o TSU Tbilisi é outro clube (D-240, Guilherme, 26/12/2026)"),
    # (o Merani-Olimpi de 2002/03, que virou o FC Tbilisi, já não sai: é o mesmo clube, D-241)
}
REBAIXADOS_SEM_SEGUINTE: dict[str, tuple[set, str]] = {}
# zona de queda sem a marca de rebaixado na tabela da Wikipédia (a trava da D-18 em main): temporada -> (clubes, prova)
ZONA_QUEDA: dict[str, tuple[set, str]] = {
    "2011/12": ({"WIT Georgia", "Tskhinvali", "Gagra", "Sioni Bolnisi"},
                "os 4 últimos da 1ª fase jogaram o grupo de acesso e rebaixamento com a Pirveli Liga (fora do escopo); a RSSSF "
                "(geor2012.html, \"Promotion/Relegation Playoff\") dá \"6.Spartaki (Tskhinvali) ... Relegated\" e \"7.FC Gagra ... "
                "Relegated\""),
}
# temporadas em que "rebaixado" é a marca da Wikipédia
REBAIXADOS_PELA_MARCA: set = set()
PUBLICADOS_CONFIRMADOS: dict[str, tuple[set, str]] = {}
PONTOS_OFICIAIS: dict[tuple, tuple[int, str]] = {
    ("2011/12", "Kolkheti-1913 Poti"): (32, "pontos da RSSSF (geor2012.html, grupo do título: \"Kolkheti (Poti) 28 8 8 12 25-39 "
                                            "32\", como os jogos); a tabela da Wikipédia dá 7 vitórias e 29 pontos"),
}
JOGOS_SEM_PONTOS: dict[str, list[tuple[str, str, str]]] = {}
PENALTI_VENCEDOR: dict[tuple, tuple[str, str]] = {}
PUNICAO_DEVOLVIDA: dict[tuple, str] = {}
DIVERGENCIAS: dict[str, str] = {}
ARTILHEIRO_CERTO: dict[str, list[tuple[str, str, int]]] = {}
ARTILHEIRO_DIVERGE: dict[str, str] = {}
POSICAO_OFICIAL: dict[str, dict[str, tuple[int, str]]] = {}
EXPLICACOES: dict[str, list[str]] = {
    "2025": ["Dinamo Tbilisi x Gagra: a matriz da Wikipédia põe no campo do outro clube o 1-1 da 15ª rodada (Gagra mandante) e "
             "o 2-4 da 33ª (Dinamo mandante); fica o mando do ogol, que é o da RSSSF (geor2025.html, com as datas e os autores "
             "dos gols), e as tabelas fecham"],
    "1991/92": ["4 resultados anulados e dados como W.O. (RSSSF, geor92.html, \"Annuled results\": \"FC Kutaisi - Iberia Dinamo "
                "Tbilisi 1-2\", \"Margveti Zestafoni - Tskhumi Sukhumi 1-0\", \"Samtredia Tskhaltubo - Kolheti Hobi 2-0\" (o "
                "Samgurali) e \"Sulori Vani - Shevardeni 1906 Tbilisi 1-0\"; na matriz da RSSSF, \"+:-\"/\"-:+\"; na da "
                "Wikipédia, \"Match awarded\"): ficam com o placar dado fora de campo, como nas tabelas oficiais, e o de campo "
                "nesta nota"],
    "1992/93": ["o Kolkheti Khobi, o Amirani Ochamchire e o Mziuri Gali desistiram antes do começo, pela guerra da Abecásia, e "
                "não estão nas tabelas (RSSSF, geor93.html: \"Withdrew: Kolheti Hobi, Amirani Ochamchira, and Mziuri Gali\"); "
                "a liga teve 17 clubes"],
    "1993/94": ["o Tskhumi Sokhumi, o Mziuri Gali e o Amirani Ochamchire, da Abecásia, desistiram e não estão nas tabelas do "
                "grupo Oeste (RSSSF, geor94.html: \"(Tskhumi Sukhumi, Mziuri Gali, and Amirani Ochamchira withdrew.)\"); o "
                "grupo teve 8 clubes"],
    "2004/05": ["o FK Kobuleti e o FC Rustavi foram excluídos pouco antes do começo e não estão nas tabelas (RSSSF, geor05.html: "
                "\"FK Kobuleti and FC Rustavi excluded shortly before start of season\")"],
    "2006/07": ["o Kolkheti 1913 Poti e o FC Tskhinvali desistiram antes do começo (RSSSF, geor07.html: \"withdrew after they did "
                "not longer obtain support from their regional government\"); a liga teve 14 clubes",
                "Dila Gori (13º) tem a marca de rebaixado na Wikipédia, mas jogou 2007/08 no lugar do Torpedo Kutaisi e do Chikhura, "
                "rebaixados por não juntar o capital de participação (RSSSF, geor08.html: \"their places were taken by Dila Gori "
                "(relegated 2006/07) and Spartaki Tskhinvali\"): pela regra, não caiu"],
    "2008/09": ["o Ameri Tbilisi desistiu antes do começo, por razões financeiras, e fica fora (a linha zerada da tabela da "
                "Wikipédia: \"Ameri Tbilisi voluntarily withdrew their participation before the start of the season due to "
                "financial reasons\"; RSSSF, geor09.html: \"Ameri Tbilisi withdrew for financial reasons\")",
                "Dinamo Zugdidi (o Mglebi Zugdidi, 7º) tem a marca de rebaixado na Wikipédia (\"Mglebi withdrew from the league. "
                "The club was merged with FC Baia Zugdidi\"), mas o Baia Zugdidi, que a Wikipédia liga ao mesmo artigo (FC "
                "Zugdidi, o Dinamo Zugdidi), jogou 2009/10 (RSSSF, geor09.html: \"Mglebi (Zugdidi) and Meskheti (Akhaltsikhe) "
                "withdrew or were excluded for 2009/10 and were replaced by Samtredia and Baia (Zugdidi)\"): pela regra, não caiu"],
}
# temporada interrompida (INTERROMPIDA, em edicoes.py): o que houve, para o formato da edição
INTERROMPIDA_TEXTO: dict[str, str] = {}
# temporada interrompida que teve rebaixamento
COM_REBAIXAMENTO: set = set()
# temporada interrompida com o campeão declarado (o 1º da tabela): temporada -> o que diz a fonte
CAMPEAO_DECLARADO: dict[str, str] = {}
# temporada sem campeão: temporada -> o que diz a fonte
SEM_CAMPEAO: dict[str, str] = {}
# título dividido (D-07): temporada -> (co-campeão, o que diz a fonte)
CO_CAMPEAO: dict[str, tuple[str, str]] = {}
# derrota para os dois: temporada -> [(mandante, visitante, fase, motivo)]
DERROTA_DOIS: dict[str, list[tuple]] = {}
# jogo da matriz (antes do ogol) que valeu derrota para os dois: (temporada, mandante, visitante) -> motivo e fonte
MATRIZ_DOIS: dict[tuple, str] = {}
# jogo do ogol que não houve: id -> motivo e fonte
IGNORA_OGOL: dict[str, str] = {}
# temporadas em que os "ANU" do ogol são jogos anulados que ficam fora: temporada -> motivo
ANU_FORA: dict[str, str] = {}
# jogo anulado, que as tabelas não contam: (temporada, mandante, visitante, data) -> motivo e fonte
JOGO_ANULADO: dict[tuple, str] = {}
# resultado de mesa em que as tabelas contam os gols de campo: (temporada, mandante, visitante, data) -> (vencedor, gols
# de campo, gols de campo, motivo)
MESA: dict[tuple, tuple] = {}
EXCLUIDO: dict[str, tuple[str, str]] = {}
# o formato da edição, quando o texto montado pelo importador não basta
_GRUPOS_FINAIS = ("1ª fase de 12 clubes em turno e returno (22 rodadas); depois, o grupo do título e o de rebaixamento (6 "
                  "clubes cada) em turno e returno, cada clube com a metade dos pontos da 1ª fase, arredondada para cima")
_QUATRO = "pontos corridos em quatro turnos (36 rodadas), 10 clubes"
FORMATO_TEXTO: dict[str, str] = {
    "1990": ("pontos corridos (turno e returno), 18 clubes; o Liakhvi Tskhinvali desistiu depois da 24ª rodada, pela guerra "
             "da Ossétia do Sul, e os jogos restantes foram dados por 0-3 contra ele; sem datas (a matriz)"),
    "1991": "turno único, 20 clubes (19 rodadas), na primavera de transição (março a junho de 1991); sem datas (a matriz)",
    "1991/92": "pontos corridos (turno e returno), 20 clubes; sem datas (a matriz)",
    "1992/93": ("pontos corridos (turno e returno), 17 clubes (o Kolkheti Khobi, o Amirani e o Mziuri desistiram antes do "
                "começo, pela guerra da Abecásia); sem datas (a matriz)"),
    "1993/94": ("dois grupos regionais na 1ª fase, Leste (11 clubes) e Oeste (8: o Tskhumi, o Mziuri e o Amirani desistiram), "
                "em turno e returno; depois, o grupo do título (os 5 primeiros de cada grupo) e o de rebaixamento (os outros 9), "
                "em turno e returno, começando do zero; sem datas (a matriz)"),
    "1999/00": ("dois grupos de 8 clubes na 1ª fase (A e B), em turno e returno; depois, o grupo do título (os 4 primeiros de "
                "cada grupo) e o de rebaixamento (os outros 8), em turno e returno, cada clube com a metade dos pontos da 1ª "
                "fase, arredondada para cima"),
    "1994/95": "pontos corridos (turno e returno), 16 clubes; sem datas (a matriz)",
    "1995/96": "pontos corridos (turno e returno), 16 clubes; as datas das rodadas da RSSSF",
    "1996/97": "pontos corridos (turno e returno), 16 clubes; datas só em parte dos jogos (as rodadas da RSSSF)",
    "1997/98": "pontos corridos (turno e returno), 16 clubes; sem datas (a RSSSF tem as rodadas, sem os dias)",
    "1998/99": "pontos corridos (turno e returno), 16 clubes; datas só em parte dos jogos (as rodadas da RSSSF)",
    "2005/06": "pontos corridos (turno e returno), 16 clubes",
    "2006/07": "pontos corridos (turno e returno), 14 clubes",
    "2007/08": "pontos corridos (turno e returno), 14 clubes",
    "2014/15": ("pontos corridos (turno e returno), 16 clubes; o Zestaponi desistiu no fim de abril de 2015 e os jogos "
                "restantes foram dados por 0-3 contra ele"),
    "2015/16": "pontos corridos (turno e returno), 16 clubes",
    "2000/01": _GRUPOS_FINAIS, "2001/02": _GRUPOS_FINAIS, "2002/03": _GRUPOS_FINAIS,
    "2003/04": _GRUPOS_FINAIS + ("; WIT Georgia e Sioni Bolnisi empataram em pontos no 1º lugar e decidiram o título num jogo "
                                 "de desempate em Tbilisi (WIT Georgia 2-0, 30/05/2004)"),
    "2004/05": _QUATRO,
    "2008/09": ("pontos corridos em três turnos (33 rodadas), 11 clubes; começou em setembro, atrasada pela guerra de agosto de "
                "2008"),
    "2009/10": _QUATRO, "2010/11": _QUATRO,
    "2011/12": ("1ª fase de 12 clubes em turno e returno (22 rodadas); depois, o grupo do título com os 8 primeiros, em turno e "
                "returno, levando os jogos da 1ª fase entre eles; os 4 últimos foram para o grupo de acesso e rebaixamento com "
                "4 clubes da Pirveli Liga, fora do escopo"),
    "2012/13": ("1ª fase de 12 clubes em turno e returno (22 rodadas); depois, o grupo do título e o de rebaixamento (6 clubes "
                "cada) em turno e returno, com os pontos da 1ª fase"),
    "2013/14": ("1ª fase de 12 clubes em turno e returno (22 rodadas); depois, o grupo do título e o de rebaixamento (6 clubes "
                "cada) em turno e returno, com os pontos da 1ª fase"),
    "2016": ("temporada curta de transição (agosto a dezembro): dois grupos de 7 clubes (Red e White) em turno e returno; depois, "
             "a final do título entre os vencedores dos grupos, em dois jogos; o playoff de 3º lugar entre os 2º e os 3º dos "
             "grupos (semifinais em dois jogos e final em jogo único); e as barragens de rebaixamento entre o 5º de um grupo e o "
             "6º do outro, em dois jogos (o agregado e, no empate, os gols fora)"),
    "2017": _QUATRO, "2018": _QUATRO, "2019": _QUATRO,
    "2020": ("pontos corridos em dois turnos (18 rodadas), 10 clubes: a temporada parou pela covid em março, depois de 2 "
             "rodadas, e voltou em 25/06 com 18 rodadas no lugar das 36 previstas (RSSSF, geor2020.html: \"only 18 rounds are "
             "played instead of 36\")"),
    "2021": _QUATRO, "2022": _QUATRO, "2023": _QUATRO, "2024": _QUATRO, "2025": _QUATRO, "2026": _QUATRO,
}

# nome da época (D-03): vai no nomes_fonte como "epoca:" e o painel o mostra nas telas de edição. O nome com que o clube
# aparece nas tabelas da Wikipédia das temporadas, quando é outro que o de hoje (montado em epocas(), pelas tabelas)
EPOCAS: dict[str, list[tuple[str, str, str]]] = {}


COMPETICAO = {
    "slug": "geo-1", "nome": "Campeonato Georgiano", "nome_curto": "Georgiano", "tipo": "liga", "nivel": 1,
    "pais": "GEO", "pais_nome": "Geórgia", "regiao": None, "confederacao": "UEFA",
    "rotulo_painel": "Georgiano", "menu_painel": "Geórgia · 1ª divisão",
    "do_painel": "do Campeonato Georgiano", "o_painel": "o Campeonato Georgiano",
    "observacao": "A liga da Geórgia, desde 1990 (Umaglesi Liga até 2016, Erovnuli Liga desde 2017): ano civil em 1990 e "
                  "na primavera de transição de 1991, outono-primavera de 1991/92 a 2015/16, a temporada curta de "
                  "transição de 2016 (agosto a dezembro) e ano civil desde 2017.",
}


def faixa(rotulos) -> str:
    a = sorted(rotulos, key=TEMPORADAS_ORDEM.get)
    return f"{a[0]}-{a[-1]}" if a[0] != a[-1] else a[0]


TEMPORADAS_ORDEM = {t: i for i, t in enumerate(TEMPORADAS + [PROXIMA])}
LIGA = list(TEMPORADAS)


SEM_PONTO_0A0: set = set()


def pontos(t: str) -> tuple:
    if t in SEM_PONTO_0A0:
        return (2, 1, 0, 30)
    return TRES   # 3 pontos por vitória desde 1990 (a RSSSF: 1990 Iberia 24-6-4 = 78 pontos)


def minuto(s: str | None) -> tuple[int | None, int | None]:
    m = re.match(r"^(\d+)'?(?:\+(\d+)'?)?", s or "")
    return (int(m.group(1)), int(m.group(2)) if m.group(2) else None) if m else (None, None)


def _normal(s: str) -> str:
    s = s.replace("ø", "o").replace("Ø", "O").replace("æ", "ae").replace("å", "a").replace("Å", "A")
    return re.sub(r"\s+", " ", re.sub(r"[^a-z0-9]", " ", unicodedata.normalize("NFKD", s).encode("ascii", "ignore")
                                       .decode().lower())).strip()


# ------------------------------------------------------------------ fontes
def texto_wiki(t: str) -> str:
    return "\n".join(x.read_text(encoding="utf-8") for x in sorted((DADOS / "wikipedia").glob(f"{wiki_titulo(t)}*.wiki")))


def url_wiki(t: str) -> str:
    return f"https://en.wikipedia.org/wiki/{wiki_titulo(t).replace(' ', '_')}"


def ler_wiki(t: str) -> dict:
    """Tabelas (clube pelo link) e matrizes (blocos) e o texto; {{nowrap|...}} desembrulhado (2016/17)."""
    txt = re.sub(r"\{\{\s*nowrap\s*\|(.*?)\}\}", r"\1", texto_wiki(t), flags=re.I)
    cod, vis = {}, {}
    for c, alvo, nome in re.findall(r"\|\s*name_([^=|\s]+)\s*=\s*\[\[([^\]|]+)(?:\|([^\]]*))?\]\]", txt):
        cod.setdefault(c, alvo.strip())
        vis.setdefault((nome or alvo).strip(), alvo.strip())

    def ident(alvo: str | None, nome: str) -> str:
        c = clubes.link(alvo, nome, t) if alvo else None
        c = LINK_TEMPORADA.get((t, c), c)
        c = c or clubes.link(vis.get((nome or "").strip()), nome, t)
        if c is None:   # clube da 2ª divisão sem link, nas tabelas dela no mesmo artigo: só para se cair na 1ª (sem_cadastro)
            return f"?{nome} ({alvo})"
        return c

    caminho = wiki_gre.secao_em(txt)
    tbs = []
    for tb in wiki_tabelas(txt):
        for x in tb["times"]:
            m = re.match(r"\s*\[\[([^\]|]+)", x["nome_wiki"])
            x["clube"] = ident(m.group(1) if m else cod.get(x["codigo"]), x["nome"])
            if x["vitorias"] is None and (x["empates"] is not None or x["derrotas"] is not None):
                # campo em branco é zero ("win_ACA= |draw_ACA= |loss_ACA=9": o Clinceni no play-out de 2021/22)
                x["vitorias"], x["empates"], x["derrotas"] = x["vitorias"] or 0, x["empates"] or 0, x["derrotas"] or 0
            # (o clube com os resultados anulados fica fora da tabela, mesmo com a linha zerada: 2013/14)
            # (e a linha sem os gols: o clube retirado com os resultados anulados, como o de 1992 no grupo A)
            # (e a linha zerada: o clube que desistiu antes de começar, como o Kəpəz em 2006/07 e o Araz em 2014/15)
            x["ativo"] = (x["vitorias"] is not None and x["gols_pro"] is not None
                          and (x["vitorias"], x["empates"], x["derrotas"]) != (0, 0, 0)
                          and x["clube"] != ANULADOS_OGOL.get(t, ("",))[0])
            pw, pl_ = _num(tb["params"].get(f"PKwin_{x['codigo']}")), _num(tb["params"].get(f"PKloss_{x['codigo']}"))
            x["bonus"] = pw or 0   # o ponto a mais do vencedor nos pênaltis
            x["pk"] = (pw, pl_) if pw is not None or pl_ is not None else None
            if x["pk"]:
                x["empates"] = (x["empates"] or 0) + (pw or 0) + (pl_ or 0)
        tb["ativos"] = [x for x in tb["times"] if x["ativo"]]
        tb["caminho"] = caminho(tb["inicio"])
        k_split = next((int(k[5:]) for k, v in tb["params"].items() if re.match(r"^split\d+$", k) and v.strip() == "y"), None)
        if k_split and len(tb["ativos"]) > k_split:
            # 2010 e 2011: a tabela da 2ª fase com os 12 clubes e a linha que separa os grupos ("split6=y"): o grupo do
            # título (os 6 de cima) e o de rebaixamento (os 6 de baixo), cada um com os números somados das duas fases
            for parte, nome_g in ((tb["ativos"][:k_split], "Championship round"), (tb["ativos"][k_split:], "Relegation round")):
                tbs.append(dict(tb, times=parte, ativos=parte, caminho=(tb["caminho"] or []) + [nome_g]))
            continue
        tbs.append(tb)
    tbl_cod = {x["codigo"]: x["clube"] for tb in tbs for x in tb["times"]}
    blocos = []
    tm = re.sub(r"(?i)#invoke:\s*sports table", "#invoke:sports results", txt)
    # matriz com dois jogos por par no mesmo quadro ("match1_MAR_OLI", "match2_MAR_OLI", 2025/26): um quadro para cada
    variantes = []
    for mm in re.finditer(r"\{\{\s*#invoke:\s*sports results\s*\|", tm, flags=re.I):
        bl = tm[mm.start():_fecha(tm, mm.start())]
        ks = sorted(set(re.findall(r"\|\s*match(\d)_", bl)))
        for k in ks:
            v_ = re.sub(r"\|\s*match(?!" + k + r"_)\d_[^\n]*", "", bl)
            variantes.append((mm, re.sub(r"\|\s*match" + k + "_", "|match_", v_)))
        if not ks:
            variantes.append((mm, bl))
    for mm, bloco in variantes:
        pens = {(a, b): (int(p), int(q)) for a, b, p, q in
                re.findall(r"\|\s*match_([^_|=\s]+)_([^_|=\s]+)\s*=[^\n]*?<sup>\s*\(?\s*(\d+)\s*[–-]\s*(\d+)", bloco)}
        limpo = re.sub(r"<sup>.*?</sup>", "", bloco, flags=re.S)
        # W.O. de 2019/20: "{{small|{{small|+/-}}{{efn|name=karpaty}}}}" -> "+:-"
        limpo = re.sub(r"\{\{\s*small\s*\|\s*\{\{\s*small\s*\|\s*([+-])\s*/\s*([+-])\s*\}\}\s*(?:\{\{\s*efn[^{}]*\}\})?\s*\}\}",
                       r"\1:\2", limpo)
        # nota de rodapé dentro do placar, com modelos aninhados ("3–0{{efn|...{{cite web|...}}...}}", 2016/17): sai
        # inteira (o placar ficava com os números do texto dela) e o texto vira a nota do jogo
        notas_efn = {}
        for me in reversed(list(re.finditer(r"\{\{\s*(?:efn|refn)\s*\|", limpo, flags=re.I))):
            fim = _fecha(limpo, me.start())
            dentro = limpo[me.end():fim - 2]
            antes = limpo[:me.start()]
            mm_ = list(re.finditer(r"\|\s*match\d*_([^_|=\s]+)_([^_|=\s]+)\s*=", antes))   # (também "match2_": 2025/26)
            if mm_ and "\n" not in antes[mm_[-1].end():]:
                txt_n = re.sub(r"<ref.*?(?:</ref>|/>)|\{\{.*?\}\}", "", dentro, flags=re.S)
                txt_n = re.sub(r"^\s*name\s*=\s*[^|]*\|?", "", txt_n).strip()
                if txt_n:
                    notas_efn[(mm_[-1].group(1), mm_[-1].group(2))] = limpar(txt_n)
            limpo = limpo[:me.start()] + limpo[fim:]
        limpo = re.sub(r"\{\{\s*(?:efn|refn|sfn|note|cref|ref label|abbr)[^{}]*\}\}", "", limpo, flags=re.I)
        # W.O. ("+:-" = vitória do mandante, "-:+" = do visitante, sem gols nas tabelas): 3-0 com os gols de campo 0-0
        wo = {(a, b): x for a, b, x in re.findall(r"\|\s*match_([^_|=\s]+)_([^_|=\s]+)\s*=\s*([+-])\s*:\s*[+–-]", limpo)}
        limpo = re.sub(r"(\|\s*match_[^_|=\s]+_[^_|=\s]+\s*=\s*)\+\s*:\s*[–-]", r"\g<1>3–0", limpo)
        limpo = re.sub(r"(\|\s*match_[^_|=\s]+_[^_|=\s]+\s*=\s*)[–-]\s*:\s*\+", r"\g<1>0–3", limpo)
        rr = wiki_resultados(limpo)
        if not rr:
            continue
        g = rr[0]
        alvos = dict(re.findall(r"\|\s*name_([^=|\s]+)\s*=\s*\[\[([^\]|]+)", bloco))
        notas = {(a, b): re.split(r"\|\s*[\w ]+=", v)[0].strip()
                 for a, b, v in re.findall(r"\|\s*match_([^_|=\s]+)_([^_|=\s]+)_note\s*=([^\n]*)", bloco)}
        for k_, v_ in notas_efn.items():
            notas.setdefault(k_, v_)
        jogos = []
        for (a, b), pl in g["jogos"].items():
            # o link da própria matriz primeiro: o mesmo código pode ser outro clube noutra tabela do artigo (1960/61: "LIN"
            # é o SVS Linz numa tabela e o LASK noutra; CL4-023); sem link na matriz, o código da tabela
            ma = (ident(alvos[a], g["nomes"].get(a, a)) if a in alvos else
                  tbl_cod.get(a) or ident(cod.get(a), g["nomes"].get(a, a)))
            mb = (ident(alvos[b], g["nomes"].get(b, b)) if b in alvos else
                  tbl_cod.get(b) or ident(cod.get(b), g["nomes"].get(b, b)))
            # (placar impossível é texto lido como placar: "1962–2004" do nome de um artigo, 1998/99)
            for gm, gv in [x for x in pl if x[0] <= 40 and x[1] <= 40]:
                n = notas.get((a, b), "")
                k = tuple(n.split("_"))
                if len(k) == 2 and k in notas:
                    n = notas[k]
                jogos.append({"m": ma, "v": mb, "nm": g["nomes"].get(a, a), "nv": g["nomes"].get(b, b), "gm": gm, "gv": gv,
                              "pen": pens.get((a, b)), "nota": limpar(n) or None, "wo": (a, b) in wo})
        for trecho, a, b, motivo in TROCA_MATRIZ.get(t, []):   # dois clubes com os jogos trocados na matriz
            if trecho in " / ".join(caminho(mm.start()) or []):
                sw = {a: b, b: a}
                for j in jogos:
                    # (os jogos entre os dois ficam: em 1989/90 eles batem com o ogol)
                    if {j["m"], j["v"]} & {a, b} and {j["m"], j["v"]} != {a, b}:
                        j["m"], j["v"] = sw.get(j["m"], j["m"]), sw.get(j["v"], j["v"])
                        j["troca"] = f"a matriz da Wikipédia troca os jogos do {a} e do {b}: {motivo}"
        for j in jogos:   # placar da matriz que uma 3ª fonte corrige (HUN1-009)
            k = (t, j["m"], j["v"], j["gm"], j["gv"])
            if k in CORRIGE_MATRIZ:
                USADOS_MATRIZ.add(k)
                gm2, gv2, fonte = CORRIGE_MATRIZ[k]
                j["troca"] = "; ".join(x for x in (j.get("troca"), f"placar de {fonte}; a matriz da Wikipédia (en) e a "
                                                   f"RSSSF dão {j['gm']}-{j['gv']}, que não fecha com as tabelas") if x)
                j["gm"], j["gv"] = gm2, gv2
        # célula "–" com a nota de resultado dado fora de campo ("The match was rated with 2–0 points", 1993/94): W.O. sem
        # placar e sem o vencedor; o vencedor sai das tabelas publicadas (resolver_wo)
        vazios = []
        for a, b in re.findall(r"\|\s*match_([^_|=\s]+)_([^_|=\s]+)\s*=\s*[–-]\s*(?=\n|\|)", limpo):
            n = notas.get((a, b), "")
            k = tuple(n.split("_"))
            if len(k) == 2 and k in notas:
                n = notas[k]
            if not n or not FORA_DE_CAMPO.search(n):
                continue
            ma = (ident(alvos[a], g["nomes"].get(a, a)) if a in alvos else
                  tbl_cod.get(a) or ident(cod.get(a), g["nomes"].get(a, a)))
            mb = (ident(alvos[b], g["nomes"].get(b, b)) if b in alvos else
                  tbl_cod.get(b) or ident(cod.get(b), g["nomes"].get(b, b)))
            vazios.append({"m": ma, "v": mb, "nm": g["nomes"].get(a, a), "nv": g["nomes"].get(b, b), "nota": limpar(n)})
        if re.search(r"(?i)promotion", " / ".join(caminho(mm.start()) or [])):
            continue   # (2011/12: o grupo misto de acesso e rebaixamento com a Pirveli Liga, fora do escopo)
        blocos.append({"clubes": {c for j in jogos for c in (j["m"], j["v"])}, "jogos": jogos,
                       "caminho": caminho(mm.start()), "vazios": vazios})
    return {"tbs": tbs, "blocos": blocos, "texto": txt, "ident": ident, "caminho": caminho, "t": t}


def hora_ogol(t: str, lista: list) -> list:
    """A hora do ogol, que vem no horário de Brasília, na hora local (PE-T1, 24/12/2026; fuso.hora_local). A que
    cai depois da meia-noite, no dia seguinte, fica sem hora (como no rus-1): é a que o ogol dá ao jogo sem horário (da
    meia-noite às 4 da manhã na hora local; nenhum jogo começa nessa hora). A data não muda; em parte desses jogos, a
    certa é a do dia seguinte (alb-1 2023/24, pelo transfermarkt), e o relatório avisa."""
    res, n, cedo = [], 0, 0
    for o in lista:
        if isinstance(o, dict) and o.get("hora"):
            # (só os jogos com placar entram na conta do aviso; os sem placar não vão para o pacote)
            jogado = o.get("gols_mandante") is not None and o.get("resultado") not in ("ADI", "ANU", "DA")
            if mudou_dia(o.get("data"), o["hora"], "ogol", "geo-1"):
                n += jogado
                o = dict(o, hora=None)
            else:
                h = hora_local(o.get("data"), o["hora"], "ogol", "geo-1")
                if h and h < "08:00":   # (antes das 8 da manhã: erro do ogol, como nos 5 de 2015/16 do gib-1)
                    cedo += jogado
                    h = None
                o = dict(o, hora=h)
        res.append(o)
    if n:
        OGOL_AVISOS[t].append(f"{n} jogo{'s' if n > 1 else ''} do ogol com a hora (de Brasília) depois da meia-noite na "
                              f"hora local, no dia seguinte (a hora que o ogol dá ao jogo sem horário): fica{'m' if n > 1 else ''} "
                              "sem hora, com a data do ogol, que pode estar um dia antes")
    if cedo:
        OGOL_AVISOS[t].append(f"{cedo} jogo{'s' if cedo > 1 else ''} do ogol com a hora antes das 8 da manhã na hora local "
                              f"(um erro do ogol): fica{'m' if cedo > 1 else ''} sem hora")
    return res


def carregar_ogol(t: str) -> list[dict]:
    res = []
    n_anu_fora = [0]
    for o in hora_ogol(t, json.loads((DADOS / "ogol" / f"geo1_{t.replace('/', '-')}.json").read_text(encoding="utf-8"))):
        # "ANU" no ogol é o jogo decidido fora de campo (W.O., não jogado): fica no calendário, sem placar, e
        # ganha o da matriz da Wikipédia; menos as rodadas que não houve depois da interrupção de 2021/22 (19 a 30)
        if str(o["id"]) in PLACAR_ADI_OGOL:
            gm_, gv_, motivo_ = PLACAR_ADI_OGOL[str(o["id"])]
            OGOL_AVISOS[t].append(f"{o['mandante']} x {o['visitante']} ({o['data']}): fica {gm_}-{gv_} ({motivo_})")
            o = dict(o, gols_mandante=gm_, gols_visitante=gv_, resultado=f"{gm_}-{gv_}")
        # ("DA" no ogol: o W.O. do clube que desistiu no meio da temporada, como o FC Yerevan em 2019/20: como o "ANU")
        anu_jogo = o["resultado"] in ("ANU", "DA") and t not in ANU_FORA
        if o["resultado"] == "ANU" and t in ANU_FORA:   # (2020: a tabela cancelada pela covid e os jogos anulados do Ertis)
            n_anu_fora[0] += 1
            continue
        try:   # (o ogol dá "0000-00-00" aos jogos sem data: 1995/96)
            date.fromisoformat(o["data"] or "")
        except ValueError:
            o = dict(o, data=None, hora=None)
        if (o["resultado"] in ("ADI", "ANU") and not anu_jogo) or str(o["id"]) in IGNORA_OGOL:
            if str(o["id"]) in IGNORA_OGOL:
                OGOL_AVISOS[t].append(f"jogo do ogol fora do pacote: {IGNORA_OGOL[str(o['id'])]}")
            elif o["resultado"] in ("ADI", "ANU"):
                SEM_PLACAR_OGOL[t].append({"m": clubes.ogol(o["mandante_id"], t), "v": clubes.ogol(o["visitante_id"], t),
                                           "data": o["data"], "rodada": o.get("rodada"), "id": o["id"],
                                           "resultado": o["resultado"]})
            continue
        m = (OGOL_CLUBE_ERRADO.get((t, o["mandante_id"]), ("",))[0] or clubes.ogol(o["mandante_id"], t)
             or clubes.esd(o["mandante"], t))
        v = (OGOL_CLUBE_ERRADO.get((t, o["visitante_id"]), ("",))[0] or clubes.ogol(o["visitante_id"], t)
             or clubes.esd(o["visitante"], t))
        if str(o["id"]) in CLUBE_OGOL_JOGO:
            lado, certo, motivo = CLUBE_OGOL_JOGO[str(o["id"])]
            OGOL_AVISOS[t].append(f"{m} x {v} ({o['data']}): fica {certo} no lugar do {v if lado == 'v' else m} ({motivo})")
            m, v = (m, certo) if lado == "v" else (certo, v)
        if m is None or v is None:
            raise SystemExit(f"{t}: clube do ogol sem cadastro: {o['mandante']} ({o['mandante_id']}) x "
                             f"{o['visitante']} ({o['visitante_id']})")
        corr = CORRIGE_OGOL.get(str(o["id"]))
        if corr:
            o_q = "data" if (corr[1], corr[2]) == (o["gols_mandante"], o["gols_visitante"]) else "placar"
            OGOL_AVISOS[t].append(f"{m} x {v}: {o_q} corrigid{'a' if o_q == 'data' else 'o'} para "
                                  f"{corr[0] if o_q == 'data' else f'{corr[1]}-{corr[2]}'} ({corr[3]})")
            o = dict(o, data=corr[0], gols_mandante=corr[1], gols_visitante=corr[2])
        mando = CORRIGE_MANDO.get(str(o["id"]))
        if mando:
            OGOL_AVISOS[t].append(f"{m} {o['gols_mandante']}-{o['gols_visitante']} {v} ({o['data']}): fica {mando[0]} "
                                  f"{mando[2]}-{mando[3]} {mando[1]} ({mando[4]})")
            m, v = mando[0], mando[1]
            o = dict(o, mandante=o["visitante"], visitante=o["mandante"], gols_mandante=mando[2], gols_visitante=mando[3])
        r = re.match(r"^R(\d+)$", o["fase"] or "")
        rod = CORRIGE_RODADA.get(str(o["id"]))
        if rod:
            OGOL_AVISOS[t].append(f"{m} x {v} ({o['data']}): rodada {rod[0]}, não {o['fase']} ({rod[1]})")
        if corr:   # (o placar só muda quando o motivo diz)
            ob = f"{o_q} corrigid{'a' if o_q == 'data' else 'o'}: {corr[3]}"
        res.append({"data": o["data"], "hora": o.get("hora") or None, "m": m, "v": v, "nm": o["mandante"], "nv": o["visitante"],
                    "gm": o["gols_mandante"], "gv": o["gols_visitante"],
                    "rodada": rod[0] if rod else int(r.group(1)) if r else None,
                    "fonte": "ogol", "fonte_id": f"ogol:{o['id']}", "ogol": o, "fase": "Liga", "grupo": None,
                    "especial": None, "obs": "; ".join(x for x in ((ob if corr else ""), (f"rodada corrigida: {rod[1]}" if rod else ""),
                                                                   (f"mando e placar corrigidos: {mando[4]}" if mando else ""))
                                                       if x) or None, "pen": None, "mando_certo": str(o["id"]) in MANDO_OGOL_CERTO,
                    "regular": bool(r) or not (o["fase"] or ""),
                    "fase_fixa": (DESEMPATE_OGOL.get((t, o["fase"])) or
                                  ((FASE_PLAYOFF.get(o["fase"], "Desempate") if t in PLAYOFF else "Desempate")
                                   if (o["fase"] or "") in FASES_OGOL else None))})
        if str(o["id"]) in DOIS_OGOL:   # W.O. duplo: derrota para os dois, 0-3 para cada um
            j_ = res[-1]
            OGOL_AVISOS[t].append(f"{m} {j_['gm']}-{j_['gv']} {v} ({o['data']}): derrota para os dois ({DOIS_OGOL[str(o['id'])]})")
            j_["obs"] = "; ".join(x for x in (j_["obs"], f"derrota para os dois (em campo {j_['gm']}-{j_['gv']}): 0-3 para cada "
                                              f"um, com os 3 gols sofridos nas tabelas ({DOIS_OGOL[str(o['id'])]})") if x)
            j_.update(gm=None, gv=None, dois=True, especial="awd")
    if n_anu_fora[0]:
        OGOL_AVISOS[t].append(f"{n_anu_fora[0]} jogos \"ANU\" do ogol fora do pacote: {ANU_FORA[t]}")
    # data do ogol fora da temporada (1946/47: 1944-04-26; 1999/00: 2009-10-26): o mesmo dia e mês no ano da temporada,
    # quando cai perto dos outros jogos da mesma rodada (até 7 dias)
    def na_temporada(d: str) -> bool:
        return janela(t)[0] <= d <= janela(t)[1]   # (2012/13: de março de 2012 a maio de 2013)
    for j in res:
        if not j["data"] or na_temporada(j["data"]):
            continue
        rod = sorted(k["data"] for k in res if k["rodada"] == j["rodada"] and k is not j and k["data"]
                     and na_temporada(k["data"]))
        for a in (ano_inicio(t), ano_inicio(t) + 1):
            d = f"{a}{j['data'][4:]}"
            if na_temporada(d) and rod and min(abs((date.fromisoformat(d) - date.fromisoformat(r)).days) for r in rod) <= 7:
                quais = f"da rodada {j['rodada']}" if j["rodada"] else "da mesma fase (o ogol não dá a rodada)"
                j["obs"] = "; ".join(x for x in (j["obs"], f"data do ogol com o ano errado ({j['data']}): o mesmo dia e mês "
                                                 f"no ano da temporada, perto dos outros jogos {quais}") if x)
                j["data_ano"], j["data"] = j["data"], d
                break
    # datas do ogol x RSSSF (mesmo par e mesmo placar): com o mesmo dia e mês e outro ano, o ano do ogol está errado
    # (1926/27, 1943/44); as outras diferenças (muitas são a data da rodada na RSSSF) ficam, contadas no relatório
    rs = datas_rsssf(t)
    for j in res:
        if not j["data"] or j["gm"] is None or str(j["ogol"]["id"]) in CORRIGE_OGOL:
            continue
        cand = [x for x in rs if j["m"] in x[0] and j["v"] in x[1] and (x[2], x[3]) == (j["gm"], j["gv"])]
        if len(cand) != 1:
            continue
        # data do ogol fora da temporada, com o mesmo dia e mês da RSSSF: o ano do ogol está errado
        fora = not na_temporada(j["data"])
        if fora and cand[0][4][5:] == j["data"][5:]:
            j["obs"] = (j["obs"] + "; " if j["obs"] else "") + f"data da RSSSF; o ogol dá {j['data']} (ano errado)"
            j["data_ogol"], j["data"] = j["data"], cand[0][4]
            continue
        # senão, o ano da data da RSSSF é o mais perto da data do ogol (2019/20 foi até julho de 2020)
        validas = []
        for a in (ano_inicio(t), ano_inicio(t) + 1):
            try:
                validas.append((abs((date.fromisoformat(f"{a}{cand[0][4][4:]}") - date.fromisoformat(j["data"])).days),
                                f"{a}{cand[0][4][4:]}"))
            except ValueError:   # 29/02 fora de ano bissexto
                pass
        d_rs = min(validas)[1] if validas else j["data"]
        if d_rs != j["data"]:
            j["data_rs"] = d_rs
    return res


def football_data() -> dict[str, list[dict]]:
    """(Sem uso no geo-1: o football-data não tem a liga georgiana.)"""
    res = defaultdict(list)
    arq = DADOS / "football-data" / "SRB.csv"
    if not arq.exists():
        return res
    with open(arq, encoding="utf-8-sig") as f:
        for x in csv.DictReader(f):
            if not x.get("HG"):
                continue
            t = f"{x['Season'][:4]}/{x['Season'][-2:]}"
            d, mth, y = x["Date"].split("/")
            data = f"{y if len(y) == 4 else '20' + y}-{mth}-{d}"
            res[t].append({"data": data, "hora": x.get("Time") or None, "m": clubes.esd(x["Home"], t),
                           "v": clubes.esd(x["Away"], t), "nm": x["Home"], "nv": x["Away"],
                           "gm": int(x["HG"]), "gv": int(x["AG"])})
    return res


def carregar_espn() -> dict[str, list[dict]]:
    res = {}
    for arq in sorted((DADOS / "espn").glob("geo1_*.json")):
        jogos = []
        for j in json.loads(arq.read_text(encoding="utf-8")):
            if j["situacao"] not in ("STATUS_FULL_TIME", "STATUS_FINAL"):
                continue
            utc = datetime.fromisoformat(j["data_hora"].replace("Z", "+00:00"))
            jogos.append(dict(j, data=utc.astimezone(OSLO).date().isoformat(), utc=utc, gm=int(j["gols_mandante"]),
                              gv=int(j["gols_visitante"])))
        if jogos:
            res[arq.stem[5:].replace("-", "/")] = jogos
    return res


def votar_espn(ogol: dict[str, list[dict]], espn: dict[str, list[dict]]) -> dict[str, str]:
    """Código do clube na ESPN -> chave, pelos jogos de mesma data (±1 dia) e mesmo placar no ogol."""
    votos: dict[str, Counter] = defaultdict(Counter)
    for t, jogos in espn.items():
        por_dia = defaultdict(list)
        for b in ogol.get(t, []):
            if b["data"] and b["gm"] is not None:
                por_dia[(b["data"], b["gm"], b["gv"])].append(b)
        for j in jogos:
            d = date.fromisoformat(j["data"])
            cand = [b for k in (-1, 0, 1) for b in por_dia.get(((d + timedelta(days=k)).isoformat(), j["gm"], j["gv"]), [])]
            if len(cand) == 1:
                votos[j["mandante_id"]][cand[0]["m"]] += 1
                votos[j["visitante_id"]][cand[0]["v"]] += 1
    return {k: c.most_common(1)[0][0] for k, c in votos.items()}


def _texto_html(raw: str) -> str:
    return html.unescape(re.sub(r"<[^>]+>", "", raw)).replace("\r", "").replace("\x96", "-")


def sem_pontos(s: str) -> str:
    """"C.F.R. Cluj" -> "CFR Cluj", "F.C.S.B." -> "FCSB" (as siglas da RSSSF com pontos)."""
    return re.sub(r"\b((?:[A-Z]\.){2,})", lambda m: m.group(1).replace(".", ""), s).strip()


def campeoes_rsssf() -> dict[str, str]:
    """georchamp.html, a parte "as independent championship": "1990    Iberia Tbilisi", "1991/92 Iberia-Dinamo Tbilisi",
    "2016    FK Samtredia"."""
    t = texto_rsssf(DADOS / "rsssf" / "georchamp.html")
    t = t[t.find("as independent championship"):]
    t = t[:t.find("Number of Titles")]
    res = {}
    for m in re.finditer(r"^(\d{4}(?:/\d{2})?)\s+(\S.*?)\s*$", t, re.M):
        if m.group(1) in TEMPORADAS_ORDEM:
            res[m.group(1)] = m.group(2).strip()
    return res


def texto_rsssf(arq: Path) -> str:
    """(Umas páginas vêm em UTF-16, com o BOM; as outras em cp1252.)"""
    raw = arq.read_bytes()
    if raw[:2] in (b"\xff\xfe", b"\xfe\xff"):
        txt = raw.decode("utf-16")
    else:
        try:
            txt = raw.decode("utf-8")
        except UnicodeDecodeError:
            txt = raw.decode("cp1252", "replace")
    return html.unescape(re.sub(r"<[^>]+>", "", txt)).replace("\r", "").replace("\x96", "-")


def pagina_rsssf(t: str) -> tuple[str, str] | None:
    """Texto da temporada na RSSSF (rsssf_nome em edicoes.py): a página da temporada (que traz depois a copa e as divisões
    de baixo)."""
    arq = DADOS / "rsssf" / f"{rsssf_nome(t)}.html"
    if not arq.exists():
        return None
    return texto_rsssf(arq), rsssf_url(t)


RSSSF_APELIDOS: dict[str, str] = {}
# nome curto das rodadas da RSSSF que só vale numa temporada: (temporada, nome em minúsculas) -> chave
RSSSF_APELIDOS_T: dict[tuple, str] = {
    # (1996/97: o Shevardeni 1906 das rodadas é o TSU Tbilisi da Wikipédia, renomeado na pausa de inverno: RSSSF, geor97.html,
    # "[during the winter break Shevardeni 1906 Tbilisi were renamed TSU Tbilisi]")
    ("1996/97", "shevardeni 1906"): "TSU Tbilisi", ("1996/97", "sheverdeni 1906"): "TSU Tbilisi",
    # (2001/02: "Kolheti", o Kolkheti 1913 Poti com a grafia sem o "k")
    ("2001/02", "kolheti"): "Kolkheti-1913 Poti",
    # (2001/02 e 2002/03: o "Metalurgi" das rodadas é o Metalurgi Zestaponi da tabela; o de Rustavi é o "Gorda")
    ("2001/02", "metalurgi"): "Metalurgi Zestafoni", ("2002/03", "metalurgi"): "Metalurgi Zestafoni",
}


def nome_rs_1(s: str, t: str | None = None) -> str | None:
    s_ = s.strip().lower()
    return RSSSF_APELIDOS_T.get((t, s_)) or RSSSF_APELIDOS.get(s_) or clubes.esd(sem_pontos(s), t)


def nome_rs(s: str, t: str | None = None) -> set:
    c = nome_rs_1(s, t)
    return set(clubes.familia(c)) if c else set()


# nota da RSSSF de resultado dado fora de campo: "[awarded 0-3, originally 1-1]", "[Technical result. Original score
# (2-2) canceled]" (o rus-1)
AWD_RS = re.compile(r"(?i)\bawd\b|award|technical (?:result|loss|defeat)")
CAMPO_RS = re.compile(r"(?i)(?:original(?:ly)?|actual)(?: score)?(?: was)?(?: canceled)?[:\s]*\(?\s*(\d+)\s*[-–]\s*(\d+)"
                      r"|(?:score was|stopped at \d+'? at|abandoned at)\s*(\d+)\s*[-–:]\s*(\d+)")
# nota de resultado dado fora de campo que a RSSSF diz que foi revogado, numa nota que continua nas linhas de baixo (o
# leitor só lê a 1ª): (temporada, mandante, visitante) -> o que diz a fonte. Fica o placar de campo
AWD_REVOGADO: dict[tuple, str] = {}


def awd_rsssf(t: str) -> list[dict]:
    """Os jogos das rodadas da RSSSF com a nota de resultado dado fora de campo: o placar que vale (o da linha) e, quando
    a nota traz, o de campo (como no rus-1)."""
    res = []
    for r in rodadas_rsssf(t):
        if r["nota"] and AWD_RS.search(r["nota"]):
            m = CAMPO_RS.search(r["nota"])
            campo = tuple(int(x) for x in (m.groups()[:2] if m.group(1) else m.groups()[2:])) if m else None
            res.append(dict(r, campo=campo))
    return res


# ------------------------------------------------------------------ rodadas da RSSSF (1996/97 a 2006)
MESES = {m: i for i, m in enumerate("Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split(), 1)}
# títulos de seção da página da temporada: as fases da liga ("First Stage", "Championship group", "CHAMPIONSHIP
# PLAY-OFF" em 1998, "Relegation Group") e o fim da liga (a copa, a 2ª divisão, os artilheiros: o leitor para neles)
SECAO_LIGA = re.compile(r"(?i)^\s*(first stage|second stage|championship (group|play-?off|round)|relegation (group|round|"
                        r"play-?off))\b")
# (a barragem com a 1ª Liga, "Promotion/Relegation Play-off", e os jogos de ouro, "GOLDEN MATCH": fora da liga)
SECAO_FORA = re.compile(r"(?i)^\s*(promotion|golden match|play-?off|matches moved|top ?scorers|other goalscorers|stadia)")
# (a copa, a 2ª divisão, "SECOND DIVISION", "Pirveli Liga", "Erovnuli Liga 2", e a lista de campeões)
SECAO_FIM = re.compile(r"(?i)^\s*(cup\b|georgian? cup|david kipiani cup|davit qipiani|super ?cup|slava metreveli|"
                       r"second (division|level)|pirveli|erovnuli liga 2|liga 2\b|list of champions)")
# nota entre colchetes depois do placar que não é a lista dos autores dos gols
NOTA_RS = re.compile(r"(?i)award|annul|correct|abandon|dns|ineligib|forfeit|not played|replay|expel|withdr|void|technical")


def _data_rs(txt: str | None, t: str) -> str | None:
    """"Aug 22" -> "1997-08-22": no ano civil, o ano da temporada; em 1995/96 e 1996/97, de julho em diante o ano de
    início. "Aug 9,10" e as datas com "?" ficam sem data (a RSSSF dá os dias da rodada, não o do jogo)."""
    m = re.match(r"^\s*([A-Z][a-z]{2}) (\d{1,2})\s*$", txt or "")
    # (1995/96: "[2-08]", o dia e o mês com dois dígitos)
    m2 = re.match(r"^\s*(\d{1,2})-(0[1-9]|1[0-2])\s*$", txt or "") if t == "1995/96" else None
    if m2:
        mes, dia = int(m2.group(2)), int(m2.group(1))
    elif not m or m.group(1) not in MESES:
        return None
    else:
        mes, dia = MESES[m.group(1)], int(m.group(2))
    ano = (ano_inicio(t) if mes >= 7 else ano_inicio(t) + 1) if "/" in t else ano_inicio(t)
    try:
        return date(ano, mes, dia).isoformat()
    except ValueError:
        return None


def autores_rsssf(txt: str | None, gm: int, gv: int) -> tuple[list, list] | None:
    """Os autores dos gols de um jogo das rodadas da RSSSF, de 2000 em diante: "[Sepashvili 8, Mazbayev 70 - Zarutskiy
    74]" (até 2007, vírgula entre os jogadores e entre os minutos do mesmo jogador: "Zhumaskaliyev 2, 71, 90") e "[Edmilson
    Santos 55; Jorginho Monteiro 82 - Oljas Baibek 4. Att: 14,275]" (desde 2022, ponto e vírgula entre os jogadores); " - "
    separa os do mandante dos do visitante; "pen" é pênalti e "og" gol contra (no jogador do outro time, "(Kas) 15 og").
    O público, a temperatura e os pênaltis perdidos saem. None quando a conta não fecha com o placar (1997 a 1999 têm outro
    formato, "Antonov'54": ficam de fora)."""
    corpo = re.sub(r"\s+", " ", (txt or "")).strip()
    corpo = re.sub(r"^\[|\]$", "", corpo).strip()
    corpo = re.split(r"\.\s*(?:Att|Missed PK|Missed penalt|Abandoned|Played at|Total)\b|\.\s*[A-ZÀ-Ž][a-zà-ž]+\.?\s*Att\b", corpo)[0]
    corpo = re.sub(r"\.\s*[A-ZÀ-Ža-zà-ž' ]+$", "", corpo) if re.search(r"\d\.\s*[A-Za-zÀ-ž' ]+$", corpo) else corpo
    if not corpo or "[" in corpo or "]" in corpo:
        return None if (gm or gv) else ([], [])
    lados = [x.strip() for x in re.split(r"\s+-\s+", corpo)]
    if len(lados) == 1 and gm and gv and corpo.count(";") == 1:
        # (2000/01: o ";" separa os do mandante dos do visitante: "[Lasha Silagadze 9, Mishvelidze 90; Tchincharauli 2]")
        lados = [x.strip() for x in corpo.split(";")]
    if len(lados) == 1:
        if gm and gv:
            return None
        lados = [lados[0], ""] if gm else ["", lados[0]]
    if len(lados) != 2:
        return None
    res = []
    for k, lado in enumerate(lados):
        gols, nome = [], None
        for tok in [x.strip() for x in re.split(r"[;,]", lado) if x.strip()]:
            # (o parêntese aberto sem fechar é erro de digitação da página: "Imedadze (42", geor01.html; GEO1-005)
            tok = re.sub(r"\s*\((?![^()]*\))", " ", tok).strip()
            m = re.match(r"^(.*?)\s*(?:\(([^)]*)\))?\s*(\d+)(?:\+(\d+))?\s*'?\s*(pen|og)?\.?$", tok, re.I)
            if not m:
                return None
            if m.group(1):
                nome = m.group(1).strip()
            if not nome or re.search(r"\d", nome):
                return None
            tipo = {"pen": "penalti", "og": "contra"}.get((m.group(5) or "").lower(), "normal")
            gols.append((nome, int(m.group(3)), int(m.group(4)) if m.group(4) else None, tipo))
        res.append(gols)
    if (len(res[0]), len(res[1])) != (gm, gv):
        return None
    return res[0], res[1]


def rodadas_rsssf(t: str) -> list[dict]:
    """Os jogos da liga, rodada a rodada, na página da temporada da RSSSF: "Round 3 [Mar 17]" ou "Round 1" seguido de
    "[Aug 7]", e "Tsement   1-1 Yerevan   [Sh.Sarikyan 39 - V.Avetisyan 30]" (os autores dos gols, entre colchetes, ficam
    de fora; os da linha de baixo, recuados, também); "Dvin awd Zvartnots [awarded 0-3]"; "(annulled)" no fim da linha é
    nota. A seção ("First Stage", "Championship group", "Relegation Group") separa as fases."""
    pg = pagina_rsssf(t)
    if not pg:
        return []
    res, secao, na_liga, rodada, data, iv_rod = [], "", True, None, None, None
    linhas_pg = pg[0].split("\n")
    for i_l, l in enumerate(linhas_pg):
        st = l.strip()
        if not st:
            continue
        if not l[0].isspace() and not re.search(r"\d\s*-\s*\d", l) and not re.match(r"^(\[|NB\b|\*|\()", st) \
                and len(st) <= 70:
            if SECAO_FIM.match(l) and res:   # (o índice do topo, "Premier League / Cup / First League", desde 2019/20)
                break
            if SECAO_LIGA.match(l):
                secao, na_liga, rodada = st, True, None
                continue
            if SECAO_FORA.match(l):
                na_liga = False
                continue
        m = re.match(r"^Round (\d+)\s*(?:\[(.*?)\])?", st)
        if m and not l[0].isspace():
            rodada, data = int(m.group(1)), _data_rs(m.group(2), t)
            # (o cabeçalho com o intervalo, "[Aug 14-16]", ou o dia incerto, "[Apr 11?]": D-228 e D-246, em casar_rsssf)
            iv_rod = None if data or not m.group(2) else intervalos.ler(f"[{m.group(2)}]", ano_inicio(t), "/" not in t)
            na_liga = True
            continue
        m = re.match(r"^\[([A-Z][a-z]{2} \d{1,2})\]", st)
        if m and not l[0].isspace():   # "[Aug 7]": a data dos jogos de baixo
            data, iv_rod = _data_rs(m.group(1), t), None
            continue
        m = re.match(r"^\[([^\[\]]{3,30})\]\s*$", st)
        if m and not l[0].isspace() and intervalos.ler(st, ano_inicio(t), "/" not in t):   # "[Nov 27,28]", "[Apr 11?]"
            data, iv_rod = None, intervalos.ler(st, ano_inicio(t), "/" not in t)
            continue
        if l[0].isspace() and res and i_l == res[-1]["_linha"] + 1 and st.startswith("["):
            prox = " ".join(x.strip() for x in linhas_pg[i_l:i_l + 3] if x.startswith(" "))
            n_ = re.match(r"^\[([^\]]*)\]?", prox)
            if n_ and re.search(r"(?i)technical|award|annul|void", n_.group(1)):
                res[-1]["nota"] = "; ".join(x for x in (res[-1]["nota"], n_.group(1).strip()) if x)
            continue
        if l[0].isspace() or not na_liga or rodada is None:
            continue
        if re.match(r"^\d+\.", st):   # (linha de tabela: " 1.Shirak   32 23 ...")
            continue
        notas_par = re.findall(r"\(([^()]*)\)\s*$", l)
        l = re.sub(r"\s*\([^()]*\)\s*$", "", l)
        # W.O.: "Dvin      awd Zvartnots [awarded 0-3]"
        w_, aw_ = re.match(r"^(\S.*?)\s+awd\s+(.*)$", l), re.search(r"award\w*\s+(\d+)-(\d+)", l)
        if w_ and not aw_:   # (2004: a nota na linha de baixo, recuada: "Yesil Bogatyr awd Qaysar" / "  [awarded 3-0; ...")
            prox = " ".join(x.strip() for x in linhas_pg[i_l + 1:i_l + 3])
            aw_ = re.search(r"award\w*\s+(\d+)-(\d+)", prox)
            n_ = re.match(r"^\[([^\]]*)\]?", prox)
            if aw_ and n_:
                l = f"{l} [{n_.group(1)}]"
        if w_ and aw_:
            l = f"{w_.group(1)}  {aw_.group(1)}-{aw_.group(2)} {re.sub(r'^.*?awd\s+', '', l)}"
        m = re.match(r"^(\S.*?)\s+(\d+)\s*[-:]\s*(\d+)\s+([^\[]*?)\s*(\[.*)?$", l)   # (2023: "2:2")
        # (1997 a 1999: "Kayrat Almaty  - Avtomobilist Shortandy  3:0", o placar depois dos dois clubes)
        # (e os autores dos gols depois, sem colchetes: "Vostok  - Kayrat 2-0 Sveshnikov(15), Duzmambetov")
        m2 = re.match(r"^(\S.*?)\s+-\s+(\S.*?)\s+(\d+)[-:](\d+)\b\s*(\[.*|\S.*)?$", l)
        if m2 and (not m or re.search(r"\s-\s", m.group(1))):
            a_, gm_, gv_, b_, resto = m2.group(1), m2.group(3), m2.group(4), m2.group(2), m2.group(5)
        elif m:
            a_, gm_, gv_, b_, resto = m.groups()
        else:
            continue
        # (2008: as notas da tabela na coluna da direita, na mesma linha do jogo: "Tobil   fielding 2 supposedly")
        b_ = re.split(r"\s{2,}", b_.strip())[0]
        notas = re.findall(r"\[([^\]]*)\]?", resto or "")
        d_jogo = next((_data_rs(n, t) for n in notas if _data_rs(n, t)), None)
        incerta = any("?" in n and _data_rs(n.replace("?", ""), t) for n in notas)
        texto_n = [n.strip() for n in notas if not _data_rs(n, t) and NOTA_RS.search(n)] + notas_par
        # os autores dos gols: entre colchetes na mesma linha (até 2007) ou na de baixo, recuada (desde 2004), às vezes em
        # mais de uma linha
        txt_au = None
        if ano_inicio(t) >= 1999:   # (os autores entre colchetes desde 1999/2000)
            j_ = i_l
            pedaco = (resto or "").strip()
            if not pedaco.startswith("["):
                pedaco = linhas_pg[i_l + 1].strip() if i_l + 1 < len(linhas_pg) and linhas_pg[i_l + 1][:1].isspace() else ""
                j_ = i_l + 1
            if pedaco.startswith("[") and not NOTA_RS.search(pedaco.split("]")[0]):
                while "]" not in pedaco and j_ + 1 < len(linhas_pg) and linhas_pg[j_ + 1][:1].isspace():
                    j_ += 1
                    pedaco += " " + linhas_pg[j_].strip()
                txt_au = pedaco.split("]")[0] + "]"
        iv_j = next((intervalos.ler(f"[{n}]", ano_inicio(t), "/" not in t) for n in notas if "?" in n and
                     intervalos.ler(f"[{n}]", ano_inicio(t), "/" not in t)), None)
        res.append({"_linha": i_l, "secao": secao, "rodada": rodada, "data": d_jogo or (None if incerta else data), "a": a_.strip(),
                    "iv": None if d_jogo else iv_j or (None if data else iv_rod),
                    "b": b_.strip(), "gm": int(gm_), "gv": int(gv_), "nota": "; ".join(texto_n) or None,
                    "autores": autores_rsssf(txt_au, int(gm_), int(gv_)) if txt_au or ano_inicio(t) >= 1999 else None})
    return res


def anulados_rsssf(t: str, clube: str, cs: set) -> dict[tuple, tuple]:
    """Os jogos do clube com os resultados anulados que a RSSSF dá com o placar de campo e a nota "annulled":
    {(mandante, visitante): (gols, gols)}."""
    res = {}
    for r in rodadas_rsssf(t):
        if not re.search(r"(?i)annul", r["nota"] or ""):
            continue
        a, b = nome_rs_curto(r["a"], cs, t), nome_rs_curto(r["b"], cs, t)
        if len(a) == 1 and len(b) == 1 and clube in a | b:
            res[(a.pop(), b.pop())] = (r["gm"], r["gv"], r["rodada"], r["data"], r["a"], r["b"])
    return res


def datas_rsssf(t: str) -> list[tuple[set, set, int, int, str]]:
    """(Sem uso no geo-1: as datas do ogol ficam; as da RSSSF só entram nos jogos da matriz, em casar_rsssf.)"""
    return []


def nome_rs_curto(nome: str, cs: set, t: str) -> set:
    """Nome curto da RSSSF ("Radnicki K", "Hajduk K", "Obilic B", "OFK") entre os clubes da temporada: o do cadastro, ou
    os clubes cujo nome (com a cidade) tem as palavras dele no começo das palavras, na ordem."""
    c = nome_rs_1(nome, t)
    n = clubes._normal(nome).split()
    if c in cs:   # (o do cadastro, quando é da temporada: "Ararat" é o Ararat Yerevan, "Ararat-Arm" o Ararat-Armenia)
        return {c}
    res = set()
    for c in cs:
        alvo = clubes._normal(f"{c} {clubes.CLUBES[c][0]}").split()
        k = 0
        for w in alvo:
            if k < len(n) and w.startswith(n[k]):
                k += 1
        if n and k == len(n) and alvo[0].startswith(n[0]):
            res.add(c)
    return res


def casar_rsssf(t: str, etapas: list[dict], jogos: list[dict], pts, ocorr: list[str]) -> None:
    """Rodada e data da RSSSF nos jogos da matriz da Wikipédia (o mesmo par, e o mesmo placar quando o par tem mais de um
    jogo na fase); com o placar diferente, fica o da RSSSF só quando ele fecha melhor com as tabelas publicadas (a da
    Wikipédia e a da RSSSF) — a RSSSF é a 3ª fonte. Jogo da matriz a mais (a fase com a RSSSF inteira e um jogo da matriz
    sem par nela, que, tirado, fecha as tabelas: a matriz repetida, 1996/97): sai."""
    rs = rodadas_rsssf(t)
    if not rs:
        return
    cs = {x["clube"] for e in etapas for x in e["tb"]["ativos"]}
    for r in rs:
        r["A"], r["B"] = nome_rs_curto(r["a"], cs, t), nome_rs_curto(r["b"], cs, t)

    def fase_da(r):
        s_ = r["secao"].lower()
        return ("Grupo do título" if "championship" in s_ else "Grupo de rebaixamento" if "relegation" in s_ else
                "Fase regular" if "first stage" in s_ else None)

    def liga_da(r):
        return None

    def cand(r, mesmo_placar):
        res = []
        for e in etapas:
            if fase_da(r) and e["fase"] != fase_da(r) or liga_da(r) and e["grupo"] and e["grupo"] != liga_da(r):
                continue
            for j in e["jogos"]:
                if j.get("_rs") or j["gm"] is None or j["m"] not in r["A"] or j["v"] not in r["B"]:
                    continue
                if mesmo_placar and (j["gm"], j["gv"]) != (r["gm"], r["gv"]):
                    continue
                res.append((e, j))
        return res

    def dist(e, par):
        pubs = [{x["clube"]: pub_wiki(x, pts)[:6] for x in e["tb"]["ativos"]}]
        if e["rs"]:
            pubs.append({x["clube"]: pub_rs(x)[:6] for x in e["rs"]})
        c_ = calcular(e["base"] + e["jogos"] if e.get("acumula") else e["jogos"], pts)
        return sum(abs(c_[c][q] - p_[c][q]) for p_ in pubs for c in par if c in p_ for q in range(6))

    def marca(j, r):
        j["_rs"] = r
        r["_j"] = j
        if r.get("autores") and (j["gm"], j["gv"]) == (r["gm"], r["gv"]) and not (r["nota"] and AWD_RS.search(r["nota"])):
            j["autores_rs"] = r["autores"]
        j["rodada"] = r["rodada"]
        j["data"] = j["data"] or r["data"]
        if not j["data"] and r.get("iv"):   # (D-228: o intervalo sem data, com a nota; D-246: o dia com "?", com a nota)
            j["data"], nota_iv = intervalos.decidir(r["iv"])
            j["obs"] = "; ".join(x for x in (j["obs"], nota_iv) if x)
            if j["data"]:
                j["_d246"] = True
        j["fonte"] = "Wikipédia (matriz) + RSSSF"
        if r["nota"] and re.search(r"(?i)award", r["nota"]):
            j["especial"] = "awd"
        if r["nota"]:
            j["obs"] = "; ".join(x for x in (j["obs"], f"RSSSF: {r['nota']}") if x)
    for r in rs:   # 1º, o mesmo par com o mesmo placar
        c_ = cand(r, True)
        if c_:
            marca(c_[0][1], r)
    trocas, mantidos = [], []
    for r in rs:   # depois, o mesmo par com outro placar: um jogo só do par sem a RSSSF
        if r.get("_j"):
            continue
        c_ = cand(r, False)
        if len(c_) != 1:
            continue
        e, j = c_[0]
        antes = dist(e, (j["m"], j["v"]))
        velho = (j["gm"], j["gv"])
        j["gm"], j["gv"] = r["gm"], r["gv"]
        if dist(e, (j["m"], j["v"])) < antes:
            j["obs"] = "; ".join(x for x in (j["obs"], f"placar da RSSSF (rodada {r['rodada']}), que fecha com as tabelas; a "
                                             f"matriz da Wikipédia dá {velho[0]}-{velho[1]}") if x)
            j["trocado"] = True
            trocas.append(f"{j['m']} x {j['v']} (rodada {r['rodada']}): fica {r['gm']}-{r['gv']} pela RSSSF, que fecha com as "
                          f"tabelas; a matriz da Wikipédia dá {velho[0]}-{velho[1]}")
        else:
            j["gm"], j["gv"] = velho
            mantidos.append((e, j, r, velho))
        marca(j, r)
    # os placares diferentes da RSSSF que, um a um, não fecham melhor: todos juntos, fase a fase (2003/04: 8 jogos do grupo do
    # título em que a matriz da Wikipédia erra; cada troca sozinha piora o adversário, todas juntas fecham as duas tabelas)
    for e in etapas:
        lote = [(j, r, v) for e_, j, r, v in mantidos if e_ is e]
        if not lote:
            continue
        cs_ = {c for j, _, _ in lote for c in (j["m"], j["v"])}
        antes = dist(e, tuple(sorted(cs_)))
        for j, r, _ in lote:
            j["gm"], j["gv"] = r["gm"], r["gv"]
        if dist(e, tuple(sorted(cs_))) < antes:
            for j, r, velho in lote:
                j["obs"] = "; ".join(x for x in (j["obs"], f"placar da RSSSF (rodada {r['rodada']}), que, com os outros "
                                                 f"{len(lote) - 1} placares da RSSSF da mesma fase, fecha com as tabelas; a "
                                                 f"matriz da Wikipédia dá {velho[0]}-{velho[1]}") if x)
                j["trocado"] = True
                if r.get("autores"):
                    j["autores_rs"] = r["autores"]
                trocas.append(f"{j['m']} x {j['v']} (rodada {r['rodada']}): fica {r['gm']}-{r['gv']} pela RSSSF (com os outros "
                              f"{len(lote) - 1} placares dela na fase, as tabelas fecham); a matriz da Wikipédia dá "
                              f"{velho[0]}-{velho[1]}")
        else:
            for j, r, velho in lote:
                j["gm"], j["gv"] = velho
                ocorr.append(f"placar diferente na RSSSF — {j['m']} x {j['v']} (rodada {r['rodada']}): matriz "
                             f"{velho[0]}-{velho[1]}, RSSSF {r['gm']}-{r['gv']} (fica a matriz, que fecha melhor com as "
                             f"tabelas)")
    ocorr.extend(trocas)
    # data da RSSSF que dá a um clube dois jogos no mesmo dia (2016: a 10ª rodada com "[May 1]", o dia da 8ª): sai a do jogo
    # cuja data vem antes de todos os jogos da rodada anterior (fora de ordem)
    por_dia = defaultdict(list)
    for e in etapas:
        for j in e["jogos"]:
            if j.get("_rs") and j["data"]:
                por_dia[(j["m"], j["data"])].append(j)
                por_dia[(j["v"], j["data"])].append(j)
    rods_data = defaultdict(Counter)
    for e in etapas:
        for j in e["jogos"]:
            if j.get("_rs") and j["data"] and j["rodada"]:
                rods_data[j["rodada"]][j["data"]] += 1
    tirados = []
    for (c, d), js in por_dia.items():   # D-246: o dia incerto que dá a um clube dois jogos no mesmo dia fica sem data
        if len(js) < 2:
            continue
        for j in js:
            if j.get("_d246") and j["data"]:
                j["obs"] += f"; fica sem data: o {c} já joga em {d}"
                j["data"] = None
    for (c, d), js in por_dia.items():
        js = [j for j in js if j["data"]]
        if len(js) < 2:
            continue
        for j in js:
            # (a data antes da rodada anterior inteira está fora de ordem)
            ant = [x for x in rods_data.get((j["rodada"] or 0) - 1, {}) if x]
            if j["data"] and ant and d < min(ant):
                j["obs"] = "; ".join(x for x in (j["obs"], f"sem data: a RSSSF dá {d}, o mesmo dia de outro jogo do {c} (de "
                                                 f"outra rodada)") if x)
                j["data"] = None
                tirados.append(j)
    if tirados:
        ocorr.append(f"{len(tirados)} datas da RSSSF que davam a um clube dois jogos no mesmo dia ficam de fora (ex.: "
                     f"{tirados[0]['m']} x {tirados[0]['v']}, rodada {tirados[0]['rodada']})")
    for e in etapas:
        n_esp = sum(pub_wiki(x, pts)[0] for x in e["tb"]["ativos"]) // 2
        sobra = [j for j in e["jogos"] if not j.get("_rs")]
        if not sobra or sum(1 for j in e["jogos"] if j.get("_rs")) != n_esp:
            continue
        for j in sobra:
            antes = dist(e, (j["m"], j["v"]))
            e["jogos"].remove(j)
            if dist(e, (j["m"], j["v"])) < antes:
                if jogos is not e["jogos"]:
                    jogos.remove(j)
                ocorr.append(f"{j['m']} {j['gm']}-{j['gv']} {j['v']}: jogo a mais na matriz da Wikipédia (a RSSSF tem os "
                             f"{n_esp} jogos da {(e['grupo'] or e['fase'])}, sem este; sem ele, as tabelas fecham): fora do "
                             f"pacote")
            else:
                e["jogos"].append(j)
    total = sum(len(e["jogos"]) for e in etapas)
    casados = sum(1 for e in etapas for j in e["jogos"] if j.get("_rs"))
    sem = [r for r in rs if not r.get("_j")]
    ocorr.append(f"RSSSF rodada a rodada: {casados} de {total} jogos da matriz com a rodada"
                 f" ({sum(1 for e in etapas for j in e['jogos'] if j.get('_rs') and j['data'])} com a data)"
                 + (f"; {len(sem)} jogos da RSSSF sem par na matriz (ex.: {sem[0]['a']} {sem[0]['gm']}-{sem[0]['gv']} "
                    f"{sem[0]['b']}, rodada {sem[0]['rodada']})" if sem else ""))


# ------------------------------------------------------------------ matrizes da RSSSF (1992 a 1994)
# seção da matriz ("Crosstable") na página da temporada da RSSSF -> (fase, grupo): os grupos da 1ª fase e os grupos
# finais de 1992 e 1993 e a liga de 1994
SECAO_CRUZADA = [(r"(?i)^eastern group", ("Primeira fase", "Leste")), (r"(?i)^western group", ("Primeira fase", "Oeste")),
                 (r"(?i)^championship group", ("Grupo do título", None)),
                 (r"(?i)^relegation group", ("Grupo de rebaixamento", None))]


def cruzadas_rsssf(t: str) -> list[dict]:
    """Os jogos das matrizes ("Crosstable") da página da RSSSF: a linha de cada clube, " 1. Kairat Alma-Ata  XXX  0-2  5-1 ...",
    com "XXX" na diagonal e "+:-"/"-:+" no W.O.; só as matrizes completas (a linha com um placar para cada adversário: as
    dos grupos finais de 1992 têm só os jogos contra o outro grupo e ficam de fora). 1992: a 2ª fase recomeça em "Final
    stage" (o "Group B" dela é o de rebaixamento)."""
    pg = pagina_rsssf(t)
    if not pg:
        return []
    res, secao, linhas, final = [], None, [], False
    colunas: list[float] = []   # o centro de cada sigla do cabeçalho ("IBE  GUR  GOR ...")
    CEL = r"XXX|\d+-\d+\*?|[+-]:[+-]"

    def fecha():
        # (o placar de cada adversário pela coluna do cabeçalho: a linha com uma casa vazia, como a do Torpedo em
        # 1994/95, "2-1       2-1", fica sem aquele jogo; sem o cabeçalho, a matriz precisa estar completa)
        n = len(linhas)
        cels = []
        for i, (a, toks) in enumerate(linhas):
            if len(colunas) == n:
                cel = {}
                for pos, x in toks:
                    k = min(range(n), key=lambda k: abs(colunas[k] - pos))
                    cel[k] = x
            elif len(toks) == n:
                cel = {k: x for k, (_, x) in enumerate(toks)}
            else:
                cel = None
            cels.append(cel)
        if secao and n and all(c is not None and c.get(i) == "XXX" for i, c in enumerate(cels)):
            for i, ((a, _), cel) in enumerate(zip(linhas, cels)):
                for k, x in sorted(cel.items()):
                    if x == "XXX":
                        continue
                    # ("3-0*": o jogo não disputado, dado por 3-0; a nota da RSSSF: "* - match no played")
                    wo = x in ("+:-", "-:+") or x.endswith("*")
                    gm, gv = (3, 0) if x == "+:-" else (0, 3) if x == "-:+" else map(int, x.rstrip("*").split("-"))
                    res.append({"fase": secao[0], "grupo": secao[1], "a": a, "b": linhas[k][0], "gm": gm, "gv": gv,
                                "wo": wo})
        linhas.clear()
        colunas.clear()
    for l in pg[0].split("\n"):
        l = l.replace("\t", " ")
        st = l.strip()
        if re.match(r"^\s+(?:[A-Z]{3}\s+){4,}[A-Z]{3}\s*$", l):   # o cabeçalho da matriz
            fecha()
            colunas.extend(m.start() + 1.5 for m in re.finditer(r"[A-Z]{3}", l))
            if secao is None:   # (1990 a 1992/93 e 1994/95: a matriz da liga, sem título de grupo)
                secao = ("Liga", None)
            continue
        if re.match(r"(?i)^(final stage|cup \d{4}|second division|georgia cup)", st):
            fecha()
            final = st.lower().startswith("final stage")
            if not final:   # (a 2ª divisão e a copa, depois da liga)
                break
            continue
        for pad, fg in SECAO_CRUZADA:
            if re.match(pad, st):
                fecha()
                secao = ("Grupo de rebaixamento", None) if final and fg == ("Primeira fase", "B") else fg
                break
        else:
            # (1990: a linha sem o ponto depois da posição, "  1 Iberia Tbilisi   XXX  1-0")
            # (1991/92: "_18 Alazani", a posição com o traço do desempate)
            m = re.match(r"^\s*_?\d+\.?\s*(.*?)\s*((?:(?:" + CEL + r")\s*){3,})$", l)
            if m and secao:
                linhas.append((m.group(1).strip(), [(x.start() + len(x.group(0)) / 2, x.group(0))
                                                    for x in re.finditer(CEL, l[m.start(2):])]))
                linhas[-1] = (linhas[-1][0], [(p + m.start(2), x) for p, x in linhas[-1][1]])
            elif linhas and not m and st:
                fecha()
    fecha()
    return res


def casar_cruzada(t: str, etapas: list[dict], pts, ocorr: list[str]) -> None:
    """A matriz da RSSSF como 3ª fonte nos anos sem rodadas (1992 a 1994): o placar dela fica no lugar do da matriz da
    Wikipédia só quando fecha melhor com as duas tabelas publicadas (a da Wikipédia e a da RSSSF); o jogo que só ela tem
    (a matriz da Wikipédia sem o placar) entra quando fecha melhor."""
    rs = cruzadas_rsssf(t)
    if not rs:
        return
    trocas, novos, iguais, sem, n_wo, espelho = [], [], 0, 0, 0, []
    for r in rs:
        e = next((e for e in etapas if (e["fase"], e["grupo"]) == (r["fase"], r["grupo"]) or
                  (r["fase"] == "Liga" and e["fase"] == "Liga")), None)
        if e is None or e["sem_jogos"]:
            continue
        cs = {x["clube"] for x in e["tb"]["ativos"]}
        a, b = nome_rs_curto(r["a"], cs, t), nome_rs_curto(r["b"], cs, t)
        if len(a) != 1 or len(b) != 1:
            sem += 1
            continue
        a, b = a.pop(), b.pop()
        pubs = [{x["clube"]: pub_wiki(x, pts)[:6] for x in e["tb"]["ativos"]}]
        if e["rs"]:
            pubs.append({x["clube"]: pub_rs(x)[:6] for x in e["rs"]})

        def dist():
            c_ = calcular(e["base"] + e["jogos"] if e.get("acumula") else e["jogos"], pts)
            return sum(abs(c_[c][q] - p_[c][q]) for p_ in pubs for c in (a, b) if c in p_ for q in range(6))
        par = [j for j in e["jogos"] if (j["m"], j["v"]) == (a, b)]
        inv = [j for j in e["jogos"] if (j["m"], j["v"]) == (b, a)]
        if not par and inv and t in TURNO_UNICO:
            # (1991, turno único: a matriz da RSSSF põe cada jogo nas duas casas, do ponto de vista de cada clube; a casa
            # do mandante é a da Wikipédia)
            if [(j["gv"], j["gm"]) for j in inv] != [(r["gm"], r["gv"])]:
                espelho.append(f"{b} x {a}")
            continue
        if not par:
            j = {"m": a, "v": b, "nm": r["a"], "nv": r["b"], "gm": r["gm"], "gv": r["gv"], "fase": e["fase"],
                 "grupo": e["grupo"], "rodada": None, "data": None, "hora": None, "fonte": "RSSSF (matriz)", "fonte_id": None,
                 "especial": "awd" if r["wo"] else None, "pen": None, "campo": (0, 0) if r["wo"] else None,
                 "obs": "jogo que a matriz da Wikipédia não tem: placar da matriz da RSSSF"
                        + ("; W.O. (\"+:-\" na RSSSF; o 3-0 é o placar do pacote)" if r["wo"] else "")}
            antes = dist()
            e["jogos"].append(j)
            if dist() < antes:
                novos.append(f"{a} x {b}: a matriz da Wikipédia não tem o jogo; entra {r['gm']}-{r['gv']} pela matriz da RSSSF")
            else:
                e["jogos"].remove(j)
            continue
        if len(par) != 1:
            continue
        j = par[0]
        if (j["gm"], j["gv"]) == (r["gm"], r["gv"]) and bool(j.get("especial") == "awd") == r["wo"]:
            iguais += 1
            j["fonte"] = "Wikipédia (matriz) + RSSSF"
            continue
        if (j["gm"], j["gv"]) == (r["gm"], r["gv"]) and r["wo"]:
            # o mesmo placar, que a matriz da RSSSF marca como jogo não disputado ("3-0*"): W.O.; sem os gols nas tabelas
            # quando fecha melhor com elas
            iguais += 1
            n_wo += 1
            j["fonte"], j["especial"] = "Wikipédia (matriz) + RSSSF", "awd"
            antes = dist()
            j["campo"] = (0, 0)
            if dist() >= antes:
                j["campo"] = None
            venc = j["m"] if j["gm"] > j["gv"] else j["v"]
            j["obs"] = "; ".join(x for x in (j["obs"], f"W.O.: vitória dada ao {venc} (jogo não disputado: \"*\" na matriz da "
                                             f"RSSSF)" + ("; sem os gols nas tabelas" if j["campo"] else "")) if x)
            continue
        antes = dist()
        velho = {k: j.get(k) for k in ("gm", "gv", "especial", "campo", "obs")}
        j["gm"], j["gv"] = r["gm"], r["gv"]
        j["especial"], j["campo"] = ("awd", (0, 0)) if r["wo"] else (None, None)
        if dist() < antes:
            txt = f"{velho['gm']}-{velho['gv']}" if velho["gm"] is not None else "sem placar"
            j["obs"] = "; ".join(x for x in (velho["obs"], f"placar da matriz da RSSSF ({r['gm']}-{r['gv']}"
                                             + (", W.O." if r["wo"] else "") + f"), que fecha com as tabelas; a matriz da "
                                             f"Wikipédia dá {txt}") if x)
            j["fonte"], j["trocado"] = "Wikipédia (matriz) + RSSSF", True
            trocas.append(f"{a} x {b}: fica {r['gm']}-{r['gv']}{' (W.O.)' if r['wo'] else ''} pela matriz da RSSSF, que fecha "
                          f"com as tabelas; a matriz da Wikipédia dá {txt}")
        else:
            j.update(velho)
    ocorr.extend(trocas + novos)
    ocorr.append(f"matriz da RSSSF como 3ª fonte: {len(rs)} jogos, {iguais} iguais aos da Wikipédia, {len(trocas)} placares "
                 f"trocados, {len(novos)} jogos que só ela tem" + (f", {sem} sem casar o nome" if sem else "")
                 + (f"; {n_wo} W.O. (jogo não disputado, \"*\" na matriz da RSSSF)" if n_wo else "")
                 + (f"; em turno único, {len(espelho)} jogos com a casa do outro clube diferente (ex.: {espelho[0]})"
                    if espelho else ""))
    # placar igual com o mando invertido: a matriz da RSSSF dá o jogo no campo do outro clube (o mesmo placar visto do
    # outro lado); fica o mando da matriz da Wikipédia, que vem de uma fonte jogo a jogo (globalsportsarchive, nas notas
    # das matrizes), e as tabelas não decidem (os números de cada clube são os mesmos)
    mando = 0
    for r in rs:
        e = next((e for e in etapas if (e["fase"], e["grupo"]) == (r["fase"], r["grupo"]) or
                  (r["fase"] == "Liga" and e["fase"] == "Liga")), None)
        if e is None or e["sem_jogos"]:
            continue
        cs = {x["clube"] for x in e["tb"]["ativos"]}
        a, b = nome_rs_curto(r["a"], cs, t), nome_rs_curto(r["b"], cs, t)
        if len(a) != 1 or len(b) != 1:
            continue
        a, b = a.pop(), b.pop()
        par = [(j["gm"], j["gv"]) for j in e["jogos"] if (j["m"], j["v"]) == (a, b)]
        inv = [(j["gv"], j["gm"]) for j in e["jogos"] if (j["m"], j["v"]) == (b, a)]
        if par and (r["gm"], r["gv"]) not in par and (r["gm"], r["gv"]) in inv and t not in TURNO_UNICO:
            mando += 1
    if mando:
        ocorr.append(f"{mando} jogos da matriz da RSSSF com o mando invertido em relação à da Wikipédia (o mesmo placar no "
                     f"campo do outro clube)" + (": a matriz da Wikipédia ru decide (mando_ru)" if t in MANDO_RU else
                                                 ": fica o mando da matriz da Wikipédia (as tabelas não decidem)"))


# ------------------------------------------------------------------ transfermarkt (datas, GEO1-001)
def calendario_tm(t: str) -> list[dict]:
    """O calendário do transfermarkt da temporada (gesamtspielplan, GE1N; saison_id = o ano - 1; só desde 2017), lido por
    transfermarkt.calendario das páginas que a revisão baixou (data/cache/revisao/GEO1/tm_gesamtspielplan_<ano>.html,
    25/12/2026) e guardado em data/coleta/geo-1/transfermarkt/geo1_<ano>.json ([{id, data, gm, gv, m, v}])."""
    arq = DADOS / "transfermarkt" / f"geo1_{t}.json"
    return json.loads(arq.read_text(encoding="utf-8")) if "/" not in t and arq.exists() else []


def datas_tm_rs(t: str, jogos: list[dict], cs: set, ocorr: list[str]) -> None:
    """GEO1-001 (parecer de 26/12/2026, item 5): em jogo adiado ou fora do fim de semana o ogol dá a data da rodada; quando
    o transfermarkt e a RSSSF (a data própria do jogo, rodada a rodada) concordam num outro dia, fica o delas
    (datas.data_por_fontes), com a nota. A hora do ogol, que é a do dia errado, sai. Se o dia novo der a um clube dois jogos
    no mesmo dia, fica o do ogol."""
    cal = calendario_tm(t)
    if not cal:
        return
    tm_d = {}
    for j, x, como in transfermarkt.casar(cal, jogos, lambda n: clubes.esd(n, t)):
        if como == "par e placar" and x:
            tm_d[id(j)] = x["data"]
        elif como == "ambíguo" and j["data"]:
            # (o par com o mesmo placar duas vezes na temporada, 2018 Saburtalo 2-1 Rustavi nas rodadas 13 e 31: o jogo do
            # transfermarkt a até 7 dias da data do ogol, com o outro a mais de 30)
            d0 = date.fromisoformat(j["data"])
            c_ = sorted((abs((date.fromisoformat(y["data"]) - d0).days), y["data"]) for y in cal
                        if y["data"] and (clubes.esd(y["m"], t), clubes.esd(y["v"], t), y["gm"], y["gv"]) ==
                        (j["m"], j["v"], j["gm"], j["gv"]))
            if c_ and c_[0][0] <= 7 and all(k > 30 for k, _ in c_[1:]):
                tm_d[id(j)] = c_[0][1]
    rs_d = defaultdict(list)
    for r in rodadas_rsssf(t):
        a_, b_ = nome_rs_curto(r["a"], cs, t), nome_rs_curto(r["b"], cs, t)
        if len(a_) == 1 and len(b_) == 1:
            rs_d[(a_.pop(), b_.pop(), r["gm"], r["gv"])].append((r["rodada"], r["data"]))
    por_dia = Counter((c, j["data"]) for j in jogos if j["data"] for c in (j["m"], j["v"]))
    mudou = []
    for j in jogos:
        if j["fonte"] != "ogol" or not j["data"] or j["gm"] is None:
            continue
        d_rs = rs_d.get((j["m"], j["v"], j["gm"], j["gv"]), [])
        if len(d_rs) > 1:   # (o mesmo par e placar duas vezes: o da mesma rodada)
            d_rs = [x for x in d_rs if x[0] == j["rodada"]]
        d_rs = d_rs[0][1] if len(d_rs) == 1 else None
        d, _, nota = datas_comum.data_por_fontes({"ogol": j["data"], "tm": tm_d.get(id(j)), "rsssf": d_rs}, base="ogol")
        if d == j["data"]:
            continue
        if any(por_dia[(c, d)] for c in (j["m"], j["v"])):
            ocorr.append(f"{j['m']} x {j['v']}: o transfermarkt e a RSSSF dão {d}, mas um dos clubes já joga nesse dia; fica a "
                         f"data do ogol ({j['data']})")
            continue
        for c in (j["m"], j["v"]):
            por_dia[(c, j["data"])] -= 1
            por_dia[(c, d)] += 1
        mudou.append(f"{j['m']} x {j['v']}: {j['data']} -> {d}")
        j["obs"] = "; ".join(x for x in (j["obs"], nota + (", sem a hora do ogol" if j.get("hora") else "")) if x)
        j["data"], j["hora"] = d, None
    if mudou:
        ocorr.append(f"{len(mudou)} datas do transfermarkt e da RSSSF (de acordo) no lugar das do ogol, que dá a data da rodada "
                     f"(GEO1-001): " + "; ".join(mudou))


# ------------------------------------------------------------------ Wikipédia ru (3ª fonte da ex-URSS)
# temporadas em que a matriz da Wikipédia ru vota o mando (GEO1-003, parecer de 26/12/2026): a matriz dela tem linha =
# mandante (bate 100% com a en e a RSSSF em 1994/95 e 1995/96). 1991 fica de fora: turno único, e a ru dá só o triângulo
# de cima da matriz, do ponto de vista do clube da linha (sem o mando)
MANDO_RU: set = {"1990", "1991/92", "1992/93", "1993/94"}
MAPA_RU: dict[str, str] = {}   # (artigo da ru -> chave: mapa_ru, no começo do main)


def texto_ru(t: str) -> str | None:
    """O wikitexto da página da temporada na Wikipédia ru (data/coleta/geo-1/wikipedia_ru/, copiado do cache da revisão,
    data/cache/revisao/GEO1/ruwiki_<temporada>.json, de 25/12/2026)."""
    return wiki_ru.wikitexto_cache(wiki_ru.titulo_temporada("Чемпионат Грузии по футболу ", t),
                                   DADOS / "wikipedia_ru" / f"{t.replace('/', '-')}.txt")


def mapa_ru(wikis: dict) -> dict[str, str]:
    """Artigo do clube na Wikipédia ru -> chave, pelos números (V, E, D, gols) das tabelas ru contra as da Wikipédia en, em
    todas as temporadas (wiki_ru.casar_por_numeros)."""
    linhas = [{"temporada": t, "clube": x["clube"], "vitorias": x["vitorias"], "empates": x["empates"],
               "derrotas": x["derrotas"], "gols_pro": x["gols_pro"], "gols_contra": x["gols_contra"]}
              for t, W in wikis.items() for tb in W["tbs"] for x in tb["ativos"] if not x["clube"].startswith("?")]
    tbs = {t: wiki_ru.tabelas(texto_ru(t) or "") for t in wikis}
    return wiki_ru.casar_por_numeros(tbs, linhas)


def mando_ru(t: str, etapas: list[dict], mapa: dict[str, str], ocorr: list[str]) -> None:
    """GEO1-003: o mando de 1990 a 1993/94 por "2 fontes contra 1". A matriz da Wikipédia en (globalsportsarchive) põe muitos
    pares no campo trocado; quando a matriz da RSSSF e a da Wikipédia ru dão, as duas, os dois jogos do par no campo do
    outro clube (o mesmo placar visto do outro lado), ficam o mando delas: mandante e visitante trocam com os gols (as
    tabelas não mudam). Par em que uma das duas não tem os jogos, ou dá outra coisa: fica a en."""
    w = texto_ru(t)
    if not w:
        return
    ru = defaultdict(list)
    for m_ in wiki_ru.matrizes(w):
        for g in wiki_ru.jogos_matriz(m_):
            a, b = mapa.get(g["m"]), mapa.get(g["v"])
            if a and b and g["gm"] is not None:
                ru[(a, b)].append((g["gm"], g["gv"]))
    cs = {x["clube"] for e in etapas for x in e["tb"]["ativos"]}
    rs = defaultdict(list)
    for r in cruzadas_rsssf(t):
        a, b = nome_rs_curto(r["a"], cs, t), nome_rs_curto(r["b"], cs, t)
        if len(a) == 1 and len(b) == 1:
            rs[(a.pop(), b.pop())].append((r["gm"], r["gv"]))
    js = [j for e in etapas for j in e["jogos"]]
    pares = defaultdict(list)
    for j in js:
        pares[frozenset((j["m"], j["v"]))].append(j)
    votos, trocados = Counter(), 0
    for par, lista in pares.items():
        if len(par) != 2 or any(j["gm"] is None for j in lista):
            continue
        a, b = sorted(par)
        en_ = (sorted((j["gm"], j["gv"]) for j in lista if j["m"] == a),
               sorted((j["gm"], j["gv"]) for j in lista if j["m"] == b))
        troca = (sorted((j["gv"], j["gm"]) for j in lista if j["m"] == b),
                 sorted((j["gv"], j["gm"]) for j in lista if j["m"] == a))
        if en_ == troca:
            continue   # (os mesmos placares nos dois sentidos: o mando não muda nada)

        def voto(fonte):
            x = (sorted(fonte.get((a, b), [])), sorted(fonte.get((b, a), [])))
            return "en" if x == en_ else "troca" if x == troca else "outro"
        v_rs, v_ru = voto(rs), voto(ru)
        votos[(v_rs, v_ru)] += 1
        if (v_rs, v_ru) != ("troca", "troca"):
            continue
        # (o par em duas fases, 1993/94: só troca a fase em que os dois jogos não são o mesmo placar visto dos dois lados)
        fase_de = {id(j): (e["fase"], e["grupo"]) for e in etapas for j in e["jogos"]}
        simetricas = set()
        for f_ in {fase_de[id(j)] for j in lista}:
            sub = [j for j in lista if fase_de[id(j)] == f_]
            if Counter((j["m"], j["v"], j["gm"], j["gv"]) for j in sub) == \
                    Counter((j["v"], j["m"], j["gv"], j["gm"]) for j in sub):
                simetricas.add(f_)
        for j in [j for j in lista if fase_de[id(j)] not in simetricas]:
            velho = f"{j['m']} {j['gm']}-{j['gv']} {j['v']}"
            j["m"], j["v"], j["nm"], j["nv"] = j["v"], j["m"], j["nv"], j["nm"]
            j["gm"], j["gv"] = j["gv"], j["gm"]
            if j.get("campo"):
                j["campo"] = (j["campo"][1], j["campo"][0])
            if j.get("pen"):
                j["pen"] = (j["pen"][1], j["pen"][0])
            j["obs"] = "; ".join(x for x in (j["obs"], f"mando da matriz da RSSSF e da Wikipédia ru (as duas de acordo, "
                                             f"nos dois jogos do par); a matriz da Wikipédia en dá {velho}") if x)
            trocados += 1
    n_t = votos[("troca", "troca")]
    ocorr.append(f"mando pela matriz da RSSSF e pela da Wikipédia ru (2 fontes contra 1, GEO1-003): {n_t} pares ({trocados} "
                 f"jogos) com os dois jogos no campo do outro clube nas duas, contra a matriz da Wikipédia en: fica o mando "
                 f"delas; {votos[('en', 'en')]} pares em que as três concordam; "
                 + (", ".join(f"{k[0]}/{k[1]} {v}" for k, v in sorted(votos.items()) if k not in (("troca", "troca"),
                                                                                                  ("en", "en")))
                    or "nenhum par com as duas em desacordo")
                 + " (RSSSF/ru: \"outro\" = sem os dois jogos do par ou com outro placar; fica a en)")


# ------------------------------------------------------------------ tabela
def calcular(jogos: list[dict], pts) -> dict[str, list[int]]:
    """J V E D GP GC Pts Extra (o ponto a mais do vencedor nos pênaltis de 1987)."""
    t = defaultdict(lambda: [0] * 8)
    for j in jogos:
        if j.get("dois"):   # derrota para os dois: um jogo e uma derrota para cada, sem gols
            for c in (j["m"], j["v"]):
                t[c][0] += 1
                t[c][3] += 1
                t[c][5] += 3 if j.get("dois_gols", True) else 0   # (na Geórgia, 0-3 para os dois: as tabelas contam os 3 gols)
            continue
        if j["gm"] is None:
            continue
        cm, cv = j.get("campo") or (j["gm"], j["gv"])   # resultado de mesa: as tabelas contam os gols de campo
        for c, gp, gc, gp_t, gc_t in ((j["m"], j["gm"], j["gv"], cm, cv), (j["v"], j["gv"], j["gm"], cv, cm)):
            x = t[c]
            x[0] += 1; x[4] += gp_t; x[5] += gc_t
            k = 1 if gp > gc else 2 if gp == gc else 3
            x[k] += 1
            x[6] += 0 if len(pts) > 3 and gp == gc == 0 else pts[k - 1]   # o 0-0 sem ponto (SEM_PONTO_0A0)
        if j["gm"] == j["gv"] and j["fase"] == "Liga" and (j.get("pen") or j.get("pen_venc")):
            t[j.get("pen_venc") or (j["m"] if j["pen"][0] > j["pen"][1] else j["v"])][7] += 1
    return t


def ordenar(t, ajuste, criterio, jogos, pts) -> list[str]:
    def p(c):
        return t[c][6] + t[c][7] + ajuste.get(c, 0)

    def geral(c):
        _, v, e, d, gp, gc, *_ = t[c]
        if criterio == "media":
            return (-(gp / gc if gc else float("inf")), -gp)
        if criterio == "vitorias":   # 1992 a 1993/94, 2002/03 e 2008/09: o número de vitórias antes do saldo
            return (-v, -(gp - gc), -gp)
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
            g.sort(key=lambda c: (-(mini[c][6] + mini[c][7]), -(mini[c][4] - mini[c][5]), *geral(c)))
        else:
            g.sort(key=geral)
        res += g
    return res


def pub_wiki(x: dict, pts) -> list[int]:
    v, e, d = x["vitorias"] or 0, x["empates"] or 0, x["derrotas"] or 0
    p = pts[0] * v + pts[1] * e + pts[2] * d + (x["ajuste"] or 0) + x.get("bonus", 0)
    if len(pts) > 3:   # os 0-0 que a tabela da Wikipédia não conta (SEM_PONTO_0A0): empates sem ponto
        e += pts[3] - (v + e + d)
    return [v + e + d, v, e, d, x["gols_pro"], x["gols_contra"], p]


def pub_rs(x: dict) -> list[int]:
    return [x["jogos"], x["vitorias"], x["empates"], x["derrotas"], x["gols_pro"], x["gols_contra"], x["pontos"]]


# ------------------------------------------------------------------ eras
# linha de tabela da RSSSF: " 1.Maribor   36  22  8  6  70-35  74" (o leitor veio do ukr-1 e do isr-1: aceita o grupo na
# frente e a coluna do saldo antes dos pontos)
# (o grupo na frente da 1ª linha; "_7": o empate decidido no confronto direto)
LINHA_TAB = re.compile(r"^\s*(?:([A-Z]):\s+)?_?(?:(\d+)(?:\.\s*|\s+))?(\S.*?[^\s.])[.\s]+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s*"
                       r"[:-]\s*(\d+)\s+(?:(?:[+-]\s*\d+|0)\s+(?=-?\d+\b))?(-?\d+)(?:\s.*)?$")


def tabelas_rsssf(t: str) -> list[list[dict]]:
    """As tabelas da temporada na RSSSF, na ordem da página (a 1ª é a da liga ou a da fase regular; nos anos de dois
    grupos, os grupos; nas páginas de temporada, depois vêm o play-off, o play-out e as divisões de baixo)."""
    pg = pagina_rsssf(t)
    if not pg:
        return []
    res, linhas = [], []
    for l in pg[0].split("\n"):
        # (1994/95: " 1. Dinamo Tbilisi   30 25  3  2 78 125- 33  +92", os pontos antes dos gols e o saldo no fim)
        m_ = re.match(r"^(\s*\d+\.\s*\S.*?)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s*-\s*(\d+)\s+[+-]\s*\d+(\s.*)?$", l)
        if m_ and int(m_.group(6)) == 3 * int(m_.group(3)) + int(m_.group(4)):
            l = (f"{m_.group(1)}  {m_.group(2)} {m_.group(3)} {m_.group(4)} {m_.group(5)}  {m_.group(7)}-{m_.group(8)}  "
                 f"{m_.group(6)}{m_.group(9) or ''}")
        # (1992, a 2ª fase: "26 16  5  5  48-22   26  37", o saldo sem sinal antes dos pontos)
        # (1990 a 1992/93: "91- 23    68  78", com espaço depois do traço)
        l = re.sub(r"(\d+)\s*-\s*(\d+)\s+(\d+)\s+(-?\d+)(\s.*)?$",
                   lambda x: (f"{x.group(1)}-{x.group(2)}  {x.group(4)}{x.group(5) or ''}"
                              if int(x.group(3)) == int(x.group(1)) - int(x.group(2)) else x.group(0)), l)
        m = LINHA_TAB.match(l.replace("\t", " "))
        if m:
            grupo, pos, nome, j, v, e, d, gp, gc, p = m.groups()
            if grupo and linhas:   # 1992: o grupo B começa logo depois do A
                res.append(linhas)
                linhas = []
            linhas.append({"posicao": int(pos) if pos else len(linhas) + 1, "nome": nome.strip(" ."), "jogos": int(j),
                           "vitorias": int(v), "empates": int(e), "derrotas": int(d), "gols_pro": int(gp),
                           "gols_contra": int(gc), "pontos": int(p)})
        elif linhas and l.strip() and not re.match(r"^[-_=\s]+$", l):   # (" - - - -": a zona do play-off)
            res.append(linhas)
            linhas = []
    if linhas:
        res.append(linhas)
    return res


def tabela_rsssf(t: str) -> tuple[list[dict], str] | None:
    """A primeira tabela da temporada na RSSSF (a da liga ou a da fase regular)."""
    tbs = tabelas_rsssf(t)
    return (tbs[0], pagina_rsssf(t)[1]) if tbs else None


def sem_cadastro(t: str, tbs: list[dict]) -> None:
    for tb in tbs:
        for x in tb["ativos"]:
            if x["clube"].startswith("?"):
                raise SystemExit(f"{t}: clube da Wikipédia sem cadastro numa tabela da 1ª divisão: {x['clube'][1:]}")


def fora_do_campeonato(tb: dict) -> bool:
    """Tabela de outra competição no mesmo artigo: a 2ª divisão (First Division, Birinci Divizion) e as barragens de
    acesso e rebaixamento ("relegation play-offs", "promotion")."""
    # (o "Relegation playoff" de 1999/2000, no singular, é o grupo de rebaixamento da 1ª divisão; as barragens com a 2ª
    # divisão, "Relegation play-offs", ficam fora)
    return bool(re.search(r"(?i)first division|pirveli|promotion|qualification|relegation play-?offs\b",
                          " / ".join(tb["caminho"] or [])))


def liga_wiki(t: str, W: dict, pts, ocorr: list[str]) -> dict:
    tb = max(W["tbs"], key=lambda tb: len(tb["ativos"]))
    # (o clube com os resultados anulados, fora da tabela: os jogos dele ficam na matriz, sem placar)
    cs = {x["clube"] for x in tb["ativos"]} | ({ANULADOS_CLUBE[t][0]} if t in ANULADOS_CLUBE else set())
    js = []
    for b in W["blocos"]:
        if not b["clubes"] <= cs:
            ocorr.append(f"matriz da Wikipédia com outros clubes, fora do pacote: {sorted(b['clubes'] - cs)}")
            continue
        for j in b["jogos"]:
            nota = j["nota"]
            obs = f"nota da matriz da Wikipédia: {nota}" if nota else None
            if j["wo"]:
                venc = j["m"] if j["gm"] > j["gv"] else j["v"]
                obs = "; ".join(x for x in (f"W.O.: vitória dada ao {venc}, sem gols nas tabelas (\"+:-\" na matriz da "
                                            f"Wikipédia; o 3-0 é o placar do pacote para o W.O.)", obs) if x)
            if j.get("troca"):
                obs = "; ".join(x for x in (obs, j["troca"]) if x)
            js.append({"m": j["m"], "v": j["v"], "nm": j["nm"], "nv": j["nv"], "gm": j["gm"], "gv": j["gv"], "fase": "Liga",
                       "grupo": None, "rodada": None, "data": None, "hora": None, "fonte": "Wikipédia (matriz)",
                       "fonte_id": None, "especial": "awd" if j["wo"] else None, "pen": j["pen"],
                       "campo": (0, 0) if j["wo"] else None, "obs": obs})
    for (t_, m, v), (venc, motivo) in PENALTI_VENCEDOR.items():   # vencedor dos pênaltis trocado na matriz (HUN1-012)
        cand = [j for j in js if t_ == t and (j["m"], j["v"]) == (m, v) and j["gm"] == j["gv"]]
        if t_ == t and len(cand) != 1:
            raise SystemExit(f"{t}: pênaltis sem o jogo: {m} x {v}")
        for j in cand:
            j["pen"], j["pen_venc"] = None, venc
            j["obs"] = "; ".join(x for x in (j["obs"], f"empate; {venc} venceu nos pênaltis: {motivo}") if x)
            ocorr.append(f"{m} x {v}: {venc} venceu nos pênaltis ({motivo})")
    for m, v, motivo in JOGOS_SEM_PONTOS.get(t, []):   # anulados e registrados 0-0 sem pontos, fora da matriz (HUN1-011)
        if any((j["m"], j["v"]) == (m, v) for j in js):
            raise SystemExit(f"{t}: o jogo anulado {m} x {v} já está na matriz")
        js.append({"m": m, "v": v, "nm": m, "nv": v, "gm": 0, "gv": 0, "fase": "Liga", "grupo": None, "rodada": None,
                   "data": None, "hora": None, "fonte": "magyarfutball", "fonte_id": None, "especial": "awd", "pen": None,
                   "campo": None, "obs": motivo})
        ocorr.append(f"{m} x {v}: a matriz da Wikipédia não tem o jogo; entra 0-0 decidido fora de campo, sem pontos ({motivo})")
    if t in VAGA_VENDIDA:   # os jogos do clube que vendeu a vaga, na matriz com o nome do comprador (D-70)
        comprador, vendedor, lista, motivo = VAGA_VENDIDA[t]
        for m, v, gm, gv, data, rodada in lista:
            alvo = (comprador if m == vendedor else m, comprador if v == vendedor else v, gm, gv)
            cand = [j for j in js if (j["m"], j["v"], j["gm"], j["gv"]) == alvo]
            if len(cand) != 1:
                raise SystemExit(f"{t}: jogo do {vendedor} sem um jogo só na matriz: {m} x {v} {gm}-{gv}")
            j = cand[0]
            j["m"], j["v"], j["data"], j["rodada"] = m, v, data, rodada
            j["fonte"] = "Wikipédia (matriz) + transfermarkt"
            j["obs"] = "; ".join(x for x in (j["obs"], motivo) if x)
        ocorr.append(f"os {len(lista)} jogos do {vendedor} (rodadas 1 a 17) estão na matriz com o nome do {comprador}: voltam ao "
                     f"{vendedor} (transfermarkt; D-70); a classificação fica com a linha oficial do {comprador}")
    if t in ANULADOS_CLUBE:   # resultados apagados: o jogo fica, sem placar (n/p), com o placar de campo na observação
        c, motivo = ANULADOS_CLUBE[t]
        anul = [j for j in js if c in (j["m"], j["v"])]
        for j in anul:
            j["obs"] = "; ".join(x for x in (f"jogo anulado ({j['gm']}-{j['gv']}): {motivo}", j["obs"]) if x)
            j["gm"] = j["gv"] = None
            j["especial"], j["campo"] = "n/p", None
        if not anul:   # (a matriz da Wikipédia não tem os jogos dele: os da RSSSF com o placar de campo e "annulled")
            for (m, v), (gm, gv, rod, data, nm, nv) in sorted(anulados_rsssf(t, c, cs).items()):
                j = {"m": m, "v": v, "nm": nm, "nv": nv, "gm": None, "gv": None, "fase": "Liga", "grupo": None,
                     "rodada": rod, "data": data, "hora": None, "fonte": "RSSSF", "fonte_id": None, "especial": "n/p",
                     "pen": None, "campo": None, "obs": f"jogo anulado ({gm}-{gv} em campo, pela RSSSF): {motivo}"}
                js.append(j)
                anul.append(j)
        ocorr.append(f"{len(anul)} jogos do {c} anulados (n/p, sem placar; o de campo na observação): {motivo}")
    for b in W["blocos"]:
        if b["clubes"] <= cs:
            js += [wo_pendente(v, "Liga", None) for v in b.get("vazios", [])]
    e = {"fase": "Liga", "grupo": None, "tb": tb, "rs": None, "jogos": js, "base": [], "sem_jogos": False}
    return {"etapas": [e], "jogos": js, "ordem": None, "formato": "pontos corridos (turno e returno); sem datas (só a matriz "
            "de resultados)", "fonte_ordem": "Wikipédia (ordem oficial)", "numeros": None, "ogol": False}


# fases das temporadas com grupos, pelo título da seção da tabela na Wikipédia: trecho -> (fase, grupo). 1993/94: os
# grupos Leste e Oeste da 1ª fase ("Preliminary stage / Eastern Group") e, depois, o grupo do título ("Championship
# group") e o de rebaixamento ("Relegation group"); 1999/2000: os grupos A e B ("First stage / Group A") e os grupos finais
# ("Championship playoff", "Relegation playoff"); 2000/01 a 2003/04 e 2011/12 a 2013/14: a 1ª fase ("First stage",
# "First phase") e os grupos finais; 2016: os grupos Red e White ("Regular season / Group Red")
FASES_WIKI = [("eastern group", ("Primeira fase", "Leste")), ("western group", ("Primeira fase", "Oeste")),
              ("group a", ("Primeira fase", "A")), ("group b", ("Primeira fase", "B")),
              ("group red", ("Primeira fase", "Vermelho")), ("group white", ("Primeira fase", "Branco")),
              ("championship", ("Grupo do título", None)), ("relegation", ("Grupo de rebaixamento", None)),
              ("first stage", ("Fase regular", None)), ("first phase", ("Fase regular", None)),
              ("first round", ("Fase regular", None)), ("regular season", ("Fase regular", None))]
FASE_NACIONAL: dict[str, list[tuple]] = {}
# link da Wikipédia que, numa temporada, aponta para outro cadastro: (temporada, chave do link) -> chave certa
LINK_TEMPORADA: dict[tuple, str] = {}
# clubes com os jogos trocados na matriz da Wikipédia: temporada -> [(trecho do título da seção, clube, clube, prova)]
TROCA_MATRIZ: dict[str, list[tuple]] = {}
# placar da matriz que não fecha com as tabelas e que uma 3ª fonte resolve: (temporada, mandante, visitante, gols, gols) ->
# (gols, gols, fonte)
CORRIGE_MATRIZ: dict[tuple, tuple] = {}
USADOS_MATRIZ: set = set()
DATAS_FINAL: dict[str, tuple] = {}
# clube com os resultados anulados, nos anos da matriz (antes do ogol): temporada -> (clube, motivo e fonte)
ANULADOS_CLUBE: dict[str, tuple] = {}
VAGA_VENDIDA: dict[str, tuple] = {}
# temporadas com fases que só a matriz da Wikipédia separa (1992 e 1993, antes do ogol): a base é a matriz
MATRIZ_COM_DATAS_OGOL: set = set()
# (2011/12: o grupo do título leva só os jogos da 1ª fase entre os seus 8 clubes, Wikipédia: "The results of the matches
# among these teams will be used as a base ranking"; a tabela dele tem 28 jogos = 14 da 1ª fase + 14)
LEVA_SO_DO_GRUPO: set = {"2011/12"}
# a classificação final com os números das tabelas publicadas da última fase (D-74): 1993/94, em que os grupos finais
# recomeçam do zero (a RSSSF e a Wikipédia dão só os 18 e os 16 jogos deles); 1999/2000 a 2003/04, em que os grupos finais
# começam com a metade dos pontos da 1ª fase (as tabelas publicadas têm só os jogos do grupo e os pontos com o bônus: o
# bônus fica em ajuste_pontos); 2011/12, em que o grupo do título leva só os jogos da 1ª fase entre os seus 8 clubes (a
# tabela de 28 jogos), como a arm-1 em 1992 e 2005. Os eliminados antes (os 4 últimos de 2011/12, que foram para o grupo
# de acesso, fora do escopo) ficam com os jogos da 1ª fase (parecer de 26/12/2026, item 3)
ULTIMA_FASE: dict[str, tuple] = {t: ("Grupo do título", "Grupo de rebaixamento")
                                 for t in ("1993/94", "1999/00", "2000/01", "2001/02", "2002/03", "2003/04")}
ULTIMA_FASE["2011/12"] = ("Grupo do título",)
# temporada em turno único (a matriz da RSSSF põe cada jogo nas duas casas)
TURNO_UNICO: set = {"1991"}
# derrota para os dois (W.O. duplo): 0-3 para cada um, e as tabelas da Wikipédia e da RSSSF contam os 3 gols sofridos (2000/01,
# 2002/03, 2004/05: "Both teams were awarded a 0–3 loss"); em 1994/95 as duas tabelas contam a derrota sem os gols
DOIS_SEM_GOLS: set = {"1994/95"}
# ajuste positivo da tabela que é bônus, não punição: temporada -> o que é
BONUS: dict[str, str] = {}
# punição que a tabela do grupo final desconta do bônus da metade dos pontos (o "adjust_points" já vem com ela): temporada ->
# {clube: (pontos, motivo e fonte)}
PUNICAO_NO_BONUS: dict[str, dict[str, tuple[int, str]]] = {
    "2000/01": {"Tbilisi": (-3, "Wikipédia: \"Merani were docked 3 points due to match fixing accusations for the "
                                       "match against Kolkheti\"; o bônus é 13, a metade de 32 menos 3"),
                "Sioni Bolnisi": (-3, "Wikipédia: \"Sioni were docked 3 points due to match fixing accusations for the match "
                                      "against Gorda\"; o bônus é 10, a metade de 26 menos 3")},
}
# tabela de uma fase que é a de partida, não a final: (temporada, trecho do título da seção)
TABELAS_FORA: set = set()


def tabelas_liga(W: dict) -> list[dict]:
    """Tabelas da 1ª divisão no artigo, sem a de classificação final sem jogos ("Final standings", só jogos e pontos)."""
    return [tb for tb in W["tbs"] if tb["ativos"] and not fora_do_campeonato(tb)
            and not any(t_ == W["t"] and k in " / ".join(tb["caminho"] or []) for t_, k in TABELAS_FORA)
            and not re.search(r"(?i)only_pld_pts\s*=\s*y", str(tb.get("params")))
            and not re.search(r"(?i)^(?!.*group).*final standings|starting table", " / ".join(tb["caminho"] or []))]


# jogos das fichas da Wikipédia ({{football box}}) que entram na edição: temporada -> {trecho do caminho de seções: fase}.
# 2003/04: o desempate pelo título ("Champions playoff", Sioni 0-2 WIT Georgia); 2016: a final do título em dois jogos, o
# playoff de 3º lugar (semifinais em dois jogos e final em jogo único) e as duas barragens de rebaixamento entre clubes da
# 1ª divisão (escopo A, Guilherme, 23/12/2026). As barragens com a 2ª divisão ("Relegation play-offs" de 2000/01 a 2003/04)
# ficam fora
FICHAS_WIKI: dict[str, dict[str, str]] = {
    "2003/04": {"Champions playoff": "Desempate"},
    "2016": {"Bronze play-offs / Semi-finals": "Semifinal do 3º lugar", "Bronze play-offs / Final": "Disputa do 3º lugar",
             "Relegation play-offs": "Desempate do rebaixamento", "Championship final": "Final"},
}
# fases em dois jogos (o agregado decide)
IDA_VOLTA = {"Final", "Semifinal do 3º lugar", "Desempate do rebaixamento"}
ROTULO_FICHA = {"Desempate": "desempate pelo título", "Final": "final do título", "Semifinal do 3º lugar":
                "semifinal do playoff de 3º lugar", "Disputa do 3º lugar": "final do playoff de 3º lugar",
                "Desempate do rebaixamento": "barragem de rebaixamento entre clubes da 1ª divisão"}
MESES_EN = {m: i for i, m in enumerate("january february march april may june july august september october november "
                                       "december".split(), 1)}


def _gols_ficha(s: str) -> list[tuple]:
    """"[[Shota Babunashvili|Babunashvili]] {{goal|29|pen.}}<br/>[[Giorgi Kimadze|Kimadze]] {{goal|65}}" e "{{goal|18||40}}"
    (dois gols): [(jogador, minuto, acréscimo, tipo)]."""
    res = []
    s = re.sub(r"(?i)<br\s*/?>", "\n", s or "")   # (o "<br />" entre os jogadores)
    for m in re.finditer(r"\[\[(?:[^\]|]*\|)?([^\]]+)\]\]\s*((?:\{\{\s*[Gg]oal[^}]*\}\}\s*)+)|([A-ZÀ-Ý][^{}\n<\[]*?)\s*"
                         r"((?:\{\{\s*[Gg]oal[^}]*\}\}\s*)+)", s):
        nome = (m.group(1) or m.group(3) or "").strip()
        for g in re.findall(r"\{\{\s*goal\s*\|([^}]*)\}\}", m.group(2) or m.group(4) or "", re.I):
            ps = [x.strip() for x in g.split("|")]
            k = 0
            while k < len(ps):
                mi = re.match(r"^(\d+)(?:\+(\d+))?$", ps[k])
                if not mi:
                    k += 1
                    continue
                tipo = ps[k + 1].lower() if k + 1 < len(ps) else ""
                res.append((nome, int(mi.group(1)), int(mi.group(2)) if mi.group(2) else None,
                            "penalti" if tipo.startswith("pen") else "contra" if tipo.startswith("o") else "normal"))
                k += 2
    return res


def fichas_wiki(t: str, W: dict, ocorr: list[str]) -> list[dict]:
    """Os jogos das fichas ({{football box}}) das seções de FICHAS_WIKI: data, placar, autores dos gols, estádio, público e
    árbitro; nos dois jogos, o agregado (e os gols fora, 2016) na observação do 2º jogo."""
    txt = W["texto"]
    res = []
    for m in re.finditer(r"\{\{\s*football ?box", txt, flags=re.I):
        cam = " / ".join(W["caminho"](m.start()) or [])
        fase = next((f for k, f in FICHAS_WIKI.get(t, {}).items() if cam.endswith(k)), None)
        if not fase:
            continue
        corpo = txt[m.start() + 2:_fecha(txt, m.start()) - 2]
        p = {}
        for x in re.split(r"\n\s*\|", "\n" + corpo)[1:]:
            k_, _, v_ = x.partition("=")
            p[k_.strip().lower()] = v_.strip()
        a_ = re.search(r"\[\[([^\]|]+)(?:\|([^\]]*))?\]\]", p.get("team1", ""))
        b_ = re.search(r"\[\[([^\]|]+)(?:\|([^\]]*))?\]\]", p.get("team2", ""))
        pl = re.match(r"\s*(\d+)\s*[–-]\s*(\d+)", limpar(p.get("score", "")))
        if not (a_ and b_ and pl):
            raise SystemExit(f"{t}: ficha sem os times ou o placar: {cam}")
        a = W["ident"](a_.group(1), a_.group(2) or a_.group(1))
        b = W["ident"](b_.group(1), b_.group(2) or b_.group(1))
        d1 = re.search(r"start date\s*\|\s*(\d{4})\s*\|\s*(\d{1,2})\s*\|\s*(\d{1,2})", p.get("date", ""), re.I)
        d2 = re.search(r"(\d{1,2})\s+([A-Za-z]+)\s+(\d{4})", limpar(p.get("date", "")))
        data = (f"{d1.group(1)}-{int(d1.group(2)):02d}-{int(d1.group(3)):02d}" if d1 else
                f"{d2.group(3)}-{MESES_EN[d2.group(2).lower()]:02d}-{int(d2.group(1)):02d}"
                if d2 and d2.group(2).lower() in MESES_EN else None)
        hora = re.match(r"\s*(\d{1,2}:\d{2})", p.get("time", ""))
        gm, gv = int(pl.group(1)), int(pl.group(2))
        au = (_gols_ficha(p.get("goals1", "")), _gols_ficha(p.get("goals2", "")))
        if [len(au[0]), len(au[1])] != [gm, gv]:
            ocorr.append(f"{a} x {b} ({data}): os autores dos gols da ficha não fecham com o placar; ficam de fora")
            au = None
        pub = re.sub(r"[^\d]", "", limpar(p.get("attendance", "")))
        res.append({"m": a, "v": b, "nm": a_.group(2) or a_.group(1), "nv": b_.group(2) or b_.group(1), "gm": gm, "gv": gv,
                    "fase": fase, "grupo": None, "rodada": None, "data": data, "hora": hora.group(1) if hora else None,
                    "fonte": "Wikipédia (ficha)", "fonte_id": None, "especial": None, "pen": None,
                    "obs": None, "autores_rs": au, "autores_fonte": "Wikipédia",
                    "estadio": limpar(p.get("stadium", "")).split(",")[0].strip() or None,
                    "publico": int(pub) if pub else None, "arbitro": limpar(p.get("referee", "")) or None})
    # o rótulo de cada jogo e, nos dois jogos, o agregado
    for f in dict.fromkeys(j["fase"] for j in res):
        js = [j for j in res if j["fase"] == f]
        if f not in IDA_VOLTA:
            for j in js:
                j["obs"] = f"{ROTULO_FICHA[f]}, jogo único (Wikipédia, ficha)"
            continue
        pares = defaultdict(list)
        for j in js:
            pares[frozenset((j["m"], j["v"]))].append(j)
        for par, (j1, j2) in sorted(pares.items(), key=lambda x: x[1][0]["data"] or ""):
            j1, j2 = sorted((j1, j2), key=lambda j: j["data"] or "")
            ag = {j1["m"]: j1["gm"] + j2["gv"], j1["v"]: j1["gv"] + j2["gm"]}
            fora = {j1["m"]: j2["gv"], j1["v"]: j1["gv"]}
            c1, c2 = j1["m"], j1["v"]
            if ag[c1] != ag[c2]:
                venc, como = (c1 if ag[c1] > ag[c2] else c2), f"{max(ag.values())}-{min(ag.values())} no agregado"
            else:
                venc = c1 if fora[c1] > fora[c2] else c2
                como = f"{ag[c1]}-{ag[c2]} no agregado, nos gols fora"
            j1["obs"] = f"{ROTULO_FICHA[f]}, 1º jogo (Wikipédia, ficha)"
            j2["obs"] = f"{ROTULO_FICHA[f]}, 2º jogo; {venc} passou ({como}) (Wikipédia, ficha)"
            j2["vence_serie"] = venc
    for j in res:
        ocorr.append(f"{ROTULO_FICHA[j['fase']]}: {j['m']} {j['gm']}-{j['gv']} {j['v']} ({j['data']}; Wikipédia, ficha), na fase "
                     f"\"{j['fase']}\"")
    return res


# temporadas em que os números da classificação somam os play-offs do título e do 3º lugar (D-02: "números = soma de todos
# os jogos da edição"; GEO1-002): 2016. As barragens de rebaixamento ("Desempate do rebaixamento") ficam fora (plano 2.2)
NUMEROS_COM_PLAYOFFS: set = {"2016"}


def ordem_playoffs(t: str, etapas: list[dict], jogos: list[dict], pts) -> tuple[list[str], str]:
    """2016: o campeão e o vice pela final, o 3º e o 4º pela final do playoff de 3º lugar, os eliminados nas semifinais dele
    em 5º e 6º; os outros, que pararam na fase de grupos (as barragens de rebaixamento ficam fora da tabela, plano 2.2), pela
    D-02 (a fase alcançada e, nela, a campanha toda) com a D-247 (pontos por jogo, depois saldo e gols pró por jogo): GEO1-002,
    a ordem pela posição no grupo punha o Dila Gori (17 pontos) abaixo do Locomotive Tbilisi (15)."""
    def serie(f):
        j2 = [j for j in jogos if j["fase"] == f and j.get("vence_serie")]
        return [(j["vence_serie"], j["m"] if j["vence_serie"] == j["v"] else j["v"]) for j in j2]
    (camp, vice), = serie("Final")
    b = [j for j in jogos if j["fase"] == "Disputa do 3º lugar"][0]
    terc = b["m"] if b["gm"] > b["gv"] else b["v"]
    quarto = b["v"] if terc == b["m"] else b["m"]
    semi = [p for _, p in serie("Semifinal do 3º lugar")]
    pos_tb = {x_["clube"]: x_ for e in etapas for x_ in e["tb"]["ativos"]}
    camp_ = calcular([j for j in jogos if not j["fase"].startswith("Desempate")], pts)   # (a campanha toda, sem as barragens)

    def chave(c):
        n_ = camp_[c]
        return ordem_comum.chave_d247({"pontos": n_[6] + n_[7], "jogos": n_[0], "gols_pro": n_[4], "gols_contra": n_[5]}) + (c,)
    topo = [camp, vice, terc, quarto] + sorted(semi, key=chave)
    ordem = topo + sorted((c for c in pos_tb if c not in topo), key=chave)
    return ordem, ("Wikipédia (o campeão e o vice pela final do título, o 3º e o 4º pela final do playoff de 3º lugar, os "
                   "eliminados nas semifinais dele em 5º e 6º; os outros, eliminados na fase de grupos, pelos pontos por jogo, "
                   "depois saldo e gols pró por jogo: D-02 e D-247)")


def mata_mata_wiki(W: dict) -> list[tuple]:
    """Tabela de confrontos de colocação ("|1st place || Time 1 || 4–3 || Time 2 || 3–2 || 1–1"): [(posição, mandante
    do 1º jogo, visitante, gols, gols, gols, gols)]."""
    res = []
    for m in re.finditer(r"^\|\s*(\d+)(?:st|nd|rd|th) place\s*\|\|(.*)$", W["texto"], re.M):
        cel = [c.strip() for c in m.group(2).split("||")]
        alvos = [re.search(r"\[\[([^\]|]+)(?:\|([^\]]*))?\]\]", c) for c in cel]
        pl = [re.match(r"^\s*(\d+)\s*[–-]\s*(\d+)", limpar(c)) for c in cel]
        if len(cel) < 5 or not alvos[0] or not alvos[2] or not pl[3] or not pl[4]:
            continue
        a = W["ident"](alvos[0].group(1), alvos[0].group(2) or alvos[0].group(1))
        b = W["ident"](alvos[2].group(1), alvos[2].group(2) or alvos[2].group(1))
        res.append((int(m.group(1)), a, b, int(pl[3].group(1)), int(pl[3].group(2)), int(pl[4].group(1)), int(pl[4].group(2))))
    return res


def liga_wiki_fases(t: str, W: dict, pts, ocorr: list[str]) -> dict:
    """Temporada com grupos e fase final (1945/46: grupos Leste e Oeste, depois o grupo do título e o de rebaixamento;
    1970: grupos A e B e os confrontos de colocação entre as mesmas posições). Cada tabela, com a sua matriz, é uma fase."""
    etapas, jogos = [], []
    for tb in tabelas_liga(W):
        cam = " / ".join(tb["caminho"] or []).lower()
        fase, grupo = next((fg for k, fg in FASES_WIKI if k in cam), ("Liga", None))
        cs = {x["clube"] for x in tb["ativos"]}
        js = []
        for b in blocos_da(W, cs):
            for j in b["jogos"]:
                js.append({"m": j["m"], "v": j["v"], "nm": j["nm"], "nv": j["nv"], "gm": j["gm"], "gv": j["gv"], "fase": fase,
                           "grupo": grupo, "rodada": None, "data": None, "hora": None, "fonte": "Wikipédia (matriz)",
                           "fonte_id": None, "especial": "awd" if j["wo"] else None, "pen": j["pen"],
                           "campo": (0, 0) if j["wo"] else None,
                           "obs": "; ".join(x for x in (f"nota da matriz da Wikipédia: {j['nota']}" if j["nota"] else "",
                                                        j.get("troca")) if x) or None})
        for b in blocos_da(W, cs):
            js += [wo_pendente(v, fase, grupo) for v in b.get("vazios", [])]
        if t in RETIRADO_WO and not fase.startswith("Grupo d"):
            # o clube retirado com os resultados anulados (linha sem os números): os adversários ganham por W.O. os jogos
            # que a matriz não tem (o vencedor pelas tabelas, em resolver_wo)
            tem_ = {(j["m"], j["v"]) for j in js}
            for x in tb["times"]:
                if x["clube"] in cs or x["clube"].startswith("?"):
                    continue
                for c in sorted(cs):
                    for m_, v_ in ((c, x["clube"]), (x["clube"], c)):
                        if (m_, v_) not in tem_:
                            js.append(wo_pendente({"m": m_, "v": v_, "nm": m_, "nv": v_, "nota": RETIRADO_WO[t]}, fase, grupo))
        if not js:   # (2005, grupo de rebaixamento: os jogos em "{{OneLegResult|time||placar|time}}", sem a matriz)
            txt_ = W["texto"]
            fim_ = re.search(r"\n==[^=]", txt_[tb["inicio"]:])
            trecho_ = txt_[tb["inicio"]:tb["inicio"] + fim_.start()] if fim_ else ""
            for a_, gm_, gv_, b_ in re.findall(r"\{\{\s*OneLegResult\s*\|\s*\[\[([^\]]+)\]\][^|]*\|\|\s*(\d+)\s*[–-]\s*(\d+)\s*"
                                               r"\|\s*\[\[([^\]]+)\]\]", trecho_, flags=re.I):
                (am, nm_), (av, nv_) = (a_.split("|") + [a_])[:2], (b_.split("|") + [b_])[:2]
                js.append({"m": W["ident"](am, nm_), "v": W["ident"](av, nv_), "nm": nm_, "nv": nv_, "gm": int(gm_),
                           "gv": int(gv_), "fase": fase, "grupo": grupo, "rodada": None, "data": None, "hora": None,
                           "fonte": "Wikipédia (resultados)", "fonte_id": None, "especial": None, "pen": None,
                           "campo": None, "obs": None})
            if js:
                ocorr.append(f"{len(js)} jogos da fase {fase} pelos resultados da Wikipédia (\"OneLegResult\"), sem a matriz")
        if not js:
            ocorr.append(f"tabela da fase {fase}{' · ' + grupo if grupo else ''} sem a matriz da Wikipédia")
        # grupo do título e de rebaixamento: a base são os jogos da fase anterior dos seus clubes (a conferência soma os
        # dois quando isso fecha melhor com a tabela: 2001/02)
        # (1945/46: os grupos finais levam só os jogos da 1ª fase entre os clubes do mesmo grupo, 8 + 10 = 18 jogos)
        base = [k for k in jogos if k["fase"] in ("Primeira fase", "Fase regular") and
                ({k["m"], k["v"]} <= cs if t in LEVA_SO_DO_GRUPO or (t, fase) in LEVA_SO_DO_GRUPO else (k["m"] in cs or k["v"] in cs))] \
            if fase.startswith(("Grupo d", "Grupo i")) else []
        etapas.append({"fase": fase, "grupo": grupo, "tb": tb, "rs": None, "jogos": js, "base": base, "sem_jogos": not js})
        jogos += js
    # os dois placares da tabela de confrontos estão do ponto de vista do time 1 (MTK 2-6 Honvéd = 1-3 e 1-3): o 2º jogo, no
    # campo do time 2, é h2-h1 (HUN1-016); as datas da final, pelas fichas do artigo
    for pos, a, b, g1, g2, h1, h2 in mata_mata_wiki(W):
        fase = "Final" if pos == 1 else "Play-off de colocação"
        for m, v, gm, gv, k in ((a, b, g1, g2, 1), (b, a, h2, h1, 2)):
            jogos.append({"m": m, "v": v, "nm": m, "nv": v, "gm": gm, "gv": gv, "fase": fase,
                          "grupo": None if pos == 1 else f"{pos}º lugar", "rodada": None,
                          "data": DATAS_FINAL.get(t, ("", ""))[k - 1] or None if pos == 1 else None, "hora": None,
                          "fonte": "Wikipédia (confrontos)", "fonte_id": None, "especial": None, "pen": None,
                          "obs": f"{'final' if pos == 1 else f'disputa do {pos}º lugar'}, {k}º jogo"})
    if t in FINAL_GRUPOS:
        # 1993: semifinais (1º de um grupo x 2º do outro) e final em jogo único, pelas fichas da Wikipédia (seção
        # "Championship play-offs"); empate, pênaltis. Data e hora do ogol depois, pelo par e pelo placar
        txt = W["texto"]
        i = txt.find("==Championship play-offs==")
        sec = txt[i:txt.find("\n==Season statistics", i)] if i >= 0 else ""
        decisoes = {"Semifinal": [], "Final": []}
        for sub in re.split(r"\n===\s*", sec)[1:]:
            fase = "Final" if sub.lower().startswith("final") else "Semifinal"
            for fb in re.findall(r"\{\{\s*football box(.*?)\n\}\}", sub, flags=re.S | re.I):
                campo = dict((k.strip(), v.strip()) for k, v in re.findall(r"\n\s*\|\s*([a-z0-9_]+)\s*=([^\n]*)", fb))
                a_ = re.search(r"\[\[([^\]|]+)(?:\|([^\]]*))?\]\]", campo.get("team1", ""))
                b_ = re.search(r"\[\[([^\]|]+)(?:\|([^\]]*))?\]\]", campo.get("team2", ""))
                pl = re.match(r"(\d+)\s*[–-]\s*(\d+)", campo.get("score", ""))
                if not (a_ and b_ and pl):
                    raise SystemExit(f"{t}: ficha da fase final sem times ou placar: {campo}")
                a, b = W["ident"](a_.group(1), a_.group(2) or a_.group(1)), W["ident"](b_.group(1), b_.group(2) or b_.group(1))
                gm, gv = int(pl.group(1)), int(pl.group(2))
                pk = re.match(r"(\d+)\s*[–-]\s*(\d+)", campo.get("penaltyscore", ""))
                pen = (int(pk.group(1)), int(pk.group(2))) if pk else None
                if gm == gv and not pen:
                    raise SystemExit(f"{t}: jogo da fase final empatado sem pênaltis: {a} x {b}")
                venc = (a if gm > gv else b) if gm != gv else (a if pen[0] > pen[1] else b)
                data = None
                try:
                    data = datetime.strptime(re.sub(r"\{\{.*?\}\}", "", campo.get("date", "")).strip(), "%d %B %Y").date().isoformat()
                except ValueError:
                    pass
                obs = "jogo único" + ("; prorrogação" if campo.get("aet", "").lower() == "yes" else "")
                jogos.append({"m": a, "v": b, "nm": a_.group(2) or a_.group(1), "nv": b_.group(2) or b_.group(1), "gm": gm, "gv": gv,
                              "fase": fase, "grupo": None, "rodada": None, "data": data, "hora": None,
                              "fonte": "Wikipédia (fichas)", "fonte_id": None, "especial": None, "pen": pen,
                              "pen_venc": venc if pen else None, "obs": obs})
                decisoes[fase].append((venc, b if venc == a else a))
        if len(decisoes["Final"]) != 1 or len(decisoes["Semifinal"]) != 2:
            raise SystemExit(f"{t}: fase final sem as duas semifinais e a final: {decisoes}")
        campeao, vice = decisoes["Final"][0]
        semi = [p for _, p in decisoes["Semifinal"]]
        pos_tb = {x_["clube"]: x_ for e in etapas for x_ in e["tb"]["ativos"]}

        def chave(c):
            x_ = pos_tb[c]
            return (x_["posicao"], -pub_wiki(x_, pts)[6], -(pub_wiki(x_, pts)[4] - pub_wiki(x_, pts)[5]))
        topo = [campeao, vice] + sorted(semi, key=chave)
        ordem = topo + sorted((c for c in pos_tb if c not in topo), key=chave)
        fonte_ordem = ("Wikipédia (o campeão e o vice pela final, os eliminados nas semifinais em 3º e 4º; os outros pela "
                       "posição no grupo, depois pontos e saldo)")
        formato = (f"dois grupos (turno e returno); semifinais entre os dois primeiros de cada grupo e final, em jogo único "
                   "(empate, pênaltis); os números da classificação são os dos grupos")
        return {"etapas": etapas, "jogos": jogos, "ordem": ordem, "formato": formato, "fonte_ordem": fonte_ordem,
                "numeros": None, "ogol": False}
    final = next((tb for tb in W["tbs"] if re.search(r"(?i)final standings", " / ".join(tb["caminho"] or []))), None)
    if final:
        ordem = [x["clube"] for x in final["ativos"] or final["times"]]
        fonte_ordem = "Wikipédia (classificação final, depois dos confrontos de colocação)"
    else:
        ordem = [x["clube"] for nome in ("Grupo do título", "Segunda fase", "Grupo intermediário", "Grupo de rebaixamento")
                 for e in etapas if e["fase"] == nome for x in e["tb"]["ativos"]]
        ordem = list(dict.fromkeys(ordem + [x["clube"] for e in etapas for x in e["tb"]["ativos"]]))
        fonte_ordem = "Wikipédia (grupo do título, depois o de rebaixamento)"
    formato = "fase regular; depois, o grupo do título e o de rebaixamento em turno e returno"
    return {"etapas": etapas, "jogos": jogos, "ordem": ordem, "formato": formato, "fonte_ordem": fonte_ordem,
            "numeros": None, "ogol": False}


# 1993/94 a 1995/96: a 1ª divisão em duas ligas de 10 (IA e IB), cada uma em turno e returno no outono e de novo na
# primavera; os 4 últimos da IA e os 4 primeiros da IB trocam de liga no inverno, e a primavera começa com pontos de bônus
# pelo outono. 1996/97 e 1997/98: IA e IB de 12, em três turnos. As duas ligas são a 1ª divisão (a IB abaixo da IA)
IA_IB: set = set()   # (sem uso no geo-1: o formato IA/IB da srb-1)
# (1993/94: as tabelas da primavera da Wikipédia vêm sem o bônus; a "Final table" dela e a RSSSF o trazem)
BONUS_DA_FINAL: set = set()


def liga_ia_ib(t: str, W: dict, pts, ocorr: list[str]) -> dict:
    """Uma etapa por tabela da IA e da IB: outono (Primeira fase) e primavera (Segunda fase) até 1995/96; depois, a liga
    (Liga) com as duas. Os jogos de cada etapa: as matrizes da mesma seção. A classificação: a IA e depois a IB da última
    fase; os pontos oficiais são os da tabela da primavera (com o bônus do outono)."""
    final = next((tb for tb in W["tbs"] if "Final table" in (tb["caminho"] or [])), None)
    bonus_f = {x["clube"]: x["ajuste"] or 0 for x in final["ativos"]} if final and t in BONUS_DA_FINAL else {}
    etapas, jogos = [], []
    for tb in W["tbs"]:
        cam = tb["caminho"] or []
        liga = next((g for g in ("IA", "IB") if f"{g} league" in cam), None)
        if not liga or not tb["ativos"]:
            continue
        fase = "Primeira fase" if "Autumn" in cam else "Segunda fase" if "Spring" in cam else "Liga"
        grupo = f"Liga {liga}"
        if fase == "Segunda fase" and bonus_f:
            # (e na ordem dos pontos da primavera, sem o bônus: a ordem oficial é a da "Final table", como a da RSSSF)
            for x in tb["ativos"]:
                x["ajuste"] = bonus_f.get(x["clube"], 0)
            ordem_f = [x["clube"] for x in final["ativos"]]
            tb["ativos"].sort(key=lambda x: ordem_f.index(x["clube"]))
            for k, x in enumerate(tb["ativos"], 1):
                x["posicao"] = k
        prefixo = cam[:-1]   # ["Autumn", "IA league"]: as matrizes da mesma seção
        js = []
        for b in W["blocos"]:
            if (b["caminho"] or [])[:len(prefixo)] != prefixo:
                continue
            for j in b["jogos"]:
                js.append({"m": j["m"], "v": j["v"], "nm": j["nm"], "nv": j["nv"], "gm": j["gm"], "gv": j["gv"], "fase": fase,
                           "grupo": grupo, "rodada": None, "data": None, "hora": None, "fonte": "Wikipédia (matriz)",
                           "fonte_id": None, "especial": "awd" if j["wo"] else None, "pen": j["pen"],
                           "campo": (0, 0) if j["wo"] else None,
                           "obs": "; ".join(x for x in (f"nota da matriz da Wikipédia: {j['nota']}" if j["nota"] else "",
                                                        j.get("troca")) if x) or None})
            js += [wo_pendente(v, fase, grupo) for v in b.get("vazios", [])]
        if not js:
            ocorr.append(f"tabela da {grupo} ({fase.lower()}) sem a matriz da Wikipédia")
        etapas.append({"fase": fase, "grupo": grupo, "tb": tb, "rs": None, "jogos": js, "base": [], "sem_jogos": not js,
                       "oficial": fase != "Primeira fase"})
        jogos += js
    ultima = "Segunda fase" if any(e["fase"] == "Segunda fase" for e in etapas) else "Liga"
    if bonus_f:
        ocorr.append("as tabelas da primavera da Wikipédia vêm sem os pontos de bônus do outono e na ordem dos pontos da "
                     "primavera; o bônus e a ordem oficial são os da \"Final table\" do artigo, como na RSSSF (\"Bonus "
                     "Points from fall\")")
    ordem = [x["clube"] for g in ("Liga IA", "Liga IB") for e in etapas if (e["fase"], e["grupo"]) == (ultima, g)
             for x in e["tb"]["ativos"]]
    if ultima == "Segunda fase":
        formato = ("a 1ª divisão em duas ligas de 10 (IA e IB): no outono, turno e returno em cada uma; no inverno, os 4 "
                   "últimos da IA descem para a IB e os 4 primeiros da IB sobem; na primavera, turno e returno de novo, com "
                   "pontos de bônus pelo outono; o campeão é o 1º da IA da primavera")
        fonte_ordem = ("Wikipédia (a IA da primavera e depois a IB; os números somam o outono e a primavera, os pontos são "
                       "os oficiais da primavera, com o bônus)")
    else:
        formato = ("a 1ª divisão em duas ligas de 12 (IA e IB), em três turnos (33 jogos); o campeão é o 1º da IA; os "
                   "últimos da IA e os primeiros da IB trocam de liga para a temporada seguinte")
        fonte_ordem = "Wikipédia (a IA e depois a IB)"
    return {"etapas": etapas, "jogos": jogos, "ordem": ordem, "formato": formato, "fonte_ordem": fonte_ordem,
            "numeros": None, "ogol": False}


# clube que desistiu no meio da temporada, com os resultados anulados (fora das tabelas; o ogol não tem os jogos):
# temporada -> (clube, motivo e fonte)
ANULADOS_OGOL: dict[str, tuple[str, str]] = {}
# clube excluído no meio da temporada, com os jogos depois de uma rodada anulados: temporada -> (clube, última rodada que
# vale, motivo e fonte). Os jogos dele depois dela ficam sem placar (n/p) e os que só a matriz tem não entram
EXCLUIDO_APOS: dict[str, tuple[str, int, str]] = {}
RETIRADO_WO: dict[str, str] = {}
# nota da matriz que diz que o resultado não saiu de campo (não jogado, interrompido, W.O.)
FORA_DE_CAMPO = re.compile(r"(?i)rated with|awarded|walk ?over|forfeit|technical|declared invalid|official (?:home|away) win|not (?:to )?conduct|interrupted|abandon|expell?ed|"
                           r"fail(?:ed|ing)? to appear|did not (?:travel|appear|arrive)|would not travel|refused")


def wo_pendente(v: dict, fase: str, grupo) -> dict:
    """Jogo da matriz com a célula "–" e a nota de resultado dado fora de campo: sem placar até resolver_wo."""
    return {"m": v["m"], "v": v["v"], "nm": v["nm"], "nv": v["nv"], "gm": None, "gv": None, "fase": fase, "grupo": grupo,
            "rodada": None, "data": None, "hora": None, "fonte": "Wikipédia (matriz)", "fonte_id": None, "especial": "awd",
            "pen": None, "campo": None, "obs": f"nota da matriz da Wikipédia: {v['nota']}", "wo_incerto": True}


def resolver_wo(e: dict, pts, ocorr: list[str]) -> None:
    """O vencedor dos W.O. sem placar da matriz, pelas tabelas publicadas (a da Wikipédia e a da RSSSF, quando casou):
    o clube que ainda precisa de uma vitória contra o que ainda precisa de uma derrota. Fica o 3-0 (ou 0-3) sem os gols,
    como os outros W.O.; os que não dá para decidir ficam sem placar (n/p)."""
    pend = [j for j in e["jogos"] if j.get("wo_incerto")]
    if not pend:
        return
    pub = {x["clube"]: pub_wiki(x, pts) for x in e["tb"]["ativos"]}
    base = e["base"] if e.get("base") else []
    if base:   # (os grupos finais que começam do zero ou com a metade dos pontos: as tabelas só contam os jogos do grupo)
        c0 = calcular([j for j in base + e["jogos"] if not j.get("wo_incerto")], pts)
        if any(pub[c][q] < c0[c][q] for c in pub for q in (1, 2, 3)):
            base = []
    mudou = True
    while mudou and pend:
        mudou = False
        calc = calcular([j for j in base + e["jogos"] if not j.get("wo_incerto")], pts)
        falta_v = {c: pub[c][1] - calc[c][1] for c in pub}
        # (o clube retirado, fora da tabela, perde todos)
        falta_d = defaultdict(lambda: 99, {c: pub[c][3] - calc[c][3] for c in pub})
        for j in list(pend):
            a, b = j["m"], j["v"]
            ga = falta_v.get(a, 0) > 0 and falta_d[b] > 0
            gb = falta_v.get(b, 0) > 0 and falta_d[a] > 0
            dois = not ga and not gb and a in pub and b in pub and falta_d[a] > 0 and falta_d[b] > 0
            if ga == gb and not dois:
                continue
            if dois:
                j.update(gm=None, gv=None, dois=True)
                j["obs"] += ("; derrota para os dois (pelas tabelas da Wikipédia e da RSSSF): 0-3 para cada um, com os 3 gols "
                             "sofridos nas tabelas")
            else:
                venc = a if ga else b
                j["gm"], j["gv"] = (3, 0) if ga else (0, 3)
                j["campo"] = (0, 0)
                j["obs"] += (f"; W.O.: vitória dada ao {venc}, pelas tabelas da Wikipédia e da RSSSF (sem os gols; o 3-0 é o "
                             f"placar do pacote para o W.O.)")
            j.pop("wo_incerto")
            pend.remove(j)
            mudou = True
            break
    for j in pend:
        j.pop("wo_incerto")
        j["especial"] = "n/p"
        j["obs"] += "; o vencedor não sai das tabelas: fica sem placar"
    n_ok = sum(1 for j in e["jogos"] if j["fonte"] == "Wikipédia (matriz)" and "W.O.: vitória dada" in (j["obs"] or ""))
    n_dois = sum(1 for j in e["jogos"] if "derrota para os dois (pelas tabelas" in (j["obs"] or ""))
    ocorr.append(f"{n_ok + n_dois + len(pend)} W.O. sem placar na matriz da Wikipédia (\"–\", com a nota de resultado dado "
                 f"fora de campo): {n_ok} com o vencedor pelas tabelas"
                 + (f", {n_dois} com derrota para os dois (" + "; ".join(f"{j['m']} x {j['v']}" for j in e["jogos"]
                                                                       if "derrota para os dois (pelas" in (j["obs"] or ""))
                    + ")" if n_dois else "")
                 + (f", {len(pend)} sem decidir (n/p)" if pend else ""))


def marca_matriz(j: dict, w: dict) -> None:
    """Jogo que entra pela matriz da Wikipédia: a nota dela na observação; W.O. ("+:-", sem os gols nas tabelas) e
    resultado dado fora de campo (pela nota) com a marca "awd"."""
    if w.get("nota"):
        j["obs"] = "; ".join(x for x in (j["obs"], f"nota da matriz da Wikipédia: {w['nota']}") if x)
    if w.get("wo"):
        j["especial"], j["campo"] = "awd", (0, 0)
        venc = j["m"] if j["gm"] > j["gv"] else j["v"]
        j["obs"] += f"; W.O.: vitória dada ao {venc}, sem gols nas tabelas (\"+/-\" na matriz; o 3-0 é o placar do pacote)"
    elif w.get("nota") and FORA_DE_CAMPO.search(w["nota"]):
        j["especial"] = "awd"


def caiu_marca(x: dict) -> bool:
    """A marca de rebaixado na tabela da Wikipédia: "R", "REL" ou junto com outra ("R,X" = caiu e desistiu: 2017/18)."""
    return bool({s.strip() for s in (x["status"] or "").split(",")} & {"R", "REL"}) or x["resultado"] in ("R", "REL")


def blocos_da(W: dict, cs: set) -> list[dict]:
    """Blocos da matriz de uma fase: todos com os clubes dela (a liga de 10 tem dois, rodadas 1-18 e 19-36); aceita um clube
    a menos (clube excluído no meio da temporada só está no primeiro)."""
    return [b for b in W["blocos"] if b["clubes"] <= cs and len(b["clubes"]) >= len(cs) - 1]


def separar(jogos: list[dict], so: set) -> tuple[list[dict], list[dict]]:
    """Fase regular (o primeiro jogo de cada par mandante x visitante, pela data, entre os clubes de `so`) e o resto."""
    vistos, regular, resto = set(), [], []
    for j in sorted(jogos, key=lambda j: (j["data"] or "9999", j["rodada"] or 0)):
        if (j["m"], j["v"]) in vistos or not {j["m"], j["v"]} <= so:
            resto.append(j)
        else:
            vistos.add((j["m"], j["v"]))
            regular.append(j)
    return regular, resto


def liga_ogol(t: str, W: dict, jogos: list[dict], ocorr: list[str]) -> dict:
    tbs = [tb for tb in W["tbs"] if tb["ativos"] and not fora_do_campeonato(tb)]
    sem_cadastro(t, tbs)
    cs_reg = {c for j in jogos if j["regular"] for c in (j["m"], j["v"])}
    maior = max(tbs, key=lambda tb: (len({x["clube"] for x in tb["ativos"]} & cs_reg), len(tb["ativos"])))
    liga = {x["clube"] for x in maior["ativos"]}
    if t in EXCLUIDO_APOS:
        ex_c, ex_r, ex_m = EXCLUIDO_APOS[t]
        ex_js = [j for j in jogos if ex_c in (j["m"], j["v"]) and (j["rodada"] or 99) > ex_r and j["gm"] is not None]
        for j in ex_js:
            j["obs"] = "; ".join(x for x in (j["obs"], f"jogo anulado ({j['gm']}-{j['gv']} em campo): {ex_m}") if x)
            j["gm"] = j["gv"] = None
            j["especial"] = "n/p"
        ocorr.append(f"{len(ex_js)} jogos do {ex_c} depois da {ex_r}ª rodada anulados (n/p, sem placar; o de campo na "
                     f"observação): {ex_m}")
    if t in ANULADOS_OGOL:
        an_c, an_m = ANULADOS_OGOL[t]
        an_js = [j for j in jogos if an_c in (j["m"], j["v"]) and {j["m"], j["v"]} - {an_c} <= liga]
        # (no ogol, os jogos dele vêm todos como "ANU", sem placar, até os que não houve depois da exclusão: ficam os que a
        # RSSSF dá com o placar de campo "[annulled]", com esse placar na observação; os outros saem)
        rs_an = anulados_rsssf(t, an_c, liga | {an_c})
        for j in list(an_js):
            if j["gm"] is None:
                fs = rs_an.pop((j["m"], j["v"]), None)
                if fs is None:
                    an_js.remove(j)
                    jogos.remove(j)
                    ocorr.append(f"{j['m']} x {j['v']} ({j['data']}): \"{j['ogol']['resultado']}\" no ogol, sem o jogo "
                                 f"anulado na RSSSF (não houve: depois da saída do {an_c}): fora do pacote")
                    continue
                j["obs"] = "; ".join(x for x in (j["obs"], f"jogo anulado ({fs[0]}-{fs[1]} em campo, pela RSSSF; no ogol, "
                                                 f"\"{j['ogol']['resultado']}\" sem placar): {an_m}") if x)
            else:
                j["obs"] = "; ".join(x for x in (j["obs"], f"jogo anulado ({j['gm']}-{j['gv']} em campo): {an_m}") if x)
            j["gm"] = j["gv"] = None
            j["especial"] = "n/p"
        if rs_an and t not in ANU_FORA:
            ocorr.append(f"jogos anulados do {an_c} na RSSSF sem o jogo no ogol: {sorted(rs_an)}")
        liga = liga | {an_c}
        ocorr.append(f"{len(an_js)} jogos do {an_c} anulados (n/p, sem placar; o de campo na observação): {an_m}" if an_js else
                     f"{an_c}: {an_m}; o ogol não tem os jogos dele, e ele fica no fim da classificação, sem números")
    fora = [j for j in jogos if not {j["m"], j["v"]} <= liga]
    if fora:
        ocorr.append(f"{len(fora)} jogos do ogol com clube de fora da 1ª divisão (grupo de acesso e rebaixamento ou "
                     f"play-off com a 2ª divisão), fora do pacote; ex.: {fora[0]['m']} x {fora[0]['v']} ({fora[0]['data']})")
    jogos = [j for j in jogos if j not in fora]
    if t in EXCLUI_CLUBE:
        c, motivo = EXCLUI_CLUBE[t]
        ocorr.append(f"{c}: {motivo}; os {sum(1 for j in jogos if c in (j['m'], j['v']))} jogos dele ficam no pacote")
    fixos = [j for j in jogos if j.get("fase_fixa")]   # desempates, fora da fase regular e dos grupos
    if fixos and t in PLAYOFF_EUROPA:   # o play-off pela vaga na Liga Europa (2019/20): fora do campeonato
        ocorr.append(f"{len(fixos)} jogos do play-off pela vaga europeia (entre o play-off e o play-out, depois da liga), fora "
                     f"do pacote: " + "; ".join(f"{j['m']} x {j['v']} ({j['data']})" for j in fixos))
        jogos = [j for j in jogos if j not in fixos]
        fixos = []
    for j in fixos:
        j["fase"] = j["fase_fixa"]
    base_js = [j for j in jogos if not j.get("fase_fixa")]
    grupos_tb = [tb for tb in tbs if tb is not maior and {x["clube"] for x in tb["ativos"]} < liga]
    if not grupos_tb:
        e = {"fase": "Liga", "grupo": None, "tb": maior, "rs": None, "jogos": base_js, "base": [], "sem_jogos": False}
        formato = "pontos corridos (turno e returno)"
        if fixos:
            formato += "; desempate em jogo extra"
        return {"etapas": [e], "jogos": jogos, "ordem": None, "formato": formato,
                "fonte_ordem": "Wikipédia (ordem oficial)", "numeros": None, "ogol": True}
    regular, resto = separar([j for j in base_js if j["regular"]], liga)
    resto += [j for j in base_js if not j["regular"]]
    for j in regular:
        j["fase"] = "Fase regular"
    etapas = [{"fase": "Fase regular", "grupo": None, "tb": maior, "rs": None, "jogos": regular, "base": [],
               "sem_jogos": False}]
    ordem_reg = [x["clube"] for x in maior["ativos"]]
    if t in TRIANGULAR:
        nomes = ["Desempate da final"]
    else:
        nomes = ["Grupo do título", "Grupo de rebaixamento"]
    grupos_tb.sort(key=lambda tb: min(ordem_reg.index(x["clube"]) for x in tb["ativos"]))
    sobra = list(resto)
    for tb, fase in zip(grupos_tb, nomes):
        cs = {x["clube"] for x in tb["ativos"]}
        cand = [j for j in sobra if {j["m"], j["v"]} <= cs]
        js, _ = separar(cand, cs)
        sobra = [j for j in sobra if j not in js]
        for j in js:
            j["fase"] = fase
        # (2009/10: os grupos finais levam só os jogos da fase regular entre os clubes do mesmo grupo)
        base = [j for j in regular if ({j["m"], j["v"]} <= cs if t in LEVA_SO_DO_GRUPO or (t, fase) in LEVA_SO_DO_GRUPO else (j["m"] in cs or j["v"] in cs))]
        etapas.append({"fase": fase, "grupo": None, "tb": tb, "rs": None, "jogos": js, "base": base, "sem_jogos": False})
    if sobra:   # jogos entre clubes da 1ª no grupo de acesso e rebaixamento com a 2ª divisão (fora do escopo)
        ocorr.append(f"{len(sobra)} jogos entre clubes da 1ª divisão fora da fase regular e dos grupos finais (grupo de "
                     f"acesso e rebaixamento com a 2ª divisão), fora do pacote; ex.: {sobra[0]['m']} x {sobra[0]['v']} "
                     f"({sobra[0]['data']})")
        jogos = [j for j in jogos if j not in sobra]
    ordem = [x["clube"] for nome in nomes for e in etapas if e["fase"] == nome for x in e["tb"]["ativos"]]
    ordem += [c for c in ordem_reg if c not in ordem]
    if t in TRIANGULAR:
        formato = "pontos corridos (turno e returno); três clubes empatados no 1º lugar decidiram o título num triangular"
    elif len(grupos_tb) == 2:   # 2006/07 e desde 2015/16: o grupo do título e o de rebaixamento
        turno = "turno e returno" if len(grupos_tb[0]["ativos"]) <= 6 else "turno único"
        formato = (f"fase regular em turno e returno; depois, o grupo do título ({len(grupos_tb[0]['ativos'])} clubes) e o "
                   f"de rebaixamento ({len(grupos_tb[1]['ativos'])} clubes) em {turno}, "
                   + ("com a metade dos pontos da fase regular (arredondada para cima)" if t in METADE else
                      "com os pontos da fase regular"))
    else:
        formato = "fase regular em turno e returno; depois, um grupo final em turno e returno"
    if fixos:
        formato += "; desempate em jogo extra"
    return {"etapas": etapas, "jogos": jogos, "ordem": ordem, "formato": formato,
            "fonte_ordem": "Wikipédia (grupo do título, depois o de rebaixamento, depois a fase regular)", "numeros": None,
            "ogol": True}


# ------------------------------------------------------------------ artilheiros
def artilheiros(ocorr) -> list[dict]:
    """(Sem uso no geo-1: a RSSSF não tem a lista dos artilheiros da liga georgiana, só os de cada temporada na página dela.)"""
    return []


# clube da lista de artilheiros que o cadastro não reconhece sozinho: (temporada, nome) -> chave
CLUBE_ARTILHEIRO: dict[tuple, str] = {}


# ------------------------------------------------------------------ principal
def main() -> None:
    sys.stdout.reconfigure(encoding="utf-8")
    camp_rs = campeoes_rsssf()
    fd = football_data()
    espn = carregar_espn()
    nomes = defaultdict(lambda: defaultdict(set))
    ocorr = defaultdict(list)
    tab = defaultdict(list)
    linhas_rel, criterios = [], {}

    wikis = {t: ler_wiki(t) for t in LIGA}
    MAPA_RU.update(mapa_ru(wikis))
    # clubes da 1ª divisão de cada temporada: só as tabelas dela (não as da 2ª divisão, do grupo intermediário ou dos
    # play-offs do mesmo artigo); "rebaixado" é quem não está na seguinte (AUT1-001)
    clubes_de = {t: {x["clube"] for tb in w["tbs"] if not fora_do_campeonato(tb) for x in tb["times"]}
                 for t, w in wikis.items()}
    ogol = {t: carregar_ogol(t) for t in LIGA + [PROXIMA]
            if t >= OGOL_DESDE and (DADOS / "ogol" / f"geo1_{t.replace('/', '-')}.json").exists()}
    ogol = {t: js for t, js in ogol.items() if js}   # (as edições vazias do ogol: 2000/01 a 2002/03)
    # clube que o ogol junta num código e a Wikipédia separa (Innsbruck, Klagenfurt): o membro da família que está nas
    # tabelas da temporada
    for t, js in ogol.items():
        cs = clubes_de.get(t, set())
        for j in js:
            for k in ("m", "v"):
                if cs and j[k] not in cs:
                    alt = [c for c in clubes.familia(j[k]) if c in cs]
                    if len(alt) == 1:
                        j[k] = alt[0]
    if PROXIMA in ogol:
        clubes_de[PROXIMA] = {c for j in ogol[PROXIMA] for c in (j["m"], j["v"])}
    for t, lista in EXTRAS_OGOL.items():
        for d, m, v, gm, gv, fase, obs, fonte, pen, autores in (lista if t in ogol else []):
            ogol[t].append({"data": d, "hora": None, "m": m, "v": v, "nm": m, "nv": v, "gm": gm, "gv": gv, "rodada": None,
                            "fonte": fonte, "fonte_id": None, "ogol": {"fase": "", "resultado": "", "id": None},
                            "fase": fase, "grupo": None, "especial": None, "obs": obs, "pen": pen, "regular": False,
                            "pen_venc": (m if pen[0] > pen[1] else v) if pen else None, "fase_fixa": fase,
                            "autores_rs": autores, "autores_fonte": "Wikipédia"})

    mapa_espn = votar_espn(ogol, espn)

    for t in LIGA:
        ocorr[t].extend(EXPLICACOES.get(t, []))
        if t in CAMPEAO_DECLARADO:
            ocorr[t].append(CAMPEAO_DECLARADO[t])
        ocorr[t].extend(f"{c}: {m}" for (t_, _), (c, m) in OGOL_CLUBE_ERRADO.items() if t_ == t)
        ocorr[t].extend(OGOL_AVISOS.get(t, []))
        W = wikis[t]
        pts = pontos(t)
        if t in MATRIZ_COM_DATAS_OGOL:
            # fases que o ogol não separa (a rodada recomeça em "R1" na 2ª fase): base na matriz da Wikipédia, que separa as
            # fases; data e hora do ogol, pelo par e pelo placar (um jogo só)
            est = liga_wiki_fases(t, W, pts, ocorr[t])
            usados_og: set = set()
            for j in est["jogos"]:
                cand = [o for o in ogol.get(t, []) if (o["m"], o["v"], o["gm"], o["gv"]) == (j["m"], j["v"], j["gm"], j["gv"])
                        and id(o) not in usados_og]
                if len(cand) == 1:
                    usados_og.add(id(cand[0]))
                    j["data"], j["hora"] = cand[0]["data"], cand[0]["hora"]
                    j["fonte"], j["fonte_id"] = "Wikipédia (matriz) + ogol", cand[0]["fonte_id"]
            sem_d = [j for j in est["jogos"] if not j["data"]]
            if sem_d:
                ocorr[t].append(f"{len(sem_d)} jogos da matriz sem um jogo do ogol com o mesmo par e placar: ficam sem data "
                                f"(ex.: {sem_d[0]['m']} x {sem_d[0]['v']} {sem_d[0]['gm']}-{sem_d[0]['gv']})")
        elif t in ogol:
            # jogos que o ogol não tem e o football-data tem (grupos de classificação de 2016/17): entram pelo football-data
            for x in fd.get(t, []) if t in COMPLETA_FD else []:
                if x["m"] is None or x["v"] is None:
                    continue
                d = date.fromisoformat(x["data"])
                if any((j["m"], j["v"]) == (x["m"], x["v"]) and j["data"] and
                       abs((date.fromisoformat(j["data"]) - d).days) <= 2 for j in ogol[t]):
                    continue
                ogol[t].append({"data": x["data"], "hora": None, "m": x["m"], "v": x["v"], "nm": x["nm"], "nv": x["nv"],
                                "gm": x["gm"], "gv": x["gv"], "rodada": None, "fonte": "football-data", "fonte_id": None,
                                "ogol": {"fase": "", "resultado": "", "id": None}, "fase": "Liga", "grupo": None,
                                "especial": None, "obs": "jogo que o ogol não tem: placar e data do football-data", "pen": None})
                ocorr[t].append(f"{x['m']} x {x['v']} ({x['data']}): o ogol não tem o jogo; entra {x['gm']}-{x['gv']} pelo "
                                f"football-data")
            for j in ogol[t]:
                for lado in ("m", "v"):
                    nomes[j[lado]][f"ogol:{j['n' + lado]}"].add(t)
            est = liga_ogol(t, W, ogol[t], ocorr[t])
        else:
            est = (liga_ia_ib if t in IA_IB else liga_wiki_fases if len(tabelas_liga(W)) > 1 else liga_wiki)(
                t, W, pts, ocorr[t])
        if t in FASE_NACIONAL:   # depois da liga de Budapeste: os jogos da fase nacional, fora da tabela
            est["jogos"] = list(est["jogos"])   # a lista da liga (a da conferência) fica sem eles
            for fase, m, v, gm, gv, obs in FASE_NACIONAL[t]:
                est["jogos"].append({"m": m, "v": v, "nm": m, "nv": v, "gm": gm, "gv": gv, "fase": fase, "grupo": None,
                                     "rodada": None, "data": None, "hora": None, "fonte": "RSSSF", "fonte_id": None,
                                     "especial": None, "pen": None,
                                     "obs": "; ".join(x for x in (obs, "sem data; mando não informado (a ordem é a da "
                                                                       "RSSSF)") if x)})
            # a classificação é só a da liga de Budapeste: os clubes do interior jogaram só a fase nacional, uma fase à parte
            # (D-72, HUN1-013)
            est["formato"] += ("; depois, a fase nacional contra os campeões do interior (RSSSF), uma fase à parte, fora "
                               "dos números da liga")
            est["fonte_ordem"] = "Wikipédia (ordem oficial da liga de Budapeste)"
        if t in DESEMPATE_MATRIZ:   # o jogo de ouro pelo título (antes do ogol): fora da tabela da liga
            est["jogos"] = list(est["jogos"])   # (a lista da liga, a da conferência, fica sem ele)
            for d, m, v, gm, gv, obs, fonte, autores in DESEMPATE_MATRIZ[t]:
                est["jogos"].append({"m": m, "v": v, "nm": m, "nv": v, "gm": gm, "gv": gv, "fase": "Desempate", "grupo": None,
                                     "rodada": None, "data": d, "hora": None, "fonte": fonte, "fonte_id": None,
                                     "especial": None, "pen": None, "obs": obs, "autores_rs": autores,
                                     "autores_fonte": "Wikipédia"})
                ocorr[t].append(f"jogo de ouro pelo título: {m} {gm}-{gv} {v} ({d}; {fonte}), na fase \"Desempate\"")
        if t in FICHAS_WIKI:   # os jogos das fichas da Wikipédia (desempate e play-offs): fora das tabelas dos grupos
            est["jogos"] = list(est["jogos"]) + fichas_wiki(t, W, ocorr[t])
            if any(j["fase"] == "Final" for j in est["jogos"]):
                est["ordem"], est["fonte_ordem"] = ordem_playoffs(t, est["etapas"], est["jogos"], pts)
                est["formato"] = FORMATO_TEXTO.get(t, est["formato"])
        etapas, jogos = est["etapas"], est["jogos"]
        era_ogol = est["ogol"]
        unica = len(etapas) == 1
        # tabela da RSSSF (a página da temporada) para conferir a da Wikipédia, casada pelo nome e, no que sobrar, pelos
        # números; nunca pela posição (CL4-037: em 2019/20 a posição trocava LASK e Red Bull Salzburg)
        # (cada fase com a tabela da RSSSF do mesmo tamanho que casa: os dois grupos; a fase regular, o play-off e o
        # play-out desde 2015/16)
        livres = tabelas_rsssf(t)   # a RSSSF tem a tabela de todas as temporadas (roemhist e as páginas de temporada)
        url_rs = (pagina_rsssf(t) or ("", ""))[1]
        e0_ = max(etapas, key=lambda e: len(e["tb"]["ativos"]), default=None)
        for e_ in sorted(etapas, key=lambda e: -len(e["tb"]["ativos"])):
            if e_["rs"] or e_["sem_jogos"]:
                continue
            faltam = []
            # (as tabelas que casam pelo nome: a de números mais iguais aos da Wikipédia. Nos anos da IA e da IB, o outono e
            # a primavera têm quase os mesmos clubes)
            casadas = []
            for k_, tr in enumerate(livres):
                if len(tr) != len(e_["tb"]["ativos"]):
                    continue
                f_ = []
                ok = casar_tabela.casar(tr, e_["tb"]["ativos"],
                                        lambda n: set(clubes.familia(nome_rs_1(n, t))) if nome_rs_1(n, t) else set(),
                                        lambda x: pub_rs(x)[1:6], lambda y: pub_wiki(y, pts)[1:6], f_)
                if ok:
                    pw_ = {y["clube"]: pub_wiki(y, pts)[1:6] for y in e_["tb"]["ativos"]}
                    casadas.append((-sum(pub_rs(x)[1:6] == pw_.get(x["clube"]) for x in ok), k_, ok))
                faltam = faltam or f_
            if casadas:
                _, k_, ok = min(casadas, key=lambda c_: c_[:2])
                e_["rs"], e_["fonte_rs"] = ok, url_rs
                livres.pop(k_)
            if not e_["rs"] and e_ is e0_:
                ocorr[t].append("tabela da RSSSF sem casar com a da Wikipédia pelo nome nem pelos números (não conferida)"
                                + (f": {', '.join(faltam)}" if faltam else ""))
        mz_w = defaultdict(list)
        pen_w = {}
        for b in W["blocos"]:
            for w in b["jogos"]:
                mz_w[(w["m"], w["v"])].append((w["gm"], w["gv"]))
                if w["pen"]:
                    pen_w[(w["m"], w["v"])] = w["pen"]

        if era_ogol:
            e0 = etapas[0]
            for j in jogos:   # jogo anulado: fica sem placar (n/p), com o de campo na observação
                k_an = (t, j["m"], j["v"], j["data"])
                if k_an in JOGO_ANULADO:
                    j["obs"] = f"jogo anulado ({j['gm']}-{j['gv']} em campo): {JOGO_ANULADO[k_an]}"
                    ocorr[t].append(f"{j['m']} x {j['v']} ({j['data']}): {j['obs']}")
                    j["gm"] = j["gv"] = None
                    j["especial"] = "n/p"
            # ---- decididos fora de campo (sem placar no ogol): placar da matriz da Wikipédia
            nao_jogados = []
            for j in jogos:
                chave_d = (t, j["m"], j["v"], j["data"]) if (t, j["m"], j["v"], j["data"]) in DECIDIDOS else (t, j["m"], j["v"])
                if chave_d in DECIDIDOS and len(chave_d) == 4 and not j.get("especial"):
                    j["gm"], j["gv"], motivo = DECIDIDOS[chave_d]
                    j["especial"], j["obs"] = "awd", f"resultado decidido fora de campo: {motivo}"
                    ocorr[t].append(f"{j['m']} x {j['v']} ({j['data']}): fica {j['gm']}-{j['gv']} ({motivo})")
                    continue
                if j["gm"] is not None or (t, j["m"], j["v"], j["data"]) in MESA or j.get("especial") == "n/p" or j.get("dois"):
                    continue   # (os anulados ficam sem placar)
                if (t, j["m"], j["v"]) in DECIDIDOS:
                    j["gm"], j["gv"], motivo = DECIDIDOS[(t, j["m"], j["v"])]
                    j["especial"], j["obs"] = "awd", f"resultado decidido fora de campo: {motivo}"
                    continue
                # a matriz da fase do jogo (todos os blocos dela: 1-18 e 19-36 na liga de 10), sem o placar dos outros
                # jogos do mesmo par nessa fase
                e_j = next((e for e in etapas if j in e["jogos"]), etapas[0])
                cs_e = {x["clube"] for x in e_j["tb"]["ativos"]}
                cand = [(w["gm"], w["gv"]) for b in blocos_da(W, cs_e) for w in b["jogos"]
                        if (w["m"], w["v"]) == (j["m"], j["v"])] or list(mz_w.get((j["m"], j["v"]), []))
                for k in e_j["jogos"]:
                    if k is not j and (k["m"], k["v"]) == (j["m"], j["v"]) and k["gm"] is not None and (k["gm"], k["gv"]) in cand:
                        cand.remove((k["gm"], k["gv"]))
                if not cand and j["ogol"]["resultado"] == "ANU":   # não jogado e fora das tabelas (2014/15)
                    nao_jogados.append(j)
                    continue
                if not cand and t in WO_DA and WO_DA[t][0] in (j["m"], j["v"]) and j["ogol"]["resultado"] == "DA":
                    # o clube que desistiu no meio da temporada: o jogo dado por 3-0 ao adversário (a matriz tem o par com o
                    # mando invertido, ou não tem o jogo)
                    j["gm"], j["gv"] = (0, 3) if j["m"] == WO_DA[t][0] else (3, 0)
                    j["especial"] = "awd"
                    j["obs"] = f"W.O. (no ogol, \"DA\", sem placar): {WO_DA[t][1]}"
                    ocorr[t].append(f"{j['m']} x {j['v']} ({j['data']}): \"DA\" no ogol; fica {j['gm']}-{j['gv']} (W.O.: "
                                    f"{WO_DA[t][1]})")
                    continue
                if not cand:
                    raise SystemExit(f"{t}: jogo sem placar no ogol ({j['ogol']['resultado']}) e sem a matriz da Wikipédia: "
                                     f"{j['m']} x {j['v']} ({j['data']})")
                j["gm"], j["gv"] = cand[0]
                if j["ogol"]["resultado"] in ("ANU", "DA", "WO"):
                    j["especial"] = "awd"
                    j["obs"] = (f"resultado decidido fora de campo (no ogol: \"{j['ogol']['resultado']}\", sem placar); "
                                f"placar oficial pela matriz da Wikipédia")
                else:   # ("SUSP": o jogo interrompido e terminado depois, 2023; a RSSSF dá o placar, com os autores dos gols)
                    j["obs"] = (f"no ogol, \"{j['ogol']['resultado']}\", sem placar: placar da matriz da Wikipédia"
                                + (" (igual à RSSSF)" if (j["gm"], j["gv"]) in [(x["gm"], x["gv"]) for x in rodadas_rsssf(t)
                                                                               if nome_rs_curto(x["a"], {j["m"], j["v"]}, t) ==
                                                                               {j["m"]} and nome_rs_curto(x["b"], {j["m"], j["v"]}, t) ==
                                                                               {j["v"]}] else ""))
                w_ = next((w for b in blocos_da(W, cs_e) for w in b["jogos"]
                           if (w["m"], w["v"], w["gm"], w["gv"]) == (j["m"], j["v"], j["gm"], j["gv"])), None)
                if w_:   # a nota da matriz e o W.O. sem gols ("+/-")
                    marca_matriz(j, w_)
                ocorr[t].append(f"{j['m']} x {j['v']} ({j['data']}): {j['ogol']['resultado']} no ogol; fica {j['gm']}-{j['gv']} "
                                f"pela matriz da Wikipédia")
            # "DA" no ogol: o W.O. do clube que desistiu ou foi excluído; o jogo não houve, e a data do ogol é a marcada
            # (fica na observação; sem ela, o adversário ficava com dois jogos no mesmo dia: Shirak em 23/04/2021)
            # (só os do clube que saiu: em 2024/25 a RSSSF dá alguns "Technical result" com o placar de campo anulado)
            sem_data_da = [j for j in jogos if j.get("ogol") and j["ogol"].get("resultado") == "DA" and j["data"]
                           and t in WO_DA and WO_DA[t][0] in (j["m"], j["v"])]
            for j in sem_data_da:
                j["obs"] = "; ".join(x for x in (j["obs"], f"não houve jogo: {j['data']} é a data marcada no ogol") if x)
                j["data"] = j["hora"] = None
            if sem_data_da:
                ocorr[t].append(f"{len(sem_data_da)} W.O. (\"DA\" no ogol) sem data: não houve jogo, e a data do ogol (a "
                                f"marcada) fica na observação")
            for j in nao_jogados:   # "ANU" sem o jogo na matriz nem nas tabelas: não houve
                jogos.remove(j)
                for e in etapas:
                    if j in e["jogos"]:
                        e["jogos"].remove(j)
                ocorr[t].append(f"{j['m']} x {j['v']} ({j['data']}, rodada {j['rodada']}): \"ANU\" no ogol, sem o jogo na matriz "
                                f"da Wikipédia e nas tabelas (não jogado nem contado): fora do pacote")
            for j in jogos:
                mesa = MESA.get((t, j["m"], j["v"], j["data"]))
                if mesa:
                    venc, cm, cv, motivo = mesa
                    j["campo"] = (cm, cv)
                    j["gm"], j["gv"] = (3, 0) if venc == j["m"] else (0, 3)
                    j["especial"], j["trocado"] = "awd", True
                    j["obs"] = f"resultado decidido fora de campo: {motivo}"
                    ocorr[t].append(f"{j['m']} x {j['v']} ({j['data']}): fica {j['gm']}-{j['gv']} ({motivo})")
            if t in PENALTIS:
                for j in jogos:
                    if j["gm"] == j["gv"] and (j["m"], j["v"]) in pen_w:
                        j["pen"] = pen_w[(j["m"], j["v"])]
                sem = [j for j in jogos if j["gm"] == j["gv"] and not j["pen"]]
                pk = {x["clube"]: x["pk"][0] or 0 for x in e0["tb"]["ativos"] if x["pk"]}
                feitas = Counter(j["m"] if j["pen"][0] > j["pen"][1] else j["v"] for j in jogos if j["pen"])
                for j in sem:   # o vencedor pela contagem de vitórias nos pênaltis da tabela
                    falta_m, falta_v = pk.get(j["m"], 0) - feitas[j["m"]], pk.get(j["v"], 0) - feitas[j["v"]]
                    if (falta_m, falta_v) in ((1, 0), (0, 1)) and sum(1 for k in sem if j["m"] in (k["m"], k["v"])) == 1:
                        j["pen_venc"] = j["m"] if falta_m else j["v"]
                        j["obs"] = (f"empate; {j['pen_venc']} venceu nos pênaltis (pela contagem da tabela da Wikipédia; o "
                                    f"placar dos pênaltis não está nas fontes)")
                        ocorr[t].append(f"{j['m']} x {j['v']} ({j['data']}): empate sem os pênaltis na matriz da Wikipédia; "
                                        f"{j['pen_venc']} venceu, pela contagem da tabela")
                    else:
                        ocorr[t].append(f"{j['m']} x {j['v']} ({j['data']}): empate sem os pênaltis na matriz da Wikipédia")
            for m, v, fase, motivo in DERROTA_DOIS.get(t, []):
                e_ = next(e for e in etapas if e["fase"] == fase)
                j = {"m": m, "v": v, "nm": m, "nv": v, "gm": None, "gv": None, "fase": fase, "grupo": None, "rodada": None,
                     "data": None, "hora": None, "fonte": "Wikipédia (tabela)", "fonte_id": None, "especial": "awd", "pen": None,
                     "obs": f"derrota para os dois: {motivo}", "dois": True}
                e_["jogos"].append(j)
                jogos.append(j)
                ocorr[t].append(f"{m} x {v}: derrota para os dois ({motivo})")
            mz_reg = defaultdict(list)
            for e in etapas:
                blocos_e = blocos_da(W, {x["clube"] for x in e["tb"]["ativos"]})
                for w in (w for b in blocos_e for w in b["jogos"]):
                    if e is e0:
                        mz_reg[(w["m"], w["v"])].append((w["gm"], w["gv"]))
                    if not (w["nota"] and re.search(r"(?i)awarded|walk ?over|forfeit", w["nota"])) or \
                            (t, w["m"], w["v"]) in AWD_REVOGADO:
                        continue
                    par = [j for j in e["jogos"] if (j["m"], j["v"]) == (w["m"], w["v"])]
                    if any(j["especial"] and (j["gm"], j["gv"]) == (w["gm"], w["gv"]) for j in par):
                        continue   # já resolvido (jogo sem placar no ogol)
                    cand = [j for j in par if not j["especial"]]
                    orig = re.search(r"(?i)original (?:result|score)(?: was)?:?\s*(\d+)\s*[–-]\s*(\d+)", w["nota"])
                    if len(cand) > 1 and orig:   # o jogo do par com o placar de campo da nota
                        cand = [j for j in cand if (j["gm"], j["gv"]) == (int(orig.group(1)), int(orig.group(2)))]
                    if len(cand) != 1:
                        continue
                    j = cand[0]
                    if (j["gm"], j["gv"]) != (w["gm"], w["gv"]):
                        ocorr[t].append(f"{j['m']} x {j['v']} ({j['data']}): fica {w['gm']}-{w['gv']}, decidido fora de campo "
                                        f"(nota da matriz da Wikipédia); o ogol dá {j['gm']}-{j['gv']}")
                    j["gm"], j["gv"], j["especial"] = w["gm"], w["gv"], "awd"
                    j["obs"] = "resultado decidido fora de campo pela federação (nota da matriz da Wikipédia)"
            if not mz_reg:
                mz_reg = mz_w
            # trava (do isr-1): as trocas pela matriz (mando, placar, W.O.) só ficam se melhoram a conferência da temporada
            # inteira com a tabela da Wikipédia (a matriz de três e quatro turnos confunde o casamento jogo a jogo)
            CAMPOS_ = ("m", "v", "nm", "nv", "gm", "gv", "especial", "obs", "campo", "trocado")
            foto_ = [(j, {k: j.get(k) for k in CAMPOS_}) for j in jogos]
            n_oc_ = len(ocorr[t])
            pub_e0_ = {x["clube"]: pub_wiki(x, pts)[:6] for x in e0["tb"]["ativos"]}

            def dist_total_():
                c_ = calcular(e0["jogos"], pts)
                return sum(abs(c_[c][q] - v[q]) for c, v in pub_e0_.items() for q in range(6))
            d_ogol_ = dist_total_()
            # ---- mando trocado pelo ogol (HUN1-007): o jogo do ogol que não está na matriz da Wikipédia e cujo par invertido
            # está, com os mesmos gols de cada clube (ou o mesmo placar escrito), fica com o mando da matriz
            for par in dict.fromkeys(frozenset((j["m"], j["v"])) for j in jogos if j["fonte"] == "ogol"):
                js_par = [j for j in jogos if j["fonte"] == "ogol" and j["fase"] in ("Liga", "Fase regular") and not j["especial"]
                          and frozenset((j["m"], j["v"])) == par and j["gm"] is not None and not j.get("mando_certo")]
                if len(par) != 2 or not js_par:
                    continue
                a_, b_ = sorted(par)
                mz_p = Counter((m, v, gm, gv) for m, v in ((a_, b_), (b_, a_)) for gm, gv in mz_reg.get((m, v), []))
                og_p = Counter((j["m"], j["v"], j["gm"], j["gv"]) for j in js_par)
                if og_p == mz_p or sum(og_p.values()) != sum(mz_p.values()):
                    continue
                for j in js_par:
                    sobra_og, falta_og = og_p - mz_p, mz_p - og_p
                    k = (j["m"], j["v"], j["gm"], j["gv"])
                    if not sobra_og[k]:
                        continue
                    for novo, como in (((j["v"], j["m"], j["gv"], j["gm"]), "mando"),
                                       ((j["v"], j["m"], j["gm"], j["gv"]), "mando e placar")):
                        if falta_og[novo]:
                            og_p[k] -= 1
                            og_p[novo] += 1
                            j["obs"] = "; ".join(x for x in (j["obs"], f"{como} da matriz da Wikipédia (o par invertido, com o "
                                                             f"mesmo placar); o ogol dá {j['m']} {j['gm']}-{j['gv']} {j['v']}") if x)
                            ocorr[t].append(f"{j['m']} x {j['v']} ({j['data']}): fica {novo[0]} {novo[2]}-{novo[3]} {novo[1]} "
                                            f"({como} da matriz da Wikipédia); o ogol dá {j['m']} {j['gm']}-{j['gv']} {j['v']}")
                            j["m"], j["v"], j["gm"], j["gv"] = novo
                            j["nm"], j["nv"] = j["nv"], j["nm"]
                            j["trocado"] = True
                            break
            # ---- RSSSF: tabela e jogos da página da temporada (desde 1998)
            # (os nomes curtos da RSSSF, entre os clubes da temporada: nome_rs_curto; só os de um clube só)
            cs_rs = {x["clube"] for e_ in etapas for x in e_["tb"]["ativos"]}
            rs_jogos = []
            for r in rodadas_rsssf(t):
                a_, b_ = nome_rs_curto(r["a"], cs_rs, t), nome_rs_curto(r["b"], cs_rs, t)
                if len(a_) == 1 and len(b_) == 1:
                    rs_jogos.append({"cm": a_.pop(), "cv": b_.pop(), "gm": r["gm"], "gv": r["gv"], "m": r["a"], "v": r["b"]})
            if rs_jogos:
                pares = Counter((j["m"], j["v"], j["gm"], j["gv"]) for j in jogos)
                iguais = sum(1 for x in rs_jogos if pares[(x["cm"], x["cv"], x["gm"], x["gv"])])
                if iguais < 0.9 * len(rs_jogos):
                    ocorr[t].append(f"jogos da página da RSSSF fora da conferência: só {iguais} de {len(rs_jogos)} batem com o "
                                    f"ogol (a página mistura outras competições ou a leitura falhou)")
                    rs_jogos = []
            # ---- ogol x matriz da Wikipédia: placar diferente; fica a matriz quando fecha melhor com as tabelas ou, empatada,
            # quando o football-data ou a RSSSF concordam com ela
            fd_idx = defaultdict(list)
            for x in fd.get(t, []):
                fd_idx[(x["m"], x["v"])].append((x["gm"], x["gv"]))
            rs_idx = defaultdict(list)
            for x in rs_jogos:
                rs_idx[(x["cm"], x["cv"])].append((x["gm"], x["gv"]))
            pubs = [{x["clube"]: pub_wiki(x, pts)[:6] for x in e0["tb"]["ativos"]}]
            if e0["rs"]:
                pubs.append({x["clube"]: pub_rs(x)[:6] for x in e0["rs"]})

            def distancia(cs, qs=range(6)):
                c_ = calcular(e0["jogos"], pts)
                return sum(abs(c_[c][q] - p_[c][q]) for p_ in pubs for c in cs if c in p_ for q in qs)
            difs = defaultdict(list)
            mudados = []
            for j in jogos:
                pl = mz_reg.get((j["m"], j["v"]))
                if not (j["fase"] in ("Liga", "Fase regular") and j["fonte"] == "ogol" and not j["especial"] and pl
                        and (j["gm"], j["gv"]) not in pl):
                    continue
                if len(pl) == 1:
                    j["_mz"] = pl[0]
                else:   # liga de três turnos (2 jogos do par na matriz): só quando sobra um placar de cada lado
                    og = Counter((k["gm"], k["gv"]) for k in jogos if (k["m"], k["v"]) == (j["m"], j["v"])
                                 and k["fase"] == j["fase"])
                    falta, sobra = Counter(pl) - og, og - Counter(pl)
                    if sum(falta.values()) != 1 or sum(sobra.values()) != 1:
                        continue
                    j["_mz"] = next(iter(falta))
                difs[frozenset((j["m"], j["v"]))].append(j)
            # (duas passadas: a troca de um par pode depender da de outro, como o Partizan com o OFK e com o Radnički Niš
            # em 1999/00)
            for _passada in range(2):
                for par, js in difs.items():
                    for grupo_js in ([js] if len(js) > 1 else []) + [[j] for j in js]:
                        if any(j.get("trocado") for j in grupo_js):
                            continue
                        antes = distancia(tuple(par))
                        antes_res = distancia(tuple(par), (1, 2, 3))
                        velhos = [(j["gm"], j["gv"]) for j in grupo_js]
                        for j in grupo_js:
                            j["gm"], j["gv"] = j["_mz"]
                        d = distancia(tuple(par))
                        # W.O. dos primeiros anos: o ogol dá 3-0 e a matriz o placar de campo; as tabelas contam os gols de campo
                        # e a vitória dada pela federação. Fica o 3-0 (o resultado que vale), com o placar de campo na observação
                        if all(vp in ((3, 0), (0, 3)) for vp in velhos) and antes_res < distancia(tuple(par), (1, 2, 3)):
                            campos = [(j["gm"], j["gv"]) for j in grupo_js]
                            for j, vp, campo in zip(grupo_js, velhos, campos):
                                j["gm"], j["gv"], j["especial"], j["trocado"], j["campo"] = vp[0], vp[1], "awd", True, campo
                            # os gols das tabelas: os de campo (W.O. dos primeiros anos) ou os do 3-0 (placar de campo)
                            com_campo = distancia(tuple(par), (4, 5))
                            for j in grupo_js:
                                j["campo"] = None
                            usa_campo = com_campo < distancia(tuple(par), (4, 5))
                            if not usa_campo:
                                # as tabelas contam os gols do 3-0: é o placar de campo, e a matriz está errada (1960/61
                                # Schwechat 3-0 LASK, 1924/25 Hakoah 3-0 Amateure, pela RSSSF); W.O. assim vai em DECIDIDOS
                                for j, vp, campo in zip(grupo_js, velhos, campos):
                                    j["especial"] = None
                                    j["obs"] = f"placar do ogol, que fecha com as tabelas; a matriz da Wikipédia dá {campo[0]}-{campo[1]}"
                                    ocorr[t].append(f"{j['m']} x {j['v']} ({j['data']}): fica {vp[0]}-{vp[1]} (ogol), que fecha com "
                                                    f"as tabelas; a matriz da Wikipédia dá {campo[0]}-{campo[1]}")
                                continue
                            for j, vp, campo in zip(grupo_js, velhos, campos):
                                j["campo"] = campo
                                j["obs"] = (f"resultado decidido fora de campo ({vp[0]}-{vp[1]} no ogol); placar de campo "
                                            f"{campo[0]}-{campo[1]} pela matriz da Wikipédia, cujos gols as tabelas contam")
                                ocorr[t].append(f"{j['m']} x {j['v']} ({j['data']}): fica {vp[0]}-{vp[1]} (W.O., ogol), que fecha "
                                                f"os resultados com as tabelas; placar de campo {campo[0]}-{campo[1]} pela matriz; "
                                                f"as tabelas contam os gols de campo")
                            continue
                        vts = [[f for f, ok in (("football-data", (j["gm"], j["gv"]) in fd_idx.get((j["m"], j["v"]), [])),
                                                ("RSSSF", (j["gm"], j["gv"]) in rs_idx.get((j["m"], j["v"]), []))) if ok]
                               for j in grupo_js]
                        if d < antes or (d == antes and all(vts)):
                            for j, vp, vt in zip(grupo_js, velhos, vts):
                                j["trocado"] = True
                                art_ = {"football-data": "ao football-data", "RSSSF": "à RSSSF"}
                                txt = f" (igual {' e '.join(art_[f] for f in vt)})" if vt else ""
                                j["obs"] = f"placar da matriz da Wikipédia{txt}; o ogol dá {vp[0]}-{vp[1]}"
                                ocorr[t].append(f"{j['m']} x {j['v']} ({j['data']}): fica {j['gm']}-{j['gv']} pela matriz da "
                                                f"Wikipédia{txt}; o ogol dá {vp[0]}-{vp[1]}"
                                                + (", que fecha pior com as tabelas" if d < antes else ""))
                                mudados.append((j, vp, ocorr[t][-1], bool(vt)))
                        else:
                            for j, vp in zip(grupo_js, velhos):
                                j["gm"], j["gv"] = vp
            # a troca vista par a par depende da ordem (2006/07: o Pandurii 2-0 Gloria Bistrița da matriz só parecia melhor
            # antes de os jogos do Gloria com o Argeș mudarem): volta ao ogol a troca que, com todas feitas, fecha pior
            for j, vp, txt_oc, com_voto in mudados:
                if com_voto:
                    continue
                antes = distancia((j["m"], j["v"]))
                mz_ = (j["gm"], j["gv"])
                j["gm"], j["gv"] = vp
                if distancia((j["m"], j["v"])) < antes:
                    j["trocado"], j["obs"] = False, None
                    ocorr[t].remove(txt_oc)
                else:
                    j["gm"], j["gv"] = mz_
            # ---- W.O. sem os gols (até 2004/05): as tabelas contam a vitória dada pela federação, mas não os gols do 3-0. O
            # ogol dá o placar de campo (0-0, 2-1) ou o 3-0; a matriz da Wikipédia, o 3-0. Fica o 3-0, sem os gols nas
            # tabelas, quando os dois clubes passam a fechar melhor com elas
            for j in jogos:
                if j["fase"] not in ("Liga", "Fase regular") or j.get("campo"):
                    continue
                pl = mz_reg.get((j["m"], j["v"]), [])
                wo = [x for x in pl if x in ((3, 0), (0, 3))]
                if not ((j["especial"] == "awd" and (j["gm"], j["gv"]) in ((3, 0), (0, 3))) or
                        (not j["especial"] and wo and (j["gm"], j["gv"]) not in pl) or
                        (j.get("trocado") and (j["gm"], j["gv"]) in wo)):   # (já com o placar da matriz: 1993/94)
                    continue
                antes = distancia((j["m"], j["v"]))
                velho = (j["gm"], j["gv"], j["especial"], j["obs"])
                if not j["especial"]:
                    j["gm"], j["gv"] = wo[0]
                j["campo"] = (0, 0)
                if distancia((j["m"], j["v"])) < antes:
                    venc = j["m"] if j["gm"] > j["gv"] else j["v"]
                    era = f"; o ogol dá {velho[0]}-{velho[1]}" if not velho[2] else ""
                    j["especial"], j["trocado"] = "awd", True
                    j["obs"] = (f"W.O.: vitória dada ao {venc} ({j['gm']}-{j['gv']} na matriz da Wikipédia), sem os gols nas "
                                f"tabelas da Wikipédia e da RSSSF{era}")
                    ocorr[t].append(f"{j['m']} x {j['v']} ({j['data']}): W.O., fica {j['gm']}-{j['gv']} sem os gols nas tabelas"
                                    + era)
                else:
                    j["gm"], j["gv"], j["especial"], j["obs"] = velho
                    j["campo"] = None
            if dist_total_() >= d_ogol_ and len(ocorr[t]) > n_oc_:
                for j, f_ in foto_:
                    j.update(f_)
                del ocorr[t][n_oc_:]
                ocorr[t].append("as trocas pela matriz da Wikipédia (mando e placar) não melhoram a conferência com a tabela "
                                "dela: ficam os placares do ogol")
            # ---- 2 fontes contra 1: o placar ou o mando que a matriz da Wikipédia e a RSSSF dão juntas no lugar do do ogol,
            # quando não piora a conferência (a troca de mando, ou a dos placares de dois jogos do mesmo par, não muda as
            # tabelas, e a trava acima não a deixa passar sozinha: 2009, com a RSSSF rodada a rodada)
            if rs_idx:
                antes_21 = dist_total_()
                foto_21 = [(j, {k_: j.get(k_) for k_ in CAMPOS_}) for j in jogos]
                txt_21 = []
                for j in jogos:
                    if j["fonte"] != "ogol" or j["especial"] or j.get("trocado") or j["gm"] is None or \
                            j["fase"] not in ("Liga", "Fase regular"):
                        continue
                    mz_j = list(mz_reg.get((j["m"], j["v"]), []))
                    rs_j = rs_idx.get((j["m"], j["v"]), [])
                    if (j["gm"], j["gv"]) in mz_j or (j["gm"], j["gv"]) in rs_j:
                        continue
                    og_par = [k_ for k_ in jogos if (k_["m"], k_["v"]) == (j["m"], j["v"]) and k_["fase"] == j["fase"]]
                    # (1º a troca de MANDO, depois a de placar: datas.corrigir_par, KAZ1-013 e CRO1-005; com o ogol invertendo
                    # o mando dos dois jogos do par, o código trocava os placares entre as datas)
                    og_todos = [k_ for k_ in jogos if frozenset((k_["m"], k_["v"])) == frozenset((j["m"], j["v"]))
                                and k_["fase"] == j["fase"] and k_["fonte"] == "ogol" and k_["gm"] is not None
                                and not k_["especial"]]
                    ref_ = Counter((x_, y_, g1, g2) for x_, y_ in ((j["m"], j["v"]), (j["v"], j["m"]))
                                   for g1, g2 in mz_reg.get((x_, y_), [])) & \
                        Counter((x_, y_, g1, g2) for x_, y_ in ((j["m"], j["v"]), (j["v"], j["m"]))
                                for g1, g2 in rs_idx.get((x_, y_), []))
                    acao_ = dict((id(k_), a_) for k_, a_ in datas_comum.corrigir_par(og_todos, list(ref_.elements())))
                    if acao_.get(id(j)) == "trocar_mando":
                        velho = (j["m"], j["gm"], j["gv"], j["v"])
                        j["m"], j["v"], j["nm"], j["nv"] = j["v"], j["m"], j["nv"], j["nm"]
                        j["gm"], j["gv"] = j["gv"], j["gm"]
                        j["obs"] = "; ".join(x for x in (j["obs"], f"mando da matriz da Wikipédia e da RSSSF (as duas de "
                                                         f"acordo); o ogol dá {velho[0]} {velho[1]}-{velho[2]} "
                                                         f"{velho[3]}") if x)
                        j["trocado"] = True
                        txt_21.append(f"{j['m']} x {j['v']} ({j['data']}): fica {j['m']} {j['gm']}-{j['gv']} {j['v']} "
                                      f"(mando da matriz da Wikipédia e da RSSSF, de acordo); o ogol dá {velho[0]} "
                                      f"{velho[1]}-{velho[2]} {velho[3]}")
                        continue
                    livres = [x for x in mz_j if x in rs_j and not any((k_["gm"], k_["gv"]) == x for k_ in og_par)]
                    if len(og_par) <= len(mz_j) and len(livres) == 1 and acao_.get(id(j)) == "trocar_placar":
                        velho = (j["gm"], j["gv"])
                        j["gm"], j["gv"] = livres[0]
                        j["obs"] = "; ".join(x for x in (j["obs"], f"placar da matriz da Wikipédia e da RSSSF (as duas de "
                                                         f"acordo); o ogol dá {velho[0]}-{velho[1]}") if x)
                        j["trocado"] = True
                        txt_21.append(f"{j['m']} x {j['v']} ({j['data']}): fica {j['gm']}-{j['gv']} pela matriz da Wikipédia "
                                      f"e pela RSSSF (as duas de acordo); o ogol dá {velho[0]}-{velho[1]}")
                        continue
                    # o mando: o ogol com o par duas vezes no mesmo sentido; a matriz e a RSSSF com o outro sentido
                    inv_mz = list(mz_reg.get((j["v"], j["m"]), []))
                    inv_og = [k_ for k_ in jogos if (k_["m"], k_["v"]) == (j["v"], j["m"]) and k_["fase"] == j["fase"]]
                    rs_inv = rs_idx.get((j["v"], j["m"]), [])
                    if len(og_par) > len(mz_j) and len(inv_og) < len(inv_mz):
                        for novo in ((j["gv"], j["gm"]), (j["gm"], j["gv"])):
                            if novo in inv_mz and novo in rs_inv and not any((k_["gm"], k_["gv"]) == novo for k_ in inv_og):
                                velho = (j["m"], j["gm"], j["gv"], j["v"])
                                j["m"], j["v"], j["nm"], j["nv"] = j["v"], j["m"], j["nv"], j["nm"]
                                j["gm"], j["gv"] = novo
                                j["obs"] = "; ".join(x for x in (j["obs"], f"mando da matriz da Wikipédia e da RSSSF (as duas de "
                                                                 f"acordo); o ogol dá {velho[0]} {velho[1]}-{velho[2]} "
                                                                 f"{velho[3]}") if x)
                                j["trocado"] = True
                                txt_21.append(f"{j['m']} x {j['v']} ({j['data']}): fica {j['m']} {novo[0]}-{novo[1]} {j['v']} "
                                              f"(mando da matriz da Wikipédia e da RSSSF, de acordo); o ogol dá {velho[0]} "
                                              f"{velho[1]}-{velho[2]} {velho[3]}")
                                break
                if txt_21 and dist_total_() > antes_21:
                    for j, f_ in foto_21:
                        j.update(f_)
                    ocorr[t].append(f"{len(txt_21)} placares ou mandos da matriz da Wikipédia e da RSSSF (de acordo) no lugar dos "
                                    f"do ogol pioram a conferência com a tabela: ficam os do ogol")
                else:
                    ocorr[t].extend(txt_21)
            # resultado dado fora de campo pelas notas da RSSSF (o rus-1): fica o placar técnico da linha da RSSSF (o que
            # vale), com o de campo na observação; as tabelas contam os gols do placar técnico, ou os de campo quando
            # fecham melhor
            for r in awd_rsssf(t):
                a = nome_rs_curto(r["a"], cs_rs, t)
                b = nome_rs_curto(r["b"], cs_rs, t)
                cand = [j for j in jogos if j["m"] in a and j["v"] in b and j["data"]]
                if len(cand) > 1 and r["data"]:
                    cand = [min(cand, key=lambda j: abs((date.fromisoformat(j["data"]) - date.fromisoformat(r["data"])).days))]
                if len(cand) != 1 and any(j["m"] in a and j["v"] in b and j.get("especial") == "awd" and
                                          (j["gm"], j["gv"]) == (r["gm"], r["gv"]) for j in jogos):
                    continue   # (o W.O. do clube que desistiu, já sem a data: "DA" no ogol, 2014/15)
                if len(cand) != 1:
                    ocorr[t].append(f"nota de resultado dado fora de campo da RSSSF sem um jogo do ogol: {r['a']} x {r['b']} "
                                    f"(rodada {r['rodada']}) [{r['nota']}]")
                    continue
                j = cand[0]
                if (t, j["m"], j["v"]) in AWD_REVOGADO:
                    j["obs"] = "; ".join(x for x in (j["obs"], AWD_REVOGADO[(t, j["m"], j["v"])]) if x)
                    ocorr[t].append(f"{j['m']} x {j['v']} ({j['data']}): fica {j['gm']}-{j['gv']}, o de campo "
                                    f"({AWD_REVOGADO[(t, j['m'], j['v'])]})")
                    continue
                if j.get("dois") or j.get("especial") == "awd" and (j["gm"], j["gv"]) == (r["gm"], r["gv"]):
                    continue   # (já decidido: DECIDIDOS, MESA ou a nota da matriz)
                velho = (j["gm"], j["gv"])
                nota_ = re.sub(r"\s+", " ", r["nota"])[:300]
                j["gm"], j["gv"], j["especial"] = r["gm"], r["gv"], "awd"
                campo_ = r["campo"] or (velho if velho != (r["gm"], r["gv"]) and velho[0] is not None else None)
                if campo_:
                    antes = distancia((j["m"], j["v"]))
                    j["campo"] = campo_
                    if distancia((j["m"], j["v"])) >= antes:
                        j["campo"] = None
                txt_ = (f"resultado dado fora de campo: {r['gm']}-{r['gv']} (RSSSF, rodada {r['rodada']}: \"{nota_}\")"
                        + (f"; em campo {campo_[0]}-{campo_[1]}" if campo_ else "")
                        + ("; as tabelas contam os gols de campo" if j.get("campo") else ""))
                if velho != (r["gm"], r["gv"]):
                    txt_ += f"; o ogol dá {'sem placar' if velho[0] is None else f'{velho[0]}-{velho[1]}'}"
                j["obs"] = "; ".join(x for x in ((j["obs"] if "decidido fora de campo" not in (j["obs"] or "") else None),
                                                 txt_) if x)
                j["trocado"] = True
                ocorr[t].append(f"{j['m']} x {j['v']} ({j['data']}): {txt_}")
            # ---- autores dos gols pelas rodadas da RSSSF (desde 2000): o mesmo par e o mesmo placar, um jogo só de cada lado
            por_par_rs = defaultdict(list)
            for r in rodadas_rsssf(t):
                if r.get("autores") is None:
                    continue
                a_, b_ = nome_rs_curto(r["a"], cs_rs, t), nome_rs_curto(r["b"], cs_rs, t)
                if len(a_) == 1 and len(b_) == 1:
                    por_par_rs[(a_.pop(), b_.pop(), r["gm"], r["gv"])].append(r)
            n_au = 0
            por_par_og = Counter((j["m"], j["v"], j["gm"], j["gv"]) for j in jogos if j["gm"] is not None)
            for j in jogos:
                k_ = (j["m"], j["v"], j["gm"], j["gv"])
                if j["gm"] is None or not j["gm"] + j["gv"] or j.get("especial") or j.get("autores_rs") or \
                        len(por_par_rs.get(k_, [])) != 1 \
                        or por_par_og[k_] != 1:
                    continue
                j["autores_rs"] = por_par_rs[k_][0]["autores"]
                n_au += 1
            if n_au:
                ocorr[t].append(f"autores dos gols pela RSSSF (rodada a rodada) em {n_au} jogos")
            datas_tm_rs(t, jogos, cs_rs, ocorr[t])
            for j in jogos:
                if j.get("data_ano"):
                    quais = f"da rodada {j['rodada']}" if j["rodada"] else "da mesma fase (o ogol não dá a rodada)"
                    ocorr[t].append(f"{j['m']} x {j['v']}: o ogol dá {j['data_ano']} (fora da temporada); fica {j['data']}, o "
                                    f"mesmo dia e mês no ano da temporada (perto dos outros jogos {quais})")
            ano_rs = [j for j in jogos if j.get("data_ogol")]
            if ano_rs:
                ocorr[t].append(f"{len(ano_rs)} datas do ogol com o ano errado, corrigidas pela RSSSF (mesmo dia e mês; ex.: "
                                f"{ano_rs[0]['m']} x {ano_rs[0]['v']}, {ano_rs[0]['data_ogol']} -> {ano_rs[0]['data']})")
            outra = [j for j in jogos if j.get("data_rs")]
            if outra:
                ocorr[t].append(f"{len(outra)} datas do ogol diferentes da RSSSF (ficam as do ogol: a RSSSF às vezes dá a data "
                                f"da rodada; ex.: {outra[0]['m']} x {outra[0]['v']}, ogol {outra[0]['data']}, RSSSF "
                                f"{outra[0]['data_rs']})")
            for x in fd.get(t, []):
                cand = [j for j in jogos if (j["m"], j["v"]) == (x["m"], x["v"]) and j["data"] == x["data"]
                        and j["fonte"] == "ogol" and not j["especial"] and (j["gm"], j["gv"]) != (x["gm"], x["gv"])]
                if len(cand) != 1:
                    continue
                j = cand[0]
                # o par com os mesmos placares nas duas fontes, só em outra data (o ogol trocou as datas): fica o ogol
                par_og = Counter((k["gm"], k["gv"]) for k in jogos if (k["m"], k["v"]) == (j["m"], j["v"]) and k["fase"] == j["fase"])
                par_fd = Counter((y["gm"], y["gv"]) for y in fd.get(t, []) if (y["m"], y["v"]) == (j["m"], j["v"]))
                if par_og == par_fd:
                    continue
                vt = [f for f, ok in (("RSSSF", (x["gm"], x["gv"]) in rs_idx.get((j["m"], j["v"]), [])),
                                      ("matriz da Wikipédia", (x["gm"], x["gv"]) in mz_w.get((j["m"], j["v"]), []))) if ok]
                if vt:
                    velho = (j["gm"], j["gv"])
                    j["gm"], j["gv"] = x["gm"], x["gv"]
                    j["obs"] = f"placar do football-data (igual à {' e à '.join(vt)}); o ogol dá {velho[0]}-{velho[1]}"
                    ocorr[t].append(f"{j['m']} x {j['v']} ({j['data']}): fica {x['gm']}-{x['gv']} pelo football-data (igual à "
                                    f"{' e à '.join(vt)}); o ogol dá {velho[0]}-{velho[1]}")
            novos = []   # (jogo, fase) que entram pela matriz: depois, o teste do W.O. sem os gols
            for e in etapas[1:]:
                cs = {x["clube"] for x in e["tb"]["ativos"]}
                bloco = next((b for b in W["blocos"] if b["clubes"] == cs), None)
                if bloco is None:
                    continue
                tem_e = Counter((j["m"], j["v"]) for j in e["jogos"])
                # turno único (o play-out desde 2020/21: 9 jogos de cada um entre 10): a matriz mostra o jogo nas duas
                # casas; basta o jogo num sentido
                unico = all(pub_wiki(x, pts)[0] == len(cs) - 1 for x in e["tb"]["ativos"])
                tem_par_e = Counter(frozenset((j["m"], j["v"])) for j in e["jogos"])
                for w in bloco["jogos"]:
                    if tem_e[(w["m"], w["v"])]:
                        tem_e[(w["m"], w["v"])] -= 1
                        continue
                    if unico and tem_par_e[frozenset((w["m"], w["v"]))]:
                        continue
                    j = {"m": w["m"], "v": w["v"], "nm": w["nm"], "nv": w["nv"], "gm": w["gm"], "gv": w["gv"], "fase": e["fase"],
                         "grupo": e["grupo"], "rodada": None, "data": None, "hora": None, "fonte": "Wikipédia (matriz)",
                         "fonte_id": None, "especial": None, "pen": None,
                         "obs": "jogo que o ogol não tem: placar da matriz da Wikipédia, sem data"}
                    marca_matriz(j, w)
                    e["jogos"].append(j)
                    jogos.append(j)
                    novos.append((j, e))
                    ocorr[t].append(f"{w['m']} x {w['v']} ({e['fase'].lower()}): o ogol não tem o jogo; entra "
                                    f"{w['gm']}-{w['gv']} pela matriz da Wikipédia, sem data")
            # ---- jogos que faltam no ogol: da matriz da Wikipédia, sem data
            anulados_t = []
            tem = Counter((j["m"], j["v"]) for j in jogos)
            tem_par = Counter(frozenset((j["m"], j["v"])) for j in jogos)
            # (o ogol já tem todos os jogos que a tabela publicada conta: a matriz não acrescenta nada, 2001/02)
            n_tab_ = sum(pub_wiki(x, pts)[0] for x in e0["tb"]["ativos"]) // 2
            completo_ = unica and sum(1 for j in e0["jogos"] if j["especial"] != "n/p") >= n_tab_
            for (m, v), pl in ([] if completo_ else mz_w.items()):
                if not unica or not {m, v} <= {x["clube"] for x in e0["tb"]["ativos"]} | {ANULADOS_OGOL.get(t, ("",))[0]}:
                    continue
                if t in EXCLUI_CLUBE and EXCLUI_CLUBE[t][0] in (m, v):
                    continue
                falta = min(len(pl) - tem[(m, v)], len(pl) + len(mz_w.get((v, m), [])) - tem_par[frozenset((m, v))])
                # a matriz com o mesmo jogo duas vezes (2000/01: Dinamo București 4-5 Foresta Fălticeni em duas linhas):
                # cada par se enfrenta tantas vezes quantas a tabela publicada dá
                n_e0 = len(e0["tb"]["ativos"])
                por_par_esp = sum(pub_wiki(x, pts)[0] for x in e0["tb"]["ativos"]) // 2 / (n_e0 * (n_e0 - 1)) if n_e0 > 1 else 1
                if falta > 0 and len(pl) > por_par_esp and tem[(m, v)] >= por_par_esp:
                    ocorr[t].append(f"{m} x {v}: a matriz da Wikipédia tem o jogo repetido ({', '.join(f'{a}-{b}' for a, b in pl)}); "
                                    f"fica o do ogol")
                    continue
                for gm, gv in (pl[len(pl) - falta:] if falta > 0 else []):
                    w = next((w for b in W["blocos"] for w in b["jogos"]
                              if (w["m"], w["v"], w["gm"], w["gv"]) == (m, v, gm, gv)), None)
                    if t in EXCLUIDO_APOS and EXCLUIDO_APOS[t][0] in (m, v):
                        continue   # (os jogos anulados do excluído que o ogol não tem: fora)
                    if t in ANULADOS_OGOL and ANULADOS_OGOL[t][0] in (m, v):
                        # resultados anulados (o clube desistiu no meio da temporada): o jogo fica sem placar (n/p), com o
                        # de campo na observação, fora das tabelas
                        j = {"m": m, "v": v, "nm": m, "nv": v, "gm": None, "gv": None, "fase": "Liga", "grupo": None,
                             "rodada": None, "data": None, "hora": None, "fonte": "Wikipédia (matriz)", "fonte_id": None,
                             "especial": "n/p", "pen": None,
                             "obs": f"jogo anulado ({gm}-{gv} em campo, pela matriz da Wikipédia; sem data): {ANULADOS_OGOL[t][1]}"}
                        jogos.append(j)
                        if e0["jogos"] is not jogos:
                            e0["jogos"].append(j)
                        anulados_t.append(j)
                        continue
                    # o jogo que o ogol tem sem placar ("ANU", "ADI"): a data e a rodada dele
                    anu = next((o for o in SEM_PLACAR_OGOL.get(t, []) if (o["m"], o["v"]) == (m, v)), None)
                    j = {"m": m, "v": v, "nm": m, "nv": v, "gm": gm, "gv": gv, "fase": "Liga", "grupo": None,
                         "rodada": anu["rodada"] if anu else None, "data": anu["data"] if anu else None, "hora": None,
                         "fonte": "Wikipédia (matriz)" + (" + ogol" if anu else ""),
                         "fonte_id": f"ogol:{anu['id']}" if anu else None, "especial": None, "pen": pen_w.get((m, v)),
                         "obs": (f"no ogol, \"{anu['resultado']}\" sem placar: placar da matriz da Wikipédia (que as tabelas "
                                 f"contam), data e rodada do ogol" if anu else
                                 "jogo que o ogol não tem: placar da matriz da Wikipédia, sem data")}
                    if anu:
                        SEM_PLACAR_OGOL[t].remove(anu)
                        j["especial"] = "awd"   # (sem placar no ogol: o resultado foi dado pela federação)
                    if w:
                        marca_matriz(j, w)
                    jogos.append(j)
                    if e0["jogos"] is not jogos:   # (a lista da fase, que a conferência usa)
                        e0["jogos"].append(j)
                    novos.append((j, e0))
                    ocorr[t].append(f"{m} x {v}: " + (f"no ogol, \"{anu['resultado']}\" sem placar ({anu['data']}); entra "
                                                      f"{gm}-{gv} pela matriz da Wikipédia" if anu else
                                                      f"o ogol não tem o jogo; entra {gm}-{gv} pela matriz da Wikipédia, "
                                                      f"sem data"))
            if anulados_t:
                ocorr[t].append(f"{len(anulados_t)} jogos do {ANULADOS_OGOL[t][0]} anulados (n/p, sem placar; o de campo na "
                                f"observação; o ogol não os tem): {ANULADOS_OGOL[t][1]}")

            def dist_fase(e_, cs_):
                c_ = calcular(e_["base"] + e_["jogos"], pts)
                c_so = calcular(e_["jogos"], pts)
                pub_ = {x["clube"]: pub_wiki(x, pts)[:6] for x in e_["tb"]["ativos"]}
                return min(sum(abs(cc[c][q] - pub_[c][q]) for c in cs_ if c in pub_ for q in range(6)) for cc in (c_, c_so))
            # W.O. que entrou pela matriz com o 3-0 (ou sem placar no ogol): sem os gols, quando fecha melhor com a tabela
            for j, e_ in novos:
                if j["especial"] != "awd" or (j["gm"], j["gv"]) not in ((3, 0), (0, 3)) or j.get("campo"):
                    continue
                antes = dist_fase(e_, (j["m"], j["v"]))
                j["campo"] = (0, 0)
                if dist_fase(e_, (j["m"], j["v"])) < antes:
                    j["obs"] += "; sem os gols nas tabelas da Wikipédia e da RSSSF"
                    ocorr[t].append(f"{j['m']} x {j['v']}: W.O., {j['gm']}-{j['gv']} sem os gols nas tabelas")
                else:
                    j["campo"] = None
            # ---- conferência: matriz da Wikipédia, football-data, RSSSF
            por_par = defaultdict(list)
            for j in jogos:
                # (o play-off do título não está na matriz da liga; os anulados ficam sem placar)
                if not j["fase"].startswith("Play-off") and j["especial"] != "n/p" and not j.get("dois"):
                    por_par[(j["m"], j["v"])].append((j["gm"], j["gv"]))
            dif = [f"{m} x {v}: ogol {', '.join(f'{a}-{b}' for a, b in sorted(por_par[(m, v)]))}; Wikipédia "
                   f"{', '.join(f'{a}-{b}' for a, b in pl)}" for (m, v), pl in mz_w.items()
                   if por_par.get((m, v)) and (sorted(pl) != sorted(por_par[(m, v)]) if unica else
                                               any(x not in por_par[(m, v)] for x in pl))]
            ocorr[t] += [f"placar diferente na matriz da Wikipédia — {d}" for d in dif[:15]]
            if len(dif) > 15:
                ocorr[t].append(f"... e mais {len(dif) - 15} pares com placar diferente na matriz da Wikipédia")
            for fonte, lista in (("football-data", [(x["m"], x["v"], x["data"], x["gm"], x["gv"], x["nm"], x["nv"]) for x in fd.get(t, [])]),
                                 ("RSSSF", [(x["cm"], x["cv"], None, x["gm"], x["gv"], x["m"], x["v"]) for x in rs_jogos])):
                if not lista:
                    continue
                difs_f = []
                for m, v, data, gm, gv, nm, nv in lista:
                    if m is None or v is None:
                        ocorr[t].append(f"nome do {fonte} sem cadastro: {nm} x {nv}")
                        continue
                    if (gm, gv) not in por_par.get((m, v), []) and por_par.get((m, v)):
                        difs_f.append(f"{m} x {v}{(' (' + data + ')') if data else ''}: ogol "
                                      f"{', '.join(f'{a}-{b}' for a, b in por_par[(m, v)])}, {fonte} {gm}-{gv}")
                ocorr[t] += [f"{fonte} — {d}" for d in difs_f[:10]]
                if len(difs_f) > 10:
                    ocorr[t].append(f"... e mais {len(difs_f) - 10} diferenças com o {fonte}")
            # ---- ESPN (gols e cartões) e football-data (hora), casados pelo par e pela data
            usados = set()
            for x in espn.get(t, []):
                m, v = mapa_espn.get(x["mandante_id"]), mapa_espn.get(x["visitante_id"])
                cand = [j for j in jogos if (j["m"], j["v"]) == (m, v) and id(j) not in usados and j["data"]]
                if not cand:
                    continue
                j = min(cand, key=lambda j: abs((date.fromisoformat(j["data"]) - date.fromisoformat(x["data"])).days))
                if abs((date.fromisoformat(j["data"]) - date.fromisoformat(x["data"])).days) > 3:
                    continue
                usados.add(id(j))
                j["espn"] = x
                nomes[m][f"espn:{x['mandante']}"].add(t)
                if (x["gm"], x["gv"]) != (j["gm"], j["gv"]) and not j["especial"]:
                    ocorr[t].append(f"placar diferente na ESPN — {m} x {v} ({j['data']}): {j['gm']}-{j['gv']}, ESPN "
                                    f"{x['gm']}-{x['gv']}")
            for x in fd.get(t, []):
                cand = [j for j in jogos if (j["m"], j["v"]) == (x["m"], x["v"]) and j["data"] == x["data"]]
                if cand:
                    cand[0]["fd"] = x
                    nomes[x["m"]][f"football-data:{x['nm']}"].add(t)

        if not era_ogol:
            casar_rsssf(t, etapas, jogos, pts, ocorr[t])   # rodada, data e o 3º placar (1995/96 a 2002/03)
            casar_cruzada(t, etapas, pts, ocorr[t])   # o 3º placar pelas matrizes da RSSSF (1992 a 1994)
            for e in etapas:
                resolver_wo(e, pts, ocorr[t])
                for j in e["jogos"]:
                    if j.get("dois") and t in DOIS_SEM_GOLS:
                        j["dois_gols"] = False
                        j["obs"] = j["obs"].replace(", com os 3 gols sofridos nas tabelas", ", sem os gols nas tabelas")
        # ---- matriz da Wikipédia (antes do ogol) com o placar invertido num jogo: inverte só quando, com isso, os dois
        # clubes passam a fechar exatamente com as duas tabelas publicadas (a da Wikipédia e a da RSSSF), que concordam
        # entre si; não há outra fonte jogo a jogo (como no tch-1)
        if not era_ogol:
            # derrota para os dois (nota da matriz "lost by both teams", ou a RSSSF): o jogo fica sem placar, com o de campo
            # na observação, e conta uma derrota para cada, sem gols
            for e in etapas:
                for j in e["jogos"]:
                    k_ = (t, j["m"], j["v"])
                    if not (k_ in MATRIZ_DOIS or re.search(r"(?i)lost by both", j["obs"] or "")):
                        continue
                    if j["gm"] is None and k_ not in MATRIZ_DOIS:   # (sem placar: só o da lista, como o abandonado de 1998/99)
                        continue
                    motivo = MATRIZ_DOIS.get(k_) or "nota da matriz da Wikipédia: " + (j["obs"] or "").split(": ", 1)[-1]
                    campo = f" (em campo {j['gm']}-{j['gv']})" if j["gm"] is not None else ""
                    j["obs"] = f"derrota para os dois{campo}: {motivo}"
                    j["gm"] = j["gv"] = None
                    j.update(dois=True, especial="awd", campo=None)
                    ocorr[t].append(f"{j['m']} x {j['v']}: derrota para os dois ({motivo})")
            # W.O. sem os gols: o 3-0 da matriz que as duas tabelas publicadas contam como vitória sem gols (os dois clubes
            # passam a fechar exatamente com elas quando o jogo fica sem os gols)
            for e in etapas:
                if e["sem_jogos"]:
                    continue
                pubs = [{x["clube"]: pub_wiki(x, pts)[:6] for x in e["tb"]["ativos"]}]
                if e["rs"]:
                    pubs.append({x["clube"]: pub_rs(x)[:6] for x in e["rs"]})

                def dist_wo(cs_):
                    c_ = calcular(e["jogos"], pts)
                    return sum(abs(c_[c][q] - p_[c][q]) for p_ in pubs for c in cs_ if c in p_ for q in range(6))
                for j in e["jogos"]:
                    if (j["gm"], j["gv"]) not in ((3, 0), (0, 3)) or j["especial"] or not dist_wo((j["m"], j["v"])):
                        continue
                    j["campo"] = (0, 0)
                    if dist_wo((j["m"], j["v"])) == 0:
                        venc = j["m"] if j["gm"] else j["v"]
                        j["especial"] = "awd"
                        j["obs"] = "; ".join(x for x in (j["obs"], f"W.O.: vitória dada ao {venc}, sem gols nas tabelas da "
                                                         f"Wikipédia{' e da RSSSF' if e['rs'] else ''} (o 3-0 é o placar "
                                                         f"do pacote para o W.O.)") if x)
                        ocorr[t].append(f"{j['m']} {j['gm']}-{j['gv']} {j['v']}: W.O. (as tabelas contam a vitória sem os "
                                        f"gols)")
                    else:
                        j["campo"] = None
            for e in etapas:
                if not e["rs"] or e["sem_jogos"]:
                    continue
                pubs = [{x["clube"]: pub_wiki(x, pts)[:6] for x in e["tb"]["ativos"]},
                        {x["clube"]: pub_rs(x)[:6] for x in e["rs"]}]

                def dist_inv(cs_):
                    c_ = calcular(e["jogos"], pts)
                    return sum(abs(c_[c][q] - p_[c][q]) for p_ in pubs for c in cs_ if c in p_ for q in range(6))
                for j in e["jogos"]:
                    if j["gm"] == j["gv"] or j["especial"] or not dist_inv((j["m"], j["v"])):
                        continue
                    j["gm"], j["gv"] = j["gv"], j["gm"]
                    if dist_inv((j["m"], j["v"])) == 0:
                        j["obs"] = "; ".join(x for x in (j["obs"], f"placar invertido: a matriz da Wikipédia dá {j['gv']}-{j['gm']}, "
                                                         f"que não fecha com as tabelas da Wikipédia e da RSSSF") if x)
                        ocorr[t].append(f"{j['m']} x {j['v']}: fica {j['gm']}-{j['gv']}; a matriz da Wikipédia dá "
                                        f"{j['gv']}-{j['gm']} (invertido), que não fecha com as tabelas")
                    else:
                        j["gm"], j["gv"] = j["gv"], j["gm"]

        # ---- W.O. pela nota da matriz da Wikipédia sem a marca "awd" ("Match awarded.", "Match awarded after a withdrawal
        # of Liakhvi.": 21 jogos de 1990 a 1996/97; parecer de 26/12/2026, item 4): fora_de_campo.ler em todo jogo com a
        # nota; o placar fica o da matriz (o oficial, que as tabelas contam), e o de campo, quando a nota o dá, na observação
        n_wo_nota = 0
        for j in jogos:
            if j.get("especial") or j.get("dois") or j["gm"] is None:
                continue
            nota_m = re.search(r"nota da matriz da Wikipédia: (.*?)(?:; |$)", j["obs"] or "")
            r_fc = fora_de_campo.ler(nota_m.group(1)) if nota_m else None
            if not r_fc:
                continue
            if r_fc["tipo"] != "awd":
                ocorr[t].append(f"{j['m']} x {j['v']}: nota da matriz de {r_fc['tipo']} sem tratar ({r_fc['texto']})")
                continue
            if r_fc["placar_oficial"] and r_fc["placar_oficial"] != (j["gm"], j["gv"]):
                ocorr[t].append(f"{j['m']} x {j['v']}: a nota dá {r_fc['placar_oficial']} e a matriz {j['gm']}-{j['gv']}")
            venc_ = j["m"] if j["gm"] > j["gv"] else j["v"] if j["gv"] > j["gm"] else None
            j["especial"] = "awd"
            j["obs"] = "; ".join(x for x in (j["obs"], fora_de_campo.observacao(r_fc, "nota da matriz da Wikipédia", venc_))
                                 if x)
            n_wo_nota += 1
        if n_wo_nota:
            ocorr[t].append(f"{n_wo_nota} W.O. pela nota da matriz da Wikipédia (\"Match awarded\"): marca \"awd\", com o placar "
                            f"da matriz, que as tabelas contam")
        if not era_ogol and t in MANDO_RU:   # o mando de 1990 a 1993/94: RSSSF + Wikipédia ru contra a en (GEO1-003)
            mando_ru(t, etapas, MAPA_RU, ocorr[t])

        # ---- tabelas publicadas x jogos, fase a fase
        conferidas = divergentes = 0
        ajuste: dict[str, int] = {}
        punicao: dict[str, int] = {}   # só a da fase regular; nos grupos finais o ajuste é a divisão dos pontos ao meio
        bonus: dict[str, int] = {}     # pontos levados da 1ª fase para a 2ª (2000/01)
        publicados: dict[str, list[int]] = {}
        publicados_liga: dict[str, list[int]] = {}
        for e in etapas:
            tb = e["tb"]
            for x in tb["ativos"]:
                nomes[x["clube"]][f"wikipedia:{x['nome']}"].add(t)
                NOME_TABELA[x["clube"]].setdefault(t, x["nome"])
                if x["ajuste"] and EXCLUIDO.get(t, ("",))[0] != x["clube"]:   # (o excluído com os jogos anulados: sem ajuste)
                    ajuste[x["clube"]] = x["ajuste"]
                    if t in BONUS and x["ajuste"] > 0:
                        bonus[x["clube"]] = x["ajuste"]
                    # (nos grupos finais, a tabela leva os pontos da fase regular: a punição dela é a total, 2016/17)
                    elif ((not e["fase"].startswith("Grupo") or t not in METADE) and (t, x["clube"]) not in PONTOS_OFICIAIS
                          and (t, x["clube"]) not in PUNICAO_DEVOLVIDA):
                        punicao[x["clube"]] = x["ajuste"]
            for x in e["rs"] or []:
                if x.get("casado_por", "nome") in casar_tabela.APELIDO_OK:   # nome sem casar de fato não vira apelido
                    nomes[x["clube"]][f"rsssf:{x['nome']}"].add(t)
            rot = f" (grupo {e['grupo']})" if e["grupo"] else ""
            if e["sem_jogos"] or est["numeros"] == "publicados":
                for x in tb["ativos"]:
                    publicados[x["clube"]] = pub_wiki(x, pts)[:6]
            if e["sem_jogos"]:
                for x in tb["ativos"]:
                    tab["tabelas_publicadas"].append({
                        "temporada": t, "fase": e["fase"], "grupo": e["grupo"], "posicao": x["posicao"], "nome_fonte": x["nome"],
                        "clube": clubes.exibicao(x["clube"]), **dict(zip(("jogos", "vitorias", "empates", "derrotas", "gols_pro",
                                                                         "gols_contra", "pontos"), pub_wiki(x, pts))),
                        "fonte": e.get("fonte_tb") or url_wiki(t)})
                continue
            so = calcular(e["jogos"], pts)
            if e["base"]:
                com = calcular(e["base"] + e["jogos"], pts)

                def dist(c_):
                    return sum(abs(c_[x["clube"]][q] - pub_wiki(x, pts)[q]) for x in tb["ativos"] for q in range(1, 6))
                e["acumula"] = dist(com) <= dist(so)
                calc = com if e["acumula"] else so
            else:
                calc = so
            e["_calc"] = calc
            aj_tb = {x["clube"]: x["ajuste"] or 0 for x in tb["ativos"]}
            erros = {}
            for fonte, url, linhas, f_pub in (("Wikipédia", url_wiki(t), tb["ativos"], lambda x: pub_wiki(x, pts)),
                                              ("RSSSF", e.get("fonte_rs") or (pagina_rsssf(t) or ("", ""))[1], e["rs"] or [],
                                               pub_rs)):
                if not linhas:
                    continue
                erro = []
                for x in linhas:
                    c = calc.get(x["clube"])
                    pub = f_pub(x)
                    meu = (c[:6] + [c[6] + c[7] + aj_tb.get(x["clube"], 0)]) if c else None
                    if pub != meu:
                        erro.append((x["clube"], pub, meu))
                    tab["tabelas_publicadas"].append({
                        "temporada": t, "fase": e["fase"], "grupo": e["grupo"], "posicao": x["posicao"], "nome_fonte": x["nome"],
                        "clube": clubes.exibicao(x["clube"]), "jogos": pub[0], "vitorias": pub[1], "empates": pub[2],
                        "derrotas": pub[3], "gols_pro": pub[4], "gols_contra": pub[5], "pontos": pub[6], "fonte": url})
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
            if not era_ogol and (len(etapas) == 1 or t in FINAL_GRUPOS or all(e_["fase"] == "Liga" for e_ in etapas)):
                for x in tb["ativos"]:
                    y = next((y for y in e["rs"] or [] if y["clube"] == x["clube"]), None)
                    pub = pub_wiki(x, pts)[:6]
                    c_ = calc.get(x["clube"])
                    if (y is None or pub_rs(y)[:6] == pub) and (c_ is None or pub != c_[:6]):
                        publicados_liga[x["clube"]] = pub
                if publicados_liga:
                    ocorr[t].append(f"os jogos da matriz não fecham com as tabelas publicadas em {len(publicados_liga)} clubes: a "
                                    f"classificação final fica com os números publicados (observação na linha)")
            ordem_tb = [x["clube"] for x in tb["ativos"]]
            crits = ("saldo", "confronto", "vitorias")
            so_tb = {c: calc[c] for c in ordem_tb}
            aj_tb = {x["clube"]: x["ajuste"] or 0 for x in tb["ativos"]}
            tent = {cr: ordenar(so_tb, aj_tb, cr, (e["base"] + e["jogos"]) if e.get("acumula") else e["jogos"], pts)
                    for cr in crits}
            ok = [cr for cr, o in tent.items() if o == ordem_tb]
            cr = ok[0] if ok else min(tent, key=lambda q: sum(a != b for a, b in zip(tent[q], ordem_tb)))
            if not ok:
                d_ = [c for c, d in zip(ordem_tb, tent[cr]) if c != d]
                ocorr[t].append(f"nenhum critério calculado reproduz a ordem oficial{rot}; o mais próximo ({cr}) difere em "
                                f"{len(d_)} posições (ex.: {d_[:2]})")
            criterios[(t, id(e))] = (cr, bool(ok))
            e["criterio"] = cr
            n_esp = None if e.get("acumula") else sum(pub_wiki(x, pts)[0] for x in tb["ativos"]) // 2   # pela tabela publicada
            n_jogos = sum(1 for j in e["jogos"] if j["especial"] != "n/p")   # (sem os anulados)
            if n_esp is not None and n_jogos != n_esp:
                ocorr[t].append(f"{len(e['jogos'])} jogos{rot} para {len(tb['ativos'])} clubes (esperados {n_esp})")

        # ---- classificação final
        ordem = list(est["ordem"] or [x["clube"] for x in etapas[0]["tb"]["ativos"]])
        # o vencedor do jogo extra pelo título fica à frente (a tabela da Wikipédia de 1970/71 põe o Basel em 1º)
        # (2008: o jogo de ouro empatado, decidido nos pênaltis)
        fin_ = sorted((j for j in jogos if j["fase"] in ("Desempate", "Desempate da final") and j["gm"] is not None
                       and (j["gm"] != j["gv"] or j.get("pen_venc"))),
                      key=lambda j: j["data"] or "")
        if fin_ and t not in TRIANGULAR:
            u = fin_[-1]
            venc_ = u.get("pen_venc") if u["gm"] == u["gv"] else (u["m"] if u["gm"] > u["gv"] else u["v"])
            venc, perd = venc_, (u["v"] if venc_ == u["m"] else u["m"])
            if venc in ordem and perd in ordem and ordem.index(perd) < ordem.index(venc):
                i, k = ordem.index(perd), ordem.index(venc)
                ordem[i], ordem[k] = venc, perd
        # play-off do título (1982-1990): o campeão (o da lista da RSSSF, conferido com a final) e o vice (o outro finalista)
        # em 1º e 2º; os outros pela ordem da liga
        if t in PLAYOFF:
            finais_p = [j for j in jogos if j["fase"] == "Play-off · Final"]
            camp_p = clubes.esd(camp_rs.get(t, "")) if camp_rs.get(t) else None
            par = {c for j in finais_p for c in (j["m"], j["v"])}
            if camp_p not in par or len(par) != 2:
                raise SystemExit(f"{t}: campeão da RSSSF ({camp_p}) fora da final do play-off ({sorted(par)})")
            vice_p = next(iter(par - {camp_p}))
            ordem = [camp_p, vice_p] + [c for c in ordem if c not in par]
            ocorr[t].append(f"play-off do título: {camp_p} campeão e {vice_p} vice (a liga: {etapas[0]['tb']['ativos'][0]['clube']} "
                            f"em 1º); a classificação traz os dois em 1º e 2º, depois a ordem da liga")
        # (os jogos do play-off ficam fora dos números da classificação: são os da liga)
        todos = [j for j in jogos if not j["fase"].startswith(("Desempate", "Play-off", "Final", "Disputa", "Semifinal"))]
        if t in NUMEROS_COM_PLAYOFFS:   # (D-02: a soma de todos os jogos da edição, menos as barragens; GEO1-002)
            todos = [j for j in jogos if not j["fase"].startswith("Desempate")]
            ocorr[t].append("os números da classificação somam os jogos da fase de grupos, da final do título e do playoff de "
                            "3º lugar (D-02); as barragens de rebaixamento ficam fora (plano 2.2)")
        if t in ULTIMA_FASE:   # a tabela publicada da última fase (D-74); os eliminados antes, com os jogos da 1ª fase
            numeros = calcular([j for j in todos if j["fase"] in ("Primeira fase", "Fase regular")], pts)
            for e in etapas:
                if e["fase"] in ULTIMA_FASE[t]:
                    rs_e = {y["clube"]: pub_rs(y) for y in e["rs"] or []}
                    for x in e["tb"]["ativos"]:
                        q = pub_wiki(x, pts)
                        c_ = (e.get("_calc") or {}).get(x["clube"])
                        y_ = rs_e.get(x["clube"])
                        if c_ and q[:6] != c_[:6] and y_ and y_[:6] == c_[:6]:
                            # (a linha da Wikipédia não fecha com os jogos e a da RSSSF fecha: a da RSSSF; 2011/12, o
                            # Kolkheti-1913 Poti, 8 vitórias e não 7)
                            q = y_
                            ocorr[t].append(f"{x['clube']}: a classificação final traz os números da tabela da RSSSF "
                                            f"({e['fase'].lower()}), que fecha com os jogos; a da Wikipédia não fecha")
                        numeros[x["clube"]] = list(q[:6]) + [pts[0] * q[1] + pts[1] * q[2] + pts[2] * q[3], 0]
            ocorr[t].append(f"a classificação final traz os números das tabelas publicadas ({', '.join(ULTIMA_FASE[t]).lower()}), "
                            f"não a soma dos jogos (D-74)" + ("; o bônus da metade dos pontos da 1ª fase fica em ajuste_pontos"
                                                             if t in METADE else ""))
        elif est["numeros"] == "publicados":   # tabelas sem os jogos: o grupo pela tabela, mais o mata-mata
            numeros = defaultdict(lambda: [0] * 8)
            ko = calcular(todos, pts)
            for c in set(publicados) | set(ko):
                q = publicados.get(c, [0] * 6)
                k_ = ko.get(c, [0] * 8)
                numeros[c] = [q[i] + k_[i] for i in range(6)] + [pts[0] * q[1] + pts[1] * q[2] + pts[2] * q[3] + k_[6], 0]
        else:
            numeros = calcular(todos, pts)
        # pontos oficiais dos grupos finais (acumulados ou com o ponto de partida): o ajuste é a diferença
        oficial = {x["clube"]: pub_wiki(x, pts)[6] for e in etapas
                   if e["fase"].startswith(("Grupo d", "Grupo i")) or e.get("oficial")
                   for x in e["tb"]["ativos"]}
        prox = LIGA[LIGA.index(t) + 1] if t != LIGA[-1] else PROXIMA
        if t in REBAIXADOS_PELA_MARCA:
            prox = "-"
        if t in ANULADOS_CLUBE and ANULADOS_CLUBE[t][0] not in ordem:   # (a matriz, antes do ogol: no fim, sem números)
            ordem.append(ANULADOS_CLUBE[t][0])
        if t in ANULADOS_OGOL and ANULADOS_OGOL[t][0] not in ordem:   # o clube dos jogos anulados, no fim, sem números
            ordem.append(ANULADOS_OGOL[t][0])
        retirados = []
        if t in RETIRADO_WO:   # o clube retirado (só com as derrotas por W.O.), no fim, sem números
            retirados = sorted({c for j in jogos for c in (j["m"], j["v"])} - set(ordem))
            ordem += retirados
        for c, (pos_, motivo) in POSICAO_OFICIAL.get(t, {}).items():   # posição oficial fora da ordem da tabela
            ordem.remove(c)
            ordem.insert(pos_ - 1, c)
            ocorr[t].append(f"{c} em {pos_}º: {motivo}")
        if prox not in clubes_de:   # a temporada seguinte ainda não tem jogos (2027): a marca da Wikipédia
            rebaixados = {x["clube"] for e in etapas for x in e["tb"]["ativos"]
                          if caiu_marca(x)}
            rebaixados |= REBAIXADOS_SEM_SEGUINTE.get(t, (set(), ""))[0]
            for c in sorted(rebaixados):
                if (t, c) in NAO_REBAIXADOS:
                    rebaixados.discard(c)
                    ocorr[t].append(f"{c} marcado como rebaixado na Wikipédia, mas não caiu: {NAO_REBAIXADOS[(t, c)]}")
        else:
            rebaixados = set()
            da_liga_t = {x["clube"] for e in etapas for x in e["tb"]["ativos"]}
            for c in ordem:
                if c not in clubes_de[prox] and c in da_liga_t:   # os clubes da fase nacional não eram da liga
                    if (t, c) in NAO_REBAIXADOS:
                        ocorr[t].append(f"{c} não está na temporada seguinte, mas não caiu: {NAO_REBAIXADOS[(t, c)]}")
                    else:
                        rebaixados.add(c)
            # na 1ª fase dos anos com grupos, "R" é a vaga no grupo de rebaixamento: aí só os grupos contam
            com_grupo = [e for e in etapas if e["fase"].startswith("Grupo")] or etapas
            marca_w = {x["clube"] for e in com_grupo for x in e["tb"]["ativos"]
                       if caiu_marca(x)}
            if marca_w and marca_w != rebaixados:
                ocorr[t].append(f"rebaixados ({', '.join(sorted(rebaixados)) or '—'}) diferentes da marca da Wikipédia "
                                f"({', '.join(sorted(marca_w))})")
            # trava da D-18 (parecer de 26/12/2026, item 1): só a zona de queda é rebaixamento. Quem não está na seguinte sem
            # a marca de queda da Wikipédia (a zona) e sem o motivo em NAO_REBAIXADOS para a carga
            fora_zona = sorted(rebaixados - marca_w - ZONA_QUEDA.get(t, (set(), ""))[0])
            if fora_zona:
                raise SystemExit(f"{t}: ausente(s) na temporada seguinte fora da zona de queda (sem a marca da Wikipédia), "
                                 f"sem o motivo em NAO_REBAIXADOS (D-18): {fora_zona}")
        if t in INTERROMPIDA and t not in COM_REBAIXAMENTO:   # sem rebaixamento (o campeão foi declarado)
            for c in sorted(rebaixados):
                ocorr[t].append(f"{c} não está na temporada seguinte, mas não caiu (temporada interrompida, sem "
                                f"rebaixamento): {NAO_REBAIXADOS.get((t, c), 'sem o motivo nas fontes')}")
            rebaixados = set()
        campeao = None if (t in INTERROMPIDA and t not in CAMPEAO_DECLARADO) or t in SEM_CAMPEAO else ordem[0]
        co_c = CO_CAMPEAO.get(t, (None, ""))[0]
        if t in SEM_CAMPEAO:
            ocorr[t].append(f"sem campeão: {SEM_CAMPEAO[t]}")
        if co_c:
            if co_c not in ordem[:2]:
                raise SystemExit(f"{t}: co-campeão {co_c} fora dos dois primeiros: {ordem[:3]}")
            ocorr[t].append(f"título dividido entre {ordem[0]} e {co_c} (D-07): {CO_CAMPEAO[t][1]}")
        nome_rs = camp_rs.get(t)
        if (nome_rs or campeao) and CAMPEAO_RSSSF.get(nome_rs, nome_rs_1(nome_rs or "", t)) != campeao:
            ocorr[t].append(f"campeão diferente na lista de campeões da RSSSF: {nome_rs} (classificação: {campeao})")
        bonus_pk = {x["clube"]: x.get("bonus", 0) for e in etapas for x in e["tb"]["ativos"]}
        notas_tb = {}
        for e in etapas:
            for x in e["tb"]["ativos"]:
                if x["nota"] or x["hth"]:
                    try:
                        notas_tb.setdefault(x["clube"], notas_wiki.traduzir(x["nota"] or x["hth"]))
                    except KeyError as k:
                        notas_tb.setdefault(x["clube"], None)
                        ocorr[t].append(f"nota da tabela sem tradução: {k}")
        for pos, c in enumerate(ordem, 1):
            j_, v_, e_, d_, gp, gc, p, b = numeros[c] if c in numeros else [0] * 8
            obs = []
            if c in publicados_liga and (t, c) not in PONTOS_OFICIAIS:
                obs.append(f"números da tabela publicada; os jogos da matriz somam {j_} jogos, {v_}-{e_}-{d_} e {gp}-{gc} gols")
                j_, v_, e_, d_, gp, gc = publicados_liga[c]
                # (o ponto a mais das vitórias nos pênaltis de 1988/89 é o da tabela: HUN1-012)
                p, b = pts[0] * v_ + pts[1] * e_ + pts[2] * d_, bonus_pk.get(c, 0)
            if c in PUBLICADOS_CONFIRMADOS.get(t, (set(), ""))[0]:   # (HUN1-010)
                x_ = next(x for e in etapas for x in e["tb"]["ativos"] if x["clube"] == c)
                obs.append(f"números da tabela publicada ({PUBLICADOS_CONFIRMADOS[t][1]}); os jogos da matriz somam {j_} "
                           f"jogos, {v_}-{e_}-{d_} e {gp}-{gc} gols")
                j_, v_, e_, d_, gp, gc = pub_wiki(x_, pts)[:6]
                p, b = pts[0] * v_ + pts[1] * e_ + pts[2] * d_, 0
            if est["numeros"] == "publicados":
                obs.append("números do grupo pela tabela publicada (sem os jogos), mais os do mata-mata")
            if notas_tb.get(c):
                obs.append(notas_tb[c])
            if t in EXCLUI_CLUBE and EXCLUI_CLUBE[t][0] == c:
                obs.append(EXCLUI_CLUBE[t][1])
            if (t, c) in NAO_REBAIXADOS and t not in INTERROMPIDA:   # saiu da liga sem cair (D-18)
                obs.append(f"não caiu: {NAO_REBAIXADOS[(t, c)]}")
            if c in REBAIXADOS_SEM_SEGUINTE.get(t, (set(), ""))[0]:
                obs.append(REBAIXADOS_SEM_SEGUINTE[t][1])
            if c in POSICAO_OFICIAL.get(t, {}):
                obs.append(POSICAO_OFICIAL[t][c][1])
            if t in VAGA_VENDIDA and c == VAGA_VENDIDA[t][0]:
                obs.append(f"linha oficial: soma os 17 jogos do {VAGA_VENDIDA[t][1]} (rodadas 1 a 17), que lhe vendeu a vaga; "
                           f"nos jogos, cada um com o seu clube (D-70)")
            if t in ANULADOS_OGOL and c == ANULADOS_OGOL[t][0]:
                obs.append(f"sem números (resultados anulados): {ANULADOS_OGOL[t][1]}")
            if c in retirados:
                obs.append(f"sem números (fora da tabela): {RETIRADO_WO[t]}")
                j_ = v_ = e_ = d_ = gp = gc = p = b = 0
            if t in ANULADOS_CLUBE and c == ANULADOS_CLUBE[t][0]:
                obs.append(f"sem números: {ANULADOS_CLUBE[t][1]}")
            aj = (oficial[c] - p) if c in oficial else ajuste.get(c, 0) + b
            if (t, c) in PONTOS_OFICIAIS:   # (HUN1-011)
                aj = PONTOS_OFICIAIS[(t, c)][0] - p
                obs.append(PONTOS_OFICIAIS[(t, c)][1])
            if (t, c) in PUNICAO_DEVOLVIDA:
                obs.append(PUNICAO_DEVOLVIDA[(t, c)])
            if c == co_c:
                obs.insert(0, "co-campeão (título dividido; D-07)")
            tab["classificacao_final"].append({
                "temporada": t, "posicao": pos, "clube": clubes.exibicao(c), "jogos": j_, "vitorias": v_, "empates": e_,
                "derrotas": d_, "gols_pro": gp, "gols_contra": gc, "pontos": p + aj, "ajuste_pontos": aj,
                "situacao": "campeao" if c == campeao else "rebaixado" if c in rebaixados else None,
                "fonte": est["fonte_ordem"], "observacao": "; ".join(obs) or None})

        # ---- partidas, gols e cartões
        if era_ogol or all(j["data"] for j in jogos):
            jogos.sort(key=lambda j: (j["data"] or "9999", j["rodada"] or 0, ORDEM_FASES.get(j["fase"], 50), j["m"]))
        else:
            jogos.sort(key=lambda j: (ORDEM_FASES.get(j["fase"], 50), j["grupo"] or "", j["rodada"] or 99, j["data"] or "",
                                      j["m"], j["v"]))
        gols_ano = autor_ano = 0
        rot_id = t.replace("/", "-")
        for i, j in enumerate(jogos, 1):
            pid = f"{rot_id}-{i:04d}"
            e, x = j.get("espn"), j.get("fd")
            if j["fonte"] != "ogol":
                for lado in ("m", "v"):
                    nomes[j[lado]][f"{'rsssf' if j['fonte'] == 'RSSSF' else 'wikipedia'}:{j['n' + lado]}"].add(t)
            hora = j["hora"]
            if not hora and x and x.get("hora"):
                hora = datetime.fromisoformat(f"{x['data']}T{x['hora']}").replace(tzinfo=LONDRES).astimezone(OSLO).strftime("%H:%M")
            elif not hora and e:
                local = e["utc"].astimezone(OSLO)
                if local.date().isoformat() == j["data"]:
                    hora = local.strftime("%H:%M")
            fontes = [j["fonte"]] + (["football-data"] if x else []) + (["ESPN"] if e else [])
            ids = ([j["fonte_id"]] if j["fonte_id"] else []) + ([f"espn:{e['id']}"] if e else [])
            obs = j["obs"]
            if j.get("pen"):
                obs = "; ".join(x_ for x_ in (obs, f"empate; {j['pen'][0]}-{j['pen'][1]} nos pênaltis"
                                                   + (" (o vencedor ganhou 2 pontos e o perdedor 1)" if t in PENALTIS else
                                                      f" ({j.get('pen_venc')} campeão)")) if x_)
            tab["partidas"].append({
                "id": pid, "temporada": t, "fase": j["fase"], "grupo": j["grupo"], "rodada": j["rodada"], "data": j["data"],
                "hora": hora, "mandante": clubes.exibicao(j["m"]), "visitante": clubes.exibicao(j["v"]),
                "gols_mandante": j["gm"], "gols_visitante": j["gv"],
                "penaltis_mandante": j["pen"][0] if j.get("pen") else None,
                "penaltis_visitante": j["pen"][1] if j.get("pen") else None,
                "resultado_especial": j["especial"], "estadio": (e or {}).get("estadio") or j.get("estadio"),
                "cidade": (e or {}).get("cidade"), "publico": (e or {}).get("publico") or j.get("publico") or None,
                "fonte": " + ".join(fontes), "fonte_id": "|".join(ids) or None,
                "gols_texto": None, "observacao": obs, "arbitro": j.get("arbitro"), "_derrota_dois": bool(j.get("dois"))})
            gols_ano += (j["gm"] or 0) + (j["gv"] or 0)
            lado_de = {"home": j["m"], "away": j["v"]}
            if e and e["lances"] and not j["especial"]:
                vistos = set()
                lances = [l for l in e["lances"] if not ((k_ := (l["tipo"], l["minuto"], l["lado"], tuple(l["jogadores"] or ()),
                                                                 l["gol"], l["amarelo"], l["vermelho"])) in vistos or vistos.add(k_))]
                gl = [l for l in lances if l["gol"]]
                if all(l["lado"] in lado_de for l in gl) and \
                        (sum(l["lado"] == "home" for l in gl), sum(l["lado"] == "away" for l in gl)) == (j["gm"], j["gv"]):
                    for l in gl:
                        mi, ac = minuto(l["minuto"])
                        tab["gols"].append({"partida_id": pid, "clube": clubes.exibicao(lado_de[l["lado"]]),
                                            "jogador": (l["jogadores"] or [None])[0], "minuto": mi, "acrescimo": ac,
                                            "tipo": "contra" if l["contra"] else "penalti" if l["penalti"] else "normal",
                                            "fonte": "ESPN"})
                    autor_ano += len(gl)
                for l in lances:
                    if (l["amarelo"] or l["vermelho"]) and l["lado"] in lado_de:
                        mi, ac = minuto(l["minuto"])
                        tab["cartoes"].append({"partida_id": pid, "clube": clubes.exibicao(lado_de[l["lado"]]),
                                               "jogador": (l["jogadores"] or [None])[0], "minuto": mi, "acrescimo": ac,
                                               "cor": "vermelho" if l["vermelho"] else "amarelo", "fonte": "ESPN"})
            elif j.get("autores_rs"):
                for c, lista in zip((j["m"], j["v"]), j["autores_rs"]):
                    for nome, mi, ac, tipo in lista:
                        tab["gols"].append({"partida_id": pid, "clube": clubes.exibicao(c), "jogador": nome, "minuto": mi,
                                            "acrescimo": ac, "tipo": tipo, "fonte": j.get("autores_fonte", "RSSSF")})
                autor_ano += j["gm"] + j["gv"]

        # ---- classificação rodada a rodada (era do ogol)
        reg = [j for j in jogos if j["fase"] in ("Liga", "Fase regular")]
        if reg and all(j["rodada"] for j in reg) and len({j["grupo"] for j in reg}) == 1:   # (e os anos com a RSSSF)
            jogos_r, jogos = jogos, reg
            e0 = etapas[0]
            pos_reb = {p for p, c in enumerate(ordem, 1) if c in rebaixados}
            for r in sorted({j["rodada"] for j in jogos}):
                ate = [j for j in jogos if j["rodada"] <= r]
                parcial = calcular(ate, pts)
                for pos, c in enumerate(ordenar(parcial, ajuste, e0["criterio"], ate, pts), 1):
                    jj, v_, e_, d_, gp, gc, p, b = parcial[c]
                    tab["classificacao_rodada"].append({
                        "temporada": t, "rodada": r, "clube": clubes.exibicao(c), "posicao": pos,
                        "pontos": p + b + ajuste.get(c, 0), "jogos": jj, "vitorias": v_, "empates": e_, "derrotas": d_,
                        "gols_pro": gp, "gols_contra": gc,
                        "zona": "titulo" if pos == 1 else "rebaixamento" if pos in pos_reb else "meio"})
            jogos = jogos_r

        # ---- edição, fases, conferência
        for c, (v, motivo) in PUNICAO_NO_BONUS.get(t, {}).items():   # (a punição dentro do bônus da metade dos pontos)
            punicao[c] = v
            ocorr[t].append(f"{c}: {v:+d} pontos, descontados do bônus da 1ª fase no grupo final ({motivo})")
        pun = "; ".join(f"{c} {v:+d} pontos" for c, v in punicao.items())
        metade = t in METADE
        obs_ed = [x for x in (
            f"punições: {pun}" if pun else "",
            f"pontos de bônus {BONUS.get(t, '')} (em ajuste_pontos): "
            + "; ".join(f"{c} {v}" for c, v in bonus.items()) if bonus else "",
            "pontos oficiais da RSSSF: " + "; ".join(f"{c}, {pt} ({m})" for (t_, c), (pt, m)
                                                                           in PONTOS_OFICIAIS.items() if t_ == t)
            if any(t_ == t for t_, _ in PONTOS_OFICIAIS) else "",
            "; ".join(f"{c}: {m}" for (t_, c), m in PUNICAO_DEVOLVIDA.items() if t_ == t),
            DIVERGENCIAS.get(t, ""),
            "pontos da 1ª fase divididos ao meio (arredondados para cima) no início do grupo do título e do de "
            "rebaixamento (a diferença fica em ajuste_pontos)"
            if metade else "",
            "empate decidido nos pênaltis: 2 pontos ao vencedor e 1 ao perdedor (o ponto a mais em ajuste_pontos)"
            if t in PENALTIS else "",
        ) if x]
        tab["edicoes"].append({
            "temporada": t, "ano_inicio": ano_inicio(t), "ano_fim": ano_fim(t), "nome_oficial": nome_oficial(t),
            "num_clubes": len(ordem), "pontos_vitoria": pts[0],
            "pontos_empate": pts[1] if pts == (3, 2, 1) else None, "pontos_derrota": pts[2] if pts == (3, 2, 1) else None,
            "formato": FORMATO_TEXTO.get(t, est["formato"]) + (f"; {INTERROMPIDA_TEXTO[t]}" if t in INTERROMPIDA else ""),
            "campeao": clubes.exibicao(campeao) if campeao else None,
            "vice": clubes.exibicao(ordem[1]) if campeao and not co_c else None,
            "co_campeao": clubes.exibicao(co_c) if co_c else None,
            "fontes": ((("Wikipédia + ogol + RSSSF" if t in ogol else "Wikipédia + RSSSF") if t in MATRIZ_COM_DATAS_OGOL else
                        "RSSSF + Wikipédia" if etapas else "RSSSF")
                       if not era_ogol else
                       "ogol + Wikipédia" + (" + RSSSF" if pagina_rsssf(t) else "") + (" + football-data" if t in fd else "")
                       + (" + ESPN" if t in espn else "")),
            "observacao": "; ".join(obs_ed) or None, "oficial": None})
        crit_txt = {"saldo": "pontos, saldo de gols, gols marcados", "media": "pontos, média de gols (goal average)",
                    "confronto": "pontos, confronto direto, saldo de gols",
                    "vitorias": "pontos, número de vitórias, saldo de gols"}
        fases_ed = {}
        for e in etapas:
            if e["fase"] not in fases_ed:
                n_g = sum(1 for x in etapas if x["fase"] == e["fase"])
                liga_ = e["fase"] in ("Liga", "Fase regular")
                fases_ed[e["fase"]] = {"temporada": t, "fase": e["fase"], "tipo": "liga" if liga_ else "grupos",
                                       "num_grupos": None if liga_ else n_g, "formato_serie": "pontos_corridos",
                                       "criterio": crit_txt[e.get("criterio", "saldo")] +
                                       ("; pontos acumulados com a fase regular" if e.get("acumula") else "")}
        for f in dict.fromkeys(j["fase"] for j in jogos):
            if f in fases_ed:
                continue
            if f.startswith(("Grupo", "Fase regional")):   # grupo sem tabela publicada
                grupo_ = f.startswith("Grupo")
                fases_ed[f] = {"temporada": t, "fase": f, "tipo": "grupos" if grupo_ else "mata_mata",
                               "num_grupos": 1 if grupo_ else None,
                               "formato_serie": "pontos_corridos" if grupo_ else "jogo_unico",
                               "criterio": "pontos, saldo de gols" if grupo_ else "jogo único; empate, jogo extra"}
                continue
            ida_volta = f.startswith("Play-off") or f in IDA_VOLTA
            fases_ed[f] = {"temporada": t, "fase": f, "tipo": "mata_mata", "num_grupos": None,
                           "formato_serie": "ida_volta" if ida_volta else "jogo_unico",
                           "criterio": ("soma dos placares; empate, gols fora" if f in IDA_VOLTA else
                                        "soma dos placares; empate, jogo extra ou sorteio") if ida_volta else
                           "jogo único; empate, jogo extra"}
        for k, f in enumerate(sorted(fases_ed, key=lambda f: ORDEM_FASES.get(f, 50)), 1):
            tab["fases"].append({"ordem": k, **fases_ed[f]})
        # jogos esperados pela tabela publicada (só nas temporadas de uma fase sem a fase nacional e sem desempates): a ficha
        # lista as temporadas com jogos a menos ou a mais (HUN1-020)
        esperados = (sum(pub_wiki(x, pts)[0] for x in etapas[0]["tb"]["ativos"]) // 2
                     if len(etapas) == 1 and t not in FASE_NACIONAL and not any(j["fase"] != etapas[0]["fase"] for j in jogos)
                     else None)
        tab["conferencia"].append({"temporada": t, "jogos": len(jogos), "jogos_esperados": esperados, "tabelas_conferidas": conferidas,
                                   "tabelas_divergentes": divergentes, "gols": gols_ano, "gols_com_autor": autor_ano,
                                   "observacao": (f"campeão {clubes.exibicao(campeao)}" if campeao else
                                                  "sem campeão") + (f" e {clubes.exibicao(co_c)} (título dividido)" if co_c else "")
                                   + f"; lista da RSSSF: {nome_rs or '—'}"})
        linhas_rel.append((t, len(ordem), len(jogos), gols_ano, autor_ano, conferidas, divergentes,
                           (clubes.exibicao(campeao) + (f" e {clubes.exibicao(co_c)}" if co_c else "")) if campeao else
                           "— (sem campeão)",
                           pun))
        print(f"{t}: {len(jogos)} jogos, {len(ordem)} clubes, tabelas {conferidas} ok / {divergentes} div, autores {autor_ano}, "
              f"campeão {campeao or '—'}", flush=True)

    for x in tab["classificacao_final"]:   # quem só está nas tabelas (a seleção de 1953, sem jogos): o nome da Wikipédia
        if x["clube"] not in nomes:
            nomes[x["clube"]][f"wikipedia:{x['clube']}"].add(x["temporada"])
    if set(CORRIGE_MATRIZ) - USADOS_MATRIZ:
        raise SystemExit(f"correção de placar da matriz sem o jogo: {sorted(set(CORRIGE_MATRIZ) - USADOS_MATRIZ)}")
    EPOCAS.update(epocas())
    for c, (cidade, pais) in sorted(clubes.CLUBES.items()):
        if c in nomes:
            tab["clubes"].append({"clube": clubes.exibicao(c), "regiao": None, "cidade": cidade, "pais": pais,
                                  "nomes_fonte": "|".join([f"{k}:{faixa(v)}" for k, v in sorted(nomes[c].items())]
                                                          + [f"epoca:{n}:{a}-{b}" if a != b else f"epoca:{n}:{a}"
                                                             for n, a, b in EPOCAS.get(clubes.exibicao(c), [])])})
    tab["paises"] = [{"codigo": "GEO", "nome": "Geórgia", "confederacao": "UEFA"}]
    tab["artilheiros"] = artilheiros(ocorr)
    da_liga = defaultdict(set)
    for x in tab["classificacao_final"]:
        da_liga[x["temporada"]].add(x["clube"])
    for a in tab["artilheiros"]:   # "Tirol", "Innsbruck", "Linz": o membro da família que está na classificação da temporada
        cs = da_liga.get(a["temporada"], set())
        if a["clube"] and cs and a["clube"] not in cs:
            alt = [c for c in clubes.familia(a["clube"]) if c in cs]
            if len(alt) == 1:
                a["clube"] = clubes.exibicao(alt[0])
    gravar(PACOTE, COMPETICAO, tab)
    obs_clubes()
    relatorio(linhas_rel, ocorr, tab, criterios, mapa_espn)


# o nome do clube na 1ª tabela da Wikipédia de cada temporada: chave -> {temporada: nome}
NOME_TABELA: dict[str, dict[str, str]] = defaultdict(dict)


# nomes da tabela que não são nome de época (a conferência da lista do epocas.py comum): exibição -> [nomes]
EPOCA_IGNORAR: dict[str, list[str]] = {}


def epocas() -> dict[str, list[tuple[str, str, str]]]:
    """Os nomes de época (D-03) pelas tabelas da Wikipédia, pelo epocas.py comum (GEO1-004, 26/12/2026: a regra local
    descartava todo nome que contém a chave ou está contido nela, e "Sanavardo Samtredia", "Spartaki Tskhinvali" ou
    "Batumi" sumiam). É de época o nome com palavra nova (fora da chave, da cidade e das genéricas) ou sem a palavra
    principal da chave, em faixas de temporadas seguidas do clube."""
    return epocas_comum.epocas(NOME_TABELA, exibicao=clubes.exibicao, cidades=lambda c: [clubes.CLUBES[c][0]],
                               ordem=TEMPORADAS_ORDEM.get, ignorar=EPOCA_IGNORAR)


def obs_clubes() -> None:
    """A coluna `observacao` do clubes.csv (o carregador a lê; o pacote.py comum não a grava): o TSU Tbilisi (link vermelho)
    e o Merani Tbilisi (2015) (clubes_geo.OBSERVACAO)."""
    arq = PACOTE / "clubes.csv"
    with open(arq, encoding="utf-8", newline="") as f:
        linhas = list(csv.DictReader(f))
    with open(arq, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(linhas[0]) + ["observacao"])
        w.writeheader()
        for x in linhas:
            w.writerow(dict(x, observacao=clubes.OBSERVACAO.get(x["clube"], "")))


def relatorio(linhas, ocorr, tab, criterios, mapa_espn) -> None:
    jogos = len(tab["partidas"])
    gols = sum(int(x["gols_mandante"] or 0) + int(x["gols_visitante"] or 0) for x in tab["partidas"])
    com_data = sum(1 for x in tab["partidas"] if x["data"])
    com_rodada = sum(1 for x in tab["partidas"] if x["rodada"])
    cr = Counter(c for c, _ in criterios.values())
    autores = sum(1 for _ in tab["gols"])
    out = [
        "# Campeonato Georgiano — coleta de dados", "",
        "Gerado por `python coleta/geo-1/importar.py`. Pacote em `data/coleta/geo-1/pacote/`.", "",
        f"**Edições:** {len(linhas)}, de 1990 a 2026: a liga da Geórgia, os 38 títulos \"as independent championship\" da "
        "RSSSF (georchamp.html): 1990, a primavera de transição de 1991, 1991/92 a 2015/16, a temporada curta de transição de "
        "2016 e 2017 a 2026, com todas as fases de cada edição (os grupos de 1993/94 e 1999/2000; a 1ª fase e os grupos finais "
        "de 2000/01 a 2003/04 e de 2011/12 a 2013/14; o desempate de 2003/04; em 2016, os grupos Red e White, a final do "
        "título, o playoff de 3º lugar e as barragens entre clubes da 1ª divisão). Ficam de fora a liga da RSS da Geórgia "
        "(1927-1989), as barragens com a 2ª divisão (e o grupo misto de acesso e rebaixamento de 2011/12) e 2027 (escopo A, "
        "Guilherme, 23/12/2026).", "",
        f"**Total:** {jogos} jogos ({com_data} com data, {com_rodada} com rodada), {gols} gols ({autores} com autor), "
        f"{len(tab['clubes'])} clubes. Sem a ESPN e sem o football-data (não têm a liga georgiana): os autores dos gols vêm "
        "das rodadas da RSSSF (quando a conta fecha com o placar) e das fichas da Wikipédia (o desempate de 2003/04 e os "
        "play-offs de 2016); sem cartões.", "",
        "**Fontes:**",
        "- ogol (zerozero, \"liga-georgiana\"): base dos jogos desde 2005/06, com data, hora (a do ogol, que vem no "
        "horário de Brasília, convertida para a local; a que cai no dia seguinte fica sem hora) e rodada; as edições "
        "de 1991 a 2004/05 vêm vazias e o ogol não tem 1990 nem 2016; calendários em "
        "`data/cache/ogol-geo-1/`;",
        "- Wikipédia (en): a matriz de resultados (base dos jogos de 1990 a 2004/05 e de 2016, sem datas; depois, conferência "
        "jogo a jogo) e as tabelas (ordem oficial, punições, bônus, notas); as fichas do desempate de 2003/04 e dos play-offs "
        "de 2016 (data, hora, autores dos gols, estádio, público e árbitro). As matrizes de 1990 a 1993/94 citam o "
        "globalsportsarchive, jogo a jogo;",
        "- RSSSF: a página de cada temporada (tablesg/geor90.html a geor09.html, geor2010.html a geor2016.html, geor2016a.html, "
        "geor2017.html a geor2026.html, umas em UTF-16): as tabelas; de 1990 a 1995/96, as matrizes (\"Crosstable\"), como 3ª "
        "fonte dos placares da matriz da Wikipédia (`casar_cruzada`; \"3-0*\" é o jogo não disputado); de 1995/96 a 2004/05 e "
        "em 2016, os jogos rodada a rodada (a rodada, a data e os autores dos gols dos jogos da matriz, e o 3º placar quando "
        "a matriz não fecha com as tabelas: `casar_rsssf`, um a um e, quando não basta, a fase inteira); desde 2005/06, o voto "
        "na conferência do ogol, os resultados dados fora de campo (\"awd\") e os autores dos gols; a lista de campeões "
        "(georchamp.html). Não há lista de artilheiros da liga.",
        "- transfermarkt (fonte nova, 26/12/2026; só tem a liga desde 2017): o calendário de cada temporada "
        "(gesamtspielplan, GE1N), lido das páginas que a revisão baixou (`data/cache/revisao/GEO1/`) e guardado em "
        "`data/coleta/geo-1/transfermarkt/geo1_<ano>.json`: a data do jogo quando ele e a RSSSF concordam contra o ogol (GEO1-001);",
        "- Wikipédia ru (3ª fonte da ex-URSS, 26/12/2026): a matriz de resultados das páginas de temporada (linha = mandante), "
        "copiada do cache da revisão para `data/coleta/geo-1/wikipedia_ru/`: o 3º voto no mando de 1990 e de 1991/92 a "
        "1993/94 (GEO1-003); os clubes casados pelos números das tabelas.", "",
        "**Regras:** cada tabela publicada (Wikipédia e RSSSF, casadas pelo nome e pelos números) é comparada com a tabela "
        "calculada dos jogos. Placar do ogol diferente da matriz da Wikipédia: as trocas pela matriz só ficam quando "
        "melhoram a conferência da temporada inteira (trava do isr-1); a troca em que a matriz e a RSSSF concordam contra o "
        "ogol fica quando não piora a conferência. Placar da matriz diferente da RSSSF (anos sem ogol): fica a RSSSF só "
        "quando fecha melhor com as tabelas; o mando que só a RSSSF inverte (o mesmo placar no campo do outro clube, centenas "
        "de jogos de 1990 a 1993/94) fica o da RSSSF quando a matriz da Wikipédia ru dá o mesmo (os dois jogos do par no campo "
        "do outro clube nas duas: 2 fontes contra 1, GEO1-003); senão, o da Wikipédia en. Data do ogol diferente da do "
        "transfermarkt e da RSSSF, que concordam: fica a delas (o ogol dá a data da rodada; GEO1-001). Intervalo de datas "
        "da RSSSF (\"[Aug 14-16]\"): sem data, com a nota \"data entre ... (a página dá só o intervalo)\" (D-228); dia com "
        "\"?\": o dia, com a nota \"data incerta\" (D-246). W.O. (\"awd\", \"+:-\", \"3-0*\", e a nota \"Match awarded\" da "
        "matriz): o "
        "3-0, sem os gols nas tabelas quando elas não os contam; W.O. duplo: derrota para os dois, 0-3 para cada um (as "
        "tabelas contam os 3 gols, menos em 1994/95). Rebaixado = clube que não está na 1ª divisão na temporada seguinte, "
        "depois de buscar o motivo (D-18: fusão, desistência, dissolução e exclusão não são queda), e só na zona de queda (a "
        "marca da Wikipédia; em 2011/12, o grupo de acesso e rebaixamento: `ZONA_QUEDA`): fora dela, sem o motivo, o "
        "importador para. Pontos: 3 por vitória "
        "desde 1990.", "",
        "**Formatos:** pontos corridos na maior parte das edições. 1991: turno único de 20 clubes. 1993/94: grupos Leste (11) "
        "e Oeste (8) e depois o grupo do título (10) e o de rebaixamento (9), que recomeçam do zero (a classificação final "
        "usa as tabelas publicadas dos grupos finais: `ULTIMA_FASE`, D-74; também em 1999/2000 a 2003/04 e 2011/12). "
        "1999/2000: grupos A e B (8 cada) e depois o grupo do "
        "título e o de rebaixamento (8 cada). 2000/01 a 2003/04: 1ª fase de 12 (22 rodadas) e os grupos do título e de "
        "rebaixamento (6 cada, mais 10 rodadas); de 1999/2000 a 2003/04, cada clube leva para o grupo final a metade dos "
        "pontos da 1ª fase, arredondada para cima (a classificação final traz a tabela do grupo final e o bônus em "
        "ajuste_pontos). 2003/04: desempate pelo título, Sioni 0-2 WIT "
        "Georgia (30/05/2004). 2004/05 e 2009/10 a 2010/11: 10 clubes em 4 turnos; 2008/09: 11 clubes em 3 turnos. 2011/12: "
        "1ª fase de 12 e o grupo do título com os 8 primeiros, que leva os jogos da 1ª fase entre eles; o grupo misto com a "
        "Pirveli Liga fica fora (a classificação final traz a tabela de 28 jogos do grupo do título; os 4 últimos, os 22 "
        "jogos da 1ª fase). 2012/13 e 2013/14: 1ª fase de 12 e os grupos do título e de rebaixamento (6 cada), com os "
        "pontos da 1ª fase. 2016: grupos Red e White (7 cada), final do título em dois jogos (Samtredia), playoff de 3º "
        "lugar e barragens de rebaixamento entre clubes da 1ª divisão (a classificação: os eliminados na fase de grupos pela "
        "D-02 e pela D-247, pontos por jogo; os números somam os grupos, a final e o playoff de 3º lugar, sem as barragens: "
        "GEO1-002). 2017 a 2026: 10 clubes em 4 turnos (36 rodadas); 2020, "
        "18 rodadas (a covid).", "",
        f"**Desempate:** o critério calculado que reproduz a ordem oficial (saldo em {cr['saldo']} tabelas, confronto direto "
        f"em {cr['confronto']}, número de vitórias em {cr['vitorias']}).", "",
        "| Temporada | Clubes | Jogos | Gols | Gols c/ autor | Tabelas ok / div. | Campeão | Punições |",
        "|---|---|---|---|---|---|---|---|",
    ]
    for t, n, j, g, au, ok, dv, camp, pun in sorted(linhas, key=lambda x: TEMPORADAS_ORDEM[x[0]]):
        out.append(f"| {t} | {n} | {j} | {g} | {au} | {ok} / {dv} | {camp} | {pun or '—'} |")
    out += ["", "## Conferência e ocorrências, temporada a temporada", ""]
    for t, *_ in sorted(linhas, key=lambda x: TEMPORADAS_ORDEM[x[0]]):
        out += [f"### {t}", ""] + [f"- {o}" for o in ocorr.get(t, []) or ["sem ocorrências"]] + [""]
    out += [
        "## Identidade dos clubes", "",
        "- Cadastro em `coleta/comum-europa/clubes_geo.py` (identidade 1, Guilherme, 23/12/2026): um clube por artigo da "
        "Wikipédia (em inglês), seguindo os redirecionamentos de 23/12/2026: o Iberia Tbilisi (1990, 1991) e o Iberia-Dinamo "
        "(1991/92) com o Dinamo Tbilisi; o FC Kutaisi com o Torpedo Kutaisi; o FC Batumi com o Dinamo Batumi; o Gorda, o "
        "Metalurgi e o Olimpi Rustavi num artigo só (FC Metalurgi Rustavi), e o FC Rustavi (2018, 2019 e 2026) à parte, sem "
        "ligação legal com eles; o Saburtalo com o Iberia 1999; o Odishi, o Dinamo Odishi, o Mglebi, o Baia e o FC Zugdidi com "
        "o Dinamo Zugdidi; o Sanavardo, o Lokomotivi e o Iberia Samtredia com o FC Samtredia; o Liakhvi, o Spartaki e o FC "
        "Tskhinvali num artigo só; o Merani-91 / Merani-Olimpi (1996/97 a 2002/03) é o FC Tbilisi (troca de nome: D-241, "
        "Guilherme, 26/12/2026, pela RSSSF e pela Wikipédia ru), e o Merani Tbilisi de 2006/07 e 2007/08, o Merani Tbilisi "
        "(2015) e o Merani Martvili são outros clubes; o "
        "Margveti Zestaponi, o FC Zestaponi e o Metalurgi Zestafoni distintos; o FC Tbilisi de 1999/2000 (o Norchi Dinamoeli) "
        "e o de 2003/04 a 2005/06 (o FC Tbilisi) separados; o TSU Tbilisi (link vermelho) com a chave do nome, à parte do "
        "Shevardeni-1906 (D-240, Guilherme, 26/12/2026: a Wikipédia en fala em fusão com o Universiteti e a ru tem dois "
        "artigos).",
        "- Nas fontes sem link (ogol, RSSSF), o código do ogol e os padrões do cadastro (`OGOL`, `PADROES`, com as grafias da "
        "RSSSF: \"Kolheti Hobi\", \"Merzhali Osurgeti\", \"Samgulari\", \"Dinamo Tb\", \"Lokomotivi\", \"Georgia\" para o WIT "
        "Georgia); os nomes curtos das rodadas da RSSSF entre os clubes da temporada (`nome_rs_curto`); os apelidos que só "
        "valem numa temporada (`RSSSF_APELIDOS_T`: o Shevardeni 1906 de 1996/97 é o TSU Tbilisi; o Metalurgi de 2001/02 e "
        "2002/03 é o de Zestafoni).",
        "- Os nomes de cada fonte, com as temporadas, estão em `nomes_fonte` do `clubes.csv`; os nomes de época (D-03), "
        "pelas tabelas da Wikipédia, também (\"epoca:\").", "",
        "## O que não deu para coletar", "",
        "- **Datas de 1990 a 1994/95 e de 1997/98:** o ogol não tem os jogos, a matriz da Wikipédia não tem datas e a RSSSF "
        "só tem as matrizes (até 1994/95) ou as rodadas sem datas (1997/98); de 1995/96 a 2004/05, a RSSSF dá a data de parte "
        "dos jogos (a da rodada ou a do jogo); a rodada com o intervalo (\"[Aug 14-16]\") fica sem data, com a nota (D-228).",
        "- **Mando de 1990 a 1993/94:** a matriz da Wikipédia en (globalsportsarchive) e a da RSSSF divergem em centenas de "
        "jogos (o mesmo placar no campo do outro clube); a matriz da Wikipédia ru dá sempre o mesmo que a RSSSF, e fica o "
        "delas (GEO1-003); em 1991 (turno único) a ru não dá o mando, e fica o da en. Note: as duas podem ter a mesma "
        "origem; a 3ª opinião independente seria uma fonte de jornal.",
        "- **Autores dos gols e cartões:** a ESPN e o football-data não têm a liga; a RSSSF traz os autores só em parte das "
        "temporadas (de 1999/2000 a 2005/06 e de 2022 a 2026, quando a conta fecha com o placar; de 2006/07 a 2021 quase "
        "nunca); sem cartões.",
        "- **Matrizes que não fecham com as tabelas (1990 e 1992/93):** sem rodadas da RSSSF, e com a matriz da RSSSF de "
        "acordo com a da Wikipédia nos placares, a classificação final fica com os números publicados nos clubes em que a "
        "soma dos jogos não fecha (o Iveria Khashuri em 1990, por um gol; 6 clubes em 1992/93, nos gols; observação na "
        "linha).",
    ]
    RELATORIO.parent.mkdir(parents=True, exist_ok=True)
    RELATORIO.write_text("\n".join(out) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
