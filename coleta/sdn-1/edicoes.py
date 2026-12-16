"""Edições do campeonato nacional do Sudão (sdn-1): de 1962 a 2026, como a lista de campeões da RSSSF.

Escopo (pesquisa de 02/12/2026, aprovada pelo Guilherme; registrada em coleta/comum-africa/COMECE-AQUI.md): o campeonato
nacional desde 1962, como a lista da RSSSF e o ogol: até o início dos anos 1990, um playoff entre os campeões provinciais
(o "Shield"); depois, a liga nacional (Sudan Premier League, "Sudani Football Champion League" de 2009 a 2017). 1963,
1976, 1979 e 1980 não tiveram campeonato; 1974 teve dois (duas edições); 2022/23 foi abandonado (sem campeão). Ficam de
fora a "Super league" de 2024 (3 clubes e 2 jogos em Dar es Salaam, não oficial), a liga de Cartum e o jogo de 1934, a
copa e as divisões de baixo.

Temporadas como nas páginas da RSSSF: ano civil, menos 2018/19, 2019/20, 2020/21 e 2022/23 (a lista as chama de 2019,
2020, 2021 e 2023).

Fontes dos jogos por edição:
- trechos: [(página da RSSSF, linha inicial, linha final)]; linha inicial 0: logo depois do cabeçalho; linha final None:
  a copa ou outra divisão (FIM_PADRAO).
- tabelas, parcial: anos em que a página só tem a tabela ou os primeiros colocados.
- ogol: o calendário do ogol (liga-sudao), quando a RSSSF não tem os jogos.
Pontos: como as tabelas da RSSSF contam (Edicao.pontos).
"""
from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent.parent
SLUG = "sdn-1"
PASTA_DADOS = RAIZ / "data" / "coleta" / SLUG
PACOTE = PASTA_DADOS / "pacote"
RELATORIO = RAIZ / "docs" / "coleta" / f"{SLUG}.md"

# título que encerra o trecho da 1ª divisão numa página de temporada: a copa, o acesso ou outra divisão (os nomes não
# ignoram maiúsculas: notas corridas os citam)
FIM_PADRAO = (r"^(?![\d\s])(?:[^\[(]*\b(?-i:Cup|Second Level|Lower Levels|Regional Leagues|Promotion/Relegation|"
              r"Division (1|2|One|Two))\b|Topscorers?\b|Top ?scorers|list of champions|About this document)")


@dataclass
class Edicao:
    temporada: str                      # "1962", "1974 (1)", "2018/19"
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
    hist: str = ""                                                # (não usado no Sudão)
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


_LISTA = (["1962"] + [str(a) for a in range(1964, 1974)] + ["1974 (1)", "1974 (2)", "1975", "1977", "1978"]
          + [str(a) for a in range(1981, 2019)] + ["2018/19", "2019/20", "2020/21", "2022", "2022/23", "2025", "2026"])
_PAG = {"1992": "soed92", "1993": "soed93", "1994": "soed94", "1998": "soed98", "1999": "soed99"}
_PAG.update({str(a): f"soed{a % 100:02d}" for a in range(2000, 2010)})
_PAG.update({str(a): f"soed{a}" for a in range(2010, 2019)})
_PAG.update({"2018/19": "soed2019", "2019/20": "soed2020", "2020/21": "soed2021", "2022": "soed2022",
             "2022/23": "soed2023", "2025": "soed2025", "2026": "soed2026"})


def _edicao(t: str) -> Edicao:
    a0 = int(t[:4])
    a1 = a0 + 1 if "/" in t else a0
    pg = _PAG.get(t, "")
    return Edicao(t, a0, a1, [(pg, 0, None)] if pg else [], "Sudan Premier League" if a0 >= 1992 else
                  "Campeonato Sudanês (Shield)")   # (SDN1-006: em português, não em francês)


EDICOES: list[Edicao] = [_edicao(t) for t in _LISTA]
_POR = {e.temporada: e for e in EDICOES}
# 2000: da 8ª rodada em diante, os jogos são de janeiro a março de 2001; a temporada é "2000" e termina em 2001 (RC5-076)
_POR["2000"].ano_fim = 2001
for _x in EDICOES:
    if not _x.trechos:
        _x.obs = "a RSSSF só traz o campeão (e o vice, quando a lista o dá)"
# 1988: as Wikipédias dão outro campeão (D-44: fica a RSSSF, com a nota; RC5-104)
_POR["1988"].obs += ("; as Wikipédias en, fr e ar dão o Al-Mawrada (Al-Mourada) campeão; aqui vale a RSSSF (Al-Hilal "
                     "de Omdurman, com o Al-Merreikh vice), decisão D-44")

# ------------------------------------------------------------------------------------------------ fonte de cada período
# 1992 a 1994 e 1998: só os primeiros colocados ("Top Final Table")
_PARCIAL = {"1992": ("soed92", 14, 18), "1993": ("soed93", 14, 30), "1994": ("soed94", 14, 20),
            "1998": ("soed98", 16, 21)}
for _t, _p in _PARCIAL.items():
    _POR[_t].trechos, _POR[_t].parcial = [], _p
    _POR[_t].obs = "a RSSSF só traz os primeiros colocados"
# 2022/23: abandonado
_POR["2022/23"].cancelada = "abandonado (guerra civil), sem campeão"
# 2001: só a tabela final; 2002 e 2003: só parte dos jogos ("Known results", os jogos do Al-Hilal)
_POR["2001"].tabelas, _POR["2001"].trechos = _POR["2001"].trechos, []
_POR["2001"].obs = "a RSSSF só traz a tabela final"
_POR["2002"].incompleta = "jogos incompletos (só os resultados conhecidos)"
_POR["2003"].incompleta = "jogos incompletos (só os jogos do Al-Hilal)"
# 2005, 2008 e 2009: o "Relegation Playoff" é desempate fora da tabela
for _t in ("2005", "2008", "2009"):
    _POR[_t].fases = [(r"^Relegation Play-?off", "Desempate do rebaixamento")]
# 1999, 2018, 2018/19, 2025 e 2026: grupos e fase final ("Final Stage (Elite League)", "Playoff Stage")
for _t in ("1999", "2018", "2018/19", "2025", "2026"):
    _POR[_t].fases = [(r"^(Final Stage|Playoff Stage|Elite League|Championship Playoff)", "Fase final")] + _POR[_t].fases

# ---------------------------------------------------------------------------------------------------- sistema de pontos
# 3 pontos por vitória em todas as tabelas (desde 1994); antes de 1992 a RSSSF não traz tabela: 2 pontos, a regra da época
for _x in EDICOES:
    if _x.ano_inicio < 1992:
        _x.sistema = (2, 1, 0)

# ----------------------------------------------------------------------------------------------------- edições do ogol
# o ogol chama 2018/19 de "2019" e 2020/21 de "2021"; em 2018 e 2018/19 só tem a fase final (conferência)
_OGOL = {"2008": 5394, "2009": 5694, "2010": 21487, "2017": 125953, "2018": 130096, "2018/19": 141485,
         "2019/20": 164768, "2020/21": 164769, "2022": 175496, "2022/23": 202850, "2025": 202849, "2026": 213128}
for _t, _i in _OGOL.items():
    _POR[_t].ogol_id = _i
