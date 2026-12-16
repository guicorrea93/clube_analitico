"""Edições do campeonato nacional do Senegal (sen-1): de 1959/60 a 2025/26, como a lista de campeões da RSSSF.

Escopo (pesquisa de 16/12/2026, aprovada pelo Guilherme em 16/12; registrada em coleta/comum-africa/COMECE-AQUI.md): o
campeonato nacional desde a independência, como a lista da RSSSF (tabless/senechamp.html, "since independence"): 62
títulos, de 1959/60 ("1960") a 2025/26. Decisões do Guilherme (16/12, opção A nas duas):
- o campeonato de antes da independência (1955/56 a 1958/59, "before independence") fica de fora, como na Guiné;
- 1965 ("not awarded") e 2019/20 ("abandoned", covid-19) entram como edições sem campeão: 64 edições.
1961 a 1963 ("not disputed") não são edição. 1966: a RSSSF dá a Saint-Louisienne ("some sources list Olympique (Thiès) as
1966 champions", como a Wikipédia en): vale a RSSSF, com a nota (como a D-44 e a gui-1). Ficam de fora a 2026/27 (em
andamento), as copas e as divisões de baixo.

Temporadas como as páginas da RSSSF (ano civil ou duas metades, como a página do ano); a lista usa o ano do fim: o
"1960" é a 1959/60, o "1989" a 1988/89, o "2001" a 2000/01 ... o "2026" a 2025/26 (ROTULO_LISTA).

Fontes dos jogos por edição:
- trechos: [(página da RSSSF, linha inicial, linha final)]; linha inicial 0: logo depois do título da 1ª divisão
  ("Championnat National de 1ère Division", "Championnat Professionnel Ligue 1", "Ligue 1"; as páginas de 2010 em diante
  repetem o título no índice do topo); linha final None: a copa ou outra divisão (FIM_PADRAO).
- o ogol (Ligue 1) tem os jogos de 2010/11 a 2025/26: a base dos jogos de 2010/11 e 2011/12 (a RSSSF só traz a tabela
  e poucos jogos) e a 2ª fonte (data e placar) dos outros anos, casado em outras_fontes.
Pontos: 3-2-1 em 1959/60 (a página: "3-2-1 points system"); 2-1-0 de 1964 a 1990/91 (as tabelas de 1981 e 1990/91 contam
assim); 3-1-0 desde 1991/92.
"""
from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent.parent
SLUG = "sen-1"
PASTA_DADOS = RAIZ / "data" / "coleta" / SLUG
PACOTE = PASTA_DADOS / "pacote"
RELATORIO = RAIZ / "docs" / "coleta" / f"{SLUG}.md"

# título que encerra o trecho da 1ª divisão numa página de temporada: as copas ou outra divisão (a nota "NB: ...
# qualified for CAF Confederations Cup", 2008, não)
FIM_PADRAO = (r"^(?![\d\s])(?!NB\b)(?:[^\[(]*\b(?-i:Cup|Coupe|Ligue 2|National ?[12]?|Nationale [12]|Second Level|Ligues? "
              r"R[ée]gionales?|Regional Leagues)\b|list of champions|About this document)")


@dataclass
class Edicao:
    temporada: str                      # "1959/60", "1965", "2000/01", "2021"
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
    ogol: int | None = None                                       # edição do ogol que é a base dos jogos (2010/11, 2011/12)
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


def _duas(a: int) -> str:
    return f"{a}/{(a + 1) % 100:02d}"


_LISTA = (["1959/60", "1964", "1965"] + [str(a) for a in range(1966, 1989)]
          + ["1988/89", "1990", "1990/91", "1991/92", "1992/93", "1993/94"] + [str(a) for a in range(1995, 2001)]
          + [_duas(a) for a in range(2000, 2004)] + ["2005", "2006", "2006/07", "2008", "2009", "2010", "2010/11",
          "2011/12", "2013"] + [_duas(a) for a in range(2013, 2020)] + ["2021"] + [_duas(a) for a in range(2021, 2026)])
_PAG = {"1959/60": "sene60", "1981": "sene81", "1982": "sene82", "1984": "sene84", "1988/89": "sene89",
        "1990/91": "sene91", "1991/92": "sene92", "1992/93": "sene93", "1993/94": "sene94", "2006/07": "sene07",
        "2010/11": "sene2011", "2011/12": "sene2012", "2013": "sene2013", "2021": "sene2021"}
_PAG.update({str(a): f"sene{a % 100:02d}" for a in (1995, 1996, 1997, 1998, 1999, 2000, 2005, 2006, 2008, 2009)})
_PAG.update({_duas(a - 1): f"sene{a % 100:02d}" for a in (2001, 2002, 2003, 2004)})
_PAG["2010"] = "sene2010"
_PAG.update({_duas(a - 1): f"sene{a}" for a in list(range(2014, 2021)) + list(range(2022, 2027))})
# rótulo da lista de campeões da RSSSF -> rótulo da edição (a lista usa o ano do fim; a página dá as duas metades)
ROTULO_LISTA = {"1960": "1959/60", "1989": "1988/89", "1991": "1990/91", "1992": "1991/92", "1993": "1992/93",
                "1994": "1993/94", "2007": "2006/07", "2011": "2010/11", "2012": "2011/12",
                **{str(a): _duas(a - 1) for a in (2001, 2002, 2003, 2004)},
                **{str(a): _duas(a - 1) for a in list(range(2014, 2021)) + list(range(2022, 2027))}}


def _edicao(t: str) -> Edicao:
    a0 = int(t[:4])
    a1 = int(t[:2] + t[-2:]) if "/" in t else a0
    if a1 < a0:
        a1 += 100
    pg = _PAG.get(t, "")
    return Edicao(t, a0, a1, [(pg, 0, None)] if pg else [], "Division 1" if a0 < 2009 else "Ligue 1")


EDICOES: list[Edicao] = [_edicao(t) for t in _LISTA]
_POR = {e.temporada: e for e in EDICOES}
for _x in EDICOES:
    if not _x.trechos:
        _x.obs = "a RSSSF só traz o campeão"

# ------------------------------------------------------------------------------------------------ decisões e notas
_POR["1965"].cancelada = "título não atribuído (\"not awarded\"), sem campeão"
_POR["1965"].obs = "a RSSSF só diz que o título não foi atribuído (decisão do Guilherme, 16/12/2026: entra sem campeão)"
_POR["2019/20"].cancelada = "campeonato abandonado (covid-19), sem campeão"
_POR["1966"].obs = ("a RSSSF só traz o campeão; \"some sources list Olympique (Thiès) as 1966 champions\" (a Wikipédia en "
                    "também): vale a RSSSF (decisão do Guilherme, 16/12/2026, como a D-44)")
_POR["1964"].obs = ("a RSSSF só traz o campeão; \"some sources list US Rail (Thiès) as 1962 champions but omit the 1964 "
                    "title of Olympique (Thiès)\": vale a RSSSF")

# ------------------------------------------------------------------------------------------------ fonte de cada período
# 1959/60: só uma tabela da 5ª rodada e o campeão; 1982 e 1984: o topo da tabela final; 1981 e 1990/91: só a tabela final
_POR["1959/60"].trechos = []
_POR["1959/60"].obs = "a RSSSF só traz o campeão e uma tabela depois da 5ª rodada (3-2-1 pontos)"
for _t in ("1982", "1984"):
    _POR[_t].trechos = []
for _t in ("1981", "1990/91"):
    _POR[_t].tabelas, _POR[_t].trechos = _POR[_t].trechos, []
    _POR[_t].obs = "a RSSSF só traz a tabela final"
_PARCIAL = {"1982": ("sene82", 15, 17), "1984": ("sene84", 15, 29), "1988/89": ("sene89", 188, 204),
            "1992/93": ("sene93", 483, 498), "1997": ("sene97", 166, 181), "1998": ("sene98", 15, 30)}
# 1988/89 a 1998: rodadas que faltam ("Round 10" é a primeira de 1988/89), jogos só com o vencedor ("bt", "lt"), tabelas
# sem alguns gols ("w/o some goals") e tabelas finais só com os jogos e os pontos
for _t in ("1988/89", "1991/92", "1992/93", "1996", "1997", "1998"):
    _POR[_t].incompleta = "jogos incompletos (só os resultados que a página traz)"
_POR["1988/89"].obs = "a página começa na 10ª rodada; a classificação é a tabela final, só com os pontos"
_POR["1991/92"].obs = ("muitos jogos sem os gols (\"missing goals for various matches\"); a classificação é a tabela final "
                       "reportada")
_POR["1992/93"].obs = ("a classificação é a tabela final, só com os jogos e os pontos; o Dial Diop SC foi desclassificado "
                       "depois de dois W.O., com os jogos anulados; não houve rebaixamento")
_POR["1996"].obs = ("dois grupos de 8 e a final entre os vencedores (Sonacos 3-0 e 0-1 ASC La Linguère); a página traz as "
                    "tabelas depois da 13ª rodada (a 14ª sem resultados) e a fase final sem as semifinais")
_POR["1997"].obs = "a classificação é a tabela final, só com os jogos e os pontos"
_POR["1998"].obs = ("a classificação é a tabela final \"reportada\", só com os jogos e os pontos; o ASC La Linguère e a ESO "
                    "(US Ouakam) caíram (o protesto da Linguère foi recusado depois do fim da temporada)")
for _t, _pc in _PARCIAL.items():
    _POR[_t].parcial = _pc
_POR["1982"].obs = "a RSSSF só traz os dois primeiros da tabela final"
_POR["1984"].obs = "a RSSSF só traz a tabela final com os pontos (os números completos só do campeão)"
# 1993/94: dois grupos e a final; só a 1ª rodada e a final ("No more data")
_POR["1993/94"].incompleta = "jogos incompletos (só os resultados que a página traz)"
_POR["1993/94"].obs = ("dois grupos de 10 e a final entre os vencedores (Ndiambour 0-0 Rail, 4-3 nos pênaltis); a página só "
                       "traz a 1ª rodada e a final")

# ---------------------------------------------------------------------------------------------------- sistema de pontos
for _x in EDICOES:
    if _x.ano_inicio <= 1990:
        _x.sistema = (2, 1, 0)
_POR["1959/60"].sistema = (3, 2, 1)


# ----------------------------------------------------------------------------------------------------- edições do ogol
# o ogol rotula por duas metades: os anos de um ano só da RSSSF ("2013", "2021") são "2012/13", "2020/21"
def _liga_ogol() -> None:
    import json
    arq = PASTA_DADOS / "ogol" / "edicoes.json"
    if not arq.exists():
        return
    por_nome = {x["nome"]: x["id"] for x in json.loads(arq.read_text(encoding="utf-8"))}
    for e in EDICOES:
        rot = e.temporada if "/" in e.temporada else f"{e.ano_inicio - 1}/{e.ano_inicio % 100:02d}"
        e.ogol_id = por_nome.get(rot)


_liga_ogol()
# 2010/11 e 2011/12: a página da RSSSF só traz a tabela final (e poucos jogos): os jogos vêm do ogol; a tabela é a
# conferência
for _t in ("2010/11", "2011/12"):
    _POR[_t].ogol = _POR[_t].ogol_id
    _POR[_t].tabelas, _POR[_t].trechos = _POR[_t].trechos, []
