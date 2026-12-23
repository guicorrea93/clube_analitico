"""Edições da 1ª divisão de Bonaire (bon-1), uma por título, como na lista de campeões da RSSSF (tablesb/bonairechamp.html).
Escopo aprovado pelo Guilherme em 23/12/2026 (opção A): os 51 títulos oficiais da liga da B.V.B. (Bonairiaanse Voetbal Bond,
fundada em 31/05/1960; F.F.B., Federashon di Futbòl Bonairiano, desde 1988), de 1960/61 a 2024/25, e o campeonato de
2019/20, abandonado sem campeão (pandemia de covid-19): 52 edições.

- 1960/61 a 1966: só o campeão (a RSSSF não tem os jogos);
- 1967 a 2010: a liga de Bonaire numa seção das páginas das Antilhas Holandesas (tablesn/nedantAA.html, "Bonaire
  <temporada>"; aruba67 e aruba68 também são páginas das Antilhas); lê-se só essa seção (Curaçao, Aruba e a Kopa Antiano
  ficam de fora);
- 2013 a 2024/25: uma página por temporada (tablesb/bonaireAAAA.html), a seção "Kampionato";
- ficam de fora os três torneios de transição que a lista não conta como título (2000/01, 2002/03 e 2005/06), os anos sem
  liga (1964/65, 1966/67, 1973/74, 1982 e 2011), a 2025/26 (suspensa em junho de 2026, sem campeão), a liga dissidente da
  FDF de 2008 (a Pre-Temporada e a Kompetensia di Liga Semi-Prof), as copas (Kopa MCB, Kopa FFB/FFB Cup, Super Cup, Day
  Cup, Torneo 60 Aña), a Kopa Antiano e as divisões de baixo (A-Klasse e B-Klasse dos anos 60).
"""
from __future__ import annotations

import re
import sys
from dataclasses import dataclass, field
from functools import lru_cache
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent.parent
SLUG = "bon-1"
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


# fim da 1ª divisão na seção: o título da competição seguinte (as divisões de baixo, as copas, a próxima ilha da página das
# Antilhas, a navegação do fim da página)
FIM_BON = (r"^(A-Klasse|B-Klasse|Second Level.*|Second level.*|Youth Championship.*|Super Cup.*|Bonaire Super Cup.*|"
           r"Bonaire Day Cup.*|Kopa .*|FFB Cup.*|Torneo .*|Amstel Cup.*|Governors Cup.*|Cup Tournaments.*|"
           r"(Curacao|Bonaire) Cup Tournaments|Cura[çc]ao( .*)?|Aruba \d{4}.*|Bonaire \d{4}.*|"
           r"list of champions.*|About this document|\d{4}(/\d{2,4})?( \(.*\))?)\s*$")


def _fim(pagina: str, ini: int, rx: str = FIM_BON) -> int:
    ls = _texto(pagina)
    return next((i for i in range(ini + 3, len(ls)) if re.match(rx, ls[i].strip())), len(ls))


# títulos que a lista não conta (torneios de transição, NB da lista) e que ficam fora do escopo A
NAO_OFICIAIS = {"2000/01", "2002/03", "2005/06"}


@lru_cache(maxsize=None)
def lista() -> tuple[tuple[str, str, str], ...]:
    """bonairechamp.html: (temporada, campeão, vice) dos títulos da B.V.B./F.F.B. Abandonado (2019/20): campeão vazio; "not
    held" e a 2025/26 (em branco) ficam fora; os três torneios de transição (NAO_OFICIAIS) ficam fora; o placar das finais
    ("2-0 3-0", "4-1agg") e a nota da prorrogação ("[aet, 5-4 pen]") saem do vice."""
    saida, dentro, vistos = [], False, set()
    for l in _texto("bonairechamp"):
        s = l.strip()
        if s.startswith("Season") and "Champions" in s:
            dentro = True
            continue
        if not dentro:
            continue
        if s.startswith("[*]"):
            break
        m = re.match(r"^(\d{4}(?:[/-]\d{2})?)\s+(\S.*?)\s*$", s)
        if not m:
            continue
        t_, resto = m.groups()
        if t_ in vistos or re.match(r"^not held", resto) or t_ in NAO_OFICIAIS:
            continue
        vistos.add(t_)
        if re.match(r"^abandoned", resto):
            saida.append((t_, "", ""))
            continue
        corpo = re.sub(r"\[\*\d?\]|\[aet[^\]]*\]", " ", resto).strip()
        mm = re.match(r"^(\S.*?)(?:\s+(?:(?:\d{1,2}-\d{1,2}(?:agg)?|w/o|abd)\s+)+|\s{2,})(\S.*)$", corpo)
        camp, vice = (mm.group(1), mm.group(2)) if mm else (corpo, "")
        saida.append((t_, camp.strip(), vice.strip()))
    return tuple(saida)


# página e título do começo da 1ª divisão: (página, título, procurar depois da linha)
_PAGINAS: dict[str, tuple[str, str, int]] = {
    "1967/68": ("aruba67", r"Bonaire 1967/68", 20), "1968/69": ("aruba68", r"Bonaire 1968/69", 20),
    "1973": ("nedant73", r"Bonaire 1973", 20), "1974/75": ("nedant75", r"Bonaire 1974/75", 20),
    "1976": ("nedant76", r"Bonaire 1976", 20), "1977": ("nedant77", r"Bonaire 1977", 40),
    "1983": ("nedant83", r"Bonaire 1983", 22), "1988": ("nedant88", r"Bonaire 1988", 20),
    "1997": ("nedant97", r"Bonaire Championship", 0), "1999/00": ("nedant00", r"Bonaire Championship 2000", 0),
    "2001/02": ("nedant02", r"Bonaire 2002", 0), "2003/04": ("nedant04", r"Bonaire 2003/04", 20),
    "2004/05": ("nedant05", r"Bonaire 2005", 20), "2006/07": ("nedant07", r"Bonaire 2006/07", 20),
    # 2007/08: só o campeonato da FFB (a liga unificada vem dentro dele); a Pre-Temporada e a liga da FDF, antes, ficam fora
    "2007/08": ("nedant08", r"FFB championship", 420),
    "2009": ("nedant09", r"Bonaire 2009", 20), "2010": ("nedant2010", r"Bonaire 2010", 20),
}
# 2013 em diante: bonaireAAAA.html (o rótulo do arquivo não é o da temporada); o título "Kampionato" repete o do índice do
# começo da página (procurar depois dele)
for _t, _pg in (("2013", "bonaire2013"), ("2014", "bonaire2014"), ("2015/16", "bonaire2015"), ("2016/17", "bonaire2017"),
                ("2017/18", "bonaire2018"), ("2018/19", "bonaire2019"), ("2019/20", "bonaire2020"), ("2021", "bonaire2021"),
                ("2022", "bonaire2022"), ("2023/24", "bonaire2023"), ("2024/25", "bonaire2024")):
    _PAGINAS[_t] = (_pg, r"Kampionato( \d{4}(/\d{2})?)?", 13)

# só a tabela (a página não tem os jogos)
_SO_TABELA = {"1967/68", "1973", "1974/75", "1999/00"}
# a página tem só parte dos jogos
_INCOMPLETAS = {
    "1976": "a página tem só o 1º jogo do campeonato e os dois jogos da decisão do título (\"Championship Playoff\")",
    "1977": "a página tem só duas tabelas da fase regular (sem os gols), os jogos da última rodada e os da decisão do título",
    "1983": "a página tem só uma tabela da fase regular do meio do campeonato (5 de outubro) e os dois jogos da final",
    "1988": "a página tem só as tabelas (fase regular e desempate do 2º lugar) e a final, sem placar",
    "1997": "a página tem só a final",
    "2001/02": "a página tem só uma tabela da fase regular do meio do campeonato (20 de agosto), o playoff e a final",
    "2004/05": "a página tem só parte dos jogos da fase regular e do playoff (\"Known Results\"), as tabelas e a final",
}
_SO_CAMPEAO = "só o campeão (lista da RSSSF, bonairechamp.html): a RSSSF não tem os jogos desta temporada"
_SO_PODIO = "só o campeão e o vice (lista da RSSSF, bonairechamp.html): a RSSSF não tem os jogos desta temporada"


def _nome(t) -> str:
    return f"Campeonato Bonairiano {t}"


EDICOES: list[Edicao] = []

for _t, _c, _v in lista():
    _a0 = int(_t[:4])
    _a1 = int(_t[:2] + _t[-2:]) if re.match(r"^\d{4}/\d{2}$", _t) else _a0
    _a1 = _a1 + 100 if _a1 < _a0 else _a1
    _sc = "campeonato abandonado (lista da RSSSF: \"abandoned\"), sem título" if not _c else ""
    if _t not in _PAGINAS:
        EDICOES.append(_e(_t, _a0, _a1, [], _nome(_t), obs=_SO_PODIO if _v else _SO_CAMPEAO, sem_campeao=_sc))
        continue
    _pg, _rx, _dep = _PAGINAS[_t]
    _ini = _linha(_pg, _rx, _dep)
    _f = _fim(_pg, _ini)
    _tr = [(_pg, _ini, _f)]
    if _t in _SO_TABELA:
        EDICOES.append(_e(_t, _a0, _a1, [], _nome(_t), tabelas=_tr, sem_campeao=_sc,
                          obs="só a tabela: a página da RSSSF não tem os jogos"))
    else:
        EDICOES.append(_e(_t, _a0, _a1, _tr, _nome(_t), sem_campeao=_sc, incompleta=_INCOMPLETAS.get(_t, "")))

_POR = {x.temporada: x for x in EDICOES}

_POR["2019/20"].sem_campeao = ("campeonato abandonado (pandemia de covid-19; lista da RSSSF: \"abandoned\"), sem título; a "
                               "classificação é a tabela da página no momento da parada")

# fases da edição (antes das gerais do ler_rsssf)
# 1976: a decisão do título entre os dois empatados em 1º ("Championship Playoff", ida e volta)
_POR["1976"].fases = [(r"^Championship Playoff$", "Desempate do título")]
# 1977: três triangulares de decisão entre os três primeiros (o 1º e o 2º terminaram empatados)
# (os três em pontos corridos: "Fase final", a 1ª repetição e a 2ª, depois de dois triangulares só com empates)
_POR["1977"].fases = [(r"^Championship Playoff$", "Fase final"), (r"^Championship Playoff Replay$", "Fase final (repetição)"),
                      (r"^Championship Playoff Second Replay$", "Fase final (2ª repetição)")]
