"""Edições da 1ª divisão da República Dominicana (dom-1), uma por título, como na lista de campeões da RSSSF
(tablesd/domrepchamp.html). Escopo aprovado pelo Guilherme em 16/12/2026 (opção A: tudo, 48 edições):

- Campeonato Nacional de 1970 a 2000/01 (26): a principal competição do país; só o campeão (a RSSSF não tem páginas). Os
  anos "not known" (1979-80, 1982-83) e "no competition" (1996) não têm edição.
- Liga Mayor (2001/02 a 2014) e Liga Dominicana de Fútbol (2015 a 2025/26), 20 títulos: 2001/02, 2002/03 e 2004/05 só com o
  campeão (sem página); as outras com a página da temporada (domrepAA.html, domrepAAAA.html).
- Campeonato Nacional de 2005 e 2006: sem Liga Mayor nesses anos, foi a competição mais alta (nota da RSSSF na lista).
  Os de 2001/02 a 2003/04 ficam de fora (eram o 2º nível, abaixo da Liga Mayor).
- 2026/27 (domrep2027.html) fica para depois da final.
"""
from __future__ import annotations

import re
import sys
from dataclasses import dataclass, field
from functools import lru_cache
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent.parent
SLUG = "dom-1"
PASTA_DADOS = RAIZ / "data" / "coleta" / SLUG
PACOTE = PASTA_DADOS / "pacote"
RELATORIO = RAIZ / "docs" / "coleta" / f"{SLUG}.md"

FIM_PADRAO = (r"^(Segunda divisi|Serie B \d|Copa |Regional Leagues|Torneo Metropolitano|Torneo superior|Tabla Anual|"
              r"Communal Leagues|Cl.sico Nordestano|list of champions|About this document)")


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
        """3 por vitória (as tabelas da RSSSF são de 2005 em diante; antes só há o campeão)."""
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


def _da_pagina(t, a0, a1, pagina, ini=0, fim=None, nome="", **kw) -> Edicao:
    fim = fim if fim is not None else _fim(pagina, ini)
    if _tem_jogos(pagina, ini, fim):
        return _e(t, a0, a1, [(pagina, ini, fim)], nome, **kw)
    obs = "só a tabela: a página da RSSSF não tem os jogos da fase regular (os da fase final ficam de fora)"
    return _e(t, a0, a1, [], nome, tabelas=[(pagina, ini, fim)], obs="; ".join(x for x in (kw.pop("obs", ""), obs) if x), **kw)


def _nome(t, liga: str) -> str:
    return {"cn": f"Campeonato Nacional de Fútbol {t}", "lm": f"Liga Mayor de Fútbol {t}",
            "ldf": f"Liga Dominicana de Fútbol {t}"}[liga]


EDICOES: list[Edicao] = []

# ---------------------------------------------------------------------------------------------------- Campeonato Nacional

_SO_CAMPEAO = "só o campeão (lista da RSSSF, domrepchamp.html): a RSSSF não tem página desta temporada"
for _a in list(range(1970, 1979)) + [1981] + list(range(1984, 1996)) + [1997, 1998, 1999]:
    _obs = _SO_CAMPEAO
    if _a == 1994:
        _obs = "só o campeão e o vice (lista da RSSSF: \"Bancredicard bt Baninter\", a final sem placar)"
    EDICOES.append(_e(str(_a), _a, _a, [], _nome(_a, "cn"), obs=_obs))
EDICOES.append(_e("2000/01", 2000, 2001, [], _nome("2000/01", "cn"), obs=_SO_CAMPEAO + " (32ª edição)"))

# ---------------------------------------------------------------------------------------------------- Liga Mayor e LDF

for _t in ("2001/02", "2002/03", "2004/05"):
    _a = int(_t[:4])
    # 2001/02 e 2004/05: o vice (Moca FC) só pela Wikipédia es (DOM1-010; importar.VICES_WIKI)
    _obs = _SO_CAMPEAO if _t == "2002/03" else (_SO_CAMPEAO + "; o vice (Moca FC) só pela Wikipédia es (Primera División "
                                                 "de República Dominicana, tabela de campeões da Liga Mayor)")
    EDICOES.append(_e(_t, _a, _a + 1, [], _nome(_t, "lm"), obs=_obs))
# Campeonato Nacional de 2005 e 2006 (sem Liga Mayor: o mais alto do ano)
for _a, _pg in ((2005, "domrep06"), (2006, "domrep07")):
    _i = _linha(_pg, r"XXXV?I+ Torneo Nacional.*")
    EDICOES.append(_da_pagina(str(_a), _a, _a, _pg, _i, None, _nome(_a, "cn")))
# Liga Mayor: (temporada, página, título do campeonato depois do índice da página)
# (as páginas de 2007 e 2009 não têm índice: o título é a linha 12)
for _t, _pg, _rx, _dep in (("2007", "domrep07a", r"Liga Mayor 2007.*", 10), ("2009", "domrep09", r"Liga Mayor 2009", 10),
                           ("2010", "domrep2010", r"Liga Mayor", 13), ("2011/12", "domrep2011", r"Liga Mayor 2011/12", 13),
                           ("2012/13", "domrep2013", r"Liga Mayor 2012/13", 13), ("2014", "domrep2014", r"Liga Mayor 2014", 13)):
    _a = int(_t[:4])
    _ini = _linha(_pg, _rx, _dep)
    EDICOES.append(_da_pagina(_t, _a, _a + 1 if "/" in _t else _a, _pg, _ini, None, _nome(_t, "lm")))
# Liga Dominicana de Fútbol (2019: Apertura e Clausura são fases da edição, e a Gran Final decide o título)
for _a in range(2015, 2026):
    _t = "2025/26" if _a == 2025 else str(_a)
    _pg = f"domrep{_a}"
    _ini = _linha(_pg, rf"Liga Dominicana de F.tbol {_t}", 13)
    EDICOES.append(_da_pagina(_t, _a, _a + 1 if _a == 2025 else _a, _pg, _ini, None, _nome(_t, "ldf"),
                              torneios=(_a == 2019)))

# 2005: faltam jogos da Zona Sur (a nota da página: "Sporting and Bayaguana apparently have various matches in hand"), e as
# tabelas do fim só têm os pontos
_x = next(x for x in EDICOES if x.temporada == "2005")
_x.incompleta = ("a página da RSSSF não tem todos os jogos da 1ª fase (faltam jogos da Zona Sur) e as tabelas finais só têm "
                 "os pontos")
# 2006: a página tem só parte dos jogos da 1ª fase (três rodadas e algumas datas, por zona, sem tabelas) e o mata-mata
_x = next(x for x in EDICOES if x.temporada == "2006")
_x.trechos, _x.tabelas, _x.obs = _x.tabelas, [], ""
_x.incompleta = "a página da RSSSF tem só parte dos jogos da 1ª fase (por zona, sem tabelas) e o mata-mata"
