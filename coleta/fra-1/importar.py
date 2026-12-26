"""Monta o pacote da 1ª divisão francesa (fra-1), 1932/33 a 2025/26, e o relatório docs/coleta/fra-1.md.

Base dos jogos: engsoccerdata. Cada jogo é casado pelo par mandante x visitante, que é único na fase (turno e
returno), com:
  ogol           rodada oficial e conferência de placar (clubes casados pelo código do ogol, por votação); completa as
                 temporadas em que a base vem com jogos faltando ou fora da temporada (ver `reparar`);
  football-data  1993/94+: conferência de placar; hora (2019/20+, no horário do Reino Unido) e estatísticas por time (sem
                 árbitro: os arquivos da França não têm);
  ESPN           2001/02+: hora (UTC), estádio, público, gols e cartões com minuto (clubes casados pelo código da ESPN);
  RSSSF          matriz de resultados e tabela final de 1932/33 a 1997/98 (tablesf/franfullhist.html), tabela final das
                 temporadas seguintes e lista de artilheiros (tablesf/frantops.html);
  Wikipédia      tabela final de cada temporada (ordem oficial, punições) e lista de campeões.

Regras: o placar é o da base; jogo que falta na base entra pelo ogol, com o motivo. Os gols da ESPN só entram quando
a soma bate com o placar. Hora local de Paris (PE-T1): football-data, ESPN ou ogol (horário de Brasília), convertidos
por coleta/comum-europa/fuso.py.

Uso: python coleta/fra-1/importar.py
"""
from __future__ import annotations

import csv
import json
import re
import sys
from collections import Counter, defaultdict
from datetime import date, datetime, timedelta
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum-europa"))
sys.path.insert(0, str(AQUI))
import clubes_fra as clubes  # noqa: E402
from edicoes import DADOS, RAIZ, TEMPORADAS, nome_oficial, rsssf_url, temporada, wiki_titulo  # noqa: E402
from pacote import gravar  # noqa: E402
import notas_wiki  # noqa: E402
from rsssf_fra import ler as ler_hist  # noqa: E402
from wiki_tabela import limpar, tabelas as wiki_tabelas  # noqa: E402
import fuso  # noqa: E402

SLUG = "fra-1"
LOCAL = fuso.fuso(SLUG)   # hora local francesa (Europe/Paris)
N_HORA: Counter = Counter()   # de onde veio a hora de cada jogo (PE-T1), para o relatório
# temporadas em que a hora do ogol está no horário de Brasília (conferida): 1996/97 (com o calendário do transfermarkt, 151
# de 151 iguais) e 2001/02 em diante (com a ESPN, 96% iguais). Em 1997/98 e 1998/99 o ogol dá 1 hora a mais que o
# transfermarkt (489 jogos) e que as fichas da Wikipédia fr (28 jogos do Olympique de Marseille de 1997/98); de 1946/47 a
# 1950/51 a hora do ogol não é a de Brasília (o transfermarkt dá 4 a 5 horas a menos): nessas, o jogo fica sem hora
OGOL_HORA = {1996} | set(range(2001, 2100))
DIVISIONE = None   # (só na Itália: temporada com grupos)
PACOTE = DADOS / "pacote"
RELATORIO = RAIZ / "docs" / "coleta" / "fra-1.md"

# placar corrigido na base: (ano, mandante, visitante) -> (gols, gols, motivo). Chaves de clubes_fra.
RSSSF_WIKI_1932 = "o ogol traz outro placar; a matriz e a tabela do grupo da RSSSF e a tabela do grupo da Wikipédia fecham com este"
CORRECOES: dict[tuple, tuple] = {
    (1932, "FC Mulhouse", "Olympique Lillois Lille"): (1, 2, RSSSF_WIKI_1932),
    (1932, "Stade Olympique Montpellierain", "SC Fives Lille"): (4, 2, RSSSF_WIKI_1932),
    (1932, "CA Paris (alt)", "SC Fives Lille"): (1, 2, RSSSF_WIKI_1932),
    (1932, "SC Fives Lille", "Stade Olympique Montpellierain"): (2, 3, RSSSF_WIKI_1932),
    (1932, "SC Fives Lille", "CA Paris (alt)"): (0, 2, RSSSF_WIKI_1932),
    # revisão FR-007: a base troca os placares dos dois jogos (ogol, matriz da RSSSF e grade da Wikipédia fr)
    (1947, "Racing Club de France", "Stade Francais FC"): (5, 1, "o ogol, a matriz da RSSSF e a grade da Wikipédia fr dão 5-1; a "
                                                                 "base traz 0-1 (o placar do outro jogo)"),
    (1947, "Stade Francais FC", "Racing Club de France"): (1, 0, "o ogol, a matriz da RSSSF e a grade da Wikipédia fr dão 1-0; a "
                                                                 "base traz 1-5 (o placar do outro jogo)"),
    # revisão FR-017: fontes divididas (base, ogol e RSSSF x Wikipédia fr e pari-et-gagne.com), decididas pelo jornal do dia
    # seguinte (letempsarchives.ch; texto da página e recorte da imagem em data/coleta/fra-1/jornais/), que traz os outros
    # resultados da rodada iguais aos do pacote
    (1935, "Valenciennes FC", "Olympique Marseille"): (2, 2, "a Gazette de Lausanne de 02/09/1935 (p. 3) dá \"Valenciennes-Anzin-"
                                                            "Ol. Marseille 2-2\", como a Wikipédia fr; a base troca os placares dos "
                                                            "dois jogos (0-1 aqui)"),
    (1935, "Olympique Marseille", "Valenciennes FC"): (1, 0, "o Journal de Genève de 27/01/1936 (p. 6) dá \"Olymp. Marseille-US "
                                                            "Valenciennes 1-0\", como a Wikipédia fr; a base troca os placares dos "
                                                            "dois jogos (2-2 aqui)"),
    (1937, "Valenciennes FC", "Excelsior Roubaix"): (1, 0, "a Gazette de Lausanne de 08/11/1937 (p. 3) dá \"Valenciennes-Excelsior, "
                                                          "1-0\", como a Wikipédia fr e o pari-et-gagne.com; o ogol e a RSSSF dão 1-1"),
    (1937, "Excelsior Roubaix", "Valenciennes FC"): (5, 0, "a Gazette de Lausanne de 11/04/1938 (p. 3) dá \"Excelsior-Valenciennes "
                                                          "5-0\" (na imagem; o OCR lê 6-0), como a Wikipédia fr e o "
                                                          "pari-et-gagne.com; o ogol e a RSSSF dão 4-0"),
}

# resultado dado no tribunal: (ano, mandante, visitante) -> (gols, gols, motivo). Fica `awd`.
# (gols, gols, vencedor, placar de campo, motivo): gols None = fica o placar da base; vencedor "m"/"v" = vitória dada no
# tribunal com o placar mantido (a vitória conta, os gols ficam os registrados)
TRIBUNAL: dict[tuple, tuple] = {
    (1990, "Sporting Toulon Var", "Paris Saint-Germain"): (
        None, None, "v", None, "empate em campo mudado em vitória do PSG (RSSSF: \"changed in win for Paris St. Germain\"; a "
                               "tabela da RSSSF e a da Wikipédia contam a vitória)"),
    (2000, "AS Saint-Etienne", "Toulouse FC"): (
        0, 0, "v", "1-0", "o Saint-Étienne escalou jogador com passaporte falso: vitória dada ao Toulouse com 0-0 (RSSSF)"),
    (2000, "FC Metz", "Stade Rennes"): (
        0, 2, None, "2-2", "o Metz escalou o goleiro Mondragón irregularmente: 0-2 para o Rennes (RSSSF)"),
    (2013, "FC Nantes", "SC Bastia"): (
        0, 0, "v", "2-0", "vitória dada ao Bastia com 0-0 (RSSSF: \"awarded 0-0 win to Bastia; originally 2-0\")"),
    (1946, "Olympique Marseille", "Girondins Bordeaux"): (
        0, 0, "m", "0-0", "as tabelas das Wikipédias fr e en contam a vitória do Marseille (a grade fr mostra 0-0), e só com ela "
                          "as tabelas fecham; não conferido em jornal da época (revisão FR-005)"),
    (1951, "Olympique Marseille", "Racing Club de France"): (
        0, 0, "v", "2-3 (abandonado aos 88 minutos, invasão de campo)",
        "vitória dada ao Racing com 0-0 (Wikipédia fr: \"gagné 0-0 sur tapis vert\"; transfermarkt: W.O.) (revisão FR-003)"),
    (1955, "FC Nancy (1935)", "Olympique Marseille"): (
        0, 0, "v", "2-4 (abandonado aos 87 minutos, invasão de campo)",
        "vitória dada ao Marseille com 0-0 (Wikipédia fr: \"gagné sur tapis vert par l'OM\"; transfermarkt: W.O.) (revisão "
        "FR-004)"),
    (1992, "Valenciennes FC", "Olympique Marseille"): (
        0, 0, "nenhum", "0-1", "declarado perdido para os dois clubes (caso VA-OM; Wikipédia fr; a RSSSF também conta "
                               "derrota para o Marseille) (revisão FR-006)"),
    (2016, "SC Bastia", "Olympique Lyon"): (
        0, 0, "v", "0-0 (abandonado no intervalo)", "abandonado no intervalo por invasão de campo; vitória dada ao Lyon com 0-0 "
                                                   "(RSSSF; as tabelas não contam os gols)"),
}

# mando trocado na base: (ano, data, mandante da base, visitante da base) -> motivo
INVERTIDOS: dict[tuple, str] = {}

# jogo que falta na base: (ano, mandante, visitante) -> (data, gols, gols, vencedor dado no tribunal ou None, motivo)
ACRESCIMOS = {
    (2006, "FC Nantes", "Toulouse FC"): (
        "2007-05-19", 0, 0, "v", "falta no engsoccerdata; o ogol o marca como W.O.: invasão de campo da torcida do Nantes, a "
                                 "liga deu a vitória ao Toulouse e manteve o 0-0 (RSSSF: \"awarded 0-0 win to Toulouse\"; a tabela da "
                                 "Wikipédia conta a vitória)"),
}

# temporadas que a base traz erradas: montadas pelo calendário do ogol mesmo que a contagem feche
FORCAR_OGOL = {
    1932: "o engsoccerdata junta os dois grupos de 1932/33 num só, de 14 clubes, todos os jogos em 01/07/1933",
    **{a: "o engsoccerdata traz clubes que não estavam na 1ª divisão nesta temporada (a RSSSF e a Wikipédia têm outros)"
       for a in (1933, 1934, 1935, 1936)},
}

# temporada interrompida: aceita menos jogos que o turno e returno completo
INTERROMPIDAS = {2019: "interrompida em março de 2020 pela pandemia de covid-19 (279 de 380 jogos); a classificação final é "
                       "pela média de pontos por jogo"}

# ponto de bônus (revisão FR-002): 1973/74, 1 ponto a mais para quem marca 3 gols ou mais no jogo, qualquer que seja o
# resultado; 1974/75 e 1975/76, 1 ponto a mais por vitória com 3 gols ou mais de diferença (Wikipédia fr)
BONUS = {1973: "gols", 1974: "diferenca", 1975: "diferenca"}

# clube que não está na temporada seguinte por fusão, sem ter caído (revisão FR-001; RC Roubaix pela decisão D-18 c)
FUSOES: dict[tuple, str] = {
    (1938, "Olympique Lillois Lille"): "fundiu-se com o SC Fives no Lille OSC (guerra), que ficou com a vaga dos dois",
    (1938, "SC Fives Lille"): "fundiu-se com o Olympique Lillois no Lille OSC (guerra), que ficou com a vaga dos dois",
    (1938, "Excelsior Roubaix"): "fundiu-se com o RC Roubaix no CO Roubaix-Tourcoing (guerra), que ficou com a vaga do Excelsior",
    (1938, "RC Roubaix"): "fundiu-se com o Excelsior no CO Roubaix-Tourcoing (guerra)",
    (1966, "Toulouse FC (1937)"): "fundiu-se com o Red Star, que ficou com a vaga (Red Star FC)",
}
# rebaixado fora de campo: observação na classificação final (revisão FR-015)
ADMINISTRATIVOS: dict[tuple, str] = {
    (1990, "Girondins Bordeaux"): "rebaixado administrativamente pela DNCG",
    (1990, "Stade Brest"): "rebaixado administrativamente pela DNCG",
    (1990, "OGC Nice"): "rebaixado administrativamente pela DNCG",
    (1993, "Olympique Marseille"): "rebaixado pela FFF (caso VA-OM)",
    (2000, "Toulouse FC"): "rebaixado administrativamente pela DNCG (para o National)",
    (2016, "SC Bastia"): "rebaixado administrativamente pela DNCG",
    (1932, "FC Antibes"): "1º do grupo B, excluído da final por suborno (revisão FR-020); não há 3º lugar oficial",
    # parecer de 26/12/2026, item 1 (D-18): fora da zona, com o motivo (nota da tabela da Wikipédia)
    (1971, "Paris Saint-Germain"): "rebaixado administrativamente para a Division 3 depois da separação do Paris FC, "
                                   "que ficou com a vaga (terminou em 16º)",
}
# clube que não está na temporada seguinte e não caiu (D-18; parecer de 26/12/2026, item 1: desistência não é queda):
# (ano, clube) -> motivo. Fonte: a nota da tabela da Wikipédia.
NAO_REBAIXADOS: dict[tuple, str] = {
    (1948, "SR Colmar"): "renunciou ao status profissional e foi para o CFA (amador); terminou em 11º, fora da zona de "
                         "queda",
    (1969, "FC Rouen"): "renunciou ao status profissional e foi para a Division 2; terminou em 12º, e naquela temporada "
                        "ninguém caiu em campo (a Division 1 passou a 20 clubes)",
}
# ajuste de pontos da Wikipédia (en) que não é punição: (ano, clube) -> motivo
IGNORAR_AJUSTE: dict[tuple, str] = {
    (1992, "Valenciennes FC"): "a Wikipédia en desconta 1 ponto para representar a derrota dos dois no tribunal",
    (1992, "Olympique Marseille"): "a Wikipédia en desconta 1 ponto para representar a derrota dos dois no tribunal",
}
# observação da linha na classificação final (ano, clube) -> texto: no lugar da nota da Wikipédia en
OBS_CLASSIF: dict[tuple, str] = {
    # RC4-017: a nota da Wikipédia en ("1 ponto a menos") é o jeito dela de mostrar a derrota dos dois no tribunal
    (1992, "Olympique Marseille"): "Valenciennes x Marseille (20/05/1993) declarado perdido para os dois (caso VA-OM); sem "
                                   "desconto de pontos",
    (1992, "Valenciennes FC"): "Valenciennes x Marseille (20/05/1993) declarado perdido para os dois (caso VA-OM); sem "
                               "desconto de pontos",
    # FR-013 (decisão D-24 b): contado como o Lyon, com nota
    (1945, "Olympique Lyon"): "Lyon OU (Lyon olympique universitaire); o Olympique Lyonnais nasceu em 1950 da seção de futebol "
                              "do LOU e é contado como o mesmo clube",
    # parecer de 26/12/2026, item 1 (D-18 d): rebaixados em campo e readmitidos (nota da tabela da Wikipédia)
    (1969, "AC Ajaccio"): "rebaixado em campo (perdeu o play-off de rebaixamento) e readmitido: a Division 1 passou a 20 "
                          "clubes",
    (1969, "Valenciennes FC"): "rebaixado em campo (18º) e readmitido: a Division 1 passou a 20 clubes",
}
# punição que só a RSSSF traz e que não se confirma: (ano, clube) -> motivo (revisão FR-010)
NAO_PUNIR: dict[tuple, str] = {
    (2008, "Le Havre AC"): "a RSSSF dá 1 ponto a menos ao Le Havre; as Wikipédias fr e en dão 26 pontos, sem punição nem nota",
}
# critério de desempate por época (revisão FR-018): a Wikipédia fr cita a média de gols em todas as temporadas até 1961/62
# e nenhuma depois; desde 1962/63, saldo (o confronto direto como último critério)
ULTIMO_MEDIA = 1961
# temporada em que a ordem oficial vem do critério da época (a da tabela usada não o segue) (FR-018)
ORDEM_PELO_CRITERIO = {1953: "pela média de gols, a regra da época, Nancy (50/65 = 0,769) fica à frente do Metz (45/59 = 0,763), "
                             "como na Wikipédia fr; a RSSSF põe o Metz em 12º"}
# datas corrigidas (revisão FR-009): data/coleta/fra-1/correcoes/datas.csv (os 41 jogos em que o transfermarkt e o ogol
# concordam contra a base por 3 dias ou mais) e as datas tiradas do jornal do dia seguinte (FR-017). Os 99 de 1-2 dias ficam
# com a base (decisão PE-53 do Guilherme, 24/12/2026): a lista, com a 3ª fonte quando há, está em
# data/coleta/fra-1/correcoes/datas_1_2_dias.csv e vai para o relatório
CORRECOES_DIR = DADOS / "correcoes"
DATAS: dict[str, list] = {}
DATAS_1_2: dict[str, list] = {}

# artilheiros: nomes de jogo (revisão FR-019, Wikipédia fr) e correções à lista da RSSSF (FR-011, D-17 b)
NOMES_ARTILHEIRO = {
    'Tadeusz "Thadée" Cisowski': "Thadée Cisowski", "Touré Sékou": "Sékou Touré", 'André "Trello" Abbeglen': "André Abegglen",
    'Robert Furois "Mercier"': "Robert Mercier", 'Deszö Kronenberger "Koranyi"': "Désiré Koranyi",
    'Edouard Kargulewicz "Kargu"': "Édouard Kargu", 'Pedro Correia "Pauleta"': "Pauleta", "Alen Boksic": "Alen Bokšić",
    "Zlatan Ibrahimovic": "Zlatan Ibrahimović", "Vahid Halilhodzic": "Vahid Halilhodžić",
    # RC4-016: nome usual (lista de artilheiros da Wikipédia fr)
    '"Sonny" Anderson': "Sonny Anderson", 'Jozef "Pépi" Humpal': "Josef Humpal", "Anderson Luiz de Carvalho Nenê": "Nenê",
}
ARTILHEIROS_EXTRA = {   # (ano, jogador, clube) -> gols: artilheiros empatados que a RSSSF não lista
    (1979, "Delio Onnis", "AS Monaco"): 21, (1983, "Patrice Garande", "AJ Auxerre"): 21,
}
GOLS_ARTILHEIRO = {(1992, "Alen Bokšić"): (23, "a RSSSF dá 22; fica a contagem oficial da LFP (23), como no ES-005 "
                                                "(decisão D-17 b)")}

GRUPOS_1932 = 1932   # 1932/33: grupos A e B (10 clubes cada) e final entre os primeiros

# explicação de cada divergência que sobra entre fontes (vai para o relatório, antes das ocorrências da temporada)
WIKI_ERRA = "a tabela da Wikipédia erra gols, vitórias ou empates de alguns clubes; a da RSSSF fecha com os jogos e dá a ordem"
RSSSF_ERRA = "a tabela da RSSSF tem erro de digitação em um clube (gols ou V-E-D que não somam); a da Wikipédia fecha com os jogos"
EXPLICACOES: dict[int, list[str]] = {
    1937: ["Excelsior 4-0 Valenciennes e Valenciennes 1-1 Excelsior (ogol e RSSSF, matriz e tabela): a Wikipédia fr e o "
           "pari-et-gagne.com dão 5-0 e 1-0, que fecham com as tabelas das Wikipédias fr e en. A Gazette de Lausanne de "
           "08/11/1937 e de 11/04/1938 dá 1-0 e 5-0: ficam os placares do jornal (revisão FR-017)",
           "a RSSSF chama de \"AMIENS\" o clube que o ogol e a Wikipédia dão como Antibes (os resultados são os mesmos)",
           "o ogol não tem a data de mais da metade dos jogos (traz 01/07/1937): ficam sem data",
           "com os placares do jornal, a tabela da Wikipédia fecha com os jogos e dá a ordem; a da RSSSF conta o 1-1 e o 4-0"],
    1945: ["Bordeaux 0-3 Sète e Sète 2-4 Bordeaux: a Wikipédia fr e o pari-et-gagne.com dão Bordeaux 4-2 e Sète 3-0 (as tabelas "
           "não decidem: os totais são os mesmos). Fica a base; conferir num jornal "
           "da época (revisão FR-017)",
           "Red Star x Cannes: a base traz 1-1 e o ogol 0-0. A tabela da RSSSF e a da Wikipédia fecham com 0-0, mas a nota da "
           "RSSSF diz \"possibly Red Star - Cannes 1-1; off. goal averages 63-60 (RS) resp. 52-56 (C)\", que é o 1-1 da base. "
           "Fica a base"],
    1946: ["a tabela da RSSSF dá ao CO Roubaix-Tourcoing 11 derrotas (os números não somam 38 jogos; são 9)"],
    1951: ["a tabela da RSSSF conta Marseille x Racing (0-0, vitória do Racing no tribunal) como empate; a da Wikipédia conta "
           "a vitória e fecha com os jogos"],
    1953: [WIKI_ERRA],
    1955: ["a tabela da RSSSF conta Nancy x Marseille (0-0, vitória do Marseille no tribunal) como empate; a da Wikipédia en "
           "erra 1 gol de Marseille e Nancy (a Wikipédia fr fecha com os jogos)"], 1975: [WIKI_ERRA], 1979: [
        "a RSSSF chama de \"GRENOBLE\" o Bastia (o Grenoble não estava na 1ª divisão)", WIKI_ERRA], 1984: [WIKI_ERRA],
    1952: [RSSSF_ERRA], 1965: [RSSSF_ERRA], 1986: [RSSSF_ERRA],
    1963: ["Toulouse x Reims: a base e a tabela da Wikipédia trazem 0-0; o ogol e a matriz da RSSSF trazem 2-2 (e a tabela da "
           "RSSSF tem 8 gols a menos para o Toulouse). Fica a base"],
    1971: ["Nice x Lille: a base, o ogol e a tabela da Wikipédia trazem 3-1; a RSSSF traz 3-0. Fica a base"],
    1992: ["o título foi tirado do Marseille (suborno no jogo com o Valenciennes) e ninguém foi declarado campeão",
           "Valenciennes x Marseille (20/05/1993, o jogo do caso VA-OM): 0-1 em campo; declarado perdido para os dois, com 0-0 "
           "(Wikipédia fr; revisão FR-006)",
           "a tabela da Wikipédia en conta esse jogo como empate e desconta 1 ponto de cada um; a da RSSSF dá ao Valenciennes 57 "
           "gols sofridos (os jogos, 56)"],
    2008: ["Le Havre: a RSSSF dá 1 ponto a menos; as Wikipédias fr e en dão 26 pontos, sem punição nem nota. Fica sem "
           "punição (revisão FR-010)"],
    1958: ["Sochaux 4-3 Rennes (24/05/1959): a base, o ogol, o transfermarkt e a Wikipédia fr (grade e tabela) dão 4-3; só a "
           "RSSSF e a tabela da Wikipédia en dão 2-1. Fica o 4-3 (revisão FR-008)"],
    1935: ["Valenciennes 0-1 Marseille e Marseille 2-2 Valenciennes: a Wikipédia fr dá o mando ou o placar ao contrário (2-2 e "
           "1-0; o pari-et-gagne.com também; as tabelas não decidem). A Gazette de Lausanne de 02/09/1935 e o Journal de "
           "Genève de 27/01/1936 dão Valenciennes 2-2 Marseille e Marseille 1-0 Valenciennes: ficam os placares do jornal "
           "(revisão FR-017)"],
    1950: ["Toulouse 0-2 Lille e Lille 1-2 Toulouse: a Wikipédia fr, a RSSSF e o pari-et-gagne.com dão Lille 2-0 e Toulouse 2-1. Fica a base (o ogol e "
           "o transfermarkt também); conferir num jornal da época (revisão FR-017)"],
}

COMPETICAO = {
    "slug": "fra-1", "nome": "Campeonato Francês", "nome_curto": "Francês", "tipo": "liga", "nivel": 1,
    "pais": "FRA", "pais_nome": "França", "regiao": None, "confederacao": "UEFA",
    "rotulo_painel": "Francês", "menu_painel": "França · 1ª divisão",
    "do_painel": "do Campeonato Francês", "o_painel": "o Campeonato Francês",
    "observacao": "1ª divisão francesa desde a criação do campeonato profissional (1932/33): Division 1 até 2001/02 e Ligue 1 "
                  "depois. Sem 1939/40-1944/45 (campeonatos de guerra, não reconhecidos). 1932/33 teve dois grupos e final. "
                  "Não inclui os barrages (jogos de acesso e rebaixamento contra clubes da 2ª divisão).",
}


def ler_csv(arq: Path) -> list[dict]:
    with arq.open(encoding="utf-8-sig", errors="replace") as f:
        return list(csv.DictReader(f))


def data_fd(s: str) -> str:
    d, m, y = s.split("/")
    y = int(y) + (2000 if len(y) == 2 and int(y) < 50 else 1900 if len(y) == 2 else 0)
    return f"{y:04d}-{int(m):02d}-{int(d):02d}"


def _hora_espn(j: dict, e: dict | None) -> str | None:
    """Hora da ESPN (UTC) no fuso do jogo, quando cai no dia do jogo."""
    if e:
        local = e["utc"].astimezone(LOCAL)
        if local.date().isoformat() == j["data"]:
            return local.strftime("%H:%M")
    return None


def _hora_ogol(a: int, j: dict, o: dict | None) -> tuple[str | None, str | None]:
    """Hora do ogol (horário de Brasília) no fuso do jogo, quando o ogol dá o mesmo dia, nas temporadas de OGOL_HORA. O
    "00:00" do ogol é hora desconhecida: cru (03:00-05:00 em Paris) ou já convertido para Brasília (meia-noite ou depois
    em Paris, no dia seguinte; ou 23:00 na noite em que acaba o horário de verão europeu, quando a conversão não passa da
    meia-noite); nos dois casos fica sem hora."""
    if not (o and o.get("hora") and o["hora"][:5] != "00:00" and j["data"] and o["data"] == j["data"]):
        return None, None
    if (fuso.mudou_dia(o["data"], o["hora"], "ogol", SLUG)
            or fuso.hora_local(o["data"], o["hora"], "ogol", SLUG) >= "23:00"):
        return None, "ogol, 00:00"
    if a not in OGOL_HORA:
        return None, "ogol, fora de Brasília"
    return fuso.hora_local(o["data"], o["hora"], "ogol", SLUG), "ogol"


def hora_jogo(a: int, j: dict, o: dict | None, e: dict | None, x: dict | None) -> tuple[str | None, str | None]:
    """Hora local (Paris) do jogo e a fonte dela (PE-T1, com coleta/comum-europa/fuso.py): a do football-data (que vem no
    horário do Reino Unido), menos quando a ESPN e o ogol concordam contra ela (duas fontes contra uma); senão a da ESPN
    (UTC), quando cai no dia do jogo; senão a do ogol (horário de Brasília; ver _hora_ogol)."""
    h_es = _hora_espn(j, e)
    if x and x.get("Time"):
        d = data_fd(x["Date"])
        h_fd = fuso.hora_local(d, x["Time"], "football-data", SLUG)
        if h_es and h_es != h_fd and h_es == _hora_ogol(a, j, o)[0]:
            return h_es, "ESPN, contra o football-data"
        return h_fd, "football-data, outro dia" if fuso.mudou_dia(d, x["Time"], "football-data", SLUG) else "football-data"
    if h_es:
        return h_es, "ESPN"
    return _hora_ogol(a, j, o)


def ocorr_hora(n: Counter, ocorr_a: list) -> None:
    """Ocorrências da temporada sobre a hora (PE-T1): a hora que passaria para outro dia."""
    if n["ogol, 00:00"]:
        ocorr_a.append(f"{n['ogol, 00:00']} jogos com a hora do ogol à meia-noite de Paris ou depois, ou às 23:00 na "
                       "noite em que acaba o horário de verão (é o 00:00 do ogol, hora desconhecida, convertido para o horário de "
                       "Brasília): ficam sem hora")
    if n["ogol, fora de Brasília"]:
        ocorr_a.append(f"{n['ogol, fora de Brasília']} jogos com hora só no ogol, fora das temporadas em que ela foi conferida "
                       "(1996/97 e de 2001/02 em diante; ver as regras): ficam sem hora")
    if n["ESPN, contra o football-data"]:
        ocorr_a.append(f"{n['ESPN, contra o football-data']} jogos com a hora do football-data diferente da ESPN e do ogol, que "
                       "concordam entre si: fica a da ESPN")
    if n["football-data, outro dia"]:
        ocorr_a.append(f"{n['football-data, outro dia']} jogos com a hora do football-data que passa da meia-noite em Paris: "
                       "a data fica a do jogo")


def minuto(s: str | None) -> tuple[int | None, int | None]:
    m = re.match(r"^(\d+)'?(?:\+(\d+)'?)?", s or "")
    return (int(m.group(1)), int(m.group(2)) if m.group(2) else None) if m else (None, None)


def faixa(anos) -> str:
    a = sorted(anos)
    return f"{a[0]}-{a[-1]}" if a[0] != a[-1] else f"{a[0]}"


def chave(nome: str, a: int, fonte: str) -> str:
    c = clubes.esd(nome, a)
    if c is None:
        raise SystemExit(f"{temporada(a)}: nome do {fonte} sem cadastro: {nome}")
    return c


# ------------------------------------------------------------------ fontes
def carregar_base() -> dict[int, list[dict]]:
    base = defaultdict(list)
    for x in ler_csv(DADOS / "engsoccerdata" / "france_tier1.csv"):
        a = int(x["Season"])
        base[a].append({"data": x["Date"], "m": chave(x["home"], a, "engsoccerdata"), "v": chave(x["visitor"], a, "engsoccerdata"),
                        "nm": x["home"], "gm": int(x["hgoal"]), "gv": int(x["vgoal"]), "fase": "Liga", "grupo": None,
                        "fonte": "engsoccerdata"})
    for (a, m, v), (d, gm, gv, venc, motivo) in ACRESCIMOS.items():
        base[a].append({"data": d, "m": m, "v": v, "nm": m, "gm": gm, "gv": gv, "fase": "Liga", "grupo": None,
                        "fonte": "football-data", "acrescimo": motivo, "vencedor": venc, "especial": "awd" if venc else None,
                        "campo": f"{gm}-{gv}" if venc else None})
    for (a, d, m, v), motivo in INVERTIDOS.items():
        j = next(j for j in base[a] if (j["data"], j["m"], j["v"]) == (d, m, v))
        j.update(m=v, v=m, gm=j["gv"], gv=j["gm"], invertido=motivo)
    return base


def carregar_fd() -> dict[int, dict]:
    res = {}
    for a in range(1993, 2026):
        cod = f"{str(a)[-2:]}{str(a + 1)[-2:]}"
        jogos = {}
        for x in ler_csv(DADOS / "football-data" / f"F1_{cod}.csv"):
            if not x.get("HomeTeam"):
                continue
            jogos[(chave(x["HomeTeam"], a, "football-data"), chave(x["AwayTeam"], a, "football-data"))] = x
        res[a] = jogos
    return res


class Mapa(dict):
    """Código do clube na outra fonte -> chave. `get(cod, ano)` usa o voto da temporada quando há."""
    def __init__(self, geral: dict, por_ano: dict):
        super().__init__(geral)
        self.por_ano = por_ano

    def get(self, cod, ano=None):
        return self.por_ano.get((cod, ano)) or super().get(cod)


def votar(base: dict[int, list[dict]], outra: dict[int, list[dict]], campo_m: str, campo_v: str) -> Mapa:
    """Código do clube na outra fonte -> chave, por votação: jogo de mesma data (±1 dia) e mesmo placar, quando só um
    jogo da base serve."""
    votos: dict[str, Counter] = defaultdict(Counter)
    votos_ano: dict[tuple, Counter] = defaultdict(Counter)
    for a, jogos in outra.items():
        por_dia = defaultdict(list)
        for b in base.get(a, []):
            por_dia[(b["data"], b["gm"], b["gv"])].append(b)
        for j in jogos:
            if j.get("gm") is None:
                continue
            d = date.fromisoformat(j["data"])
            cand = [b for k in (-1, 0, 1) for b in por_dia.get(((d + timedelta(days=k)).isoformat(), j["gm"], j["gv"]), [])]
            if len(cand) == 1:
                for campo, lado in ((campo_m, "m"), (campo_v, "v")):
                    votos[j[campo]][cand[0][lado]] += 1
                    votos_ano[(j[campo], a)][cand[0][lado]] += 1
    return Mapa({k: c.most_common(1)[0][0] for k, c in votos.items()},
                {k: c.most_common(1)[0][0] for k, c in votos_ano.items()})


def carregar_ogol() -> dict[int, list[dict]]:
    res = {}
    for a in TEMPORADAS:
        arq = DADOS / "ogol" / f"fra1_{a}.json"
        if arq.exists():
            res[a] = [dict(j, gm=j["gols_mandante"], gv=j["gols_visitante"]) for j in json.loads(arq.read_text(encoding="utf-8"))]
    return res


def carregar_espn() -> dict[int, list[dict]]:
    res = {}
    for a in range(2001, 2026):
        arq = DADOS / "espn" / f"fra1_{a}.json"
        if not arq.exists():
            continue
        jogos = []
        for j in json.loads(arq.read_text(encoding="utf-8")):
            if j["situacao"] not in ("STATUS_FULL_TIME", "STATUS_FINAL"):
                continue
            utc = datetime.fromisoformat(j["data_hora"].replace("Z", "+00:00"))
            jogos.append(dict(j, data=utc.astimezone(LOCAL).date().isoformat(), utc=utc, gm=int(j["gols_mandante"]),
                              gv=int(j["gols_visitante"])))
        res[a] = jogos
    return res


def carregar_wiki() -> dict[int, list[dict]]:
    res = {}
    for a in TEMPORADAS:
        arq = DADOS / "wikipedia" / f"{wiki_titulo(a)}.wiki"
        if not arq.exists():
            continue
        txt = arq.read_text(encoding="utf-8")
        modelo = arq.with_name(f"{wiki_titulo(a)} (tabela).wiki")   # tabela num modelo à parte (temporadas recentes)
        if modelo.exists():
            txt += "\n" + modelo.read_text(encoding="utf-8")
        tabs = wiki_tabelas(txt)
        if tabs:
            res[a] = tabs
    return res


def links(cel: str) -> list[str]:
    """Nomes dos links de uma célula ("[[Inter Milan|Ambrosiana]]" -> "Ambrosiana"), na ordem."""
    return [(y or x).strip() for x, y in re.findall(r"\[\[([^|\]]+)(?:\|([^\]]*))?\]\]", cel)]


def clube_link(cel: str, a: int) -> str | None:
    """Clube de uma célula da Wikipédia: pelos links ou, sem link, pelo texto ("Ambrosiana-Inter (3)")."""
    texto = re.sub(r"<sup>.*?</sup>|<ref.*?(?:/>|</ref>)|\{\{[^{}]*\}\}", "", cel)
    texto = re.sub(r"^\s*(?:bgcolor|style)=[^|]*\|", "", texto)
    for nome in links(cel) + [re.sub(r"\s*\(\d+\)\s*$", "", limpar(texto)).strip()]:
        c = clubes.esd(nome, a)
        if c:
            return c
    return None


def campeoes_wiki() -> dict[int, str | None]:
    """Campeão de cada temporada pela "List of French football champions" (linha: nº do título | temporada | campeão |
    vice | 3º)."""
    arq = DADOS / "wikipedia" / "List of French football champions.wiki"
    if not arq.exists() or not arq.stat().st_size:
        return {}
    res = {}
    for linha in arq.read_text(encoding="utf-8").split("\n|-"):
        cel = [c.strip() for c in re.findall(r"^\|(?!-)(.*)$", linha, re.M)]
        i = next((k for k, c in enumerate(cel) if re.search(r"\[\[(\d{4})[–-]\d{2,4} (?:French Division 1|Ligue 1)", c)), None)
        if i is None or i + 1 >= len(cel):
            continue
        a = int(re.search(r"\[\[(\d{4})", cel[i]).group(1))
        if re.search(r"stripped|No winner", cel[i + 1]):   # 1992/93: título tirado do Marseille, sem campeão
            res[a] = None
            continue
        c = clube_link(cel[i + 1], a)
        if c:
            res[a] = c
    return res


# ------------------------------------------------------------------ RSSSF: tabela final, quando legível
LINHA_A = re.compile(r"^\s*(\d+)\s*\.?\s*(\S.*?)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s*-\s*(\d+)\s+(-?\d+)\b(.*)$")   # J V E D GP-GC Pts
LINHA_B = re.compile(r"^\s*(\d+)\s*\.?\s*(\S.*?)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\b(.*)$")         # Pts J V E D GP GC


def tabela_rsssf(a: int, clubes_ano: set, pv: int) -> list[dict] | None:
    """Primeiro bloco de linhas de tabela cujos clubes são os da temporada, em um dos dois formatos comuns da RSSSF.
    A linha só vale se J = V + E + D."""
    arq = DADOS / "rsssf" / rsssf_url(a).rsplit("/", 1)[1]
    if not arq.exists():
        return None
    t = __import__("html").unescape(re.sub(r"<[^>]+>", "", arq.read_bytes().decode("latin-1"))).replace("\r", "")
    linhas = t.split("\n")
    for regex, ordem in ((LINHA_A, "jvedgp"), (LINHA_B, "pjvedgg")):
        bloco: list[dict] = []
        for l in linhas + [""]:
            m = regex.match(l)
            x = None
            if m:
                g = [int(v) for v in m.groups()[2:9]]
                if ordem == "jvedgp":
                    j, v, e, d, gp, gc, p = g
                else:
                    p, j, v, e, d, gp, gc = g
                if j == v + e + d and j > 0:
                    x = {"posicao": int(m.group(1)), "nome": re.sub(r"\s*\(\d\)\s*$", "", m.group(2)).strip(), "jogos": j,
                         "vitorias": v, "empates": e, "derrotas": d, "gols_pro": gp, "gols_contra": gc, "pontos": p}
            if x:
                bloco.append(x)
                continue
            if bloco and re.match(r"^\s*([-\s]{5,})?$", l) and len(bloco) < len(clubes_ano):
                continue   # linha de separação dentro da tabela ("-----" ou "- - - -")
            if bloco:
                for b in bloco:
                    b["clube"] = clubes.esd(b["nome"], a) or clubes.esd(re.sub(r"\s*\(.*?\)", "", b["nome"]), a)
                if len(bloco) == len(clubes_ano) and {b["clube"] for b in bloco} == clubes_ano:
                    return bloco
                bloco = []
    return None


def pontos_rsssf(a: int, clubes_ano: set) -> dict[str, int] | None:
    """Páginas antigas: sem tabela final, mas com a "Classifica" depois de cada rodada ("Juventus 54; Fiorentina 45;
    Bologna e Padova 35; ..."). Devolve os pontos da última, se ela tem todos os clubes da temporada."""
    arq = DADOS / "rsssf" / rsssf_url(a).rsplit("/", 1)[1]
    if not arq.exists():
        return None
    t = __import__("html").unescape(re.sub(r"<[^>]+>", "", arq.read_bytes().decode("latin-1"))).replace("\r", "")
    fim = t.find("CLASSIFICA MARCATORI")
    blocos = re.findall(r"Classifica\s*-\s*(.*?)(?:\n\s*\n|\n\S)", t[:fim if fim > 0 else len(t)], re.S)
    if not blocos:
        return None
    res = {}
    for parte in re.sub(r"\s+", " ", blocos[-1]).split(";"):
        m = re.match(r"^\s*(.*?)\s+(-?\d+)\s*\.?\s*$", parte)
        if not m:
            return None
        for nome in re.split(r",\s*|\s+(?:e|and)\s+", m.group(1)):
            c = clubes.esd(nome.strip(), a)
            if c is None:
                return None
            res[c] = int(m.group(2))
    return res if set(res) == clubes_ano else None


# ------------------------------------------------------------------ tabela
def calcular(jogos: list[dict], pv: int) -> dict[str, list[int]]:
    t = defaultdict(lambda: [0, 0, 0, 0, 0, 0, 0])   # J V E D GP GC Pts
    for j in jogos:
        for lado, c, gp, gc in (("m", j["m"], j["gm"], j["gv"]), ("v", j["v"], j["gv"], j["gm"])):
            x = t[c]
            x[0] += 1; x[4] += gp; x[5] += gc
            if j.get("vencedor"):   # vitória dada no tribunal, com o placar de campo mantido (2006/07)
                if j["vencedor"] == lado:
                    x[1] += 1; x[6] += pv
                else:
                    x[3] += 1
            elif gp > gc:
                x[1] += 1; x[6] += pv
            elif gp == gc:
                x[2] += 1; x[6] += 1
            else:
                x[3] += 1
            if j.get("bonus") == "gols" and gp >= 3:   # 1973/74: ponto extra por 3 gols ou mais
                x[6] += 1
            elif j.get("bonus") == "diferenca" and gp - gc >= 3:   # 1974/75 e 1975/76: vitória por 3 ou mais de diferença
                x[6] += 1
    return t


def ordenar(t: dict[str, list[int]], ajuste: dict[str, int], criterio: str, jogos: list[dict] | None = None, pv: int = 2) -> list[str]:
    """criterio: "media" (pontos, média de gols), "saldo" (pontos, saldo, gols pró) ou "confronto" (pontos; entre os
    empatados, pontos e saldo nos jogos entre eles; depois saldo e gols pró)."""
    def pts(c):
        return t[c][6] + ajuste.get(c, 0)

    def geral(c):
        j, v, e, d, gp, gc, p = t[c]
        if criterio == "media":
            return (-(gp / gc if gc else float("inf")), -gp)
        return (-(gp - gc), -gp)
    if criterio != "confronto":
        return sorted(t, key=lambda c: (-pts(c), *geral(c)))
    grupos = defaultdict(list)
    for c in t:
        grupos[pts(c)].append(c)
    res = []
    for p in sorted(grupos, reverse=True):
        g = grupos[p]
        if len(g) > 1 and jogos is not None:
            mini = calcular([j for j in jogos if j["m"] in g and j["v"] in g], pv)
            g.sort(key=lambda c: (-mini[c][6], -(mini[c][4] - mini[c][5]), *geral(c)))
        else:
            g.sort(key=geral)
        res += g
    return res


def clube_ogol(o: dict, lado: str, mapa_ogol: Mapa, a: int) -> str | None:
    """Clube do jogo do ogol: pelo voto da temporada (código do ogol); se não houve voto (temporada que a base traz
    errada), pelo nome do ogol."""
    por_voto = mapa_ogol.por_ano.get((o[f"{lado}_id"], a))
    return por_voto or clubes.esd(o[lado], a) or mapa_ogol.get(o[f"{lado}_id"], a)


def reparar(a: int, base: dict[int, list[dict]], ogol: list[dict], mapa_ogol: Mapa, ocorr, inicio_prox: str) -> list[dict]:
    """Temporada em que a base não fecha (pares repetidos ou faltando): o calendário do ogol diz quais jogos são da
    temporada. Para cada jogo do ogol, fica o jogo da base com o mesmo par e o mesmo placar: desta temporada ou, se a
    base o pôs na seguinte com data de antes do início dela (`inicio_prox`), da seguinte. Sem jogo na base, entra o do
    ogol."""
    pool = base.get(a, []) + [j for j in base.get(a + 1, []) if j["data"] < inicio_prox]
    usados, res, do_ogol, data_trocada = set(), [], [], []
    for o in ogol:
        m, v = clube_ogol(o, "mandante", mapa_ogol, a), clube_ogol(o, "visitante", mapa_ogol, a)
        cand = [j for j in pool if id(j) not in usados and (j["m"], j["v"]) == (m, v)
                and (o["gm"] is None or (j["gm"], j["gv"]) == (o["gm"], o["gv"]))]   # "DA" no ogol: sem placar
        if not cand:   # o par está na base com outro placar: fica o placar da base (revisão FR-005), com a data do ogol
            cand = [j for j in base.get(a, []) if id(j) not in usados and (j["m"], j["v"]) == (m, v)]
            if cand:
                ocorr[a].append(f"placar diferente no ogol — {m} x {v} ({o['data']}): base {cand[0]['gm']}-{cand[0]['gv']}, "
                                f"ogol {o['gm']}-{o['gv']}; fica a base")
        if cand:
            j = min(cand, key=lambda j: abs((date.fromisoformat(j["data"]) - date.fromisoformat(o["data"])).days))
            usados.add(id(j))
            if abs((date.fromisoformat(j["data"]) - date.fromisoformat(o["data"])).days) > 20:
                data_trocada.append(f"{j['m']} x {j['v']} ({j['data']} -> {o['data']})")
                j = dict(j, data=o["data"])
            res.append(j)
        elif o["gm"] is None:
            ocorr[a].append(f"jogo do ogol sem placar (DA) e sem par na base: {o['mandante']} x {o['visitante']} ({o['data']})")
        else:
            res.append({"data": o["data"], "m": m, "v": v, "nm": o["mandante"], "gm": o["gm"], "gv": o["gv"], "fase": "Liga",
                        "grupo": None, "fonte": "ogol"})
            do_ogol.append(f"{m} {o['gm']}-{o['gv']} {v} ({o['data']})")
    sobra = [j for j in base.get(a, []) if id(j) not in usados]
    ocorr[a].append(f"a base não fecha nesta temporada ({len(base.get(a, []))} jogos): montada pelo calendário do ogol "
                    f"({len(ogol)} jogos), com {len(res) - len(do_ogol)} jogos da base")
    if do_ogol:
        ocorr[a].append(f"{len(do_ogol)} jogos só no ogol, que entram com o placar do ogol: {'; '.join(do_ogol[:6])}"
                        + (" ..." if len(do_ogol) > 6 else ""))
    if data_trocada:
        ocorr[a].append(f"{len(data_trocada)} jogos com data errada na base, trocada pela do ogol: {'; '.join(data_trocada[:4])}"
                        + (" ..." if len(data_trocada) > 4 else ""))
    if sobra:
        ocorr[a].append(f"{len(sobra)} jogos da base fora do calendário do ogol, descartados: "
                        f"{'; '.join(f'{j['m']} {j['gm']}-{j['gv']} {j['v']} ({j['data']})' for j in sobra[:6])}")
    # o que foi usado da temporada seguinte sai de lá
    if a + 1 in base:
        base[a + 1] = [j for j in base[a + 1] if id(j) not in usados]
    return res


def conferir_grupos_1932(jogos: list[dict], rs: dict, pv: int, T: str, tab, ocorr) -> tuple[int, int]:
    """1932/33: cada tabela de grupo da RSSSF contra os jogos do grupo. Devolve (tabelas que fecham, que não fecham)."""
    ok = div = 0
    for g, tb in zip("AB", rs["tabelas"][:2]):
        erro = False
        calc = calcular([j for j in jogos if j["grupo"] == f"Grupo {g}"], pv)
        for x in tb:
            c = clubes.esd(x["nome"], GRUPOS_1932)
            meu = calc.get(c)
            pub = [x["jogos"], x["vitorias"], x["empates"], x["derrotas"], x["gols_pro"], x["gols_contra"], x["pontos"]]
            if meu is None or pub != meu:
                erro = True
                ocorr[GRUPOS_1932].append(f"tabela do grupo {g} da RSSSF x jogos — {c} tabela {pub} jogos {meu}")
            tab["tabelas_publicadas"].append({
                "temporada": T, "fase": "Grupos", "grupo": f"Grupo {g}", "posicao": x["posicao"], "nome_fonte": x["nome"],
                "clube": clubes.exibicao(c), "jogos": x["jogos"], "vitorias": x["vitorias"], "empates": x["empates"],
                "derrotas": x["derrotas"], "gols_pro": x["gols_pro"], "gols_contra": x["gols_contra"], "pontos": x["pontos"],
                "fonte": "https://www.rsssf.org/tablesf/franfullhist.html"})
        div += erro
        ok += not erro
    return ok, div


def grupos_1932(jogos: list[dict], rs: dict, ocorr) -> None:
    """1932/33: marca o grupo (A ou B, pelas duas tabelas da RSSSF) de cada jogo; o jogo entre clubes de grupos diferentes é
    a final (Olympique Lillois x Cannes; o Antibes, 1º do grupo B, foi excluído por suborno)."""
    grupo = {}
    for g, tb in zip("AB", rs["tabelas"][:2]):
        for x in tb:
            grupo[clubes.esd(x["nome"], GRUPOS_1932)] = g
    for j in jogos:
        if grupo.get(j["m"]) == grupo.get(j["v"]):
            j["fase"], j["grupo"] = "Grupos", f"Grupo {grupo[j['m']]}"
        else:
            j["fase"], j["grupo"] = "Final", None
    if not any(j["fase"] == "Final" for j in jogos):   # o ogol não traz a final: entra pela Wikipédia
        jogos.append({"data": "1933-05-14", "m": "Olympique Lillois Lille", "v": "AS Cannes", "nm": "Olympique Lillois",
                      "gm": 4, "gv": 3, "fase": "Final", "grupo": None, "fonte": "Wikipédia"})
        ocorr[GRUPOS_1932].append("a final (Olympique Lillois 4-3 Cannes, 14/05/1933, em Colombes) entra pela Wikipédia")


def main() -> None:
    sys.stdout.reconfigure(encoding="utf-8")
    base = carregar_base()
    fd = carregar_fd()
    ogol = carregar_ogol()
    espn = carregar_espn()
    wiki = carregar_wiki()
    camp_wiki = campeoes_wiki()
    for x in ler_csv(CORRECOES_DIR / "datas.csv"):
        DATAS.setdefault(x["temporada"], []).append(x)
    for x in ler_csv(CORRECOES_DIR / "datas_1_2_dias.csv"):
        DATAS_1_2.setdefault(x["temporada"], []).append(x)
    mapa_ogol = votar(base, ogol, "mandante_id", "visitante_id")
    mapa_espn = votar(base, espn, "mandante_id", "visitante_id")
    rs_hist = ler_hist(DADOS / "rsssf" / "franfullhist.html")

    nomes = defaultdict(lambda: defaultdict(set))   # chave -> "fonte:nome" -> anos
    ocorr = defaultdict(list)
    tab = defaultdict(list)
    linhas_rel = []
    criterios = {}

    for a in TEMPORADAS:
        T = temporada(a)
        ocorr[a].extend(EXPLICACOES.get(a, []))
        jogos = base[a]
        pares = Counter((j["fase"], j["m"], j["v"]) for j in jogos)
        clubes_ano = sorted({j["m"] for j in jogos} | {j["v"] for j in jogos})
        n = len(clubes_ano)
        if a in FORCAR_OGOL:
            ocorr[a].append(FORCAR_OGOL[a])
        if not jogos:
            ocorr[a].append("o engsoccerdata não traz esta temporada")
        if a in FORCAR_OGOL or not jogos or                 (a not in INTERROMPIDAS and (any(k > 1 for k in pares.values()) or len(jogos) != n * (n - 1))):
            inicio_prox = min((o["data"] for o in ogol.get(a + 1, [])), default="9999")
            jogos = base[a] = reparar(a, base if a not in FORCAR_OGOL else {}, ogol.get(a, []), mapa_ogol, ocorr, inicio_prox)
            sem_nome = {o[lado] for o in ogol.get(a, []) for lado in ("mandante", "visitante")
                        if clube_ogol(o, lado, mapa_ogol, a) is None}
            if sem_nome:
                raise SystemExit(f"{T}: clubes do ogol sem cadastro: {sorted(sem_nome)}")
            clubes_ano = sorted({j["m"] for j in jogos} | {j["v"] for j in jogos})
            n = len(clubes_ano)
        if a == GRUPOS_1932:
            grupos_1932(jogos, rs_hist[a], ocorr)
        if a in BONUS:
            for j in jogos:
                j["bonus"] = BONUS[a]
        pares = Counter((j["fase"], j["m"], j["v"]) for j in jogos)
        assert all(k == 1 for k in pares.values()), (a, [p for p, k in pares.items() if k > 1])
        if a not in INTERROMPIDAS and a != GRUPOS_1932:
            assert len(jogos) == n * (n - 1), (a, len(jogos), n)
        if a in INTERROMPIDAS:
            ocorr[a].append(f"temporada {INTERROMPIDAS[a]}")
        por_par = {(j["fase"], j["m"], j["v"]): j for j in jogos}
        for j in jogos:
            nomes[j["m"] if not j.get("invertido") else j["v"]][f"{j['fonte']}:{j['nm']}"].add(a)
            if j.get("acrescimo"):
                ocorr[a].append(f"jogo acrescentado: {j['m']} {j['gm']}-{j['gv']} {j['v']} ({j['data']}) — {j['acrescimo']}")
            if j.get("invertido"):
                ocorr[a].append(f"mando corrigido: {j['m']} {j['gm']}-{j['gv']} {j['v']} ({j['data']}); a base e o ogol trazem o "
                                f"mando trocado — {j['invertido']}")
            if (a, j["m"], j["v"]) in CORRECOES:
                gm, gv, motivo = CORRECOES[(a, j["m"], j["v"])]
                ocorr[a].append(f"placar corrigido: {j['m']} x {j['v']} de {j['gm']}-{j['gv']} para {gm}-{gv} — {motivo}")
                j["gm"], j["gv"] = gm, gv
            if (a, j["m"], j["v"]) in TRIBUNAL:
                gm, gv, venc, campo, motivo = TRIBUNAL[(a, j["m"], j["v"])]
                gm, gv = (j["gm"], j["gv"]) if gm is None else (gm, gv)
                ocorr[a].append(f"resultado do tribunal: {j['m']} x {j['v']} fica {gm}-{gv}"
                                f"{' com derrota para os dois' if venc == 'nenhum' else ' com vitória do ' + clubes.exibicao(j[venc]) if venc else ''} (base {j['gm']}-{j['gv']}) — {motivo}")
                j.update(gm=gm, gv=gv, especial="awd", campo=campo or f"{j['gm']}-{j['gv']}", vencedor=venc,
                         campo_mudou=bool(campo) and campo.split(" ")[0] != f"{gm}-{gv}")
        n_datas = 0
        for x in DATAS.get(T, []):
            m_, v_ = clubes.esd(x["mandante"], a), clubes.esd(x["visitante"], a)
            j = next((j for j in jogos if (j["m"], j["v"], j["data"]) == (m_, v_, x["data_errada"])), None)
            if j is None:
                raise SystemExit(f"{T}: jogo da correção de data não encontrado: {x}")
            j["data"], j["data_errada"] = x["data_certa"], x["data_errada"]
            n_datas += 1
        if n_datas:
            fontes_d = {x["fonte"].split(" (")[0] for x in DATAS.get(T, [])}
            ocorr[a].append(f"{n_datas} datas corrigidas: " + ("o transfermarkt e o ogol concordam contra a base"
                            if fontes_d == {"transfermarkt e ogol"} else "a fonte de cada uma está na lista")
                            + " (lista em data/coleta/fra-1/correcoes/datas.csv)")
        pv = 3 if a == 1988 or a >= 1994 else 2   # 1988/89: experiência de 3 pontos por vitória

        # ---- ogol: rodada e conferência
        og_ok = 0
        for o in ogol.get(a, []):
            m, v = clube_ogol(o, "mandante", mapa_ogol, a), clube_ogol(o, "visitante", mapa_ogol, a)
            if m and v:
                nomes[m][f"ogol:{o['mandante']}"].add(a)
                nomes[v][f"ogol:{o['visitante']}"].add(a)
            # o mesmo par pode ter mais de um candidato (1945/46: grupo e fase final; mando corrigido em INVERTIDOS, em
            # que o ogol traz o par trocado): fica o de data mais próxima
            cands = [j for (f, jm, jv), j in por_par.items() if "ogol" not in j and
                     ((jm, jv) == (m, v) or ((jm, jv) == (v, m) and j.get("invertido")))]
            cands.sort(key=lambda j: abs((date.fromisoformat(j["data"]) - date.fromisoformat(o["data"])).days))
            b = cands[0] if cands else None
            if b is None:
                ocorr[a].append(f"jogo do ogol sem par na base: {o['mandante']} {o['resultado']} {o['visitante']} ({o['data']}, "
                                f"{o['fase']})")
                continue
            b["ogol"] = o
            og_ok += 1
            placar_o = (o["gm"], o["gv"]) if (b["m"], b["v"]) == (m, v) else (o["gv"], o["gm"])   # mando trocado (INVERTIDOS)
            if o["gm"] is not None and placar_o != (b["gm"], b["gv"]):
                ocorr[a].append(f"placar diferente no ogol — {b['m']} x {b['v']} ({b['data']}): base {b['gm']}-{b['gv']}, "
                                f"ogol {o['gm']}-{o['gv']}")
        for j in jogos:
            j["rodada"] = (j.get("ogol") or {}).get("rodada")
        # jogo sem rodada no ogol (1966/67: os do Meidericher SV no 1º turno vêm marcados "C"): fica a rodada dos outros
        # jogos do mesmo dia, se é uma só e os dois clubes ainda não jogaram nela
        por_dia = defaultdict(Counter)
        ocupados = defaultdict(set)
        for j in jogos:
            if j["rodada"]:
                por_dia[j["data"]][j["rodada"]] += 1
                ocupados[j["rodada"]] |= {j["m"], j["v"]}
        inferidas = 0
        for j in jogos:
            if not j["rodada"] and len(por_dia[j["data"]]) == 1:
                r = next(iter(por_dia[j["data"]]))
                if not {j["m"], j["v"]} & ocupados[r]:
                    j["rodada"] = r
                    ocupados[r] |= {j["m"], j["v"]}
                    inferidas += 1
        if inferidas:
            ocorr[a].append(f"{inferidas} jogos sem rodada no ogol ficam com a rodada dos outros jogos do mesmo dia")
        sem_rodada = [j for j in jogos if not j["rodada"]]
        if sem_rodada:
            ocorr[a].append(f"{len(sem_rodada)} jogos sem rodada do ogol (ex.: {sem_rodada[0]['m']} x {sem_rodada[0]['v']})")
        datas_dif = [j for j in jogos if j.get("ogol") and j["ogol"]["data"] != j["data"]]
        if datas_dif:
            x = datas_dif[0]
            ocorr[a].append(f"data diferente no ogol em {len(datas_dif)} jogos (ex.: {x['m']} x {x['v']}: base {x['data']}, "
                            f"ogol {x['ogol']['data']}); fica a da base")

        # ---- football-data
        if a in fd:
            for (m, v), x in fd[a].items():
                nomes[m][f"football-data:{x['HomeTeam']}"].add(a)
                b = por_par.get(("Liga", m, v))
                if b is None:
                    ocorr[a].append(f"jogo do football-data sem par na base: {m} x {v}")
                    continue
                b["fd"] = x
                if (int(x["FTHG"]), int(x["FTAG"])) != (b["gm"], b["gv"]):
                    ocorr[a].append(f"placar diferente no football-data — {m} x {v}: base {b['gm']}-{b['gv']}, "
                                    f"football-data {x['FTHG']}-{x['FTAG']}")
            if len(fd[a]) != len(jogos):
                ocorr[a].append(f"football-data com {len(fd[a])} jogos (base {len(jogos)})")

        # ---- ESPN (entre eventos do mesmo par fica o de placar igual ao da base e com os gols fechando)
        es_ok = 0
        cand = defaultdict(list)
        for e in espn.get(a, []):
            # clube sem voto (temporada montada pelo ogol, como o Paris FC em 2025/26): pelo nome da ESPN
            m = mapa_espn.get(e["mandante_id"], a) or clubes.esd(e["mandante"], a)
            v = mapa_espn.get(e["visitante_id"], a) or clubes.esd(e["visitante"], a)
            if ("Liga", m, v) not in por_par:
                ocorr[a].append(f"jogo da ESPN sem par na base: {e['mandante']} {e['gm']}-{e['gv']} {e['visitante']} ({e['data']})")
                continue
            cand[(m, v)].append(e)
        descartados = 0
        for (m, v), es in cand.items():
            b = por_par[("Liga", m, v)]
            iguais = [e for e in es if (e["gm"], e["gv"]) == (b["gm"], b["gv"])]

            def fecha(e):
                g = [l for l in e["lances"] if l["gol"]]
                return all(l["lado"] in ("home", "away") for l in g) and \
                    (sum(l["lado"] == "home" for l in g), sum(l["lado"] == "away" for l in g)) == (b["gm"], b["gv"])
            e = sorted(iguais or es, key=lambda e: (not fecha(e), int(e["id"])))[0]
            descartados += len(es) - 1
            nomes[m][f"espn:{e['mandante']}"].add(a)
            b["espn"] = e
            es_ok += 1
            if not iguais:
                ocorr[a].append(f"placar diferente na ESPN — {m} x {v} ({b['data']}): base {b['gm']}-{b['gv']}, ESPN {e['gm']}-{e['gv']}")
        if descartados:
            ocorr[a].append(f"{descartados} eventos repetidos da ESPN descartados (fica o evento com o placar da base)")
        if a in espn and es_ok != len(jogos):
            falta = [j for j in jogos if "espn" not in j]
            ocorr[a].append(f"ESPN com {es_ok} de {len(jogos)} jogos (ex. sem ESPN: {falta[0]['m']} x {falta[0]['v']}, {falta[0]['data']})")

        # ---- tabelas publicadas e conferência
        if a == DIVISIONE:
            ref = calcular([j for j in jogos if j["fase"] == "Fase final"], pv)
            tab_jogos = [j for j in jogos if j["fase"] == "Fase final"]
        else:
            ref = calcular(jogos, pv)
            tab_jogos = jogos
        clubes_tab = sorted(ref)
        ajuste: dict[str, int] = {}

        def sobrepoe(tb):
            return len({clubes.esd(x["nome"], a) for x in tb["times"]} & set(clubes_tab))
        w = max(wiki.get(a, []), key=lambda tb: (sobrepoe(tb) - abs(len(tb["times"]) - len(clubes_tab)),), default=None)
        if w and sobrepoe(w) < len(clubes_tab) // 2 or a == GRUPOS_1932:   # 1932/33: os grupos são conferidos à parte
            w = None
        if w:
            for x in w["times"]:
                c = clubes.esd(x["nome"], a)
                if c is None:
                    raise SystemExit(f"{T}: nome da Wikipédia sem cadastro: {x['nome']}")
                x["clube"] = c
                aj = x["ajuste"]
                if a in BONUS:   # 1973/74-1975/76: a Wikipédia põe o bônus no ajuste de pontos; punição é só o que sobra
                    aj -= sum(1 for j in tab_jogos for lado, gp, gc in (("m", j["gm"], j["gv"]), ("v", j["gv"], j["gm"]))
                              if j[lado] == c and (gp >= 3 if BONUS[a] == "gols" else gp - gc >= 3))
                if (a, c) in IGNORAR_AJUSTE:
                    ocorr[a].append(f"ajuste da Wikipédia ignorado em {clubes.exibicao(c)}: {IGNORAR_AJUSTE[(a, c)]}")
                    aj = 0
                if aj:
                    ajuste[c] = aj
            if w["pontos_vitoria"] != pv:
                ocorr[a].append(f"Wikipédia com {w['pontos_vitoria']} pontos por vitória (aqui {pv})")
        # RSSSF: até 1997/98 a página histórica (franfullhist), depois a página da temporada
        rs, url_rs = None, rsssf_url(a)
        if a in rs_hist and a != GRUPOS_1932:
            url_rs = "https://www.rsssf.org/tablesf/franfullhist.html"
            for tb in rs_hist[a]["tabelas"]:
                for x in tb:
                    x["clube"] = clubes.esd(x["nome"], a)
                if len(tb) == len(clubes_tab) and {x["clube"] for x in tb} == set(clubes_tab):
                    rs = tb
                    break
            for mz in rs_hist[a]["matrizes"]:   # conferência jogo a jogo pela matriz
                for (nm, nv), (g1, g2) in mz.items():
                    m, v = clubes.esd(nm, a), clubes.esd(nv, a)
                    b = por_par.get(("Liga", m, v))
                    if b is None:
                        ocorr[a].append(f"matriz da RSSSF com jogo sem par na base: {nm} x {nv}")
                    elif (g1, g2) != (b["gm"], b["gv"]):
                        ocorr[a].append(f"placar diferente na matriz da RSSSF — {m} x {v}: base {b['gm']}-{b['gv']}, "
                                        f"RSSSF {g1}-{g2}")
            for nota in rs_hist[a]["notas"]:
                ocorr[a].append(f"nota da RSSSF: {nota}")
        elif a > 1997:
            rs = tabela_rsssf(a, set(clubes_tab), pv)
        grupos_ok = conferir_grupos_1932(jogos, rs_hist[a], pv, T, tab, ocorr) if a == GRUPOS_1932 else None
        if rs:
            for x in rs:   # punição que só a RSSSF traz
                c = ref.get(x["clube"])
                if c and [x["jogos"], x["vitorias"], x["empates"], x["derrotas"], x["gols_pro"], x["gols_contra"]] == c[:6] \
                        and x["pontos"] != c[6] and x["clube"] not in ajuste and (a, x["clube"]) not in NAO_PUNIR:
                    ajuste[x["clube"]] = x["pontos"] - c[6]
                    ocorr[a].append(f"punição tirada da tabela da RSSSF: {clubes.exibicao(x['clube'])} {x['pontos'] - c[6]:+d} pontos")
        conferidas, divergentes, confere = 0, 0, {}
        if grupos_ok is not None:   # 1932/33: as duas tabelas de grupo da RSSSF
            conferidas, divergentes = grupos_ok
        publicadas = []
        if rs:
            publicadas.append(("RSSSF", url_rs, rs))
        if w:
            publicadas.append(("Wikipédia", f"https://en.wikipedia.org/wiki/{wiki_titulo(a).replace(' ', '_')}",
                               [dict(x, jogos=sum(x[k] or 0 for k in ("vitorias", "empates", "derrotas")),
                                     pontos=pv * (x["vitorias"] or 0) + (x["empates"] or 0) + x["ajuste"]) for x in w["times"]]))
        pts_rs = pontos_rsssf(a, set(clubes_tab)) if not rs and a != DIVISIONE else None
        if pts_rs:   # só os pontos (última "Classifica" da RSSSF)
            dif = [f"{c} RSSSF {p} jogos {ref[c][6] + ajuste.get(c, 0)}" for c, p in sorted(pts_rs.items())
                   if p != ref[c][6] + ajuste.get(c, 0)]
            if len(dif) > len(pts_rs) // 3:   # a última "Classifica" da página não é a da rodada final
                ocorr[a].append(f"a última classificação da página da RSSSF não é a final ({len(dif)} clubes com outros pontos): "
                                f"não serve para conferir")
                pts_rs, dif = None, []
        if pts_rs:
            confere["RSSSF (pontos)"] = not dif
            if dif:
                divergentes += 1
                ocorr[a].append(f"pontos da última classificação da RSSSF x jogos — {'; '.join(dif)}")
            else:
                conferidas += 1
        if not publicadas and not pts_rs:
            ocorr[a].append("sem tabela publicada legível (RSSSF e Wikipédia)")
        for fonte, url, linhas in publicadas:
            erro = []
            if sorted(x["clube"] for x in linhas) != clubes_tab:
                erro.append(f"clubes diferentes: {sorted(set(x['clube'] for x in linhas) ^ set(clubes_tab))}")
            for x in linhas:
                c = ref.get(x["clube"])
                if c is None:
                    continue
                pub = [x["jogos"], x["vitorias"], x["empates"], x["derrotas"], x["gols_pro"], x["gols_contra"], x["pontos"]]
                meu = c[:6] + [c[6] + ajuste.get(x["clube"], 0)]
                if pub != meu:
                    erro.append(f"{x['clube']} tabela {pub} jogos {meu}")
                tab["tabelas_publicadas"].append({
                    "temporada": T, "fase": "Fase final" if a == DIVISIONE else "Liga", "grupo": None, "posicao": x["posicao"],
                    "nome_fonte": x["nome"], "clube": clubes.exibicao(x["clube"]), "jogos": x["jogos"], "vitorias": x["vitorias"],
                    "empates": x["empates"], "derrotas": x["derrotas"], "gols_pro": x["gols_pro"], "gols_contra": x["gols_contra"],
                    "pontos": x["pontos"], "fonte": url})
            confere[fonte] = not erro
            if erro:
                divergentes += 1
                for e in erro:
                    ocorr[a].append(f"tabela publicada x jogos ({fonte}) — {e}")
            else:
                conferidas += 1

        # ordem oficial: Wikipédia; se ela não fecha e a RSSSF fecha, a da RSSSF; sem nenhuma, calculada
        if w and (confere.get("Wikipédia") or not confere.get("RSSSF")):
            ordem = [x["clube"] for x in w["times"]]
            fonte_ordem = "Wikipédia (ordem oficial)"
        elif rs:
            ordem = [x["clube"] for x in rs]
            fonte_ordem = "RSSSF (ordem oficial)"
            if w:
                ocorr[a].append("a tabela da Wikipédia não fecha com os jogos e a da RSSSF fecha: fica a ordem da RSSSF")
        else:
            ordem = ordenar(ref, ajuste, "saldo", tab_jogos, pv)
            fonte_ordem = "calculada"
        if rs and w and fonte_ordem.startswith("Wikipédia") and [x["clube"] for x in rs] != ordem:
            dif = [(r["clube"], c) for r, c in zip(rs, ordem) if r["clube"] != c]
            ocorr[a].append(f"ordem diferente entre RSSSF e Wikipédia em {len(dif)} posições (ex.: RSSSF {dif[0][0]}, Wikipédia "
                            f"{dif[0][1]}); fica a da Wikipédia")
        if a in ORDEM_PELO_CRITERIO:
            ordem = ordenar(ref, ajuste, "media", tab_jogos, pv)
            fonte_ordem = "calculada pela média de gols (regra da época)"
            ocorr[a].append(f"ordem pelo critério da época: {ORDEM_PELO_CRITERIO[a]}")
        # até 1961/62 a média de gols; depois, saldo e, por fim, o confronto direto (revisão FR-018)
        tentativas = {cr: ordenar(ref, ajuste, cr, tab_jogos, pv) for cr in
                      (("media",) if a <= ULTIMO_MEDIA else ("saldo", "confronto"))}
        ok = [cr for cr, o in tentativas.items() if o == ordem]
        criterio = ok[0] if ok else min(tentativas, key=lambda cr: sum(x != y for x, y in zip(tentativas[cr], ordem)))
        if not ok:
            dif = [c for c, d in zip(ordem, tentativas[criterio]) if c != d]
            ocorr[a].append(f"nenhum critério calculado reproduz a ordem oficial; o mais próximo ({criterio}) difere em "
                            f"{len(dif)} posições (ex.: {dif[:2]})")
        criterios[a] = (criterio, bool(ok))
        if a == GRUPOS_1932:   # campeão e vice pela final; os outros pela posição no grupo
            final = next(j for j in jogos if j["fase"] == "Final")
            venc, perd = (final["m"], final["v"]) if final["gm"] > final["gv"] else (final["v"], final["m"])
            pos_g = {clubes.esd(x["nome"], a): (x["posicao"], g) for g, tb in zip("AB", rs_hist[a]["tabelas"][:2]) for x in tb}
            ordem = [venc, perd] + sorted((c for c in clubes_tab if c not in (venc, perd)), key=lambda c: pos_g[c])
            fonte_ordem = "final e posição nos grupos (RSSSF)"

        # 1945/46: a classificação final é a do grupo final; os outros clubes seguem pela campanha nos grupos
        if a == DIVISIONE:
            grupos_calc = calcular([j for j in jogos if j["fase"] == "Grupos"], pv)
            resto = ordenar({c: grupos_calc[c] for c in grupos_calc if c not in ordem}, {}, "saldo")
            ordem_final = ordem + resto
            calc_final = calcular(jogos, pv)
        else:
            ordem_final, calc_final = ordem, ref

        # rebaixados: quem não está na 1ª divisão no ano seguinte (última temporada: marca da Wikipédia)
        prox = next((b for b in TEMPORADAS if b > a), None)
        if prox is not None:
            prox_clubes = {j["m"] for j in base[prox]} | {j["v"] for j in base[prox]}
            if not base[prox] or prox in FORCAR_OGOL:   # a base não traz a temporada seguinte: clubes pelo ogol
                prox_clubes = {clube_ogol(o, k, mapa_ogol, prox) for o in ogol.get(prox, []) for k in ("mandante", "visitante")}
            rebaixados = {c for c in clubes_ano if c not in prox_clubes and (a, c) not in FUSOES
                          and (a, c) not in NAO_REBAIXADOS}
            for (ano, c), motivo in {**FUSOES, **NAO_REBAIXADOS}.items():
                if ano == a:
                    ocorr[a].append(f"{clubes.exibicao(c)} não está na temporada seguinte, mas não caiu: {motivo}")
        else:
            textos = {k[5:]: limpar(v) for k, v in w["params"].items() if k.startswith("text_")}
            # a marca do play-off ("Qualification for the relegation play-offs") não é rebaixamento: em 2025/26 o Nice, 16º,
            # venceu o Saint-Étienne (0-0 e 4-1) e ficou
            rebaixados = {x["clube"] for x in w["times"] if "relegat" in textos.get(x["resultado"], "").lower()
                          and "play-off" not in textos.get(x["resultado"], "").lower()}
        campeao, vice = ordem_final[0], ordem_final[1]
        sem_titulo = a in camp_wiki and camp_wiki[a] is None
        if sem_titulo:
            ocorr[a].append(f"título não atribuído (lista de campeões da Wikipédia); {clubes.exibicao(campeao)} terminou em 1º")
        elif camp_wiki.get(a) and camp_wiki[a] != campeao:
            ocorr[a].append(f"campeão diferente na lista de campeões da Wikipédia: {camp_wiki[a]} (tabela: {campeao})")
        for pos, c in enumerate(ordem_final, 1):
            j_, v_, e_, d_, gp, gc, p = calc_final[c]
            tab["classificacao_final"].append({
                "temporada": T, "posicao": pos, "clube": clubes.exibicao(c), "jogos": j_, "vitorias": v_, "empates": e_,
                "derrotas": d_, "gols_pro": gp, "gols_contra": gc, "pontos": p + ajuste.get(c, 0), "ajuste_pontos": ajuste.get(c, 0),
                "situacao": "campeao" if pos == 1 and not sem_titulo else "rebaixado" if c in rebaixados else None,
                "fonte": fonte_ordem if c in ordem else "calculada (campanha nos grupos)",
                "observacao": FUSOES.get((a, c)) or ADMINISTRATIVOS.get((a, c)) or OBS_CLASSIF.get((a, c)) or
                (f"não caiu: {NAO_REBAIXADOS[(a, c)]}" if (a, c) in NAO_REBAIXADOS else None) or
                ((w and next((notas_wiki.traduzir(x["nota"] or x["hth"]) for x in w["times"] if x["clube"] == c), None)) or None)
                if c in ordem else "não foi ao grupo final"})

        # ---- partidas, gols, cartões, estatísticas
        # datas provisórias do ogol nos anos 1930 (dia 1º de julho ou agosto, com dezenas de jogos): data desconhecida
        por_data = Counter(j["data"] for j in jogos)
        provisorias = [j for j in jogos if a <= 1938 and j["data"] and j["data"][5:] in ("07-01", "08-01")
                       and por_data[j["data"]] > 9]
        for j in provisorias:
            j["data"] = None
        if provisorias:
            ocorr[a].append(f"{len(provisorias)} jogos sem data conhecida (o ogol traz 01/07 ou 01/08, data provisória): data vazia")
        jogos.sort(key=lambda j: (j["data"] or "9999", j["rodada"] or 0, j["m"]))
        gols_ano = autor_ano = 0
        n_hora = Counter()
        for i, j in enumerate(jogos, 1):
            pid = f"{a}-{i:04d}"
            o, e, x = j.get("ogol"), j.get("espn"), j.get("fd")
            hora, fonte_hora = hora_jogo(a, j, o, e, x)
            n_hora[fonte_hora] += 1
            ids = [f"ogol:{o['id']}"] if o else []
            if e:
                ids.append(f"espn:{e['id']}")
            fontes = [j["fonte"]] + (["ogol"] if o and j["fonte"] != "ogol" else []) + (["football-data"] if x else []) \
                + (["ESPN"] if e else [])
            tab["partidas"].append({
                "id": pid, "temporada": T, "fase": j["fase"], "grupo": j["grupo"], "rodada": j["rodada"], "data": j["data"],
                "hora": hora, "mandante": clubes.exibicao(j["m"]), "visitante": clubes.exibicao(j["v"]),
                "gols_mandante": j["gm"], "gols_visitante": j["gv"], "penaltis_mandante": None, "penaltis_visitante": None,
                "resultado_especial": "awd" if j.get("especial") or (o and o["resultado"] == "DA") else None,
                "estadio": (e or {}).get("estadio"), "cidade": (e or {}).get("cidade"),
                "publico": (e or {}).get("publico") or None, "fonte": " + ".join(fontes), "fonte_id": "|".join(ids),
                "gols_texto": None,
                "observacao": ("derrota para os dois clubes dada no tribunal; em campo, " + j["campo"]
                               if j.get("vencedor") == "nenhum" else
                               f"vitória do {clubes.exibicao(j[j['vencedor']])} dada no tribunal com {j['gm']}-{j['gv']}; em campo, "
                               f"{j['campo']}" if j.get("vencedor") and j.get("campo_mudou") else
                               f"vitória do {clubes.exibicao(j[j['vencedor']])} dada no tribunal; o placar de campo ({j['campo']}) "
                               "fica" if j.get("vencedor") else f"resultado dado no tribunal; em campo, {j['campo']}") if j.get("campo") else
                "resultado decidido pela federação (no ogol: \"DA\", decisão administrativa)"
                if o and o["resultado"] == "DA" else
                "mando corrigido (a base e o ogol trazem o mando trocado)" if j.get("invertido") else None,
                "arbitro": (x or {}).get("Referee") or None, "_derrota_dois": j.get("vencedor") == "nenhum"})
            gols_ano += j["gm"] + j["gv"]
            if e and e["lances"]:
                gl = [l for l in e["lances"] if l["gol"]]
                lado = {"home": j["m"], "away": j["v"]}
                if all(l["lado"] in lado for l in gl) and \
                        (sum(l["lado"] == "home" for l in gl), sum(l["lado"] == "away" for l in gl)) == (j["gm"], j["gv"]):
                    for l in gl:
                        mi, ac = minuto(l["minuto"])
                        tab["gols"].append({"partida_id": pid, "clube": clubes.exibicao(lado[l["lado"]]),
                                            "jogador": (l["jogadores"] or [None])[0], "minuto": mi, "acrescimo": ac,
                                            "tipo": "contra" if l["contra"] else "penalti" if l["penalti"] else
                                            "falta" if "free-kick" in (l["tipo"] or "").lower() else "normal", "fonte": "ESPN"})
                    autor_ano += len(gl)
                elif gl:
                    ocorr[a].append(f"gols da ESPN não batem com o placar — {j['m']} {j['gm']}-{j['gv']} {j['v']}: "
                                    f"ESPN {sum(l['lado'] == 'home' for l in gl)}-{sum(l['lado'] == 'away' for l in gl)}"
                                    f"{' e gol sem clube' if not all(l['lado'] in lado for l in gl) else ''} (descartados)")
                for l in e["lances"]:
                    if (l["amarelo"] or l["vermelho"]) and l["lado"] in lado:
                        mi, ac = minuto(l["minuto"])
                        tab["cartoes"].append({"partida_id": pid, "clube": clubes.exibicao(lado[l["lado"]]),
                                               "jogador": (l["jogadores"] or [None])[0], "minuto": mi, "acrescimo": ac,
                                               "cor": "vermelho" if l["vermelho"] else "amarelo", "fonte": "ESPN"})
            if x and x.get("HS"):
                def num(k):
                    v_ = x.get(k)
                    return int(float(v_)) if v_ not in (None, "") else None
                for c, s in ((j["m"], "H"), (j["v"], "A")):
                    tab["estatisticas"].append({"partida_id": pid, "clube": clubes.exibicao(c), "chutes": num(f"{s}S"),
                                                "chutes_alvo": num(f"{s}ST"), "faltas": num(f"{s}F"), "escanteios": num(f"{s}C"),
                                                "amarelos": num(f"{s}Y"), "vermelhos": num(f"{s}R"), "fonte": "football-data.co.uk"})
        ocorr_hora(n_hora, ocorr[a])
        N_HORA.update(n_hora)
        # PE-53: as datas de 1-2 dias de diferença ficam com a base; a lista vai para o relatório
        if DATAS_1_2.get(T):
            da_temporada = {(p["mandante"], p["visitante"], p["data"]) for p in tab["partidas"] if p["temporada"] == T}
            for x_ in DATAS_1_2[T]:
                if (x_["mandante"], x_["visitante"], x_["data_base"]) not in da_temporada:
                    raise SystemExit(f"{T}: jogo da lista de datas de 1-2 dias (PE-53) não encontrado no pacote: {x_}")
            ocorr[a].append(f"{len(DATAS_1_2[T])} jogos com a data do transfermarkt e do ogol 1 ou 2 dias diferente da base: "
                            "fica a base (decisão PE-53; lista na seção \"Datas com 1 ou 2 dias de diferença\")")

        # ---- classificação rodada a rodada (não em 1932/33, que teve grupos)
        if not sem_rodada and a != GRUPOS_1932:
            pos_reb = {p for p, c in enumerate(ordem_final, 1) if c in rebaixados}   # faixa: as posições finais de quem caiu
            for r in sorted({j["rodada"] for j in jogos}):
                ate = [j for j in jogos if j["rodada"] <= r]
                parcial = calcular(ate, pv)
                for pos, c in enumerate(ordenar(parcial, ajuste, criterio, ate, pv), 1):
                    jj, v_, e_, d_, gp, gc, p = parcial[c]
                    tab["classificacao_rodada"].append({
                        "temporada": T, "rodada": r, "clube": clubes.exibicao(c), "posicao": pos, "pontos": p + ajuste.get(c, 0),
                        "jogos": jj, "vitorias": v_, "empates": e_, "derrotas": d_, "gols_pro": gp, "gols_contra": gc,
                        "zona": "titulo" if pos == 1 else "rebaixamento" if pos in pos_reb else "meio"})

        fontes_ed = ["engsoccerdata", "ogol"] + (["football-data"] if a in fd else []) + (["ESPN"] if a in espn else []) \
            + (["RSSSF"] if rs else []) + (["Wikipédia"] if w else [])
        pun = "; ".join(f"{clubes.exibicao(c)} {v:+d} pontos" for c, v in ajuste.items())
        tab["edicoes"].append({"temporada": T, "ano_inicio": a, "ano_fim": a + 1, "nome_oficial": nome_oficial(a), "num_clubes": n,
                               "pontos_vitoria": pv,
                               "formato": "pontos corridos (turno e returno)" if a != GRUPOS_1932 else
                               "dois grupos de 10 clubes em turno e returno; final em jogo único entre os primeiros",
                               "campeao": None if sem_titulo else clubes.exibicao(campeao),
                               "vice": None if sem_titulo else clubes.exibicao(vice),   # sem campeão, sem vice (D-31, RC5-042)
                               "fontes": " + ".join(fontes_ed),
                               "observacao": "; ".join(x for x in (
                                   f"punições: {pun}" if pun else "", "título não atribuído" if sem_titulo else "",
                                   f"temporada {INTERROMPIDAS[a]}" if a in INTERROMPIDAS else "",
                                   ("1 ponto a mais para quem marca 3 gols ou mais no jogo" if BONUS[a] == "gols" else
                                    "1 ponto a mais por vitória com 3 gols ou mais de diferença") if a in BONUS else "",
                                   "o Antibes, 1º do grupo B, foi excluído da final por suborno; o Cannes jogou no lugar"
                                   if a == GRUPOS_1932 else "") if x) or None})
        crit_txt = {"confronto": "pontos, confronto direto, saldo de gols, gols pró", "saldo": "pontos, saldo de gols, gols pró",
                    "media": "pontos, média de gols (goal average)"}[criterio]
        if a == GRUPOS_1932:
            tab["fases"].append({"temporada": T, "ordem": 1, "fase": "Grupos", "tipo": "grupos", "num_grupos": 2,
                                 "formato_serie": "pontos_corridos", "criterio": "pontos, média de gols"})
            tab["fases"].append({"temporada": T, "ordem": 2, "fase": "Final", "tipo": "mata_mata", "num_grupos": None,
                                 "formato_serie": "jogo_unico", "criterio": None})
        else:
            tab["fases"].append({"temporada": T, "ordem": 1, "fase": "Liga", "tipo": "liga", "num_grupos": None,
                                 "formato_serie": "pontos_corridos", "criterio": crit_txt})
        obs = [f"campeão {'não atribuído' if sem_titulo else clubes.exibicao(campeao)} (Wikipédia, lista de campeões: "
               f"{('não atribuído' if camp_wiki[a] is None else clubes.exibicao(camp_wiki[a])) if a in camp_wiki else '—'})"]
        if divergentes:
            obs.append("divergências explicadas no relatório")
        tab["conferencia"].append({"temporada": T, "jogos": len(jogos), "jogos_esperados": n * (n - 1) if a != GRUPOS_1932 else 181,
                                   "tabelas_conferidas": conferidas, "tabelas_divergentes": divergentes, "gols": gols_ano,
                                   "gols_com_autor": autor_ano, "observacao": "; ".join(obs)})
        linhas_rel.append((T, " + ".join(fontes_ed), n, len(jogos), og_ok, gols_ano, autor_ano, conferidas, divergentes,
                           "—" if sem_titulo else clubes.exibicao(campeao), pun))
        print(f"{T}: {len(jogos)} jogos, ogol {og_ok}, tabelas {conferidas} ok / {divergentes} div, gols {gols_ano} "
              f"({autor_ano} c/ autor), critério {criterio}{'' if criterios[a][1] else ' (aprox.)'}, campeão "
              f"{'—' if sem_titulo else clubes.exibicao(campeao)}", flush=True)

    # ---- clubes
    for c, (exib, cidade, pais) in sorted(clubes.CLUBES.items()):
        if c not in nomes:
            continue
        nf = "|".join(f"{k}:{faixa(v)}" for k, v in sorted(nomes[c].items()))
        tab["clubes"].append({"clube": exib, "regiao": None, "cidade": cidade, "pais": pais, "nomes_fonte": nf})
    tab["paises"] = [{"codigo": "MON", "nome": "Mônaco", "confederacao": "UEFA"}]
    tab["artilheiros"] = artilheiros(ocorr)
    gravar(PACOTE, COMPETICAO, tab)
    relatorio(linhas_rel, ocorr, tab, mapa_ogol, mapa_espn, criterios)


def artilheiros(ocorr) -> list[dict]:
    """Artilheiro(s) de cada temporada pela lista da RSSSF (tablesf/frantops.html: "1949 : F  Jean Baratte (Lille), 26 goals",
    pelo ano final; empate nas linhas seguintes, com os gols só na última)."""
    t = __import__("html").unescape(re.sub(r"<[^>]+>", "", (DADOS / "rsssf" / "frantops.html").read_bytes().decode("latin-1")))
    blocos: dict[int, list[str]] = defaultdict(list)
    ano = None
    for l in t.split("\n"):
        m = re.match(r"^(\d{4})\s*:", l)
        if m:
            ano = int(m.group(1)) - 1
        elif not l.startswith(" ") or not l.strip():
            ano = None if not l.strip() else ano
        if ano is not None and l.strip():
            blocos[ano].append(l)
    res = []
    for a in TEMPORADAS:
        linhas = blocos.get(a, [])
        gols = next((int(m.group(1)) for l in linhas for m in [re.search(r"(\d+)\s*goals", l)] if m), None)
        achados = [m for l in linhas for m in [re.search(r"([^\s:][^:]*?)\s*\(([^)]+)\)\s*(?:,|$)", re.sub(r"^\d{4}\s*:", "", l))] if m]
        if not achados or gols is None:
            ocorr[a].append("artilheiro: a lista da RSSSF não traz esta temporada")
            continue
        for m in achados:
            nome = re.sub(r"^[A-Z/]{1,7}\s{2,}", "", m.group(1).strip()).strip()   # nacionalidade ("F      ", "POL/F  ")
            nome = NOMES_ARTILHEIRO.get(nome, nome)
            clube_txt = m.group(2).strip()
            c = clubes.esd(clube_txt, a) or clubes.esd(re.sub(r"^(FC|AS|RC|OGC|SC)\s+", "", clube_txt), a)
            g_, fonte_a = gols, "RSSSF (tablesf/frantops.html)"
            if (a, nome) in GOLS_ARTILHEIRO:
                g_, motivo = GOLS_ARTILHEIRO[(a, nome)]
                fonte_a += f"; {motivo}"
            res.append({"temporada": temporada(a), "jogador": nome, "clube": clubes.exibicao(c) if c else None, "gols": g_,
                        "fonte": fonte_a})
            if c is None:
                ocorr[a].append(f"artilheiro com clube sem cadastro: {nome} ({clube_txt})")
    for (a, nome, c), g_ in ARTILHEIROS_EXTRA.items():
        res.append({"temporada": temporada(a), "jogador": nome, "clube": clubes.exibicao(c), "gols": g_,
                    "fonte": "Wikipédia fr (Meilleurs buteurs du championnat de France, que cita a LFP): empatado na artilharia; "
                             "a RSSSF não o lista (revisão FR-011)"})
    return res


def relatorio(linhas, ocorr, tab, mapa_ogol, mapa_espn, criterios) -> None:
    jogos = len(tab["partidas"])
    gols = sum(int(x["gols_mandante"]) + int(x["gols_visitante"]) for x in tab["partidas"])
    cr = Counter(c for c, _ in criterios.values())
    com_hora = sum(1 for x in tab["partidas"] if x["hora"])
    out = [
        "# Campeonato Francês (1ª divisão) — coleta de dados", "",
        "Gerado por `python coleta/fra-1/importar.py`. Pacote em `data/coleta/fra-1/pacote/`.", "",
        f"**Edições:** {len(linhas)}, de 1932/33 a 2025/26 (Division 1 até 2001/02, Ligue 1 depois). Sem 1939/40-1944/45 "
        "(campeonatos de guerra, não reconhecidos).", "",
        f"**Total:** {jogos} jogos, {gols} gols, {len(tab['gols'])} gols com autor (ESPN), {len(tab['cartoes'])} cartões, "
        f"{len(tab['clubes'])} clubes. {com_hora} jogos com hora local de Paris: {N_HORA['football-data']} pelo football-data, "
        f"{N_HORA['ESPN'] + N_HORA['ESPN, contra o football-data']} pela ESPN e {N_HORA['ogol']} pelo ogol.", "",
        "**Fontes:**",
        "- engsoccerdata (GitHub jalapic/engsoccerdata, licença GPL >= 2): base dos jogos, 1932/33-2024/25, menos 1937/38, 1994/95 e 2025/26 (que vêm do ogol) e 1932/33 (errada);",
        "- football-data.co.uk: de 1993/94 em diante confere o placar; hora (2019/20+, no horário do Reino Unido) e "
        "estatísticas por time (os arquivos da França não trazem árbitro);",
        "- ogol: rodada oficial de cada jogo e conferência de placar; hora (no horário de Brasília) dos jogos sem football-data "
        "e sem ESPN, em 1996/97 e de 2001/02 em diante; completa as temporadas em que a base falha; calendários "
        "guardados em `data/cache/ogol-fra-1/` para os escudos;",
        "- ESPN (liga `fra.1`, 2001/02+): hora (UTC), estádio, público, gols e cartões com minuto e jogador;",
        "- RSSSF: matriz de resultados e tabela final de 1932/33 a 1997/98 (conferência jogo a jogo), tabela final das temporadas "
        "seguintes e lista de artilheiros (com o clube);",
        "- Wikipédia (en): tabela final de cada temporada (ordem oficial e punições) e lista de campeões (com os gols do artilheiro).", "",
        "**Regras:** o placar é o da base; cada tabela publicada é comparada com a tabela calculada dos jogos (jogos, V, E, D, gols "
        "pró e contra, pontos com a punição). A ordem da classificação final é a oficial (Wikipédia). Gols da ESPN só entram quando "
        "a soma bate com o placar. Hora local de Paris (decisão PE-T1): a do football-data, que vem no horário do Reino Unido; "
        "senão a da ESPN, em UTC, quando cai no dia do jogo; senão a do ogol, que vem no horário de Brasília, quando o ogol dá o "
        "mesmo dia; todas convertidas por `coleta/comum-europa/fuso.py`. O 00:00 do ogol é hora desconhecida e fica sem hora "
        "(cru, ou já convertido para Brasília, quando passa da meia-noite em Paris). A hora do ogol só entra em 1996/97 e de "
        "2001/02 em diante, onde foi conferida (com o transfermarkt e com a ESPN); em 1997/98 e 1998/99 ela dá 1 hora a mais "
        "que o transfermarkt e que a Wikipédia fr, e antes de 1951 não está no horário de Brasília. Rebaixado = clube que"
        " não está na 1ª divisão na temporada seguinte. "
        "2 pontos por vitória até 1993/94 (menos 1988/89, que teve 3), 3 a partir de 1994/95 (de 1973/74 a 1975/76, 1 ponto a mais para quem marcava 3 gols ou mais no jogo). Placar diferente no ogol, no football-data ou na ESPN numa "
        "temporada em que as tabelas publicadas fecham com a base é erro da outra fonte e fica só anotado; quando a outra "
        "fonte e a tabela publicada concordam contra a base, o placar é corrigido (CORRECOES, TRIBUNAL e INVERTIDOS em "
        "`importar.py`, com o motivo).", "",
        f"**Desempate:** para cada temporada, o critério calculado que reproduz a ordem oficial (confronto direto em "
        f"{cr['confronto']}, saldo de gols em {cr['saldo']}, média de gols em {cr['media']}); é ele que ordena a classificação "
        "rodada a rodada.", "",
        "| Temporada | Fontes | Clubes | Jogos (ogol) | Gols | Gols c/ autor | Tabelas ok / div. | Campeão | Punições |",
        "|---|---|---|---|---|---|---|---|---|",
    ]
    for T, f, n, j, og, g, au, ok, dv, camp, pun in linhas:
        out.append(f"| {T} | {f} | {n} | {j} ({og}) | {g} | {au} | {ok} / {dv} | {camp} | {pun or '—'} |")
    out += ["", "## Conferência e ocorrências, temporada a temporada", ""]
    for T, *_ in linhas:
        a = int(T[:4])
        out.append(f"### {T}")
        out.append("")
        for o in ocorr.get(a, []) or ["sem ocorrências"]:
            out.append(f"- {o}")
        out.append("")
    out += [
        "## Datas com 1 ou 2 dias de diferença", "",
        f"Nos {sum(len(v) for v in DATAS_1_2.values())} jogos abaixo, de 1948/49 a 1998/99, o transfermarkt e o ogol concordam "
        "entre si numa data 1 ou 2 dias diferente da base (engsoccerdata). A data fica a da base (decisão PE-53 do Guilherme, "
        "24/12/2026; revisão FR-009): a 3ª fonte tentada, os artigos de temporada dos clubes na Wikipédia fr, casa só 6 jogos e "
        "fica com o transfermarkt e o ogol em 3, com a base em 2 e com nenhum dos dois em 1; o site oficial (ligue1.fr) não tem as "
        "fichas. Lista em `data/coleta/fra-1/correcoes/datas_1_2_dias.csv`.", "",
        "| Temporada | Jogo | Base | transfermarkt | ogol | 3ª fonte |",
        "|---|---|---|---|---|---|",
    ]
    for T_ in sorted(DATAS_1_2):
        for x_ in DATAS_1_2[T_]:
            out.append(f"| {T_} | {x_['mandante']} x {x_['visitante']} | {x_['data_base']} | {x_['data_transfermarkt']} | "
                       f"{x_['data_ogol']} | {x_['terceira_fonte'] or '—'} |")
    out += [
        "",
        "## Identidade dos clubes", "",
        "- Cadastro em `coleta/comum-europa/clubes_fra.py` (serve para todas as divisões francesas): nome de exibição como o "
        "clube é conhecido no Brasil (\"PSG\", \"Olympique de Marseille\", \"Lyon\", \"Saint-Étienne\"), cidade e país. O Monaco é "
        "de Mônaco (`MON`, em `paises.csv`). As grafias de época do engsoccerdata viram um clube só (Red Star; Racing Paris e "
        "Matra Racing; Montpellier La Paillade e Montpellier; Brest Armorique e Brest; Sedan; Valenciennes; Troyes; Cannes).",
        "- Clubes da mesma cidade separados pela história (decisões do Guilherme): o Toulouse FC de 1937 (1ª divisão de 1946/47 "
        "a 1966/67, fundido ao Red Star) não é o Toulouse FC de 1970 (D-24 a); o FC Nancy (1935-1965) não é a AS Nancy-Lorraine, "
        "criada em 1967 (D-64 a); o SO Montpellier (1932-1963) fica separado do Montpellier HSC, que reivindica a história dele "
        "(D-24 b).",
        "- Contado como o mesmo clube, com nota (D-24 b): o Lyon OU de 1945/46 (Lyon olympique universitaire) é o Lyon; o "
        "Olympique Lyonnais nasceu em 1950 da seção de futebol do LOU.",
        f"- ogol e ESPN são casados pelo código do clube, por votação jogo a jogo (mesma data e placar): {len(mapa_ogol)} códigos do "
        f"ogol e {len(mapa_espn)} da ESPN.",
        "- Os nomes de cada fonte, com os anos, estão em `nomes_fonte` do `clubes.csv`.",
        "",
        "## O que não deu para coletar", "",
        "- **Autores dos gols e cartões antes de 2001/02:** nenhuma fonte em lote traz.",
        "- **Público e estádio antes de 2001/02:** nenhuma fonte em lote.",
        "- **Barrages (jogos de acesso e rebaixamento contra clubes da 2ª divisão):** ficam de fora (entram com a 2ª divisão).",
        "- **Campeonatos de guerra (1939/40-1944/45)** e os campeonatos amadores de antes de 1932: ficam de fora.",
        "- **Zonas europeias:** a classificação rodada a rodada marca só título e rebaixamento.",
    ]
    RELATORIO.parent.mkdir(parents=True, exist_ok=True)
    RELATORIO.write_text("\n".join(out) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
