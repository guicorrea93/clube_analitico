"""Monta o pacote do campeonato romeno (rou-1), 1909/10 a 2025/26, e o relatório docs/coleta/rou-1.md.

Escopo (Guilherme, 16/12/2026, opção A e identidade 1): ver coleta/rou-1/edicoes.py. Quatro partes:
  1909/10-1920/21   os torneios de Bucareste e Ploiești: só a tabela final da Wikipédia, sem jogos (montar_antigas);
  1921/22-1931/32   o campeonato nacional em mata-mata entre os campeões regionais: os jogos da RSSSF (roemhist.html,
                    só a fase nacional), com as datas das fichas da Wikipédia (montar_mata, no fim deste arquivo);
  1932/33-1940/41   a Divizia A pela matriz de resultados da Wikipédia (en), sem data; 1932/33, 1933/34 e 1937/38 em dois
                    grupos e final (a final pela RSSSF);
  1946/47-2025/26   a Divizia A / Liga I pelo calendário do ogol (data, hora e rodada), conferido com a matriz da
                    Wikipédia; 1954 só pela matriz (o ogol não tem a edição); football-data desde 2012/13. Desde 2015/16, o
                    play-off do título e o play-out com a metade dos pontos da fase regular.
Tabelas publicadas: Wikipédia (ordem oficial, punições) e RSSSF (roemhist.html até 1997/98; a página de cada temporada
desde 1998/99), casadas pelo nome e pelos números. Campeões: RSSSF (roemchamp.html); artilheiros: RSSSF (roemtops.html).
Sem a ESPN (a liga romena não está lá): sem autores dos gols nem cartões.

Pontos: 2-1-0 até 1993/94; 3-1-0 desde 1994/95.

Uso: python coleta/rou-1/importar.py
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

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum-europa"))
sys.path.insert(0, str(AQUI))
sys.path.append(str(AQUI.parent / "gre-1"))   # fichas e seções da Wikipédia, no fim da busca
import clubes_rou as clubes  # noqa: E402
import casar_tabela  # noqa: E402
import fuso  # noqa: E402
import intervalos  # noqa: E402
import notas_wiki  # noqa: E402
import rsssf_rou  # noqa: E402
import wiki_gre  # noqa: E402
from edicoes import (ANTIGAS, DADOS, GRUPOS, MATA, OGOL_DESDE, RAIZ, TEMPORADAS, ano_fim, ano_inicio,  # noqa: E402
                     nome_oficial, wiki_titulo)
from pacote import gravar  # noqa: E402
from wiki_tabela import _fecha, _num, limpar  # noqa: E402
from wiki_tabela import resultados as wiki_resultados  # noqa: E402
from wiki_tabela import tabelas as wiki_tabelas  # noqa: E402

PACOTE = DADOS / "pacote"
RELATORIO = RAIZ / "docs" / "coleta" / "rou-1.md"
LOCAL = fuso.fuso("rou-1")   # fuso dos jogos (FUSO_LIGA de coleta/comum-europa/fuso.py)
# hora (PE-T1): de onde veio a hora local de cada jogo, a conferência entre as fontes e as horas do ogol que ficam de fora
N_HORA: Counter = Counter()
CONF_HORA: Counter = Counter()
MARCAS: dict = defaultdict(list)   # (temporada, "dia" ou "fora") -> jogos
HORA_DIVERGE: dict = defaultdict(list)   # PE-57: temporada -> jogos com as fontes de hora em horas diferentes
OGOL_HORA_LOCAL: set = set()   # temporadas em que o ogol já dá a hora local (nenhuma nesta liga)


def hora_ogol(data: str | None, hora: str | None, t: str, jogo: str) -> str | None:
    """Hora local pela hora do ogol, ou None. O ogol dá a hora no horário de Brasília (conferido com a ESPN).
    Fora de 08:00-22:59 locais, ou em outro dia, é a marca de hora desconhecida do ogol (o 00:00 de Lisboa, que ele mostra
    como 19:00 a 22:00 de Brasília, ou o 00:00 das temporadas antigas): fica sem hora, contada em MARCAS."""
    if not data or not hora:
        return None
    if t in OGOL_HORA_LOCAL:
        local = hora[:5]
    elif fuso.mudou_dia(data, hora, "ogol", "rou-1"):
        MARCAS[(t, "dia")].append(f"{jogo} ({data}, {hora[:5]} no ogol)")
        return None
    else:
        local = fuso.hora_local(data, hora, "ogol", "rou-1")
    if not local or not "08:00" <= local < "23:00":
        MARCAS[(t, "fora")].append(f"{jogo} ({data}, {hora[:5]} no ogol)")
        return None
    return local


def escolher_hora(hora_e: str | None, hora_f: str | None, hora_o: str | None) -> str | None:
    """PE-57 (Guilherme, 25/12/2026): duas fontes que concordam valem contra uma; sem isso, a ESPN, depois o football-data,
    depois o ogol."""
    ok = [h for h in (hora_e, hora_f, hora_o) if h]
    return next((h for h in ok if ok.count(h) >= 2), ok[0] if ok else None)


def contar_hora(hora_e: str | None, hora_o: str | None, hora_f: str | None, hora: str | None = None) -> None:
    N_HORA["espn" if hora and hora == hora_e else "football-data" if hora and hora == hora_f else "ogol" if hora else
           "sem"] += 1
    for (a, ha), (b, hb) in ((("ogol", hora_o), ("ESPN", hora_e)), (("football-data", hora_f), ("ESPN", hora_e)),
                             (("ogol", hora_o), ("football-data", hora_f))):
        if ha and hb:
            CONF_HORA[(a, b, ha == hb)] += 1


def texto_hora() -> str:
    """Parágrafo do relatório sobre a hora."""
    de = [f"{N_HORA[k]} {txt}" for k, txt in (("espn", "pela ESPN (em UTC)"), ("ogol", "pelo ogol (no horário de Brasília)"),
                                             ("football-data", "pelo football-data (no horário do Reino Unido)"))
          if N_HORA[k]]
    conf = []
    for a, b in (("ogol", "ESPN"), ("football-data", "ESPN"), ("ogol", "football-data")):
        n = CONF_HORA[(a, b, True)] + CONF_HORA[(a, b, False)]
        if n:
            conf.append(f"{a} e {b} dão a mesma hora em {CONF_HORA[(a, b, True)]} de {n} jogos")
    dia = sum(len(v) for (t, k), v in MARCAS.items() if k == "dia")
    fora = sum(len(v) for (t, k), v in MARCAS.items() if k == "fora")
    txt = (f"**Hora:** a hora local do jogo, no horário de Bucareste (`{LOCAL.key}`; PE-T1): "
           f"{', '.join(de) or 'nenhuma'}, convertidas por `coleta/comum-europa/fuso.py`. Ordem da PE-57 (Guilherme, "
           f"25/12/2026): duas fontes que concordam valem contra uma; sem isso, a ESPN, depois o football-data, depois o "
           f"ogol.")
    if conf:
        txt += f" Conferência: {'; '.join(conf)}."
    if dia or fora:
        partes = [f"{dia} {'passa' if dia == 1 else 'passam'} da meia-noite no horário local"] if dia else []
        partes += [f"{fora} {'cai' if fora == 1 else 'caem'} antes das 08:00 ou depois das 22:59"] if fora else []
        txt += (f" {dia + fora} horas do ogol ficam de fora ({' e '.join(partes)}): é a marca de hora desconhecida do "
                f"ogol.")
    return txt


DOIS, TRES = (2, 1, 0), (3, 1, 0)
PENALTIS: set = set()
PROXIMA = "2026/27"   # a temporada depois da última do escopo (o ogol já tem: só para saber quem caiu)
# dois grupos e final: os grupos pela matriz da Wikipédia, a final pela RSSSF
FINAL_GRUPOS = set(GRUPOS) | {"1937/38"}
# o play-off do título e o play-out com a metade dos pontos da fase regular (arredondada para cima)
METADE = {f"{a}/{str(a + 1)[-2:]}" for a in range(2015, 2026)}

ORDEM_FASES = {"Liga": 0, "Fase regular": 0, "Primeira fase": 0, "Grupo do título": 4, "Grupo de rebaixamento": 6,
               "Desempate": 7, "Final": 10, "Desempate da final": 11}
# jogo do ogol com data ou placar errados, pelo código: id -> (data, gols, gols, motivo)
CORRIGE_OGOL: dict[str, tuple] = {
    "8656639": ("2022-03-21", 1, 0, "o ogol dá 01/04/2023 (o jogo do play-out de 2022/23); data do football-data"),
}
# D-228 e D-245 (Guilherme, 25 e 26/12/2026): rodada da RSSSF com intervalo de datas. As páginas de temporada da RSSSF
# (roem99.html em diante) não são lidas pelo importador; a conferência (25/12/2026) achou na liga só dois cabeçalhos de
# intervalo, ambos em roem99.html (1998/99): "Round 6 [Sep 12,13]" e "Round 22 [Apr 2-4]", com 18 jogos, todos com a data
# do ogol, que dá dias diferentes nas duas rodadas (não põe a rodada num dia só). Pela D-245, os 17 que caem dentro do
# intervalo ficam com o dia do ogol e a nota "data entre ... (a página dá só o intervalo; dia do ogol)"; o que cai fora
# (FORA_DO_INTERVALO) fica com a data do ogol, sem 3ª fonte, e a nota. (temporada, rodada) -> (1º dia, último dia)
INTERVALOS_RSSSF: dict[tuple[str, int], tuple[str, str]] = {
    ("1998/99", 6): ("1998-09-12", "1998-09-13"),
    ("1998/99", 22): ("1999-04-02", "1999-04-04"),
}
# id do ogol -> observação (o texto da D-228 do módulo comum intervalos.py, com o dia do ogol)
FORA_DO_INTERVALO: dict[str, str] = {
    "8466836": "data entre 12 e 13/09 (a página dá só o intervalo); o ogol dá 11/09/1998, fora dele, e fica (sem 3ª fonte)",
}
# mando e placar do ogol trocados, sem a matriz da Wikipédia na temporada: id -> (mandante, visitante, gols, gols, motivo)
CORRIGE_MANDO: dict[str, tuple] = {}
# jogo do ogol cujo mando a matriz da Wikipédia inverte, mas que outra fonte confirma (fica o do ogol): id -> motivo
MANDO_OGOL_CERTO: dict[str, str] = {}
# avisos da leitura do ogol (jogos corrigidos ou deixados de fora), para o relatório: temporada -> [texto]
OGOL_AVISOS: dict[str, list[str]] = defaultdict(list)
# jogos que o ogol tem sem placar ("ANU" anulado, "ADI" adiado), fora do calendário: temporada -> [jogo]
SEM_PLACAR_OGOL: dict[str, list[dict]] = defaultdict(list)
# clube trocado pelo ogol numa temporada: (temporada, código do ogol) -> (chave certa, motivo)
OGOL_CLUBE_ERRADO: dict[tuple, tuple[str, str]] = {
    ("1997/98", "cfr-cluj"): ("Universitatea Cluj", "o ogol dá os 34 jogos do Universitatea Cluj (o 18º nas tabelas da "
                                                    "Wikipédia e da RSSSF) com o nome e o código do CFR Cluj, que estava na "
                                                    "2ª divisão"),
}
# rodada do ogol trocada: id -> (rodada, motivo)
CORRIGE_RODADA: dict[str, tuple[int, str]] = {}
COMPLETA_FD: set = set()
TRIANGULAR: set = set()
# clube excluído no meio da temporada: os jogos que fez valem para os adversários; ele fica sem números na tabela
EXCLUI_CLUBE: dict[str, tuple] = {}
# jogos que o ogol não traz: temporada -> [(data, mandante, visitante, gols, gols, fase, observação, fonte)]
EXTRAS_OGOL: dict[str, list[tuple]] = {}
# códigos de fase do ogol fora da fase regular e dos grupos: os jogos de desempate e as barragens com a 2ª divisão
FASES_OGOL = {"1R", "2R", "1E", "QF", "SF", "F"}
FASE_PLAYOFF: dict[str, str] = {}
PLAYOFF: set = set()
ARTILHEIROS_NOME: dict[str, str] = {}
CAMPEAO_RSSSF: dict[str, str] = {}
# (temporada, mandante, visitante, data) -> (gols, gols, motivo): placar oficial de jogo decidido fora de campo
DECIDIDOS: dict[tuple, tuple] = {}
# clube que não está na temporada seguinte sem ter caído em campo (D-18; regra HUN1-004): o motivo e a fonte
_VIENA = ("não começou 1940/41: com a Segunda Arbitragem de Viena, Baia Mare passou à Hungria (Wikipédia; RSSSF: \"left "
          "1st division\")")
_OPERARIO = ("proibido de disputar 1940/41 por razões políticas, por ser um time operário (Wikipédia; RSSSF: \"left 1st "
             "division\")")
_REVOLUCAO = "dissolvido depois da Revolução Romena de 1989 (Wikipédia)"
_DESISTIU = "desistiu da liga (Wikipédia: \"clubs withdrew from the league\")"
NAO_REBAIXADOS: dict[tuple, str] = {
    ("1939/40", "Phoenix Baia Mare"): _VIENA, ("1939/40", "CAM Timișoara"): _OPERARIO, ("1939/40", "Vagonul Arad"): _OPERARIO,
    ("1946/47", "Carmen București"): "dissolvido em 1947 (RSSSF: \"Carmen were dissolved\")",
    ("1946/47", "Ferar Cluj"): ("passou a se chamar CFR Cluj (RSSSF: \"Ferar Cluj becomes CFR Cluj\"); a Wikipédia tem um "
                                "artigo para cada, e o cadastro segue os links"),
    ("1947/48", "Maccabi București"): ("o Ciocanul deu lugar ao Dinamo București, que entrou em 1948/49 (RSSSF: \"Ciocanul "
                                       "becomes Dinamo Bucuresti\")"),
    ("1957/58", "Dinamo Brașov"): ("a vaga passou ao Dinamo Bacău em 1958/59 (RSSSF: \"Dinamo Cluj becomes Dinamo "
                                   "Bacau\")"),
    ("1962/63", "Viitorul București"): "dissolvido depois do 1º turno (Wikipédia)",
    ("1989/90", "Victoria București"): _REVOLUCAO, ("1989/90", "Olt Scornicești"): _REVOLUCAO,
    ("1990/91", "Universitatea Craiova"): ("o mesmo time seguiu em 1991/92 como FC Universitatea Craiova; pela identidade "
                                           "combinada (16/12/2026), o cadastro separa o CS Universitatea Craiova (até "
                                           "1990/91) do FC U Craiova 1948 (de 1991/92 a 2011/12)"),
    ("2002/03", "Astra Giurgiu"): ("fundiu-se com o Petrolul Ploiești, campeão da Divizia B, que vendeu a vaga de acesso ao "
                                   "Oțelul Galați (Wikipédia, 2002/03 e 2003/04)"),
    ("2021/22", "Academica Clinceni"): _DESISTIU, ("2021/22", "Gaz Metan Mediaș"): _DESISTIU,
    # item 1 do parecer da revisão de 26/12/2026 (D-18: só a zona de queda e o play-off perdido são rebaixamento): saídas
    # da liga fora da zona, por licença negada, desistência, dissolução ou fusão, e as sem motivo nas fontes
    ("1953", "CA Câmpulung Moldovenesc"): "dissolvido no verão de 1953, depois do 1º turno (Wikipédia: \"CA Câmpulung Moldovenesc was disbanded in the summer of 1953, after the first part of the season\")",
    ("2005/06", "Sportul Studențesc"): "impedido de jogar 2006/07 por não cumprir os requisitos da licença, 4º colocado; o Pandurii, 15º, ficou na Liga I (Wikipédia: \"was denied the right to participate ... because it failed to meet the licensing requirements\")",
    ("2009/10", "Internațional Curtea de Argeș"): "licença negada para 2010/11, 12º colocado; o Pandurii, o melhor dos rebaixados, ficou (Wikipédia: \"Internațional were denied a licence for the 2010–11 season\")",
    ("2010/11", "Politehnica Timișoara"): "licença negada para 2011/12 pelas dívidas, 2º colocado (Wikipédia: \"Timișoara and Gloria Bistrița were denied a licence for the 2011–12 season because of accumulated debt\")",
    ("2010/11", "Gloria Bistrița"): "licença negada para 2011/12 pelas dívidas, 14º colocado, fora da zona (Wikipédia: \"Timișoara and Gloria Bistrița were denied a licence for the 2011–12 season because of accumulated debt\")",
    ("2012/13", "Rapid București"): "licença negada para 2013/14, 8º colocado; o Concordia Chiajna, 15º, ficou (Wikipédia: \"Rapid did not obtain a licence for the 2013–14 season, therefore Concordia Chiajna were spared from relegation\")",
    ("2013/14", "FC Vaslui"): "licença negada para 2014/15 por razões financeiras, 6º colocado (Wikipédia: \"Vaslui did not receive a license for financial reasons\")",
}
# D-18 d (item 1 do parecer da revisão de 26/12/2026): o clube da zona de queda que ficou na liga, sem a marca, com
# "rebaixado em campo, readmitido: <motivo>" na observação: (temporada, clube) -> motivo
READMITIDOS: dict[tuple, str] = {
    ("2005/06", "Pandurii Târgu Jiu"): "ficou na Liga I porque o Sportul Studențesc não teve a licença (Wikipédia: \"Pandurii Lignitul Târgu Jiu (15th place) was spared from relegation\")",
    ("2008/09", "Gaz Metan Mediaș"): "ficou na Liga I como o melhor dos rebaixados, porque o Argeș Pitești foi rebaixado por suborno de árbitros (Wikipédia: \"Gaz Metan as best-placed relegated team were therefore spared from relegation\")",
    ("2009/10", "Pandurii Târgu Jiu"): "ficou na Liga I como o melhor dos rebaixados, porque o Internațional não teve a licença (Wikipédia: \"Pandurii Târgu Jiu as the best-placed relegated team were therefore spared from relegation\")",
    ("2010/11", "Sportul Studențesc"): "ficou na Liga I, o único dos rebaixados com a licença (Wikipédia: \"Sportul Studențesc as the only team from the relegated sides holding a Liga I licence were hence spared from relegation\")",
    ("2012/13", "Concordia Chiajna"): "ficou na Liga I porque o Rapid não teve a licença (Wikipédia: \"therefore Concordia Chiajna were spared from relegation\")",
}
REBAIXADOS_SEM_SEGUINTE: dict[str, tuple[set, str]] = {}
PUBLICADOS_CONFIRMADOS: dict[str, tuple[set, str]] = {}
PONTOS_OFICIAIS: dict[tuple, tuple[int, str]] = {}
JOGOS_SEM_PONTOS: dict[str, list[tuple[str, str, str]]] = {}
PENALTI_VENCEDOR: dict[tuple, tuple[str, str]] = {}
PUNICAO_DEVOLVIDA: dict[tuple, str] = {}
DIVERGENCIAS: dict[str, str] = {}
ARTILHEIRO_CERTO: dict[str, list[tuple[str, str, int]]] = {}
ARTILHEIRO_DIVERGE: dict[str, str] = {}
POSICAO_OFICIAL: dict[str, dict[str, tuple[int, str]]] = {}
_VENUS = ("a RSSSF duvida dos títulos do Venus București de 1919/20 e 1920/21: só torneios com clubes da capital (e de "
          "Ploiești), sem os da Transilvânia, e não está claro que o Venus os venceu; o título fica, como na lista da "
          "RSSSF e na Wikipédia")
_MESMO_DIA = ("o ogol dá dois jogos do mesmo clube no mesmo dia ({}); sem outra fonte com as datas (a RSSSF e a Wikipédia "
              "não têm; o worldfootball e o romaniansoccer não abriram): ficam as do ogol")
EXPLICACOES: dict[str, list[str]] = {
    "1919/20": [_VENUS], "1920/21": [_VENUS],
    "1961/62": [_MESMO_DIA.format("FC Brașov em 03/12/1961, rodadas 11 e 13")],
    "1981/82": [_MESMO_DIA.format("Politehnica Timișoara em 25/10/1981")],
    "1989/90": [_MESMO_DIA.format("Universitatea Craiova em 29/04/1990, rodadas 25 e 28; FCM Bacău em 05/06/1990, rodadas 25 e "
                                  "34")],
    "1994/95": [_MESMO_DIA.format("as rodadas 29 e 30 inteiras em 20/05/1995")],
}
# derrota para os dois: temporada -> [(mandante, visitante, fase, motivo)]
DERROTA_DOIS: dict[str, list[tuple]] = {}
# jogo da matriz (antes do ogol) que valeu derrota para os dois: (temporada, mandante, visitante) -> motivo e fonte
MATRIZ_DOIS: dict[tuple, str] = {
    ("1940/41", "Ripensia Timișoara", "FC Ploiești"): "a RSSSF dá o jogo \"awarded 0-3 against both teams\"",
}
IGNORA_OGOL: dict[str, str] = {
    "2848996": ("Rapid București 2-1 Concordia Chiajna de 13/07/2013, que o ogol põe na liga de 2012/13 (fase \"POff\", "
                "com prorrogação): não está na Wikipédia nem na RSSSF, e as tabelas contam 34 jogos de cada clube"),
}
# resultado de mesa em que as tabelas contam os gols de campo: (temporada, mandante, visitante, data) -> (vencedor, gols
# de campo, gols de campo, motivo)
MESA: dict[tuple, tuple] = {}
EXCLUIDO: dict[str, tuple[str, str]] = {}

# nome da época (D-03): vai no nomes_fonte como "epoca:" e o painel o mostra nas telas de edição. O nome com que o clube
# aparece nas tabelas da Wikipédia das temporadas, quando é outro que o de hoje
EPOCAS: dict[str, list[tuple[str, str, str]]] = {
    "FCSB": [("ASA București", "1947/48", "1947/48"), ("CSCA București", "1948/49", "1948/49"), ("CCA București", "1950", "1960/61"),
             ("Steaua București", "1961/62", "2016/17")],
    "Petrolul Ploiești": [("Juventus București", "1925/26", "1946/47"), ("Distribuția București", "1947/48", "1947/48"),
                          ("Petrolul București", "1948/49", "1948/49"), ("Partizanul București", "1950", "1950"),
                          ("Flacăra București", "1951", "1951"), ("Flacăra Ploiești", "1952", "1955"),
                          ("Energia Ploiești", "1956", "1956"), ("FC Ploiești", "1992/93", "1992/93")],
    "Rapid București": [("CFR București", "1932/33", "1948/49"), ("Locomotiva București", "1950", "1957/58")],
    "UTA Arad": [("ITA Arad", "1946/47", "1948/49"), ("Flamura Roșie Arad", "1950", "1956")],
    "Dinamo Brașov": [("Dinamo Orașul Stalin", "1951", "1956"), ("Dinamo Cluj", "1957/58", "1957/58")],
    "FC Brașov": [("Steagul Roșu Orașul Stalin", "1957/58", "1959/60"), ("Steagul Roșu Brașov", "1960/61", "1974/75"),
                  ("FCM Brașov", "1980/81", "1989/90")],
    "FCM Bacău": [("Dinamo Bacău", "1956", "1970/71"), ("SC Bacău", "1971/72", "1989/90")],
    "Argeș Pitești": [("Dinamo Pitești", "1961/62", "1966/67")],
    "Universitatea Cluj": [("Universitatea Cluj-Sibiu", "1940/41", "1940/41"), ("CSU Cluj", "1948/49", "1948/49"),
                           ("Știința Cluj", "1951", "1965/66")],
    "Politehnica Timișoara": [("CSU Timișoara", "1948/49", "1948/49"), ("Știința Timișoara", "1950", "1965/66"),
                              ("Politehnica AEK Timișoara", "2002/03", "2003/04"), ("FC Timișoara", "2008/09", "2009/10")],
    "Universitatea Craiova": [("Știința Craiova", "1964/65", "1965/66")],
    "FC U Craiova 1948": [("FC Universitatea Craiova", "1991/92", "2010/11")],
    "FCV Farul Constanța": [("Viitorul Constanța", "2012/13", "2020/21")],
    "Farul Constanța": [("Locomotiva Constanța", "1955", "1955"), ("FC Constanța", "1972/73", "1982/83")],
    "CA Oradea": [("Libertatea Oradea", "1946/47", "1947/48"), ("ICO Oradea", "1948/49", "1950"),
                  ("Progresul Oradea", "1951", "1957/58"), ("Crișana Oradea", "1962/63", "1962/63")],
    "Bihor Oradea": [("Crișul Oradea", "1963/64", "1971/72"), ("FC Oradea", "2003/04", "2003/04")],
    "Jiul Petroșani": [("UCAS Petroșani", "1924/25", "1924/25"), ("Partizanul Petroșani", "1950", "1950"),
                       ("Flacăra Petroșani", "1951", "1952"), ("Minerul Petroșani", "1953", "1957/58")],
    "CSM Reșița": [("UD Reșița", "1930/31", "1947/48"), ("Metalul Reșița", "1950", "1950"), ("FCM Reșița", "1974/75", "1977/78")],
    "CS Târgu Mureș": [("Dermagant Târgu Mureș", "1946/47", "1946/47"), ("RATA Târgu Mureș", "1947/48", "1948/49"),
                       ("Locomotiva Târgu Mureș", "1950", "1955"), ("Energia Recolta Târgu Mureș", "1957/58", "1957/58")],
    "CFR Timișoara": [("Locomotiva Timișoara", "1950", "1956")],
    "Progresul București": [("Național București", "1994/95", "2006/07")],
    "Astra Giurgiu": [("Astra Ploiești", "1998/99", "2011/12")],
    "Politehnica Iași": [("CSMS Iași", "1960/61", "1966/67")],
    "Politehnica Iași (2010)": [("CSMS Iași", "2012/13", "2015/16"), ("CSM Politehnica Iași", "2016/17", "2017/18")],
    "Dunărea Galați": [("FC Galați", "1974/75", "1974/75"), ("FCM Galați", "1976/77", "1980/81")],
    "FCM Târgoviște": [("Metalul Târgoviște", "1961/62", "1961/62"), ("CS Târgoviște", "1977/78", "1983/84"),
                       ("Chindia Târgoviște", "1996/97", "1997/98")],
    "FCM Baia Mare": [("Minerul Baia Mare", "1964/65", "1964/65"), ("FC Baia Mare", "1978/79", "1984/85")],
    "Victoria Cluj": [("România Cluj", "1927/28", "1934/35")],
    "Vagonul Arad": [("AMEF Arad", "1932/33", "1939/40")],
    "FC Ploiești": [("Tricolor Ploiești", "1932/33", "1938/39")],
    "Prahova Ploiești": [("United Ploiești", "1909/10", "1912/13")],
    "Gloria Arad": [("Gloria CFR Arad", "1929/30", "1933/34")],
    "Maccabi București": [("Ciocanul București", "1946/47", "1947/48")],
    "Faur București": [("Metalochimic București", "1948/49", "1948/49")],
    "Gaz Metan Mediaș": [("CSM Mediaș", "1947/48", "1947/48")],
    "Phoenix Baia Mare": [("Carpați Baia Mare", "1938/39", "1939/40")],
    "Corvinul Hunedoara": [("Metalul Hunedoara", "1954", "1954")],
    "Șoimii Sibiu": [("Locomotiva Sibiu", "1950", "1950")],
    "Aurul Brad": [("Mica Brad", "1940/41", "1940/41")],
    "CSM Lugoj": [("Vulturii Textila Lugoj", "1937/38", "1937/38")],
    "CSM Câmpia Turzii": [("Metalul Câmpia Turzii", "1952", "1954")],
    "Dacia Unirea Brăila": [("FC Brăila", "1940/41", "1940/41")],
    "Unirea Alba Iulia": [("Apulum Alba Iulia", "2003/04", "2004/05")],
    "Unirea Tricolor București": [("Tricolor București", "1919/20", "1921/22")],
    "Olimpia Satu Mare": [("Olimpia CFR Satu Mare", "1937/38", "1937/38")],
    "CAM Timișoara": [("RGM Timișoara", "1932/33", "1932/33")],
}

COMPETICAO = {
    "slug": "rou-1", "nome": "Campeonato Romeno", "nome_curto": "Romeno", "tipo": "liga", "nivel": 1,
    "pais": "ROU", "pais_nome": "Romênia", "regiao": None, "confederacao": "UEFA",
    "rotulo_painel": "Romeno", "menu_painel": "Romênia · 1ª divisão",
    "do_painel": "do Campeonato Romeno", "o_painel": "o Campeonato Romeno",
    "observacao": "Os 108 títulos da lista da RSSSF e da Wikipédia: os torneios de Bucareste e Ploiești de 1909/10 a "
                  "1920/21 (sem 1916-1919, guerra), o campeonato nacional em mata-mata entre os campeões regionais de "
                  "1921/22 a 1931/32 e a Divizia A desde 1932/33 (Liga I desde 2006/07; sem 1941/42 a 1945/46, guerra). "
                  "Não inclui o torneio de guerra de 1942/43.",
}


def faixa(rotulos) -> str:
    a = sorted(rotulos, key=TEMPORADAS_ORDEM.get)
    return f"{a[0]}-{a[-1]}" if a[0] != a[-1] else a[0]


TEMPORADAS_ORDEM = {t: i for i, t in enumerate(TEMPORADAS + [PROXIMA])}
LIGA = [t for t in TEMPORADAS if t not in ANTIGAS and t not in MATA]


def pontos(t: str) -> tuple[int, int, int]:
    return TRES if ano_inicio(t) >= 1994 else DOIS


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
            x["ativo"] = x["vitorias"] is not None
            pw, pl_ = _num(tb["params"].get(f"PKwin_{x['codigo']}")), _num(tb["params"].get(f"PKloss_{x['codigo']}"))
            x["bonus"] = pw or 0   # o ponto a mais do vencedor nos pênaltis
            x["pk"] = (pw, pl_) if pw is not None or pl_ is not None else None
            if x["pk"]:
                x["empates"] = (x["empates"] or 0) + (pw or 0) + (pl_ or 0)
        tb["ativos"] = [x for x in tb["times"] if x["ativo"]]
        tb["caminho"] = caminho(tb["inicio"])
        tbs.append(tb)
    tbl_cod = {x["codigo"]: x["clube"] for tb in tbs for x in tb["times"]}
    blocos = []
    tm = re.sub(r"(?i)#invoke:\s*sports table", "#invoke:sports results", txt)
    for mm in re.finditer(r"\{\{\s*#invoke:\s*sports results\s*\|", tm, flags=re.I):
        bloco = tm[mm.start():_fecha(tm, mm.start())]
        pens = {(a, b): (int(p), int(q)) for a, b, p, q in
                re.findall(r"\|\s*match_([^_|=\s]+)_([^_|=\s]+)\s*=[^\n]*?<sup>\s*\(?\s*(\d+)\s*[–-]\s*(\d+)", bloco)}
        limpo = re.sub(r"<sup>.*?</sup>", "", bloco, flags=re.S)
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
        jogos = []
        for (a, b), pl in g["jogos"].items():
            # o link da própria matriz primeiro: o mesmo código pode ser outro clube noutra tabela do artigo (1960/61: "LIN"
            # é o SVS Linz numa tabela e o LASK noutra; CL4-023); sem link na matriz, o código da tabela
            ma = (ident(alvos[a], g["nomes"].get(a, a)) if a in alvos else
                  tbl_cod.get(a) or ident(cod.get(a), g["nomes"].get(a, a)))
            mb = (ident(alvos[b], g["nomes"].get(b, b)) if b in alvos else
                  tbl_cod.get(b) or ident(cod.get(b), g["nomes"].get(b, b)))
            for gm, gv in pl:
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
        blocos.append({"clubes": {c for j in jogos for c in (j["m"], j["v"])}, "jogos": jogos,
                       "caminho": caminho(mm.start())})
    return {"tbs": tbs, "blocos": blocos, "texto": txt, "ident": ident, "caminho": caminho}


def carregar_ogol(t: str) -> list[dict]:
    res = []
    for o in json.loads((DADOS / "ogol" / f"rou1_{t.replace('/', '-')}.json").read_text(encoding="utf-8")):
        if o["resultado"] in ("ADI", "ANU") or str(o["id"]) in IGNORA_OGOL:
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
        if m is None or v is None:
            raise SystemExit(f"{t}: clube do ogol sem cadastro: {o['mandante']} ({o['mandante_id']}) x "
                             f"{o['visitante']} ({o['visitante_id']})")
        corr = CORRIGE_OGOL.get(str(o["id"]))
        if corr:
            OGOL_AVISOS[t].append(f"{m} x {v}: data corrigida para {corr[0]} ({corr[3]})")
            o = dict(o, data=corr[0], gols_mandante=corr[1], gols_visitante=corr[2])
        mando = CORRIGE_MANDO.get(str(o["id"]))
        if mando:
            m, v = mando[0], mando[1]
            o = dict(o, mandante=o["visitante"], visitante=o["mandante"], gols_mandante=mando[2], gols_visitante=mando[3])
        r = re.match(r"^R(\d+)$", o["fase"] or "")
        rod = CORRIGE_RODADA.get(str(o["id"]))
        if corr:   # (o placar só muda quando o motivo diz)
            ob = f"data corrigida: {corr[3]}"
        res.append({"data": o["data"], "hora": o.get("hora") or None, "m": m, "v": v, "nm": o["mandante"], "nv": o["visitante"],
                    "gm": o["gols_mandante"], "gv": o["gols_visitante"],
                    "rodada": rod[0] if rod else int(r.group(1)) if r else None,
                    "fonte": "ogol", "fonte_id": f"ogol:{o['id']}", "ogol": o, "fase": "Liga", "grupo": None,
                    "especial": None, "obs": "; ".join(x for x in ((ob if corr else ""), (f"rodada corrigida: {rod[1]}" if rod else ""),
                                                                   (f"mando e placar corrigidos: {mando[4]}" if mando else ""))
                                                       if x) or None, "pen": None, "mando_certo": str(o["id"]) in MANDO_OGOL_CERTO,
                    "regular": bool(r) or not (o["fase"] or ""),
                    "fase_fixa": ((FASE_PLAYOFF.get(o["fase"], "Desempate") if t in PLAYOFF else "Desempate")
                                  if (o["fase"] or "") in FASES_OGOL else None)})
    # data do ogol fora da temporada (1946/47: 1944-04-26; 1999/00: 2009-10-26): o mesmo dia e mês no ano da temporada,
    # quando cai perto dos outros jogos da mesma rodada (até 7 dias)
    def na_temporada(d: str) -> bool:
        return (f"{ano_inicio(t)}-06-15" <= d <= f"{ano_inicio(t) + 1}-07-31") if "/" in t else d[:4] == t[:4]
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
        fora = not ((f"{ano_inicio(t)}-06-15" <= j["data"] <= f"{ano_inicio(t) + 1}-07-31") if "/" in t else
                    (f"{ano_inicio(t)}-01-01" <= j["data"] <= f"{ano_inicio(t)}-12-31"))   # (ano civil de 1950 a 1956)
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
    """football-data.co.uk "new" (ROU.csv), desde 2012/13: a temporada vem como "2012/2013"."""
    res = defaultdict(list)
    arq = DADOS / "football-data" / "ROU.csv"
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
    for arq in sorted((DADOS / "espn").glob("rou1_*.json")):
        jogos = []
        for j in json.loads(arq.read_text(encoding="utf-8")):
            if j["situacao"] not in ("STATUS_FULL_TIME", "STATUS_FINAL"):
                continue
            utc = datetime.fromisoformat(j["data_hora"].replace("Z", "+00:00"))
            jogos.append(dict(j, data=utc.astimezone(LOCAL).date().isoformat(), utc=utc, gm=int(j["gols_mandante"]),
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
    """roemchamp.html: "1909/10 Olympia București", "1921/22 Chinezul Timișoara   5-1 Victoria Cluj" (a final do mata-mata),
    "1950 Flamura roșie Arad"."""
    t = _texto_html((DADOS / "rsssf" / "roemchamp.html").read_bytes().decode("latin-1"))
    t = t[:t.find("Number of Titles")]
    res = {}
    for m in re.finditer(r"^(\d{4}(?:/\d{2})?)\s+(\S.*?)\s*$", t, re.M):
        nome = re.split(r"\s+\d+-\d+", m.group(2))[0]
        res[m.group(1)] = sem_pontos(nome)
    return res


def pagina_rsssf(t: str) -> tuple[str, str] | None:
    """Texto da temporada na RSSSF: a página dela desde 1998/99 (roem99.html ... roem09.html, roem2010.html ..., pelo ano
    do fim); antes, o trecho de roemhist.html da temporada."""
    f = ano_fim(t)
    if f >= 1999:
        nome = f"roem{str(f)[-2:]}" if f < 2010 else f"roem{f}"
        arq = DADOS / "rsssf" / f"{nome}.html"
        return (rsssf_rou.texto(arq), f"https://www.rsssf.org/tablesr/{nome}.html") if arq.exists() else None
    sec = rsssf_rou.secao(rsssf_rou.texto(DADOS / "rsssf" / "roemhist.html"), t)
    return (sec, "https://www.rsssf.org/tablesr/roemhist.html") if sec else None


# nomes curtos das páginas de temporada da RSSSF que o cadastro não reconhece sozinho
RSSSF_APELIDOS: dict[str, str] = {}


def datas_rsssf(t: str) -> list[tuple[set, set, int, int, str]]:
    """(Sem uso no rou-1: as páginas de temporada da RSSSF usam nomes curtos; as datas ficam as do ogol.)"""
    return []


def nome_rs_1(s: str, t: str | None = None) -> str | None:
    return RSSSF_APELIDOS.get(s.strip().lower()) or clubes.esd(sem_pontos(s), t)


def nome_rs(s: str, t: str | None = None) -> set:
    c = nome_rs_1(s, t)
    return set(clubes.familia(c)) if c else set()


def awd_rsssf(t: str) -> list[tuple[set, set, str]]:
    """(Sem uso no rou-1: os W.O. vêm do ogol e das notas da matriz da Wikipédia.)"""
    return []


# ------------------------------------------------------------------ tabela
def calcular(jogos: list[dict], pts) -> dict[str, list[int]]:
    """J V E D GP GC Pts Extra (o ponto a mais do vencedor nos pênaltis de 1987)."""
    t = defaultdict(lambda: [0] * 8)
    for j in jogos:
        if j.get("dois"):   # derrota para os dois: um jogo e uma derrota para cada, sem gols
            for c in (j["m"], j["v"]):
                t[c][0] += 1
                t[c][3] += 1
            continue
        if j["gm"] is None:
            continue
        cm, cv = j.get("campo") or (j["gm"], j["gv"])   # resultado de mesa: as tabelas contam os gols de campo
        for c, gp, gc, gp_t, gc_t in ((j["m"], j["gm"], j["gv"], cm, cv), (j["v"], j["gv"], j["gm"], cv, cm)):
            x = t[c]
            x[0] += 1; x[4] += gp_t; x[5] += gc_t
            k = 1 if gp > gc else 2 if gp == gc else 3
            x[k] += 1
            x[6] += pts[k - 1]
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
    return [v + e + d, v, e, d, x["gols_pro"], x["gols_contra"],
            pts[0] * v + pts[1] * e + pts[2] * d + (x["ajuste"] or 0) + x.get("bonus", 0)]


def pub_rs(x: dict) -> list[int]:
    return [x["jogos"], x["vitorias"], x["empates"], x["derrotas"], x["gols_pro"], x["gols_contra"], x["pontos"]]


# ------------------------------------------------------------------ eras
# linha de tabela da RSSSF da Romênia: " 1. Steaua Bucuresti           34  21  9  4  79-33  51" (roemhist) e
# " 1.CFR 1907 Cluj                 26  15  9  2  39-16  54  [C]  Championship Playoff" (páginas de temporada)
LINHA_TAB = re.compile(r"^\s*(?:(\d+)\.\s*)?(\S.*?[^\s.])[.\s]+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s*[:-]\s*(\d+)\s+(-?\d+)"
                       r"(?:\s.*)?$")


def tabelas_rsssf(t: str) -> list[list[dict]]:
    """As tabelas da temporada na RSSSF, na ordem da página (a 1ª é a da liga ou a da fase regular; nos anos de dois
    grupos, os grupos; nas páginas de temporada, depois vêm o play-off, o play-out e as divisões de baixo)."""
    pg = pagina_rsssf(t)
    if not pg:
        return []
    res, linhas = [], []
    for l in pg[0].split("\n"):
        m = LINHA_TAB.match(l.replace("\t", " "))
        if m:
            pos, nome, j, v, e, d, gp, gc, p = m.groups()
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
    """Tabela de outra competição no mesmo artigo: a 2ª divisão (Divizia B, Liga II), o play-off de rebaixamento de 1967/68
    com a 2ª divisão e as barragens de acesso e rebaixamento (o play-out da Liga I fica: "relegation play-outs")."""
    return bool(re.search(r"(?i)divizia b|liga ii\b|divizia a play-off|promotion|qualification|relegation play-?offs?\b",
                          " / ".join(tb["caminho"] or [])))


def liga_wiki(t: str, W: dict, pts, ocorr: list[str]) -> dict:
    tb = max(W["tbs"], key=lambda tb: len(tb["ativos"]))
    cs = {x["clube"] for x in tb["ativos"]}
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
            j["obs"] = "; ".join(x for x in (f"jogo anulado ({j['gm']}-{j['gv']}): {motivo}",
                                             (j["obs"] or "").replace("nota da matriz da Wikipédia: Due to the exclusion of "
                                                                      "Szeged LC, the results against him did not count "
                                                                      "towards the final table of the championship.", "")) if x)
            j["gm"] = j["gv"] = None
            j["especial"], j["campo"] = "n/p", None
        ocorr.append(f"{len(anul)} jogos do {c} anulados (n/p, sem placar; o de campo na observação): {motivo}")
    e = {"fase": "Liga", "grupo": None, "tb": tb, "rs": None, "jogos": js, "base": [], "sem_jogos": False}
    return {"etapas": [e], "jogos": js, "ordem": None, "formato": "pontos corridos (turno e returno); sem datas (só a matriz "
            "de resultados)", "fonte_ordem": "Wikipédia (ordem oficial)", "numeros": None, "ogol": False}


# fases das temporadas com grupos, pelo título da seção da tabela na Wikipédia: trecho -> (fase, grupo). Em 1991 e 1992 a
# Mästerskapsserien (os 6 primeiros) é o grupo do título; a Kvalsvenskan (com a 2ª divisão) fica fora do pacote
FASES_WIKI = [("group 1", ("Primeira fase", "Grupo 1")), ("group 2", ("Primeira fase", "Grupo 2")),
              ("championship", ("Grupo do título", None)), ("play-off", ("Grupo do título", None)),
              ("play-out", ("Grupo de rebaixamento", None)), ("regular season", ("Primeira fase", None))]
FASE_NACIONAL: dict[str, list[tuple]] = {}
# link da Wikipédia que, numa temporada, aponta para outro cadastro: (temporada, chave do link) -> chave certa
LINK_TEMPORADA: dict[tuple, str] = {}
# clubes com os jogos trocados na matriz da Wikipédia: temporada -> [(trecho do título da seção, clube, clube, prova)]
TROCA_MATRIZ: dict[str, list[tuple]] = {
    "1989/90": [("", "Petrolul Ploiești", "Politehnica Timișoara",
                 "os 34 jogos de cada um no ogol fecham com as tabelas da Wikipédia e da RSSSF; na matriz, as linhas e "
                 "colunas dos dois estão trocadas")],
}
# placar da matriz que não fecha com as tabelas e que uma 3ª fonte resolve: (temporada, mandante, visitante, gols, gols) ->
# (gols, gols, fonte)
CORRIGE_MATRIZ: dict[tuple, tuple] = {}
USADOS_MATRIZ: set = set()
DATAS_FINAL: dict[str, tuple] = {}
ANULADOS_CLUBE: dict[str, tuple] = {}
VAGA_VENDIDA: dict[str, tuple] = {}
# temporadas do ogol com fases que ele não separa: a base é a matriz da Wikipédia, com as datas do ogol
MATRIZ_COM_DATAS_OGOL: set = set()
LEVA_SO_DO_GRUPO: set = set()
ULTIMA_FASE: dict[str, tuple] = {}
# ajuste positivo da tabela que é bônus, não punição: temporada -> o que é
BONUS: dict[str, str] = {}


def tabelas_liga(W: dict) -> list[dict]:
    """Tabelas da 1ª divisão no artigo, sem a de classificação final sem jogos ("Final standings", só jogos e pontos)."""
    return [tb for tb in W["tbs"] if tb["ativos"] and not fora_do_campeonato(tb)
            and not re.search(r"(?i)only_pld_pts\s*=\s*y", str(tb.get("params")))
            and not re.search(r"(?i)final standings", " / ".join(tb["caminho"] or []))]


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
        if not js:
            ocorr.append(f"tabela da fase {fase}{' · ' + grupo if grupo else ''} sem a matriz da Wikipédia")
        # grupo do título e de rebaixamento: a base são os jogos da fase anterior dos seus clubes (a conferência soma os
        # dois quando isso fecha melhor com a tabela: 2001/02)
        # (1945/46: os grupos finais levam só os jogos da 1ª fase entre os clubes do mesmo grupo, 8 + 10 = 18 jogos)
        base = [k for k in jogos if k["fase"] == "Primeira fase" and
                ({k["m"], k["v"]} <= cs if t in LEVA_SO_DO_GRUPO else (k["m"] in cs or k["v"] in cs))] \
            if fase.startswith("Grupo d") else []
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
        # a final de ida e volta entre os primeiros dos dois grupos, pela RSSSF ("Ripensia Timisoara-Universitatea Cluj
        # 5-3 and 0-0"): o 1º jogo com o primeiro clube da linha como mandante, o 2º invertido; sem datas
        sec = (pagina_rsssf(t) or ("", ""))[0]
        lin = re.search(r"(?m)^Final:\s*\n-+\s*\n\s*(\S.*)$", sec)
        x = rsssf_rou.JOGO.match(lin.group(1)) if lin else None
        if not x:
            raise SystemExit(f"{t}: final dos grupos sem a linha da RSSSF")
        a, b = nome_rs_1(x.group(1), t), nome_rs_1(x.group(2), t)
        pls = [tuple(map(int, p.split("-"))) for p in re.split(rsssf_rou.SEP, x.group(3))]
        if a is None or b is None or len(pls) != 2:
            raise SystemExit(f"{t}: final dos grupos sem cadastro ou sem os dois jogos: {lin.group(1)}")
        for k, (m, v, (gm, gv)) in enumerate(((a, b, pls[0]), (b, a, pls[1][::-1])), 1):
            jogos.append({"m": m, "v": v, "nm": x.group(1) if m == a else x.group(2),
                          "nv": x.group(2) if m == a else x.group(1), "gm": gm, "gv": gv, "fase": "Final", "grupo": None,
                          "rodada": None, "data": None, "hora": None, "fonte": "RSSSF", "fonte_id": None, "especial": None,
                          "pen": None, "obs": f"final, {k}º jogo; sem data; mando pela ordem da RSSSF (o 1º jogo no campo do "
                                              f"primeiro clube da linha, o 2º no do outro)"})
        ida, volta = jogos[-2], jogos[-1]
        soma = {a: ida["gm"] + volta["gv"], b: ida["gv"] + volta["gm"]}
        if soma[a] == soma[b]:
            raise SystemExit(f"{t}: final dos grupos empatada na soma: {lin.group(1)}")
        campeao = a if soma[a] > soma[b] else b
        vice = b if campeao == a else a
        resto = sorted((x_ for e in etapas for x_ in e["tb"]["ativos"] if x_["clube"] not in (campeao, vice)),
                       key=lambda x_: (x_["posicao"], -pub_wiki(x_, pts)[6], -(pub_wiki(x_, pts)[4] - pub_wiki(x_, pts)[5])))
        ordem = [campeao, vice] + [x_["clube"] for x_ in resto]
        fonte_ordem = ("RSSSF e Wikipédia (o campeão e o vice pela final; os outros pela posição no grupo, depois pontos e "
                       "saldo)")
        formato = (f"dois grupos de {len(etapas[0]['tb']['ativos'])} (turno e returno); final de ida e volta entre os "
                   "primeiros dos grupos (soma dos placares); os números da classificação são os dos grupos")
        return {"etapas": etapas, "jogos": jogos, "ordem": ordem, "formato": formato, "fonte_ordem": fonte_ordem,
                "numeros": None, "ogol": False}
    final = next((tb for tb in W["tbs"] if re.search(r"(?i)final standings", " / ".join(tb["caminho"] or []))), None)
    if final:
        ordem = [x["clube"] for x in final["ativos"] or final["times"]]
        fonte_ordem = "Wikipédia (classificação final, depois dos confrontos de colocação)"
    else:
        ordem = [x["clube"] for nome in ("Grupo do título", "Segunda fase", "Grupo de rebaixamento") for e in etapas
                 if e["fase"] == nome for x in e["tb"]["ativos"]]
        ordem += [x["clube"] for e in etapas for x in e["tb"]["ativos"] if x["clube"] not in ordem]
        fonte_ordem = "Wikipédia (grupo do título, depois o de rebaixamento)"
    formato = "fase regular; depois, o grupo do título e o de rebaixamento em turno e returno"
    return {"etapas": etapas, "jogos": jogos, "ordem": ordem, "formato": formato, "fonte_ordem": fonte_ordem,
            "numeros": None, "ogol": False}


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
    fora = [j for j in jogos if not {j["m"], j["v"]} <= liga]
    if fora:
        ocorr.append(f"{len(fora)} jogos do ogol com clube de fora da 1ª divisão (grupo de acesso e rebaixamento ou "
                     f"play-off com a 2ª divisão), fora do pacote; ex.: {fora[0]['m']} x {fora[0]['v']} ({fora[0]['data']})")
    jogos = [j for j in jogos if j not in fora]
    if t in EXCLUI_CLUBE:
        c, motivo = EXCLUI_CLUBE[t]
        ocorr.append(f"{c}: {motivo}; os {sum(1 for j in jogos if c in (j['m'], j['v']))} jogos dele ficam no pacote")
    fixos = [j for j in jogos if j.get("fase_fixa")]   # desempates, fora da fase regular e dos grupos
    if t in METADE and fixos:   # o play-off pela vaga na Conference League (desde 2020/21): fora do campeonato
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
        base = [j for j in regular if j["m"] in cs or j["v"] in cs]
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
    elif len(grupos_tb) == 2:   # desde 2015/16: play-off e play-out com a metade dos pontos da fase regular
        formato = (f"fase regular em turno e returno; depois, o play-off do título ({len(grupos_tb[0]['ativos'])} clubes) e o "
                   f"play-out ({len(grupos_tb[1]['ativos'])} clubes) em turno e returno, com a metade dos pontos da fase "
                   "regular (arredondada para cima)")
    else:
        formato = "fase regular em turno e returno; depois, um grupo final em turno e returno"
    if fixos:
        formato += "; desempate em jogo extra"
    return {"etapas": etapas, "jogos": jogos, "ordem": ordem, "formato": formato,
            "fonte_ordem": "Wikipédia (grupo do título, depois o de rebaixamento, depois a fase regular)", "numeros": None,
            "ogol": True}


# ------------------------------------------------------------------ artilheiros
def _nome_jogador(s: str) -> str:
    """"STEFAN DOBAY" -> "Stefan Dobay", "Gabriel Cristian IANCU" -> "Gabriel Cristian Iancu" (o sobrenome em maiúsculas
    marca o artilheiro na lista); os números romanos ficam ("Marin Radu II")."""
    return " ".join(w.capitalize() if w.isupper() and len(w) > 2 and not re.fullmatch(r"[IVX]+", w) else w
                    for w in re.sub(r"\s+", " ", s).strip().split(" "))


def artilheiros(ocorr) -> list[dict]:
    """roemtops.html, desde 1932/33: "1932-33: 1. STEFAN DOBAY (Ripensia Timisoara)   16" (o 1º lugar, com o nome em
    maiúsculas); empate no 1º lugar nas linhas seguintes sem número e com o nome em maiúsculas."""
    res, t, primeiro = [], None, False
    por_rot = {f"{x[:4]}-{x[5:]}" if "/" in x else x: x for x in LIGA}
    texto = rsssf_rou.texto(DADOS / "rsssf" / "roemtops.html")
    for l in texto.split("\n"):
        m = re.match(r"^(?:(\d{4}(?:-\d{2})?):?)?\s+(?:(\d+)\.\s+)?(\S.*?)\s+\((.*?)\)\s+(\d+)\b", l)
        if not m:
            if l.strip() and not l.startswith(" "):
                t, primeiro = None, False
            continue
        if m.group(1):
            t = por_rot.get(m.group(1))
        if t is None:
            continue
        if m.group(2):
            primeiro = m.group(2) == "1"
        elif not re.search(r"\b(?![IVX]+\b)[A-ZÀ-Þ]{3,}\b", m.group(3)):   # empate, mas não no 1º lugar
            primeiro = False
        if not primeiro:
            continue
        nome = _nome_jogador(m.group(3))
        clube_txt = re.split(r"\s*/\s*", m.group(4))[0]
        if "/" in m.group(4):
            ocorr[t].append(f"artilheiro por dois clubes na temporada ({m.group(4)}): fica o primeiro, {clube_txt}")
        c = nome_rs_1(clube_txt, t)
        if c is None:
            ocorr[t].append(f"artilheiro com o clube sem cadastro na lista da RSSSF: {nome} ({m.group(4)})")
        res.append({"temporada": t, "jogador": ARTILHEIROS_NOME.get(nome, nome), "clube": clubes.exibicao(c) if c else None,
                    "gols": int(m.group(5)), "fonte": "RSSSF (tablesr/roemtops.html)"})
    return res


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
    # clubes da 1ª divisão de cada temporada: só as tabelas dela (não as da 2ª divisão, do grupo intermediário ou dos
    # play-offs do mesmo artigo); "rebaixado" é quem não está na seguinte (AUT1-001)
    clubes_de = {t: {x["clube"] for tb in w["tbs"] if not fora_do_campeonato(tb) for x in tb["times"]}
                 for t, w in wikis.items()}
    ogol = {t: carregar_ogol(t) for t in LIGA + [PROXIMA] if t >= OGOL_DESDE
            and (DADOS / "ogol" / f"rou1_{t.replace('/', '-')}.json").exists()}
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
        for d, m, v, gm, gv, fase, obs, fonte in (lista if t in ogol else []):
            ogol[t].append({"data": d, "hora": None, "m": m, "v": v, "nm": m, "nv": v, "gm": gm, "gv": gv, "rodada": None,
                            "fonte": fonte, "fonte_id": None, "ogol": {"fase": "", "resultado": "", "id": None},
                            "fase": fase, "grupo": None, "especial": None, "obs": obs, "pen": None, "regular": False,
                            "fase_fixa": fase})

    mapa_espn = votar_espn(ogol, espn)

    for t in LIGA:
        ocorr[t].extend(EXPLICACOES.get(t, []))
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
                cand = [o for o in ogol[t] if (o["m"], o["v"], o["gm"], o["gv"]) == (j["m"], j["v"], j["gm"], j["gv"])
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
            est = (liga_wiki_fases if len(tabelas_liga(W)) > 1 else liga_wiki)(t, W, pts, ocorr[t])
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
            for k_, tr in enumerate(livres):
                if len(tr) != len(e_["tb"]["ativos"]):
                    continue
                f_ = []
                ok = casar_tabela.casar(tr, e_["tb"]["ativos"],
                                        lambda n: set(clubes.familia(nome_rs_1(n, t))) if nome_rs_1(n, t) else set(),
                                        lambda x: pub_rs(x)[1:6], lambda y: pub_wiki(y, pts)[1:6], f_)
                if ok:
                    e_["rs"], e_["fonte_rs"] = ok, url_rs
                    livres.pop(k_)
                    break
                faltam = faltam or f_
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
            # ---- decididos fora de campo (sem placar no ogol): placar da matriz da Wikipédia
            for j in jogos:
                chave_d = (t, j["m"], j["v"], j["data"]) if (t, j["m"], j["v"], j["data"]) in DECIDIDOS else (t, j["m"], j["v"])
                if chave_d in DECIDIDOS and len(chave_d) == 4 and not j.get("especial"):
                    j["gm"], j["gv"], motivo = DECIDIDOS[chave_d]
                    j["especial"], j["obs"] = "awd", f"resultado decidido fora de campo: {motivo}"
                    ocorr[t].append(f"{j['m']} x {j['v']} ({j['data']}): fica {j['gm']}-{j['gv']} ({motivo})")
                    continue
                if j["gm"] is not None or (t, j["m"], j["v"], j["data"]) in MESA:
                    continue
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
                if not cand:
                    raise SystemExit(f"{t}: jogo sem placar no ogol ({j['ogol']['resultado']}) e sem a matriz da Wikipédia: "
                                     f"{j['m']} x {j['v']} ({j['data']})")
                j["gm"], j["gv"] = cand[0]
                j["especial"] = "awd"
                j["obs"] = (f"resultado decidido fora de campo (no ogol: \"{j['ogol']['resultado']}\", sem placar); placar "
                            f"oficial pela matriz da Wikipédia")
                ocorr[t].append(f"{j['m']} x {j['v']} ({j['data']}): {j['ogol']['resultado']} no ogol; fica {j['gm']}-{j['gv']} "
                                f"pela matriz da Wikipédia")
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
                    if not (w["nota"] and re.search(r"(?i)awarded|walk ?over|forfeit", w["nota"])):
                        continue
                    par = [j for j in e["jogos"] if (j["m"], j["v"]) == (w["m"], w["v"])]
                    if any(j["especial"] and (j["gm"], j["gv"]) == (w["gm"], w["gv"]) for j in par):
                        continue   # já resolvido (jogo sem placar no ogol)
                    cand = [j for j in par if not j["especial"]]
                    orig = re.search(r"(?i)original result:?\s*(\d+)\s*[–-]\s*(\d+)", w["nota"])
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
            # ---- mando trocado pelo ogol (HUN1-007): o jogo do ogol que não está na matriz da Wikipédia e cujo par invertido
            # está, com os mesmos gols de cada clube (ou o mesmo placar escrito), fica com o mando da matriz
            for par in dict.fromkeys(frozenset((j["m"], j["v"])) for j in jogos if j["fonte"] == "ogol"):   # na ordem dos jogos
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
            rs_jogos = []   # (os jogos das páginas da RSSSF ficam fora: nomes curtos, sem a conferência jogo a jogo)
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
                            txt = f" (igual ao {' e à '.join(vt)})" if vt else ""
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
            # W.O. pelas notas da RSSSF: o ogol já traz o placar dado pela federação; aqui o jogo ganha a marca e a nota
            for a, b, nota in awd_rsssf(t):
                cand = [j for j in jogos if j["m"] in a and j["v"] in b and j["fonte"] == "ogol"]
                aw = re.search(r"awarded (\d+)[-:](\d+)", nota)
                if len(cand) > 1 and aw:
                    cand = [j for j in cand if (j["gm"], j["gv"]) == (int(aw.group(1)), int(aw.group(2)))]
                if len(cand) != 1:
                    ocorr[t].append(f"nota de W.O. da RSSSF sem um jogo do ogol: {sorted(a)} x {sorted(b)} [{nota}]")
                    continue
                j = cand[0]
                if not j["especial"]:
                    j["especial"] = "awd"
                    j["obs"] = (j["obs"] + "; " if j["obs"] else "") + f"resultado decidido fora de campo (RSSSF: \"{nota}\")"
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
                    e["jogos"].append(j)
                    jogos.append(j)
                    ocorr[t].append(f"{w['m']} x {w['v']} ({e['fase'].lower()}): o ogol não tem o jogo; entra "
                                    f"{w['gm']}-{w['gv']} pela matriz da Wikipédia, sem data")
            # ---- jogos que faltam no ogol: da matriz da Wikipédia, sem data
            tem = Counter((j["m"], j["v"]) for j in jogos)
            tem_par = Counter(frozenset((j["m"], j["v"])) for j in jogos)
            for (m, v), pl in mz_w.items():
                if not unica or not {m, v} <= {x["clube"] for x in e0["tb"]["ativos"]}:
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
                    jogos.append(j)
                    if e0["jogos"] is not jogos:   # (a lista da fase, que a conferência usa)
                        e0["jogos"].append(j)
                    ocorr[t].append(f"{m} x {v}: " + (f"no ogol, \"{anu['resultado']}\" sem placar ({anu['data']}); entra "
                                                      f"{gm}-{gv} pela matriz da Wikipédia" if anu else
                                                      f"o ogol não tem o jogo; entra {gm}-{gv} pela matriz da Wikipédia, "
                                                      f"sem data"))
            # ---- conferência: matriz da Wikipédia, football-data, RSSSF
            por_par = defaultdict(list)
            for j in jogos:
                if not j["fase"].startswith("Play-off"):   # (o play-off do título não está na matriz da liga)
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

        # ---- matriz da Wikipédia (antes do ogol) com o placar invertido num jogo: inverte só quando, com isso, os dois
        # clubes passam a fechar exatamente com as duas tabelas publicadas (a da Wikipédia e a da RSSSF), que concordam
        # entre si; não há outra fonte jogo a jogo (como no tch-1)
        if not era_ogol:
            # derrota para os dois (nota da matriz "lost by both teams", ou a RSSSF): o jogo fica sem placar, com o de campo
            # na observação, e conta uma derrota para cada, sem gols
            for e in etapas:
                for j in e["jogos"]:
                    k_ = (t, j["m"], j["v"])
                    if not (k_ in MATRIZ_DOIS or re.search(r"(?i)lost by both", j["obs"] or "")) or j["gm"] is None:
                        continue
                    motivo = MATRIZ_DOIS.get(k_) or "nota da matriz da Wikipédia: " + (j["obs"] or "").split(": ", 1)[-1]
                    j["obs"] = f"derrota para os dois (em campo {j['gm']}-{j['gv']}): {motivo}"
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
                if x["ajuste"] and EXCLUIDO.get(t, ("",))[0] != x["clube"]:   # (o excluído com os jogos anulados: sem ajuste)
                    ajuste[x["clube"]] = x["ajuste"]
                    if t in BONUS and x["ajuste"] > 0:
                        bonus[x["clube"]] = x["ajuste"]
                    elif not e["fase"].startswith("Grupo") and (t, x["clube"]) not in PONTOS_OFICIAIS                             and (t, x["clube"]) not in PUNICAO_DEVOLVIDA:
                        punicao[x["clube"]] = x["ajuste"]
            for x in e["rs"] or []:
                if x.get("casado_por", "nome") in casar_tabela.APELIDO_OK:   # nome sem casar de fato não vira apelido
                    nomes[x["clube"]][f"rsssf:{x['nome']}"].add(t)
            rot = f" ({e['grupo']})" if e["grupo"] else ""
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
            if not era_ogol and (len(etapas) == 1 or t in FINAL_GRUPOS):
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
            crits = ("media", "saldo", "confronto") if ano_inicio(t) < 1962 else ("saldo", "confronto", "media")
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
            if n_esp is not None and len(e["jogos"]) != n_esp:
                ocorr[t].append(f"{len(e['jogos'])} jogos{rot} para {len(tb['ativos'])} clubes (esperados {n_esp})")

        # ---- classificação final
        ordem = list(est["ordem"] or [x["clube"] for x in etapas[0]["tb"]["ativos"]])
        # o vencedor do jogo extra pelo título fica à frente (a tabela da Wikipédia de 1970/71 põe o Basel em 1º)
        fin_ = sorted((j for j in jogos if j["fase"] == "Desempate da final" and j["gm"] is not None and j["gm"] != j["gv"]),
                      key=lambda j: j["data"] or "")
        if fin_ and t not in TRIANGULAR:
            u = fin_[-1]
            venc, perd = (u["m"], u["v"]) if u["gm"] > u["gv"] else (u["v"], u["m"])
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
        todos = [j for j in jogos if not j["fase"].startswith(("Desempate", "Play-off", "Final", "Campeonato nacional"))]
        if t in ULTIMA_FASE:   # a tabela publicada da última fase (D-74); os eliminados antes, com os jogos da 1ª fase
            numeros = calcular([j for j in todos if j["fase"] == "Primeira fase"], pts)
            for e in etapas:
                if e["fase"] in ULTIMA_FASE[t]:
                    for x in e["tb"]["ativos"]:
                        q = pub_wiki(x, pts)
                        numeros[x["clube"]] = q[:6] + [pts[0] * q[1] + pts[1] * q[2] + pts[2] * q[3], 0]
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
        oficial = {x["clube"]: pub_wiki(x, pts)[6] for e in etapas if e["fase"].startswith("Grupo d") for x in e["tb"]["ativos"]}
        prox = LIGA[LIGA.index(t) + 1] if t != LIGA[-1] else PROXIMA
        if t == "1940/41":   # a guerra (sem campeonato de 1941/42 a 1945/46): quem caiu é a marca da Wikipédia
            prox = "-"
        for c, (pos_, motivo) in POSICAO_OFICIAL.get(t, {}).items():   # posição oficial fora da ordem da tabela
            ordem.remove(c)
            ordem.insert(pos_ - 1, c)
            ocorr[t].append(f"{c} em {pos_}º: {motivo}")
        if prox not in clubes_de:   # a temporada seguinte ainda não tem jogos (2027): a marca da Wikipédia
            rebaixados = {x["clube"] for e in etapas for x in e["tb"]["ativos"]
                          if x["status"] in ("R", "REL") or x["resultado"] in ("R", "REL")}
            rebaixados |= REBAIXADOS_SEM_SEGUINTE.get(t, (set(), ""))[0]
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
                       if x["status"] in ("R", "REL") or x["resultado"] in ("R", "REL")}
            if marca_w and marca_w != rebaixados:
                ocorr[t].append(f"rebaixados ({', '.join(sorted(rebaixados)) or '—'}) diferentes da marca da Wikipédia "
                                f"({', '.join(sorted(marca_w))})")
        campeao = ordem[0]
        nome_rs = camp_rs.get(t)
        if nome_rs and CAMPEAO_RSSSF.get(nome_rs, nome_rs_1(nome_rs, t)) != campeao:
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
            if (t, c) in NAO_REBAIXADOS:   # saiu da liga sem cair (D-18)
                obs.append(f"não caiu: {NAO_REBAIXADOS[(t, c)]}")
            if (t, c) in READMITIDOS and c not in rebaixados:   # (D-18 d)
                obs.append(f"rebaixado em campo, readmitido: {READMITIDOS[(t, c)]}")
            if c in REBAIXADOS_SEM_SEGUINTE.get(t, (set(), ""))[0]:
                obs.append(REBAIXADOS_SEM_SEGUINTE[t][1])
            if c in POSICAO_OFICIAL.get(t, {}):
                obs.append(POSICAO_OFICIAL[t][c][1])
            if t in VAGA_VENDIDA and c == VAGA_VENDIDA[t][0]:
                obs.append(f"linha oficial: soma os 17 jogos do {VAGA_VENDIDA[t][1]} (rodadas 1 a 17), que lhe vendeu a vaga; "
                           f"nos jogos, cada um com o seu clube (D-70)")
            if t in ANULADOS_CLUBE and c == ANULADOS_CLUBE[t][0]:
                obs.append(f"sem números: {ANULADOS_CLUBE[t][1]}")
            aj = (oficial[c] - p) if c in oficial else ajuste.get(c, 0) + b
            if (t, c) in PONTOS_OFICIAIS:   # (HUN1-011)
                aj = PONTOS_OFICIAIS[(t, c)][0] - p
                obs.append(PONTOS_OFICIAIS[(t, c)][1])
            if (t, c) in PUNICAO_DEVOLVIDA:
                obs.append(PUNICAO_DEVOLVIDA[(t, c)])
            tab["classificacao_final"].append({
                "temporada": t, "posicao": pos, "clube": clubes.exibicao(c), "jogos": j_, "vitorias": v_, "empates": e_,
                "derrotas": d_, "gols_pro": gp, "gols_contra": gc, "pontos": p + aj, "ajuste_pontos": aj,
                "situacao": "campeao" if c == campeao else "rebaixado" if c in rebaixados else None,
                "fonte": est["fonte_ordem"], "observacao": "; ".join(obs) or None})

        # ---- partidas, gols e cartões
        if era_ogol or all(j["data"] for j in jogos):
            jogos.sort(key=lambda j: (j["data"] or "9999", j["rodada"] or 0, ORDEM_FASES.get(j["fase"], 50), j["m"]))
        else:
            jogos.sort(key=lambda j: (ORDEM_FASES.get(j["fase"], 50), j["grupo"] or "", j["m"], j["v"]))
        gols_ano = autor_ano = 0
        rot_id = t.replace("/", "-")
        for i, j in enumerate(jogos, 1):
            pid = f"{rot_id}-{i:04d}"
            e, x = j.get("espn"), j.get("fd")
            if j["fonte"] != "ogol":
                for lado in ("m", "v"):
                    nomes[j[lado]][f"{'rsssf' if j['fonte'] == 'RSSSF' else 'wikipedia'}:{j['n' + lado]}"].add(t)
            # hora local (PE-T1, coleta/comum-europa/fuso.py): a da ESPN (UTC) quando casa no mesmo dia; senão, a do ogol
            # (hora_ogol); senão, a do football-data (horário do Reino Unido)
            hora_e = hora_o = hora_f = None
            if e:
                local = e["utc"].astimezone(LOCAL)
                if local.date().isoformat() == j["data"]:
                    hora_e = local.strftime("%H:%M")
            if j["hora"]:
                hora_o = hora_ogol(j["data"], j["hora"], t, f"{j['m']} x {j['v']}")
            if x and x.get("hora") and x.get("data"):
                hora_f = fuso.hora_local(x["data"], x["hora"], "football-data", "rou-1")
                if fuso.mudou_dia(x["data"], x["hora"], "football-data", "rou-1"):
                    ocorr[t].append(f"hora do football-data que passa da meia-noite no horário de Bucareste: "
                                    f"{j['m']} x {j['v']} ({x['data']} {x['hora']} no Reino Unido)")
            hora = escolher_hora(hora_e, hora_f, hora_o)
            contar_hora(hora_e, hora_o, hora_f, hora)
            if len({h for h in (hora_e, hora_f, hora_o) if h}) > 1:
                HORA_DIVERGE[t].append(f"{j['m']} x {j['v']} ({j['data']}: " + ", ".join(
                    f"{f_} {h_}" for f_, h_ in (("ESPN", hora_e), ("football-data", hora_f), ("ogol", hora_o)) if h_)
                    + f"; fica {hora})")
            fontes = [j["fonte"]] + (["football-data"] if x else []) + (["ESPN"] if e else [])
            ids = ([j["fonte_id"]] if j["fonte_id"] else []) + ([f"espn:{e['id']}"] if e else [])
            obs = j["obs"]
            if str(j.get("fonte_id") or "").removeprefix("ogol:") in FORA_DO_INTERVALO:
                obs = "; ".join(x_ for x_ in (obs, FORA_DO_INTERVALO[str(j["fonte_id"]).removeprefix("ogol:")]) if x_)
            elif (t, j["rodada"]) in INTERVALOS_RSSSF and j["data"]:   # D-245: o dia do ogol dentro do intervalo
                a_, b_ = INTERVALOS_RSSSF[(t, j["rodada"])]
                iv_ = {"tipo": "intervalo", "ini": a_, "fim": b_, "dias": [a_, b_], "incerto": False}
                d_, nota_ = intervalos.decidir(iv_, j["data"], "ogol")
                if d_:
                    obs = "; ".join(x_ for x_ in (obs, nota_) if x_)
            if j.get("pen"):
                obs = "; ".join(x_ for x_ in (obs, f"empate; {j['pen'][0]}-{j['pen'][1]} nos pênaltis (o vencedor ganhou 2 "
                                                   f"pontos e o perdedor 1)") if x_)
            tab["partidas"].append({
                "id": pid, "temporada": t, "fase": j["fase"], "grupo": j["grupo"], "rodada": j["rodada"], "data": j["data"],
                "hora": hora, "mandante": clubes.exibicao(j["m"]), "visitante": clubes.exibicao(j["v"]),
                "gols_mandante": j["gm"], "gols_visitante": j["gv"],
                "penaltis_mandante": j["pen"][0] if j.get("pen") else None,
                "penaltis_visitante": j["pen"][1] if j.get("pen") else None,
                "resultado_especial": j["especial"], "estadio": (e or {}).get("estadio"), "cidade": (e or {}).get("cidade"),
                "publico": (e or {}).get("publico") or None, "fonte": " + ".join(fontes), "fonte_id": "|".join(ids) or None,
                "gols_texto": None, "observacao": obs, "arbitro": None, "_derrota_dois": bool(j.get("dois"))})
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
                                            "acrescimo": ac, "tipo": tipo, "fonte": "RSSSF"})
                autor_ano += j["gm"] + j["gv"]

        # ---- classificação rodada a rodada (era do ogol)
        reg = [j for j in jogos if j["fase"] in ("Liga", "Fase regular")]
        if era_ogol and reg and all(j["rodada"] for j in reg):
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
        pun = "; ".join(f"{c} {v:+d} pontos" for c, v in punicao.items())
        metade = t in METADE
        obs_ed = [x for x in (
            f"punições: {pun}" if pun else "",
            f"pontos de bônus {BONUS.get(t, '')} (em ajuste_pontos): "
            + "; ".join(f"{c} {v}" for c, v in bonus.items()) if bonus else "",
            "pontos oficiais da RSSSF e do magyarfutball: " + "; ".join(f"{c}, {pt} ({m})" for (t_, c), (pt, m)
                                                                           in PONTOS_OFICIAIS.items() if t_ == t)
            if any(t_ == t for t_, _ in PONTOS_OFICIAIS) else "",
            "; ".join(f"{c}: {m}" for (t_, c), m in PUNICAO_DEVOLVIDA.items() if t_ == t),
            DIVERGENCIAS.get(t, ""),
            "pontos da fase regular divididos ao meio (arredondados para cima) no início do play-off e do play-out (a "
            "diferença fica em ajuste_pontos)"
            if metade else "",
            "empate decidido nos pênaltis: 2 pontos ao vencedor e 1 ao perdedor (o ponto a mais em ajuste_pontos)"
            if t in PENALTIS else "",
        ) if x]
        tab["edicoes"].append({
            "temporada": t, "ano_inicio": ano_inicio(t), "ano_fim": ano_fim(t), "nome_oficial": nome_oficial(t),
            "num_clubes": len(ordem), "pontos_vitoria": pts[0],
            "pontos_empate": pts[1] if pts == (3, 2, 1) else None, "pontos_derrota": pts[2] if pts == (3, 2, 1) else None,
            "formato": est["formato"], "campeao": clubes.exibicao(campeao), "vice": clubes.exibicao(ordem[1]),
            "co_campeao": None,
            "fontes": (("RSSSF + Wikipédia" if etapas else "RSSSF")
                       if not era_ogol else
                       "ogol + Wikipédia" + (" + RSSSF" if pagina_rsssf(t) else "") + (" + football-data" if t in fd else "")
                       + (" + ESPN" if t in espn else "")),
            "observacao": "; ".join(obs_ed) or None, "oficial": None})
        crit_txt = {"saldo": "pontos, saldo de gols", "media": "pontos, média de gols (goal average)",
                    "confronto": "pontos, confronto direto, saldo de gols"}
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
            ida_volta = f.startswith("Play-off") or f == "Final"
            fases_ed[f] = {"temporada": t, "fase": f, "tipo": "mata_mata", "num_grupos": None,
                           "formato_serie": "ida_volta" if ida_volta else "jogo_unico",
                           "criterio": "soma dos placares; empate, jogo extra ou sorteio" if ida_volta else
                           "jogo único; empate, jogo extra"}
        for k, f in enumerate(sorted(fases_ed, key=lambda f: ORDEM_FASES.get(f, 50)), 1):
            tab["fases"].append({"ordem": k, **fases_ed[f]})
        # jogos esperados pela tabela publicada (só nas temporadas de uma fase sem a fase nacional e sem desempates): a ficha
        # lista as temporadas com jogos a menos ou a mais (HUN1-020)
        esperados = (sum(pub_wiki(x, pts)[0] for x in etapas[0]["tb"]["ativos"]) // 2
                     if len(etapas) == 1 and t not in FASE_NACIONAL and not any(j["fase"] != etapas[0]["fase"] for j in jogos)
                     else None)
        for tipo, txt in (("dia", "passa da meia-noite no horário de Bucareste"),
                          ("fora", "cai antes das 08:00 ou depois das 22:59 no horário local")):
            js_m = MARCAS.get((t, tipo), [])
            if js_m:
                ocorr[t].append(f"hora do ogol que {txt} (a marca de hora desconhecida do ogol), fica sem hora: "
                                + (f"{len(js_m)} jogos" if len(js_m) > 5 else "; ".join(js_m)))
        if HORA_DIVERGE.get(t):   # PE-57: sem duas fontes de acordo, o football-data vence o ogol
            js_h = HORA_DIVERGE[t]
            ocorr[t].append(f"{len(js_h)} jogo{'s' if len(js_h) > 1 else ''} com a hora do football-data diferente da do ogol "
                            f"(fica a do football-data, PE-57): " + "; ".join(js_h[:5])
                            + (f"; e mais {len(js_h) - 5}" if len(js_h) > 5 else ""))
        tab["conferencia"].append({"temporada": t, "jogos": len(jogos), "jogos_esperados": esperados, "tabelas_conferidas": conferidas,
                                   "tabelas_divergentes": divergentes, "gols": gols_ano, "gols_com_autor": autor_ano,
                                   "observacao": f"campeão {clubes.exibicao(campeao)}; lista da RSSSF: {nome_rs or '—'}"})
        linhas_rel.append((t, len(ordem), len(jogos), gols_ano, autor_ano, conferidas, divergentes, clubes.exibicao(campeao),
                           pun))
        print(f"{t}: {len(jogos)} jogos, {len(ordem)} clubes, tabelas {conferidas} ok / {divergentes} div, autores {autor_ano}, "
              f"campeão {clubes.exibicao(campeao)}", flush=True)

    linhas_rel += montar_antigas(tab, nomes, ocorr, camp_rs)   # 1909/10 a 1920/21: só a tabela final
    linhas_rel += montar_mata(tab, nomes, ocorr, camp_rs)      # 1921/22 a 1931/32: o mata-mata nacional
    if set(CORRIGE_MATRIZ) - USADOS_MATRIZ:
        raise SystemExit(f"correção de placar da matriz sem o jogo: {sorted(set(CORRIGE_MATRIZ) - USADOS_MATRIZ)}")
    for c, (cidade, pais) in sorted(clubes.CLUBES.items()):
        if c in nomes:
            tab["clubes"].append({"clube": clubes.exibicao(c), "regiao": None, "cidade": cidade, "pais": pais,
                                  "nomes_fonte": "|".join([f"{k}:{faixa(v)}" for k, v in sorted(nomes[c].items())]
                                                          + [f"epoca:{n}:{a}-{b}" if a != b else f"epoca:{n}:{a}"
                                                             for n, a, b in EPOCAS.get(clubes.exibicao(c), [])])})
    tab["paises"] = [{"codigo": "ROU", "nome": "Romênia", "confederacao": "UEFA"},
                     {"codigo": "UKR", "nome": "Ucrânia", "confederacao": "UEFA"},
                     {"codigo": "MDA", "nome": "Moldávia", "confederacao": "UEFA"}]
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
    relatorio(linhas_rel, ocorr, tab, criterios, mapa_espn)


# ------------------------------------------------------------------ torneios de Bucareste e Ploiești (1909/10-1920/21)
def montar_antigas(tab: dict, nomes: dict, ocorr: dict, camp_rs: dict) -> list[tuple]:
    """Os torneios de 1909/10 a 1920/21, que davam o título: só a tabela final da Wikipédia (sem os jogos; a RSSSF tem
    só alguns resultados). A classificação e os números são os da tabela publicada."""
    linhas = []
    for t in ANTIGAS:
        ocorr[t].extend(EXPLICACOES.get(t, []))
        W = ler_wiki(t)
        tb = max(W["tbs"], key=lambda tb: len(tb["ativos"]))
        sem_cadastro(t, [tb])
        pts = DOIS
        campeao = tb["ativos"][0]["clube"]
        nome_rs = camp_rs.get(t)
        if nome_rs and nome_rs_1(nome_rs, t) != campeao:
            ocorr[t].append(f"campeão diferente na lista de campeões da RSSSF: {nome_rs} (tabela: {campeao})")
        sem_gols = any(x["gols_pro"] is None for x in tb["ativos"])
        if sem_gols:
            ocorr[t].append("a tabela da Wikipédia não traz os gols (\"–\"): ficam sem gols")
        jogos_ = [pub_wiki(x, pts)[0] for x in tb["ativos"]]
        if sum(jogos_) % 2 or len(set(jogos_)) > 1:
            ocorr[t].append(f"a tabela da Wikipédia tem números de jogos diferentes entre os clubes ({', '.join(map(str, jogos_))}): "
                            "o torneio não foi completado ou a fonte está incompleta; ficam os números publicados")
        for x in tb["ativos"]:
            nomes[x["clube"]][f"wikipedia:{x['nome']}"].add(t)
            j_, v_, e_, d_, gp, gc, p = pub_wiki(x, pts)
            tab["tabelas_publicadas"].append({
                "temporada": t, "fase": "Liga", "grupo": None, "posicao": x["posicao"], "nome_fonte": x["nome"],
                "clube": clubes.exibicao(x["clube"]), "jogos": j_, "vitorias": v_, "empates": e_, "derrotas": d_,
                "gols_pro": gp, "gols_contra": gc, "pontos": p, "fonte": url_wiki(t)})
            tab["classificacao_final"].append({
                "temporada": t, "posicao": x["posicao"], "clube": clubes.exibicao(x["clube"]), "jogos": j_, "vitorias": v_,
                "empates": e_, "derrotas": d_, "gols_pro": gp, "gols_contra": gc, "pontos": p, "ajuste_pontos": x["ajuste"] or 0,
                "situacao": "campeao" if x["clube"] == campeao else None, "fonte": "Wikipédia (tabela final)",
                "observacao": "números da tabela publicada (sem os jogos)"})
        tab["fases"].append({"temporada": t, "ordem": 1, "fase": "Liga", "tipo": "liga", "num_grupos": None,
                             "formato_serie": "pontos_corridos", "criterio": "pontos"})
        tab["edicoes"].append({
            "temporada": t, "ano_inicio": ano_inicio(t), "ano_fim": ano_fim(t), "nome_oficial": nome_oficial(t),
            "num_clubes": len(tb["ativos"]), "pontos_vitoria": 2, "pontos_empate": None, "pontos_derrota": None,
            "formato": "torneio em pontos corridos entre clubes de Bucareste e Ploiești; só a tabela final (sem os jogos)",
            "campeao": clubes.exibicao(campeao), "vice": clubes.exibicao(tb["ativos"][1]["clube"]), "co_campeao": None,
            "fontes": "Wikipédia + RSSSF", "observacao": "; ".join(EXPLICACOES.get(t, [])) or None, "oficial": None})
        tab["conferencia"].append({"temporada": t, "jogos": 0, "jogos_esperados": None, "tabelas_conferidas": 0,
                                   "tabelas_divergentes": 0, "gols": 0, "gols_com_autor": 0,
                                   "observacao": f"campeão {clubes.exibicao(campeao)}; lista da RSSSF: {nome_rs or '—'}; só a "
                                                 f"tabela final, sem os jogos"})
        linhas.append((t, len(tb["ativos"]), 0, 0, 0, 0, 0, clubes.exibicao(campeao), ""))
        print(f"{t}: tabela final, {len(tb['ativos'])} clubes, campeão {campeao}", flush=True)
    return linhas


# ------------------------------------------------------------------ campeonato nacional em mata-mata (1921/22-1931/32)
def calcular_copa(jogos: list[dict]) -> dict[str, list[int]]:
    t = defaultdict(lambda: [0] * 7)
    for j in jogos:
        if j["gm"] is None or j["especial"]:
            continue
        for c, gp, gc in ((j["m"], j["gm"], j["gv"]), (j["v"], j["gv"], j["gm"])):
            x = t[c]
            x[0] += 1; x[4] += gp; x[5] += gc
            x[1 if gp > gc else 2 if gp == gc else 3] += 1
            x[6] += 2 if gp > gc else 1 if gp == gc else 0
    return t


def montar_mata(tab: dict, nomes: dict, ocorr: dict, camp_rs: dict) -> list[tuple]:
    """O campeonato nacional de 1921/22 a 1931/32: os jogos da fase nacional pela RSSSF (roemhist.html; as fases regionais
    ficam de fora), com data, mando, estádio, árbitro e gols das fichas da Wikipédia quando ela tem o jogo (o mesmo par e o
    mesmo placar). Classificação como no ger-1 antes da Bundesliga: o campeão, o vice, depois a fase alcançada e a campanha."""
    ORDEM = rsssf_rou.ORDEM
    hist = rsssf_rou.texto(DADOS / "rsssf" / "roemhist.html")
    linhas = []
    for t in MATA:
        ocorr[t].extend(EXPLICACOES.get(t, []))
        fichas = []
        for f in wiki_gre.ler(texto_wiki(t))["jogos"]:
            if f["fonte"] != "ficha":
                continue
            m = clubes.link(f["tm"], f["nm"], t) or clubes.esd(f["nm"], t)
            v = clubes.link(f["tv"], f["nv"], t) or clubes.esd(f["nv"], t)
            if m and v:
                fichas.append(dict(f, m=m, v=v))
        jogos = []
        for x in rsssf_rou.mata(hist, t):
            if x["bye"]:
                ocorr[t].append(f"{x['fase'].lower()}: {x['nm']} passou sem jogo (bye)")
                continue
            m, v = nome_rs_1(x["nm"], t), nome_rs_1(x["nv"], t)
            if m is None or v is None:
                raise SystemExit(f"{t}: clube do mata-mata da RSSSF sem cadastro: {x['nm']} x {x['nv']}")
            nomes[m][f"rsssf:{x['nm']}"].add(t)
            nomes[v][f"rsssf:{x['nv']}"].add(t)
            for k, pl in enumerate(x["placares"]):
                j = {"m": m, "v": v, "nm": x["nm"], "nv": x["nv"], "fase": x["fase"], "extra": k > 0, "data": None,
                     "estadio": None, "arbitro": None, "gols": ([], []), "especial": None, "obs": [], "ficha": False}
                if pl == "wo":
                    j["gm"] = j["gv"] = None
                else:
                    j["gm"], j["gv"] = pl
                if x["nota"]:
                    j["obs"].append(f"nota da RSSSF: {x['nota']}")
                jogos.append(j)
        # a ficha da Wikipédia do mesmo jogo (o par e o placar, num sentido ou no outro): data, mando, estádio, árbitro, gols
        usadas = set()
        for j in jogos:
            if j["gm"] is None:
                continue
            for i, f in enumerate(fichas):
                if i in usadas:
                    continue
                if (f["m"], f["v"], f["gm"], f["gv"]) == (j["m"], j["v"], j["gm"], j["gv"]):
                    inv = False
                elif (f["v"], f["m"], f["gv"], f["gm"]) == (j["m"], j["v"], j["gm"], j["gv"]):
                    inv = True
                else:
                    continue
                usadas.add(i)
                if inv:
                    j["m"], j["v"], j["nm"], j["nv"], j["gm"], j["gv"] = j["v"], j["m"], j["nv"], j["nm"], j["gv"], j["gm"]
                j.update(data=f["data"], estadio=f["estadio"] or f["local"], arbitro=f["arbitro"], ficha=True,
                         gols=([(n, mi, None, "normal") for n, mi in f["gols_m"]], [(n, mi, None, "normal") for n, mi in f["gols_v"]]))
                nomes[j["m"]][f"wikipedia:{f['nm']}"].add(t)
                nomes[j["v"]][f"wikipedia:{f['nv']}"].add(t)
                break
        sobra = [f for i, f in enumerate(fichas) if i not in usadas]
        if sobra:
            ocorr[t].append(f"{len(sobra)} fichas da Wikipédia sem o jogo da RSSSF (fase regional ou placar diferente; fora do "
                            f"pacote): " + "; ".join(f"{f['m']} {f['gm']}-{f['gv']} {f['v']} ({f['data']})" for f in sobra[:4]))
        campeao = nome_rs_1(camp_rs[t], t) if t in camp_rs else None
        if campeao is None:
            raise SystemExit(f"{t}: campeão da RSSSF sem cadastro: {camp_rs.get(t)}")
        # W.O.: o vencedor é quem joga a fase seguinte; na final, o campeão da lista da RSSSF
        for j in jogos:
            if j["gm"] is not None:
                continue
            k = ORDEM.index(j["fase"])
            depois = {c for y in jogos if ORDEM.index(y["fase"]) > k for c in (y["m"], y["v"])}
            venc = [c for c in (j["m"], j["v"]) if c in depois] or ([campeao] if j["fase"] == "Final" else [])
            if len(venc) != 1:
                j["especial"] = "n/p"
                j["obs"].append("não disputado (nenhum dos dois segue no campeonato)")
                ocorr[t].append(f"{j['m']} x {j['v']} ({j['fase'].lower()}): W.O. sem vencedor nas fases seguintes; n/p")
                continue
            j["especial"], j["vencedor"] = "wo", venc[0]
            j["obs"].append(f"vitória de {clubes.exibicao(venc[0])} sem jogo (W.O.)")
        finais = [j for j in jogos if j["fase"] == "Final"]
        ult = finais[-1] if finais else None

        def vencedor(j):
            if j.get("vencedor"):
                return j["vencedor"]
            if j["gm"] is None or j["gm"] == j["gv"]:
                return None
            return j["m"] if j["gm"] > j["gv"] else j["v"]
        if ult is None or vencedor(ult) != campeao:
            ocorr[t].append(f"campeão da lista da RSSSF ({campeao}) diferente do vencedor da final lida "
                            f"({vencedor(ult) if ult else '—'})")
        vice = next((c for c in (ult["m"], ult["v"]) if c != campeao), None) if ult else None
        calc = calcular_copa(jogos)
        prof = defaultdict(int)
        for j in jogos:
            for c in (j["m"], j["v"]):
                prof[c] = max(prof[c], ORDEM.index(j["fase"]))
        ordem = sorted(prof, key=lambda c: (c != campeao, c != vice, -prof[c], -calc[c][6], -(calc[c][4] - calc[c][5]),
                                            -calc[c][4], clubes.exibicao(c)))
        for pos, c in enumerate(ordem, 1):
            x = calc[c]
            tab["classificacao_final"].append({
                "temporada": t, "posicao": pos, "clube": clubes.exibicao(c), "jogos": x[0], "vitorias": x[1], "empates": x[2],
                "derrotas": x[3], "gols_pro": x[4], "gols_contra": x[5], "pontos": x[6], "ajuste_pontos": 0,
                "situacao": "campeao" if c == campeao else None,
                "fonte": "RSSSF (mata-mata nacional; campeão oficial em 1º, vice em 2º, depois a fase alcançada)",
                "observacao": f"parou em: {ORDEM[prof[c]]}" if c not in (campeao, vice) else None})
        fases_ed = list(dict.fromkeys(j["fase"] for j in sorted(jogos, key=lambda j: ORDEM.index(j["fase"]))))
        for k, f in enumerate(fases_ed, 1):
            tab["fases"].append({"temporada": t, "ordem": k, "fase": f, "tipo": "mata_mata", "num_grupos": None,
                                 "formato_serie": "jogo_unico", "criterio": "jogo único; empate, novo jogo"})
        jogos.sort(key=lambda j: (ORDEM.index(j["fase"]), j["data"] or "9999", j["extra"], j["m"]))
        gols_ano = autor_ano = 0
        rot_id = t.replace("/", "-")
        for i, j in enumerate(jogos, 1):
            pid = f"{rot_id}-{i:04d}"
            obs = j["obs"] + (["jogo de desempate (o anterior empatou)"] if j["extra"] else []) + \
                ([] if j["ficha"] else ["sem data; mando não informado (a ordem é a da RSSSF)"])
            tab["partidas"].append({
                "id": pid, "temporada": t, "fase": j["fase"], "grupo": None, "rodada": None, "data": j["data"], "hora": None,
                "mandante": clubes.exibicao(j["m"]), "visitante": clubes.exibicao(j["v"]),
                "gols_mandante": j["gm"], "gols_visitante": j["gv"], "penaltis_mandante": None, "penaltis_visitante": None,
                "resultado_especial": j["especial"], "estadio": j["estadio"], "cidade": None, "publico": None,
                "fonte": "RSSSF + Wikipédia" if j["ficha"] else "RSSSF", "fonte_id": None, "gols_texto": None,
                "observacao": "; ".join(obs) or None, "arbitro": j["arbitro"], "_derrota_dois": False})
            if j["gm"] is not None:
                gols_ano += j["gm"] + j["gv"]
                if (len(j["gols"][0]), len(j["gols"][1])) == (j["gm"], j["gv"]) and j["gm"] + j["gv"]:
                    for c, lista in zip((j["m"], j["v"]), j["gols"]):
                        for nome, mi, ac, tipo in lista:
                            tab["gols"].append({"partida_id": pid, "clube": clubes.exibicao(c), "jogador": nome, "minuto": mi,
                                                "acrescimo": ac, "tipo": tipo, "fonte": "Wikipédia"})
                    autor_ano += j["gm"] + j["gv"]
                elif j["gols"][0] or j["gols"][1]:
                    ocorr[t].append(f"autores da ficha da Wikipédia não batem com o placar: {j['m']} {j['gm']}-{j['gv']} {j['v']}")
        tab["edicoes"].append({
            "temporada": t, "ano_inicio": ano_inicio(t), "ano_fim": ano_fim(t), "nome_oficial": nome_oficial(t),
            "num_clubes": len(ordem), "pontos_vitoria": 2, "pontos_empate": None, "pontos_derrota": None,
            "formato": "mata-mata entre os campeões regionais (jogo único; empate, novo jogo)",
            "campeao": clubes.exibicao(campeao), "vice": clubes.exibicao(vice) if vice else None, "co_campeao": None,
            "fontes": "RSSSF + Wikipédia", "observacao": None, "oficial": None})
        tab["conferencia"].append({"temporada": t, "jogos": len(jogos), "jogos_esperados": None, "tabelas_conferidas": 0,
                                   "tabelas_divergentes": 0, "gols": gols_ano, "gols_com_autor": autor_ano,
                                   "observacao": f"campeão {clubes.exibicao(campeao)}; lista da RSSSF: {camp_rs.get(t, '—')}"})
        linhas.append((t, len(ordem), len(jogos), gols_ano, autor_ano, 0, 0, clubes.exibicao(campeao), ""))
        print(f"{t}: mata-mata, {len(jogos)} jogos ({sum(j['ficha'] for j in jogos)} com ficha), {len(ordem)} clubes, "
              f"campeão {campeao}", flush=True)
    return linhas


def relatorio(linhas, ocorr, tab, criterios, mapa_espn) -> None:
    jogos = len(tab["partidas"])
    gols = sum(int(x["gols_mandante"] or 0) + int(x["gols_visitante"] or 0) for x in tab["partidas"])
    cr = Counter(c for c, _ in criterios.values())
    out = [
        "# Campeonato Romeno — coleta de dados", "",
        "Gerado por `python coleta/rou-1/importar.py`. Pacote em `data/coleta/rou-1/pacote/`.", "",
        f"**Edições:** {len(linhas)}: os 108 títulos da lista da RSSSF e da Wikipédia — os torneios de Bucareste e Ploiești "
        "de 1909/10 a 1920/21 (9; sem 1916-1919, guerra), o campeonato nacional em mata-mata entre os campeões regionais de "
        "1921/22 a 1931/32 (11) e a Divizia A / Liga I de 1932/33 a 2025/26 (88; sem 1941/42 a 1945/46, guerra). Ficam de "
        "fora o torneio de guerra de 1942/43 (não oficial), as fases regionais de 1921/22 a 1931/32 e 2026/27.", "",
        f"**Total:** {jogos} jogos, {gols} gols, {len(tab['clubes'])} clubes. Sem a ESPN: os autores dos gols só nas fichas "
        "da Wikipédia do mata-mata de 1921/22 a 1931/32.", "",
        texto_hora(), "",
        "**Fontes:**",
        "- Wikipédia (en): tabela final dos torneios de 1909/10 a 1920/21; fichas do mata-mata (data, estádio, árbitro, "
        "gols); matriz de resultados da Divizia A (base dos jogos de 1932/33 a 1940/41 e de 1954) e tabelas (ordem oficial, "
        "punições);",
        "- RSSSF: os jogos do mata-mata nacional e a final dos anos de dois grupos (roemhist.html), as tabelas finais "
        "(roemhist.html até 1997/98 e a página de cada temporada desde 1998/99), a lista de campeões e de artilheiros;",
        "- ogol (zerozero): base dos jogos desde 1946/47 (menos 1954), com data, hora e rodada; calendários em "
        "`data/cache/ogol-rou-1/`;",
        "- football-data (desde 2012/13): conferência de placar e hora.", "",
        "**Regras:** cada tabela publicada (Wikipédia e RSSSF, casadas pelo nome e pelos números) é comparada com a tabela "
        "calculada dos jogos. Pontos 2-1-0 até 1993/94 e 3-1-0 desde 1994/95. Rebaixado = clube que não está na 1ª divisão "
        "na temporada seguinte, depois de buscar o motivo (fusão, desistência e retirada viram \"não caiu\"); em 1940/41 "
        "(antes da guerra), a marca da Wikipédia. Mando invertido no ogol: vale a matriz da Wikipédia quando ela tem o par ao "
        "contrário com o mesmo placar. Mata-mata: o vencedor do W.O. é quem joga a fase seguinte; na final, o campeão da "
        "RSSSF.", "",
        "**Formatos:** torneios em pontos corridos (só a tabela) até 1920/21; mata-mata em jogo único (empate, novo jogo) de "
        "1921/22 a 1931/32; Divizia A em turno e returno desde 1932/33, com dois grupos e final de ida e volta em 1932/33, "
        "1933/34 e 1937/38 (o campeão e o vice pela final; os outros pela posição no grupo), de ano civil de 1950 a 1956; "
        "desde 2015/16, play-off do título e play-out depois da fase regular, com a metade dos pontos dela (arredondada para "
        "cima).", "",
        f"**Desempate:** o critério calculado que reproduz a ordem oficial (saldo em {cr['saldo']} tabelas, confronto direto "
        f"em {cr['confronto']}, média de gols em {cr['media']}).", "",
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
        "- Cadastro em `coleta/comum-europa/clubes_rou.py` (identidade 1, Guilherme, 16/12/2026), pelo alvo do link da "
        "Wikipédia e pela lista de campeões dela: FCSB = ASA, CSCA, CCA, Steaua e FCSB; Universitatea Craiova (CS U Craiova) "
        "até 1990/91 e desde 2013/14, FC U Craiova 1948 de 1991/92 a 2011/12 e desde 2021/22; Farul Constanța (o antigo, até "
        "2008/09) e FCV Farul Constanța (o Viitorul, desde 2012/13); Petrolul com o Juventus București; Prahova com o United "
        "Ploiești; Jiul com o UCAS Petroșani; Progresul com o Național; o Dinamo Orașul Stalin = Dinamo Brașov.",
        "- Nas fontes sem link (ogol, RSSSF, football-data), o código do ogol e os padrões do cadastro (`OGOL`, `PADROES`), "
        "com a regra da temporada para os clubes que dividem um código ou um nome (Craiova, Farul, Târgu Mureș, Iași).",
        "- Os nomes de cada fonte, com as temporadas, estão em `nomes_fonte` do `clubes.csv`; os nomes da época, nas entradas "
        "`epoca:`.", "",
        "## O que não deu para coletar", "",
        "- **Jogos de 1909/10 a 1920/21:** só a tabela final (a RSSSF tem resultados soltos de alguns torneios).",
        "- **Datas de 1932/33 a 1940/41 e de 1954:** o ogol não tem os jogos; a Wikipédia e a RSSSF só têm a matriz.",
        "- **Autores dos gols e cartões:** sem a ESPN; só os das fichas da Wikipédia no mata-mata.",
    ]
    RELATORIO.parent.mkdir(parents=True, exist_ok=True)
    RELATORIO.write_text("\n".join(out) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
