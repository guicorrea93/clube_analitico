"""Edições da 1ª divisão de Anguila (aia-1), uma por título, como na lista de campeões da RSSSF (tablesa/anguillachamp.html).
Escopo aprovado pelo Guilherme em 22/12/2026 (opção A): a liga nacional da AFA de 1997/98 a 2026, os 26 títulos da lista, e
a temporada 2019, abandonada e sem campeão:

- o nome muda com o tempo: "League" (1998/99 a 2009/10), "AFA League Competition" (2001/02), "National Football League"
  (2010/11), "Premier League" (2011/12 e 2012/13), "AFA Football League" (2013/14 em diante);
- 1999/00 não foi disputada (furacão Lenny) e não há 2003/04 nem 2018/19 como título; a lista chama de "2018" e "2019" as
  temporadas que as páginas chamam de 2017/18 e 2018/19 (a liga foi de fevereiro a maio): aqui como a lista;
- 2021, abandonada pela covid-19, teve campeão declarado em fevereiro de 2022 (Roaring Lions): entra como título;
- em 2004 o título saiu de uma final única; em 2005/06 de uma final mata-mata depois da fase regular; em 2020 e 2022 do
  playoff depois da fase regular (os dois entram);
- ficam de fora as copas (Knock-Out Cup, President's Cup, Soccerama, Commissioner's Cup), a Digicel Champions League 2020, a
  AFL Champions League e a AFL Development League 2022 (pós-temporada), a Super Four 2026 (pós-temporada: o campeão é o 1º
  da tabela), o Preseason Tournament 2021 e o torneio de bairros Orlando Johnson.
"""
from __future__ import annotations

import re
import sys
from dataclasses import dataclass, field
from functools import lru_cache
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent.parent
SLUG = "aia-1"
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
    pts_vitoria: int = 3
    pts_empate: int = 1
    # pontos_empate e pontos_derrota do edicoes.csv (vazias valem 1 e 0; revisão de 24/12, AIA1-001)
    col_pontos: tuple[int | None, int | None] = (None, None)

    @property
    def pontos_vitoria(self) -> int:
        """3 por vitória (2000/01: 5, com 3 pelo empate)."""
        return self.pts_vitoria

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


def _nome(t) -> str:
    return f"Campeonato Anguilano {t}"


EDICOES: list[Edicao] = []
_SO_CAMPEAO = "só o campeão (lista da RSSSF, anguillachamp.html): a RSSSF não tem os jogos desta temporada"
_POUCOS = "a página da RSSSF tem só parte dos jogos"

# temporada -> (página, título do começo, procurar depois da linha, título do fim ou None: FIM_PADRAO)
_PAGINAS: dict[str, tuple[str, str, int, str | None]] = {
    "2004": ("anguilla04", r"Season Final \[Dec 5, The Valley\]", 8, None),
    "2005/06": ("anguilla05", r"League", 8, r"Soccerama .*"),
    "2006/07": ("anguilla07", r"Table \(Feb 19\):", 8, r"Knock-Out Tournament"),
    "2007/08": ("anguilla08", r"League", 8, r"Knock-out Competition"),
    "2008/09": ("anguilla09", r"Round 1", 8, r"Cup Winners 2008/09:.*"),
    "2009/10": ("anguilla2010", r"League 2009/10", 8, r"Knock-out Cup"),
    "2012/13": ("anguilla2013", r"Premier League 2012/13", 8, r"Cup Tournaments 2012/13"),
    "2014/15": ("anguilla2015", r"AFA Football League 2014/15", 8, r"Cup Tournaments 2014/15"),
    "2015/16": ("anguilla2016", r"AFA Football League 2015/16", 8, r"AFA Knockout Cup 2016"),
    "2016/17": ("anguilla2017", r"AFA Football League 2016/17", 8, None),
    "2018": ("anguilla2018", r"AFA Football League 2018", 8, r"Presidents Cup 2017"),
    "2019": ("anguilla2019", r"AFA Football League 2019", 8, r"Presidents Cup 2018"),
    "2020": ("anguilla2020", r"AFA Football League 2020", 8, r"Soccerama 2020"),
    "2021": ("anguilla2021", r"AFA Football League 2021", 8, r"Preseason Tournament"),
    "2022": ("anguilla2022", r"AFA Football League 2022", 8, r"AFL Champions League 2022"),
    "2023": ("anguilla2023", r"AFA Football League 2023", 8, None),
    "2024": ("anguilla2024", r"AFA Football League 2024", 8, None),
    "2025": ("anguilla2025", r"AFA Football League 2025", 8, None),
    "2026": ("anguilla2026", r"AFA Football League 2026", 8, r"Super Four 2026"),
}
# páginas só com a tabela (sem jogos): temporada -> (página, título do começo)
_SO_TABELA: dict[str, tuple[str, str]] = {
    "1998/99": ("anguilla99", r"League \(only competition\)"),
    "2000/01": ("anguilla01", r"League \(only competition\)"),
    "2001/02": ("anguilla02", r"2001/02 AFA League Competition"),
}
_OBS_SEM_JOGOS = {
    "1998/99": "a página da RSSSF tem só a tabela de pouco depois da metade do campeonato e a ordem final, sem os números",
    "2000/01": "a página da RSSSF tem só a tabela final, sem os jogos",
    "2001/02": "a página da RSSSF tem só a tabela final, sem os jogos",
    "2002/03": ("só o campeão (lista da RSSSF, anguillachamp.html): a página da temporada traz só a Soccerama 2002, um "
                "torneio de um dia, que fica de fora"),
    "2010/11": ("o campeão e o topo da tabela final (os 3 primeiros, com os pontos; página da RSSSF anguilla2011): a RSSSF "
                "não tem os jogos desta temporada"),
    "2011/12": ("só o campeão (lista da RSSSF, anguillachamp.html): a página da temporada tem só parte do calendário, sem "
                "nenhum placar"),
    "2013/14": "só o campeão (lista da RSSSF, anguillachamp.html): a página da temporada tem só os participantes",
}

_TEMPORADAS = ["1997/98", "1998/99", "2000/01", "2001/02", "2002/03", "2004", "2005/06", "2006/07", "2007/08", "2008/09",
               "2009/10", "2010/11", "2011/12", "2012/13", "2013/14", "2014/15", "2015/16", "2016/17", "2018", "2019", "2020",
               "2021", "2022", "2023", "2024", "2025", "2026"]
_INCOMPLETAS = {
    "2004": "a página da RSSSF tem só a final da temporada (\"Season Final\"), que decidiu o título",
    "2005/06": ("a página da RSSSF tem só os 2 primeiros da fase regular e a final mata-mata que decidiu o título "
                "(\"Knock-Out Final (for championship)\")"),
    "2006/07": "a página da RSSSF tem a tabela de 19/02/2007 e só os jogos das rodadas 8 a 11",
    "2007/08": "a página da RSSSF tem só 14 jogos (a tabela deles) e os 3 primeiros da tabela final",
    "2008/09": "a página da RSSSF tem só 7 jogos e os 3 primeiros da tabela final, com os pontos",
    "2009/10": "a página da RSSSF tem só 2 jogos e os 3 primeiros da tabela final",
    "2016/17": "a página da RSSSF tem só as 4 primeiras rodadas (a tabela delas); o campeão vem só declarado",
    "2019": "a página da RSSSF tem só o calendário de umas rodadas, sem nenhum placar (campeonato abandonado)",
}
for _t in _TEMPORADAS:
    _a0 = int(_t[:4])
    _a1 = _a0 + 1 if "/" in _t else _a0
    if _t in _SO_TABELA:
        _pg, _rx = _SO_TABELA[_t]
        _ini = _linha(_pg, _rx, 8)
        EDICOES.append(_e(_t, _a0, _a1, [], _nome(_t), obs=_OBS_SEM_JOGOS[_t], tabelas=[(_pg, _ini, _fim(_pg, _ini))]))
        continue
    if _t not in _PAGINAS:
        EDICOES.append(_e(_t, _a0, _a1, [], _nome(_t), obs=_OBS_SEM_JOGOS.get(_t, _SO_CAMPEAO)))
        continue
    _pg, _rx, _dep, _rf = _PAGINAS[_t]
    _ini = _linha(_pg, _rx, _dep)
    _f = _linha(_pg, _rf, _ini + 1) if _rf else _fim(_pg, _ini)
    EDICOES.append(_e(_t, _a0, _a1, [(_pg, _ini, _f)], _nome(_t), incompleta=_INCOMPLETAS.get(_t, "")))

_POR = {x.temporada: x for x in EDICOES}
_POR["2019"].sem_campeao = ("campeonato abandonado (lista da RSSSF: \"apparently abandoned\"), sem título; a WFR dá o Kicks "
                            "United como campeão, mas nenhuma fonte local confirma (a lista)")
# 1998/99: 3 pontos por vitória, 2 pelo empate com gols e 1 pelo 0-0; 2000/01: 5 por vitória e 3 pelo empate
_POR["1998/99"].pontos_fora = "3 por vitória, 2 pelo empate com gols e 1 pelo empate sem gols (a página)"
_POR["2000/01"].pts_vitoria, _POR["2000/01"].pts_empate = 5, 3
_POR["2000/01"].pontos_fora = "5 por vitória e 3 pelo empate (\"5-3-0 point system\", a página)"
_POR["2000/01"].col_pontos = (3, 0)
_POR["1998/99"].col_pontos = (2, 0)   # o empate com gols; o 0-0 valia 1 (a nota da observação)
