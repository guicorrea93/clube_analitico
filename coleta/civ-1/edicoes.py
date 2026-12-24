"""Edições do campeonato nacional da Costa do Marfim (civ-1): de 1960 a 2025/26, como a lista de campeões da RSSSF.

Escopo (pesquisa de 09/12/2026, aprovada pelo Guilherme em 15/12; registrada em coleta/comum-africa/COMECE-AQUI.md): o
campeonato nacional desde a independência (1960), como a lista da RSSSF (ivochamp.html, "since independence"): 67
títulos, 1960 a 2026 (Championnat National, Ligue 1 MTN). Ficam de fora a era colonial (1956 e 1958, "before
independence"), a copa, a supercopa e as divisões de baixo.

Temporadas como as páginas da RSSSF: ano civil de 1960 a 2012, fora três páginas de duas metades ("1963/64", o título de
1964 da lista; "1986/87", o de 1987; "1987/88", o de 1988); duas metades de 2012/13 em diante (o "2013" da lista é a
2012/13).

Fontes dos jogos por edição:
- trechos: [(página da RSSSF, linha inicial, linha final)]; linha inicial 0: logo depois do título da 1ª divisão (as
  páginas de 2010 em diante repetem o título no índice do topo); linha final None: a copa ou outra divisão (FIM_PADRAO).
- tabelas: anos em que a página só tem a tabela (1981, 1991, 1994, 1995, 2011, 2012).
- parcial: anos em que a página só tem a ordem dos primeiros colocados.
Pontos: como as tabelas da RSSSF contam (Edicao.pontos): 3-2-1 até 1987/88 ("3-2-1 points system"), 2-1-0 de 1991 a
1994, 3-1-0 desde 1995.
"""
from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent.parent
SLUG = "civ-1"
PASTA_DADOS = RAIZ / "data" / "coleta" / SLUG
PACOTE = PASTA_DADOS / "pacote"
RELATORIO = RAIZ / "docs" / "coleta" / f"{SLUG}.md"

# título que encerra o trecho da 1ª divisão numa página de temporada: a copa, o acesso ou outra divisão (os nomes não
# ignoram maiúsculas: notas corridas os citam)
FIM_PADRAO = (r"^(?![\d\s])(?:[^\[(]*\b(?-i:Cup|Cups|Coupe|Supercoupe|Super Coupe|Second Level|Promotion/Relegation|"
              r"Ligue 2|Ligue 3|Championnat National (de )?2[èe]me|Championnat R[ée]gional|Championnat Interligues|"
              r"Championnat du District)\b|Top ?[Ss]corers?\b|list of champions|About this document)")


@dataclass
class Edicao:
    temporada: str                      # "1960", "1963/64", "2012/13"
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
    ogol_id: int | None = None                                    # (sem ogol na Costa do Marfim)
    soccerway: str | None = None                                  # ano do feed do Soccerway (2011 e 2012, D-78)

    @property
    def pontos(self) -> tuple[int, int, int]:
        return self.sistema

    @property
    def pontos_vitoria(self) -> int:
        return self.pontos[0]

    @property
    def sem_jogos(self) -> bool:
        return not self.trechos and self.ogol is None and self.matriz is None and self.soccerway is None


# rótulos: o ano da lista, fora as três páginas de duas metades e as temporadas de 2012/13 em diante
_LISTA = ([str(a) for a in range(1960, 1964)] + ["1963/64"] + [str(a) for a in range(1965, 1987)] + ["1986/87", "1987/88"]
          + [str(a) for a in range(1989, 2013)] + [f"{a}/{(a + 1) % 100:02d}" for a in range(2012, 2026)])
_PAG = {"1963/64": "ivo64", "1981": "ivo81", "1982": "ivo82", "1984": "ivo84", "1986/87": "ivo87", "1987/88": "ivo88",
        "1991": "ivo91", "1993": "ivo93", "1994": "ivo94", "1995": "ivo95", "1997": "ivo97", "1998": "ivo98",
        "1999": "ivo99"}
_PAG.update({str(a): f"ivo{a % 100:02d}" for a in range(2000, 2010)})
_PAG.update({str(a): f"ivo{a}" for a in range(2010, 2013)})
_PAG.update({f"{a - 1}/{a % 100:02d}": f"ivo{a}" for a in range(2013, 2027)})
# páginas sem jogos da liga: só a tabela, só o campeão ou só a ordem
_SEM_JOGOS = {"1981", "1982", "1991", "1993", "1994", "1995", "2011", "2012"}


def _edicao(t: str) -> Edicao:
    a0 = int(t[:4])
    a1 = a0 + 1 if "/" in t else a0
    pg = _PAG.get(t, "")
    nome = "Ligue 1" if a0 >= 2008 else "Championnat National"
    return Edicao(t, a0, a1, [(pg, 0, None)] if pg and t not in _SEM_JOGOS else [], nome)


EDICOES: list[Edicao] = [_edicao(t) for t in _LISTA]
_POR = {e.temporada: e for e in EDICOES}
for _x in EDICOES:
    if not _x.trechos:
        _x.obs = "a RSSSF só traz o campeão"

# ------------------------------------------------------------------------------------------------ fonte de cada período
# 1963/64 e 1984: a página traz só a final do campeonato nacional (a tabela de 1963/64 é a do campeonato de Abidjan,
# regional, e fica de fora)
_POR["1963/64"].trechos = [("ivo64", 0, None)]
_POR["1963/64"].incompleta = "jogos incompletos (só a final)"
_POR["1963/64"].fases = [(r"^Final\b", "Final")]
_POR["1984"].trechos = [("ivo84", 0, None)]
_POR["1984"].incompleta = "jogos incompletos (só a final)"
_POR["1984"].fases = [(r"^Final\b", "Final")]
# 1986/87: só a última rodada e a tabela com os pontos; 1987/88: só duas rodadas
_POR["1986/87"].incompleta = "jogos incompletos (só a rodada 30)"
_POR["1986/87"].parcial = ("ivo87", 25, 43)   # "Final Table" com jogos e pontos (os empatados sem o número da posição)
_POR["1987/88"].incompleta = "jogos incompletos (só as rodadas 2 e 16)"
# 1981, 1991: só a tabela final; 1994, 1995: só a tabela da "Super Division" (a fase final)
for _t in ("1981", "1991", "1994", "1995", "2011", "2012"):
    _POR[_t].tabelas = [(_PAG[_t], 0, None)]
    _POR[_t].obs = "a RSSSF só traz a tabela final"
for _t in ("1994", "1995"):
    _POR[_t].obs = "a RSSSF só traz a tabela da fase final (a \"Super Division\")"
# 2011 e 2012: os jogos vêm do Soccerway (decisão D-78 / D-CIV1-3 do Guilherme, 16/12/2026; soccerway.py), conferidos com as
# tabelas da RSSSF, que seguem como a classificação; o feed não traz todos os jogos
for _t in ("2011", "2012"):
    _POR[_t].obs = ("a RSSSF só traz as tabelas (1ª fase em dois grupos, grupo do título e grupo do rebaixamento); os jogos "
                    "vêm do Soccerway (decisão D-78)")
    _POR[_t].soccerway = _t
_POR["2011"].incompleta = "jogos incompletos (faltam 9 jogos da 1ª fase e os 6 do grupo do rebaixamento)"
_POR["2012"].incompleta = "jogos incompletos (faltam 14 jogos da 1ª fase)"
# 1993: só os participantes (dois grupos de 8 e os 8 da fase final, sem a ordem) e o campeão (CIV1-020)
_POR["1993"].obs = "a RSSSF só traz os participantes (dois grupos de 8 e os 8 da fase final, sem a ordem) e o campeão"
# 2019/20: interrompida pela Covid-19 depois de 20 das 26 rodadas (CIV1-018)
_POR["2019/20"].obs = ("interrompida em março de 2020 (Covid-19) depois de 20 das 26 rodadas (último jogo em 08/03/2020) e "
                       "encerrada em 25/06/2020 com o título para o líder (L'Équipe, 26/06/2020; RSSSF: \"Table at "
                       "abandonment\"); no começo foi anunciado que ninguém cairia, mas WAC e Issia Wazi foram rebaixados")

# 1998: nos jogos, "Bouake" é o Alliance (a tabela: "Alliance (Bouaké)"; o ASC Bouaké não jogou a 1ª divisão)
_POR["1998"].nomes = {"Bouake": "Alliance Bouaké"}
# 2002: a lista de artilheiros da 1ª fase fecha o trecho antes da "Super-Division", que vem depois
_POR["2002"].trechos = [("ivo02", 0, 270), ("ivo02", 276, None)]

# ---------------------------------------------------------------------------------------------------- sistema de pontos
# "3-2-1 points system" (1963/64, 1981, 1986/87); de 1991 a 1994 a vitória vale 2 (as tabelas contam assim); desde 1995, 3
for _x in EDICOES:
    if _x.ano_inicio < 1990:
        _x.sistema = (3, 2, 1)
    elif _x.ano_inicio < 1995:
        _x.sistema = (2, 1, 0)
