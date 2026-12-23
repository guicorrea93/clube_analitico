"""Edições da 1ª divisão do Haiti (hai-1), como a lista de campeões da RSSSF (tablesh/haitichamp.html, seção "Championnat
National"). Escopo decidido em 02/12/2026 (ok do Guilherme):

- Coupe Vincent (1932/33 a 1971): o campeonato nacional entre os campeões regionais, 18 títulos, como os campeonatos
  nacionais entre campeões de zona de El Salvador (1926-1946); quase só o campeão (a RSSSF não tem os jogos);
- Championnat National de 1987/88 a 2025/26: uma edição por título, com os torneios de cada ano como edições à parte
  ("2002 Ouverture", "2002 Clôture", "2005/06 Fermeture", "2005/06 Troisième phase" — o terceiro turno de 2005/06, que a
  RSSSF conta como título —, "2024 Spécial"); os torneios abandonados (2019 Clôture, 2020 Ouverture, 2020/21 Clôture) sem
  campeão; o Clôture 2020 (cancelado antes de começar) e os anos sem campeonato não têm edição;
- ficam fora o Championnat de Port-au-Prince (1912-1989, liga da capital: regional), o Trophée des Champions e o Super
  Huit (copas entre os campeões e os melhores do ano).

Fontes: as páginas de temporada da RSSSF (haitiAA.html, haitiAAAA.html); o trecho de cada torneio está em TORNEIOS
(página, título do começo, título do fim; sem fim: o fim padrão). As edições sem página ficam com o campeão e o vice.
"""
from __future__ import annotations

import re
import sys
from dataclasses import dataclass, field
from functools import lru_cache
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent.parent
SLUG = "hai-1"
PASTA_DADOS = RAIZ / "data" / "coleta" / SLUG
PACOTE = PASTA_DADOS / "pacote"
RELATORIO = RAIZ / "docs" / "coleta" / f"{SLUG}.md"

FIM_PADRAO = (r"^(Troph[eéè]e des Champions|Super Huit|Super 8|Super-Huit|Match des Champions|Aggregate Table|Topscorers?|"
              r"Second Level|Second Division|Division [23]$|Third Level|Championnat National D[23]|Championnat Interregional|"
              r"Coupe |Cup |Tournoi \"|Tournoi d'Anniversaire|Tournoi de Solidarit|Promotion|Super Coupe|Source:|list of champions|"
              r"About this document)")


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


_TAG = {"Ou": "Ouverture", "Cl": "Clôture", "Fe": "Fermeture", "Tr": "Troisième phase", "Sp": "Spécial"}


# títulos que a lista da RSSSF ainda não tem, confirmados em duas fontes (D-30, resposta de 04/12/2026; HAI1-003):
# temporada -> (campeão, vice, competição, fontes)
TITULOS_OUTRAS_FONTES = {
    "2025/26 Clôture": ("Violette AC", "Baltimore SC", "Championnat National",
                        "Wikipédia en (Ligue Haïtienne, Previous winners: 2025–26 C Violette AC) e HaitiLibre (11/05/2026: Violette campeão da série de encerramento contra o Baltimore)"),
}


@lru_cache(maxsize=None)
def lista() -> tuple[tuple[str, str, str, str], ...]:
    """haitichamp.html, seções "Coupe Vincent" e "Championnat National": (temporada, campeão, vice, competição). Torneio
    abandonado: campeão vazio; "not played", "not held", "discontinued", "cancelled" e "no competition" ficam fora."""
    saida, secao, temp = [], "", None
    for l in _texto("haitichamp"):
        s = l.strip()
        if s == "Coupe Vincent":
            secao = "Coupe Vincent"
            continue
        if s.startswith("NB: apparently first championship in nationwide league format"):
            secao = "Championnat National"
            continue
        if s.startswith(("Number of Wins", "Championnat de Port-au-Prince")):
            secao = ""
            continue
        if not secao:
            continue
        m = re.match(r"^(\d{4}(?:[/-]\d{2})?)?\s+(?:(Ou|Cl|Fe|Tr|Sp)\s+)?(\S.*?)\s*$", l)
        if not m or not (m.group(1) or m.group(2)):
            continue
        if m.group(1):
            temp = m.group(1)
        tag, resto = m.group(2), m.group(3)
        t_ = temp + (f" {_TAG[tag]}" if tag else "")
        if re.match(r"^(not played|not held|discontinued|cancelled|no competition)", resto):
            continue
        if resto.startswith("abandoned"):
            saida.append((t_, "", "", secao))
            continue
        corpo = re.sub(r"\s*\[.*$", "", resto).replace("´", "").strip()
        mm = re.match(r"^(\S.*?)\s+(?:(?:bt|awd|drw|\d{1,2}-\d{1,2})\s+)+(\S.*)$", corpo) or re.match(r"^(\S.*?)\s{2,}(\S.*)$", corpo)
        camp, vice = (mm.group(1), mm.group(2)) if mm else (corpo, "")
        tira = lambda x: re.sub(r"\s*\[[^\]]*\]", "", x).strip()
        saida.append((t_, tira(camp), tira(vice), secao))
    vistas = {x[0] for x in saida}
    saida += [(t_, c, v, comp) for t_, (c, v, comp, _) in TITULOS_OUTRAS_FONTES.items() if t_ not in vistas]
    return tuple(saida)


# trecho de cada torneio: (página, título do começo, título do fim ou None = fim padrão); o título é a linha inteira
TORNEIOS = {
    "1988/89": ("haiti89", r"Haiti 1988/89", None),
    "1990": ("haiti91", r"Haiti 1990/91", None),
    "1992/93": ("haiti92", r"Haiti 1992/93", None),
    "1993/94": ("haiti93", r"Haiti 1993/94", None),
    "1997": ("haiti97", r"Haiti 1997", None),
    "1999": ("haiti99", r"Division 1", None),
    "2000": ("haiti00", r"Division 1", None),
    "2001": ("haiti01", r"Division 1", None),
    "2002 Ouverture": ("haiti02", r"Championnat d'Ouverture", r"Championnat de Cl[oô]ture"),
    "2002 Clôture": ("haiti02", r"Championnat de Cl[oô]ture", None),
    "2003 Ouverture": ("haiti03", r"Championnat d'Ouverture", r"Fermeture 2003"),
    "2003 Clôture": ("haiti03", r"Fermeture 2003", None),
    "2004/05 Ouverture": ("haiti05", r"Championnat d'Ouverture", r"Championnat de Fermeture"),
    "2004/05 Fermeture": ("haiti05", r"Championnat de Fermeture", None),
    "2005/06 Ouverture": ("haiti06", r"Championnat d'Ouverture \(First Phase\)", r"Championnat de Fermeture \(Second Phase\)"),
    "2005/06 Fermeture": ("haiti06", r"Championnat de Fermeture \(Second Phase\)", r"\"Deuxième Phase\" \(Third Phase\)"),
    "2005/06 Troisième phase": ("haiti06", r"\"Deuxième Phase\" \(Third Phase\)", None),
    "2007 Ouverture": ("haiti07", r"Ouverture", r"Cl[oô]ture"),
    "2007 Fermeture": ("haiti07", r"Cl[oô]ture", None),
    "2008 Ouverture": ("haiti08", r"Ouverture", r"Fermeture"),
    "2008 Fermeture": ("haiti08", r"Fermeture", None),
    "2009 Ouverture": ("haiti09", r"Ouverture", r"Fermeture"),
    "2009 Clôture": ("haiti09", r"Fermeture", None),
    "2010/11 Ouverture": ("haiti2010", r"Championnat Ouverture", r"Championnat Fermeture 2010/11"),
    "2010/11 Clôture": ("haiti2010", r"Championnat Fermeture 2010/11", None),
    "2011 Ouverture": ("haiti2011", r"Championnat Ouverture", r"Championnat Fermeture"),
    "2011 Clôture": ("haiti2011", r"Championnat Fermeture", None),
    "2012": ("haiti2012", r"Regular Phase", None),
    "2013": ("haiti2013", r"Regular Phase", None),
    "2020/21 Ouverture": ("haiti2021", r"Tournoi d'Ouverture 2020/21", r"Tournoi de Cl[oô]ture.*|Cl[oô]ture Regular Stage"),
    "2020/21 Clôture": ("haiti2021", r"Cl[oô]ture Regular Stage", None),
    "2024 Spécial": ("haiti2024", r"Phase des Groups", None),
    "2025 Spécial": ("haiti2025", r"Phase des Groups", None),
    "2025/26 Ouverture": ("haiti2026", r"Phase des Groups", None),
}
for _a in range(2014, 2021):   # "Tournoi d'Ouverture" e "Tournoi de Clôture" na página do ano
    TORNEIOS.setdefault(f"{_a} Ouverture", (f"haiti{_a}", r"Tournoi d'Ouverture", r"Tournoi de Cl[oô]ture.*|Cl[oô]ture Regular Stage"))
    TORNEIOS.setdefault(f"{_a} Clôture", (f"haiti{_a}", r"Cl[oô]ture Regular Stage|Tournoi de Cl[oô]ture", None))


def _trecho(pg: str, de: str, ate: str | None) -> tuple[str, int, int]:
    ls = _texto(pg)
    tits = [k for k, l in enumerate(ls) if re.fullmatch(de, l.strip())]
    i = tits[-1] if pg in ("haiti89", "haiti91", "haiti92", "haiti93", "haiti97") else tits[0]
    f = _fim(pg, i)
    if ate:
        f = min(f, next((k for k in range(i + 1, len(ls)) if re.fullmatch(ate, ls[k].strip())), f))
    return pg, i, f


EDICOES: list[Edicao] = []

for _t, _c, _v, _comp in lista():
    _a0 = int(_t[:4])
    _a1 = _a0 + 1 if re.match(r"^\d{4}/", _t) else _a0
    _nome = f"{_comp} {_t}"
    _sc = "torneio abandonado, sem campeão; a classificação é a tabela do momento" if not _c else ""
    if _t not in TORNEIOS or not (PASTA_DADOS / "rsssf" / f"{TORNEIOS[_t][0]}.html").exists():
        EDICOES.append(_e(_t, _a0, _a1, [], _nome, sem_campeao=_sc,
                          obs=f"a RSSSF ainda não tem o torneio: campeão e vice por {TITULOS_OUTRAS_FONTES[_t][3]}"
                              if _t in TITULOS_OUTRAS_FONTES else
                              "sem página da RSSSF: só o campeão e o vice da lista" if _comp != "Coupe Vincent" else
                              "Coupe Vincent (campeonato nacional entre os campeões regionais): a RSSSF só tem o campeão"))
        continue
    _pg, _i, _f = _trecho(*TORNEIOS[_t])
    _ed = _da_pagina(_t, _a0, _a1, _pg, _i, _f, _nome, sem_campeao=_sc)
    _ls = [l for l in _texto(_pg)[_i:_f]]
    if not _ed.trechos and not any(_rsssf().linha_tabela(l) for l in _ls) and any(_rsssf()._jogo(l) for l in _ls):
        _ed.trechos, _ed.tabelas = _ed.tabelas, []   # só mata-mata (1990, 1993/94, 1997): os jogos da página
        _ed.obs = ""
        _ed.incompleta = "só os jogos que a página traz (fase final)"
    EDICOES.append(_ed)

# 1996 (HAI1-004, D-42 A): o Aigle Noir, como a lista da RSSSF, com a divergência na observação
_e96 = next(x for x in EDICOES if x.temporada == "1996")
_e96.obs = "; ".join(x for x in (_e96.obs, "divergência (D-42 A): a Wikipédia (en e fr) dá o título de 1996 ao Racing FC "
                                 "(Gonaïves), vencedor da final contra o Tempête; a nota [*2] da lista da RSSSF diz que isso "
                                 "parece incorreto") if x)

# RC5-113: o "Playoff" de 2018 Clôture (Arcahaie 1-2 Don Bosco, 27/12; a 2ª final foi abandonada no escuro) é a final que deu o
# título, e o de 2017 Clôture (Racing G 2-0 Mirebalais, 17/12; a 2ª semifinal foi abandonada) desempatou a semifinal: são
# jogos do mata-mata, não desempates fora da tabela; ganham a fase dele e entram na soma
next(x for x in EDICOES if x.temporada == "2018 Clôture").fases = [(r"^Playoff \[Dec 27\b.*\]$", "Final")]
next(x for x in EDICOES if x.temporada == "2017 Clôture").fases = [(r"^Playoff \[Dec 17\b.*\]$", "Semifinal")]
