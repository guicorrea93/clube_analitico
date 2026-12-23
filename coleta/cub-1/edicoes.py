"""Edições da 1ª divisão de Cuba (cub-1), uma por título, como na lista de campeões da RSSSF (tablesc/cubachamp.html,
107 títulos). Escopo aprovado pelo Guilherme em 16/12/2026 (opção A: tudo):

- 1912 a 1977: o campeonato de clubes (quase todos de Havana); só o campeão, menos onde a página tem jogos do campeonato
  (1917, 1927, 1930, 1932, 1956, 1966 a 1970/71); "no championship" (1946, 1962, 1971) sem edição. O Campeonato Cubano
  Profesional, a liga paralela da 2ª coluna da lista de 1948 a 1956, fica de fora.
- 1978/79 a 2025: as seleções das províncias; campeão e vice da lista e, de 1980 em diante, as páginas que existem (1982 só a
  tabela; 1992 e 1996 só a final; 1997 o hexagonal final). 2019/20 e 2024 (abandonados) e 2020/21 (não disputado) sem edição.
- 2022, 2023 e 2025: Apertura e Clausura como fases da edição, com a final.
"""
from __future__ import annotations

import re
import sys
from dataclasses import dataclass, field
from functools import lru_cache
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent.parent
SLUG = "cub-1"
PASTA_DADOS = RAIZ / "data" / "coleta" / SLUG
PACOTE = PASTA_DADOS / "pacote"
RELATORIO = RAIZ / "docs" / "coleta" / f"{SLUG}.md"

FIM_PADRAO = (r"^(Provincial Leagues|Torneo de Ascenso|Copa Carlos Loredo|Copa de campeones|Repechage|Campeonato provincial|Liga Provincial|Campeonato nacional de f.tbol, cat|Campeonato Cubano Profesional|.*\(Provincial League\)|"
              r"Promotion/Relegation|list of champions|About this document|\d{4}(/\d{2,4})?$)")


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

    @property
    def pontos_vitoria(self) -> int:
        """3 por vitória nas tabelas de 1997 em diante (CUB1-008: o hexagonal de 1998 dá Villa Clara 11-3-1 = 36 e Ciudad de
        La Habana 7-4-4 = 25, cuba98; no de 1997 o Villa Clara tem 26 pontos, mais que os 20 possíveis com 2 por vitória em
        10 jogos, cuba97); antes, 2 (as tabelas de 1966 a 1982)."""
        return 3 if self.ano_inicio >= 1997 else 2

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
    return tuple(l.replace("–", "-").replace("O&M", "OyM") for l in _rsssf().texto(PASTA_DADOS / "rsssf" / f"{pagina}.html"))


def _linha(pagina: str, rx: str, depois: int = 0) -> int:
    ls = _texto(pagina)
    for i in range(depois, len(ls)):
        if re.fullmatch(rx, ls[i].strip(), re.I):
            return i
    raise ValueError(f"{pagina}: título {rx!r} não achado")


def _fim(pagina: str, ini: int, rx: str = FIM_PADRAO) -> int:
    ls = _texto(pagina)
    return next((i for i in range(ini + 3, len(ls)) if re.match(rx, ls[i].strip())), len(ls))


def _tem_jogos(pagina: str, ini: int, fim: int) -> bool:
    """A página traz pelo menos 90% dos jogos que a 1ª tabela do trecho diz (soma dos jogos / 2)?"""
    r = _rsssf()
    ls = _texto(pagina)[ini:fim]
    jogos = sum(1 for l in ls if r._jogo(l))
    tab, esperado = False, 0
    for l in ls:
        t = r.linha_tabela(l)
        if t:
            esperado += t["j"]
            tab = True
        elif tab and l.strip() and not re.match(r"^[-=\s]+$", l.strip()):
            break
    if esperado == 0:
        return jogos >= 60
    return jogos >= 0.9 * esperado / 2


def _da_pagina(t, a0, a1, pagina, ini=0, fim=None, nome="", **kw) -> Edicao:
    fim = fim if fim is not None else _fim(pagina, ini)
    if _tem_jogos(pagina, ini, fim):
        return _e(t, a0, a1, [(pagina, ini, fim)], nome, **kw)
    obs = "só a tabela: a página da RSSSF não tem os jogos da fase regular (os da fase final ficam de fora)"
    return _e(t, a0, a1, [], nome, tabelas=[(pagina, ini, fim)], obs="; ".join(x for x in (kw.pop("obs", ""), obs) if x), **kw)


def _nome(t) -> str:
    return f"Campeonato Nacional de Fútbol de Cuba {t}"


EDICOES: list[Edicao] = []
_SO_CAMPEAO = "só o campeão (lista da RSSSF, cubachamp.html): a RSSSF não tem os jogos desta temporada"
_SO_PODIO = "só o campeão e o vice (lista da RSSSF, cubachamp.html): a RSSSF não tem os jogos desta temporada"
_POUCOS = "a página da RSSSF tem só parte dos jogos (a classificação é o campeão e o vice da lista)"

# temporada -> (página, título do começo, procurar depois da linha) das edições com jogos na página
_PAGINAS = {
    "1917": ("cuba17", r"Round 1 \[dates \?\]", 8), "1927": ("cuba27", r"Playoff", 8),
    "1930": ("cuba30", r"Campeonato Nacional 1930", 8), "1932": ("cuba32", r"Championship Playoff.*", 8),
    "1956": ("cuba56", r"Torneo Nacional de la Confederaci.n de Balompi. 1955", 8),
    "1966": ("cuba66", r"Campeonato nacional de f.tbol, pri.*", 8), "1967": ("cuba67", r"Campeonato nacional de f.tbol, pri.*", 8),
    "1968": ("cuba68", r"Campeonato nacional de f.tbol, pri.*", 8), "1969": ("cuba69", r"Campeonato nacional de f.tbol, pri.*", 8),
    "1970/71": ("cuba70", r"Campeonato nacional de f.tbol, pri.*", 8),
    "1912": ("cuba12", r"1912", 20),   # CUB1-018: 2 rodadas, parte da 3ª e a tabela de depois da 2ª (cuba12)
    "1980": ("cuba80", r"Campeonato Nacional 1980", 8), "1992": ("cuba92", r"Championship Final", 8),
    "1996": ("cuba96", r"Championship Final", 8), "1997": ("cuba97", r"Hexagonal Final", 8), "1998": ("cuba98", r"First Round", 8),
    "1999/00": ("cuba00", r"Tables:", 8), "2000/01": ("cuba01", r"Elimination Phase", 8),
    "2001/02": ("cuba02", r"Elimination Phase", 8), "2002/03": ("cuba03", r"Elimination Phase", 8),
    "2003": ("cuba03a", r"Elimination Phase", 8), "2004/05": ("cuba04", r"41st Campeonato Nacional.*", 8),
    "2005/06": ("cuba05", r"91st Campeonato Nacional.*", 8), "2006": ("cuba07", r"92nd Campeonato Nacional.*", 8),
    "2007/08": ("cuba08", r"Campeonato Nacional de Liga 20.*", 8), "2008/09": ("cuba09", r"Campeonato Nacional de Liga 20.*", 8),
}
for _t, _pg in (("2009/10", "cuba2010"), ("2010/11", "cuba2011"), ("2012", "cuba2012"), ("2013", "cuba2013"),
                ("2014", "cuba2014"), ("2015", "cuba2015"), ("2016", "cuba2016"), ("2017", "cuba2017"), ("2018", "cuba2018"),
                ("2019", "cuba2019"), ("2022", "cuba2022"), ("2023", "cuba2023"), ("2025", "cuba2025")):
    _PAGINAS[_t] = (_pg, r"Campeonato Nacional de Liga 20.*", 14)   # o 2º título (o 1º é o índice da página)
# 2010/11: a página começa pelo Torneo de Ascenso 2010; o campeonato vem depois (linha 149 do índice, 154 do título)
_PAGINAS["2010/11"] = ("cuba2011", r"Campeonato Nacional de Liga 20.*", 150)
_INCOMPLETAS = {"1912", "1917", "1927", "1930", "1932", "1956", "1992", "1996", "1997", "1998"}

# a lista: 1912 a 1977 (clubes) e 1978/79 a 2025 (províncias); "no championship", "abandoned" e "not held" sem edição
_TEMPORADAS = ([str(a) for a in range(1912, 1945)] + ["1944/45", "1947"] + [str(a) for a in range(1948, 1962)] +
               [str(a) for a in range(1963, 1970)] + ["1970/71"] + [str(a) for a in range(1972, 1978)] +
               ["1978/79", "1979"] + [str(a) for a in range(1980, 1988)] + ["1988/89", "1989/90", "1990/91", "1991/92"] +
               [str(a) for a in range(1992, 1999)] + ["1999/00", "2000/01", "2001/02", "2002/03", "2003", "2004/05",
                                                        "2005/06", "2006", "2007/08", "2008/09", "2009/10", "2010/11"] +
               [str(a) for a in range(2012, 2020)] + ["2022", "2023", "2025"])
for _t in _TEMPORADAS:
    _a0 = int(_t[:4])
    _a1 = _a0 + 1 if "/" in _t else _a0
    if _t not in _PAGINAS:
        EDICOES.append(_e(_t, _a0, _a1, [], _nome(_t), obs=_SO_PODIO if _a0 >= 1978 else _SO_CAMPEAO))
        continue
    _pg, _rx, _dep = _PAGINAS[_t]
    _ini = _linha(_pg, _rx, _dep)
    _kw = {"incompleta": _POUCOS} if _t in _INCOMPLETAS else {}
    EDICOES.append(_e(_t, _a0, _a1, [(_pg, _ini, _fim(_pg, _ini))], _nome(_t), torneios=_t in ("2022", "2023", "2025"), **_kw))
# 1982: só a tabela da página
EDICOES[next(i for i, x in enumerate(EDICOES) if x.temporada == "1982")] = _e(
    "1982", 1982, 1982, [], _nome(1982), tabelas=[("cuba82", 11, 23)], obs="só a tabela final da página (cuba82), sem os jogos")

# 1999/00 a 2002/03: empate decidido nos pênaltis, e o vencedor ganha um ponto a mais (cuba00: "after draws a penalty
# shootout follows for an extra point (so 3-2-1-0)"; em 2003 "no more penalty shoot-outs after draws")
for _x in EDICOES:
    if _x.temporada in ("1999/00", "2000/01", "2001/02", "2002/03"):
        _pg = _x.trechos[0][0]
        _x.pontos_fora = ("3 por vitória; empate decidido nos pênaltis: 2 pontos ao vencedor e 1 ao perdedor (a regra está na "
                          "RSSSF cuba00" + ("" if _pg == "cuba00" else f"; as tabelas da {_pg} trazem os empates como vencidos/"
                                            "perdidos nos pênaltis") + ")")   # CUB1-020

# 1948: a tabela final da Federación de La Habana (cuba48), com o desempate do título (sem placar) (CUB1-018)
EDICOES[next(i for i, x in enumerate(EDICOES) if x.temporada == "1948")] = _e(
    "1948", 1948, 1948, [], _nome(1948), tabelas=[("cuba48", 52, 61)],
    obs="a tabela final da Federación de Fútbol de La Habana (cuba48; quatro turnos entre seis clubes); Juventud Asturiana "
        "e España empataram em 1º com 28 pontos, e o desempate de 4 de abril foi \"Juventud Asturiana bt Deportivo España\", "
        "sem placar; o Primer Campeonato de Futbol Nacional (profissional) da mesma página fica de fora")

# observações das edições (CUB1-017, D-112: os campeões da lista da RSSSF ficam, com a nota dela; CUB1-018)
_NOTA_PRA = ("a lista da RSSSF (nota [*{n}]) cita o [Pra 13], que dá o {c} como \"championship leader\" de {a}{w}; fica o "
             "campeão da lista (D-112)")
_TROCA_OBS = {
    "1912": "a página da RSSSF (cuba12) tem as duas primeiras rodadas, a 3ª em parte (um jogo sem resultado conhecido) e a "
            "tabela de depois da 2ª rodada (fica fora da classificação); campeão Rovers AC (\"Champions: Rovers AC\")",
    "1934": "só o campeão (lista da RSSSF, cubachamp.html): a página da temporada (cuba34) tem só uma tabela do Torneo de "
            "Campeones de 6 de novembro (\"Reported Table\", com o Olimpia em 1º), sem os jogos e sem o fim do torneio",
}
_MAIS_OBS = {
    "1913": _NOTA_PRA.format(n=1, c="Euskeria SC", a=1913, w=" (a Wikipédia es dá o Euskeria campeão)"),
    "1914": _NOTA_PRA.format(n=2, c="Euskeria SC", a=1914, w=" (a Wikipédia es dá o Euskeria campeão)"),
    "1916": _NOTA_PRA.format(n=3, c="CD Hispano-América", a=1916, w=" (a Wikipédia es dá o Hispano-América campeão)"),
    "1918": _NOTA_PRA.format(n=4, c="Fortuna SC", a=1918, w=" (a Wikipédia es dá o Fortuna campeão)"),
    "1930": _NOTA_PRA.format(n=5, c="Juventud Asturiana", a=1930, w=""),
}
for _x in EDICOES:
    if _x.temporada in _TROCA_OBS:
        _x.obs = _TROCA_OBS[_x.temporada]
    if _x.temporada in _MAIS_OBS:
        _x.obs = "; ".join(o for o in (_x.obs, _MAIS_OBS[_x.temporada]) if o)

# 1980: o desempate do 8º lugar (Guantánamo x Santiago de Cuba) não é o do título; 2025: o "Play-In" do Apertura é a
# repescagem para o Clausura, não a final do Apertura
next(x for x in EDICOES if x.temporada == "1980").fases = [(r"^Playoff for 8th place.*", "Disputa do 8º lugar")]
next(x for x in EDICOES if x.temporada == "2025").fases = [(r"^Play-In$", "Repescagem")]
# 1998 (CUB1-010): a 1ª fase ("First Round", só tabelas) e o hexagonal de pontos corridos (cuba98: "Hexagonal (apparently also
# known as "semifinal")", 15 rodadas), antes da final ("Championship Playoff")
next(x for x in EDICOES if x.temporada == "1998").fases = [(r"^First Round$", ""), (r"^Hexagonal \(apparently.*", "Hexagonal final")]
