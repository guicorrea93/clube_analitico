"""Edições da 1ª divisão de Guadalupe (glp-1), uma por título, como na lista de campeões da RSSSF (tablesg/guadchamp.html).
Escopo aprovado pelo Guilherme em 23/12/2026 (opção A): a lista inteira, de 1937 a 2025/26, 86 títulos e 2 anos com o
campeão desconhecido (1945/46 e 1958/59), 88 edições:

- 1937 a 1943: os campeonatos antes e logo depois da fusão das ligas de Grande-Terre (1931) e de Basse-Terre (1933) na
  Fédération Sportive de Guadeloupe (1939); 1939 foi uma final (Racing Club bt AS Redoutable); 1941 foi o primeiro
  campeonato da ilha inteira (nota [*4] da lista);
- 1944/45: dois grupos e uma final ("Championship played by 12 teams (6 in 2 groups)"); 1945/46: só a lista (campeão
  desconhecido, o CS Moulien em 4º);
- 1946/47 a 2025/26: a liga única, Division d'Honneur e, de 2017/18 em diante, Régional 1 (4 pontos por vitória, 2 por
  empate e 1 por derrota nas páginas de 1987/88 em diante); 2020/21 a 2022/23 com grupos e playoff;
- 1996/97: a liga conjunta das Antilhas (6 clubes de Guadalupe e 6 da Martinica, tablesm/martinguad97.html); a lista dá
  como campeão o Etoile, o clube de Guadalupe mais bem colocado (3º; nota [*2]);
- 2019/20 e 2020/21: abandonados, com o campeão dado (AS Gosier);
- ficam de fora 1938 (não disputado), os campeões alternativos da Coupe D.O.M. (nota [*1]), a Ligue des Antilles de 2004 a
  2024, a Coupe de Guadeloupe, a Coupe de France (fase regional), as divisões de baixo (Promotion d'Honneur, Régional 2) e
  a 2ª divisão da liga conjunta de 1996/97.
"""
from __future__ import annotations

import re
import sys
from dataclasses import dataclass, field
from functools import lru_cache
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent.parent
SLUG = "glp-1"
PASTA_DADOS = RAIZ / "data" / "coleta" / SLUG
PACOTE = PASTA_DADOS / "pacote"
RELATORIO = RAIZ / "docs" / "coleta" / f"{SLUG}.md"

FIM_PADRAO = (r"^(list of champions|list of cup winners|About this document|\d{4}(/\d{2,4})?( \(.*\))?$)")

# pontuações conferidas nas tabelas: (vitória, empate, derrota)
SISTEMAS = [(4, 2, 1), (3, 2, 1), (3, 1, 0), (2, 1, 0)]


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
    pontos_dados: tuple[int, int, int] | None = None   # pontuação dita na página, quando a tabela não deixa conferir

    @property
    def pontos(self) -> tuple[int, int, int] | None:
        """(vitória, empate, derrota) pela própria tabela publicada (o sistema que fecha com mais linhas); sem tabela que
        deixe conferir, o que a página diz ("[4-2-1 point system]"); sem nada, None (a pontuação não é conhecida)."""
        return self.pontos_dados or _pts(tuple(self.trechos or self.tabelas))

    @property
    def pontos_vitoria(self) -> int | None:
        return self.pontos[0] if self.pontos else None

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
def _pts(trechos: tuple) -> tuple[int, int, int] | None:
    r = _rsssf()
    conta = {s: 0 for s in SISTEMAS}
    diz = None
    for pagina, ini, fim in trechos:
        for l in _texto(pagina)[ini:fim]:
            if re.search(r"4-2-1 point system|4/win, 2/draw, 1/loss", l):
                diz = (4, 2, 1)
            t = r.linha_tabela(l)
            if t and t["v"] + t["e"] + t["d"] > 0 and t.get("pts") is not None:
                for s in SISTEMAS:
                    conta[s] += t["pts"] == s[0] * t["v"] + s[1] * t["e"] + s[2] * t["d"]
    melhor = max(SISTEMAS, key=lambda s: conta[s])
    return melhor if conta[melhor] else diz


def _linha(pagina: str, rx: str, depois: int = 0) -> int:
    ls = _texto(pagina)
    for i in range(depois, len(ls)):
        if re.fullmatch(rx, ls[i].strip(), re.I):
            return i
    raise ValueError(f"{pagina}: título {rx!r} não achado")


# fim da 1ª divisão: as copas, as divisões de baixo, os artilheiros, a Ligue des Antilles, a Martinica (páginas frant)
FIM_GLP = (r"^(Cup Final.*|Cup Tournaments.*|Cups \d.*|Coupe de .*|Second Level.*|Third Level.*|Promotion d.Honneur.*|"
           r"R[ée]gional 2.*|Top ?[Ss]corers:?|Ligue des Antilles.*|Martinique.*|Saint-Barth.*|Saint-Martin.*|"
           r"Guadeloupe \(Stands for.*|CUP:|list of champions.*|About this document|\d{4}(/\d{2,4})?( \(.*\))?\.)\s*$")


def _fim(pagina: str, ini: int, rx: str = FIM_GLP) -> int:
    ls = _texto(pagina)
    return next((i for i in range(ini + 3, len(ls)) if re.match(rx, ls[i].strip())), len(ls))


def _frant(pagina: str) -> int:
    """Começo da seção de Guadalupe numa página frantAAAA.html: a linha "Guadeloupe" seguida do índice (o título da 1ª
    divisão, "Division d'Honneur 2009/10" ou "Régional 1 2017/18"); o campeonato começa no título repetido depois do índice."""
    ls = _texto(pagina)
    titulo = r"(Division d'Honneur|R[ée]gional 1) \d{4}/\d{2}"
    for i, l in enumerate(ls):
        if l.strip() == "Guadeloupe" and any(re.fullmatch(titulo, x.strip()) for x in ls[i + 1:i + 8]):
            k = next(k for k in range(i + 1, i + 8) if re.fullmatch(titulo, ls[k].strip()))
            return _linha(pagina, titulo, k + 1)
    raise ValueError(f"{pagina}: seção de Guadalupe não achada")


@lru_cache(maxsize=None)
def lista() -> tuple[tuple[str, str, str], ...]:
    """guadchamp.html: (temporada, campeão, vice). "unknown": campeão "?"; "not played" (1938) fica fora; a final de 1939
    ("bt") e a de 1944/45 ("6-3") dão o vice; as notas [*3] e [*4] dão o vice de 1993/94 e de 1941."""
    saida = []
    for l in _texto("guadchamp"):
        s = l.strip()
        if s.startswith("[*1]"):
            break
        m = re.match(r"^(\d{4}(?:/\d{2})?)\s+(\S.*?)\s*$", s)
        if not m:
            continue
        t_, resto = m.groups()
        if re.match(r"^not played", resto):
            continue
        if re.match(r"^unknown", resto):
            saida.append((t_, "?", ""))
            continue
        corpo = re.sub(r"\[\*\d\]|\[unbeaten\]", " ", resto).strip()
        mm = re.match(r"^(\S.*?)\s+(?:bt|\d{1,2}-\d{1,2})\s+(\S.*)$", corpo)
        camp, vice = (mm.group(1), mm.group(2)) if mm else (corpo, "")
        saida.append((t_, camp.strip(), vice.strip()))
    notas = {"1993/94": "Arsenal (Petit-Bourg)", "1941": "AS Redoutable"}   # [*3] e [*4]
    return tuple((t, c, v or notas.get(t, "")) for t, c, v in saida)


def _pagina(t: str, a0: int, a1: int) -> tuple[str, int, int] | None:
    """(página, início, fim) da 1ª divisão na temporada; None: só o campeão."""
    if t == "1996/97":
        ini = _linha("martinguad97", r"Antilles \(combined first level of Guadeloupe and Martinique\)")
        return ("martinguad97", ini, _fim("martinguad97", ini))
    if 1999 <= a0 <= 2008:
        pg = f"guad{a1 % 100:02d}"
        return (pg, 9, _fim(pg, 9))
    if a0 >= 2009:
        pg = f"frant{a1}"
        ini = _frant(pg)
        return (pg, ini, _fim(pg, ini))
    return None


# páginas antigas da temporada (tablesg/guadAA.html): os jogos (1944/45 e 1953/54) ou a tabela só com jogos e pontos
_ANTIGAS = {"1944/45": "guad45", "1953/54": "guad54", "1987/88": "guad88", "1988/89": "guad89"}
# só a tabela (só jogos e pontos)
_SO_TABELA = {"1987/88", "1988/89"}
# a página tem só parte dos jogos
_INCOMPLETAS = {
    "1944/45": "a página tem só a final entre os vencedores dos dois grupos (CS Moulien 6-3 Racing Club)",
    "1953/54": "a página tem só os 14 jogos do campeão, o Arsenal, e o topo da tabela",
    "1996/97": "a página não tem as rodadas 1, 7 e 13 e seis jogos adiados da liga conjunta das Antilhas",
    "2000/01": "a página não tem parte dos jogos (\"missing\", \"ppd\" e \"-\")",
    "2002/03": "a página não tem parte dos jogos (adiados e cancelados na greve dos funcionários municipais); os \"drw\" "
               "(empate) e os \"bt\"/\"lt\" (vitória) entram sem placar",
    "2019/20": "a página tem só a tabela da parada (\"Table at abandonment\")",
    "2020/21": "a página tem só as tabelas dos dois grupos e as do playoff do título e do rebaixamento, na parada",
    "2021/22": "a página tem só as tabelas dos dois grupos e os jogos do playoff",
}
# páginas só de tabela (frant 2019/20, 2020/21, 2024/25 e 2025/26): sem jogos
_SO_TABELA_FRANT = {"2019/20", "2020/21", "2024/25", "2025/26"}
_SO_CAMPEAO = "só o campeão (lista da RSSSF, guadchamp.html): a RSSSF não tem os jogos desta temporada"
_SO_PODIO = "só o campeão e o vice (lista da RSSSF, guadchamp.html): a RSSSF não tem os jogos desta temporada"
# páginas que só dizem o campeão (e às vezes algumas posições, que entram em importar.TOPO)
_SO_NOTA = {
    "1946/47": "só o campeão: a página (guad47) tem só o 1º (CS Moulien, 14 jogos, 11 vitórias e 3 empates, 25 pontos) e o "
               "5º (Juventus)",
    "1949/50": "só o campeão: a página (guad50) diz só o campeão",
    "1951/52": "só o campeão: a página (guad52) tem só os participantes e o campeão",
    "1952/53": "só o campeão: a página (guad53) tem só o 1º, o 2º, o 7º e o 8º da tabela final, sem números",
    "1954/55": "só o campeão: a página (guad55) diz só o campeão e que o Juventus foi o 3º",
    "1955/56": "só o campeão: a página (guad56) tem só os dois primeiros, sem números",
    "1956/57": "só o campeão: a página (guad57) tem só os dois primeiros, sem números",
    "1957/58": "só o campeão: a página (guad58) diz só o campeão",
    "1959/60": "só o campeão: a página (guad60) diz só o campeão",
    "1960/61": "só o campeão: a página (guad61) diz só o campeão",
    "1991/92": "só o campeão: a página (guad92) tem só o topo de uma tabela antes da última rodada",
}
_ETOILE = ("só o campeão: a página do Etoile de Morne-à-l'Eau (guadetoile, \"1966-81 (various data)\") dá o campeão e "
           "algumas posições, sem os jogos")


def _nome(t) -> str:
    return f"Campeonato Guadalupense {t}"


EDICOES: list[Edicao] = []

for _t, _c, _v in lista():
    _a0 = int(_t[:4])
    _a1 = int(_t[:2] + _t[-2:]) if re.match(r"^\d{4}/\d{2}$", _t) else _a0
    _a1 = _a1 + 100 if _a1 < _a0 else _a1
    _sc = ("campeão desconhecido (lista da RSSSF: \"unknown\")" if _c == "?" else "")
    _pg = _pagina(_t, _a0, _a1)
    if _t in _ANTIGAS:
        _p = _ANTIGAS[_t]
        _pg = (_p, 9, _fim(_p, 9))
    if _pg is None:
        _obs = _SO_NOTA.get(_t) or (_ETOILE if 1966 <= _a0 <= 1980 and _t != "1976/77" else (_SO_PODIO if _v else _SO_CAMPEAO))
        EDICOES.append(_e(_t, _a0, _a1, [], _nome(_t), obs=_obs, sem_campeao=_sc))
        continue
    if _t in _SO_TABELA or _t in _SO_TABELA_FRANT:
        EDICOES.append(_e(_t, _a0, _a1, [], _nome(_t), tabelas=[_pg], sem_campeao=_sc,
                          obs="só a tabela: a página da RSSSF não tem os jogos",
                          incompleta=_INCOMPLETAS.get(_t, "") if _t in ("2019/20", "2020/21") else ""))
    else:
        EDICOES.append(_e(_t, _a0, _a1, [_pg], _nome(_t), sem_campeao=_sc, incompleta=_INCOMPLETAS.get(_t, "")))

_POR = {x.temporada: x for x in EDICOES}

# pontuação dita na página quando a tabela não deixa conferir (tabela só com jogos e pontos)
for _t in ("1987/88", "1988/89"):
    _POR[_t].pontos_dados = (4, 2, 1)
# 1946/47: a linha do campeão ("1.CS Moulien  14  11  3  0  25") fecha com 2 pontos por vitória e 1 por empate
_POR["1946/47"].pontos_dados = (2, 1, 0)
# 1996/97: a tabela da liga conjunta só dá os pontos; 72 pontos do Club Franciscain em 22 jogos só fecham com 4 por vitória
# (com 3, no máximo 66), como nas outras páginas de Guadalupe ("[4-2-1 point system]", 1987/88 em diante)
_POR["1996/97"].pontos_dados = (4, 2, 1)
# 1945/46: a lista dá só "unknown [CS Moulien finished 4th]"; sem página da temporada, a observação diz só isso (GLP1-007)
_POR["1945/46"].obs = ""
_POR["1945/46"].sem_campeao = ("campeão desconhecido (lista da RSSSF: \"unknown [CS Moulien finished 4th]\"); o CS Moulien foi o "
                               "4º (lista da RSSSF)")
# 2024/25: o US Cambrefort foi excluído ("-.US Cambrefort excluded", sem números) e fica fora da classificação (GLP1-006)
_POR["2024/25"].obs = ("só a tabela: a página da RSSSF não tem os jogos; o US Cambrefort foi excluído (\"excluded\"; a página "
                       "não dá os números) e fica fora da classificação")
