"""Monta o pacote do campeonato norte-irlandês (nir-1), 1890/91 a 2025/26, e o relatório docs/coleta/nir-1.md.

Escopo (Guilherme, 23/12/2026, opção A e identidade 1): ver coleta/nir-1/edicoes.py. Pelo calendário do ogol (data, hora e
rodada) desde que ele tem os jogos (2003/04), conferido com a matriz de resultados da Wikipédia (en) e com as rodadas da
RSSSF (voto); as trocas pela matriz só ficam quando melhoram a conferência da temporada inteira (trava do isr-1). Antes, a
matriz, sem datas, conferida com as tabelas finais da RSSSF (nilhist.html e as páginas das temporadas), com a rodada e a
data da RSSSF desde 1995/96 (casar_rsssf). Gols: ESPN (nir.1, desde 2008/09) e a página da RSSSF de 2004/05. Campeões: RSSSF
(nilchamp.html); artilheiros: RSSSF (niltops.html). Os desempates pelo título, pelas fichas dos artigos da Wikipédia.

Uso: python coleta/nir-1/importar.py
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
sys.path.append(str(AQUI.parent / "gre-1"))   # fichas e seções da Wikipédia, no fim da busca
import clubes_nir as clubes  # noqa: E402
import casar_tabela  # noqa: E402
import fuso  # noqa: E402
import notas_wiki  # noqa: E402
import wiki_gre  # noqa: E402
from edicoes import (DADOS, GRUPOS, INTERROMPIDA, OGOL_DESDE, PROXIMA, RAIZ, TEMPORADAS, ano_fim, ano_inicio,  # noqa: E402
                     nome_oficial, rsssf_nome, rsssf_url, wiki_titulo)
from pacote import gravar  # noqa: E402
from wiki_tabela import _fecha, _num, limpar  # noqa: E402
from wiki_tabela import resultados as wiki_resultados  # noqa: E402
from wiki_tabela import tabelas as wiki_tabelas  # noqa: E402


PACOTE = DADOS / "pacote"
RELATORIO = RAIZ / "docs" / "coleta" / "nir-1.md"
OSLO = ZoneInfo("Europe/London")   # fuso de Belfast (o nome vem do importador do nor-1): a data local dos jogos da ESPN
SLUG = "nir-1"
# PE-T1 (Guilherme, 24/12/2026): a hora do pacote é a local (Belfast). O ogol dá a hora no horário de Brasília: vai para o
# fuso da liga pelo fuso.hora_local. Nos jogos sem hora, o ogol mostra a meia-noite do dia seguinte na Europa Central ou em
# Lisboa, no horário de Brasília (19:00, 20:00, 21:00 ou 22:00, conforme os horários de verão): esses ficam sem hora.
BRASILIA = ZoneInfo("America/Sao_Paulo")
MEIA_NOITE_OGOL: set = set()   # códigos do ogol com a meia-noite no lugar da hora
OGOL_CRU: dict[str, tuple] = {}   # código do ogol -> (data, hora) como vêm do ogol (para a PE-55 no jogo que entra de outro jeito)
HORA_TROCADA: dict[str, list[str]] = defaultdict(list)   # jogos com outra hora que a do ogol pela PE-57 (hora_jogo)
HORA_PE55: dict[str, list[str]] = defaultdict(list)   # jogos sem hora que ficam com a do ogol pela PE-55 (hora_jogo)
CONF_HORA: dict[str, tuple[int, int]] = {}   # temporada -> (jogos com a hora do ogol e a da ESPN, iguais)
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


def hora_espn(j: dict, e: dict | None) -> str | None:
    """A hora local da ESPN (UTC), quando o jogo dela cai no dia do jogo e tem o mesmo placar (a ESPN de 2025/26 tem placares
    0-0 de reserva)."""
    if not e or not j["data"]:
        return None
    local = e["utc"].astimezone(OSLO)
    if local.date().isoformat() != j["data"] or (not j["especial"] and (e["gm"], e["gv"]) != (j["gm"], j["gv"])):
        return None
    return local.strftime("%H:%M")


def hora_jogo(t: str, j: dict, e: dict | None) -> str | None:
    """Hora local do jogo pela ordem única das fontes (PE-57, decisão do Guilherme de 25/12/2026): duas fontes que
    concordam valem contra uma; sem isso, a ESPN, depois o ogol (a liga não tem o football-data). Antes, só a do ogol. O
    jogo sem hora em nenhuma das duas fica com a do ogol que não entrou por vir de outro jeito (o jogo com a derrota para
    os dois, DERROTA_DOIS) pela PE-55: só na temporada em que o ogol bate com a ESPN em 95% ou mais dos jogos conferidos
    (pelo menos 20), e nunca a hora desconhecida do ogol (a meia-noite da Europa vista de Brasília, a que muda o dia) nem
    a de antes das 08:00 locais."""
    h_es, h_og = hora_espn(j, e), j["hora"]
    if not h_es and not h_og and (j["fonte_id"] or "").startswith("ogol:") and j["data"]:
        d, h = OGOL_CRU.get(j["fonte_id"][5:], (None, None))
        n, ig = CONF_HORA.get(t, (0, 0))
        if d == j["data"] and h and n >= 20 and ig >= 0.95 * n and not meia_noite_ogol(d, h) \
                and not fuso.mudou_dia(d, h, "ogol", SLUG) and h[:5] != "00:00":
            loc = fuso.hora_local(d, h, "ogol", SLUG)
            if loc and loc >= "08:00":
                HORA_PE55[t].append(f"{j['m']} x {j['v']} ({j['data']}): {loc} ({h[:5]} em Brasília no ogol; o ogol bate com a "
                                    f"ESPN em {ig} de {n} jogos da temporada)")
                return loc
    cands = [h for h in (h_es, h_og) if h]
    hora = next((h for h in cands if cands.count(h) >= 2), cands[0] if cands else None)
    if h_og and hora != h_og:
        HORA_TROCADA[t].append(f"{j['m']} x {j['v']} ({j['data']}): {hora} pela ESPN, {h_og} no ogol")
    return hora


def outro_dia(t: str, tab: dict) -> list[str]:
    """Os avisos da hora local noutro dia, dos jogos da temporada que estão no pacote."""
    ids = {i[5:] for x in tab["partidas"] if x["temporada"] == t for i in (x["fonte_id"] or "").split("|")
           if i.startswith("ogol:")}
    return [a for i, a in sorted(OUTRO_DIA.get(t, {}).items()) if i in ids]


DOIS, TRES = (2, 1, 0), (3, 1, 0)
PENALTIS: set = set()
# desde 2008/09: 33 rodadas e depois o split em dois grupos de 6 (Section A e Section B), 5 rodadas, com os pontos
# acumulados (RSSSF, nil2010.html: "after 33 rounds the teams are split in 2 6-teams groups, one playing off for the
# championship (Section A) and one against relegation (Section B)"); 2019/20 parou antes do split
# (2002/03 já teve o split, com 12 clubes: 33 rodadas e as seções de 6; RSSSF, nil03.html: "Championship Playoff" e
# "Relegation Playoff"; Wikipédia: "Matches 34–38", "Section A", "Section B"; de 2003/04 a 2007/08, 16 clubes sem split)
SPLIT: set = {t for t in TEMPORADAS if ano_inicio(t) >= 2008 and t not in INTERROMPIDA} | {"2002/03"}
RODADAS_SPLIT = 33
FINAL_GRUPOS: set = set()
METADE: set = set()
# os play-offs da vaga europeia depois da liga (semifinais e final no ogol; desde 2017/18): fora do campeonato
PLAYOFF_EUROPA: set = {t for t in TEMPORADAS if ano_inicio(t) >= 2003}
DESEMPATE_OGOL: dict[tuple, str] = {}

ORDEM_FASES = {"Liga": 0, "Fase regular": 0, "Primeira fase": 0, "Grupo do título": 4, "Grupo intermediário": 5, "Grupo de rebaixamento": 6,
               "Desempate": 7, "Semifinal": 8, "Disputa do 3º lugar": 9, "Final": 10, "Desempate da final": 11}
# jogo do ogol com data ou placar errados, pelo código: id -> (data, gols, gols, motivo)
CORRIGE_OGOL: dict[str, tuple] = {
    "6063078": ("2019-01-22", 0, 2, "o ogol dá Newry City 0-1 Linfield na 20ª rodada; a RSSSF (nil2019.html, rodada 20), a ESPN "
                                    "e a matriz da Wikipédia dão 0-2, e as tabelas contam os dois gols do Linfield"),
    "1602128": ("2007-03-24", 3, 1, "o ogol dá 07/04/2007 (26ª rodada), dia em que o Lisburn Distillery jogou com o Dungannon "
                                    "Swifts; a RSSSF (nil07.html) dá o Lisburn Distillery 3-1 Ballymena United na 25ª rodada, "
                                    "em 24/03/2007"),
    "4623920": ("2016-03-19", 0, 4, "o ogol dá 22/03/2016, o dia do Carrick 4-3 Crusaders; a ESPN dá o Carrick 0-4 Crusaders em "
                                    "19/03/2016, e a RSSSF (nil2016.html) também"),
    "4623908": ("2016-01-12", 3, 3, "o ogol dá 05/04/2016, o dia do Carrick 1-2 Cliftonville da 33ª rodada; a RSSSF "
                                    "(nil2016.html, rodada 18) dá 12/01/2016"),
    "5004970": ("2016-12-26", 3, 2, "o ogol dá 03/01/2017, o dia do Dungannon 2-2 Ballinamallard da 24ª rodada; a ESPN dá o 3-2 "
                                    "em 26/12/2016"),
    "5004845": ("2016-08-06", 0, 3, "o ogol dá, na 1ª rodada, Portadown 0-1 Coleraine em 14/01/2017 (o placar do jogo da 12ª "
                                    "rodada e o dia do da 25ª); a RSSSF (nil2017.html, rodada 1) e a matriz da Wikipédia dão "
                                    "Coleraine 3-0 Portadown, dado pela liga em 06/08/2016"),
    "11055681": ("2025-08-31", 3, 1, "o ogol repete na 5ª rodada o Coleraine 2-2 Linfield da 23ª (28/10/2025); a matriz da "
                                     "Wikipédia dá Coleraine 3–1 Linfield, e a ESPN tem o jogo em 31/08/2025"),
    "11055693": ("2025-09-13", 1, 1, "o ogol repete na 7ª rodada o Carrick Rangers 3-2 Bangor da 31ª (03/02/2026); a matriz da "
                                     "Wikipédia dá Carrick Rangers 1–1 Bangor, e a ESPN tem o jogo em 13/09/2025"),
    "458043": ("2009-02-17", 3, 1, "o ogol repete na 27ª rodada o Glentoran 3-1 Cliftonville do split (02/05/2009); a RSSSF "
                                   "(nil09.html, rodada 27) dá Cliftonville 1-3 Glentoran em 17/02/2009, como a matriz da "
                                   "Wikipédia (rodadas 23 a 33: Cliftonville 1–3 Glentoran)"),
}
# jogo que o ogol dá como adiado ("ADI"), sem placar, mas que foi jogado no dia: id -> (gols, gols, motivo)
PLACAR_ADI_OGOL: dict[str, tuple[int, int, str]] = {}
# mando e placar do ogol trocados, sem a matriz da Wikipédia na temporada: id -> (mandante, visitante, gols, gols, motivo)
CORRIGE_MANDO: dict[str, tuple] = {
    "5004845": ("Coleraine", "Portadown", 3, 0, "o jogo da 1ª rodada de 2016/17 era no campo do Coleraine (RSSSF, nil2017.html; "
                                                "matriz da Wikipédia)"),
    "458043": ("Cliftonville", "Glentoran", 1, 3, "o jogo da 27ª rodada de 2008/09 foi no campo do Cliftonville (RSSSF, "
                                                   "nil09.html; matriz da Wikipédia)"),
}
# jogo do ogol cujo mando a matriz da Wikipédia inverte, mas que outra fonte confirma (fica o do ogol): id -> motivo
MANDO_OGOL_CERTO: dict[str, str] = {}
# avisos da leitura do ogol (jogos corrigidos ou deixados de fora), para o relatório: temporada -> [texto]
OGOL_AVISOS: dict[str, list[str]] = defaultdict(list)
# jogos que o ogol tem sem placar ("ANU" anulado, "ADI" adiado), fora do calendário: temporada -> [jogo]
SEM_PLACAR_OGOL: dict[str, list[dict]] = defaultdict(list)
# clube trocado pelo ogol numa temporada: (temporada, código do ogol) -> (chave certa, motivo)
OGOL_CLUBE_ERRADO: dict[tuple, tuple[str, str]] = {}
# clube trocado num jogo do ogol: id -> (lado, chave certa, motivo)
CLUBE_OGOL_JOGO: dict[str, tuple[str, str, str]] = {}
# rodada do ogol trocada: id -> (rodada, motivo)
CORRIGE_RODADA: dict[str, tuple[int, str]] = {
    "1602128": (25, "o ogol dá a 26ª; a RSSSF (nil07.html) dá o Lisburn Distillery 3-1 Ballymena United na 25ª rodada"),
}
COMPLETA_FD: set = set()
TRIANGULAR: set = set()
# clube excluído no meio da temporada: os jogos que fez valem para os adversários; ele fica sem números na tabela
EXCLUI_CLUBE: dict[str, tuple] = {}
# jogos que o ogol não traz: temporada -> [(data, mandante, visitante, gols, gols, fase, observação, fonte)]
EXTRAS_OGOL: dict[str, list[tuple]] = {}
# códigos de fase do ogol fora da fase regular e dos grupos: os play-offs da vaga europeia (e as barragens com a 2ª)
FASES_OGOL = {"1R", "2R", "1E", "QF", "SF", "F"}
FASE_PLAYOFF: dict[str, str] = {}
PLAYOFF: set = set()
ARTILHEIROS_NOME: dict[str, str] = {}
# nome da lista de campeões da RSSSF -> chave (o título dividido de 1905/06: o 1º da classificação)
CAMPEAO_RSSSF: dict[str, str] = {"Cliftonville FC and Distillery FC  [*]": "Cliftonville",
                                 "Cliftonville FC and Distillery FC": "Cliftonville"}
# (temporada, mandante, visitante, data) -> (gols, gols, motivo): placar oficial de jogo decidido fora de campo
DECIDIDOS: dict[tuple, tuple] = {
    ("2016/17", "Coleraine", "Portadown", "2016-08-06"): (
        3, 0, "dado ao Coleraine porque o Portadown estava suspenso de toda atividade por não pagar uma multa (Wikipédia, "
              "nota da matriz: \"Match awarded 3–0 to Coleraine due to Portadown forfeiting the game\"; RSSSF, nil2017.html: "
              "\"awarded 3-0, Portadown suspended\")"),
    ("2016/17", "Portadown", "Ards", "2016-10-29"): (
        0, 3, "dado ao Ards porque o Portadown escalou um jogador suspenso; em campo, 3-1 para o Portadown (Wikipédia, nota da "
              "matriz: \"Match awarded 3–0 to Ards due to Portadown fielding a suspended player; original result was "
              "Portadown 3–1 Ards\"; RSSSF, nil2017.html: \"awarded 0-3; originally 3-1\")"),
}
# clube que não está na temporada seguinte sem ter caído em campo (D-18; regra HUN1-004): o motivo e a fonte
NAO_REBAIXADOS: dict[tuple, str] = {
    # 2007/08: a liga passou de 16 para 12 clubes (a IFA Premiership), por candidatura e licença; só o Armagh City e o
    # Limavady United, os dois últimos da tabela e sem a licença, ficam como rebaixados (a marca "R" da Wikipédia)
    ("2007/08", "Larne"): ("não se candidatou à nova IFA Premiership de 12 clubes (Wikipédia, 2007–08 Irish Premier League: "
                           "\"while Larne did not apply\")"),
    ("2007/08", "Portadown"): ("tinha a licença, mas ficou fora da nova IFA Premiership por entregar a candidatura 29 minutos "
                               "depois do prazo (Wikipédia, 2007–08 Irish Premier League: \"submitting their application for "
                               "the IFA Premiership 29 minutes past the deadline\")"),
    ("2007/08", "Donegal Celtic"): ("tinha a licença, mas ficou em 13º na lista de entrada da nova IFA Premiership de 12 clubes "
                                    "(pontos pelos resultados das três últimas temporadas e por critérios de fora de campo; "
                                    "Wikipédia, 2007–08 Irish Premier League: \"obtained a licence, but were ranked thirteenth "
                                    "in the entry list, and thus missed out by one place\")"),
}
# a 1ª temporada com rebaixamento em campo: 1994/95 (os 8 últimos da soma de 1993/94 e 1994/95 foram para a First
# Division, criada em 1995/96; Wikipédia, 1994–95 Irish League: "Relegation to the First Division")
SEM_REBAIXAMENTO_ATE = "1994/95"
SEM_REBAIXAMENTO_TXT = ("a liga não tinha rebaixamento antes de 1994/95 (divisão única; a First Division começou em 1995/96): os "
                        "clubes eram eleitos e reeleitos a cada temporada, e quem saiu não foi reeleito, desistiu ou se "
                        "dissolveu (RSSSF, nilhist.html: \"No promotion or relegation\", \"Promoted\", \"Left League\")")
REBAIXADOS_SEM_SEGUINTE: dict[str, tuple[set, str]] = {}
# temporadas em que "rebaixado" é a marca da Wikipédia
REBAIXADOS_PELA_MARCA: set = set()
PUBLICADOS_CONFIRMADOS: dict[str, tuple[set, str]] = {}
PONTOS_OFICIAIS: dict[tuple, tuple[int, str]] = {}
JOGOS_SEM_PONTOS: dict[str, list[tuple[str, str, str]]] = {}
PENALTI_VENCEDOR: dict[tuple, tuple[str, str]] = {}
PUNICAO_DEVOLVIDA: dict[tuple, str] = {}
DIVERGENCIAS: dict[str, str] = {}
ARTILHEIRO_CERTO: dict[str, list[tuple[str, str, int]]] = {}
ARTILHEIRO_DIVERGE: dict[str, str] = {}
POSICAO_OFICIAL: dict[str, dict[str, tuple[int, str]]] = {}
EXPLICACOES: dict[str, list[str]] = {}
# temporada interrompida (INTERROMPIDA, em edicoes.py): o que houve, para o formato da edição
INTERROMPIDA_TEXTO: dict[str, str] = {
    "2019/20": ("parou depois da 31ª rodada (a covid: o último jogo em 07/03/2020), antes do split; a classificação final "
                "foi decidida pela média de pontos por jogo, sem mudar nada, porque todos tinham 31 jogos (Wikipédia, "
                "2019–20 NIFL Premiership; RSSSF, nil2020.html); os 12 jogos que faltavam não foram disputados"),
}
# temporada interrompida com o campeão declarado (o 1º da tabela): temporada -> o que diz a fonte
CAMPEAO_DECLARADO: dict[str, str] = {
    "2019/20": ("campeão declarado: Linfield, pela média de pontos por jogo (Wikipédia: \"NIFL announced that the final "
                "league standings would be decided by a points per game average\"; RSSSF, nilchamp.html)"),
}
# temporada interrompida em que o rebaixamento valeu: temporada -> o que diz a fonte
REBAIXA_INTERROMPIDA: dict[str, str] = {
    "2019/20": ("o rebaixamento direto valeu (Wikipédia: \"automatic relegation still took place, meaning Institute faced "
                "the drop\"; o recurso do Institute foi negado); a barragem do 11º foi cancelada"),
}
# título dividido (D-07): temporada -> (co-campeão, o que diz a fonte)
CO_CAMPEAO: dict[str, tuple[str, str]] = {
    "1905/06": ("Lisburn Distillery", "Cliftonville e Distillery terminaram empatados em 19 pontos e os dois desempates "
                                      "acabaram empatados; a liga declarou os dois campeões (Wikipédia: \"the League determined "
                                      "that rather than replay again, Cliftonville and Distillery would be joint holders of "
                                      "the league title\"; RSSSF, nilchamp.html: \"title shared after two playoff matches had "
                                      "ended in draws\")"),
}
# derrota para os dois: temporada -> [(mandante, visitante, fase, motivo)]
DERROTA_DOIS: dict[str, list[tuple]] = {
    "2014/15": [("Coleraine", "Institute", "Fase regular",
                 "os dois escalaram um jogador irregular; a vitória de 4-0 do Coleraine foi anulada e o jogo contou como "
                 "derrota de 0-3 para os dois (Wikipédia, nota da tabela: \"The original 4–0 Coleraine win was voided with a "
                 "3–0 loss being recorded for both clubs\"; nota da matriz: \"Original 4–0 result overturned to a 0–3 defeat "
                 "for both clubs\"); as tabelas contam os 3 gols contra de cada um", "2014-11-01", 15, "3660670", 3)],
}
# jogo da matriz (antes do ogol) que valeu derrota para os dois: (temporada, mandante, visitante) -> motivo e fonte
MATRIZ_DOIS: dict[tuple, str] = {}
# jogo do ogol que fica de fora (entra de outro jeito): id -> motivo e fonte
IGNORA_OGOL: dict[str, str] = {
    "3660670": ("Coleraine x Institute (01/11/2014, 15ª rodada; \"DA\" no ogol, sem placar): entra como derrota para os "
                "dois (DERROTA_DOIS)"),
    "1266874": ("Cliftonville 1-2 Glentoran (01/04/2011, como 33ª rodada): repete o jogo do split (no ogol, \"POff\" sem data); "
                "a matriz da Wikipédia tem um Cliftonville 1–2 Glentoran só, na Section A, e a ESPN também, em 26/03/2011; o "
                "jogo da 33ª rodada que falta no ogol é outro (o Glentoran 1-2 Linfield, que entra pela matriz)"),
}
# resultado de mesa em que as tabelas contam os gols de campo: (temporada, mandante, visitante, data) -> (vencedor, gols
# de campo, gols de campo, motivo)
MESA: dict[tuple, tuple] = {}
EXCLUIDO: dict[str, tuple[str, str]] = {}

# nome da época (D-03): vai no nomes_fonte como "epoca:" e o painel o mostra nas telas de edição. O nome com que o clube
# aparece nas tabelas da Wikipédia das temporadas, quando é outro que o de hoje
EPOCAS: dict[str, list[tuple[str, str, str]]] = {
    "Lisburn Distillery": [("Distillery", "1890/91", "1994/95")],
    "Newry City (1923)": [("Newry Town", "1923/24", "2003/04")],
    "Belfast Celtic": [("Celtic", "1896/97", "1900/01")],
}

COMPETICAO = {
    "slug": "nir-1", "nome": "Campeonato Norte-Irlandês", "nome_curto": "Norte-Irlandês", "tipo": "liga", "nivel": 1,
    "pais": "NIR", "pais_nome": "Irlanda do Norte", "regiao": None, "confederacao": "UEFA",
    "rotulo_painel": "Norte-Irlandês", "menu_painel": "Irlanda do Norte · 1ª divisão",
    "do_painel": "do Campeonato Norte-Irlandês", "o_painel": "o Campeonato Norte-Irlandês",
    "observacao": "A Irish League desde 1890/91 (até 1920/21, a da ilha inteira, com os clubes de Dublin), depois a liga da "
                  "Irlanda do Norte: Irish League (até 2002/03), Irish Premier League (2003/04 a 2007/08), IFA Premiership "
                  "(2008/09 a 2012/13) e NIFL Premiership (desde 2013/14). Sem as temporadas não oficiais das guerras "
                  "(1915/16 a 1918/19 e 1940/41 a 1946/47).",
}


def faixa(rotulos) -> str:
    a = sorted(rotulos, key=TEMPORADAS_ORDEM.get)
    return f"{a[0]}-{a[-1]}" if a[0] != a[-1] else a[0]


TEMPORADAS_ORDEM = {t: i for i, t in enumerate(TEMPORADAS + [PROXIMA])}
LIGA = list(TEMPORADAS)


SEM_PONTO_0A0: set = set()
CASA_FORA: set = set()
CASA_FORA_PTS = (3, 1, 0, "fora")


def pontos(t: str) -> tuple:
    # 2 pontos por vitória até 1985/86 e 3 desde 1986/87 (RSSSF, nilhist.html: em 1986/87 o Linfield tem 18-3-5 e 57)
    return TRES if TEMPORADAS_ORDEM[t] >= TEMPORADAS_ORDEM["1986/87"] else DOIS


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
            if t in CASA_FORA:   # 1981/82: o adjust_points da Wikipédia é o ponto a mais das vitórias e empates fora
                x["bonus"], x["ajuste"] = x["ajuste"] or 0, 0
            x["pk"] = (pw, pl_) if pw is not None or pl_ is not None else None
            if x["pk"]:
                x["empates"] = (x["empates"] or 0) + (pw or 0) + (pl_ or 0)
        tb["ativos"] = [x for x in tb["times"] if x["ativo"]]
        tb["caminho"] = caminho(tb["inicio"])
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
        if not rr or t in MATRIZ_COPIADA:   # (1950/51: a matriz é a de 1949/50)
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
            ma, mb = CODIGO_MATRIZ.get((t, a), (ma,))[0], CODIGO_MATRIZ.get((t, b), (mb,))[0]   # (link errado na matriz)
            # (placar impossível é texto lido como placar: "1962–2004" do nome de um artigo, 1998/99)
            for gm, gv in [x for x in pl if x[0] <= 40 and x[1] <= 40]:
                n = notas.get((a, b), "")
                k = tuple(n.split("_"))
                if len(k) == 2 and k in notas:
                    n = notas[k]
                # (o nome da fonte é o rótulo da matriz; com o link corrigido, o nome do clube certo)
                jogos.append({"m": ma, "v": mb, "nm": ma if (t, a) in CODIGO_MATRIZ else g["nomes"].get(a, a),
                              "nv": mb if (t, b) in CODIGO_MATRIZ else g["nomes"].get(b, b), "gm": gm, "gv": gv,
                              "pen": pens.get((a, b)), "nota": limpar(n) or None, "wo": (a, b) in wo})
        for trecho, mapa, motivo in PERMUTA_MATRIZ.get(t, []):   # rótulos trocados numa matriz (todos os jogos)
            if trecho in " / ".join(caminho(mm.start()) or []):
                for j in jogos:
                    j["m"], j["v"] = mapa.get(j["m"], j["m"]), mapa.get(j["v"], j["v"])
                    j["nm"], j["nv"] = j["m"], j["v"]   # (os rótulos trocados não são nomes da fonte para o clube)
                    j["troca"] = f"rótulos da matriz da Wikipédia corrigidos: {motivo}"
        for j in jogos:   # o resultado de campo, com os pontos passados ao outro clube pelo ajuste da tabela
            k = (t, j["m"], j["v"])
            if k in PONTOS_PASSADOS:
                USADOS_PASSADOS.add(k)
                gm2, gv2, motivo = PONTOS_PASSADOS[k]
                j["gm"], j["gv"], j["wo"], j["passados"] = gm2, gv2, False, True
                j["troca"] = "; ".join(x for x in (j.get("troca"), motivo) if x)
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
        blocos.append({"clubes": {c for j in jogos for c in (j["m"], j["v"])}, "jogos": jogos,
                       "caminho": caminho(mm.start()), "vazios": vazios})
    return {"tbs": tbs, "blocos": blocos, "texto": txt, "ident": ident, "caminho": caminho}


def carregar_ogol(t: str) -> list[dict]:
    res = []
    for o in json.loads((DADOS / "ogol" / f"nir1_{t.replace('/', '-')}.json").read_text(encoding="utf-8")):
        # "ANU" no ogol é o jogo decidido fora de campo (W.O., não jogado): fica no calendário, sem placar, e
        # ganha o da matriz da Wikipédia; menos os jogos que não houve depois da interrupção de 2019/20 (todos saem)
        if str(o["id"]) in PLACAR_ADI_OGOL:
            gm_, gv_, motivo_ = PLACAR_ADI_OGOL[str(o["id"])]
            OGOL_AVISOS[t].append(f"{o['mandante']} x {o['visitante']} ({o['data']}): fica {gm_}-{gv_} ({motivo_})")
            o = dict(o, gols_mandante=gm_, gols_visitante=gv_, resultado=f"{gm_}-{gv_}")
        anu_jogo = o["resultado"] == "ANU" and t not in INTERROMPIDA
        try:   # (o ogol dá "0000-00-00" aos jogos sem data: 1995/96)
            date.fromisoformat(o["data"] or "")
        except ValueError:
            o = dict(o, data=None, hora=None)
        OGOL_CRU[str(o["id"])] = (o["data"], o.get("hora"))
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
        hora = hora_ogol(t, str(o["id"]), o["data"], o.get("hora"))   # (no dia que o ogol dá, antes das correções)
        corr = CORRIGE_OGOL.get(str(o["id"]))
        if corr:
            o_q = "data" if (corr[1], corr[2]) == (o["gols_mandante"], o["gols_visitante"]) else "placar"
            OGOL_AVISOS[t].append(f"{m} x {v}: {o_q} corrigid{'a' if o_q == 'data' else 'o'} para "
                                  f"{corr[0] if o_q == 'data' else f'{corr[1]}-{corr[2]}'} ({corr[3]})")
            o = dict(o, data=corr[0], gols_mandante=corr[1], gols_visitante=corr[2])
        mando = CORRIGE_MANDO.get(str(o["id"]))
        if mando:
            m, v = mando[0], mando[1]
            o = dict(o, mandante=o["visitante"], visitante=o["mandante"], gols_mandante=mando[2], gols_visitante=mando[3])
        r = re.match(r"^R(\d+)$", o["fase"] or "")
        rod = CORRIGE_RODADA.get(str(o["id"]))
        if corr:   # (o placar só muda quando o motivo diz)
            ob = f"{o_q} corrigid{'a' if o_q == 'data' else 'o'}: {corr[3]}"
        res.append({"data": o["data"], "hora": hora, "m": m, "v": v, "nm": o["mandante"], "nv": o["visitante"],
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
    """(O football-data não tem a liga da Irlanda do Norte: fica vazio.)"""
    res = defaultdict(list)
    arq = DADOS / "football-data" / "NIR.csv"
    if not arq.exists():
        return res
    with open(arq, encoding="utf-8-sig") as f:
        for x in csv.DictReader(f):
            if not x.get("HG"):
                continue
            t = x["Season"].strip()
            d, mth, y = x["Date"].split("/")
            data = f"{y if len(y) == 4 else '20' + y}-{mth}-{d}"
            m, v = clubes.esd(x["Home"], t), clubes.esd(x["Away"], t)
            if m is None or v is None:   # (a barragem com um clube da First Division: Mervue, Cabinteely, Treaty)
                continue
            res[t].append({"data": data, "hora": x.get("Time") or None, "m": m, "v": v, "nm": x["Home"], "nv": x["Away"],
                           "gm": int(x["HG"]), "gv": int(x["AG"])})
    return res


def carregar_espn() -> dict[str, list[dict]]:
    res = {}
    for arq in sorted((DADOS / "espn").glob("nir1_*.json")):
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
    """nilchamp.html: "1890/91   Linfield FC", "1905/06   Cliftonville FC and Distillery FC  [*]"."""
    t = texto_rsssf(DADOS / "rsssf" / "nilchamp.html")
    t = t[:t.find("Number of Titles")]
    res = {}
    for m in re.finditer(r"^(\d{4}(?:/\d{2})?)\s+(\S.*?)\s*$", t, re.M):
        res.setdefault(m.group(1), m.group(2).strip())   # (o "[*]" da nota de 1905/06 fica no nome)
    return res


def texto_rsssf(arq: Path) -> str:
    """(As páginas da Irlanda vêm em ASCII ou cp1252: "\x92" é o apóstrofo.)"""
    raw = arq.read_bytes()
    if raw[:2] in (b"\xff\xfe", b"\xfe\xff"):
        txt = raw.decode("utf-16")
    else:
        try:
            txt = raw.decode("utf-8")
        except UnicodeDecodeError:
            txt = raw.decode("cp1252", errors="replace")
    return html.unescape(re.sub(r"<[^>]+>", "", txt)).replace("\r", "").replace("\u2019", "'")


def secao_hist(t: str) -> str | None:
    """A temporada em nilhist.html (as tabelas finais de 1890/91 a 1997/98): do cabeçalho ("IRISH LEAGUE 1890/91",
    "DIVISION A IRELAND 1901/02", "DIVISION A NORTHERN IRELAND 1921/22", "PREMIER DIVISION NORTHERN IRELAND 1995/96") até o
    próximo."""
    arq = DADOS / "rsssf" / "nilhist.html"
    if not arq.exists():
        return None
    txt = texto_rsssf(arq)
    cab = list(re.finditer(r"^[A-Z][A-Z .&]+? (\d{4})/(\d{2})\s*$", txt, re.M))
    for k, m in enumerate(cab):
        rot = f"{m.group(1)}/{m.group(2)}"
        if rot == t:
            return txt[m.start():cab[k + 1].start() if k + 1 < len(cab) else len(txt)]
    return None


URL_HIST = "https://www.rsssf.org/tablesn/nilhist.html"


def arq_pagina(t: str) -> Path | None:
    """A página da temporada na RSSSF, se existe (só de 1950/51 em diante: o "nil91" é o de 1990/91, não o de 1890/91)."""
    arq = DADOS / "rsssf" / f"{rsssf_nome(t)}.html"
    return arq if ano_inicio(t) >= 1950 and arq.exists() else None


def pagina_rsssf(t: str) -> tuple[str, str] | None:
    """Texto da temporada na RSSSF: a página da temporada (rsssf_nome em edicoes.py, que traz depois a copa e a 2ª
    divisão) ou, sem ela, a parte da temporada em nilhist.html."""
    arq = arq_pagina(t)
    if arq:
        return texto_rsssf(arq), rsssf_url(t)
    h = secao_hist(t)
    return (h, URL_HIST) if h else None


# nomes curtos das páginas de temporada da RSSSF que o cadastro não reconhece sozinho
RSSSF_APELIDOS: dict[str, str] = {}


def datas_rsssf(t: str) -> list[tuple[set, set, int, int, str]]:
    """(Sem uso no srb-1: as páginas de temporada da RSSSF usam nomes curtos; as datas ficam as do ogol.)"""
    return []


def nome_rs_1(s: str, t: str | None = None) -> str | None:
    return RSSSF_APELIDOS.get(s.strip().lower()) or clubes.esd(sem_pontos(s), t)


def nome_rs(s: str, t: str | None = None) -> set:
    c = nome_rs_1(s, t)
    return set(clubes.familia(c)) if c else set()


def awd_rsssf(t: str) -> list[tuple[set, set, str]]:
    """(Sem uso no srb-1: os W.O. vêm do ogol e das notas da matriz da Wikipédia.)"""
    return []


# ------------------------------------------------------------------ rodadas da RSSSF (desde 1995/96)
MESES = {m: i for i, m in enumerate("Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split(), 1)}
# títulos de seção da página da temporada: a liga ("Premier Division", "IFA Premiership", "Regular Stage", "Playoff Stage",
# "Section A") e o que não é a liga (a copa, as barragens com a 2ª divisão e os play-offs da vaga europeia); na 2ª divisão
# e nas copas o leitor para (só depois da 1ª rodada: o índice do começo da página também as cita)
SECAO_LIGA = re.compile(r"(?i)^\s*(premier division|irish league|irish premier league|.*premiership|regular stage|"
                        r"playoff stage|section [ab]\b|championship (group|playoff)\s*$|relegation (group|playoff)\s*$|"
                        r"(final )?table)")
SECAO_FORA = re.compile(r"(?i)^\s*((?:\S+\s+){0,3}\(?cups?\b|promotion|relegation(?!\s+(group|playoff)\s*$)|european|"
                        r"europa|conference|play-?offs?\b(?!\s+stage)|topscorers|goal scorers)")
SECAO_FIM = re.compile(r"(?i)(first division|second level|\"b\" division|^\s*championship\s*[12]?\s*$|cup tournaments|"
                       r"^\s*cups?\b|irish cup|league cups?\b|northern ireland cup)")


def _data_rs(txt: str | None, t: str) -> str | None:
    """"Aug 22" -> "1997-08-22" (de julho em diante, o ano de início da temporada); "Aug 9,10", "Feb 28, Mar 1" e as
    datas com "?" ficam sem data (a RSSSF dá os dias da rodada, não o do jogo)."""
    m = re.match(r"^\s*([A-Z][a-z]{2}) (\d{1,2})\s*$", txt or "")
    if not m or m.group(1) not in MESES:
        return None
    mes = MESES[m.group(1)]
    return f"{ano_inicio(t) if mes >= 7 else ano_inicio(t) + 1}-{mes:02d}-{int(m.group(2)):02d}"


def _intervalo_rs(txt: str | None, t: str) -> tuple[str, str] | None:
    """Intervalo de datas da rodada na RSSSF (D-228): "Nov 21-23", "Jan 2,3", "Mar 1,2,3", "Jan 29-Feb 1", "Oct 30, Nov 1",
    "Dec 31, Jan 1" -> (1º dia, último dia), com o ano como em _data_rs. None se não for um intervalo."""
    m = re.match(r"^\s*([A-Z][a-z]{2})\.?\s*(\d{1,2})((?:\s*[-,]\s*(?:[A-Z][a-z]{2}\.?\s*)?\d{1,2})+)\s*$", txt or "")
    if not m or m.group(1) not in MESES:
        return None
    m1 = m2 = MESES[m.group(1)]
    dias = re.findall(r"(?:([A-Z][a-z]{2})\.?\s*)?(\d{1,2})", m.group(3))
    for palavra, _ in dias:
        if palavra:
            if palavra not in MESES:
                return None
            m2 = MESES[palavra]
    try:
        d1 = date(ano_inicio(t) + (0 if m1 >= 7 else 1), m1, int(m.group(2)))
        d2 = date(ano_inicio(t) + (0 if m2 >= 7 else 1), m2, int(dias[-1][1]))
    except ValueError:
        return None
    return (d1.isoformat(), d2.isoformat()) if d1 < d2 else None


def data_entre(iv: tuple[str, str]) -> str:
    """D-228: "data entre 21 e 23/11"; se atravessa o mês, "data entre 29/01 e 01/02"; se atravessa o ano, "data entre
    31/12/1997 e 01/01/1998"."""
    d1, d2 = date.fromisoformat(iv[0]), date.fromisoformat(iv[1])
    if d1.year != d2.year:
        return f"data entre {d1:%d/%m/%Y} e {d2:%d/%m/%Y}"
    if d1.month == d2.month:
        return f"data entre {d1.day} e {d2.day}/{d2.month:02d}"
    return f"data entre {d1:%d/%m} e {d2:%d/%m}"


def rodadas_rsssf(t: str) -> list[dict]:
    """Os jogos da liga, rodada a rodada, na página da temporada da RSSSF (desde 1995/96): "Round 3 [Aug 22]" ou "Round 1"
    seguido de "[Aug 7]", e "Linfield     2-0 Glentoran   [nota]". Os autores dos gols (2004/05), na linha de baixo,
    entre colchetes e recuados, vão em "autores" (o texto, para autores_rsssf). A seção ("Section A") fica no jogo."""
    pg = pagina_rsssf(t) if arq_pagina(t) else None
    if not pg:
        return []
    res, secao, na_liga, rodada, data, iv = [], "", True, None, None, None
    linhas = pg[0].split("\n")
    for k_, l in enumerate(linhas):
        st = l.strip()
        if not st:
            continue
        # (título de seção: linha curta, sem placar; "[*] ..." e "NB: ..." não são)
        if not l[0].isspace() and not re.search(r"\d\s*-\s*\d", l) and not re.match(r"^(\[|NB\b|\*|\()", st) \
                and len(st) <= 70:
            if SECAO_FIM.search(l):
                if res:
                    break
                continue
            if SECAO_LIGA.match(l):
                secao, na_liga = st, True
                if not re.match(r"(?i)^(final )?table", st):
                    rodada = None
                continue
            if SECAO_FORA.match(l):
                na_liga = False
                continue
        m = re.match(r"^Round (\d+)\s*(?:\[(.*?)\])?", st)
        if m and not l[0].isspace():   # (o intervalo, "Round 12 [Oct 30, Nov 1]": D-228)
            rodada, data, iv = int(m.group(1)), _data_rs(m.group(2), t), _intervalo_rs(m.group(2), t)
            continue
        m = re.match(r"^\[([^\]]*)\]\s*$", st)
        if m and not l[0].isspace():   # "[Aug 7]": a data dos jogos de baixo
            data, iv = _data_rs(m.group(1), t), _intervalo_rs(m.group(1), t)
            continue
        if l[0].isspace() or not na_liga or rodada is None:
            continue
        if re.match(r"^\d+\.", st):   # (linha de tabela: " 1.Linfield   18 13 ...")
            continue
        # W.O. e jogo interrompido que valeu: "Glenavon     awd Linfield    [awarded 0-1; originally 0-0; ...]",
        # "Coleraine     awd Linfield          [abandoned at 1-0 in 83'; result stood]" (o resto, "abd", fica de fora)
        w_ = re.match(r"^(\S.*?)\s+awd\s+(.*?)\s*(\[.*)?$", l)
        if w_:
            aw_ = (re.search(r"award\w*\s+(\d+)-(\d+)", l) or
                   re.search(r"abandoned at (\d+)-(\d+).*result stood", " ".join(linhas[k_:k_ + 2])))
            if not aw_:
                continue
            l = f"{w_.group(1)}  {aw_.group(1)}-{aw_.group(2)} {w_.group(2)}  {w_.group(3) or ''}[awd]"
        m = re.match(r"^(\S.*?)\s+(\d+)\s*-\s*(\d+)\s+([^\[]*?)\s*(\[.*)?$", l)
        if not m or re.search(r"\s(abd|w/o)\s", m.group(1)):
            continue
        notas = re.findall(r"\[([^\]]*)\]?", m.group(5) or "")
        d_jogo = next((_data_rs(n, t) for n in notas if _data_rs(n, t)), None)
        incerta = any("?" in n or "later" in n for n in notas)
        # (a data no começo da nota, "[Jan 28; ...]", é a do jogo: o intervalo da rodada não vale para ele; D-228)
        d_nota = any(_data_rs(n.split(";")[0], t) for n in notas)
        # os autores dos gols: as linhas recuadas logo abaixo, entre colchetes ("  [Chris Scannell 52]"), que podem
        # continuar na linha seguinte
        aut = ""
        if k_ + 1 < len(linhas) and re.match(r"^\s+\[", linhas[k_ + 1]):
            q = k_ + 1
            while q < len(linhas):
                aut += " " + linhas[q].strip()
                if "]" in linhas[q] or (q + 1 < len(linhas) and not linhas[q + 1].startswith("   ")):
                    break
                q += 1
        res.append({"secao": secao, "rodada": rodada, "data": d_jogo or (None if incerta else data), "a": m.group(1).strip(),
                    "intervalo": None if d_jogo or incerta or d_nota else iv,
                    "b": m.group(4).strip(), "gm": int(m.group(2)), "gv": int(m.group(3)),
                    "nota": "; ".join(n.strip() for n in notas if not _data_rs(n, t)) or None,
                    "autores": aut.strip() or None})
    return res


def autores_rsssf(txt: str, gm: int, gv: int) -> tuple[list, list] | None:
    """"[Gary Kennedy 27, 76, 88; Mark Dickson 2, 39pen]" -> ([(jogador, minuto, acréscimo, tipo)], [...]) do mandante e
    do visitante (o ";" separa os dois; sem ";", são todos de um lado só, o que marcou). Gol contra ("10og") fica com o
    lado em que a RSSSF o põe (o que se beneficiou), tipo "contra". Só quando a conta bate com o placar."""
    corpo = txt.strip().lstrip("[").rstrip("]").strip()
    if not corpo:
        return None
    lados = corpo.split(";")
    if len(lados) == 1:
        lados = [lados[0], ""] if gm and not gv else ["", lados[0]] if gv and not gm else None
        if lados is None:
            return None
    if len(lados) != 2:
        return None
    res = []
    for parte in lados:
        gols, nome = [], None
        for tok in [x.strip() for x in parte.split(",") if x.strip()]:
            m = re.match(r"^(.*?)\s*(\d+)(\+\d*)?\s*(og|pen)?$", tok)
            if m and m.group(1):
                nome = m.group(1).strip()
            elif not m:
                nome = tok   # (o autor sem o minuto)
                gols.append((nome, None, None, "normal"))
                continue
            ac = m.group(3)
            gols.append((nome, int(m.group(2)), int(ac[1:]) if ac and ac[1:] else None,
                         "contra" if m.group(4) == "og" else "penalti" if m.group(4) == "pen" else "normal"))
        res.append(gols)
    if (len(res[0]), len(res[1])) != (gm, gv) or any(g[0] is None for lado in res for g in lado):
        return None
    return res[0], res[1]


def nome_rs_curto(nome: str, cs: set, t: str) -> set:
    """Nome curto da RSSSF ("Radnicki K", "Hajduk K", "Obilic B", "OFK") entre os clubes da temporada: o do cadastro, ou
    os clubes cujo nome (com a cidade) tem as palavras dele no começo das palavras, na ordem."""
    c = nome_rs_1(nome, t)
    n = clubes._normal(nome).split()
    res = {c} if c in cs else set()   # (e os outros do mesmo começo: "Mladost" é o Lučani na IA e o Bački Jarak na IB)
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

    def fase_da(r):   # (uma fase só antes do ogol)
        return None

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
        j["rodada"] = r["rodada"]
        j["data"] = j["data"] or r["data"]
        if not j["data"] and r.get("intervalo"):   # D-228: a rodada de vários dias fica sem data, com o intervalo
            j["obs"] = "; ".join(x for x in (j["obs"], f"{data_entre(r['intervalo'])} (a página dá só o intervalo)") if x)
        j["fonte"] = "Wikipédia (matriz) + RSSSF"
        # (o "award of 0-1 revoked" de 2002/03 é o W.O. desfeito no recurso: vale o placar de campo)
        if r["nota"] and re.search(r"(?i)award|\bawd\b", r["nota"]) and not re.search(r"(?i)revoked", r["nota"]):
            j["especial"] = "awd"
        if r["nota"]:
            j["obs"] = "; ".join(x for x in (j["obs"], f"RSSSF: {r['nota']}") if x)
    for r in rs:   # 1º, o mesmo par com o mesmo placar
        c_ = cand(r, True)
        if c_:
            marca(c_[0][1], r)
    trocas = []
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
            ocorr.append(f"placar diferente na RSSSF — {j['m']} x {j['v']} (rodada {r['rodada']}): matriz {velho[0]}-{velho[1]}, "
                         f"RSSSF {r['gm']}-{r['gv']} (fica a matriz, que fecha melhor com as tabelas)")
        marca(j, r)
    ocorr.extend(trocas)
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


# ------------------------------------------------------------------ tabela
def calcular(jogos: list[dict], pts) -> dict[str, list[int]]:
    """J V E D GP GC Pts Extra (o ponto a mais do vencedor nos pênaltis de 1987)."""
    t = defaultdict(lambda: [0] * 8)
    for j in jogos:
        if j.get("dois"):   # derrota para os dois: um jogo e uma derrota para cada, sem gols (ou com os contra: 2014/15)
            for c in (j["m"], j["v"]):
                t[c][0] += 1
                t[c][3] += 1
                t[c][5] += j.get("dois_contra", 0)
            continue
        if j["gm"] is None:
            continue
        cm, cv = j.get("campo") or (j["gm"], j["gv"])   # resultado de mesa: as tabelas contam os gols de campo
        for c, gp, gc, gp_t, gc_t in ((j["m"], j["gm"], j["gv"], cm, cv), (j["v"], j["gv"], j["gm"], cv, cm)):
            x = t[c]
            x[0] += 1; x[4] += gp_t; x[5] += gc_t
            k = 1 if gp > gc else 2 if gp == gc else 3
            x[k] += 1
            x[6] += 0 if len(pts) > 3 and pts[3] != "fora" and gp == gc == 0 else pts[k - 1]   # o 0-0 sem ponto (SEM_PONTO_0A0)
            if len(pts) > 3 and pts[3] == "fora" and c == j["v"] and gp >= gc:   # 1981/82: +1 na vitória e no empate fora
                x[7] += 1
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
    if len(pts) > 3 and pts[3] != "fora":   # os 0-0 que a tabela da Wikipédia não conta (SEM_PONTO_0A0): empates sem ponto
        e += pts[3] - (v + e + d)
    return [v + e + d, v, e, d, x["gols_pro"], x["gols_contra"], p]


def pub_rs(x: dict) -> list[int]:
    return [x["jogos"], x["vitorias"], x["empates"], x["derrotas"], x["gols_pro"], x["gols_contra"], x["pontos"]]


# ------------------------------------------------------------------ desempates pelo título
# temporadas com desempate pelo título (empate em pontos no 1º lugar; RSSSF, nilhist.html: "Playoff", "Championship
# Playoff"). Os jogos vêm das fichas dos artigos da Wikipédia (seções "Test match", "Replay", "Championship play-off"), com
# a data, o estádio e os autores; a nilhist só dá o placar
DESEMPATE_TITULO = {"1895/96", "1898/99", "1904/05", "1905/06", "1910/11", "1937/38", "1949/50", "1960/61", "1961/62"}
# temporada -> [(data, mandante, visitante, gols, gols, observação, autores dos gols ou None)]; autores: ([(jogador,
# minuto, acréscimo, tipo)], [...]) do mandante e do visitante (montado em desempates_wiki)
EXTRA_TITULO: dict[str, list[tuple]] = {}
FORMATO_EXTRA_TITULO: dict[str, str] = {}
# placar da ficha da Wikipédia diferente da nilhist: temporada -> o que houve (fica a ficha)
DESEMPATE_DIVERGE: dict[str, str] = {
    "1905/06": ("o 2º jogo (30/05/1906, Grosvenor Park) fica 2-2, como a ficha da Wikipédia, que cita a reportagem do Belfast "
                "News Letter de 31/05/1906 e os quatro autores (Waddell e Robertson; Donnelly e McAlpine); a nilhist da RSSSF "
                "dá 3-3 (\"0-0,3-3\")"),
}
SO_A_LIGA: set = set()
FORMATO_TEXTO: dict[str, str] = {}
# temporadas em que a página da RSSSF traz os autores de todos os gols (as outras, só de alguns jogos: 1999/2000)
AUTORES_RSSSF: set = {"2004/05"}


def hist_playoffs(t: str) -> list[tuple[str, str, int, int]]:
    """Os desempates da temporada na nilhist ("Playoff: Distillery Belfast-Cliftonville Belfast 2-1", "Playoff: Derry City
    Londonderry-Belfast Celtic 2-2 and 1-3", "Playoff: Cliftonville Belfast-Distillery Belfast 0-0,3-3"): [(a, b, gols, gols)]."""
    h = secao_hist(t) or ""
    res = []
    for m in re.finditer(r"(?m)^(?:Championship )?Playoff:\s*(.+?)\s*$", h):
        lin = m.group(1)
        pl = re.findall(r"(\d+)-(\d+)", lin)
        nomes = re.sub(r"\s*\d+-\d+.*$", "", lin)
        a, _, b = nomes.partition("-")
        for x, y in pl:
            res.append((a.strip(), b.strip(), int(x), int(y)))
    return res


def desempates_wiki(t: str) -> list[tuple]:
    """Os jogos de desempate pelo título nas fichas ({{football box}}) do artigo da Wikipédia, na ordem: (data, mandante,
    visitante, gols, gols, observação, autores). Conferidos com a nilhist (placar e par, com o mando livre)."""
    txt = texto_wiki(t)
    res = []
    hist = hist_playoffs(t)
    for k, f in enumerate(j for j in wiki_gre.ler(re.sub(r"(?i)<br\s*/?>", "\n", txt))["jogos"]
                          if j["fonte"] == "ficha" and re.search(r"(?i)test match|replay|play-?off|decider",
                                                                 " / ".join(j["secao"] or []))):
        m, v = clubes.link(f["tm"]), clubes.link(f["tv"])
        if not m or not v:
            raise SystemExit(f"{t}: ficha do desempate sem cadastro: {f['tm']} x {f['tv']}")
        gm, gv = f["gm"], f["gv"]
        conf = [(a, b, x, y) for a, b, x, y in hist if {nome_rs_1(a, t), nome_rs_1(b, t)} == {m, v}]
        igual = any((nome_rs_1(a, t), x, y) in ((m, gm, gv), (v, gv, gm)) for a, b, x, y in conf)
        obs = (f"desempate pelo título ({'1º jogo' if k == 0 else f'{k + 1}º jogo'}), em {f['estadio'] or 'campo não informado'}"
               f" (Wikipédia, ficha da seção \"{(f['secao'] or [''])[-1]}\")")
        if igual:
            obs += "; o placar é o da RSSSF (nilhist.html)"
        elif t in DESEMPATE_DIVERGE:
            obs += f"; {DESEMPATE_DIVERGE[t]}"
        else:
            raise SystemExit(f"{t}: desempate da Wikipédia sem o mesmo placar na nilhist: {m} {gm}-{gv} {v} ({hist})")
        autores = None
        if (len(f["gols_m"]), len(f["gols_v"])) == (gm, gv) and gm + gv:
            autores = ([(n.strip(), mi, None, "normal") for n, mi in f["gols_m"]],
                       [(n.strip(), mi, None, "normal") for n, mi in f["gols_v"]])
        res.append((f["data"], m, v, gm, gv, obs, autores))
    if len(res) != len(hist):
        raise SystemExit(f"{t}: {len(res)} desempates nas fichas da Wikipédia e {len(hist)} na nilhist")
    if len(res) == 1:
        res = [(d, m, v, gm, gv, obs.replace("(1º jogo)", "(jogo único)"), au) for d, m, v, gm, gv, obs, au in res]
    return res


# ------------------------------------------------------------------ eras
# linha de tabela da RSSSF: " 1.Maribor   36  22  8  6  70-35  74" (o leitor veio do ukr-1 e do isr-1: aceita o grupo na
# frente e a coluna do saldo antes dos pontos)
# (o grupo na frente da 1ª linha; "_7": o empate decidido no confronto direto)
LINHA_TAB = re.compile(r"^\s*(?:([A-Z]):\s+)?_?(?:(\d+)(?:\.\s*|\s+))?(\S.*?[^\s.])[.\s]+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s*"
                       r"[:-]\s*(\d+)\s+(?:(?:[+-]\s*\d+|0)\s+(?=-?\d+\b))?(-?\d+)(?:\s.*)?$")


def _tabelas_texto(txt: str, url: str) -> list[list[dict]]:
    res, linhas = [], []
    for l in txt.split("\n"):
        l = re.sub(r"(?<=[A-Za-z'])(?=\d+\s+\d+\s+\d+\s+\d+\s+\d+\s*-)", " ", l)   # "St.Patrick's Athletic26  8 ..."
        m = LINHA_TAB.match(l.replace("\t", " "))
        if m:
            grupo, pos, nome, j, v, e, d, gp, gc, p = m.groups()
            if grupo and linhas:   # 1992: o grupo B começa logo depois do A
                res.append(linhas)
                linhas = []
            linhas.append({"posicao": int(pos) if pos else len(linhas) + 1, "nome": nome.strip(" ."), "jogos": int(j),
                           "vitorias": int(v), "empates": int(e), "derrotas": int(d), "gols_pro": int(gp),
                           "gols_contra": int(gc), "pontos": int(p), "_url": url})
        elif linhas and l.strip() and not re.match(r"^[-_=\s]+$", l):   # (" - - - -": a zona do play-off)
            res.append(linhas)
            linhas = []
    if linhas:
        res.append(linhas)
    return res


def tabelas_rsssf(t: str) -> list[list[dict]]:
    """As tabelas da temporada na RSSSF, na ordem da página (a 1ª é a da liga ou a da fase regular; depois vêm as da
    First Division), e depois as de nilhist.html (que repetem as da página nos anos que têm as duas). No split (desde
    2008/09), as tabelas finais da Section A e da Section B (6 + 6, 38 jogos) juntas são a tabela final da liga."""
    res = []
    arq = arq_pagina(t)
    if arq:
        res += _tabelas_texto(texto_rsssf(arq), rsssf_url(t))
    h = secao_hist(t)
    if h:
        res += _tabelas_texto(h, URL_HIST)
    if t in SPLIT:
        a_ = next((tb for tb in res if len(tb) == 6 and tb[0]["posicao"] == 1 and all(x["jogos"] == 38 for x in tb)), None)
        b_ = next((tb for tb in res if len(tb) == 6 and tb[0]["posicao"] == 7 and all(x["jogos"] == 38 for x in tb)), None)
        if a_ and b_:
            res.append(a_ + b_)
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
    return bool(re.search(r"(?i)first division|birinci|promotion|qualification|relegation play-?offs?\b",
                          " / ".join(tb["caminho"] or [])))


def liga_wiki(t: str, W: dict, pts, ocorr: list[str]) -> dict:
    tb = max(tabelas_liga(W), key=lambda tb: len(tb["ativos"]))   # (sem as tabelas da First Division: 1995/96 a 2002/03)
    cs = {x["clube"] for x in tb["ativos"]}
    if t in SPLIT:   # (2002/03) os 6 primeiros da tabela final são o grupo do título; os outros, o de rebaixamento
        SECOES[t] = ({x["clube"] for x in tb["ativos"][:6]}, {x["clube"] for x in tb["ativos"][6:]})
    js = []
    for b in W["blocos"]:
        if re.search(r"(?i)first division", " / ".join(b["caminho"] or [])):   # (as matrizes da 2ª divisão)
            continue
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
            js.append({"m": j["m"], "v": j["v"], "nm": j["nm"], "nv": j["nv"], "gm": j["gm"], "gv": j["gv"],
                       "fase": fase_da_matriz(t, b["caminho"], j["m"], j["v"]) if t in SPLIT else "Liga",
                       "grupo": None, "rodada": None, "data": None, "hora": None, "fonte": "Wikipédia (matriz)",
                       "fonte_id": None, "especial": "awd" if j["wo"] else None, "pen": j["pen"],
                       "campo": (0, 0) if j["wo"] or j.get("passados") else None, "obs": obs})
        if j.get("passados"):   # (resultado anulado: as tabelas contam o de campo sem os gols)
            js[-1]["especial"] = "awd"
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
    for b in W["blocos"]:
        if b["clubes"] <= cs:
            js += [wo_pendente(v, "Liga", None) for v in b.get("vazios", [])]
    if not js:   # sem a matriz (1950/51): a classificação é a tabela publicada, sem os jogos
        ocorr.append(f"sem os jogos: {MATRIZ_COPIADA.get(t, 'a temporada não tem a matriz de resultados')}; a classificação "
                     f"é a tabela publicada (Wikipédia e RSSSF)")
        e = {"fase": "Liga", "grupo": None, "tb": tb, "rs": None, "jogos": js, "base": [], "sem_jogos": True,
             "fonte_tb": url_wiki(t)}
        return {"etapas": [e], "jogos": js, "ordem": None, "formato": "pontos corridos (turno e returno); sem os jogos (só a "
                "tabela final)", "fonte_ordem": "Wikipédia (ordem oficial)", "numeros": "publicados", "ogol": False}
    e = {"fase": "Liga", "grupo": None, "tb": tb, "rs": None, "jogos": js, "base": [], "sem_jogos": False}
    if t in SPLIT:   # (2002/03: o split antes do ogol; as fases pelas seções da matriz, "Matches 34–38 / Section A")
        e.update(fase="Fase regular", rotulo_tb="Classificação final (fase regular e split)")
        return {"etapas": [e], "jogos": js, "ordem": None,
                "formato": ("33 rodadas com 12 clubes (três turnos); depois, o split: os 6 primeiros (pelo título) e os 6 "
                            "últimos (contra o rebaixamento) em turno único, 5 rodadas, com os pontos acumulados"),
                "fonte_ordem": "Wikipédia (ordem oficial: os 6 do grupo do título e depois os 6 do de rebaixamento)",
                "numeros": None, "ogol": False}
    return {"etapas": [e], "jogos": js, "ordem": None, "formato": "pontos corridos (turno e returno); sem datas (só a matriz "
            "de resultados)", "fonte_ordem": "Wikipédia (ordem oficial)", "numeros": None, "ogol": False}


# fases das temporadas com grupos, pelo título da seção da tabela na Wikipédia: trecho -> (fase, grupo). 1992: os grupos A e
# B; de 2016/17 a 2019/20: o grupo do título ("Championship round") e o de rebaixamento ("Relegation round")
FASES_WIKI = [("group a", ("Primeira fase", "Grupo A")), ("group b", ("Primeira fase", "Grupo B")),
              ("7-10 group", ("Grupo intermediário", None)),
              ("championship", ("Grupo do título", None)), ("relegation", ("Grupo de rebaixamento", None)),
              ("first stage", ("Fase regular", None)), ("first round", ("Fase regular", None)),
              ("regular season", ("Fase regular", None))]
FASE_NACIONAL: dict[str, list[tuple]] = {}
# link da Wikipédia que, numa temporada, aponta para outro cadastro: (temporada, chave do link) -> chave certa
LINK_TEMPORADA: dict[tuple, str] = {
    # as matrizes de 1928/29 a 1933/34 ligam o Ballymena United F.C.; a tabela e o mapa do mesmo artigo ligam o Ballymena
    # F.C. (artigo próprio, o clube daqueles anos); o Ballymena United só está nas tabelas desde 1934/35
    **{(t, "Ballymena United"): "Ballymena" for t in ("1928/29", "1929/30", "1930/31", "1931/32", "1932/33", "1933/34")},
}
# código da matriz da Wikipédia com o link de outro clube: (temporada, código) -> (chave certa, motivo)
CODIGO_MATRIZ: dict[tuple, tuple[str, str]] = {
    ("1950/51", "POR"): ("Portadown", "na matriz de 1950/51, a linha \"POR\" liga o Coleraine F.C. (name_POR=[[Coleraine "
                                      "F.C.|Coleraine]]); é o Portadown (o código e a tabela do artigo)"),
}
# clubes com os jogos trocados na matriz da Wikipédia: temporada -> [(trecho do título da seção, clube, clube, prova)]
TROCA_MATRIZ: dict[str, list[tuple]] = {}
# matriz da Wikipédia que é cópia da de outra temporada: temporada -> o que houve (os jogos ficam de fora)
MATRIZ_COPIADA: dict[str, str] = {}
# matriz com os rótulos trocados: temporada -> [(trecho do título da seção, {rótulo da matriz: clube certo}, prova)]
PERMUTA_MATRIZ: dict[str, list[tuple]] = {
    "1914/15": [("", {"Glentoran": "Linfield", "Linfield": "Glentoran"},
                 "os rótulos do Glentoran e do Linfield estão trocados na matriz da Wikipédia: os jogos do \"Glentoran\" "
                 "somam a linha do Linfield nas tabelas da Wikipédia e da RSSSF (6-5-3, 27-18) e os do \"Linfield\", a do "
                 "Glentoran (9-3-2, 27-10)")],
    "1967/68": [("", {"Ards": "Derry City", "Derry City": "Ards"},
                 "os rótulos do Ards e do Derry City estão trocados na matriz da Wikipédia: os jogos do \"Ards\" somam a "
                 "linha do Derry City nas tabelas da Wikipédia e da RSSSF (11-1-10, 51-54) e os do \"Derry City\", a do "
                 "Ards (14-2-6, 51-34)")],
}
# resultado de campo que vale nas tabelas, com os pontos passados ao outro clube por um ajuste (a matriz traz o W.O.
# "+:-" no lugar do placar): (temporada, mandante, visitante) -> (gols, gols, motivo)
PONTOS_PASSADOS: dict[tuple, tuple] = {}
USADOS_PASSADOS: set = set()
# placar da matriz que não fecha com as tabelas e que uma 3ª fonte resolve: (temporada, mandante, visitante, gols, gols) ->
# (gols, gols, fonte)
CORRIGE_MATRIZ: dict[tuple, tuple] = {}
USADOS_MATRIZ: set = set()
DATAS_FINAL: dict[str, tuple] = {}
ANULADOS_CLUBE: dict[str, tuple] = {}
VAGA_VENDIDA: dict[str, tuple] = {}
# temporadas do ogol com fases que ele não separa: a base é a matriz da Wikipédia, com as datas do ogol
MATRIZ_COM_DATAS_OGOL: set = set(GRUPOS)
LEVA_SO_DO_GRUPO: set = set()
ULTIMA_FASE: dict[str, tuple] = {}
# ajuste positivo da tabela que é bônus, não punição: temporada -> o que é
BONUS: dict[str, str] = {}


def tabelas_liga(W: dict) -> list[dict]:
    """Tabelas da 1ª divisão no artigo, sem a de classificação final sem jogos ("Final standings", só jogos e pontos)."""
    return [tb for tb in W["tbs"] if tb["ativos"] and not fora_do_campeonato(tb)
            and not re.search(r"(?i)only_pld_pts\s*=\s*y", str(tb.get("params")))
            and not re.search(r"(?i)^(?!.*group).*final standings", " / ".join(tb["caminho"] or []))]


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
        if not js:
            ocorr.append(f"tabela da fase {fase}{' · ' + grupo if grupo else ''} sem a matriz da Wikipédia")
        # grupo do título e de rebaixamento: a base são os jogos da fase anterior dos seus clubes (a conferência soma os
        # dois quando isso fecha melhor com a tabela: 2001/02)
        # (1945/46: os grupos finais levam só os jogos da 1ª fase entre os clubes do mesmo grupo, 8 + 10 = 18 jogos)
        base = [k for k in jogos if k["fase"] in ("Primeira fase", "Fase regular") and
                ({k["m"], k["v"]} <= cs if t in LEVA_SO_DO_GRUPO else (k["m"] in cs or k["v"] in cs))] \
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
IA_IB: set = set()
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
FORA_DE_CAMPO = re.compile(r"(?i)rated with|awarded|walk ?over|forfeit|technical|not (?:to )?conduct|interrupted|abandon|expell?ed|"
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
    for j in [j for j in e["jogos"] if j.get("wo_incerto")]:
        if re.search(r"(?i)scoreless draw|goalless draw", j["obs"] or ""):
            j.pop("wo_incerto")
            j["gm"] = j["gv"] = 0
            j["obs"] += "; empate sem gols dado pela liga (não jogado)"
            ocorr.append(f"{j['m']} x {j['v']}: sem placar na matriz; empate sem gols dado pela liga (nota da matriz)")
    pend = [j for j in e["jogos"] if j.get("wo_incerto")]
    if not pend:
        return
    pub = {x["clube"]: pub_wiki(x, pts) for x in e["tb"]["ativos"]}
    base = e["base"] if e.get("base") else []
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
                j["obs"] += "; derrota para os dois (pelas tabelas da Wikipédia e da RSSSF)"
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
    ocorr.append(f"{n_ok + len(pend)} W.O. sem placar na matriz da Wikipédia (\"–\", com a nota de resultado dado fora "
                 f"de campo): {n_ok} com o vencedor pelas tabelas" + (f", {len(pend)} sem decidir (n/p)" if pend else ""))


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
        for j in an_js:
            j["obs"] = "; ".join(x for x in (j["obs"], f"jogo anulado ({j['gm']}-{j['gv']} em campo): {an_m}") if x)
            j["gm"] = j["gv"] = None
            j["especial"] = "n/p"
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
        base = [j for j in regular if ({j["m"], j["v"]} <= cs if t in LEVA_SO_DO_GRUPO else (j["m"] in cs or j["v"] in cs))]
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


# ------------------------------------------------------------------ o split (desde 2008/09)
# clubes da Section A e da Section B de cada temporada do split (liga_split): temporada -> (A, B)
SECOES: dict[str, tuple[set, set]] = {}


def fase_split(t: str, m: str, v: str, do_split: bool) -> str:
    """A fase de um jogo da temporada com split: a fase regular (33 rodadas) ou o grupo da Section A (do título) ou da
    Section B (de rebaixamento), pelos clubes."""
    if t not in SECOES:
        return "Liga"
    if not do_split:
        return "Fase regular"
    a, b = SECOES[t]
    return "Grupo do título" if {m, v} <= a else "Grupo de rebaixamento" if {m, v} <= b else "Play-off"


def fase_da_matriz(t: str, caminho: list | None, m: str, v: str) -> str:
    """A fase do jogo que entra pela matriz da Wikipédia (o ogol não o tem): no split, pela seção da matriz ("Matches
    34–38 / Section B")."""
    return fase_split(t, m, v, bool(re.search(r"(?i)section [ab]|34", " / ".join(caminho or []))))


def tabela_final_split(t: str, tbs: list[dict], pts) -> dict:
    """A tabela final da temporada com split (12 clubes, 38 jogos): a "League table" do artigo ou, em 2024/25 e 2025/26
    (o artigo tem a da fase regular, de 33 jogos, e as das seções, de 38), a da Section A seguida da da Section B."""
    for tb in tbs:
        if len(tb["ativos"]) == 12 and max(pub_wiki(x, pts)[0] for x in tb["ativos"]) > RODADAS_SPLIT:
            return tb
    a_ = next((tb for tb in tbs if "Section A" in (tb["caminho"] or [])), None)
    b_ = next((tb for tb in tbs if "Section B" in (tb["caminho"] or [])), None)
    if not (a_ and b_):
        raise SystemExit(f"{t}: sem a tabela final do split na Wikipédia")
    ativos = a_["ativos"] + b_["ativos"]
    for k, x in enumerate(ativos, 1):
        x["posicao"] = k
    return {"times": a_["times"] + b_["times"], "ativos": ativos, "params": a_["params"], "inicio": a_["inicio"],
            "caminho": ["League table (Section A + Section B)"], "juntas": True}


def conferir_split(t: str, jogos: list[dict], W: dict, espn_t: list[dict], mapa_espn: dict, ocorr: list[str]) -> None:
    """Os jogos do split (turno único entre os 6 de cada seção) contra a matriz da seção na Wikipédia ("Matches 34–38 /
    Section A"), a RSSSF (rodadas 34 a 38) e a ESPN: placar ou mando do ogol diferente da matriz fica o da matriz quando
    outra fonte (RSSSF ou ESPN) concorda com ela; sem a concordância, fica o ogol (e a diferença vai para o relatório)."""
    mz = defaultdict(list)
    for b in W["blocos"]:
        if re.search(r"(?i)section [ab]", " / ".join(b["caminho"] or [])):
            for w in b["jogos"]:
                mz[(w["m"], w["v"])].append((w["gm"], w["gv"]))
    if not mz:
        return
    cs = {c for j in jogos for c in (j["m"], j["v"])}
    rs = [(nome_rs_curto(r["a"], cs, t), nome_rs_curto(r["b"], cs, t), r["gm"], r["gv"], r["nota"] or "")
          for r in rodadas_rsssf(t) if r["rodada"] and r["rodada"] > RODADAS_SPLIT]
    es = [(mapa_espn.get(x["mandante_id"]), mapa_espn.get(x["visitante_id"]), x["gm"], x["gv"], x["data"]) for x in espn_t]

    def perto(d1, d2):   # (a ESPN no mesmo dia, ±1; o jogo sem data aceita qualquer dia)
        return not d1 or abs((date.fromisoformat(d1) - date.fromisoformat(d2)).days) <= 1

    def votos(m, v, gm, gv, d):
        return ([f for f, ok in (("RSSSF", any(m in a and v in b and (x, y) == (gm, gv) for a, b, x, y, _ in rs)),
                                 ("ESPN", any((m_, v_, x, y) == (m, v, gm, gv) and perto(d, d_) for m_, v_, x, y, d_ in es)))
                 if ok])

    def nota_rs(m, v, gm, gv):   # a nota da RSSSF do jogo ("awarded 3-0; originally 0-3")
        return next((n for a, b, x, y, n in rs if m in a and v in b and (x, y) == (gm, gv) and n), "")
    for j in jogos:
        if not j["fase"].startswith("Grupo") or j["gm"] is None or j.get("especial"):
            continue
        pl = mz.get((j["m"], j["v"]))
        if pl and (j["gm"], j["gv"]) in pl:
            continue
        if pl and len(pl) == 1:   # o mesmo mando, outro placar
            vt = votos(j["m"], j["v"], *pl[0], j["data"])
            if vt:
                velho = (j["gm"], j["gv"])
                j["gm"], j["gv"] = pl[0]
                j["trocado"] = True
                n_ = nota_rs(j["m"], j["v"], *pl[0])
                if re.search(r"(?i)award|\bawd\b", n_):   # (W.O.: o ogol dá o placar de campo)
                    j["especial"] = "awd"
                    j["obs"] = "; ".join(x for x in (j["obs"], f"resultado decidido fora de campo (RSSSF: \"{n_}\"); em campo, "
                                                     f"{velho[0]}-{velho[1]} (o placar do ogol)") if x)
                j["obs"] = "; ".join(x for x in (j["obs"], f"placar da matriz da Wikipédia (igual à {' e à '.join(vt)}); o "
                                                 f"ogol dá {velho[0]}-{velho[1]}") if x)
                ocorr.append(f"{j['m']} x {j['v']} ({j['data']}, split): fica {j['gm']}-{j['gv']} pela matriz da seção na "
                             f"Wikipédia (igual à {' e à '.join(vt)}); o ogol dá {velho[0]}-{velho[1]}")
            else:
                ocorr.append(f"placar diferente na matriz da seção (split) — {j['m']} x {j['v']} ({j['data']}): ogol "
                             f"{j['gm']}-{j['gv']}, Wikipédia {pl[0][0]}-{pl[0][1]} (sem outra fonte com a matriz: fica o "
                             f"ogol)")
            continue
        inv = mz.get((j["v"], j["m"]))
        if not pl and inv and len(inv) == 1:   # o mando invertido
            gm2, gv2 = inv[0]
            vt = votos(j["v"], j["m"], gm2, gv2, j["data"])
            if vt:
                velho = (j["m"], j["gm"], j["gv"], j["v"])
                j["m"], j["v"], j["nm"], j["nv"], j["gm"], j["gv"] = j["v"], j["m"], j["nv"], j["nm"], gm2, gv2
                j["trocado"] = True
                j["obs"] = "; ".join(x for x in (j["obs"], f"mando e placar da matriz da Wikipédia (igual à "
                                                 f"{' e à '.join(vt)}); o ogol dá {velho[0]} {velho[1]}-{velho[2]} "
                                                 f"{velho[3]}") if x)
                ocorr.append(f"{velho[0]} x {velho[3]} ({j['data']}, split): fica {j['m']} {gm2}-{gv2} {j['v']} pela matriz "
                             f"da seção na Wikipédia (igual à {' e à '.join(vt)}); o ogol dá {velho[0]} {velho[1]}-{velho[2]} "
                             f"{velho[3]}")


def liga_split(t: str, W: dict, jogos: list[dict], ocorr: list[str]) -> dict:
    """Temporada com split (desde 2008/09): 33 rodadas com 12 clubes (três turnos) e depois a Section A (os 6 primeiros,
    pelo título) e a Section B (os 6 últimos, contra o rebaixamento) em turno único, 5 rodadas, com os pontos acumulados.
    A conferência é a da tabela final (38 jogos, todos os jogos da temporada). No ogol, os jogos do split vêm como "POff" e
    "POut" (ou "R1" a "R5" de novo em 2025/26, ou sem fase em 2024/25): a fase sai dos clubes (os dois da mesma seção) e,
    nos "R", da ordem dos jogos de cada clube (os 33 primeiros são a fase regular). Os jogos entre clubes de seções
    diferentes depois da fase regular são os play-offs da vaga europeia: fora."""
    pts = pontos(t)
    tbs = [tb for tb in W["tbs"] if tb["ativos"] and not fora_do_campeonato(tb)]
    sem_cadastro(t, tbs)
    final = tabela_final_split(t, tbs, pts)
    if final.get("juntas"):
        ocorr.append("a tabela final é a da Section A seguida da da Section B (o artigo da Wikipédia não traz a tabela "
                     "única de 38 jogos; a da fase regular, de 33, fica de fora da conferência)")
    liga = [x["clube"] for x in final["ativos"]]
    SECOES[t] = (set(liga[:6]), set(liga[6:]))
    fora = [j for j in jogos if not {j["m"], j["v"]} <= set(liga)]
    if fora:
        ocorr.append(f"{len(fora)} jogos do ogol com clube de fora da 1ª divisão (barragem com a 2ª divisão), fora do pacote; "
                     f"ex.: {fora[0]['m']} x {fora[0]['v']} ({fora[0]['data']})")
    jogos = [j for j in jogos if j not in fora]
    fixos = [j for j in jogos if j.get("fase_fixa")]
    jogos = [j for j in jogos if j not in fixos]
    regular_r = [j for j in jogos if re.match(r"^R\d+$", j["ogol"].get("fase") or "")]
    resto = [j for j in jogos if j not in regular_r]
    conta = Counter()
    for j in sorted(regular_r, key=lambda j: (j["data"] or "9999", j["rodada"] or 0, j["m"])):
        if conta[j["m"]] < RODADAS_SPLIT and conta[j["v"]] < RODADAS_SPLIT:
            conta[j["m"]] += 1
            conta[j["v"]] += 1
            j["fase"] = "Fase regular"
        else:   # (2025/26: o split com as rodadas "R1" a "R5" de novo)
            j["rodada"] = RODADAS_SPLIT + j["rodada"] if j["rodada"] else None
            resto.append(j)
    # (cada clube joga 5 vezes no split: o que passa disso, ou junta clubes de seções diferentes, é o play-off da vaga
    # europeia, que o ogol às vezes dá sem a fase: 2024/25 e 2025/26)
    po, n_split = [], Counter()
    for j in sorted(resto, key=lambda j: (j["data"] or "9999", j["rodada"] or 0, j["m"], j["v"])):
        j["fase"] = fase_split(t, j["m"], j["v"], True)
        if j["fase"] == "Play-off" or n_split[j["m"]] >= 5 or n_split[j["v"]] >= 5:
            j["fase"] = "Play-off"
            po.append(j)
            continue
        n_split[j["m"]] += 1
        n_split[j["v"]] += 1
    fixos += po
    jogos = [j for j in jogos if j not in po]
    if fixos:
        ocorr.append(f"{len(fixos)} jogos do play-off da vaga europeia (depois da liga, entre os de baixo da Section A e o 1º "
                     f"da Section B), fora do pacote: " + "; ".join(f"{j['m']} x {j['v']} ({j['data']})" for j in
                                                            sorted(fixos, key=lambda j: (j["data"] or "", j["m"]))))
    # rodada (34 a 38) e data dos jogos do split pela RSSSF (o ogol não dá a rodada; em 2008/09 a 2010/11, nem a data)
    cs = set(liga)
    rs = [r for r in rodadas_rsssf(t) if r["rodada"] and r["rodada"] > RODADAS_SPLIT]
    usados = set()
    n_rod = n_dat = 0
    for j in jogos:
        if j["fase"] == "Fase regular":
            continue
        cand = [k for k, r in enumerate(rs) if k not in usados and j["m"] in nome_rs_curto(r["a"], cs, t)
                and j["v"] in nome_rs_curto(r["b"], cs, t) and (r["gm"], r["gv"]) == (j["gm"], j["gv"])]
        if len(cand) != 1:
            continue
        usados.add(cand[0])
        r = rs[cand[0]]
        if j["rodada"] is None:
            j["rodada"] = r["rodada"]
            n_rod += 1
        if not j["data"] and r["data"]:
            j["data"] = r["data"]
            j["obs"] = "; ".join(x for x in (j["obs"], "data da RSSSF (o ogol dá \"0000-00-00\")") if x)
            n_dat += 1
    if n_rod or n_dat:
        ocorr.append(f"split: {n_rod} jogos com a rodada da RSSSF e {n_dat} com a data dela (o ogol não as dá)")
    e = {"fase": "Fase regular", "grupo": None, "tb": final, "rs": None, "jogos": list(jogos), "base": [], "sem_jogos": False,
         "rotulo_tb": "Classificação final (fase regular e split)"}
    formato = ("33 rodadas com 12 clubes (três turnos); depois, o split: os 6 primeiros (Section A, pelo título) e os 6 "
               "últimos (Section B, contra o rebaixamento) em turno único, 5 rodadas, com os pontos acumulados")
    return {"etapas": [e], "jogos": jogos, "ordem": liga, "formato": formato,
            "fonte_ordem": "Wikipédia (ordem oficial: a Section A e depois a Section B)", "numeros": None, "ogol": True}


# ------------------------------------------------------------------ artilheiros
def artilheiros(ocorr) -> list[dict]:
    """niltops.html (RSSSF, desde 1947/48), em colunas: "1947/48 Jimmy Jones          (Celtic)               28"; os
    empates nas linhas seguintes, sem a temporada."""
    txt = texto_rsssf(DADOS / "rsssf" / "niltops.html")
    txt = txt[txt.find("Topscorer"):txt.find("About this document")]
    res, t = [], None
    for l in txt.split("\n"):
        m = re.match(r"^(\d{4}(?:/\d{2})?)?\s+(\S[^(]*?)\s*\(([^)]*)\)\s*(\d+)\b(.*)$", l)
        if not m:
            continue
        if m.group(1):
            rot = "1981/82" if m.group(1) == "1081/82" else m.group(1)
            t = rot if rot in TEMPORADAS_ORDEM and rot != PROXIMA else None
        if t is None:
            continue
        jogador, clube_txt = m.group(2).strip(), m.group(3).strip()
        c = nome_rs_1(clube_txt, t)
        if c is None:
            ocorr[t].append(f"artilheiro com o clube sem cadastro na lista da RSSSF: {jogador} ({clube_txt})")
        extra = m.group(5).strip()
        if extra:
            ocorr[t].append(f"artilheiro: {jogador} ({clube_txt}), {m.group(4)} gols {extra} (RSSSF)")
        res.append({"temporada": t, "jogador": ARTILHEIROS_NOME.get(jogador, jogador),
                    "clube": clubes.exibicao(c) if c else None, "gols": int(m.group(4)),
                    "fonte": "RSSSF (tablesn/niltops.html)"})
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
    # até 1993/94 a liga não tinha rebaixamento: quem não está na seguinte saiu por eleição, desistência ou dissolução
    for i, t in enumerate(LIGA[:LIGA.index(SEM_REBAIXAMENTO_ATE)]):
        for c in sorted(clubes_de[t] - clubes_de[LIGA[i + 1]]):
            if not c.startswith("?"):
                NAO_REBAIXADOS.setdefault((t, c), SEM_REBAIXAMENTO_TXT)
    ogol = {t: carregar_ogol(t) for t in LIGA + [PROXIMA]
            if TEMPORADAS_ORDEM[t] >= TEMPORADAS_ORDEM[OGOL_DESDE] and (DADOS / "ogol" / f"nir1_{t.replace('/', '-')}.json").exists()}
    ogol = {t: js for t, js in ogol.items() if js}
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
            est = (liga_split if t in SPLIT else liga_ogol)(t, W, ogol[t], ocorr[t])
        else:
            est = (liga_ia_ib if t in IA_IB else liga_wiki if t in SO_A_LIGA else
                   liga_wiki_fases if len(tabelas_liga(W)) > 1 else liga_wiki)(
                t, W, pts, ocorr[t])
        # desempates pelo título (as fichas da Wikipédia, conferidas com a nilhist): fora da tabela da liga
        if t in DESEMPATE_TITULO:
            EXTRA_TITULO[t] = desempates_wiki(t)
            FORMATO_EXTRA_TITULO[t] = ("; empate em pontos no 1º lugar: desempate pelo título"
                                       + (f" ({len(EXTRA_TITULO[t])} jogos)" if len(EXTRA_TITULO[t]) > 1 else " (jogo único)"))
        if t in EXTRA_TITULO:
            est["jogos"] = list(est["jogos"])
            for d, m, v, gm, gv, obs, autores in EXTRA_TITULO[t]:
                j = {"m": m, "v": v, "nm": m, "nv": v, "gm": gm, "gv": gv, "fase": "Desempate", "grupo": None,
                     "rodada": None, "data": d, "hora": None, "fonte": "Wikipédia (fichas) + RSSSF", "fonte_id": None,
                     "especial": None, "pen": None, "obs": obs}
                if autores:   # (o texto e as fichas do artigo da Wikipédia)
                    j["autores_rs"], j["fonte_autores"] = autores, "Wikipédia"
                est["jogos"].append(j)
            ocorr[t].append(f"{len(EXTRA_TITULO[t])} jogo(s) de desempate pelo título, fora da tabela da liga: "
                            + "; ".join(f"{m} {gm}-{gv} {v} ({d})" for d, m, v, gm, gv, *_ in EXTRA_TITULO[t]))
            est["formato"] += FORMATO_EXTRA_TITULO[t]
        # o número de turnos pela tabela publicada (três turnos de 1994/95 a 2002/03; quatro em 2003, 2004 e desde 2009)
        e_maior = max(est["etapas"], key=lambda e: len(e["tb"]["ativos"]))
        n_c = len(e_maior["tb"]["ativos"])
        j_c = Counter(pub_wiki(x, pts)[0] for x in e_maior["tb"]["ativos"]).most_common(1)[0][0] if n_c else 0
        turnos = {1: "turno único", 3: "três turnos", 4: "quatro turnos"}.get(round(j_c / (n_c - 1)) if n_c > 1 else 2)
        if turnos and len(est["etapas"]) == 1 and t not in SO_A_LIGA:
            est["formato"] = est["formato"].replace("(turno e returno)", f"({turnos})")
        if t in FORMATO_TEXTO:
            est["formato"] = FORMATO_TEXTO[t]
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
            # (as tabelas que casam pelo nome: a de números mais iguais aos da Wikipédia. Nos anos da IA e da IB, o outono e
            # a primavera têm quase os mesmos clubes)
            casadas = []
            for k_, tr in enumerate(livres):
                if len(tr) != len(e_["tb"]["ativos"]) or \
                        sum(x["jogos"] for x in tr) != sum(pub_wiki(y, pts)[0] for y in e_["tb"]["ativos"]):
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
                e_["rs"], e_["fonte_rs"] = ok, ok[0].get("_url") or url_rs
                livres.pop(k_)
            if not e_["rs"] and e_ is e0_ and not tabelas_rsssf(t):
                ocorr[t].append("a RSSSF não tem a tabela desta temporada (a página ier2026.html ainda não existe): só a "
                                "tabela da Wikipédia confere os jogos")
            elif not e_["rs"] and e_ is e0_:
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
            nao_jogados = []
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
                if not cand and j["ogol"]["resultado"] == "ANU":   # não jogado e fora das tabelas (2014/15)
                    nao_jogados.append(j)
                    continue
                if not cand:
                    raise SystemExit(f"{t}: jogo sem placar no ogol ({j['ogol']['resultado']}) e sem a matriz da Wikipédia: "
                                     f"{j['m']} x {j['v']} ({j['data']})")
                j["gm"], j["gv"] = cand[0]
                j["especial"] = "awd"
                j["obs"] = (f"resultado decidido fora de campo (no ogol: \"{j['ogol']['resultado']}\", sem placar); placar "
                            f"oficial pela matriz da Wikipédia")
                w_ = next((w for b in blocos_da(W, cs_e) for w in b["jogos"]
                           if (w["m"], w["v"], w["gm"], w["gv"]) == (j["m"], j["v"], j["gm"], j["gv"])), None)
                if w_:   # a nota da matriz e o W.O. sem gols ("+/-")
                    marca_matriz(j, w_)
                ocorr[t].append(f"{j['m']} x {j['v']} ({j['data']}): {j['ogol']['resultado']} no ogol; fica {j['gm']}-{j['gv']} "
                                f"pela matriz da Wikipédia")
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
            for m, v, fase, motivo, *extra in DERROTA_DOIS.get(t, []):
                e_ = next(e for e in etapas if e["fase"] == fase)
                d_, r_, id_, contra_ = (extra + [None, None, None, 0])[:4]   # (data, rodada, id do ogol, gols contra)
                j = {"m": m, "v": v, "nm": m, "nv": v, "gm": None, "gv": None, "fase": fase, "grupo": None, "rodada": r_,
                     "data": d_, "hora": None, "fonte": "Wikipédia (tabela)" + (" + ogol" if id_ else ""),
                     "fonte_id": f"ogol:{id_}" if id_ else None, "especial": "awd", "pen": None,
                     "obs": f"derrota para os dois: {motivo}", "dois": True, "dois_contra": contra_}
                e_["jogos"].append(j)
                jogos.append(j)
                ocorr[t].append(f"{m} x {v}: derrota para os dois ({motivo})")
            if t in SPLIT:   # os jogos do split contra a matriz da seção, a RSSSF e a ESPN
                conferir_split(t, jogos, W, espn.get(t, []), mapa_espn, ocorr[t])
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
            # (os pares em ordem fixa: o conjunto mudava a ordem das ocorrências de uma execução para outra)
            for par in sorted({frozenset((j["m"], j["v"])) for j in jogos if j["fonte"] == "ogol"}, key=sorted):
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
                # (os placares da matriz que o ogol ainda não tem nesse par; sem eles, os últimos: 2015/16, o Carrick 1-1
                # Ballinamallard da fase regular falta no ogol e o 2-1 do split está lá)
                ja = Counter((k["gm"], k["gv"]) for k in jogos if (k["m"], k["v"]) == (m, v))
                novos_pl = list((Counter(pl) - ja).elements())
                escolha = (novos_pl if len(novos_pl) == falta else pl[len(pl) - falta:]) if falta > 0 else []
                for gm, gv in escolha:
                    cand_w = [(w, b) for b in W["blocos"] for w in b["jogos"]
                              if (w["m"], w["v"], w["gm"], w["gv"]) == (m, v, gm, gv)]
                    if t in SPLIT and len(cand_w) > 1:
                        # (no split, o bloco da fase em que o jogo falta: 2016/17, o Carrick 1-2 Glentoran da Section B,
                        # com o mesmo placar do da 14ª rodada, que o ogol tem)
                        def falta_na_fase(wb):
                            f_ = fase_da_matriz(t, wb[1]["caminho"], m, v)
                            tem_f = sum(1 for k in jogos if (k["m"], k["v"], k["gm"], k["gv"]) == (m, v, gm, gv)
                                        and k["fase"] == f_)
                            precisa = sum(1 for w2, b2 in cand_w if fase_da_matriz(t, b2["caminho"], m, v) == f_)
                            return tem_f < precisa
                        cand_w = [wb for wb in cand_w if falta_na_fase(wb)] or cand_w
                    w, b_w = cand_w[0] if cand_w else (None, None)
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
                    j = {"m": m, "v": v, "nm": m, "nv": v, "gm": gm, "gv": gv,
                         "fase": fase_da_matriz(t, (b_w or {}).get("caminho"), m, v), "grupo": None,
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
            # ---- rodada (e data) da RSSSF nos jogos ainda sem rodada (os que entram pela matriz), pelo par e pelo placar
            # (um jogo só da RSSSF com eles, da mesma parte da temporada: a fase regular ou o split)
            sem_r = [j for j in jogos if j["rodada"] is None and j["gm"] is not None and j["fase"] in
                     ("Liga", "Fase regular", "Grupo do título", "Grupo de rebaixamento")]
            if sem_r:
                cs_r = {c for j in jogos for c in (j["m"], j["v"])}
                rs_all = rodadas_rsssf(t)
                n_r = 0
                for j in sem_r:
                    cand = [r for r in rs_all if j["m"] in nome_rs_curto(r["a"], cs_r, t)
                            and j["v"] in nome_rs_curto(r["b"], cs_r, t) and (r["gm"], r["gv"]) == (j["gm"], j["gv"])
                            and (r["rodada"] > RODADAS_SPLIT) == j["fase"].startswith("Grupo")]
                    if len(cand) != 1:
                        continue
                    j["rodada"] = cand[0]["rodada"]
                    if not j["data"] and cand[0]["data"]:
                        j["data"] = cand[0]["data"]
                        j["obs"] = "; ".join(x for x in (j["obs"], "data da RSSSF") if x)
                    n_r += 1
                if n_r:
                    ocorr[t].append(f"{n_r} jogos sem a rodada no ogol ficam com a da RSSSF ({rsssf_nome(t)}.html; o mesmo par "
                                    f"e o mesmo placar)")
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
            # jogos ainda sem data (o split de 2008/09 a 2010/11 no ogol, "0000-00-00"): a data da ESPN, pelo par e pelo
            # placar (um jogo só da ESPN com eles)
            usados_e = {id(j["espn"]) for j in jogos if j.get("espn")}
            n_esp_d = 0
            for j in jogos:
                if j["data"] or j["gm"] is None:
                    continue
                cand = [x for x in espn.get(t, []) if id(x) not in usados_e and (mapa_espn.get(x["mandante_id"]),
                        mapa_espn.get(x["visitante_id"]), x["gm"], x["gv"]) == (j["m"], j["v"], j["gm"], j["gv"])]
                if len(cand) != 1:
                    continue
                usados_e.add(id(cand[0]))
                j["data"], j["espn"] = cand[0]["data"], cand[0]
                j["obs"] = "; ".join(x for x in (j["obs"], "data da ESPN (o ogol dá \"0000-00-00\")") if x)
                n_esp_d += 1
            if n_esp_d:
                ocorr[t].append(f"{n_esp_d} jogos sem data no ogol (\"0000-00-00\") ficam com a data da ESPN (o mesmo par e "
                                f"o mesmo placar)")
            # autores dos gols da página da RSSSF (2004/05, a única com todos), pelo par e pelo placar
            n_aut = 0
            for r in rodadas_rsssf(t):
                if not r.get("autores"):
                    continue
                cs_a = {c for j in jogos for c in (j["m"], j["v"])}
                cand = [j for j in jogos if j["m"] in nome_rs_curto(r["a"], cs_a, t) and j["v"] in nome_rs_curto(r["b"], cs_a, t)
                        and (j["gm"], j["gv"]) == (r["gm"], r["gv"]) and not j.get("autores_rs")]
                au = autores_rsssf(r["autores"], r["gm"], r["gv"]) if len(cand) == 1 else None
                if au and t in AUTORES_RSSSF:
                    cand[0]["autores_rs"], cand[0]["fonte_autores"] = au, f"RSSSF ({rsssf_nome(t)}.html)"
                    n_aut += 1
            if n_aut:
                ocorr[t].append(f"autores dos gols de {n_aut} jogos pela página da RSSSF ({rsssf_nome(t)}.html), os que têm "
                                f"a conta certa com o placar")
            for x in fd.get(t, []):
                cand = [j for j in jogos if (j["m"], j["v"]) == (x["m"], x["v"]) and j["data"] == x["data"]]
                if cand:
                    cand[0]["fd"] = x
                    nomes[x["m"]][f"football-data:{x['nm']}"].add(t)

        if not era_ogol:
            casar_rsssf(t, etapas, jogos, pts, ocorr[t])   # rodada, data e o 3º placar (1995/96 a 2002/03)
            for e in etapas:
                resolver_wo(e, pts, ocorr[t])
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
                    # (nos grupos finais, a tabela leva os pontos da fase regular: a punição dela é a total, 2016/17)
                    elif ((not e["fase"].startswith("Grupo") or t not in METADE) and (t, x["clube"]) not in PONTOS_OFICIAIS
                          and (t, x["clube"]) not in PUNICAO_DEVOLVIDA):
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
                        "temporada": t, "fase": e.get("rotulo_tb", e["fase"]), "grupo": e["grupo"], "posicao": x["posicao"], "nome_fonte": x["nome"],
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
                        "temporada": t, "fase": e.get("rotulo_tb", e["fase"]), "grupo": e["grupo"], "posicao": x["posicao"], "nome_fonte": x["nome"],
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
            crits = ("saldo", "confronto", "vitorias", "media")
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
        fin_ = sorted((j for j in jogos if j["fase"] == "Desempate" and j["gm"] is not None and j["gm"] != j["gv"]),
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
        todos = [j for j in jogos if not j["fase"].startswith(("Desempate", "Play-off", "Final", "Disputa", "Semifinal"))]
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
        oficial = {x["clube"]: pub_wiki(x, pts)[6] for e in etapas
                   if e["fase"].startswith(("Grupo d", "Grupo i")) or e.get("oficial")
                   for x in e["tb"]["ativos"]}
        prox = LIGA[LIGA.index(t) + 1] if t != LIGA[-1] else PROXIMA
        if t in REBAIXADOS_PELA_MARCA:
            prox = "-"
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
        if t in INTERROMPIDA and SEM_PLACAR_OGOL.get(t):
            ocorr[t].append(f"{len(SEM_PLACAR_OGOL[t])} jogos que o ogol tem sem placar (\"ANU\" e \"ADI\", das rodadas que "
                            f"não houve) ficam de fora: não foram disputados")
        if t in REBAIXA_INTERROMPIDA:
            ocorr[t].append(f"temporada interrompida com rebaixamento: {REBAIXA_INTERROMPIDA[t]}")
        if t in INTERROMPIDA and t not in REBAIXA_INTERROMPIDA:   # (sem rebaixamento; o campeão: CAMPEAO_DECLARADO)
            for c in sorted(rebaixados):
                ocorr[t].append(f"{c} não está na temporada seguinte, mas não caiu (temporada interrompida, sem "
                                f"rebaixamento): {NAO_REBAIXADOS.get((t, c), 'sem o motivo nas fontes')}")
            rebaixados = set()
        campeao = None if t in INTERROMPIDA and t not in CAMPEAO_DECLARADO else ordem[0]
        co_c = CO_CAMPEAO.get(t, (None, ""))[0]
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
            if c in clubes.NOTAS:
                obs.append(clubes.NOTAS[c])
            if c == co_c:
                obs.append("co-campeão (título dividido)")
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
        # (PE-55: a hora do ogol x a da ESPN nos jogos da temporada que têm as duas)
        conf_ = [(j["hora"], hora_espn(j, j.get("espn"))) for j in jogos if j["hora"] and hora_espn(j, j.get("espn"))]
        CONF_HORA[t] = (len(conf_), sum(1 for a_, b_ in conf_ if a_ == b_))
        gols_ano = autor_ano = 0
        rot_id = t.replace("/", "-")
        for i, j in enumerate(jogos, 1):
            pid = f"{rot_id}-{i:04d}"
            e, x = j.get("espn"), j.get("fd")
            if j["fonte"] != "ogol":
                for lado in ("m", "v"):
                    nomes[j[lado]][f"{'rsssf' if j['fonte'] == 'RSSSF' else 'wikipedia'}:{j['n' + lado]}"].add(t)
            # (a hora local de Belfast pela ordem das fontes: hora_jogo, PE-57 e PE-55)
            hora = hora_jogo(t, j, e)
            fontes = [j["fonte"]] + (["football-data"] if x else []) + (["ESPN"] if e else [])
            ids = ([j["fonte_id"]] if j["fonte_id"] else []) + ([f"espn:{e['id']}"] if e else [])
            obs = j["obs"]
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
                                            "acrescimo": ac, "tipo": tipo, "fonte": j.get("fonte_autores", "RSSSF")})
                autor_ano += j["gm"] + j["gv"]

        if HORA_TROCADA.get(t):   # (PE-57: hora_jogo)
            js_ = HORA_TROCADA[t]
            ocorr[t].append(f"{len(js_)} jogo{'s' if len(js_) > 1 else ''} com outra hora que a do ogol, pela ordem única das "
                            f"fontes de hora (duas que concordam valem contra uma; sem isso, a ESPN e depois o ogol): "
                            + "; ".join(js_[:5]) + (f"; e mais {len(js_) - 5}" if len(js_) > 5 else ""))
        for x_ in HORA_PE55.get(t, []):   # (PE-55: hora_jogo)
            ocorr[t].append(f"hora do ogol num jogo sem hora (PE-55): {x_}")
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
            "pontos por mando (a experiência de 1981/82): vitória em casa 3, fora 4; empate em casa 1, fora 2 (o ponto a "
            "mais das vitórias e dos empates fora em ajuste_pontos; Wikipédia e RSSSF)" if t in CASA_FORA else "",
        ) if x]
        formato_ed = est["formato"]   # (antes do ogol, com as rodadas e as datas da RSSSF desde 1995/96)
        liga_js = [j for j in jogos if not j["fase"].startswith("Desempate")]
        if "sem datas (só a matriz de resultados)" in formato_ed and any(j["rodada"] for j in liga_js):
            formato_ed = formato_ed.replace("sem datas (só a matriz de resultados)",
                                            "a matriz de resultados, com a rodada e a data da RSSSF"
                                            if any(j["data"] for j in liga_js) else
                                            "a matriz de resultados, com a rodada da RSSSF (sem datas)")
        tab["edicoes"].append({
            "temporada": t, "ano_inicio": ano_inicio(t), "ano_fim": ano_fim(t), "nome_oficial": nome_oficial(t),
            "num_clubes": len(ordem), "pontos_vitoria": pts[0],
            "pontos_empate": pts[1] if pts == (3, 2, 1) else None, "pontos_derrota": pts[2] if pts == (3, 2, 1) else None,
            "formato": formato_ed + (f"; {INTERROMPIDA_TEXTO[t]}" if t in INTERROMPIDA else ""),
            "campeao": clubes.exibicao(campeao) if campeao else None,
            "vice": clubes.exibicao(ordem[1]) if campeao else None,
            "co_campeao": clubes.exibicao(co_c) if co_c else None,
            "fontes": (("Wikipédia + ogol + RSSSF" if t in MATRIZ_COM_DATAS_OGOL else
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
                               "criterio": ("pontos (acumulados com a fase regular), saldo de gols, gols marcados"
                                            if t in SPLIT else "pontos, saldo de gols") if grupo_ else
                               "jogo único; empate, jogo extra"}
                continue
            ida_volta = f.startswith("Play-off")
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
        tab["conferencia"].append({"temporada": t, "jogos": len(jogos), "jogos_esperados": esperados, "tabelas_conferidas": conferidas,
                                   "tabelas_divergentes": divergentes, "gols": gols_ano, "gols_com_autor": autor_ano,
                                   "observacao": (f"campeão {clubes.exibicao(campeao)}" if campeao else
                                                  "sem campeão (temporada interrompida)") + f"; lista da RSSSF: {nome_rs or '—'}"})
        linhas_rel.append((t, len(ordem), len(jogos), gols_ano, autor_ano, conferidas, divergentes,
                           clubes.exibicao(campeao) if campeao else "— (interrompida)",
                           pun))
        print(f"{t}: {len(jogos)} jogos, {len(ordem)} clubes, tabelas {conferidas} ok / {divergentes} div, autores {autor_ano}, "
              f"campeão {campeao or '—'}", flush=True)

    for x in tab["classificacao_final"]:   # quem só está nas tabelas (a seleção de 1953, sem jogos): o nome da Wikipédia
        if x["clube"] not in nomes:
            nomes[x["clube"]][f"wikipedia:{x['clube']}"].add(x["temporada"])
    if set(PONTOS_PASSADOS) - USADOS_PASSADOS:
        raise SystemExit(f"pontos passados sem o jogo: {sorted(set(PONTOS_PASSADOS) - USADOS_PASSADOS)}")
    if set(CORRIGE_MATRIZ) - USADOS_MATRIZ:
        raise SystemExit(f"correção de placar da matriz sem o jogo: {sorted(set(CORRIGE_MATRIZ) - USADOS_MATRIZ)}")
    for c, (cidade, pais) in sorted(clubes.CLUBES.items()):
        if c in nomes:
            tab["clubes"].append({"clube": clubes.exibicao(c), "regiao": None, "cidade": cidade, "pais": pais,
                                  "nomes_fonte": "|".join([f"{k}:{faixa(v)}" for k, v in sorted(nomes[c].items())]
                                                          + [f"epoca:{n}:{a}-{b}" if a != b else f"epoca:{n}:{a}"
                                                             for n, a, b in EPOCAS.get(clubes.exibicao(c), [])])})
    tab["paises"] = [{"codigo": "NIR", "nome": "Irlanda do Norte", "confederacao": "UEFA"},
                     {"codigo": "IRL", "nome": "Irlanda", "confederacao": "UEFA"}]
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


def hora_texto(tab: dict) -> str:
    """O parágrafo da hora no relatório (PE-T1)."""
    ids = [i[5:] for x in tab["partidas"] for i in (x["fonte_id"] or "").split("|") if i.startswith("ogol:")]
    n_meia = sum(1 for i in ids if i in MEIA_NOITE_OGOL)
    outro = sum(len(outro_dia(t, tab)) for t in sorted(OUTRO_DIA))
    n_troca, n_55 = sum(len(v) for v in HORA_TROCADA.values()), sum(len(v) for v in HORA_PE55.values())
    return (f"**Hora:** a hora local de Belfast (PE-T1), em {sum(1 for x in tab['partidas'] if x['hora'])} jogos, pela ordem "
            f"única das fontes (PE-57, decisão do Guilherme de 25/12/2026): duas que concordam valem contra uma; sem isso, a "
            f"da ESPN (UTC, no dia do jogo e com o mesmo placar), depois a do ogol, que vem no horário de Brasília, passada "
            f"para o fuso da liga (`coleta/comum-europa/fuso.py`); {n_troca} jogos ficam com a hora da ESPN no lugar da do "
            f"ogol. Pela PE-55, {n_55} jogo sem hora fica com a do ogol, numa temporada em que ele bate com a ESPN em 95% ou "
            f"mais dos jogos conferidos. {n_meia} jogos "
            f"do ogol sem hora (o ogol mostra a meia-noite do dia seguinte na Europa Central, de 19:00 a 22:00 em Brasília) "
            f"ficam sem hora. " + (f"{outro} jogos com a hora local noutro dia ficam sem hora (nas ocorrências da temporada)." if outro else
                                    "Nenhum jogo muda de dia com a conversão."))


def relatorio(linhas, ocorr, tab, criterios, mapa_espn) -> None:
    jogos = len(tab["partidas"])
    gols = sum(int(x["gols_mandante"] or 0) + int(x["gols_visitante"] or 0) for x in tab["partidas"])
    com_data = sum(1 for x in tab["partidas"] if x["data"])
    com_rodada = sum(1 for x in tab["partidas"] if x["rodada"])
    com_hora = sum(1 for x in tab["partidas"] if x["hora"])
    cr = Counter(c for c, _ in criterios.values())
    fecham = sum(1 for x in linhas if x[6] == 0 and x[5] > 0)
    fontes_gols = Counter(x["fonte"] for x in tab["gols"])
    out = [
        "# Campeonato Norte-Irlandês — coleta de dados", "",
        "Gerado por `python coleta/nir-1/importar.py`. Pacote em `data/coleta/nir-1/pacote/`.", "",
        f"**Edições:** {len(linhas)}, de 1890/91 a 2025/26: os 125 títulos oficiais da lista da RSSSF (tablesn/nilchamp.html), "
        "1890/91 a 1914/15, 1919/20 a 1939/40 e 1947/48 a 2025/26. Até 1920/21, a Irish League da ilha inteira, com os clubes "
        "de Dublin (Bohemian, Shelbourne, Tritonville, com o país IRL); depois, a liga da Irlanda do Norte. Ficam de fora as 11 "
        "temporadas não oficiais das guerras (Belfast & District League de 1915/16 a 1918/19 e Northern Regional League de "
        "1940/41 a 1946/47), as barragens com a 2ª divisão, os play-offs da vaga europeia e 2026/27. 1905/06 tem o título "
        "dividido (Cliftonville e Distillery, coluna `co_campeao`, D-07).", "",
        f"**Total:** {jogos} jogos ({com_data} com data, {com_rodada} com rodada, {com_hora} com hora), {gols} gols, "
        f"{len(tab['clubes'])} clubes; {len(tab['gols'])} gols com autor ({fontes_gols.get('ESPN', 0)} da ESPN, nos jogos de "
        f"2008/09 a 2015/16 e de 2020/21 que ela traz com os lances; "
        f"{sum(v for k, v in fontes_gols.items() if k.startswith('RSSSF'))} da página da RSSSF de 2004/05; "
        f"{fontes_gols.get('Wikipédia', 0)} das fichas dos desempates na Wikipédia); {len(tab['cartoes'])} cartões (ESPN). "
        f"{fecham} das {len(linhas)} temporadas fecham inteiras com as tabelas publicadas.", "",
        hora_texto(tab), "",
        "**Fontes:**",
        "- ogol (zerozero: \"liga-norte-irlandesa/264\"): base dos jogos desde 2003/04, com data, hora e rodada (as edições "
        "de antes vêm vazias); as edições pelo id (a página da competição não tem o seletor); calendários em "
        "`data/cache/ogol-nir-1/`;",
        "- Wikipédia (en): a matriz de resultados (base dos jogos de 1890/91 a 2002/03, sem datas; depois, conferência jogo a "
        "jogo, com a trava do isr-1), as tabelas (ordem oficial, punições, notas) e as fichas dos desempates pelo título "
        "(data, estádio e autores);",
        "- RSSSF: as tabelas finais de 1890/91 a 1997/98 (tablesn/nilhist.html) e as páginas das temporadas desde 1977/78 "
        "(nil78 a nil2026): conferência das tabelas; as rodadas (desde 1995/96) e as datas (desde 1996/97) dos jogos de antes "
        "do ogol, o voto na conferência do ogol, a rodada e a data dos jogos do split que o ogol não dá e os autores dos gols "
        "de 2004/05; a lista de campeões (nilchamp.html) e a de artilheiros (niltops.html, desde 1947/48);",
        "- ESPN (nir.1, consulta de um dia, desde 2008/09): autores dos gols (de 2008/09 a 2015/16 e em 2020/21), cartões, "
        "estádio e público, e a data dos jogos do split que o ogol dá sem data (2008/09 a 2010/11). O football-data não "
        "tem a liga.", "",
        "**Regras:** cada tabela publicada (Wikipédia e RSSSF, casadas pelo nome e pelos números, e só com o mesmo número de "
        "jogos) é comparada com a tabela calculada dos jogos. Placar do ogol diferente da matriz da Wikipédia: as trocas pela "
        "matriz só ficam quando melhoram a conferência da temporada inteira; nos jogos do split, quando a RSSSF ou a ESPN "
        "concorda com a matriz. Matriz que não fecha com as duas tabelas (que concordam entre si): a classificação fica com os "
        "números publicados (observação na linha). Rebaixado = clube que não está na 1ª divisão na temporada seguinte, depois "
        "de buscar o motivo; até 1993/94 a liga não tinha rebaixamento (os clubes eram eleitos), e ninguém fica como "
        "rebaixado; em 2007/08, a passagem para 12 clubes por candidatura e licença: só os dois últimos (Armagh City e "
        "Limavady United, sem a licença) ficam como rebaixados. Pontos: 2 por vitória até 1985/86 e 3 desde 1986/87.", "",
        "**Formatos:** pontos corridos em divisão única até 1994/95 (4 a 16 clubes, em turno e returno); a Premier Division de "
        "1995/96 a 2002/03 (8 clubes em 4 turnos em 1995/96 e 1996/97, 10 em 4 turnos de 1997/98 a 2001/02); 16 clubes em turno "
        "e returno de 2003/04 a 2007/08; desde 2008/09 (e em 2002/03), 12 clubes em 33 rodadas e o split: a Section A (os 6 "
        "primeiros, pelo título) e a Section B (contra o rebaixamento), em turno único, com os pontos acumulados (fases "
        "\"Fase regular\", \"Grupo do título\" e \"Grupo de rebaixamento\"; a tabela publicada é a final, de 38 jogos). 2019/20 "
        "parou na 31ª rodada (Linfield campeão pela média de pontos). Desempate pelo título em 1895/96, 1898/99, 1904/05, "
        "1905/06 (dois empates: título dividido), 1910/11, 1937/38, 1949/50, 1960/61 e 1961/62 (fase \"Desempate\").", "",
        f"**Desempate:** o critério calculado que reproduz a ordem oficial (saldo em {cr['saldo']} tabelas, confronto direto "
        f"em {cr['confronto']}, número de vitórias em {cr['vitorias']}, média de gols em {cr['media']}).", "",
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
        "- Cadastro em `coleta/comum-europa/clubes_nir.py` (identidade 1, Guilherme, 23/12/2026): um clube por artigo da "
        "Wikipédia (em inglês), seguindo os redirecionamentos de 23/12/2026 (`data/coleta/nir-1/wikipedia/"
        "redirecionamentos.json`): o \"Bohemian Dublin\" de 1905/06 com o Bohemian F.C.; o Distillery e o Lisburn Distillery "
        "são o mesmo artigo, e o Newry Town e o Newry City de 1923 também. Separados: o Ballymena F.C. (1928/29 a 1933/34) e o "
        "Ballymena United; o Newry City F.C. (\"Newry City (1923)\") e o Newry City A.F.C. (\"Newry City\", desde 2013); o "
        "Belfast Celtic (o \"Celtic FC\" da RSSSF) e o Celtic da Escócia.",
        "- Os clubes de Dublin (Bohemian, Shelbourne) e o Derry City usam as chaves do `clubes_irl.py` (o mesmo clube do "
        "irl-1); o Tritonville, de Dublin, é novo (país IRL).",
        "- Nomes que já existem noutro país ganham a cidade: \"YMCA (Belfast)\" (o YMCA de Dublin está no irl-1), \"Royal Scots "
        "(Belfast)\" e \"King's Own Scottish Borderers (Belfast)\" (os times desses regimentos em Hong Kong estão no hkg-1).",
        "- Os times dos regimentos britânicos (Lancashire Fusiliers, North Staffordshire Regiment, Royal Scots e King's Own "
        "Scottish Borderers, de 1891/92 a 1903/04) têm o país NIR e a cidade Belfast, com uma nota na linha da classificação.",
        "- Nas fontes sem link (ogol, RSSSF, ESPN), o código do ogol e os padrões do cadastro (`OGOL`, `PADROES`; a RSSSF "
        "escreve \"Linfield Belfast\", \"FC Coleraine\", \"KOSB Regiment\"); \"Ballymena\" e \"Newry\" pela temporada "
        "(`POR_TEMPORADA`).",
        "- Os nomes de cada fonte, com as temporadas, estão em `nomes_fonte` do `clubes.csv`.", "",
        "## O que não deu para coletar", "",
        "- **Datas de 1890/91 a 1995/96:** o ogol não tem os jogos, a matriz da Wikipédia e a nilhist não trazem datas, e as "
        "páginas da RSSSF de 1977/78 a 1994/95 só têm a tabela (a de 1995/96 dá as rodadas, sem o dia). Os jogos de desempate "
        "pelo título têm a data (as fichas da Wikipédia).",
        "- **Placar de uma fonte só de 1890/91 a 2002/03:** a matriz da Wikipédia, conferida pelos totais das tabelas da "
        "Wikipédia e da RSSSF (e, desde 1995/96, com as rodadas da RSSSF). Nas primeiras temporadas faltam jogos na matriz "
        "(não disputados ou sem o placar): a classificação fica com os números publicados.",
        "- **Autores dos gols antes de 2008/09 (menos 2004/05), de 2016/17 a 2019/20 e desde 2021/22:** a ESPN não traz os "
        "lances nesses anos; a RSSSF traz os autores de 1999/2000 só em parte.",
    ]
    RELATORIO.parent.mkdir(parents=True, exist_ok=True)
    RELATORIO.write_text("\n".join(out) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
