"""Monta o pacote do campeonato lituano (ltu-1), 1922 a 2026, e o relatório docs/coleta/ltu-1.md.

Escopo (Guilherme, 23/12/2026, opção A e identidade 1): ver coleta/ltu-1/edicoes.py. Cinco partes:
  1922-1938/39   antes da guerra: as tabelas finais (litohist.html da RSSSF, conferidas com as da Wikipédia) e os placares
                 das finais, dos desempates e dos jogos regionais sem tabela, sem datas (montar_antigas, no fim deste
                 arquivo);
  1990           a tabela da Aukščiausioji lyga (1ª fase) e o mata-mata de 8 pelo título, com datas, autores dos gols e
                 árbitros da Wikipédia em lituano (montar_1990, no fim deste arquivo);
  1991-2004      a matriz de resultados da Wikipédia (en), com a rodada e a data da RSSSF quando ela tem os jogos rodada a
                 rodada (1991, 1991/92, 1995/96, 1996/97, 1997/98 a 2004); o mata-mata de 1991 e o jogo extra de 1994/95,
                 pela RSSSF;
  2005-2026      o calendário do ogol (data, hora e rodada), conferido com a matriz da Wikipédia; 2007 sem rodada no ogol
                 (a rodada vem da RSSSF).
As trocas pela matriz só ficam quando melhoram a conferência da temporada inteira (trava do isr-1).
Tabelas publicadas: Wikipédia (ordem oficial, punições) e RSSSF (a página de cada temporada e a litohist.html), casadas pelo
nome e pelos números. Campeões: RSSSF (litochamp.html); artilheiros: RSSSF (litotops.html). Autores dos gols: RSSSF, nas
rodadas da página da temporada (2004, 2006, o começo de 2007, 2022 e 2026; rsssf_autores.py, na pasta do lva-1). Sem a
ESPN e sem o football-data (não têm a liga lituana).

Pontos: 2-1-0 até 1994/95; 3-1-0 desde 1995/96.

Uso: python coleta/ltu-1/importar.py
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
import clubes_ltu as clubes  # noqa: E402
import casar_tabela  # noqa: E402
import notas_wiki  # noqa: E402
import wiki_gre  # noqa: E402
sys.path.append(str(AQUI.parent / "lva-1"))   # o leitor dos autores dos gols da RSSSF (coleta/lva-1/rsssf_autores.py), no fim da busca
import rsssf_autores  # noqa: E402
import intervalos  # noqa: E402  (D-246: a nota padrão do dia incerto, 26/12/2026)
from edicoes import (DADOS, ENTREGUERRAS, GRUPOS, INTERROMPIDA, MODERNAS, OGOL_DESDE, RAIZ, TEMPORADAS,  # noqa: E402
                     ano_fim, ano_inicio, nome_oficial, outono_primavera, rsssf_nome, rsssf_url, wiki_titulo)
from pacote import gravar  # noqa: E402
from wiki_tabela import _fecha, _num, limpar  # noqa: E402
from wiki_tabela import resultados as wiki_resultados  # noqa: E402
from wiki_tabela import tabelas as wiki_tabelas  # noqa: E402


PACOTE = DADOS / "pacote"
RELATORIO = RAIZ / "docs" / "coleta" / "ltu-1.md"
OSLO = ZoneInfo("Europe/Vilnius")   # fuso dos jogos (o nome vem do importador do nor-1)
LONDRES = ZoneInfo("Europe/London")
DOIS, TRES = (2, 1, 0), (3, 1, 0)
PENALTIS: set = set()
PROXIMA = "2027"   # a temporada depois da última do escopo (o ogol ainda não tem: os rebaixados de 2026 pela marca)
FINAL_GRUPOS: set = set()
METADE: set = set()
PLAYOFF_EUROPA: set = set()
# jogo do ogol numa fase à parte: (temporada, código da fase) -> fase
DESEMPATE_OGOL: dict[tuple, str] = {}

ORDEM_FASES = {"Liga": 0, "Fase regular": 0, "Primeira fase": 0, "Fase regional": 0, "Grupo A": 1, "Grupo B": 2,
               "Grupo do título": 4, "Grupo intermediário": 5, "Grupo de rebaixamento": 6, "Desempate": 7,
               "Final regional": 7, "Oitavas de final": 8, "Quartas de final": 8, "Semifinal": 9,
               "Disputa do 3º lugar": 10, "Final": 11, "Torneio final": 11, "Desempate da final": 12}
# jogo do ogol com data ou placar errados, pelo código: id -> (data, gols, gols, motivo)
_EKR08 = ("o ogol tem o Ekranas 2-1 FBK Kaunas duas vezes (10/09/2008, 17ª rodada, e 05/11/2008, 26ª) e não tem o FBK Kaunas "
          "2-0 Ekranas; a RSSSF (lito08.html) dá a 17ª rodada em 05/11 (Ekranas 2-1 Kaunas) e a 26ª em 02/11 (Kaunas 2-0 "
          "Ekranas), como a matriz da Wikipédia, e as tabelas fecham assim: o jogo de 10/09 é o FBK 2-0 Ekranas de 02/11")
CORRIGE_OGOL: dict[str, tuple] = {
    "348783": ("2008-11-02", 2, 0, _EKR08),
    "5972959": ("2018-07-01", 0, 3, "o ogol dá Kauno Žalgiris 1-0 Sūduva (14ª rodada); a RSSSF (lito2018.html) e a matriz da "
                                    "Wikipédia dão 0-3, e as duas tabelas fecham com ele"),
    "4910406": ("2016-10-16", 0, 1, "o ogol dá Atlantas 0-0 Riteriai na 28ª rodada, em 21/10/2016, a data e o placar do jogo "
                                    "do grupo do título (que ele não tem); a RSSSF (lito2016.html) dá a 28ª em 16/10 (Atlantas "
                                    "0-1 Trakai) e o 0-0 em 21/10, na 1ª rodada do grupo do título, como a matriz da "
                                    "Wikipédia"),
    "2764376": ("2013-05-04", 2, 2, "o ogol troca as datas dos dois Atlantas x Sūduva do 1º turno; a RSSSF (lito2013.html) dá o "
                                    "2-2 da 10ª rodada em 04/05/2013 e o Sūduva 0-1 Atlantas da 1ª em 09/03"),
    "2764340": ("2013-03-09", 0, 1, "o ogol troca as datas dos dois Atlantas x Sūduva do 1º turno; a RSSSF (lito2013.html) dá o "
                                    "Sūduva 0-1 Atlantas da 1ª rodada em 09/03/2013 e o 2-2 da 10ª em 04/05"),
    "2764386": ("2013-05-12", 1, 1, "o ogol troca as datas dos dois Šiauliai x Žalgiris do 1º turno; a RSSSF (lito2013.html) dá "
                                    "o 1-1 da 12ª rodada em 12/05/2013 e o Žalgiris 1-0 Šiauliai da 3ª em 16/03"),
    "2764347": ("2013-03-16", 1, 0, "o ogol troca as datas dos dois Šiauliai x Žalgiris do 1º turno; a RSSSF (lito2013.html) dá "
                                    "o Žalgiris 1-0 Šiauliai da 3ª rodada em 16/03/2013 e o 1-1 da 12ª em 12/05"),
    "1214316": ("2010-08-18", 4, 0, "o ogol dá ao Sūduva 4-0 FC Klaipėda da 22ª rodada a data do 7-0 da 23ª (22/08/2010, os "
                                    "dois clubes no mesmo dia); a RSSSF (lito2010.html) dá 18/08"),
}
# jogo que o ogol dá como adiado ("ADI"), sem placar, mas que foi jogado no dia: id -> (gols, gols, motivo)
PLACAR_ADI_OGOL: dict[str, tuple[int, int, str]] = {}
# mando e placar do ogol trocados: id -> (mandante, visitante, gols, gols, motivo)
_MANDO = "o ogol dá {}; a RSSSF ({}) e a matriz da Wikipédia dão {}, e as tabelas fecham assim"
CORRIGE_MANDO: dict[str, tuple] = {
    "348783": ("FBK Kaunas", "Ekranas", 2, 0, _EKR08),
    "803567": ("Tauras Tauragė", "Banga Gargždai", 1, 0, _MANDO.format("Banga 0-0 Tauras (25/10/2009, 27ª rodada)",
                                                                       "lito09.html", "Tauras 1-0 Banga")),
    "10099226": ("Panevėžys", "Hegelmann", 0, 1, _MANDO.format("Hegelmann 2-2 Panevėžys (04/07/2024, 22ª rodada)",
                                                               "lito2024.html", "Panevėžys 0-1 Hegelmann")),
    "5972985": ("Palanga", "Atlantas", 2, 0, _MANDO.format("Atlantas 0-2 Palanga (11/08/2018, 21ª rodada)", "lito2018.html",
                                                           "Palanga 2-0 Atlantas")),
    "4426730": ("Kruoja Pakruojis", "Stumbras", 0, 3, _MANDO.format("Stumbras x Kruoja, sem placar (\"DA\", 16/09/2015, 27ª "
                                                                    "rodada)", "lito2015.html", "Kruoja 0-3 Stumbras, W.O. "
                                                                    "(\"walkover\" na matriz)")),
}
# jogo do ogol cujo mando a matriz da Wikipédia inverte, mas que outra fonte confirma (fica o do ogol): id -> motivo
MANDO_OGOL_CERTO: dict[str, str] = {}
# jogo do ogol cujo placar a matriz da Wikipédia muda, mas que a RSSSF confirma (fica o do ogol): id -> motivo
PLACAR_OGOL_CERTO: dict[str, str] = {}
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
    "348783": (26, _EKR08),
    "348818": (17, "o ogol dá a 26ª; a RSSSF (lito08.html) dá o Ekranas 2-1 Kaunas de 05/11/2008 na 17ª rodada (adiada)"),
}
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
# nome da lista de campeões da RSSSF que o cadastro não reconhece sozinho -> chave
CAMPEAO_RSSSF: dict[str, str] = {"Žalgiris Vilnius": "Žalgiris", "Ekranas Panevėžys": "Ekranas", "FBK Kaunas": "FBK Kaunas",
                                 "Žalgiris Kaunas": "FBK Kaunas", "Kareda Šiauliai": "Kareda Kaunas",
                                 "Sūduva Marijampolė": "Sūduva", "FK Panevėžys": "Panevėžys",
                                 "Kauno Žalgiris": "Kauno Žalgiris", "Inkaras Kaunas": "Inkaras Kaunas",
                                 "ROMAR Mažeikiai": "ROMAR Mažeikiai", "Sirijus Klaipėda": "Sirijus Klaipėda"}
# (temporada, mandante, visitante, data) -> (gols, gols, motivo): placar oficial de jogo decidido fora de campo
DECIDIDOS: dict[tuple, tuple] = {
    ("2015", "Kruoja Pakruojis", "Stumbras", "2015-09-16"): (0, 3, "W.O. (\"walkover\" na matriz da Wikipédia; RSSSF, "
                                                                   "lito2015.html: \"Kruoja 0-3 Stumbras\", 27ª rodada); o "
                                                                   "ogol dá o jogo com o mando invertido e sem placar (\"DA\")"),
}
# clube que não está na temporada seguinte sem ter caído em campo (D-18; regra HUN1-004): o motivo e a fonte
_FAZENDA = ("rebaixado porque os times-satélite (farm clubs) não podiam mais jogar a 1ª divisão (RSSSF, {}: \"{}\"); a "
            "regra não é queda em campo (D-18)")
NAO_REBAIXADOS: dict[tuple, str] = {
    ("1991", "Vilija Kaunas"): ("fundiu-se com o Banga Kaunas (o FBK Kaunas) no verão de 1991 (Wikipédia, artigo do FBK "
                                "Kaunas: \"Banga Kaunas was merged with FK Vilija Kaunas in the summer of 1991\")"),
    ("1991/92", "Mažeikiai"): ("jogou 1992/93 com o nome de ROMAR Mažeikiai (RSSSF, lito92.html: \"Atmosfera -> Yovaras -> "
                               "FK -> Romar Mazeikiai\"); o ROMAR tem artigo próprio na Wikipédia e fica separado "
                               "(identidade 1), mas não houve queda"),
    ("1995/96", "Žalgiris-2 Vilnius"): ("ganhou a barragem pela vaga no grupo A de 1996/97 (RSSSF, lito96.html: \"To Group A: "
                                        "Zalgiris 2 Vilnius - Banga Gargzdai 1-1 2-1\") e o jogou como Žalgiris-Volmeta (a "
                                        "RSSSF de 1996/97 chama o clube de \"Zalgiris 2 Vilnius\" nas primeiras rodadas); "
                                        "na Wikipédia, os dois nomes são links vermelhos diferentes (identidade 1)"),
    ("1996/97", "Žalgiris-Volmeta Vilnius"): ("jogou 1997/98 com o nome de Geležinis Vilkas (RSSSF, lito97.html: "
                                              "\"Zalgiris-Volmeta Vilnius renamed Gelezinis Vilkas Vilnius\"), que a "
                                              "Wikipédia liga ao artigo FK Geležinis Vilkas (identidade 1): não caiu"),
    ("1997/98", "Geležinis Vilkas"): ("jogou 1998/99 e passou a se chamar Žalgiris-2 na pausa de inverno (RSSSF, lito99.html: "
                                      "\"Gelezinis Vilkas Vilnius -> Zalgiris-2 Vilnius\"); a Wikipédia de 1998/99 só tem o "
                                      "Žalgiris-2 (identidade 1): não caiu"),
    ("1998/99", "Žalgiris-2 Vilnius"): _FAZENDA.format("lito99.html", "Zalgiris-2 Vilnius and Kauno Jegeriai Kaunas are "
                                                                     "relegated because next season farm clubs are not "
                                                                     "allowed to play in the 1st division"),
    ("1998/99", "Kauno Jėgeriai"): _FAZENDA.format("lito99.html", "Zalgiris-2 Vilnius and Kauno Jegeriai Kaunas are "
                                                                 "relegated because next season farm clubs are not allowed "
                                                                 "to play in the 1st division"),
    ("1998/99", "Mastis Telšiai"): ("desistiu depois de 13 rodadas, e só os jogos do 1º turno contam (RSSSF, lito99.html: "
                                    "\"After 13 rounds, Mastis Telsiai withdrew; its first round matches count\"); a "
                                    "desistência não é queda em campo (D-18)"),
    ("1998/99", "Lokomotyvas Vilnius"): ("ganhou a barragem com o Lietava Jonava (RSSSF, lito99.html: 3-0 e 5-1) e jogou 1999 "
                                         "com o nome de Ardena Vilnius (lito99b.html: \"After 3rd Round Lokomotyvas Vilnius "
                                         "change name to Ardena Vilnius\"), que a Wikipédia liga ao KS Polonia Wilno "
                                         "(identidade 1); a nota da Wikipédia (\"later were withdrew from the league and "
                                         "dissolved\") contradiz a RSSSF: não caiu em campo"),
    ("2000", "Polonia Wilno"): ("ganhou a barragem para ficar na 1ª divisão (RSSSF, lito00.html: \"Inkaras and Polonija "
                                "remain at 1st level\"), mas foi excluído por ser time-satélite do Žalgiris (lito01.html: "
                                "\"Kareda Kaunas and Polonija Vilnius were not anymore eligible to play as being farm clubs "
                                "of FBK Kaunas and Zalgiris Vilnius\"); não caiu em campo (D-18)"),
    # (PE-29, decisão do Guilherme, 24/12/2026: o "Sakalas Šiauliai" de 2001 tem chave própria, e o Kareda deixa de estar
    # em 2001; até 23/12 ele "continuava" como o Sakalas e não precisava deste motivo)
    ("2000", "Kareda Kaunas"): ("foi excluído por ser time-satélite do FBK Kaunas (RSSSF, lito01.html: \"Kareda Kaunas and "
                                "Polonija Vilnius were not anymore eligible to play as being farm clubs of FBK Kaunas and "
                                "Zalgiris Vilnius\"); a exclusão não é queda em campo (D-18)"),
    # (item 1 do parecer de 26/12/2026, D-18: fora da zona e na liga do ano seguinte com outro nome não é queda)
    ("1931", "Freya Klaipėda"): ("3º de 7, fora da zona (o 7º, o Tauras, jogou a barragem e caiu: RSSSF, litohist.html, "
                                 "\"Promotion: Makabi Kaunas - Tauras Kaunas +:-\"): jogou a liga de 1932 como Freya VfR "
                                 "Klaipėda (RSSSF, litohist.html, tabela de 1932), que tem cadastro próprio"),
}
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
EXPLICACOES: dict[str, list[str]] = {
    "1927": ["na zona do interior de Klaipėda, a RSSSF dá em 3º o Natkiškių Sportverein e a Wikipédia (que a cita) o SV "
             "Juknaičiai, com os mesmos pontos: fica a RSSSF (as tabelas antigas vêm dela)"],
    "1932": ["a Wikipédia, que cita a RSSSF, dá ao Sveikata Kybartai 12-3 gols; a RSSSF dá 12-9, e os totais da tabela da "
             "RSSSF fecham (113 marcados e 113 sofridos): ficam os números da RSSSF"],
    "1992/93": ["no grupo de rebaixamento, a matriz da Wikipédia dá Neris 1-1 Kareda; as duas tabelas (a da Wikipédia e a da "
                "RSSSF, que concordam) fecham com uma vitória de 2-1 do Neris; sem 3ª fonte jogo a jogo (a RSSSF de 1992/93 só "
                "tem as tabelas), ficam os jogos da matriz, e os pontos da classificação são os oficiais (o ajuste fica em "
                "ajuste_pontos)",
                "a RSSSF dá ao FBK Kaunas (Banga) no grupo do título 12-5-10; a Wikipédia dá 11-5-11, que fecha com os jogos "
                "da matriz: ficam a matriz e a tabela da Wikipédia"],
    "1994/95": ["o Inkaras-Grifas e o Žalgiris acabaram empatados em 36 pontos, e o título saiu do jogo extra (2-0 para o "
                "Inkaras); a ordem oficial põe o Inkaras em 1º, à frente pelo jogo extra, não pelo saldo"],
    "1995/96": ["a reorganização de 1996/97 juntou na 1ª divisão os 8 clubes do grupo A (os do grupo do título de 1995/96, "
                "com o Žalgiris-2 depois da barragem com o Banga) e mandou os do grupo B, que a RSSSF trata como o 2º nível, "
                "para o \"I Lyga Group B\" (decisão do Guilherme, 23/12/2026): os clubes do grupo de rebaixamento de 1995/96 "
                "ficam como rebaixados (a Wikipédia só marca o Alsa e o JR Klaipėda/Sirijus, que caíram para a 3ª)"],
    "2000": ["a Wikipédia marca o Kareda e o Polonija como rebaixados: os dois foram excluídos por serem times-satélite do "
             "FBK Kaunas e do Žalgiris (RSSSF, lito01.html), o que não é queda em campo (D-18); o \"Sakalas Šiauliai\" de "
             "2001 a 2003 fica com chave própria, separado do FK Kareda (PE-29, decisão do Guilherme, 24/12/2026): o link "
             "redireciona para o FC Šiauliai, a nota do topo desse artigo o manda para o FK Kareda e a RSSSF diz que é o "
             "Klevas Šiauliai renomeado (\"Klevas (renamed Sakalas) Siauliai\")"],
    "2006": ["a Wikipédia marca o Šilutė como rebaixado (perdeu a barragem com o Interas nos pênaltis), mas ele ficou na 1ª "
             "divisão porque o Alytis Alytus, que tinha subido, desistiu (RSSSF, lito06.html: \"Šilutė remained at the top "
             "level\")"],
    "2016": ["a Wikipédia não marca rebaixado: o Kauno Žalgiris (8º) ficou porque o Šilas, que subiria, desistiu (RSSSF, "
             "lito2016.html)"],
}
# temporada interrompida (INTERROMPIDA, em edicoes.py): o que houve, para o formato da edição
INTERROMPIDA_TEXTO: dict[str, str] = {}
# temporada interrompida com o campeão declarado (o 1º da tabela): temporada -> o que diz a fonte
CAMPEAO_DECLARADO: dict[str, str] = {}
# derrota para os dois: temporada -> [(mandante, visitante, fase, motivo)]
DERROTA_DOIS: dict[str, list[tuple]] = {}
# jogo da matriz (antes do ogol) que valeu derrota para os dois: (temporada, mandante, visitante) -> motivo e fonte
MATRIZ_DOIS: dict[tuple, str] = {}
IGNORA_OGOL: dict[str, str] = {}
# resultado de mesa em que as tabelas contam os gols de campo: (temporada, mandante, visitante, data) -> (vencedor, gols
# de campo, gols de campo, motivo)
MESA: dict[tuple, tuple] = {}
EXCLUIDO: dict[str, tuple[str, str]] = {}

# nome da época (D-03): vai no nomes_fonte como "epoca:" e o painel o mostra nas telas de edição. O nome com que o clube
# aparece nas fontes das temporadas, quando é outro que o de hoje (os da identidade 1, no cadastro)
EPOCAS: dict[str, list[tuple[str, str, str]]] = {
    "FBK Kaunas": [("Banga Kaunas", "1991", "1992/93"), ("FK Kaunas", "1993/94", "1998/99"), ("Žalgiris Kaunas", "1999", "1999")],
    "Atlantas": [("Granitas Klaipėda", "1990", "1991/92"), ("Aras Klaipėda", "1992/93", "1995/96")],
    # (o Sakalas de antes da guerra e o de 2001 a 2003 têm chave própria, "Sakalas Šiauliai": PE-29, decisão do Guilherme,
    # 24/12/2026)
    "Kareda Kaunas": [("Sakalas Šiauliai", "1991", "1994/95"), ("Kareda-Sakalas Šiauliai", "1995/96", "1995/96"),
                      ("Kareda Šiauliai", "1996/97", "1999")],
    "Tauras Tauragė": [("Elektronas Tauragė", "1990", "1991/92"), ("Tauras-Karšuva Tauragė", "1992/93", "1993/94")],
    "Mažeikiai": [("Jovaras Mažeikiai", "1990", "1991/92")],
    "Dainava Alytus": [("Snaigė Alytus", "1991/92", "1992/93")],
    "Neris Vilnius": [("Lietuvos Makabi Vilnius", "1991/92", "1991/92")],
    "Sirijus Klaipėda": [("JR Klaipėda", "1995/96", "1995/96")],
    "Inkaras Kaunas": [("Inkaras-Grifas Kaunas", "1994/95", "1995/96"), ("Atletas-Inkaras Kaunas", "2000", "2000")],
    "Atletas Kaunas": [("LKKA ir Teledema Kaunas", "2009", "2009")],
    "Polonia Wilno": [("Ardena Vilnius", "1999", "1999"), ("Polonija Vilnius", "2000", "2000")],
    "Riteriai": [("Trakai", "2014", "2018")],
    "Kauno Žalgiris": [("Spyris Kaunas", "2015", "2015")],
    "Hegelmann": [("Hegelmann Litauen", "2021", "2021")],
    "Jonava": [("Lietava Jonava", "2016", "2016")],
    "FC Šiauliai": [("KFK Šiauliai", "2005", "2008")],
    "Kovas Kaunas": [("LFLS Šančiai", "1922", "1922")],
    "KSS Klaipėda": [("KSS Klaipėda/Telšiai", "1938/39", "1938/39")],
}

COMPETICAO = {
    "slug": "ltu-1", "nome": "Campeonato Lituano", "nome_curto": "Lituano", "tipo": "liga", "nivel": 1,
    "pais": "LTU", "pais_nome": "Lituânia", "regiao": None, "confederacao": "UEFA",
    "rotulo_painel": "Lituano", "menu_painel": "Lituânia · 1ª divisão",
    "do_painel": "do Campeonato Lituano", "o_painel": "o Campeonato Lituano",
    "observacao": "Os títulos da Lituânia independente: o campeonato de 1922 a 1938/39 e o de desde 1990 (A Lyga; Toplyga "
                  "desde 2026). Fora a guerra e a liga da RSS da Lituânia (1939/40-1989).",
}


def faixa(rotulos) -> str:
    a = sorted(rotulos, key=TEMPORADAS_ORDEM.get)
    return f"{a[0]}-{a[-1]}" if a[0] != a[-1] else a[0]


TEMPORADAS_ORDEM = {t: i for i, t in enumerate(TEMPORADAS + [PROXIMA])}
# as temporadas pela liga (matriz da Wikipédia ou ogol); antes da guerra e 1990 têm montagem própria
LIGA = [t for t in MODERNAS if t != "1990"]


SEM_PONTO_0A0: set = set()


def pontos(t: str) -> tuple:
    if t in SEM_PONTO_0A0:
        return (2, 1, 0, 30)
    return TRES if ano_inicio(t) >= 1995 else DOIS   # 3 pontos por vitória desde 1995/96 (winpoints=2 até 1994/95)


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
        if (t, (nome or "").strip()) in NOME_TEMPORADA:   # o time B ou o clube com o link de outro (1994-1996)
            return NOME_TEMPORADA[(t, nome.strip())][0]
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
        # (a seção que não é da 1ª divisão: o grupo B de 1996/97, FORA_TABELA)
        tb["fora"] = bool(t in FORA_TABELA and FORA_TABELA[t] in " / ".join(tb["caminho"] or []).lower())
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
        for j in jogos:   # jogo da matriz na coluna de outro clube, que a RSSSF corrige (1997)
            k = (t, j["m"], j["v"], j["gm"], j["gv"])
            if k in CORRIGE_PAR_MATRIZ:
                USADOS_MATRIZ.add(k)
                m2, v2, fonte = CORRIGE_PAR_MATRIZ[k]
                j["troca"] = "; ".join(x for x in (j.get("troca"), f"clubes de {fonte}; a matriz da Wikipédia (en) põe o "
                                                   f"{j['gm']}-{j['gv']} em {j['m']} x {j['v']}") if x)
                j["m"], j["v"] = m2, v2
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


def hora_ogol(t: str, lista: list) -> list:
    """A hora do ogol, que vem no horário de Brasília, na hora local (PE-T1, 24/12/2026; fuso.hora_local). A que
    cai depois da meia-noite, no dia seguinte, fica sem hora (como no rus-1): é a que o ogol dá ao jogo sem horário (da
    meia-noite às 4 da manhã na hora local; nenhum jogo começa nessa hora). A data fica 1 dia antes (a meia-noite da
    Europa do dia do jogo, vista de Brasília): data_hora_desconhecida a troca pela da RSSSF, quando ela confirma."""
    res, n, cedo = [], 0, 0
    for o in lista:
        if isinstance(o, dict) and o.get("hora"):
            # (só os jogos com placar entram na conta do aviso; os sem placar não vão para o pacote)
            jogado = o.get("gols_mandante") is not None and o.get("resultado") not in ("ADI", "ANU", "DA")
            if mudou_dia(o.get("data"), o["hora"], "ogol", "ltu-1"):
                n += jogado
                o = dict(o, hora=None, hora_desc=True)   # (a data pode estar 1 dia antes: data_hora_desconhecida)
            else:
                h = hora_local(o.get("data"), o["hora"], "ogol", "ltu-1")
                if h and h < "08:00":   # (antes das 8 da manhã: erro do ogol, como nos 5 de 2015/16 do gib-1)
                    cedo += jogado
                    h = None
                o = dict(o, hora=h)
        res.append(o)
    if n:
        OGOL_AVISOS[t].append(f"{n} jogo{'s' if n > 1 else ''} do ogol com a hora (de Brasília) depois da meia-noite na "
                              f"hora local, no dia seguinte (a hora que o ogol dá ao jogo sem horário): fica{'m' if n > 1 else ''} "
                              "sem hora; a data do ogol, que pode estar um dia antes, vai pela RSSSF quando ela confirma (abaixo)")
    if cedo:
        OGOL_AVISOS[t].append(f"{cedo} jogo{'s' if cedo > 1 else ''} do ogol com a hora antes das 8 da manhã na hora local "
                              f"(um erro do ogol): fica{'m' if cedo > 1 else ''} sem hora")
    return res


def carregar_ogol(t: str) -> list[dict]:
    res = []
    for o in hora_ogol(t, json.loads((DADOS / "ogol" / f"ltu1_{t}.json").read_text(encoding="utf-8"))):
        # "ANU" no ogol é o jogo decidido fora de campo (W.O., não jogado): fica no calendário, sem placar, e
        # ganha o da matriz da Wikipédia; menos as rodadas que não houve depois da interrupção de 2021/22 (19 a 30)
        if str(o["id"]) in PLACAR_ADI_OGOL:
            gm_, gv_, motivo_ = PLACAR_ADI_OGOL[str(o["id"])]
            OGOL_AVISOS[t].append(f"{o['mandante']} x {o['visitante']} ({o['data']}): fica {gm_}-{gv_} ({motivo_})")
            o = dict(o, gols_mandante=gm_, gols_visitante=gv_, resultado=f"{gm_}-{gv_}")
        anu_jogo = o["resultado"] == "ANU" and not (t in INTERROMPIDA and (o.get("rodada") or 0) > 18)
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
            m, v = mando[0], mando[1]
            o = dict(o, mandante=o["visitante"], visitante=o["mandante"], gols_mandante=mando[2], gols_visitante=mando[3])
        r = re.match(r"^R(\d+)$", o["fase"] or "")
        rod = CORRIGE_RODADA.get(str(o["id"]))
        if corr:   # (o placar só muda quando o motivo diz)
            ob = f"{o_q} corrigid{'a' if o_q == 'data' else 'o'}: {corr[3]}"
        res.append({"data": o["data"], "hora": o.get("hora") or None, "hora_desc": bool(o.get("hora_desc")), "m": m, "v": v,
                    "nm": o["mandante"], "nv": o["visitante"],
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
    """(Sem uso no ltu-1: o football-data não tem a liga lituana.)"""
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
    for arq in sorted((DADOS / "espn").glob("ltu1_*.json")):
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
    """litochamp.html, as duas partes "as independent state": "1922     LFLS Kaunas", "1937/38  KSS Klaipėda", "1999
    Žalgiris Kaunas [transitional season]"; "1937" fica "1937" (a 1ª de outono a primavera, como na RSSSF). O nome fica
    inteiro (CAMPEAO_RSSSF)."""
    t = texto_rsssf(DADOS / "rsssf" / "litochamp.html")
    res = {}
    for parte in t.split("as independent state")[1:]:
        parte = re.split(r"during World War II|Number of Titles", parte)[0]
        for m in re.finditer(r"^(\d{4}(?:/\d{2})?)\s+(\S.*?)\s*$", parte, re.M):
            nome = re.sub(r"\s*\[.*?\]\s*$", "", m.group(2)).strip()
            if nome in ("-", "abandoned"):
                continue
            res[m.group(1)] = nome
    return res


def texto_rsssf(arq: Path) -> str:
    """(A lito2026.html vem em UTF-16, com o BOM; a maioria em UTF-8 ou ASCII com entidades; a lito03.html e a lito04.html
    misturam o Windows-1252 (Š, Ž, š, ž, de 0x80 a 0x9f) com o Windows-1257 báltico (Č, Ė, Ū, ...).)"""
    raw = arq.read_bytes()
    if raw[:2] in (b"\xff\xfe", b"\xfe\xff"):
        txt = raw.decode("utf-16")
    else:
        try:
            txt = raw.decode("utf-8")
        except UnicodeDecodeError:
            txt = "".join(bytes([b]).decode("cp1252", "replace") if 0x80 <= b <= 0x9f else
                          bytes([b]).decode("cp1257", "replace") for b in raw)
    # (o travessão de 2008 vem como "\x96": vira o hífen do placar)
    return html.unescape(re.sub(r"<[^>]+>", "", txt)).replace("\r", "").replace("\x96", "-").replace("–", "-")


def pagina_rsssf(t: str) -> tuple[str, str] | None:
    """Texto da temporada na RSSSF (rsssf_nome em edicoes.py): a página da temporada (que traz depois a copa e as divisões
    de baixo)."""
    arq = DADOS / "rsssf" / f"{rsssf_nome(t)}.html"
    if not arq.exists():
        return None
    return texto_rsssf(arq), rsssf_url(t)


# nomes curtos das páginas de temporada da RSSSF que o cadastro não reconhece sozinho (normalizados: clubes._normal)
RSSSF_APELIDOS: dict[str, str] = {}


def datas_rsssf(t: str) -> list[tuple[set, set, int, int, str]]:
    """(Sem uso no ltu-1: as datas da era do ogol ficam as do ogol.)"""
    return []


def campeao_rs(nome: str | None, t: str) -> str | None:
    """O clube do nome da lista de campeões da RSSSF ("Žalgiris Vilnius" -> Žalgiris)."""
    if not nome:
        return None
    return CAMPEAO_RSSSF.get(nome) or nome_rs_1(re.sub(r"\s*\[.*?\]$", "", nome).strip(), t)


def nome_rs_1(s: str, t: str | None = None) -> str | None:
    c = (RSSSF_NOMES.get((t, s.strip())) or RSSSF_APELIDOS.get(clubes._normal(s))
         or clubes.esd(sem_pontos(s), t))
    if c is None and re.search(r"\(.*\)\s*$", s):   # "Sūduva (Marijampolė)": a cidade entre parênteses
        return nome_rs_1(re.sub(r"\s*\(.*\)\s*$", "", s), t)
    return c


# nome curto da página da temporada da RSSSF que, naquela temporada, é outro clube: (temporada, nome) -> chave. O "Banga"
# de 1991 a 1992/93 é o Banga Kaunas (FBK Kaunas), não o de Gargždai; o "Tauras" de 1991 e 1991/92, o Tauras Šiauliai (o
# de Tauragė é o "Elektronas"); o "Klaipeda" de 1995/96, o Sirijus (JR Klaipėda); o "Lokomotyvas" de 1999, o Ardena
# (Polonia Wilno: "After 3rd Round Lokomotyvas Vilnius change name to Ardena Vilnius", RSSSF lito99b.html); o
# "Granitas" de 2014 e 2015, o Klaipėdos Granitas; o "Dainava" desde 2021, o DFK Dainava; o "Šiauliai" desde 2022, o FA
# Šiauliai; o "Žalgiris (Kaunas)" de 2026, o Kauno Žalgiris
RSSSF_NOMES: dict[tuple, str] = {
    **{(t, n): "FBK Kaunas" for t in ("1991", "1991/92", "1992/93") for n in ("Banga", "Banga Kaunas")},
    ("1991", "Tauras"): "Tauras Šiauliai", ("1991/92", "Tauras"): "Tauras Šiauliai",
    ("1995/96", "FK Klaipeda"): "Sirijus Klaipėda", ("1995/96", "Klaipeda"): "Sirijus Klaipėda",
    ("1999", "Lokomotyvas"): "Polonia Wilno", ("1999", "Lokomotyvas Vilnius"): "Polonia Wilno",
    **{(t, n): "Klaipėdos Granitas" for t in ("2014", "2015") for n in ("Granitas", "Granitas (Klaipėda)")},
    **{(str(a), n): "Dainava" for a in range(2021, 2027) for n in ("Dainava", "Dainava Alytus", "Dainava (Alytus)")},
    **{(str(a), n): "FA Šiauliai" for a in range(2022, 2027) for n in ("Šiauliai", "Siauliai", "Šiauliai (Šiauliai)",
                                                                         "FA Šiauliai (Šiauliai)")},
    ("2026", "Žalgiris (Kaunas)"): "Kauno Žalgiris",
    # o Dainava Alytus de 1990, que a Wikipédia liga ao DFK Dainava
    ("1990", "Dainava Alytus"): "Dainava",
    # o Žalgiris-Volmeta renomeado Žalgiris-97 no meio de 1996/97 (RSSSF lito97.html); o Geležinis Vilkas do outono de
    # 1998/99 é o Žalgiris-2 da tabela ("Gelezinis Vilkas Vilnius -> Zalgiris-2 Vilnius", na pausa de inverno, lito99.html);
    # o FBK Kaunas jogou o outono de 1999 com o nome de Žalgiris Kaunas ("After 9th Round FBK Kaunas change name to FK
    # Zalgiris Kaunas", lito99b.html)
    ("1996/97", "Zalgiris-97 Vilnius"): "Žalgiris-Volmeta Vilnius", ("1996/97", "Zalgiris-97"): "Žalgiris-Volmeta Vilnius",
    ("1996/97", "Zalgiris 2 Vilnius"): "Žalgiris-Volmeta Vilnius",
    ("1998/99", "Gelezinis Vilkas"): "Žalgiris-2 Vilnius", ("1998/99", "Gelezinis Vilkas Vilnius"): "Žalgiris-2 Vilnius",
    ("1999", "FK Zalgiris Kaunas"): "FBK Kaunas", ("1999", "Zalgiris Kaunas"): "FBK Kaunas", ("1999", "Zalgiris K"): "FBK Kaunas",
}


def nome_rs(s: str, t: str | None = None) -> set:
    c = nome_rs_1(s, t)
    return set(clubes.familia(c)) if c else set()


def awd_rsssf(t: str, cs: set) -> list[tuple[set, set, str]]:
    """Os W.O. da página da temporada da RSSSF ("Dinaburg   awd Skonto     [awarded 0-3, Dinaburg excluded]"): o par (os
    nomes curtos entre os clubes da temporada) e a nota."""
    return [(nome_rs_curto(r["a"], cs, t), nome_rs_curto(r["b"], cs, t), r["nota"]) for r in rodadas_rsssf(t)
            if r["nota"] and re.search(r"(?i)award", r["nota"])]


# ------------------------------------------------------------------ rodadas da RSSSF
MESES = {m: i for i, m in enumerate("Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split(), 1)}
ROMANOS = {"I": 1, "V": 5, "X": 10, "L": 50}
# títulos de seção das fases da liga na página da temporada: a leitura recomeça na fase seguinte, depois da tabela da
# anterior (1995/96: "Round-by-Round Group A" e "Fall Season"; de 2016 a 2019: "Regular Stage" e "Championship Playoff")
SECAO_LIGA = re.compile(r"(?i)^\s*(fall season|round-by-round group a|regular stage|championship playoff|relegation playoff|"
                        r"first stage)\s*:?\s*$")
# o que vem depois da liga: a tabela de novo e a matriz (a leitura para até a próxima seção da liga) e a copa, as divisões
# de baixo e os artilheiros (a leitura acaba)
SECAO_PAUSA = re.compile(r"(?i)^\s*(final table|crosstable|cross-table|halfway table|standings)\b")
SECAO_FIM = re.compile(r"(?i)^(lithuania(n)? cup|cup\b|lff taur|hegelmann lff|topsport|lithuania(n)? (second|2nd)|second level|"
                       r"third level|lithuanian (i|ii|1|2) lyga|lff (i|ii|1|2) lyga|(optibet )?i lyga\b|ii lyga|lyga ii|"
                       r"i lyga group b|top ?scorers?|topscorers?|bestscorers|goal ?scorers|reserve league|list of|"
                       r"play-?off\s*$)")
RODADA_RS = re.compile(r"(?i)^(?:-+\s*)?(from\s+)?r?ound\s+([IVXL]+|\d+|\?)\s*(?:-+\s*)?(?:\[(.*?)\])?\s*(?:=+)?\s*$")


def _romano(s: str) -> int | None:
    if s.isdigit():
        return int(s)
    if not re.fullmatch(r"[IVXL]+", s):
        return None
    v = [ROMANOS[c] for c in s]
    return sum(-x if i + 1 < len(v) and x < v[i + 1] else x for i, x in enumerate(v))


def _ano_do_mes(mes: int, t: str) -> int:
    """O ano do mês na temporada (outono-primavera: de julho em diante, o ano de início)."""
    if outono_primavera(t):
        return ano_inicio(t) if mes >= 7 else ano_fim(t)
    return ano_inicio(t)


def _data_rs(txt: str | None, t: str) -> str | None:
    """"Aug 22" ou "Apr-12" -> "1997-08-22" (o ano da temporada); "Aug 9,10", "Jul 1-5" e as datas com "?" ficam sem data
    (a RSSSF dá os dias da rodada, não o do jogo)."""
    m = re.match(r"^\s*([A-Z][a-z]{2})[ -](\d{1,2})\s*$", txt or "")
    if not m or m.group(1) not in MESES:
        return None
    return f"{_ano_do_mes(MESES[m.group(1)], t)}-{MESES[m.group(1)]:02d}-{int(m.group(2)):02d}"


# D-228 (Guilherme, 25/12/2026): o jogo cuja página dá só um intervalo de dias fica sem data, com "data entre ... (a
# página dá só o intervalo)" na observação. Formas: "29-30 Mar", "13-14-Apr", "12-24 Aug", "31 May - 1 Jun", "Aug 9,10",
# "Jun 6, 7", "Jul 27-Aug 9". O intervalo com hífen vale até 31 dias; a lista de dias ("Sep 11, 24") só até 7 (mais é
# a data de dois jogos, não o intervalo de uma rodada).
_MES_IV = r"(Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)[a-z]*\.?"
_INTERVALOS = (
    re.compile(rf"^(\d{{1,2}})\s*([-,&])\s*(\d{{1,2}})[\s-]+{_MES_IV}$"),                          # 29-30 Mar
    re.compile(rf"^(\d{{1,2}})\s+{_MES_IV}\s*(-)\s*(\d{{1,2}})\s+{_MES_IV}$"),                     # 31 May - 1 Jun
    re.compile(rf"^{_MES_IV}[\s-]*(\d{{1,2}})\s*([-,&/])\s*(\d{{1,2}})$"),                         # Aug 9,10
    re.compile(rf"^{_MES_IV}[\s-]*(\d{{1,2}})\s*(-)\s*{_MES_IV}[\s-]*(\d{{1,2}})$"),              # Jul 27-Aug 9
)


def _intervalo_rs(txt: str | None, t: str) -> tuple[str, str] | None:
    """D-228: o intervalo de dias de "txt" (ver acima) -> ("1991-03-29", "1991-03-30"); None se não for um."""
    s = re.sub(r"\s+(?:Mon|Tue|Wed|Thu|Fri|Sat|Sun)\w*$", "", (txt or "").strip().strip("[]").strip())
    for k, rx in enumerate(_INTERVALOS):
        m = rx.match(s)
        if not m:
            continue
        g = m.groups()
        if k == 0:
            d1, sep, d2, m1 = g
            m2 = m1
        elif k == 1:
            d1, m1, sep, d2, m2 = g
        elif k == 2:
            m1, d1, sep, d2 = g
            m2 = m1
        else:
            m1, d1, sep, m2, d2 = g
        try:
            a = date(_ano_do_mes(MESES[m1], t), MESES[m1], int(d1))
            b = date(_ano_do_mes(MESES[m2], t), MESES[m2], int(d2))
        except (KeyError, ValueError):
            return None
        dias = (b - a).days
        return (a.isoformat(), b.isoformat()) if 1 <= dias <= (31 if sep == "-" else 7) else None
    return None


def dias_intervalo(iv: tuple[str, str]) -> str:
    """"29 e 30/03"; se atravessa o mês, "31/05 e 01/06" (como o cze-1)."""
    a, b = date.fromisoformat(iv[0]), date.fromisoformat(iv[1])
    if (a.year, a.month) == (b.year, b.month):
        return f"{a.day} e {b.day}/{b.month:02d}"
    return f"{a:%d/%m} e {b:%d/%m}"


def texto_intervalo(iv: tuple[str, str], data: str | None = None, fonte: str = "") -> str:
    """D-228: "data entre 29 e 30/03 (a página dá só o intervalo)"; com a data exata de outra fonte que cai fora do
    intervalo, "a RSSSF dá só o intervalo (entre ...); a data do <fonte>, que fica, cai fora dele" (como o cze-1)."""
    if data and not iv[0] <= data <= iv[1]:
        return f"a RSSSF dá só o intervalo (entre {dias_intervalo(iv)}); a data do {fonte}, que fica, cai fora dele"
    return "" if data else f"data entre {dias_intervalo(iv)} (a página dá só o intervalo)"


def _linha_data(st: str, t: str) -> tuple[bool, str | None]:
    """A linha de data da rodada: (é linha de data, a data). "[Jul 10]", "15 May", "9-Jun", "9 Aug Sat", "6 Jul in
    Ukmerge" e "20-Apr-96" dão a data; os intervalos ("29-30 Mar", "13-14-Apr", "31 May - 1 Jun", "[Aug 9,10]") só a
    marca de data, sem o dia do jogo."""
    m = re.match(r"^\[([^\]]*)\]\s*$", st)
    if m:
        return True, _data_rs(m.group(1), t)
    m = re.match(r"^(\d{1,2})[ -]([A-Z][a-z]{2})(?:-\d{2})?(?:\s+(?:Mon|Tue|Wed|Thu|Fri|Sat|Sun)\w*|\s+in\s+\S.*)?\s*$", st)
    if m and m.group(2) in MESES:
        mes = MESES[m.group(2)]
        return True, f"{_ano_do_mes(mes, t)}-{mes:02d}-{int(m.group(1)):02d}"
    if re.match(r"^\d{1,2}(?:\s*[-,&]\s*\d{1,2})+[ -]+[A-Z][a-z]{2}\b|^\d{1,2}\s+[A-Z][a-z]{2}\s*-\s*\d{1,2}\s+[A-Z][a-z]{2}\b",
                st):
        return True, None
    return False, None


WO_RS = {"+--": (3, 0), "--+": (0, 3), "+:-": (3, 0), "-:+": (0, 3)}


def _jogo_rs(st: str) -> dict | None:
    """Uma linha de jogo da RSSSF, nos formatos das páginas lituanas: "Zalgiris        3 - 1  Jovaras", "18.00  Kareda
    4-0  Kauno Jegeriai   [annulled]", "Lokomotivas - Inkaras 1-3", "Ekranas Panevezys     - Atlantas Klaipeda   2 - 2",
    "Snaige    + - -  Tauras" (W.O.), "Vėtra   n/p Tauras" (não jogado) e "Neste   awd  FK Rezekne   [awarded 3-0]"."""
    st = re.sub(r"^\d{1,2}[.:]\d{2}\s+", "", st).strip()
    an = re.match(r"^\((\S.*?)\s+(\d+)-(\d+)\s+annulled\)$", st)   # 1995/96: "(Klaipeda - ROMAR 1-3 annulled)"
    if an and " - " in an.group(1):
        a, b = an.group(1).split(" - ", 1)
        return {"a": a, "b": b, "gm": int(an.group(2)), "gv": int(an.group(3)), "notas": ["annulled"]}
    if re.search(r"(?i)\b(bye|free)\s*$", st) or st.startswith("("):
        return None
    m = re.match(r"^(\S.*?)\s+n/p\s+(\S.*?)\s*(\[.*)?$", st)
    if m:
        return {"a": m.group(1), "b": m.group(2), "gm": None, "gv": None, "notas": ["n/p"] + re.findall(r"\[([^\]]*)\]", m.group(3) or "")}
    m = re.match(r"^(\S.*?)\s+awd\s+(\S.*?)\s*\[[^\]]*?award\w*\s+(\d+)-(\d+)", st)
    if m:   # (a nota pode continuar na linha de baixo: 2024)
        return {"a": m.group(1), "b": m.group(2), "gm": int(m.group(3)), "gv": int(m.group(4)),
                "notas": re.findall(r"\[([^\]]*)\]?", st)}
    m = re.match(r"^(\S.*?)\s+-\s+(\S.*?)\s+([+-])\s*[-:]?\s*([+-])\s*(\[.*)?$", st)   # W.O. no fim: "A - B  + - -"
    if m and (m.group(3) + m.group(4)) in ("+-", "-+"):
        gm, gv = (3, 0) if m.group(3) == "+" else (0, 3)
        return {"a": m.group(1), "b": m.group(2), "gm": gm, "gv": gv,
                "notas": ["W.O. (\"" + m.group(3) + ":" + m.group(4) + "\")"] + re.findall(r"\[([^\]]*)\]", m.group(5) or "")}
    m = re.match(r"^(\S.*?)\s+([+-])\s*[-:]?\s*([+-])\s+(\S.*?)\s*(\[.*)?$", st)
    if m and (m.group(2) + m.group(3)) in ("+-", "-+"):
        gm, gv = (3, 0) if m.group(2) == "+" else (0, 3)
        return {"a": m.group(1), "b": m.group(4), "gm": gm, "gv": gv,
                "notas": ["W.O. (\"" + m.group(2) + ":" + m.group(3) + "\")"] + re.findall(r"\[([^\]]*)\]", m.group(5) or "")}
    m = re.match(r"^(\S.*?)\s+-\s+(\S.*?)\s+(\d+)\s*[-:]\s*(\d+)\b\s*(.*)$", st)
    if m:
        return {"a": m.group(1), "b": m.group(2), "gm": int(m.group(3)), "gv": int(m.group(4)),
                "notas": re.findall(r"\[([^\]]*)\]", m.group(5) or "")}
    m = re.match(r"^(\S.*?)\s+(\d+)\s*[-:]\s*(\d+)\s+([^\[\(]*?[^\s\[\(])\s*((?:\[|\().*)?$", st)
    if m:
        return {"a": m.group(1), "b": m.group(4), "gm": int(m.group(2)), "gv": int(m.group(3)),
                "notas": re.findall(r"[\[\(]([^\]\)]*)[\]\)]", m.group(5) or "")}
    return None


def rodadas_rsssf(t: str) -> list[dict]:
    """Os jogos da liga, rodada a rodada, na página da temporada da RSSSF. Formatos: "Round I" ou "Round 12" (também
    "from Round XV", o jogo adiado da 15ª rodada), seguido da data ("29-30 Mar", "[Apr 7]", "9 Aug Sat"); os jogos em
    "Zalgiris  3 - 1  Jovaras" ou "Lokomotyvas - Inkaras 1-3", com a hora na frente (1997/98 a 2001) e os autores dos gols
    nas linhas recuadas (ficam de fora). A seção ("Fall Season", "Round-by-Round Group A", "Regular Stage",
    "Championship Playoff") separa as fases. A leitura para na tabela final e na matriz (e recomeça na seção seguinte da
    liga) e acaba na copa, nas divisões de baixo e nos artilheiros."""
    pg = pagina_rsssf(t)
    if not pg:
        return []
    res, secao, rodada, data, comecou, pausa, liga_vista = [], "", None, None, False, False, False
    iv = None   # (o intervalo de dias da linha de data, D-228)
    dia_inc, apos_data = None, False   # (D-246: o dia com "?" da linha de data; a linha anterior foi a de data)
    linhas_pg = pg[0].split("\n")
    for i_l, l in enumerate(linhas_pg):
        st = l.strip()
        if not st:
            continue
        recuo = l[:1].isspace()
        # (2000: nas rodadas com a hora na frente, o jogo sem hora vem recuado logo abaixo da data: "[Oct 24?]" e
        # "       Kaunas      5-1  Atlantas"; ele é jogo, não autor de gol)
        if recuo and apos_data and comecou and not pausa and _jogo_rs(st):
            recuo = False
        apos_data = False
        if not recuo and SECAO_LIGA.match(st):
            secao, rodada, data, pausa, iv = st.rstrip(":"), None, None, False, None
            continue
        # (depois da tabela da liga, a copa e as divisões de baixo encerram a leitura, mesmo sem as rodadas: 2011 e 2012)
        if (comecou or liga_vista) and not recuo and SECAO_FIM.match(st):
            break
        if not recuo and SECAO_PAUSA.match(st):
            pausa, liga_vista = True, True
            continue
        m = RODADA_RS.match(st)
        if m and not recuo:
            comecou, pausa = True, False
            rodada, dia_inc = _romano(m.group(2)), None
            data = _data_rs(m.group(3), t) if m.group(3) else None
            iv = _intervalo_rs(m.group(3), t) if m.group(3) and "postponed" not in m.group(3) else None
            continue
        if not comecou or pausa or recuo:
            continue
        eh_data, d_ = _linha_data(st, t)
        if eh_data:
            data, iv = d_, (None if d_ else _intervalo_rs(st, t))
            # D-246 (26/12/2026): "[Oct 24?]" fica com o dia, com "data incerta (a página: 24/10?)"
            m_inc = re.match(r"^\[\s*([A-Za-z]{3}[a-z]*\.?\s+\d{1,2})\s*\?\s*\]$", st)
            dia_inc = _data_rs(m_inc.group(1), t) if m_inc and not d_ else None
            if dia_inc:
                data = dia_inc
            apos_data = True
            continue
        # (linha de tabela, separador, nota e o fim de uma nota da linha de cima; a hora na frente é linha de jogo)
        if (re.match(r"^\d+[.\s]|^[-=_]+$|^(NB|Note)\b", st) and not re.match(r"^\d{1,2}[.:]\d{2}\s+\S", st)) or \
                (st.endswith("]") and "[" not in st):
            continue
        j = _jogo_rs(st)
        if not j:
            continue
        notas = j.pop("notas")
        d_jogo = next((_data_rs(n, t) for n in notas if _data_rs(n, t)), None)
        incerta = any("?" in n or "later" in n for n in notas)
        res.append({"secao": secao, "rodada": rodada, "data": d_jogo or (None if incerta else data),
                    "intervalo": None if d_jogo or incerta else iv, "a": j["a"].strip(),
                    "nota_data": intervalos.nota_d246(dia_inc) if dia_inc and not d_jogo and not incerta
                    and data == dia_inc else None,
                    "b": j["b"].strip(), "gm": j["gm"], "gv": j["gv"],
                    "nota": "; ".join(n.strip() for n in notas if not _data_rs(n, t) and not re.search(r"\d+\s*$", n)
                                      and "Att" not in n) or None,
                    # (os autores dos gols: o bloco recuado logo abaixo; ajustes de 25/12/2026, rsssf_autores)
                    "autores_txt": rsssf_autores.bloco(linhas_pg, i_l, mesma_linha=False)})
    return res


def nome_rs_curto(nome: str, cs: set, t: str) -> set:
    """Nome curto da RSSSF ("Radnicki K", "Hajduk K", "Obilic B", "OFK") entre os clubes da temporada: o do cadastro, ou
    os clubes cujo nome (com a cidade) tem as palavras dele no começo das palavras, na ordem."""
    c = nome_rs_1(nome, t)
    if c in cs:   # (o nome do cadastro basta, quando é um clube da temporada)
        return {c}
    n = re.sub(r"^(?:fk|fc|fbk|kfk|sk|ks) ", "", clubes._normal(nome)).split()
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

    def fase_da(r):   # (2008: "First Stage", "Championship Playoff", "Relegation Playoff")
        s_ = r["secao"].lower()
        return ("Fase regular" if re.search(r"first|fall|regular", s_) else
                "Grupo do título" if re.search(r"championship|group a", s_) else
                "Grupo de rebaixamento" if "relegation" in s_ else None)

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
        if not j["data"] and r["data"] and r.get("nota_data"):   # (D-246: o dia com "?" da RSSSF, com a nota)
            j["obs"] = "; ".join(x for x in (j["obs"], r["nota_data"]) if x)
        j["data"] = j["data"] or r["data"]
        if r.get("intervalo"):   # (D-228: sem data, com o intervalo na observação; com a data de outra fonte, ela fica)
            j["obs"] = "; ".join(x for x in (j["obs"], texto_intervalo(r["intervalo"], j["data"], "ogol")) if x)
            j["intervalo"] = r["intervalo"]
        j["fonte"] = "Wikipédia (matriz) + RSSSF"
        if r["nota"] and re.search(r"(?i)award", r["nota"]):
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
    iv_ = [j for e in etapas for j in e["jogos"] if j.get("intervalo")]
    if iv_:   # (D-228)
        ocorr.append(f"D-228: {len(iv_)} jogos com só o intervalo de dias na RSSSF ficam sem data, com \"data entre ... (a "
                     f"página dá só o intervalo)\" ({sum(1 for j in iv_ if j['data'])} com a data de outra fonte)")
    ocorr.append(f"RSSSF rodada a rodada: {casados} de {total} jogos da matriz com a rodada"
                 f" ({sum(1 for e in etapas for j in e['jogos'] if j.get('_rs') and j['data'])} com a data)"
                 + (f"; {len(sem)} jogos da RSSSF sem par na matriz (ex.: {sem[0]['a']} {sem[0]['gm']}-{sem[0]['gv']} "
                    f"{sem[0]['b']}, rodada {sem[0]['rodada']})" if sem else ""))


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
                       r"[:-]\s*(\d+)((?:\s+[+-]?\d+)+)(?:\s.*)?$")


def _pontos_tab(gp: int, gc: int, cauda: str) -> int:
    """Os números depois dos gols: os pontos, ou o saldo e depois os pontos (" 31- 8  23  24"; o saldo vem sem sinal nas
    páginas lituanas dos anos 1990). Na primavera de 1995/96, os pontos totais e depois os da primavera e o bônus
    ("67- 9  56    37 19")."""
    ns = [int(x) for x in cauda.split()]
    if len(ns) >= 2 and ((ns[0] in (gp - gc, abs(gp - gc)) and (ns[0] != 0 or gp == gc)) or ns[0] < 0):
        return ns[1]   # (o saldo negativo errado, "8- 23 -14 6" em 1992/93, também é saldo)
    return ns[0]


# linha da matriz de 1995 com a tabela no fim: "Skonto          *** 5:0 0:0 ...  +16=2- 0  59- 8  50"
LINHA_CRUZ = re.compile(r"^(\S.*?)\s+(?:(?:\*\*\*|\d+:\d+)\s+)+\+\s*(\d+)=\s*(\d+)-\s*(\d+)\s+(\d+)-\s*(\d+)\s+(\d+)\b")


def tabelas_rsssf(t: str) -> list[list[dict]]:
    """As tabelas da temporada na RSSSF, na ordem da página (a 1ª é a da liga ou a da fase regular; nos anos de dois
    grupos, os grupos; nas páginas de temporada, depois vêm o play-off, o play-out e as divisões de baixo)."""
    pg = pagina_rsssf(t)
    if not pg:
        return []
    res, linhas = [], []
    for l in pg[0].split("\n"):
        m = LINHA_TAB.match(l.replace("\t", " "))
        mc = LINHA_CRUZ.match(l)   # (1995: a tabela no fim da linha da matriz)
        if mc and not m:
            nome, v, e, d, gp, gc, p = mc.groups()
            linhas.append({"posicao": len(linhas) + 1, "nome": nome.strip(), "jogos": int(v) + int(e) + int(d),
                           "vitorias": int(v), "empates": int(e), "derrotas": int(d), "gols_pro": int(gp),
                           "gols_contra": int(gc), "pontos": int(p)})
            continue
        if m:
            grupo, pos, nome, j, v, e, d, gp, gc, cauda = m.groups()
            p = _pontos_tab(int(gp), int(gc), cauda)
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
    return bool(tb.get("fora") or re.search(r"(?i)first division|birinci|promotion|qualification|relegation play-?offs?\b",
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
    for b in W["blocos"]:
        if b["clubes"] <= cs:
            js += [wo_pendente(v, "Liga", None) for v in b.get("vazios", [])]
    e = {"fase": "Liga", "grupo": None, "tb": tb, "rs": None, "jogos": js, "base": [], "sem_jogos": False}
    return {"etapas": [e], "jogos": js, "ordem": None, "formato": "pontos corridos (turno e returno); sem datas (só a matriz "
            "de resultados)", "fonte_ordem": "Wikipédia (ordem oficial)", "numeros": None, "ogol": False}


# fases das temporadas com grupos, pelo título da seção da tabela na Wikipédia: trecho -> (fase, grupo). 1992/93 e
# 1995/96: a 1ª fase ("Regular season") e os grupos do título e de rebaixamento; de 2016 a 2019: a fase regular e o grupo
# do título ("Championship round")
FASES_WIKI = [("group a", ("Primeira fase", "Grupo A")), ("group b", ("Primeira fase", "Grupo B")),
              ("championship", ("Grupo do título", None)), ("relegation round", ("Grupo de rebaixamento", None)),
              ("first stage", ("Fase regular", None)), ("first round", ("Fase regular", None)),
              ("regular season", ("Fase regular", None))]
# seção do artigo da temporada que não é da 1ª divisão: temporada -> trecho do título da seção. 1996/97: o grupo B, que a
# RSSSF trata como o 2º nível ("Second Level (I Lyga Group B)"; decisão do Guilherme, 23/12/2026)
FORA_TABELA: dict[str, str] = {"1996/97": "group b"}
FASE_NACIONAL: dict[str, list[tuple]] = {}
# link da Wikipédia que, numa temporada, aponta para outro cadastro: (temporada, chave do link) -> chave certa
LINK_TEMPORADA: dict[tuple, str] = {}
LINK_TEMPORADA_MOTIVO: dict[str, str] = {}
# clube com o link de outro na mesma temporada (o time B ou o clube que não tem artigo): (temporada, nome na Wikipédia)
# -> (chave, motivo)
NOME_TEMPORADA: dict[tuple, tuple[str, str]] = {}
# clubes com os jogos trocados na matriz da Wikipédia: temporada -> [(trecho do título da seção, clube, clube, prova)]
TROCA_MATRIZ: dict[str, list[tuple]] = {}
# placar da matriz que não fecha com as tabelas e que uma 3ª fonte resolve: (temporada, mandante, visitante, gols, gols) ->
# (gols, gols, fonte)
CORRIGE_MATRIZ: dict[tuple, tuple] = {}
# jogo da matriz posto na coluna de outro clube: (temporada, mandante, visitante, gols, gols) -> (mandante, visitante,
# fonte)
CORRIGE_PAR_MATRIZ: dict[tuple, tuple] = {}
USADOS_MATRIZ: set = set()
DATAS_FINAL: dict[str, tuple] = {}
ANULADOS_CLUBE: dict[str, tuple] = {}
VAGA_VENDIDA: dict[str, tuple] = {}
# temporadas do ogol com fases que ele não separa: a base é a matriz da Wikipédia, com as datas do ogol
MATRIZ_COM_DATAS_OGOL: set = set(GRUPOS)
OGOL_SO_1A_FASE: set = set()
LEVA_SO_DO_GRUPO: set = set()
ULTIMA_FASE: dict[str, tuple] = {}
# ajuste positivo da tabela que é bônus, não punição: temporada -> o que é
BONUS: dict[str, str] = {"1995/96": "levados do outono para a primavera"}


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
# (sem uso no lva-1)
IA_IB: set = set()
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


# clube que desistiu no meio da temporada, com os resultados anulados (fora das tabelas): temporada -> (clube, motivo e
# fonte). Os jogos dele ficam sem placar (n/p), com o de campo na observação; os que não houve (depois da saída) ficam fora.
# Em 1998/99 (antes do ogol), os jogos anulados vêm da RSSSF (a matriz da Wikipédia não os tem)
ANULADOS_OGOL: dict[str, tuple[str, str]] = {
    "1998/99": ("Panerys Vilnius", "o Panerys desistiu depois de 6 rodadas, e todos os jogos dele foram anulados (RSSSF, "
                                   "lito99.html: \"After 6 rounds, Panerys Vilnius withdrew; all its matches were "
                                   "annulled\"); fica fora da tabela, como na Wikipédia"),
    "2010": ("Vėtra", "o Vėtra desistiu depois da 17ª rodada (16 jogos) e teve todos os resultados anulados (RSSSF, "
                      "lito2010.html: \"withdrew after round 17; all results annulled\"; a Wikipédia tira o clube da tabela "
                      "e deixa os jogos na matriz)"),
    "2026": ("Riteriai", "a federação cassou a licença do Riteriai depois da 17ª rodada e o expulsou; como ele jogou menos da "
                         "metade dos jogos, os resultados saíram da tabela (RSSSF, lito2026.html: \"After Round 17, the LFF "
                         "revoked the Riteriai's Toplyga license and expelled them from the league. Because they played "
                         "less than half their games, their results were removed from the table\"; Wikipédia: \"DR\")"),
}
ANULADOS_OGOL["1995/96"] = (
    "ROMAR Mažeikiai", "o ROMAR, campeão de 1993/94, recusou-se a seguir no campeonato depois de 4 rodadas, por falta de "
                       "jogadores e com problemas financeiros, e a federação o tirou da liga, com os jogos anulados (RSSSF, "
                       "lito96.html: \"ROMAR refused to take part ... The Lithuanian FA threw ROMAR out of the league and "
                       "replaced them by LJR Alsa Vilnius\"; os anulados entre parênteses); fica fora da tabela, como na "
                       "Wikipédia")
_LICENCA = "{} (RSSSF, {}: \"{}\"); a saída não é queda em campo (D-18)"
NAO_REBAIXADOS.update({
    ("1994/95", "ROMAR Mažeikiai"): ("começou 1995/96 e saiu depois de 4 rodadas, com os jogos anulados (RSSSF, lito96.html: "
                                     "\"The Lithuanian FA threw ROMAR out of the league\"; a Wikipédia de 1994/95: \"Defunct "
                                     "after end of season\"): não caiu em campo (D-18)"),
    ("1995/96", "ROMAR Mažeikiai"): ("tirado da liga depois de 4 rodadas, com os jogos anulados (RSSSF, lito96.html): não caiu "
                                     "em campo (D-18)"),
    ("1997/98", "Ranga-Politechnika Kaunas"): _LICENCA.format("8º; abandonou a 1ª divisão antes de 1998/99", "lito99.html",
                                                              "Before season: ... Ranga-Politechnika Kaunas retired"),
    ("2002", "Inkaras Kaunas"): _LICENCA.format("5º; desistiu antes de 2003", "lito03.html",
                                                "Inkaras Kaunas apparently withdrew"),
    ("2007", "FC Vilnius"): _LICENCA.format("7º; excluído ou desistente pouco antes de 2008", "lito08.html",
                                            "FK Vilnius excluded or withdrawn shortly before start season"),
    ("2008", "FBK Kaunas"): _LICENCA.format("2º; saiu da liga em 20/03/2009 e foi rebaixado à 3ª divisão por \"conduta "
                                            "antiética\"", "lito09.html", "FBK Kaunas and Atlantas (Klaipėda) withdrew from "
                                                                          "the league on Mar 20, 2009"),
    ("2008", "Atlantas"): _LICENCA.format("6º; saiu da liga em 20/03/2009 e foi rebaixado à 3ª divisão por \"conduta "
                                          "antiética\"", "lito09.html", "FBK Kaunas and Atlantas (Klaipėda) withdrew from "
                                                                        "the league on Mar 20, 2009"),
    ("2008", "Žalgiris"): _LICENCA.format("5º; teve a licença negada e foi rebaixado à 2ª divisão em 06/03/2009", "lito09.html",
                                          "Žalgiris (Vilnius) were denied a license and demoted to the second level on Mar 6, "
                                          "2009"),
    ("2011", "Mažeikiai"): _LICENCA.format("não pediu a licença para 2012", "lito2011.html", "FK Mažeikiai and FC Klaipėda did "
                                                                                          "not apply for a license for the "
                                                                                          "2012 season"),
    ("2011", "FC Klaipėda"): _LICENCA.format("não pediu a licença para 2012", "lito2011.html", "FK Mažeikiai and FC Klaipėda "
                                                                                            "did not apply for a license for "
                                                                                            "the 2012 season"),
    ("2011", "FBK Kaunas"): _LICENCA.format("só teve a licença para a 2ª divisão, e o clube foi refundado como Kauno FBK, na "
                                            "4ª", "lito2011.html", "FBK Kaunas were only granted a license for the second "
                                                                   "level"),
    ("2012", "REO Vilnius"): _LICENCA.format("desistiu em agosto, com os jogos que faltavam dados por W.O. de 0-3",
                                             "lito2012.html", "REO Vilnius withdrew in August 2012 and had all remaining "
                                                              "matches awarded 0-3 losses against them"),
    ("2014", "Ekranas"): _LICENCA.format("6º; rebaixado à força (\"Demoted\"), sem a licença para 2015", "lito2014.html",
                                         "Demoted"),
    ("2015", "Kruoja Pakruojis"): _LICENCA.format("desistiu depois da 24ª rodada, com os jogos que faltavam dados por W.O. de "
                                                  "0-3", "lito2015.html", "Kruoja (Pakruojis) withdrew after round 24"),
    ("2015", "Klaipėdos Granitas"): _LICENCA.format("desclassificado depois da 34ª rodada, com os jogos que faltavam dados por "
                                                    "W.O. de 0-3", "lito2015.html", "Klaipėdos Granitas disqualified after "
                                                                                    "round 34"),
    ("2017", "Utenis Utena"): _LICENCA.format("desistiu antes de 2018", "lito2017.html", "Kauno Žalgiris were reprieved from "
                                                                                       "relegation after Utenis withdrew "
                                                                                       "for the 2018 season"),
    ("2019", "Stumbras"): _LICENCA.format("teve a licença cassada em 28/06/2019, com os jogos que faltavam dados por W.O. de "
                                          "0-3", "lito2019.html", "on Jun 28, Stumbras' license to play in the A Lyga was "
                                                                  "cancelled"),
    ("2019", "Atlantas"): ("excluído da liga e rebaixado à II Lyga por manipulação de resultados (Wikipédia, temporada de "
                           "2019: \"FK Atlantas Klaipėda and FK Palanga have been excluded from the A Lyga due to "
                           "manipulation of the match results\"); a exclusão não é queda em campo (D-18)"),
    ("2019", "Palanga"): ("excluído da liga e rebaixado à II Lyga por manipulação de resultados (Wikipédia, temporada de "
                          "2019: \"FK Atlantas Klaipėda and FK Palanga have been excluded from the A Lyga due to manipulation "
                          "of the match results\"); a exclusão não é queda em campo (D-18)"),
    ("1998/99", "Panerys Vilnius"): "desistiu depois de 6 rodadas, com os jogos anulados (RSSSF, lito99.html): não caiu em campo (D-18)",
    ("2010", "Vėtra"): "desistiu depois da 17ª rodada, com os resultados anulados (RSSSF, lito2010.html): não caiu em campo (D-18)",
})
# temporadas do ogol com a fase regular em quatro turnos antes do grupo do título (2016 a 2019)
REGULAR_QUATRO_TURNOS = {"2016", "2017", "2018", "2019"}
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
        # o jogo que o ogol dá como "ANU", sem placar (2026: todos os do Riteriai): o placar de campo da RSSSF, quando ela tem
        # o jogo (o mesmo par, na rodada dele); os que não houve depois da saída ficam fora mais adiante
        cs_an = {x["clube"] for x in maior["ativos"]} | {an_c}
        rs_an = defaultdict(list)
        for r in rodadas_rsssf(t):
            a_, b_ = nome_rs_curto(r["a"], cs_an, t), nome_rs_curto(r["b"], cs_an, t)
            if len(a_) == 1 and len(b_) == 1 and an_c in a_ | b_ and r["gm"] is not None:
                rs_an[(a_.pop(), b_.pop())].append(r)
        an_js = []
        for j in jogos:
            if an_c not in (j["m"], j["v"]) or not {j["m"], j["v"]} - {an_c} <= liga:
                continue
            if j["gm"] is None and j["ogol"]["resultado"] == "ANU":
                cand = [r for r in rs_an.get((j["m"], j["v"]), []) if r["rodada"] == j["rodada"]]
                if len(cand) != 1:
                    continue
                j["campo_rs"] = (cand[0]["gm"], cand[0]["gv"])
            an_js.append(j)
        for j in an_js:
            campo_ = (f"{j['gm']}-{j['gv']} em campo" if j["gm"] is not None else
                      f"{j['campo_rs'][0]}-{j['campo_rs'][1]} em campo, pela RSSSF (\"ANU\" no ogol, sem o placar)"
                      if j.get("campo_rs") else f"sem o placar de campo: \"{j['ogol']['resultado']}\" no ogol")
            j["obs"] = "; ".join(x for x in (j["obs"], f"jogo anulado ({campo_}): {an_m}") if x)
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
    if t in REGULAR_QUATRO_TURNOS:   # (2016 a 2019: a fase regular em quatro turnos, rodadas 1 a 28; o grupo do título é o
        # "POff" do ogol, sem rodada)
        regular, resto = [j for j in base_js if j["regular"]], []
    else:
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


# o jogo extra pelo título, depois da liga empatada em pontos no 1º lugar: temporada -> (mandante, visitante, gols, gols,
# data, observação e fonte, os autores dos gols). (A ordem de mando é a da RSSSF; o jogo foi em campo neutro.)
DESEMPATE_TITULO: dict[str, tuple] = {
    "1994/95": ("Inkaras Kaunas", "Žalgiris", 2, 0, "1995-06-19",
                "jogo extra pelo título, com o Inkaras-Grifas e o Žalgiris empatados em 36 pontos no 1º lugar, em Panevėžys "
                "(campo neutro; RSSSF, lito95.html: \"Playoff for the Championship: Panevezys, June 19 / Inkaras Kaunas 2-0 "
                "Zhalgiris Vilnius / Maciulevicius 31', 55'\"; a Wikipédia dá o mesmo placar e a mesma data, com o Žalgiris "
                "como o 1º time da ficha)",
                ([("Maciulevicius", 31, None, "normal"), ("Maciulevicius", 55, None, "normal")], [])),
}
# o mata-mata pelo título depois da liga (1991): temporada -> [(fase, data, mandante, visitante, gols, gols, observação)]
_RS91 = "RSSSF, lito91.html (\"Play-Off\"); a Wikipédia dá os mesmos placares, sem datas"
MATA_MATA_RS: dict[str, list[tuple]] = {
    "1991": [("Semifinal", "1991-06-28", "Ekranas", "Žalgiris", 1, 0, f"semifinal, 1º jogo ({_RS91})"),
             ("Semifinal", "1991-06-28", "Neris Vilnius", "FBK Kaunas", 2, 1, f"semifinal, 1º jogo ({_RS91})"),
             ("Semifinal", "1991-07-02", "Žalgiris", "Ekranas", 4, 1, f"semifinal, 2º jogo ({_RS91})"),
             ("Semifinal", "1991-07-02", "FBK Kaunas", "Neris Vilnius", 1, 2, f"semifinal, 2º jogo ({_RS91})"),
             ("Disputa do 3º lugar", "1991-07-06", "FBK Kaunas", "Ekranas", 3, 1,
              f"disputa do 3º lugar, em Ukmergė (campo neutro; {_RS91}: \"6 Jul in Ukmerge\")"),
             ("Final", "1991-07-07", "Žalgiris", "Neris Vilnius", 3, 1, f"final, em Vilnius ({_RS91}: \"7 Jul in Vilnius\")")],
}
# temporadas do ogol sem a rodada: a rodada da RSSSF
RODADA_DA_RSSSF = ["2007"]


def rodadas_pela_rsssf(t: str, jogos: list[dict], cs: set, ocorr: list[str]) -> None:
    """A rodada de cada jogo do ogol pela RSSSF (o mesmo par e o mesmo placar; com dois jogos do par com o mesmo placar,
    o mais perto da data). Os que não casam ficam sem rodada."""
    rs = rodadas_rsssf(t)
    for r in rs:
        r["A"], r["B"] = nome_rs_curto(r["a"], cs, t), nome_rs_curto(r["b"], cs, t)
    casados = 0
    for j in jogos:
        cand = [r for r in rs if not r.get("_j") and j["m"] in r["A"] and j["v"] in r["B"] and (r["gm"], r["gv"]) == (j["gm"], j["gv"])]
        if len(cand) > 1 and j["data"]:
            cand.sort(key=lambda r: abs((date.fromisoformat(r["data"]) - date.fromisoformat(j["data"])).days) if r["data"] else 999)
        if cand and cand[0]["rodada"]:
            cand[0]["_j"] = j
            j["rodada"] = cand[0]["rodada"]
            casados += 1
        else:
            j["rodada"] = None
    ocorr.append(f"rodada do ogol errada (vai de 1 a 12): fica a da RSSSF em {casados} de {len(jogos)} jogos (o mesmo par e "
                 f"o mesmo placar)" + (f"; {len(jogos) - casados} ficam sem rodada" if casados < len(jogos) else ""))


# Data dos jogos do ogol com a hora desconhecida (ajustes de 25/12/2026; seção 3a das pendências da Europa, "Data dos jogos
# com a hora desconhecida"): o ogol guarda o jogo sem horário na meia-noite da Europa do dia do jogo, e a mostra em
# Brasília, às 19:00 ou 20:00 do dia anterior; a data que ele dá fica 1 dia antes. Conferido com as datas exatas da
# RSSSF (o mesmo par e o mesmo placar): na grande maioria desses jogos a RSSSF dá o dia seguinte ao do ogol.
def data_hora_desconhecida(t: str, jogos: list[dict], ocorr: list[str]) -> None:
    """Nos jogos do ogol com a hora desconhecida ("hora_desc", de hora_ogol), fica a data exata da RSSSF quando ela é o
    dia seguinte ao do ogol (o mesmo par e o mesmo placar; com dois jogos do par, o mais perto). Sem a RSSSF, com a mesma
    data ou com outra diferença, fica a do ogol. A conta vai às ocorrências da temporada."""
    alvo = [j for j in jogos if j.get("hora_desc") and j.get("data") and j.get("gm") is not None]
    if not alvo:
        return
    cs = {j["m"] for j in jogos} | {j["v"] for j in jogos}
    rs = [r for r in rodadas_rsssf(t) if r.get("data")]
    for r in rs:
        r["A"], r["B"] = nome_rs_curto(r["a"], cs, t), nome_rs_curto(r["b"], cs, t)
    mudou, iguais, outra, sem, ex = 0, 0, 0, 0, []
    for j in alvo:
        cand = [r for r in rs if j["m"] in r["A"] and j["v"] in r["B"] and (r["gm"], r["gv"]) == (j["gm"], j["gv"])]
        if not cand:
            sem += 1
            continue
        r = min(cand, key=lambda r: abs((date.fromisoformat(r["data"]) - date.fromisoformat(j["data"])).days))
        dif = (date.fromisoformat(r["data"]) - date.fromisoformat(j["data"])).days
        if dif == 1:
            j["obs"] = "; ".join(x for x in (j.get("obs"), f"data da RSSSF ({r['data']}); o ogol dá {j['data']}, o dia "
                                             f"anterior, com a hora que ele põe quando não a tem (a meia-noite da Europa "
                                             f"vista de Brasília)") if x)
            if len(ex) < 3:
                ex.append(f"{j['m']} x {j['v']} (ogol {j['data']}, RSSSF {r['data']})")
            j["data_ogol"], j["data"] = j["data"], r["data"]
            mudou += 1
        elif dif == 0:
            iguais += 1
        else:
            outra += 1
    ocorr.append(f"data dos {len(alvo)} jogos do ogol com a hora desconhecida, pela RSSSF: {mudou} ficam com o dia seguinte, "
                 f"o da RSSSF" + (f" (ex.: {'; '.join(ex)})" if ex else "") + f"; {iguais} com a mesma data nas duas"
                 + (f"; {outra} com outra diferença (fica a do ogol)" if outra else "")
                 + (f"; {sem} sem o jogo com a data exata na RSSSF (fica a do ogol, que pode estar 1 dia antes)" if sem else ""))


# ------------------------------------------------------------------ artilheiros
# clube da lista de artilheiros da RSSSF que o cadastro não reconhece sozinho: (temporada ou None, nome) -> chave
ARTILHEIROS_CLUBE: dict[tuple, str] = {}


def artilheiros(ocorr) -> list[dict]:
    """litotops.html (RSSSF), de 1991 a 2025: "1991/92 Vaidotas Slekys      (Ekranas Panevezys)    14"; os empates nas
    linhas seguintes, sem o ano; por dois clubes ("Zalgiris,Inkaras"), o primeiro."""
    txt = texto_rsssf(DADOS / "rsssf" / "litotops.html")
    res, t = [], None
    for l in txt.split("\n"):
        m = re.match(r"^(\d{4}(?:/\d{2})?)?\s+(\S.*?)\s+\((.*?)\)\s+(\d+)\s*$", l)
        if not m:
            continue
        if m.group(1):
            t = m.group(1) if m.group(1) in TEMPORADAS_ORDEM else None
        if t is None:
            continue
        jogador, clube_txt = m.group(2).strip(), m.group(3).strip()
        if "," in clube_txt:
            ocorr[t].append(f"artilheiro por dois clubes na temporada ({clube_txt}): fica o primeiro")
        primeiro = re.split(r"\s*,\s*", clube_txt)[0]
        c = ARTILHEIROS_CLUBE.get((t, primeiro)) or ARTILHEIROS_CLUBE.get((None, primeiro)) or nome_rs_1(primeiro, t)
        if c is None:
            ocorr[t].append(f"artilheiro com o clube sem cadastro na lista da RSSSF: {jogador} ({clube_txt})")
        res.append({"temporada": t, "jogador": ARTILHEIROS_NOME.get(jogador, jogador),
                    "clube": clubes.exibicao(c) if c else None, "gols": int(m.group(4)),
                    "fonte": "RSSSF (tablesl/litotops.html)"})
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
    # (o clube que desistiu no meio da temporada seguinte, com os jogos anulados e fora da tabela, jogou a temporada: não
    # caiu na anterior; BEL1-001)
    for t, (c, _) in ANULADOS_OGOL.items():
        if t in clubes_de:
            clubes_de[t].add(c)
    ogol = {t: carregar_ogol(t) for t in LIGA + [PROXIMA]
            if t >= OGOL_DESDE and (DADOS / "ogol" / f"ltu1_{t}.json").exists()}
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
        for d, m, v, gm, gv, fase, obs, fonte in (lista if t in ogol else []):
            ogol[t].append({"data": d, "hora": None, "m": m, "v": v, "nm": m, "nv": v, "gm": gm, "gv": gv, "rodada": None,
                            "fonte": fonte, "fonte_id": None, "ogol": {"fase": "", "resultado": "", "id": None},
                            "fase": fase, "grupo": None, "especial": None, "obs": obs, "pen": None, "regular": False,
                            "fase_fixa": fase})

    mapa_espn = votar_espn(ogol, espn)
    for t in RODADA_DA_RSSSF:   # (2005-2007: a rodada do ogol não vai além da 12ª; a da RSSSF, pelo par e pelo placar)
        rodadas_pela_rsssf(t, ogol[t], clubes_de[t], ocorr[t])

    for t in LIGA:
        ocorr[t].extend(EXPLICACOES.get(t, []))
        if t in LINK_TEMPORADA_MOTIVO:
            ocorr[t].append(f"link corrigido: {LINK_TEMPORADA_MOTIVO[t]}")
        ocorr[t].extend(f"{c}: {m}" for (t_, _), (c, m) in NOME_TEMPORADA.items() if t_ == t)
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
                if t in OGOL_SO_1A_FASE and j["fase"] != "Fase regular":
                    continue   # (2008: o ogol só tem a 1ª fase; os grupos finais ficam com as datas da RSSSF)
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
            est = (liga_wiki_fases if len(tabelas_liga(W)) > 1 else liga_wiki)(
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
        if t in DESEMPATE_TITULO:   # o jogo extra pelo título (1994/95), fora da tabela da liga
            m_, v_, gm_, gv_, d_, obs_ = DESEMPATE_TITULO[t][:6]
            est["jogos"] = list(est["jogos"])
            est["jogos"].append({"m": m_, "v": v_, "nm": m_, "nv": v_, "gm": gm_, "gv": gv_, "fase": "Desempate", "grupo": None,
                                 "rodada": None, "data": d_, "hora": None, "fonte": "RSSSF", "fonte_id": None,
                                 "especial": None, "pen": None, "obs": obs_,
                                 "autores_rs": DESEMPATE_TITULO[t][6] if len(DESEMPATE_TITULO[t]) > 6 else None})
            est["formato"] += "; desempate pelo título em jogo extra"
            ocorr[t].append(f"{m_} {gm_}-{gv_} {v_}: jogo extra pelo título ({obs_})")
        if t in MATA_MATA_RS:   # o mata-mata pelo título depois da liga (1991), fora da tabela da liga
            est["jogos"] = list(est["jogos"])
            for fase_, d_, m_, v_, gm_, gv_, obs_ in MATA_MATA_RS[t]:
                est["jogos"].append({"m": m_, "v": v_, "nm": m_, "nv": v_, "gm": gm_, "gv": gv_, "fase": fase_, "grupo": None,
                                     "rodada": None, "data": d_, "hora": None, "fonte": "RSSSF", "fonte_id": None,
                                     "especial": None, "pen": None, "obs": obs_})
            fin_ = next(j for j in est["jogos"] if j["fase"] == "Final")
            ter_ = next(j for j in est["jogos"] if j["fase"] == "Disputa do 3º lugar")
            topo_ = [c for j in (fin_, ter_) for c in ((j["m"], j["v"]) if j["gm"] > j["gv"] else (j["v"], j["m"]))]
            base_ = [x["clube"] for x in est["etapas"][0]["tb"]["ativos"]]
            est["ordem"] = topo_ + [c for c in base_ if c not in topo_]
            est["fonte_ordem"] = ("RSSSF (o mata-mata: o campeão, o vice, o 3º e o 4º) + Wikipédia (os outros, pela ordem da "
                                  "liga)")
            est["formato"] = ("turno único (14 jogos); depois, semifinais em ida e volta entre os 4 primeiros, a disputa do "
                              "3º lugar e a final em jogo único; os números da classificação são os da liga")
            ocorr[t].append("mata-mata pelo título (RSSSF, " + rsssf_nome(t) + ".html, com as datas): " + "; ".join(
                f"{f_.lower()} {m_} {gm_}-{gv_} {v_}" for f_, _, m_, v_, gm_, gv_, _ in MATA_MATA_RS[t]))
        etapas, jogos = est["etapas"], est["jogos"]
        era_ogol = est["ogol"]
        unica = len(etapas) == 1
        # tabela da RSSSF (a página da temporada) para conferir a da Wikipédia, casada pelo nome e, no que sobrar, pelos
        # números; nunca pela posição (CL4-037: em 2019/20 a posição trocava LASK e Red Bull Salzburg)
        # (cada fase com a tabela da RSSSF do mesmo tamanho que casa: os dois grupos; a fase regular, o play-off e o
        # play-out desde 2015/16)
        livres = tabelas_rsssf(t)   # a RSSSF tem a tabela de todas as temporadas (roemhist e as páginas de temporada)
        if t in ANULADOS_OGOL:   # (a linha do clube que saiu, que a RSSSF deixa embaixo da tabela: 2026)
            livres = [[x for x in tb_ if nome_rs_1(x["nome"], t) != ANULADOS_OGOL[t][0]] for tb_ in livres]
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
            # ---- decididos fora de campo (sem placar no ogol): placar da matriz da Wikipédia
            nao_jogados = []
            for j in jogos:
                chave_d = (t, j["m"], j["v"], j["data"]) if (t, j["m"], j["v"], j["data"]) in DECIDIDOS else (t, j["m"], j["v"])
                if chave_d in DECIDIDOS and len(chave_d) == 4 and not j.get("especial"):
                    j["gm"], j["gv"], motivo = DECIDIDOS[chave_d]
                    j["especial"], j["obs"] = "awd", f"resultado decidido fora de campo: {motivo}"
                    ocorr[t].append(f"{j['m']} x {j['v']} ({j['data']}): fica {j['gm']}-{j['gv']} ({motivo})")
                    continue
                if j["gm"] is not None or (t, j["m"], j["v"], j["data"]) in MESA or j.get("especial") == "n/p":
                    continue   # (o anulado do clube excluído fica sem placar: ANULADOS_OGOL)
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
                ocorr[t].append(f"{j['m']} x {j['v']} ({j['data'] or 'sem data no ogol'}): {j['ogol']['resultado']} no ogol; "
                                f"fica {j['gm']}-{j['gv']} pela matriz da Wikipédia")
            for j in nao_jogados:   # "ANU" sem o jogo na matriz nem nas tabelas: não houve
                jogos.remove(j)
                for e in etapas:
                    if j in e["jogos"]:
                        e["jogos"].remove(j)
                if len(nao_jogados) <= 5:
                    ocorr[t].append(f"{j['m']} x {j['v']} ({j['data']}, rodada {j['rodada']}): \"ANU\" no ogol, sem o jogo na "
                                    f"matriz da Wikipédia e nas tabelas (não jogado nem contado): fora do pacote")
            if len(nao_jogados) > 5:   # (2026: os jogos do Riteriai depois da expulsão)
                ocorr[t].append(f"{len(nao_jogados)} jogos \"ANU\" no ogol, sem o jogo na matriz da Wikipédia, nas tabelas e na "
                                f"RSSSF (não jogados nem contados), fora do pacote: rodadas "
                                f"{min(j['rodada'] or 0 for j in nao_jogados)} a {max(j['rodada'] or 0 for j in nao_jogados)}; "
                                "ex.: " + "; ".join(f"{j['m']} x {j['v']} ({j['data']})" for j in nao_jogados[:3]))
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
            # (na ordem dos clubes: o conjunto sozinho muda de ordem a cada execução)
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
                if str(j["ogol"]["id"]) in PLACAR_OGOL_CERTO:   # (o placar do ogol, que a RSSSF confirma)
                    j["obs"] = "; ".join(x for x in (j["obs"], PLACAR_OGOL_CERTO[str(j["ogol"]["id"])]) if x)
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
            for a, b, nota in awd_rsssf(t, cs_rs):
                cand = [j for j in jogos if j["m"] in a and j["v"] in b and j["fonte"] == "ogol"]
                aw = re.search(r"awarded (\d+)[-:](\d+)", nota)
                if len(cand) > 1 and aw:
                    cand = [j for j in cand if (j["gm"], j["gv"]) == (int(aw.group(1)), int(aw.group(2)))]
                if any(j["especial"] == "awd" for j in cand):   # (já resolvido: sem placar no ogol, ou DECIDIDOS)
                    continue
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
            for (m, v), pl in mz_w.items():
                if not unica or not {m, v} <= {x["clube"] for x in e0["tb"]["ativos"]} | {ANULADOS_OGOL.get(t, ("",))[0]}:
                    continue
                # (com o ogol completo, só os jogos anulados do clube que desistiu, que ele não tem: 2010)
                if completo_ and ANULADOS_OGOL.get(t, ("",))[0] not in (m, v):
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
                             "obs": f"jogo anulado ({gm}-{gv} em campo, pela matriz da Wikipédia; sem data): {ANULADOS_OGOL[t][1]}",
                             "campo_np": (gm, gv)}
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
            # a data e a rodada dos jogos que entraram pela matriz (ou anulados), pela RSSSF: o mesmo par e o mesmo placar (nos
            # anulados, o par), quando é um jogo só da RSSSF que não casou com o ogol
            rs_sobra = [r for r in rodadas_rsssf(t)]
            cs_x = cs_rs | ({ANULADOS_OGOL[t][0]} if t in ANULADOS_OGOL else set())
            for r in rs_sobra:
                r["A"], r["B"] = nome_rs_curto(r["a"], cs_x, t), nome_rs_curto(r["b"], cs_x, t)
            usados_rs = {(j["m"], j["v"], j["data"]) for j in jogos if j["data"]}
            com_data_rs = 0
            for j in [x for x, _ in novos] + anulados_t:
                if j["data"]:
                    continue
                cand = [r for r in rs_sobra if j["m"] in r["A"] and j["v"] in r["B"] and r["data"]
                        and (r["gm"], r["gv"]) == (j.get("campo_np") or (j["gm"], j["gv"]))]
                # (sem os jogos da RSSSF que já são um jogo do ogol do mesmo par, com até 3 dias de diferença: a RSSSF às
                # vezes dá a data da rodada)
                cand = [r for r in cand if not any((j["m"], j["v"]) == u[:2] and abs((date.fromisoformat(u[2]) -
                                                                                      date.fromisoformat(r["data"])).days) <= 3
                                                   for u in usados_rs)]
                if len(cand) == 1:
                    j["data"], j["rodada"] = cand[0]["data"], cand[0]["rodada"]
                    j["obs"] = (j["obs"] or "").replace("; sem data", "").replace(", sem data", "") + \
                        f"; data e rodada da RSSSF ({cand[0]['data']}, rodada {cand[0]['rodada']})"
                    j["fonte"] += " + RSSSF"
                    com_data_rs += 1
                    for k_, l_ in enumerate(ocorr[t]):   # (a ocorrência do jogo que entrou pela matriz ganha a data)
                        if l_.startswith(f"{j['m']} x {j['v']}") and "o ogol não tem o jogo" in l_ and l_.endswith("sem data"):
                            ocorr[t][k_] = l_[:-len("sem data")] + f"com a data e a rodada da RSSSF ({cand[0]['data']})"
                            break
            if com_data_rs:
                ocorr[t].append(f"{com_data_rs} jogos que entraram pela matriz da Wikipédia (ou anulados) com a data e a rodada da "
                                f"RSSSF (o mesmo par e o mesmo placar)")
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
                if not j["fase"].startswith("Play-off") and j["especial"] != "n/p":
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
            casar_rsssf(t, etapas, jogos, pts, ocorr[t])   # rodada, data e o 3º placar (1991 a 2004)
            for e in etapas:
                resolver_wo(e, pts, ocorr[t])
            if t in ANULADOS_OGOL:   # os jogos anulados do clube que desistiu, que só a RSSSF tem (1998/99): n/p
                an_c, an_m = ANULADOS_OGOL[t]
                cs_an = {x["clube"] for e in etapas for x in e["tb"]["ativos"]} | {an_c}
                n_an = 0
                for r in rodadas_rsssf(t):
                    a_, b_ = nome_rs_curto(r["a"], cs_an, t), nome_rs_curto(r["b"], cs_an, t)
                    if len(a_) != 1 or len(b_) != 1 or an_c not in a_ | b_:
                        continue
                    m_, v_ = a_.pop(), b_.pop()
                    j = {"m": m_, "v": v_, "nm": r["a"], "nv": r["b"], "gm": None, "gv": None, "fase": etapas[0]["fase"],
                         "grupo": None, "rodada": r["rodada"], "data": r["data"], "hora": None, "fonte": "RSSSF",
                         "fonte_id": None, "especial": "n/p", "pen": None,
                         "obs": f"jogo anulado ({r['gm']}-{r['gv']} em campo, pela RSSSF): {an_m}"}
                    etapas[0]["jogos"].append(j)
                    if jogos is not etapas[0]["jogos"]:
                        jogos.append(j)
                    n_an += 1
                ocorr[t].append(f"{n_an} jogos do {an_c} anulados (n/p, sem placar; o de campo na observação; a matriz da "
                                f"Wikipédia não os tem, a RSSSF sim): {an_m}")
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
        fin_ = sorted((j for j in jogos if j["fase"] in ("Desempate da final", "Desempate") and j["gm"] is not None
                       and j["gm"] != j["gv"]),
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
        if t in INTERROMPIDA:   # 1998/99: sem rebaixamento (o campeão foi declarado: CAMPEAO_DECLARADO)
            for c in sorted(rebaixados):
                ocorr[t].append(f"{c} não está na temporada seguinte, mas não caiu (temporada interrompida, sem "
                                f"rebaixamento): {NAO_REBAIXADOS.get((t, c), 'sem o motivo nas fontes')}")
            rebaixados = set()
        campeao = None if t in INTERROMPIDA and t not in CAMPEAO_DECLARADO else ordem[0]
        nome_rs = camp_rs.get(t)
        if (nome_rs or campeao) and campeao_rs(nome_rs, t) != campeao:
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
            tab["classificacao_final"].append({
                "temporada": t, "posicao": pos, "clube": clubes.exibicao(c), "jogos": j_, "vitorias": v_, "empates": e_,
                "derrotas": d_, "gols_pro": gp, "gols_contra": gc, "pontos": p + aj, "ajuste_pontos": aj,
                "situacao": "campeao" if c == campeao else "rebaixado" if c in rebaixados else None,
                "fonte": est["fonte_ordem"], "observacao": "; ".join(obs) or None})

        # ---- autores dos gols pelas rodadas da RSSSF (2004, 2006, o começo de 2007, 2022 e 2026, onde a página traz;
        # ajustes de 25/12/2026): o mesmo par, a rodada ou a data, o mesmo placar e a conta que fecha
        if ano_inicio(t) >= 1990:
            cs_au = {j["m"] for j in jogos} | {j["v"] for j in jogos}
            n_au, av_au, conf_au = rsssf_autores.ligar(jogos, rodadas_rsssf(t), lambda s_: nome_rs_curto(s_, cs_au, t),
                                                       ja_tem=lambda j_: bool(j_.get("autores_rs")))
            ocorr[t].extend(rsssf_autores.resumo(jogos, n_au, av_au, conf_au))

        # ---- data dos jogos do ogol com a hora desconhecida, pela RSSSF (ajustes de 25/12/2026)
        if era_ogol:
            data_hora_desconhecida(t, jogos, ocorr[t])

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
            f"os pontos oficiais são os do grupo da primavera mais os de bônus {BONUS.get(t, '')} ("
            + "; ".join(f"{c} {v}" for c, v in bonus.items()) + "); os números da classificação somam o outono e a "
            "primavera, e a diferença para os pontos oficiais fica em ajuste_pontos" if bonus else "",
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
            "formato": est["formato"] + (f"; {INTERROMPIDA_TEXTO[t]}" if t in INTERROMPIDA else ""),
            "campeao": clubes.exibicao(campeao) if campeao else None,
            "vice": clubes.exibicao(ordem[1]) if campeao else None,
            "co_campeao": None,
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
                               "criterio": "pontos, saldo de gols" if grupo_ else "jogo único; empate, jogo extra"}
                continue
            ida_volta = f.startswith("Play-off") or (t in MATA_MATA_RS and f == "Semifinal")   # (as semifinais de 1991)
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

    linhas_rel += montar_antigas(tab, nomes, ocorr, camp_rs)   # 1922 a 1938/39: as tabelas finais e as finais
    linhas_rel += montar_1990(tab, nomes, ocorr, camp_rs)      # 1990: a liga e o mata-mata
    for x in tab["classificacao_final"]:   # quem só está nas tabelas (a seleção de 1953, sem jogos): o nome da Wikipédia
        if x["clube"] not in nomes:
            nomes[x["clube"]][f"wikipedia:{x['clube']}"].add(x["temporada"])
    if (set(CORRIGE_MATRIZ) | set(CORRIGE_PAR_MATRIZ)) - USADOS_MATRIZ:
        raise SystemExit(f"correção da matriz sem o jogo: {sorted((set(CORRIGE_MATRIZ) | set(CORRIGE_PAR_MATRIZ)) - USADOS_MATRIZ)}")
    for c, (cidade, pais) in sorted(clubes.CLUBES.items()):
        if c in nomes:
            tab["clubes"].append({"clube": clubes.exibicao(c), "regiao": None, "cidade": cidade, "pais": pais,
                                  "nomes_fonte": "|".join([f"{k}:{faixa(v)}" for k, v in sorted(nomes[c].items())]
                                                          + [f"epoca:{n}:{a}-{b}" if a != b else f"epoca:{n}:{a}"
                                                             for n, a, b in EPOCAS.get(clubes.exibicao(c), [])])})
    tab["paises"] = [{"codigo": "LTU", "nome": "Lituânia", "confederacao": "UEFA"}]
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


def relatorio(linhas, ocorr, tab, criterios, mapa_espn) -> None:
    jogos = len(tab["partidas"])
    gols = sum(int(x["gols_mandante"] or 0) + int(x["gols_visitante"] or 0) for x in tab["partidas"])
    com_data = sum(1 for x in tab["partidas"] if x["data"])
    com_rodada = sum(1 for x in tab["partidas"] if x["rodada"])
    cr = Counter(c for c, _ in criterios.values())
    out = [
        "# Campeonato Lituano — coleta de dados", "",
        "Gerado por `python coleta/ltu-1/importar.py`. Pacote em `data/coleta/ltu-1/pacote/`.", "",
        f"**Edições:** {len(linhas)}, de 1922 a 2026: os títulos da Lituânia independente na lista da RSSSF (\"as "
        "independent state\"). O campeonato de 1922 a 1938/39 (a liga de Kaunas em 1922 e 1923; grupos regionais e final de "
        "1924 a 1930 e em 1935; liga nacional nos outros anos; \"1937\" é a 1ª temporada de outono a primavera, como na "
        "RSSSF) e o de desde 1990 (1990 com a Aukščiausioji lyga e o mata-mata de 8; outono-primavera de 1991/92 a 1998/99; "
        "o outono de transição de 1999; ano civil desde 2000). Ficam de fora 1939/40 (abandonada), 1941 e 1943/44 "
        "(incompletas), 1942 e 1942/43 (guerra), a liga da RSS da Lituânia (1945-1989), o grupo B de 1996/97 (2º nível pela "
        "RSSSF), as barragens com a I Lyga e 2027.", "",
        f"**Total:** {jogos} jogos ({com_data} com data, {com_rodada} com rodada), {gols} gols, {len(tab['clubes'])} clubes, "
        f"{len(tab['gols'])} gols com autor ({sum(1 for g in tab['gols'] if g['fonte'] != 'RSSSF')} no mata-mata de 1990, "
        f"pela Wikipédia em lituano, e {sum(1 for g in tab['gols'] if g['fonte'] == 'RSSSF')} pela RSSSF: o jogo extra de "
        "1994/95 e as rodadas de 2004, 2006, do começo de 2007, de 2022 e de 2026). Sem a ESPN e sem o football-data (não "
        "têm a liga lituana): sem cartões, e sem autores dos gols nas outras temporadas. De 1922 a 1938/39, só as tabelas "
        "finais e os placares das finais, dos desempates e dos jogos regionais sem tabela.", "",
        "**Fontes:**",
        "- ogol (zerozero, \"liga-lituana\"): base dos jogos desde 2005, com data, hora (a do ogol, que vem no "
        "horário de Brasília, convertida para a local; a que cai no dia seguinte fica sem hora) e rodada (as edições "
        "de 1990 a 2004 vêm vazias; 2007 sem a rodada, que fica a da RSSSF); calendários em `data/cache/ogol-ltu-1/`;",
        "- Wikipédia (en): a matriz de resultados (base dos jogos de 1991 a 2004, sem datas; depois, conferência jogo a "
        "jogo) e as tabelas (ordem oficial, punições, notas); antes da guerra, as tabelas (cópia da RSSSF), conferidas com "
        "a RSSSF; Wikipédia (lt): o mata-mata de 1990 (\"1990 m. Lietuvos futbolo lyga\");",
        "- RSSSF: as tabelas finais e os placares das finais de 1922 a 1938/39 (tablesl/litohist.html), a página de cada "
        "temporada (lito90.html a lito99b.html, lito00.html a lito09.html, lito2010.html a lito2026.html: as tabelas; os "
        "jogos rodada a rodada de 1991, 1991/92, 1995/96, 1996/97 e de 1997/98 a 2026, menos 2011, 2012 e 2025, com a rodada "
        "e a data dos jogos da matriz e o voto na conferência do ogol; o mata-mata de 1991 e o jogo extra de 1994/95; os "
        "autores dos gols, debaixo de cada jogo, em 2004, 2006, no começo de 2007, em 2022 e em 2026, só no jogo do mesmo par "
        "e do mesmo placar, quando a conta fecha: `coleta/lva-1/rsssf_autores.py`), a lista de campeões "
        "(litochamp.html) e a de artilheiros (litotops.html).", "",
        "**Regras:** cada tabela publicada (Wikipédia e RSSSF, casadas pelo nome e pelos números) é comparada com a tabela "
        "calculada dos jogos. Placar do ogol diferente da matriz da Wikipédia: as trocas pela matriz só ficam quando "
        "melhoram a conferência da temporada inteira (trava do isr-1); com a RSSSF como 3ª fonte, as correções ficam "
        "listadas. Rebaixado = clube que não está na temporada seguinte, depois de buscar o motivo (fusão, desistência, "
        "licença negada e exclusão não são queda em campo: D-18). Clube excluído com os resultados anulados: os jogos ficam "
        "sem placar (n/p) e ele fica no fim, sem números. Pontos: 2 por vitória até 1994/95, 3 desde 1995/96. Nas edições "
        "com grupos regionais, mata-mata ou jogo extra, os números da classificação são os da liga ou dos grupos (o "
        "mata-mata e os desempates ficam fora, como as finais da lva-1), e a ordem é a do título: o campeão, o vice e os "
        "eliminados em cada fase.", "",
        "**Formatos:** 1922 e 1923, a liga de Kaunas; 1924 a 1930 e 1935, grupos regionais (Kaunas, Klaipėda, Šiauliai e "
        "outros) e o mata-mata entre os campeões (duas finais em 1926; semifinais e a final em dois jogos em 1930; das "
        "oitavas à final em 1935); 1931 a 1934, 1936, \"1937\", 1937/38 e 1938/39, liga nacional (jogo extra pelo título em "
        "1932, 1934 e 1937/38); 1990, a Aukščiausioji lyga e o mata-mata de 8 com os clubes da Liga Báltica; 1991, turno "
        "único e mata-mata dos 4 primeiros; 1991/92 a 1994/95, liga (jogo extra em 1994/95); 1992/93 e 1995/96, 1ª fase e "
        "depois o grupo do título e o de rebaixamento (1995/96 com o bônus do outono); 1996/97, o grupo A em quatro turnos "
        "(o grupo B, 2º nível, fora); 1997/98 a 2026, liga de dois a quatro turnos; 2016 a 2019, fase regular em quatro "
        "turnos e o grupo do título com 6 clubes, em turno único.", "",
        f"**Desempate:** o critério calculado que reproduz a ordem oficial (saldo em {cr['saldo']} tabelas, confronto direto "
        f"em {cr['confronto']}, número de vitórias em {cr['vitorias']}; antes da guerra e em 1990, a ordem publicada).", "",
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
        "- Cadastro em `coleta/comum-europa/clubes_ltu.py` (identidade 1, Guilherme, 23/12/2026): um clube por artigo da "
        "Wikipédia (em inglês), seguindo os redirecionamentos de 23/12/2026 (o Žalgiris de 1947 e o refundado em 2009 num "
        "só; o Banga Kaunas, o FK Kaunas e o Žalgiris Kaunas de 1999 com o FBK Kaunas; o Granitas e o Aras com o Atlantas; "
        "o Sakalas de 1991 a 1994/95, o Kareda-Sakalas e o Kareda com o FK Kareda; o Elektronas e o Tauras-Karšuva com o Tauras Tauragė; o "
        "Jovaras com o FK Mažeikiai, separado do ROMAR Mažeikiai; o Snaigė com o Dainava Alytus; o Spyris com o Kauno "
        "Žalgiris; o FK Trakai com o Riteriai; o Ardena e o Polonija com o Polonia Wilno). O \"Tauras Šiauliai\" (1990 a "
        "1991/92) fica à parte.",
        "- O \"Sakalas Šiauliai\" de antes da guerra (1935 e 1937/38) e o de 2001 a 2003 (o link \"Sakalas Šiauliai\") têm "
        "chave própria (PE-29, decisão do Guilherme, 24/12/2026: separar), porque as fontes discordam: o link redireciona "
        "para o FC Šiauliai, cujo artigo é o do clube de 2004 a 2016; a nota do topo desse artigo manda o clube de 1935 a "
        "2003 para o FK Kareda; a RSSSF (lito01.html) diz que o de 2001 é o Klevas Šiauliai renomeado. Até 23/12/2026 ficava "
        "com o FK Kareda. Com a troca, o Kareda não está em 2001: a exclusão de 2000 (time-satélite) não é queda (D-18).",
        "- Times B e satélites que jogaram a mesma liga que o principal ficam à parte (LFLS Kaunas II, Spielvereinigung "
        "Klaipėda II, Žalgiris-2, Žalgiris-Volmeta).",
        "- Renomeações que a RSSSF dá como o mesmo clube e a Wikipédia separa (identidade 1; os clubes não caem na troca): "
        "o FK Mažeikiai (Jovaras) e o ROMAR Mažeikiai (1992/93); o Žalgiris-2, o Žalgiris-Volmeta (1996/97) e o Geležinis "
        "Vilkas (1997/98), que voltou a ser Žalgiris-2 em 1998/99; o Lokomotyvas Vilnius e o Ardena (Polonia Wilno, desde "
        "a 4ª rodada de 1999).",
        "- Nas fontes sem link (ogol, RSSSF), o código do ogol e os padrões do cadastro; os nomes curtos da RSSSF entre os "
        "clubes da temporada (`nome_rs_curto`, RSSSF_NOMES por temporada).",
        "- Os nomes de cada fonte, com as temporadas, estão em `nomes_fonte` do `clubes.csv`.", "",
        "## O que não deu para coletar", "",
        "- **Jogos de 1922 a 1938/39:** só as tabelas finais (a RSSSF e a Wikipédia) e os placares das finais e dos "
        "desempates, sem datas; fonte para depois: os jornais da época (\"Lietuvos sportas\") e o lfe.lt.",
        "- **1990:** a Aukščiausioji lyga só tem a tabela (sem matriz em nenhuma fonte achada); os jogos dos clubes lituanos "
        "na Liga Báltica ficam fora (só citados).",
        "- **Datas de 1991 a 2004:** a RSSSF dá a data de cada rodada, muitas vezes como intervalo de dias (\"16-17 Aug\"): "
        "esses jogos (1991, 1991/92, 1995/96 e 1996/97) ficam sem data, com \"data entre ... (a página dá só o intervalo)\" "
        "na observação (D-228); de 1992/93 a 1994/95 a RSSSF só tem as tabelas, e os jogos da matriz ficam sem data e sem "
        "rodada.",
        "- **Data dos jogos do ogol sem hora (2005 a 2007):** o ogol dá o dia anterior (a meia-noite da Europa vista de "
        "Brasília); fica a data da RSSSF quando ela tem o jogo com o dia seguinte; sem ela, a do ogol, que pode estar 1 dia "
        "antes.",
        "- **Autores dos gols:** só onde a RSSSF os traz, em 2004, 2006, no começo de 2007, em 2022 e em 2026 (lidos nos "
        "ajustes de 25/12/2026), além do mata-mata de 1990 e do jogo extra de 1994/95; nas outras temporadas nenhuma fonte em "
        "lote os tem.",
    ]
    RELATORIO.parent.mkdir(parents=True, exist_ok=True)
    RELATORIO.write_text("\n".join(out) + "\n", encoding="utf-8")


# ------------------------------------------------------------------ antes da guerra (1922-1938/39)
# temporadas de grupos regionais e mata-mata (as outras são uma liga só); nelas não há rebaixamento
REGIONAIS = {"1924", "1925", "1926", "1927", "1928", "1929", "1930", "1935"}
# a temporada seguinte para o rebaixamento (só entre ligas nacionais; 1939/40, fora do escopo, só para saber quem jogou)
SEGUINTE_ANTIGA = {"1931": "1932", "1932": "1933", "1933": "1934", "1936": "1937", "1937": "1937/38",
                   "1937/38": "1938/39", "1938/39": "1939/40"}
# o grupo de cada título de seção da litohist.html (normalizado, sem "group")
GRUPOS_HIST = {"kaunas": "Kaunas", "klaipeda": "Klaipėda", "klaipeda miestu zona": "Klaipėda (cidade)",
               "klaipeda krasto zona": "Klaipėda (interior)", "siauliai": "Šiauliai", "suduva": "Sūduva",
               "panevezys": "Panevėžys", "ukmerge": "Ukmergė", "zemaitija": "Žemaitija"}
# a seção "Final" que é a final de um grupo (1935: a final do grupo de Kaunas, entre os dois empatados em pontos):
# (temporada, nº da seção "Final" na temporada) -> grupo
FINAL_DO_GRUPO = {("1935", 0): "Kaunas"}
# a ordem das fases do mata-mata, da última para a primeira (os eliminados mais tarde ficam mais acima)
ORDEM_KO = ["Final", "Semifinal", "Quartas de final", "Oitavas de final", "Final regional"]
# o que a RSSSF e a Wikipédia contam de cada temporada antiga: temporada -> texto (vai no formato e nas ocorrências)
ANTIGAS_TEXTO = {
    "1926": ("duas finais: o Kovas venceu o LFLS Šiauliai (2:0) e o KSS Klaipėda (3:2) (RSSSF e Wikipédia, sem datas); o "
             "vice é o KSS, o adversário da última"),
    "1927": "o grupo de Šiauliai só tem a ordem (LFLS Šiauliai e Makabi Šiauliai), sem números nem jogos (RSSSF)",
    "1928": ("a final regional de Klaipėda (o KSS venceu o Pagėgiai, pela Wikipédia) não tem o placar em nenhuma fonte: fica "
             "fora; o campeão de Šiauliai não foi a Klaipėda (Wikipédia: \"Šiauliai Champion didn't arrive to "
             "Klaipėda\"), e a final foi só KSS x LFLS Kaunas"),
    "1930": "a final em dois jogos (1:1 e 3:1, RSSSF e Wikipédia, sem datas nem mando)",
    "1934": "o desempate pelo título em dois jogos (2:2 e 5:1, RSSSF e Wikipédia), com o MSK e o LFLS empatados em pontos",
    "1935": ("o grupo de Kaunas acabou com o Kovas e o MSK empatados em pontos, e o Kovas ganhou a final do grupo (2:1 em "
             "campo e a vitória dada a ele, \"(2:1) +:-\" na RSSSF); a vitória do Sakalas sobre o Šaulys Panevėžys nas "
             "quartas foi por W.O. (\"+:-\")"),
    "1938/39": ("o Švyturys Klaipėda jogou só 7 jogos: a Alemanha anexou Klaipėda em março de 1939 (RSSSF: \"Germany "
                "Invasion in Klaipeda\"); o KSS mudou-se para Telšiai (KSS Klaipėda/Telšiai)"),
}
NAO_REBAIXADOS.update({
    ("1938/39", "Švyturys Klaipėda"): ("saiu no meio da temporada, com a anexação de Klaipėda pela Alemanha em março de "
                                       "1939 (RSSSF, litohist.html: \"Germany Invasion in Klaipeda\"; 7 jogos): não caiu "
                                       "em campo"),
})
NOME_TEMPORADA.update({
    ("1922", "LFLS Kaunas II"): ("LFLS Kaunas II", "o LFLS Kaunas II, o time B do LFLS, tem o link do LFLS Kaunas na "
                                                   "Wikipédia, mas jogou a mesma liga que ele (o artigo do clube: \"LFLS "
                                                   "second team ... won third place in 1922\"): clube à parte"),
    ("1922", "LFLS Kaunas I"): ("LFLS Kaunas", "o LFLS Kaunas I é o LFLS Kaunas (o time principal)"),
    ("1927", "Spielvereiningung Klaipėda II"): ("Spielvereinigung Klaipėda II", "o time B do Spielvereinigung, com o mesmo "
                                                                               "link vermelho, jogou o mesmo grupo: "
                                                                               "clube à parte"),
})
LINHA_HIST = re.compile(r"^\s*(\d+)[.\s]\s*(\S.*?)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s*-\s*(\d+)\s+(-?\d+)\s+(\d+)"
                        r"\s*(\*)?\s*$")
LINHA_HIST_SO = re.compile(r"^\s*(\d+)\s+([A-Za-z][^\d]*?)\s*$")   # "1 LFLS Siauliai": só a ordem
JOGO_HIST = re.compile(r"^\s+(\S.*?)\s+-\s+(\S.*?)\s{2,}(\S.*?)\s*$")


def secao_hist(t: str) -> str:
    """O trecho da temporada na litohist.html da RSSSF: da linha "1926" (ou "1937/38") até a próxima temporada."""
    linhas = texto_rsssf(DADOS / "rsssf" / "litohist.html").split("\n")
    i = next(k for k, l in enumerate(linhas) if l.strip() == t)
    fim = next((k for k in range(i + 1, len(linhas)) if re.match(r"^\d{4}(?:/\d{2})?\s*$", linhas[k].strip())), len(linhas))
    return "\n".join(linhas[i + 1:fim])


def _placares_hist(resto: str) -> list[tuple]:
    """"2:1" -> [(2, 1, None)]; "1:1  3:1" -> dois jogos; "+:-" -> W.O. (3, 0, (0, 0)); "(2:1)  +:-" -> W.O. com o placar
    de campo (3, 0, (2, 1))."""
    res, campo = [], None
    for tok in re.findall(r"\(\d+:\d+\)|\d+:\d+|[+-]:[+-]", resto):
        if tok.startswith("("):
            campo = tuple(map(int, tok[1:-1].split(":")))
        elif tok in ("+:-", "-:+"):
            res.append(((3, 0) if tok == "+:-" else (0, 3)) + (campo or (0, 0),))
            campo = None
        else:
            res.append(tuple(map(int, tok.split(":"))) + (None,))
    return res


def blocos_hist(t: str) -> list[dict]:
    """As seções da temporada na litohist.html, na ordem: o título (vazio na liga sem título), a fase e o grupo, as linhas
    da tabela e os jogos. "Promotion" (as barragens com a 2ª divisão) fica fora."""
    blocos, atual, n_final = [], None, 0
    regional = t in REGIONAIS
    for l in secao_hist(t).split("\n"):
        st = l.strip()
        if not st or st.startswith("Note:"):
            continue
        mt, ms = LINHA_HIST.match(l), LINHA_HIST_SO.match(l)
        mj = JOGO_HIST.match(l) if not mt else None
        if mt or (ms and not l.startswith("  ")):
            if atual is None:
                atual = {"cab": "", "fase": "Liga" if not regional else "Fase regional", "grupo": None, "linhas": [],
                         "jogos": []}
                blocos.append(atual)
            if mt:
                pos, nome, j, v, e, d, gp, gc, _, p, ast = mt.groups()
                atual["linhas"].append({"posicao": int(pos), "nome": nome.strip(), "jogos": int(j), "vitorias": int(v),
                                        "empates": int(e), "derrotas": int(d), "gols_pro": int(gp), "gols_contra": int(gc),
                                        "pontos": int(p), "marca": bool(ast)})
            else:
                atual["linhas"].append({"posicao": int(ms.group(1)), "nome": ms.group(2).strip(), "jogos": None,
                                        "vitorias": None, "empates": None, "derrotas": None, "gols_pro": None,
                                        "gols_contra": None, "pontos": None, "marca": False})
            continue
        if mj and atual is not None:
            for gm, gv, campo in _placares_hist(mj.group(3)):
                atual["jogos"].append({"a": mj.group(1).strip(), "b": mj.group(2).strip(), "gm": gm, "gv": gv,
                                       "campo": campo})
            continue
        if l.startswith(" "):   # (o clube da barragem sem placar: "  Makabi Siauliai")
            continue
        cab = st
        h = clubes._normal(cab)
        if "promotion" in h:
            fase, grupo = None, None
        elif h.endswith("group final"):
            fase, grupo = "Final regional", GRUPOS_HIST[h[:-len(" group final")].strip()]
        elif " group" in f" {h}":
            fase, grupo = "Fase regional", GRUPOS_HIST[re.sub(r"\s*group\s*", " ", h).strip()]
        elif h == "final":
            if (t, n_final) in FINAL_DO_GRUPO:
                fase, grupo = "Final regional", FINAL_DO_GRUPO[(t, n_final)]
            else:
                fase, grupo = ("Final" if regional else "Desempate"), None
            n_final += 1
        elif h == "semifinal":
            fase, grupo = "Semifinal", None
        elif h == "1/4 final":
            fase, grupo = "Quartas de final", None
        elif h == "1/8 final":
            fase, grupo = "Oitavas de final", None
        else:
            raise SystemExit(f"{t}: seção da litohist.html sem fase: {cab!r}")
        atual = {"cab": cab, "fase": fase, "grupo": grupo, "linhas": [], "jogos": []}
        blocos.append(atual)
    return [b for b in blocos if b["fase"]]


def clube_hist(nome: str, t: str) -> str:
    c = nome_rs_1(nome, t)
    if c is None:
        raise SystemExit(f"{t}: clube da litohist.html sem cadastro: {nome}")
    return c


def montar_antigas(tab: dict, nomes: dict, ocorr: dict, camp_rs: dict) -> list[tuple]:
    """As temporadas de 1922 a 1938/39: as tabelas finais da litohist.html da RSSSF (conferidas com as da Wikipédia, que
    as copia), sem os jogos da liga, e os jogos que a RSSSF lista com o placar: as finais, os desempates, o mata-mata de
    1930 e de 1935 e os jogos dos grupos regionais sem tabela (Šiauliai em 1928; Sūduva, Ukmergė e Žemaitija em 1935).
    Nas temporadas de liga, a classificação é a tabela (o vencedor do desempate em 1º). Nas de grupos regionais, a ordem é
    a do título (o campeão, o vice e os eliminados em cada fase do mata-mata) e depois a posição no grupo; os números são os
    dos grupos (o mata-mata fica fora, como as finais da lva-1)."""
    pts = DOIS
    linhas_rel = []
    elencos = {}
    for t in ENTREGUERRAS + ["1939/40"]:   # (quem jogou cada temporada: 1939/40 só para o rebaixamento de 1938/39)
        if t == "1939/40":
            sec = secao_hist(t).split("Spring")[0]
            elencos[t] = {clube_hist(m.group(2).strip(), t) for l in sec.split("\n") if (m := LINHA_HIST.match(l))}
            continue
        elencos[t] = {clube_hist(x["nome"], t) for b in blocos_hist(t) for x in b["linhas"]}
    for t in ENTREGUERRAS:
        oc = ocorr[t]
        oc.extend(EXPLICACOES.get(t, []))
        W = ler_wiki(t)
        for tb in W["tbs"]:
            for x in tb["times"]:
                if x["clube"].startswith("?"):
                    x["clube"] = clubes.esd(x["nome"], t) or x["clube"]
            tb["ativos"] = [x for x in tb["times"] if x["vitorias"] is not None or x["ajuste"]]
            for x in tb["ativos"]:
                if x["clube"].startswith("?"):
                    raise SystemExit(f"{t}: clube da Wikipédia sem cadastro: {x['clube']}")
        oc.extend(f"{c}: {m}" for (t_, _), (c, m) in NOME_TEMPORADA.items() if t_ == t)
        blocos = blocos_hist(t)
        regional = t in REGIONAIS
        conferidas = divergentes = 0
        usadas = set()
        grupos_pos = {}   # clube -> (posição no grupo, pontos, saldo, gols, grupo)
        numeros = {}
        jogos = []
        for b in blocos:
            for x in b["linhas"]:
                x["clube"] = clube_hist(x["nome"], t)
                nomes[x["clube"]][f"rsssf:{x['nome']}"].add(t)
            if b["linhas"]:
                tab_nums = [x for x in b["linhas"] if x["jogos"] is not None]
                for x in b["linhas"]:
                    tab["tabelas_publicadas"].append({
                        "temporada": t, "fase": b["fase"], "grupo": b["grupo"], "posicao": x["posicao"], "nome_fonte": x["nome"],
                        "clube": clubes.exibicao(x["clube"]), "jogos": x["jogos"], "vitorias": x["vitorias"],
                        "empates": x["empates"], "derrotas": x["derrotas"], "gols_pro": x["gols_pro"],
                        "gols_contra": x["gols_contra"], "pontos": x["pontos"], "fonte": rsssf_url(t)})
                    numeros[x["clube"]] = ([x["jogos"], x["vitorias"], x["empates"], x["derrotas"], x["gols_pro"],
                                            x["gols_contra"], x["pontos"]] if x["jogos"] is not None else None)
                    grupos_pos[x["clube"]] = (x["posicao"], -(x["pontos"] or 0),
                                              -((x["gols_pro"] or 0) - (x["gols_contra"] or 0)), -(x["gols_pro"] or 0),
                                              b["grupo"] or "")
                # a soma dos números da tabela
                for x in tab_nums:
                    if x["jogos"] != x["vitorias"] + x["empates"] + x["derrotas"]:
                        oc.append(f"tabela da RSSSF ({b['grupo'] or 'liga'}): {x['clube']} com {x['jogos']} jogos e "
                                  f"{x['vitorias']}-{x['empates']}-{x['derrotas']}")
                    if x["pontos"] != pts[0] * x["vitorias"] + pts[1] * x["empates"]:
                        oc.append(f"tabela da RSSSF ({b['grupo'] or 'liga'}): {x['clube']} com {x['pontos']} pontos para "
                                  f"{x['vitorias']}-{x['empates']}-{x['derrotas']} (fica o que a RSSSF dá)")
                if tab_nums and sum(x["gols_pro"] for x in tab_nums) != sum(x["gols_contra"] for x in tab_nums):
                    oc.append(f"tabela da RSSSF ({b['grupo'] or 'liga'}): a soma dos gols marcados "
                              f"({sum(x['gols_pro'] for x in tab_nums)}) não é a dos sofridos "
                              f"({sum(x['gols_contra'] for x in tab_nums)})")
                # a tabela da Wikipédia com mais clubes em comum (a Wikipédia copia a RSSSF)
                cs = {x["clube"] for x in b["linhas"]}
                cand = [(len(cs & {y["clube"] for y in tb["ativos"]}), k) for k, tb in enumerate(W["tbs"]) if k not in usadas]
                n_, k_ = max(cand, default=(0, None))
                if not n_ or n_ * 2 < len(cs):
                    oc.append(f"tabela da RSSSF ({b['grupo'] or 'liga'}) sem a da Wikipédia (não conferida)")
                    continue
                usadas.add(k_)
                tbw = W["tbs"][k_]
                erro = []
                if len(tbw["ativos"]) != len(b["linhas"]):
                    erro.append(f"a RSSSF tem {len(b['linhas'])} clubes e a Wikipédia {len(tbw['ativos'])}")
                rs_por = {x["clube"]: x for x in b["linhas"]}
                for y in tbw["ativos"]:
                    nomes[y["clube"]][f"wikipedia:{y['nome']}"].add(t)
                    x = rs_por.get(y["clube"])
                    pw = pub_wiki(y, pts)
                    if x is None:
                        erro.append(f"{y['posicao']}º da Wikipédia ({y['clube']}) fora da RSSSF")
                        continue
                    if y["posicao"] != x["posicao"]:
                        erro.append(f"{y['clube']}: {y['posicao']}º na Wikipédia, {x['posicao']}º na RSSSF")
                    rs = [x["jogos"], x["vitorias"], x["empates"], x["derrotas"], x["gols_pro"], x["gols_contra"], x["pontos"]]
                    if y["vitorias"] is None or y["gols_pro"] is None:   # (só os pontos: as zonas rurais de Klaipėda)
                        if x["pontos"] is not None and pw[6] != x["pontos"]:
                            erro.append(f"{y['clube']}: {pw[6]} pontos na Wikipédia, {x['pontos']} na RSSSF")
                    elif x["jogos"] is not None and pw != rs:
                        erro.append(f"{y['clube']}: Wikipédia {pw}, RSSSF {rs}")
                    tab["tabelas_publicadas"].append({
                        "temporada": t, "fase": b["fase"], "grupo": b["grupo"], "posicao": y["posicao"], "nome_fonte": y["nome"],
                        "clube": clubes.exibicao(y["clube"]),
                        **dict(zip(("jogos", "vitorias", "empates", "derrotas", "gols_pro", "gols_contra", "pontos"),
                                   [pw[0] if y["vitorias"] is not None else None,
                                    *(pw[1:6] if y["vitorias"] is not None and y["gols_pro"] is not None else [None] * 5),
                                    pw[6]])),
                        "fonte": url_wiki(t)})
                if erro:
                    divergentes += 1
                    oc.append(f"tabela ({b['grupo'] or 'liga'}) da Wikipédia x RSSSF: " + "; ".join(erro[:6]))
                else:
                    conferidas += 1
            for k, jg in enumerate(b["jogos"]):
                ca, cb = clube_hist(jg["a"], t), clube_hist(jg["b"], t)
                nomes[ca][f"rsssf:{jg['a']}"].add(t)
                nomes[cb][f"rsssf:{jg['b']}"].add(t)
                obs = {"Fase regional": f"jogo do grupo de {b['grupo']}", "Final regional": f"final do grupo de {b['grupo']}",
                       "Desempate": "jogo extra pelo título, com os dois empatados em pontos no 1º lugar"}.get(
                    b["fase"], b["fase"].lower())
                if jg["campo"] is not None:
                    obs += (f"; W.O.: vitória dada ao {ca if jg['gm'] > jg['gv'] else cb} (\"+:-\" na RSSSF; o 3-0 é o "
                            f"placar do pacote para o W.O." +
                            (f"; em campo, {jg['campo'][0]}:{jg['campo'][1]})" if jg["campo"] != (0, 0) else ")"))
                if len(b["jogos"]) > 1 and len({(x["a"], x["b"]) for x in b["jogos"]}) == 1:
                    obs += f"; {k + 1}º jogo"
                jogos.append({"fase": b["fase"], "grupo": b["grupo"], "m": ca, "v": cb, "gm": jg["gm"], "gv": jg["gv"],
                              "campo": jg["campo"], "obs": obs + " (RSSSF, litohist.html; sem data, sem o local e sem o "
                                                                 "mando: a ordem é a da RSSSF)"})
        # clubes só dos jogos regionais (grupos sem tabela): os números e a posição pelos jogos
        so_jogos = defaultdict(lambda: [0] * 7)
        grupo_de = {}
        for j in jogos:
            if j["fase"] != "Fase regional":
                continue
            for c, gp, gc in ((j["m"], j["gm"], j["gv"]), (j["v"], j["gv"], j["gm"])):
                x = so_jogos[c]
                campo_ = j["campo"] if c == j["m"] else (j["campo"][::-1] if j["campo"] else None)
                x[0] += 1
                x[4] += campo_[0] if campo_ else gp
                x[5] += campo_[1] if campo_ else gc
                k = 1 if gp > gc else 2 if gp == gc else 3
                x[k] += 1
                x[6] += pts[k - 1]
                grupo_de[c] = j["grupo"]
        for c in sorted(so_jogos):
            if c in numeros:
                raise SystemExit(f"{t}: {c} com tabela e com jogos regionais")
            numeros[c] = so_jogos[c]
        por_grupo = defaultdict(list)
        for c in sorted(so_jogos):
            por_grupo[grupo_de[c]].append(c)
        for g, cs_ in por_grupo.items():
            cs_.sort(key=lambda c: (-numeros[c][6], -(numeros[c][4] - numeros[c][5]), -numeros[c][4], c))
            for i, c in enumerate(cs_, 1):
                grupos_pos[c] = (i, -numeros[c][6], -(numeros[c][4] - numeros[c][5]), -numeros[c][4], g)
        # campeão e ordem
        campeao = campeao_rs(camp_rs.get(t), t)
        ko = [j for j in jogos if j["fase"] in ORDEM_KO or j["fase"] == "Desempate"]
        if regional:
            perdedores = []
            for f in ORDEM_KO:
                js = [j for j in jogos if j["fase"] == f]
                for j in reversed(js):
                    if j["gm"] == j["gv"]:
                        continue
                    p = j["v"] if j["gm"] > j["gv"] else j["m"]
                    if p not in perdedores and p != campeao:
                        perdedores.append(p)
            finais = [j for j in jogos if j["fase"] == "Final"]
            ult = finais[-1]
            venc = ult["m"] if ult["gm"] > ult["gv"] else ult["v"]
            if venc != campeao:
                raise SystemExit(f"{t}: o vencedor da final ({venc}) não é o campeão da RSSSF ({campeao})")
            resto = sorted((c for c in numeros if c != campeao and c not in perdedores), key=lambda c: grupos_pos[c])
            ordem = [campeao] + perdedores + resto
            fonte = ("RSSSF (litohist.html: o campeão, o vice e os eliminados em cada fase do mata-mata; depois a posição no "
                     "grupo, os pontos e o saldo)")
        else:
            b0 = next(b for b in blocos if b["linhas"])
            ordem = [x["clube"] for x in sorted(b0["linhas"], key=lambda x: x["posicao"])]
            des = [j for j in jogos if j["fase"] == "Desempate" and j["gm"] != j["gv"]]
            if des:
                u = des[-1]
                venc, perd = (u["m"], u["v"]) if u["gm"] > u["gv"] else (u["v"], u["m"])
                if ordem.index(venc) > ordem.index(perd):
                    i, k = ordem.index(perd), ordem.index(venc)
                    ordem[i], ordem[k] = venc, perd
            fonte = "RSSSF (litohist.html, tabela final)"
        if campeao != ordem[0]:
            oc.append(f"campeão diferente na lista de campeões da RSSSF: {camp_rs.get(t)} (classificação: {ordem[0]})")
        # rebaixados: quem não está na seguinte (só entre ligas nacionais)
        rebaixados = set()
        if t in SEGUINTE_ANTIGA:
            for c in ordem:
                if c not in elencos[SEGUINTE_ANTIGA[t]]:
                    if (t, c) in NAO_REBAIXADOS:
                        oc.append(f"{c} não está na temporada seguinte, mas não caiu: {NAO_REBAIXADOS[(t, c)]}")
                    else:
                        rebaixados.add(c)
        for pos, c in enumerate(ordem, 1):
            q = numeros.get(c)
            obs = []
            if q is None:
                obs.append("sem números (a RSSSF só dá a ordem do grupo)")
            elif c in so_jogos:
                obs.append("números dos jogos do grupo regional (sem tabela publicada)")
            else:
                obs.append("números da tabela publicada" + (" do grupo" if regional else "") + " (sem os jogos)")
            if regional and c in {x for j in ko for x in (j["m"], j["v"])}:
                obs.append("o mata-mata fica fora dos números")
            if (t, c) in NAO_REBAIXADOS:
                obs.append(f"não caiu: {NAO_REBAIXADOS[(t, c)]}")
            if c == campeao and ko:
                obs.append("campeão: " + "; ".join(f"{j['fase'].lower()} {j['m']} {j['gm']}-{j['gv']} {j['v']}" for j in ko
                                                   if c in (j["m"], j["v"])))
            q = q or [None] * 7
            tab["classificacao_final"].append({
                "temporada": t, "posicao": pos, "clube": clubes.exibicao(c), "jogos": q[0], "vitorias": q[1],
                "empates": q[2], "derrotas": q[3], "gols_pro": q[4], "gols_contra": q[5], "pontos": q[6],
                "ajuste_pontos": 0 if q[0] is not None else None,
                "situacao": "campeao" if c == campeao else "rebaixado" if c in rebaixados else None,
                "fonte": fonte, "observacao": "; ".join(obs)})
        # partidas e fases
        jogos.sort(key=lambda j: (ORDEM_FASES.get(j["fase"], 50), j["grupo"] or ""))
        gols = 0
        for k, j in enumerate(jogos, 1):
            tab["partidas"].append({
                "id": f"{t.replace('/', '-')}-{k:04d}", "temporada": t, "fase": j["fase"], "grupo": j["grupo"], "rodada": None,
                "data": None, "hora": None, "mandante": clubes.exibicao(j["m"]), "visitante": clubes.exibicao(j["v"]),
                "gols_mandante": j["gm"], "gols_visitante": j["gv"], "penaltis_mandante": None, "penaltis_visitante": None,
                "resultado_especial": "awd" if j["campo"] is not None else None, "estadio": None, "cidade": None,
                "publico": None, "fonte": "RSSSF", "fonte_id": None, "gols_texto": None, "observacao": j["obs"],
                "arbitro": None, "_derrota_dois": False})
            gols += j["gm"] + j["gv"]
            oc.append(f"{j['m']} {j['gm']}-{j['gv']} {j['v']}: {j['obs']}")
        fases_t = list(dict.fromkeys([b["fase"] for b in blocos if b["linhas"]] + [j["fase"] for j in jogos]))
        for k, f in enumerate(sorted(fases_t, key=lambda f: ORDEM_FASES.get(f, 50)), 1):
            if f in ("Liga", "Fase regional"):
                n_g = len({b["grupo"] for b in blocos if b["fase"] == f} | {j["grupo"] for j in jogos if j["fase"] == f})
                tab["fases"].append({"temporada": t, "ordem": k, "fase": f, "tipo": "liga" if f == "Liga" else "grupos",
                                     "num_grupos": None if f == "Liga" else n_g, "formato_serie": "pontos_corridos",
                                     "criterio": "pontos (a ordem da tabela publicada)"})
            else:
                dois = any(sum(1 for x in jogos if x["fase"] == f and {x["m"], x["v"]} == {j["m"], j["v"]}) > 1
                           for j in jogos if j["fase"] == f)
                tab["fases"].append({"temporada": t, "ordem": k, "fase": f, "tipo": "mata_mata", "num_grupos": None,
                                     "formato_serie": "ida_volta" if dois else "jogo_unico",
                                     "criterio": "dois jogos (o 2º desempata)" if dois else "jogo único"})
        if regional:
            gs = list(dict.fromkeys(b["grupo"] for b in blocos if b["fase"] == "Fase regional"))
            ko_f = [f for f in ("Oitavas de final", "Quartas de final", "Semifinal", "Final") if any(j["fase"] == f for j in jogos)]
            formato = (f"grupos regionais ({', '.join(gs)}) e depois o mata-mata entre os campeões dos grupos ("
                       f"{', '.join(f.lower() for f in ko_f)}), em jogo único; só as tabelas dos grupos e os placares do "
                       "mata-mata, sem datas")
        else:
            formato = ("liga em pontos corridos (turno e returno" + (", outono-primavera" if outono_primavera(t) else "") +
                       "); só a tabela final (sem os jogos)")
            if any(j["fase"] == "Desempate" for j in jogos):
                formato += "; desempate pelo título em jogo extra"
        if t in ANTIGAS_TEXTO:
            formato += f"; {ANTIGAS_TEXTO[t]}"
            oc.append(ANTIGAS_TEXTO[t])
        tab["edicoes"].append({
            "temporada": t, "ano_inicio": ano_inicio(t), "ano_fim": ano_fim(t), "nome_oficial": nome_oficial(t),
            "num_clubes": len(ordem), "pontos_vitoria": 2, "pontos_empate": None, "pontos_derrota": None,
            "formato": formato, "campeao": clubes.exibicao(campeao), "vice": clubes.exibicao(ordem[1]), "co_campeao": None,
            "fontes": "RSSSF + Wikipédia", "observacao": "; ".join(EXPLICACOES.get(t, [])) or None, "oficial": None})
        tab["conferencia"].append({"temporada": t, "jogos": len(jogos), "jogos_esperados": None,
                                   "tabelas_conferidas": conferidas, "tabelas_divergentes": divergentes, "gols": gols,
                                   "gols_com_autor": 0,
                                   "observacao": f"campeão {clubes.exibicao(campeao)}; lista da RSSSF: {camp_rs.get(t) or '—'}; "
                                                 f"só as tabelas finais e os placares das finais"})
        linhas_rel.append((t, len(ordem), len(jogos), gols, 0, conferidas, divergentes, clubes.exibicao(campeao), ""))
        print(f"{t}: {len(ordem)} clubes, {len(jogos)} jogos, tabelas {conferidas} ok / {divergentes} div, campeão {campeao}",
              flush=True)
    return linhas_rel


# ------------------------------------------------------------------ 1990 (a liga e o mata-mata)
LT_1990 = "lt_1990 m. Lietuvos futbolo lyga.wiki"
FASE_LT = {"ketvirtfinalio": "Quartas de final", "pusfinalio": "Semifinal", "3 osios": "Disputa do 3º lugar",
           "finalas": "Final"}
NAO_REBAIXADOS.update({
    ("1990", "Sirijietis Klaipėda"): ("3º da Aukščiausioji lyga, classificado para a liga de 1991 (Wikipédia en: "
                                      "\"Qualification to ... the 1991 LFF Lyga\"), que ele não jogou; as fontes não dizem "
                                      "por quê: não caiu em campo"),
})


def _sem_links(s: str) -> str:
    s = re.sub(r"\[\[(?:[^|\]]*\|)?([^\]]*)\]\]", r"\1", s or "")
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>|\{\{[^{}]*\}\}", "", s)).strip()


def mata_mata_1990() -> list[dict]:
    """As fichas ({{Football box}}) do finalinis turnyras na Wikipédia em lituano: data, hora, fase, os dois clubes (pelo
    alvo do link), o placar ("0 — 6", "1 — 1 (prat.)" = prorrogação), os autores dos gols ({{goal|41|11 m}} = pênalti), o
    estádio, o público, o árbitro e os pênaltis da final."""
    txt = (DADOS / "wikipedia" / LT_1990).read_text(encoding="utf-8")
    res = []
    for m in re.finditer(r"\{\{\s*Football box", txt, flags=re.I):
        fb = txt[m.start():_fecha(txt, m.start())]
        campo = {}
        for k, v in re.findall(r"\n\s*\|\s*([a-z0-9_]+)\s*=(.*?)(?=\n\s*\||\n\}\}|\Z)", fb, flags=re.S):
            campo[k.strip()] = v.strip()
        rodada = clubes._normal(campo.get("round", ""))
        fase = next((f for k, f in FASE_LT.items() if k in rodada), None)
        if fase is None:
            raise SystemExit(f"1990: ficha sem fase: {campo.get('round')}")
        alvo = [re.search(r"\[\[([^\]|]+)", campo.get(k, "")) for k in ("team1", "team2")]
        ca, cb = (clubes.esd(a.group(1).strip(), "1990") if a else None for a in alvo)
        if not ca or not cb:
            raise SystemExit(f"1990: clube da ficha sem cadastro: {campo.get('team1')} x {campo.get('team2')}")
        pl = re.match(r"(\d+)\s*[—–-]\s*(\d+)\s*(\(prat\.\))?", campo.get("score", ""))
        pk = re.match(r"(\d+)\s*[—–-]\s*(\d+)", campo.get("penaltyscore", ""))

        def gols(s):
            out = []
            for parte in re.split(r"<br\s*/?>", s or ""):
                g = re.search(r"\{\{\s*goal\s*\|\s*(\d+)(?:\s*\|\s*([^}]*))?\}\}", parte)
                if not g:
                    continue
                nome = _sem_links(re.sub(r"\{\{\s*goal[^}]*\}\}", "", parte))
                out.append((nome or None, int(g.group(1)), "penalti" if "11 m" in (g.group(2) or "") else "normal"))
            return out
        est = _sem_links(campo.get("stadium", ""))
        estadio, cidade = (est.split(", ", 1) + [None])[:2] if ", " in est else ((est, None) if "stadion" in est.lower()
                                                                                    else (None, est or None))
        res.append({"fase": fase, "data": campo.get("date") or None, "hora": campo.get("time") or None, "m": ca, "v": cb,
                    "nm": _sem_links(campo.get("team1", "")), "nv": _sem_links(campo.get("team2", "")),
                    "gm": int(pl.group(1)), "gv": int(pl.group(2)), "prorrogacao": bool(pl.group(3)),
                    "pen": (int(pk.group(1)), int(pk.group(2))) if pk else None,
                    "gols": (gols(campo.get("goals1")), gols(campo.get("goals2"))), "estadio": estadio, "cidade": cidade,
                    "publico": int(campo["attendance"]) if campo.get("attendance", "").isdigit() else None,
                    "arbitro": _sem_links(re.sub(r"\s*\(.*?\)|\s*\*.*", "", campo.get("referee", ""), flags=re.S)) or None})
    return res


def montar_1990(tab: dict, nomes: dict, ocorr: dict, camp_rs: dict) -> list[tuple]:
    """1990: a 1ª fase é a Aukščiausioji lyga (16 clubes, turno e returno), só com a tabela (Wikipédia en, conferida com a
    da RSSSF lito90.html, que só dá jogos, gols e pontos); a fase final é o mata-mata de 8 (os 4 primeiros da
    Aukščiausioji lyga e os 4 clubes lituanos mais bem colocados na Liga Báltica, que fica só citada): quartas e semifinais
    em ida e volta, a disputa do 3º lugar e a final em jogo único, com as fichas da Wikipédia em lituano (datas, autores
    dos gols, estádio, árbitro), conferidas com a RSSSF e a Wikipédia en. Classificação: o campeão, o vice, o 3º e o 4º
    pelo mata-mata, os eliminados nas quartas e depois os outros da Aukščiausioji lyga; os números são os da liga (o
    mata-mata fica fora; os clubes da Liga Báltica ficam sem números)."""
    t, pts, oc = "1990", DOIS, ocorr["1990"]
    W = ler_wiki(t)
    tb = W["tbs"][0]
    for x in tb["times"]:
        if x["clube"].startswith("?"):
            x["clube"] = clubes.esd(x["nome"], t) or x["clube"]
    tb["ativos"] = list(tb["times"])
    sem_cadastro(t, [tb])
    conferidas = divergentes = 0
    # a tabela da RSSSF (lito90.html): "1 Panerys Vilnius   30  48- 18  46" (jogos, gols e pontos)
    rs = []
    sec = texto_rsssf(DADOS / "rsssf" / "lito90.html").split("Baltic League 1990")[0]
    for l in sec.split("\n"):
        m = re.match(r"^\s*(\d+)\s+(\S.*?)\s+(\d+)\s+(\d+)\s*-\s*(\d+)\s+(\d+)\s*$", l)
        if m:
            rs.append({"posicao": int(m.group(1)), "nome": m.group(2).strip(), "jogos": int(m.group(3)),
                       "gols_pro": int(m.group(4)), "gols_contra": int(m.group(5)), "pontos": int(m.group(6))})
    erro = []
    for x, y in zip(tb["ativos"], rs):
        c_rs = nome_rs_1(y["nome"], t)
        y["clube"] = c_rs
        nomes[x["clube"]][f"wikipedia:{x['nome']}"].add(t)
        if c_rs:
            nomes[c_rs][f"rsssf:{y['nome']}"].add(t)
        pw = pub_wiki(x, pts)
        if c_rs != x["clube"] or [pw[0], pw[4], pw[5], pw[6]] != [y["jogos"], y["gols_pro"], y["gols_contra"], y["pontos"]]:
            erro.append(f"{x['posicao']}º Wikipédia {x['clube']} {pw}, RSSSF {y['nome']} ({c_rs}) "
                        f"{[y['jogos'], y['gols_pro'], y['gols_contra'], y['pontos']]}")
        tab["tabelas_publicadas"].append({
            "temporada": t, "fase": "Primeira fase", "grupo": None, "posicao": x["posicao"], "nome_fonte": x["nome"],
            "clube": clubes.exibicao(x["clube"]), **dict(zip(("jogos", "vitorias", "empates", "derrotas", "gols_pro",
                                                              "gols_contra", "pontos"), pw)), "fonte": url_wiki(t)})
        tab["tabelas_publicadas"].append({
            "temporada": t, "fase": "Primeira fase", "grupo": None, "posicao": y["posicao"], "nome_fonte": y["nome"],
            "clube": clubes.exibicao(c_rs or x["clube"]), "jogos": y["jogos"], "vitorias": None, "empates": None,
            "derrotas": None, "gols_pro": y["gols_pro"], "gols_contra": y["gols_contra"], "pontos": y["pontos"],
            "fonte": rsssf_url(t)})
    if len(rs) != len(tb["ativos"]):
        erro.append(f"a RSSSF tem {len(rs)} clubes e a Wikipédia {len(tb['ativos'])}")
    if erro:
        divergentes += 1
        oc.append("tabela da Aukščiausioji lyga, Wikipédia x RSSSF: " + "; ".join(erro[:6]))
    else:
        conferidas += 1
    oc.append("1ª fase: a tabela da Aukščiausioji lyga (Wikipédia en, conferida com a RSSSF: jogos, gols e pontos), sem os "
              "jogos (nenhuma fonte achada tem a matriz); a Liga Báltica, com os outros 4 clubes do mata-mata, fica só "
              "citada (17 clubes, lituanos, letões, estonianos e um russo; RSSSF lito90.html)")
    # o mata-mata (Wikipédia lt), conferido com a RSSSF e a Wikipédia en
    ko = mata_mata_1990()
    rs_txt = texto_rsssf(DADOS / "rsssf" / "lito90.html").split("Playoff (took place in 1991):")[1].split("CUP")[0]
    rs_ko = []
    for l in rs_txt.split("\n"):
        m = re.match(r"^\s*(?:3-4|1-2)?\s*(\S.*?)\s+-\s+(\S.*?)\s{2,}(\d+)-(\d+)(?:\s+(\d+)-(\d+))?", l)
        if m:
            a, b = nome_rs_1(m.group(1), t), nome_rs_1(m.group(2), t)
            rs_ko.append((a, b, int(m.group(3)), int(m.group(4))))
            if m.group(5):
                rs_ko.append((b, a, int(m.group(6)), int(m.group(5))))
    for j in ko:
        if (j["m"], j["v"], j["gm"], j["gv"]) not in rs_ko:
            oc.append(f"{j['fase']}: {j['m']} {j['gm']}-{j['gv']} {j['v']} (Wikipédia lt) sem o mesmo jogo na RSSSF")
    if len(rs_ko) != len(ko):
        oc.append(f"mata-mata: {len(ko)} jogos na Wikipédia lt e {len(rs_ko)} na RSSSF")
    oc.append("a RSSSF diz que o mata-mata foi jogado em 1991 (\"Playoff (took place in 1991)\"); as fichas da Wikipédia em "
              "lituano dão as datas de 15/10 a 04/11/1990 (com a fonte: o jornal \"Sportas\"): ficam as da Wikipédia lt")
    # classificação: o mata-mata e depois a liga
    final = next(j for j in ko if j["fase"] == "Final")
    terc = next(j for j in ko if j["fase"] == "Disputa do 3º lugar")

    def venc(j):
        if j["gm"] != j["gv"]:
            return (j["m"], j["v"]) if j["gm"] > j["gv"] else (j["v"], j["m"])
        return (j["m"], j["v"]) if j["pen"][0] > j["pen"][1] else (j["v"], j["m"])
    campeao, vice = venc(final)
    tres, quatro = venc(terc)
    qf = defaultdict(lambda: [0, 0])   # saldo e gols no confronto das quartas
    for j in ko:
        if j["fase"] == "Quartas de final":
            for c, gp, gc in ((j["m"], j["gm"], j["gv"]), (j["v"], j["gv"], j["gm"])):
                qf[c][0] += gp - gc
                qf[c][1] += gp
    na_semi = {c for j in ko if j["fase"] == "Semifinal" for c in (j["m"], j["v"])}
    elim_qf = sorted((c for c in qf if c not in na_semi), key=lambda c: (-qf[c][0], -qf[c][1], c))
    liga = [x["clube"] for x in tb["ativos"]]
    ordem = [campeao, vice, tres, quatro] + elim_qf + [c for c in liga if c not in {campeao, vice, tres, quatro, *elim_qf}]
    if campeao_rs(camp_rs.get(t), t) != campeao:
        oc.append(f"campeão diferente na lista de campeões da RSSSF: {camp_rs.get(t)} (classificação: {campeao})")
    em_1991 = {x["clube"] for x in ler_wiki("1991")["tbs"][0]["times"]}
    rebaixados = set()
    for c in liga:
        if c not in em_1991:
            if (t, c) in NAO_REBAIXADOS:
                oc.append(f"{c} não está na temporada seguinte, mas não caiu: {NAO_REBAIXADOS[(t, c)]}")
            else:
                rebaixados.add(c)
    oc.append(f"rebaixados: os {len(rebaixados)} clubes da Aukščiausioji lyga que não estão na liga de 1991 (que juntou os "
              "melhores clubes lituanos das duas ligas de 1990; a Wikipédia en marca os 6 primeiros como classificados)")
    num = {x["clube"]: pub_wiki(x, pts) for x in tb["ativos"]}
    for pos, c in enumerate(ordem, 1):
        q = num.get(c)
        obs = []
        if q is None:
            obs.append("jogou a Liga Báltica na 1ª fase (fora do escopo, só citada): sem números")
        else:
            obs.append("números da tabela da Aukščiausioji lyga (sem os jogos)")
        if c in qf:
            obs.append("o mata-mata fica fora dos números")
        if (t, c) in NAO_REBAIXADOS:
            obs.append(f"não caiu: {NAO_REBAIXADOS[(t, c)]}")
        q = q or [None] * 7
        tab["classificacao_final"].append({
            "temporada": t, "posicao": pos, "clube": clubes.exibicao(c), "jogos": q[0], "vitorias": q[1], "empates": q[2],
            "derrotas": q[3], "gols_pro": q[4], "gols_contra": q[5], "pontos": q[6],
            "ajuste_pontos": 0 if q[0] is not None else None,
            "situacao": "campeao" if c == campeao else "rebaixado" if c in rebaixados else None,
            "fonte": ("Wikipédia lt (o mata-mata: o campeão, o vice, o 3º e o 4º e os eliminados nas quartas, pelo saldo no "
                      "confronto) + Wikipédia en (a ordem e os números da Aukščiausioji lyga)"),
            "observacao": "; ".join(obs)})
    gols = autores = 0
    ko.sort(key=lambda j: (j["data"] or "", ORDEM_FASES[j["fase"]], j["m"]))
    for k, j in enumerate(ko, 1):
        pid = f"1990-{k:04d}"
        nomes[j["m"]][f"wikipedia-lt:{j['nm']}"].add(t)
        nomes[j["v"]][f"wikipedia-lt:{j['nv']}"].add(t)
        obs = []
        if j["prorrogacao"]:
            obs.append("prorrogação")
        if j["pen"]:
            obs.append(f"{j['pen'][0]}-{j['pen'][1]} nos pênaltis")
        if j["fase"] in ("Quartas de final", "Semifinal"):
            obs.append("ida e volta")
        tab["partidas"].append({
            "id": pid, "temporada": t, "fase": j["fase"], "grupo": None, "rodada": None, "data": j["data"], "hora": j["hora"],
            "mandante": clubes.exibicao(j["m"]), "visitante": clubes.exibicao(j["v"]), "gols_mandante": j["gm"],
            "gols_visitante": j["gv"], "penaltis_mandante": j["pen"][0] if j["pen"] else None,
            "penaltis_visitante": j["pen"][1] if j["pen"] else None, "resultado_especial": None, "estadio": j["estadio"],
            "cidade": j["cidade"], "publico": j["publico"], "fonte": "Wikipédia (lt)", "fonte_id": None, "gols_texto": None,
            "observacao": "; ".join(obs) or None, "arbitro": j["arbitro"], "_derrota_dois": False})
        gols += j["gm"] + j["gv"]
        for c, lista, n in ((j["m"], j["gols"][0], j["gm"]), (j["v"], j["gols"][1], j["gv"])):
            if len(lista) != n:
                oc.append(f"{j['m']} x {j['v']} ({j['data']}): {len(lista)} autores para {n} gols do {c} (ficam sem autor)")
                continue
            for nome, mi, tipo in lista:
                tab["gols"].append({"partida_id": pid, "clube": clubes.exibicao(c), "jogador": nome, "minuto": mi,
                                    "acrescimo": None, "tipo": tipo, "fonte": "Wikipédia (lt)"})
            autores += n
    for k, (f, tipo, serie) in enumerate((("Primeira fase", "liga", "pontos_corridos"), ("Quartas de final", "mata_mata", "ida_volta"),
                                          ("Semifinal", "mata_mata", "ida_volta"), ("Disputa do 3º lugar", "mata_mata", "jogo_unico"),
                                          ("Final", "mata_mata", "jogo_unico")), 1):
        tab["fases"].append({"temporada": t, "ordem": k, "fase": f, "tipo": tipo, "num_grupos": None, "formato_serie": serie,
                             "criterio": "pontos (a ordem da tabela publicada)" if k == 1 else
                             "soma dos placares; empate, prorrogação" if serie == "ida_volta" else
                             "jogo único; empate, prorrogação e pênaltis"})
    tab["edicoes"].append({
        "temporada": t, "ano_inicio": 1990, "ano_fim": 1990, "nome_oficial": nome_oficial(t), "num_clubes": len(ordem),
        "pontos_vitoria": 2, "pontos_empate": None, "pontos_derrota": None,
        "formato": ("1ª fase: a Aukščiausioji lyga (16 clubes, turno e returno; só a tabela) e, à parte, os clubes lituanos da "
                    "Liga Báltica (só citada); fase final: mata-mata de 8 (os 4 primeiros de cada liga), com quartas e "
                    "semifinais em ida e volta, a disputa do 3º lugar e a final em jogo único (0-0 e 3-2 nos pênaltis)"),
        "campeao": clubes.exibicao(campeao), "vice": clubes.exibicao(vice), "co_campeao": None,
        "fontes": "Wikipédia (en) + Wikipédia (lt) + RSSSF",
        "observacao": "a Liga Báltica de 1990 (o Žalgiris em 1º) fica fora: só os 4 clubes dela no mata-mata", "oficial": None})
    tab["conferencia"].append({"temporada": t, "jogos": len(ko), "jogos_esperados": 14, "tabelas_conferidas": conferidas,
                               "tabelas_divergentes": divergentes, "gols": gols, "gols_com_autor": autores,
                               "observacao": f"campeão {clubes.exibicao(campeao)}; lista da RSSSF: {camp_rs.get(t) or '—'}; "
                                             "a liga só com a tabela"})
    print(f"1990: {len(ko)} jogos do mata-mata, {len(ordem)} clubes, autores {autores}, campeão {campeao}", flush=True)
    return [(t, len(ordem), len(ko), gols, autores, conferidas, divergentes, clubes.exibicao(campeao), "")]


if __name__ == "__main__":
    main()
