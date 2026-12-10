"""Edições do campeonato nacional do Mali (mli-1): de 1966 a 2025/26, como a lista de campeões da RSSSF.

Escopo (pesquisa de 02/12/2026, aprovada pelo Guilherme; registrada em coleta/comum-africa/COMECE-AQUI.md): o campeonato
nacional desde 1966, como a lista da RSSSF: de 1966 a 1980, entre os clubes de Bamako (só o campeão); desde 1980/81, o
Championnat National (Ligue 1 desde 2021/22). 1977, 1978, 1993/94 e 2018 não tiveram campeonato; 1990/91 (anulado pelo
golpe de Estado) e 2017 (abandonado) ficam sem campeão. Ficam de fora a era colonial (o "Soudan" dos anos 1950), 1960 e
1964 (só numa fonte), 2026/27 (em andamento), a copa, a supercopa e as divisões de baixo.

Temporadas como na lista da RSSSF: "1966" ... "1980" (ano civil), "1980/81" ... e os anos jogados num ano só ("2002",
"2004", "2005", "2007", "2016", "2017", "2021").

Fontes dos jogos por edição:
- trechos: [(página da RSSSF, linha inicial, linha final)]; linha inicial 0: logo depois do título da 1ª divisão (as
  páginas de 2009/10 em diante repetem o título no índice do topo); linha final None: a copa ou outra divisão
  (FIM_PADRAO).
- parcial: anos em que a página só tem a ordem dos primeiros colocados (1980/81 a 1997/98).
- ogol: o calendário do ogol (liga-maliana), conferência.
Pontos: como as tabelas da RSSSF contam (Edicao.pontos).
"""
from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent.parent
SLUG = "mli-1"
PASTA_DADOS = RAIZ / "data" / "coleta" / SLUG
PACOTE = PASTA_DADOS / "pacote"
RELATORIO = RAIZ / "docs" / "coleta" / f"{SLUG}.md"

# título que encerra o trecho da 1ª divisão numa página de temporada: a copa, o acesso ou outra divisão (os nomes não
# ignoram maiúsculas: notas corridas os citam)
FIM_PADRAO = (r"^(?![\d\s])(?:[^\[(]*\b(?-i:Cup|Cups|Coupe|Supercoupe|Second Level|Promotion/Relegation|"
              r"Playoff Relegation/Promotion|Championnat National (de )?2[èe]me|Championnat R[ée]gional)\b|"
              r"Top ?[Ss]corers?\b|list of champions|About this document)")


@dataclass
class Edicao:
    temporada: str                      # "1966", "1980/81", "2002"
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
    hist: str = ""                                                # (não usado no Mali)
    ogol: int | None = None
    espn: tuple[str, str] | None = None                           # (não usado)
    tabelas: list[tuple[str, int, int | None]] = field(default_factory=list)
    matriz: str | None = None
    parcial: tuple[str, int, int] | None = None
    cancelada: str = ""
    incompleta: str = ""
    sistema: tuple[int, int, int] = (3, 1, 0)
    ogol_id: int | None = None                                    # edição do ogol (conferência)

    @property
    def pontos(self) -> tuple[int, int, int]:
        return self.sistema

    @property
    def pontos_vitoria(self) -> int:
        return self.pontos[0]

    @property
    def sem_jogos(self) -> bool:
        return not self.trechos and self.ogol is None and self.matriz is None


_LISTA = ([str(a) for a in range(1966, 1977)] + ["1979", "1980"]
          + [f"{a}/{(a + 1) % 100:02d}" for a in range(1980, 1993)]
          + ["1993/94", "1994/95", "1995/96", "1996/97", "1997/98", "1998/99", "1999/00", "2000/01", "2002", "2002/03", "2004", "2005",
             "2005/06", "2007"]
          + [f"{a}/{(a + 1) % 100:02d}" for a in range(2007, 2015)]
          + ["2016", "2017", "2019/20", "2021", "2021/22", "2022/23", "2023/24", "2024/25", "2025/26"])
_PAG = {"1980/81": "mali81", "1983/84": "mali84", "1987/88": "mali88", "1988/89": "mali89", "1990/91": "mali91",
        "1991/92": "mali92", "1992/93": "mali93", "1994/95": "mali95", "1995/96": "mali96", "1996/97": "mali97",
        "1997/98": "mali98", "1998/99": "mali99", "1999/00": "mali00", "2000/01": "mali01", "2002": "mali02",
        "2002/03": "mali03", "2004": "mali04", "2005": "mali05", "2005/06": "mali06", "2007": "mali07", "2007/08": "mali08",
        "2008/09": "mali09", "2016": "mali2016", "2017": "mali2017", "2019/20": "mali2020", "2021": "mali2021"}
_PAG.update({f"{a - 1}/{a % 100:02d}": f"mali{a}" for a in range(2010, 2016)})
_PAG.update({f"{a - 1}/{a % 100:02d}": f"mali{a}" for a in range(2022, 2027)})
# páginas de 1980/81 a 1997/98: só a ordem dos primeiros colocados (e um ou outro jogo solto, que fica de fora)
_SO_ORDEM = {"1980/81", "1983/84", "1987/88", "1988/89", "1990/91", "1991/92", "1992/93", "1994/95", "1995/96", "1996/97",
             "1997/98"}


def _edicao(t: str) -> Edicao:
    a0 = int(t[:4])
    a1 = a0 + 1 if "/" in t else a0
    pg = _PAG.get(t, "")
    nome = ("Ligue 1" if a0 >= 2021 and "/" in t else "Championnat National Première Division" if a0 >= 1980 else
            "Championnat de Bamako")
    return Edicao(t, a0, a1, [(pg, 0, None)] if pg and t not in _SO_ORDEM else [], nome)


EDICOES: list[Edicao] = [_edicao(t) for t in _LISTA]
_POR = {e.temporada: e for e in EDICOES}
for _x in EDICOES:
    if not _x.trechos:
        _x.obs = "a RSSSF só traz o campeão"

# ------------------------------------------------------------------------------------------------ fonte de cada período
# 1980/81 a 1997/98: a ordem dos primeiros colocados (a tabela da fase final, quando há)
_PARCIAL = {"1980/81": ("mali81", 20, 24), "1983/84": ("mali84", 16, 19), "1988/89": ("mali89", 44, 48),
            "1991/92": ("mali92", 43, 47), "1995/96": ("mali96", 16, 21), "1997/98": ("mali98", 52, 56)}
for _t, _p in _PARCIAL.items():
    _POR[_t].parcial = _p
    _POR[_t].obs = "a RSSSF só traz os primeiros colocados"
# 1990/91 e 2017: sem campeão
_POR["1990/91"].cancelada = "anulado (golpe de Estado de março de 1991), sem campeão"
_POR["2017"].cancelada = "abandonado, sem campeão"
# 1993/94: a RSSSF diz "not disputed (due to African Nations Cup 1994)", mas a FIFA (FIFA+, "The path of Stade Malien to
# the Ligue 1 Pro Orange 2024/25 title") chama o título de 2024/25 de 24º do Stade Malien, empatado com o Djoliba, o que só
# fecha com 1993/94; as Wikipédias en e fr também contam 1993/94 para o Stade Malien. Decisão D-45 B do Guilherme
# (09/12/2026): o título entra, edição só com o campeão (MLI1-003). 1990/91 continua sem campeão.
_POR["1993/94"].campeao_rsssf = "Stade Malien"
_POR["1993/94"].obs = ("só o campeão: a lista da RSSSF dá a temporada como não disputada (Copa Africana de 1994); o título "
                       "do Stade Malien vem da contagem da FIFA (o de 2024/25 é o 24º do clube) e das Wikipédias en e fr "
                       "(decisão D-45 do Guilherme)")

# ---------------------------------------------------------------------------------------------------- sistema de pontos
# 1980/81: "3-2-1 points system"; até 1990/91 a vitória vale 2 (as tabelas de 1988/89 e 1991/92 contam assim); depois, 3
for _x in EDICOES:
    if _x.ano_inicio < 1992:
        _x.sistema = (2, 1, 0)
_POR["1980/81"].sistema = (3, 2, 1)
# 1998/99 e 1999/00: parte dos jogos sem placar ("bt", "lt", "drw") ou sem resultado ("---"); a classificação é a tabela
# final da página (1998/99: só os pontos; 1999/00: sem os gols)
_POR["1998/99"].parcial = ("mali99", 234, 246)
_POR["1999/00"].parcial = ("mali00", 256, 268)
for _t in ("1998/99", "1999/00"):
    _POR[_t].incompleta = "jogos incompletos (parte sem placar ou sem resultado)"
# 2010/11 e 2011/12: só a tabela final
for _t in ("2010/11", "2011/12"):
    _POR[_t].tabelas, _POR[_t].trechos = _POR[_t].trechos, []
    _POR[_t].obs = "a RSSSF só traz a tabela final"
# 2000/01: faltam as rodadas 2 a 4 ("Rounds 2-4 missing") e parte dos resultados ("---"); a tabela final é a da página
_POR["2000/01"].incompleta = "jogos incompletos (faltam as rodadas 2 a 4 e parte dos resultados)"

# ----------------------------------------------------------------------------------------------------- edições do ogol
# o ogol rotula por duas metades: os anos de um ano só da RSSSF ("2002", "2016", "2021") são "2001/02", "2015/16",
# "2020/21"; os outros têm o mesmo rótulo. Sem 2016/17 (o 2017 abandonado)
def _liga_ogol() -> None:
    import json
    arq = PASTA_DADOS / "ogol" / "edicoes.json"
    if not arq.exists():
        return
    por_nome = {x["nome"]: x["id"] for x in json.loads(arq.read_text(encoding="utf-8"))}
    for e in EDICOES:
        if e.ano_inicio < 1998:
            continue
        rot = e.temporada if "/" in e.temporada else f"{e.ano_inicio - 1}/{e.ano_inicio % 100:02d}"
        if e.temporada == "2017":
            continue
        e.ogol_id = por_nome.get(rot)


_liga_ogol()
