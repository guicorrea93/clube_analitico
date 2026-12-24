"""Edições do campeonato nacional do Congo (Brazzaville) (cgo-1): de 1961 a 2025, como a lista de campeões da RSSSF.

Escopo (pesquisa de 16/12/2026, aprovada pelo Guilherme em 16/12; registrada em coleta/comum-africa/COMECE-AQUI.md): o
campeonato nacional desde a independência, como a lista da RSSSF (kongchamp.html, "since independence"): 49 campeões e
4 edições sem campeão (1994, abandonado pela guerra civil; 2014 e 2015, abandonados; 2025, o "ad hoc tournament"
abandonado), 53 edições. Os anos sem campeonato (1962-66, 1972, 1974, 1992-93, 1999) não são edição. Ficam de fora o
campeonato do Moyen-Congo (1953 e 1958, "prior to independence"), o Stanley Pool (1923-50), os regionais, a copa, a
supercopa e as divisões de baixo.

Formato: playoff entre os campeões regionais (1961 a 1977/78, 1995 a 2008, 2010 a 2012) ou liga nacional (1979 a 1991,
2009, 2013 em diante). Temporadas como a lista: ano civil, fora 1970/71, 1977/78, 1981/82, 1982/83, 2018/19, 2019/20,
2021/22, 2022/23 e 2023/24.

Fontes dos jogos por edição:
- trechos: [(página da RSSSF, linha inicial, linha final)]: cada página traz também a liga de Brazzaville (LIFOBRA), as
  ligas regionais, a copa e as repescagens; o trecho do campeonato nacional vai com as linhas de cada página.
- parcial: a classificação só com a ordem e os pontos ("Final Standings", 1979 a 1991; "Final Ranking" de 2002).
Pontos: como as tabelas da RSSSF contam (Edicao.pontos): 2-1-0 até 1991 (CGO1-007), 3-1-0 depois.
"""
from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent.parent
SLUG = "cgo-1"
PASTA_DADOS = RAIZ / "data" / "coleta" / SLUG
PACOTE = PASTA_DADOS / "pacote"
RELATORIO = RAIZ / "docs" / "coleta" / f"{SLUG}.md"

# título que encerra o trecho do campeonato nacional (quando a edição não dá a linha final): a copa, a liga de
# Brazzaville, as repescagens e as outras divisões
FIM_PADRAO = (r"^(?![\d\s])(?:[^\[(]*\b(?-i:Coupe|Cup|Ligue de|Ligue 2|LIFOBRA|Promotion/Relegat|Championnat Communal)\b|"
              r"Top ?[Ss]corers?\b|list of champions|About this document)")


@dataclass
class Edicao:
    temporada: str                      # "1961", "1970/71", "2018/19"
    ano_inicio: int
    ano_fim: int
    trechos: list[tuple[str, int, int | None]]
    nome_oficial: str
    campeao_rsssf: str = ""
    obs: str = ""
    fases: list[tuple[str, str]] = field(default_factory=list)
    nomes: dict[str, str] = field(default_factory=dict)
    soma_de: list[str] = field(default_factory=list)              # (não usado)
    wiki: int | None = None                                       # (não usado)
    hist: str = ""                                                # (não usado)
    ogol: int | None = None
    espn: tuple[str, str] | None = None                           # (não usado)
    tabelas: list[tuple[str, int, int | None]] = field(default_factory=list)
    matriz: str | None = None
    parcial: tuple[str, int, int] | None = None
    cancelada: str = ""
    incompleta: str = ""
    sistema: tuple[int, int, int] = (3, 1, 0)
    ogol_id: int | None = None                                    # (o ogol não tem a liga)
    ogol_fases: dict[str, tuple[str, str]] = field(default_factory=dict)

    @property
    def pontos(self) -> tuple[int, int, int]:
        return self.sistema

    @property
    def pontos_vitoria(self) -> int:
        return self.pontos[0]

    @property
    def sem_jogos(self) -> bool:
        return not self.trechos and self.ogol is None and self.matriz is None


_LISTA = (["1961", "1967", "1968", "1969", "1970/71", "1973", "1975", "1976", "1977/78", "1979", "1980", "1981/82",
           "1982/83"] + [str(a) for a in range(1983, 1992)] + ["1994", "1995", "1996", "1997", "1998"]
          + [str(a) for a in range(2000, 2019)] + ["2018/19", "2019/20", "2021", "2021/22", "2022/23", "2023/24", "2025"])
# (página, linha inicial, linha final) do campeonato nacional em cada página
_TRECHO: dict[str, tuple[str, int, int | None]] = {
    "1976": ("kong76", 0, 42), "1998": ("kong98", 68, None), "2000": ("kong00", 0, 49), "2001": ("kong01", 0, 67),
    "2002": ("kong02", 0, 115), "2003": ("kong03", 0, 92), "2004": ("kong04", 0, 32), "2005": ("kong05", 0, 99),
    "2006": ("kong06", 0, 62), "2007": ("kong07", 0, 200), "2008": ("kong08", 860, 1004), "2009": ("kong09", 0, 780),
    "2010": ("kong2010", 20, 123), "2011": ("kong2011", 20, 82), "2012": ("kong2012", 20, 90),
    # (2015: até antes da repescagem de acesso entre clubes da 2ª divisão, "Promotion Playoff", e do "CAF Playoff", que
    # não são da liga, plano 2.2; CGO1-004)
    "2013": ("kong2013", 18, 595), "2014": ("kong2014", 20, 361), "2015": ("kong2015", 16, 360),
    "2016": ("kong2016", 16, 739), "2017": ("kong2017", 0, None), "2018": ("kong2018", 16, 519),
    "2018/19": ("kong2019", 16, 385), "2019/20": ("kong2020", 0, 378), "2021": ("kong2021", 0, 381),
    "2021/22": ("kong2022", 16, 395), "2022/23": ("kong2023", 16, 387), "2023/24": ("kong2024", 16, 404),
    "2025": ("kong2025", 0, 365),
}
# 1979 a 1991: a classificação só com a ordem e os pontos ("Final Standings"); os jogos que a página traz vêm antes dela
_STANDINGS: dict[str, tuple[str, int, int]] = {
    "1979": ("kong79", 12, 28), "1980": ("kong80", 12, 27), "1981/82": ("kong81", 13, 29), "1982/83": ("kong83", 18, 35),
    "1983": ("kong83a", 12, 25), "1984": ("kong84", 12, 25), "1985": ("kong85", 12, 27), "1986": ("kong86", 13, 28),
    "1987": ("kong87", 12, 27), "1988": ("kong88", 20, 35), "1989": ("kong89", 14, 29), "1990": ("kong90", 12, 27),
    "1991": ("kong91", 17, 34),
}


def _edicao(t: str) -> Edicao:
    a0 = int(t[:4])
    a1 = int(t[:2] + t[-2:]) if "/" in t else a0
    tr = _TRECHO.get(t)
    return Edicao(t, a0, a1, [tr] if tr else [], "Championnat National" if a0 < 2013 else "Ligue 1")


EDICOES: list[Edicao] = [_edicao(t) for t in _LISTA]
_POR = {e.temporada: e for e in EDICOES}
for _x in EDICOES:
    if not _x.trechos:
        _x.obs = "a RSSSF só traz o campeão e o vice"
    # 2 pontos por vitória até 1991 (a Wikipédia fr de 1979 a 1991, "Victoire : 2 points"; a soma dos pontos das tabelas
    # é 2 x jogos em 1980 e de 1983 a 1991); 3 de 2002 em diante (CGO1-007). 1994 a 2001 sem tabela: fica o 3-1-0
    if _x.ano_inicio <= 1991:
        _x.sistema = (2, 1, 0)

# ------------------------------------------------------------------------------------------------ fonte de cada período
for _t, (_pg, _i, _f) in _STANDINGS.items():
    _POR[_t].parcial = (_pg, _i, _f)
    # os jogos que a página traz antes da classificação (só 1982/83, 1988 e 1991; 1989 logo abaixo)
    _POR[_t].trechos = [(_pg, 0, _i)] if _t in ("1982/83", "1988", "1991") else []
    _POR[_t].obs = "a RSSSF só traz a classificação final com os pontos"
_POR["1989"].trechos = [("kong89", 29, 61)]   # (rodadas 1 a 4, entre as duas cópias da classificação)
for _t in ("1982/83", "1988", "1989", "1991"):
    _POR[_t].incompleta = "jogos incompletos (só os resultados que a página traz)"
_POR["2002"].parcial = ("kong02", 94, 112)    # "Final Ranking" dos 15 clubes (os grupos e o mata-mata não dão a ordem toda)
_POR["2000"].parcial = ("kong00", 31, 37)     # "Top of Final Table" (só os 3 primeiros)
_POR["2000"].incompleta = "jogos incompletos (só os resultados conhecidos)"
# "Olympic" e "CARA" sozinhos nos jogos: o da tabela do ano (a cidade ao lado da linha: "4.Olympic ... (Nkayi)",
# "3.CARA Lékana ... (Djambala)")
# (2002: "Patronage" sozinho nos jogos do grupo D é o Patronage d'Impfondo, "3.Patronage de Impfondo 3 1 0 2 5-15 3": os
# 5-0, 0-5 e 0-10 dele; o Patronage Sainte-Anne não jogou a 2002, CGO1-008)
_POR["2002"].nomes = {"Olympic": "Olympic de Nkayi", "CARA": "CARA de Djambala", "Patronage": "Patronage d'Impfondo"}
# (2003: o "Inter" do grupo A é o "3.Inter Club ... [Ouesso]" da tabela, CGO1-009; o "Abeilles ... [Lékana]" do grupo D
# é o Abeilles de Lékana, dos Plateaux, à parte do de Pointe-Noire, decisão D-104 a, CGO1-016)
_POR["2003"].nomes = {"Olympic": "Olympic de Nkayi", "Olympique": "Olympic de Nkayi", "Inter": "Inter Club de Ouesso",
                      "Inter Club": "Inter Club de Ouesso", "Abeilles": "Abeilles de Lékana"}
# (1989: o "Kotoko de Mfoa" das rodadas 1 a 4 é o CS Kahounga da tabela de 12, decisão D-104 c, CGO1-018: o Kotoko caiu
# em 1988 e jogou a repescagem de acesso de 1989; a nota vai em cada jogo, explicacoes.CORRIGE)
_POR["1989"].nomes = {"Kotoko de Mfoa": "CS Kahounga"}
# (1991: o "Final Match" é a última rodada da liga, adiada duas vezes, não uma final, CGO1-011)
_POR["1991"].fases = [(r"^Final Match\b", "")]
_POR["2008"].nomes = {"Olympic": "Olympic de Mouyondzi"}   # (poule A do grupo 2: "Olympic de Mouyondzi" na tabela)
# (2008: o desempate da poule B de Pointe-Noire, ASP x TP Zala, vai com a fase no explicacoes.CORRIGE: com o título como
# fase, as tabelas de baixo ficavam na fase "Desempate do grupo", CGO1-010)
# 2003, 2008, 2009: a página não traz alguns jogos (os das tabelas dos grupos que faltam); 2002 completa (os jogos do
# Patronage d'Impfondo são os do "Patronage", CGO1-008)
_POR["2003"].incompleta = "jogos incompletos (faltam 4 jogos dos grupos A e B)"
_POR["2008"].incompleta = "jogos incompletos (falta o Inter Club de Brazzaville x Engouali d'Ewo da poule D)"
_POR["2009"].incompleta = "jogos incompletos (falta 1 jogo, de Inter Club de Nkayi x JS Bougainvillées)"
# 2011 e 2012: as poules de Brazzaville e de Pointe-Noire, na RSSSF, só com as tabelas; os jogos das poules vêm do
# Soccerway (só os do fim da temporada, que a página dele mostra: ler_rsssf.SOCCERWAY_POULES, CGO1-019) e o playoff do
# título, da RSSSF
for _t in ("2011", "2012"):
    _POR[_t].incompleta = ("jogos incompletos (o playoff do título pela RSSSF; das poules, só os jogos do fim da temporada, "
                           "pelo Soccerway; a classificação é a das tabelas da RSSSF)")
# não terminados
_POR["1994"].cancelada = "abandonado na metade (guerra civil), sem campeão"
_POR["1994"].obs = ("a página traz depois um torneio de copa (\"precise name and status not known\") com fase final: não é o "
                    "campeonato e fica fora")
_POR["2014"].cancelada = "abandonado, sem campeão"
_POR["2015"].cancelada = "abandonado, sem campeão"
# (2025: o aviso de torneio não reconhecido, decisão D-105 A / D-10)
_POR["2025"].cancelada = ("torneio \"ad hoc\" em duas zonas, organizado pela comissão ad hoc do ministério dos esportes; "
                          "não reconhecido pela FECOFOOT, CAF e FIFA; abandonado, sem campeão")
