"""Edições da 1ª divisão da Nicarágua (nca-1): o Campeonato Nacional, uma edição por título, como na lista de campeões da
RSSSF (tablesn/nicachamp.html, 95 títulos). Escopo aprovado pelo Guilherme em 15/12/2026 (opção A: a lista inteira):

- 1933 a 1984: um campeão por ano; os anos "not played" da lista (1935-38, 1952, 1957, 1962-64, 1978-79) não têm edição.
  Quase só o campeão (a RSSSF não tem tabelas nem jogos; páginas curtas de 1933, 1934, 1948, 1981 e 1982).
- 1985 a 1994 e 1994/95 a 1996/97: um campeão por ano, com o vice da lista e os poucos jogos que as páginas trazem (finais e
  semifinais).
- 1997/98 a 2002/03: temporada inteira (fase de liga e Hexagonal / Pentagonal com mata-mata).
- 2003/04 e 2004/05: Apertura e Clausura, um título cada ("2003 Apertura", "2004 Clausura", "2004 Apertura", "2005 Clausura").
- 2005/06 a 2016/17: um título por temporada (Apertura e Clausura são fases da edição; o título é da final entre os dois
  campeões, ou de quem ganhou os dois).
- 2017/18 em diante: Apertura e Clausura, um título cada ("2017 Apertura", "2018 Clausura"), até o Apertura 2026
  (nica2027.html, depois da final de 19/12/2026; ordem do Guilherme de 23/12, nas pendências da revisão).
"""
from __future__ import annotations

import re
import sys
from dataclasses import dataclass, field
from functools import lru_cache
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent.parent
SLUG = "nca-1"
PASTA_DADOS = RAIZ / "data" / "coleta" / SLUG
PACOTE = PASTA_DADOS / "pacote"
RELATORIO = RAIZ / "docs" / "coleta" / f"{SLUG}.md"

FIM_PADRAO = (r"^(Second Level|Segunda Divisi|[XVI]+ Campeonato Nacional de F.tbol de Segunda|Third Level|Tercera Divisi|Liga de Ascenso|Copa |Cup Tournament|Nicaragua Cup|"
              r"Super ?[Cc]opa|Aggregate Table|Tabla Acumulada|Relegation Table|Promotion/Relegation|Corn Islands|"
              r"Second Place Playoff|Playoff for Second Place|NB: full names|list of champions|About this document)")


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
        """3 por vitória nas tabelas da RSSSF de 1997/98 em diante (Diriangén 1997/98: 20 V, 1 E, 61 pontos); antes, 2."""
        return 3 if self.ano_inicio >= 1995 else 2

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


def _nome(t: str) -> str:
    return f"Campeonato Nacional de Fútbol de Nicaragua {t}"


EDICOES: list[Edicao] = []

# ---------------------------------------------------------------------------------------------------- 1933-1984

_SO_CAMPEAO = "só o campeão (lista da RSSSF, nicachamp.html): a RSSSF não tem tabelas nem jogos desta época"
_NAO = {1935, 1936, 1937, 1938, 1952, 1957, 1962, 1963, 1964, 1978, 1979}
# Wikipédia es (Liga Primera de Nicaragua) e en (Liga Primera, List of champions): os mesmos campeões, com outro rótulo
_ROTULO_WIKI = {1951: "1951-52", 1956: "1956-57", 1961: "1961-62", 1965: "1964-65", 1977: "1977-78", 1980: "1979-80"}
for _a in [1933, 1934] + list(range(1939, 1985)):
    if _a in _NAO:
        continue
    _obs = _SO_CAMPEAO
    if _a == 1933:
        _obs = ("1º campeonato nacional (RSSSF nica33: quatro participantes, Alas, Sporting Club de Corinto, Metropolitano de "
                "León e Diriangén); sem tabela nem jogos")
    elif _a == 1934:
        _obs = ("RSSSF nica34: o Diriangén abandonou quando liderava, em protesto contra a Asesoría Nacional de Deportes, e o "
                "Club Atlético ficou com o título; sem tabela nem jogos")
    elif _a == 1948:
        _obs = ("RSSSF nica48: Ferrocarril e Diriangén terminaram empatados em pontos; o Diriangén não aceitou o desempate em "
                "três jogos em Managua e perdeu por W.O.; Ferrocarril campeão; sem tabela completa nem jogos")
    elif _a == 1981:
        _obs = "RSSSF nica81: Liguilla com Conarca e Diriangén (uma vitória cada); Diriangén campeão; sem tabela nem jogos"
    if _a in _ROTULO_WIKI:   # o rótulo é o da lista da RSSSF; a Wikipédia es/en chama de outro jeito (NCA1-006)
        _obs += (f"; a Wikipédia es/en chama esta edição de {_ROTULO_WIKI[_a]} (mesmo campeão); fica o rótulo da lista da "
                 "RSSSF")
    EDICOES.append(_e(str(_a), _a, _a, [], _nome(_a), obs=_obs))

# ---------------------------------------------------------------------------------------------------- 1985-1996/97

_POUCOS = "a página da RSSSF só tem a final ou a fase final (semifinais e final); os outros jogos são desconhecidos"
for _a in range(1985, 1995):
    _pg = f"nica{_a % 100:02d}"
    if (PASTA_DADOS / "rsssf" / f"{_pg}.html").exists() and _a not in (1986,):
        EDICOES.append(_e(str(_a), _a, _a, [(_pg, 8, None)], _nome(_a), incompleta=_POUCOS))
    else:
        EDICOES.append(_e(str(_a), _a, _a, [], _nome(_a),
                          obs="só o campeão (lista da RSSSF); a página de 1986 lista só os participantes"
                          if _a == 1986 else "só o campeão (lista da RSSSF): a RSSSF não tem página desta temporada"))
EDICOES.append(_e("1994/95", 1994, 1995, [], _nome("1994/95"), obs="só o campeão e o vice (RSSSF nica95)"))
EDICOES.append(_e("1995/96", 1995, 1996, [("nicacup96", 8, None)], _nome("1995/96"), incompleta=_POUCOS))
EDICOES.append(_e("1996/97", 1996, 1997, [("nica97", 8, None)], _nome("1996/97"), incompleta=_POUCOS))

# ---------------------------------------------------------------------------------------------------- 1997/98-2002/03

for _a in range(1997, 2003):
    _t = f"{_a}/{(_a + 1) % 100:02d}"
    _pg = f"nica{(_a + 1) % 100:02d}"
    EDICOES.append(_da_pagina(_t, _a, _a + 1, _pg, 8, None, _nome(_t)))

# ---------------------------------------------------------------------------------------------------- Apertura e Clausura

_FIM2 = (r"^(Overall Championship Final|Championship Playoff|Second Place Playoff|Playoff for Second Place|Aggregate Table|"
         r"Promotion/Relegation|Second Level|Segunda Divisi|Third Level|Corn Islands|About this document)")
_AP = r"(Torneo (de )?)?Apertura( \d{4})?( \(.*\))?:?"
_CL = r"(Torneo (de )?)?Clausura( \d{4})?( \(.*\))?:?"


def _dois(pagina: str, depois: int = 8):
    ap = _linha(pagina, _AP, depois)
    cl = _linha(pagina, _CL, ap + 1)
    return ap, cl, _fim(pagina, cl, _FIM2)


# 2003/04 e 2004/05: dois títulos por temporada
for _a, _pg in ((2003, "nica04"), (2004, "nica05")):
    _ap, _cl, _fm = _dois(_pg, 14)
    for _ano, _tor, _ini, _f in ((_a, "Apertura", _ap, _cl), (_a + 1, "Clausura", _cl, _fm)):
        _t = f"{_ano} {_tor}"
        EDICOES.append(_da_pagina(_t, _ano, _ano, _pg, _ini, _f, _nome(f"{_tor} {_ano}")))

# 2005/06 a 2016/17: um título por temporada, com o Apertura e o Clausura como fases
_FIM_TEMP = (r"^(Aggregate Table|Promotion/Relegation|Second Level|Segunda Divisi|Third Level|Corn Islands|"
             r"Playoff for Second Place|Second Place Playoff|About this document)")
for _a in range(2005, 2017):
    _t = f"{_a}/{(_a + 1) % 100:02d}"
    _pg = f"nica{(_a + 1) % 100:02d}" if _a + 1 < 2010 else f"nica{_a + 1}"
    _ap = _linha(_pg, _AP, 14)
    EDICOES.append(_da_pagina(_t, _a, _a + 1, _pg, _ap, _fim(_pg, _ap, _FIM_TEMP), _nome(_t), torneios=True))
# 2009/10: a "Grand Final" entre os campeões do Apertura e do Clausura vem depois da tabela acumulada
_g = _linha("nica2010", r"Grand Final")
next(x for x in EDICOES if x.temporada == "2009/10").trechos.append(("nica2010", _g, _fim("nica2010", _g, r"^(Promotion|Segunda)")))

# 2017/18 a 2025/26: dois títulos por temporada
for _a in range(2017, 2026):
    _pg = f"nica{_a + 1}"
    _ap, _cl, _fm = _dois(_pg, 14)
    for _ano, _tor, _ini, _f in ((_a, "Apertura", _ap, _cl), (_a + 1, "Clausura", _cl, _fm)):
        _t = f"{_ano} {_tor}"
        EDICOES.append(_da_pagina(_t, _ano, _ano, _pg, _ini, _f, _nome(f"{_tor} {_ano}")))
# 2026/27: só o Apertura (o Clausura 2027 ainda não foi jogado; a página já tem o título dele, sem nada)
_ap, _cl, _fm = _dois("nica2027", 14)
EDICOES.append(_da_pagina("2026 Apertura", 2026, 2026, "nica2027", _ap, _cl, _nome("Apertura 2026")))

# 1997/98 e 2011/12: a página não tem todos os jogos da fase de liga (1997/98: só os adiados e alguns resultados; 2011/12: só
# as tabelas e as finais); entram os jogos que ela tem, e a classificação é a tabela publicada (`incompleta`)
for _t, _inc in (("1997/98", "a página da RSSSF tem só parte dos jogos da fase de liga (os adiados e os da fase final)"),
                 ("2011/12", "a página da RSSSF tem só as tabelas e as finais do Apertura e do Clausura")):
    _x = next(x for x in EDICOES if x.temporada == _t)
    _x.trechos, _x.tabelas, _x.incompleta = _x.tabelas, [], _inc
    _x.obs = ""
# 2011/12: a tabela acumulada (a classificação da temporada) entra no trecho
_x = next(x for x in EDICOES if x.temporada == "2011/12")
_x.trechos = [("nica2012", _x.trechos[0][1], _fim("nica2012", _linha("nica2012", r"Aggregate Table:"), r"^Promotion"))]
