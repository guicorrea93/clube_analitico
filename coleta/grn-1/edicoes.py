"""Edições da 1ª divisão de Granada (grn-1), uma por título, como na lista de campeões da RSSSF (tablesg/grenadachamp.html,
30 títulos de 1962 a 2025). Escopo aprovado pelo Guilherme em 16/12/2026 (opção A):

- os 30 títulos e as 5 edições sem campeão que têm página (2004, 2009 e 2010 abandonadas, 2016 sem final, 2019/20 abandonada
  depois de um jogo), com os jogos da página;
- 1962 a 1997 quase só o campeão (1986 com a tabela final; 1998 com a final); "not known" e "no competition" sem edição;
- de cada página só a 1ª divisão (Premier League / Premier Division); as copas, a 1ª e a 2ª divisões de baixo, as ligas
  regionais e a GFA Club Championship de 2020 (o torneio que ficou no lugar do campeonato) ficam de fora; 2026, em andamento,
  também.
"""
from __future__ import annotations

import re
import sys
from dataclasses import dataclass, field
from functools import lru_cache
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent.parent
SLUG = "grn-1"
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
        """3 por vitória."""
        return 3 if self.ano_inicio >= 1990 else 2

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





def _nome(t) -> str:
    return f"Campeonato de Granada {t}"


EDICOES: list[Edicao] = []
_SO_CAMPEAO = "só o campeão (lista da RSSSF, grenadachamp.html): a RSSSF não tem os jogos desta temporada"

# fim da 1ª divisão na página: o título da competição seguinte
_FIM_PREMIER = (r"^(Promotion/Relegation Playoff.*|Cup Tournaments?.*|Cup Competitions|FA Cup|GFA .*|First Division.*|"
                r"Second Division.*|Second Level.*|Third Level.*|Division I|Division II|Waggy T.*|Heineken Super League|"
                r"Pure Grenada Cup.*|Conference League.*|Carriacou.*|A DIGICEL-sponsored.*|Knockout Cup.*|Local Competitions.*|"
                r"Intermediate League.*|Champion of Champions.*|Mackeson Cup.*|About this document|list of champions|"
                r"\d{4}(/\d{2,4})?)$")
# temporada -> (página, título do começo, procurar depois da linha); nas páginas de 2010 em diante o título vem duas vezes (a 1ª
# é o índice do começo da página)
_PAGINAS = {
    "1995": ("grenada95", r"Known result \[just before Oct 18\]", 8),   # o único resultado conhecido (GRN1-012)
    "1998": ("grenada98", r"Heineken League", 8), "1999": ("grenada99", r"First Level \(Premier League\)", 8),
    "2000": ("grenada00", r"First Level \(Premier League\)", 8), "2001": ("grenada01", r"First Level \(Premier League\)", 8),
    "2002": ("grenada02", r"Premier League", 8), "2003": ("grenada03", r"Premier Division", 8),
    "2004": ("grenada04", r"Premier Division", 8),
    "2005": ("grenada05", r"Digicel Premier League Tournament", 8),   # o torneio de pré-temporada (o começo da página) fica de fora
    "2006": ("grenada06", r"Premier Division", 8), "2007": ("grenada07", r"Premier Division", 8),
    "2008": ("grenada08", r"Premier Division", 8), "2009": ("grenada09", r"Premier Division", 8),
    "2019/20": ("grenada2020", r"Premier Division 2019/20", 17), "2021/22": ("grenada2021", r"Premier Division 2021/22", 25),
}
for _t, _pg in (("2010", "grenada2010"), ("2011", "grenada2011"), ("2012", "grenada2012"), ("2013", "grenada2013"),
                ("2014", "grenada2014"), ("2015", "grenada2015"), ("2016", "grenada2016"), ("2017/18", "grenada2017"),
                ("2018/19", "grenada2019"), ("2023/24", "grenada2023"), ("2024/25", "grenada2024"), ("2025", "grenada2025")):
    _PAGINAS[_t] = (_pg, r"Premier Division", 17)

_TEMPORADAS = ["1962", "1975/76", "1982", "1984", "1986", "1994", "1995", "1996", "1997", "1998", "1999", "2000", "2001", "2002",
               "2003", "2004", "2005", "2006", "2007", "2008", "2009", "2010", "2011", "2012", "2013", "2014", "2015", "2016",
               "2017/18", "2018/19", "2019/20", "2021/22", "2023/24", "2024/25", "2025"]
# 2010: os últimos jogos são de 22 e 23/01/2011 ("[Jan 22]", antes do abandono): o rótulo "2010" da lista fica (GRN1-011)
_ANO_FIM = {"2010": 2011}
for _t in _TEMPORADAS:
    _a0 = int(_t[:4])
    _a1 = _ANO_FIM.get(_t, _a0 + 1 if "/" in _t else _a0)
    if _t not in _PAGINAS:
        EDICOES.append(_e(_t, _a0, _a1, [], _nome(_t), obs=_SO_CAMPEAO))
        continue
    _pg, _rx, _dep = _PAGINAS[_t]
    _ini = _linha(_pg, _rx, _dep)
    EDICOES.append(_e(_t, _a0, _a1, [(_pg, _ini, _fim(_pg, _ini, _FIM_PREMIER))], _nome(_t)))
# 1986: só a tabela final da página (grenada86)
EDICOES[next(i for i, x in enumerate(EDICOES) if x.temporada == "1986")] = _e(
    "1986", 1986, 1986, [], _nome("1986"), tabelas=[("grenada86", 12, 28)], obs="só a tabela final da página (grenada86), sem os jogos")

# sem campeão (lista da RSSSF)
_SEM = {
    "2004": "campeonato abandonado (lista da RSSSF: \"abandoned\"; o Police SC, da 2ª divisão, ganhou um torneio alternativo), sem título",
    "2009": "campeonato abandonado (lista da RSSSF: \"abandoned\"), sem título",
    "2010": "campeonato abandonado (lista da RSSSF: \"abandoned\"; o Paradise ficou com o prêmio do 1º lugar), sem título",
    "2016": "campeonato sem final (lista da RSSSF: \"not finished\": só dois dos quatro primeiros jogaram a decisão; não se sabe "
            "se o título foi do Paradise, do Hard Rock ou de ninguém), sem título (D-214); a Wikipédia en da temporada diz "
            "\"By default, Hard Rock won the league title after beating St. John's Sports 4-0 on aggregate in their semifinal "
            "series. St. John's was the default runner-up\", sem citar fonte, e a lista da mesma Wikipédia dá \"not finished\"",
    "2019/20": "campeonato abandonado depois de um jogo (lista da RSSSF: \"abandoned\"; no lugar houve a GFA Club Championship, "
               "que fica de fora), sem título",
}
for _x in EDICOES:
    if _x.temporada in _SEM:
        _x.sem_campeao = _SEM[_x.temporada]

# só parte dos jogos na página (as tabelas são a classificação): 1998 (a final), 1999, 2000, 2002 (uma rodada), 2003, 2004, 2006 e
# 2009; 2001: só a tabela final
for _x in EDICOES:
    if _x.temporada in ("1995", "1998", "1999", "2000", "2002", "2003", "2004", "2006", "2009"):
        _x.incompleta = "a página da RSSSF tem só parte dos jogos"
_i = next(i for i, x in enumerate(EDICOES) if x.temporada == "2001")
EDICOES[_i] = _e("2001", 2001, 2001, [], _nome("2001"), tabelas=EDICOES[_i].trechos,
                 obs="só a tabela final da página (grenada01), sem os jogos")
