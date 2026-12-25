"""Edições da 1ª divisão de São Cristóvão e Névis (skn-1), uma por título, como na lista de campeões da RSSSF
(tabless/stkittschamp.html, "Saint Kitts"). Escopo aprovado pelo Guilherme em 16/12/2026 (opção A: os 50 títulos da lista):

- 1951/52 a 1998: um campeão por ano (os anos "unknown" sem edição); só o campeão, com o vice quando a lista dá; 1976 com a
  tabela da página (stkitts76); 1978 com a tabela e os jogos (stkitts78, SKN1-017); 1996 e 1997 com o jogo que a página traz.
- 1999 a 2025/26: a página de cada temporada (Premier Division, Premier League, Super League), com a fase final ("Super Four",
  "Final Four", "Super Six") e a final em dois ou três jogos; 2008/09 só a Super League 2009 (a Premier League da temporada
  foi anulada); 2018/19 abandonada e 2020/21 não disputada não têm edição.
- A liga regional de Névis fica de fora; a 2026/27 (stkitts2027.html) fica para depois da final.
"""
from __future__ import annotations

import re
import sys
from dataclasses import dataclass, field
from functools import lru_cache
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent.parent
SLUG = "skn-1"
PASTA_DADOS = RAIZ / "data" / "coleta" / SLUG
PACOTE = PASTA_DADOS / "pacote"
RELATORIO = RAIZ / "docs" / "coleta" / f"{SLUG}.md"

FIM_PADRAO = (r"^(Second Level|Division (One|I|1)\b|First Division|Promotion/Relegation|FA (Cup|Knock)|Cup( \d{4}(/\d{2})?)?$|"
              r"President'?s Cup|Nevis|Regional Championship|Champion of Champions Cup|Legends Cup|'National' lower|"
              r"list of champions|About this document|\d{4}(/\d{2})?$)")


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
        """2 por vitória até 2000/01 (Santos 1976: 6 V, 12 pontos; Garden Hotspurs 2000/01: 8 V, 1 E, 17 pontos); 3 de 2001/02
        em diante (Garden Hotspurs 2001/02: 3 V, 9 pontos)."""
        return 3 if self.ano_inicio >= 2001 else 2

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


def _nome(t) -> str:
    """Nome por época, sem o patrocinador (SKN1-010): até 1998 o nome não é conhecido; Premier Division de 1999 a 2006/07
    (títulos das páginas da RSSSF); SKNFA Premier League em 2007/08 ("Bmobile SKNFA Premier League", stkitts08); SKNFA Super
    League de 2008/09 a 2018/19 ("SKNFA Digicel Super League", stkitts09 a stkitts2019; Wikipédia en "2015–16 SKNFA Super
    League"); de 2019/20 em diante também SKNFA Super League: as páginas da RSSSF de 2019/20 a 2026/27 dizem "SKNFA Digicel
    Super League" (stkitts2020 a stkitts2027), e nenhuma fonte data a volta do nome Premier League (a Wikipédia en chama a
    liga assim, sem dar o ano; RC5-187)."""
    a = int(str(t)[:4])
    if a < 1999:
        return f"Campeonato São-Cristovense {t}"
    if a <= 2006:
        return f"Premier Division {t}"
    if a == 2007:
        return f"SKNFA Premier League {t}"
    return f"SKNFA Super League {t}"


EDICOES: list[Edicao] = []
_SO_CAMPEAO = "só o campeão (lista da RSSSF, stkittschamp.html): a RSSSF não tem os jogos desta temporada"
_ANTIGOS = [1963, 1964, 1965, 1974, 1975, 1976, 1977, 1978, 1980, 1981, 1984] + list(range(1986, 1999))
EDICOES.append(_e("1951/52", 1951, 1952, [], _nome("1951/52"), obs=_SO_CAMPEAO))
for _a in _ANTIGOS:
    if _a == 1976:   # a tabela da página (final ou quase)
        EDICOES.append(_e("1976", 1976, 1976, [], _nome(1976), tabelas=[("stkitts76", 11, 23)],
                          obs="só a tabela da página (\"final standings or almost\"), sem os jogos"))
    elif _a == 1978:   # a tabela de 9 clubes e os jogos (faltam 3 resultados e 9 placares; SKN1-017)
        EDICOES.append(_e("1978", 1978, 1978, [("stkitts78", 14, 92)], _nome(1978),
                          incompleta="a página da RSSSF não tem 3 resultados e 9 placares (\"table missing three results and "
                                     "nine scores\"); a classificação é a tabela da página"))
    elif _a in (1996, 1997):   # um jogo
        _pg = f"stkitts{_a % 100}"
        EDICOES.append(_e(str(_a), _a, _a, [(_pg, 11, _fim(_pg, 11))], _nome(_a),
                          incompleta="a página da RSSSF tem só um jogo da temporada"))
    else:
        EDICOES.append(_e(str(_a), _a, _a, [], _nome(_a), obs=_SO_CAMPEAO))

# 1999 a 2008/09: (temporada, página, título do começo, procurar depois da linha)
for _t, _pg, _rx, _dep in (("1999", "stkitts99", r"Premier Division", 30), ("2000/01", "stkitts00", r"Premier Division", 15),
                           ("2001/02", "stkitts02", r"Premier Division.*", 10), ("2002/03", "stkitts03", r"Premier Division", 10),
                           ("2003/04", "stkitts04", r"Premier Division", 10), ("2004/05", "stkitts05", r"Premier Division", 10),
                           ("2005/06", "stkitts06", r"Premier Division", 10), ("2006/07", "stkitts07", r"Premier Division", 10),
                           ("2007/08", "stkitts08", r"Bmobile SKNFA Premier League", 10),
                           ("2008/09", "stkitts09", r"SKNFA Digicel Super League 2009", 100)):
    _a = int(_t[:4])
    _a1 = _a + 1 if "/" in _t else _a
    _ini = _linha(_pg, _rx, _dep)
    EDICOES.append(_e(_t, _a, _a1, [(_pg, _ini, _fim(_pg, _ini))], _nome(_t)))
# 2009/10 em diante: a Super League, no 2º título da página (o 1º é o índice)
for _t, _pg in (("2009/10", "stkitts2010"), ("2010/11", "stkitts2011"), ("2011/12", "stkitts2012"), ("2012/13", "stkitts2013"),
                ("2013/14", "stkitts2014"), ("2014/15", "stkitts2015"), ("2015/16", "stkitts2016"), ("2016/17", "stkitts2017"),
                ("2017/18", "stkitts2018"), ("2019/20", "stkitts2020"), ("2021/22", "stkitts2021"), ("2023", "stkitts2023"),
                ("2024", "stkitts2024"), ("2025", "stkitts2025"), ("2025/26", "stkitts2026")):
    _a = int(_t[:4])
    _a1 = _a + 1 if "/" in _t else _a
    _ini = _linha(_pg, rf"SKNFA Digicel Super League {_t}", 21)
    EDICOES.append(_e(_t, _a, _a1, [(_pg, _ini, _fim(_pg, _ini))], _nome(_t)))
# 2023: o playoff de acesso e descenso vem no meio da página, antes do Super Six e da final: fica de fora
_x = next(x for x in EDICOES if x.temporada == "2023")
_s6 = _linha("stkitts2023", r"Super Six", _x.trechos[0][2])
_x.trechos = [_x.trechos[0], ("stkitts2023", _s6, _fim("stkitts2023", _s6))]
# página sem todos os jogos da fase de liga (menos de 90% dos que a 1ª tabela diz): a classificação é a tabela publicada
for _x in EDICOES:
    if _x.trechos and not _x.incompleta and _x.ano_inicio >= 1999 and not _tem_jogos(*_x.trechos[0]):
        _x.incompleta = ("a página da RSSSF não tem todos os jogos da fase de liga; a classificação é a tabela publicada")
# faltam alguns jogos da fase de liga (a tabela publicada tem mais jogos que a página): a classificação é a tabela
for _x in EDICOES:
    if _x.temporada in ("2001/02", "2002/03", "2005/06", "2007/08") and not _x.incompleta:
        _x.incompleta = ("a página da RSSSF não tem alguns jogos da fase de liga (a tabela publicada tem mais); a classificação "
                         "é a tabela publicada")
# 2001/02: a única tabela da página é a da 3ª rodada (SKN1-005), e a classificação fica só com campeão, vice e o rebaixado; o
# Blackburns, que a página dá como rebaixado e jogou 2002/03 na 1ª divisão, sai da classificação e fica na observação (RC5-186)
next(x for x in EDICOES if x.temporada == "2001/02").incompleta = (
    "a página da RSSSF não tem alguns jogos da fase de liga e não tem a tabela final (a classificação fica com o campeão, o "
    "vice e o rebaixado); a página dá o Blackburns como rebaixado, mas ele jogou 2002/03 na 1ª divisão")

# 2000/01 e 2005/06: o "Championship Playoff" é o grupo dos quatro primeiros, antes da final (em 2003/04 é a própria final)
for _x in EDICOES:
    if _x.temporada in ("2000/01", "2005/06"):
        _x.fases = [(r"^Championship Playoff$", "Fase final")]
# 2001/02: os "Playoffs" são o turno entre os quatro primeiros (Final Four), antes da final
next(x for x in EDICOES if x.temporada == "2001/02").fases = [(r"^Playoffs$", "Fase final")]
