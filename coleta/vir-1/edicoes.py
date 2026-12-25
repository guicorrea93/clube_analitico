"""Edições da 1ª divisão das Ilhas Virgens Americanas (vir-1), uma por título, como na seção "Overall championship" da lista de
campeões da RSSSF (tablesu/usamaagdchamp.html). Escopo aprovado pelo Guilherme em 22/12/2026 (opção A): as 19 edições
numeradas da lista, de 1997/98 a 2025 (18 títulos e a 2019/20, abandonada pela covid-19):

- só a fase nacional: até 2016/17, em 2022/23, 2024 e 2025 o quadrangular final entre os 2 primeiros da liga de Saint Croix e
  os 2 de Saint Thomas/Saint John ("Association Club Championship", "Association's Cup", "USVISA club championship", a
  "Federation Cup" de 1999/00 e 2001/02, o "USVI championship" de 2005 a 2008; "Premier League Championship" em 2024 e 2025,
  com o mesmo formato): semifinais, 3º lugar e final (turno único em 2007/08; final em ida e volta em 2013/14; em 2004/05 uma
  rodada antes das semifinais); 2018/19 e 2019/20 a Premier League de verdade, com clubes das duas ilhas;
- 1997/98 só com o campeão e o vice da lista (a página tem só jogos da liga de Saint Thomas);
- ficam de fora as ligas de Saint Croix e de Saint Thomas (a 1ª fase do título nacional até 2017), os anos sem disputa
  (2000/01, 2002/03, 2003/04, 2009/10, 2010/11, 2017/18, 2020/21, 2021/22), os torneios que a lista diz não serem oficiais
  (UWS Upsetters em 2000/01 e Waitikubuli em 2002/03) e as copas (President's Cup, Soccerama, copas de mata-mata das ilhas).
"""
from __future__ import annotations

import re
import sys
from dataclasses import dataclass, field
from functools import lru_cache
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent.parent
SLUG = "vir-1"
PASTA_DADOS = RAIZ / "data" / "coleta" / SLUG
PACOTE = PASTA_DADOS / "pacote"
RELATORIO = RAIZ / "docs" / "coleta" / f"{SLUG}.md"

FIM_PADRAO = (r"^(list of champions|list of cup winners|About this document|\d{4}(/\d{2,4})?( \(.*\))?\.?$)")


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
        """3 por vitória (todas as edições são de 1997/98 em diante; a tabela de 2007/08 e as de 2018/19 e 2019/20 confirmam)."""
        return 3 if self.ano_inicio >= 1990 else 2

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
    return f"Campeonato Virginense Americano {t}"


EDICOES: list[Edicao] = []
_SO_PODIO = ("só o campeão e o vice (lista da RSSSF, usamaagdchamp.html): a página da temporada (usamaagd98) tem só jogos da "
             "liga de Saint Thomas, nenhum da fase nacional; temporada incerta: a lista marca a temporada com \"?\" "
             "(\"1997/98?\"); a Wikipédia en (USVISF Premier League) dá o título em 1998/99 e a 1997/98 como \"not played\" "
             "(revisão de 24/12, VIR1-002)")

# fim da fase nacional na página: o título da competição seguinte (as ligas das ilhas, as copas, o rodapé)
FIM_VIR = (r"^((St\.? ?Croix|Saint Croix)( Soccer League| League| \d{4}(/\d{2})?| cup competitions \d{4})?|"
           r"(St\.? ?Thomas|Saint Thomas)( Soccer League| League| \d{4}(/\d{2})?)?|Presidents? Cup \d{4}|"
           r"list of champions\.?|About this document|\d{4}(/\d{2,4})?\.)\s*$")

# temporada -> (página, título do começo, número da ocorrência do título: 2 quando o índice do alto da página repete o título)
_PAGINAS: dict[str, tuple[str, str, int]] = {
    "1999/00": ("usamaagd00", r"National Championship \(\"Federation Cup\"\)", 1),
    "2001/02": ("usamaagd02", r"USVI FEDERATION CUP 2001/02", 1),
    "2004/05": ("usamaagd05", r"USVI championship 2005", 1),
    "2005/06": ("usamaagd06", r"USVI championship 2006 \(5th edition\)", 1),
    "2006/07": ("usamaagd07", r"USVI Championship 2007", 1),
    "2007/08": ("usamaagd08", r"USVI Championship 2008", 1),
    "2008/09": ("usamaagd09", r"USVI Championship", 1),
    "2011/12": ("usamaagd2012", r"Association Club Championship 2012", 2),
    "2012/13": ("usamaagd2013", r"Association Club Championship 2013", 2),
    "2013/14": ("usamaagd2014", r"Association Club Championship 2014", 2),
    "2014/15": ("usamaagd2015", r"Association Club Championship 2015", 2),
    "2015/16": ("usamaagd2016", r"Association Club Championship 2016", 2),
    "2016/17": ("usamaagd2017", r"Association Club Championship 2017", 2),
    "2018/19": ("usamaagd2019", r"Premier League 2018/19", 2),
    "2019/20": ("usamaagd2020", r"Premier League 2019/20", 2),
    "2022/23": ("usamaagd2023", r"Association Club Championship 2023", 2),
    "2024": ("usamaagd2024", r"Premier League Championship 2024", 2),
    "2025": ("usamaagd2025", r"Premier League Championship 2025", 2),
}
_NOMES_OFICIAIS = {
    "1999/00": "Federation Cup 1999/00", "2001/02": "USVI Federation Cup 2001/02",
    "2004/05": "USVI Championship 2005", "2005/06": "USVI Championship 2006", "2006/07": "USVI Championship 2007",
    "2007/08": "USVI Championship 2008 (Association's Cup)", "2018/19": "Premier League 2018/19",
    "2019/20": "Premier League 2019/20", "2024": "Premier League Championship 2024", "2025": "Premier League Championship 2025",
}

for _t in ["1997/98", "1999/00", "2001/02", "2004/05", "2005/06", "2006/07", "2007/08", "2008/09", "2011/12", "2012/13",
           "2013/14", "2014/15", "2015/16", "2016/17", "2018/19", "2019/20", "2022/23", "2024", "2025"]:
    _a0 = int(_t[:4])
    _a1 = _a0 + 1 if "/" in _t else _a0
    _nm = _NOMES_OFICIAIS.get(_t) or (f"Association Club Championship {_a1}" if "/" in _t else _nome(_t))
    if _t not in _PAGINAS:
        EDICOES.append(_e(_t, _a0, _a1, [], _nm, obs=_SO_PODIO))
        continue
    _pg, _rx, _n = _PAGINAS[_t]
    _ini = _linha(_pg, _rx)
    if _n == 2:
        _ini = _linha(_pg, _rx, _ini + 1)
    EDICOES.append(_e(_t, _a0, _a1, [(_pg, _ini, _fim(_pg, _ini, FIM_VIR))], _nm))

for _x in EDICOES:
    if _x.temporada == "2019/20":
        _x.sem_campeao = ("campeonato abandonado (pandemia de covid-19; lista da RSSSF: \"abandoned\"), sem título; a "
                          "classificação é a tabela da página no momento da parada")

# 2013/14: a final em ida e volta ("First Leg", "Second Leg"), sem semifinais
next(x for x in EDICOES if x.temporada == "2013/14").fases = [(r"^(First|Second) Leg \[.*", "Final")]
