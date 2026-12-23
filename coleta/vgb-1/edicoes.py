"""Edições da 1ª divisão das Ilhas Virgens Britânicas (vgb-1), uma por título, como na lista de campeões da RSSSF
(tablesb/brmaagdchamp.html, seção "BVI Championship"). Escopo aprovado pelo Guilherme em 22/12/2026 (opção A): a liga nacional
de 2009/10 a 2025/26, 16 títulos:

- 2009/10 a 2013/14 a "BVIFA Football League" (2013/14: "Premier League 2014"); 2014/15 e 2015/16 os torneios de 9 por lado
  ("Honourable Marlon A. Penn Nine a Side Tournament" e "Nine a Side Tournament"), que a lista põe no BVI Championship com a
  nota "(9-a-side)" (a contagem de títulos da RSSSF, 14, os deixa de fora); 2016/17 em diante a "BVIFA National League";
- os rótulos da lista: "2018" (fevereiro a agosto de 2018; a Wikipédia: 2017-18) e "2021" (o "Super Six" de fevereiro a
  setembro de 2021; a Wikipédia: 2020-21); 2018/19 não foi disputado;
- ficam de fora a liga de Tortola (1968 a 2005) e a de Virgin Gorda (1996 a 2008), as copas (Terry Evans Knockout Cup, Wendol
  Williams Cup, Heineken Challenge Cup, Virgin Gorda Cup, Soccerama, President's/Presidents Cup, FA Cup, SuperCup, Emmet
  Caines), a First Division de 2014 e a 2026/27, em andamento.

As páginas têm o nome do ano em que a temporada acaba (brmaagd2011 = 2010/11), menos brmaagd09 (2009/10).
"""
from __future__ import annotations

import re
import sys
from dataclasses import dataclass, field
from functools import lru_cache
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent.parent
SLUG = "vgb-1"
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
        """3 por vitória (todas as tabelas da era nacional)."""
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
    return f"Campeonato das Ilhas Virgens Britânicas {t}"


EDICOES: list[Edicao] = []
_POUCOS = "a página da RSSSF tem só parte dos jogos"

# temporada -> (página, título do começo, procurar depois da linha, título do fim: a competição seguinte da página)
_PAGINAS: dict[str, tuple[str, str, int, str]] = {
    "2009/10": ("brmaagd09", r"BVI Football Associations Men's Football League 2009/10", 13, r"Terry Evans Knockout Cup 2010"),
    "2010/11": ("brmaagd2011", r"BVIFA Football League 2010/11", 13, r"Terry Evans Knockout Cup 2011"),
    "2011/12": ("brmaagd2012", r"BVIFA Football League 2011/12", 15, r"Heineken Challenge Cup 2012"),
    "2012/13": ("brmaagd2013", r"BVIFA Football League 2012/13", 15, r"Wendol Williams Cup 2012/13"),
    "2013/14": ("brmaagd2014", r"Premier League 2014", 17, r"Virgin Gorda Cup 2013"),
    "2014/15": ("brmaagd2015", r"Honourable Marlon A\. Penn Nine a Side Tournament 2014/15", 13, r"2013/14"),
    "2015/16": ("brmaagd2016", r"Nine a Side Tournament 2015/16", 15, r"Virgin Gorda Football League 2015"),
    "2016/17": ("brmaagd2017", r"BVIFA National League 2016/17", 15, r"President's Cup"),
    "2018": ("brmaagd2018", r"BVIFA National League 2018", 13, r"President's Cup"),
    "2019/20": ("brmaagd2020", r"BVIFA National League 2019/20", 17, r"Terry Evans Cup 2019"),
    "2021": ("brmaagd2021", r'"Super Six" 2021', 15, r"Presidents Cup 2021"),
    "2021/22": ("brmaagd2022", r"BVIFA National League 2021/22", 15, r"Presidents Cup 2022"),
    "2022/23": ("brmaagd2023", r"BVIFA National League 2022/23", 15, r"Presidents Cup 2023"),
    "2023/24": ("brmaagd2024", r"BVIFA National League 2023/24", 19, r"Presidents Cup 2024"),
    "2024/25": ("brmaagd2025", r"BVIFA National League 2024/25", 17, r"Presidents Cup 2025"),
    "2025/26": ("brmaagd2026", r"BVIFA National League 2025/26", 17, r"BVIFA SuperCup 2026"),
}
_INCOMPLETAS = {
    "2009/10": "a página da RSSSF tem só parte dos jogos da fase regular (a tabela é \"based on known results\")",
    "2011/12": "a página da RSSSF tem só os jogos da 8ª rodada em diante (e parte deles), e a tabela final sem os gols",
    "2013/14": "a página da RSSSF tem só parte dos jogos (a tabela é \"based on known results\")",
    "2014/15": "a página da RSSSF tem só parte dos jogos dos grupos (as tabelas são da metade da fase) e a final",
    "2015/16": "a página da RSSSF tem só parte dos jogos dos grupos (as tabelas são da metade da fase) e o mata-mata",
}
for _t, (_pg, _rx, _dep, _rf) in _PAGINAS.items():
    _a0 = int(_t[:4])
    _a1 = _a0 + 1 if "/" in _t else _a0
    _ini = _linha(_pg, _rx, _dep)
    _f = _linha(_pg, _rf, _ini + 1)
    EDICOES.append(_e(_t, _a0, _a1, [(_pg, _ini, _f)], _nome(_t), incompleta=_INCOMPLETAS.get(_t, "")))

for _x in EDICOES:
    if _x.temporada in ("2014/15", "2015/16"):
        _x.nome_oficial = f"{_nome(_x.temporada)} (9 por lado)"
        _x.obs = ("torneio de 9 jogadores por lado (\"Nine a Side Tournament\"), que a lista da RSSSF põe no BVI Championship "
                  "com a nota \"(9-a-side)\"; a contagem de títulos da RSSSF (14) o deixa de fora")
# 2021: na Super Six o empate vai aos pênaltis (3 pontos para quem vence, nenhum para quem perde); a tabela dá
# "vencidos/perdidos" nos pênaltis, que o ler_rsssf soma nos empates (explicacoes.EXPLICACOES)
