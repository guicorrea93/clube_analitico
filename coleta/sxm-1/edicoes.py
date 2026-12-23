"""Edições da 1ª divisão de Sint Maarten (sxm-1, lado holandês de São Martinho), uma por título, como na lista de campeões
da RSSSF (tabless/stmaartenchamp.html). Escopo aprovado pelo Guilherme em 23/12/2026 (opção A): os 14 títulos da lista, de
1975/76 a 2025/26 (2002 e 2005 com "(?)"), e a SMSF League de 2001 (disputada, com o campeão desconhecido), 15 edições:

- 1975/76: a primeira liga oficial (a S.M.S.A. foi fundada em 1985); a página tem 3 jogos e as tabelas só com os pontos;
- 2001 a 2006/07: páginas só com os participantes, um jogo sem placar ou a final sem placar; 2005 sem página;
- 2015 (sem página) a 2025/26: a liga da SMSA/SXMFF ("SMSA Senior League", "SXMFF League", "Sint Maarten Premier League");
- ficam de fora os anos "not known" sem página e os "not played" (2011 a 2014, 2017/18 e 2019/20), as copas (Firgos-beker
  1976, SXMFF Cup 2018, League Cup 2021 a 2023, Super Cup 2021 a 2024), o torneio de empresas de 2014, o torneio misto
  Saint Martin/Sint Maarten de 2001 e os torneios da ilha inteira (Division Excellence 2011/12 e 2012/13, SXM Elite 2022/23).
"""
from __future__ import annotations

import re
import sys
from dataclasses import dataclass, field
from functools import lru_cache
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent.parent
SLUG = "sxm-1"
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
        """Pela própria tabela publicada (2 ou 3 por vitória: o que fecha com mais linhas); sem tabela, 3 a partir de 1995."""
        return _pv(self.temporada, tuple(self.trechos or self.tabelas), self.ano_inicio)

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


@lru_cache(maxsize=None)
def _pv(temporada: str, trechos: tuple, ano: int) -> int:
    r = _rsssf()
    dois = tres = 0
    for pagina, ini, fim in trechos:
        for l in _texto(pagina)[ini:fim]:
            t = r.linha_tabela(l)
            if t and t["v"] + t["e"] > 0 and t.get("pts") is not None:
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


# fim da liga na página: o título da competição seguinte (as copas) ou o rodapé
FIM_SXM = (r"^(Firgos-beker|SXMFF (League )?Cup.*|Super ?Cup.*|SXMFF Supercup.*|SXM Elite.*|"
           r"list of champions.*|About this document|\d{4}(/\d{2,4})?( \(.*\))?)\s*$")


def _fim(pagina: str, ini: int, rx: str = FIM_SXM) -> int:
    ls = _texto(pagina)
    return next((i for i in range(ini + 3, len(ls)) if re.match(rx, ls[i].strip())), len(ls))


@lru_cache(maxsize=None)
def lista() -> tuple[tuple[str, str], ...]:
    """stmaartenchamp.html: (temporada, campeão) dos títulos; "not known"/"not played" ficam fora (a 2001 entra à parte); o
    "(?)" e a cidade entre parênteses saem do nome."""
    saida = []
    for l in _texto("stmaartenchamp"):
        m = re.match(r"^(\d{4}(?:/\d{2})?)\s+(\S.*?)\s*$", l.strip())
        if not m or re.match(r"^(not known|not played)", m.group(2)):
            continue
        camp = re.sub(r"\s*\[\*\]|\s*\([^)]*\)", "", m.group(2)).strip()
        saida.append((m.group(1), camp))
    return tuple(saida)


# página e título do começo da liga: (página, título, procurar depois da linha)
_PAGINAS: dict[str, tuple[str, str, int]] = {
    "1975/76": ("stmaarten76", r"NB: first official league championship;", 8),
    "2016/17": ("stmaarten2017", r"SMSA Senior League", 14),
    "2018/19": ("stmaarten2019", r"SXMFF League", 14),
    "2020/21": ("stmaarten2021", r"SXMFF League", 18),
    "2021/22": ("stmaarten2022", r"SXMFF League", 18),
    "2022/23": ("stmaarten2023", r"SXMFF League", 20),
    "2023/24": ("stmaarten2024", r"SXMFF League", 16),
    "2024/25": ("stmaarten2025", r"Sint Maarten Premier League", 14),
    "2025/26": ("stmaarten2026", r"Table \(Apr 14\):", 14),   # (o título da liga, logo acima, virava o grupo da tabela)
}
# só a tabela (a página não tem os jogos)
_SO_TABELA = {"2025/26"}
# a página tem só parte dos jogos
_INCOMPLETAS = {
    "1975/76": "a página tem só os 3 jogos de uma rodada (24 e 25 de janeiro de 1976) e as tabelas só com os pontos",
    "2018/19": ("a página tem só parte dos jogos da fase regular (\"Available results and fixtures\", muitos só com o "
                "vencedor) e o playoff"),
    "2022/23": ("a página tem só as rodadas 1 a 9 (parte só com o vencedor) e uma tabela de 11 de fevereiro; as rodadas 10 "
                "a 12 vêm sem resultado"),
}
_SO_CAMPEAO = "só o campeão (lista da RSSSF, stmaartenchamp.html): a RSSSF não tem os jogos desta temporada"


def _nome(t) -> str:
    return f"Campeonato de Sint Maarten {t}"


def _anos(t: str) -> tuple[int, int]:
    a0 = int(t[:4])
    a1 = int(t[:2] + t[-2:]) if re.match(r"^\d{4}/\d{2}$", t) else a0
    return a0, (a1 + 100 if a1 < a0 else a1)


EDICOES: list[Edicao] = []

for _t, _c in list(lista()) + [("2001", "")]:
    _a0, _a1 = _anos(_t)
    _sc = ""
    if _t == "2001":
        _sc = ("campeão desconhecido (lista da RSSSF: \"not known\"); a SMSF League foi disputada (a página traz os 7 "
               "participantes)")
    if _t not in _PAGINAS:
        EDICOES.append(_e(_t, _a0, _a1, [], _nome(_t), obs=_SO_CAMPEAO, sem_campeao=_sc))
        continue
    _pg, _rx, _dep = _PAGINAS[_t]
    _ini = _linha(_pg, _rx, _dep)
    _tr = [(_pg, _ini, _fim(_pg, _ini))]
    if _t in _SO_TABELA:
        EDICOES.append(_e(_t, _a0, _a1, [], _nome(_t), tabelas=_tr, sem_campeao=_sc,
                          obs="só as tabelas: a página da RSSSF não tem os jogos"))
    else:
        EDICOES.append(_e(_t, _a0, _a1, _tr, _nome(_t), sem_campeao=_sc, incompleta=_INCOMPLETAS.get(_t, "")))

EDICOES.sort(key=lambda x: (x.ano_inicio, x.ano_fim))
_POR = {x.temporada: x for x in EDICOES}

_POR["2001"].obs = ("só os participantes (a página da temporada, stmaarten01, traz os 7 clubes da SMSF League: Victory Boys, "
                    "United Warlords, Liberation Stars, Haitian United, Lucian United, Rebels e Organized Youth); a tabela da "
                    "página é de um torneio misto Saint Martin/Sint Maarten e fica de fora")
_POR["2002"].obs = ("só o campeão (lista da RSSSF, com \"(?)\"; a página da temporada, stmaarten02, que nenhuma página liga, "
                    "traz o campeão e um jogo sem placar da \"Unity Champions League 2002\")")
_POR["2005"].obs = "só o campeão (lista da RSSSF, com \"(?)\"): a RSSSF não tem página desta temporada"
_POR["2005/06"].obs = ("só o campeão e o vice (a página da temporada, stmaarten06, traz só a final, C&D x NAGICO, empatada "
                       "sem placar e decidida nos pênaltis, 3-1)")
_POR["2006/07"].obs = ("só o campeão (a página da temporada, stmaarten07, traz só os 8 participantes: D&P Connection, "
                       "Haitian United, Jah Rebels, Liberation Stars, Lucian United, Organized Youth, United Warlords e "
                       "Victory Boys)")
_POR["2015"].obs = ("só o campeão (lista da RSSSF): a RSSSF não tem página desta temporada (a stmaarten2014 é um torneio de "
                    "empresas)")
