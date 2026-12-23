"""Edições da 1ª divisão da Guiana (guy-1), uma por título, como na lista de campeões da RSSSF (tablesg/guyanachamp.html,
"National Championship"). Escopo aprovado pelo Guilherme em 16/12/2026 (opção A: os 22 títulos da lista):

- Champions of Champions (1977/78, 1990, 1991/92, 1992): torneio entre os campeões regionais; 1977/78 e 1990 só com o campeão.
- Carib League (1994/95 a 1997), "considered the national club championship" (nota da lista): 1994/95 e 1995/96 com a página
  (parte dos jogos); 1996 e 1997 só com o campeão (as páginas de 1996 e 1997 são da Carib Brewery League das seleções
  regionais, e os campeões da lista, Omai Gold Seekers e Topp XX, não estão nelas).
- NBIC (1998): o torneio nacional de mata-mata de 1998/99 (final em 24/01/1999, Santos x Conquerors).
- National Football League / GFF Super League / Premier League (2000/01, 2009/10, 2010, 2012, 2012/13, 2013/14): sem os
  torneios classificatórios.
- Elite League (2015/16 a 2025): 2015/16 com o League Genesis e o League Finale como fases e a final entre os dois campeões;
  2016/17 só a fase de liga (o "League Leaders Tournament" e o "Big Four" não valiam o título). Os playoffs de acesso e
  descenso ficam de fora.
- Anos sem campeonato na lista ("not known", "not held") não têm edição; a 2026/27 (guyana2027.html) fica para depois da final.
"""
from __future__ import annotations

import re
import sys
from dataclasses import dataclass, field
from functools import lru_cache
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent.parent
SLUG = "guy-1"
PASTA_DADOS = RAIZ / "data" / "coleta" / SLUG
PACOTE = PASTA_DADOS / "pacote"
RELATORIO = RAIZ / "docs" / "coleta" / f"{SLUG}.md"

FIM_PADRAO = (r"^(Cup Tournaments|Kashif|Inter-association|Regional (Leagues|Competitions)|League Leaders Tournament|"
              r"Big Four Tournament|Promotion/Relegation Playoff|Promotional Playoff|Topscorers|Elite League Cup|GFF Super 16|"
              r"Guyana Football Federation Super League 2010|Georgetown 19|Mayor's Cup|National Club Knock-out|list of champions|About this document)")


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
        """3 por vitória (Fruta Conquerors 2000/01: 16 V, 2 E, 50 pontos)."""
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
    return {"cc": f"Champions of Champions {t}", "carib": f"Carib National League {t}", "nbic": f"NBIC Football Tournament {t}",
            "nfl": f"National Football League {t}", "super": f"GFF Super League {t}", "premier": f"GFF Premier League {t}",
            "elite": f"GFF Elite League {t}"}[liga]


EDICOES: list[Edicao] = []
_SO_CAMPEAO = "só o campeão (lista da RSSSF, guyanachamp.html): a RSSSF não tem os jogos deste campeonato"
_POUCOS = "a página da RSSSF tem só parte dos jogos (a fase final e alguns resultados da 1ª fase)"

# (temporada, ano de início, ano de fim, liga, página, título do começo, procurar depois da linha, campos extras)
_TABELA = [
    ("1977/78", 1977, 1978, "cc", None, None, 0, {"obs": _SO_CAMPEAO + " (a página de 1978 só tem a liga de Georgetown)"}),
    ("1990", 1990, 1990, "cc", None, None, 0, {"obs": _SO_CAMPEAO + " (a página de 1990 só tem as ligas regionais)"}),
    ("1991/92", 1991, 1992, "cc", "guyana91", r"Champions of Champions 1991/92", 0, {"incompleta": _POUCOS}),
    ("1992", 1992, 1992, "cc", "guyana92", r"Champion of Champions 1992", 0, {"mata": True}),
    ("1994/95", 1994, 1995, "carib", "guyana95", r"Carib National League 1994/95", 0, {"incompleta": _POUCOS}),
    ("1995/96", 1995, 1996, "carib", "guyana96", r"Carib National League 1995/96", 0, {"incompleta": _POUCOS}),
    ("1996", 1996, 1996, "carib", None, None, 0,
     {"obs": _SO_CAMPEAO + " (a Carib Brewery League 1996 da página guyana97 é das seleções regionais)"}),
    ("1997", 1997, 1997, "carib", None, None, 0,
     {"obs": _SO_CAMPEAO + " (a Carib Brewery League 1997 da página guyana98 é das seleções regionais)"}),
    ("1998", 1998, 1999, "nbic", "guyana99", r"NBIC Football Tournament 1998/99", 0, {"mata": True}),
    ("2000/01", 2000, 2001, "nfl", "guyana01", r"Participants in finals:", 0,
     {"incompleta": "a página da RSSSF tem parte dos jogos da fase final (101 dos 132); a classificação é a tabela publicada"}),
    ("2009/10", 2009, 2009, "super", "guyana2010", r"GFF Super League", 21, {}),
    ("2010", 2010, 2010, "super", "guyana2010", r"Guyana Football Federation Super League 2010", 30, {}),
    ("2012", 2012, 2012, "nfl", "guyana2011", r"Regular Season", 30,
     {"incompleta": "a página da RSSSF tem só as duas primeiras rodadas e a tabela final (o Top 8 sem resultados)"}),
    ("2012/13", 2012, 2013, "nfl", "guyana2012", r"Regular Season", 30, {}),
    ("2013/14", 2013, 2014, "premier", "guyana2013", r"Regular Season", 30, {}),
    ("2015/16", 2015, 2016, "elite", "guyana2015", r"Elite League 2015/16", 15, {"torneios": True}),
    ("2016/17", 2016, 2017, "elite", "guyana2017", r"Elite League 2016/17", 15, {}),
    ("2017/18", 2017, 2018, "elite", "guyana2018", r"Elite League 2017/18", 15, {}),
    ("2019", 2019, 2019, "elite", "guyana2019", r"Elite League 2019", 15, {}),
    ("2023", 2023, 2023, "elite", "guyana2023", r"Elite League 2023", 21, {}),
    ("2024", 2024, 2024, "elite", "guyana2024", r"Elite League 2024", 15, {}),
    ("2025", 2025, 2025, "elite", "guyana2025", r"Elite League 2025", 19, {}),
]
for _t, _a0, _a1, _lg, _pg, _rx, _dep, _kw in _TABELA:
    if _pg is None:
        EDICOES.append(_e(_t, _a0, _a1, [], _nome(_t, _lg), **_kw))
        continue
    _ini = _linha(_pg, _rx, _dep)
    if _kw.pop("mata", False) or _kw.get("incompleta"):   # mata-mata (sem tabela) ou parte dos jogos: o trecho inteiro
        EDICOES.append(_e(_t, _a0, _a1, [(_pg, _ini, _fim(_pg, _ini))], _nome(_t, _lg), **_kw))
    else:
        EDICOES.append(_da_pagina(_t, _a0, _a1, _pg, _ini, None, _nome(_t, _lg), **_kw))

# 2009/10: o torneio é a "Guyana Football Federation Super League 2009" (RSSSF guyana2010; jogos de agosto a 29/11/2009; Stabroek
# News 01/12/2009); o rótulo 2009/10 é o da lista de campeões (GUY1-011)
next(x for x in EDICOES if x.temporada == "2009/10").nome_oficial = "GFF Super League 2009"

# 2013/14: empate decidido nos pênaltis, e o vencedor ganha um ponto a mais (guyana2013: "draws followed by penalty shoot-outs
# with winners obtaining extra point"; GDF 10 V, 1/2 E, 34 pontos = 30 + 2 + 2): a classificação é a tabela publicada
next(x for x in EDICOES if x.temporada == "2013/14").pontos_fora = (
    "3 por vitória; empate decidido nos pênaltis: 2 pontos ao vencedor e 1 ao perdedor (RSSSF guyana2013)")
