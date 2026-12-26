"""Monta o pacote do campeonato estoniano (est-1), 1921 a 2026, e o relatório docs/coleta/est-1.md.

Escopo (Guilherme, 23/12/2026, opção A e identidade 1): ver coleta/est-1/edicoes.py. Cinco partes:
  1921-1928      o mata-mata pela Wikipédia em estoniano (data, estádio, público, árbitro e autores dos gols), conferido
                 com a RSSSF (esthist.html) e a Wikipédia em inglês (montar_mata_mata, no fim deste arquivo); em 1928, só a
                 final do Liiduklass;
  1929-1939/40   a matriz de resultados da Wikipédia (en), sem datas;
  1992           as tabelas de resultados da RSSSF (est92.html): os grupos regionais e os torneios do título e do
                 rebaixamento, cada jogo uma vez, sem o mando (liga_1992);
  1992/93-1998   a matriz da Wikipédia (en), com o 3º placar das tabelas de resultados da RSSSF (1992/93 a 1996/97) e com
                 a rodada, a data e os autores dos gols das rodadas da RSSSF (1997/98 e 1998: casar_rsssf);
  1999-2026      o calendário do ogol (data, hora e rodada), conferido com a matriz da Wikipédia; os autores dos gols das
                 rodadas da RSSSF quando a conta fecha com o placar; 2020 e 2021 pela matriz das fases, com as datas do ogol.
As trocas pela matriz só ficam quando melhoram a conferência da temporada inteira (trava do isr-1).
Tabelas publicadas: Wikipédia (ordem oficial, punições) e RSSSF (esthist.html até 1939/40 e a página de cada temporada),
casadas pelo nome e pelos números. Campeões: RSSSF (estchamp.html); artilheiros: RSSSF (esttops.html). Sem a ESPN e sem o
football-data (não têm a liga estoniana).

O importador veio do da mda-1 (as funções que só a Moldávia usava ficaram, vazias); o mata-mata, do da fin-1.

Uso: python coleta/est-1/importar.py
"""
from __future__ import annotations

import codecs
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
import clubes_est as clubes  # noqa: E402
import casar_tabela  # noqa: E402
import notas_wiki  # noqa: E402
import wiki_et  # noqa: E402
import intervalos  # noqa: E402  (D-228, D-245, D-246: as notas padrão da Europa, 26/12/2026)
import epocas as epocas_comum  # noqa: E402  (D-03: nomes de época, parecer de 26/12/2026)
import wiki_gre  # noqa: E402
from edicoes import (DADOS, GRUPOS, INTERROMPIDA, LIGA_ANTIGA, MATA_MATA, MODERNAS, OGOL_DESDE, OUTONO, RAIZ,  # noqa: E402
                     TEMPORADAS, ano_fim, ano_inicio, janela, nome_oficial, rsssf_nome, rsssf_url, wiki_titulo)
from pacote import gravar  # noqa: E402
from wiki_tabela import _fecha, _num, limpar  # noqa: E402
from wiki_tabela import resultados as wiki_resultados  # noqa: E402
from wiki_tabela import tabelas as wiki_tabelas  # noqa: E402


PACOTE = DADOS / "pacote"
RELATORIO = RAIZ / "docs" / "coleta" / "est-1.md"
OSLO = ZoneInfo("Europe/Tallinn")   # fuso dos jogos (o nome vem do importador do nor-1)
LONDRES = ZoneInfo("Europe/London")
DOIS, TRES = (2, 1, 0), (3, 1, 0)
PENALTIS: set = set()
PROXIMA = "2027"   # a temporada depois da última do escopo (o ogol ainda não tem: os rebaixados de 2026 pela marca)
FINAL_GRUPOS: set = set()
# os grupos finais começam com a metade dos pontos da fase regular (em BONUS: 1994/95 a 1997/98, pela tabela publicada)
METADE: set = set()
PLAYOFF_EUROPA: set = set()
DESEMPATE_OGOL: dict[tuple, str] = {}

ORDEM_FASES = {"Liga": 0, "Fase regular": 0, "Primeira fase": 0, "Grupo do título": 4, "Grupo intermediário": 5,
               "Grupo de rebaixamento": 6, "Desempate": 7, "Semifinal": 8, "Disputa do 3º lugar": 9, "Final": 10,
               "Desempate da final": 11}
# jogo do ogol com data ou placar errados, pelo código: id -> (data, gols, gols, motivo)
_DUP = "o ogol repete aqui o jogo da {o}ª rodada (o mesmo par, placar e data); a RSSSF (est{t}.html) dá na {r}ª rodada {j}"
_DATA = "o ogol dá {d}, o dia de outro jogo do clube; a RSSSF (est{t}.html, {r}ª rodada) dá {c}"
CORRIGE_OGOL: dict[str, tuple] = {
    "9206472": ("2023-11-04", 2, 1, _DUP.format(o=1, t=2023, r=35, j="Narva Trans 1-3 Paide em 04/11/2023")),
    "12070159": ("2026-04-08", 1, 6, _DUP.format(o=13, t=2026, r=5, j="Levadia 2-1 Vaprus em 08/04/2026")),
    "12070245": ("2026-09-02", 3, 1, _DUP.format(o=13, t=2026, r=22, j="Flora 3-2 Tammeka em 02/09/2026")),
    "7880336": ("2021-05-30", 0, 2, _DATA.format(d="20/11/2021", t=2021, r=16, c="Kuressaare 0-2 Kalju em 30/05/2021")),
    "7880355": ("2021-08-13", 4, 0, _DATA.format(d="05/12/2021", t=2021, r=20, c="Levadia 4-0 Tammeka em 13/08/2021")),
    "11799965": ("2000-07-03", 2, 0, "o ogol dá Narva Trans 3-0 Viljandi Tulevik (12ª rodada); a RSSSF (est00.html) dá 2-0, "
                                     "que fecha com as tabelas da Wikipédia e da RSSSF"),
    "5936415": ("2018-09-23", 0, 2, _DATA.format(d="19/09/2018", t=2018, r=29, c="Kalev 0-2 Kalju em 23/09/2018")),
}
# jogo que o ogol dá como adiado ("ADI"), sem placar, mas que foi jogado no dia: id -> (gols, gols, motivo)
PLACAR_ADI_OGOL: dict[str, tuple[int, int, str]] = {
    "7880391": (3, 2, "o ogol dá \"ANU\" sem placar; a RSSSF (est2021.html, 27ª rodada, 16/10) e a matriz da Wikipédia dão "
                      "Viljandi Tulevik 3-2 Levadia, jogado"),
}
# mando e placar do ogol trocados, sem a matriz da Wikipédia na temporada: id -> (mandante, visitante, gols, gols, motivo)
CORRIGE_MANDO: dict[str, tuple] = {
    "3359649": ("Tallinna Kalev", "Narva Trans", 0, 3, "o ogol dá Narva Trans 3-0 Tallinna Kalev (29ª rodada, 16/09/2014); a "
                                                      "RSSSF (est2014.html) e a matriz da Wikipédia dão Tallinna Kalev 0-3 Narva "
                                                      "Trans"),
    "9206472": ("Narva Trans", "Paide Linnameeskond", 1, 3, _DUP.format(o=1, t=2023, r=35, j="Narva Trans 1-3 Paide")),
    "12070159": ("Levadia Tallinn", "Pärnu Vaprus", 2, 1, _DUP.format(o=13, t=2026, r=5, j="Levadia 2-1 Vaprus")),
    "12070245": ("Flora (Tallinn)", "Tartu Tammeka", 3, 2, _DUP.format(o=13, t=2026, r=22, j="Flora 3-2 Tammeka")),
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
_DERBI = ("o ogol põe o mesmo Levadia dos dois lados do clássico; a RSSSF (est{t}.html, {r}ª rodada) dá {j}")
CLUBE_OGOL_JOGO: dict[str, tuple[str, str, str]] = {
    "11799686": ("v", "Levadia Tallinn", _DERBI.format(t="01", r=3, j="Levadia Tallinn 1-4 Levadia Maardu")),
    "11799718": ("v", "Levadia II", _DERBI.format(t="01", r=12, j="Levadia Maardu 6-2 Levadia Tallinn")),
    "11799737": ("v", "Levadia Tallinn", _DERBI.format(t="01", r=17, j="Levadia Tallinn 2-0 Levadia Maardu")),
    "11799777": ("v", "Levadia II", _DERBI.format(t="01", r=26, j="Levadia Maardu 6-2 Levadia Tallinn")),
    "11799533": ("v", "Levadia II", _DERBI.format(t="02", r=5, j="Levadia Maardu 6-2 Levadia Tallinn")),
    "11799567": ("v", "Levadia Tallinn", _DERBI.format(t="02", r=10, j="Levadia Tallinn 0-3 Levadia Maardu")),
    "11799620": ("v", "Levadia II", _DERBI.format(t="02", r=17, j="Levadia Maardu 2-0 Levadia Tallinn")),
    "11799664": ("v", "Levadia Tallinn", _DERBI.format(t="02", r=26, j="Levadia Tallinn 0-5 Levadia Maardu")),
}
# rodada do ogol trocada: id -> (rodada, motivo)
CORRIGE_RODADA: dict[str, tuple[int, str]] = {}
# data das rodadas da RSSSF que não pode estar certa (o clube com dois jogos no mesmo dia): (temporada, mandante,
# visitante, data) -> motivo. O jogo fica sem data
DATA_RSSSF_ERRADA: dict[tuple, str] = {}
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
# nome da lista de campeões da RSSSF -> chave (quando o cadastro não o reconhece sozinho)
CAMPEAO_RSSSF: dict[str, str] = {}
# clube que desistiu no meio da temporada, com os jogos restantes dados por 3-0 aos adversários ("DA" no ogol, sem placar):
# temporada -> (clube, motivo e fonte). O placar dos outros "DA" sai da matriz da Wikipédia
WO_DA: dict[str, tuple[str, str]] = {}
# (temporada, mandante, visitante, data) -> (gols, gols, motivo): placar oficial de jogo decidido fora de campo
DECIDIDOS: dict[tuple, tuple] = {
    ("1999", "Levadia Tallinn", "Eesti Põlevkivi Jõhvi", "1999-10-27"): (3, 0, "W.O.: o Eesti Põlevkivi não apareceu (nota da "
                                                                           "matriz da Wikipédia: \"The victory was awarded "
                                                                           "to Levadia, as the Eesti Põlevkivi Jõhvi did not "
                                                                           "show up\")"),
    ("2010", "Sillamäe Kalev", "Kuressaare", "2010-05-29"): (0, 3, "W.O. dado ao Kuressaare, sem gols nas tabelas: o Sillamäe "
                                                                 "escalou um jogador irregular, 6-0 em campo (RSSSF, "
                                                                 "est2010.html: \"awarded 0-0 win to Kuressaare; originally "
                                                                 "6-0\"; nota da matriz da Wikipédia); \"WO\" no ogol"),
    ("2010", "Narva Trans", "Paide Linnameeskond", "2010-10-23"): (3, 0, "W.O. dado ao Trans, sem gols nas tabelas: o Paide "
                                                                       "escalou um jogador irregular, 0-0 em campo (RSSSF, "
                                                                       "est2010.html: \"awarded 0-0 win to Trans\"; nota da "
                                                                       "matriz da Wikipédia)"),
    ("2011", "Kuressaare", "Levadia Tallinn", "2011-07-09"): (3, 0, "W.O. dado ao Kuressaare: o Levadia escalou um jogador "
                                                                  "suspenso, 0-2 em campo (nota da matriz da Wikipédia: \"The "
                                                                  "original score was 0–2, but was awarded 0–X to Kuressaare "
                                                                  "as Levadia used a suspended player\"); \"DA\" no ogol"),
    ("2014", "Nõmme Kalju", "FCI Tallinn", "2014-03-01"): (0, 3, "W.O. dado ao Infonet, sem gols nas tabelas: o Kalju escalou "
                                                               "um jogador suspenso, 1-0 em campo (RSSSF, est2014.html: "
                                                               "\"awarded 0-0 win to Infonet; originally 1-0\"; nota da "
                                                               "matriz da Wikipédia); o ogol dá 0-0"),
    ("2021", "Pärnu Vaprus", "Viljandi Tulevik", "2021-06-21"): (3, 0, "W.O. dado ao Vaprus, sem gols nas tabelas (RSSSF, "
                                                                     "est2021.html: \"awarded 0-0 win to Vaprus; originally "
                                                                     "0-1, Tulevik fielded unregistered player\"); no ogol, "
                                                                     "\"IJ\" sem placar"),
}
# clube que não está na temporada seguinte sem ter caído em campo (D-18; regra HUN1-004): o motivo e a fonte
NAO_REBAIXADOS: dict[tuple, str] = {
    ("1992", "Pärnu JK"): ("desistiu do campeonato de 1992/93, o que manteve o Viljandi na liga (RSSSF, est92.html: \"as Pärnu "
                           "JK withdrew from the 1992/93 championship, Viljandi JK stayed in Meistriliiga\")"),
    ("1992/93", "Kohtla-Järve Keemik"): ("desistiu do campeonato de 1993/94, o que manteve o Kalev Sillamäe na liga (RSSSF, "
                                         "est93.html: \"As Keemik Kohtla-Järve withdrew from 1993/94 championship, Kalev "
                                         "Sillamäe stayed in Meistriliiga\"; Wikipédia: \"Keemik were disbanded after the "
                                         "season\")"),
    ("1992/93", "Vigri Tallinn"): ("comprado em 1993 por Sergei Belov para formar o FC Tevalte, que jogou 1993/94 (Wikipédia, "
                                   "artigo FC Lantana Tallinn: \"In 1993 Sergei Belov purchased KSK Vigri to establish FC "
                                   "Tevalte\"; o Tevalte tem o link do FC Lantana Tallinn)"),
    ("1993/94", "TVMK"): ("a licença do Nikol passou ao novo Lantana-Marlekor de 1994/95 (Wikipédia, artigo FC Lantana Tallinn: "
                          "\"he went on to establish a new club using FC Nikol license\"); o TVMK voltou em 1995/96, como "
                          "Tevalte-Marlekor, com a vaga devolvida ao Tevalte"),
    ("1996/97", "Vall Tallinn"): ("vendeu a vaga na Meistriliiga ao FC Lelle (RSSSF, est97.html: \"Vall Tallinn had financial "
                                  "problems, sold its Master League place to FC Lelle (2nd level), who were then renamed Lelle "
                                  "SK\")"),
    ("1996/97", "Pärnu Tervis"): ("o Lelle SK (o antigo Tervis Pärnu) mudou-se para Viljandi e passou a ser o Tulevik Viljandi "
                                  "(RSSSF, est97.html: \"Lelle SK moved to Viljandi and are now Tulevik Viljandi\")"),
    ("1998", "Tallinna Sadam"): ("fundiu-se com o Levadia Maardu antes de 1999 (RSSSF, est99.html: \"Before the 1999 season, "
                                 "Tallina Sadam and FC Levadia Maardu merged\")"),
    ("1999", "Lantana Tallinn"): ("dissolvido antes de 2000 (RSSSF, est00.html: \"Before the 2000 season, FC Lantana Tallinn "
                                  "dissolved and were replaced by FC Lootus\")"),
    ("2003", "Levadia II"): ("vendeu a licença da Meistriliiga ao JK Merkuur Tartu (RSSSF, est04.html: \"FC Levadia Tallinn sold "
                             "their license to JK Merkuur Tartu\")"),
    ("2005", "Valga"): ("passou a se chamar FC Warrior Valga (RSSSF, est06.html: \"FC Valga were renamed FC Warrior Valga\"); a "
                        "Wikipédia tem artigos diferentes para os dois (identidade 1)"),
    ("2006", "Tartu Merkuur"): ("fundiu-se com o Tammeka, que ficou com a vaga como Maag Tammeka (RSSSF, est06.html: \"following "
                                "merger of Maag and Tammeka\"; Wikipédia, artigo Tartu JK Merkuur)"),
    ("2008", "TVMK"): ("ficou sem licença para 2009 por problemas financeiros e foi posto em 10º na tabela oficial, embora tenha "
                       "terminado em 3º em campo (Wikipédia: \"the Estonian Football Association decided not to grant TVMK a "
                       "license ... the club itself was dropped to 10th place\"; RSSSF, est08.html: 10º, \"Relegated\"); o "
                       "rebaixamento à força não é queda em campo (D-18)"),
    ("2010", "Viljandi Tulevik"): ("passou a se chamar FC Viljandi (RSSSF, est2011.html: \"JK Tulevik Viljandi were renamed FC "
                                   "Viljandi\"); a Wikipédia tem artigos diferentes para os dois (identidade 1)"),
    ("2012", "Viljandi"): ("desistiu de 2013, o que manteve o Tammeka na liga (RSSSF, est2012.html: \"FC Viljandi later withdrew "
                           "for 2013 ... because of this, Tartu JK Tammeka remained in Meistriliiga\")"),
    ("2016", "Pärnu Linnameeskond"): ("dividido nos clubes que o formaram, com o Vaprus herdando a vaga (RSSSF, est2017.html: "
                                      "\"Pärnu linnameeskond ... split into its original parts, with Pärnu JK Vaprus inheriting "
                                      "the top level place\")"),
    ("2017", "FCI Tallinn"): ("fundiu-se com o Levadia, formando o FCI Levadia (RSSSF, est2017.html: \"the merger of Levadia and "
                              "Infonet into FCI Levadia\")"),
    ("2017", "Sillamäe Kalev"): ("excluído por problemas financeiros (RSSSF, est2017.html: \"the exclusion of Kalev Sillamäe for "
                                 "financial reasons\"); a exclusão não é queda em campo (D-18)"),
    ("2021", "Viljandi Tulevik"): ("desistiu por problemas financeiros depois da temporada, o que manteve o Vaprus na liga (RSSSF, "
                                   "est2021.html: \"after the season, Viljandi Tulevik voluntary withdrew because of financial "
                                   "reasons; because of this Pärnu Vaprus remained at the top level\")"),
    ("1999", "Lelle"): ("ganhou a barragem, mas o Flora o trocou pelo FC Valga no seu sistema de clubes (RSSSF, est99.html: "
                        "\"As FC Flora decided to replace Lelle SK by FC Valga in their system, FC Valga will replace Lelle SK "
                        "in Meistriiliga 2000\")"),
    # (item 1 do parecer de 26/12/2026, D-18: a desistência depois da temporada não é queda)
    ("2022", "Tallinna Legion"): ("9º, ganhou a barragem (Elva 0-3 Legion), mas desistiu antes de 2023, o que manteve o Vaprus "
                                  "na liga (RSSSF, est2022.html: \"as Legion withdrew before the 2023 season, Vaprus were "
                                  "reprieved from relegation\")"),
}
# na zona de queda e na temporada seguinte (D-18 d; parecer de 26/12/2026): a nota "rebaixado em campo, readmitido"
READMITIDOS: dict[tuple, str] = {
    ("2012", "Tartu Tammeka"): ("o Viljandi desistiu de 2013 (RSSSF, est2012.html: \"because of this, Tartu JK Tammeka "
                                "remained in Meistriliiga\")"),
    ("2021", "Pärnu Vaprus"): ("o Viljandi Tulevik desistiu depois da temporada (RSSSF, est2021.html: \"because of this Pärnu "
                               "Vaprus remained at the top level\")"),
    ("2022", "Pärnu Vaprus"): ("o Legion desistiu antes de 2023 (RSSSF, est2022.html: \"as Legion withdrew before the 2023 "
                               "season, Vaprus were reprieved from relegation\")"),
}
# a trava "pontos fora de ordem" (testar_carga.py; parecer de 26/12/2026): os casos legítimos
EXCECOES_ORDEM = {
    ("2008", "Narva Trans", "TVMK"): "o TVMK, 3º em campo, foi posto em 10º pela federação (sem licença para 2009)",
    ("2008", "Nõmme Kalju", "TVMK"): "o TVMK, 3º em campo, foi posto em 10º pela federação (sem licença para 2009)",
    ("2008", "Sillamäe Kalev", "TVMK"): "o TVMK, 3º em campo, foi posto em 10º pela federação (sem licença para 2009)",
    ("2008", "Viljandi Tulevik", "TVMK"): "o TVMK, 3º em campo, foi posto em 10º pela federação (sem licença para 2009)",
    ("2008", "Tartu Tammeka", "TVMK"): "o TVMK, 3º em campo, foi posto em 10º pela federação (sem licença para 2009)",
    ("2008", "Tallinna Kalev", "TVMK"): "o TVMK, 3º em campo, foi posto em 10º pela federação (sem licença para 2009)",
    ("2008", "Pärnu Vaprus", "TVMK"): "o TVMK, 3º em campo, foi posto em 10º pela federação (sem licença para 2009)",
}
REBAIXADOS_SEM_SEGUINTE: dict[str, tuple[set, str]] = {}
# temporadas em que "rebaixado" é a marca da Wikipédia
# (1939/40: a última temporada antes da invasão soviética; a seguinte do escopo é 1992)
REBAIXADOS_PELA_MARCA: set = {"1939/40"}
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
    "1931": ["a Wikipédia marca o Narva THK como rebaixado, mas ele jogou 1932; a RSSSF (esthist.html): \"Relegated: none\""],
    "1932": ["a matriz da Wikipédia dá ao Narva THK 1 gol a menos e ao Puhkekodu 1 gol sofrido a menos que as tabelas da "
             "Wikipédia e da RSSSF, que concordam entre si (um placar do Narva THK x Puhkekodu); sem outra fonte jogo a jogo, "
             "a classificação fica com os números publicados"],
    "1993/94": ["o Tevalte (FC Lantana Tallinn) fica fora da tabela oficial (desclassificado), mas os 22 jogos dele contam para "
                "os adversários: por isso 132 jogos para os 11 clubes da tabela"],
    "1994/95": ["a RSSSF dá dois rebaixados, o Norma e o DAG (\"Relegated: FC Norma Tallinn, DAG Tartu\"); a Wikipédia marca "
                "só o Norma"],
    "2005": ["o Kuressaare (9º) perdeu a barragem com o Ajax Lasnamäe, da Esiliiga (RSSSF, est05.html: \"Ajax promoted, "
             "Kuressaare relegated\"): rebaixado, como na regra; a Wikipédia marca só o Dünamo"],
    "2008": ["o TVMK terminou em 3º em campo, mas a federação o pôs em 10º por falta de licença (nota da tabela da "
             "Wikipédia; a RSSSF dá o mesmo 10º lugar): por isso nenhum critério reproduz a ordem só pelos números"],
    "2025": ["o ogol dá dois jogos do Flora e do Paide em 21/06/2025, às 13:00 (o Flora 1-2 Paide da 16ª rodada e o Paide 2-1 "
             "Flora da 20ª); os dois placares fecham com as tabelas e com a matriz da Wikipédia, mas a data de um deles está "
             "errada; a RSSSF de 2025 não tem as rodadas: sem fonte para saber qual (ficam as do ogol)"],
    "1998": ["a Wikipédia marca o Lelle como rebaixado, mas ele ficou na liga com a fusão do Tallinna Sadam e do Levadia "
             "Maardu (RSSSF, est99.html: \"Thanks to this, Lelle SK kept its place in the Meistriiliga for 1999\")"],
}
# temporada interrompida (INTERROMPIDA, em edicoes.py): o que houve, para o formato da edição
INTERROMPIDA_TEXTO: dict[str, str] = {}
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
# jogo do ogol que valeu derrota para os dois: (temporada, mandante, visitante, data) -> motivo e fonte
DOIS_OGOL: dict[tuple, str] = {
    ("2009", "Kuressaare", "Nõmme Kalju", "2009-07-14"): (
        "o Kalju escalou estrangeiros de fora da UE demais (RSSSF, est09.html, 19ª rodada: \"awarded 0-0 loss to both; "
        "originally 2-3, Kalju fielded too many non-EU ...\"; \"2 more losses than wins due to award of one match against "
        "both clubs\")"),
}
# jogo do ogol que não houve: id -> motivo e fonte
IGNORA_OGOL: dict[str, str] = {
    "7796997": ("Flora x Levadia (12/12/2020, play-off do título): não houve, cancelado pela covid nos dois clubes (RSSSF, "
                "est2020.html: \"n/p ... cancelled due to positive Covid-19 cases in both clubs\"; \"remaining match not "
                "played\"); \"DA\" no ogol"),
}
# resultado de mesa em que as tabelas contam os gols de campo: (temporada, mandante, visitante, data) -> (vencedor, gols
# de campo, gols de campo, motivo)
MESA: dict[tuple, tuple] = {}
EXCLUIDO: dict[str, tuple[str, str]] = {}
# clube com os resultados anulados que fica FORA do pacote, como na tabela oficial: os jogos dele saem do ogol, da matriz e
# das rodadas da RSSSF; a nota vai para a edição. temporada -> [(clube, motivo e fonte)]
FORA_ANULADOS: dict[str, list[tuple[str, str]]] = {}
# clube desclassificado no fim da temporada, fora da tabela oficial (os jogos dele valem para os adversários; ele fica no
# fim da classificação, sem números): temporada -> (clube, motivo e fonte)
DESCLASSIFICADO: dict[str, tuple[str, str]] = {
    "1993/94": ("Lantana Tallinn", "o FC Tevalte foi desclassificado uma rodada antes do fim, por suspeita de manipulação "
                                   "de resultados, e o jogo que faltava foi dado ao adversário (RSSSF, est94.html: \"FC Tevalte "
                                   "was disqualified one round before the end of the championship because of match fixing "
                                   "allegations\", e a tabela dela sem o Tevalte; Wikipédia: \"disqualified after 21 matches "
                                   "for alleged corruption\")"),
}

# nome da época (D-03): vai no nomes_fonte como "epoca:" e o painel o mostra nas telas de edição. O nome com que o clube
# aparece nas tabelas da Wikipédia das temporadas, quando é outro que o de hoje
EPOCAS: dict[str, list[tuple[str, str, str]]] = {}
# (preenchido por epocas_d03, a função comum; aqui os nomes conferidos à mão que são só a forma curta do nome de hoje)
EPOCAS_IGNORAR: dict[str, set] = {
    "Nõmme Kalju": {"Kalju"}, "Paide Linnameeskond": {"Paide"},   # (a forma curta: JK Nõmme Kalju, Paide Linnameeskond)
    "Tallinna JK": {"Tallinna Jalgpalliklubi"}, "Tartu JK": {"Tartu Jalgpalliklubi"},   # (o "JK" por extenso)
}

COMPETICAO = {
    "slug": "est-1", "nome": "Campeonato Estoniano", "nome_curto": "Estoniano", "tipo": "liga", "nivel": 1,
    "pais": "EST", "pais_nome": "Estônia", "regiao": None, "confederacao": "UEFA",
    "rotulo_painel": "Estoniano", "menu_painel": "Estônia · 1ª divisão",
    "do_painel": "do Campeonato Estoniano", "o_painel": "o Campeonato Estoniano",
    "observacao": "Os títulos da Estônia independente: o campeonato do entreguerras (mata-mata de 1921 a 1928, liga de "
                  "1929 a 1939/40) e a Meistriliiga desde 1992 (a primavera de 1992, outono-primavera de 1992/93 a "
                  "1997/98, o outono de transição de 1998 e ano civil desde 1999). Fora a guerra e a liga da RSS da "
                  "Estônia (1941-1991).",
}


def faixa(rotulos) -> str:
    a = sorted(rotulos, key=TEMPORADAS_ORDEM.get)
    return f"{a[0]}-{a[-1]}" if a[0] != a[-1] else a[0]


TEMPORADAS_ORDEM = {t: i for i, t in enumerate(TEMPORADAS + [PROXIMA])}
# as temporadas em liga (a matriz da Wikipédia ou o ogol); o mata-mata de 1921 a 1928 tem montagem própria
LIGA = LIGA_ANTIGA + OUTONO + MODERNAS


SEM_PONTO_0A0: set = set()


def pontos(t: str) -> tuple:
    if t in SEM_PONTO_0A0:
        return (2, 1, 0, 30)
    return TRES if ano_inicio(t) >= 1994 else DOIS   # 3 pontos por vitória desde 1994/95 (2 até 1993/94)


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
    # (a célula com a cor: "{{bg|#CCF9FF|+:-}}", o W.O. de 1992 e 1993/94)
    txt = re.sub(r"\{\{\s*bg\s*\|[^|{}]*\|([^{}]*)\}\}", r"\1", txt, flags=re.I)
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
                          and x["clube"] != ANULADOS_OGOL.get(t, ("",))[0]
                          and x["clube"] not in {c for c, _ in FORA_ANULADOS.get(t, [])}
                          and x["clube"] != DESCLASSIFICADO.get(t, ("",))[0])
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
        # (W.O. com o travessão: "+–-" e "-–+", 1995/96)
        limpo = re.sub(r"(\|\s*match_[^_|=\s]+_[^_|=\s]+\s*=\s*)([+-])\s*[–—]\s*([+-])(?=\s*(?:\n|\|))", r"\g<1>\2:\3", limpo)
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
        fora_an = {c for c, _ in FORA_ANULADOS.get(t, [])}   # (os resultados anulados ficam fora: FORA_ANULADOS)
        jogos = [j for j in jogos if not {j["m"], j["v"]} & fora_an]
        vazios = [j for j in vazios if not {j["m"], j["v"]} & fora_an]
        blocos.append({"clubes": {c for j in jogos for c in (j["m"], j["v"])}, "jogos": jogos,
                       "caminho": caminho(mm.start()), "vazios": vazios, "inv": mm.start()})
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
            if mudou_dia(o.get("data"), o["hora"], "ogol", "est-1"):
                n += jogado
                o = dict(o, hora=None)
            else:
                h = hora_local(o.get("data"), o["hora"], "ogol", "est-1")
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
    fora_an = {c for c, _ in FORA_ANULADOS.get(t, [])}
    n_fora = Counter()
    for o in hora_ogol(t, json.loads((DADOS / "ogol" / f"est1_{t.replace('/', '-')}.json").read_text(encoding="utf-8"))):
        # (os jogos do clube com os resultados anulados ficam fora, como na tabela oficial: FORA_ANULADOS)
        c_fora = fora_an & {clubes.ogol(o["mandante_id"], t), clubes.ogol(o["visitante_id"], t)}
        if c_fora:
            n_fora.update(c_fora)   # (o jogo entre dois deles conta para os dois)
            continue
        # "ANU" no ogol é o jogo decidido fora de campo (W.O., não jogado): fica no calendário, sem placar, e
        # ganha o da matriz da Wikipédia; menos as rodadas que não houve depois da interrupção de 2021/22 (19 a 30)
        if str(o["id"]) in PLACAR_ADI_OGOL:
            gm_, gv_, motivo_ = PLACAR_ADI_OGOL[str(o["id"])]
            OGOL_AVISOS[t].append(f"{o['mandante']} x {o['visitante']} ({o['data']}): fica {gm_}-{gv_} ({motivo_})")
            o = dict(o, gols_mandante=gm_, gols_visitante=gv_, resultado=f"{gm_}-{gv_}")
        # ("DA" no ogol: o W.O. do clube que desistiu no meio da temporada, como o FC Yerevan em 2019/20: como o "ANU")
        anu_jogo = o["resultado"] in ("ANU", "DA") and not (t in INTERROMPIDA and (o.get("rodada") or 0) > 18)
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
    for c, n in sorted(n_fora.items()):
        OGOL_AVISOS[t].append(f"{n} jogos do {c} no ogol ficam fora do pacote (resultados anulados: FORA_ANULADOS)")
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
    """(Sem uso no est-1: o football-data não tem a liga estoniana.)"""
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
    for arq in sorted((DADOS / "espn").glob("est1_*.json")):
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
    """estchamp.html, as duas partes "Republic of Estonia": "1921      Sport Tallinn", "1937/38   Estonia Tallinn",
    "1998      FC Flora Tallinn [transitional championship]"; a guerra e a RSS da Estônia (no meio) ficam fora."""
    txt = texto_rsssf(DADOS / "rsssf" / "estchamp.html")
    res = {}
    for parte in txt.split("Republic of Estonia")[1:3]:
        parte = re.split(r"during World War II|Top Champions", parte)[0]
        for m in re.finditer(r"^(\d{4}(?:/\d{2})?)\s+(\S.*?)\s*$", parte, re.M):
            nome = re.sub(r"\s*\[.*?\]", "", m.group(2)).strip()
            if m.group(1) in TEMPORADAS_ORDEM and m.group(1) != PROXIMA:
                res[m.group(1)] = nome
    return res


def _byte_solto(e: UnicodeDecodeError):
    """Byte que não é UTF-8 nas páginas estonianas da RSSSF: lido como cp1252 ("Põlevkivi", "Gorjatšov")."""
    return e.object[e.start:e.start + 1].decode("cp1252", errors="replace"), e.start + 1


codecs.register_error("est_byte_solto", _byte_solto)


def texto_rsssf(arq: Path) -> str:
    """O encoding varia de página para página (pesquisa de escopo): UTF-16 com o BOM (est2026), UTF-8 (est2022) e
    ISO-8859-1/cp1252 na maioria. UTF-8, com os bytes soltos lidos como cp1252. O travessão do placar vira hífen."""
    raw = arq.read_bytes()
    if raw[:2] in (b"\xff\xfe", b"\xfe\xff"):
        txt = raw.decode("utf-16")
    else:
        txt = raw.decode("utf-8", errors="est_byte_solto")
    txt = html.unescape(re.sub(r"<[^>]+>", "", txt)).replace("\r", "").replace("﻿", "")
    return txt.replace("\x96", "-").replace("–", "-").replace("\xa0", " ")


URL_HIST = "https://www.rsssf.org/tablese/esthist.html"


def secao_hist(t: str) -> str:
    """O trecho da temporada na esthist.html (de "1921" até o título da seguinte)."""
    txt = texto_rsssf(DADOS / "rsssf" / "esthist.html")
    rot = t if "/" in t else t
    m = re.search(rf"(?m)^{re.escape(rot)}\s*$", txt)
    if not m:
        return ""
    fim = re.search(r"(?m)^(19\d\d(?:/\d\d)?)\s*$", txt[m.end():])
    return txt[m.end():m.end() + fim.start()] if fim else txt[m.end():]


def pagina_rsssf(t: str) -> tuple[str, str] | None:
    """Texto da temporada na RSSSF (rsssf_nome em edicoes.py): a página da temporada (que traz depois a copa e as divisões
    de baixo) ou, antes de 1992, o trecho dela na esthist.html."""
    if ano_fim(t) < 1992:
        sec = secao_hist(t)
        return (sec, URL_HIST) if sec else None
    arq = DADOS / "rsssf" / f"{rsssf_nome(t)}.html"
    if not arq.exists():
        return None
    return texto_rsssf(arq), rsssf_url(t)


RSSSF_APELIDOS: dict[str, str] = {}
# nome curto das rodadas da RSSSF que só vale numa temporada: (temporada, nome em minúsculas) -> chave
RSSSF_APELIDOS_T: dict[tuple, str] = {}


def nome_rs_1(s: str, t: str | None = None) -> str | None:
    s_ = s.strip().lower()
    return RSSSF_APELIDOS_T.get((t, s_)) or RSSSF_APELIDOS.get(s_) or clubes.esd(sem_pontos(s), t)


def nome_rs(s: str, t: str | None = None) -> set:
    c = nome_rs_1(s, t)
    return set(clubes.familia(c)) if c else set()


def awd_rsssf(t: str) -> list[tuple[set, set, str]]:
    """(Sem uso no est-1: os W.O. vêm do ogol, das notas da matriz da Wikipédia e das rodadas da RSSSF em casar_rsssf.)"""
    return []


# ------------------------------------------------------------------ rodadas da RSSSF (1997/98 a 2026)
MESES = {m: i for i, m in enumerate("Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split(), 1)}
# títulos de seção da página da temporada: as fases da liga ("Fall Season", "Spring Season" em 1997/98; "Regular Stage",
# "Championship Playoff", "Fifth Place Playoff" e "Relegation Playoff" em 2020 e 2021), o que fica fora (as barragens com
# a Esiliiga) e o fim da liga (a copa, as divisões de baixo: o leitor para neles)
SECAO_LIGA = re.compile(r"(?i)^\s*(fall season|spring season|regular stage|championship playoff|fifth place playoff|"
                        r"relegation playoff|premium liiga \d{4}|meistriliiga \d{4})\s*:?\s*$")
SECAO_FORA = re.compile(r"(?i)^\s*(promotion/relegation|relegation/promotion|promotion play-?off|premier division promotion|"
                        r"relegation play-off\b|\[?meistriliiga üleminek)")
SECAO_FIM = re.compile(r"(?i)^\s*(eesti karikas|estonian? (fa )?cup|cup \d{4}|evald tipneri|superkarikas|super ?cup|esiliiga|"
                       r"first division|second division|second level|third level|lower levels|estonia second level|"
                       r"list of champions)")
# nota entre colchetes depois do placar que não é a lista dos autores dos gols
NOTA_RS = re.compile(r"(?i)award|annul|correct|abandon|dns|ineligib|forfeit|not played|replay|expel|withdr|w/o|technical|"
                     r"cancel|played in|originally")


def _data_rs(txt: str | None, t: str) -> str | None:
    """"Aug 22" -> "1997-08-22": no ano civil, o ano da temporada; no outono-primavera, de julho em diante o ano de
    início. "Aug 9,10", "Aug 16-18" e as datas com "?" ficam sem data (a RSSSF dá os dias da rodada, não o do jogo)."""
    m = re.match(r"^\s*([A-Za-z]{3})[a-z]*\.?\s+(\d{1,2})\s*$", txt or "")
    if not m or m.group(1).title() not in MESES:
        return None
    mes = MESES[m.group(1).title()]
    # (de julho em diante o ano de início: a primavera de 1997/98 vai até junho de 1998; com "mes >= 6", os jogos de
    # 10 e 14/06/1998 ficavam em 1997, antes do começo da temporada)
    ano = (ano_inicio(t) if mes >= 7 else ano_inicio(t) + 1) if "/" in t else ano_inicio(t)
    try:
        return date(ano, mes, int(m.group(2))).isoformat()
    except ValueError:
        return None


RODADAS_RS: dict[str, list[dict]] = {}


# D-228 (Guilherme, 25/12/2026): o jogo cuja página dá só um intervalo de dias ("[Aug 2,3]", "[Aug 16-18]", "[May 29 -
# Jun 3]") fica sem data, com "data entre ... (a página dá só o intervalo)" na observação. O intervalo com hífen vale até
# 31 dias; a lista de dias ("[Oct 28, Nov 4]") só até 7 (mais é a data de dois jogos). Com "?" ("[Jun 7,8?]"), nem o
# intervalo é certo: fica sem data, sem a observação.
_MES_IV = r"([A-Za-z]{3})[a-z]*\.?"
_INTERVALOS = (re.compile(rf"^{_MES_IV}\s*(\d{{1,2}})\s*([-,&/])\s*(\d{{1,2}})$"),                     # Aug 2,3
               re.compile(rf"^{_MES_IV}\s*(\d{{1,2}})\s*([-,])\s*{_MES_IV}\s*(\d{{1,2}})$"))           # May 29 - Jun 3


def _intervalo_rs(txt: str | None, t: str) -> tuple[str, str] | None:
    """D-228: "Aug 2,3" -> ("1997-08-02", "1997-08-03") (o ano como em _data_rs); None se não for um intervalo."""
    s = (txt or "").strip().strip("[]").strip()
    m = _INTERVALOS[0].match(s)
    if m:
        m1, d1, sep, d2 = m.groups()
        m2 = m1
    else:
        m = _INTERVALOS[1].match(s)
        if not m:
            return None
        m1, d1, sep, m2, d2 = m.groups()
    a, b = _data_rs(f"{m1} {d1}", t), _data_rs(f"{m2} {d2}", t)
    if not a or not b:
        return None
    dias = (date.fromisoformat(b) - date.fromisoformat(a)).days
    return (a, b) if 1 <= dias <= (31 if sep == "-" else 7) else None


def dias_intervalo(iv: tuple[str, str]) -> str:
    """"2 e 3/08"; se atravessa o mês, "29/05 e 03/06" (como o cze-1)."""
    a, b = date.fromisoformat(iv[0]), date.fromisoformat(iv[1])
    if (a.year, a.month) == (b.year, b.month):
        return f"{a.day} e {b.day}/{b.month:02d}"
    return f"{a:%d/%m} e {b:%d/%m}"


def texto_intervalo(iv: tuple[str, str], data: str | None = None, fonte: str = "", incerto: bool = False) -> str:
    """D-228: "data entre 2 e 3/08 (a página dá só o intervalo)"; com a data exata de outra fonte que cai fora do
    intervalo, "a RSSSF dá só o intervalo (entre ...); a data do <fonte>, que fica, cai fora dele" (como o cze-1)."""
    if data and not iv[0] <= data <= iv[1]:
        return f"a RSSSF dá só o intervalo (entre {dias_intervalo(iv)}); a data do {fonte}, que fica, cai fora dele"
    if data:
        return ""
    # (o texto padrão do intervalos.py; com "?", "(a página dá só o intervalo, com "?")")
    return intervalos.nota_d228({"tipo": "intervalo", "ini": iv[0], "fim": iv[1], "incerto": incerto})


def _fecha_txt(s: str) -> bool:
    """O texto dos autores (entre parênteses ou colchetes) já fechou?"""
    return s.count("(") <= s.count(")") and s.count("[") <= s.count("]")


def rodadas_rsssf(t: str) -> list[dict]:
    """Os jogos da liga, rodada a rodada, na página da temporada da RSSSF (desde 1997/98): "Round 3 [Mar 17]" ou "Round 1"
    seguido de "[Aug 7]", e "Flora Tallinn    4-0 Valga" com os autores dos gols na linha de baixo, recuada, entre
    colchetes ("[Johansson 13, 23; Krõm 29]", "[Zelinski 10 - Sidorenkov 25. Att: 150]"), às vezes em várias linhas, ou
    começando com "G:" (1998: "G: Viikmäe (4), Zelinski 2 (53,60) - Rooba (73p)"). W.O.: "Levadia  -:+ TVMK [awarded 0-0
    to TVMK]" e "Kalju   awd Infonet [awarded 0-0 win to Infonet; originally 1-0 ...]". "n/p" (não jogado) fica fora. As
    seções separam as fases (1997/98: "Fall Season" e "Spring Season"; 2020 e 2021: "Regular Stage" e os play-offs); a
    página acaba na copa ou nas divisões de baixo. Antes de 1997/98, as tabelas de resultados (tabelas_resultados_rsssf)."""
    if t in RODADAS_RS:
        return RODADAS_RS[t]
    pg = pagina_rsssf(t) if ano_fim(t) >= 1998 else None
    if not pg:
        RODADAS_RS[t] = []
        return []
    res, secao, na_liga, rodada, data = [], "", True, None, None
    iv = None   # (o intervalo de dias do cabeçalho, D-228)
    iv_inc, dia_inc = False, None   # (o intervalo com "?" e o dia com "?" da linha de data: D-228 e D-246)
    tabela_vista = False   # (o índice do topo vem antes da tabela; a copa, depois: só ela encerra a liga)
    linhas = pg[0].split("\n")
    i = 0
    while i < len(linhas):
        l = linhas[i].replace("\t", " ")
        i += 1
        st = l.strip()
        if not st:
            continue
        if re.match(r"(?i)^(final )?table:?|^\d+\.\S", st):
            tabela_vista = True
        if not l[0].isspace() and not re.search(r"\d\s*-\s*\d|\bawd\b|\bn/p\b|[+-]:[+-]", l, flags=re.I) \
                and not re.match(r"^(\[|NB\b|\*|\()", st) and len(st) <= 70:
            if SECAO_FIM.match(l) and (res or tabela_vista):   # (o índice do topo: "Premium liiga / Eesti Karikas")
                break
            if SECAO_LIGA.match(l):
                if re.match(r"(?i)^\s*(premium liiga|meistriliiga)", l):
                    continue   # (o nome da liga no começo)
                secao, na_liga, rodada = st.rstrip(":"), True, None
                continue
            if SECAO_FORA.match(l):
                na_liga = False
                continue
        m = re.match(r"^Round (\d+)\s*(?:\[(.*?)\])?", st)
        if m and not l[0].isspace():
            rodada, data = int(m.group(1)), _data_rs((m.group(2) or "").split(".")[0], t)
            iv = _intervalo_rs((m.group(2) or "").split(".")[0], t)
            # (D-228 com "?": "[Jun 7,8?]" é o intervalo, sem data, com "(a página dá só o intervalo, com "?")")
            iv_inc = iv is None and "?" in (m.group(2) or "") and _intervalo_rs(m.group(2).replace("?", ""), t) is not None
            if iv_inc:
                iv = _intervalo_rs(m.group(2).replace("?", ""), t)
            dia_inc = None
            na_liga = True
            continue
        m = re.match(r"^\[([A-Za-z]{3}[a-z]*\.?\s+\d{1,2})\]", st)
        if m and not l[0].isspace():   # "[Aug 7]": a data dos jogos de baixo
            data, iv, iv_inc, dia_inc = _data_rs(m.group(1), t), None, False, None
            continue
        if re.match(r"^\[[^\]]*\]\s*$", st) and not l[0].isspace():   # "[?]", "[Jun 6?]", "[Aug 9,10]": sem data
            data, iv, iv_inc = None, _intervalo_rs(st, t), False
            # D-246 (26/12/2026): "[Jun 6?]" fica com o dia, com "data incerta (a página: 06/06?)"
            dia_inc = _data_rs(st.strip("[] ").rstrip("?").strip(), t) if st.strip("[] ").endswith("?") else None
            data = dia_inc
            continue
        if l[0].isspace() or not na_liga or rodada is None or re.match(r"(?i)^(nb|note|g:)\b", st):
            continue
        if re.match(r"^\d+\.", st) or re.search(r"(?i)\s(bye|n/p)\b", l):   # (tabela, folga, jogo não disputado)
            continue
        # a nota entre colchetes que continua na linha de baixo ("[awarded 0-0 win to Infonet;\n ... player]"): junta
        k = i
        while k < len(linhas) and l.count("[") > l.count("]"):
            partes = re.split(r"\s{3,}", linhas[k].strip())
            l = l + " " + partes[-1]
            if linhas[k][:1].isspace() or len(partes) == 1:
                k += 1
            else:   # (o começo da linha é outra coisa, como o "Round 13" de 2021 ou o "[May 31]" de 2014: fica para depois)
                linhas[k] = linhas[k].rstrip()[:-len(partes[-1])].rstrip()
                break
        awd = False
        w_ = re.match(r"(?i)^(\S.*?)\s+(awd|[+-]:[+-])\s+(.*?)\s*(\[.*)?$", l)
        if w_:
            awd = True
            a_, b_, resto = w_.group(1), re.split(r"\s{3,}", w_.group(3))[0], w_.group(4) or ""
            aw_ = re.search(r"(?i)award\w*\s+(\d+)\s*[-:]\s*(\d+)(?:\s+(?:win\s+)?to\s+(\S+))?", resto)
            if w_.group(2) in ("+:-", "-:+"):
                gm_, gv_ = (3, 0) if w_.group(2) == "+:-" else (0, 3)
            elif aw_ and aw_.group(3) and (aw_.group(1), aw_.group(2)) == ("0", "0"):
                # "awarded 0-0 win to Infonet": vitória sem os gols para quem vem depois do "to" ("awarded 5-0 to Tulevik"
                # é o placar dado, como está)
                quem = clubes._normal(aw_.group(3))[:4]   # ("to Vaprus" no "Pärnu Vaprus awd Viljandi Tulevik")
                gm_, gv_ = (3, 0) if quem in clubes._normal(a_) and quem not in clubes._normal(b_) else (0, 3)
            elif aw_:
                gm_, gv_ = int(aw_.group(1)), int(aw_.group(2))
            else:
                continue
            notas = [resto.strip(" []()")] if resto else []
        else:
            m = re.match(r"^(\S.*?)\s+(\d+)\s*-\s*(\d+)\s+(.*?)\s*$", l)
            if not m:
                continue
            a_, gm_, gv_, cauda = m.group(1), int(m.group(2)), int(m.group(3)), m.group(4)
            # (o resto da linha depois de 3 espaços é nota, data ou o fim da nota de outro jogo)
            b_ = re.split(r"\s{3,}|\s*\[|\s*\(", cauda)[0].strip()
            notas = re.findall(r"\[([^\]]*)\]?", cauda)
        d_jogo = next((_data_rs(n, t) for n in notas if _data_rs(n, t)), None)
        incerta = any("?" in n and _data_rs(n.replace("?", ""), t) for n in notas)
        # D-246 (26/12/2026): o dia com "?" na linha do jogo ("[Jun 10?]") fica, com "data incerta (a página: 10/06?)"
        d_inc = next((_data_rs(n.replace("?", ""), t) for n in notas if "?" in n and _data_rs(n.replace("?", ""), t)),
                     None) if not d_jogo else None
        texto_n = [n.strip() for n in notas if not _data_rs(n, t) and NOTA_RS.search(n)]
        # os autores: a linha de baixo, recuada, entre colchetes ou começando com "G:" (às vezes em várias linhas)
        gols_txt = None
        i = k
        if i < len(linhas) and re.match(r"^\s*(\[|G:)", linhas[i]) and (linhas[i][:1].isspace() or
                                                                       linhas[i].lstrip().startswith("G:")) \
                and not _data_rs(linhas[i].strip(" []"), t) and not re.match(r"(?i)^\s*\[missed", linhas[i]):
            g = linhas[i].strip()
            i += 1
            if g.startswith("G:"):   # (1998: a continuação vem recuada, sem colchete)
                while i < len(linhas) and linhas[i][:1].isspace() and linhas[i].strip() and \
                        not re.match(r"^\s*\[", linhas[i]):
                    g += " " + linhas[i].strip()
                    i += 1
            else:
                while not _fecha_txt(g) and i < len(linhas) and linhas[i][:1].isspace():
                    g += " " + linhas[i].strip()
                    i += 1
            gols_txt = g
        res.append({"secao": secao, "rodada": rodada, "data": d_jogo or (d_inc if incerta else data),
                    "intervalo": None if d_jogo or incerta else iv, "iv_incerto": iv_inc and not (d_jogo or incerta),
                    "nota_data": intervalos.nota_d246(d_inc) if d_inc else
                    intervalos.nota_d246(dia_inc) if dia_inc and not d_jogo and data == dia_inc else None,
                    "a": a_.strip(),
                    "b": b_.strip(), "gm": gm_, "gv": gv_, "nota": "; ".join(texto_n) or None, "awd": awd,
                    "anulado": any(re.search(r"(?i)annul", n) for n in notas), "gols_txt": gols_txt})
    res = [r for r in res if not r["anulado"]]
    RODADAS_RS[t] = res
    return res


def tabelas_resultados_rsssf(t: str) -> list[dict]:
    """As tabelas de resultados (cruzamentos) das páginas de 1992 a 1996/97: o nome no começo da linha e os placares nas
    colunas, na ordem das linhas ("FC Flora        ***  12-0   0-0 ..."; "+:-" e "-:+" são W.O.). Cada bloco, com o
    título da seção que vem antes ("Masters Division Western Zone Spring 1992", "* 1st Phase", "* 2nd Phase"): [{"secao",
    "clubes": [nome], "jogos": [(i, k, gols, gols, wo)]}]."""
    pg = pagina_rsssf(t)
    if not pg:
        return []
    res, bloco, cab = [], None, []
    for l in pg[0].split("\n"):
        cel = re.findall(r"\*\*\*|[+-]:[+-]|\d+-\s*\d+|\bx\b", l)
        m = re.match(r"^(\S.*?)\s{2,}(?=\*\*\*|[+-]:[+-]|\d+-)", l)
        if m and len(cel) >= 3 and "***" in cel:
            if bloco is None:
                bloco = {"secao": " / ".join(cab[-2:]), "clubes": [], "linhas": []}
            bloco["clubes"].append(m.group(1).strip())
            bloco["linhas"].append(cel)
            continue
        if bloco is not None:
            res.append(bloco)
            bloco = None
        st = l.strip()
        if st and not re.match(r"^\d+\.", st) and len(st) < 80 and not re.search(r"\d+-\s*\d+", st):
            cab.append(st)
    if bloco is not None:
        res.append(bloco)
    for b in res:
        jogos = []
        for i, cel in enumerate(b["linhas"]):
            k = 0
            for c in cel:
                if c == "***":
                    k += 1
                    continue
                if k == i:
                    k += 1
                if k >= len(b["clubes"]):
                    break
                if c in ("+:-", "-:+"):
                    jogos.append((i, k, 3 if c == "+:-" else 0, 0 if c == "+:-" else 3, True))
                elif re.match(r"\d+-\s*\d+", c):
                    g1, g2 = re.split(r"-\s*", c)
                    jogos.append((i, k, int(g1), int(g2), False))
                k += 1
        b["jogos"] = jogos
    return res


def _itens(s: str) -> list[str]:
    """Separa pelas vírgulas de fora dos parênteses ("Zelinski 2 (53,60), Oper" -> ["Zelinski 2 (53,60)", "Oper"])."""
    res, nivel, atual = [], 0, ""
    for ch in s:
        nivel += (ch == "(") - (ch == ")")
        if ch == "," and nivel == 0:
            res.append(atual)
            atual = ""
        else:
            atual += ch
    return [x.strip() for x in res + [atual] if x.strip()]


def _lado(lado: str, por_minuto: bool) -> list[tuple] | None:
    """Os gols de um lado: [(jogador, minuto, acréscimo, tipo)]. Com minuto: "Oper 4, 11, 12", "Reim 11 pen", "Židkov
    50og", "Purje 45+1"; sem minuto (o número é a quantidade): "Krõm 3", "Kolbassenko"."""
    gols, nome = [], None
    for tok in _itens(lado):
        tok = tok.strip(" .")
        if not tok:
            continue
        m = re.fullmatch(r"(?i)(.*?)\s*(\d{1,3})(?:\s*\+\s*(\d{1,2}))?'?\s*(pen|p|og|o\.g\.)?", tok)
        if m and por_minuto:
            if m.group(1):
                nome = m.group(1).strip(" -")
            if not nome or re.search(r"\d|\?", nome):
                return None
            tipo = {"pen": "penalti", "p": "penalti", "og": "contra", "o.g.": "contra"}.get((m.group(4) or "").lower(),
                                                                                         "normal")
            gols.append((nome, int(m.group(2)), int(m.group(3)) if m.group(3) else None, tipo))
            continue
        if por_minuto:
            return None   # (o jogador sem o minuto, na página com os minutos)
        m = re.fullmatch(r"(?i)([^\d()]+?)\s*(\d)?\s*(?:\(?\s*(pen|og)\s*\)?)?", tok)
        if not m or re.search(r"\?", m.group(1)):
            return None
        n = int(m.group(2)) if m.group(2) else 1
        tipo = {"pen": "penalti", "og": "contra"}.get((m.group(3) or "").lower(), "normal")
        gols += [(m.group(1).strip(" -"), None, None, tipo)] * n
    return gols


def autores_rs(r: dict, t: str) -> tuple | None:
    """Os autores dos gols de um jogo das rodadas da RSSSF, quando a conta fecha com o placar: (gols do mandante, gols do
    visitante), cada gol (jogador, minuto, acréscimo, tipo). Os lados separados por " - " (desde 2006 e em 1998) ou por
    ";" (1997/98 a 2005); sem separador, os gols são do lado que marcou. Os números são os minutos ("Oper 4, 11, 12") ou,
    no outono de 1997/98, a quantidade de gols ("Krõm 3, Kolbassenko"): fica a leitura que fecha com o placar. 1998: "G:
    Zelinski 2 (53,60)" (a quantidade e os minutos entre parênteses). O gol contra fica no lado do clube que ganhou o gol,
    como na RSSSF."""
    txt = r.get("gols_txt")
    if not txt or r.get("awd") or r.get("anulado"):
        return None
    corpo = txt.strip()
    if corpo.startswith("G:"):
        corpo = corpo[2:].strip()
        # "Zelinski 2 (53,60)" -> "Zelinski 53, 60"; "Viikmäe (4)" -> "Viikmäe 4"; "(73p)" -> "73p"
        corpo = re.sub(r"(\S)\s+\d\s*\(([^()]*)\)", lambda m: m.group(1) + " " + m.group(2), corpo)
        corpo = re.sub(r"\s*\(([^()]*)\)", lambda m: " " + m.group(1), corpo)
    elif corpo[:1] == "[":
        corpo = corpo[1:corpo.rfind("]")] if "]" in corpo else corpo[1:]
    corpo = re.split(r"(?i)\.?\s*\b(?:att|attendance|missed pen|missed pk)\b\s*:?", corpo)[0].strip(" .")
    if ano_inicio(t) >= 2006:   # (desde 2006 os lados vêm separados por " - " e o ";" separa os jogadores: 2026)
        corpo = corpo.replace(";", ",")
    if not corpo or re.search(r"(?i)missing|unknown|technical|award|\?", corpo):
        return None
    gm, gv = r["gm"], r["gv"]
    sep = r"\s+-\s+"
    if re.search(sep, corpo):
        lados = [x.strip() for x in re.split(sep, corpo.replace(";", ","))]
    elif ";" in corpo:
        lados = [x.strip() for x in corpo.split(";")]
    else:
        lados = [corpo]
    if len(lados) == 1:
        if gm and gv:
            return None
        lados = [lados[0], ""] if gm else ["", lados[0]]
    if len(lados) != 2:
        return None
    leituras = []
    for por_minuto in (True, False):
        res = [_lado(x, por_minuto) for x in lados]
        if all(x is not None for x in res) and (len(res[0]), len(res[1])) == (gm, gv):
            leituras.append(tuple(res))
    if len(leituras) != 1:   # (nenhuma leitura fecha, ou as duas fecham: fica sem autores)
        return None
    return leituras[0]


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
    """(Sem uso no est-1: as datas do ogol ficam; as da RSSSF só entram nos jogos da matriz, em casar_rsssf.)"""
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
    rs = rodadas_rsssf(t) or cruzamentos_rs(t)   # (1992/93 a 1996/97: as tabelas de resultados, sem rodada e sem data)
    if not rs:
        return
    cruz = not rodadas_rsssf(t)
    cs = {x["clube"] for e in etapas for x in e["tb"]["ativos"]} | ({DESCLASSIFICADO[t][0]} if t in DESCLASSIFICADO else set())
    for r in rs:
        r["A"], r["B"] = nome_rs_curto(r["a"], cs, t), nome_rs_curto(r["b"], cs, t)

    def fase_da(r):   # (1994/95 a 1997/98: o outono é a fase regular e a primavera o grupo do título)
        s_ = r["secao"].lower()
        if not any(e["fase"] != "Liga" for e in etapas):
            return None
        return ("Fase regular" if "fall season" in s_ else "Grupo do título" if "spring season" in s_ else None)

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
            j["obs"] = "; ".join(x for x in (j["obs"], texto_intervalo(r["intervalo"], j["data"], "ogol",
                                                                       r.get("iv_incerto"))) if x)
            j["intervalo"] = r["intervalo"]
        j["fonte"] = "Wikipédia (matriz) + RSSSF"
        if r.get("awd") or r["nota"] and re.search(r"(?i)award|technical", r["nota"]):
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
    ocorr.append((f"RSSSF (tabela de resultados): {casados} de {total} jogos da matriz com o par da RSSSF" if cruz else
                  f"RSSSF rodada a rodada: {casados} de {total} jogos da matriz com a rodada"
                  f" ({sum(1 for e in etapas for j in e['jogos'] if j.get('_rs') and j['data'])} com a data)")
                 + (f"; {len(sem)} jogos da RSSSF sem par na matriz (ex.: {sem[0]['a']} {sem[0]['gm']}-{sem[0]['gv']} "
                    f"{sem[0]['b']}, rodada {sem[0]['rodada']})" if sem else ""))


def epocas_d03(nomes: dict, ignorar: dict[str, set] | None = None) -> dict[str, list[tuple[str, str, str]]]:
    """D-03 (item 6 do parecer de 26/12/2026): os nomes de época pela função comum (coleta/comum-europa/epocas.py), a partir
    dos nomes das tabelas da Wikipédia em cada temporada ("wikipedia:<nome>" no nomes_fonte). A cidade de hoje no começo
    do nome de exibição ("Pärnu Vaprus", "Tallinna Dünamo") não é a palavra principal: compara-se com o nome sem ela
    ("Vaprus"), e a cidade, a chave e a exibição contam como nome de hoje. Numa temporada com dois nomes na Wikipédia,
    vale o que não é de época. `ignorar`: {exibição: nomes conferidos à mão que não são de época (a forma curta)}."""
    res = {}
    for c, fontes in nomes.items():
        if c not in clubes.CLUBES:
            continue
        ex, cid = clubes.exibicao(c), clubes.CLUBES[c][0] or ""
        palavras = ex.split()
        while len(palavras) > 1 and epocas_comum._palavras(palavras[0]) and epocas_comum._palavras(cid) and all(
                any(epocas_comum._mesma(p, q, 0.75) for q in epocas_comum._palavras(cid))
                for p in epocas_comum._palavras(palavras[0])):
            palavras = palavras[1:]
        base, cidades = " ".join(palavras), [cid, ex, c]
        por_t = defaultdict(set)
        for k, ts in fontes.items():
            fonte, _, nome = k.partition(":")
            if fonte == "wikipedia":
                for t in ts:
                    por_t[t].add(nome)
        um = {t: sorted(ns, key=lambda n: (epocas_comum.e_nome_de_epoca(n, base, cidades), n))[0]
              for t, ns in por_t.items()}
        fx = epocas_comum.faixas(um, base, cidades, TEMPORADAS_ORDEM.get, ignorar=(ignorar or {}).get(ex, ()))
        if fx:
            res[ex] = fx
    return res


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
                       r"[:-]\s*(\d+)\s+(?:(?:[+-]\s*\d+|0)\s+(?=-?\d+\b))?(-?\d+)(?:\s.*)?$")


def tabelas_rsssf(t: str) -> list[list[dict]]:
    """As tabelas da temporada na RSSSF, na ordem da página (a 1ª é a da liga ou a da fase regular; nos anos de dois
    grupos, os grupos; nas páginas de temporada, depois vêm o play-off, o play-out e as divisões de baixo)."""
    pg = pagina_rsssf(t)
    if not pg:
        return []
    res, linhas = [], []
    for l in pg[0].split("\n"):
        # (o zero como "-" nas tabelas de 1992 a 1997/98: "14   10    4    -    32- 4    34")
        m = LINHA_TAB.match(re.sub(r"(?<=\s)-(?=\s)", "0", l.replace("\t", " ")))
        if m:
            grupo, pos, nome, j, v, e, d, gp, gc, p = m.groups()
            if grupo and linhas:   # 1992: o grupo B começa logo depois do A
                res.append(linhas)
                linhas = []
            cidade = re.search(r"\(([^()]+)\)\s*$", l) if ano_fim(t) < 1992 else None   # (esthist: "TJK ... (Tartu)")
            if cidade:
                nome = f"{nome.strip(' .')} ({cidade.group(1)})"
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
    # (est-1: o "Meistriliiga Transition Tournament" de 1994/95 a 1997/98 é o torneio de acesso com a Esiliiga)
    return bool(re.search(r"(?i)first division|birinci|promotion|qualification|relegation play-?offs?\b|transition tournament",
                          " / ".join(tb["caminho"] or [])))


def liga_wiki(t: str, W: dict, pts, ocorr: list[str]) -> dict:
    tb = max(W["tbs"], key=lambda tb: len(tb["ativos"]))
    # (o clube com os resultados anulados, fora da tabela: os jogos dele ficam na matriz, sem placar)
    cs = ({x["clube"] for x in tb["ativos"]} | ({ANULADOS_CLUBE[t][0]} if t in ANULADOS_CLUBE else set())
          | ({DESCLASSIFICADO[t][0]} if t in DESCLASSIFICADO else set()))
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


# fases das temporadas com grupos, pelo título da seção da tabela na Wikipédia: trecho -> (fase, grupo). 1992: os grupos A e
# B; de 2016/17 a 2019/20: o grupo do título ("Championship round") e o de rebaixamento ("Relegation round")
# (1992 e 1995: os grupos 1 e 2 da 1ª fase; 1992, 1998, 2005 e 2019/20: o grupo do título e o de rebaixamento)
# (1998/99: "Fall season" e, na primavera, "Championship group" e "Relegation group"; desde 2022/23: "Phase I" e "Phase
# II", o grupo do título dos 6 primeiros; "phase ii" antes de "phase i", que está dentro dele)
# (est-1, 1994/95 a 1997/98: "Preliminary round" no outono e "Championship Tournament" dos 6 primeiros na primavera)
FASES_WIKI = [("championship tournament", ("Grupo do título", None)), ("preliminary round", ("Fase regular", None)),
              ("championship", ("Grupo do título", None)), ("relegation", ("Grupo de rebaixamento", None))]
FASE_NACIONAL: dict[str, list[tuple]] = {}
# link da Wikipédia que, numa temporada, aponta para outro cadastro: (temporada, chave do link) -> chave certa
LINK_TEMPORADA: dict[tuple, str] = {}
# clubes com os jogos trocados na matriz da Wikipédia: temporada -> [(trecho do título da seção, clube, clube, prova)]
TROCA_MATRIZ: dict[str, list[tuple]] = {}
# placar da matriz que não fecha com as tabelas e que uma 3ª fonte resolve: (temporada, mandante, visitante, gols, gols) ->
# (gols, gols, fonte)
CORRIGE_MATRIZ: dict[tuple, tuple] = {
    ("1995/96", "Lantana Tallinn", "TVMK", 3, 0): (2, 0, "a RSSSF (est96.html, tabela de resultados da 2ª fase: Lantana 2-0 "
                                                         "Tevalte/Marlekor), que fecha com as tabelas da Wikipédia e da RSSSF"),
}
USADOS_MATRIZ: set = set()
DATAS_FINAL: dict[str, tuple] = {}
# clube com os resultados anulados, nos anos da matriz (antes do ogol): temporada -> (clube, motivo e fonte). A matriz da
# Wikipédia não tem os jogos dele: entram os da RSSSF, sem placar (n/p), com o de campo na observação
ANULADOS_CLUBE: dict[str, tuple] = {}
VAGA_VENDIDA: dict[str, tuple] = {}
# temporadas do ogol com fases que ele não separa: a base é a matriz da Wikipédia, com as datas do ogol
MATRIZ_COM_DATAS_OGOL: set = set()
# (1992: os grupos finais levam só os jogos da 1ª fase entre os clubes do mesmo grupo final, "teams carried head-to-head
# group records with them", RSSSF)
LEVA_SO_DO_GRUPO: set = set()
# a classificação final com os números das tabelas publicadas da última fase (D-74): 1992 e 2005, em que os grupos finais
# levam só os jogos da 1ª fase entre os clubes do grupo (os outros jogos da 1ª fase ficam fora da tabela final); 1998 e
# 1995, em que os jogos da matriz não fecham com as tabelas publicadas (a Wikipédia e a RSSSF de acordo entre si)
ULTIMA_FASE: dict[str, tuple] = {"1992": ("Grupo do título", "Grupo de rebaixamento")}
# ajuste positivo da tabela que é bônus, não punição: temporada -> o que é
BONUS: dict[str, str] = {t: "levados do outono para a primavera (a metade dos pontos da 1ª fase, pela tabela publicada)"
                         for t in ("1994/95", "1995/96", "1996/97", "1997/98")}
# tabela de uma fase que é a de partida, não a final: (temporada, trecho do título da seção). 2005: o grupo do título com
# os jogos da 1ª fase entre os seis ("The qualified teams only keep their head-to-head results ... resulting in the following
# table"); a final é a "Final classification"
TABELAS_FORA: set = set()


def tabelas_liga(W: dict) -> list[dict]:
    """Tabelas da 1ª divisão no artigo, sem a de classificação final sem jogos ("Final standings", só jogos e pontos)."""
    return [tb for tb in W["tbs"] if tb["ativos"] and not fora_do_campeonato(tb)
            and not any(t_ == W["t"] and k in " / ".join(tb["caminho"] or []) for t_, k in TABELAS_FORA)
            and not re.search(r"(?i)only_pld_pts\s*=\s*y", str(tb.get("params")))
            and not re.search(r"(?i)^(?!.*group).*final standings|starting table", " / ".join(tb["caminho"] or []))]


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
IA_IB: set = set()   # (sem uso no est-1: o formato IA/IB da srb-1)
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
    base = [b for b in W["blocos"] if b["clubes"] <= cs and len(b["clubes"]) >= len(cs) - 1]
    # (e o 2º quadro da mesma matriz, "match2_", com só os pares que se enfrentaram duas vezes na mesma casa: Faza 2)
    invs = {b["inv"] for b in base}
    return [b for b in W["blocos"] if b["clubes"] <= cs and (b in base or b["inv"] in invs)]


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
        if rs_an:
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


# ------------------------------------------------------------------ as tabelas de resultados da RSSSF (1992 a 1996/97)
def cruzamentos_rs(t: str) -> list[dict]:
    """As tabelas de resultados da RSSSF de 1992/93 a 1996/97 no formato das rodadas (sem rodada e sem data), para o
    casar_rsssf: a "1st Phase" (o outono) é a fase regular ("Fall Season") e a "2nd Phase" (a primavera) o grupo do título
    ("Spring Season"). (1992 tem montagem própria: liga_1992.)"""
    if t == "1992" or not (1992 <= ano_inicio(t) <= 1996):
        return []
    res = []
    for b in tabelas_resultados_rsssf(t):
        s = b["secao"].lower()
        secao = ("Fall Season" if re.search(r"1st phase|autumn", s) else
                 "Spring Season" if re.search(r"2nd phase|spring", s) else "")
        for i, k, gm, gv, wo in b["jogos"]:
            res.append({"secao": secao, "rodada": None, "data": None, "a": b["clubes"][i], "b": b["clubes"][k], "gm": gm,
                        "gv": gv, "nota": "W.O. (\"+:-\" na tabela de resultados da RSSSF)" if wo else None, "awd": wo,
                        "anulado": False, "gols_txt": None})
    return res


# 1992: as seções das tabelas de resultados da RSSSF e as tabelas da Wikipédia: trecho do título -> (fase, grupo)
SECOES_1992 = [("western", ("Primeira fase", "Oeste")), ("eastern", ("Primeira fase", "Leste")),
               ("championship", ("Grupo do título", None)), ("relegation", ("Grupo de rebaixamento", None))]


def liga_1992(t: str, W: dict, pts, ocorr: list[str]) -> dict:
    """1992 (primavera): os grupos regionais Oeste e Leste (7 clubes, turno único) e depois os torneios do título (8) e do
    rebaixamento (6), pelas tabelas de resultados da RSSSF (est92.html). A tabela de resultados mostra cada jogo duas vezes
    (o mesmo placar dos dois lados, sem o mando): o jogo entra uma vez, com o clube da linha de cima como mandante (o mando
    não está nas fontes). Nos torneios finais, os jogos entre clubes do mesmo grupo regional foram levados do grupo (RSSSF:
    "the points won and goals scored for and against were added to the above table, so at the tournaments each team played
    only teams from the other zone"): entram só os jogos novos, e a tabela soma os levados. As tabelas são as da Wikipédia,
    conferidas com as da RSSSF; a matriz da Wikipédia tem os códigos trocados no torneio do rebaixamento e não é usada."""
    blocos = tabelas_resultados_rsssf(t)
    tbs = tabelas_liga(W)
    wo_w = {frozenset((j["m"], j["v"])) for b in W["blocos"] for j in b["jogos"] if j["wo"]}
    etapas, jogos = [], []
    grupo_de: dict[str, str] = {}
    for chave, (fase, grupo) in SECOES_1992:
        tb = next((tb for tb in tbs if chave in " / ".join(tb["caminho"] or []).lower()), None)
        bl = next((b for b in blocos if chave in b["secao"].lower()), None)
        if tb is None or bl is None:
            raise SystemExit(f"{t}: sem a tabela da Wikipédia ou a tabela de resultados da RSSSF de {chave}")
        cs = {x["clube"] for x in tb["ativos"]}
        nomes_bl = []
        for n in bl["clubes"]:
            c_ = nome_rs_curto(n, cs, t)
            if len(c_) != 1:
                raise SystemExit(f"{t}: clube da tabela de resultados da RSSSF ({chave}) sem um clube só: {n} -> {c_}")
            nomes_bl.append(c_.pop())
        placar = {(nomes_bl[i], nomes_bl[k]): (gm, gv, wo) for i, k, gm, gv, wo in bl["jogos"]}
        js, base, dif = [], [], []
        for (a, b), (gm, gv, wo) in placar.items():
            if nomes_bl.index(a) > nomes_bl.index(b):
                continue
            outro = placar.get((b, a))
            if outro is None or (outro[0], outro[1]) != (gv, gm):
                dif.append(f"{a} x {b}: {gm}-{gv} e {outro[1] if outro else '?'}-{outro[0] if outro else '?'}")
            if grupo and a in cs and b in cs:
                grupo_de[a] = grupo_de[b] = grupo
            if not grupo and grupo_de.get(a) == grupo_de.get(b):   # jogo do grupo regional, levado
                levado = [k for k in jogos if k["fase"] == "Primeira fase" and {k["m"], k["v"]} == {a, b}]
                if len(levado) != 1 or ((levado[0]["gm"], levado[0]["gv"]) if levado[0]["m"] == a else
                                        (levado[0]["gv"], levado[0]["gm"])) != (gm, gv):
                    ocorr.append(f"{a} x {b} ({fase.lower()}): o jogo levado do grupo regional não bate com o do grupo "
                                 f"({gm}-{gv})")
                base += levado
                continue
            j = {"m": a, "v": b, "nm": a, "nv": b, "gm": gm, "gv": gv, "fase": fase, "grupo": grupo, "rodada": None,
                 "data": None, "hora": None, "fonte": "RSSSF", "fonte_id": None, "especial": None, "pen": None,
                 "campo": None, "obs": "mando não informado (a RSSSF dá a tabela de resultados, cada jogo dos dois lados; "
                                       "fica como mandante o clube da linha de cima)"}
            if wo or frozenset((a, b)) in wo_w:
                j["especial"] = "awd"
                j["obs"] += ("; W.O. (\"+:-\" na matriz da Wikipédia), com os gols nas tabelas (a RSSSF dá o placar "
                             f"{gm}-{gv})")
            js.append(j)
        if dif:
            ocorr.append(f"tabela de resultados da RSSSF ({chave}) com o placar diferente nos dois lados: {'; '.join(dif[:4])}")
        etapas.append({"fase": fase, "grupo": grupo, "tb": tb, "rs": None, "jogos": js, "base": base,
                       "sem_jogos": not js})
        jogos += js
    ordem = [x["clube"] for e in etapas if e["fase"] in ("Grupo do título", "Grupo de rebaixamento") for x in e["tb"]["ativos"]]
    ocorr.append(f"{len(jogos)} jogos pelas tabelas de resultados da RSSSF (est92.html), cada um uma vez e sem o mando: os "
                 f"grupos regionais (turno único) e os jogos novos dos torneios finais (os entre clubes do mesmo grupo "
                 f"regional foram levados)")
    formato = ("dois grupos regionais (Oeste e Leste, 7 clubes, turno único; o Dvigatel e o Baltika desistiram antes); "
               "depois, os 4 primeiros de cada grupo no torneio do título e os 3 últimos no do rebaixamento, com os "
               "resultados entre clubes do mesmo grupo levados (cada clube jogou só contra os da outra zona); 2 pontos "
               "por vitória; a classificação traz os números das tabelas dos torneios finais")
    return {"etapas": etapas, "jogos": jogos, "ordem": ordem, "formato": formato,
            "fonte_ordem": "Wikipédia (torneio do título, depois o do rebaixamento)", "numeros": None, "ogol": False}


# ------------------------------------------------------------------ 2020 e 2021: a fase regular e os play-offs
# temporadas em que a Wikipédia só tem a tabela total (todas as fases): as tabelas de cada fase vêm da RSSSF, acumuladas
# com a fase regular (os play-offs começam na 28ª rodada)
PLAYOFFS_RS: dict[str, int] = {"2020": 27, "2021": 27}
SECOES_PLAYOFF = [("regular stage", "Fase regular"), ("championship playoff", "Grupo do título"),
                  ("fifth place playoff", "Grupo intermediário"), ("relegation playoff", "Grupo de rebaixamento")]


def tabelas_rs_secoes(t: str) -> dict[str, list[dict]]:
    """As tabelas da página da RSSSF por seção ("Regular Stage", "Championship Playoff"...): a primeira de cada seção."""
    pg = pagina_rsssf(t)
    res, secao = {}, None
    linhas_sec: dict[str, list[str]] = defaultdict(list)
    for l in pg[0].split("\n"):
        st = l.strip()
        if SECAO_FIM.match(l) and res is not None and linhas_sec:
            break
        k = next((f for c_, f in SECOES_PLAYOFF if st.lower() == c_), None)
        if k:
            secao = k
            continue
        if secao:
            linhas_sec[secao].append(l)
    for f, ls in linhas_sec.items():
        res_t, atual = [], []
        for l in ls:
            m = LINHA_TAB.match(re.sub(r"(?<=\s)-(?=\s)", "0", l.replace("\t", " ")))
            if m:
                _, pos, nome, j, v, e, d, gp, gc, p = m.groups()
                atual.append({"posicao": int(pos), "nome": nome.strip(" ."), "jogos": int(j), "vitorias": int(v),
                              "empates": int(e), "derrotas": int(d), "gols_pro": int(gp), "gols_contra": int(gc),
                              "pontos": int(p)})
            elif atual and l.strip() and not re.match(r"^[-_=\s]+$", l):
                res_t.append(atual)
                atual = []
        if atual:
            res_t.append(atual)
        if res_t:
            res[f] = res_t[0]
    return res


def tabela_rs_como_wiki(t: str, linhas: list[dict], cs: set, caminho: str) -> dict:
    """Uma tabela da RSSSF no formato das da Wikipédia (os pontos dos play-offs são os acumulados com a fase regular)."""
    times = []
    for x in linhas:
        c_ = nome_rs_curto(x["nome"], cs, t)
        if len(c_) != 1:
            raise SystemExit(f"{t}: clube da tabela da RSSSF sem cadastro: {x['nome']}")
        c = c_.pop()
        aj = x["pontos"] - (3 * x["vitorias"] + x["empates"])
        times.append({"codigo": c, "nome": x["nome"], "nome_wiki": x["nome"], "clube": c, "vitorias": x["vitorias"],
                      "empates": x["empates"], "derrotas": x["derrotas"], "gols_pro": x["gols_pro"],
                      "gols_contra": x["gols_contra"], "ajuste": aj or None, "posicao": x["posicao"], "status": None,
                      "resultado": None, "nota": None, "hth": None, "bonus": 0, "pk": None, "ativo": True})
    return {"times": times, "ativos": times, "params": {}, "caminho": [caminho], "inicio": 0, "da_rsssf": True}


def liga_playoffs(t: str, W: dict, jogos: list[dict], ocorr: list[str]) -> dict:
    """2020 e 2021: 27 rodadas (três turnos) e depois os play-offs em turno único, cada um com os pontos da fase regular:
    o do título (4 clubes em 2020, 6 em 2021), o do 5º lugar (2020, 2 clubes) e o do rebaixamento (4). A Wikipédia só tem a
    tabela total (todas as fases): as tabelas de cada fase são as da RSSSF (acumuladas, como os jogos). Os jogos do ogol se
    separam pela rodada (até a 27ª, a fase regular) e pelos clubes de cada play-off."""
    tb_w = max(W["tbs"], key=lambda tb: len(tb["ativos"]))
    cs = {x["clube"] for x in tb_w["ativos"]}
    secs = tabelas_rs_secoes(t)
    ult = PLAYOFFS_RS[t]
    # (o jogo do play-off com a rodada do ogol baixa: o do 5º lugar de 2020 é o "R1"; a RSSSF dá a fase de cada jogo)
    fase_rs = {}
    for r in rodadas_rsssf(t):
        fase_r = next((f for c_, f in SECOES_PLAYOFF if r["secao"].lower() == c_), None)
        for a_ in nome_rs_curto(r["a"], cs, t):
            for b_ in nome_rs_curto(r["b"], cs, t):
                fase_rs.setdefault((a_, b_, r["data"]), set()).add(fase_r)
    regular = [j for j in jogos if j["rodada"] and j["rodada"] <= ult
               and fase_rs.get((j["m"], j["v"], j["data"]), {"Fase regular"}) & {"Fase regular", None}]
    resto = [j for j in jogos if j not in regular]
    for j in regular:
        j["fase"] = "Fase regular"
    tb0 = tabela_rs_como_wiki(t, secs["Fase regular"], cs, "Regular Stage (RSSSF)")
    etapas = [{"fase": "Fase regular", "grupo": None, "tb": tb0, "rs": None, "jogos": regular, "base": [],
               "sem_jogos": False}]
    for _, fase in SECOES_PLAYOFF[1:]:
        if fase not in secs:
            continue
        tb = tabela_rs_como_wiki(t, secs[fase], cs, f"{fase} (RSSSF)")
        cs_g = {x["clube"] for x in tb["ativos"]}
        js = [j for j in resto if {j["m"], j["v"]} <= cs_g]
        resto = [j for j in resto if j not in js]
        for j in js:
            j["fase"] = fase
        base = [j for j in regular if j["m"] in cs_g or j["v"] in cs_g]
        etapas.append({"fase": fase, "grupo": None, "tb": tb, "rs": None, "jogos": js, "base": base, "sem_jogos": False})
    if resto:
        raise SystemExit(f"{t}: jogos do ogol fora da fase regular e dos play-offs: {[(j['m'], j['v'], j['data']) for j in resto]}")
    ordem = [x["clube"] for e in etapas[1:] for x in e["tb"]["ativos"]]
    ordem += [x["clube"] for x in tb0["ativos"] if x["clube"] not in ordem]
    n_p = [len(e["tb"]["ativos"]) for e in etapas[1:]]
    formato = (f"fase regular em três turnos (27 rodadas), 10 clubes; depois, os play-offs em turno único com os pontos da "
               f"fase regular: o do título ({n_p[0]} clubes)"
               + (f", o do 5º lugar ({n_p[1]} clubes)" if len(n_p) == 3 else "")
               + f" e o do rebaixamento ({n_p[-1]} clubes); as tabelas das fases são as da RSSSF (a Wikipédia só tem a "
                 f"tabela total)")
    return {"etapas": etapas, "jogos": regular + [j for e in etapas[1:] for j in e["jogos"]], "ordem": ordem,
            "formato": formato, "fonte_ordem": "RSSSF (play-off do título, do 5º lugar e do rebaixamento)", "numeros": None,
            "ogol": True}


# ------------------------------------------------------------------ fichas da Wikipédia (o desempate de 1993/94)
# temporada em que a ordem oficial é a da tabela da RSSSF (a da Wikipédia vem de um erro de digitação): temporada -> motivo
ORDEM_DA_RSSSF: dict[str, str] = {
    "1935": ("a Wikipédia dá ao Puhkekodu 4 vitórias e 1 empate (9 pontos, 2º) e ao Võitleja 0 empate; a RSSSF e os jogos "
             "da matriz dão 3 e 2 (8 pontos) e 1 empate: o Puhkekodu fica em 4º, atrás do TJK e do Sport (8 pontos, pelo "
             "saldo), como na RSSSF"),
}
# o jogo extra pelo título, depois da liga empatada em pontos no 1º lugar: temporada -> motivo (a ficha do artigo)
DESEMPATE_FICHA: dict[str, str] = {
    "1993/94": ("jogo extra pelo título: Flora e Norma terminaram empatados em 36 pontos (RSSSF, est94.html: "
                "\"Championship Final FC Flora - FC Norma 5-2\"; Wikipédia: \"Champion was decided in a play-off match\")"),
}


def fichas_wiki(W: dict) -> list[dict]:
    """Os jogos em "football box" do artigo (en): data, clubes, placar, autores, estádio, público e árbitro."""
    res = []
    txt = W["texto"]
    for m in re.finditer(r"\{\{\s*football ?box(?:_collapsible)?\s*\n", txt, flags=re.I):
        fim = wiki_et._fecha(txt, m.start())
        c = wiki_et._campos(txt[m.start():fim])
        a, na = wiki_et._link(c.get("team1", ""))
        b, nb = wiki_et._link(c.get("team2", ""))
        pl = re.match(r"\s*(\d+)\s*[–-]\s*(\d+)", re.sub(r"<[^>]+>", "", c.get("score", "")))
        data = None
        try:
            data = datetime.strptime(re.sub(r"\{\{.*?\}\}", "", c.get("date", "")).strip(), "%d %B %Y").date().isoformat()
        except ValueError:
            pass
        pub = re.sub(r"\D", "", c.get("attendance", ""))
        res.append({"a": a, "na": na, "b": b, "nb": nb, "gm": int(pl.group(1)) if pl else None,
                    "gv": int(pl.group(2)) if pl else None, "data": data,
                    "gols": (wiki_et.gols(c.get("goals1", "")), wiki_et.gols(c.get("goals2", ""))),
                    "estadio": wiki_et._link(c.get("stadium", ""))[1] or None, "publico": int(pub) if pub else None,
                    "arbitro": wiki_et._link(c.get("referee", ""))[1] or None, "secao": W["caminho"](m.start())})
    return res


def desempate_titulo(t: str, W: dict, ocorr: list[str]) -> list[dict]:
    """O jogo extra pelo título (DESEMPATE_FICHA), pela ficha do artigo: fase "Desempate", fora da tabela da liga."""
    if t not in DESEMPATE_FICHA:
        return []
    fs = [f for f in fichas_wiki(W) if f["gm"] is not None and not re.search(r"(?i)relegation|promotion",
                                                                             " / ".join(f["secao"] or []))]
    if len(fs) != 1:
        raise SystemExit(f"{t}: o desempate pelo título sem uma ficha só: {len(fs)}")
    f = fs[0]
    m, v = W["ident"](f["a"], f["na"]), W["ident"](f["b"], f["nb"])
    j = {"m": m, "v": v, "nm": f["na"], "nv": f["nb"], "gm": f["gm"], "gv": f["gv"], "fase": "Desempate", "grupo": None,
         "rodada": None, "data": f["data"], "hora": None, "fonte": "Wikipédia (ficha) + RSSSF", "fonte_id": None,
         "especial": None, "pen": None, "campo": None, "obs": DESEMPATE_FICHA[t], "estadio": f["estadio"],
         "publico": f["publico"], "arbitro": f["arbitro"]}
    g = f["gols"]
    if g[0] is not None and g[1] is not None and (len(g[0]), len(g[1])) == (f["gm"], f["gv"]):
        j["autores_rs"] = g
        j["fonte_gols"] = "Wikipédia"
    ocorr.append(f"{m} {f['gm']}-{f['gv']} {v} ({f['data']}): {DESEMPATE_FICHA[t]}")
    return [j]


# ------------------------------------------------------------------ 1921 a 1928: o mata-mata
ORDEM_COPA = ["Rodada preliminar", "Eliminatória", "Quartas de final", "Semifinal", "Final"]
# a fase pelo título da seção do artigo em estoniano
FASE_ET = [(r"(?i)^poolfinaal|^\"poolfinaal\"", "Semifinal"), (r"(?i)^finaal", "Final"),
           (r"(?i)^veerandfinaal", "Quartas de final"), (r"(?i)^eelvoor", "Rodada preliminar"),
           (r"(?i)^\d\. ring|^eelring|^kordusmäng", "Eliminatória")]
# os artigos em estoniano com a fase de outro jeito: (temporada, título da seção) -> fase
FASE_ET_T: dict[tuple, str] = {
    ("1921", "Korduskohtumine"): "Semifinal",   # (o jogo de desempate da semifinal Sport x Kalev)
    ("1927", "Eelring"): "Rodada preliminar",
    ("1927", "Kordusmäng pärast Narva Võitleja diskvalifitseerimist"): "Quartas de final",
}
# placar da Wikipédia em estoniano que as outras fontes corrigem: (temporada, mandante, visitante, data) -> (gols, gols, fonte)
CORRIGE_MATA: dict[tuple, tuple] = {
    ("1927", "Tallinna Sport", "SS Tervis Pärnu", "1927-08-30"): (
        16, 0, "a RSSSF (esthist.html) e a Wikipédia em inglês dão 16-0; a Wikipédia em estoniano dá 16:1, sem o autor do gol do "
               "Tervis"),
}
# a nota "‡" de um jogo na Wikipédia em estoniano, traduzida: (temporada, data) -> texto (None: já dita em outra regra)
NOTA_ET: dict[tuple, str | None] = {
    ("1921", "1921-10-02"): ("jogaram-se 130 minutos: depois dos 90 e de 30 de prorrogação, o jogo seguiu até o primeiro gol, mas "
                             "foi interrompido pela escuridão 10 minutos depois; jogo de desempate em 09/10"),
    ("1924", "1924-08-31"): "o Sport jogou com 10 (Klaos estava doente); Üpraus fez 5 gols e Tell 1",
    ("1924", "1924-09-17"): "os jogadores do Kalev saíram de campo depois do pênalti dos 65 minutos; vitória do Sport",
    ("1924", "1924-09-21"): ("o TJK ganhou sem jogo (o Võitleja não apareceu em 07/09, e o jogo foi remarcado); o Võitleja saiu da "
                             "eliminação dupla"),
    ("1924", "1924-09-24"): "a segunda derrota do TJK, que saiu da eliminação dupla; o Sport e o Kalev seguiram",
    ("1924", "1924-11-02"): ("como o jogo foi a continuação do 1-1 anterior, não se podia trocar jogadores, e o Sport jogou com 10 "
                             "(Vladimir Tell estava doente)"),
    ("1925", "1925-09-08"): ("interrompido pela escuridão quando o Sport ganhava por 1-0 na prorrogação; o jogo foi repetido "
                             "(12/09)"),
    ("1926", "1926-08-30"): "Mikker, do SS Kalju, foi expulso",
    ("1926", None): None, ("1927", "1927-08-21"): None, ("1927", "1927-08-28"): None,
}
# o formato de cada temporada do mata-mata
FORMATO_MATA = {
    "1921": "mata-mata em jogo único, 4 clubes (semifinais e final); o empate da semifinal Sport x Kalev, interrompido "
            "pela escuridão depois de 130 minutos, foi jogado de novo",
    "1922": "mata-mata em jogo único, 4 clubes (semifinais e final)",
    "1923": "mata-mata em jogo único: dos 6 inscritos, o Võitleja Narva, o SK Türi e o TJK desistiram sem jogar (RSSSF); "
            "o ASK Tartu passou direto à final",
    "1924": "eliminação dupla (o clube sai depois da segunda derrota; Wikipédia em estoniano: \"kaks-miinus\") e a final "
            "entre os dois que sobraram (1-1 e 2-0); a RSSSF conta o Sport x Kalev da 2ª e da 4ª rodada como os dois "
            "primeiros jogos de uma final em melhor de três",
    "1925": "eliminação dupla (o clube sai depois da segunda derrota) entre 6 clubes, e a final entre os dois que sobraram",
    "1926": "mata-mata em jogo único: rodada preliminar, quartas de final, semifinais e final",
    "1927": "mata-mata em jogo único: rodada preliminar, quartas de final, semifinais e final",
    "1928": "só a final do Liiduklass, o 1º nível (o Sport e o Kalev, contra o sistema de liga que começava, não entraram; "
            "as rodadas distritais eram das outras classes)",
}
# jogo do mata-mata cujo resultado foi dado depois a outro clube: (temporada, mandante, visitante, data) -> (vencedor, motivo)
DADO_DEPOIS: dict[tuple, tuple[str, str]] = {
    ("1927", "Võitleja Narva", "SS Kalju Nõmme", "1927-08-21"): (
        "SS Kalju Nõmme", "4-1 em campo; a vitória foi dada depois ao Kalju, porque o Võitleja Narva usou um jogador "
                          "irregular (Remmel, do Rakvere Kalev; Wikipédia em estoniano)"),
    ("1927", "Võitleja Narva", "Võitleja Tallinn", "1927-08-28"): (
        "Võitleja Tallinn", "4-0 em campo; a vitória foi dada depois ao Võitleja Tallinn, porque o Võitleja Narva usou um "
                            "jogador irregular (Remmel, do Rakvere Kalev; Wikipédia em estoniano)"),
}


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


def hist_mata(t: str) -> list[tuple]:
    """Os jogos do mata-mata na esthist.html (RSSSF): "Semi-Finals  TJK (Tallinn)  6-1  Võitleja (Narva)", "Sport (Tallinn)
    1-1 3-0  Kalev (Tallinn)", a final de 1924 com os placares nas linhas de baixo, "w.o." [(clube, clube, [placares])].
    Em 1928, só a final ("Final (federation championship)")."""
    sec = secao_hist(t)
    if t == "1928":
        sec = sec[sec.find("Final (federation"):]
    res = []
    for l in sec.split("\n"):
        cs = re.findall(r"([A-ZÄÖÜÕ][\wÕÄÖÜõäöü.\- ]*?)\s*\(([^()]+)\)", l)
        pl = [(int(a), int(b)) for a, b in re.findall(r"(?<![\d(])(\d+)-(\d+)(?![\d)])", l)]
        m2 = re.match(r"^\s*(\S.*?)\s{2,}(\d+)-(\d+)\s{2,}(\S.*?)\s*$", l) if len(cs) == 1 and pl else None
        if m2:   # (1928: "Tallinn JK      4-1     Merkur (Tallinn)", o 1º sem a cidade)
            res.append((m2.group(1).strip(), m2.group(4).strip(), [(int(m2.group(2)), int(m2.group(3)))], False))
            continue
        if len(cs) == 2 and (pl or "w.o." in l):
            nomes = [re.sub(r"^(?:Semi-Finals|Final|Preliminary|Quarter-Finals)\s+", "", n).strip() for n, _ in cs]
            res.append((f"{nomes[0]} ({cs[0][1]})", f"{nomes[1]} ({cs[1][1]})", pl, "w.o." in l))
        elif len(cs) == 0 and pl and res and re.match(r"^\s+\d+-\d+\s*$", l):   # (1924: a final, um placar por linha)
            res[-1][2].extend(pl)
    return res


def montar_mata_mata(tab: dict, nomes: dict, ocorr: dict, camp_rs: dict) -> list[tuple]:
    """1921 a 1928 (escopo aprovado): os jogos pela Wikipédia em estoniano (data, estádio, público, árbitro e autores dos
    gols), conferidos com os da RSSSF (esthist.html). Em 1928, só a final do Liiduklass. O campeão é o da lista da RSSSF
    (estchamp.html), conferido com a final. A classificação é a do mata-mata (como na fin-1, D-02): o campeão, o vice,
    depois a fase alcançada e a campanha."""
    linhas_rel = []
    titulos = json.loads((DADOS / "wikiet" / "_titulos.json").read_text(encoding="utf-8"))
    for t in MATA_MATA:
        ocorr[t].extend(EXPLICACOES.get(t, []))
        arq = DADOS / "wikiet" / f"{titulos[wiki_titulo(t)]}.wiki"
        brutos = wiki_et.jogos(arq.read_text(encoding="utf-8"), int(t))
        if t == "1928":   # (o artigo traz também o A-klass e as rodadas distritais: só o Liiduklass)
            brutos = [x for x in brutos if x["secao2"] == "Liiduklass"]
        jogos = []
        for x in brutos:
            if x["vabapaase"]:
                ocorr[t].append(f"{x['na']} passou direto (\"vabapääse\" na Wikipédia em estoniano)")
                continue
            if x["gm"] is None and not x["wo"]:
                ocorr[t].append(f"{x['na']} x {x['nb']} ({x['data']}): sem o jogo ({x['nota'] or 'sem placar'}): fora")
                continue
            fase = FASE_ET_T.get((t, x["secao"])) or next((f for p, f in FASE_ET if re.search(p, x["secao"])), None)
            if fase is None:
                raise SystemExit(f"{t}: fase do mata-mata sem tradução: {x['secao']!r}")
            m, v = clubes.link(x["a"], x["na"], t), clubes.link(x["b"], x["nb"], t)
            if m is None or v is None:
                raise SystemExit(f"{t}: clube da Wikipédia (et) sem cadastro: {x['a']} x {x['b']}")
            for c, n in ((m, x["na"]), (v, x["nb"])):
                nomes[c][f"wikipedia-et:{n}"].add(t)
            obs = []
            if fase == "Eliminatória" and re.match(r"\d\. ring", x["secao"]):
                obs.append(f"{x['secao'][0]}ª rodada da eliminação dupla")
            if x["la"]:
                obs.append("prorrogação")
            if x["nota"]:
                nt_ = NOTA_ET.get((t, x["data"]), x["nota"])
                if nt_:
                    obs.append(f"nota da Wikipédia em estoniano: {nt_}")
            hora = x["hora"] if x["hora"] and re.fullmatch(r"\d{1,2}[:.]\d{2}", x["hora"]) else None
            j = {"m": m, "v": v, "nm": x["na"], "nv": x["nb"], "gm": x["gm"], "gv": x["gv"], "fase": fase, "grupo": None,
                 "rodada": None, "data": x["data"], "hora": hora.replace(".", ":").zfill(5) if hora else None,
                 "fonte": "Wikipédia (et)", "fonte_id": None, "especial": None, "pen": None, "obs": obs,
                 "estadio": x["estadio"], "cidade": x["cidade"], "publico": x["publico"], "arbitro": x["arbitro"],
                 "gols": x["gols"], "vencedor": None, "extra": False}
            if x["wo"]:
                venc = m if x["wo"][0] == "+" else v
                j.update(especial="wo", vencedor=venc)
                j["obs"].insert(0, f"vitória de {venc} sem jogo (W.O.; \"{x['wo'][0]} : {x['wo'][1]}\" na Wikipédia em "
                                   f"estoniano)")
            cm_ = CORRIGE_MATA.get((t, m, v, x["data"]))
            if cm_:
                j["obs"].insert(0, f"placar corrigido para {cm_[0]}-{cm_[1]}: {cm_[2]}")
                ocorr[t].append(f"{m} x {v} ({x['data']}): fica {cm_[0]}-{cm_[1]} ({cm_[2]})")
                j["gm"], j["gv"] = cm_[0], cm_[1]
            dd = DADO_DEPOIS.get((t, m, v, x["data"]))
            if dd:
                j["obs"].insert(0, f"resultado dado fora de campo: {dd[1]}")
                j.update(especial="awd", vencedor=dd[0], gm=None, gv=None, gols=None)
                ocorr[t].append(f"{m} x {v} ({x['data']}): {dd[1]}")
            jogos.append(j)
        # jogo de desempate: o mesmo par na mesma fase, depois de um empate
        vistos: dict = {}
        for j in sorted(jogos, key=lambda j: (ORDEM_COPA.index(j["fase"]), j["data"] or "9999")):
            k = (j["fase"], frozenset((j["m"], j["v"])))
            if k in vistos and vistos[k]["gm"] is not None and vistos[k]["gm"] == vistos[k]["gv"]:
                j["extra"] = True
                j["obs"].insert(0, "jogo de desempate (o anterior empatou)")
            vistos[k] = j
        campeao = clubes.esd(camp_rs[t], t)
        if campeao is None:
            raise SystemExit(f"{t}: campeão da RSSSF sem cadastro: {camp_rs[t]}")
        finais = sorted((j for j in jogos if j["fase"] == "Final"), key=lambda j: j["data"] or "9999")
        ult = finais[-1]
        venc = ult["vencedor"] or (ult["m"] if ult["gm"] > ult["gv"] else ult["v"] if ult["gm"] < ult["gv"] else None)
        if venc != campeao:
            ocorr[t].append(f"campeão da lista da RSSSF ({campeao}) diferente do vencedor da final lida ({venc})")
        vice = next(c for c in (ult["m"], ult["v"]) if c != campeao)
        calc = calcular_copa(jogos)
        prof = defaultdict(int)
        for j in jogos:
            for c in (j["m"], j["v"]):
                prof[c] = max(prof[c], ORDEM_COPA.index(j["fase"]))
        ordem = sorted(prof, key=lambda c: (c != campeao, c != vice, -prof[c], -calc[c][6], -(calc[c][4] - calc[c][5]),
                                            -calc[c][4], clubes.exibicao(c)))
        # conferência com a RSSSF: os mesmos pares com os mesmos placares (sem olhar o mando, que a RSSSF não dá sempre)
        rs = hist_mata(t)
        nossos = Counter()
        for j in jogos:
            if j["gm"] is not None and not j["especial"]:
                nossos[(frozenset((j["m"], j["v"])), frozenset({(j["m"], j["gm"]), (j["v"], j["gv"])}))] += 1
        iguais = dif = 0
        for a_, b_, pls, wo in rs:
            ca, cb = clubes.esd(a_, t), clubes.esd(b_, t)
            if ca is None or cb is None:
                ocorr[t].append(f"RSSSF: {a_} x {b_} sem cadastro")
                dif += 1
                continue
            if wo:
                ok = any(j["especial"] in ("wo", "awd") and {j["m"], j["v"]} == {ca, cb} for j in jogos)
                iguais, dif = (iguais + 1, dif) if ok else (iguais, dif + 1)
                if not ok:
                    ocorr[t].append(f"RSSSF: {ca} w.o. {cb}, sem o W.O. na Wikipédia em estoniano")
                continue
            for gm, gv in pls:
                k = (frozenset((ca, cb)), frozenset({(ca, gm), (cb, gv)}))
                if nossos[k] > 0:
                    nossos[k] -= 1
                    iguais += 1
                else:
                    dif += 1
                    ocorr[t].append(f"RSSSF diferente — {ca} {gm}-{gv} {cb}: sem esse jogo na Wikipédia em estoniano")
        sobra = sum(nossos.values())
        ocorr[t].insert(0, f"{len(jogos)} jogos pela Wikipédia em estoniano ({sum(1 for j in jogos if j['data'])} com data); "
                           f"os da RSSSF (esthist.html): {iguais} iguais e {dif} diferentes"
                           + (f"; {sobra} jogos da Wikipédia em estoniano que a RSSSF não lista" if sobra else ""))
        # ---- gravação (como o gravar_copa da fin-1)
        for pos, c in enumerate(ordem, 1):
            x = calc[c]
            fase_c = max((j["fase"] for j in jogos if c in (j["m"], j["v"])), key=ORDEM_COPA.index)
            tab["classificacao_final"].append({
                "temporada": t, "posicao": pos, "clube": clubes.exibicao(c), "jogos": x[0], "vitorias": x[1],
                "empates": x[2], "derrotas": x[3], "gols_pro": x[4], "gols_contra": x[5], "pontos": x[6], "ajuste_pontos": 0,
                "situacao": "campeao" if c == campeao else None,
                "fonte": "Wikipédia (et) e RSSSF (mata-mata: o campeão em 1º, o vice em 2º, depois a fase alcançada e a "
                         "campanha; D-02)",
                "observacao": f"parou em: {fase_c}" if c not in (campeao, vice) else None})
        fases_ed = list(dict.fromkeys(j["fase"] for j in sorted(jogos, key=lambda j: ORDEM_COPA.index(j["fase"]))))
        for k, f in enumerate(fases_ed, 1):
            tab["fases"].append({"temporada": t, "ordem": k, "fase": f, "tipo": "mata_mata", "num_grupos": None,
                                 "formato_serie": "jogo_unico",
                                 "criterio": ("eliminação dupla: o clube sai depois da segunda derrota" if f == "Eliminatória"
                                              else "jogo único; empate, jogo extra")})
        jogos.sort(key=lambda j: (ORDEM_COPA.index(j["fase"]), j["data"] or "9999", j["extra"], j["m"]))
        gols_ano = autor_ano = 0
        for i, j in enumerate(jogos, 1):
            pid = f"{t}-{i:04d}"
            tab["partidas"].append({
                "id": pid, "temporada": t, "fase": j["fase"], "grupo": None, "rodada": None, "data": j["data"],
                "hora": j["hora"], "mandante": clubes.exibicao(j["m"]), "visitante": clubes.exibicao(j["v"]),
                "gols_mandante": j["gm"], "gols_visitante": j["gv"], "penaltis_mandante": None, "penaltis_visitante": None,
                "resultado_especial": j["especial"], "estadio": j["estadio"], "cidade": j["cidade"], "publico": j["publico"],
                "fonte": j["fonte"], "fonte_id": None, "gols_texto": None, "observacao": "; ".join(j["obs"]) or None,
                "arbitro": j["arbitro"], "_derrota_dois": False})
            if j["gm"] is None:
                continue
            gols_ano += j["gm"] + j["gv"]
            g = j.get("gols") or ([], [])
            if g[0] is not None and g[1] is not None and (len(g[0]), len(g[1])) == (j["gm"], j["gv"]) and j["gm"] + j["gv"]:
                for c, lista in zip((j["m"], j["v"]), g):
                    for nome, mi, ac, tipo in lista:
                        tab["gols"].append({"partida_id": pid, "clube": clubes.exibicao(c), "jogador": nome, "minuto": mi,
                                            "acrescimo": ac, "tipo": tipo, "fonte": "Wikipédia (et)"})
                autor_ano += j["gm"] + j["gv"]
            elif j["gm"] + j["gv"]:
                ocorr[t].append(f"autores da Wikipédia em estoniano que não fecham com o placar (ou com o autor "
                                f"desconhecido): {j['m']} {j['gm']}-{j['gv']} {j['v']}")
        tab["edicoes"].append({
            "temporada": t, "ano_inicio": int(t), "ano_fim": int(t), "nome_oficial": nome_oficial(t),
            "num_clubes": len(ordem), "pontos_vitoria": 2, "pontos_empate": None, "pontos_derrota": None,
            "formato": FORMATO_MATA[t], "campeao": clubes.exibicao(campeao), "vice": clubes.exibicao(vice),
            "co_campeao": None, "fontes": "Wikipédia (et) + RSSSF + Wikipédia", "observacao": None, "oficial": None})
        tab["conferencia"].append({"temporada": t, "jogos": len(jogos), "jogos_esperados": None, "tabelas_conferidas": 0,
                                   "tabelas_divergentes": 0, "gols": gols_ano, "gols_com_autor": autor_ano,
                                   "observacao": f"campeão {clubes.exibicao(campeao)}; lista da RSSSF: {camp_rs.get(t, '—')}; "
                                                 f"jogos da RSSSF: {iguais} iguais, {dif} diferentes"})
        linhas_rel.append((t, len(ordem), len(jogos), gols_ano, autor_ano, 0, 0, clubes.exibicao(campeao), ""))
        print(f"{t}: mata-mata, {len(jogos)} jogos, {len(ordem)} clubes, autores {autor_ano}, campeão {campeao}", flush=True)
    return linhas_rel


# ------------------------------------------------------------------ artilheiros
def artilheiros(ocorr) -> list[dict]:
    """esttops.html (RSSSF), a parte "Overview", em colunas: "1992    Sergei Bragin (Norma)                   18"; os empates
    nas linhas seguintes, sem a temporada; por dois clubes ("Trans/FC Tevalte"), o primeiro. Vai de 1992 a 2025 (sem o
    entreguerras e sem 2026)."""
    txt = texto_rsssf(DADOS / "rsssf" / "esttops.html")
    txt = txt[:txt.find("Seasonwise")]
    res, t = [], None
    for l in txt.split("\n"):
        m = re.match(r"^(\d{4}(?:/\d{2})?)?\s+(\S.*?)\s+\((.*?)\)\s*(\d+)\s*$", l)
        if not m:
            continue
        if m.group(1):
            t = m.group(1) if m.group(1) in TEMPORADAS_ORDEM else None
        if t is None:
            continue
        jogador, clube_txt = m.group(2).strip(), re.sub(r"\s*\[.*?\]", "", m.group(3)).strip()
        um = re.split(r"\s*[/,]\s*", clube_txt)[0]
        if um != clube_txt:
            ocorr[t].append(f"artilheiro por dois clubes na temporada ({clube_txt}): fica o primeiro, {um}")
        c = CLUBE_ARTILHEIRO.get((t, um)) or nome_rs_1(um, t)
        if c is None:
            ocorr[t].append(f"artilheiro com o clube sem cadastro na lista da RSSSF: {jogador} ({clube_txt})")
        res.append({"temporada": t, "jogador": ARTILHEIROS_NOME.get(jogador, jogador),
                    "clube": clubes.exibicao(c) if c else None, "gols": int(m.group(4)),
                    "fonte": "RSSSF (tablese/esttops.html)"})
    return res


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
    # clubes da 1ª divisão de cada temporada: só as tabelas dela (não as da 2ª divisão, do grupo intermediário ou dos
    # play-offs do mesmo artigo); "rebaixado" é quem não está na seguinte (AUT1-001)
    clubes_de = {t: {x["clube"] for tb in w["tbs"] if not fora_do_campeonato(tb) for x in tb["times"]}
                 for t, w in wikis.items()}
    ogol = {t: carregar_ogol(t) for t in LIGA + [PROXIMA]
            if t >= OGOL_DESDE and (DADOS / "ogol" / f"est1_{t.replace('/', '-')}.json").exists()}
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
        for d, m, v, gm, gv, fase, obs, fonte, *pen in (lista if t in ogol else []):
            ogol[t].append({"data": d, "hora": None, "m": m, "v": v, "nm": m, "nv": v, "gm": gm, "gv": gv, "rodada": None,
                            "fonte": fonte, "fonte_id": None, "ogol": {"fase": "", "resultado": "", "id": None},
                            "fase": fase, "grupo": None, "especial": None, "obs": obs, "pen": pen[0] if pen else None,
                            "pen_venc": (m if pen[0][0] > pen[0][1] else v) if pen else None, "regular": False,
                            "fase_fixa": fase})

    mapa_espn = votar_espn(ogol, espn)

    for t in LIGA:
        ocorr[t].extend(EXPLICACOES.get(t, []))
        ocorr[t].extend(f"resultados anulados, fora do pacote: {c} ({m})" for c, m in FORA_ANULADOS.get(t, []))
        if t in CAMPEAO_DECLARADO:
            ocorr[t].append(CAMPEAO_DECLARADO[t])
        ocorr[t].extend(f"{c}: {m}" for (t_, _), (c, m) in OGOL_CLUBE_ERRADO.items() if t_ == t)
        ocorr[t].extend(OGOL_AVISOS.get(t, []))
        W = wikis[t]
        pts = pontos(t)
        if t == "1992":   # (as tabelas de resultados da RSSSF, cada jogo uma vez: liga_1992)
            est = liga_1992(t, W, pts, ocorr[t])
        elif t in PLAYOFFS_RS and t in ogol:   # (2020 e 2021: o ogol, separado nas fases pela rodada e pelas tabelas da RSSSF)
            for j in ogol[t]:
                for lado in ("m", "v"):
                    nomes[j[lado]][f"ogol:{j['n' + lado]}"].add(t)
            est = liga_playoffs(t, W, ogol[t], ocorr[t])
        elif t in MATRIZ_COM_DATAS_OGOL:
            # fases que o ogol não separa (a rodada recomeça em "R1" na 2ª fase): base na matriz da Wikipédia, que separa as
            # fases; data e hora do ogol, pelo par e pelo placar (um jogo só)
            est = liga_wiki_fases(t, W, pts, ocorr[t])
            usados_og: set = set()
            for j in est["jogos"]:
                # (o mesmo par com o mesmo placar duas vezes, na liga de três turnos de 2025/26 ou nas duas fases: o mais
                # cedo vai para o jogo da 1ª fase, que vem antes na lista)
                cand = sorted((o for o in ogol.get(t, []) if (o["m"], o["v"], o["gm"], o["gv"]) == (j["m"], j["v"], j["gm"], j["gv"])
                               and id(o) not in usados_og), key=lambda o: o["data"] or "9999")
                if cand:
                    usados_og.add(id(cand[0]))
                    j["data"], j["hora"], j["rodada"] = cand[0]["data"], cand[0]["hora"], cand[0]["rodada"]
                    j["fonte"], j["fonte_id"] = "Wikipédia (matriz) + ogol", cand[0]["fonte_id"]
            sem_d = [j for j in est["jogos"] if not j["data"]]
            if sem_d:
                ocorr[t].append(f"{len(sem_d)} jogos da matriz sem um jogo do ogol com o mesmo par e placar: sem a data do ogol (fica a da RSSSF) "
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
        extra_ = desempate_titulo(t, W, ocorr[t])   # (o jogo extra pelo título de 1993/94, pela ficha)
        if extra_:
            est["jogos"] = list(est["jogos"]) + extra_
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
                j["especial"] = "awd"
                j["obs"] = (f"resultado decidido fora de campo (no ogol: \"{j['ogol']['resultado']}\", sem placar); placar "
                            f"oficial pela matriz da Wikipédia")
                w_ = next((w for b in blocos_da(W, cs_e) for w in b["jogos"]
                           if (w["m"], w["v"], w["gm"], w["gv"]) == (j["m"], j["v"], j["gm"], j["gv"])), None)
                if w_:   # a nota da matriz e o W.O. sem gols ("+/-")
                    marca_matriz(j, w_)
                ocorr[t].append(f"{j['m']} x {j['v']} ({j['data']}): {j['ogol']['resultado']} no ogol; fica {j['gm']}-{j['gv']} "
                                f"pela matriz da Wikipédia")
            # derrota para os dois (o jogo do ogol com o placar de campo): sem placar, uma derrota para cada, sem gols
            for (t_, m_, v_, d_), motivo in DOIS_OGOL.items():
                cand = [j for j in jogos if t_ == t and (j["m"], j["v"], j["data"]) == (m_, v_, d_)]
                if t_ != t:
                    continue
                if len(cand) != 1:
                    raise SystemExit(f"{t}: derrota para os dois sem o jogo do ogol: {m_} x {v_} ({d_})")
                j = cand[0]
                campo = f" (em campo {j['gm']}-{j['gv']})" if j["gm"] is not None else ""
                j["obs"] = f"derrota para os dois{campo}: {motivo}"
                j["gm"] = j["gv"] = None
                j.update(dois=True, especial="awd", campo=None)
                ocorr[t].append(f"{m_} x {v_} ({d_}): derrota para os dois ({motivo})")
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
                    if not (w["nota"] and re.search(r"(?i)awarded|walk ?over|forfeit", w["nota"])):
                        continue
                    par = [j for j in e["jogos"] if (j["m"], j["v"]) == (w["m"], w["v"])]
                    if any(j["especial"] for j in par):
                        continue   # já resolvido (jogo sem placar no ogol, DECIDIDOS, a derrota para os dois de 2009)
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
                    rs_jogos.append({"cm": a_.pop(), "cv": b_.pop(), "gm": r["gm"], "gv": r["gv"], "m": r["a"], "v": r["b"],
                                     "r": r})
            if rs_jogos:
                # (só os pares que o ogol tem: em 2008/09 e 2014/15 o ogol não tem a primavera)
                pares = Counter((j["m"], j["v"], j["gm"], j["gv"]) for j in jogos)
                ult_og = max((j["data"] for j in jogos if j["fonte"] == "ogol" and j["data"]), default="9999")
                com_par = [x for x in rs_jogos if (x["r"]["data"] or "") <= ult_og]
                iguais = sum(1 for x in com_par if pares[(x["cm"], x["cv"], x["gm"], x["gv"])])
                if iguais < 0.9 * len(com_par):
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
            for par_o in sorted({(j["m"], j["v"]) for j in jogos if j["fonte"] == "ogol"}):
                pl = mz_reg.get(par_o)
                js_o = [j for j in jogos if (j["m"], j["v"]) == par_o and j["fase"] in ("Liga", "Fase regular")
                        and j["fonte"] == "ogol" and not j["especial"] and j["gm"] is not None]
                if not pl or not js_o:
                    continue
                og = Counter((j["gm"], j["gv"]) for j in js_o)
                falta, sobra = Counter(pl) - og, og - Counter(pl)
                if not sobra:
                    continue
                if len(pl) == 1:
                    cand = [j for j in js_o if (j["gm"], j["gv"]) not in pl]
                    novo = pl[0]
                else:   # liga de três ou quatro turnos (2 jogos do par na matriz): só quando sobra um placar de cada lado
                    if sum(falta.values()) != 1 or sum(sobra.values()) != 1:
                        continue
                    novo = next(iter(falta))
                    cand = [j for j in js_o if (j["gm"], j["gv"]) in sobra]
                    # (o placar errado do ogol igual ao do outro jogo do par, 2022: os dois Trans 0-3 Flora; fica o jogo que a
                    # RSSSF dá, na mesma data, com o placar que falta)
                    if len(cand) > 1:
                        d_rs = {x["r"]["data"] for x in rs_jogos if (x["cm"], x["cv"]) == par_o
                                and (x["gm"], x["gv"]) == novo and x["r"]["data"]}
                        cand = [j for j in cand if j["data"] in d_rs]
                if len(cand) != 1:
                    continue
                cand[0]["_mz"] = novo
                difs[frozenset(par_o)].append(cand[0])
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
            faltam_og = []   # jogos que o ogol não tem (2008/09, 2010/11 e 2014/15: a primavera), da matriz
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
                    if anu:
                        ocorr[t].append(f"{m} x {v}: no ogol, \"{anu['resultado']}\" sem placar ({anu['data']}); entra "
                                        f"{gm}-{gv} pela matriz da Wikipédia")
                    else:
                        faltam_og.append(j)
            if faltam_og:
                # a data, a rodada e os autores das rodadas da RSSSF, pelo par e pelo placar (um jogo só)
                usados_rs = set()
                for j in faltam_og:
                    cand = [x for x in rs_jogos if (x["cm"], x["cv"], x["gm"], x["gv"]) == (j["m"], j["v"], j["gm"], j["gv"])
                            and id(x) not in usados_rs]
                    if len(cand) != 1:
                        continue
                    usados_rs.add(id(cand[0]))
                    r_ = cand[0]["r"]
                    j["data"], j["rodada"] = r_["data"], r_["rodada"]
                    j["fonte"] = "Wikipédia (matriz) + RSSSF"
                    j["obs"] = j["obs"].replace(", sem data", "; a data e a rodada da RSSSF") if r_["data"] else j["obs"]
                    j["autores_rs"] = autores_rs(r_, t) if not j.get("especial") else None
                n_rs = sum(1 for j in faltam_og if j["fonte"].endswith("RSSSF"))
                ocorr[t].append(f"{len(faltam_og)} jogos que o ogol não tem (o calendário dele para em "
                                f"{max(j['data'] for j in jogos if j['fonte'] == 'ogol' and j['data'])}): entram pela matriz da "
                                f"Wikipédia, {n_rs} com a data e a rodada das rodadas da RSSSF (pelo par e pelo placar)"
                                + (f"; {len(faltam_og) - n_rs} sem data" if len(faltam_og) > n_rs else "")
                                + f" (ex.: {faltam_og[0]['m']} {faltam_og[0]['gm']}-{faltam_og[0]['gv']} {faltam_og[0]['v']})")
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
                if not j["fase"].startswith(("Play-off", "Desempate")) and j["especial"] != "n/p" and j["gm"] is not None:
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
            for x in rs_jogos:   # autores dos gols da RSSSF (quando a conta fecha com o placar), pelo par e pelo placar
                au = autores_rs(x["r"], t)
                cand = [j for j in jogos if (j["m"], j["v"]) == (x["cm"], x["cv"]) and (j["gm"], j["gv"]) == (x["gm"], x["gv"])
                        and not j.get("especial")]
                if au and len(cand) == 1 and not cand[0].get("autores_rs"):
                    cand[0]["autores_rs"] = au

        if not era_ogol:
            casar_rsssf(t, etapas, jogos, pts, ocorr[t])   # rodada, data e o 3º placar (1995/96 a 2006/07)
            for j in jogos:   # e os autores dos gols, quando a conta fecha com o placar
                r_ = j.get("_rs")
                if r_ and (r_["gm"], r_["gv"]) == (j["gm"], j["gv"]) and not j.get("autores_rs") and not j.get("especial"):
                    j["autores_rs"] = autores_rs(r_, t)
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
            crits = ("saldo", "confronto", "vitorias", "media")   # (a média de gols nos anos 1930)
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

        if t in PLAYOFFS_RS and era_ogol:   # a tabela total da Wikipédia (todas as fases) contra todos os jogos
            tb_w = max(W["tbs"], key=lambda tb: len(tb["ativos"]))
            calc_w = calcular(jogos, pts)
            dif_w = [f"{x['clube']} tabela {pub_wiki(x, pts)} jogos {calc_w[x['clube']][:7]}" for x in tb_w["ativos"]
                     if pub_wiki(x, pts) != calc_w[x["clube"]][:6] + [calc_w[x["clube"]][6] + (x["ajuste"] or 0)]]
            ocorr[t].append("tabela total da Wikipédia (todas as fases) x jogos: " + ("fecha" if not dif_w else
                                                                                       "; ".join(dif_w[:4])))
        # ---- classificação final
        ordem = list(est["ordem"] or [x["clube"] for x in etapas[0]["tb"]["ativos"]])
        if t in ORDEM_DA_RSSSF and etapas[0]["rs"]:   # (a ordem da tabela da Wikipédia vem de um erro de digitação dela)
            ordem = [x["clube"] for x in sorted(etapas[0]["rs"], key=lambda x: x["posicao"])]
            ocorr[t].append(f"ordem da tabela da RSSSF: {ORDEM_DA_RSSSF[t]}")
        # o vencedor do jogo extra pelo título fica à frente (a tabela da Wikipédia de 1970/71 põe o Basel em 1º)
        fin_ = sorted((j for j in jogos if j["fase"] in ("Desempate", "Desempate da final") and j["gm"] is not None
                       and (j["gm"] != j["gv"] or j.get("pen_venc"))),
                      key=lambda j: j["data"] or "")
        if fin_ and t not in TRIANGULAR:
            u = fin_[-1]
            venc = u.get("pen_venc") or (u["m"] if u["gm"] > u["gv"] else u["v"])
            perd = u["v"] if venc == u["m"] else u["m"]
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
            ocorr[t].append(f"a classificação final traz os números das tabelas publicadas ({', '.join(ULTIMA_FASE[t]).lower()}), "
                            f"não a soma dos jogos")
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
        if t in DESCLASSIFICADO and DESCLASSIFICADO[t][0] not in ordem:   # (fora da tabela oficial: no fim, sem números)
            ordem.append(DESCLASSIFICADO[t][0])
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
            if (t, c) in READMITIDOS:   # (D-18 d)
                obs.append(f"rebaixado em campo, readmitido: {READMITIDOS[(t, c)]}")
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
            if DESCLASSIFICADO.get(t, ("",))[0] == c:   # (os jogos dele valem para os adversários)
                obs.append(f"sem números (desclassificado, fora da tabela oficial): {DESCLASSIFICADO[t][1]}")
                j_ = v_ = e_ = d_ = gp = gc = p = b = 0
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
            if (t, j["m"], j["v"], j["data"]) in DATA_RSSSF_ERRADA:
                j["obs"] = "; ".join(x for x in (j["obs"], DATA_RSSSF_ERRADA[(t, j["m"], j["v"], j["data"])]) if x)
                ocorr[t].append(f"{j['m']} x {j['v']}: {DATA_RSSSF_ERRADA[(t, j['m'], j['v'], j['data'])]}")
                j["data"] = None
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
            if j.get("pen") and t not in PENALTIS:   # (o jogo de ouro de 2016/17: a nota já diz os pênaltis)
                pass
            elif j.get("pen"):
                obs = "; ".join(x_ for x_ in (obs, f"empate; {j['pen'][0]}-{j['pen'][1]} nos pênaltis (o vencedor ganhou 2 "
                                                   f"pontos e o perdedor 1)") if x_)
            tab["partidas"].append({
                "id": pid, "temporada": t, "fase": j["fase"], "grupo": j["grupo"], "rodada": j["rodada"], "data": j["data"],
                "hora": hora, "mandante": clubes.exibicao(j["m"]), "visitante": clubes.exibicao(j["v"]),
                "gols_mandante": j["gm"], "gols_visitante": j["gv"],
                "penaltis_mandante": j["pen"][0] if j.get("pen") else None,
                "penaltis_visitante": j["pen"][1] if j.get("pen") else None,
                "resultado_especial": j["especial"], "estadio": (e or {}).get("estadio") or j.get("estadio"),
                "cidade": (e or {}).get("cidade") or j.get("cidade"),
                "publico": (e or {}).get("publico") or j.get("publico") or None, "fonte": " + ".join(fontes),
                "fonte_id": "|".join(ids) or None, "gols_texto": None, "observacao": obs, "arbitro": j.get("arbitro"),
                "_derrota_dois": bool(j.get("dois"))})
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
                                            "acrescimo": ac, "tipo": tipo, "fonte": j.get("fonte_gols", "RSSSF")})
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
            f"pontos de bônus {BONUS.get(t, '')} (em ajuste_pontos): "
            + "; ".join(f"{c} {v}" for c, v in bonus.items()) if bonus else "",
            "pontos oficiais da RSSSF e do magyarfutball: " + "; ".join(f"{c}, {pt} ({m})" for (t_, c), (pt, m)
                                                                           in PONTOS_OFICIAIS.items() if t_ == t)
            if any(t_ == t for t_, _ in PONTOS_OFICIAIS) else "",
            "; ".join(f"{c}: {m}" for (t_, c), m in PUNICAO_DEVOLVIDA.items() if t_ == t),
            DIVERGENCIAS.get(t, ""),
            "; ".join(f"resultados anulados, fora do pacote: {c} ({m})" for c, m in FORA_ANULADOS.get(t, [])),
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
            "formato": formato_liga(t, est, etapas) + (f"; {INTERROMPIDA_TEXTO[t]}" if t in INTERROMPIDA else ""),
            "campeao": clubes.exibicao(campeao) if campeao else None,
            "vice": clubes.exibicao(ordem[1]) if campeao and not co_c else None,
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
                               "criterio": "pontos, saldo de gols" if grupo_ else "jogo único; empate, jogo extra"}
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
                                                  "sem campeão") + (f" e {clubes.exibicao(co_c)} (título dividido)" if co_c else "")
                                   + f"; lista da RSSSF: {nome_rs or '—'}"})
        linhas_rel.append((t, len(ordem), len(jogos), gols_ano, autor_ano, conferidas, divergentes,
                           (clubes.exibicao(campeao) + (f" e {clubes.exibicao(co_c)}" if co_c else "")) if campeao else
                           "— (sem campeão)",
                           pun))
        print(f"{t}: {len(jogos)} jogos, {len(ordem)} clubes, tabelas {conferidas} ok / {divergentes} div, autores {autor_ano}, "
              f"campeão {campeao or '—'}", flush=True)

    linhas_rel += montar_mata_mata(tab, nomes, ocorr, camp_rs)   # 1921 a 1928
    for x in tab["classificacao_final"]:   # quem só está nas tabelas (a seleção de 1953, sem jogos): o nome da Wikipédia
        if x["clube"] not in nomes:
            nomes[x["clube"]][f"wikipedia:{x['clube']}"].add(x["temporada"])
    if set(CORRIGE_MATRIZ) - USADOS_MATRIZ:
        raise SystemExit(f"correção de placar da matriz sem o jogo: {sorted(set(CORRIGE_MATRIZ) - USADOS_MATRIZ)}")
    EPOCAS.update(epocas_d03(nomes, EPOCAS_IGNORAR))   # (D-03, item 6 do parecer de 26/12/2026)
    for c, (cidade, pais) in sorted(clubes.CLUBES.items()):
        if c in nomes:
            tab["clubes"].append({"clube": clubes.exibicao(c), "regiao": None, "cidade": cidade, "pais": pais,
                                  "nomes_fonte": "|".join([f"{k}:{faixa(v)}" for k, v in sorted(nomes[c].items())]
                                                          + [f"epoca:{n}:{a}-{b}" if a != b else f"epoca:{n}:{a}"
                                                             for n, a, b in EPOCAS.get(clubes.exibicao(c), [])])})
    tab["paises"] = [{"codigo": "EST", "nome": "Estônia", "confederacao": "UEFA"}]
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


# formato das temporadas em fases (o texto do liga_wiki_fases é o de outra liga)
FORMATO_TEXTO: dict[str, str] = {
    "1994/95": ("1ª fase (outono) em turno e returno, 8 clubes; depois, os 6 primeiros no grupo do título (primavera, turno e "
                "returno), com a metade dos pontos da 1ª fase (RSSSF: \"taking half their points with them\"); os 2 últimos "
                "vão ao torneio de acesso com a Esiliiga, fora do pacote; a classificação traz os pontos do grupo do título "
                "(os números somam as duas fases; a diferença fica em ajuste_pontos)"),
}
for _t in ("1995/96", "1996/97", "1997/98"):
    FORMATO_TEXTO[_t] = FORMATO_TEXTO["1994/95"]
_TURNOS = {1: "turno único", 2: "turno e returno", 3: "três turnos", 4: "quatro turnos"}


def formato_liga(t: str, est: dict, etapas: list[dict]) -> str:
    """O formato da edição: o das temporadas em fases (FORMATO_TEXTO) ou, na liga de uma fase, o número de turnos pelos
    jogos da tabela publicada (a Estônia jogou em um, dois, três e quatro turnos)."""
    if t in FORMATO_TEXTO:
        return FORMATO_TEXTO[t] + ("; desempate em jogo extra" if "desempate" in est["formato"] else "")
    if len(etapas) == 1 and est["formato"].startswith("pontos corridos"):
        ativos = etapas[0]["tb"]["ativos"]
        n = len(ativos)
        j_por = max((pub_wiki(x, pontos(t))[0] for x in ativos), default=0)
        turnos = round(j_por / (n - 1)) if n > 1 else 0
        resto = est["formato"].split(";", 1)[1].strip() if ";" in est["formato"] else ""
        if "sem datas" in resto and any(j["data"] for j in est["jogos"]):   # (as datas vêm das rodadas da RSSSF)
            resto = ""
        txt = f"pontos corridos em {_TURNOS.get(turnos, f'{turnos} turnos')}, {n} clubes ({j_por} jogos cada)"
        return "; ".join(x for x in (txt, resto) if x)
    return est["formato"]


def relatorio(linhas, ocorr, tab, criterios, mapa_espn) -> None:
    jogos = len(tab["partidas"])
    gols = sum(int(x["gols_mandante"] or 0) + int(x["gols_visitante"] or 0) for x in tab["partidas"])
    com_data = sum(1 for x in tab["partidas"] if x["data"])
    com_rodada = sum(1 for x in tab["partidas"] if x["rodada"])
    com_autor = len(tab["gols"])
    cr = Counter(c for c, _ in criterios.values())
    out = [
        "# Campeonato Estoniano — coleta de dados", "",
        "Gerado por `python coleta/est-1/importar.py`. Pacote em `data/coleta/est-1/pacote/`.", "",
        f"**Edições:** {len(linhas)}, de 1921 a 2026: os 55 títulos \"Republic of Estonia\" da lista da RSSSF "
        "(estchamp.html): 19 do entreguerras (o mata-mata de 1921 a 1928, a liga de 1929 a 1936 e de outono-primavera de "
        "1937/38 a 1939/40) e 36 desde 1992 (a primavera de 1992, outono-primavera de 1992/93 a 1997/98, o outono de "
        "transição de 1998 e a Meistriliiga de ano civil desde 1999). Ficam de fora 1941 e 1944 (não disputados), 1942 e "
        "1943 (guerra), a liga da RSS da Estônia (1945-1991), os torneios de acesso e as barragens com a Esiliiga e 2027 "
        "(escopo A, Guilherme, 23/12/2026).", "",
        f"**Total:** {jogos} jogos ({com_data} com data, {com_rodada} com rodada), {gols} gols ({com_autor} com o autor), "
        f"{len(tab['clubes'])} clubes. Sem a ESPN e sem o football-data (não têm a liga estoniana): sem cartões.", "",
        "**Fontes:**",
        "- Wikipédia em estoniano: os jogos do mata-mata de 1921 a 1928 (\"1924. aasta Eesti jalgpalli meistrivõistluste "
        "1. klass\", pelo interlink do artigo em inglês), com a data, o estádio, o público, o árbitro e os autores dos gols "
        "(`coleta/est-1/wiki_et.py`); em 1928, só a final do Liiduklass;",
        "- Wikipédia (en): a matriz de resultados (base dos jogos de 1929 a 1998, sem datas; desde 1999, conferência jogo a "
        "jogo do ogol) e as tabelas (ordem oficial, punições, notas); o desempate Flora 5-2 Norma de 1993/94, pela ficha;",
        "- RSSSF: a esthist.html (as tabelas de 1929 a 1939/40 e os jogos do mata-mata, para conferir), as tabelas de "
        "resultados de 1992 a 1996/97 (base de 1992, com cada jogo uma vez; 3º placar de 1992/93 a 1996/97), as rodadas "
        "desde 1997/98 (a rodada, a data e os autores dos gols quando a conta fecha com o placar; o voto na conferência do "
        "ogol), as tabelas dos play-offs de 2020 e 2021, a lista de campeões (estchamp.html) e a de artilheiros "
        "(esttops.html). O encoding varia de página para página (UTF-16, UTF-8, cp1252): `texto_rsssf` lê os três;",
        "- ogol (zerozero, \"liga-estoniana\"): base dos jogos desde 1999, com data, hora (a do ogol, que vem no "
        "horário de Brasília, convertida para a local; a que cai no dia seguinte fica sem hora) e rodada; as edições "
        "de antes vêm vazias. Calendários em `data/cache/ogol-est-1/`.", "",
        "**Regras:** cada tabela publicada (Wikipédia e RSSSF, casadas pelo nome e pelos números) é comparada com a tabela "
        "calculada dos jogos. Placar do ogol diferente da matriz da Wikipédia: as trocas pela matriz só ficam quando "
        "melhoram a conferência da temporada inteira (trava do isr-1). Placar da matriz diferente da RSSSF (anos sem ogol): "
        "fica a RSSSF só quando fecha melhor com as tabelas. Rebaixado = clube que não está na 1ª divisão na temporada "
        "seguinte, depois de buscar o motivo (D-18: fusão, desistência, dissolução, exclusão e desclassificação não são "
        "queda; `NAO_REBAIXADOS`, com a fonte). Pontos: 2 por vitória até 1993/94; 3 desde 1994/95.", "",
        "**Formatos:** 1921 a 1928, mata-mata (jogo único; em 1924 e 1925, eliminação dupla); a classificação é a do "
        "mata-mata (D-02: o campeão, o vice, depois a fase alcançada). 1929 a 1939/40: pontos corridos em turno único "
        "(1929 a 1931 e 1935) ou em turno e returno. 1992: os grupos regionais e os torneios do título e do rebaixamento, com "
        "os jogos entre clubes do mesmo grupo levados (`liga_1992`; a classificação traz os números das tabelas dos torneios "
        "finais, D-74). 1993/94: o Tevalte desclassificado a uma rodada do fim (fora da tabela oficial, no fim da "
        "classificação, sem números; os jogos dele valem para os adversários) e o desempate Flora 5-2 Norma (fase "
        "\"Desempate\"). 1994/95 a 1997/98: o outono (\"Fase regular\") e a primavera dos 6 primeiros (\"Grupo do título\"), "
        "com a metade dos pontos da 1ª fase (`BONUS`); os 2 últimos foram ao torneio de acesso, fora. 2020 e 2021: 27 "
        "rodadas e os play-offs do título, do 5º lugar (2020) e do rebaixamento, com os pontos levados (`liga_playoffs`; as "
        "tabelas das fases são as da RSSSF).", "",
        f"**Desempate:** o critério calculado que reproduz a ordem oficial (saldo em {cr['saldo']} tabelas, confronto direto "
        f"em {cr['confronto']}, número de vitórias em {cr['vitorias']}, média de gols em {cr['media']}).", "",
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
        "- Cadastro em `coleta/comum-europa/clubes_est.py` (identidade 1, Guilherme, 23/12/2026): um clube por artigo da "
        "Wikipédia (em inglês), seguindo os redirecionamentos de 23/12/2026 (`data/coleta/est-1/wikipedia/"
        "_redirecionamentos.json`): o TVMV, o Nikol, o Tevalte-Marlekor e o Marlekor com o FC TVMK; o Tevalte (1993/94) e o "
        "Lantana-Marlekor com o FC Lantana; o Levadia Maardu (1999 a 2003) com o FCI Levadia Tallinn; o Maag Tartu com o "
        "Tartu JK Merkuur; o Levadia Pärnu com o Pärnu Linnameeskond; o Infonet com o FCI Tallinn.",
        "- Mapa à mão (escopo aprovado): de 2001 a 2003 o \"FC Levadia Tallinn\" (o antigo FC Maardu) é o FCI Levadia U21 "
        "(\"Levadia II\"), como os links da Wikipédia; o ogol usa um código só para os dois Levadia (`OGOL_TEMPORADA`). O "
        "Lelle SK de 1996/97 é o Pärnu JK Tervis (o Tervis renomeado) e o de 1997/98 a 1999 é o antigo FC Lelle (\"Lelle\"), "
        "pelas notas da RSSSF. O \"Tartu FC Merkuur\" (fundado em 2013) que a Wikipédia liga em algumas temporadas é o "
        "Tartu JK Merkuur.",
        "- Entreguerras: os clubes são outros, mesmo com o nome igual ao de um clube de depois de 1945 (o ESS Kalev, o SS "
        "Tervis Pärnu, o SS Kalju Nõmme e o SS Kalev Pärnu ficam com o nome da época: `por_temporada`). Os jogos de 1921 a "
        "1928 levam o clube pelo artigo da Wikipédia em estoniano (`LINKS`).",
        "- Nas fontes sem link (ogol, RSSSF), o código do ogol e os padrões do cadastro (`OGOL`, `PADROES`); os nomes curtos "
        "das rodadas da RSSSF entre os clubes da temporada (`nome_rs_curto`).",
        "- Os nomes de cada fonte, com as temporadas, estão em `nomes_fonte` do `clubes.csv`.", "",
        "## O que não deu para coletar", "",
        "- **Datas de 1929 a 1997/98:** a matriz da Wikipédia e a RSSSF não as têm (só a final de 1928 e o mata-mata, pela "
        "Wikipédia em estoniano, e o desempate de 1993/94); em 1997/98, as rodadas da RSSSF dão a data de parte dos jogos (as "
        "rodadas com só o intervalo de dias ficam sem data, com \"data entre ... (a página dá só o intervalo)\" na "
        "observação: D-228).",
        "- **Mando de 1992:** a RSSSF dá só a tabela de resultados (cada jogo dos dois lados); o mandante do pacote é o da "
        "linha de cima.",
        "- **Autores dos gols:** a RSSSF não os tem de 1992 a 1996/97 nem de 2008 a 2021 e de 2023 a 2025; nos outros anos, "
        "ficam só os jogos em que a conta fecha com o placar. Sem a ESPN, sem cartões.",
    ]
    RELATORIO.parent.mkdir(parents=True, exist_ok=True)
    RELATORIO.write_text("\n".join(out) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
