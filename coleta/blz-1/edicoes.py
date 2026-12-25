"""Edições da 1ª divisão de Belize (blz-1), uma por título, como na lista de campeões da RSSSF (tablesb/belizechamp.html).
Escopo aprovado pelo Guilherme em 22/12/2026 (opção A): a liga nacional de 1991 (a 1ª temporada semiprofissional, "Belize
Semi-Pro Football League") ao Opening 2026/27, 53 títulos, e os 2 torneios abandonados (2011 Spring e 2019/20 Spring):

- 1991 a 2001/02 ("National Division"); 2002/03 a 2004 a BPFL ("BPFL Regent Challenge Champions Cup", a liga dissidente, com
  os clubes da liga nacional; o torneio "A" da federação fica de fora); 2005 a 2006 a "National League"; 2006 (a BPFL de
  agosto a dezembro de 2006, página belize07: aqui "2006/07", para não repetir o "2006" da National League) a 2011 a "RFG
  Insurance League/Belize Premier Football League"; 2012 em diante a "Premier League of Belize"; 2021/22 o "FFB Top League
  Tournament", que a substituiu (a RSSSF soma os títulos no total desde 2006);
- dois torneios por temporada de 2009 em diante (Spring e Fall; depois Opening e Closing): o Fall/Opening é "AAAA Apertura"
  (o ano em que começa) e o Spring/Closing é "AAAA Clausura", como as outras ligas da CONCACAF;
- a liga de Belize City (1919/20 a 1978/79), a Inter-District (1952 a 1979/80), os participantes da Copa dos Campeões (1984/85
  a 1990/91), o torneio "A" de 2002/03 e 2003/04, a Super League of Belize (liga não filiada à federação, de 2006 a 2011,
  que a lista da RSSSF não conta; D-221 B) e o Closing 2026/27 (em andamento) ficam de fora;
- o Opening de 2010/11, 2013/14 e 2014/15 termina no ano seguinte: ano_fim = o ano do último jogo (BLZ1-011; o rótulo fica).
"""
from __future__ import annotations

import re
import sys
from dataclasses import dataclass, field
from functools import lru_cache
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent.parent
SLUG = "blz-1"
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
    return f"Campeonato Belizenho {t}"


EDICOES: list[Edicao] = []
_SO_CAMPEAO = "só o campeão (lista da RSSSF, belizechamp.html): a RSSSF não tem os jogos desta temporada"
_SO_PODIO = "só o campeão e o vice (lista da RSSSF, belizechamp.html): a RSSSF não tem os jogos desta temporada"
_POUCOS = "a página da RSSSF tem só parte dos jogos"

# fim da 1ª divisão na página: o título da competição seguinte
FIM_BLZ = (r"^([Cc]lub [Dd]irectory.*|Belize Premier Football League 20\d\d - Club Directory|Inter-District Tournament.*|"
           r"National Amateur.*|National Interdistrict.*|District Leagues.*|Regional Leagues.*|Lower (Levels|\(Regional\)).*|"
           r"Other Tournaments.*|Dangriga Mayor's Cup.*|(Belize Bank )?Super League.*|Second Level.*|Cup Tournaments.*|"
           r"Cups \d.*|FFB Cup.*|FFB Tournament|Prime Minister's Cup.*|Relegation Tournament.*|Belize A League.*|A-League.*|"
           r"Belize District Championship|TIDE Freshwater.*|First Division( 20\d\d.*)?:?|BDFA First Division.*|"
           r"Belize League Cup.*|Promotion/Relegation.*|(Belize \d{4}/\d{2} )?Second Level.*|"
           r"Belmopan|About this document|list of champions|\d{4}(/\d{2,4})?)\s*$")

# temporada -> (página, título do começo, procurar depois da linha, título do fim ou None: FIM_BLZ)
_A, _C = "Apertura", "Clausura"
_PAGINAS: dict[str, tuple[str, str, int, str | None]] = {
    "1991": ("belize91", r"Belize Semi-Pro Football League 1991", 8, None),
    "1995/96": ("belize96", r"Regular Season", 8, None),
    "1996/97": ("belize97", r"\[Sep 9\]", 8, None),
    "1997/98": ("belize98", r"Northern League:", 8, None),
    "1998/99": ("belize99", r"Belize 1998/99", 6, None),
    "1999/00": ("belize00", r"Belize 1999/2000", 6, None),
    "2000/01": ("belize01", r"Belize 2000/01", 6, None),
    "2001/02": ("belize02", r"BPFL Regent Challenge Champions Cup", 8, None),
    "2002/03": ("belize03", r"BPFL Regent Challenge Champions Cup 2002/03", 8, r"Cups 2002/03"),
    "2003": ("belize04", r"BPFL Regent Challenge Champions Cup 2003/04", 8, None),
    "2004": ("belize04a", r"BPFL Regent Challenge Champions Cup 2004", 8, None),
    "2005": ("belize05", r"Belize 2005", 6, None),
    "2005/06": ("belize06", r"RFG Insurance Cup Competition 2005/06", 8, None),
    "2006": ("belize06a", r"RFG Insurance Trophy Tournament 2006", 8, None),
    "2006/07": ("belize07", r"2006 Belize Premier Football League Regent Insurance Cup Tournament", 8, None),
    "2007": ("belize07a", r"2007 RFG Insurance League \(Spring Season\)", 8, r"Club Directory 2007"),
    "2007/08": ("belize08", r"2007/08 RFG Insurance Cup", 8, None),
    "2008": ("belize09", r"Belize Premier Football League 2008", 8, None),
    f"2009 {_C}": ("belize09a", r"Belize Premier Football League 2009 \(Spring Season\)", 14, r"Belize Premier Football League 2009 \(Fall Season\)"),
    f"2009 {_A}": ("belize09a", r"Belize Premier Football League 2009 \(Fall Season\)", 100, None),
    f"2010 {_C}": ("belize2010", r"Caribbean Motors Cup 2010 \(Spring Season\)", 13, r"Caribbean Motors Cup 2010/11 \(Fall Season\)"),
    f"2010 {_A}": ("belize2010", r"Caribbean Motors Cup 2010/11 \(Fall Season\)", 100, None),
    f"2011 {_C}": ("belize2011", r"Belize Premier Football League 2011", 11, None),
    f"2012 {_C}": ("belize2012", r"Spring Season 2012", 15, r"Fall Season 2012"),
    f"2012 {_A}": ("belize2012", r"Fall Season 2012", 15, None),
    f"2013 {_C}": ("belize2013", r"Spring Season 2013", 15, None),
    f"2013 {_A}": ("belize2014", r"PLB Belikin Cup \(Fall Season\) 2013", 17, r"Spring Season 2014"),
    f"2014 {_C}": ("belize2014", r"Spring Season 2014", 18, None),
}
# 2014/15 a 2019/20: "Fall Season AAAA/BB" e "Spring Season AAAA+1"; 2021/22 a 2025/26: "Opening Season AAAA" e "Closing Season
# AAAA+1"; o 1º título de cada um é o índice da página
for _a in range(2014, 2026):
    if _a == 2020:
        continue
    _pg = f"belize{_a + 1}"
    _ab, _fe = ((f"Fall Season {_a}/{(_a + 1) % 100:02d}", f"Spring Season {_a + 1}") if _a < 2020 else
                (f"Opening Season {_a}", f"Closing Season {_a + 1}"))
    _PAGINAS[f"{_a} {_A}"] = (_pg, re.escape(_ab), 15, re.escape(_fe))
    _PAGINAS[f"{_a + 1} {_C}"] = (_pg, re.escape(_fe), 15, None)
_PAGINAS[f"2026 {_A}"] = ("belize2027", r"Opening Season 2026", 15, r"Closing Season 2027")

_TEMPORADAS = (["1991", "1991/92", "1992/93", "1993/94", "1994/95", "1995/96", "1996/97", "1997/98", "1998/99", "1999/00",
                "2000/01", "2001/02", "2002/03", "2003", "2004", "2005", "2005/06", "2006", "2006/07", "2007", "2007/08", "2008"] +
               [f"{a} {m}" for a in range(2009, 2021) for m in (_C, _A) if (a, m) not in ((2011, _A), (2020, _A))] +
               [f"2021 {_A}"] + [f"{a} {m}" for a in range(2022, 2027) for m in (_C, _A)])
_INCOMPLETAS = {"1991", "1995/96", "1996/97", "1997/98"}
# Opening que termina no ano seguinte (os últimos jogos: 13/02/2011, 08/02/2014, 18/01/2015): ano_fim + 1 (BLZ1-011)
_APERTURA_ANO_SEGUINTE = {f"2010 {_A}", f"2013 {_A}", f"2014 {_A}"}
for _t in _TEMPORADAS:
    _a0 = int(_t[:4])
    _a1 = _a0 + 1 if "/" in _t or _t in _APERTURA_ANO_SEGUINTE else _a0
    if _t not in _PAGINAS:
        EDICOES.append(_e(_t, _a0, _a1, [], _nome(_t), obs=_SO_PODIO if _t in ("1993/94", "1994/95") else _SO_CAMPEAO))
        continue
    _pg, _rx, _dep, _rf = _PAGINAS[_t]
    _ini = _linha(_pg, _rx, _dep)
    _f = _linha(_pg, _rf, _ini + 1) if _rf else _fim(_pg, _ini, FIM_BLZ)
    EDICOES.append(_e(_t, _a0, _a1, [(_pg, _ini, _f)], _nome(_t), incompleta=_POUCOS if _t in _INCOMPLETAS else ""))

for _x in EDICOES:
    if _x.temporada in (f"2011 {_C}", f"2020 {_C}"):
        _x.sem_campeao = ("campeonato abandonado (lista da RSSSF: \"abandoned\"), sem título; a classificação é a tabela da página "
                          "no momento da parada")
    if _x.temporada in (f"2021 {_A}", f"2022 {_C}"):
        _x.nome_oficial = f"FFB Top League {_x.temporada}"

# 1999/00: o 3º jogo da final ("Playoff [Jun 18, Belize City]", depois de 2-0 e 0-2) é da final, não o quadrangular
next(x for x in EDICOES if x.temporada == "1999/00").fases = [(r"^Playoff \[Jun 18.*", "Final")]

# 2012 Clausura: a página tem só as tabelas finais das duas zonas e os jogos dos playoffs; as tabelas são a classificação
next(x for x in EDICOES if x.temporada == "2012 Clausura").incompleta = (
    "a página da RSSSF tem só as tabelas finais das zonas e os jogos dos playoffs (sem os jogos da fase regular)")
