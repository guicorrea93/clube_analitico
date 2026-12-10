"""Edições da 1ª divisão de Trinidad e Tobago (tri-1), como a lista de campeões da RSSSF (tablest/trinchamp.html, "Number of
Titles": 112). Escopo decidido em 02/12/2026 (ok do Guilherme):

- Port of Spain Football League (1908 a 1973): a liga da capital antes da liga nacional, que a RSSSF soma na contagem de
  títulos de Trinidad e Tobago (o Defence Force chega a 29 com ela);
- National League (1974 a 1995), Semi-Professional League (1996 a 1998), Professional League (1999 a 2019/20) e TT Premier
  Football League (desde 2023, TRI1-011); 1971 (não terminado) sem campeão;
- 1982 e 1983: o campeão da National League, a liga da federação (Defence Force; D-41 B, 09/12/2026), e não o ASL Sports da
  TTPSL rival que a lista da RSSSF põe: o ASL Sports fica na observação (o campeão vem de explicacoes.CAMPEOES_OUTRAS_FONTES);
- ficam fora a Tobago League (regional), a Second League e as ligas locais (Eddie Hart, Fyzabad, Mayaro).

Fontes: a página de temporada da RSSSF (casada pelo título "Trinidad and Tobago <temporada>"; a de 2003 se chama 2003/04).
Até 2003 a liga vem no alto da página, sem título próprio; de 2004 em diante, na seção "Professional League" (o último título
antes do primeiro jogo: os de cima são o índice). O trecho vai até as copas, a 2ª divisão ou Tobago.
"""
from __future__ import annotations

import re
import sys
from dataclasses import dataclass, field
from functools import lru_cache
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent.parent
SLUG = "tri-1"
PASTA_DADOS = RAIZ / "data" / "coleta" / SLUG
PACOTE = PASTA_DADOS / "pacote"
RELATORIO = RAIZ / "docs" / "coleta" / f"{SLUG}.md"

FIM_PADRAO = (r"^(Tier 2|Tier Two|Second Class|FA Trophy|TTFA Trophy|FA Cup|Trinidad FA Cup|League Cup|\"Big Four\"|\"Champions of Champions|"
              r"Tobago( Football League| Premier| League| FA| Heritage|$)|Trinidad and Tobago Cup Tournaments|Cup Tournaments|National Cup Tournaments|National Super League|"
              r"Super League \(2nd|Regional Tournaments|Ascension|President's Cup|First Citizen|Pro Bowl|Inaugural Pro Bowl|"
              r"Thanks to|With thanks|Source|list of champions|About this document)")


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

    @property
    def pontos_vitoria(self) -> int:
        """Pela própria tabela publicada (2 ou 3 por vitória: o que fecha com mais linhas); sem tabela, 3 a partir de 1995."""
        return _pv(self.temporada, tuple(self.trechos or self.tabelas), self.ano_inicio)

    @property
    def sem_jogos(self) -> bool:
        return not self.trechos and self.wiki is None and self.espn is None and self.ogol is None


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
            if t and t["v"] + t["e"] > 0:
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


def _fim(pagina: str, ini: int, rx: str = FIM_PADRAO) -> int:
    ls = _texto(pagina)
    return next((i for i in range(ini + 3, len(ls)) if re.match(rx, ls[i].strip(), re.I)), len(ls))


def _tem_jogos(pagina: str, ini: int, fim: int) -> bool:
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


@lru_cache(maxsize=None)
def lista() -> tuple[tuple[str, str, str], ...]:
    """trinchamp.html: Port of Spain Football League, National League, Semi-Professional e Professional League (até "Number
    of Titles"): (temporada, campeão, ""). A lista não traz o vice. "Season not finished": campeão vazio; "no league" e
    "not held" ficam fora."""
    saida, dentro = [], False
    for l in _texto("trinchamp"):
        s = l.strip()
        if s == "Port of Spain Football League":
            dentro = True
            continue
        if s.startswith("Number of Titles"):
            break
        if not dentro:
            continue
        m = re.match(r"^(\d{4}(?:[/-]\d{2})?)\s+(\S.*?)\s*$", l)
        if not m:
            continue
        t_, resto = m.groups()
        if re.match(r"^(no league|not held)", resto):
            continue
        if resto.startswith("season not finished"):
            saida.append((t_, "", ""))
            continue
        camp = re.sub(r"\s*[\[(].*$", "", resto).strip()
        saida.append((t_, camp, ""))
    return tuple(saida)


PAGINA_DE = {"2003": "Trinidad and Tobago 2003/04"}   # a página de 2003 tem o título 2003/04


@lru_cache(maxsize=None)
def paginas_por_titulo() -> dict[str, str]:
    saida = {}
    for p in sorted((PASTA_DADOS / "rsssf").glob("trin*.html")):
        if "champ" in p.stem or "cuphist" in p.stem:
            continue
        tit = next((l.strip() for l in _texto(p.stem) if l.strip()), "")
        saida[tit] = p.stem
    return saida


def _trecho(pg: str) -> tuple[int, int]:
    ls = _texto(pg)
    r = _rsssf()
    jogo = next((k for k, l in enumerate(ls) if r._jogo(l) or r.linha_tabela(l)), len(ls))
    tits = [k for k in range(jogo) if re.fullmatch(r"Professional League( \d{4}(/\d{2})?)?", ls[k].strip())]
    if tits:
        i = tits[-1]
    else:
        i = max(k for k in range(min(jogo, len(ls))) if ls[k].strip().startswith("Trinidad and Tobago"))
    return i, _fim(pg, i)


EDICOES: list[Edicao] = []

for _t, _c, _v in lista():
    _a0 = int(_t[:4])
    _a1 = _a0 + 1 if "/" in _t else _a0
    _comp = ("Port of Spain Football League" if _a0 <= 1973 else "National League" if _a0 <= 1995 else
             "Semi-Professional League" if _a0 <= 1998 else "Professional League" if _a0 < 2023 else "TT Premier Football League")
    _nome = f"{_comp} {_t}"
    _sc = "temporada não terminada, sem campeão" if not _c else ""
    _pg = paginas_por_titulo().get(PAGINA_DE.get(_t, f"Trinidad and Tobago {_t}"))
    if not _pg:
        EDICOES.append(_e(_t, _a0, _a1, [], _nome, sem_campeao=_sc, obs="sem página da RSSSF: só o campeão da lista"))
        continue
    _i, _f = _trecho(_pg)
    _ed = _da_pagina(_t, _a0, _a1, _pg, _i, _f, _nome, sem_campeao=_sc)
    if not _ed.trechos and not any(_rsssf().linha_tabela(l) for l in _texto(_pg)[_i:_f]):
        _ed.tabelas = []
        _ed.obs = "a página da RSSSF não tem a tabela nem os jogos da liga: só o campeão da lista"
    EDICOES.append(_ed)


# 1982 e 1983 (TRI1-008, D-41 B): campeão da National League; o da liga rival na observação
for _t in ("1982", "1983"):
    _x = next(x for x in EDICOES if x.temporada == _t)
    _x.obs = "; ".join(o for o in (_x.obs, "campeão da National League (liga da federação; D-41); a lista da RSSSF dá o ASL "
                                           "Sports, campeão da TTPSL, a liga profissional rival") if o)
# 1998: a página não tem as rodadas 12, 14, 20 e 21 e a tabela só traz a ordem (e os pontos dos quatro primeiros)
_e98 = next(x for x in EDICOES if x.temporada == "1998")
_e98.incompleta = "a página não tem as rodadas 12, 14, 20 e 21; a tabela só traz a ordem dos clubes"
# 1999 (TRI1-003): a página só tem os jogos até o meio da temporada (41 de 112) e a "Table" desse momento; a "Final Table"
# (28 jogos) só traz jogos e pontos: é ela a classificação
_e99 = next(x for x in EDICOES if x.temporada == "1999")
_e99.incompleta = "a página só tem os jogos até o meio da temporada; a tabela final só traz jogos e pontos"
