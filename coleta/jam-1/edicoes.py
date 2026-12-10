"""Edições da 1ª divisão da Jamaica (jam-1): a National League, hoje Jamaica Premier League, como na lista de campeões da
RSSSF (tablesj/jamchamp.html, 50 títulos de 1973/74 a 2025/26). Escopo decidido em 02/12/2026 (ok do Guilherme):

- uma edição por temporada da lista ("1973/74"... "2021", "2022", "2022/23"...); 1978/79 e 2019/20 (abandonadas) entram sem
  campeão; 1981/82 e 2020/21 (sem campeonato) não têm edição;
- o All-Island Football Championship (1933/34 e 1951/52, duas finais avulsas) fica fora.

Fontes: a página da temporada da RSSSF (casada pelo título, "Jamaica 1999/2000"). Até 1996/97 as páginas misturam a liga
de Kingston (KSAFA) e trazem da National League no máximo a final: entram só as finais (FINAIS); os anos sem final na
página ficam só com o campeão e o vice. Atenção: a página jam83 traz a temporada que as fontes atuais chamam de 1983/84
(e a jam82 a de 1982/83), como a nota da lista de campeões. De 1997/98 em diante, o trecho da 1ª divisão vai do título
("Craven "A" National Premier League", "Jamaica Premier League"...) até as copas ou a 2ª divisão.
"""
from __future__ import annotations

import re
import sys
from dataclasses import dataclass, field
from functools import lru_cache
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent.parent
SLUG = "jam-1"
PASTA_DADOS = RAIZ / "data" / "coleta" / SLUG
PACOTE = PASTA_DADOS / "pacote"
RELATORIO = RAIZ / "docs" / "coleta" / f"{SLUG}.md"

FIM_PADRAO = (r"^\"?(Jackie Bell|FA Cup|Jamaica Cups?\b|Cup Tournaments|Cup Competitions|Jamaica Football Federation Cup|"
              r"National Federation Cup|\"?(Jamaica )?National Building Society|JNBS|Second Level|National A League|"
              r"Super Leagues|Kingston \(KSAFA\)|KSAFA Major|Parish Cups?|Promotion Playoffs?|NPL Promotion Playoff|JFF Playoff|"
              r"Popeyes Challenge Cup|Presidents? Cup|Kingston & St Andrew|Tier Two|Tier II$|Second Tier|list of champions|About this document)")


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

    @property
    def pontos_vitoria(self) -> int:
        """Pela própria tabela publicada (2 ou 3 por vitória: o que fecha com mais linhas); sem tabela, 3 a partir de 1995."""
        return _pv(self.temporada, tuple(self.trechos or self.tabelas), self.ano_inicio)

    @property
    def sem_jogos(self) -> bool:
        return not self.trechos and self.wiki is None and self.espn is None and self.ogol is None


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
            if t and t["v"] + t["e"] > 0:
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


def _fim(pagina: str, ini: int, rx: str = FIM_PADRAO) -> int:
    ls = _texto(pagina)
    return next((i for i in range(ini + 3, len(ls)) if re.match(rx, ls[i].strip(), re.I)), len(ls))


def _tem_jogos(pagina: str, ini: int, fim: int) -> bool:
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


@lru_cache(maxsize=None)
def lista() -> tuple[tuple[str, str, str], ...]:
    """jamchamp.html, só a National League: (temporada, campeão, vice). Temporada abandonada: campeão vazio; "no competition"
    e "not held" ficam fora."""
    saida, dentro = [], False
    for l in _texto("jamchamp"):
        s = l.strip()
        if s == "National League":
            dentro = True
            continue
        if not dentro:
            continue
        if s.startswith(("[*]", "NB:", "Number of")):
            break
        m = re.match(r"^\s*(?:\d+|-)\s+(\d{4}(?:/\d{2})?)\s+(\S.*?)\s*$", l)
        if not m:
            continue
        t_, resto = m.groups()
        if re.match(r"^(no competition|not held)", resto):
            continue
        if resto.startswith("abandoned"):
            saida.append((t_, "", ""))
            continue
        corpo = re.sub(r"\s*\[.*$", "", resto)
        mm = re.match(r"^(\S.*?)(?:\s+(?:\d{1,2}-\d{1,2}(?: agg)?\s+)+|\s{2,})(\S.*)$", corpo)
        camp, vice = (mm.group(1), mm.group(2)) if mm else (corpo, "")
        tira = lambda x: re.sub(r"\s*\([^)]*\)\s*$", "", x).strip()
        saida.append((t_, tira(camp), tira(vice)))
    return tuple(saida)


@lru_cache(maxsize=None)
def paginas_por_temporada() -> dict[str, str]:
    """Título da página ("Jamaica 1999/2000", "Jamaica 2021") -> arquivo, com a temporada no formato da lista ("1999/00")."""
    saida = {}
    for p in sorted((PASTA_DADOS / "rsssf").glob("jam*.html")):
        if p.stem == "jamchamp":
            continue
        tit = next((l.strip() for l in _texto(p.stem) if l.strip()), "")
        m = re.match(r"^Jamaica (\d{4})(?:/(\d{2,4}))?\s*$", tit)
        if m:
            saida[f"{m.group(1)}/{m.group(2)[-2:]}" if m.group(2) else m.group(1)] = p.stem
    return saida


# temporadas até 1996/97: só a final (e as semifinais) da National League, quando a página tem; (página, título do começo,
# título do fim). A jam83 traz a temporada de 1983/84 (nota da lista de campeões).
FINAIS = {
    "1973/74": ("jam74", r"Craven A National League", r"1970/71"),
    "1974/75": ("jam75", r"Craven A National League", r"NB: Reno lost 0-8.*"),
    "1976/77": ("jam77", r"Championship Final \[May 15\]", r"KSAFA Major League 1976/77"),
    "1983/84": ("jam83", r"Semifinals", r"NB: this season is considered 1982/83.*"),
    "1984/85": ("jam85", r"Championship Final", r"1982/83"),
    "1996/97": ("jam97", r"Championship Playoffs", r"\"National Building Society Federation Cup\""),
}

_TITULO = (r"(Craven \"?A\"? |Wray & Nephew |Digicel |Red Stripe )?(National Premier League|Jamaica Premier League)"
           r"( \d{4}(/\d{2,4})?)?")


def _trecho(pg: str) -> tuple[int, int]:
    """Da 1ª divisão na página: o último título da liga antes do primeiro jogo (os de cima são o índice) até o fim padrão."""
    ls = _texto(pg)
    r = _rsssf()
    jogo = next((k for k, l in enumerate(ls) if r._jogo(l) or r.linha_tabela(l)), len(ls))
    tits = [k for k in range(jogo) if re.fullmatch(_TITULO, ls[k].strip())]
    i = tits[-1] if tits else 0
    return i, _fim(pg, i)


EDICOES: list[Edicao] = []

for _t, _c, _v in lista():
    _a0 = int(_t[:4])
    _a1 = _a0 + 1 if "/" in _t else _a0
    _nome = f"National League {_t}" if _a0 < 1997 else f"National Premier League {_t}" if _a0 < 2022 else f"Jamaica Premier League {_t}"
    _sc = "temporada abandonada, sem título" + (" (pandemia de covid-19); a classificação é a tabela do momento" if _a0 == 2019 else "") if not _c else ""
    if _t in FINAIS:
        _pg, _de, _ate = FINAIS[_t]
        _i = _linha(_pg, _de)
        EDICOES.append(_e(_t, _a0, _a1, [(_pg, _i, _linha(_pg, _ate, _i + 1))], _nome,
                          incompleta="só a final (e as semifinais, quando há) da National League: a página não tem a fase "
                                     "anterior"))
        continue
    _pg = paginas_por_temporada().get(_t)
    if _a0 < 1997 or not _pg:
        EDICOES.append(_e(_t, _a0, _a1, [], _nome, sem_campeao=_sc,
                          obs="sem a fase de liga na página da RSSSF: só o campeão e o vice da lista"))
        continue
    _i, _f = _trecho(_pg)
    EDICOES.append(_da_pagina(_t, _a0, _a1, _pg, _i, _f, _nome, sem_campeao=_sc))


# 1997/98 (JAM1-003): a página só tem parte dos resultados ("Table [only points totals of top-4 confirmed]", só os pontos):
# a classificação é a tabela publicada, com o campeão, o vice e os semifinalistas no topo (D-02)
_e98 = next(x for x in EDICOES if x.temporada == "1997/98")
_e98.incompleta = "a página só tem parte dos resultados da fase de liga; a tabela publicada só traz os pontos"
# (JAM1-004) a página abre com a tabela e o playoff (abril e maio de 1998), depois "Available results:" (a liga, outubro a
# abril), e repete a tabela e o playoff no fim: dois trechos (cada um com o seu ano das datas), sem a repetição
_i98 = _e98.trechos[0][1]
_r98 = _linha("jam98", r"Available results:?", _i98)
_e98.trechos = [("jam98", _i98, _r98), ("jam98", _r98, _linha("jam98", r"Table \[only points.*", _r98))]

# 2011/12 (JAM1-009): a página da RSSSF (jam2012) só tem as tabelas; os jogos vêm do calendário do ogol (edição 52890, 198
# da fase regular e 30 do "POff": o grupo do título e o do rebaixamento, pela marca de cada clube na tabela da fase regular).
# O ogol não traz as finais de turno (fora da tabela)
_e12 = next(x for x in EDICOES if x.temporada == "2011/12")
_e12.ogol = 52890
_e12.obs = "jogos do ogol (a página da RSSSF só tem as tabelas); sem as finais de turno, que o ogol não traz"
