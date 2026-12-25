"""Edições da 1ª divisão das Ilhas Cayman (cay-1), uma por título, como na lista de campeões da RSSSF (tablesc/caymanchamp.html).
Escopo aprovado pelo Guilherme em 22/12/2026 (opção A): a liga nacional da CIFA de 1970/71 a 2025/26, 55 títulos (1982/83 não
houve liga), com os playoffs de campeonato como fases da edição:

- 1970/71 a 1985/86 "Soccer League" (1972/73 "Soccer League Division 'A'"; em 1978/79 a liga se dividiu em "Division One" e
  "Division Two" depois do 1º turno: é uma edição só); 1987 e 1988 "Division One"; 1988/89 a 2000/01 "National League
  Division One" (Texaco, Foster Group); 2001/02 "Foster Brothers League"; 2002/03 "Foster's National League"; 2003/04 e
  2004/05 "Regular Season" (zonas e mata-mata); 2005/06 a 2007/08 "Foster's League"; 2008/09 em diante "CIFA Premier League";
- 1987 (começou em janeiro de 1987, no lugar da 1986/87), 1988 (temporada curta, grupos e mata-mata) e 2022 (no lugar da
  2021/22) são de um ano só, como na lista;
- ficam de fora as copas (FA Cup, League Cup, Schlitz Cup, Digicel Cup, President's Cup, Charity Shield), a 2ª divisão
  ("Division 'B'", "National League Division Two"; de 2008/09 em diante "CIFA First Division"/"Division One"), os playoffs de
  acesso e descenso com clubes da 2ª divisão, as ligas juniores, as de Cayman Brac, de Little Cayman e das comunidades, a
  "CIFA Master League 2006" e a 2026/27, em andamento.
"""
from __future__ import annotations

import re
import sys
from dataclasses import dataclass, field
from functools import lru_cache
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent.parent
SLUG = "cay-1"
PASTA_DADOS = RAIZ / "data" / "coleta" / SLUG
PACOTE = PASTA_DADOS / "pacote"
RELATORIO = RAIZ / "docs" / "coleta" / f"{SLUG}.md"

FIM_PADRAO = (r"^(list of champions|list of cup winners|About this document|\d{4}(/\d{2,4})?( \(.*\))?$)")


@dataclass
class Edicao:
    temporada: str
    ano_inicio: int
    ano_fim: int
    trechos: list[tuple[str, int, int | None]]
    nome_oficial: str
    campeao_rsssf: str = ""
    obs: str = ""
    fases: list[tuple[str, str]] = field(default_factory=list)
    nomes: dict[str, str] = field(default_factory=dict)
    soma_de: list[str] = field(default_factory=list)
    wiki: str | None = None
    hist: str = ""
    ogol: int | None = None
    espn: tuple[str, str] | None = None
    espn_fases: list[tuple[str, str]] = field(default_factory=list)
    tabelas: list[tuple[str, int, int | None]] = field(default_factory=list)
    parcial: tuple[str, int, int] | None = None
    incompleta: str = ""
    sem_campeao: str = ""
    liga: str = ""
    pontos_fora: str = ""
    torneios: bool = False
    jogos_ogol: str = ""   # edição do ogol de onde vêm os jogos que a RSSSF não tem (cache data/cache/ogol-cay-1/<id>.json)

    @property
    def pontos_vitoria(self) -> int:
        """2 por vitória até 1993/94, com 1987 de 3 (a tabela: SR Strikers 7-4-1, 25 pontos); 3 de 1994/95 em diante."""
        return 3 if self.ano_inicio >= 1994 or self.temporada == "1987" else 2

    @property
    def sem_jogos(self) -> bool:
        return not self.trechos and self.wiki is None and self.espn is None


def _e(temporada, ini, fim, trechos, nome, campeao="", obs="", **kw):
    return Edicao(temporada, ini, fim, trechos, nome, campeao, obs, **kw)


def _rsssf():
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "comum-concacaf"))
    import rsssf_concacaf
    return rsssf_concacaf


@lru_cache(maxsize=None)
def _texto(pagina: str) -> tuple[str, ...]:
    return tuple(l.replace("–", "-") for l in _rsssf().texto(PASTA_DADOS / "rsssf" / f"{pagina}.html"))


def _linha(pagina: str, rx: str, depois: int = 0) -> int:
    ls = _texto(pagina)
    for i in range(depois, len(ls)):
        if re.fullmatch(rx, ls[i].strip(), re.I):
            return i
    raise ValueError(f"{pagina}: título {rx!r} não achado")


def _fim(pagina: str, ini: int, rx: str = FIM_PADRAO) -> int:
    ls = _texto(pagina)
    return next((i for i in range(ini + 3, len(ls)) if re.match(rx, ls[i].strip())), len(ls))


def _nome(t) -> str:
    return f"Campeonato Caimanês {t}"


EDICOES: list[Edicao] = []
_POUCOS = "a página da RSSSF tem só parte dos jogos (fonte de jornal)"

# fim da 1ª divisão na página: o título da competição seguinte
FIM_CAY = (r"^((Senior )?League Cup.*|Football Association Cup.*|(Schlitz |Football Association |CIFA |Junior )?FA (Challenge )?Cup.*|Schlitz.*|"
           r"Senior League Knockout.*|Knock-?Out (Trophy|Cup).*|Association Cup.*|CIBC/FA.*|Cayman Brac (Soccer|Football|League|K-Y).*|"
           r"National League Division Two|Cup Tournaments.*|Promotion/Relegation.*|Promoted:.*|Cups \d{4}.*|"
           r"CIFA Master League.*|Second Level.*|Regional Leagues|Junior (League|Challenge|FA|Knockout|Schlitz).*|Gold Cup|Divisional Cups|Chablem.*|CI Corporate.*|"
           r"Cup Final.*|Cayman Islands Cup.*|Division One 20\d\d.*|"
           r"About this document|list of champions|\d{4}(/\d{2,4})?)\s*$")

# temporada -> (página, título do começo, procurar depois da linha)
_PAGINAS: dict[str, tuple[str, str, int]] = {
    "1972/73": ("cayman73", r"Soccer League Division 'A'", 8),
    "1987": ("cayman87", r"Division One", 8),
    "1988": ("cayman88", r"Division One", 8),
    "1990/91": ("cayman91", r"Texaco League Division One", 8),
    "1998/99": ("cayman99", r"Foster Group National League Division One", 8),
    "2001/02": ("cayman02", r"Foster Brothers League", 8),
    "2002/03": ("cayman03", r"Foster's National League \[Start Oct 12\]", 8),
    "2003/04": ("cayman04", r"Regular Season", 8),
    "2004/05": ("cayman05", r"Regular Season - postponed due to hurricane Ivan", 8),
    "2005/06": ("cayman06", r"Final Tables:", 8),
    "2006/07": ("cayman07", r"Foster's League 2006/07", 8),
    "2007/08": ("cayman08", r"Foster's League 2007/08", 8),
    "2008/09": ("cayman09", r"CIFA Premier League 2008/09", 8),
    "2022": ("cayman2022", r"CIFA Premier League 2022", 13),
}
for _a in range(1970, 1986):
    if _a != 1982 and f"{_a}/{(_a + 1) % 100:02d}" not in _PAGINAS:
        _PAGINAS[f"{_a}/{(_a + 1) % 100:02d}"] = (f"cayman{(_a + 1) % 100:02d}", r"Soccer League", 8)
for _a in range(1988, 2001):
    _t = f"{_a}/{(_a + 1) % 100:02d}"
    if _t not in _PAGINAS:
        _PAGINAS[_t] = (f"cayman{(_a + 1) % 100:02d}", r"National League Division One", 8)
# 2009/10 em diante: a página abre com um índice que repete o título ("CIFA Premier League 2009/10"); vale a 2ª vez
for _a in range(2009, 2026):
    if _a == 2021:
        continue
    _t = f"{_a}/{(_a + 1) % 100:02d}"
    _PAGINAS[_t] = (f"cayman{_a + 1}", re.escape(f"CIFA Premier League {_t}"), 13)

_TEMPORADAS = ([f"{a}/{(a + 1) % 100:02d}" for a in range(1970, 1986) if a != 1982] + ["1987", "1988"] +
               [f"{a}/{(a + 1) % 100:02d}" for a in range(1988, 2021)] + ["2022"] +
               [f"{a}/{(a + 1) % 100:02d}" for a in range(2022, 2026)])
# edições com parte dos jogos (as contas da página: a soma dos jogos das tabelas e os placares achados)
# (fonte de jornal: o Caymanian Weekly e o Cayman Compass; jogos sem placar " - ", tabelas do meio do campeonato, só o topo
# da tabela final). As que fecham: 1970/71 a 1973/74, 1988, 2001/02, 2008/09 a 2010/11, 2012/13 a 2020/21, 2023/24 e 2025/26
_INCOMPLETAS: dict[str, str] = {t: _POUCOS for t in (
    "1974/75", "1975/76", "1976/77", "1977/78", "1978/79", "1979/80", "1980/81", "1981/82", "1983/84", "1984/85", "1985/86",
    "1987", "1988/89", "1989/90", "1990/91", "1991/92", "1992/93", "1993/94", "1994/95", "1995/96", "1996/97", "1997/98",
    "1998/99", "1999/00", "2003/04", "2004/05", "2005/06", "2006/07", "2007/08", "2022", "2022/23")}
_INCOMPLETAS["2000/01"] = "a página da RSSSF tem só a tabela final e um jogo"
_INCOMPLETAS["2002/03"] = ("a página da RSSSF não tem a tabela final: só 14 jogos (a 23ª semana e o mata-mata) e as tabelas das "
                           "zonas em 24/03")
# (2011/12: a página da RSSSF tem só a tabela final; os 84 jogos vêm do ogol, CAY1-007: não é mais incompleta)
_INCOMPLETAS["2024/25"] = "a página da RSSSF tem só a tabela final (nenhum jogo)"
for _t in _TEMPORADAS:
    _a0 = int(_t[:4])
    _a1 = _a0 + 1 if "/" in _t else _a0
    _pg, _rx, _dep = _PAGINAS[_t]
    _ini = _linha(_pg, _rx, _dep)
    _f = _fim(_pg, _ini, FIM_CAY)
    EDICOES.append(_e(_t, _a0, _a1, [(_pg, _ini, _f)], _nome(_t), incompleta=_INCOMPLETAS.get(_t, "")))

# 1997/98 a 1999/00: empate decidido nos pênaltis, com ponto a mais para quem ganhou a disputa
for _x in EDICOES:
    if _x.temporada in ("1997/98", "1998/99", "1999/00"):
        _x.pontos_fora = ("empate decidido nos pênaltis: 3 pontos por vitória, 2 pelo empate com vitória nos pênaltis e 1 pelo "
                          "empate com derrota nos pênaltis")

# 1978/79: depois do 1º turno a liga se dividiu em duas metades de seis ("Division One" disputa o título, "Division Two" as
# posições de 7º a 12º), com os pontos do 1º turno
next(x for x in EDICOES if x.temporada == "1978/79").fases = [(r"^Division One$", "Fase final"),
                                                             (r"^Division Two$", "Grupo do rebaixamento")]

# 2011/12 (CAY1-007, regra da D-78/D-139): a página da RSSSF tem só a tabela final; os 84 jogos vêm do ogol (cache da coleta,
# edição 35022), com a data do ogol; a tabela da RSSSF é a classificação
_x = next(x for x in EDICOES if x.temporada == "2011/12")
_x.jogos_ogol = "35022"
_x.obs = ("a classificação é a tabela final da página (cayman2012), que não tem os jogos; os 84 jogos (8 clubes, 3 turnos, de "
          "18/09/2011 a 09/05/2012) vêm do ogol, com a data do ogol (nas outras temporadas ele dá o mesmo dia da RSSSF ou o "
          "seguinte) (regra da D-78/D-139); a soma deles dá a tabela em vitórias, empates, derrotas e pontos nos 8 clubes e "
          "nos gols em 5: Elite SC (49-16 na tabela, 52-19 nos jogos), Bodden Town FC (56-28 x 55-29) e Future SC (14-50 x "
          "18-52) diferem; fica a tabela da RSSSF")
