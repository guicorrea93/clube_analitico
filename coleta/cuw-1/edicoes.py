"""Edições da 1ª divisão de Curaçao (cuw-1): o campeonato da federação da ilha (C.V.B., hoje F.F.K.), como na lista de campeões
da RSSSF (tablesc/curacaochamp.html, 92 títulos de 1921 a 2025/26). Escopo decidido em 02/12/2026 (ok do Guilherme):

- uma edição por temporada da lista ("1921", "1921/22", "1940-42", "2009/10"...); os torneios que começaram e não terminaram
  (1923/24, 1939, 1946 e 2023/24) entram sem campeão; os anos sem campeonato não têm edição;
- semiprofissional desde 1974 ("Sekshon Pagá", depois "Promé Divishon"): a mesma competição;
- ficam fora a Kopa Antiano (campeonato das Antilhas Holandesas, 1960-2010, torneio regional), a liga católica (K.S.C.,
  1939-1948) e a federação dissidente V.C.V.F. (1973).

Fontes: as páginas de temporada da RSSSF. Até 1959 e de 2011 em diante a página é só de Curaçao ("Curaçao 1922/23"); de
1960 a 2010 a página é das Antilhas Holandesas e a seção de Curaçao começa no título "Curaçao <temporada>" (o índice do alto
o repete numa linha com "|"). A seção vai até a próxima ilha, a Kopa Antiano ou a 2ª divisão; a repescagem contra clube da
2ª divisão ("Promotion/Relegation Playoff") sai do trecho. A edição entra só com as tabelas quando o trecho tem menos de 90%
dos jogos.
"""
from __future__ import annotations

import re
import sys
from dataclasses import dataclass, field
from functools import lru_cache
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent.parent
SLUG = "cuw-1"
PASTA_DADOS = RAIZ / "data" / "coleta" / SLUG
PACOTE = PASTA_DADOS / "pacote"
RELATORIO = RAIZ / "docs" / "coleta" / f"{SLUG}.md"

FIM_PADRAO = (r"^(Aruba( \d.*)?$|Bonaire( Championship)?( \d.*)?$|Kopa Antill?ano|Copa Antillano|Saba|Second Level|"
              r"Sekshon Amat[uù]r|Segundo Divishon|Terser Divishon|B[- ]Klasse|Sources?:|Amstel Cup|Governors Cup|"
              r"Netherlands Antilles Trophy|Heineken Cup|Super Kopa|Other Leagues|Bonaire friendlies|Cura[çc]aose Voetbal Vereniging|"
              r"Copa Amistad|Kopa Amstel|Tweede Klasse|Tweede Divisie|A-Klasse|Second Division|Kopa Fedeprof|Eerste Divisie Tournament|"
              r"Dutch Antilles Championship|list of|About this document)")

# repescagem contra clube da 2ª divisão no meio da seção (às vezes antes da fase final): sai do trecho até o próximo título
PR = r"^(Promotion/Relegation Playoff|Playoff against (Last|10th) Place)"
PROXIMO = (r"^((Second|Third) Stage|(Playoff |Buelta |Buèlta )?Kaya|Playoff di Bu|Kaya|Final( \[.*\])?$|Champions|Championship|Semifinals|"
           r"Bonaire|Aruba|Sekshon|Segundo|Terser|Sources?:|list of|About this document)")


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
    """curacaochamp.html, só a 1ª divisão (até "Number of Championships"): (temporada, campeão, vice). Torneio abandonado ou
    não terminado: campeão vazio; "not held" fica fora."""
    saida, dentro = [], False
    for l in _texto("curacaochamp"):
        s = l.strip()
        if s.startswith("Season") and "Champions" in s:
            dentro = True
            continue
        if not dentro:
            continue
        if s.startswith("Number of"):
            break
        m = re.match(r"^(\d{4}(?:[/-]\d{2})?)\s+(\S.*?)\s*$", l)
        if not m:
            continue
        t_, resto = m.groups()
        if re.match(r"^not held", resto):
            continue
        if re.match(r"^(competition abandoned|not finished)", resto):
            saida.append((t_, "", ""))
            continue
        corpo = re.sub(r"\s*\[.*$", "", resto).replace("´", "").strip()
        mm = re.match(r"^(\S.*?)(?:\s+(?:(?:\d{1,2}-\d{1,2}|w/o)\s+)+|\s{2,})(\S.*)$", corpo)
        camp, vice = (mm.group(1), mm.group(2)) if mm else (corpo, "")
        saida.append((t_, camp.strip(), vice.strip()))
    return tuple(saida)


_PAGINAS = sorted(p.stem for p in (PASTA_DADOS / "rsssf").glob("*.html") if "champ" not in p.stem and p.stem != "curacao2025")


_PRIMEIRA = r"(Kampionato Liga MCB - )?Prom[eé] Divishon|Sekshon Pag[aá]( \(.*\))?"


# títulos fora do padrão "Curaçao <temporada>": (página, título, qual ocorrência)
SECAO = {
    "1938": ("nedant38", r"Curaçao 1938/39", 0),            # o título de 1938 saiu em dezembro; a página chama a temporada 1938/39
    "1969/70": ("nedant70", r"Curaçao 1969/70 \(1969-71\)", 0),
    "1997": ("nedant97", r"Curaçao Championship", 0),
    "1998/99": ("nedant99", r"Curaçao Championship", 0),
    "2009/10": ("nedant2010", r"Curaçao 2009/10", -1),      # o primeiro está dentro da seção da Kopa Antiano 2010
}
_MAIOR = r"^(Aruba|Bonaire|Kop?a Anti|Copa Anti|Cura[çc]ao \d|Second Level)"


def _secao(t: str) -> tuple[str, int, int] | None:
    """Página e trecho da 1ª divisão de Curaçao da temporada t: o primeiro título "Curaçao <t>" depois do cabeçalho da página
    que não é item do índice (seguido de outro título de ilha) nem da 2ª divisão (depois de "Second Level"); sem ele, o
    título da própria página. Dentro da seção, o título da 1ª divisão repetido abaixo do índice (2007 em diante)."""
    if t in SECAO:
        pg, rx, qual = SECAO[t]
        ls = _texto(pg)
        i = [k for k, l in enumerate(ls) if re.fullmatch(rx, l.strip())][qual]
        return _ajusta(pg, i)
    alvo = re.escape(t)
    for pg in _PAGINAS:
        ls = _texto(pg)
        tits = [k for k, l in enumerate(ls) if re.fullmatch(rf"Cura[çc]ao {alvo}", l.strip())]
        if not tits:
            continue
        sl = next((k for k, l in enumerate(ls) if l.strip().startswith("Second Level")), len(ls))
        cands = [k for k in tits if 10 < k < sl and
                 not any(re.match(_MAIOR, ls[x].strip()) for x in range(k + 1, min(k + 4, len(ls))))]
        i = cands[0] if cands else tits[-1]
        return _ajusta(pg, i)
    return None


def _ajusta(pg: str, i: int) -> tuple[str, int, int]:
    ls = _texto(pg)
    r = _rsssf()
    jogo = next((k for k in range(i, len(ls)) if r._jogo(ls[k]) or r.linha_tabela(ls[k])), len(ls))
    sub = [k for k in range(i, jogo) if re.fullmatch(_PRIMEIRA, ls[k].strip())]
    i = sub[-1] if sub else i
    return pg, i, _fim(pg, i)


def _sem_repescagem(pg: str, ini: int, fim: int) -> list[tuple[str, int, int]]:
    """O trecho em pedaços, sem a repescagem contra a 2ª divisão (do título dela até o próximo título de fase)."""
    ls = _texto(pg)
    pedacos, a, k = [], ini, ini
    while k < fim:
        if re.match(PR, ls[k].strip()):
            pedacos.append((pg, a, k))
            b = next((x for x in range(k + 1, fim) if re.match(PROXIMO, ls[x].strip())), fim)
            a = k = b
            continue
        k += 1
    pedacos.append((pg, a, fim))
    return [p for p in pedacos if p[2] > p[1]]


EDICOES: list[Edicao] = []

for _t, _c, _v in lista():
    _a0 = int(_t[:4])
    _a1 = int(_t[:2] + _t[-2:]) if re.match(r"^\d{4}[/-]\d{2}$", _t) else _a0
    _a1 = _a1 + 100 if _a1 < _a0 else _a1
    _nome = f"Campeonato de Curaçao {_t}"
    _sc = "torneio não terminado (abandonado), sem campeão" if not _c else ""
    _s = _secao(_t)
    if not _s:
        EDICOES.append(_e(_t, _a0, _a1, [], _nome, sem_campeao=_sc, obs="sem página da RSSSF: só o campeão e o vice"))
        continue
    _pg, _i, _f = _s
    _tr = _sem_repescagem(_pg, _i, _f)
    _ed = _da_pagina(_t, _a0, _a1, _pg, _i, _f, _nome, sem_campeao=_sc)
    if _ed.trechos:
        _ed.trechos = _tr
    else:
        _ed.tabelas = _tr
    if len(_tr) > 1:
        _ed.obs = "; ".join(x for x in (_ed.obs, "a repescagem contra clube da 2ª divisão fica fora") if x)
    EDICOES.append(_ed)


# torneio em mata-mata sem tabela (1921): os jogos da página entram (a regra dos 90% só vale para liga com tabela)
for _x in EDICOES:
    if _x.tabelas and not _x.trechos:
        _ls = [l for pg, i, f in _x.tabelas for l in _texto(pg)[i:f]]
        if not any(_rsssf().linha_tabela(l) for l in _ls) and any(_rsssf()._jogo(l) for l in _ls):
            _x.trechos, _x.tabelas = _x.tabelas, []
            if _x.temporada == "1921":
                _x.obs = "torneio em mata-mata: os jogos da página"
            else:   # 1980, 1993, 1994: a tabela da página só tem jogos e pontos; entram os jogos da fase final
                _x.incompleta = "só os jogos da fase final: a tabela da fase regular na página só tem jogos e pontos"

# 2000: a página traz boa parte dos jogos sem placar ("Barber - SUBT", "ppd") e não traz os playoffs: jogos incompletos
_e00 = next(x for x in EDICOES if x.temporada == "2000")
_e00.incompleta = "a página traz boa parte dos jogos da fase regular sem placar e não traz os playoffs"
# 1997: da segunda fase a página só conhece os resultados do Jong Colombia
_e97 = next(x for x in EDICOES if x.temporada == "1997")
_e97.incompleta = "da segunda fase a página só conhece os resultados do Jong Colombia; da terceira, parte dos resultados sem placar"
