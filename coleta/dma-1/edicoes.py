"""Edições da 1ª divisão de Dominica (dma-1), uma por título, como na lista de campeões da RSSSF (tablesd/domichamp.html).
Escopo aprovado pelo Guilherme em 22/12/2026 (opção A): os 59 títulos da lista, de 1958 a 2026 (1985 com dois campeões,
Kensborough United e Harlem Bombers), e os 3 abandonados com página (1975, 2017/18 e 2021): 62 edições.

- "Division I" de 1958 a 1987 e "Premier League"/"Premiere Division" de 1988 em diante: o mesmo campeonato, só com a troca de
  nome; não há ligas paralelas;
- o ano da lista é o ano em que a temporada termina: aqui a temporada leva o nome da página ("2001/02" é o "2002" da lista,
  "2009/10" é o "2010"; 2009, de fevereiro a maio, e 2009/10 são temporadas diferentes); "2020" é a página "2019/20"
  ("Premier League 2020", jogada de janeiro a outubro de 2020);
- 11 títulos só com o campeão, sem página (1961, 1981, 1983, 1985, 1989 e 1991 a 1996); páginas só com o campeão (1958, 1959,
  1976, 1998, 2003/04 e 2007/08) ou só com a tabela (1987, 1997, 2001 e 2001/02);
- ficam de fora os anos "unknown" (1950-57, 1960, 1982, 1984, 1990), 2022 ("not held": só a Patrick John's Cup), 1980 e
  2010/11 (fora da lista), as copas, as divisões de baixo, a Intermediate, a All-Island, as ligas comunitárias e os playoffs
  de acesso e rebaixamento.
"""
from __future__ import annotations

import re
import sys
from dataclasses import dataclass, field
from functools import lru_cache
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent.parent
SLUG = "dma-1"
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

    @property
    def pontos_vitoria(self) -> int:
        """2 por vitória até 1979 (as tabelas da página: 1964, 1966, 1979); 3 de 1987 em diante (1987: 8 vitórias e 2 empates
        dão 26). De 1980 a 1986 não há tabela."""
        return 3 if self.ano_inicio >= 1987 else 2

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
    return f"Campeonato Dominiquense {t}"


EDICOES: list[Edicao] = []
_SO_CAMPEAO = "só o campeão (lista da RSSSF, domichamp.html): a RSSSF não tem página desta temporada"
_SO_CAMPEAO_PAG = "só o campeão (lista da RSSSF, domichamp.html): a página da temporada ({}) não tem os jogos nem a tabela"
_POUCOS = "a página da RSSSF tem só parte dos jogos"
_CONHECIDOS = "a página da RSSSF tem só os jogos conhecidos (\"Known results\") e a tabela feita com eles"

# fim da 1ª divisão na página: o título da competição seguinte
FIM_DMA = (r"^(Division II|Division One.*|Div\.? I{1,2} Kno.*|Knock-?[Oo]ut .*|'Keep Fit' League.*|Pointe Michel Football League.*|"
           r"Intermediate (Division|League).*|Soccerama.*|President's .*|Community Football Leagues|Cup Final.*|"
           r"Bath Estate Football League|Dominica Cup.*|First Division.*|Unclear competition|Clash of the Champions.*|"
           r"All[- ]Island .*|Promotion/Relegation Playoff|Nation'?s? Cup.*|Champions Cup.*|Sign Man Nation.*|Local Leagues.*|"
           r"Premier Knockout.*|Ultra Nations Cup|Gilette .*|J\. B\. Yankey.*|O\. D\. Brisbane.*|Quenchi.*|All Nations.*|"
           r"FA Cup.*|Patrick John.*|Cup Tournaments.*|DFA Recovery.*|Mackeson.*|About this document|list of champions|"
           r"\d{4}(/\d{2,4})?)\s*$")

# temporada -> (página, título do começo, procurar depois da linha, título do fim ou None: FIM_DMA). De 2009/10 em diante a
# página abre com um sumário que repete os títulos das seções: o começo é procurado depois dele
_PAGINAS: dict[str, tuple[str, str, int, str | None]] = {
    "1962": ("domi62", r"Known result \(possibly part of 1962/3 season\)", 8, None),
    "1968": ("domi68", r"Division I", 8, None),
    "1988": ("domi88", r"Premier League", 8, None),
    "1999": ("domi99", r"Premier League \[Start July 1999\]", 8, None),
    "2000": ("domi00", r"Premier League", 8, None),
    "2002/03": ("domi03", r"Championship 2002/03", 8, None),
    "2004/05": ("domi05", r"Dominica 2004/05", 6, None),
    "2005/06": ("domi06", r"CLICO Premiere Division", 8, None),
    "2006/07": ("domi07", r"Premiere Division 2006/07", 8, None),
    "2009": ("domi09", r"Premiere Division", 8, None),
    "2009/10": ("domi2010", r"Mr\. Pain Windows and Doors Materials Limited Premier Division League", 15, None),
    "2011/12": ("domi2012", r"Premier League", 20, None),
    "2012/13": ("domi2013", r"Premier League", 17, None),
    "2013/14": ("domi2014", r"Premier League", 15, None),
    "2014/15": ("domi2015", r"Premier League", 15, None),
    "2015/16": ("domi2016", r"Premier League", 15, None),
    "2016/17": ("domi2017", r"Premier League", 13, None),
    "2017/18": ("domi2018", r"Premier League", 15, None),
    "2018/19": ("domi2019", r"Premier League", 13, None),
    "2020": ("domi2020", r"Premier League 2020", 19, None),
    "2021": ("domi2021", r"Premier League 2021", 17, None),
    "2023": ("domi2023", r"Premier League 2023", 15, None),
    "2024": ("domi2024", r"Premier League 2024", 17, None),
    "2025": ("domi2025", r"Premier League 2025", 17, None),
    "2026": ("domi2026", r"Premier League 2026", 15, None),
}
# 1963 a 1979: a seção "Division I" logo no começo da página
for _a in (1963, 1964, 1965, 1966, 1967, 1969, 1970, 1971, 1972, 1973, 1974, 1975, 1977, 1978, 1979, 1986):
    _PAGINAS[str(_a)] = (f"domi{_a % 100:02d}", r"Division I", 8, None)

# páginas só com o campeão (a lista também dá) e páginas só com a tabela
_SO_PAGINA = {"1958": "domi58", "1959": "domi59", "1976": "domi76", "1998": "domi98", "2003/04": "domi04", "2007/08": "domi08"}
_SO_TABELA: dict[str, tuple[str, int, int]] = {"1987": ("domi87", 12, 26), "1997": ("domi97", 12, 29),
                                                "2001": ("domi01", 13, 27), "2001/02": ("domi02", 13, 46)}

_TEMPORADAS = (["1958", "1959", "1961"] + [str(a) for a in range(1962, 1980)] +
               ["1981", "1983", "1985", "1986", "1987", "1988", "1989"] + [str(a) for a in range(1991, 2002)] +
               ["2001/02", "2002/03", "2003/04", "2004/05", "2005/06", "2006/07", "2007/08", "2009", "2009/10",
                "2011/12", "2012/13", "2013/14", "2014/15", "2015/16", "2016/17", "2017/18", "2018/19", "2020", "2021",
                "2023", "2024", "2025", "2026"])
# com só parte dos jogos: os "Known results" de 1963 a 1979 (1966 é completo; 1968 só com um jogo), os jogos soltos de 1962,
# 1986, 1999, 2000, 2002/03 e 2004/05, e os jogos parciais de 2005/06, 2006/07, 2009, 2009/10, 2011/12 e 2013/14
_INCOMPLETAS = {str(a): _CONHECIDOS for a in (1963, 1964, 1965, 1967, 1969, 1970, 1971, 1972, 1973, 1974, 1977, 1978, 1979)}
_INCOMPLETAS.update({"1962": "a página da RSSSF tem só um jogo (\"Known result\", talvez da temporada 1962/63)",
                     "1968": "a página da RSSSF tem só um jogo (a liga teve só dois clubes)",
                     "1975": "a página da RSSSF tem só os 2 jogos de antes do abandono",
                     "1986": "a página da RSSSF tem só um jogo",
                     "1999": "a página da RSSSF tem só 2 jogos e o topo da tabela final",
                     "2000": "a página da RSSSF tem só um jogo e o topo da tabela",
                     "2002/03": "a página da RSSSF tem só um jogo (o de 29 de dezembro de 2002, que deu o título ao Harlem United)",
                     "2004/05": "a página da RSSSF tem só um jogo e a tabela final",
                     "2005/06": _POUCOS + " e duas tabelas do meio do campeonato (e o topo da tabela final)",
                     "2006/07": _POUCOS + " e o topo da tabela final",
                     "2009": _POUCOS + ", sem a tabela",
                     "2009/10": _POUCOS + " e o topo de duas tabelas do meio do campeonato",
                     "2011/12": _CONHECIDOS,
                     "2013/14": ("a página da RSSSF tem os jogos das 9 primeiras rodadas e parte das outras 5, a tabela da 9ª "
                                 "rodada e só os dois primeiros da tabela final")})

for _t in _TEMPORADAS:
    _a0 = int(_t[:4])
    _a1 = _a0 + 1 if "/" in _t else _a0
    if _t in _SO_PAGINA:
        EDICOES.append(_e(_t, _a0, _a1, [], _nome(_t), obs=_SO_CAMPEAO_PAG.format(_SO_PAGINA[_t])))
        continue
    if _t in _SO_TABELA:
        _pg, _i, _f = _SO_TABELA[_t]
        EDICOES.append(_e(_t, _a0, _a1, [], _nome(_t), tabelas=[(_pg, _i, _f)],
                          obs=f"só a tabela final da página ({_pg}), sem os jogos"))
        continue
    if _t not in _PAGINAS:
        EDICOES.append(_e(_t, _a0, _a1, [], _nome(_t), obs=_SO_CAMPEAO))
        continue
    _pg, _rx, _dep, _rf = _PAGINAS[_t]
    _ini = _linha(_pg, _rx, _dep)
    _f = _linha(_pg, _rf, _ini + 1) if _rf else _fim(_pg, _ini, FIM_DMA)
    EDICOES.append(_e(_t, _a0, _a1, [(_pg, _ini, _f)], _nome(_t), incompleta=_INCOMPLETAS.get(_t, "")))

_ABANDONO = "campeonato abandonado (lista da RSSSF: \"abandoned\"), sem título"
for _x in EDICOES:
    if _x.temporada == "1975":
        _x.sem_campeao = _ABANDONO + " (\"Championship abandoned at Sep 5\")"
    elif _x.temporada == "2017/18":
        _x.sem_campeao = (_ABANDONO + " (os estragos do furacão Maria, em setembro de 2017); a classificação é a tabela da "
                          "página depois das 4 rodadas jogadas")
    elif _x.temporada == "2021":
        _x.sem_campeao = _ABANDONO + "; a classificação é a tabela da página no momento da parada (\"Table at abandonment\")"
