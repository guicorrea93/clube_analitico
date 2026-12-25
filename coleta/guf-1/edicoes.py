"""Edições da 1ª divisão da Guiana Francesa (guf-1), uma por título, como na lista de campeões da RSSSF
(tablesf/frguychamp.html, parte "Ligue de Guyane"). Escopo aprovado pelo Guilherme em 23/12/2026 (opção A): a era da liga
(a Ligue de Football de la Guyane, criada em 1962) inteira, de 1962/63 a 2024/25: os 61 títulos e as 2 temporadas
abandonadas sem título (2020/21 e 2021/22), 63 edições.

- a 1ª divisão é a Division d'Honneur até 2016/17 e a Régional 1 de 2017/18 em diante (o mesmo campeonato, só com a troca de
  nome); não há ligas paralelas nem dois torneios por ano;
- 2019/20 entra como título (Olympique de Cayenne, o 1º da tabela da parada pela pandemia); 2024/25 teve as 10 últimas
  rodadas canceladas e o campeão saiu da tabela (US Sinnamary);
- 2021/22: dois grupos, abandonado; 2022/23: dois grupos e o playoff do título entre os primeiros (Geldar x Etoile Matoury);
- 26 títulos só com o campeão, sem página, e 2 com página só com o campeão (1964/65 e 2001/02); 1984/85 e 1994/95 só com
  os dois primeiros da tabela; 1981/82, 1985/86, 1988/89, 1990/91 e 1992/93 só com a tabela (1981/82 também com os jogos das
  duas últimas rodadas); 2019/20, 2020/21 e 2024/25 só com a tabela (as duas primeiras, da parada);
- ficam de fora os 5 títulos de antes da liga (1936/37? a 1957/58, todos do ASL Le Sport Guyanais), as copas (Coupe de
  Guyane, Coupe de France zona Guiana, UNAF, Coupe des Savanes, Coupe Municipale de Cayenne), a 2ª divisão (Promotion
  d'Honneur / Régional 2, e a "Première Division" de 1972/73 e 1988/89, que era a 2ª divisão), a Régional 3, a repescagem
  contra o clube da 2ª divisão ("Promotion/Relegation Playoff") e a 2025/26, que não está na RSSSF.

Pontuação (conferida nas tabelas): 4 por vitória, 2 por empate e 1 por derrota ("4-2-1 points system") de 1996/97 em diante;
3-2-1 em 1992/93 (a única tabela completa antes disso); nos outros anos antigos a página não deixa ver (fica vazio).
"""
from __future__ import annotations

import re
import sys
from dataclasses import dataclass, field
from functools import lru_cache
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent.parent
SLUG = "guf-1"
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
    jogos_ogol: str = ""   # edição do ogol de onde vêm os jogos que a RSSSF não tem (data/cache/ogol-guf-1/<id>.json; D-220)

    @property
    def pontos(self) -> tuple[int, int, int] | None:
        """(vitória, empate, derrota) pela conta das tabelas da página (o sistema que fecha com mais linhas); sem tabela com
        V, E e D: o que a página diz (PONTOS) ou None (não se sabe)."""
        return PONTOS.get(self.temporada) or _pv(self.temporada, tuple(self.trechos or self.tabelas))

    @property
    def pontos_vitoria(self) -> int | None:
        return self.pontos[0] if self.pontos else None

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


SISTEMAS = [(4, 2, 1), (3, 2, 1), (3, 1, 0), (2, 1, 0)]
# pontuação que a página diz e as tabelas não deixam conferir (só pontos): 1996/97 e 2000/01 pela conta dos jogos e pela
# nota das páginas vizinhas ("[4-2-1 points system]", 1997/98 e 1998/99)
PONTOS: dict[str, tuple[int, int, int]] = {
    "1996/97": (4, 2, 1),   # a conta dos jogos da página dá os pontos da tabela final (Geldar 67, Sinnamary 64, Awala 30...)
    "2000/01": (4, 2, 1),   # tabela só com os pontos; 4-2-1 nas páginas de antes (1997/98 a 1999/00) e de depois
}


@lru_cache(maxsize=None)
def _pv(temporada: str, trechos: tuple) -> tuple[int, int, int] | None:
    r = _rsssf()
    conta = [0] * len(SISTEMAS)
    for pagina, ini, fim in trechos:
        for l in _texto(pagina)[ini:fim]:
            t = r.linha_tabela(l)
            if t and t.get("pts") is not None and t["v"] + t["e"] + t["d"] > 0:
                for k, (a, b, c) in enumerate(SISTEMAS):
                    conta[k] += t["pts"] == a * t["v"] + b * t["e"] + c * t["d"]
    if not any(conta):
        return None
    return SISTEMAS[max(range(len(SISTEMAS)), key=lambda k: conta[k])]


def _linha(pagina: str, rx: str, depois: int = 0) -> int:
    ls = _texto(pagina)
    for i in range(depois, len(ls)):
        if re.fullmatch(rx, ls[i].strip(), re.I):
            return i
    raise ValueError(f"{pagina}: título {rx!r} não achado")


# fim da 1ª divisão na página: o título da competição seguinte (copas, 2ª e 3ª divisões, a repescagem com o clube da 2ª
# divisão, os links do pé da página)
FIM_GUF = (r"^(Cup Tournaments.*|Cups \d.*|Coupe .*|Second Level.*|Third Level.*|Promotion d'Honneur|"
           r"Promotion/Relegation Playoff|R[ée]gional [23].*|Premi[èe]re Division|Other Competitions|Various Cups.*|"
           r"list of champions.*|About this document|\d{4}(/\d{2,4})?\.?( \(.*\))?)\s*$")


def _fim(pagina: str, ini: int, rx: str = FIM_GUF) -> int:
    ls = _texto(pagina)
    return next((i for i in range(ini + 3, len(ls)) if re.match(rx, ls[i].strip())), len(ls))


@lru_cache(maxsize=None)
def lista() -> tuple[tuple[str, str], ...]:
    """frguychamp.html, parte "Ligue de Guyane": (temporada, campeão); abandonado: campeão vazio; a linha repetida (1981/82)
    conta uma vez."""
    saida, dentro, vistos = [], False, set()
    for l in _texto("frguychamp"):
        s = l.strip()
        if s == "Ligue de Guyane":
            dentro = True
            continue
        if not dentro:
            continue
        if s.startswith("NB:") or s.startswith("Number of"):
            break
        m = re.match(r"^(\d{4}/\d{2})\s+(\S.*?)\s*$", s)
        if not m:
            continue
        t_, resto = m.groups()
        if t_ in vistos:
            continue
        vistos.add(t_)
        saida.append((t_, "" if re.match(r"^abandoned", resto) else resto))
    return tuple(saida)


def _pagina(t: str) -> str:
    a1 = int(t[:2] + t[-2:]) if int(t[-2:]) >= int(t[2:4]) else int(t[:2] + t[-2:]) + 100
    return f"frguy{a1 % 100:02d}" if a1 <= 2009 else f"frguy{a1}"


# começo da 1ª divisão na página: (título, procurar depois da linha); sem entrada: logo depois do título da página
_INICIO: dict[str, tuple[str, int]] = {
    "1981/82": (r"Final Table:", 8), "1985/86": (r"Table \(unclear whether final\):", 8), "1988/89": (r"Top Final Table:", 8),
    "1990/91": (r"Final Table:", 8), "1992/93": (r"Final Table:", 8), "1996/97": (r"Round 1", 8),
    "1997/98": (r"\[4-2-1 points system\]", 8), "1998/99": (r"\[4-2-1 points system\]", 8), "1999/00": (r"Table:", 8),
    "2000/01": (r"Table:", 8), "2008/09": (r"Division d'Honneur", 8),
}
for _a in range(2002, 2008):
    _INICIO[f"{_a}/{(_a + 1) % 100:02d}"] = (r"Final Table:", 8)
for _a in range(2009, 2017):   # o índice do começo da página repete o título: procurar depois dele
    _INICIO[f"{_a}/{(_a + 1) % 100:02d}"] = (r"Division d'Honneur", 20)
for _a in range(2017, 2025):
    _INICIO[f"{_a}/{(_a + 1) % 100:02d}"] = (r"R[ée]gional 1", 15)

# só a tabela (a página não tem os jogos)
_SO_TABELA = {"1985/86", "1988/89", "1990/91", "1992/93", "2000/01", "2019/20", "2020/21", "2024/25"}
# a página tem só parte dos jogos
_INCOMPLETAS = {
    "1981/82": "a página tem só a tabela final (só com os pontos) e os jogos das duas últimas rodadas (21 e 22)",
    "1996/97": "a página não tem quatro jogos da 14ª rodada (três adiados e um sem resultado), e a tabela final tem só os pontos",
    "1997/98": "a página tem as 21 rodadas, mas sem parte dos jogos, e a tabela não é a final (18 a 21 jogos por clube)",
    "1998/99": "a página não tem a 21ª rodada (\"missing\") nem dois jogos adiados; a tabela é a dos jogos conhecidos",
}
_SO_CAMPEAO = "só o campeão (lista da RSSSF, frguychamp.html): a RSSSF não tem os jogos desta temporada"


def _nome(t) -> str:
    return f"Campeonato Franco-Guianense {t}"


EDICOES: list[Edicao] = []

for _t, _c in lista():
    _a0 = int(_t[:4])
    _a1 = int(_t[:2] + _t[-2:])
    _a1 = _a1 + 100 if _a1 < _a0 else _a1
    _sc = "campeonato abandonado (lista da RSSSF: \"abandoned\"), sem título" if not _c else ""
    _pg = _pagina(_t)
    if _t not in _INICIO:
        EDICOES.append(_e(_t, _a0, _a1, [], _nome(_t), obs=_SO_CAMPEAO, sem_campeao=_sc))
        continue
    _rx, _dep = _INICIO[_t]
    _ini = _linha(_pg, _rx, _dep)
    _tr = [(_pg, _ini, _fim(_pg, _ini))]
    if _t in _SO_TABELA:
        EDICOES.append(_e(_t, _a0, _a1, [], _nome(_t), tabelas=_tr, sem_campeao=_sc,
                          obs="só a tabela: a página da RSSSF não tem os jogos"))
    else:
        EDICOES.append(_e(_t, _a0, _a1, _tr, _nome(_t), sem_campeao=_sc, incompleta=_INCOMPLETAS.get(_t, "")))

_POR = {x.temporada: x for x in EDICOES}

# páginas só com o campeão (e, em 1984/85 e 1994/95, o vice: o 2º do "Top Final Table")
_POR["1964/65"].obs = ("só o campeão (lista da RSSSF): a página da temporada (frguy65) tem só o campeão (\"Champions: "
                       "Saint-Georges (may refer to 1964 season)\") e a final da copa")
_POR["2001/02"].obs = ("só o campeão (lista da RSSSF): a página da temporada (frguy02) tem só o campeão (\"No further data "
                       "available\")")
_POR["1984/85"].obs = ("só o campeão e o vice: a página da temporada (frguy85) tem só os dois primeiros da tabela final (\"Top "
                       "Final Table\")")
_POR["1994/95"].obs = ("só o campeão e o vice: a página da temporada (frguy95) tem só os dois primeiros da tabela final (\"Top "
                       "of Final Table\")")
_POR["2019/20"].obs = ("só a tabela da parada (\"Table at abandonment\"; pandemia de covid-19): o campeão é o 1º dela (lista "
                       "da RSSSF)")
_POR["2020/21"].sem_campeao = ("campeonato abandonado (pandemia de covid-19; lista da RSSSF: \"abandoned\"; a página: \"no "
                               "title awarded, no relegation\"), sem título; a classificação são as tabelas dos dois grupos "
                               "na parada")
_POR["2020/21"].obs = "só as tabelas dos dois grupos na parada (\"Tables at abandonment\"): a página da RSSSF não tem os jogos"
_POR["2021/22"].sem_campeao = ("campeonato abandonado (lista da RSSSF: \"abandoned\"; a página: \"league appears to have been "
                               "abandoned\"), sem título")
_POR["2024/25"].obs = ("a página da RSSSF tem só a tabela: os jogos das rodadas 1 a 16 vêm do ogol (D-220); as 10 últimas "
                       "rodadas foram canceladas (\"the remaining 10 rounds were cancelled\") e o campeão é o 1º da tabela")
# 2024/25: os 112 jogos do ogol (rodadas 1 a 16), com a tabela da RSSSF como classificação (D-220, opção A; GUF1-002)
_POR["2024/25"].jogos_ogol = "189053"
