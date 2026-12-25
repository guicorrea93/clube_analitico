"""Edições da 1ª divisão de Martinica (mtq-1), uma por linha da lista de campeões da RSSSF (tablesm/martinchamp.html).
Escopo aprovado pelo Guilherme em 23/12/2026 (opção A): as 108 linhas da lista, de 1919 a 2025/26 (105 títulos, 1934
anulado e 1983 e 1986/87 com o campeão desconhecido), 108 edições:

- 1919 a 1922: só os clubes de Fort-de-France ("from 1919-1922, only clubs from Fort-de-France played");
- 1923 a 1933, 1939, 1940, 1944 e 1945: o título sai da final entre o campeão de Fort-de-France (Championnat de la Ville)
  e o do resto da ilha (Championnat de la Commune): a edição tem a final ("Martinique Final"); os resultados soltos dos
  dois campeonatos regionais ficam de fora (são a eliminatória de cada região); 1927: triangular final;
- 1934: anulado com o Intrépide na frente (sem campeão);
- 1935 a 1938: campeonato da ilha inteira, com 1ª e 2ª divisão; 1941 a 1943: liga ou grupos com final;
- 1946 a 1950/51: três grupos (Nord, Sud, Centre) e o "Championship play-off" dos campeões dos grupos;
- 1951/52 em diante: a Division d'Honneur em liga única (Régional 1 desde 2017/18); 1970/71, 1976/77 a 1979/80 e 2020/21
  a 2022/23 com grupos e fase final;
- 1996/97: a liga das Antilhas (6 clubes de Martinica e 6 de Guadalupe; martinguad97.html), que é o título da lista; a liga
  local de Martinica naquele ano foi a 2ª divisão (fica de fora);
- ficam de fora a Ligue des Antilles (2004-2024, martinguadchamp.html), as copas (Coupe de la Martinique, Coupe de France,
  Coupe La Protectrice, Trophée du Conseil Général), as divisões de baixo e as repescagens com elas.

Páginas: martinpre61.html (1919 a 1977/78, um bloco por ano), martinAA.html (1978/79 a 2008/09), martinguad97.html (1996/97)
e as seções de Martinica das páginas das Antilhas Francesas (tablesf/frantAAAA.html, 2009/10 a 2025/26).
"""
from __future__ import annotations

import re
import sys
from dataclasses import dataclass, field
from functools import lru_cache
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent.parent
SLUG = "mtq-1"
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
    so_extras: bool = False      # a edição só tem os jogos que entram à mão (explicacoes.EXTRAS: as finais Ville x Commune)

    @property
    def pontos(self) -> tuple[int, int, int]:
        """(vitória, empate, derrota), pela conta das tabelas da página; sem tabela, pelo sistema da época."""
        return _pts(self.temporada, tuple(self.trechos) + tuple(self.tabelas), self.ano_inicio)

    @property
    def pontos_vitoria(self) -> int:
        return self.pontos[0]

    @property
    def sem_jogos(self) -> bool:
        return not self.trechos and self.wiki is None and self.espn is None and not self.so_extras


def _e(temporada, ini, fim, trechos, nome, campeao="", obs="", **kw):
    return Edicao(temporada, ini, fim, trechos, nome, campeao, obs, **kw)


def _rsssf():
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "comum-concacaf"))
    import rsssf_concacaf
    return rsssf_concacaf


@lru_cache(maxsize=None)
def _texto(pagina: str) -> tuple[str, ...]:
    return tuple(l.replace("–", "-") for l in _rsssf().texto(PASTA_DADOS / "rsssf" / f"{pagina}.html"))


# sistemas de pontos que as páginas usam: 3-2-1 (1941 "3 points for win, 2 for draw, 1 for defeat"; 1991/92 e 1992/93;
# 2002/03 a 2008/09 "reverted to 3-2-1 points system"), 4-2-1 (1999/00 a 2001/02 "[4-2-1 point system]"; de 2009/10 em
# diante "the point system in Martinique is 4/win, 2/draw, 1/loss")
_SISTEMAS = [(3, 2, 1), (4, 2, 1), (3, 1, 0), (2, 1, 0)]


@lru_cache(maxsize=None)
def _pts(temporada: str, trechos: tuple, ano: int) -> tuple[int, int, int]:
    r = _rsssf()
    conta = {s: 0 for s in _SISTEMAS}
    for pagina, ini, fim in trechos:
        for l in _texto(pagina)[ini:fim]:
            t = r.linha_tabela(l)
            if t and t["v"] + t["e"] + t["d"] == t["j"] and t["j"] and t.get("pts") is not None:
                for s in _SISTEMAS:
                    conta[s] += t["pts"] == s[0] * t["v"] + s[1] * t["e"] + s[2] * t["d"]
    melhor = max(_SISTEMAS, key=lambda s: conta[s])
    if conta[melhor] >= 2:
        return melhor
    # sem tabela com V-E-D: 4-2-1 nos anos em que a página diz (1996/97, a liga das Antilhas, como Guadalupe; 1999/00 em
    # diante, menos 2002/03 a 2008/09); 3-2-1 antes
    if ano >= 2009 or 1996 <= ano <= 2001:
        return (4, 2, 1)
    return (3, 2, 1)


def _linha(pagina: str, rx: str, depois: int = 0) -> int:
    ls = _texto(pagina)
    for i in range(depois, len(ls)):
        if re.fullmatch(rx, ls[i].strip(), re.I):
            return i
    raise ValueError(f"{pagina}: título {rx!r} não achado")


# fim da 1ª divisão no trecho: a 2ª divisão e as repescagens com ela, as copas, a próxima ilha ou o próximo ano
FIM_MTQ = (r"^(1st Division( play-off)?|Premi[eè]re Division.*|Seconde Division|Coupe La Protectrice.*|Champions of Premi.re "
           r"Division:?|Promotion Playoffs?:?|Promotion d'Honneur.*|Promotion/Relegation Playoff|Second Level.*|Third Level.*|"
           r"Cope de Martinique|Coupe de (la )?Martinique.*|(Martinique )?Cups? (Tournaments )?\d{4}([/-]\d{2})?|Cup Final.*|"
           r"Coupe des Champions.*|Coupe de France.*|Troph[ée]e .*|Division 2 Participants.*|2nd [Dd]ivision.*|"
           r"Guadeloupe \(Stands.*|Saint-Barth.lemy|Saint-Martin|R.gional 2.*|list of champions.*|About this document|"
           r"\d{4}-\d{2}\.|\d{4}(/\d{2,4})?( \(.*\))?\.?)\s*$")


def _fim(pagina: str, ini: int, rx: str = FIM_MTQ) -> int:
    ls = _texto(pagina)
    return next((i for i in range(ini + 3, len(ls)) if re.match(rx, ls[i].strip())), len(ls))


@lru_cache(maxsize=None)
def lista() -> tuple[tuple[str, str], ...]:
    """martinchamp.html: (temporada, campeão). Anulado (1934): campeão vazio; "not known" (1983, 1986/87): "?"."""
    saida, dentro = [], False
    for l in _texto("martinchamp"):
        s = l.strip()
        if s == "1919-1978 additional data":
            dentro = True
            continue
        if not dentro:
            continue
        if s.startswith("Number of Championships"):
            break
        m = re.match(r"^(\d{4}(?:/\d{2})?)\s+(\S.*?)\s*$", s)
        if not m:
            continue
        t_, resto = m.groups()
        resto = re.sub(r"\s*\[.*\]\s*$", "", resto)
        if resto == "annulled":
            saida.append((t_, ""))
        elif resto == "not known":
            saida.append((t_, "?"))
        else:
            saida.append((t_, resto))
    return tuple(saida)


@lru_cache(maxsize=None)
def _blocos_pre61() -> dict[str, tuple[int, int]]:
    """martinpre61: o bloco de cada ano ("1923    Club Colonial (Fort-de-France)" até o ano seguinte)."""
    ls = _texto("martinpre61")
    ini = [(i, m.group(1)) for i, l in enumerate(ls) if i > 80 and (m := re.match(r"^(\d{4}(?:/\d{2})?)(?:\s{2,}|\s+\()", l))]
    return {t: (i, ini[k + 1][0] if k + 1 < len(ini) else len(ls)) for k, (i, t) in enumerate(ini)}


def _pre(t: str, com_fim: bool = True) -> tuple[str, int, int]:
    i, f = _blocos_pre61()[t]
    return ("martinpre61", i, min(f, _fim("martinpre61", i)) if com_fim else f)


def _frant(t: str) -> tuple[str, int, int]:
    """Seção de Martinica da página das Antilhas Francesas: o título da 1ª divisão depois da nota dos pontos de Martinica
    ("Note that the point system in Martinique is 4/win..."), até as copas ou a próxima ilha."""
    pg = f"frant{int(t[:4]) + 1}"
    ls = _texto(pg)
    nota = next(i for i, l in enumerate(ls) if "point system in Martinique" in l)
    rx = r"(Division d'Honneur|R.gional 1) " + re.escape(t)
    ini = _linha(pg, rx, nota)
    return (pg, ini, _fim(pg, ini))


def _nome(t) -> str:
    return f"Campeonato Martinicano {t}"


_SO_CAMPEAO = "só o campeão (lista da RSSSF, martinchamp.html): a RSSSF não tem os jogos desta temporada"
_SO_FINAL = ("a página tem só a final do campeonato da Martinica (o campeão de Fort-de-France contra o campeão do resto da "
             "ilha); os resultados soltos dos campeonatos regionais ficam de fora")
_PARCIAL = "a página tem só os resultados conhecidos (\"Known results\") e a tabela"

# temporada -> (tipo, detalhe): "campeao" (só a lista), "final" (só os jogos de EXTRAS), "tabela" (só as tabelas), "jogos"
# (trechos, completo) ou "parcial" (trechos, com parte dos jogos: o texto é o de `incompleta`)
_TIPO: dict[str, tuple[str, str]] = {}
for _t in ("1920", "1921", "1922", "1936", "1937", "1938", "1980/81", "1983/84", "1984/85", "1985/86", "1989/90", "1990/91",
           "1993/94", "1994/95", "1995/96", "1997/98", "1998/99", "1983", "1986/87", "1934", "1919", "1982"):
    _TIPO[_t] = ("campeao", "")
for _t in ("1923", "1924", "1925", "1926", "1927", "1928", "1929", "1930", "1931", "1932", "1933", "1939", "1940", "1944",
           "1945"):
    _TIPO[_t] = ("final", _SO_FINAL)
for _t in ("1935", "1941", "1942", "1943"):
    _TIPO[_t] = ("parcial", _PARCIAL)
for _t in ("1946", "1947", "1948", "1949", "1949/50"):
    _TIPO[_t] = ("parcial", "a página tem só os resultados conhecidos dos três grupos (\"Known results\") e os jogos do "
                            "\"Championship play-off\"")
_TIPO["1950/51"] = ("parcial", "a página tem só a tabela do Groupe Centre (com parte dos números) e os jogos do "
                               "\"Championship play-off\"")
for _a in range(1951, 1961):
    _TIPO[f"{_a}/{(_a + 1) % 100:02d}"] = ("parcial", _PARCIAL)
for _a in range(1961, 1978):
    _TIPO[f"{_a}/{(_a + 1) % 100:02d}"] = ("tabela", "")
_TIPO["1970/71"] = ("parcial", "a página tem só o topo das tabelas dos quatro grupos (só os pontos) e os jogos do playoff "
                               "dos campeões dos grupos")
_TIPO["1976/77"] = ("parcial", "a página tem só as tabelas dos dois grupos (só os pontos) e a final")
_TIPO["1977/78"] = ("parcial", "a página tem só as tabelas dos dois grupos (só os pontos) e a final")
_TIPO["1978/79"] = ("parcial", "a página tem só as tabelas dos dois grupos (só os pontos) e a final")
_TIPO["1979/80"] = ("parcial", "a página tem só as tabelas dos dois grupos (só os pontos; o grupo II só com a ordem do 5º em "
                               "diante) e a final")
_TIPO["1987/88"] = ("tabela", "")
_TIPO["1988/89"] = ("tabela", "")
_TIPO["1991/92"] = ("parcial", "a página tem só a última rodada (26ª) e a tabela final")
_TIPO["1992/93"] = ("tabela", "")
_TIPO["2021/22"] = ("parcial", "a página tem só as tabelas dos dois grupos e os jogos do mata-mata do título (\"Championship "
                               "Playoff\")")
_TIPO["1999/00"] = ("parcial", "a página não tem os placares das rodadas 13 e 14 nem os de dois jogos adiados; a tabela é a "
                               "dos jogos conhecidos (23 ou 24 por clube), na ordem dos totais da France Football (entre "
                               "colchetes na página)")
_TIPO["2000/01"] = ("parcial", "a página não tem a 22ª rodada (\"missing\") nem os placares de parte dos jogos adiados "
                               "(\"ppd\"); a tabela final é a do campeonato inteiro")
for _t in ("2019/20", "2024/25", "2025/26"):
    _TIPO[_t] = ("tabela", "")
_TIPO["2020/21"] = ("parcial", "a página tem só as tabelas dos dois grupos e os jogos da fase final (\"Compétition 6 MAJO\")")
_TIPO["1996/97"] = ("parcial","a página não tem as rodadas 1, 7 e 13 nem os placares de parte dos jogos adiados; a tabela "
                               "final só tem os pontos")

# página de cada temporada de 1978/79 a 2008/09 (a seção da 1ª divisão vai do título da página até as copas)
_PAGINA = {"1978/79": "martin79", "1979/80": "martin80", "1982": "martin82", "1987/88": "martin88", "1988/89": "martin89",
           "1991/92": "martin92", "1992/93": "martin93", "1996/97": "martinguad97"}
for _a in range(1999, 2009):
    _PAGINA[f"{_a}/{(_a + 1) % 100:02d}"] = f"martin{(_a + 1) % 100:02d}"

EDICOES: list[Edicao] = []

for _t, _c in lista():
    _a0 = int(_t[:4])
    _a1 = int(_t[:2] + _t[-2:]) if re.match(r"^\d{4}/\d{2}$", _t) else _a0
    _a1 = _a1 + 100 if _a1 < _a0 else _a1
    _sc = ""
    if not _c:
        _sc = ("campeonato anulado (lista da RSSSF: \"annulled\"; a página: \"Championship annulled with Intrépide leading the "
               "Fort-de-France championship\"), sem título")
    elif _c == "?":
        _sc = "campeão desconhecido (lista da RSSSF: \"not known\")"
    tipo, det = _TIPO.get(_t, ("jogos", ""))
    if _t in _PAGINA:
        _pg = _PAGINA[_t]
        _ini = 10 if _pg != "martinguad97" else _linha(_pg, r"Antilles \(combined first level of Guadeloupe and Martinique\)")
        _tr = [(_pg, _ini, _fim(_pg, _ini))]
    elif _a0 >= 2009:
        _tr = [_frant(_t)]
    elif _a0 <= 1977:
        _tr = [_pre(_t)]
    else:
        _tr = []
    if tipo == "campeao":
        EDICOES.append(_e(_t, _a0, _a1, [], _nome(_t), obs=_SO_CAMPEAO, sem_campeao=_sc))
    elif tipo == "final":
        EDICOES.append(_e(_t, _a0, _a1, [], _nome(_t), sem_campeao=_sc, incompleta=det, so_extras=True))
    elif tipo == "tabela":
        EDICOES.append(_e(_t, _a0, _a1, [], _nome(_t), tabelas=_tr, sem_campeao=_sc,
                          obs="só a tabela: a página da RSSSF não tem os jogos"))
    else:
        EDICOES.append(_e(_t, _a0, _a1, _tr, _nome(_t), sem_campeao=_sc, incompleta=det))

_POR = {x.temporada: x for x in EDICOES}

# observações das edições só com o campeão (o que a página tem)
_POR["1919"].obs = ("só o campeão (lista da RSSSF): a página tem só \"3 clubs\" e \"Final: Intrépide beat Club Colonial\", sem "
                    "o placar")
for _t in ("1920", "1921"):
    _POR[_t].obs = ("só o campeão (lista da RSSSF): a página tem só um jogo do Championnat de la Commune (\"inofficial?\"), "
                    "que fica de fora")
_POR["1922"].obs = "só o campeão (lista da RSSSF): a página tem só a final da Coupe de la Martinique dos clubes \"secundários\""
_POR["1934"].obs = ("sem jogos: a página diz só que o campeonato foi anulado com o Intrépide na frente do campeonato de "
                    "Fort-de-France (\"needing only a draw against Club Colonial to win\")")
for _t in ("1936", "1937", "1938"):
    _POR[_t].obs = ("só o campeão (lista da RSSSF): a página tem só a 2ª divisão e a repescagem com ela, que ficam de fora")
_POR["1982"].obs = ("só o campeão (lista da RSSSF; a página martin82 tem só a lista dos participantes e diz \"unclear whether "
                    "season is 1981/82 or 1982/83\"; a lista: \"[1981/82 or 1982/83?]\")")
# 1983 e 1986/87: campeão desconhecido, com a alternativa da Wikipédia fr e do ogol na observação (D-217 A, 24/12/2026; MTQ1-004;
# a observação diz só "campeão desconhecido", sem o "só o campeão" das edições com campeão: MTQ1-010)
_POR["1983"].obs = ""
_POR["1983"].sem_campeao = ("campeão desconhecido (lista da RSSSF: \"not known\"; a lista dá o RC Rivière-Pilote em \"1982\", "
                            "1981/82 ou 1982/83, e esta é a outra das duas temporadas); a Wikipédia fr e o ogol dão o RC "
                            "Rivière-Pilote, que a RSSSF não confirma")
_POR["1986/87"].obs = ""
_POR["1986/87"].sem_campeao = ("campeão desconhecido (lista da RSSSF: \"not known\"); a Wikipédia fr e o ogol dão o Excelsior, "
                               "que a RSSSF não confirma")
# 1947: o play-off do título sem os jogos: vice não definido (MTQ1-003)
_POR["1947"].obs = ("vice não definido: o play-off do título teve Aigle Sportif, Assaut e Club Franciscain, sem os resultados "
                    "(\"Other participants: Assaut, Club Franciscain\")")
_POR["2019/20"].sem_campeao = ""   # abandonado com o campeão dado (Samaritaine, a lista)

# fases da edição (antes das gerais do ler_rsssf)
_POR["1978/79"].fases = [(r"^Playoff$", "Desempate do título")]   # o jogo extra depois da final (1-1 e 1-1), nos pênaltis
