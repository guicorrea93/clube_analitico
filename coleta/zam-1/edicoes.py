"""Edições do campeonato nacional da Zâmbia (zam-1): de 1962 a 2025/26, como a lista de campeões da RSSSF.

Escopo (pesquisa de 16/12/2026, aprovada pelo Guilherme em 16/12; registrada em coleta/comum-africa/COMECE-AQUI.md): o
campeonato nacional desde 1962 ("Northern Rhodesia National Football League", depois "National Football League",
"Premier League", "Super League"), como a lista da RSSSF (zambchamp.html): 65 títulos, 1962 a 2025/26, todos com
campeão. Ficam de fora a liga da Rodésia e Niassalândia de 1961 (Malawi, Zâmbia e Zimbábue, interrompida), os
campeonatos das federações regionais de antes de 1962, 2026/27 (em andamento), a copa, a supercopa e as divisões de baixo.

Temporadas como as páginas da RSSSF: ano civil de 1962 a 2019, duas metades de 2019/20 em diante (o "2020" da lista é a
2019/20; a Wikipédia en usa o mesmo).

Fontes dos jogos por edição:
- trechos: [(página da RSSSF, linha inicial, linha final)]; linha inicial 0: logo depois do título da 1ª divisão (as
  páginas de 2010 em diante repetem o título no índice do topo); linha final None: a copa ou outra divisão (FIM_PADRAO).
- parcial: a classificação só com a ordem e os pontos ("Top Final Table", "Final Ranking").
Pontos: como as tabelas da RSSSF contam (Edicao.pontos).
"""
from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent.parent
SLUG = "zam-1"
PASTA_DADOS = RAIZ / "data" / "coleta" / SLUG
PACOTE = PASTA_DADOS / "pacote"
RELATORIO = RAIZ / "docs" / "coleta" / f"{SLUG}.md"

# título que encerra o trecho da 1ª divisão numa página de temporada: as copas, a supercopa ou outra divisão
FIM_PADRAO = (r"^(?![\d\s])(?:[^\[(]*\b(?-i:Cup|Cups|Shield|Division One|Division 1|Division II|Division III|"
              r"Second Division)\b|Top ?[Ss]corers?\b|list of champions|About this document)")


@dataclass
class Edicao:
    temporada: str                      # "1962", "2019/20"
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


_LISTA = [str(a) for a in range(1962, 2020)] + [f"{a}/{(a + 1) % 100:02d}" for a in range(2019, 2026)]
_PAG = {str(a): f"zamb{a % 100:02d}" for a in range(1962, 2010)}
_PAG.update({str(a): f"zamb{a}" for a in range(2010, 2020)})
_PAG.update({f"{a - 1}/{a % 100:02d}": f"zamb{a}" for a in range(2020, 2027)})
_SEM_PAGINA = {"1992", "1996"}


def _edicao(t: str) -> Edicao:
    a0 = int(t[:4])
    a1 = a0 + 1 if "/" in t else a0
    pg = _PAG.get(t, "")
    nome = ("National Football League" if a0 < 1972 else "Premier League" if a0 < 2010 else "Super League")
    return Edicao(t, a0, a1, [(pg, 0, None)] if pg and t not in _SEM_PAGINA else [], nome)


EDICOES: list[Edicao] = [_edicao(t) for t in _LISTA]
_POR = {e.temporada: e for e in EDICOES}
for _x in EDICOES:
    if not _x.trechos:
        _x.obs = "a RSSSF só traz o campeão (sem página do ano)"

# ------------------------------------------------------------------------------------------------ fonte de cada período
# 1962 a 1998 (fora 1972): a página traz poucos jogos ("Known results"), a tabela final ou só a ordem dos primeiros
_PARCIAL = {"1962": ("zamb62", 63, 69), "1965": ("zamb65", 27, 33), "1966": ("zamb66", 14, 22), "1968": ("zamb68", 19, 26),
            "1970": ("zamb70", 25, 31), "1974": ("zamb74", 12, 20), "1980": ("zamb80", 20, 27), "1981": ("zamb81", 21, 26),
            "1986": ("zamb86", 12, 28), "1998": ("zamb98", 13, 31)}
for _t, _pc in _PARCIAL.items():
    _POR[_t].parcial = _pc
    _POR[_t].obs = "a RSSSF só traz a ordem dos primeiros (ou a ordem e os pontos)"
# só a tabela final (sem jogos)
for _t in ("1979", "1984", "1985", "1987", "1991", "1993", "1994", "1995"):
    _POR[_t].tabelas, _POR[_t].trechos = _POR[_t].trechos, []
    _POR[_t].obs = "a RSSSF só traz a tabela final"
# sem jogos nem tabela: só o campeão (e o que a página diz em texto)
for _t in ("1969", "1970", "1974", "1977", "1978", "1983", "1986", "1988", "1989", "1990", "1998"):
    _POR[_t].trechos = []
    if not _POR[_t].parcial:
        _POR[_t].obs = "a RSSSF só traz o campeão"
# poucos jogos ("Known results", a rodada final)
for _t in ("1962", "1963", "1964", "1965", "1966", "1967", "1968", "1971", "1973", "1975", "1976", "1980", "1981", "1982",
           "1997"):
    _POR[_t].incompleta = "jogos incompletos (só os resultados que a página traz)"

# ---------------------------------------------------------------------------------------------------- sistema de pontos
# 2-1-0 até 1990 (as tabelas de 1972, 1979, 1984, 1985 e 1987 contam assim; 1988 a 1990 sem tabela); 3-1-0 desde 1991
for _x in EDICOES:
    if _x.ano_inicio < 1991:
        _x.sistema = (2, 1, 0)
# 1993: o "Dynamos" (2º) é o Power Dynamos (o Lusaka Dynamos só subiu para 1994: "Promoted: ... Lusaka Dynamos"); o
# "Lusaka C." rebaixado é o City of Lusaka
_POR["1993"].nomes = {"Dynamos": "Power Dynamos", "Lusaka C.": "City of Lusaka", "Lusaka C": "City of Lusaka"}
# 1972 ("Available Results") e 1999 (muitos jogos sem resultado, "-"): a página não traz todos os jogos
_POR["1972"].incompleta = "jogos incompletos (só os resultados que a página traz)"
_POR["1999"].incompleta = "jogos incompletos (só os resultados que a página traz; a classificação é a última tabela)"
# 2000 e 2001: faltam 2 ou 3 jogos na página (as tabelas contam 30 para todos)
_POR["2000"].incompleta = "jogos incompletos (faltam 2 jogos na página; alguns placares não fecham com a tabela)"
_POR["2001"].incompleta = "jogos incompletos (faltam 3 jogos na página; alguns placares não fecham com a tabela)"
