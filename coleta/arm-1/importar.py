"""Monta o pacote do campeonato armênio (arm-1), 1992 a 2025/26, e o relatório docs/coleta/arm-1.md.

Escopo (Guilherme, 22/12/2026, opção A e identidade 1): ver coleta/arm-1/edicoes.py. Pelo calendário do ogol (data, hora e
rodada) desde que ele tem os jogos (2007), conferido com a matriz de resultados da Wikipédia (en); antes, a matriz, com a
rodada, a data e o 3º placar das rodadas da RSSSF (casar_rsssf). As trocas pela matriz só ficam quando melhoram a
conferência da temporada inteira (trava do isr-1).
Tabelas publicadas: Wikipédia (ordem oficial, punições) e RSSSF (a página de cada temporada), casadas pelo nome e pelos
números. Campeões: RSSSF (armechamp.html). Sem a ESPN e sem o football-data.

O importador veio do da srb-1 (as funções que só a Sérvia usava ficaram, vazias).

Revisão de 26/12/2026 (parecer da 1ª revisão, docs/revisao/arm-1.md; decisões D-234, D-235 e D-244): rebaixado só na zona
de queda (rebaixados.situacao_queda, com NAO_REBAIXADOS, READMITIDOS e ZONA_EXTRA); W.O. pela nota da matriz e das rodadas
da RSSSF (fora_de_campo.ler: nota_fora_de_campo, awd_rsssf); datas da RSSSF pelo intervalos.py (D-228, D-246); datas por
duas fontes, o transfermarkt e a RSSSF contra o ogol (datas.data_por_fontes: datas_duas_fontes); nomes de época pelo
epocas.py (nomes_de_epoca); os refundados à parte no cadastro (clubes_arm.por_temporada); a ordem da en conferida com a da
RSSSF (ordem.ordem_oficial, nas ocorrências).

Uso: python coleta/arm-1/importar.py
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
import clubes_arm as clubes  # noqa: E402
import casar_tabela  # noqa: E402
import datas  # noqa: E402
import epocas  # noqa: E402
import fora_de_campo  # noqa: E402
import fuso  # noqa: E402
import intervalos  # noqa: E402
import notas_wiki  # noqa: E402
import ordem as ordem_m  # noqa: E402
import rebaixados as rebaixados_m  # noqa: E402
import transfermarkt  # noqa: E402
import wiki_gre  # noqa: E402
from edicoes import (DADOS, GRUPOS, INTERROMPIDA, OGOL_DESDE, RAIZ, TEMPORADAS, ano_fim, ano_inicio,  # noqa: E402
                     janela, nome_oficial, rsssf_nome, rsssf_url, wiki_titulo)
from pacote import gravar  # noqa: E402
from wiki_tabela import _fecha, _num, limpar  # noqa: E402
from wiki_tabela import resultados as wiki_resultados  # noqa: E402
from wiki_tabela import tabelas as wiki_tabelas  # noqa: E402

PACOTE = DADOS / "pacote"
RELATORIO = RAIZ / "docs" / "coleta" / "arm-1.md"
SLUG = "arm-1"
LOCAL = fuso.fuso(SLUG)   # fuso dos jogos (coleta/comum-europa/fuso.py; PE-T1)
MEIA_NOITE_EUROPA = (ZoneInfo("Europe/Paris"), ZoneInfo("Europe/Lisbon"), LOCAL,   # (hora_ogol)
                     ZoneInfo(fuso.FUSO_FONTE["ogol"]))
MEIA_NOITE_OGOL: dict[str, list[str]] = defaultdict(list)   # jogos com a hora que o ogol põe quando não a tem
DOIS, TRES = (2, 1, 0), (3, 1, 0)
PENALTIS: set = set()
PROXIMA = "2026/27"   # a temporada depois da última do escopo (o ogol já tem: só para saber quem caiu)
FINAL_GRUPOS: set = set()
# os grupos finais começam com a metade dos pontos da fase regular: nenhum na Armênia
METADE: set = set()
PLAYOFF_EUROPA: set = set()
DESEMPATE_OGOL: dict[tuple, str] = {}

ORDEM_FASES = {"Liga": 0, "Fase regular": 0, "Primeira fase": 0, "Grupo do título": 4, "Grupo intermediário": 5, "Grupo de rebaixamento": 6,
               "Desempate": 7, "Semifinal": 8, "Disputa do 3º lugar": 9, "Final": 10, "Desempate da final": 11}
# jogo do ogol com data ou placar errados, pelo código: id -> (data, gols, gols, motivo)
CORRIGE_OGOL: dict[str, tuple] = {
    # ARM1-009 (revisão de 26/12/2026): o jogo da 22ª rodada foi adiado e jogado em 14/10/2011 (2-2, o placar da matriz da
    # Wikipédia, da RSSSF e do transfermarkt); o ogol dá 1-0 em 18/09, a data da rodada, um jogo que nenhuma outra fonte tem
    "1644926": ("2011-10-14", 2, 2, "o ogol dá Pyunik 1-0 Impuls em 18/09/2011, a data da 22ª rodada; o transfermarkt dá o "
                                    "jogo adiado, 2-2 em 14/10/2011 (o placar da matriz da Wikipédia e da RSSSF, arme2011.html)"),
    "2266885":("2012-04-14", 4, 1, "o ogol dá Impuls 4-0 Ararat Yerevan; a RSSSF (arme2013.html) e a matriz da Wikipédia dão "
                                    "4-1, que fecha com as tabelas"),
    "2266986": ("2012-11-11", 2, 0, "o ogol dá Gandzasar Kapan 1-0 Ararat Yerevan; a RSSSF (arme2013.html) e a matriz da "
                                    "Wikipédia dão 2-0, que fecha com as tabelas"),
}
# jogo que o ogol dá como adiado ("ADI"), sem placar, mas que foi jogado no dia: id -> (gols, gols, motivo)
PLACAR_ADI_OGOL: dict[str, tuple[int, int, str]] = {}
# mando e placar do ogol trocados, sem a matriz da Wikipédia na temporada: id -> (mandante, visitante, gols, gols, motivo)
# (2007 e 2022/23: nos jogos adiados, o ogol repete o resultado e o mando do outro jogo do par e troca as rodadas dos dois; a
# RSSSF, rodada a rodada, e a matriz da Wikipédia dão o jogo certo)
_REPETE = ("o ogol repete neste jogo o resultado e o mando do outro jogo do par, de {d}; a RSSSF ({r}ª rodada) e a matriz "
           "da Wikipédia dão {j}")
CORRIGE_MANDO: dict[str, tuple] = {
    "4471858": ("Pyunik", "Shirak", 0, 0, _REPETE.format(d="23/09/2007", r=21, j="Pyunik 0-0 Shirak")),
    "8795412": ("Lernayin Artsakh", "Pyunik", 1, 1, _REPETE.format(d="03/09/2022", r=15, j="Lernayin Artsakh 1-1 Pyunik")),
    "8795416": ("Ararat Yerevan", "Lernayin Artsakh", 0, 0, _REPETE.format(d="09/09/2022", r=16,
                                                                             j="Ararat Yerevan 0-0 Lernayin Artsakh")),
    "8795401": ("Van", "Pyunik", 0, 3, _REPETE.format(d="21/08/2022", r=13, j="Van 0-3 Pyunik")),
    # (revisão de 26/12/2026, item 5 do parecer: "2 fontes contra 1" troca o mando, não o placar; datas.corrigir_par)
    "4555871": ("Gandzasar Kapan", "Urartu", 0, 0, "o ogol dá Urartu 0-0 Gandzasar (21/05/2016), o que deixaria o Urartu com "
                                                   "3 jogos em casa contra o Gandzasar num campeonato de 4 turnos; a RSSSF "
                                                   "(arme2016.html, 28ª rodada: \"Gandzasar 0-0 Banants\", 22/05) e o "
                                                   "transfermarkt dão o jogo em Kapan (a matriz da Wikipédia, que também "
                                                   "difere da RSSSF em outro jogo do par, dá o 0-0 em Yerevan)"),
}
# jogo do ogol cujo mando a matriz da Wikipédia inverte, mas que outra fonte confirma (fica o do ogol): id -> motivo
MANDO_OGOL_CERTO: dict[str, str] = {
    "4555871": "o mando da RSSSF e do transfermarkt (CORRIGE_MANDO)",
}
# avisos da leitura do ogol (jogos corrigidos ou deixados de fora), para o relatório: temporada -> [texto]
OGOL_AVISOS: dict[str, list[str]] = defaultdict(list)
# jogos que o ogol tem sem placar ("ANU" anulado, "ADI" adiado), fora do calendário: temporada -> [jogo]
SEM_PLACAR_OGOL: dict[str, list[dict]] = defaultdict(list)
# clube trocado pelo ogol numa temporada: (temporada, código do ogol) -> (chave certa, motivo)
OGOL_CLUBE_ERRADO: dict[tuple, tuple[str, str]] = {}
# clube trocado num jogo do ogol: id -> (lado, chave certa, motivo)
CLUBE_OGOL_JOGO: dict[str, tuple[str, str, str]] = {}
# rodada do ogol trocada: id -> (rodada, motivo)
_ROD = "o ogol troca a rodada deste jogo com a do outro jogo do par; a RSSSF dá a {r}ª rodada nesta data"
CORRIGE_RODADA: dict[str, tuple[int, str]] = {
    "4471883": (14, _ROD.format(r=14)), "4471858": (21, _ROD.format(r=21)),
    "8795457": (6, _ROD.format(r=6)), "8795412": (15, _ROD.format(r=15)),
    "8795461": (7, _ROD.format(r=7)), "8795416": (16, _ROD.format(r=16)),
    "8795446": (4, _ROD.format(r=4)), "8795401": (13, _ROD.format(r=13)),
}
COMPLETA_FD: set = set()
TRIANGULAR: set = set()
# clube excluído no meio da temporada: os jogos que fez valem para os adversários; ele fica sem números na tabela
EXCLUI_CLUBE: dict[str, tuple] = {}
# jogos que o ogol não traz: temporada -> [(data, mandante, visitante, gols, gols, fase, observação, fonte)]
EXTRAS_OGOL: dict[str, list[tuple]] = {
    # 2008: Pyunik e Ararat empataram em pontos no 1º lugar (59) e decidiram o título num jogo extra (decisão do
    # Guilherme, 22/12/2026: entra na edição, como fase final)
    "2008": [("2008-11-19", "Pyunik", "Ararat Yerevan", 2, 1, "Desempate",
              "jogo-desempate pelo título, com prorrogação, no Estádio Republicano Vazgen Sargsyan (Yerevan); a Wikipédia "
              "(\"Decision game\") e a RSSSF (arme08.html) dão Pyunik 2-1 Ararat; o ogol não tem o jogo",
              "Wikipédia (ficha)")],
}
# códigos de fase do ogol fora da fase regular e dos grupos: os jogos de desempate e as barragens com a 2ª divisão
FASES_OGOL = {"1R", "2R", "1E", "QF", "SF", "F"}
FASE_PLAYOFF: dict[str, str] = {}
PLAYOFF: set = set()
ARTILHEIROS_NOME: dict[str, str] = {}
# nome da lista de campeões da RSSSF -> chave (quando o cadastro não o reconhece sozinho)
CAMPEAO_RSSSF: dict[str, str] = {}
# (temporada, mandante, visitante, data) -> (gols, gols, motivo): placar oficial de jogo decidido fora de campo
# clube que desistiu no meio da temporada, com os jogos restantes dados por 3-0 aos adversários ("DA" no ogol, sem placar):
# temporada -> (clube, motivo e fonte). O placar dos outros "DA" sai da matriz da Wikipédia
WO_DA: dict[str, tuple[str, str]] = {
    "2015/16": ("Ulisses", "o Ulisses foi expulso nas férias de inverno e os jogos restantes foram dados por 0-3 contra ele "
                           "(RSSSF, arme2016.html: \"Ulysses were expelled during the winter break and had all remaining "
                           "matches awarded 0-3 losses against them\")"),
    "2019/20": ("FC Yerevan", "o FC Yerevan desistiu nas férias de inverno, por problemas financeiros, e os jogos restantes "
                              "foram dados por 0-3 contra ele (RSSSF, arme2020.html: \"Yerevan withdrew during the winter "
                              "break for financial reasons; all remaining matches were awarded 0-3 losses against them\")"),
    "2020/21": ("Lori (2017)", "o Lori foi excluído depois de 16 jogos e os 8 restantes (um contra cada clube) foram dados por 0-3 "
                        "contra ele (RSSSF, arme2021.html: \"Lori excluded after playing 16 matches; their remaining 8 matches "
                        "... were awarded 0-3 losses against them\"; Wikipédia: \"declared 3–0 forfeits\")"),
}
DECIDIDOS: dict[tuple, tuple] = {
    ("2017/18", "Ararat Yerevan", "Gandzasar Kapan", "2017-09-17"): (
        0, 3, "W.O. dado ao Gandzasar; em campo, 0-2, o placar do ogol e da matriz da Wikipédia (RSSSF, arme2018.html: "
              "\"awarded 0-3; originally 0-2\"; as tabelas da Wikipédia e da RSSSF contam o 0-3)"),
    # ARM1-005 (revisão de 26/12/2026): com o 3-0, o Gandzasar (31-18) e o Shirak (27-42) fecham com as tabelas da
    # Wikipédia en, da RSSSF e da ru
    ("2011", "Shirak", "Gandzasar Kapan", "2011-10-02"): (
        3, 0, "W.O. dado ao Shirak; em campo, 1-0, o placar do ogol e da matriz da Wikipédia (RSSSF, arme2011.html: "
              "\"Shirak-Gandzasar awarded 3-0 (original score 1-0)\"; o transfermarkt dá 3-0; as tabelas da Wikipédia en, "
              "da RSSSF e da ru contam o 3-0)"),
}
# clube que não está na temporada seguinte sem ter caído em campo (D-18; regra HUN1-004): o motivo e a fonte
NAO_REBAIXADOS: dict[tuple, str] = {
    ("1992", "Kilikia (1992)"): ("fundiu-se com o Malatia no começo de 1993, e a vaga ficou com o Malatia-Kilikia (Wikipédia, "
                          "artigo Kilikia FC: \"At the beginning of 1993, the club merged with fellow financially struggling "
                          "club FC Malatia\")"),
    ("1992", "Shengavit"): ("o 14º lugar no grupo de rebaixamento o mantinha na liga (Wikipédia: \"APL\"), mas o clube deixou "
                            "de existir em 1993 (Wikipédia, artigo Shengavit FC: \"The clubs existed between 1990 and 1993\"; "
                            "\"1993–2007 No Participation\")"),
    ("1998", "Pyunik"): ("o Kilikia ficou com a vaga dele em 1999 (RSSSF, arme98.html: \"Pyunik become Kilikia\"; Wikipédia, "
                         "artigo Kilikia FC: \"In 1999, Kilikia F.C. had replaced the financially struggling club Pyunik "
                         "Yerevan in the Premier League\")"),
    ("2005", "Lernagorts Kapan"): ("o Lernagorts-Ararat, que a RSSSF chama de Ararat Yerevan, foi dissolvido depois da "
                                   "temporada (RSSSF, arme06.html: \"Ararat Yerevan disbanded and newly promoted Ararat-2 "
                                   "reverted to their old name - Ararat\")"),
    ("2005", "Lernayin Artsakh"): ("desistiu depois de 11 jogos, e os jogos restantes foram dados por 0-3 contra ele (RSSSF, "
                                   "arme05.html: \"Lernayin Artsakh Yerevan withdrew after playing 11 matches\"; Wikipédia: "
                                   "\"withdrew after 11 matches\")"),
    ("2015/16", "Ulisses"): ("expulso nas férias de inverno, com os jogos restantes dados por 0-3 contra ele (RSSSF, "
                             "arme2016.html: \"Ulysses were expelled during the winter break\"; Wikipédia: \"Ulisses were "
                             "expelled from the league after their licence was revoked\")"),
    ("2015/16", "Mika"): ("desistiu antes de 2016/17, por problemas financeiros (RSSSF, arme2017.html: \"Mika (Yerevan) "
                          "withdrew for financial reasons\")"),
    ("2021/22", "Noravank"): ("dissolvido depois da temporada (RSSSF, arme2022.html: \"the dissolution of cup winners SC "
                              "Noravank\" e \"the exclusion or withdrawal of Noravank for the 2022/23\")"),
    ("2024/25", "West Armenia"): ("expulso em 17/05/2025, com os jogos restantes dados por 0-3 contra ele (Wikipédia: \"On 17 "
                                  "May 2025, they were officially expelled\")"),
    ("1996/97", "BKMA Yerevan"): ("faliu e desistiu depois do outono, e os jogos restantes foram dados por 3-0 aos "
                                  "adversários (Wikipédia: \"went into bankruptcy and withdrew from the competition after "
                                  "autumn season\"; RSSSF, arme97.html: \"CSKA went into bankruptcy after the fall season\")"),
    ("2000", "Araks Ararat"): ("em agosto de 2001 o Spartak Yerevan ficou com o lugar dele na liga (Wikipédia, 2001: \"Araks "
                               "Ararat FC were dissolved and Spartak Yerevan took their place in the championship\"; RSSSF, "
                               "arme01.html: \"Araks Ararat changed name to Spartak Yerevan\")"),
    ("2002", "Spartak Yerevan"): ("fundiu-se com o Banants antes de 2003 (RSSSF, arme03.html: \"Banants and Spartak have "
                                  "merged\")"),
    ("2010", "Kilikia"): ("dissolvido depois da temporada, o que salvou o Shirak da queda (RSSSF, arme2010.html: \"Kilikia were "
                          "dissolved after the season, saving Shirak from relegation\"; Wikipédia: \"Kilikia decided not to "
                          "participate in 2011\")"),
    ("2019/20", "FC Yerevan"): ("desistiu nas férias de inverno, por problemas financeiros, e os jogos restantes foram "
                                "dados por 0-3 contra ele (RSSSF, arme2020.html: \"Yerevan withdrew during the winter break "
                                "for financial reasons\")"),
    ("2020/21", "Lori (2017)"): ("excluído depois de 16 jogos, com os 8 restantes dados por 0-3 contra ele (RSSSF, arme2021.html: "
                          "\"Lori excluded after playing 16 matches\"; Wikipédia: \"declared 3–0 forfeits\")"),
    ("2012/13", "Impuls (2009)"): ("dissolvido no fim da temporada (RSSSF, arme2013.html: \"Impuls were dissolved at the end of the "
                            "season\"; Wikipédia: \"the team was dissolved by the decision of the owners\")"),
}
# (revisão de 26/12/2026, item 1 do parecer: quem desistiu ANTES da temporada seguinte tem a linha zerada nas tabelas dela e
# contava como presente, sem nota; agora conta como ausente, fora da zona, com o motivo)
NAO_REBAIXADOS.update({
    ("1992", "Lernagorts Kapan"): ("desistiu antes do começo de 1993 (Wikipédia en, 1993: \"Syunik Kapan withdrew before start "
                                   "of the season\")"),
    ("1993", "Impuls"): ("desistiu antes do começo de 1994 e foi dissolvido (Wikipédia en, 1994: \"Impuls withdrew before start "
                         "of the season\"; artigo Impuls FC: \"In 1994, the club was dissolved due to financial difficulties\")"),
    ("1996/97", "Van Yerevan"): ("faliu e foi dissolvido antes do começo de 1997 (Wikipédia en, 1997: \"Van Yerevan were went "
                                 "into bankruptcy and disbanded before the start of the season\")"),
    ("1997", "Kotayk"): ("excluído antes do começo de 1998, por não pagar a taxa de inscrição (Wikipédia en, 1998: \"Kotayk were "
                         "expelled from the competition because did not pay the start tax\"; RSSSF, arme98.html: \"Kotayk "
                         "Abovyan failed to pay the start tax and do not participate\")"),
    ("1999", "FC Yerevan"): ("desistiu antes do começo de 2000 (RSSSF, arme00.html: \"FK Yerevan and Erebuni withdrew before the "
                             "season\"; Wikipédia en, 2000: \"Withdrew\")"),
    ("1999", "Erebuni-Homenmen"): ("desistiu antes do começo de 2000 (RSSSF, arme00.html: \"FK Yerevan and Erebuni withdrew "
                                   "before the season\"; Wikipédia en, 2000: \"Withdrew\")"),
    ("2002", "Ararat Yerevan"): ("excluído antes do começo de 2003 (Wikipédia en, 2003: \"Ararat Yerevan were expelled before "
                                 "start of the season\")"),
    ("2002", "Lernayin Artsakh"): ("desistiu antes do começo de 2003 (Wikipédia en, 2003: \"Lernayin Artsakh, Zvartnots-AAL "
                                   "and Armavir were withdraw before start of the season\")"),
    ("2002", "Zvartnots-AAL"): ("desistiu antes do começo de 2003 (Wikipédia en, 2003: \"Lernayin Artsakh, Zvartnots-AAL and "
                                "Armavir were withdraw before start of the season\")"),
    ("2005", "Kotayk"): ("dissolvido antes do começo de 2006 (Wikipédia en, 2006: \"Kotayk were disbanded before start of the "
                         "season\"; RSSSF, arme06.html: \"Esteghlal-Kotayk disbanded just before season\")"),
})
# clube na zona de queda que ficou na liga (D-18 d: "rebaixado em campo, readmitido"): (temporada, clube) -> o motivo e a
# fonte (revisão de 26/12/2026, item 1 do parecer)
READMITIDOS: dict[tuple, str] = {
    ("1992", "Malatia"): ("fundiu-se com o Kilikia (12º) no começo de 1993, e o Malatia-Kilikia jogou a liga de 1993 "
                          "(Wikipédia en, 1993: \"Kilikia FC merged with FC Malatia to form Malatia-Kilikia Yerevan\")"),
    ("1999", "Kilikia"): ("perdeu o play-off com o Mika-Kasakh (0-1, 12/12/1999) e ficou porque o FK Yerevan e o Erebuni "
                          "desistiram antes de 2000 (RSSSF, arme00.html: \"FK Yerevan and Erebuni withdrew before the season; "
                          "because of this, Kilikia kept their place\")"),
    ("2001", "Lori"): ("o Malatia foi dissolvido antes de 2002 e o Lori ficou com a vaga (Wikipédia en, 2002: \"Malatia were "
                       "disbanded before the season began, therefore FC Lori were given the chance to stay up\", sem fonte "
                       "citada)"),
    ("2004", "Shirak"): ("em dezembro de 2004 a federação revogou o rebaixamento, como primeiro passo do aumento da liga para 14 "
                         "clubes (RSSSF, arme04.html: \"the executive committee of the AFA decided to revoke the relegation of "
                         "Shirak\")"),
    ("2010", "Shirak"): ("o Kilikia foi dissolvido depois da temporada, e o comitê executivo da federação manteve o Shirak em "
                         "12/11/2010 (RSSSF, arme2010.html: \"Kilikia were dissolved after the season, saving Shirak from "
                         "relegation\"; Wikipédia ru, 2011)"),
    ("2023/24", "BKMA Yerevan (2019)"): ("a liga passou a 11 clubes em 2024/25 (RSSSF, arme2025.html: \"BKMA weren't relegated, "
                                         "and the league has been expanded to 11 teams\")"),
    ("2024/25", "Gandzasar Kapan"): ("o West Armenia foi excluído e a liga de 2025/26 ficou com 10 clubes, com o Gandzasar "
                                     "(Wikipédia ru, 2025/26: «Гандзасар» сохранил прописку, а «Вест Армения» была "
                                     "дисквалифицирована)"),
    ("2025/26", "Shirak"): ("a liga passou a 12 clubes em 2026/27 (Wikipédia ru, 2026/27: em 08/06/2026 o comitê executivo da "
                            "federação aprovou o aumento, e o Shirak «сохранил прописку»)"),
}
# zona de queda onde a Wikipédia en não põe a marca "R": temporada -> os N últimos (int) ou os clubes
ZONA_EXTRA: dict[str, object] = {
    "1992": 9,   # (o 16º ao 24º, "Join the Armenian First League for 1993" na tabela da en)
    "1995": {"Yerazank", "Urartu"},   # (D-244: os últimos dos dois grupos, "Relegated" na RSSSF)
    "2004": {"Shirak"}, "2010": {"Shirak"},   # (abaixo da linha da RSSSF, com "Relegated" em 2004)
    "2023/24": {"BKMA Yerevan (2019)"}, "2024/25": {"Gandzasar Kapan"},   # (abaixo da linha da RSSSF; "Relegated" em 2024/25)
    "2025/26": {"Shirak"},   # (abaixo da linha da RSSSF)
}
# nota na linha da classificação: (temporada, clube) -> texto
_D244 = ("rebaixado pela RSSSF (arme95.html: \"Relegated\"; \"Promoted: FC Yerevan and Karabagh Yerevan\") e pela Wikipédia "
         "en; a Wikipédia ru e o klisf dizem que os últimos dos dois grupos mantiveram os lugares (o Yerazank desistiu antes "
         "de 1995/96; o Kotayk-2, ex-Banants, virou o FC Yerevan): fica a RSSSF, com esta nota (D-244, Guilherme, 26/12/2026)")
NOTA_LINHA: dict[tuple, str] = {("1995", "Yerazank"): _D244, ("1995", "Urartu"): _D244}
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
INTERROMPIDA_TEXTO: dict[str, str] = {}
# temporada interrompida com o campeão declarado (o 1º da tabela): temporada -> o que diz a fonte
CAMPEAO_DECLARADO: dict[str, str] = {}
# temporada sem campeão (a primavera de transição de 1995, como o 2021/22 do ukr-1): temporada -> o que diz a fonte
SEM_CAMPEAO = {
    "1995": ("primavera de transição para o calendário outono-primavera, em dois grupos de 6, sem campeão (RSSSF, "
             "armechamp.html: \"transitional spring season (Shirak and Ararat won groups)\"); o último de cada grupo caiu"),
}
# título dividido (D-07): temporada -> (co-campeão, o que diz a fonte)
CO_CAMPEAO = {
    "1992": ("Pyunik", "Shirak e Homenetmen terminaram empatados em tudo no grupo do título e dividiram o título, sem jogo "
                       "de desempate (RSSSF, arme92.html: \"Shirak and Homenetmen shared the championship\"; armechamp.html: "
                       "\"Shirak Gyumri and Homenetmen Yerevan\")"),
}
# derrota para os dois: temporada -> [(mandante, visitante, fase, motivo)]
DERROTA_DOIS: dict[str, list[tuple]] = {}
# jogo da matriz (antes do ogol) que valeu derrota para os dois: (temporada, mandante, visitante) -> motivo e fonte
MATRIZ_DOIS: dict[tuple, str] = {}
# jogo do ogol que não houve: id -> motivo e fonte
IGNORA_OGOL: dict[str, str] = {
    "7560284": ("Lori x Ararat Yerevan (14/07/2020, grupo do título de 2019/20, \"ANU\" no ogol): cancelado, sem pontos para "
                "ninguém (Wikipédia: \"cancelled on 10 July, with no points being awarded\"; RSSSF, arme2020.html: \"Lori n/p "
                "Ararat [cancelled due to Covid-19 case with Lori and irrelevance of the match]\")"),
}
# resultado de mesa em que as tabelas contam os gols de campo: (temporada, mandante, visitante, data) -> (vencedor, gols
# de campo, gols de campo, motivo)
MESA: dict[tuple, tuple] = {}
EXCLUIDO: dict[str, tuple[str, str]] = {}

# nome da época (D-03): vai no nomes_fonte como "epoca:" e o painel o mostra nas telas de edição. O nome com que o clube
# aparece nas tabelas da Wikipédia das temporadas, quando é outro que o de hoje
EPOCAS: dict[str, list[tuple[str, str, str]]] = {}

COMPETICAO = {
    "slug": "arm-1", "nome": "Campeonato Armênio", "nome_curto": "Armênio", "tipo": "liga", "nivel": 1,
    "pais": "ARM", "pais_nome": "Armênia", "regiao": None, "confederacao": "UEFA",
    "rotulo_painel": "Armênio", "menu_painel": "Armênia · 1ª divisão",
    "do_painel": "do Campeonato Armênio", "o_painel": "o Campeonato Armênio",
    "observacao": "A liga da Armênia independente, desde 1992 (a Liga Premier desde 1999): ano civil até 1995, "
                  "outono-primavera em 1995/96 e 1996/97, ano civil de 1997 a 2011 e outono-primavera desde 2012/13. "
                  "1995 foi uma primavera de transição, sem campeão.",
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
    return TRES if ano_inicio(t) >= 1995 else DOIS   # 3 pontos por vitória desde 1995 (winpoints=2 de 1992 a 1994)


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
                j["troca"] = "; ".join(x for x in (j.get("troca"), f"placar de {fonte}; a matriz da Wikipédia (en) dá "
                                                   f"{j['gm']}-{j['gv']}, que não fecha com as tabelas") if x)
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
    return {"tbs": tbs, "blocos": blocos, "texto": txt, "ident": ident, "caminho": caminho, "t": t}


def hora_ogol(t: str, o: dict, m: str, v: str) -> str | None:
    """A hora do ogol, que vem no horário de Brasília, na hora local (PE-T1, coleta/comum-europa/fuso.py). Quando não tem
    a hora, o ogol põe a meia-noite da Europa (a da Europa Central, a de Lisboa ou a do país), vista de Brasília (na hora
    local, 23:00, 00:00, 01:00 ou 02:00), ou a meia-noite de Brasília. Essa hora, e a que passa da meia-noite na hora
    local, fica sem hora (como no rus-1); a lista vai às ocorrências da temporada."""
    h, d = o.get("hora"), o.get("data")
    if not (h and d):
        return None
    inst = datetime.fromisoformat(f"{d}T{h[:5]}").replace(tzinfo=ZoneInfo(fuso.FUSO_FONTE["ogol"]))
    if fuso.mudou_dia(d, h, "ogol", SLUG) or any(inst.astimezone(z).strftime("%H:%M") == "00:00" for z in MEIA_NOITE_EUROPA):
        MEIA_NOITE_OGOL[t].append(f"{m} x {v} ({d}, {h} no ogol)")
        return None
    return fuso.hora_local(d, h, "ogol", SLUG)


def carregar_ogol(t: str) -> list[dict]:
    res = []
    for o in json.loads((DADOS / "ogol" / f"arm1_{t.replace('/', '-')}.json").read_text(encoding="utf-8")):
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
            if o_q == "placar" and corr[0] != o["data"]:   # (a data e o placar: o jogo adiado, ARM1-009)
                o_q = "data e placar"
            OGOL_AVISOS[t].append(f"{m} x {v}: {o_q} corrigid{'a' if o_q == 'data' else 'o'}{'s' if ' e ' in o_q else ''} "
                                  f"para {corr[0] if o_q == 'data' else f'{corr[1]}-{corr[2]}'}"
                                  f"{f' em {corr[0]}' if ' e ' in o_q else ''} ({corr[3]})")
            if corr[0] != o["data"]:   # (a hora do ogol é a do dia que ele dá)
                o = dict(o, hora=None)
            o = dict(o, data=corr[0], gols_mandante=corr[1], gols_visitante=corr[2])
        mando = CORRIGE_MANDO.get(str(o["id"]))
        so_mando = bool(mando) and (mando[0], mando[1], mando[2], mando[3]) == (v, m, o["gols_visitante"], o["gols_mandante"])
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
            ob = f"{o_q} corrigid{'a' if o_q == 'data' else 'o'}{'s' if ' e ' in o_q else ''}: {corr[3]}"
        res.append({"data": o["data"], "hora": hora_ogol(t, o, m, v), "m": m, "v": v, "nm": o["mandante"], "nv": o["visitante"],
                    "gm": o["gols_mandante"], "gv": o["gols_visitante"],
                    "rodada": rod[0] if rod else int(r.group(1)) if r else None,
                    "fonte": "ogol", "fonte_id": f"ogol:{o['id']}", "ogol": o, "fase": "Liga", "grupo": None,
                    "especial": None, "obs": "; ".join(x for x in ((ob if corr else ""), (f"rodada corrigida: {rod[1]}" if rod else ""),
                                                                   ((f"mando corrigido: {mando[4]}" if so_mando else
                                                                     f"mando e placar corrigidos: {mando[4]}") if mando else ""))
                                                       if x) or None, "pen": None, "mando_certo": str(o["id"]) in MANDO_OGOL_CERTO,
                    "regular": bool(r) or not (o["fase"] or ""),
                    "fase_fixa": (DESEMPATE_OGOL.get((t, o["fase"])) or
                                  ((FASE_PLAYOFF.get(o["fase"], "Desempate") if t in PLAYOFF else "Desempate")
                                   if (o["fase"] or "") in FASES_OGOL else None))})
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
    """(Sem uso no arm-1: o football-data não tem a liga armênia.)"""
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
    for arq in sorted((DADOS / "espn").glob("arm1_*.json")):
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
    """armechamp.html, a parte "as independent championship": "1992    Shirak Gyumri and Homenetmen Yerevan", "1995/96
    Pyunik Yerevan [I]", "1997    FK Yerevan (transitional fall season)"; 1995 ("transitional spring season") sem campeão.
    No título dividido, o primeiro nome."""
    t = texto_rsssf(DADOS / "rsssf" / "armechamp.html")
    t = t[t.find("as independent championship"):]
    t = t[:t.find("Top Champions")]
    res = {}
    for m in re.finditer(r"^(\d{4}(?:/\d{2})?)\s+(\S.*?)\s*$", t, re.M):
        nome = re.sub(r"\s*\[.*?\]|\s*\(.*?\)", "", m.group(2)).split(" and ")[0].strip()
        if m.group(1) in TEMPORADAS_ORDEM and not nome.startswith("transitional"):
            res[m.group(1)] = nome
    return res


def texto_rsssf(arq: Path) -> str:
    """(Algumas páginas vêm em UTF-16, com o BOM.)"""
    raw = arq.read_bytes()
    if raw[:2] in (b"\xff\xfe", b"\xfe\xff"):
        txt = raw.decode("utf-16")
    else:   # (as páginas da Iugoslávia vêm em ISO-8859-2: "®eleznik" é o Železnik; as de agora, em UTF-8)
        try:
            txt = raw.decode("utf-8")
        except UnicodeDecodeError:
            txt = raw.decode("iso-8859-2")
    # (o travessão do cp1252, "\x96", lido como ISO-8859-2 vira caractere de controle: 1992, "84 \x96 18")
    return html.unescape(re.sub(r"<[^>]+>", "", txt)).replace("\r", "").replace("\x96", "-")


def pagina_rsssf(t: str) -> tuple[str, str] | None:
    """Texto da temporada na RSSSF (rsssf_nome em edicoes.py): a página da temporada (que traz depois a copa e as divisões
    de baixo)."""
    arq = DADOS / "rsssf" / f"{rsssf_nome(t)}.html"
    if not arq.exists():
        return None
    return texto_rsssf(arq), rsssf_url(t)


RSSSF_APELIDOS: dict[str, str] = {"w.armenia": "West Armenia"}   # (o nome curto das rodadas de 2024/25)
# nome curto das rodadas da RSSSF que só vale numa temporada: (temporada, nome em minúsculas) -> chave
RSSSF_APELIDOS_T: dict[tuple, str] = {
    # (o Lernagorts-Ararat de 2004 e 2005, de Kapan, que a RSSSF chama de "Ararat" e, em 2005, de "Ararat Yerevan": a
    # Wikipédia liga a FC Lernagorts Kapan; o Ararat Yerevan não jogou essas temporadas)
    ("2004", "ararat"): "Lernagorts Kapan", ("2005", "ararat"): "Lernagorts Kapan",
    ("2005", "ararat yerevan"): "Lernagorts Kapan",
    # (2001: o Araks Ararat, que a RSSSF dá até agosto e a Wikipédia liga ao Spartak Yerevan, que "took their place")
    ("2001", "araks"): "Spartak Yerevan",
}


def nome_rs_1(s: str, t: str | None = None) -> str | None:
    s_ = s.strip().lower()
    return RSSSF_APELIDOS_T.get((t, s_)) or RSSSF_APELIDOS.get(s_) or clubes.esd(sem_pontos(s), t)


def nome_rs(s: str, t: str | None = None) -> set:
    c = nome_rs_1(s, t)
    return set(clubes.familia(c)) if c else set()


def awd_rsssf(t: str) -> list[dict]:
    """Os jogos das rodadas da RSSSF com nota de resultado dado fora de campo (fora_de_campo.ler: "awarded 0-3",
    "Technical result. Original score (1-2) canceled"), para a marca "awd" nos jogos do ogol (revisão de 26/12/2026,
    ARM1-006: em 2024/25 o Urartu 3-0 West Armenia e o West Armenia 0-3 Ararat-Armenia, "Technical result" na RSSSF, ficavam
    sem a marca)."""
    return [r for r in rodadas_rsssf(t) if r["nota"] and (fora_de_campo.ler(r["nota"]) or {}).get("tipo") == "awd"]


# ------------------------------------------------------------------ rodadas da RSSSF (1996/97 a 2006)
MESES = {m: i for i, m in enumerate("Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split(), 1)}
# títulos de seção da página da temporada: as fases da liga ("First Stage", "Championship group", "CHAMPIONSHIP
# PLAY-OFF" em 1998, "Relegation Group") e o fim da liga (a copa, a 2ª divisão, os artilheiros: o leitor para neles)
SECAO_LIGA = re.compile(r"(?i)^\s*(first stage|second stage|championship (group|play-?off|round)|relegation (group|round)"
                        r"(?! \(scores unknown)|premier league)\b")
SECAO_FORA = re.compile(r"(?i)^\s*(promotion|relegation play-?off|play-?off|relegation group \(scores unknown|matches moved)")
SECAO_FIM = re.compile(r"(?i)^\s*(armenia(n)? cup|cup\b|first (division|league)|second (division|league)|top ?scorers|"
                       r"scorers|list of champions|armenia \d{4}(/\d{2})? second level|second level)")
# nota entre colchetes depois do placar que não é a lista dos autores dos gols
NOTA_RS = re.compile(r"(?i)award|annul|correct|abandon|dns|ineligib|forfeit|not played|replay|expel|withdr|technical|"
                     r"\bw/o\b|walk ?over")   # (technical, w/o: revisão de 26/12/2026, ARM1-006)


def _data_rs(txt: str | None, t: str) -> str | None:
    """"Aug 22" -> "1997-08-22": no ano civil, o ano da temporada; em 1995/96 e 1996/97, de julho em diante o ano de
    início. "Aug 9,10" e as datas com "?" ficam sem data (a RSSSF dá os dias da rodada, não o do jogo)."""
    m = re.match(r"^\s*([A-Z][a-z]{2}) (\d{1,2})\s*$", txt or "")
    if not m or m.group(1) not in MESES:
        return None
    mes = MESES[m.group(1)]
    ano = (ano_inicio(t) if mes >= 7 else ano_inicio(t) + 1) if "/" in t else ano_inicio(t)
    try:
        return date(ano, mes, int(m.group(2))).isoformat()
    except ValueError:
        return None


def rodadas_rsssf(t: str) -> list[dict]:
    """Os jogos da liga, rodada a rodada, na página da temporada da RSSSF: "Round 3 [Mar 17]" ou "Round 1" seguido de
    "[Aug 7]", e "Tsement   1-1 Yerevan   [Sh.Sarikyan 39 - V.Avetisyan 30]" (os autores dos gols, entre colchetes, ficam
    de fora; os da linha de baixo, recuados, também); "Dvin awd Zvartnots [awarded 0-3]"; "(annulled)" no fim da linha é
    nota. A seção ("First Stage", "Championship group", "Relegation Group") separa as fases."""
    pg = pagina_rsssf(t)
    if not pg:
        return []
    if t in _RODADAS_RS:
        return [dict(r) for r in _RODADAS_RS[t]]
    # (revisão de 26/12/2026: o colchete da data pelo leitor comum, intervalos.py: o dia, o dia com "?" (D-246: fica, com a
    # nota), o intervalo e as alternativas (D-228: sem data, com a nota "data entre ..."); antes, o intervalo ficava sem data
    # e sem nota, e o colchete de intervalo numa linha sozinha não trocava a data dos jogos de baixo)
    civil = "/" not in t

    def iv_de(txt: str | None) -> dict | None:
        return intervalos.ler(f"[{txt}]", ano_inicio(t), ano_civil=civil) if txt else None
    res, secao, na_liga, rodada, data, iv_cur = [], "", True, None, None, None
    for l in pg[0].split("\n"):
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
            rodada, data, iv_cur = int(m.group(1)), _data_rs(m.group(2), t), iv_de(m.group(2))
            na_liga = True
            continue
        # "[Aug 7]", "[Aug 7,8]": a data dos jogos de baixo (também com o resto da linha de autores do jogo de cima depois:
        # 1999, "[Oct 24]                 Mkrian 77]")
        m = re.match(r"^\[([^\[\]]{3,40})\]", st)
        if m and not l[0].isspace() and iv_de(m.group(1)):
            data, iv_cur = _data_rs(m.group(1), t), iv_de(m.group(1))
            continue
        if l[0].isspace() and res and na_liga and rodada is not None and st.startswith("["):
            # a nota na linha recuada de baixo, a dos autores (2024/25: "   [Technical result. Original score (1-2)
            # canceled: ..."): vai para o jogo de cima (revisão de 26/12/2026, ARM1-006)
            n_ = [n.strip() for n in re.findall(r"\[([^\]]*)\]?", st) if not iv_de(n) and NOTA_RS.search(n)]
            if n_ and res[-1]["rodada"] == rodada:
                res[-1]["nota"] = "; ".join(x for x in (res[-1]["nota"], *n_) if x)
            continue
        if l[0].isspace() or not na_liga or rodada is None:
            continue
        if re.match(r"^\d+\.", st):   # (linha de tabela: " 1.Shirak   32 23 ...")
            continue
        notas_par = re.findall(r"\(([^()]*)\)\s*$", l)
        l = re.sub(r"\s*\([^()]*\)\s*$", "", l)
        # W.O.: "Dvin      awd Zvartnots [awarded 0-3]"
        w_, aw_ = re.match(r"^(\S.*?)\s+awd\s+(.*)$", l), re.search(r"award\w*\s+(\d+)-(\d+)", l)
        if w_ and aw_:
            l = f"{w_.group(1)}  {aw_.group(1)}-{aw_.group(2)} {w_.group(2)}"
        m = re.match(r"^(\S.*?)\s+(\d+)\s*-\s*(\d+)\s+([^\[]*?)\s*(\[.*)?$", l)
        # (1996/97 e 1997: "Pyunik - Shirak 1-0 [awarded]", o placar depois dos dois clubes)
        m2 = re.match(r"^(\S.*?)\s+-\s+(\S.*?)\s+(\d+)-(\d+)\s*(\[.*)?$", l)
        if m2 and (not m or re.search(r"\s-\s", m.group(1))):
            a_, gm_, gv_, b_, resto = m2.group(1), m2.group(3), m2.group(4), m2.group(2), m2.group(5)
        elif m:
            a_, gm_, gv_, b_, resto = m.groups()
        else:
            continue
        notas = re.findall(r"\[([^\]]*)\]?", resto or "")
        iv_j = next((iv_de(n) for n in notas if iv_de(n)), None) or iv_cur   # (o colchete da linha, senão o da rodada)
        d_jogo, nota_d = intervalos.decidir(iv_j)
        texto_n = [n.strip() for n in notas if not iv_de(n) and NOTA_RS.search(n)] + notas_par
        res.append({"secao": secao, "rodada": rodada, "data": d_jogo, "nota_data": nota_d, "iv": iv_j, "a": a_.strip(),
                    "b": b_.strip(), "gm": int(gm_), "gv": int(gv_), "nota": "; ".join(texto_n) or None})
    _RODADAS_RS[t] = [dict(r) for r in res]
    return res


_RODADAS_RS: dict[str, list[dict]] = {}


def ano_perto(d_rs: str, d_ref: str) -> str:
    """A data da RSSSF no ano mais perto da data de referência (o ano da página sai da regra de julho, que erra a temporada
    longa de 2012/13, de março de 2012 a maio de 2013)."""
    cands = []
    for a in (int(d_ref[:4]) - 1, int(d_ref[:4]), int(d_ref[:4]) + 1):
        try:
            cands.append(f"{a}{d_rs[4:]}")
        except ValueError:
            pass
    validos = []
    for c in cands:
        try:
            validos.append((abs((date.fromisoformat(c) - date.fromisoformat(d_ref)).days), c))
        except ValueError:   # (29/02 fora de ano bissexto)
            pass
    return min(validos)[1] if validos else d_rs


def dias_entre(d1: str, d2: str) -> int:
    return abs((date.fromisoformat(d1) - date.fromisoformat(ano_perto(d2, d1))).days)


_TM: dict[str, list[dict]] | None = None


def calendario_tm(t: str) -> list[dict]:
    """O calendário do transfermarkt da temporada (data/coleta/arm-1/transfermarkt/calendario.csv, baixar.py tm), com data e
    placar, no formato do transfermarkt.calendario()."""
    global _TM
    if _TM is None:
        _TM = defaultdict(list)
        arq = DADOS / "transfermarkt" / "calendario.csv"
        if arq.exists():
            with open(arq, encoding="utf-8", newline="") as f:
                for x in csv.DictReader(f):
                    if x["data"]:
                        _TM[x["temporada"]].append({"id": x["id"], "data": x["data"], "m": x["mandante"], "v": x["visitante"],
                                                    "gm": int(x["gols_mandante"]), "gv": int(x["gols_visitante"])})
    return _TM.get(t, [])


def datas_duas_fontes(t: str, jogos: list[dict], cs: set, ocorr: list[str]) -> None:
    """Datas por duas fontes (revisão de 26/12/2026, item 5 do parecer; datas.py, ARM1-010): em jogo adiado ou fora do fim
    de semana o ogol dá a data da rodada; quando o transfermarkt e a RSSSF (a data própria do jogo, o colchete de um dia só,
    sem "?") concordam num outro dia, fica o delas, com a nota. Os jogos de cada fonte casam pelo par, pelo placar e pela data
    mais perto (até 60 dias; cada jogo de uma fonte num jogo só do ogol). Os nomes do transfermarkt casam pelos jogos da
    temporada (transfermarkt.votar_nomes). A hora do ogol, que é a do dia que ele dá, sai."""
    cal = calendario_tm(t)
    rs = [r for r in rodadas_rsssf(t) if r["iv"] and r["iv"]["tipo"] == "dia" and not r["iv"]["incerto"]]
    js = [j for j in jogos if j.get("ogol") and j["data"] and j["gm"] is not None and j["fonte"] != "Wikipédia (ficha)"]
    if not js or not (cal or rs):
        return
    nomes = {n: k for n, (k, _) in transfermarkt.votar_nomes(cal, js).items()} if cal else {}
    fontes = {"tm": [(nomes.get(x["m"]), nomes.get(x["v"]), x["gm"], x["gv"], x["data"]) for x in cal],
              "rsssf": [(next(iter(a)) if len(a) == 1 else None, next(iter(b)) if len(b) == 1 else None, r["gm"], r["gv"],
                         r["data"]) for r in rs for a, b in [(nome_rs_curto(r["a"], cs, t), nome_rs_curto(r["b"], cs, t))]]}
    dia = {f: {} for f in fontes}
    for f, lista in fontes.items():
        pares = sorted(((dias_entre(j["data"], d), i, k) for i, j in enumerate(js) for k, (m, v, gm, gv, d) in enumerate(lista)
                        if (m, v, gm, gv) == (j["m"], j["v"], j["gm"], j["gv"]) and dias_entre(j["data"], d) <= 60))
        usados_j, usados_k = set(), set()
        for _, i, k in pares:
            if i in usados_j or k in usados_k:
                continue
            usados_j.add(i)
            usados_k.add(k)
            dia[f][i] = ano_perto(lista[k][4], js[i]["data"])
    mudou = []
    for i, j in enumerate(js):
        d, quem, nota = datas.data_por_fontes({"ogol": j["data"], "tm": dia["tm"].get(i), "rsssf": dia["rsssf"].get(i)})
        if d != j["data"]:
            mudou.append(f"{j['m']} x {j['v']}: {d} ({nota})")
            j["data_ogol_rodada"], j["data"], j["hora"] = j["data"], d, None
            j["obs"] = "; ".join(x for x in (j["obs"], nota) if x)
    n_tm, n_rs = len(dia["tm"]), len(dia["rsssf"])
    ocorr.append(f"datas por duas fontes (datas.py): {n_tm} jogos do ogol casados com o transfermarkt e {n_rs} com a data da "
                 f"RSSSF; {len(mudou)} com outro dia nas duas" + (": " + "; ".join(mudou[:12]) +
                                                                (f"; e mais {len(mudou) - 12}" if len(mudou) > 12 else "")
                                                                if mudou else ""))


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
    """(Sem uso no arm-1: as datas do ogol ficam; as da RSSSF só entram nos jogos da matriz, em casar_rsssf.)"""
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
        j["rodada"] = r["rodada"]
        if not j["data"] and r["data"]:
            j["data"] = r["data"]
        if not j["data"] and r.get("nota_data"):   # (D-228: o intervalo, sem data; D-246: o dia com "?", com a nota)
            j["obs"] = "; ".join(x for x in (j["obs"], r["nota_data"]) if x)
        elif j["data"] == r["data"] and r.get("nota_data"):
            j["obs"] = "; ".join(x for x in (j["obs"], r["nota_data"]) if x)
        j["fonte"] = "Wikipédia (matriz) + RSSSF"
        if r["nota"] and (re.search(r"(?i)award", r["nota"]) or (fora_de_campo.ler(r["nota"]) or {}).get("tipo") == "awd"):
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
    return bool(re.search(r"(?i)first division|birinci|promotion|qualification|relegation play-?offs?\b",
                          " / ".join(tb["caminho"] or [])))


def nota_fora_de_campo(nota: str | None, j: dict, ocorr: list[str] | None = None,
                       fonte: str = "nota da matriz da Wikipédia") -> str | None:
    """A nota do jogo pelo leitor comum (fora_de_campo.ler; revisão de 26/12/2026, ARM1-006): "Match awarded.", "Walkover.",
    "[[Walkover|3–0]]", "technical result"... ficavam só na observação, sem a marca. Com o W.O., o jogo leva "awd" e a
    observação padrão (os gols são os da célula, que as tabelas contam; a decisão continua com as tabelas). Devolve o tipo
    ("awd", ou "derrota_dois", "anulado", "interrompido", que vão às ocorrências para decidir à mão) ou None."""
    r = fora_de_campo.ler(nota)
    if not r:
        return None
    if r["tipo"] != "awd":
        if ocorr is not None:
            ocorr.append(f"{j['m']} x {j['v']}: nota de {r['tipo']} ({fonte}: \"{nota}\"), sem mudança: confira")
        return r["tipo"]
    gm, gv = j.get("gm"), j.get("gv")
    venc = None if gm is None or gm == gv else j["m"] if gm > gv else j["v"]
    j["especial"] = "awd"
    j["obs"] = "; ".join(x for x in (j.get("obs") if not (j.get("obs") or "").startswith(fonte) else None,
                                     fora_de_campo.observacao(r, f"{fonte}: \"{nota}\"", venc)) if x)
    return "awd"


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
            if not j["wo"] and nota and not j.get("troca"):   # (ARM1-006: "Match awarded." sem a marca)
                nota_fora_de_campo(nota, js[-1], ocorr)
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
FASES_WIKI = [("group 1", ("Primeira fase", "1")), ("group 2", ("Primeira fase", "2")),
              ("7-10 group", ("Grupo intermediário", None)),
              ("championship", ("Grupo do título", None)), ("relegation", ("Grupo de rebaixamento", None)),
              ("first stage", ("Fase regular", None)), ("first round", ("Fase regular", None)),
              ("regular season", ("Fase regular", None))]
FASE_NACIONAL: dict[str, list[tuple]] = {}
# link da Wikipédia que, numa temporada, aponta para outro cadastro: (temporada, chave do link) -> chave certa
LINK_TEMPORADA: dict[tuple, str] = {}
# clubes com os jogos trocados na matriz da Wikipédia: temporada -> [(trecho do título da seção, clube, clube, prova)]
TROCA_MATRIZ: dict[str, list[tuple]] = {}
# placar da matriz que não fecha com as tabelas e que uma 3ª fonte resolve: (temporada, mandante, visitante, gols, gols) ->
# (gols, gols, fonte)
CORRIGE_MATRIZ: dict[tuple, tuple] = {
    ("1994", "Erebuni-Homenmen", "BMA-Arai Echmiadzin", 14, 1): (4, 1, "a matriz da RSSSF (arme94.html: ASS-SKIF 4:1 "
                                                                      "SKA-Arai), que fecha com as tabelas"),
    # ARM1-011 (revisão de 26/12/2026): 2 fontes contra 1, e o 5-0 fecha as tabelas publicadas dos grupos finais (que somam
    # a 1ª fase: Ararat 40-40, Aragats 10-68); a tabela da 1ª fase não fecha em nenhuma fonte (a RSSSF dá rodadas "without
    # goals")
    ("1998", "Ararat Yerevan", "Aragats Gyumri", 3, 0): (5, 0, "a RSSSF (arme98.html, 11ª rodada: Ararat 5-0 Shirak-2) e a "
                                                              "matriz da Wikipédia ru (5:0), que fecham com as tabelas "
                                                              "publicadas do grupo do título e do de rebaixamento"),
}
USADOS_MATRIZ: set = set()
DATAS_FINAL: dict[str, tuple] = {}
# clube com os resultados anulados, nos anos da matriz (antes do ogol): temporada -> (clube, motivo e fonte). A matriz da
# Wikipédia não tem os jogos dele: entram os da RSSSF, sem placar (n/p), com o de campo na observação
ANULADOS_CLUBE: dict[str, tuple] = {
    "1999": ("Lernayin Artsakh", "o Karabakh Stepanakert foi excluído por problemas financeiros e os resultados dele foram "
                                 "anulados, porque jogou menos da metade dos jogos (RSSSF, arme99.html: \"Karabakh "
                                 "(Stepanakert) were expelled for financial problems, their results were annulled\"; "
                                 "Wikipédia: \"expelled during the season due to financial trouble\")"),
    "2001": ("Kilikia", "o Kilikia foi expulso depois de 1 jogo, por não pagar a taxa de inscrição e se recusar a jogar duas "
                        "vezes, e o resultado foi anulado (RSSSF, arme01.html: \"Kilikia did not play entrance fee and refused "
                        "to play twice, leading to their expulsion\"; Wikipédia: \"expelled after playing a one match\")"),
}
VAGA_VENDIDA: dict[str, tuple] = {}
# temporadas do ogol com fases que ele não separa: a base é a matriz da Wikipédia, com as datas do ogol
MATRIZ_COM_DATAS_OGOL: set = set(GRUPOS)
# (1992: os grupos finais levam só os jogos da 1ª fase entre os clubes do mesmo grupo final, "teams carried head-to-head
# group records with them", RSSSF)
LEVA_SO_DO_GRUPO: set = {"1992", ("2005", "Grupo do título")}   # (2005: "top 6 keep head-to-head results only")
# a classificação final com os números das tabelas publicadas da última fase (D-74): 1992 e 2005, em que os grupos finais
# levam só os jogos da 1ª fase entre os clubes do grupo (os outros jogos da 1ª fase ficam fora da tabela final); 1998 e
# 1995, em que os jogos da matriz não fecham com as tabelas publicadas (a Wikipédia e a RSSSF de acordo entre si)
ULTIMA_FASE: dict[str, tuple] = {"1992": ("Grupo do título", "Grupo de rebaixamento"),
                                 "2005": ("Grupo do título", "Grupo de rebaixamento"),
                                 "1998": ("Grupo do título", "Grupo de rebaixamento"),
                                 "1995": ("Primeira fase",)}
# ajuste positivo da tabela que é bônus, não punição: temporada -> o que é
BONUS: dict[str, str] = {}
# a ordem da tabela da en diferente da da RSSSF (conferência; a revisão de 25/12/2026 conferiu as 35 com a Wikipédia ru)
ORDEM_DIVERGE: list[tuple] = []
# tabela de uma fase que é a de partida, não a final: (temporada, trecho do título da seção). 2005: o grupo do título com
# os jogos da 1ª fase entre os seis ("The qualified teams only keep their head-to-head results ... resulting in the following
# table"); a final é a "Final classification"
TABELAS_FORA = {("2005", "Championship round league table")}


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
                if not j["wo"] and j["nota"] and not j.get("troca"):   # (ARM1-006: "Match awarded." sem a marca)
                    nota_fora_de_campo(j["nota"], js[-1], ocorr)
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
IA_IB: set = set()   # (sem uso no arm-1: o formato IA/IB da srb-1)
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
ANULADOS_OGOL: dict[str, tuple[str, str]] = {
    "2020/21": ("Gandzasar Kapan", "o Gandzasar desistiu em 03/11/2020, por causa da guerra de Nagorno-Karabakh, e todos os "
                                   "resultados dele foram anulados (RSSSF, arme2021.html: \"Gandzasar withdrew on Nov 3; all "
                                   "their results were annulled\"; Wikipédia: \"Gandzasar were excluded from the league\")"),
    "2021/22": ("Sevan", "o Sevan foi excluído em 01/12/2021, depois de dois W.O. seguidos, e todos os resultados dele foram "
                         "anulados (RSSSF, arme2022.html: \"Sevan excluded after two successive no-shows; all results "
                         "annulled\"; Wikipédia: \"Sevan was expelled from the league on 1 December 2021\")"),
}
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
    elif w.get("nota") and (FORA_DE_CAMPO.search(w["nota"]) or
                            (fora_de_campo.ler(w["nota"]) or {}).get("tipo") == "awd"):   # (ARM1-006)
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


# ------------------------------------------------------------------ artilheiros
def artilheiros(ocorr) -> list[dict]:
    """armetops.html (RSSSF), em colunas: "1992    Yaghmuryan              (Ararat Yerevan)       38"; os empates nas linhas
    seguintes, sem a temporada; "1995    ---" (sem artilheiro); por dois clubes ("Ararat Yerevan/Pyunik"), o primeiro."""
    txt = texto_rsssf(DADOS / "rsssf" / "armetops.html")
    txt = txt[:txt.find("NB:")]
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
        um = re.split(r"\s*/\s*", clube_txt)[0]
        if um != clube_txt:
            ocorr[t].append(f"artilheiro por dois clubes na temporada ({clube_txt}): fica o primeiro, {um}")
        c = CLUBE_ARTILHEIRO.get((t, um)) or nome_rs_1(um, t)
        if c is None:
            ocorr[t].append(f"artilheiro com o clube sem cadastro na lista da RSSSF: {jogador} ({clube_txt})")
        fonte = "RSSSF (tablesa/armetops.html)"
        if (t, jogador) in CORRIGE_ARTILHEIRO:   # (ARM1-007)
            jogador, motivo = CORRIGE_ARTILHEIRO[(t, jogador)]
            fonte += f"; nome: {motivo}"
            ocorr[t].append(f"artilheiro {jogador}: {motivo}")
        res.append({"temporada": t, "jogador": ARTILHEIROS_NOME.get(jogador, jogador),
                    "clube": clubes.exibicao(c) if c else None, "gols": int(m.group(4)), "fonte": fonte})
    return res


# artilheiro com o nome trocado na lista da RSSSF: (temporada, nome na lista) -> (nome certo, motivo e fontes). A D-75 vale
# para o nome também: duas fontes que se conferem (revisão de 26/12/2026)
_ARA = ("Ara Hakobyan (nascido em 1980), não o irmão Aram: a Wikipédia ru da temporada (\"Ара Акопян\") e o artigo en de Ara "
        "Hakobyan (clubes Dvin, Tsement/Araks e Banants; \"Armenian Premier League Record For Most Goals Scored in a Season: 45 "
        "goals (2003)\"); a RSSSF escreve \"Aram\" (ARM1-007)")
CORRIGE_ARTILHEIRO: dict[tuple, tuple[str, str]] = {
    ("1998", "Aram Hakobyan"): ("Ara Hakobyan", _ARA), ("2000", "Aram Hakobyan"): ("Ara Hakobyan", _ARA),
    ("2003", "Aram Hakobyan"): ("Ara Hakobyan", _ARA),
}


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
    # quem estava na liga, para a D-18 (revisão de 26/12/2026, item 1 do parecer): as linhas das tabelas, menos a do clube que
    # desistiu ANTES de começar (a linha zerada "Withdrew"/"Expelled": o Van Yerevan em 1997, o Kotayk em 1998 e 2006, o FK
    # Yerevan e o Erebuni em 2000, o Ararat, o Lernayin Artsakh e o Zvartnots-AAL em 2003), que hoje contava como presente;
    # o excluído no meio da temporada, com os resultados anulados, conta como presente (BEL1-001)
    presentes_de = {t: {x["clube"] for tb in w["tbs"] if not fora_do_campeonato(tb) for x in tb["times"]
                        if x["ativo"] or x["clube"] in (ANULADOS_CLUBE.get(t, ("",))[0], ANULADOS_OGOL.get(t, ("",))[0])}
                    for t, w in wikis.items()}
    ogol = {t: carregar_ogol(t) for t in LIGA + [PROXIMA]
            if t >= OGOL_DESDE and (DADOS / "ogol" / f"arm1_{t.replace('/', '-')}.json").exists()}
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
        presentes_de[PROXIMA] = clubes_de[PROXIMA]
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
        if MEIA_NOITE_OGOL.get(t):   # (PE-T1: hora_ogol)
            js_ = MEIA_NOITE_OGOL[t]
            ocorr[t].append(f"{len(js_)} jogo{'s' if len(js_) > 1 else ''} do ogol com a hora que ele põe quando não a tem "
                            f"(a meia-noite da Europa vista de Brasília, ou uma hora que passa da meia-noite na hora local), "
                            f"sem hora: " + "; ".join(js_[:5]) + (f"; e mais {len(js_) - 5}" if len(js_) > 5 else ""))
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
                    # (ARM1-006: o leitor comum, fora_de_campo.ler, pega também "technical", "w/o", "[[Walkover|...]]")
                    if not (w["nota"] and (re.search(r"(?i)awarded|walk ?over|forfeit", w["nota"]) or
                                           (fora_de_campo.ler(w["nota"]) or {}).get("tipo") == "awd")):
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
            for par in sorted({frozenset((j["m"], j["v"])) for j in jogos if j["fonte"] == "ogol"}, key=sorted):   # (ordem fixa)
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
            for r in awd_rsssf(t):
                a, b, nota = nome_rs_curto(r["a"], cs_rs, t), nome_rs_curto(r["b"], cs_rs, t), r["nota"]
                cand = [j for j in jogos if j["m"] in a and j["v"] in b and j.get("ogol")]
                if len(cand) > 1:   # (o placar da RSSSF; depois, a data mais perto)
                    cand = [j for j in cand if (j["gm"], j["gv"]) == (r["gm"], r["gv"])] or cand
                if len(cand) > 1 and r["data"]:
                    perto = sorted((j for j in cand if j["data"]), key=lambda j: dias_entre(j["data"], r["data"]))
                    cand = perto[:1] or cand
                if cand and all(j["especial"] for j in cand):   # (já marcados: o "DA" do ogol, os DECIDIDOS)
                    continue
                if len(cand) != 1:
                    ocorr[t].append(f"nota de W.O. da RSSSF sem um jogo do ogol: {r['a']} {r['gm']}-{r['gv']} {r['b']} "
                                    f"(rodada {r['rodada']}) [{nota}]")
                    continue
                j = cand[0]
                if not j["especial"] and (j["gm"], j["gv"]) == (r["gm"], r["gv"]):
                    venc = None if j["gm"] == j["gv"] else j["m"] if j["gm"] > j["gv"] else j["v"]
                    j["especial"] = "awd"
                    j["obs"] = "; ".join(x for x in (j["obs"], fora_de_campo.observacao(
                        fora_de_campo.ler(nota), f"RSSSF, {r['rodada']}ª rodada: \"{nota.split(':')[0].strip()}\"", venc))
                        if x)
                    ocorr[t].append(f"{j['m']} {j['gm']}-{j['gv']} {j['v']} ({j['data']}): W.O. pela nota da RSSSF "
                                    f"(\"{nota.split(':')[0].strip()}\"), que o ogol e a matriz não marcavam")
                elif not j["especial"]:
                    ocorr[t].append(f"nota de W.O. da RSSSF com outro placar: {j['m']} {j['gm']}-{j['gv']} {j['v']} "
                                    f"({j['data']}); RSSSF {r['gm']}-{r['gv']} [{nota}]")
            datas_duas_fontes(t, jogos, cs_rs | ({ANULADOS_OGOL[t][0]} if t in ANULADOS_OGOL else set()), ocorr[t])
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
            if e["rs"]:   # (item 2 do parecer de 26/12/2026: a ordem da en contra a da RSSSF, pelo ordem.ordem_oficial)
                o_rs = [x["clube"] for x in sorted(e["rs"], key=lambda x: x["posicao"])]
                if set(o_rs) == set(ordem_tb) and o_rs != ordem_tb:
                    oo = ordem_m.ordem_oficial(ordem_tb, o_rs)
                    ocorr[t].append(f"ordem{rot} da RSSSF diferente da Wikipédia en ({oo['nota']}): fica a en; a RSSSF dá "
                                    + ", ".join(f"{i + 1}º {c}" for i, c in enumerate(o_rs) if ordem_tb[i] != c))
                    ORDEM_DIVERGE.append((t, rot, oo))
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
        fin_ = sorted((j for j in jogos if j["fase"] in ("Desempate", "Desempate da final") and j["gm"] is not None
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
        nota_queda: dict[str, str] = {}   # (D-18 d: "rebaixado em campo, readmitido: ...")
        if prox not in clubes_de:   # a temporada seguinte ainda não tem jogos (2027): a marca da Wikipédia
            rebaixados = {x["clube"] for e in etapas for x in e["tb"]["ativos"]
                          if caiu_marca(x)}
            rebaixados |= REBAIXADOS_SEM_SEGUINTE.get(t, (set(), ""))[0]
            for c in sorted(rebaixados):
                if (t, c) in NAO_REBAIXADOS:
                    rebaixados.discard(c)
                    ocorr[t].append(f"{c} marcado como rebaixado na Wikipédia, mas não caiu: {NAO_REBAIXADOS[(t, c)]}")
        else:
            # D-18 (revisão de 26/12/2026, item 1 do parecer): só a zona de queda é rebaixamento (rebaixados.situacao_queda).
            # A zona: a marca "R" da Wikipédia en (na 1ª fase dos anos com grupos, "R" é a vaga no grupo de rebaixamento:
            # aí só os grupos contam) e a ZONA_EXTRA (a linha da RSSSF onde a en não marca). Fora da zona, quem saiu da liga
            # não caiu (NAO_REBAIXADOS, com o motivo); na zona e na temporada seguinte, "rebaixado em campo, readmitido"
            # (READMITIDOS, com o motivo)
            da_liga_t = {x["clube"] for e in etapas for x in e["tb"]["ativos"]}   # (os da fase nacional não eram da liga)
            com_grupo = [e for e in etapas if e["fase"].startswith("Grupo")] or etapas
            marca_w = {x["clube"] for e in com_grupo for x in e["tb"]["ativos"] if caiu_marca(x)}
            ordem_liga = [c for c in ordem if c in da_liga_t]
            extra = ZONA_EXTRA.get(t, set())
            zona = marca_w | (set(ordem_liga[-extra:]) if isinstance(extra, int) else set(extra))
            sit = rebaixados_m.situacao_queda(
                ordem_liga, zona, presentes_de[prox],
                nao_rebaixados={c: m for (t_, c), m in NAO_REBAIXADOS.items() if t_ == t},
                readmitidos={c: m for (t_, c), m in READMITIDOS.items() if t_ == t})
            rebaixados = {c for c, s in sit.items() if s["rebaixado"]}
            for c, s in sit.items():
                if (t, c) in NAO_REBAIXADOS:
                    if c not in presentes_de[prox]:
                        ocorr[t].append(f"{c} não está na temporada seguinte, mas não caiu: {NAO_REBAIXADOS[(t, c)]}")
                elif s["nota"]:
                    nota_queda[c] = s["nota"]
                    ocorr[t].append(f"{c}: {s['nota']}")
                if s["ocorrencia"]:
                    ocorr[t].append(f"D-18: {s['ocorrencia']}")
            if marca_w and marca_w - rebaixados - set(nota_queda) - {c for (t_, c) in NAO_REBAIXADOS if t_ == t}:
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
            if c in nota_queda:   # (D-18 d)
                obs.append(nota_queda[c])
            if (t, c) in NOTA_LINHA:
                obs.append(NOTA_LINHA[(t, c)])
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
                hora = fuso.hora_local(x["data"], x["hora"], "football-data", SLUG)
            elif not hora and e:
                local = e["utc"].astimezone(LOCAL)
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
            "formato": est["formato"] + (f"; {INTERROMPIDA_TEXTO[t]}" if t in INTERROMPIDA else ""),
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

    EPOCAS.update(nomes_de_epoca(wikis))
    for x in tab["classificacao_final"]:   # quem só está nas tabelas (a seleção de 1953, sem jogos): o nome da Wikipédia
        if x["clube"] not in nomes:
            nomes[x["clube"]][f"wikipedia:{x['clube']}"].add(x["temporada"])
    if set(CORRIGE_MATRIZ) - USADOS_MATRIZ:
        raise SystemExit(f"correção de placar da matriz sem o jogo: {sorted(set(CORRIGE_MATRIZ) - USADOS_MATRIZ)}")
    for c, (cidade, pais) in sorted(clubes.CLUBES.items()):
        if c in nomes:
            tab["clubes"].append({"clube": clubes.exibicao(c), "regiao": None, "cidade": cidade, "pais": pais,
                                  "nomes_fonte": "|".join([f"{k}:{faixa(v)}" for k, v in sorted(nomes[c].items())]
                                                          + [f"epoca:{n}:{a}-{b}" if a != b else f"epoca:{n}:{a}"
                                                             for n, a, b in EPOCAS.get(clubes.exibicao(c), [])])})
    tab["paises"] = [{"codigo": "ARM", "nome": "Armênia", "confederacao": "UEFA"}]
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


def nomes_de_epoca(wikis: dict) -> dict[str, list[tuple[str, str, str]]]:
    """Nomes de época (D-03; revisão de 26/12/2026, ARM1-012, item 6 do parecer): o nome com que o clube aparece na maior
    tabela da Wikipédia (en) de cada temporada, pelo leitor comum (epocas.epocas: o nome com uma palavra nova, fora da chave
    e da cidade de hoje, ou sem a palavra principal da chave). Duas faixas seguidas com o mesmo nome, com e sem a cidade de
    hoje ("Dinamo-2000" em 2001 e "Dinamo-2000 Yerevan" em 2002 e 2003), viram uma (o nome mais usado)."""
    nt: dict[str, dict[str, str]] = defaultdict(dict)
    for t in LIGA:
        W = wikis[t]
        for tb in sorted(tabelas_liga(W) or W["tbs"], key=lambda tb: -len(tb["ativos"])):
            for x in tb["ativos"]:
                if not x["clube"].startswith("?"):
                    nt[x["clube"]].setdefault(t, x["nome"])
    res = epocas.epocas(nt, exibicao=clubes.exibicao, cidades=lambda c: [clubes.CLUBES[c][0]], ordem=TEMPORADAS_ORDEM.get)
    for ex, fx in res.items():
        cidade = _normal(clubes.CLUBES.get(ex, [""])[0] or "")
        juntas = []
        for n, a, b in fx:
            if juntas and cidade and (_normal(n).replace(cidade, "").strip() == _normal(juntas[-1][0]).replace(cidade, "").strip()):
                n0, a0, b0 = juntas[-1]
                # (o nome que cobre mais temporadas da faixa)
                ts = [t for t in LIGA if TEMPORADAS_ORDEM[a0] <= TEMPORADAS_ORDEM[t] <= TEMPORADAS_ORDEM[b]]
                cont = Counter(nt[ex].get(t) for t in ts if nt[ex].get(t) in (n0, n))
                juntas[-1] = (cont.most_common(1)[0][0] if cont else n0, a0, b)
            else:
                juntas.append((n, a, b))
        res[ex] = juntas
    return res


def obs_clubes() -> None:
    """A coluna `observacao` do clubes.csv (o carregador a lê; o pacote.py comum não a grava): os clubes de Nagorno-Karabakh,
    com o país ARM (escopo aprovado em 22/12/2026)."""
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
    out = [
        "# Campeonato Armênio — coleta de dados", "",
        "Gerado por `python coleta/arm-1/importar.py`. Pacote em `data/coleta/arm-1/pacote/`.", "",
        f"**Edições:** {len(linhas)}, de 1992 a 2025/26: a liga da Armênia independente (a Liga Premier desde 1999). Os 34 "
        "títulos e a primavera de transição de 1995 (dois grupos de 6, sem campeão, como o 2021/22 do ukr-1). Ano civil de "
        "1992 a 1995, outono-primavera em 1995/96 e 1996/97, o outono de transição de 1997, ano civil de 1998 a 2011, a "
        "temporada longa de 2012/13 (março de 2012 a maio de 2013) e outono-primavera desde 2013/14. 1992 com dois campeões "
        "(Shirak e Homenetmen, hoje Pyunik; coluna `co_campeao`, D-07). Ficam de fora a liga da RSS da Armênia (1936 a 1991), "
        "as barragens com a 2ª divisão e 2026/27 (escopo A, Guilherme, 22/12/2026).", "",
        f"**Total:** {jogos} jogos ({com_data} com data, {com_rodada} com rodada), {gols} gols, {len(tab['clubes'])} clubes. "
        "Sem a ESPN e sem o football-data (não têm a liga armênia): sem autores dos gols nem cartões.", "",
        "**Fontes:**",
        "- ogol (zerozero, \"liga-armenia\"): base dos jogos desde 2007, com data, hora (convertida do horário de "
        "Brasília para a hora local) e rodada (as edições de 1993 a 2006 "
        "vêm vazias, e 1992 não está no seletor); calendários em `data/cache/ogol-arm-1/`. A página da competição não traz "
        "o seletor de edições: o baixador usa a de uma edição;",
        "- Wikipédia (en): a matriz de resultados (base dos jogos de 1992 a 2006, sem datas; depois, conferência jogo a "
        "jogo) e as tabelas (ordem oficial, punições, notas); em 2005, os dois jogos do grupo de rebaixamento vêm de "
        "\"OneLegResult\"; o jogo-desempate de 2008, da ficha \"Decision game\";",
        "- RSSSF: a página de cada temporada (tablesa/arme92.html a arme09.html, arme95/arme96/arme97/arme97b para 1995 a "
        "1997, arme2010.html a arme2026.html): as tabelas e, de 1996/97 a 2006, os jogos rodada a rodada (a rodada e a data "
        "dos jogos da matriz, e o 3º placar quando a matriz não fecha com as tabelas: `casar_rsssf`); desde 2007, voto na "
        "conferência do ogol; os jogos anulados (1999, 2001, 2020/21, 2021/22) com o placar de campo; a lista de campeões "
        "(armechamp.html) e a de artilheiros (armetops.html); as notas de W.O. das rodadas (\"awarded\", \"Technical "
        "result\") marcam \"awd\" também na era do ogol (`awd_rsssf`);",
        "- transfermarkt (revisão de 26/12/2026): o calendário de 2007 a 2025/26 (`data/coleta/arm-1/transfermarkt/"
        "calendario.csv`, `baixar.py tm`), para as datas por duas fontes: quando o transfermarkt e a RSSSF (a data de um dia "
        "só da rodada ou da linha) concordam num dia diferente do ogol, fica o delas, com a nota (datas.py, "
        "`datas_duas_fontes`); a data do jogo adiado de 2011 (ARM1-009); o W.O. de 2011 (ARM1-005);",
        "- Wikipédia ru (revisão de 26/12/2026, 3ª fonte, sem leitor no importador: as páginas que a revisão baixou em "
        "`data/cache/revisao/ARM1/`): os nomes dos artilheiros de 1998, 2000 e 2003 (ARM1-007), o 5-0 de 1998 (ARM1-011), a "
        "ordem de 2020/21 e os motivos das readmissões de 2010, 2024/25 e 2025/26.", "",
        "**Regras:** cada tabela publicada (Wikipédia e RSSSF, casadas pelo nome e pelos números) é comparada com a tabela "
        "calculada dos jogos. Placar do ogol diferente da matriz da Wikipédia: as trocas pela matriz só ficam quando "
        "melhoram a conferência da temporada inteira (trava do isr-1). Placar da matriz diferente da RSSSF (anos sem ogol): "
        "fica a RSSSF só quando fecha melhor com as tabelas. Rebaixado (D-18; revisão de 26/12/2026): só a zona de queda (a "
        "marca \"R\" da Wikipédia en e, onde ela não marca, a linha da RSSSF: `ZONA_EXTRA`), pelo `rebaixados.situacao_queda` "
        "comum; quem saiu da liga fora da zona não caiu (`NAO_REBAIXADOS`, com o motivo: fusão, desistência, dissolução, "
        "exclusão; a linha zerada \"Withdrew\" da temporada seguinte não conta como presença); quem estava na zona e jogou a "
        "seguinte fica sem a marca, com a nota \"rebaixado em campo, readmitido\" e o motivo (`READMITIDOS`). W.O. pela "
        "nota (revisão de 26/12/2026, ARM1-006): \"Match awarded.\" e as outras formas, pelo leitor comum "
        "`fora_de_campo.ler`, marcam \"awd\" (os gols do 3-0 ficam quando as tabelas os contam). Datas da RSSSF pelo leitor "
        "comum `intervalos.py`: o intervalo fica sem data, com a nota \"data entre ...\" (D-228), e o dia com \"?\" fica, com a "
        "nota \"data incerta\" (D-246). Nomes de época (D-03): os da maior tabela da Wikipédia de cada temporada, pelo "
        "`epocas.py` comum (`epoca:` no `nomes_fonte`). Artilheiros: a lista da RSSSF, com o nome corrigido onde duas "
        "fontes (Wikipédia ru e o artigo en do jogador) se conferem (`CORRIGE_ARTILHEIRO`, D-75). Clube com os "
        "resultados anulados: os jogos ficam sem placar (n/p), com o de campo na observação, e ele no fim da classificação, "
        "sem números. Pontos: 2 por vitória de 1992 a 1994, 3 desde 1995.", "",
        "**Formatos:** pontos corridos, quase sempre em quatro turnos (8 clubes, 28 rodadas). 1992: dois grupos de 12 e "
        "depois o grupo do título e o de rebaixamento (12 cada), que levam só os jogos da 1ª fase entre os clubes do grupo "
        "(a classificação final usa as tabelas publicadas dos grupos finais: `ULTIMA_FASE`). 1995: dois grupos de 6, sem "
        "campeão. 1998, 2005 e 2019/20: fase regular e depois o grupo do título e o de rebaixamento (em 2005, o grupo do "
        "título leva só o confronto direto da 1ª fase). 2008: Pyunik e Ararat empatados no 1º lugar, título decidido num "
        "jogo extra (19/11/2008, Pyunik 2-1, na prorrogação). 2012/13: 8 clubes em 42 rodadas.", "",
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
        "- Cadastro em `coleta/comum-europa/clubes_arm.py` (identidade 1, Guilherme, 22/12/2026): um clube por artigo da "
        "Wikipédia (em inglês), seguindo os redirecionamentos de 22/12/2026: o Banants com o Urartu, o Tsement com o Araks "
        "Ararat, o Artsakh de 2018/19 com o Noah, o Zvartnots Echmiadzin com o BMA-Arai. O Karabakh Stepanakert de 1999 liga "
        "ao Lernayin Artsakh (país ARM, com a observação de Nagorno-Karabakh na coluna `observacao` do clubes.csv).",
        "- D-235 (Guilherme, 26/12/2026; ARM1-001): o Pyunik é um clube só, o Homenetmen/Pyunik [I] (1992 a 1998) e o Pyunik "
        "[II] (desde 2001), como a federação e a Wikipédia en (16 títulos), com a nota no Pyunik e no Kilikia (a RSSSF e a "
        "Wikipédia ru dizem que o de 1992-1998 virou o Kilikia em 1999).",
        "- D-234 (Guilherme, 26/12/2026; ARM1-002, ARM1-003; D-29 a: refundação = outro clube): os dissolvidos e revividos "
        "ficam à parte, por temporada (`clubes_arm.por_temporada`), com a nota \"o clube atual se diz o mesmo\": Lori (1992 a "
        "2002) e Lori (2017); Impuls (1992 e 1993) e Impuls (2009); BKMA Yerevan (o CSKA de 1996/97) e BKMA Yerevan (2019); "
        "Araks Ararat (1993 a 2000) e Araks Ararat (2002); Kilikia (1992) à parte do Kilikia de 1999 a 2010.",
        "- Nas fontes sem link (ogol, RSSSF), o código do ogol e os padrões do cadastro (`OGOL`, `PADROES`); os nomes curtos "
        "das rodadas da RSSSF (\"Tsement\", \"Gyumri\", \"Gharabagh\") entre os clubes da temporada (`nome_rs_curto`), e os "
        "que só valem numa temporada em `RSSSF_APELIDOS_T` (o \"Ararat\" de 2004 e 2005 é o Lernagorts-Ararat, de Kapan; o "
        "\"Araks\" de 2001 é o Spartak Yerevan, que ficou com o lugar dele).",
        "- Os nomes de cada fonte, com as temporadas, estão em `nomes_fonte` do `clubes.csv`.", "",
        "## O que não deu para coletar", "",
        "- **Datas de 1992 a 1998:** o ogol não tem os jogos e a RSSSF só tem matrizes (1992 a 1995/96) ou rodadas sem o dia "
        "(1996/97 tem 4 datas; 1997 e 1998, nenhuma); de 1992 a 1995/96, nem as rodadas. O transfermarkt só tem a liga jogo "
        "a jogo desde 2007 (em 2007, 24 jogos).",
        "- **1995, 1997 a 1999 (ARM1-011):** a matriz da Wikipédia ru difere da en em 27 jogos; nos que a RSSSF tem, ela "
        "concorda com a en (fica a en: 1995, os 5; 1997, Ararat x Dvin, que a ru dá com o mando trocado), menos o Ararat 5-0 "
        "Aragats de 1998 (RSSSF e ru, que fecha os grupos finais: `CORRIGE_MATRIZ`). Em 1998 as três fontes trocam o mando de "
        "pares inteiros (Ararat x Pyunik, Araks x Dvin) e nenhuma dupla concorda nos dois jogos: fica a en; a tabela da 1ª "
        "fase de 1998 não fecha em nenhuma fonte (a RSSSF dá rodadas \"without goals\").",
        "- **2025/26:** a RSSSF dá BKMA 0-3 Urartu (20/03/2026) como \"Technical result. Originally 0-1\"; o ogol, a matriz "
        "e a tabela da Wikipédia en dão o 0-1, que fica (o vencedor é o mesmo).",
        "- **Autores dos gols e cartões:** a ESPN e o football-data não têm a liga; a RSSSF traz os autores em 2000, de 2002 "
        "a 2010 e desde 2022/23 (fonte possível para depois).",
    ]
    RELATORIO.parent.mkdir(parents=True, exist_ok=True)
    RELATORIO.write_text("\n".join(out) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
