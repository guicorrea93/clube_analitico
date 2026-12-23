"""Edições da 1ª divisão das Bahamas (bah-1), uma por título, como na lista de campeões da RSSSF (tablesb/bahamachamp.html).
Escopo aprovado pelo Guilherme em 22/12/2026 (opção A): os 26 títulos nacionais da lista, de 1991/92 a 2025/26, e 2020,
abandonado sem campeão (27 edições):

- 1991/92 a 2002/03 (11 títulos): o campeonato nacional era uma final entre o campeão da New Providence Football League (NPFL,
  de Nassau) e o da Grand Bahama Football League. A edição é só essa final: com o jogo em 1991/92, 1995/96, 1999/00, 2000/01 e
  2002/03; nos outros anos só o campeão (sem página, ou a página não tem a final). As ligas regionais (NPFL e Grand Bahama),
  que as páginas também trazem, ficam de fora, como a Coupe Vincent do Haiti;
- 2008/09 a 2025/26 (15 títulos e 2020 abandonado): a BFA Senior League, a liga nacional que nasceu em 2008 da fusão das duas
  ligas ("formerly New Providence Football League"). As temporadas têm o rótulo da lista ("2011" é a página bahama2011,
  "Bahamas 2010/11"; "2013" é o ano civil de 2013, página bahama2013; "2013/14" é a página bahama2014);
- ficam de fora: as 5 temporadas sem final nacional (2001/02, 2003/04, 2005, 2005/06 e 2007: a lista dá só o campeão da NPFL,
  entre colchetes), 2008 e 2021 (não houve), a Grand Bahama FL, a NPFL antiga (1969/70 a 1991), a liga de Abaco, as copas, as
  2ªs divisões e 2026/27, em andamento.
"""
from __future__ import annotations

import re
import sys
from dataclasses import dataclass, field
from functools import lru_cache
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent.parent
SLUG = "bah-1"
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
        """3 por vitória (as tabelas da BFA Senior League; na era da final nacional só há a final)."""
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
    return tuple(l.replace("–", "-") for l in _rsssf().texto(PASTA_DADOS / "rsssf" / f"{pagina}.html"))


def _linha(pagina: str, rx: str, depois: int = 0) -> int:
    ls = _texto(pagina)
    for i in range(depois, len(ls)):
        if re.fullmatch(rx, ls[i].strip(), re.I):
            return i
    raise ValueError(f"{pagina}: título {rx!r} não achado")


def _nome(t) -> str:
    return f"Campeonato Bahamense {t}"


EDICOES: list[Edicao] = []
_SO_CAMPEAO = "só o campeão (lista da RSSSF, bahamachamp.html): a RSSSF não tem a final desta temporada"
_POUCOS = "a página da RSSSF tem só parte dos jogos"

# fim da liga na página: o título da competição seguinte (as copas, a liga de Abaco, Grand Bahama) ou o índice das temporadas
FIM_BAH = (r"^(BFA Knock-?Out Cup.*|Knockout Cup \d{4}|BFA Cup \d{4}|Hummel Cup \d{4}|President'?s Cup.*|Presidents Cup|"
           r"Charity Shield.*|Abaco Island \d{4}|Grand Bahama.*|New Providence.*|Cup \d{4}.*|Topscorers.*|"
           r"About this document|list of champions|\d{4}(/\d{2,4})?)\s*$")

# temporada -> (página, título do começo, procurar depois da linha, título do fim ou None: FIM_BAH)
_PAGINAS: dict[str, tuple[str, str, int, str | None]] = {
    # era da final nacional: só o jogo da final
    "1991/92": ("bahama92", r"Second annual BFA Bahama Cup National Championship.*", 8, None),
    "1995/96": ("bahama96", r"Championship Final", 8, r"NB: Pub on the Mall.*"),
    "1999/00": ("bahama00", r"National Championship Final.*", 8, r"NB: Abacom United is only.*"),
    "2000/01": ("bahama01", r"National Championship Final.*", 8, r"New Providence Football League"),
    "2002/03": ("bahama03", r"National Championship Final.*", 8, r"New Providence Football League"),
    # BFA Senior League (o título depois do índice do topo da página)
    "2008/09": ("bahama09", r"BFA Senior League \(formerly New Providence Football League\) 2008/09", 8, None),
    "2009/10": ("bahama2010", r"BFA Senior League", 20, None),
    "2011": ("bahama2011", r"BFA Senior League", 18, None),
    "2011/12": ("bahama2012", r"BFA Senior League", 14, None),
    "2013": ("bahama2013", r"BFA Senior League", 16, None),
    "2013/14": ("bahama2014", r"BFA Senior League", 14, None),
    "2014/15": ("bahama2015", r"BFA Senior League", 14, None),
    "2015/16": ("bahama2016", r"BFA Senior League", 16, None),
    "2016/17": ("bahama2017", r"BFA Senior League", 14, None),
    "2017/18": ("bahama2018", r"BFA Senior League", 16, None),
    "2018/19": ("bahama2019", r"BFA Senior League", 14, None),
    "2020": ("bahama2020", r"BFA Senior League", 14, None),
    "2022/23": ("bahama2023", r"BFA Senior League 2022/23", 16, None),
    "2023/24": ("bahama2024", r"BFA Senior League 2023/24", 14, None),
    "2024/25": ("bahama2025", r"BFA Senior League 2024/25", 16, None),
    "2025/26": ("bahama2026", r"BFA Senior League 2025/26", 16, None),
}

# (temporada, ano de início, ano de fim): o rótulo é o da lista; "2011" é a temporada 2010/11 e "2013" o ano civil
_TEMPORADAS = [("1991/92", 1991, 1992), ("1992/93", 1992, 1993), ("1993/94", 1993, 1994), ("1994/95", 1994, 1995),
               ("1995/96", 1995, 1996), ("1996/97", 1996, 1997), ("1997/98", 1997, 1998), ("1998/99", 1998, 1999),
               ("1999/00", 1999, 2000), ("2000/01", 2000, 2001), ("2002/03", 2002, 2003),
               ("2008/09", 2008, 2009), ("2009/10", 2009, 2010), ("2011", 2010, 2011), ("2011/12", 2011, 2012),
               ("2013", 2013, 2013), ("2013/14", 2013, 2014), ("2014/15", 2014, 2015), ("2015/16", 2015, 2016),
               ("2016/17", 2016, 2017), ("2017/18", 2017, 2018), ("2018/19", 2018, 2019), ("2020", 2020, 2020),
               ("2022/23", 2022, 2023), ("2023/24", 2023, 2024), ("2024/25", 2024, 2025), ("2025/26", 2025, 2026)]
_INCOMPLETAS = {
    "2009/10": "a página da RSSSF tem parte dos jogos (dos outros, só quem venceu, ou nem isso: \"-\")",
    "2015/16": "a página da RSSSF tem só alguns jogos (\"Known Results\") e a tabela final noticiada (\"Reported Final Table\")",
    "2016/17": "a página da RSSSF tem só parte dos jogos e as tabelas noticiadas (\"Reported\"), que ela mesma diz inconsistentes",
}
for _t, _a0, _a1 in _TEMPORADAS:
    if _t not in _PAGINAS:
        _obs = _SO_CAMPEAO
        if _t == "1992/93":
            _obs += " (a página bahama93 tem só 4 jogos da liga de New Providence)"
        elif _t == "1998/99":
            _obs += " (a página bahama99 tem só 2 jogos da liga de New Providence e o topo da tabela dela)"
        EDICOES.append(_e(_t, _a0, _a1, [], _nome(_t), obs=_obs))
        continue
    _pg, _rx, _dep, _rf = _PAGINAS[_t]
    _ini = _linha(_pg, _rx, _dep)
    _ls = _texto(_pg)
    _f = (_linha(_pg, _rf, _ini + 1) if _rf else
          next((i for i in range(_ini + 3, len(_ls)) if re.match(FIM_BAH, _ls[i].strip())), len(_ls)))
    EDICOES.append(_e(_t, _a0, _a1, [(_pg, _ini, _f)], _nome(_t), incompleta=_INCOMPLETAS.get(_t, "")))

for _x in EDICOES:
    if _x.ano_inicio < 2008:
        _x.nome_oficial = f"BFA National Championship {_x.temporada}"
        _x.fases = [(r"^(Second annual BFA Bahama Cup National Championship|Championship Final|National Championship Final).*", "Final")]
    else:
        _x.nome_oficial = f"BFA Senior League {_x.temporada}"
    if _x.temporada == "2020":
        _x.sem_campeao = ("campeonato abandonado (lista da RSSSF: \"abandoned\"; pandemia de covid-19), sem título; a "
                          "classificação é a tabela da página no momento da parada")

# 2013/14: dois clubes chamados Lyford Cay ("Lyford Cay FC (aka Lyford Cay Dragons) is the senior side and Lyford Cay (aka
# Lyford Cay Warriors) the reserve team"): "Lyford Cay" sozinho é a reserva
next(x for x in EDICOES if x.temporada == "2013/14").nomes = {"Lyford Cay": "Lyford Cay Warriors"}
