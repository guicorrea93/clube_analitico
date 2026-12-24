"""Edições do campeonato nacional da Guiné (gui-1): de 1965 a 2025/26, como a lista de campeões da RSSSF.

Escopo (pesquisa de 16/12/2026, aprovada pelo Guilherme em 16/12; registrada em coleta/comum-africa/COMECE-AQUI.md): o
campeonato nacional desde a independência, como a lista da RSSSF (guineachamp.html, "since independence"): 54 títulos e
1997 ("championship cancelled"), 55 edições. Os anos sem campeonato (1973-77, 1999) não são edição. Ficam de fora o
campeonato de antes da independência (1937 a 1957), a copa e as divisões de baixo. Decisões do Guilherme (16/12):
- onde a Wikipédia en diverge (1965, 1969, 1970, 1973 a 1977, 1982), vale a RSSSF, com a nota (como a D-44);
- 2004: não houve campeonato; o Fello Star, que ganhou a copa, é o campeão pela federação (a RSSSF o conta): edição sem
  jogos, com a nota.
2019/20: abandonado depois da metade; o Horoya AC, líder, é o campeão pela federação (as duas fontes).

Temporadas como as páginas da RSSSF (a lista às vezes usa o ano do fim: o "1988" é a página "1987/88", o "2005" a
"2004/05" e o "2013" a "2012/13").

Fontes dos jogos por edição:
- trechos: [(página da RSSSF, linha inicial, linha final)]; linha inicial 0: logo depois do título da 1ª divisão ("Ligue 1",
  "Championnat National de Ligue 1"; as páginas de 2009/10 em diante repetem o título no índice do topo); linha final
  None: a copa ou outra divisão (FIM_PADRAO).
Pontos: como as tabelas da RSSSF contam (Edicao.pontos): 2-1-0 até 1992, 3-1-0 desde 1998.
"""
from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent.parent
SLUG = "gui-1"
PASTA_DADOS = RAIZ / "data" / "coleta" / SLUG
PACOTE = PASTA_DADOS / "pacote"
RELATORIO = RAIZ / "docs" / "coleta" / f"{SLUG}.md"

# título que encerra o trecho da 1ª divisão numa página de temporada: as copas, a supercopa ou outra divisão
FIM_PADRAO = (r"^(?![\d\s])(?:[^\[(]*\b(?-i:Coupe|Cup|Supercoupe|Ligue 2|Third Level|Regional Leagues|Tournoi de Mont)\b|"
              r"Top ?[Ss]corers?\b|list of champions|About this document)")


@dataclass
class Edicao:
    temporada: str                      # "1965", "1967/68", "2004/05"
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


def _duas(a: int) -> str:
    return f"{a}/{(a + 1) % 100:02d}"


_LISTA = (["1965", "1966", "1967/68", "1968/69", "1970", "1971", "1972"] + [str(a) for a in range(1978, 1987)]
          + ["1987", "1987/88"] + [str(a) for a in range(1989, 1999)] + ["1999/00", "2001", "2002", "2003", "2004",
          "2004/05", "2006", "2007", "2008", "2008/09", "2009/10", "2010/11", "2011/12", "2012/13"]
          + [_duas(a) for a in range(2013, 2026)])
_PAG = {"1968/69": "guinea69", "1987/88": "guinea88", "1992": "guinea92", "1998": "guinea98", "1999/00": "guinea00",
        "2001": "guinea01", "2002": "guinea02", "2003": "guinea03", "2004/05": "guinea05", "2006": "guinea06",
        "2007": "guinea07", "2008": "guinea08", "2008/09": "guinea09"}
_PAG.update({_duas(a - 1): f"guinea{a}" for a in range(2010, 2027)})
# rótulo da lista de campeões da RSSSF -> rótulo da edição (a página dá as duas metades)
ROTULO_LISTA = {"1988": "1987/88", "2005": "2004/05", "2013": "2012/13"}


def _edicao(t: str) -> Edicao:
    a0 = int(t[:4])
    a1 = int(t[:2] + t[-2:]) if "/" in t else a0
    if a1 < a0:
        a1 += 100
    pg = _PAG.get(t, "")
    return Edicao(t, a0, a1, [(pg, 0, None)] if pg else [], "Championnat National" if a0 < 2009 else "Ligue 1")


EDICOES: list[Edicao] = [_edicao(t) for t in _LISTA]
_POR = {e.temporada: e for e in EDICOES}
for _x in EDICOES:
    if not _x.trechos:
        _x.obs = "a RSSSF só traz o campeão"

# ------------------------------------------------------------------------------------------------ decisões e notas
_WIKI = "a Wikipédia en dá {} campeão; aqui vale a RSSSF (decisão do Guilherme, 16/12/2026, como a D-44)"
_POR["1965"].obs = "a RSSSF só traz a final (Conakry II 2-1 Kindia); " + _WIKI.format("o AS Kaloum Star")
_POR["1968/69"].obs = ("a RSSSF só traz a final; a Wikipédia en dá ainda um título de 1969 ao AS Kaloum Star e os de 1973 a "
                       "1977 ao Hafia FC, anos em que a RSSSF não tem campeonato (vale a RSSSF; decisão do Guilherme, "
                       "16/12/2026, como a D-44)")
_POR["1970"].obs = "a RSSSF só traz o campeão; " + _WIKI.format("o AS Kaloum Star")
_POR["1982"].obs = "a RSSSF só traz o campeão (final: AS Kaloum Star 2-1 Kakimbo FC); " + _WIKI.format("o Hafia FC")
_POR["2004"].obs = ("não houve campeonato: o Fello Star ganhou a copa de 2004 e foi à Champions League da CAF de 2005, e a "
                    "federação o considera campeão (a RSSSF o conta; a Wikipédia en dá \"not held\"; decisão do Guilherme, "
                    "16/12/2026)")
_POR["1980"].obs = "a RSSSF só traz o campeão e a final (AS Kaloum Star 1-0 Gbessia FC; vice pela D-115 A)"
_POR["1982"].obs = _POR["1982"].obs.replace("só traz o campeão (final:", "só traz o campeão e a final (vice pela D-115 A;")
_POR["1983"].obs = "a RSSSF só traz o campeão e a final (Hafia FC 1-1, 3-3 e 1-0 Horoya AC; vice pela D-115 A)"
_POR["1997"].cancelada = "campeonato cancelado, sem campeão"

# ------------------------------------------------------------------------------------------------ fonte de cada período
# 1987/88: só uma tabela do fim de 1987 (13 rodadas, o AS Kaloum Star na frente; o Horoya AC foi o campeão): não é a final
_POR["1987/88"].trechos = []
_POR["1987/88"].obs = ("a RSSSF só traz o campeão e uma tabela do fim de 1987, no meio da temporada (o AS Kaloum Star na "
                       "frente, com 13 jogos)")
# 1992: só a tabela final (Makona e Dinguiraye desistiram)
_POR["1992"].tabelas, _POR["1992"].trechos = _POR["1992"].trechos, []
_POR["1992"].obs = "a RSSSF só traz a tabela final (Makona e Dinguiraye desistiram; os jogos deles valeram derrota)"
# 1998 a 2008: poucos jogos ("Known results", os do Satellite FC), tabelas do meio da temporada ou só os pontos
for _t in ("1998", "1999/00", "2001", "2002", "2003", "2004/05", "2007", "2008"):
    _POR[_t].incompleta = "jogos incompletos (só os resultados que a página traz)"
# a classificação só com a ordem e os pontos (a tabela final da página)
_PARCIAL = {"2004/05": ("guinea05", 332, 340), "2007": ("guinea07", 198, 206), "2008": ("guinea08", 204, 209),
            "2008/09": ("guinea09", 37, 54)}
for _t, _pc in _PARCIAL.items():
    _POR[_t].parcial = _pc

# ---------------------------------------------------------------------------------------------------- sistema de pontos
# 2-1-0 até 1992 (as tabelas de 1987/88 e 1992 contam assim: Horoya AC 17 vitórias e 3 empates = 37 pontos); 3-1-0 desde
# 1998 (a tabela de 1999/2000: 3 vitórias = 9 pontos). 1993 a 1996: sem tabela (só o campeão)
for _x in EDICOES:
    if _x.ano_inicio <= 1992:
        _x.sistema = (2, 1, 0)
# 1993 a 1997: sem tabela nem fonte do sistema de pontos (GUI1-014): pontos vazios, com a nota
SEM_SISTEMA = {"1993", "1994", "1995", "1996", "1997"}
_POR["2019/20"].obs = ("abandonado logo depois da metade; o líder, Horoya AC, foi à Champions League da CAF e é o campeão "
                       "pela federação (a RSSSF, nota [*2]); a Wikipédia fr cita o presidente da LGFP (\"aucun titre ne sera "
                       "décerné\", 30/04/2020), mas o palmarès da fr e a en contam o Horoya (decisão D-114 A)")
# 2004 e 2019/20: o título da federação, como a lista da RSSSF (decisão D-114 A, GUI1-020)
_POR["2004"].obs = ("não houve campeonato: o Fello Star ganhou a copa de 2004 e foi à Champions League da CAF de 2005, e a "
                    "federação o considera campeão (a RSSSF o conta, nota [*1]); as Wikipédias en (\"not held\") e fr "
                    "(\"annulé\") não contam esse título (decisão D-114 A)")
# 1965: a final da lista foi contra o "Kindia", seleção do distrito (D-115 A, GUI1-003): sem vice
_POR["1965"].obs += ("; sem vice: o \"Kindia\" da final é a seleção do distrito (a RSSSF: \"between independence and 1970, "
                     "teams were formed at district level\"), não um clube")
# 2015/16: a repescagem do rebaixamento (Ashanti GB 2-0 Flamme Olympique), depois dos artilheiros (GUI1-001): fora da
# tabela final (plano 2.2), na fase "Desempate do rebaixamento"
_POR["2015/16"].trechos = _POR["2015/16"].trechos + [("guinea2016", 308, 314)]
_POR["2015/16"].fases = [(r"^Relegation Playoff\s*$", "Desempate do rebaixamento")]
