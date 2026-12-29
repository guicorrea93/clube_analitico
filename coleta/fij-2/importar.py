"""2ª divisão de Fiji (fij-2): o 2º nível da liga dos distritos (Senior Division, Premier League (Second Level), Second
Division, NFL Premier Division, Premier Division Football League e, desde 2015, a Senior League: Galaxy, Vodafone,
Digicel, Extra). Grava o pacote em data/coleta/fij-2/pacote/ e o relatório em docs/coleta/fij-2.md.

Escopo aprovado pelo Guilherme em 23/12/2026 (a recomendação da pesquisa de 22/12, coleta/comum-oceania/
pesquisa-fase3-2026-12-22.md, seção "Fiji", inclusive as decisões menores):
- 26 edições, só os anos em que o 2º nível em si (zonas ou final) aparece numa fonte: 1985, 1986, 1998, 1999, 2003-2010 e
  2013-2026; ficam fora os 9 anos em que só se conhece quem jogou a repescagem (1982, 1984, 1991, 1993, 1994, 1996, 2001,
  2011, 2012) e os anos sem nada;
- as zonas (Norte, Oeste e Sul; Viti Levu Sul e Oeste e Vanua Levu; Viti Levu e Vanua Levu) são os grupos da 1ª fase; as
  finais de zona, o quadrangular/triangular e a final nacional são as fases seguintes; o campeão é o vencedor da final,
  mesmo quando não subiu (2013, Dreketi); 2021 = Tailevu Naitasiri (não houve final: Vanua Levu desistiu); 2018 = Nasinu
  (só se sabe que subiu); 2004 = Tailevu Naitasiri (ganhou o confronto no tribunal); 1999 = Nadroga (o Rewa, 2º, também
  subiu);
- a repescagem com o último da 1ª divisão fica fora, como na fij-1: só na observação da edição ("promovido" ou "perdeu a
  repescagem");
- fontes: RSSSF (as páginas da fij-1, data/coleta/fij-1/rsssf/), a plataforma de resultados da federação e da OFC
  (2019 Vanua Levu, 2020, 2025 e 2026, com data, hora e estádio; 2024 só para conferir e completar hora e estádio) e a
  Wikipédia (matriz de Viti Levu de 2019; vencedores das zonas desde 2014, para conferir o campeão);
- clubes: os distritos da fij-1 com o mesmo nome (clubes_fij.py) e 9 novos: Bua, Nadogo, Seaqaqa, Taveuni, Lami, Levuka,
  Nalawa, Vatukoula e Tailevu North (= Northland Tailevu; outro time, separado do Tailevu Naitasiri);
- fora: as seções "Senior/Premier Division" do Inter-District Championship (copa), a "Premier League Section" do Battle
  of the Giants (1999), a "Senior (2nd level) competition" do campeonato de clubes de 2005, o "Second Level Tournament" de
  2004 (torneio de pools), as ligas locais e distritais e a Division B de 1968.

Decisões desta coleta (sem recomendação na pesquisa): em 2003 a RSSSF escreve "Naitasiri" e "Tailevu" na zona Sul: são
o Tailevu Naitasiri (a mesma página o chama assim no jogo de 12/11; ele estava no 2º nível desde 1982, como diz a página
de 2004) e o Tailevu North (os dois Tailevu jogam a zona Sul em 1985, 1986 e 2007-2010); 2021, Dreketi x Nadogo ("possibly
cancelled due to irrelevance") entra como "n/p"; 2019, Dreketi x Bua sem placar na OFC entra como W.O. 3-0 (Wikipédia:
"3-0 (WO)"; fecha a tabela); 1998 (só os pontos) com 3 pontos por vitória, como a 1ª divisão.

Uso: python coleta/fij-2/importar.py
"""
from __future__ import annotations

import csv
import importlib.util
import json
import re
import sys
from collections import Counter, defaultdict
from dataclasses import dataclass, field
from pathlib import Path

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parent.parent
sys.path.insert(0, str(AQUI.parent / "comum-oceania"))
sys.path.insert(0, str(AQUI))
import plataforma  # noqa: E402
import rsssf_oce  # noqa: E402

_spec = importlib.util.spec_from_file_location("clubes_fij", RAIZ / "coleta" / "fij-1" / "clubes_fij.py")
clubes_fij = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(clubes_fij)

SLUG = "fij-2"
PASTA = RAIZ / "data" / "coleta" / SLUG
PACOTE = PASTA / "pacote"
RSSSF = RAIZ / "data" / "coleta" / "fij-1" / "rsssf"
RELATORIO = RAIZ / "docs" / "coleta" / f"{SLUG}.md"

P, UNICA, FF = "Primeira fase", "Fase única", "Fase final"
PVL, FVL, SVA, FVA = "Playoff de Viti Levu", "Final de Viti Levu", "Semifinal de Vanua Levu", "Final de Vanua Levu"
TA, QA, FINAL = "Triangular de acesso", "Quadrangular de acesso", "Final"
LIGAS = {P, UNICA, FF, PVL, TA, QA}   # fases de pontos corridos
ORDEM = [P, UNICA, PVL, FVL, SVA, FVA, FF, TA, QA, FINAL]

VL, VA = "Viti Levu", "Vanua Levu"
NOVOS = {"Bua": ("Bua", VA), "Nadogo": ("Nadogo", VA), "Seaqaqa": ("Seaqaqa", VA), "Taveuni": ("Taveuni", "Taveuni"),
         "Lami": ("Lami", VL), "Levuka": ("Levuka", "Ovalau"), "Nalawa": ("Nalawa", VL), "Vatukoula": ("Vatukoula", VL),
         "Tailevu North": ("Korovou", VL)}
CLUBES = {**clubes_fij.CLUBES, **NOVOS}
# grafias da RSSSF e da plataforma (chave do rsssf_oce) -> nome de exibição; o resto vai pelo clubes_fij da fij-1
GRAFIAS = {"t naitasiri": "Tailevu Naitasiri", "tailevu n": "Tailevu Naitasiri", "tailevu naitisiri": "Tailevu Naitasiri",
           "t north": "Tailevu North", "tailevu north": "Tailevu North", "northland tailevu": "Tailevu North",
           "liveuka": "Levuka", "lavuka": "Levuka", "vatokoula": "Vatukoula", "dreteki": "Dreketi", "seqaqa": "Seaqaqa"}
GRAFIAS_2003 = {"naitasiri": "Tailevu Naitasiri", "tailevu": "Tailevu North"}   # ver a docstring


def clube(nome: str, ano: int) -> str:
    n = re.sub(r"\s+FC$", "", nome.strip())
    k = rsssf_oce.chave(n)
    if ano == 2003 and k in GRAFIAS_2003:
        return GRAFIAS_2003[k]
    if k in GRAFIAS:
        return GRAFIAS[k]
    if (c := clubes_fij.clube(n, ano)):
        return c
    for c in NOVOS:
        if rsssf_oce.chave(c) == k:
            return c
    raise AssertionError((ano, nome))


@dataclass
class Ed:
    ano: int
    nome: str
    campeao: str
    trechos: list = field(default_factory=list)   # (página, linha inicial, linha final, fase, grupo), linhas de rsssf_oce.texto
    extras: list = field(default_factory=list)    # ("plataforma", id, fase, grupo) ou ("wiki", arquivo, n, fase, grupo)
    pontos: tuple = (3, 1, 0)
    obs: str = ""
    repescagem: str = ""
    participantes: list = field(default_factory=list)   # zonas sem jogos nem tabela: só a lista de times
    vice: str | None = None
    nao_oficial: str = ""


def _t(pg, *xs):
    return [(pg, *x) for x in xs]


EDICOES = [
    Ed(1985, "Senior Division 1985", "Tailevu Naitasiri", pontos=(2, 1, 0),
       trechos=_t("fiji85", (28, 34, P, "Zona Norte"), (36, 41, P, "Zona Oeste"), (43, 49, P, "Zona Sul"), (51, 54, FF, "")),
       obs="três zonas e o triangular final entre os campeões; só as tabelas (a RSSSF escreve \"Tailevu-Naitisiri\"); "
           "as notas da RSSSF dizem que o saldo das zonas não fecha (Norte +5, Oeste -4, Sul +1)"),
    Ed(1986, "Senior Division 1986", "Navua", pontos=(2, 1, 0),
       trechos=_t("fiji86", (35, 40, P, "Zona Norte"), (42, 48, P, "Zona Sul"), (50, 55, P, "Zona Oeste"), (57, 64, FF, "")),
       obs="três zonas e o triangular final (Championship Playoff); das zonas só as tabelas; na zona Oeste o Vatukoula, 1º, "
           "perdeu pontos depois por escalar jogadores sem registro e o Tavua foi ao triangular",
       repescagem="o Navua empatou 1-1 com o Nasinu (último da 1ª) e perdeu nos pênaltis (2-3): os dois ficaram onde estavam"),
    Ed(1998, "Premier League (Second Level) 1998", "Nasinu", vice="Savusavu",
       obs="a RSSSF tem só os pontos da tabela de 21/09 (6 clubes); a pontuação (3 por vitória, como a 1ª divisão) não dá para "
           "conferir", repescagem="o Nasinu subiu"),
    Ed(1999, "Premier League (Second Level) 1999", "Nadroga", trechos=_t("fiji99", (307, 340, UNICA, "")),
       obs="liga única de 6 clubes; a RSSSF tem 12 dos 24 jogos (2 deles abandonados, sem o replay) e a tabela",
       repescagem="o Nadroga e o Rewa subiram"),
    Ed(2003, "Senior Division 2003", "Rakiraki",
       trechos=_t("fiji03", (559, 571, P, "Viti Levu Sul"), (573, 580, P, "Viti Levu Oeste"), (583, 605, PVL, ""),
                  (607, 616, FINAL, "")),
       obs="zonas Sul e Oeste de Viti Levu (o Norte, Vanua Levu, sem dados: o Dreketi foi o representante), o playoff de Viti "
           "Levu (Tailevu Naitasiri, Lami, Rakiraki e Nalawa) e a final; da zona Sul só 2 jogos, da Oeste nenhum, a última "
           "rodada do playoff e a ida da final sem placar; a RSSSF escreve \"Naitasiri\" (Tailevu Naitasiri) e \"Tailevu\" "
           "(Tailevu North)",
       repescagem="o Rakiraki perdeu a ida da repescagem para o Nasinu (1-3); a volta não é conhecida, e o Rakiraki ficou na 2ª"),
    Ed(2004, "Premier League (Second Level) 2004", "Tailevu Naitasiri", trechos=_t("fiji04", (546, 552, FINAL, "")),
       participantes=["Savusavu", "Nadogo", "Dreketi", "Bua", "Seaqaqa", "Rakiraki", "Lami", "Levuka", "Tailevu Naitasiri"],
       obs="grupos Norte (Savusavu, Nadogo, Dreketi, Bua, Seaqaqa) e Sul (Rakiraki, Lami, Levuka, Tailevu Naitasiri), sem jogos "
           "na RSSSF, e a final (Second Division Final); depois de 1-1 e 0-0, o jogo-desempate de 03/10 em Nadi não se sabe se "
           "foi jogado: o Tailevu Naitasiri ganhou o confronto e o título no tribunal (o Savusavu escalou um jogador irregular, "
           "vindo do Rakiraki); o \"Second Level Tournament\" da mesma página (três pools, vencedor Rakiraki) é outro torneio e "
           "fica fora",
       repescagem="o Tailevu Naitasiri perdeu a repescagem para o Labasa (0-1 e 0-2)"),
    Ed(2005, "Senior Division 2005", "Tailevu Naitasiri", trechos=_t("fiji05", (680, 689, FINAL, "")),
       obs="só a final (as duas em Suva); o Taveuni foi à final depois de ganhar um protesto contra o Savusavu",
       repescagem="o Tailevu Naitasiri perdeu a repescagem para o Suva (0-0, 0-0 e 0-2 na prorrogação do jogo extra)"),
    Ed(2006, "Premier League (Second Level) 2006", "Savusavu",
       trechos=_t("fiji06", (787, 795, FVL, ""), (800, 807, FVA, ""), (810, 818, FINAL, "")),
       obs="só os mata-matas: a final de Viti Levu (campeões das zonas Oeste, Rakiraki, e Sul, Lami), a de Vanua Levu e a final",
       repescagem="o Savusavu perdeu a repescagem para o Nadroga (1-3 e 0-2)"),
    Ed(2007, "Senior/Premier New World National Football League 2007", "Savusavu",
       trechos=_t("fiji07", (963, 989, P, "Viti Levu Sul"), (991, 1012, P, "Viti Levu Oeste"), (1014, 1021, FVL, ""),
                  (1037, 1047, FINAL, "")),
       participantes=["Taveuni", "Savusavu", "Nadogo", "Seaqaqa", "Bua", "Dreketi"],
       obs="zonas Sul e Oeste de Viti Levu completas; da zona de Vanua Levu (Taveuni, Savusavu, Nadogo, Seaqaqa, Bua, Dreketi; "
           "2 e 3/09) só o vencedor, o Savusavu; o Rakiraki protestou contra 3 jogadores do Savusavu na final (negado)",
       repescagem="o Savusavu perdeu a repescagem para o Nadroga (3-2 e 1-5, em janeiro de 2008)"),
    Ed(2008, "New World National Football League (Second Level) 2008", "Tailevu Naitasiri",
       trechos=_t("fiji08", (565, 585, P, "Viti Levu Sul"), (592, 612, P, "Viti Levu Oeste"), (621, 629, FVL, ""),
                  (647, 657, FINAL, "")),
       participantes=["Bua", "Dreketi", "Nadogo", "Savusavu", "Seaqaqa", "Taveuni"],
       obs="zonas Sul (o Lami foi excluído) e Oeste de Viti Levu com parte dos jogos; a zona de Vanua Levu (Bua, Dreketi, "
           "Nadogo, Savusavu, Seaqaqa, Taveuni) foi em mata-mata e só se sabe o campeão, o Dreketi",
       repescagem="o Tailevu Naitasiri perdeu a repescagem para o Nadroga (1-1 e 1-2)"),
    Ed(2009, "Premier League (Second Level) 2009", "Savusavu",
       trechos=_t("fiji09", (861, 877, P, "Viti Levu Centro-Leste"), (880, 894, P, "Viti Levu Oeste"), (896, 903, FVL, ""),
                  (924, 930, FVA, ""), (933, 939, FINAL, "")),
       participantes=["Nadogo", "Savusavu", "Seaqaqa", "Bua", "Dreketi", "Taveuni"],
       obs="zonas Centro-Leste (o Levuka e o Lami foram descredenciados) e Oeste de Viti Levu; Vanua Levu em dois grupos de 3 "
           "(sem os jogos: o Savusavu venceu o Nadogo e o Seaqaqa duas vezes, o Dreketi venceu o Bua duas vezes por 2-0) e a "
           "final de Vanua Levu",
       repescagem="o Savusavu perdeu a repescagem para o Nasinu (1-2 e 1-2)"),
    Ed(2010, "National Football League Premier Division 2010", "Savusavu",
       trechos=_t("fiji2010", (399, 420, P, "Viti Levu Sul"), (422, 446, P, "Viti Levu Oeste"), (449, 457, FVL, ""),
                  (465, 485, P, "*Vanua Levu"), (487, 489, SVA, ""), (491, 492, FVA, ""), (496, 506, FINAL, "")),
       obs="zonas Sul (o Lami desistiu) e Oeste de Viti Levu (3 jogos da Oeste sem placar); Vanua Levu num dia só (31/07 e "
           "01/08): dois grupos de 3, semifinais e final; a final nacional teve um jogo extra (2-0 na prorrogação)",
       repescagem="o Savusavu ganhou a repescagem do Nasinu (1-0 e 0-0) e subiu"),
    Ed(2013, "Premier Division Football League 2013", "Dreketi",
       trechos=_t("fiji2013", (228, 281, P, "Viti Levu"), (283, 332, P, "Vanua Levu"), (335, 346, FINAL, "")),
       obs="o Dreketi ganhou a final (jogo extra 3-1 em Ba, depois de 1-1 e 1-1), mas ninguém subiu: a 1ª divisão foi reduzida "
           "a 8 clubes em 2014"),
    Ed(2014, "Premier Division Football League 2014", "Tailevu Naitasiri",
       trechos=_t("fiji2014", (187, 198, P, "Viti Levu"), (200, 210, P, "Vanua Levu"), (212, 220, FINAL, "")),
       obs="das zonas só as tabelas (o \"Northland Tailevu\" da RSSSF é o Tailevu North)", repescagem="o Tailevu Naitasiri subiu"),
    Ed(2015, "Galaxy Senior League 2015", "Dreketi",
       trechos=_t("fiji2015", (191, 196, P, "Viti Levu Sul"), (198, 202, P, "Viti Levu Oeste"), (204, 210, FVL, ""),
                  (218, 222, P, "Vanua Levu A"), (224, 228, P, "Vanua Levu B"), (230, 236, FVA, ""), (240, 248, FINAL, "")),
       obs="quatro subzonas (só as tabelas; a Oeste com um jogo a menos), as finais de Viti Levu e de Vanua Levu e a final; o "
           "Dreketi foi campeão pelo gol fora de casa (2-2 e 0-0)", repescagem="o Dreketi subiu"),
    Ed(2016, "Vodafone Senior League 2016", "Rakiraki",
       trechos=_t("fiji2016", (190, 197, P, "Viti Levu Sul"), (199, 204, P, "Viti Levu Oeste"), (206, 215, P, "Vanua Levu"),
                  (217, 231, TA, "")),
       obs="três zonas (só as tabelas) e o triangular de acesso entre os campeões", repescagem="o Rakiraki subiu"),
    Ed(2017, "Vodafone Senior League 2017", "Tavua", trechos=_t("fiji2017", (189, 195, FINAL, "")),
       obs="das zonas só os vencedores (Viti Levu: Tavua; Vanua Levu: Seaqaqa) e a final", repescagem="o Tavua subiu"),
    Ed(2018, "Vodafone Senior League 2018", "Nasinu",
       obs="a RSSSF só diz \"Promoted: Nasinu\" (fiji2018, linha 163) e a Wikipédia dá o Nasinu como vencedor de Viti Levu e "
           "promovido; o acesso foi decidido num triangular de ida e volta entre Nasinu, Lami e Savusavu (Fiji Village, 13 e "
           "21/08/2018: Nasinu 1-0 Savusavu, Nasinu 1-0 Lami; a FBC dá o 1-1 com o Lami em Nausori, que deu o acesso); a ordem do "
           "Lami e do Savusavu não é conhecida (FIJ2-003)", repescagem="o Nasinu subiu"),
    Ed(2019, "Vodafone Senior League 2019", "Navua",
       trechos=_t("fiji2019", (200, 210, P, "Viti Levu"), (212, 222, P, "Vanua Levu"), (224, 266, QA, "")),
       extras=[("wiki", "sl2019", 0, P, "Viti Levu"), ("plataforma", "2019-vanua-levu", P, "Vanua Levu")],
       obs="zonas de Viti Levu (jogos da matriz da Wikipédia, sem data) e de Vanua Levu (jogos da plataforma da OFC, com data e "
           "estádio) e o quadrangular de acesso entre os dois primeiros de cada zona (RSSSF)", repescagem="o Navua subiu"),
    Ed(2020, "Vodafone Senior League 2020", "Nadroga",
       trechos=_t("fiji2020", (194, 203, P, "Viti Levu"), (205, 215, P, "Vanua Levu"), (217, 223, FINAL, "")),
       extras=[("plataforma", "2020-viti-levu", P, "Viti Levu"), ("plataforma", "2020-vanua-levu", P, "Vanua Levu")],
       obs="jogos das zonas pela plataforma da federação (data, hora e estádio); tabelas e final pela RSSSF",
       repescagem="o Nadroga subiu"),
    Ed(2021, "Vodafone Senior League 2021", "Tailevu Naitasiri",
       trechos=_t("fiji2021", (162, 242, P, "Viti Levu"), (244, 289, P, "Vanua Levu")),
       obs="não houve final: os times de Vanua Levu abriram mão do mata-mata com o campeão de Viti Levu, e o Tailevu Naitasiri "
           "subiu direto; o Nasinu, 2º de Viti Levu, também subiu (a 1ª divisão passou a 10 clubes); Vanua Levu em turno único"),
    Ed(2022, "Vodafone Senior League 2022", "Tavua",
       trechos=_t("fiji2022", (261, 269, P, "Viti Levu"), (271, 281, P, "Vanua Levu"), (283, 289, FINAL, "")),
       obs="das zonas só as tabelas (Viti Levu com 4 times em turno triplo)", repescagem="o Tavua subiu"),
    Ed(2023, "Vodafone Senior League 2023", "Nasinu",
       trechos=_t("fiji2023", (256, 312, P, "Viti Levu"), (314, 404, P, "Vanua Levu"), (406, 412, FINAL, "")),
       repescagem="o Nasinu subiu"),
    Ed(2024, "Digicel Senior League 2024", "Tavua",
       trechos=_t("fiji2024", (238, 294, P, "Viti Levu"), (296, 370, P, "Vanua Levu"), (372, 378, FINAL, "")),
       obs="jogos da RSSSF; hora e estádio da plataforma da federação (os placares batem)", repescagem="o Tavua subiu"),
    Ed(2025, "Extra Senior League 2025", "Tailevu Naitasiri",
       trechos=_t("fiji2025", (244, 252, P, "Viti Levu"), (254, 264, P, "Vanua Levu"), (266, 272, FINAL, "")),
       extras=[("plataforma", "2025-viti-levu", P, "Viti Levu"), ("plataforma", "2025-vanua-levu", P, "Vanua Levu")],
       obs="jogos das zonas pela plataforma da federação (data, hora e estádio); tabelas e final pela RSSSF",
       repescagem="o Tailevu Naitasiri subiu"),
    Ed(2026, "Extra Senior League 2026", "Seaqaqa",
       trechos=_t("fiji2026", (240, 248, P, "Viti Levu"), (250, 260, P, "Vanua Levu"), (262, 269, FINAL, "")),
       extras=[("plataforma", "2026-viti-levu", P, "Viti Levu"), ("plataforma", "2026-vanua-levu", P, "Vanua Levu")],
       obs="jogos das zonas pela plataforma da federação (data, hora e estádio); tabelas e final pela RSSSF; o Seaqaqa foi "
           "campeão nos pênaltis (1-1 e 2-2, 7-6 nos pênaltis)", repescagem="o Seaqaqa subiu"),
]
TABELA_1998 = [("Nasinu", 25), ("Savusavu", 21), ("Nadroga", 17), ("Levuka", 11), ("Rakiraki", 9), ("Seaqaqa", 0)]   # fiji98, 175-180
# (página, linha) -> (texto antes, texto depois, motivo): troca antes de ler
TROCA = {("fiji2026", 269): ("[curtain raiser for final Battle of the Giants 2026]", "",
                             "nota (preliminar da final do Battle of the Giants), não autores")}
# (página, linha do jogo) -> correção: {"esp": ..., "gm": ..., "gv": ..., "obs": ...}
CORRIGE = {
    ("fiji2026", 268): {"obs": "preliminar da final do Battle of the Giants de 2026"},
}
# jogos da plataforma: id -> correção
# (a tabela da própria plataforma é igual à da RSSSF; quando ela não fecha com o placar do jogo e um só jogo explica a
# diferença por um placar dado fora de campo, o jogo fica "awd" com esse placar e o de campo na observação)
CORRIGE_PLAT = {
    "2019-vanua-levu:Match 2": {"esp": "awd", "gm": 3, "gv": 0, "obs": "W.O.: sem placar na plataforma da OFC; a Wikipédia dá "
                                "\"3-0 (WO)\" (fecha com a tabela da RSSSF)"},
    "2019-vanua-levu:Match 12": {"esp": "awd", "gm": 0, "gv": 3, "obs": "decidido fora de campo; placar em campo 3-2 (a "
                                 "plataforma da OFC marca \"Forfeit\"; a tabela da RSSSF, a da OFC e a da Wikipédia contam 0-3)"},
    "2020-viti-levu:Match 2": {"esp": "awd", "gm": 3, "gv": 0, "obs": "decidido fora de campo; placar em campo 2-3 (a plataforma "
                               "marca \"Forfeit\"; a tabela da RSSSF e a da plataforma contam 3-0)"},
    "2025-vanua-levu:Match 28": {"esp": "awd", "gm": 0, "gv": 0, "obs": "decidido fora de campo; placar em campo 2-3 (os dois "
                                 "escalaram jogador irregular, diz a plataforma; a tabela da RSSSF e a da plataforma contam 0-0)"},
    "2025-vanua-levu:Match 30": {"esp": "awd", "gm": 3, "gv": 0, "obs": "placar da tabela oficial (3-0 para o Seaqaqa, na tabela "
                                 "da RSSSF e na da plataforma), motivo não publicado; placar no jogo: 1-1 (FIJ2-006)"},
}
# jogos da matriz da Wikipédia: id -> correção (o mesmo critério)
CORRIGE_WIKI = {
    "sl2019:TAN-NTA": {"esp": "awd", "gm": 3, "gv": 0, "obs": "placar da tabela oficial (3-0 para o Tailevu Naitasiri, na tabela "
                       "da RSSSF e na da própria Wikipédia), motivo não publicado; placar no jogo: 0-1 (matriz da Wikipédia; pode "
                       "ser erro de digitação dela) (FIJ2-006)"},
}
# jogos que o leitor comum não lê (sem placar): (página, linha) -> (mandante, visitante, fase, grupo, rodada, data, esp, obs)
JOGOS_SEM_PLACAR = {
    ("fiji2021", 279): ("Dreketi", "Nadogo", P, "Vanua Levu", 5, "2021-12-19", "n/p",
                        "não jogado: a RSSSF diz \"possibly cancelled due to irrelevance\""),
}
# mata-matas de ida e volta em que só um jogo tem placar
IDA_VOLTA = {(2003, FINAL)}
# divergências entre os jogos e a tabela publicada que ficam (sem um jogo que as explique)
EXPLICACOES = {
    2026: "Viti Levu: a tabela dá ao Rakiraki um gol a mais contra o Tailevu North; Vanua Levu: a tabela conta Savusavu x "
          "Nadogo (3-2 na plataforma) como empate com um gol a mais do Nadogo e dá ao Bua um gol a mais contra o Savusavu; a "
          "lista de artilheiros da própria plataforma soma para o Rakiraki, o Nadogo e o Bua os gols dos jogos (9, 12 e 8), "
          "não os da tabela, por isso ficam os placares dos jogos",
}


@dataclass
class J:
    fase: str
    grupo: str
    mandante: str
    visitante: str
    gm: int | None
    gv: int | None
    nome_m: str
    nome_v: str
    fonte: str
    fonte_id: str
    rodada: int | None = None
    data: str | None = None
    hora: str | None = None
    estadio: str = ""
    esp: str = ""
    pen_m: int | None = None
    pen_v: int | None = None
    gols_texto: str = ""
    obs: list = field(default_factory=list)
    pagina: str = ""
    linha: int = 0
    cidade: str = ""
    publico: str = ""


@dataclass
class T:
    fase: str
    grupo: str
    linhas: list
    fonte: str


_LUGAR = re.compile(r"park|ground|stadium|school|complex|\boval\b|academy|headquarters|stade", re.I)


def _lugar(txt: str) -> tuple[str, str, str]:
    """"Ratu Cakobau Park, Nausori" -> (estádio, cidade, público); "Ra" -> ("", "Ra", "")."""
    pub = ""
    if (m := re.search(r";\s*att:?\s*([\d,]+)", txt)):
        pub, txt = m[1].replace(",", ""), txt[:m.start()]
    partes = [x.strip() for x in re.split(r"[,;]", txt) if x.strip()]
    est = partes[0] if partes and _LUGAR.search(partes[0]) else ""
    resto = partes[1:] if est else partes
    cid = resto[-1] if resto and not _LUGAR.search(resto[-1]) else ""
    if cid == "Ovalau":   # a ilha: a cidade é Levuka ("Nasau Park, Levuka, Ovalau"; "[Sep 7, Ovalau]")
        cid = "Levuka"
    return est, cid, pub


def _trecho(pg: str, ini: int, fim: int) -> tuple[list[str], list[tuple[str, str, str] | None]]:
    """Linhas do trecho (com as trocas) e, para cada linha, o lugar em vigor: a data com estádio ("[Nov 15, Muanidevo,
    Dreketi]", "Second Leg [Sep 28, Ratu Cakobau Park, Nausori]") vira só a data, e o lugar vale para os jogos de baixo até a
    próxima data; "First Round (at ...)" e "NB: all matches at ..." valem até a próxima rodada ou o fim do trecho."""
    ls = rsssf_oce.texto(RSSSF / f"{pg}.html")
    out, lugares = [], []
    data_l = rodada_l = None
    for n in range(ini, fim + 1):
        l = ls[n - 1].replace("–", "-")
        if (pg, n) in TROCA:
            antes, depois, _ = TROCA[(pg, n)]
            assert antes in l, (pg, n, l)
            l = l.replace(antes, depois)
        l = re.sub(r"^Pool (\d)\b", r"Group \1", l)
        # "A drw B [4-2 pen]": empate sem placar (o leitor comum não lê "drw")
        l = re.sub(r"^(\S.*?)\s+drw\s+(\S.*?)(\s+\[.*\])?\s*$", lambda m: f"{m[1]}  0-0  {m[2]}  [drw{', ' + m[3].strip()[1:-1] if m[3] else ''}]", l)
        s = l.strip()
        if (m := re.match(r"^(?P<tit>[A-Z][A-Za-z ]*?)?\s*\[(?P<d>[A-Z][a-z]{2} \d{1,2}\??)(?P<r>[,;]\s*[A-Za-z][^\]]*)?\]\s*:?$", s)):
            data_l = _lugar(m["r"][1:]) if m["r"] else None
            l = (m["tit"] + " " if m["tit"] else "") + f"[{m['d']}]"
        elif (m := re.match(r"^(?:(?:First|Second|Third) Round \(at |NB: all matches at )(.+?)\)?$", s)):
            rodada_l, data_l = _lugar(m[1]), None
        elif re.match(r"^(Round \d|(First|Second|Third) Round\b)", s):
            rodada_l = data_l = None
        out.append(l)
        lugares.append(data_l or rodada_l)
    return out, lugares


def ler_rsssf(e: Ed) -> tuple[list[J], list[T], list[str]]:
    jogos, tabelas, sem = [], [], []
    for pg, ini, fim, fase, grupo in e.trechos:
        trecho, lugares = _trecho(pg, ini, fim)
        lidos, tabs = rsssf_oce.ler(trecho, e.ano)
        vistos = set()
        for tb in tabs:
            linhas_t = [r for r in tb.linhas]
            chave_t = tuple((r["nome"], r["j"], r["pts"]) for r in linhas_t)
            if chave_t in vistos:
                continue   # a mesma tabela antes e depois dos jogos
            vistos.add(chave_t)
            g = grupo if not grupo.startswith("*") else f"{grupo[1:]} {tb.grupo}"
            for r in linhas_t:
                r["clube"] = clube(r["nome"], e.ano)
            tabelas.append(T(fase, g, linhas_t, f"RSSSF ({pg}, linha {ini + tb.linha})"))
        for j in lidos:
            lin = ini + j.linha
            c = CORRIGE.get((pg, lin), {})
            if j.gm is None and not j.especial and not c.get("esp"):
                sem.append(f"{e.ano}: {j.mandante} x {j.visitante} (RSSSF {pg}, linha {lin})")
                continue
            if j.especial == "n/p" and not c:
                sem.append(f"{e.ano}: {j.mandante} x {j.visitante} (RSSSF {pg}, linha {lin}: não jogado ou incerto)")
                continue
            x = J(fase, grupo, clube(j.mandante, e.ano), clube(j.visitante, e.ano), j.gm, j.gv, j.mandante, j.visitante, "RSSSF",
                  f"rsssf:{pg}:{lin}", j.rodada, j.data, None, j.local or "", "", j.pen_m, j.pen_v, j.gols_texto, [], pg, lin)
            if lugares[j.linha]:
                x.estadio, x.cidade, x.publico = lugares[j.linha]
            nota = j.nota or ""
            # as notas de data do leitor comum ficam também nos jogos abandonados e decididos fora de campo (RC5-167)
            datas_obs = re.findall(r"data aproximada \(RSSSF(?:: [^)]*)?\)|data desconhecida \(RSSSF: [^)]*\)|"
                                   r"data entre [^()]*\(a página dá só o intervalo\)(?:; data incerta \(a página: \"[^\"]*\"\))?", nota)   # o intervalo: D-228
            for gerada in datas_obs:
                nota = nota.replace(gerada, "").strip(" ;,")
            if "drw" in nota:
                x.gm = x.gv = None
                x.esp = "emp"
                x.obs.append("empate sem placar conhecido (a RSSSF diz só que foi empate)")
                nota = re.sub(r"drw,?\s*", "", nota)
            elif j.especial == "abd":
                ma = re.search(r"abd at (\d+)-(\d+)", nota)
                x.esp, x.gm, x.gv = "abd", None, None
                x.obs.append(f"abandonado{f' com {ma[1]}-{ma[2]}' if ma else ''}; não vale na tabela")
                nota = ""
            elif j.especial == "awd" or j.gm_of is not None:
                ma = re.search(r"awarded (\d+)-(\d+)", nota)
                mo = re.search(r"originally (\d+)-(\d+)", nota)
                x.esp = "awd"
                x.gm, x.gv = (int(ma[1]), int(ma[2])) if ma else (j.gm_of, j.gv_of)
                motivo = re.sub(r"^.*?originally \d+-\d+,?\s*", "", nota).strip() if mo else ""
                x.obs.append("decidido fora de campo" + (f"; placar em campo {mo[1]}-{mo[2]}" if mo else "") +
                             (f" ({motivo})" if motivo else ""))
                nota = ""
            if c:
                x.esp = c.get("esp", x.esp)
                if "gm" in c:
                    x.gm, x.gv = c["gm"], c["gv"]
                x.obs.append(c["obs"])
            nota = re.sub(r"^\s*(aet|asdet)[,;]?\s*", "", nota)
            nota = re.sub(r"\d+-\d+ pen", "", nota).strip(" ,;")
            if re.search(r"\baet\b|asdet", j.texto) or j.prorrogacao:
                x.obs.append("na prorrogação" + (" (gol de ouro)" if "asdet" in j.texto else ""))
            x.obs += datas_obs   # do leitor comum
            if nota:
                x.obs.append(f"RSSSF: \"{nota}\"")
            jogos.append(x)
        # jogos sem placar ("Tailevu    -  Naitasiri"): o leitor comum não os devolve; ficam na lista (ou entram como n/p)
        for k, l in enumerate(trecho):
            if (m := re.match(r"^(\S.*?)\s{2,}-\s{2,}(\S.*?)(?:\s+\[(.*)\])?\s*$", l)) and not l.startswith(("[", " ")):
                lin = ini + k
                if (pg, lin) in JOGOS_SEM_PLACAR:
                    a, b, f, g, rod, data, esp, ob = JOGOS_SEM_PLACAR[(pg, lin)]
                    jogos.append(J(f, g, a, b, None, None, m[1].strip(), m[2].strip(), "RSSSF", f"rsssf:{pg}:{lin}", rod, data,
                                   esp=esp, obs=[ob], pagina=pg, linha=lin))
                else:
                    sem.append(f"{e.ano}: {clube(m[1], e.ano)} x {clube(m[2], e.ano)} (RSSSF {pg}, linha {lin}"
                               + (f": \"{m[3]}\"" if m[3] else "") + ")")
    return jogos, tabelas, sem


def ler_extras(e: Ed) -> list[J]:
    out = []
    for ex in e.extras:
        if ex[0] == "plataforma":
            _, ident, fase, grupo = ex
            fonte = "OFC (plataforma de resultados)" if e.ano == 2019 else "Federação de Fiji (plataforma de resultados)"
            for x in plataforma.jogos(ident):
                j = J(fase, grupo, clube(x["mandante"], e.ano), clube(x["visitante"], e.ano), x["gm"], x["gv"], x["mandante"],
                      x["visitante"], fonte, f"plataforma:{x['id']}", x["rodada"], x["data"], x["hora"], x["estadio"])
                if x["nota"]:
                    j.obs.append(f"plataforma: \"{x['nota']}\"")
                if (c := CORRIGE_PLAT.get(x["id"])):
                    j.esp, j.gm, j.gv = c["esp"], c["gm"], c["gv"]
                    j.obs.append(c["obs"])
                assert j.gm is not None, x
                out.append(j)
        else:
            _, arq, n, fase, grupo = ex
            for x in plataforma.matriz(arq, n):
                j = J(fase, grupo, clube(x["mandante"], e.ano), clube(x["visitante"], e.ano), x["gm"], x["gv"], x["mandante"],
                      x["visitante"], "Wikipédia", f"wiki:{x['id']}")
                j.obs.append("matriz de resultados da Wikipédia (sem data)")
                if (c := CORRIGE_WIKI.get(x["id"])):
                    j.esp, j.gm, j.gv = c["esp"], c["gm"], c["gv"]
                    j.obs.append(c["obs"])
                out.append(j)
    return out


def completar_2024(jogos: list[J]) -> int:
    """2024: hora e estádio da plataforma da federação nos jogos da RSSSF (mesmo mando e placar; em Viti Levu, turno triplo,
    o mesmo mando se repete: vale o placar e, empatado, a data mais próxima); devolve os que não casam."""
    plat = [x for k in ("2024-viti-levu", "2024-vanua-levu", "2024-final") for x in plataforma.jogos(k)]
    usados, falta = set(), 0
    for j in jogos:
        cand = [x for x in plat if x["id"] not in usados and clube(x["mandante"], 2024) == j.mandante
                and clube(x["visitante"], 2024) == j.visitante]
        placar = (j.gm, j.gv) if not j.esp else None
        bons = [x for x in cand if placar is None or (x["gm"], x["gv"]) == placar]
        if j.esp and (mo := re.search(r"placar em campo (\d+)-(\d+)", " ".join(j.obs))):
            bons = [x for x in cand if (x["gm"], x["gv"]) == (int(mo[1]), int(mo[2]))]
        bons.sort(key=lambda x: abs(int((x["data"] or "0000-00-00").replace("-", "")) - int((j.data or "0000-00-00").replace("-", ""))))
        if bons:
            x = bons[0]
            usados.add(x["id"])
            j.hora, j.estadio = x["hora"], j.estadio or x["estadio"]
            if x["data"] != j.data:
                j.obs.append(f"plataforma da federação: data {x['data']}")
            j.fonte_id += f"|plataforma:{x['id']}"
        else:
            falta += 1
            j.obs.append("plataforma da federação: " + (f"placar {cand[0]['gm']}-{cand[0]['gv']}" if cand else "jogo não achado"))
    return falta


def soma(jogos: list[J], pontos: tuple) -> dict[str, list[int]]:
    t: dict[str, list[int]] = defaultdict(lambda: [0] * 7)   # j v e d gp gc pts
    for j in jogos:
        if j.esp in ("abd", "n/p"):
            continue
        if j.esp == "emp":
            res = (1, 1)
            gm = gv = 0
        elif j.gm is None:
            continue
        else:
            gm, gv = j.gm, j.gv
            res = (0, 2) if gm < gv else (2, 0) if gm > gv else (1, 1)
        for c, a, b, r in ((j.mandante, gm, gv, res[0]), (j.visitante, gv, gm, res[1])):
            x = t[c]
            x[0] += 1
            x[1 if r == 2 else 2 if r == 1 else 3] += 1
            x[4] += a
            x[5] += b
            x[6] += pontos[0] if r == 2 else pontos[1] if r == 1 else pontos[2]
    return t


def conferir(e: Ed, jogos: list[J], tabelas: list[T]) -> tuple[int, list[str], int]:
    """Soma dos jogos x tabela publicada, por fase e grupo (só onde há jogos). -> (conferidas, divergências, esperados)."""
    conferidas, difs, esperados = 0, [], 0
    com_tabela = set()
    for t in tabelas:
        if t.linhas[0].get("j") is None:
            continue
        com_tabela.add((t.fase, t.grupo))
        esperados += sum(r["j"] for r in t.linhas) // 2
        js = [j for j in jogos if (j.fase, j.grupo) == (t.fase, t.grupo)]
        if sum(1 for j in js if j.esp not in ("abd", "n/p")) != sum(r["j"] for r in t.linhas) // 2:
            continue   # sem os jogos todos (1999): não dá para conferir
        s = soma(js, e.pontos)
        conferidas += 1
        for r in t.linhas:
            calc = s.get(r["clube"], [0] * 7)
            pub = [r["j"], r["v"], r["e"], r["d"], r["gp"], r["gc"], r["pts"]]
            if calc != pub:
                difs.append(f"{e.ano} {t.fase} {t.grupo}: {r['clube']} publicado {pub}, jogos {calc}")
    esperados += sum(1 for j in jogos if (j.fase, j.grupo) not in com_tabela)
    esperados += sum(1 for j in jogos if j.esp in ("abd", "n/p") and (j.fase, j.grupo) in com_tabela)
    return conferidas, difs, esperados


def gols_autores(texto: str, gm: int, gv: int):
    """Autores da RSSSF ("[Krishneel Goundar 1-1, Ilisoni Nabou (pen) 2-1; Saimoni Caucau 0-1]", "[Gordon Leewai 101, 117]"):
    lados separados por ";"; minuto depois do nome; "(2)" = dois gols; "(pen)"/"pen" = pênalti. None se não fecha."""
    t = texto.strip().strip("[]").strip()
    if not t or "?" in t:
        return None
    if ";" in t:
        a, b = t.split(";", 1)
    elif gv == 0:
        a, b = t, ""
    elif gm == 0:
        a, b = "", t
    else:
        return None

    def lado(s: str):
        out, ultimo = [], None
        for item in [x.strip() for x in s.split(",") if x.strip()]:
            item = re.sub(r"\s*\(?\d+-\d+\)?$", "", item)   # placar corrido ("1-1", "(0-1)")
            tipo = "penalti" if re.search(r"\(pen\)|\bpen\b|\d+pen", item) else "contra" if re.search(r"\bog\b", item) else "normal"
            item = re.sub(r"\s*\(pen\)|\s*\bpen\b|(?<=\d)pen|\s*\bog\b", "", item).strip()
            if (m := re.fullmatch(r"(.*?)\s*\((\d)\)", item)) and m[1]:
                out += [(m[1].strip(), None, None, tipo)] * int(m[2])
                ultimo = m[1].strip()
                continue
            if (m := re.fullmatch(r"~?(\d{1,3})(?:\+(\d)?)?", item)) and ultimo:
                out.append((ultimo, int(m[1]), int(m[2]) if m[2] else None, tipo))
                continue
            if (m := re.fullmatch(r"(\D+?)\s+~?(\d{1,3})(\+)?(\d)?", item)):
                out.append((m[1].strip(), int(m[2]), int(m[4]) if m[4] else None, tipo))
                ultimo = m[1].strip()
                continue
            if re.fullmatch(r"[A-Za-z][\w .'-]+", item):
                out.append((item, None, None, tipo))
                ultimo = item
                continue
            return None
        return out

    casa, fora = lado(a), lado(b)
    if casa is None or fora is None or len(casa) != gm or len(fora) != gv:
        return None
    return casa, fora


# artilheiros com as duas fontes da D-75: a lista das zonas da plataforma (sem os playoffs, "Play-off goals don't count") e
# a Wikipédia (en), que dá a mesma lista (revisão de 24/12/2026, FIJ2-011). 2020 fica fora: a Wikipédia não tem a lista final
# ("updated match 4 October 2020"). Grafia da plataforma ("Sahil Naresh"; a Wikipédia escreve "Sahil Ranesh")
ARTILHEIROS: dict[str, list[tuple[str, str, int]]] = {
    "2024": [("Malakai Tiwa", "Tavua", 8)],
    "2026": [("Henry Rabuka", "Dreketi", 6), ("Lisala Bonatoba", "Seaqaqa", 6), ("Ratu Dau", "Tavua", 6), ("Sahil Naresh", "Lami", 6)],
}
FONTE_ART = "plataforma da federação (as duas zonas, sem os playoffs) + Wikipédia (en)"


def _csv(arq: str, cab: list[str], linhas: list[list]) -> None:
    with open(PACOTE / arq, "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(cab)
        w.writerows(linhas)


def _v(x):
    return "" if x is None else x


def vencedor_final(jogos: list[J]) -> str | None:
    """Vencedor do mata-mata (ida e volta, jogo extra, pênaltis): pelo último jogo extra, senão pelo agregado; None se empata."""
    if not jogos:
        return None
    ult = jogos[-1]
    if len(jogos) in (1, 3):   # jogo único ou jogo extra depois da ida e volta
        if ult.pen_m is not None:
            return ult.mandante if ult.pen_m > ult.pen_v else ult.visitante
        if ult.gm is not None and ult.gm != ult.gv:
            return ult.mandante if ult.gm > ult.gv else ult.visitante
        return None
    ag: Counter = Counter()
    for j in jogos:
        if j.gm is not None:
            ag[j.mandante] += j.gm
            ag[j.visitante] += j.gv
    a, b = jogos[0].mandante, jogos[0].visitante
    if ag[a] != ag[b]:
        return a if ag[a] > ag[b] else b
    if ult.pen_m is not None:
        return ult.mandante if ult.pen_m > ult.pen_v else ult.visitante
    return None


def main() -> None:
    sys.stdout.reconfigure(encoding="utf-8")
    PACOTE.mkdir(parents=True, exist_ok=True)
    wiki = (PASTA / "wikipedia" / "senior.wiki").read_text(encoding="utf-8")
    wiki_venc: dict[int, set[str]] = defaultdict(set)   # ano -> vencedores das zonas na Wikipédia
    for m in re.finditer(r"\*\s*\[\[(\d{4})[^\]]*\]\]:\s*\[\[(?:[^|\]]*\|)?([^\]]+)\]\]", wiki):
        wiki_venc[int(m[1])].add(clube(re.sub(r"\s*F\.?C\.?$", "", m[2].strip()), int(m[1])))
    ed_l, fa_l, pa_l, go_l, cl_l, tp_l, co_l = [], [], [], [], [], [], []
    nomes: dict[str, dict[str, list[int]]] = defaultdict(lambda: defaultdict(list))
    resumo, sem_total, difs_total, avisos = [], [], [], []
    for e in EDICOES:
        jogos, tabelas, sem = ler_rsssf(e)
        sem_total += sem
        extras = ler_extras(e)
        if extras:   # os jogos das zonas vêm de outra fonte: os da RSSSF nesses grupos (se houver) saem
            grupos_ex = {(j.fase, j.grupo) for j in extras}
            jogos = [j for j in jogos if (j.fase, j.grupo) not in grupos_ex] + extras
        if e.ano == 2024:
            falta = completar_2024(jogos)
            if falta:
                avisos.append(f"2024: {falta} jogos da RSSSF sem par na plataforma")
        if e.ano in (2020, 2025, 2026):   # a final da RSSSF x a da plataforma (que soma os pênaltis ao placar, 2026)
            fin_r = [(j.mandante, j.visitante, (j.gm or 0) + (j.pen_m or 0), (j.gv or 0) + (j.pen_v or 0))
                     for j in jogos if j.fase == FINAL]
            fin_p = [(clube(x["mandante"], e.ano), clube(x["visitante"], e.ano), x["gm"], x["gv"])
                     for x in plataforma.jogos(f"{e.ano}-final")]
            if sorted(fin_r) != sorted(fin_p):
                avisos.append(f"{e.ano}: final da RSSSF {fin_r} x plataforma {fin_p}")
        if e.ano == 1998:
            tabelas = [T(UNICA, "", [{"pos": k, "nome": n, "clube": n, "j": None, "v": None, "e": None, "d": None, "gp": None,
                                      "gc": None, "pts": p, "obs": ""} for k, (n, p) in enumerate(TABELA_1998, 1)],
                         "RSSSF (fiji98, linha 175)")]
        # 2010, Vanua Levu: os jogos da fase de grupos vêm antes dos títulos dos grupos: grupo pela tabela de cada clube
        for j in jogos:
            if j.grupo.startswith("*"):
                g = {r["clube"]: t.grupo for t in tabelas if t.grupo.startswith(j.grupo[1:]) for r in t.linhas}
                assert g.get(j.mandante) == g.get(j.visitante), (e.ano, j.mandante, j.visitante)
                j.grupo = g[j.mandante]
        jogos.sort(key=lambda j: (ORDEM.index(j.fase), j.grupo if j.fase == P else "", j.data or "9999", j.fonte_id))
        conferidas, difs, esperados = conferir(e, jogos, tabelas)
        difs_total += difs
        # campeão e vice
        fins = [j for j in jogos if j.fase == FINAL]
        liga_final = [t for t in tabelas if t.fase in (FF, TA, QA, UNICA)]
        vice = e.vice
        if fins:
            venc = vencedor_final(fins)
            if venc and venc != e.campeao:
                avisos.append(f"{e.ano}: vencedor da final {venc} x campeão {e.campeao}")
            vice = vice or next(c for c in (fins[0].mandante, fins[0].visitante) if c != e.campeao)
        elif liga_final:
            t = liga_final[-1]
            if t.linhas[0]["clube"] != e.campeao:
                avisos.append(f"{e.ano}: 1º da tabela final {t.linhas[0]['clube']} x campeão {e.campeao}")
            vice = vice or t.linhas[1]["clube"]
        wv = wiki_venc.get(e.ano)
        if e.ano >= 2014 and wv and e.campeao not in wv:
            avisos.append(f"{e.ano}: campeão {e.campeao} fora dos vencedores das zonas na Wikipédia {sorted(wv)}")
        # data aproximada que põe um clube em dois jogos no mesmo dia: fica vazia (revisão de 23/12/2026, FIJ2-010)
        no_dia: dict[tuple, int] = defaultdict(int)
        for j in jogos:
            if j.data:
                no_dia[(j.mandante, j.data)] += 1
                no_dia[(j.visitante, j.data)] += 1
        for j in jogos:
            if j.data and any(o.startswith("data aproximada (RSSSF") for o in j.obs) and (no_dia[(j.mandante, j.data)] > 1 or no_dia[(j.visitante, j.data)] > 1):
                j.obs = [o for o in j.obs if not o.startswith("data aproximada (RSSSF")] + [
                    f"data desconhecida (RSSSF: \"{j.data[8:10]}/{j.data[5:7]}?\", o dia de outro jogo do clube)"]
                j.data = None
        # partidas e gols
        n_gols = n_autor = 0
        for n, j in enumerate(jogos, 1):
            pid = f"{e.ano}-{n:04d}"
            fk = {"RSSSF": "rsssf", "Wikipédia": "wikipedia"}.get(j.fonte, "plataforma")
            nomes[j.mandante][f"{fk}:{j.nome_m}"].append(e.ano)
            nomes[j.visitante][f"{fk}:{j.nome_v}"].append(e.ano)
            if j.gm is not None:
                n_gols += j.gm + j.gv
            sep = gols_autores(j.gols_texto, j.gm, j.gv) if j.gols_texto and not j.esp and j.gm is not None else None
            if sep:
                for lado, c in ((sep[0], j.mandante), (sep[1], j.visitante)):
                    for jog, mi, ac, tipo in lado:
                        go_l.append([pid, c, jog, _v(mi), _v(ac), tipo, "RSSSF"])
                n_autor += j.gm + j.gv
            pa_l.append([pid, e.ano, j.fase, j.grupo if j.fase == P else "", _v(j.rodada), _v(j.data), _v(j.hora), j.mandante,
                         j.visitante, _v(j.gm), _v(j.gv), _v(j.pen_m), _v(j.pen_v), j.esp, j.estadio, j.cidade, j.publico, j.fonte, j.fonte_id,
                         j.gols_texto if j.gols_texto and not sep else "", "; ".join(j.obs)])
        # fases
        fases = [f for f in ORDEM if any(j.fase == f for j in jogos) or any(t.fase == f for t in tabelas)]
        crit = {P: "as zonas em paralelo (pontos corridos); o 1º de cada uma (ou os dois primeiros) segue",
                UNICA: "todos contra todos; o 1º é o campeão", PVL: "os classificados das zonas de Viti Levu em pontos corridos; "
                "o 1º joga a final", FVL: "os campeões das zonas de Viti Levu; o vencedor joga a final",
                SVA: "os dois primeiros de cada grupo de Vanua Levu", FVA: "o vencedor é o campeão de Vanua Levu e joga a final",
                FF: "os campeões das zonas em pontos corridos; o 1º é o campeão", TA: "os campeões das zonas em turno único; o 1º "
                "é o campeão e sobe", QA: "os dois primeiros de cada zona em turno e returno; o 1º é o campeão e sobe",
                FINAL: "os campeões de Viti Levu e de Vanua Levu; o vencedor é o campeão"}
        for k, f in enumerate(fases, 1):
            js = [j for j in jogos if j.fase == f]
            grupos = sorted({j.grupo for j in js} | {t.grupo for t in tabelas if t.fase == f}) if f == P else []
            if f in LIGAS:
                tipo, serie = ("grupos" if f == P else "liga"), "pontos_corridos"
            else:
                pares = Counter(frozenset((j.mandante, j.visitante)) for j in js)
                tipo, serie = "mata_mata", "ida_volta" if pares and max(pares.values()) > 1 or (e.ano, f) in IDA_VOLTA else "jogo_unico"
            fa_l.append([e.ano, k, f, tipo, len(grupos) or "", serie, crit[f]])
        # tabelas publicadas
        for t in tabelas:
            for k, r in enumerate(t.linhas, 1):
                tp_l.append([e.ano, t.fase, t.grupo, r["pos"] or k, r["nome"], r["clube"], _v(r["j"]), _v(r["v"]), _v(r["e"]),
                             _v(r["d"]), _v(r["gp"]), _v(r["gc"]), _v(r["pts"]), t.fonte])
                nomes[r["clube"]][f"rsssf:{r['nome']}"].append(e.ano)
        # classificação: a tabela da fase final de pontos corridos; senão campeão e vice
        cls = []
        if liga_final:
            t = liga_final[-1]
            for k, r in enumerate(t.linhas, 1):
                aj = (r["pts"] - (e.pontos[0] * r["v"] + e.pontos[1] * r["e"])) if r["v"] is not None else None
                cls.append([e.ano, k, r["clube"], _v(r["j"]), _v(r["v"]), _v(r["e"]), _v(r["d"]), _v(r["gp"]), _v(r["gc"]),
                            _v(r["pts"]), aj or "", "campeao" if k == 1 else "vice" if k == 2 else "", t.fonte,
                            f"campanha na {t.fase.lower()}" if t.fase != UNICA else ""])
        else:
            cls.append([e.ano, 1, e.campeao, "", "", "", "", "", "", "", "", "campeao",
                        "RSSSF" if e.trechos else "RSSSF (fiji2018: \"Promoted: Nasinu\")", ""])
            if vice:
                cls.append([e.ano, 2, vice, "", "", "", "", "", "", "", "", "vice", "RSSSF", "perdeu a final"])
        if e.ano == 2018:
            nomes[e.campeao]["rsssf:Nasinu"].append(e.ano)
        cl_l += cls
        clubes_ed = {j.mandante for j in jogos} | {j.visitante for j in jogos} | {r["clube"] for t in tabelas for r in t.linhas} \
            | {r[2] for r in cls} | set(e.participantes)
        incompleta = len(jogos) < esperados or any(t.linhas[0]["j"] is not None and not any(
            (j.fase, j.grupo) == (t.fase, t.grupo) for j in jogos) for t in tabelas) or bool(e.participantes) or bool(sem) or \
            e.ano in (2003, 2005, 2006, 2017)   # 2003: zona Oeste e Vanua Levu sem jogos; 2005, 2006, 2017: só os mata-matas
        if not jogos and not tabelas:
            formato = "só o campeão (sem jogos nem tabela)"
        elif not jogos:
            formato = "só as tabelas (sem jogos)" if e.ano != 1998 else "só a tabela final (só os pontos)"
        else:
            partes = []
            for f in fases:
                if f == P:
                    gs = defaultdict(set)
                    for j in jogos:
                        if j.fase == P:
                            gs[j.grupo] |= {j.mandante, j.visitante}
                    for t in tabelas:
                        if t.fase == P:
                            gs[t.grupo] |= {r["clube"] for r in t.linhas}
                    partes.append("zonas (" + ", ".join(f"{g}: {len(c)} clubes" for g, c in sorted(gs.items())) + ")")
                else:
                    js = [j for j in jogos if j.fase == f]
                    tps = {(r["clube"]) for t in tabelas if t.fase == f for r in t.linhas}
                    nome_f = {FINAL: "final nacional", UNICA: "pontos corridos", FF: "fase final", PVL: "playoff de Viti Levu",
                              FVL: "final de Viti Levu", SVA: "semifinais de Vanua Levu", FVA: "final de Vanua Levu",
                              TA: "triangular de acesso", QA: "quadrangular de acesso"}[f]
                    partes.append(nome_f + (f" ({len(tps)} clubes)" if tps else ""))
            formato = " + ".join(partes) + f"; {e.pontos[0]} pontos por vitória"
            if incompleta:
                formato = "jogos incompletos: " + formato
        obs_ed = "; ".join(x for x in (e.obs, f"repescagem com o último da 1ª divisão (fora da edição): {e.repescagem}"
                                        if e.repescagem and "subi" not in e.repescagem else
                                        (f"acesso: {e.repescagem}" if e.repescagem else "")) if x)
        fontes = ["RSSSF"] + sorted({j.fonte for j in jogos if j.fonte != "RSSSF"})
        ed_l.append([e.ano, e.ano, e.ano, e.nome, len(clubes_ed), e.pontos[0], "", "", formato, e.campeao, vice or "", "",
                     " + ".join(fontes), obs_ed, ""])
        ob_c = [f"campeão {e.campeao}" + (f" (Wikipédia: vencedores das zonas {', '.join(sorted(wv))})" if e.ano >= 2014 and wv
                                          else " (só a RSSSF)")]
        if difs:
            ob_c.append(f"{len(difs)} linhas de tabela não fecham com os jogos: " + EXPLICACOES.get(e.ano, "sem explicação"))
        co_l.append([e.ano, len(jogos), esperados, conferidas, len({d.split(':')[0] for d in difs}), n_gols, n_autor,
                     "; ".join(ob_c)])
        resumo.append((e.ano, len(jogos), esperados, n_gols, n_autor, e.campeao, vice or "-", formato, conferidas, len(difs)))
    _csv("edicoes.csv", ["temporada", "ano_inicio", "ano_fim", "nome_oficial", "num_clubes", "pontos_vitoria", "pontos_empate",
                         "pontos_derrota", "formato", "campeao", "vice", "co_campeao", "fontes", "observacao", "oficial"], ed_l)
    _csv("fases.csv", ["temporada", "ordem", "fase", "tipo", "num_grupos", "formato_serie", "criterio"], fa_l)
    _csv("partidas.csv", ["id", "temporada", "fase", "grupo", "rodada", "data", "hora", "mandante", "visitante", "gols_mandante",
                          "gols_visitante", "penaltis_mandante", "penaltis_visitante", "resultado_especial", "estadio", "cidade",
                          "publico", "fonte", "fonte_id", "gols_texto", "observacao"], pa_l)
    _csv("gols.csv", ["partida_id", "clube", "jogador", "minuto", "acrescimo", "tipo", "fonte"], go_l)
    _csv("cartoes.csv", ["partida_id", "clube", "jogador", "minuto", "acrescimo", "cor", "fonte"], [])
    _csv("classificacao_final.csv", ["temporada", "posicao", "clube", "jogos", "vitorias", "empates", "derrotas", "gols_pro",
                                     "gols_contra", "pontos", "ajuste_pontos", "situacao", "fonte", "observacao"], cl_l)
    _csv("tabelas_publicadas.csv", ["temporada", "fase", "grupo", "posicao", "nome_fonte", "clube", "jogos", "vitorias",
                                    "empates", "derrotas", "gols_pro", "gols_contra", "pontos", "fonte"], tp_l)
    _csv("artilheiros.csv", ["temporada", "jogador", "clube", "gols", "fonte"],
         [[t, j, c, g, FONTE_ART] for t, lista in ARTILHEIROS.items() for j, c, g in lista])
    _csv("conferencia.csv", ["temporada", "jogos", "jogos_esperados", "tabelas_conferidas", "tabelas_divergentes", "gols",
                             "gols_com_autor", "observacao"], co_l)
    clubes_l = []
    for c in sorted(set(nomes) | {r[2] for r in cl_l}):
        cidade, ilha = CLUBES[c]
        nf = "|".join(f"{k}:{min(a)}" + (f"-{max(a)}" if max(a) != min(a) else "") for k, a in sorted(nomes[c].items()))
        clubes_l.append([c, ilha, cidade, "FIJ", nf])
    _csv("clubes.csv", ["clube", "regiao", "cidade", "pais", "nomes_fonte"], clubes_l)
    comp = {"slug": SLUG, "nome": "2ª Divisão Fijiana", "nome_curto": "Fijiano 2ª div.", "tipo": "liga", "nivel": 2,
            "pais": "FIJ", "pais_nome": "Fiji", "regiao": None, "confederacao": "OFC", "rotulo_painel": "Fijiano 2ª divisão",
            "menu_painel": "Fiji · 2ª divisão", "do_painel": "da 2ª divisão fijiana", "o_painel": "a 2ª divisão fijiana",
            "observacao": "2º nível da liga dos distritos de Fiji (Senior Division, Premier League (Second Level), Premier "
                          "Division e, desde 2015, Senior League), nos 26 anos com fonte entre 1985 e 2026: as zonas regionais "
                          "(Norte, Oeste e Sul; Viti Levu e Vanua Levu) são os grupos da 1ª fase, e o campeão sai da final "
                          "entre os campeões das zonas (ou de um triangular/quadrangular). Até 2012 o campeão jogava a "
                          "repescagem com o último da 1ª divisão (fora da competição, só na observação); desde 2014 sobe "
                          "direto. Jogos completos em 2013 e de 2019 a 2026 (menos 2022); RSSSF, a plataforma de resultados "
                          "da federação e da OFC e a Wikipédia."}
    (PACOTE / "competicao.json").write_text(json.dumps(comp, ensure_ascii=False, indent=1), encoding="utf-8")
    relatorio(resumo, sem_total, difs_total, avisos, clubes_l, len(go_l))
    for r in resumo:
        print(r)
    print("avisos:", avisos)
    print("divergências:", len(difs_total))
    for d in difs_total:
        print("  ", d)
    print("sem resultado:", len(sem_total))


def relatorio(resumo, sem, difs, avisos, clubes_l, n_gols_autor) -> None:
    novos = [c[0] for c in clubes_l if c[0] in NOVOS]
    out = ["# Coleta: 2ª Divisão Fijiana (`fij-2`)", "",
           "Gerado por `python coleta/fij-2/importar.py`. Pacote em `data/coleta/fij-2/pacote/`.", "", "## Resumo", "",
           f"- {len(resumo)} edições (1985 a 2026), {sum(1 for r in resumo if r[1])} com jogos; {sum(r[1] for r in resumo)} jogos, "
           f"{sum(r[3] for r in resumo)} gols, {sum(r[4] for r in resumo)} com autor; {len(clubes_l)} clubes ({len(novos)} novos: "
           f"{', '.join(novos)}).",
           "- Escopo aprovado pelo Guilherme em 23/12/2026 (a recomendação da pesquisa de 22/12, "
           "`coleta/comum-oceania/pesquisa-fase3-2026-12-22.md`, seção \"Fiji\"; detalhe na docstring de "
           "`coleta/fij-2/importar.py`).",
           "- Zonas = grupos da 1ª fase; finais de zona, triangular/quadrangular e final nacional = fases seguintes; o campeão é "
           "o vencedor da final (2013: Dreketi, sem acesso; 2021: Tailevu Naitasiri, sem final; 2018: Nasinu, só se sabe que "
           "subiu; 2004: Tailevu Naitasiri, no tribunal). A repescagem com o último da 1ª divisão fica fora (observação).", "",
           "## Fontes", "",
           "- **RSSSF** (as páginas da fij-1, `data/coleta/fij-1/rsssf/`): a seção do 2º nível de cada temporada (trechos em "
           "`EDICOES`, linhas de `rsssf_oce.texto`).",
           "- **Plataforma de resultados da federação** (fijifootball.com.fj) **e da OFC** (oceaniafootball.com), em "
           "`data/coleta/fij-2/plataforma/` (`baixar.py`, leitor `plataforma.py`): as zonas de 2019 (Vanua Levu), 2020, 2025 e "
           "2026, com data, hora e estádio; 2024 só para completar hora e estádio dos jogos da RSSSF.",
           "- **Wikipédia em inglês** (`data/coleta/fij-2/wikipedia/`): a matriz de Viti Levu de 2019 (sem datas) e os "
           "vencedores das zonas desde 2014 (\"Fiji Senior League\"), para conferir o campeão; os artilheiros de 2024 e 2026 "
           "(\"2024 Fiji Senior League\", \"2026 Fiji Senior League\"), a 2ª fonte da lista da plataforma.", "",
           "## Decisões desta coleta", "",
           "- 2003: \"Naitasiri\" = Tailevu Naitasiri e \"Tailevu\" = Tailevu North (a pesquisa não recomendou; a mesma página "
           "escreve \"Tailevu Naitasiri\" no jogo de 12/11, ele estava no 2º nível desde 1982 e os dois Tailevu jogam a zona Sul "
           "nos outros anos).",
           "- 2019, Dreketi x Bua: sem placar na OFC; W.O. 3-0 pela Wikipédia (\"3-0 (WO)\"), que fecha a tabela.",
           "- 2021, Dreketi x Nadogo: \"possibly cancelled due to irrelevance\": `n/p`.",
           "- 1998: só os pontos; 3 por vitória, como a 1ª divisão (não dá para conferir).",
           "- Jogos em que a tabela publicada (a da RSSSF, igual à da própria plataforma ou à da Wikipédia) conta outro placar "
           "e um só jogo explica a diferença: \"awd\" com o placar da tabela, e o de campo na observação (2019: Bua 3-2 "
           "Seaqaqa, \"Forfeit\" na OFC, vale 0-3; Tailevu Naitasiri 0-1 Tailevu North, na matriz da Wikipédia, vale 3-0; "
           "2020: Rakiraki 2-3 Tavua, \"Forfeit\", vale 3-0; 2025: Nadogo 2-3 Dreketi, os dois com jogador irregular, vale "
           "0-0; Seaqaqa 1-1 Taveuni vale 3-0).",
           "- A matriz da Wikipédia de 2019 e os jogos da OFC somam 72 jogos e 254 gols, como o quadro da página da Wikipédia.",
           "- A plataforma escreve o placar com os pênaltis somados na final de 2026 (\"8:9\"): a final vem da RSSSF (2-2, 6-7 "
           "nos pênaltis) em todos os anos.", "",
           "## Conferência das tabelas", "",
           *([f"- {d}" for d in difs] or ["- todas as tabelas com jogos fecham."]),
           *[f"- **{a}, explicação:** {t}." for a, t in EXPLICACOES.items()], "",
           "## Avisos", "", *([f"- {a}" for a in avisos] or ["- nenhum."]), "",
           "## Jogos sem resultado na RSSSF (ficam de fora)", "", *([f"- {x}" for x in sem] or ["- nenhum"]), "",
           "## Edição a edição", "",
           "| Ano | Jogos | Esperados | Gols | Com autor | Campeão | Vice | Tabelas conferidas | Formato |",
           "|---|---|---|---|---|---|---|---|---|"]
    out += [f"| {a} | {n} | {esp} | {g} | {au} | {c} | {v} | {tc} | {fm} |" for a, n, esp, g, au, c, v, fm, tc, _ in resumo]
    out += ["", "## Observações por edição", ""]
    out += [f"- **{e.ano}:** " + "; ".join(x for x in (e.obs, e.repescagem) if x) + "." for e in EDICOES if e.obs or e.repescagem]
    out += ["", "## O que não deu para coletar", "",
            "- 1982, 1984, 1991, 1993, 1994, 1996, 2001, 2011 e 2012: só se sabe quem jogou a repescagem (fora); 1977-1981, 1983, "
            "1987-1990, 1992, 1995, 1997, 2000 e 2002: nada.",
            "- Jogos das zonas de 1985, 1986, 1998, 2004-2006, 2014-2017 e 2022 (só tabelas ou nada); parte dos jogos de 1999, "
            "2003, 2007-2010; a zona de Vanua Levu de 2007-2009 (só o vencedor); 2018 só o campeão.",
            "- Público e cartões; artilheiros só de 2024 e 2026, os anos em que a lista das zonas da plataforma e a Wikipédia "
            "fecham (D-75); autores dos gols só em alguns mata-matas da RSSSF.", ""]
    RELATORIO.write_text("\n".join(out), encoding="utf-8")


if __name__ == "__main__":
    main()
