"""Edições do campeonato de Seicheles (sey-1): de 1979 a 2025/26, como a lista de campeões da RSSSF.

Escopo (pesquisa de 24/12/2026, aprovada pelo Guilherme em 24/12, opção A em todas as decisões; registrada em
coleta/comum-africa/COMECE-AQUI.md): a 1ª divisão de Seicheles desde 1979, como a lista da RSSSF (tabless/seychamp.html,
"Number of Titles (45 (of which 1 shared, so 46 winners); since 1979)") e as Wikipédias en, fr e pt (fundação em
1979): 46 edições, 45 com campeão e a 2020/21 (abandonada pela Covid-19) sem campeão. Decisões do Guilherme (24/12):
- o 1976 (Juventus Rangers, que a RSSSF não conta) fica de fora; 1941-75 e 1977-78 (campeão desconhecido; colônia até
  1976) também; 1993 não teve competição;
- a era da regionalização (1982 a 1992, times de distrito) e a "classification league" de 1994 entram como edições
  normais (a lista oficial conta esses títulos);
- 2019 (temporada de transição, "no official championship", duas mini-ligas) fica de fora;
- 2002: título dividido, La Passe campeão (1º na tabela) e St Michel United co-campeão;
- de 2020/21 a 2022/23 entram todas as fases (os grupos Mahé e Inner-Island, a fase final e os playoffs de baixo), com
  o campeão e a classificação pela fase final;
- Saint Louis (até 2006), Sunshine e Saint Louis Suns United (a fusão de 2007) separados, como na lista da RSSSF; Mont
  Fleuri (1982 e 1984) diferente do Foresters;
- os W.O. de 2019/20 (data fictícia de 30/06) entram como resultado decidido fora de campo, sem data.
Ficam de fora as copas, a 2ª e a 3ª divisão, as ligas regionais e o play-off de acesso entre o penúltimo da 1ª divisão
e o vice da 2ª ("Promotion/Relegation Playoff", pela regra da moz-1).

Temporadas: ano civil de 1979 a 2018 (sem 1993); duas metades de 2019/20 a 2025/26 (rótulos da RSSSF; a página sey2020
é a 2019/20, a sey2026 a 2025/26).

Fontes dos jogos por edição: a página de cada temporada da RSSSF (sey88, sey90, sey94 ... sey99, sey00 ... sey09,
sey2010 ... sey2026). trechos: [(página, linha inicial, linha final)]; linha inicial 0: logo depois do título da 1ª
divisão ("First Division", "Barclays League Division One", "Seypearl Premier League", "Premier League"; até 2006 a
página começa direto na tabela); linha final None: a copa, o play-off de acesso ou outra competição (FIM_SEMPRE). De
1979 a 1996 a RSSSF não tem jogos (1988, 1990, 1994 e 1995 só com a tabela). O ogol ("Liga Seicheles") tem os jogos de
2010 a 2013, 2017, 2018, 2019/20, 2021/22 (só a fase final) e 2022/23 (só a fase final): 2ª fonte (data e placar),
casado em outras_fontes.
"""
from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent.parent
SLUG = "sey-1"
PASTA_DADOS = RAIZ / "data" / "coleta" / SLUG
PACOTE = PASTA_DADOS / "pacote"
RELATORIO = RAIZ / "docs" / "coleta" / f"{SLUG}.md"

# título que encerra o trecho da 1ª divisão numa página de temporada: as copas ou outra competição (depois da primeira
# tabela ou jogo)
FIM_PADRAO = (r"^(?![\d\s])(?!NB\b)(?:[^\[(]*\b(?-i:Cup|Cups|Division Two|Division Three|Second Level|Third Level|"
              r"Second Division|Third Division|Championship One|Championship Two)\b|list of champions|About this document)")


@dataclass
class Edicao:
    temporada: str                      # "1979", "2019/20"
    ano_inicio: int
    ano_fim: int
    trechos: list[tuple[str, int, int | None]]
    nome_oficial: str
    campeao_rsssf: str = ""
    co_campeao: str = ""                                          # título dividido (2002)
    obs: str = ""
    fases: list[tuple[str, str]] = field(default_factory=list)
    nomes: dict[str, str] = field(default_factory=dict)
    soma_de: list[str] = field(default_factory=list)              # (não usado)
    wiki: int | None = None                                       # (não usado)
    hist: str = ""                                                # (não usado)
    ogol: int | None = None                                       # (o ogol não é a base de nenhuma edição)
    espn: tuple[str, str] | None = None                           # (não usado)
    tabelas: list[tuple[str, int, int | None]] = field(default_factory=list)
    matriz: str | None = None
    parcial: tuple[str, int, int] | None = None
    cancelada: str = ""
    incompleta: str = ""
    sistema: tuple[int, int, int] = (3, 1, 0)
    ogol_id: int | None = None                                    # edição do ogol (2ª fonte: data e placar)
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


_LISTA = ([str(a) for a in range(1979, 2019) if a != 1993]
          + ["2019/20", "2020/21", "2021/22", "2022/23", "2023/24", "2024/25", "2025/26"])
# páginas da RSSSF com jogos (de 1997 em diante; 1996 só com o campeão e o play-off de acesso)
_PAG = {str(a): f"sey{a % 100:02d}" for a in range(1997, 2010)}
_PAG.update({str(a): f"sey{a}" for a in range(2010, 2019)})
_PAG.update({f"{a - 1}/{a % 100:02d}": f"sey{a}" for a in range(2020, 2027)})
# rótulo da lista de campeões da RSSSF -> rótulo da edição (a lista já usa os mesmos rótulos)
ROTULO_LISTA: dict[str, str] = {}


def _nome(t: str) -> str:
    a = int(t[:4])
    return ("First Division" if a < 2008 else "Barclays League Division One" if a < 2019 else
            "Seypearl Premier League" if a < 2021 else "Premier League")


def _edicao(t: str) -> Edicao:
    a0 = int(t[:4])
    a1 = int(t[:2] + t[-2:]) if "/" in t else a0
    if a1 < a0:
        a1 += 100
    pg = _PAG.get(t, "")
    return Edicao(t, a0, a1, [(pg, 0, None)] if pg else [], _nome(t))


EDICOES: list[Edicao] = [_edicao(t) for t in _LISTA]
_POR = {e.temporada: e for e in EDICOES}

# ------------------------------------------------------------------------------------------- 1979 a 1996: sem jogos
# 1979 a 1987, 1989, 1991, 1992 e 1996: só o campeão (sem página, ou página só com o campeão)
for _t in [str(a) for a in range(1979, 1988)] + ["1989", "1991", "1992"]:
    _POR[_t].obs = "a RSSSF só traz o campeão (não há página da temporada)"
_POR["1996"].obs = ("a página da RSSSF só traz o campeão (Saint Michel United) e o play-off de acesso (Bel Air x Ascot, "
                    "fora da coleta)")
for _t in [str(a) for a in range(1982, 1993)]:
    _POR[_t].obs = ("era da regionalização (\"time of regionalisation\"): a liga era disputada por times de distrito; "
                    + (_POR[_t].obs or ""))
# 1988: tabela final só com jogos, gols e pontos (sem vitórias, empates e derrotas)
_POR["1988"].parcial = ("sey88", 0, 0)
_POR["1988"].obs = ("era da regionalização (\"time of regionalisation\"): times de distrito; a tabela final da RSSSF só "
                    "traz jogos, gols e pontos, e a página avisa que ela não fecha (\"2 points less than fits; total goal "
                    "difference -3\")")
# 1990: tabela final de 10, o 10º sem nome ("[unknown]  18  -38  4")
_POR["1990"].parcial = ("sey90", 0, 0)
_POR["1990"].obs = ("era da regionalização (\"time of regionalisation\"): times de distrito; a tabela final da RSSSF tem 10 "
                    "times, mas o 10º vem sem nome (\"[unknown]\", 18 jogos, saldo -38, 4 pontos) e fica de fora")
# 1994: a "classification league" (21 times); a página só traz os 12 primeiros
_POR["1994"].tabelas = [("sey94", 0, None)]
_POR["1994"].obs = ("\"classification league\" de 21 times, depois da volta dos clubes; a página só traz a parte de cima da "
                    "tabela (12 times; os outros 9, \"with far worse records\", caíram: Mont Buxton, Mont Fleuri, Anse "
                    "Royale, Grande Anse, Western Tigers, Foresters, Anse-aux-Pins, Bel Ombre e La Passe); a página não "
                    "sabe por que o Beau Vallon tem 31 pontos (\"[33?]\") nem por que o Plaisance está em 9º, e não em 7º")
# 1995: a linha do St. Louis não fecha (14 + 2 + 7 = 23 jogos, de 22): a tabela entra como classificação incompleta,
# para não perder a linha (ela fica só com os jogos, os gols e os pontos)
_POR["1995"].parcial = ("sey95", 0, 0)
_POR["1995"].obs = ("a RSSSF só traz a tabela final (\"Reported Final Table\"), que não fecha (\"total GD -15\"; o Falcons "
                    "com a nota \"[5 9 7 24?]\"); a linha do St. Louis também não fecha (14 vitórias, 2 empates e 7 derrotas "
                    "em 22 jogos) e fica só com os jogos, os gols e os pontos")

# ------------------------------------------------------------------------------------- 1997 a 2003: jogos incompletos
for _t in ("1997", "1998", "1999", "2001", "2003"):
    _POR[_t].incompleta = "jogos incompletos (só os resultados que a página traz)"
_POR["1997"].obs = ("a página só traz a tabela final e três resultados (dois deles só com o vencedor); a linha do Western "
                    "Tigers não fecha (5 vitórias, 3 empates e 8 derrotas em 18 jogos; a página: \"2 more losses than "
                    "wins\"), e a classificação é a da página, com os jogos e os pontos dele")
# (a linha do Western Tigers não fecha: a tabela entra como classificação incompleta, para não perder a linha)
_POR["1997"].parcial = ("sey97", 0, 0)
_POR["1998"].obs = "a página só traz a tabela final e 18 resultados"
_POR["1999"].obs = "a página traz a tabela final e 84 dos 112 resultados"
_POR["2001"].obs = "a página traz a tabela final e 77 dos 112 resultados"
_POR["2003"].obs = "a página traz a tabela final e 90 resultados, alguns sem os gols"
# 2015: a página para em 17 das 18 rodadas (84 dos 90 jogos) e não sabe se o resto foi jogado; a tabela é a dos 84
_POR["2015"].obs = ("a página traz 84 dos 90 jogos e a tabela deles (17 das 18 rodadas): \"unclear whether any of the remaining "
                    "matches were played\"; ninguém caiu (a liga passou a 12 clubes em 2016)")
# 2016: "Table (based on known results)": faltam 7 jogos ("tba") e os 10 do Plaisance no returno, dados 0-2 contra ele
# depois da exclusão, aparecem como folga do adversário (sem o mando)
_POR["2016"].incompleta = "jogos incompletos (só os resultados que a página traz)"
_POR["2016"].obs = ("a tabela da página é \"based on known results\": faltam 7 jogos (\"tba\") e os 10 jogos do Plaisance no "
                    "returno, dados 0-2 contra ele depois da exclusão (\"indicated as byes for their opponents\"), que a "
                    "página não lista (sem o mando, ficam de fora); a classificação é a tabela da página")
# 2021/22: o play-off de acesso ("Promotion/Relegation Playoff", Mont Fleuri x Real Maldives, cancelado) fica no meio
# dos playoffs de baixo: fica de fora, e o "Inner-Island Bottom Playoff" de depois dele volta
_POR["2021/22"].trechos = [("sey2022", 0, 446), ("sey2022", 459, 497)]

# 2 pontos por vitória até 1994 (as tabelas de 1990 e 1994 fecham com 2; as de 1995 em diante, com 3)
for _x in EDICOES:
    if _x.ano_fim <= 1994:
        _x.sistema = (2, 1, 0)

# título dividido (decisão do Guilherme, 24/12: opção A)
_POR["2002"].co_campeao = "Saint Michel United"
_POR["2002"].obs = ("título dividido: a federação declarou campeões o La Passe e o St Michel United (\"[shared]\"), depois "
                    "que o Anse Réunion x St Michel não foi jogado; o La Passe, 1º na tabela, fica como campeão e o St "
                    "Michel como co-campeão")

# 2020/21: abandonada pela Covid-19
_POR["2020/21"].cancelada = ("temporada abandonada em 25/02/2021 pela Covid-19 (\"abandoned\"), sem campeão: ficam as "
                             "tabelas dos dois grupos na interrupção, e o playoff final foi cancelado")


# ----------------------------------------------------------------------------------------------------- edições do ogol
def _liga_ogol() -> None:
    import json
    arq = PASTA_DADOS / "ogol" / "edicoes.json"
    if not arq.exists():
        return
    por_temp = {x["temporada"]: x["id"] for x in json.loads(arq.read_text(encoding="utf-8"))}
    for e in EDICOES:
        e.ogol_id = por_temp.get(e.temporada)


_liga_ogol()
