"""Monta o pacote do campeonato soviético (urs-1), 1936 a 1991, e o relatório docs/coleta/urs-1.md.

Escopo (Guilherme, 23/12/2026, opção A e identidade 1): ver coleta/urs-1/edicoes.py. Base: as páginas de temporada da
RSSSF jogo a jogo (rsssf_urs.py), com a rodada, o dia e o mês (o ano vem da temporada), os autores dos gols e o público;
conferidas com a matriz de resultados e com a tabela da Wikipédia (en) da mesma fase. Placar da RSSSF diferente da
matriz: fica o da matriz só quando ele fecha melhor com as duas tabelas publicadas (a da Wikipédia e a da RSSSF), e as
trocas só ficam se melhoram a conferência da fase inteira (a trava do isr-1). De 1970 a 1991, o calendário do ogol é a
3ª fonte (a hora e o código do jogo; a data e o placar conferidos com a RSSSF); a edição de 1976 do ogol só tem a
primavera. Ordem final: a da tabela publicada (D-02: nas temporadas com duas fases, os grupos de colocação da 2ª fase;
D-74 A: os números da última fase); quando a ordem da Wikipédia en e a da RSSSF divergem, vale a dupla que concorda com a
Wikipédia ru (parecer da revisão de 26/12/2026, item 2: URS1-003, 1980). Campeões: RSSSF (tablesu/ussrchamp.html).
A Wikipédia ru (data/coleta/urs-1/wikipedia_ru/, cópia das páginas que a revisão URS1 baixou em 25/12/2026) é a 3ª fonte
(parecer de 26/12, item 8): a tabela de 1980, a lista de campeões e artilheiros (D-75: o artilheiro só com 2 fontes) e os
jogos anulados de 1952 e 1953; as datas de 1970 a 1991 em que o ogol e a ru concordam contra a RSSSF ficam as delas.

Pontos: 3-2-1 em 1936 e 1937 (RSSSF: "3-2-1 point system"); 2-1-0 desde 1938; em 1973 o empate vale 0 e o vencedor dos
pênaltis ganha 1; de 1978 a 1988, o limite de empates (os empates além do limite não dão ponto), em ajuste_pontos.

Uso: python coleta/urs-1/importar.py
"""
from __future__ import annotations

import json
import re
import sys
from collections import Counter, defaultdict
from datetime import date, datetime, timedelta
from pathlib import Path
from zoneinfo import ZoneInfo

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum-europa"))
sys.path.insert(0, str(AQUI))
import clubes_urs as clubes  # noqa: E402
import artilheiros_rsssf  # noqa: E402
import casar_tabela  # noqa: E402
import epocas  # noqa: E402
import fora_de_campo  # noqa: E402
import notas_wiki  # noqa: E402
import ordem as ordem_oficial  # noqa: E402
import rsssf_urs  # noqa: E402
import wiki_ru  # noqa: E402
from edicoes import (DADOS, DUAS_FASES, LIMITE_EMPATES, OGOL_DESDE, PENALTIS, RAIZ, TEMPORADAS, ano_fim,  # noqa: E402
                     ano_inicio, nome_oficial, rsssf_nome, rsssf_url, wiki_titulo)
from datas import data_ogol, data_por_fontes  # noqa: E402
from pacote import gravar  # noqa: E402
from wiki_tabela import _fecha, limpar  # noqa: E402
from wiki_tabela import resultados as wiki_resultados  # noqa: E402
from wiki_tabela import tabelas as wiki_tabelas  # noqa: E402

PACOTE = DADOS / "pacote"
RELATORIO = RAIZ / "docs" / "coleta" / "urs-1.md"
REDIR = json.loads((DADOS / "wikipedia" / "_redirecionamentos.json").read_text(encoding="utf-8"))

COMPETICAO = {
    "slug": "urs-1", "nome": "Campeonato Soviético", "nome_curto": "Soviético", "tipo": "liga", "nivel": 1,
    "pais": "URS", "pais_nome": "União Soviética", "regiao": None, "confederacao": "UEFA",
    "rotulo_painel": "Soviético", "menu_painel": "União Soviética · 1ª divisão",
    "do_painel": "do Campeonato Soviético", "o_painel": "o Campeonato Soviético",
    "observacao": "Campeonato da União Soviética de 1936 a 1991: o Grupo A (1936 a 1940, com duas temporadas em 1936), o "
                  "Primeiro Grupo (1945 a 1949), a Classe A (1950 a 1969) e a Liga Superior (1970 a 1991, com duas "
                  "temporadas em 1976). Os clubes ficam com o país de hoje. Depois de 1991: as ligas da Rússia (rus-1, a "
                  "sucessora), da Ucrânia, da Geórgia, da Belarus e das outras ex-repúblicas.",
}
PAISES = [{"codigo": "URS", "nome": "União Soviética", "confederacao": "UEFA"},
          {"codigo": "RUS", "nome": "Rússia", "confederacao": "UEFA"},
          {"codigo": "UKR", "nome": "Ucrânia", "confederacao": "UEFA"},
          {"codigo": "GEO", "nome": "Geórgia", "confederacao": "UEFA"},
          {"codigo": "BLR", "nome": "Bielorrússia", "confederacao": "UEFA"},
          {"codigo": "ARM", "nome": "Armênia", "confederacao": "UEFA"},
          {"codigo": "AZE", "nome": "Azerbaijão", "confederacao": "UEFA"},
          {"codigo": "KAZ", "nome": "Cazaquistão", "confederacao": "UEFA"},
          {"codigo": "UZB", "nome": "Uzbequistão", "confederacao": "AFC"},
          {"codigo": "TJK", "nome": "Tajiquistão", "confederacao": "AFC"},
          {"codigo": "MDA", "nome": "Moldávia", "confederacao": "UEFA"},
          {"codigo": "LTU", "nome": "Lituânia", "confederacao": "UEFA"},
          {"codigo": "LVA", "nome": "Letônia", "confederacao": "UEFA"},
          {"codigo": "EST", "nome": "Estônia", "confederacao": "UEFA"}]

ORDEM_FASES = {"Liga": 0, "Primeira fase": 1, "Segunda fase": 2, "Desempate": 3}

# ------------------------------------------------------------------ decisões e correções (todas com a fonte)
# clube que desistiu no meio da temporada, com os jogos anulados (fora das tabelas oficiais): temporada -> {chave: motivo}
RETIRADOS: dict[str, dict[str, str]] = {
    "1940": {"Locomotive Tbilisi": "desistiu depois de 20 jogos, e os resultados foram anulados (RSSSF, su40.html: "
                                   "\"Lokomotiv Tbilisi withdrew after 20 matches. Their results were annuled\")"},
    "1952": {"CSKA Moscow": "o CDSA saiu depois de 3 jogos, dissolvido depois da Olimpíada de 1952, e os resultados foram "
                            "anulados (RSSSF, su52.html: \"--.CDSA Moskva 3 3 0 0 8- 4 6 Withdrawn\"; Wikipédia: \"the "
                            "temporary suspension of the entire CDSA team\")"},
    "1953": {"MVO Moscow": "o MVO saiu depois de 6 jogos, e os resultados foram anulados (RSSSF, su53.html: \"MVO Kalinin "
                           "relocated to Moskva, and withdrew\"; \"--.MVO Moskva 6 2 2 2 6- 5 6 Withdrawn\")"},
    "1990": {"Žalgiris": "saiu depois de 1 jogo, quando a Lituânia declarou a independência, e o jogo foi anulado (RSSSF, "
                         "su90.html: \"Žalgiris Vilnius withdrew after 1 match played, when Lithuania declared its "
                         "independence\"; Wikipédia: \"Žalgiris' record ... later was annulled\")"},
}
# o jogo anulado do clube que desistiu, que a RSSSF não lista: (temporada, mandante, visitante) -> (gols, gols, fonte)
ANULADO_FORA_DA_RSSSF: dict[tuple, tuple] = {
    ("1990", "Chornomorets Odesa", "Žalgiris"): (1, 0, "Wikipédia, nota da tabela: \"withdrew from the championship after "
                                                       "losing to Chornomorets 1–0 in Odesa\"; a data e a hora do ogol"),
}
# clube que não está na temporada seguinte sem ter caído em campo (D-18): o motivo e a fonte
NAO_REBAIXADOS: dict[tuple, str] = {
    ("1989", "Dinamo Tbilisi"): ("saiu antes de 1990 para o campeonato da Geórgia (RSSSF, su90.html: \"Georgian teams "
                                 "(Dinamo Tbilisi and Guria Lanchkhuti) withdrew before the start of the tournament, when "
                                 "Georgian Football Federation decided to establish its own championship\")"),
    ("1961", "Admiralteyets Leningrad"): ("dissolvido depois da temporada; o Dinamo Leningrad ficou com a vaga (Wikipédia, "
                                          "nota da tabela: \"Admiralteets Leningrad were disbanded after the season and they "
                                          "were replaced by Dynamo Leningrad\"; RSSSF, su62.html: \"Admiralteyets Leningrad were "
                                          "replaced by Dinamo Leningrad under decision of Leningrad City sports authorities\")"),
    ("1990", "Žalgiris"): ("saiu depois de 1 jogo de 1990, quando a Lituânia declarou a independência (RSSSF, su90.html), e "
                           "jogou a Liga Báltica (Wikipédia)"),
}
# temporada sem a seguinte no escopo: os rebaixados pela marca das tabelas, com o motivo
REBAIXADOS_PELA_MARCA: dict[str, str] = {
    "1940": "1941 ficou fora (abandonado em junho pela guerra) e 1942 a 1944 não foram jogados: os rebaixados pela marca "
            "\"Relegated\" da RSSSF",
    "1991": "a URSS acabou em dezembro de 1991 e não houve a temporada de 1992; as tabelas (RSSSF e Wikipédia) não marcam "
            "rebaixados: ninguém caiu",
}
EXPLICACOES: dict[str, list[str]] = {
    "1936 outono": ["o CDKA, 8º e último, tem a marca de rebaixado na Wikipédia: caiu para o Grupo B, mas voltou ao Grupo A "
                    "depois de 2 jogos de 1937 (Wikipédia, 1937 Soviet Top League: \"After playing two games in the Group B it "
                    "was decided to return CDKA Moscow back to the Group A\"); está em 1937 e não conta como rebaixado"],
    "1981": ["o Pakhtakor, 18º e último, não caiu: a federação o livrou do rebaixamento por 3 anos depois do acidente aéreo "
             "de 1979 que matou o time inteiro (RSSSF, su81.html: \"Pahtakor Tashkent were given exemption from relegation "
             "for 3 years, after the plane crash of 1979\")"],
    "1985": ["Chornomorets e Neftçi, 15º e 16º, ficaram na Liga Superior pelo torneio de rebaixamento com clubes da 1ª Liga "
             "(fora do escopo; RSSSF, su85.html: \"Chernomorets and Neftchi kept their places in the Supreme League\")"],
}
# marca de rebaixado das tabelas sem a queda (explicada em EXPLICACOES): temporada -> clubes
MARCA_SEM_QUEDA: dict[str, set] = {"1936 outono": {"CSKA Moscow"}}
# nome curto da RSSSF que a busca entre os clubes da temporada não resolve: (temporada, nome) -> chave
NOME_TEMPORADA: dict[tuple, str] = {
    ("1961", "Noldova"): "Zimbru Chișinău",   # (erro de digitação da RSSSF: o Moldova Kishinev)
}

# ------------------------------------------------------------------ Wikipédia ru (3ª fonte, parecer de 26/12/2026, item 8)
# As páginas ficam em data/coleta/urs-1/wikipedia_ru/<nome>.txt (o wikitexto; cópia do cache da revisão URS1, baixado em
# 25/12/2026 pela API da Wikipédia: data/cache/revisao/URS1/).
RU_DIR = DADOS / "wikipedia_ru"
URL_RU = {"campeonato": "https://ru.wikipedia.org/wiki/Чемпионат_СССР_по_футболу",
          "1952": "https://ru.wikipedia.org/wiki/Чемпионат_СССР_по_футболу_1952_(класс_«А»)",
          "1953": "https://ru.wikipedia.org/wiki/Чемпионат_СССР_по_футболу_1953_(класс_«А»)",
          "1980": "https://ru.wikipedia.org/wiki/Чемпионат_СССР_по_футболу_1980_(высшая_лига)"}
# Datas de 1970 a 1991 em que o ogol e a Wikipédia ru (a lista de jogos da página da temporada) dão o mesmo dia, diferente
# do da RSSSF: ficam as delas (2 fontes contra 1; datas.data_por_fontes; parecer de 26/12, item 5; URS1-011). Conferidas
# jogo a jogo (o mesmo par e o mesmo placar; script da coleta em C:/tmp/clube_europa_lote4/urss_urs/scripts/datas_ru.py);
# o importador confere de novo que o ogol dá esse dia. (temporada, mandante, visitante, data da RSSSF) -> data da ru
DATAS_OGOL_RU: dict[tuple, str] = {
    ("1972", "Zenit Saint Petersburg", "Spartak Moscow", "1972-06-17"): "1972-07-17",
    ("1973", "Dynamo Moscow", "Karpaty Lviv", "1973-05-28"): "1973-05-27",
    ("1974", "Zorya Luhansk", "Kairat", "1974-09-17"): "1974-09-16",
    ("1975", "Dynamo Moscow", "Dinamo Tbilisi", "1975-04-21"): "1975-04-20",
    ("1978", "Dinamo Tbilisi", "CSKA Moscow", "1978-10-23"): "1978-10-22",
    ("1979", "Kairat", "SKA Rostov-on-Don", "1979-06-13"): "1979-06-12",
    ("1983", "Torpedo Moscow", "Dinamo Minsk", "1983-05-12"): "1983-05-13",
    ("1983", "CSKA Moscow", "Žalgiris", "1983-05-13"): "1983-05-14",
    ("1984", "Dynamo Kyiv", "Dynamo Moscow", "1984-05-24"): "1984-05-25",
    ("1984", "Dinamo Minsk", "Ararat Yerevan", "1984-05-24"): "1984-05-25",
    ("1984", "Žalgiris", "Dinamo Tbilisi", "1984-05-24"): "1984-05-25",
    ("1984", "Zenit Saint Petersburg", "Neftçi Bakı", "1984-05-24"): "1984-05-25",
    ("1984", "SKA Rostov-on-Don", "Pakhtakor", "1984-05-24"): "1984-05-25",
    ("1984", "Torpedo Moscow", "Shakhtar Donetsk", "1984-05-24"): "1984-05-25",
    ("1984", "Chornomorets Odesa", "Spartak Moscow", "1984-05-24"): "1984-05-25",
    ("1985", "Spartak Moscow", "Neftçi Bakı", "1985-08-18"): "1985-08-17",
    ("1988", "Shakhtar Donetsk", "Dynamo Kyiv", "1988-03-12"): "1988-03-11",
    ("1991", "Dinamo Minsk", "Pakhtakor", "1991-04-28"): "1991-04-27",
    ("1991", "Spartak Moscow", "CSKA Moscow", "1991-04-29"): "1991-04-27",
    ("1991", "Ararat Yerevan", "Pakhtakor", "1991-06-05"): "1991-06-06",
    ("1991", "Metalist Kharkiv", "Spartak Moscow", "1991-08-14"): "1991-08-13",
}
# As outras diferenças de data e de mando entre a RSSSF e a lista de jogos da Wikipédia ru (URS1-011; o mesmo script): sem
# a 2ª fonte do lado da ru, fica a RSSSF (a data; o mando, conferido com a matriz da Wikipédia en), com a nota.
# (temporada, mandante, visitante, data da RSSSF) -> data da ru
DATA_RU_DIFERENTE: dict[tuple, str] = {
    ("1940", "Dynamo Kyiv", "Lokomotiv Moscow", "1940-05-06"): "1940-05-07",
    ("1945", "Dinamo Minsk", "Dynamo Moscow", "1945-06-14"): "1945-06-16",
    ("1945", "CSKA Moscow", "Spartak Moscow", "1945-06-14"): "1945-06-16",
    ("1946", "Dynamo Moscow", "CSKA Moscow", "1946-05-23"): "1946-05-24",
    ("1947", "Dynamo Moscow", "Dynamo Kyiv", "1947-08-02"): "1947-08-03",
    ("1948", "Dinamo Minsk", "Krylia Sovetov Samara", "1948-09-19"): "1948-09-20",
    ("1950", "Spartak Tbilisi (1946)", "Torpedo Moscow", "1950-04-20"): "1950-04-21",
    ("1951", "Dinamo Tbilisi", "Daugava Riga", "1951-07-07"): "1951-07-08",
    ("1952", "Dinamo Minsk", "Zenit Saint Petersburg", "1952-10-06"): "1952-10-04",
    ("1955", "Torpedo Moscow", "Spartak Moscow", "1955-04-22"): "1955-04-24",
    ("1955", "Dynamo Kyiv", "CSKA Moscow", "1955-06-18"): "1955-06-17",
    ("1955", "Dinamo Tbilisi", "Torpedo Moscow", "1955-06-18"): "1955-06-17",
    ("1955", "CSKA Moscow", "Spartak Moscow", "1955-09-08"): "1955-09-10",
    ("1958", "Spartak Moscow", "Dinamo Tbilisi", "1958-07-26"): "1958-07-28",
    ("1960", "Dynamo Kyiv", "Torpedo Moscow", "1960-10-16"): "1960-10-17",
    ("1961", "Torpedo Moscow", "Lokomotiv Moscow", "1961-07-26"): "1961-07-25",
    ("1961", "CSKA Moscow", "Tallinna Kalev", "1961-04-08"): "1961-04-09",
    ("1961", "SKA Rostov-on-Don", "Ararat Yerevan", "1961-10-22"): "1961-10-24",
    ("1962", "Ararat Yerevan", "Dynamo Kyiv", "1962-09-08"): "1962-09-03",
    ("1964", "Shinnik Yaroslavl", "Dinamo Tbilisi", "1964-04-20"): "1964-04-19",
    ("1964", "Dynamo Kyiv", "Dinamo Minsk", "1964-04-20"): "1964-04-19",
    ("1964", "SKA Rostov-on-Don", "CSKA Moscow", "1964-04-20"): "1964-04-19",
    ("1964", "Neftçi Bakı", "Torpedo Moscow", "1964-04-20"): "1964-04-19",
    ("1964", "Krylia Sovetov Samara", "Torpedo Kutaisi", "1964-04-20"): "1964-04-19",
    ("1964", "Zimbru Chișinău", "Zenit Saint Petersburg", "1964-04-20"): "1964-04-19",
    ("1964", "CSKA Moscow", "Shinnik Yaroslavl", "1964-07-20"): "1964-07-19",
    ("1964", "Torpedo Moscow", "SKA Rostov-on-Don", "1964-08-18"): "1964-08-19",
    ("1964", "Dynamo Moscow", "Dynamo Kyiv", "1964-08-24"): "1964-08-23",
    ("1964", "Kairat", "Dinamo Tbilisi", "1964-10-26"): "1964-10-25",
    ("1964", "Zimbru Chișinău", "Spartak Moscow", "1964-10-27"): "1964-10-29",
    ("1972", "CSKA Moscow", "SKA Rostov-on-Don", "1972-07-24"): "1972-07-25",
    ("1973", "Dinamo Minsk", "CSKA Moscow", "1973-08-12"): "1973-08-13",
    ("1980", "CSKA Moscow", "Neftçi Bakı", "1980-05-17"): "1980-05-16",
    ("1980", "Spartak Moscow", "Dynamo Kyiv", "1980-05-16"): "1980-06-16",
    ("1982", "Dinamo Tbilisi", "Zenit Saint Petersburg", "1982-08-09"): "1982-08-07",
    ("1991", "Chornomorets Odesa", "Metalist Kharkiv", "1991-05-09"): "1991-05-10",
    ("1991", "Metalist Kharkiv", "Dnipro", "1991-06-01"): "1991-06-02",
}
# (temporada, mandante, visitante, data) dos jogos em que a lista da ru dá o mando invertido (o mesmo placar)
MANDO_RU_DIFERENTE: set[tuple] = {
    ("1937", "Elektrosila Leningrad", "Dynamo Saint Petersburg", "1937-09-18"),
    ("1939", "CSKA Moscow", "Dinamo Tbilisi", "1939-11-18"),
    ("1947", "Dinamo Minsk", "CSKA Moscow", "1947-05-08"),
    ("1947", "Dinamo Minsk", "Dynamo Saint Petersburg", "1947-05-13"),
    ("1953", "Žalgiris", "Dynamo Moscow", "1953-07-10"),
    ("1963", "Lokomotiv Moscow", "Torpedo Kutaisi", "1963-05-19"),
    ("1963", "Torpedo Kutaisi", "Lokomotiv Moscow", "1963-10-23"),
    ("1965", "Spartak Moscow", "Shakhtar Donetsk", "1965-11-16"),
    ("1968", "Kəpəz", "Neftçi Bakı", "1968-04-01"),
    ("1970", "CSKA Moscow", "Dynamo Moscow", "1970-12-05"),
    ("1970", "CSKA Moscow", "Dynamo Moscow", "1970-12-06"),
    ("1972", "Spartak Moscow", "Zorya Luhansk", "1972-11-18"),
    ("1982", "Torpedo Moscow", "Dynamo Moscow", "1982-04-07"),
    ("1982", "Dynamo Moscow", "Torpedo Moscow", "1982-08-08"),
    ("1986", "Torpedo Kutaisi", "Dynamo Moscow", "1986-11-01"),
    ("1988", "Dynamo Kyiv", "Neftçi Bakı", "1988-07-04"),
    ("1988", "Neftçi Bakı", "Dynamo Kyiv", "1988-11-19"),
    ("1991", "CSKA Moscow", "Lokomotiv Moscow", "1991-03-23"),
    ("1991", "Lokomotiv Moscow", "CSKA Moscow", "1991-09-27"),
}
# Os jogos anulados dos desistentes de 1952 (o CDSA) e 1953 (o MVO), que a RSSSF e a Wikipédia en não listam: pela seção
# "Аннулированные матчи" da Wikipédia ru (URS1-008), com os links dos protocolos do cska-games.ru em 1952. Entram como n/p
# (sem placar; o de campo na observação), fora das tabelas, como os do Lokomotiv Tbilisi de 1940. Os 3 do CDSA somam
# 3-0-0 e 8-4, a linha da RSSSF ("CDSA Moskva 3 3 0 0 8- 4 6 Withdrawn"); os 6 do MVO somam 2-2-2 e 6-6, a linha da
# tabela da ru ("6||2||2||2||6-6||6"); a RSSSF dá 6-5 ("MVO Moskva 6 2 2 2 6- 5 6").
ANULADOS_RU: dict[str, list[tuple]] = {   # temporada -> [(data, mandante, visitante, gols, gols, observação)]
    "1952": [("1952-08-05", "Dynamo Moscow", "CSKA Moscow", 0, 1, None),
             ("1952-08-09", "CSKA Moscow", "Dinamo Tbilisi", 3, 2, None),
             ("1952-08-13", "CSKA Moscow", "Krylia Sovetov Samara", 4, 2, None)],
    "1953": [("1953-04-19", "Krylia Sovetov Samara", "MVO Moscow", 1, 1, None),
             ("1953-04-25", "MVO Moscow", "Torpedo Moscow", 1, 0, "jogo em Kyiv (Wikipédia ru: \"игра проходила в Киеве\")"),
             ("1953-05-03", "MVO Moscow", "Dynamo Kyiv", 0, 1, None),
             ("1953-05-09", "Spartak Moscow", "MVO Moscow", 1, 0, None),
             ("1953-05-18", "MVO Moscow", "Dinamo Tbilisi", 4, 3, None),
             ("1953-05-21", "MVO Moscow", "Lokomotyv Kharkiv", 0, 0, None)],
}
ANULADOS_RU_NOTA = {"1953": "os 6 jogos somam 6-6 nos gols, como a tabela da Wikipédia ru; a RSSSF dá 6-5 na linha do MVO"}
# Notas da RSSSF em inglês (URS1-010): o texto da RSSSF -> a observação em português
TRADUCAO_NOTA: dict[str, str] = {
    "Original score 1-0 (Anatoliy Marchenko 20) annuled due to fielding the uneligible player by Dinamo K":
        "placar de campo 1-0 (Anatoliy Marchenko 20') anulado: o Dynamo Kyiv escalou um jogador irregular (RSSSF: "
        "\"annuled due to fielding the uneligible player\")",
}
# Nomes de época (D-03, URS1-006): os que a regra comum (epocas.py) não acha, porque as siglas de 4 letras parecem a mesma
# palavra ("CDKA" e "CSKA"), e os que ela acha e não são de época
EPOCAS_FORCAR: dict[str, set[str]] = {"CSKA Moscow": {"CDKA Moscow", "CDSA Moscow", "CSK MO Moscow"}}
EPOCAS_IGNORAR: dict[str, list[str]] = {
    "Metalurh Zaporizhzhia": ["Metallurg Zaporozhye"],   # (a grafia russa do nome de hoje, na RSSSF de 1991)
}
NOME_TABELA: dict[str, dict[str, str]] = defaultdict(dict)   # chave -> {temporada: nome na tabela (a en; sem ela, a RSSSF)}
NOME_RS: dict[str, dict[str, str]] = defaultdict(dict)       # chave -> {temporada: nome na tabela da RSSSF}


# ------------------------------------------------------------------ utilidades
def _n(s: str) -> str:
    return clubes._normal(s.replace(".", ". ").replace("/", " "))


def faixa(rotulos) -> str:
    a = sorted(rotulos, key=TEMPORADAS.index)
    return f"{a[0]}-{a[-1]}" if a[0] != a[-1] else a[0]


def pontos(t: str) -> tuple:
    if t.startswith(("1936", "1937")):
        return (3, 2, 1)
    return (2, 0, 0) if t in PENALTIS else (2, 1, 0)


def calcular(jogos: list[dict], pts) -> dict[str, list[int]]:
    """J V E D GP GC Pts Extra (o ponto dos pênaltis de 1973). O W.O. sem gols ("+:-") conta a vitória sem gols; o jogo
    anulado (n/p) fica de fora."""
    t = defaultdict(lambda: [0] * 8)
    for j in jogos:
        if j["especial"] == "n/p":
            continue
        if j["gm"] is None:
            if j.get("vence") not in ("m", "v"):
                continue
            ks = (1, 3) if j["vence"] == "m" else (3, 1)
            for c, k in zip((j["m"], j["v"]), ks):
                x = t[c]
                x[0] += 1
                x[k] += 1
                x[6] += pts[k - 1]
            continue
        for c, gp, gc in ((j["m"], j["gm"], j["gv"]), (j["v"], j["gv"], j["gm"])):
            x = t[c]
            x[0] += 1; x[4] += gp; x[5] += gc
            k = 1 if gp > gc else 2 if gp == gc else 3
            x[k] += 1
            x[6] += pts[k - 1]
        if j["gm"] == j["gv"] and j.get("pen"):
            venc = j["m"] if j["pen"][0] > j["pen"][1] else j["v"]
            t[venc][7] += 1
    return t


def _h2h(cs: list[str], jogos: list[dict], pts) -> dict[str, tuple]:
    sub = [j for j in jogos if j["m"] in cs and j["v"] in cs]
    c_ = calcular(sub, pts)
    return {c: (c_[c][6] + c_[c][7], c_[c][4] - c_[c][5], c_[c][4]) for c in cs}


def ordenar(t, ajuste, criterio, jogos=None, pts=None) -> list[str]:
    def p(c):
        return t[c][6] + t[c][7] + ajuste.get(c, 0)

    def geral(c):
        _, v, e, d, gp, gc, *_ = t[c]
        if criterio == "media":
            return (-(gp / gc if gc else float("inf")), -gp)
        if criterio == "vitorias":
            return (-v, -(gp - gc), -gp)
        return (-(gp - gc), -gp)
    base = sorted(sorted(t), key=lambda c: (-p(c), *geral(c)))
    if criterio != "confronto" or jogos is None:
        return base
    # pontos, vitórias, confronto direto (pontos, saldo, gols), saldo, gols (o regulamento de 1988 a 1990, Wikipédia)
    grupos = defaultdict(list)
    for c in base:
        grupos[(p(c), t[c][1])].append(c)
    res = []
    for k in sorted(grupos, key=lambda k: (-k[0], -k[1])):
        cs = grupos[k]
        if len(cs) > 1:
            h = _h2h(cs, jogos, pts)
            cs = sorted(cs, key=lambda c: (-h[c][0], -h[c][1], -h[c][2], -(t[c][4] - t[c][5]), -t[c][4], c))
        res += cs
    return res


def pub_wiki(x: dict, pts) -> list[int]:
    v, e, d = x["vitorias"] or 0, x["empates"] or 0, x["derrotas"] or 0
    p = pts[0] * v + pts[1] * e + pts[2] * d + (x["ajuste"] or 0) + x.get("bonus", 0)
    return [v + e + d, v, e, d, x["gols_pro"] or 0, x["gols_contra"] or 0, p]


def pub_rs(x: dict) -> list[int]:
    return [x["jogos"], x["vitorias"], x["empates"], x["derrotas"], x["gols_pro"], x["gols_contra"], x["pontos"]]


def ajuste_rs(x: dict, pts) -> int:
    """Os pontos publicados pela RSSSF menos os da regra (o limite de empates de 1978 a 1988)."""
    bonus = x["pk"][0] if x.get("pk") else 0
    return x["pontos"] - (pts[0] * x["vitorias"] + pts[1] * x["empates"] + pts[2] * x["derrotas"] + bonus)


# ------------------------------------------------------------------ Wikipédia
def texto_wiki(t: str) -> str:
    arq = DADOS / "wikipedia" / f"{wiki_titulo(t)}.wiki"
    return arq.read_text(encoding="utf-8") if arq.exists() else ""


def url_wiki(t: str) -> str:
    return f"https://en.wikipedia.org/wiki/{wiki_titulo(t).replace(' ', '_')}"


def alvo_clube(alvo: str | None, nome: str | None, t: str) -> str | None:
    """O link (seguindo o redirecionamento) -> chave; sem link, o nome."""
    if alvo:
        a = alvo.strip()
        a = a[0].upper() + a[1:]
        c = clubes.link(REDIR.get(a) or a, nome, t) or clubes.link(a, nome, t)
        if c:
            return c
    return clubes.esd(nome or "", t) if nome else None


def _link_nome(v: str) -> str | None:
    m = re.match(r"\s*(?:\{\{[^{}]*\}\}\s*)*\[\[([^\]|]+)", v or "")
    return m.group(1) if m else None


def ler_wiki(t: str) -> dict:
    """Tabelas (clube pelo link) e matrizes (com os pênaltis de 1973 entre parênteses, quando a matriz os traz)."""
    txt = texto_wiki(t)
    txt = re.sub(r"\{\{\s*flagdeco\s*\|[^{}]*\}\}\s*", "", txt, flags=re.I)
    txt = re.sub(r"\{\{\s*nowrap\s*\|(.*?)\}\}", r"\1", txt, flags=re.I)
    txt = txt.replace("&nbsp;", " ")
    cod = {}
    for c, v in re.findall(r"\|\s*name_([^=|\s]+)\s*=([^\n|]*(?:\[\[[^\]]*\]\][^\n|]*)?)", txt):
        alvo = _link_nome(v)
        if alvo:
            cod.setdefault(c, (alvo.strip(), limpar(v)))
    tbs = []
    for tb in wiki_tabelas(txt):
        for x in tb["times"]:
            alvo = _link_nome(x["nome_wiki"]) or cod.get(x["codigo"], (None,))[0]
            x["clube"] = alvo_clube(alvo, x["nome"], t) or f"?{x['nome']} ({alvo})"
            pw = tb["params"].get(f"PKwin_{x['codigo']}")
            pl_ = tb["params"].get(f"PKloss_{x['codigo']}")
            pw = int(re.sub(r"\D", "", pw) or 0) if pw else None
            pl_ = int(re.sub(r"\D", "", pl_) or 0) if pl_ else None
            x["bonus"] = pw or 0
            x["pk"] = (pw or 0, pl_ or 0) if pw is not None or pl_ is not None else None
            if x["pk"]:
                x["empates"] = (x["empates"] or 0) + x["pk"][0] + x["pk"][1]
            if x["vitorias"] is None and (x["empates"] is not None or x["derrotas"] is not None):
                x["vitorias"], x["empates"], x["derrotas"] = x["vitorias"] or 0, x["empates"] or 0, x["derrotas"] or 0
            x["ativo"] = x["vitorias"] is not None and x["gols_pro"] is not None
        tb["ativos"] = [x for x in tb["times"] if x["ativo"]]
        tbs.append(tb)
    tbl_cod = {x["codigo"]: x["clube"] for tb in tbs for x in tb["times"]}
    blocos = []
    notas_jogo = {}
    for mm in re.finditer(r"\{\{\s*#invoke:\s*sports results\s*\|", txt, flags=re.I):
        bloco = txt[mm.start():_fecha(txt, mm.start())]
        pens = {(a, b): (int(p), int(q)) for a, b, p, q in
                re.findall(r"\|\s*match_([^_|=\s]+)_([^_|=\s]+)\s*=[^\n]*?(?:<sup>|\()\s*\(?\s*(\d+)\s*[–-]\s*(\d+)\s*\)?\s*(?:</sup>|\))",
                           bloco)}
        limpo = re.sub(r"<sup>.*?</sup>", "", bloco, flags=re.S)
        limpo = re.sub(r"(\|\s*match_[^=\n]+=\s*\d+\s*[–-]\s*\d+)\s*\(\s*\d+\s*[–-]\s*\d+\s*\)", r"\1", limpo)
        limpo = re.sub(r"\{\{\s*(?:efn|refn|sfn|note|cref|ref label|abbr)[^{}]*\}\}", "", limpo, flags=re.I)
        rr = wiki_resultados(limpo)
        if not rr:
            continue
        g = rr[0]
        alvos = {k: _link_nome(v) for k, v in re.findall(r"\|\s*name_([^=|\s]+)\s*=([^\n]*)", bloco) if _link_nome(v)}
        notas = {(a, b): limpar(v.split(chr(10))[0]) for a, b, v in
                 re.findall(r"\|\s*match_([^_|=\s]+)_([^_|=\s]+)_note\s*=([^\n]*)", bloco)}
        jogos = []
        for (a, b), pl in sorted(g["jogos"].items()):
            ma = alvo_clube(alvos.get(a), g["nomes"].get(a, a), t) if a in alvos else tbl_cod.get(a) or \
                alvo_clube(cod.get(a, (None,))[0], g["nomes"].get(a, a), t)
            mb = alvo_clube(alvos.get(b), g["nomes"].get(b, b), t) if b in alvos else tbl_cod.get(b) or \
                alvo_clube(cod.get(b, (None,))[0], g["nomes"].get(b, b), t)
            for gm, gv in [x for x in pl if x[0] <= 40 and x[1] <= 40]:
                jogos.append({"m": ma, "v": mb, "nm": g["nomes"].get(a, a), "nv": g["nomes"].get(b, b), "gm": gm, "gv": gv,
                              "pen": pens.get((a, b)), "nota": notas.get((a, b))})
        wo = {}
        for a, b, x_, y_ in re.findall(r"\|\s*match_([^_|=\s]+)_([^_|=\s]+)\s*=\s*([+\-–])\s*:\s*([+\-–])", bloco):
            ma = tbl_cod.get(a) or alvo_clube(alvos.get(a), g["nomes"].get(a, a), t)
            mb = tbl_cod.get(b) or alvo_clube(alvos.get(b), g["nomes"].get(b, b), t)
            wo[(ma, mb)] = "m" if x_ == "+" else "v"
            if (a, b) in notas:
                notas_jogo[(ma, mb)] = notas[(a, b)]
        blocos.append({"clubes": {c for j in jogos for c in (j["m"], j["v"])}, "jogos": jogos, "inicio": mm.start(), "wo": wo})
    if t[5:] in ("primavera", "outono") and len(tbs) >= 2:
        # (1936 e 1976: as duas temporadas no mesmo artigo; a 2ª começa na 2ª tabela)
        corte = sorted(x["inicio"] for x in tbs)[1]
        dentro = (lambda x: x["inicio"] < corte) if t.endswith("primavera") else (lambda x: x["inicio"] >= corte)
        tbs = [x for x in tbs if dentro(x)]
        blocos = [x for x in blocos if dentro(x)]
    return {"tbs": tbs, "blocos": blocos, "texto": txt, "notas_jogo": notas_jogo}


# ------------------------------------------------------------------ Wikipédia ru
def ru_texto(nome: str) -> str | None:
    arq = RU_DIR / f"{nome}.txt"
    return (arq.read_text(encoding="utf-8") or None) if arq.exists() else None


def ordem_ru(t: str, e: dict) -> list[str] | None:
    """A ordem da tabela da Wikipédia ru da temporada (só as que estão em wikipedia_ru/), com os clubes casados às linhas
    da RSSSF pelos números (V, E, D, gols pró e contra); None sem a página ou sem casar todas as linhas."""
    w = ru_texto(t)
    if not w:
        return None
    num = {tuple(pub_rs(x)[1:6]): x["clube"] for x in e["rs"]}
    if len(num) != len(e["rs"]):
        return None
    for tb in wiki_ru.tabelas(w):
        if len(tb) == len(e["rs"]):
            o = [num.get((x["v"], x["e"], x["d"], x["gp"], x["gc"])) for x in tb]
            if None not in o and len(set(o)) == len(o):
                return o
    return None


def ordem_publicada(t: str, e: dict, linhas: list[dict], ocorr: list[str]) -> list[dict]:
    """A ordem oficial da fase (parecer de 26/12/2026, item 2): a da Wikipédia en quando a RSSSF concorda; quando divergem,
    a dupla que concorda entre a en, a RSSSF e a Wikipédia ru (ordem.ordem_oficial). Sem dupla, fica a en, com aviso."""
    e["fonte_ordem"], e["nota_ordem"] = None, None
    if not e.get("tb"):
        return linhas
    en = [x["clube"] for x in linhas]
    rs = [x["clube"] for x in e["rs"]]
    if en == rs:
        return linhas
    ru = ordem_ru(t, e)
    oo = ordem_oficial.ordem_oficial(en, rs, ru)
    if oo["conflito"]:
        ocorr.append(f"ordem ({rot(e)}): {oo['nota']}; fica a ordem da Wikipédia en (decidir à mão)")
        return linhas
    pos = {c: i for i, c in enumerate(oo["ordem"])}
    e["fonte_ordem"] = oo["fonte"].replace("Wikipédia en", "Wikipédia")
    e["nota_ordem"] = {x: oo["nota"] for _, a, b in oo["diferentes"] for x in (a, b)}
    ocorr.append(f"ordem ({rot(e)}): {oo['nota']} (fonte: {URL_RU.get(t, 'Wikipédia ru')}; a RSSSF: {rsssf_url(t)})")
    return sorted(linhas, key=lambda x: pos[x["clube"]])


CIRILICO = dict(zip("абвгдеёжзийклмнопрстуфхцчшщъыьэюя",
                    ["a", "b", "v", "g", "d", "e", "e", "zh", "z", "i", "y", "k", "l", "m", "n", "o", "p", "r", "s", "t",
                     "u", "f", "kh", "ts", "ch", "sh", "shch", "", "y", "", "e", "yu", "ya"]))


def latim(s: str) -> str:
    """Transliteração simples do russo ("Макар Гончаренко" -> "Makar Goncharenko")."""
    out = []
    for ch in s:
        lo = ch.lower()
        x = CIRILICO.get(lo, ch)
        out.append(x.capitalize() if ch != lo and x else x)
    return "".join(out)


def mesmo_jogador(a: str, b: str) -> bool:
    """O sobrenome (a última palavra) na mesma grafia, com as diferenças de transliteração ("Goncharenko" e
    "Honcharenko"; "Andreev" e "Andreyev"; "Shengeliya" e "Shengelia")."""
    from difflib import SequenceMatcher
    sa = epocas._esqueleto(re.sub(r"[^a-z]", "", (a.split() or [""])[-1].lower()))
    sb = epocas._esqueleto(re.sub(r"[^a-z]", "", (b.split() or [""])[-1].lower()))
    return bool(sa) and (sa == sb or SequenceMatcher(None, sa, sb).ratio() >= 0.8)


def artilheiros_ru() -> dict[str, list[tuple[str, int]]]:
    """A tabela de medalhistas da Wikipédia ru ("Чемпионат СССР по футболу": o artilheiro e os gols de cada temporada):
    temporada -> [(nome em latim, gols)]. As linhas da tabela vêm na ordem das temporadas."""
    w = ru_texto("campeonato") or ""
    res, i = {}, 0
    for b in re.split(r"\n\|-\s*\n", w):
        m = re.search(r"!\s*\[\[(Чемпионат СССР по футболу (19\d\d)[^|\]]*)\|([^\]]+)\]\]", b)
        if not m or int(m.group(2)) < 1936:
            continue
        t = TEMPORADAS[i]
        i += 1
        if t[:4] != m.group(2):
            raise SystemExit(f"tabela de medalhistas da Wikipédia ru fora de ordem: {m.group(3)} x {t}")
        cels = [c for c in re.split(r"\n\|", b[m.end():])[1:] if c.strip()]
        art = cels[7] if len(cels) > 7 else ""
        # (os gols na célula seguinte; em 1990 a célula vem colada no fim da do artilheiro: "...\n!12")
        g = re.search(r"\n!\s*(\d+)", art) or (re.search(r"(\d+)", re.sub(r"<[^>]*>|style=[^|]*\|", "", cels[8]))
                                              if len(cels) > 8 else None)
        jog = [nome for alvo, nome in re.findall(r"\[\[([^|\]]+)\|([^\]]+)\]\]", art) if "клуб" not in alvo]
        if g and jog:
            res[t] = [(latim(n), int(g.group(1))) for n in jog]
    return res


def artilheiros_en(t: str) -> list[tuple[str, str | None, int]]:
    """O top_goalscorer da caixa da página da temporada na Wikipédia en: [(jogador, chave do clube, gols)], só quando a
    caixa dá os gols ("(20) [[Makar Honcharenko]] ([[FC Dynamo Kyiv|...]])")."""
    if t.endswith("outono"):   # (1936 e 1976: a página é a mesma das duas temporadas, e a caixa é a da primavera)
        return []
    w = texto_wiki(t)
    sec = re.search(r"===\s*Top scorers\s*===\s*\n;\s*(\d+) goals?\s*\n((?:\*[^\n]*\n)+)", w)
    if sec:   # (a seção "Top scorers": ";17 goals" e "* [[Mikhail Mustygin]] (Belarus Minsk)")
        res = []
        for l in sec.group(2).strip().split("\n"):
            j = re.match(r"\*\s*\[\[([^|\]]+)(?:\|([^\]]+))?\]\]\s*\(([^)]*)\)", l)
            if j:
                cl = re.sub(r"\[\[(?:[^|\]]*\|)?([^\]]+)\]\]", r"\1", j.group(3))
                lk = re.search(r"\[\[([^|\]]+)", j.group(3))
                c = (clubes.link(REDIR.get(lk.group(1), lk.group(1))) if lk else None) or clubes.esd(cl, t)
                res.append((j.group(2) or j.group(1), c, int(sec.group(1))))
        if res:
            return res
    m = re.search(r"\|\s*top_goalscorer\s*=([^\n]*)", w)
    if not m:
        return []
    v = m.group(1)
    g = re.search(r"\((\d+)\)|(\d+) goals", v)
    if not g:
        return []
    gols = int(g.group(1) or g.group(2))
    res = []
    for alvo, rotulo in re.findall(r"\[\[([^|\]]+)(?:\|([^\]]+))?\]\]", v):
        c = clubes.link(REDIR.get(alvo, alvo)) or clubes.link(alvo)
        if c:
            if res and res[-1][1] is None:
                res[-1] = (res[-1][0], c, gols)
        else:
            res.append((re.sub(r"\s*\(.*\)$", "", rotulo or alvo), None, gols))
    return res


# ------------------------------------------------------------------ RSSSF
def texto_rs(t: str) -> str | None:
    arq = DADOS / "rsssf" / f"{rsssf_nome(t)}.html"
    return rsssf_urs.texto(arq) if arq.exists() else None


ROT_CAMPEOES = {"1936-1": "1936 primavera", "1936-2": "1936 outono", "1976 1": "1976 primavera", "1976 2": "1976 outono"}


def campeoes_rsssf() -> dict[str, str]:
    """ussrchamp.html, seção "National First Division": "1936-1  Dynamo Moskva", "1976 1  Dynamo Moskva  [1]"."""
    txt = rsssf_urs.texto(DADOS / "rsssf" / "ussrchamp.html")
    txt = txt[txt.find("National First Division"):]
    res = {}
    for m in re.finditer(r"^(\d{4}(?:-\d| \d)?)\s+(\S.*?)\s*(?:\[\d+\])?\s*$", txt, re.M):
        t = ROT_CAMPEOES.get(m.group(1), m.group(1))
        if t in TEMPORADAS and t not in res and not re.search(r"not (finished|played)", m.group(2)):
            res[t] = m.group(2).strip()
    return res


CAMPEAO_NOME_RS = {"Dynamo Moskva": "Dynamo Moscow", "Spartak Moskva": "Spartak Moscow", "CDKA Moskva": "CSKA Moscow",
                   "CDSA Moskva": "CSKA Moscow", "CSKA Moskva": "CSKA Moscow", "Torpedo Moskva": "Torpedo Moscow",
                   "Dynamo Kiev": "Dynamo Kyiv", "Dynamo Tbilisi": "Dinamo Tbilisi", "Zarya Voroshilovgrad": "Zorya Luhansk",
                   "Ararat Erevan": "Ararat Yerevan", "Dnepr Dnepropetrovsk": "Dnipro", "Dynamo Minsk": "Dinamo Minsk",
                   "Zenit Leningrad": "Zenit Saint Petersburg"}


def _casa_palavra(q: str, w: str) -> int:
    """2 = prefixo; 1 = as letras na ordem, com a primeira igual ("mn" = "minsk", "kb" = "kuibyshev"); 0 = não."""
    if w.startswith(q):
        return 2
    if q[0] != w[0]:
        return 0
    k = 0
    for ch in w:
        if k < len(q) and ch == q[k]:
            k += 1
    return 1 if k == len(q) else 0


class Nomes:
    """Os nomes da RSSSF de uma temporada -> chave: os nomes curtos das rodadas ("Dinamo K", "SKA R/D", "Spartak Orj",
    "Kr Sovetov Kb") entre os clubes da temporada, pelas palavras dos nomes das tabelas (RSSSF e Wikipédia) e da chave,
    na ordem. Empate entre dois clubes: fica o de Moscou ("Dinamo M", "Spartak", "Lokomotiv", "Torpedo" são os de
    Moscou na RSSSF; os outros levam a cidade: "Dinamo Mn", "Spartak Vil", "Lokomotiv Kh")."""

    def __init__(self, t: str):
        self.t = t
        self.apelidos: dict[str, set] = defaultdict(set)

    def add(self, chave: str, nome: str) -> None:
        self.apelidos[chave].add(_n(nome))
        self.apelidos[chave].add(_n(chave))

    def _nota(self, nome: str, alvo: str) -> int:
        ws, aw = _n(nome).split(), alvo.split()
        if not ws or not aw:
            return 0
        q0 = _casa_palavra(ws[0], aw[0])
        if not q0:
            return 0
        total, i_ = q0, 1
        for q in ws[1:]:
            while i_ < len(aw) and not _casa_palavra(q, aw[i_]):
                i_ += 1
            if i_ == len(aw):
                return 0
            total += _casa_palavra(q, aw[i_])
            i_ += 1
        return total

    def __call__(self, nome: str, restrito: set | None = None) -> str:
        k = (self.t, nome)
        if k in NOME_TEMPORADA:
            return NOME_TEMPORADA[k]
        c = clubes.esd(nome, self.t)
        if c and (not restrito or c in restrito):
            return c
        for grupo in ([{c_: v for c_, v in self.apelidos.items() if c_ in restrito}] if restrito else []) + [self.apelidos]:
            notas = {c_: max(self._nota(nome, a) for a in ns) for c_, ns in grupo.items()}
            m = max(notas.values(), default=0)
            if not m:
                continue
            cand = sorted(c_ for c_, v in notas.items() if v == m)
            if len(cand) == 1:
                return cand[0]
            for cidade in ("Moscou", "Kyiv"):   # ("Dinamo K" = Kiev; "Dinamo Kbd" = Kirovabad, 1968)
                pref = [c_ for c_ in cand if clubes.CLUBES.get(c_, [""])[0] == cidade]
                if len(pref) == 1:
                    return pref[0]
            raise SystemExit(f"{self.t}: nome da RSSSF ambíguo: {nome!r} (candidatos: {cand})")
        raise SystemExit(f"{self.t}: nome da RSSSF sem clube: {nome!r}")


# ------------------------------------------------------------------ hora local (PE-T1)
# A hora do pacote é a local (decisão do Guilherme, 24/12/2026). O ogol mostra a hora no horário de Brasília, mas nos jogos
# soviéticos ela foi guardada como a hora local do jogo lida no relógio da Europa Ocidental do ogol: os jogos sem hora têm
# a meia-noite do dia seguinte nesse relógio (19:00, 20:00, 21:00 ou 22:00 em Brasília, conforme os horários de verão),
# e esse relógio é o de Madri de 1970 a 1988 e o de Lisboa em 1989 e 1990 (o que explica mais meias-noites na temporada:
# relogio_ogol). A hora local é a de Brasília passada de volta para esse relógio: 19:00 é a hora mais comum em todas as
# cidades, de Kyiv a Tashkent e Almaty (a hora de cada cidade, como o ogol a guarda). O fuso.hora_local (Brasília ->
# Moscou) daria 21:00 a 22:00 em Moscou, 23:00 em Tashkent e meia-noite em Almaty: não serve para esta liga.
BRASILIA = ZoneInfo("America/Sao_Paulo")
RELOGIOS = ("Europe/Madrid", "Europe/Paris", "Europe/Lisbon")
HORA_OGOL: dict[str, set] = {"meia-noite": set(), "madrugada": set()}   # códigos do ogol sem hora, pelo motivo
RELOGIO_TEMPORADA: dict[str, str] = {}


def _meia_noite(data: str, hora: str, z: str) -> bool:
    d = date.fromisoformat(data) + timedelta(days=1)
    b = datetime(d.year, d.month, d.day, tzinfo=ZoneInfo(z)).astimezone(BRASILIA)
    return (b.date().isoformat(), b.strftime("%H:%M")) == (data, hora[:5])


def relogio_ogol(t: str, brutos: list[dict]) -> str:
    """O relógio do ogol na temporada: o que explica mais jogos com a meia-noite do dia seguinte (no empate, a ordem de
    RELOGIOS)."""
    n = Counter()
    for j in brutos:
        d = data_ogol(j["data"], ano_inicio(t), ano_civil=True)
        if d and j.get("hora"):
            for z in RELOGIOS:
                n[z] += _meia_noite(d, j["hora"], z)
    z = max(RELOGIOS, key=lambda z: (n[z], -RELOGIOS.index(z)))
    if n[z]:   # (1980 e 1991 não têm meia-noite nenhuma: ficam fora da conta do relatório)
        RELOGIO_TEMPORADA[t] = z
    return z


def hora_ogol(oid: str, data: str | None, hora: str | None, relogio: str) -> str | None:
    """A hora local do jogo: a do ogol (Brasília) no relógio dele; None sem data, sem hora, com a meia-noite dos jogos sem
    hora (em qualquer dos relógios, ou "00:00") ou com a hora local de madrugada (23:00 a 05:59: a meia-noite do relógio
    de antes da troca do horário de verão)."""
    if not hora or not data:
        return None
    if hora[:5] == "00:00" or any(_meia_noite(data, hora, z) for z in RELOGIOS):
        HORA_OGOL["meia-noite"].add(oid)
        return None
    local = datetime.fromisoformat(f"{data}T{hora[:5]}").replace(tzinfo=BRASILIA).astimezone(ZoneInfo(relogio))
    if local.hour >= 23 or local.hour < 6:
        HORA_OGOL["madrugada"].add(oid)
        return None
    return local.strftime("%H:%M")


def hora_texto(tab: dict) -> str:
    """O parágrafo da hora no relatório (PE-T1)."""
    ids = [i[5:] for x in tab["partidas"] for i in (x["fonte_id"] or "").split("|") if i.startswith("ogol:")]
    n = {k: sum(1 for i in ids if i in v) for k, v in HORA_OGOL.items()}
    rel = Counter(RELOGIO_TEMPORADA.values())
    return (f"**Hora:** a hora local do jogo (PE-T1), em {sum(1 for x in tab['partidas'] if x['hora'])} jogos de 1970 a "
            f"1990, pelo ogol: ele mostra a hora em Brasília, guardada como a hora local lida no relógio da Europa "
            f"Ocidental dele (o de Madri em {rel['Europe/Madrid']} temporadas, o de Paris em {rel['Europe/Paris']} e o de "
            f"Lisboa em {rel['Europe/Lisbon']}, pelos jogos sem hora, que ele marca com a meia-noite do dia seguinte); a "
            f"hora local é a de Brasília passada de volta para esse relógio. É a hora de cada cidade (19:00 é a mais "
            f"comum de Kyiv a Tashkent e Almaty), não a de Moscou. {n['meia-noite']} jogos com a meia-noite do ogol (sem "
            f"hora) e {n['madrugada']} com a hora local de madrugada (a meia-noite do relógio na véspera da troca do "
            f"horário de verão) ficam sem hora; 1980 e 1991 não têm hora no ogol.")


# ------------------------------------------------------------------ ogol (3ª fonte, 1970 a 1991)
def carregar_ogol(t: str) -> list[dict]:
    if ano_inicio(t) < OGOL_DESDE or t == "1976 outono":
        return []
    arq = DADOS / "ogol" / f"urs1_{t[:4]}.json"
    if not arq.exists():
        return []
    res = []
    brutos = json.loads(arq.read_text(encoding="utf-8"))
    relogio = relogio_ogol(t, brutos)
    for j in brutos:
        m, v = clubes.ogol(j["mandante_id"]), clubes.ogol(j["visitante_id"])
        if m is None or v is None:
            raise SystemExit(f"{t}: código do ogol sem cadastro: {j['mandante_id']} {j['mandante']} / {j['visitante_id']} "
                             f"{j['visitante']}")
        data = data_ogol(j["data"], ano_inicio(t), ano_civil=True)
        res.append(dict(j, m=m, v=v, data=data, hora=hora_ogol(str(j["id"]), data, j.get("hora"), relogio)))
    return res


def casar_ogol(t: str, jogos: list[dict], ocorr: list[str]) -> list[dict]:
    """Cada jogo da RSSSF com o do ogol: o mesmo par no mesmo dia; o par com o mando invertido no mesmo dia e o placar de
    trás para a frente (o ogol às vezes troca o mando); o mesmo par, o mais perto na data; por fim o mando invertido em
    qualquer dia. Do ogol vêm a hora e o
    código do jogo; a data e o placar ficam os da RSSSF (conferidos com a matriz e as tabelas), e as diferenças vão para o
    relatório (relatar_ogol, depois da matriz)."""
    from datetime import date
    og = carregar_ogol(t)
    if not og:
        return []
    por_par = defaultdict(list)
    for o in og:
        por_par[(o["m"], o["v"])].append(o)
    usados = set()

    def liga(j, o, inv):
        usados.add(o["id"])
        j["fonte_id"] = f"ogol:{o['id']}"
        j["hora"] = o["hora"]
        j["fonte"] += " + ogol"
        po = (o["gols_mandante"], o["gols_visitante"])
        j["og"] = po[::-1] if inv else po
        j["og_data"] = o["data"]
        j["og_inv"] = inv

    ordem = sorted(jogos, key=lambda j: (j["data"] or "", j["m"], j["v"]))
    for j in ordem:   # o mesmo par no mesmo dia
        o = next((o for o in por_par.get((j["m"], j["v"]), []) if o["id"] not in usados and o["data"] == j["data"]), None)
        if o:
            liga(j, o, False)
    for j in ordem:   # o mando invertido no mesmo dia, com o placar de trás para a frente
        if j.get("og") is not None:
            continue
        o = next((o for o in por_par.get((j["v"], j["m"]), []) if o["id"] not in usados and o["data"] == j["data"] and
                  (o["gols_visitante"], o["gols_mandante"]) == (j["gm"], j["gv"])), None)
        if o:
            liga(j, o, True)
    for j in ordem:   # o mesmo par, o mais perto na data
        if j.get("og") is not None:
            continue
        cand = [o for o in por_par.get((j["m"], j["v"]), []) if o["id"] not in usados]
        if not cand:
            continue
        if j["data"]:
            d0 = date.fromisoformat(j["data"])
            cand.sort(key=lambda o: (abs((date.fromisoformat(o["data"]) - d0).days) if o["data"] else 999, o["id"]))
        liga(j, cand[0], False)
    for j in ordem:   # o mando invertido, com o placar de trás para a frente
        if j.get("og") is not None:
            continue
        cand = [o for o in por_par.get((j["v"], j["m"]), []) if o["id"] not in usados and
                (o["gols_visitante"], o["gols_mandante"]) == (j["gm"], j["gv"])]
        if cand:
            liga(j, sorted(cand, key=lambda o: (o["data"] or "", o["id"]))[0], True)
    return sorted((o for o in og if o["id"] not in usados), key=lambda o: (o["data"] or "", o["id"]))


def relatar_ogol(t: str, jogos: list[dict], n_og: int, ocorr: list[str]) -> None:
    """As diferenças entre o ogol e os jogos finais (a RSSSF conferida com a matriz e as tabelas)."""
    if not n_og:
        return
    casados = [j for j in jogos if j.get("og") is not None]
    dif_data = [f"{j['m']} x {j['v']} (RSSSF {j['data']}, ogol {j['og_data']})" for j in casados
                if j["data"] and j["og_data"] and j["og_data"] != j["data"]]
    sem_data = sum(1 for j in casados if not j["og_data"])
    inv = [f"{j['m']} x {j['v']} ({j['data']})" for j in casados if j["og_inv"]]
    ocorr.append(f"ogol (3ª fonte): {len(casados)} de {n_og} jogos casados com a RSSSF (a hora e o código do jogo vêm dele)"
                 + (f"; {sem_data} sem data no ogol" if sem_data else "")
                 + (f"; {len(dif_data)} com a data diferente da RSSSF (fica a da RSSSF; ex.: {'; '.join(dif_data[:3])})"
                    if dif_data else "; as datas batem")
                 + (f"; {len(inv)} com o mando invertido no ogol (fica o da RSSSF, conferido com a matriz: "
                    f"{'; '.join(inv[:3])})" if inv else ""))
    for j in casados:
        if j["especial"] is None and j["og"] != (j["gm"], j["gv"]):
            ocorr.append(f"placar diferente no ogol — {j['m']} x {j['v']} ({j['data']}): fica {j['gm']}-{j['gv']} "
                         f"({j['fonte'].replace(' + ogol', '')}); o ogol dá {j['og'][0]}-{j['og'][1]}")


# ------------------------------------------------------------------ montagem de uma temporada
def etapas_da(t: str, R: dict, W: dict, nomes_t: Nomes, pts, ocorr: list[str]) -> list[dict]:
    """As fases com tabela (RSSSF e Wikipédia). Cada uma: {fase, grupo, rs (linhas com clube), tb (Wikipédia)}."""
    etapas, vistos = [], {}
    retirados = RETIRADOS.get(t, {})
    for tb in R["tabelas"]:
        k = (tb["fase"], tb["grupo"])
        linhas = [dict(x) for x in tb["linhas"]]
        for x in linhas:
            x["clube"] = clubes.esd(x["nome"], t)
            if x["clube"] is None:
                raise SystemExit(f"{t}: clube da tabela da RSSSF sem cadastro: {x['nome']!r}")
            x["ajuste"] = ajuste_rs(x, pts)
        if k in vistos:   # (a RSSSF repete a tabela antes e depois dos jogos)
            if [pub_rs(x) for x in linhas] != [pub_rs(x) for x in vistos[k]["rs_todas"]]:
                ocorr.append(f"as duas tabelas da RSSSF da fase {k[0]}{' · ' + k[1] if k[1] else ''} (antes e depois dos "
                             f"jogos) diferem: fica a primeira")
            continue
        for x in linhas:
            if x["retirado"] and x["clube"] not in retirados:
                raise SystemExit(f"{t}: clube retirado na tabela da RSSSF sem explicação: {x['nome']}")
        vistos[k] = {"fase": tb["fase"], "grupo": tb["grupo"], "rs": [x for x in linhas if not x["retirado"]],
                     "rs_todas": linhas, "tb": None}
        etapas.append(vistos[k])
    for e in etapas:
        for x in e["rs_todas"]:
            nomes_t.add(x["clube"], x["nome"])
    for c in retirados:
        nomes_t.add(c, c)
    usados = []
    for tb in W["tbs"]:
        ativos = [x for x in tb["ativos"] if x["clube"] not in retirados]
        if len(ativos) != len(tb["ativos"]):
            tb["ativos"] = ativos
        if not ativos:
            continue
        for x in ativos:
            if x["clube"].startswith("?"):
                raise SystemExit(f"{t}: clube da tabela da Wikipédia sem cadastro: {x['clube'][1:]}")
        alvo = None
        for e in etapas:
            if e["tb"] is None and len(e["rs"]) == len(ativos):
                ok = casar_tabela.casar(e["rs"], ativos, lambda n: {clubes.esd(n, t)} - {None},
                                        lambda x: pub_rs(x)[1:6], lambda y: pub_wiki(y, pts)[1:6], [])
                if ok:
                    e["rs"], e["tb"] = ok, tb
                    alvo = e
                    break
        if alvo is None:
            cs = sorted(x["clube"] for x in ativos)
            ocorr.append(f"tabela da Wikipédia fora da 1ª divisão desta edição (outra temporada do mesmo artigo ou barragem "
                         f"com a 1ª Liga), sem par na RSSSF: {len(cs)} clubes ({', '.join(cs[:4])}{'...' if len(cs) > 4 else ''})")
        else:
            usados.append(tb)
    W["tbs_usadas"] = usados
    for e in etapas:
        if e["tb"] is None:
            ocorr.append(f"fase {rot(e)}: a tabela da Wikipédia não casou com a da RSSSF (conferida só pela RSSSF)")
        for x in (e["tb"] or {}).get("ativos", []):
            nomes_t.add(x["clube"], x["nome"])
        e["clubes"] = {x["clube"] for x in e["rs"]}
    return etapas


CIDADES = {"Moskva": "Moscou", "Leningrad": "São Petersburgo", "Kiev": "Kyiv", "Odessa": "Odesa", "Kharkov": "Kharkiv",
           "Lvov": "Lviv", "Stalino": "Donetsk", "Rostov-na-Donu": "Rostov-on-Don", "Kishinev": "Chișinău",
           "Alma-Ata": "Almaty", "Frunze": "Bishkek", "Dnepropetrovsk": "Dnipro", "Krivoi Rog": "Kryvyi Rih",
           "Nikolayev": "Mykolaiv", "Uzhgorod": "Uzhhorod", "Chimkent": "Shymkent", "Volgograd": "Volgograd",
           "Stalingrad": "Volgograd", "Kuibyshev": "Samara", "Gorkiy": "Nizhny Novgorod", "Sverdlovsk": "Yekaterinburg",
           "Voroshilovgrad": "Luhansk", "Lugansk": "Luhansk", "Kirovabad": "Ganja", "Stalinabad": "Dushanbe"}


def rot(e: dict) -> str:
    return e["fase"] + (f" · {e['grupo']}" if e["grupo"] else "")


def autores_do_jogo(r: dict, gm, gv) -> tuple[list | None, list | None]:
    """Os gols de cada lado ou None (o texto vai em gols_texto): a soma tem de bater com o placar."""
    au = r.get("autores")
    if not au or not au.get("ok") or au.get("vazio") or gm is None:
        return None, None
    m, v = au["m"], au["v"]
    if au.get("um_lado"):   # sem o "–": todos os gols de um lado só (o outro não marcou)
        if gv == 0:
            m, v = m, []
        elif gm == 0:
            m, v = [], m
        else:
            return None, None
    if (len(m), len(v)) != (gm, gv):
        return None, None
    return m, v


def jogos_rs(t: str, R: dict, nomes_t: Nomes, etapas: list[dict], ocorr: list[str]) -> list[dict]:
    js = []
    retirados = RETIRADOS.get(t, {})
    for r in R["jogos"]:
        es = [e for e in etapas if e["fase"] == r["fase"] and (r["grupo"] is None or e["grupo"] == r["grupo"])]
        restrito = set().union(*[e["clubes"] for e in es]) | set(retirados) if es else None
        m, v = nomes_t(r["a"], restrito), nomes_t(r["b"], restrito)
        j = {"m": m, "v": v, "nm": r["a"], "nv": r["b"], "gm": r["gm"], "gv": r["gv"], "vence": r["vence"],
             "fase": r["fase"], "grupo": r["grupo"], "rodada": r["rodada"], "data": r["data"], "especial": None,
             "replay": r["replay"], "fonte": "RSSSF", "pen": r["pen"], "obs": [], "nota": r["nota"],
             "publico": r["publico"], "cidade": CIDADES.get(r["cidade"], r["cidade"]),
             "hora": None, "fonte_id": None, "desempate": r["desempate"],
             "prorrogacao": r["prorrogacao"], "autores_txt": r["autores_txt"] if r["autores_txt"] != "-" else None}
        j["au_m"], j["au_v"] = autores_do_jogo(r, r["gm"], r["gv"])
        j["notas_rs"] = [x for x in (r["nota"], r.get("nota_autores")) if x]
        lugar = re.match(r"(?i)^played in ([A-Z][\w\-' ]+)$", r["nota"] or "")
        if lugar:   # (URS1-010: as notas em português)
            j["obs"].append(f"jogo em {CIDADES.get(lugar.group(1), lugar.group(1))} (RSSSF: \"{r['nota']}\")")
        elif r["nota"] and not re.match(r"(?i)^(in [A-Z][\w\-' ]+|pen\.? \d+-\d+|aet)$", r["nota"]):
            j["obs"].append(TRADUCAO_NOTA.get(r["nota"]) or f"RSSSF: {r['nota']}")
        if r.get("nota_autores") and not re.match(r"(?i)^\s*awarded\s*\.?\s*$", r["nota_autores"]):
            j["obs"].append(TRADUCAO_NOTA.get(r["nota_autores"].strip()) or f"RSSSF: {r['nota_autores']}")
        if r["gm"] is None:
            j["especial"] = "wo"
            venc = m if r["vence"] == "m" else v
            j["obs"].append(f"W.O.: vitória dada ao {venc} fora de campo (RSSSF: \"{'+:-' if r['vence'] == 'm' else '-:+'}\"; "
                            f"a tabela conta a vitória sem gols)")
        if r["prorrogacao"]:
            j["obs"].append("com prorrogação (RSSSF: \"aet\")")
        if r["gm"] is not None and re.match(r"(?i)^\s*awarded\b", r["autores_txt"] or ""):
            j["especial"] = "awd"
            j["au_m"] = j["au_v"] = None
            j["autores_txt"] = None
        if m in retirados or v in retirados:
            c = m if m in retirados else v
            j["obs"].insert(0, f"jogo anulado ({r['gm']}-{r['gv']} em campo): {retirados[c]}")
            j["campo"] = (r["gm"], r["gv"])
            j["gm"] = j["gv"] = None
            j["especial"] = "n/p"
            j["au_m"] = j["au_v"] = None
        js.append(j)
    n_anul = sum(1 for j in js if j["especial"] == "n/p")
    if n_anul:
        c = sorted({j["m"] if j["m"] in retirados else j["v"] for j in js if j["especial"] == "n/p"})
        ocorr.append(f"{n_anul} jogos anulados ({', '.join(c)} desistiu: {retirados[c[0]]}): n/p, sem placar, o de campo na "
                     f"observação")
    return js


def resolver_dados(t: str, e: dict, pts, ocorr: list[str]) -> None:
    """O jogo dado fora de campo ("[Awarded]" na RSSSF, com o 3-0): vale o placar dado quando as tabelas o contam assim;
    senão a vitória sem gols (W.O.), como as tabelas soviéticas contavam."""
    pubs = ([{x["clube"]: pub_wiki(x, pts)[:6] for x in e["tb"]["ativos"]}] if e.get("tb") else []) + \
           [{x["clube"]: pub_rs(x)[:6] for x in e["rs"]}]
    for j in [j for j in e["jogos"] if j["especial"] == "awd"]:
        com = dist(e, pubs, pts, (j["m"], j["v"]))
        g = (j["gm"], j["gv"])
        j["gm"] = j["gv"] = None
        j["especial"], j["vence"] = "wo", "m" if g[0] > g[1] else "v"
        sem = dist(e, pubs, pts, (j["m"], j["v"]))
        venc = j["m"] if g[0] > g[1] else j["v"]
        if com <= sem:
            j["gm"], j["gv"] = g
            j["especial"], j["vence"] = "awd", None
            j["obs"].append(f"resultado dado fora de campo ({g[0]}-{g[1]}; RSSSF: \"Awarded\"); as tabelas contam o placar dado")
            ocorr.append(f"{j['m']} x {j['v']} ({j['data']}): {g[0]}-{g[1]} dado fora de campo (RSSSF: \"Awarded\"); as "
                         f"tabelas contam esse placar")
        else:
            j["obs"].append(f"W.O.: vitória dada ao {venc} fora de campo (RSSSF: \"Awarded\", {g[0]}-{g[1]}); as tabelas "
                            f"(RSSSF e Wikipédia) contam a vitória sem os gols")
            ocorr.append(f"{j['m']} x {j['v']} ({j['data']}): vitória dada ao {venc} fora de campo (RSSSF: \"Awarded\", "
                         f"{g[0]}-{g[1]}); as tabelas contam a vitória sem os gols: W.O., gols vazios")


def dist(e: dict, pubs: list[dict], pts, cs=None) -> int:
    c_ = calcular(e["jogos"] + e.get("levados", []), pts)
    return sum(abs(c_[c][q] - p_[c][q]) for p_ in pubs for c in (cs or p_) if c in p_ for q in range(6))


def fonte_mz(j: dict) -> str:
    return "RSSSF + Wikipédia (matriz)" + (" + ogol" if j.get("fonte_id") else "")


def _og(j: dict) -> str:
    return f"; o ogol dá {j['og'][0]}-{j['og'][1]}" if j.get("og") else ""


def conferir_matriz(t: str, e: dict, W: dict, pts, ocorr: list[str]) -> None:
    """A matriz da Wikipédia da fase contra os jogos da RSSSF: o mesmo par; placar diferente, fica o da matriz só quando
    fecha melhor com as tabelas (e as trocas só ficam se melhoram a fase inteira: a trava do isr-1). O jogo que a matriz
    tem com o mando invertido (o mesmo placar, de trás para a frente) conta como o mesmo jogo; quando a RSSSF repete o
    mesmo mando duas vezes e não tem o outro, o mando é o da matriz. A vitória dada fora de campo na matriz ("–:+") vale
    quando fecha melhor com as tabelas. Jogos que só a matriz tem entram sem data quando faltam jogos na fase."""
    if not e.get("tb"):
        return
    cs = e["clubes"]
    blocos = [b for b in W["blocos"] if b["clubes"] <= cs and len(b["clubes"]) >= len(cs) - 1]
    mz = [w for b in blocos for w in b["jogos"]]
    wo_mz = {k: v for b in blocos for k, v in b.get("wo", {}).items()}
    if not mz:
        if e["jogos"]:
            ocorr.append(f"fase {rot(e)}: sem a matriz da Wikipédia (conferida só pelas tabelas)")
        return
    e["mz"] = True
    pubs = [{x["clube"]: pub_wiki(x, pts)[:6] for x in e["tb"]["ativos"]}, {x["clube"]: pub_rs(x)[:6] for x in e["rs"]}]
    d0 = dist(e, pubs, pts)
    foto = [(j, (j["gm"], j["gv"], list(j["obs"]), j["fonte"], j["au_m"], j["au_v"], j["especial"], j.get("vence"),
                 j["autores_txt"])) for j in e["jogos"]]
    por_par = defaultdict(list)
    for w in mz:
        por_par[(w["m"], w["v"])].append(w)
    n_par = Counter((j["m"], j["v"]) for j in e["jogos"] if j["especial"] != "n/p")
    usados = set()
    validos = [j for j in e["jogos"] if j["especial"] not in ("n/p",)]
    # 1) o mesmo jogo (o mesmo mando e o mesmo placar)
    resto = []
    for j in validos:
        ws = [w for w in por_par.get((j["m"], j["v"]), []) if id(w) not in usados]
        igual = next((w for w in ws if (w["gm"], w["gv"]) == (j["gm"], j["gv"])), None) if j["gm"] is not None else None
        if igual:
            usados.add(id(igual))
            j["fonte"] = fonte_mz(j)
        else:
            resto.append(j)
    # 2) o mando invertido (o mesmo placar de trás para a frente)
    invertidos, trocados = [], []
    for j in list(resto):
        if j["gm"] is None or por_par.get((j["m"], j["v"])) and any(id(w) not in usados for w in por_par[(j["m"], j["v"])]):
            continue
        ws = [w for w in por_par.get((j["v"], j["m"]), []) if id(w) not in usados and (w["gm"], w["gv"]) == (j["gv"], j["gm"])]
        if not ws:
            continue
        usados.add(id(ws[0]))
        resto.remove(j)
        if n_par[(j["m"], j["v"])] >= 2 and n_par[(j["v"], j["m"])] == 0:
            # a RSSSF repete o mando: fica o da matriz (e o do ogol, quando ele confirma)
            n_par[(j["m"], j["v"])] -= 1
            n_par[(j["v"], j["m"])] += 1
            j["m"], j["v"], j["nm"], j["nv"] = j["v"], j["m"], j["nv"], j["nm"]
            j["gm"], j["gv"], j["au_m"], j["au_v"] = j["gv"], j["gm"], j["au_v"], j["au_m"]
            j["obs"].append("mando da matriz da Wikipédia: a RSSSF dá o mesmo mando nos dois jogos do par")
            j["fonte"] = fonte_mz(j)
            trocados.append(f"{j['m']} x {j['v']} ({j['data']})")
        else:
            j["fonte"] = fonte_mz(j)
            invertidos.append(f"{j['v']} x {j['m']} ({j['data']})")
    # os dois jogos do par com o mando trocado na matriz (cada placar da RSSSF está, de trás para a frente, no outro jogo)
    for j in list(resto):
        if j not in resto or j["gm"] is None:
            continue
        k = next((x for x in resto if x is not j and x["gm"] is not None and (x["m"], x["v"]) == (j["v"], j["m"])), None)
        if k is None:
            continue
        wj = [w for w in por_par.get((j["v"], j["m"]), []) if id(w) not in usados and (w["gm"], w["gv"]) == (j["gv"], j["gm"])]
        wk = [w for w in por_par.get((k["v"], k["m"]), []) if id(w) not in usados and (w["gm"], w["gv"]) == (k["gv"], k["gm"])]
        if wj and wk:
            usados.update({id(wj[0]), id(wk[0])})
            for x in (j, k):
                resto.remove(x)
                x["fonte"] = fonte_mz(x)
                invertidos.append(f"{x['m']} x {x['v']} ({x['data']})")
    if invertidos:
        ocorr.append(f"{len(invertidos)} jogos com o mando invertido na matriz da Wikipédia (o mesmo placar; fica o mando da "
                     f"RSSSF): {'; '.join(invertidos[:4])}{'...' if len(invertidos) > 4 else ''}")
    for x in trocados:
        ocorr.append(f"{x}: a RSSSF dá o mesmo mando nos dois jogos do par; fica o mando da matriz da Wikipédia (o mesmo "
                     f"placar)")
    # 3) o placar diferente, a vitória dada fora de campo
    trocas, difs = [], []
    for j in resto:
        ws = [w for w in por_par.get((j["m"], j["v"]), []) if id(w) not in usados]
        wo = wo_mz.get((j["m"], j["v"]))
        if j["especial"] == "wo":
            if ws:
                usados.add(id(ws[0]))
            continue
        if wo and not ws:
            antes = dist(e, pubs, pts, (j["m"], j["v"]))
            velho = (j["gm"], j["gv"], j["especial"], j.get("vence"))
            j["gm"] = j["gv"] = None
            j["especial"], j["vence"] = "wo", wo
            if dist(e, pubs, pts, (j["m"], j["v"])) < antes:
                venc = j["m"] if wo == "m" else j["v"]
                j["campo"] = velho[:2]
                nota_w = W["notas_jogo"].get((j["m"], j["v"]))
                j["obs"].append(f"W.O.: vitória dada ao {venc} fora de campo, sem gols (matriz da Wikipédia: "
                                f"\"{'+:–' if wo == 'm' else '–:+'}\"{', ' + chr(34) + nota_w + chr(34) if nota_w else ''}); "
                                f"{velho[0]}-{velho[1]} em campo (RSSSF)")
                j["au_m"] = j["au_v"] = None
                j["fonte"] = fonte_mz(j)
                trocas.append(f"{j['m']} x {j['v']} ({j['data']}): vitória dada ao {venc} sem gols pela matriz da Wikipédia, "
                              f"que fecha com a tabela dela; a RSSSF dá {velho[0]}-{velho[1]} (o placar de campo)")
            else:
                j["gm"], j["gv"], j["especial"], j["vence"] = velho
            continue
        if not ws:
            continue
        w = ws[0]
        usados.add(id(w))
        if len(ws) != 1:
            difs.append(f"{j['m']} x {j['v']} ({j['data']}): RSSSF {j['gm']}-{j['gv']}, matriz {w['gm']}-{w['gv']}{_og(j)}")
            continue
        antes = dist(e, pubs, pts, (j["m"], j["v"]))
        velho = (j["gm"], j["gv"])
        j["gm"], j["gv"] = w["gm"], w["gv"]
        depois = dist(e, pubs, pts, (j["m"], j["v"]))
        if depois < antes:
            j["obs"].append(f"placar da matriz da Wikipédia, que fecha com as tabelas; a RSSSF dá {velho[0]}-{velho[1]}")
            j["fonte"] = fonte_mz(j)
            j["au_m"] = j["au_v"] = None   # (os autores da RSSSF são do placar dela)
            j["autores_txt"] = None
            trocas.append(f"{j['m']} x {j['v']} ({j['data']}): fica {w['gm']}-{w['gv']} (matriz da Wikipédia), que fecha com as "
                          f"tabelas; a RSSSF dá {velho[0]}-{velho[1]}{_og(j)}")
        else:
            j["gm"], j["gv"] = velho
            difs.append(f"{j['m']} x {j['v']} ({j['data']}): RSSSF {velho[0]}-{velho[1]}, matriz {w['gm']}-{w['gv']}"
                        f"{' (as tabelas não desempatam)' if depois == antes else ''}{_og(j)}")
    if trocas and dist(e, pubs, pts) >= d0:   # a trava: as trocas não melhoram a fase inteira
        for j, (gm, gv, obs, fonte, am, av, esp, vence, atx) in foto:
            j["gm"], j["gv"], j["obs"], j["fonte"], j["au_m"], j["au_v"], j["especial"], j["vence"], j["autores_txt"] = \
                gm, gv, obs, fonte, am, av, esp, vence, atx
        trocas = []
        ocorr.append("as trocas pela matriz da Wikipédia não melhoram a conferência da fase inteira: ficam os placares da RSSSF")
    ocorr.extend(trocas)
    if difs:
        n_og_rs = sum(1 for x in difs if re.search(r"RSSSF (\d+-\d+),.*o ogol dá \1$", x))
        n_og = sum(1 for x in difs if "o ogol dá" in x)
        ocorr.append(f"{len(difs)} {'placares diferentes' if len(difs) > 1 else 'placar diferente'} na matriz da "
                     f"Wikipédia; fica a RSSSF, que fecha melhor com as tabelas"
                     + (f" (o ogol confirma a RSSSF em {n_og_rs} de {n_og})" if n_og else "")
                     + ": " + "; ".join(difs[:6]) + ("..." if len(difs) > 6 else ""))
    # jogos que só a matriz tem (quando a fase tem menos jogos que as tabelas contam)
    n_esp = esperados(e)
    sobra = [w for w in mz if id(w) not in usados]
    validos = [j for j in e["jogos"] if j["especial"] != "n/p"]
    if sobra and len(validos) < n_esp:
        for w in sobra[:n_esp - len(validos)]:
            j = {"m": w["m"], "v": w["v"], "nm": w["nm"], "nv": w["nv"], "gm": w["gm"], "gv": w["gv"], "vence": None,
                 "fase": e["fase"], "grupo": e["grupo"], "rodada": None, "data": None, "especial": None, "replay": False,
                 "fonte": "Wikipédia (matriz)", "pen": w["pen"], "nota": None, "publico": None, "cidade": None,
                 "hora": None, "fonte_id": None, "desempate": None, "prorrogacao": False, "autores_txt": None,
                 "au_m": None, "au_v": None, "obs": ["jogo que a RSSSF não tem: placar da matriz da Wikipédia, sem data"]}
            e["jogos"].append(j)
            ocorr.append(f"{w['m']} x {w['v']}: a RSSSF não tem o jogo; entra {w['gm']}-{w['gv']} pela matriz da Wikipédia, sem "
                         f"data")
    elif sobra:
        ocorr.append(f"{len(sobra)} jogos da matriz da Wikipédia sem par na RSSSF (a fase já tem os {n_esp} jogos das tabelas): "
                     + "; ".join(f"{w['m']} {w['gm']}-{w['gv']} {w['v']}" for w in sobra[:6]) + ("..." if len(sobra) > 6 else ""))


def esperados(e: dict) -> int:
    """Os jogos da fase que as tabelas contam, sem os levados da 1ª fase."""
    cs = e["clubes"]
    soma = sum(pub_rs(x)[0] for x in e["rs"]) - sum(len({j["m"], j["v"]} & cs) for j in e.get("levados", []))
    return soma // 2


def levar(t: str, etapas: list[dict], jogos: list[dict], pts, ocorr: list[str]) -> None:
    """Os grupos da 2ª fase: quais jogos da 1ª fase eles levam. A regra de cada grupo é a que reproduz o número de jogos
    da tabela publicada: nenhum (1960), os jogos entre os clubes do grupo (1962; 1969, grupo do 1º ao 14º) ou todos os
    jogos da 1ª fase (1961; 1969, grupo do 15º ao 20º)."""
    prim = [j for j in jogos if j["fase"] == "Primeira fase" and j["especial"] != "n/p"]
    for e in [e for e in etapas if e["fase"] == "Segunda fase"]:
        cs = e["clubes"]
        regras = {"nenhum": [], "entre": [j for j in prim if j["m"] in cs and j["v"] in cs],
                  "todos": [j for j in prim if j["m"] in cs or j["v"] in cs]}
        pub = {x["clube"]: pub_rs(x)[0] for x in e["rs"]}
        ok = []
        for nome, lv in regras.items():
            c_ = calcular(e["jogos"] + lv, pts)
            if all(c_[c][0] == pub[c] for c in cs):
                ok.append(nome)
        if not ok:
            ocorr.append(f"fase {rot(e)}: nenhuma regra de jogos levados da 1ª fase reproduz o número de jogos da tabela")
            e["levados"], e["regra"] = [], "nenhum"
            continue
        e["regra"] = ok[0]
        e["levados"] = regras[ok[0]]
        txt = {"nenhum": "sem os jogos da 1ª fase", "entre": "com os jogos da 1ª fase entre os clubes do grupo",
               "todos": "com todos os jogos da 1ª fase dos clubes do grupo"}[ok[0]]
        ocorr.append(f"fase {rot(e)}: a tabela publicada conta {txt} (o número de jogos das tabelas)")


def montar(t: str, ocorr: list[str]) -> tuple:
    pts = pontos(t)
    W = ler_wiki(t)
    R = rsssf_urs.ler(texto_rs(t), t)
    nomes_t = Nomes(t)
    etapas = etapas_da(t, R, W, nomes_t, pts, ocorr)
    jogos = jogos_rs(t, R, nomes_t, etapas, ocorr)
    for s in R["sem_ler"]:
        ocorr.append(f"linha da RSSSF que o leitor não entendeu: {s!r}")
    for e in etapas:
        e["jogos"] = [j for j in jogos if j["fase"] == e["fase"] and (j["grupo"] == e["grupo"] or e["grupo"] is None)
                      and ({j["m"], j["v"]} <= e["clubes"] or j["especial"] == "n/p" and ({j["m"], j["v"]} & e["clubes"]))]
    sobra_og = casar_ogol(t, [j for j in jogos if j["especial"] != "n/p"], ocorr)
    n_og = len(carregar_ogol(t))
    levar(t, etapas, jogos, pts, ocorr)
    for e in etapas:
        resolver_dados(t, e, pts, ocorr)
        n_antes = len(e["jogos"])
        conferir_matriz(t, e, W, pts, ocorr)
        jogos.extend(e["jogos"][n_antes:])
    fora = [j for j in jogos if not any(j in e["jogos"] for e in etapas) and j["fase"] != "Desempate"]
    for j in fora:
        ocorr.append(f"jogo fora das fases com tabela: {j['m']} x {j['v']} ({j['data']}, {j['fase']} {j['grupo'] or ''})")
    # o jogo anulado do clube que desistiu, que a RSSSF não lista (1990: o Žalgiris), pelo ogol
    for o in list(sobra_og):
        k = (t, o["m"], o["v"])
        if k in ANULADO_FORA_DA_RSSSF:
            gm, gv, fonte = ANULADO_FORA_DA_RSSSF[k]
            c = o["m"] if o["m"] in RETIRADOS.get(t, {}) else o["v"]
            jogos.append({"m": o["m"], "v": o["v"], "nm": o["mandante"], "nv": o["visitante"], "gm": None, "gv": None,
                          "vence": None, "fase": "Liga", "grupo": None, "rodada": o["rodada"], "data": o["data"],
                          "especial": "n/p", "replay": False, "fonte": "ogol", "pen": None, "nota": None, "publico": None,
                          "cidade": None, "hora": o["hora"], "fonte_id": f"ogol:{o['id']}", "desempate": None,
                          "prorrogacao": False, "autores_txt": None, "au_m": None, "au_v": None, "campo": (gm, gv),
                          "obs": [f"jogo anulado ({gm}-{gv} em campo): {RETIRADOS[t][c]}; o jogo não está na RSSSF ({fonte})"]})
            ocorr.append(f"{o['m']} x {o['v']} ({o['data']}): o jogo anulado do {c}, que a RSSSF não lista, entra pelo ogol "
                         f"como n/p ({gm}-{gv} em campo; {fonte})")
            sobra_og.remove(o)
    for o in sobra_og[:10]:
        ocorr.append(f"jogo do ogol sem par na RSSSF: {o['m']} {o['gols_mandante']}-{o['gols_visitante']} {o['v']} ({o['data']})")
    anulados_ru(t, jogos, ocorr)
    datas_ogol_ru(t, jogos, ocorr)
    notas_ru(t, jogos, ocorr)
    conferir_fora_de_campo(t, jogos, ocorr)
    relatar_ogol(t, jogos, n_og, ocorr)
    for c, motivo in sorted(RETIRADOS.get(t, {}).items()):
        if not any(c in (j["m"], j["v"]) for j in jogos):
            ocorr.append(f"{c}: {motivo}; os jogos dele não estão na RSSSF nem na matriz da Wikipédia (só a linha da tabela): "
                         f"ficam de fora")
    return pts, W, R, etapas, jogos


def anulados_ru(t: str, jogos: list[dict], ocorr: list[str]) -> None:
    """Os jogos anulados de 1952 e 1953 pela Wikipédia ru (ANULADOS_RU, URS1-008): n/p, o placar de campo na observação."""
    lista = ANULADOS_RU.get(t, [])
    for d, m, v, gm, gv, extra in lista:
        c = m if m in RETIRADOS[t] else v
        obs = [f"jogo anulado ({gm}-{gv} em campo): {RETIRADOS[t][c]}; o jogo não está na RSSSF nem na Wikipédia en "
               f"(Wikipédia ru, \"Аннулированные матчи\": {URL_RU[t]})"] + ([extra] if extra else [])
        jogos.append({"m": m, "v": v, "nm": m, "nv": v, "gm": None, "gv": None, "vence": None, "fase": "Liga",
                      "grupo": None, "rodada": None, "data": d, "especial": "n/p", "replay": False, "fonte": "Wikipédia ru",
                      "pen": None, "nota": None, "publico": None, "cidade": "Kyiv" if extra else None, "hora": None,
                      "fonte_id": None, "desempate": None, "prorrogacao": False, "autores_txt": None, "au_m": None,
                      "au_v": None, "campo": (gm, gv), "obs": obs})
    if lista:
        c = sorted({m if m in RETIRADOS[t] else v for _, m, v, *_ in lista})
        ocorr.append(f"{len(lista)} jogos anulados do {', '.join(c)} pela Wikipédia ru (\"Аннулированные матчи\"), que a "
                     f"RSSSF e a Wikipédia en não listam: n/p, sem placar, o de campo na observação"
                     + (f"; {ANULADOS_RU_NOTA[t]}" if t in ANULADOS_RU_NOTA else "; os jogos somam a linha da RSSSF"))


def datas_ogol_ru(t: str, jogos: list[dict], ocorr: list[str]) -> None:
    """A data do jogo quando o ogol e a Wikipédia ru concordam contra a RSSSF (DATAS_OGOL_RU; datas.data_por_fontes, 2
    fontes contra 1)."""
    trocas, vistos = [], set()
    for j in jogos:
        k = (t, j["m"], j["v"], j["data"])
        if k not in DATAS_OGOL_RU or j["especial"] == "n/p":
            continue
        vistos.add(k)
        d, _, nota = data_por_fontes({"rsssf": j["data"], "ogol": j.get("og_data"), "wiki_ru": DATAS_OGOL_RU[k]},
                                     base="rsssf")
        if d == j["data"]:
            ocorr.append(f"{j['m']} x {j['v']} ({j['data']}): a Wikipédia ru dá {DATAS_OGOL_RU[k]}, mas o ogol dá "
                         f"{j.get('og_data')}: fica a RSSSF")
            continue
        j["data"] = d
        j["obs"].append(nota.replace(" (a data da rodada)", ""))
        trocas.append(f"{j['m']} x {j['v']} ({d}; a RSSSF dá {k[3]})")
    if trocas:
        ocorr.append(f"{len(trocas)} jogos com a data do ogol e da Wikipédia ru, que concordam contra a RSSSF (2 fontes "
                     f"contra 1): " + "; ".join(trocas))
    for k in DATAS_OGOL_RU:
        if k[0] == t and k not in vistos:
            raise SystemExit(f"DATAS_OGOL_RU sem o jogo: {k}")


def _br(d: str) -> str:
    return f"{d[8:10]}/{d[5:7]}/{d[:4]}"


def notas_ru(t: str, jogos: list[dict], ocorr: list[str]) -> None:
    """A nota nos jogos em que a lista da Wikipédia ru dá outra data ou o mando invertido, sem a 2ª fonte do lado dela
    (DATA_RU_DIFERENTE e MANDO_RU_DIFERENTE, URS1-011): fica a RSSSF."""
    vistos = set()
    for j in jogos:
        k = (t, j["m"], j["v"], j["data"])
        if k in DATA_RU_DIFERENTE:
            vistos.add(k)
            og = j.get("og_data")
            j["obs"].append(f"a Wikipédia ru dá {_br(DATA_RU_DIFERENTE[k])}; fica a data da RSSSF"
                            + (", que o ogol confirma" if og == j["data"] else f" (o ogol dá {_br(og)})" if og else
                               " (o ogol não tem a data)" if j.get("fonte_id") else ""))
        if k in MANDO_RU_DIFERENTE:
            vistos.add(k)
            da_matriz = any(o.startswith("mando da matriz da Wikipédia") for o in j["obs"])
            j["obs"].append(f"a Wikipédia ru dá o mando ao {j['v']}" + ("; o ogol também" if j.get("og_inv") else "")
                            + ("; fica o mando da matriz da Wikipédia en" if da_matriz else "; fica o mando da RSSSF"
                               + (", conferido com a matriz da Wikipédia en" if "matriz" in j["fonte"] else "")))
    for k in list(DATA_RU_DIFERENTE) + sorted(MANDO_RU_DIFERENTE):
        if k[0] == t and k not in vistos:
            raise SystemExit(f"nota da Wikipédia ru sem o jogo: {k}")


def conferir_fora_de_campo(t: str, jogos: list[dict], ocorr: list[str]) -> None:
    """A trava do W.O. sem marca (parecer de 26/12, item 4): toda nota da RSSSF que fora_de_campo.ler lê como resultado
    dado fora de campo, derrota para os dois ou jogo anulado tem de estar com o resultado especial."""
    for j in jogos:
        for nota in j.get("notas_rs", []):
            r = fora_de_campo.ler(nota)
            if r and r["tipo"] in ("awd", "derrota_dois", "anulado") and j["especial"] is None:
                ocorr.append(f"nota de jogo fora de campo sem o resultado especial — {j['m']} x {j['v']} ({j['data']}): "
                             f"\"{nota}\" ({r['tipo']})")


# ------------------------------------------------------------------ principal
def main() -> None:
    sys.stdout.reconfigure(encoding="utf-8")
    camp_rs = campeoes_rsssf()
    nomes = defaultdict(lambda: defaultdict(set))
    ocorr = defaultdict(list)
    tab = defaultdict(list)
    linhas_rel = []
    clubes_de: dict[str, set] = {}
    montados = {}
    criterios = Counter()
    for t in TEMPORADAS:
        ocorr[t].extend(EXPLICACOES.get(t, []))
        montados[t] = montar(t, ocorr[t])
        clubes_de[t] = {c for e in montados[t][3] for c in e["clubes"]} | \
                       {c for j in montados[t][4] for c in (j["m"], j["v"])} | set(RETIRADOS.get(t, {}))
    for t in TEMPORADAS:
        pts, W, R, etapas, jogos = montados[t]
        linhas_rel.append(fechar(t, pts, W, R, etapas, jogos, ocorr[t], nomes, tab, camp_rs, clubes_de, criterios))
    EPOCAS.update(nomes_de_epoca())
    for c, (cidade, pais) in sorted(clubes.CLUBES.items()):
        if c in nomes:
            tab["clubes"].append({"clube": clubes.exibicao(c), "regiao": None, "cidade": cidade, "pais": pais,
                                  "nomes_fonte": "|".join([f"{k}:{faixa(v)}" for k, v in sorted(nomes[c].items())]
                                                          + epocas.nomes_fonte(EPOCAS.get(clubes.exibicao(c), [])))})
    usados = {x["pais"] for x in tab["clubes"]} | {"URS"}
    tab["paises"] = [p for p in PAISES if p["codigo"] in usados]
    tab["artilheiros"] = artilheiros(ocorr, tab)
    gravar(PACOTE, COMPETICAO, tab)
    relatorio(linhas_rel, ocorr, tab, criterios)


EPOCAS: dict[str, list[tuple[str, str, str]]] = {}


def nomes_de_epoca() -> dict[str, list[tuple[str, str, str]]]:
    """Os nomes de época (D-03, URS1-006): o nome do clube na tabela de cada temporada pela regra comum (epocas.py), mais
    os de EPOCAS_FORCAR (as siglas que a regra junta). O nome da temporada é o da tabela da Wikipédia en; quando ele é o
    de hoje e o da RSSSF é de época, o da RSSSF (a en escreve às vezes o nome de hoje: "Ararat Yerevan" em 1960, quando o
    clube era o Spartak Yerevan; "Kairat Almaty" em 1961 e 1962)."""
    por_t: dict[str, dict[str, str]] = {}
    for c, nt in NOME_TABELA.items():
        ex, cid = clubes.exibicao(c), [clubes.cidade(c)]
        por_t[c] = {t: (n if epocas.e_nome_de_epoca(n, ex, cid) or not epocas.e_nome_de_epoca(NOME_RS[c].get(t, n), ex, cid)
                        else NOME_RS[c][t]) for t, n in nt.items()}
    ep = epocas.epocas(por_t, exibicao=clubes.exibicao, cidades=lambda c: [clubes.cidade(c)],
                       ordem=TEMPORADAS.index, ignorar=EPOCAS_IGNORAR)
    for c, forcar in EPOCAS_FORCAR.items():
        fx: list[list[str]] = []
        for t in sorted(NOME_TABELA.get(c, {}), key=TEMPORADAS.index):
            n = NOME_TABELA[c][t]
            if n not in forcar:
                fx.append(["", t, t])
            elif fx and fx[-1][0] == n:
                fx[-1][2] = t
            else:
                fx.append([n, t, t])
        ex = clubes.exibicao(c)
        novas = [tuple(x) for x in fx if x[0] and tuple(x) not in ep.get(ex, [])]
        if novas:
            ep[ex] = sorted(ep.get(ex, []) + novas, key=lambda x: TEMPORADAS.index(x[1]))
    return ep


def proxima(t: str) -> str | None:
    i = TEMPORADAS.index(t)
    return TEMPORADAS[i + 1] if i + 1 < len(TEMPORADAS) else None


def criterio_de(t: str) -> list[str]:
    """Os critérios tentados, na ordem: a média de gols até 1940, o saldo depois; as vitórias e o confronto direto (o
    regulamento dos anos 1970 e 1980, Wikipédia: "Total points; Total wins; Head-to-head results")."""
    a = ano_inicio(t)
    if a <= 1940:
        return ["media", "saldo", "vitorias", "confronto"]
    if a < 1970:
        return ["saldo", "media", "vitorias", "confronto"]
    return ["vitorias", "confronto", "saldo", "media"]


CRIT_NOME = {"media": "média de gols", "saldo": "saldo de gols", "vitorias": "vitórias", "confronto": "confronto direto",
             "nenhum": "nenhum reproduz"}
CRIT_TXT = {"saldo": "pontos, saldo de gols, gols marcados", "media": "pontos, média de gols (goal average)",
            "vitorias": "pontos, vitórias, saldo de gols", "confronto": "pontos, vitórias, confronto direto, saldo de gols"}


def fechar(t, pts, W, R, etapas, jogos, ocorr, nomes, tab, camp_rs, clubes_de, criterios) -> tuple:
    """Conferência das tabelas, classificação final, partidas, gols, fases e a edição."""
    conferidas = divergentes = 0
    publicados = {}
    for e in etapas:
        e.setdefault("jogos", [])
        calc = calcular(e["jogos"] + e.get("levados", []), pts)
        fontes = []
        if e.get("tb"):
            fontes.append(("Wikipédia", url_wiki(t), e["tb"]["ativos"], lambda x: pub_wiki(x, pts)))
        fontes.append(("RSSSF", rsssf_url(t), e["rs"], pub_rs))
        aj_e = {x["clube"]: (x["ajuste"] or 0) for x in (e["tb"]["ativos"] if e.get("tb") else e["rs"])}
        e["ajuste"] = aj_e
        if e.get("tb"):   # o ajuste da Wikipédia (adjust_points) contra o da RSSSF (os pontos publicados)
            for x in e["rs"]:
                if x["ajuste"] != aj_e.get(x["clube"], 0):
                    y = next(y for y in e["tb"]["ativos"] if y["clube"] == x["clube"])
                    c_ = calc.get(x["clube"])
                    if pub_rs(x)[6] == pub_wiki(y, pts)[6] and c_ and c_[6] + c_[7] + x["ajuste"] == pub_rs(x)[6]:
                        ocorr.append(f"ajuste de pontos — {x['clube']}: fica o da RSSSF ({x['ajuste']:+d}), que fecha com os "
                                     f"jogos e com os pontos das duas tabelas; a Wikipédia dá adjust_points "
                                     f"{aj_e.get(x['clube'], 0):+d} e outros empates e derrotas")
                        aj_e[x["clube"]] = x["ajuste"]
                    else:
                        ocorr.append(f"ajuste de pontos diferente — {x['clube']}: Wikipédia {aj_e.get(x['clube'], 0):+d}, "
                                     f"RSSSF {x['ajuste']:+d} (pelos pontos publicados); fica o da Wikipédia")
        erros = {}
        for fonte, url, linhas, f_pub in fontes:
            erro = []
            for x in linhas:
                c = calc.get(x["clube"])
                pub = f_pub(x)
                meu = (c[:6] + [c[6] + c[7] + aj_e.get(x["clube"], 0)]) if c else None
                if pub != meu:
                    erro.append((x["clube"], pub, meu))
                tab["tabelas_publicadas"].append({
                    "temporada": t, "fase": e["fase"], "grupo": e["grupo"], "posicao": x["posicao"], "nome_fonte": x["nome"],
                    "clube": clubes.exibicao(x["clube"]), "jogos": pub[0], "vitorias": pub[1], "empates": pub[2],
                    "derrotas": pub[3], "gols_pro": pub[4], "gols_contra": pub[5], "pontos": pub[6], "fonte": url})
                nomes[x["clube"]][f"{'wikipedia' if fonte == 'Wikipédia' else 'rsssf'}:{x['nome']}"].add(t)
            erros[fonte] = erro
            if erro:
                divergentes += 1
            else:
                conferidas += 1
        for fonte, erro in erros.items():
            outra = [f_ for f_ in erros if f_ != fonte]
            for c, pub, meu in erro[:8]:
                fecha = outra and c not in {x[0] for x in erros[outra[0]]}
                ocorr.append(f"tabela ({rot(e)}) da {fonte} x jogos — {c} tabela {pub} jogos {meu}"
                             + (f" (a tabela da {outra[0]} fecha com os jogos)" if fecha else ""))
        linhas_pub = ordem_publicada(t, e, e["tb"]["ativos"] if e.get("tb") else e["rs"], ocorr)
        e["linhas_ordem"] = linhas_pub
        for x in linhas_pub:   # (o nome da tabela na temporada, para os nomes de época: D-03)
            NOME_TABELA[x["clube"]].setdefault(t, x["nome"])
        for x in e["rs"]:
            NOME_RS[x["clube"]].setdefault(t, x["nome"])
        for x in linhas_pub:
            pub = pub_wiki(x, pts)[:6] if e.get("tb") else pub_rs(x)[:6]
            y = next((y for y in e["rs"] if y["clube"] == x["clube"]), None) if e.get("tb") else None
            c_ = calc.get(x["clube"])
            if (y is None or pub_rs(y)[:6] == pub) and (c_ is None or c_[:6] != pub):
                publicados[(e["fase"], e["grupo"], x["clube"])] = pub
        n_esp = esperados(e)
        n_j = sum(1 for j in e["jogos"] if j["especial"] != "n/p")
        if n_j != n_esp:
            ocorr.append(f"{n_j} jogos na fase {rot(e)} para {len(e['rs'])} clubes (as tabelas contam {n_esp})")
        # critério: o que reproduz a ordem publicada
        ordem_tb = [x["clube"] for x in linhas_pub]
        calc_tb = {c: calc[c] for c in ordem_tb}
        tent = {cr: ordenar(calc_tb, aj_e, cr, e["jogos"] + e.get("levados", []), pts) for cr in criterio_de(t)}
        ok = [cr for cr in criterio_de(t) if tent[cr] == ordem_tb]
        e["criterio"] = ok[0] if ok else criterio_de(t)[0]
        criterios[e["criterio"] if ok else "nenhum"] += 1
        if not ok:
            d_ = [c for c, d in zip(ordem_tb, tent[e["criterio"]]) if c != d]
            ocorr.append(f"nenhum critério calculado reproduz a ordem publicada ({rot(e)}): {len(d_)} posições (ex.: "
                         f"{', '.join(d_[:2])}); fica a ordem publicada")
    if publicados:
        ocorr.append(f"os jogos não fecham com as tabelas publicadas em {len(publicados)} linhas: a classificação final fica "
                     f"com os números publicados (observação na linha)")

    # ---- classificação final (D-02 e D-74 A)
    final_fase = "Segunda fase" if any(e["fase"] == "Segunda fase" for e in etapas) else "Liga"
    grupos_finais = sorted([e for e in etapas if e["fase"] == final_fase], key=lambda e: min(x["posicao"] for x in e["rs"]))
    ordem, numeros, obs_linha, ajuste_final, pk_final = [], {}, defaultdict(list), {}, {}
    for e in grupos_finais:
        lin = e["linhas_ordem"]
        calc = calcular(e["jogos"] + e.get("levados", []), pts)
        for x in lin:
            c = x["clube"]
            if e.get("nota_ordem") and c in e["nota_ordem"]:
                obs_linha[c].append(e["nota_ordem"][c])
            numeros[c] = calc[c] if c in calc else [0] * 8
            ajuste_final[c] = e["ajuste"].get(c, 0)
            if (e["fase"], e["grupo"], c) in publicados:
                q = publicados[(e["fase"], e["grupo"], c)]
                jj = calc.get(c, [0] * 8)
                obs_linha[c].append(f"números da tabela publicada; os jogos somam {jj[0]} jogos, {jj[1]}-{jj[2]}-{jj[3]} e "
                                    f"{jj[4]}-{jj[5]} gols")
                bonus = x.get("bonus", 0) if e.get("tb") else (x["pk"][0] if x.get("pk") else 0)
                numeros[c] = q + [pts[0] * q[1] + pts[1] * q[2] + pts[2] * q[3], bonus]
            if e.get("tb") and (x["nota"] or x["hth"]):
                try:
                    n_ = notas_wiki.traduzir(x["nota"] or x["hth"])
                    if n_:
                        obs_linha[c].append(n_)
                except KeyError as k:
                    ocorr.append(f"nota da tabela sem tradução: {k}")
            if t in LIMITE_EMPATES and ajuste_final[c] and not any("limite de" in o for o in obs_linha[c]):
                obs_linha[c].append(f"limite de {LIMITE_EMPATES[t]} empates: {-ajuste_final[c]} empate(s) além do limite sem "
                                    f"ponto (Wikipédia, adjust_points; RSSSF, os pontos da tabela)")
        ordem += [x["clube"] for x in lin]
    fonte_ordem = "Wikipédia (ordem oficial)" if all(e.get("tb") for e in grupos_finais) else "RSSSF (ordem da tabela)"
    if any(e.get("fonte_ordem") for e in grupos_finais):
        fonte_ordem = next(e["fonte_ordem"] for e in grupos_finais if e.get("fonte_ordem")) + " (ordem oficial)"
    if final_fase == "Segunda fase":
        fonte_ordem += "; os grupos de colocação da 2ª fase, na ordem dos lugares (D-02), com os números da 2ª fase (D-74 A)"
    for c in ordem:
        if t in DUAS_FASES:
            obs_linha[c].insert(0, "números da 2ª fase (o grupo de colocação)" + {
                "entre": ", com os jogos da 1ª fase entre os clubes do grupo",
                "todos": ", com todos os jogos da 1ª fase", "nenhum": ""}[next(e for e in grupos_finais if c in e["clubes"])["regra"]])
    # ---- campeão, rebaixados
    campeao = ordem[0] if ordem else None
    campeao_rs = camp_rs.get(t)
    campeao_lista = CAMPEAO_NOME_RS.get(campeao_rs) or (clubes.esd(campeao_rs, t) if campeao_rs else None)
    if campeao_lista != campeao:
        ocorr.append(f"campeão diferente na lista de campeões da RSSSF: {campeao_rs} (classificação: {campeao})")
    rebaixados = set()
    prox = proxima(t)
    marca = {x["clube"] for e in etapas for x in e["rs"] if re.search(r"(?i)\brelegated\b(?! play)", x.get("resto", ""))}
    if t in REBAIXADOS_PELA_MARCA:
        rebaixados = set(marca)
        ocorr.append(f"rebaixados pela marca das tabelas ({', '.join(sorted(rebaixados)) or '—'}): {REBAIXADOS_PELA_MARCA[t]}")
    elif prox:
        seguinte = clubes_de[prox]
        for c in ordem:
            if c not in seguinte:
                if (t, c) in NAO_REBAIXADOS:
                    ocorr.append(f"{c} não está na temporada seguinte, mas não caiu: {NAO_REBAIXADOS[(t, c)]}")
                    obs_linha[c].append(f"não caiu: {NAO_REBAIXADOS[(t, c)]}")
                else:
                    rebaixados.add(c)
        marca |= {x["clube"] for e in etapas if e.get("tb") for x in e["tb"]["ativos"]
                  if {s.strip() for s in (x["status"] or "").split(",")} & {"R", "REL"} or x["resultado"] in ("R", "REL")}
        marca -= set(RETIRADOS.get(t, {})) | MARCA_SEM_QUEDA.get(t, set())
        if marca and marca != rebaixados:
            ocorr.append(f"rebaixados ({', '.join(sorted(rebaixados)) or '—'}) diferentes da marca das tabelas "
                         f"({', '.join(sorted(marca))})")
    # ---- classificação final
    for pos, c in enumerate(ordem, 1):
        jj, v_, e_, d_, gp, gc, p, b = numeros.get(c, [0] * 8)
        aj = ajuste_final.get(c, 0)
        tab["classificacao_final"].append({
            "temporada": t, "posicao": pos, "clube": clubes.exibicao(c), "jogos": jj, "vitorias": v_, "empates": e_,
            "derrotas": d_, "gols_pro": gp, "gols_contra": gc, "pontos": p + b + aj, "ajuste_pontos": aj + b,
            "situacao": "campeao" if c == campeao else "rebaixado" if c in rebaixados else None,
            "fonte": fonte_ordem, "observacao": "; ".join(obs_linha.get(c, [])) or None})
    # ---- partidas e gols
    jogos.sort(key=lambda j: (j["data"] or "9999", ORDEM_FASES.get(j["fase"], 50), j["grupo"] or "", j["rodada"] or 0,
                              j["m"], j["v"]))
    gols_ano = autor_ano = 0
    rot_id = t.replace(" primavera", "-1").replace(" outono", "-2")
    for i, j in enumerate(jogos, 1):
        pid = f"{rot_id}-{i:04d}"
        fonte_j = j["fonte"]
        for lado in ("m", "v"):
            if fonte_j == "Wikipédia ru":   # (os jogos anulados de 1952 e 1953: o nome é a chave)
                continue
            nomes[j[lado]][f"{'rsssf' if fonte_j.startswith('RSSSF') else 'ogol' if fonte_j == 'ogol' else 'wikipedia'}:"
                           f"{j['n' + lado]}"].add(t)
        obs = list(j["obs"])
        if j["fase"] == "Desempate":
            obs.insert(0, {"championship": "desempate pelo título (os dois terminaram com os mesmos pontos; RSSSF)",
                           "relegation": "desempate pela permanência entre dois clubes da 1ª divisão (RSSSF)"}
                       .get(j["desempate"], "desempate (RSSSF)") + (", jogo extra depois do empate" if j["replay"] else ""))
        if j.get("pen"):
            obs.append(f"empate; {j['pen'][0]}-{j['pen'][1]} nos pênaltis (o vencedor ganhou 1 ponto e o perdedor nenhum)")
        au_ok = j["au_m"] is not None
        tab["partidas"].append({
            "id": pid, "temporada": t, "fase": j["fase"], "grupo": j["grupo"], "rodada": j["rodada"], "data": j["data"],
            "hora": j["hora"], "mandante": clubes.exibicao(j["m"]), "visitante": clubes.exibicao(j["v"]),
            "gols_mandante": j["gm"], "gols_visitante": j["gv"],
            "penaltis_mandante": j["pen"][0] if j.get("pen") else None,
            "penaltis_visitante": j["pen"][1] if j.get("pen") else None,
            "resultado_especial": j["especial"], "estadio": None, "cidade": j["cidade"], "publico": j["publico"],
            "fonte": fonte_j, "fonte_id": j["fonte_id"],
            "gols_texto": j["autores_txt"] if (j["autores_txt"] and not au_ok and j["gm"] and j["especial"] is None) else None,
            "observacao": "; ".join(obs) or None, "arbitro": None})
        gols_ano += (j["gm"] or 0) + (j["gv"] or 0)
        if au_ok:
            for c, lista in ((j["m"], j["au_m"]), (j["v"], j["au_v"])):
                for nome, minuto, tipo in lista:
                    if not nome:   # (o autor desconhecido, "? 48" na RSSSF: fora do gols.csv e da conta; URS1-009)
                        ocorr.append(f"{j['m']} x {j['v']} ({j['data']}): o gol do {c} aos {minuto}' sem autor na RSSSF "
                                     f"(\"? {minuto}\"): fora do gols.csv e da conta dos gols com autor")
                        continue
                    mi, acr = None, None
                    if minuto:
                        a_, _, b_ = minuto.partition("+")
                        mi, acr = int(a_), (int(b_) if b_ else None)
                    tab["gols"].append({"partida_id": pid, "clube": clubes.exibicao(c), "jogador": nome or None,
                                        "minuto": mi, "acrescimo": acr, "tipo": tipo, "fonte": "RSSSF"})
            autor_ano += sum(1 for lista in (j["au_m"], j["au_v"]) for nome, *_ in lista if nome)
    # ---- classificação rodada a rodada (a liga numa fase só, com todas as rodadas)
    liga_js = [j for j in jogos if j["fase"] == "Liga" and j["especial"] != "n/p"]
    if liga_js and all(j["rodada"] for j in liga_js) and len(etapas) == 1:
        e0 = etapas[0]
        aj0 = e0["ajuste"]
        d_tot = calcular(liga_js, pts)
        pos_reb = {p for p, c in enumerate(ordem, 1) if c in rebaixados}
        for r in sorted({j["rodada"] for j in liga_js}):
            ate = [j for j in liga_js if j["rodada"] <= r]
            parcial = calcular(ate, pts)
            # o limite de empates: o desconto só a partir do empate além do limite
            aj_r = {c: (-max(0, parcial[c][2] - (d_tot[c][2] + aj0.get(c, 0))) if t in LIMITE_EMPATES and aj0.get(c, 0) < 0
                        else 0 if t in LIMITE_EMPATES else aj0.get(c, 0)) for c in parcial}
            for pos, c in enumerate(ordenar(parcial, aj_r, e0.get("criterio", "saldo"), ate, pts), 1):
                jj, v_, e_, d_, gp, gc, p, b = parcial[c]
                tab["classificacao_rodada"].append({
                    "temporada": t, "rodada": r, "clube": clubes.exibicao(c), "posicao": pos, "pontos": p + b + aj_r.get(c, 0),
                    "jogos": jj, "vitorias": v_, "empates": e_, "derrotas": d_, "gols_pro": gp, "gols_contra": gc,
                    "zona": "titulo" if pos == 1 else "rebaixamento" if pos in pos_reb else "meio"})
    # ---- fases
    for k, f in enumerate(sorted({j["fase"] for j in jogos} | {e["fase"] for e in etapas}, key=lambda f: ORDEM_FASES.get(f, 50)), 1):
        es = [e for e in etapas if e["fase"] == f]
        if f == "Desempate":
            d = {"tipo": "mata_mata", "num_grupos": None, "formato_serie": "jogo_unico",
                 "criterio": "jogo único; empate, prorrogação e novo jogo"}
        elif len(es) > 1 or (es and es[0]["grupo"]):
            d = {"tipo": "grupos", "num_grupos": len(es), "formato_serie": "pontos_corridos",
                 "criterio": CRIT_TXT[es[0].get("criterio", "saldo")]}
        else:
            d = {"tipo": "liga", "num_grupos": None, "formato_serie": "pontos_corridos",
                 "criterio": CRIT_TXT[(es[0] if es else {}).get("criterio", "saldo")]}
        tab["fases"].append({"temporada": t, "ordem": k, "fase": f, **d})
    # ---- edição
    limite = {c: a for c, a in ajuste_final.items() if a}
    obs_ed = [x for x in (
        "pontuação 3-2-1 (vitória 3, empate 2, derrota 1; RSSSF: \"3-2-1 point system\")" if pts == (3, 2, 1) else "",
        "empate decidido nos pênaltis: 1 ponto para o vencedor da disputa e nenhum para o perdedor (em ajuste_pontos; "
        "RSSSF: \"Drawn matches were decided by penalty shoot-outs\")" if t in PENALTIS else "",
        (f"limite de {LIMITE_EMPATES[t]} empates por clube (os empates além dele não dão ponto): "
         + "; ".join(f"{c} {v:+d}" for c, v in sorted(limite.items())) + " (Wikipédia, adjust_points; RSSSF)")
        if t in LIMITE_EMPATES and limite else "",
        OBS_EDICAO.get(t, ""),
    ) if x]
    tab["edicoes"].append({
        "temporada": t, "ano_inicio": ano_inicio(t), "ano_fim": ano_fim(t), "nome_oficial": nome_oficial(t),
        "num_clubes": len(ordem), "pontos_vitoria": pts[0], "pontos_empate": pts[1] if pts[1] != 1 else None,
        "pontos_derrota": pts[2] if pts[2] else None, "formato": FORMATO.get(t) or formato_de(t, etapas, jogos),
        "campeao": clubes.exibicao(campeao) if campeao else None,
        "vice": clubes.exibicao(ordem[1]) if len(ordem) > 1 else None, "co_campeao": None,
        "fontes": "RSSSF + Wikipédia" + (" + ogol" if any(j["fonte_id"] for j in jogos) else ""),
        "observacao": "; ".join(obs_ed) or None, "oficial": None})
    n_esp = sum(esperados(e) for e in etapas) + sum(1 for j in jogos if j["fase"] == "Desempate")
    n_esp += sum(1 for j in jogos if j["especial"] == "n/p")
    tab["conferencia"].append({"temporada": t, "jogos": len(jogos), "jogos_esperados": n_esp,
                               "tabelas_conferidas": conferidas, "tabelas_divergentes": divergentes, "gols": gols_ano,
                               "gols_com_autor": autor_ano,
                               "observacao": f"campeão {clubes.exibicao(campeao) if campeao else '—'}; lista da RSSSF: "
                                             f"{campeao_rs or '—'}"})
    print(f"{t}: {len(jogos)} jogos ({sum(1 for j in jogos if j['data'])} com data, {sum(1 for j in jogos if j['hora'])} com hora), "
          f"{len(ordem)} clubes, tabelas {conferidas} ok / {divergentes} div, autores {autor_ano}/{gols_ano}, campeão {campeao}",
          flush=True)
    return (t, len(ordem), len(jogos), gols_ano, autor_ano, conferidas, divergentes, clubes.exibicao(campeao) if campeao else "—",
            "; ".join(f"{c} {v:+d}" for c, v in sorted(limite.items())))


FORMATO: dict[str, str] = {
    "1936 primavera": "turno único com 7 clubes (o Grupo A da primavera, maio a julho de 1936); sem rebaixamento",
    "1936 outono": "turno único com 8 clubes (o Grupo A do outono, setembro e outubro de 1936)",
    "1938": "turno único com 26 clubes",
    "1952": "turno único com 14 clubes, quase todos os jogos em Moscou",
    "1976 primavera": "turno único com 16 clubes (a primavera de 1976); sem rebaixamento",
    "1976 outono": "turno único com 16 clubes (o outono de 1976)",
}
OBS_EDICAO: dict[str, str] = {
    "1936 primavera": "a 1ª das duas temporadas de 1936; a RSSSF conta os dois títulos (1936-1 e 1936-2)",
    "1936 outono": "a 2ª das duas temporadas de 1936",
    "1952": "o CDSA (o CSKA) saiu depois de 3 jogos e foi dissolvido depois da Olimpíada de 1952; os jogos dele foram "
            "anulados (n/p, pela Wikipédia ru; a RSSSF e a Wikipédia en não os listam)",
    "1953": "o MVO saiu depois de 6 jogos; os jogos dele foram anulados (n/p, pela Wikipédia ru; a RSSSF e a Wikipédia en "
            "não os listam)",
    "1964": "Dinamo Tbilisi e Torpedo Moscou empataram em pontos no 1º lugar e decidiram o título num jogo extra em Tashkent "
            "(4-1 na prorrogação, 18/11); Torpedo Kutaisi e Volga Gorky decidiram a permanência noutro jogo extra (4-2, "
            "22/11), os dois na fase \"Desempate\"",
    "1970": "CSKA e Dinamo Moscou empataram em pontos no 1º lugar: 0-0 no jogo extra de 05/12 e 4-3 para o CSKA no de 06/12, "
            "em Tashkent (fase \"Desempate\")",
    "1976 primavera": "a 1ª das duas temporadas de 1976 (a primavera, de abril a junho, sem rebaixamento); a RSSSF conta os "
                      "dois títulos",
    "1976 outono": "a 2ª das duas temporadas de 1976; o ogol não tem os jogos (fica a RSSSF com a Wikipédia)",
    "1990": "Dinamo Tbilisi e Guria saíram antes do início para o campeonato da Geórgia; o Žalgiris saiu depois de 1 jogo, "
            "anulado (n/p)",
    "1991": "a última temporada: a URSS acabou em dezembro de 1991",
}


def formato_de(t: str, etapas: list[dict], jogos: list[dict]) -> str:
    if t in DUAS_FASES:
        g1 = [e for e in etapas if e["fase"] == "Primeira fase"]
        g2 = [e for e in etapas if e["fase"] == "Segunda fase"]
        return (f"duas fases: a 1ª em {len(g1)} grupos de {'/'.join(str(len(e['clubes'])) for e in g1)} clubes (turno e "
                f"returno); a 2ª em {len(g2)} grupos de colocação ({', '.join(e['grupo'] for e in g2)} lugar)")
    n = len(etapas[0]["clubes"]) if etapas else 0
    txt = f"pontos corridos com {n} clubes (turno e returno)"
    if any(j["fase"] == "Desempate" for j in jogos):
        txt += "; jogos de desempate"
    return txt


# ------------------------------------------------------------------ artilheiros
TOPS_ROTULO = {"1936(sp)": "1936 primavera", "1936(f)": "1936 outono", "1976(sp)": "1976 primavera", "1976(f)": "1976 outono"}
TOPS_CLUBE = {"Dinamo Moskva": "Dynamo Moscow", "Dinamo Kiev": "Dynamo Kyiv", "Dinamo Tbilisi": "Dinamo Tbilisi",
              "Dinamo Minsk": "Dinamo Minsk", "Kryliya Sovetov Kuibyshev": "Krylia Sovetov Samara",
              "Trudovye Rezervy Leningrad": "Trudovyye Rezervy Leningrad", "Pakhtakor Tashkent": "Pakhtakor",
              "Ararat Erevan": "Ararat Yerevan", "Dnepr Dneproptrovsk": "Dnipro"}


def artilheiros(ocorr, tab) -> list[dict]:
    """Os artilheiros com 2 fontes que se conferem (D-75: o mesmo sobrenome e os mesmos gols): a lista da RSSSF
    (ussrtops.html: "1937     Vasilii Smirnov         Dinamo Moskva", os empatados em linhas seguidas e os gols só na última;
    leitor comum artilheiros_rsssf, que não perde os nomes longos: URS1-004), a tabela de medalhistas da Wikipédia ru
    (artilheiros_ru) e a caixa da página da temporada na Wikipédia en (artilheiros_en). O jogador que só uma fonte dá fica
    de fora, com a ocorrência (URS1-005: 1938)."""
    txt = rsssf_urs.texto(DADOS / "rsssf" / "ussrtops.html")
    rs = defaultdict(list)
    for x in artilheiros_rsssf.ler(txt, inicio="=====", fim="------------------"):
        t = TOPS_ROTULO.get(x["rotulo"], x["rotulo"])
        if t in TEMPORADAS:
            rs[t].append(x)
    ru = artilheiros_ru()
    res = []
    for t in TEMPORADAS:
        en = artilheiros_en(t)
        r_ru = ru.get(t, [])
        usados = set()
        txt_ru = "; ".join(f"{n} {g}" for n, g in r_ru) or "nada"
        txt_en = "; ".join(f"{n} {g}" for n, _, g in en) or "nada"
        for x in rs.get(t, []):
            c = TOPS_CLUBE.get(x["clube"]) or clubes.esd(x["clube"], t)
            if c is None:
                ocorr[t].append(f"artilheiro com o clube sem cadastro na lista da RSSSF: {x['jogador']} ({x['clube']})")
            k = next((i for i, (n, g) in enumerate(r_ru) if i not in usados and g == x["gols"] and
                      mesmo_jogador(n, x["jogador"])), None)
            if k is not None:
                usados.add(k)
                fonte = "RSSSF (tablesu/ussrtops.html) + Wikipédia ru (tabela de medalhistas)"
            elif any(g == x["gols"] and mesmo_jogador(n, x["jogador"]) for n, _, g in en):
                fonte = "RSSSF (tablesu/ussrtops.html) + Wikipédia en (página da temporada)"
            else:
                ocorr[t].append(f"artilheiro só da RSSSF, fora (D-75: só com 2 fontes): {x['jogador']} ({x['clube']}) "
                                f"{x['gols']}; a Wikipédia ru dá {txt_ru}; a Wikipédia en, {txt_en}")
                continue
            res.append({"temporada": t, "jogador": x["jogador"], "clube": clubes.exibicao(c) if c else None,
                        "gols": x["gols"], "fonte": fonte})
        for i, (n, g) in enumerate(r_ru):
            if i in usados:
                continue
            y = next((y for y in en if y[2] == g and mesmo_jogador(y[0], n)), None)
            if y and y[1]:
                res.append({"temporada": t, "jogador": n, "clube": clubes.exibicao(y[1]), "gols": g,
                            "fonte": f"Wikipédia ru (tabela de medalhistas) + Wikipédia en ({wiki_titulo(t)})"})
                ocorr[t].append(f"artilheiro pela Wikipédia ru e pela en (D-75): {n} ({y[1]}) {g}"
                                + (f", que a en escreve {y[0]}" if y[0] != n else "") + "; a RSSSF dá "
                                + ("; ".join(f"{x['jogador']} ({x['clube']}) {x['gols']}" for x in rs.get(t, [])) or "nada"))
            else:
                ocorr[t].append(f"artilheiro só da Wikipédia ru, fora (D-75: só com 2 fontes): {n} {g}")
    return res


# ------------------------------------------------------------------ relatório
def relatorio(linhas, ocorr, tab, criterios) -> None:
    jogos = len(tab["partidas"])
    gols = sum(int(x["gols_mandante"] or 0) + int(x["gols_visitante"] or 0) for x in tab["partidas"])
    com_data = sum(1 for x in tab["partidas"] if x["data"])
    com_hora = sum(1 for x in tab["partidas"] if x["hora"])
    com_rodada = sum(1 for x in tab["partidas"] if x["rodada"])
    com_pub = sum(1 for x in tab["partidas"] if x["publico"])
    autores = len(tab["gols"])
    out = [
        "# Campeonato Soviético — coleta de dados", "",
        "Gerado por `python coleta/urs-1/importar.py`. Pacote em `data/coleta/urs-1/pacote/`.", "",
        f"**Edições:** {len(linhas)}, de 1936 a 1991 (escopo A e identidade 1, Guilherme, 23/12/2026): os 54 títulos "
        "\"National First Division\" da lista de campeões da RSSSF (1936 primavera, 1936 outono, 1937 a 1940, 1945 a 1975, "
        "1976 primavera, 1976 outono e 1977 a 1991), com todas as fases da 1ª divisão (as duas fases de 1960, 1961, 1962 e "
        "1969; os desempates pelo título de 1964 e 1970 e o de permanência de 1964, na fase \"Desempate\"). Ficam de fora o "
        "1941 (abandonado pela guerra, \"unofficial\" na RSSSF), 1942 a 1944 (não jogados), os torneios de seleções de 1922 "
        "a 1935, as barragens com a 1ª Liga (1960, 1961, 1985 e 1990), as divisões de baixo e a Copa.", "",
        f"**Total:** {jogos} jogos ({com_data} com data, {com_rodada} com rodada, {com_hora} com hora, {com_pub} com público), "
        f"{gols} gols ({autores} com autor), {len(tab['clubes'])} clubes.", "",
        hora_texto(tab), "",
        "**Fontes:**",
        "- RSSSF: a página de cada temporada (tabless/su36.html a su91.html; cp1252 até 1977 e UTF-16 desde 1978), só a "
        "seção da 1ª divisão (\"First Level\"), jogo a jogo, com a rodada, o dia e o mês (o ano vem da temporada), os "
        "autores dos gols com o minuto e o público, e as tabelas (leitor `coleta/urs-1/rsssf_urs.py`); a lista de "
        "campeões (tablesu/ussrchamp.html) e a de artilheiros (tablesu/ussrtops.html).",
        "- Wikipédia (en): a tabela e a matriz de resultados de cada temporada (\"1936 Soviet Top League\" a \"1991 Soviet "
        "Top League\"), com o limite de empates em adjust_points e os links dos clubes (identidade).",
        "- Wikipédia (ru), a 3ª fonte (parecer da revisão de 26/12/2026): a tabela de 1980 (a ordem do 8º ao 10º, com a "
        "RSSSF), a tabela de medalhistas (\"Чемпионат СССР по футболу\": o 2º artilheiro de cada temporada, D-75), os jogos "
        "anulados de 1952 e 1953 e as listas de jogos de 1970 a 1991 (as datas em que concorda com o ogol contra a RSSSF); "
        "as páginas em `data/coleta/urs-1/wikipedia_ru/` (cópia das que a revisão URS1 baixou em 25/12/2026).",
        "- ogol (\"liga-sovietica/1539\"): o calendário de 1970 a 1991 (a 3ª fonte: a hora, passada para a hora local, e o código "
        "do jogo; a data e o placar conferidos com a RSSSF). As edições de 1936 a 1969 estão vazias e a de 1976 só tem a "
        "primavera. A ESPN e o football-data não têm a liga.", "",
        "**Regras:** cada tabela publicada (a da Wikipédia e a da RSSSF, casadas pelo nome e pelos números) é comparada com "
        "a tabela calculada dos jogos. Placar da RSSSF diferente da matriz da Wikipédia: fica o da matriz só quando fecha "
        "melhor com as tabelas, e as trocas só ficam se melhoram a fase inteira (trava do isr-1). Data: a da RSSSF; de 1970 a "
        "1991, a do ogol e da Wikipédia ru quando as duas concordam contra ela (2 fontes contra 1). Ordem: a da tabela da "
        "Wikipédia en; quando ela e a RSSSF divergem, a da dupla que concorda com a Wikipédia ru (só 1980). Artilheiros: "
        "só com 2 fontes que se conferem (D-75: RSSSF, Wikipédia ru e en). Rebaixado = clube que não "
        "está na temporada seguinte, depois de buscar o motivo (D-18; conferido em 26/12/2026 com a linha tracejada e a "
        "marca \"Relegated\" da RSSSF: todos os rebaixados estão na zona de queda ou perderam o desempate); em 1940 (antes da guerra) e 1991 (a última), pela "
        "marca das tabelas. Pontos: 3-2-1 em 1936 e 1937; 2-1-0 depois; em 1973, o empate vale 0 e o vencedor dos pênaltis "
        "ganha 1 (em ajuste_pontos); de 1978 a 1988, o limite de empates (8 em 1978 e 1979, 10 depois) tira o ponto dos "
        "empates além do limite (ajuste_pontos negativo, pelo adjust_points da Wikipédia, conferido com os pontos da RSSSF; "
        "na classificação rodada a rodada, o desconto entra a partir do empate além do limite). Desistentes no meio da "
        "temporada (1940, 1952, 1953, 1990): os jogos anulados ficam como n/p, fora das tabelas, quando as fontes os "
        "trazem. Temporadas com duas fases: a ordem pelos grupos de colocação da 2ª fase (D-02), com os números da 2ª fase "
        "como as tabelas publicadas os contam (D-74 A). Critério de desempate: o que reproduz a ordem publicada ("
        + ", ".join(f"{CRIT_NOME[k]} em {v}" for k, v in sorted(criterios.items())) + " fases).", "",
        "| Temporada | Clubes | Jogos | Gols | Gols c/ autor | Tabelas ok / div. | Campeão | Limite de empates |",
        "|---|---|---|---|---|---|---|---|",
    ]
    for t, n, j, g, au, ok, dv, camp, lim in linhas:
        out.append(f"| {t} | {n} | {j} | {g} | {au} | {ok} / {dv} | {camp} | {lim or '—'} |")
    out += ["", "## Conferência e ocorrências, temporada a temporada", ""]
    for t, *_ in linhas:
        out += [f"### {t}", ""] + [f"- {o}" for o in ocorr.get(t, []) or ["sem ocorrências"]] + [""]
    out += [
        "## Identidade dos clubes", "",
        "- Cadastro em `coleta/comum-europa/clubes_urs.py` (identidade 1, Guilherme, 23/12/2026): um clube por artigo da "
        "Wikipédia (em inglês), seguindo os redirecionamentos de 23/12/2026 (`data/coleta/urs-1/wikipedia/"
        "_redirecionamentos.json`), com o país de hoje. As chaves dos clubes que já estão noutros cadastros (rus, ukr, geo, "
        "blr, arm, aze, kaz, mda, ltu, lva, est; uzb e tjk do agente da Ásia) são as de lá.",
        "- Pelos redirecionamentos: CDKA, CDSA, CSK MO e CSKA; Stalinets e Zenit Leningrad (o Zenit); Krasnaya Zarya e "
        "Elektrik Leningrad (o Elektrosila, à parte do Zenit); Traktor e Torpedo Stalingrad (o Rotor); Krylya Sovetov e "
        "Zenit Kuibyshev (o Krylia Sovetov Samara); SKVO e SKA Rostov; Stakhanovets e Shakhtyor Stalino (o Shakhtar); "
        "Avangard e Metallist Kharkov (o Metalist); Dinamo, Spartak e Belarus Minsk (o Dinamo Minsk); Dinamo e Spartak "
        "Yerevan (o Ararat); Burevestnik, Moldova e Nistru Kishinev (o Zimbru); Spartak e Žalgiris Vilnius; Neftyanik e "
        "Neftchi Baku (o Neftçi); Dinamo Kirovabad (o Kəpəz); Temp Baku (o Stroitel Baku).",
        "- Links vermelhos, pelo nome do link: Admiralteyets Leningrad, Trudovyye Rezervy Leningrad, Burevestnik Moscow, "
        "Pishchevik Moscow, Stalinets Moscow, Dynamo Rostov-on-Don, ODO Sverdlovsk, VMS Moscow e Krylia Sovetov Moscow (dois "
        "links vermelhos de grafias diferentes, um time só); o MVO (sem link) é \"MVO Moscow\".",
        "- Refundação = outro clube (D-230, 26/12/2026): o Volga de Gorky de 1964 (clube de 1963, dissolvido em 1984) é "
        "\"Volga Gorky\", à parte do Volga Nizhny Novgorod do rus-1 (o clube de 1998); o Spartak Tbilisi de 1950 e 1951 "
        "(clube de 1946) é \"Spartak Tbilisi (1946)\", à parte do Spartaki Tbilisi do geo-1 (o de 2002). O Dinamo Odessa de "
        "1938 e 1939 fica à parte do Chornomorets (D-236 A). O Torpedo de Gorky é \"Torpedo Nizhny Novgorod\" (URS1-007).",
        "- Nomes de época (D-03): o nome da tabela de cada temporada (a da Wikipédia en; sem ela, a da RSSSF), pela regra "
        "comum `epocas.py`, mais o CDKA, o CDSA e o CSK MO do CSKA (`EPOCAS_FORCAR`), no `nomes_fonte` como \"epoca:\".",
        "- O Pamir Dushanbe fica com a chave do tjk-1 (o Pamir de 1992 a 1995, que o agente da Ásia separa do CSKA Pamir), "
        "embora o link da Wikipédia leve ao artigo do CSKA Pamir.",
        "- Nas páginas da RSSSF, os nomes das tabelas pelo cadastro (`ALIAS`) e os nomes curtos das rodadas entre os clubes "
        "da temporada (`Nomes` no importador); no ogol, pelo código (`OGOL`).",
        "- Os nomes de cada fonte, com as temporadas, estão em `nomes_fonte` do `clubes.csv`.", "",
        "## O que não deu para coletar", "",
        "- **Hora:** só de 1970 a 1990 (menos o outono de 1976 e 1980, que o ogol dá sem hora; 1991 também vem sem hora), "
        "pelo ogol, na hora local de cada cidade; de 1986 a 1988 quase todos os jogos estão sem hora no ogol.",
        "- **Público:** o da RSSSF, que falta em várias temporadas dos anos 1940 a 1962.",
        "- **Autores dos gols:** os da RSSSF, quando o número de autores fecha com o placar; sem cartões e árbitros.",
        "- **Jogos dos desistentes de 1952 (CDSA) e 1953 (MVO):** só a Wikipédia ru os lista (data, mandante e placar de "
        "campo); entram como n/p, sem rodada.",
    ]
    RELATORIO.parent.mkdir(parents=True, exist_ok=True)
    RELATORIO.write_text("\n".join(out) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
