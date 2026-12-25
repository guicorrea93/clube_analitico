"""Edições da 1ª divisão de Barbados (brb-1), uma por título, como na lista de campeões da RSSSF (tablesb/barbchamp.html,
66 títulos de 1937/38 a 2026). Escopo aprovado pelo Guilherme em 22/12/2026 (opção A):

- os 66 títulos e 2020 (abandonado, sem campeão), com os jogos das páginas que existem;
- até 1997 quase só o campeão (1950, 1951, 1952, 1961, 1964, 1966 e 1967 com jogos ou a tabela da página); "not known" sem
  edição;
- de cada página só a 1ª divisão (Premier League / Premier Division); as copas, as divisões de baixo, o Super 8 e as
  repescagens ficam de fora; a liga da Challenge Cup de antes de 1937 (na lista das copas) também.
"""
from __future__ import annotations

import re
import sys
from dataclasses import dataclass, field
from functools import lru_cache
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent.parent
SLUG = "brb-1"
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
    return f"Campeonato de Barbados {t}"


EDICOES: list[Edicao] = []
_SO_CAMPEAO = "só o campeão (lista da RSSSF, barbchamp.html): a RSSSF não tem os jogos desta temporada"

# fim da 1ª divisão na página: o título da competição seguinte
_FIM_PREMIER = (r"^(Barbados Cups? .*|Barbados Cup Competitions.*|FA Cup.*|BFA [A-Za-z].*(Cup|League|Division).*|Knock-?Out (Cup|Tournament).*|Milisport Cup.*|"
                r"Carib/Multi.*|Second Level.*|Third Level.*|Fourth Level.*|Division (1|One|2|Two|3|Three)( .*)?|Remy Martin.*|"
                r"Barbados Football Association.*|Guinness Super 8.*|Super 8.*|Promotion/Relegation Playoff.*|Relegation Playoff|"
                r"Prime Minister's Cup|Championship Cup|Republic Cup.*|Capellisport.*|Second Division|Third Division|"
                r"Barbados Division 2.*|Barbados knock-out.*|.*Knock-?[Oo]ut (Cup|Tournament|Competition).*|About this document|list of champions|\d{4}(/\d{2,4})?)$")
# temporada -> (página, título do começo, procurar depois da linha); nas páginas de 2010 em diante o título vem duas vezes
_PAGINAS = {
    "1950": ("barb50", r"First Division", 8), "1951": ("barb51", r"First Division", 8), "1952": ("barb52", r"First Division", 8),
    "1961": ("barb61", r"Barbados Division 1 partial table 1961:", 8), "1964": ("barb64", r"Barbados Division 1 1964, reportedly", 8),
    "1966": ("barb66", r"Barbados Division 1 1966: \(reportedly\)", 8), "1967": ("barb67", r"Barbados Division 1 1967: \(reportedly\)", 8),
    "1998": ("barb98", r"First Round \[3-2-1-0.*", 8), "1999": ("barb99", r"Premier League", 8),
    "2000": ("barb00", r"Premier League", 8), "2001": ("barb01", r"Premier League", 8),
    "2002": ("barb02", r"Premier League \(CBC Krosfyah Olympio Premier League 2002\)", 8),
    "2020": ("barb2020", r"Premier League", 13),
}
for _a in range(2003, 2010):
    _PAGINAS[str(_a)] = (f"barb{_a % 100:02d}", r"Premier Division", 8)
for _a in range(2010, 2020):
    _PAGINAS[str(_a)] = (f"barb{_a}", r"Digicel Premier League", 17)
for _a in range(2023, 2027):
    _PAGINAS[str(_a)] = (f"barb{_a}", r"Premier League", 17)

_TEMPORADAS = (["1937/38", "1938/39", "1947/48"] + [str(a) for a in range(1949, 1953)] + [str(a) for a in range(1959, 1977)] +
               ["1978", "1981", "1982", "1984", "1985", "1986", "1987", "1988", "1989", "1990", "1992", "1993"] +
               [str(a) for a in range(1995, 2021)] + ["2023", "2024", "2025", "2026"])
# 2019: a temporada começou em 21/10/2018 (Wikipedia en "2018-19 Barbados Premier League"; ogol, edição 141631): o rótulo
# "2019" da lista fica, e os jogos de out-dez ficam em 2018 (BRB1-007)
_ANO_INICIO = {"2019": 2018}
for _t in _TEMPORADAS:
    _a1 = int(_t[:4]) + (1 if "/" in _t else 0)
    _a0 = _ANO_INICIO.get(_t, int(_t[:4]))
    if _t not in _PAGINAS:
        EDICOES.append(_e(_t, _a0, _a1, [], _nome(_t), obs=_SO_CAMPEAO))
        continue
    _pg, _rx, _dep = _PAGINAS[_t]
    _ini = _linha(_pg, _rx, _dep)
    EDICOES.append(_e(_t, _a0, _a1, [(_pg, _ini, _fim(_pg, _ini, _FIM_PREMIER))], _nome(_t)))

next(x for x in EDICOES if x.temporada == "2020").sem_campeao = (
    "campeonato abandonado (pandemia de covid-19; lista da RSSSF: \"abandoned\"), sem título; a classificação é a tabela da "
    "página no momento da parada")
# só parte dos jogos na página (as tabelas são a classificação): os anos antigos com página, 1998 a 2002 e 2004
for _x in EDICOES:
    if _x.trechos and (_x.ano_inicio < 1997 or _x.temporada in ("1998", "1999", "2000", "2002", "2004")):
        _x.incompleta = "a página da RSSSF tem só parte dos jogos (ou só a tabela)"
# 2001: a página tem os 72 jogos e a "Final Table" (BRB1-001); os empates iam aos pênaltis: 2 pontos para quem ganha e 1
# para quem perde
next(x for x in EDICOES if x.temporada == "2001").pontos_fora = (
    "empate decidido nos pênaltis: 2 pontos para quem ganha e 1 para quem perde (a \"Final Table\" dá os empates ganhos e "
    "perdidos nos pênaltis)")
