"""Edições da 1ª divisão de Santa Lúcia (lca-1), uma por título, como na lista de campeões da RSSSF (tabless/stluciachamp.html,
25 títulos de 1997 a 2023). Escopo aprovado pelo Guilherme em 16/12/2026 (opção A):

- 1997 a 2023: os títulos da lista; de cada página da temporada só o campeonato nacional de clubes (Premier League, Gold
  Division, Gold Cup, National Football Championship, SLFA First Division; 2005/06 a "Fruta and Wibdeco Football
  Competition"; 2015 a President's Cup, o título da lista). As copas, os torneios entre distritos, a 2ª divisão e as ligas
  regionais das mesmas páginas ficam de fora.
- 1998, 2004/05, 2007/08, 2008 e 2009: só o campeão (sem página, ou a página só diz o campeão). 2014 não houve.
- 2020: o campeonato abandonado (pandemia de covid-19), com os jogos da página e sem campeão.
- Fora os campeões de 1980 a 1988 (a lista não sabe se eram títulos nacionais ou distritais) e a Semi-Professional League
  de 2024 em diante (seleções dos distritos).
"""
from __future__ import annotations

import re
import sys
from dataclasses import dataclass, field
from functools import lru_cache
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent.parent
SLUG = "lca-1"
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
        """3 por vitória (as tabelas de 1999 em diante)."""
        return 3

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
    return f"Campeonato de Santa Lúcia {t}"


EDICOES: list[Edicao] = []
_SO_CAMPEAO = "só o campeão (lista da RSSSF, stluciachamp.html): a RSSSF não tem os jogos desta temporada"
_POUCOS = "a página da RSSSF tem só parte dos jogos"

# temporada -> (página, título do começo, procurar depois da linha, título do fim) das edições com jogos na página; o título
# do fim é o da competição seguinte na página (a 2ª vez que ele aparece: a 1ª é o índice do começo da página)
_PAGINAS = {
    "1997": ("stlucia97", r"Final:", 8, r"1996 \(Cup\)"),
    "1999": ("stlucia99", r"Premier League", 8, r"Gros Islet Football League.*"),
    "2000": ("stlucia00", r"Premier League", 8, r"Heineken FA Cup 2000"),
    "2001": ("stlucia01", r"Premier League", 8, r"Castries League.*"),
    "2002": ("stlucia02", r"Premier League Championship", 8, r"Lower Level"),
    # 2003/04: a "Final Round" de março (Police, VBCC, Ciceron, Bisee Lions, Spartans: a página não sabe se são da 1ª divisão)
    # fica de fora
    "2003/04": ("stlucia03", r"Premier League", 8, r"Final Round"),
    # 2005/06: o torneio de classificação de abril (o começo da página) fica de fora
    "2005/06": ("stlucia05", r"St Lucia Football Association Fruta and Wibdeco Football Competition 2005", 8, r"Local Leagues"),
    "2006/07": ("stlucia07", r"National Football Championship", 8, r"Saint Lucia Football League"),
    "2010": ("stlucia2011", r"Gold Division", 24, r"Silver Division"),
    "2011": ("stlucia2012", r"St\.Lucia Football Association Gold Cup", 22, r"Silver Division"),
    "2012": ("stlucia2012b", r"Premier League", 24, r"First Division"),
    "2013": ("stlucia2013", r"Premier League", 24, r"FA Cup"),
    "2015": ("stlucia2015", r"President's Cup 2015", 20, r"Super League 2015"),
    "2016": ("stlucia2016", r"SLFA First Division 2016", 20, r"President's Cup 2016"),
    "2017": ("stlucia2017", r"SLFA First Division", 18, r"SLFA Supervizions Football League 2017"),
    "2018": ("stlucia2018", r"SLFA First Division 2018", 20, r"President's Cup 2018"),
    "2019": ("stlucia2019", r"SLFA First Division 2019", 20, r"Blackheart/Kashif and Shanghai Knockout Football Tournament 2019"),
    "2020": ("stlucia2020", r"SLFA First Division 2020", 18, r"SLFA Island Cup 2020"),
    "2021": ("stlucia2021", r"SLFA First Division 2021", 18, r"Coca Cola Island Cup 2021"),
    "2022": ("stlucia2022", r"SLFA First Division 2022", 24, r"Second Division 2022"),
    "2023": ("stlucia2023", r"SLFA First Division 2023", 22, r"Second Division 2023"),
}
# só o campeão: sem página (1998, 2004/05, 2009) ou a página só diz o campeão (2007/08, 2008)
_OBS_SO_CAMPEAO = {
    "1998": "só o campeão (lista da RSSSF, stluciachamp.html; outra fonte da lista dá o VSADC): a RSSSF não tem página desta temporada",
    "2004/05": "só o campeão (lista da RSSSF, stluciachamp.html: o título do Northern United é deduzido da participação dele na "
               "Copa dos Campeões da CONCACAF): a RSSSF não tem página desta temporada",
    "2007/08": "só o campeão: a página da RSSSF (stlucia08) só diz \"Champions: GYSO\"",
    "2008": "só o campeão: a página da RSSSF (stlucia08a) só diz \"Champions: Aux Lyons United\"",
    "2009": _SO_CAMPEAO,
}
# a página tem todos os jogos da edição (as outras: só parte deles)
_COMPLETAS = {"2018", "2019", "2021", "2022", "2023"}

_TEMPORADAS = ["1997", "1998", "1999", "2000", "2001", "2002", "2003/04", "2004/05", "2005/06", "2006/07", "2007/08", "2008",
               "2009", "2010", "2011", "2012", "2013", "2015", "2016", "2017", "2018", "2019", "2020", "2021", "2022", "2023"]
for _t in _TEMPORADAS:
    _a0 = int(_t[:4])
    _a1 = _a0 + 1 if "/" in _t else _a0
    if _t not in _PAGINAS:
        EDICOES.append(_e(_t, _a0, _a1, [], _nome(_t), obs=_OBS_SO_CAMPEAO[_t]))
        continue
    _pg, _rx, _dep, _rx_fim = _PAGINAS[_t]
    _ini = _linha(_pg, _rx, _dep)
    _kw = {} if _t in _COMPLETAS else {"incompleta": _POUCOS}
    EDICOES.append(_e(_t, _a0, _a1, [(_pg, _ini, _fim(_pg, _ini, rf"^({_rx_fim})$"))], _nome(_t), **_kw))

# 2020: abandonado pela pandemia de covid-19, sem campeão (lista da RSSSF: "abandoned")
next(x for x in EDICOES if x.temporada == "2020").sem_campeao = (
    "campeonato abandonado (pandemia de covid-19), sem título (lista da RSSSF: \"abandoned\"); a classificação é a tabela da "
    "página no momento da parada")

# 2001: "1/4 Finals" são as quartas de final
next(x for x in EDICOES if x.temporada == "2001").fases = [(r"^1/4 Finals$", "Quartas de final")]
# 2015: a classificação do 1º ao 4º e do 5º ao 8º lugar da President's Cup
next(x for x in EDICOES if x.temporada == "2015").fases = [(r"^Playoff 1st-4th Place$", "Semifinal"),
                                                           (r"^Playoff 5th-8th Place$", "Disputa do 5º ao 8º lugar")]

# 2000, 2003/04 e 2005/06: o empate com gols vale 2 pontos e o 0-0 vale 1 (a tabela dá "empates com gols/0-0": "6  0/2  2")
for _x in EDICOES:
    if _x.temporada in ("2000", "2003/04", "2005/06"):
        _x.pontos_fora = "3 por vitória; empate com gols: 2 pontos; 0-0: 1 ponto (RSSSF: \"score draws yield 2 points\")"
    elif _x.temporada == "1999":   # a tabela só com os pontos: a página presume a mesma regra (LCA1-009)
        _x.pontos_fora = ("3 por vitória; empate com gols: 2 pontos; 0-0: 1 ponto, presumido pela RSSSF (\"it is assumed score "
                          "draws gave 2 points to both teams\")")

# observação da edição
# 2016 (D-134, LCA1-001): os rebaixados que a página dá fora da tabela (só os 3 primeiros; do 4º ao 8º ninguém sabe): sem
# posição, ficam aqui
next(x for x in EDICOES if x.temporada == "2016").obs = (
    "rebaixados: Ciceron Seagulls e Rovers United (RSSSF: \"Relegated: Ciceron Seagulls, Rovers United\"); a página só tem os 3 "
    "primeiros da tabela final e a Wikipédia en diz que não se sabe quem ficou do 4º ao 8º, então os dois ficam sem posição")
# 2018 (D-75, LCA1-002): artilheiro só com duas fontes que se conferem
next(x for x in EDICOES if x.temporada == "2018").obs = (
    "artilheiro fora (D-75): a RSSSF dá 6 gols a Randolph Peltier (Northern United) e Lincoln Phillip (Big Players); a Wikipédia en "
    "dá 7 a Peltier e 6 a Phillip")
