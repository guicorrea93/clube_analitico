"""Edições da 1ª divisão de Aruba (aru-1), uma por título, como na lista de campeões da RSSSF (tablesa/arubachamp.html).
Escopo aprovado pelo Guilherme em 22/12/2026 (opção A): os 87 títulos da A.V.B. de 1930/31 a 2025/26 (1944 com o campeão
desconhecido: Aruba Juniors ou Hollandia) e os 2 campeonatos abandonados sem campeão (1933/34 e 2019/20), 89 edições:

- 1930/31 a 1959: o Escudo Rodger (Captain R. Rodger Shield; a de 1930/31 é anterior à fundação da A.V.B., em 1932);
- 1960 a 1985: o campeão e o vice de Aruba iam para a Kopa Antiano (Antilhas Holandesas); de 1959 a 1984 a liga de Aruba
  está numa seção das páginas das Antilhas (tablesn/nedantAA.html, "Aruba <temporada>"; aruba64, aruba67 e aruba68 também
  são páginas das Antilhas);
- 1986 a 2025/26: o campeonato depois do "status aparte" (a A.V.B. na FIFA desde 1988); até 1974 pontos corridos, de 1975 em
  diante fase regular e playoffs (Buelta di 6, Calle 6/Gold League, Calle 4, final);
- ficam de fora a LIPROF de 1990 (a liga dissidente semiprofissional, em itálico na lista: aruba90.html#liprof), o Torneo
  AVB 2021 (não oficial), o futebol da refinaria de Lago (aruba4856lago), a Kopa Antiano, as copas, as divisões de baixo, a
  repescagem contra os clubes da 2ª divisão e a 2026/27 (em andamento).
"""
from __future__ import annotations

import re
import sys
from dataclasses import dataclass, field
from functools import lru_cache
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent.parent
SLUG = "aru-1"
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
        """Pela própria tabela publicada (2 ou 3 por vitória: o que fecha com mais linhas); sem tabela, 3 a partir de 1995."""
        return _pv(self.temporada, tuple(self.trechos or self.tabelas), self.ano_inicio)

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


@lru_cache(maxsize=None)
def _pv(temporada: str, trechos: tuple, ano: int) -> int:
    r = _rsssf()
    dois = tres = 0
    for pagina, ini, fim in trechos:
        for l in _texto(pagina)[ini:fim]:
            t = r.linha_tabela(l)
            if t and t["v"] + t["e"] > 0 and t.get("pts") is not None:
                dois += t["pts"] == 2 * t["v"] + t["e"]
                tres += t["pts"] == 3 * t["v"] + t["e"]
    if dois == tres:
        return 3 if ano >= 1995 else 2
    return 3 if tres > dois else 2


def _linha(pagina: str, rx: str, depois: int = 0) -> int:
    ls = _texto(pagina)
    for i in range(depois, len(ls)):
        if re.fullmatch(rx, ls[i].strip(), re.I):
            return i
    raise ValueError(f"{pagina}: título {rx!r} não achado")


# fim da 1ª divisão na seção: o título da competição seguinte (as divisões de baixo, as copas, a próxima ilha da página das
# Antilhas, a repescagem com os clubes da 2ª divisão)
FIM_ARU = (r"^(Tweede Klasse|A-Klasse|B-Klasse|Overgangsklasse|Reserve Hoofdklasse|C-Klasse|Eerste Divisie|Tweede Divisie|"
           r"Division Prom[eé].*|Division Uno.*|Division Dos.*|Second Level.*|Third Level.*|Silver League|LIPROF|"
           r"Promotion/Relegation( Playoff)? \d.*|Promotion Playoff:?|Second Division Playoff.*|A\.V\.B\. Wisseltrofee.*|A\.V\.B\.-Trophee.*|Koningin Juliana.*|"
           r"Rodriguezbeker|A\.S\.U\..*|Knock-out Tournament|Districtkampioenschap|(Torneo )?Copa .*|Cup \d.*|Kop?a Anti.*|"
           r"(Cura[çc]ao|Bonaire|Aruba) \d{4}.*|"
           r"list of champions.*|About this document|\d{4}(/\d{2,4})?( \(.*\))?)\s*$")
# de 1985 em diante a repescagem com os clubes da 2ª divisão vem depois da 1ª divisão e fecha a seção
FIM_MODERNO = FIM_ARU.replace("Silver League|", "Silver League|Promotion/Relegation( Playoff)?|")
# a repescagem contra o clube da 2ª divisão no meio da seção (1975, 1976, 1977): sai do trecho até o próximo título de fase
_PR = r"^(Promotion/Relegation (Playoff|Matches)|Playoff against 7th Place)$"
_PROXIMO = r"^(Semifinals?|Semifinal Stage|Final|Districtkampioenschap|Eerste Divisie)\s*$"


def _fim(pagina: str, ini: int, rx: str = FIM_ARU) -> int:
    ls = _texto(pagina)
    return next((i for i in range(ini + 3, len(ls)) if re.match(rx, ls[i].strip())), len(ls))


def _sem_repescagem(pg: str, ini: int, fim: int) -> list[tuple[str, int, int]]:
    """O trecho em pedaços, sem a repescagem contra a 2ª divisão (do título dela até o próximo título de fase)."""
    ls = _texto(pg)
    pedacos, a, k = [], ini, ini
    while k < fim:
        if re.match(_PR, ls[k].strip()):
            pedacos.append((pg, a, k))
            b = next((x for x in range(k + 1, fim) if re.match(_PROXIMO, ls[x].strip())), fim)
            a = k = b
            continue
        k += 1
    pedacos.append((pg, a, fim))
    return [p for p in pedacos if p[2] > p[1]]


@lru_cache(maxsize=None)
def lista() -> tuple[tuple[str, str, str], ...]:
    """arubachamp.html: (temporada, campeão, vice) dos títulos da A.V.B. Abandonado: campeão vazio; "not known" (1944):
    campeão "?"; "not held" fica fora; a 2ª linha de 1990 (a LIPROF, em itálico) fica fora; o placar das finais sai do vice."""
    saida, dentro, vistos = [], False, set()
    for l in _texto("arubachamp"):
        s = l.strip()
        if s.startswith("Season") and "Champions" in s:
            dentro = True
            continue
        if not dentro:
            continue
        if s.startswith("[*1]"):
            break
        m = re.match(r"^(\d{4}(?:[/-]\d{2})?)\s+(\S.*?)\s*$", s)
        if not m:
            continue
        t_, resto = m.groups()
        if t_ in vistos or re.match(r"^not held", resto):   # 1990: a 2ª linha é a LIPROF
            continue
        vistos.add(t_)
        if re.match(r"^abandoned", resto):
            saida.append((t_, "", ""))
            continue
        if re.match(r"^not known", resto):
            saida.append((t_, "?", ""))
            continue
        corpo = re.sub(r"\[\*\d\]|\[\d-\dp\]", " ", resto)
        mm = re.match(r"^(\S.*?)(?:\s+(?:(?:\d{1,2}-\d{1,2}|w/o|abd)\s+)+|\s{2,})(\S.*)$", corpo.strip())
        camp, vice = (mm.group(1), mm.group(2)) if mm else (corpo.strip(), "")
        vice = "" if vice.strip() == "not defined" else vice
        saida.append((t_, camp.strip(), vice.strip()))
    return tuple(saida)


# página e título do começo da 1ª divisão: (página, título, procurar depois da linha)
_PAGINAS: dict[str, tuple[str, str, int]] = {
    "1930/31": ("aruba31", r"Participants:", 8),
    "1933/34": ("aruba34", r"Eerste Klasse", 8), "1934/35": ("aruba35", r"Eerste Klasse", 8),
    "1942": ("aruba42", r"A\.V\.B\. 1942", 8), "1947": ("aruba47", r"A-Klasse", 8), "1949": ("aruba49", r"A-Klasse", 8),
    "1950": ("aruba50", r"A-Klasse", 8), "1951": ("aruba51", r"A-Klasse", 8), "1953/54": ("aruba53", r"A-Klasse", 8),
    "1954": ("aruba54", r"Hoofdklasse", 8), "1955/56": ("aruba55", r"Hoofdklasse", 8), "1956": ("aruba56", r"Hoofdklasse", 8),
    "1958": ("aruba58", r"Hoofdklasse", 8),
    "1959": ("nedant60", r"Aruba 1959", 20), "1960": ("nedant61", r"Aruba 1960", 20), "1961": ("nedant62", r"Aruba 1961", 20),
    "1962/63": ("nedant63", r"Aruba 1962/63", 20), "1963/64": ("nedant64", r"Aruba 1963/64", 20),
    "1964/65": ("aruba64", r"Aruba 1964/65", 20), "1965/66": ("nedant66", r"Aruba 1965/66", 20),
    "1966/67": ("nedant67", r"Aruba 1966/67", 20), "1967/68": ("aruba67", r"Aruba 1967/68", 20),
    "1968/69": ("aruba68", r"Aruba 1968/69", 20), "1969/70": ("nedant70", r"Aruba 1969/70", 20),
    "1970/71": ("nedant70", r"Aruba 1970/71", 20), "1973": ("nedant73", r"Aruba 1973", 20),
    "1974": ("nedant75", r"Aruba 1974", 20), "1975": ("nedant75", r"Aruba 1975", 20), "1976": ("nedant76", r"Aruba 1976", 20),
    "1977": ("nedant77", r"Aruba 1977", 20), "1978": ("nedant78", r"Aruba 1978", 20), "1981": ("aruba81", r"Aruba 1981", 20),
    "1983": ("nedant83", r"Aruba 1983", 22), "1984": ("nedant84", r"Aruba 1984", 22),
    "1985": ("aruba85", r"Eredivisie", 8), "1989": ("aruba89", r"Eredivisie", 8), "1990": ("aruba90", r"Eredivisie", 8),
    "1991": ("aruba91", r"Non-Amateur Competitie A\.V\.B\.", 8), "1993": ("aruba93", r"Division Honor", 8),
    "1994": ("aruba94", r"Division Honor", 8), "1998": ("aruba98", r"Division di Honor", 8),
    "1999": ("aruba99", r"Division di Honor", 8), "2000": ("aruba00", r"Division di Honor", 8),
    "2001": ("aruba01", r"Division di Honor", 8), "2002": ("aruba02", r"Division di Honor", 8),
    "2003/04": ("aruba03", r"Division di Honor", 8), "2004/05": ("aruba05", r"Division di Honor", 8),
    "2005/06": ("aruba06", r"Division di Honor", 8), "2006/07": ("aruba07", r"Division di Honor", 8),
    "2007/08": ("aruba08", r"Division di Honor", 8), "2008/09": ("aruba09", r"Division di Honor", 8),
}
# 2009/10 em diante: aruba<ano final>.html; o título repete o do índice do começo da página (procurar depois dele)
for _a in range(2009, 2026):
    _PAGINAS[f"{_a}/{(_a + 1) % 100:02d}"] = (f"aruba{_a + 1}", r"Division di Honor", 16)

# só a tabela (a página não tem os jogos; os jogos da repescagem e do desempate do 2º lugar ficam de fora)
_SO_TABELA = {"1942", "1949", "1951", "1953/54", "1955/56", "1956", "1958", "1959", "1960", "1961", "1962/63", "1963/64",
              "1964/65", "1965/66", "1966/67", "1967/68", "1969/70", "1970/71", "1973", "1974", "1976"}
# a página tem só parte dos jogos
_INCOMPLETAS = {
    "1975": "a página tem só a tabela da fase regular (sem os gols) e os jogos das semifinais e da final",
    "1977": "a página tem só a tabela da fase regular e os jogos da fase semifinal e da final",
    "1978": "a página tem só os jogos da final",
    "1981": "a página tem só uma tabela da fase regular antes do fim (9 de setembro) e os jogos da fase final",
    "1983": "a página tem só a tabela da fase regular e os jogos das semifinais (parte deles) e da final",
    "1984": "a página tem só os jogos da fase semifinal e da final",
    "1990": "a página tem só os jogos conhecidos (\"Known fixtures and results\") e o topo das tabelas",
    "1991": "a página tem só os jogos conhecidos (\"Known fixtures and results\") e o topo da tabela",
    "1993": "a página tem só as tabelas (fase regular e semifinal) e os jogos da final",
    "1994": "a página tem só as tabelas (fase regular e semifinal) e os jogos da final",
    "1998": "a página tem só parte dos jogos da fase semifinal (\"Partial Results\") e a final",
    "1999": "a página tem só os jogos conhecidos (\"known results\") da fase regular e da fase final",
    "2000": "a página tem só os jogos conhecidos (\"known results\") da fase regular e a fase final",
    "2001": "a página tem só os jogos conhecidos (\"known results\") da fase regular e a fase final",
    "2002": "a página tem só os jogos conhecidos (\"Known Results\") da fase regular e da fase semifinal",
    "2004/05": "a página tem só o 1º turno da fase regular (9 rodadas) e os jogos da final",
    "2011/12": "a página tem só as tabelas (fase regular e fase final) e os jogos da final",
    "1933/34": "a página tem só parte dos jogos (a última tabela, de 21 de maio, tem 8 a 10 jogos por clube)",
}
_SO_CAMPEAO = "só o campeão (lista da RSSSF, arubachamp.html): a RSSSF não tem os jogos desta temporada"
_SO_PODIO = "só o campeão e o vice (lista da RSSSF, arubachamp.html): a RSSSF não tem os jogos desta temporada"


def _nome(t) -> str:
    return f"Campeonato Arubano {t}"


EDICOES: list[Edicao] = []

for _t, _c, _v in lista():
    _a0 = int(_t[:4])
    _a1 = int(_t[:2] + _t[-2:]) if re.match(r"^\d{4}/\d{2}$", _t) else _a0
    _a1 = _a1 + 100 if _a1 < _a0 else _a1
    _sc = "campeonato abandonado (lista da RSSSF: \"abandoned\"), sem título" if not _c else ""
    if _c == "?":
        _sc = ("campeão desconhecido (lista da RSSSF: \"not known\"; foi o Aruba Juniors ou o Hollandia, a nota [*2] da "
               "lista)")
    if _t not in _PAGINAS:
        EDICOES.append(_e(_t, _a0, _a1, [], _nome(_t), obs=_SO_PODIO if _v else _SO_CAMPEAO, sem_campeao=_sc))
        continue
    _pg, _rx, _dep = _PAGINAS[_t]
    _ini = _linha(_pg, _rx, _dep)
    _f = _fim(_pg, _ini, FIM_MODERNO if _a0 >= 1985 else FIM_ARU)
    _tr = _sem_repescagem(_pg, _ini, _f)
    if _t in _SO_TABELA:
        EDICOES.append(_e(_t, _a0, _a1, [], _nome(_t), tabelas=_tr, sem_campeao=_sc,
                          obs="só a tabela: a página da RSSSF não tem os jogos"))
    else:
        EDICOES.append(_e(_t, _a0, _a1, _tr, _nome(_t), sem_campeao=_sc, incompleta=_INCOMPLETAS.get(_t, "")))

_POR = {x.temporada: x for x in EDICOES}

# 1930/31: a página tem só os participantes; 1989: só os participantes e as rodadas que não foram jogadas
_POR["1930/31"].trechos, _POR["1930/31"].obs = [], ("só o campeão (lista da RSSSF): a página da temporada (aruba31) tem só os "
                                                     "participantes")
_POR["1989"].trechos, _POR["1989"].incompleta = [], ""
_POR["1989"].obs = ("só o campeão (lista da RSSSF): a página da temporada (aruba89) não tem resultados; o título foi dado ao "
                    "Estrella pela A.V.B. em novembro de 1989, sem a fase semifinal (Dakota, La Fama e RCA não jogaram)")
# 2000: a final (Nacional x Dakota, 3 jogos) foi em março de 2001 ("First Leg [Mar 6, 2001] ... Deportivo Nacional champions
# 2000 (2000/01)"): a edição acaba em 2001; o rótulo "2000" fica, como a lista (ARU1-005)
_POR["2000"].ano_fim = 2001
_POR["2019/20"].sem_campeao = ("campeonato abandonado (pandemia de covid-19; lista da RSSSF: \"abandoned\"), sem título; a "
                               "classificação é a tabela da página no momento da parada")

# fases da edição (antes das gerais do ler_rsssf)
_POR["1934/35"].fases = [(r"^Championship Playoff \(Jan 1935\)$", "Final")]   # melhor de três, depois da tabela
_POR["1975"].fases = [(r"^Playoff \[Oct 25\]$", "Semifinal")]                  # o 3º jogo da semifinal Bubali x R.C.A.
