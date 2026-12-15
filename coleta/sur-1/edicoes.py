"""Edições da 1ª divisão do Suriname (sur-1): a liga da federação oficial (S.V.B., filiada à FIFA), como a lista de campeões
da RSSSF (tabless/surichamp.html, 83 títulos de 1923/24 a 2025/26). Escopo decidido em 02/12/2026 (ok do Guilherme):

- uma edição por temporada da lista, de 1923/24 (o primeiro campeonato completo da S.V.B.) em diante; os torneios não
  terminados, anulados ou sem título atribuído (1929, 1941/42, 1955, 1958, 1960, 2019/20) sem campeão; os anos sem
  campeonato não têm edição;
- ficam fora as tentativas anteriores (1914/15, 1919, 1921), os títulos da R.K.S.C. (1922 e 1923, não oficiais) e as ligas
  das federações rivais (K.V.B./N.G.V.B. 1924-1955, U.V.V. 1932/33);
- a RSSSF verificou nos jornais da época os títulos que outras fontes dão a mais (Robinhood 28, Transvaal 20): segue a RSSSF.

Fontes: a página de temporada da RSSSF, casada pelo título ("Surinam 1984/85"); a lista indica os anos em que a liga de
fato começou e terminou, que às vezes diferem da página (PAGINA_DE). A 1ª divisão é a seção "Eerste Klasse" (até os anos
1950), "Hoofdklasse", "SVB Eerste Divisie" ou "Suriname Major League" (o último título antes do primeiro jogo: os de cima
são o índice), até a 2ª divisão, as copas ou a repescagem.
"""
from __future__ import annotations

import re
import sys
from dataclasses import dataclass, field
from functools import lru_cache
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent.parent
SLUG = "sur-1"
PASTA_DADOS = RAIZ / "data" / "coleta" / SLUG
PACOTE = PASTA_DADOS / "pacote"
RELATORIO = RAIZ / "docs" / "coleta" / f"{SLUG}.md"

FIM_PADRAO = (r"^(Wedstr(ij|ĳ)d van het Jaar|Tweede [Kk]lasse|Reserve Eerste Klasse|Eerste [Kk]lasse( \d{4}(/\d{2})?)?$|Derde [Kk]lasse|Second Level|"
              r"Cup Tournaments|Suriname SVB Cup|SVB Cup|SVB Bekercompetitie|Bekercompetitie|Emancipatiebeker|Surinam Cup|"
              r"N\.G\.V\.B\. \d{4}|Friendly Match(es)?\b|"   # RC5-068: outra federação (1953) e amistoso (1960)
              r"JPF Trofee|\S* ?Trofee$|"   # 1962: "JPF Trofee" (outra competição, com a sua "Final" Leo Victor x N.A.K.S.)
              r"Presidents? Cup|Moengo League|Promotion/Relegation|Promotion Playoff|SVB Tweede Divisie|S\.V\.B\. - Tweede Klas|"
              r"S\.V\.B\. Tweede Klasse|Barefeet League|\S*beker( \d{4})?$|Middenweekcompetitie|S\.V\.B\. Kampioenschap|"
              r"Nacompetitie|Sterrentoernooi|Vierhoekstoernooi|Decision match(es)?$|Pre-Season Tournament|.*Jubilee Tournament|B\.G\.F\.A\. Matches|list of champions|"
              r"About this document)")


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
    jogos = sum(1 for l in ls if r._jogo(_como_leitor(l)))
    # a maior tabela do trecho (a primeira pode ser a de um período ou de um grupo: 1969, 2025/26)
    esperado, soma, tab = 0, 0, False
    for l in ls + ("",):
        t = r.linha_tabela(l)
        if t:
            soma += t["j"]
            tab = True
        elif tab and (not l.strip() or not re.match(r"^[-=\s]+$", l.strip())):
            esperado, soma, tab = max(esperado, soma), 0, False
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
    """surichamp.html, da S.V.B. de 1923/24 em diante (até "Number of Titles"): (temporada, campeão, vice). Não terminado,
    anulado, abandonado ou não atribuído: campeão vazio; "not held", "no competition" e a temporada em curso ficam fora."""
    saida, secao = [], ""
    for l in _texto("surichamp"):
        s = l.strip()
        if s in ("S.V.B.", "K.S.V.B.", "R.K.S.C.", "S.S.B.") or s.startswith("S.V.B. ("):
            secao = s
            continue
        if s.startswith("Number of Titles"):
            break
        m = re.match(r"^(\d{4}(?:[/-]\d{2})?)\s*(\S.*?)?\s*$", l)
        if not m or secao not in ("S.V.B.", "K.S.V.B."):
            continue
        t_, resto = m.group(1), (m.group(2) or "")
        if not resto or t_ < "1923/24" or re.match(r"^(not held|no competition|two competitions)", resto):
            continue
        if re.match(r"^(not finished|annulled|not awarded|S\.V\.B\. competition abandoned)", resto):
            saida.append((t_, "", ""))
            continue
        corpo = re.sub(r"\s*\[.*$", "", resto).strip()
        mm = re.match(r"^(\S.*?)(?:\s+(?:\d{1,2}-\d{1,2}\s+)+|\s{2,})(\S.*)$", corpo)
        camp, vice = (mm.group(1), mm.group(2)) if mm else (corpo, "")
        vice = "" if vice.strip() == "not defined" else vice
        saida.append((t_, camp.strip(), vice.strip()))
    return tuple(saida)


# a lista indica os anos em que a liga de fato começou e terminou; a página às vezes tem o nome oficial da temporada
PAGINA_DE = {"1974": "Surinam 1974/75", "1978": "Surinam 1978/79", "1984": "Surinam 1984/85",
             "1999/00": "Surinam 1999/2000", "2022": "Surinam 2021/22", "2023": "Surinam 2022/23", "2024": "Surinam 2023/24",
             "2025": "Surinam 2024/25"}
_PRIMEIRA = (r"(S\.V\.B\. )?Eerste Klasse( \d{4}(/\d{2})?)?|Hoofdklasse( \d{4}(/\d{2})?)?|First Level \(.*\)|"
             r"SVB Eerste Divisie( \d{4}(/\d{2})?)?|Suriname Major League( \d{4}(/\d{2})?)?")


@lru_cache(maxsize=None)
def paginas_por_titulo() -> dict[str, str]:
    saida = {}
    for p in sorted((PASTA_DADOS / "rsssf").glob("suri*.html")):
        if "champ" in p.stem:
            continue
        saida[next((l.strip() for l in _texto(p.stem) if l.strip()), "")] = p.stem
    return saida


def _trecho(pg: str) -> tuple[int, int]:
    ls = _texto(pg)
    r = _rsssf()
    jogo = next((k for k, l in enumerate(ls) if r._jogo(l) or r.linha_tabela(l)), len(ls))
    tits = [k for k in range(jogo) if re.fullmatch(_PRIMEIRA, ls[k].strip())]
    i = tits[-1] if tits else max(k for k in range(min(jogo, len(ls))) if ls[k].strip().startswith("Surinam"))
    return i, _fim(pg, i)


def _como_leitor(l: str) -> str:
    """Os ajustes de ler_rsssf.linhas() que mudam a contagem de jogos: sem apóstrofos ("Royal'95") e o placar no fim
    ("Inter Moengotapoe - Nacional   0-0", 1999/00 a 2003/04) de volta ao formato de sempre."""
    l = l.replace("'", "")
    return re.sub(r"^([A-Za-z][^\[]*?\S)\s+-\s+(\S[^\[]*?\S)\s+(\d{1,2}-\d{1,2}|ppd|awd|abd|n/p|w/o)(\s*\[.*)?$",
                  lambda m: f"{m.group(1)}  {m.group(3)}  {m.group(2)}{m.group(4) or ''}", l)


EDICOES: list[Edicao] = []

for _t, _c, _v in lista():
    _a0 = int(_t[:4])
    _a1 = int(_t[:2] + _t[-2:]) if re.match(r"^\d{4}[/-]\d{2}$", _t) else _a0
    _a1 = _a1 + 100 if _a1 < _a0 else _a1
    _nome = f"Campeonato Surinamês {_t}"
    _sc = "torneio não terminado, anulado ou sem título atribuído" if not _c else ""
    _pg = paginas_por_titulo().get(PAGINA_DE.get(_t, f"Surinam {_t}"))
    if not _pg:
        EDICOES.append(_e(_t, _a0, _a1, [], _nome, sem_campeao=_sc, obs="sem página da RSSSF: só o campeão e o vice da lista"))
        continue
    _i, _f = _trecho(_pg)
    _ed = _da_pagina(_t, _a0, _a1, _pg, _i, _f, _nome, sem_campeao=_sc)
    # a página só traz parte dos jogos ("available results", menos de 90% dos da maior tabela; ou a tabela final só com o
    # 1º e a ordem dos outros, "Top Final Table"): os jogos ficam e a edição fica incompleta (a classificação é a da página)
    _ls = _texto(_pg)[_i:_f]
    _js = [x for x in map(_rsssf()._jogo, map(_como_leitor, _ls)) if x]
    _corta = any(re.match(r"^\s*\d{1,2}\.\s*[A-Za-z][^\d]*$", l) for l in _ls)
    if _js and (not _ed.trechos or _corta):
        _ed.trechos, _ed.tabelas, _ed.obs = [(_pg, _i, _f)], [], ""
        _ed.incompleta = "a página da RSSSF só traz parte dos jogos: a classificação é a da página"
    EDICOES.append(_ed)


# a página traz menos jogos do que a tabela conta (conferido clube a clube com conferir.py; a regra da tabela cortada acima
# não pega estas): os jogos ficam e a classificação é a da página
_PARCIAIS = {
    "1936/37": "faltam jogos na página (Go Ahead e Paramount com um a menos); a tabela final não tem os gols",
    "1937": "a liga parou com cerca de um terço dos jogos sem disputa (Transvaal e Voorwaarts decidiram o título num desempate); "
            "a página não tem todos os resultados",
    "1952": "a página só traz parte dos jogos (M.V.V., Transvaal, Mariniers e P.V.V. com dois ou três a menos)",
    "1954/55": "falta na página um jogo, o empate entre P.V.V. e Billiton",
    "1973/74": "a página só traz parte dos jogos; a tabela final só tem os gols do Transvaal e do Robinhood",
    "1982/83": "a página só traz os resultados conhecidos (quase todos do Robinhood) e a tabela dos dois primeiros",
    "1999/00": "a página só traz os jogos até a 13ª rodada, mais alguns adiados (a liga teve 26)",
    "2001/02": "faltam na página jogos de várias rodadas, e alguns só com o vencedor («HOB won») ou o empate sem placar",
    "2002/03": "faltam na página os jogos de algumas rodadas (cada clube com dois ou três a menos que a tabela)",
    "2005/06": "faltam na página jogos de algumas rodadas, e parte deles só com o vencedor («bt», «lt») ou o empate sem placar",
}
for _x in EDICOES:
    if _x.temporada in _PARCIAIS:
        _x.incompleta = _PARCIAIS[_x.temporada]

# 1946: a página só tem o campeão e um jogo de homenagem do M.V.V. contra a seleção da S.V.B. (fora, explicacoes.CORRIGE)
_e46 = next(x for x in EDICOES if x.temporada == "1946")
_e46.trechos, _e46.incompleta, _e46.obs = [], "", "a página da RSSSF só tem o campeão"

# 1961: o primeiro turno só está na tabela de confrontos (em triângulo, sem o mando de campo), que fica fora da leitura
_e61 = next(x for x in EDICOES if x.temporada == "1961")
_e61.incompleta = "o primeiro turno só está na tabela de confrontos da página, sem o mando de campo: fica fora"

# 1973/74 (RC5-066): a página abre com o triangular de acesso (Jai Hind, Amarjoti, Paramount), que não é da liga: o trecho
# começa na lista dos 10 participantes
_e73 = next(x for x in EDICOES if x.temporada == "1973/74")
_e73.trechos = [(_e73.trechos[0][0], _linha(_e73.trechos[0][0], r"Participants \(10\):"), _e73.trechos[0][2])]

# 1955/56 (RC5-069): a Eerste Klasse 1955 foi abandonada ("all results annulled") e a Knock-out competitie 1955 é torneio à
# parte; o campeonato é o Stadskampioenschap 1955/56 (os 6 da S.V.B. e 4 da N.G.V.B.): o trecho começa nele
_e55 = next(x for x in EDICOES if x.temporada == "1955/56")
_i55 = _linha(_e55.trechos[0][0], r"Stadskampioenschap 1955/56")
_e55.trechos = [(_e55.trechos[0][0], _i55, _fim(_e55.trechos[0][0], _i55))]
_e55.incompleta = ("a página da RSSSF só traz os resultados conhecidos (\"Known results\") e a tabela final só do campeão: "
                   "a classificação é a da página")
