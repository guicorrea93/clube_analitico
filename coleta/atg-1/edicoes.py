"""Edições da 1ª divisão de Antígua e Barbuda (atg-1), uma por título, como na lista de campeões da RSSSF
(tablesa/antigchamp.html, 52 títulos de 1961 a 2025/26). Escopo aprovado pelo Guilherme em 16/12/2026 (opção A):

- 1961 a 1996/97: só o campeão (a lista; as páginas de 1961, 1969/70, 1984/85, 1985/86 e 1994/95 só dizem o campeão), menos
  1974/75, com a tabela final da página (antig74). Anos "not known" e 1968 ("not awarded", sem dados) sem edição.
- 1997/98 a 2025/26: a Premier Division de cada página (as copas, a 2ª e a 3ª divisões, as ligas regionais e as
  repescagens de acesso e queda ficam de fora). 2019/20: abandonado (pandemia de covid-19), com os jogos e sem campeão.
  2020/21 e 2021/22 não houve; 2026/27, em andamento, fica de fora.
"""
from __future__ import annotations

import re
import sys
from dataclasses import dataclass, field
from functools import lru_cache
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent.parent
SLUG = "atg-1"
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
    jogos_ogol: str = ""   # edição do ogol de onde vêm os jogos que a RSSSF não tem (cache data/cache/ogol-atg-1/<id>.json)

    @property
    def pontos_vitoria(self) -> int:
        """3 por vitória; 2 na tabela de 1974/75."""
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
    return tuple(l.replace("–", "-").replace("O&M", "OyM") for l in _rsssf().texto(PASTA_DADOS / "rsssf" / f"{pagina}.html"))


def _linha(pagina: str, rx: str, depois: int = 0) -> int:
    ls = _texto(pagina)
    for i in range(depois, len(ls)):
        if re.fullmatch(rx, ls[i].strip(), re.I):
            return i
    raise ValueError(f"{pagina}: título {rx!r} não achado")


def _fim(pagina: str, ini: int, rx: str = FIM_PADRAO) -> int:
    ls = _texto(pagina)
    return next((i for i in range(ini + 3, len(ls)) if re.match(rx, ls[i].strip())), len(ls))


def _tem_jogos(pagina: str, ini: int, fim: int) -> bool:
    """A página traz pelo menos 90% dos jogos que a 1ª tabela do trecho diz (soma dos jogos / 2)?"""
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





def _nome(t) -> str:
    return f"Campeonato de Antígua e Barbuda {t}"


EDICOES: list[Edicao] = []
_SO_CAMPEAO = "só o campeão (lista da RSSSF, antigchamp.html): a RSSSF não tem os jogos desta temporada"

# fim da Premier Division na página: o título da competição seguinte (copas, 2ª e 3ª divisões, ligas regionais, repescagem)
_FIM_PREMIER = (r"^(Promotion/Relegation Playoff.*|Relegation Playoff|Promotion Playoff.*|Cup Tournaments.*|Cups \d{4}|"
                r"Cup Competition|Cup Winners Cup.*|FA Cup.*|Antigua FA Cup.*|Second Level.*|Third Level.*|First Division.*|"
                r"Second Division.*|Pre-Season.*|Local Leagues.*|Regional Tournaments.*|All Saints (Community|Knock|Football|Soccerama|Champion).*|CTV Warriors.*|ABFA .*|"
                r"President's Cup.*|Cool and Smooth.*|Antigua and Barbuda First Division.*|Kennedy's Club.*|"
                r"list of champions)$")
# temporada -> (página, título do começo, procurar depois da linha) das edições com a Premier Division na página; nas páginas
# de 2009/10 em diante o título vem duas vezes (a 1ª é o índice do começo da página)
_PAGINAS = {
    "1997/98": ("antig98", r"Round 11 \[Nov 26-30\]", 8), "1998/99": ("antig99", r"Partial Results:", 8),
    "1999/00": ("antig00", r"Premier Division \(First Level\)", 8),
    "2000/01": ("antig01", r"Premier League", 30),   # depois do "Qualifying Playoff 2000" (o acesso), que fica de fora
    "2001/02": ("antig02", r"Premier League", 8), "2002/03": ("antig03", r"Table:", 8),
    "2003/04": ("antig04", r"Final Table:", 8), "2004/05": ("antig05", r"Premier Division", 8),
    "2005/06": ("antig06", r"Cingular Wireless Premier Division", 8), "2006/07": ("antig07", r"Cingular Wireless Premier Division", 8),
    "2007/08": ("antig08", r"Digicel/Red Stripe Premier Division", 8),
    "2008/09": ("antig09", r"Digicel, Hadeed and Observer Group of Companies Premier Division", 8),
}
for _t, _pg in (("2009/10", "antig2010"), ("2010/11", "antig2011"), ("2011/12", "antig2012"), ("2012/13", "antig2013"),
                ("2013/14", "antig2014"), ("2014/15", "antig2015"), ("2015/16", "antig2016"), ("2016/17", "antig2017"),
                ("2017/18", "antig2018"), ("2018/19", "antig2019"), ("2019/20", "antig2020"), ("2022/23", "antig2023"),
                ("2023/24", "antig2024"), ("2024/25", "antig2025"), ("2025/26", "antig2026")):
    _PAGINAS[_t] = (_pg, r"Premier Division", 17)

# a lista: os títulos conhecidos; "not known", "not awarded" (1968), "not held" sem edição; 2019/20 (abandonado) com os jogos
_TEMPORADAS = (["1961", "1962", "1967", "1969/70", "1970/71", "1971", "1972", "1973", "1974/75", "1975/76", "1976/77",
                "1977/78", "1978/79", "1983", "1983/84", "1984/85", "1985/86", "1986/87", "1987/88", "1988/89", "1989/90",
                "1991/92", "1993/94", "1994/95", "1995/96", "1996/97"] +
               [f"{a}/{(a + 1) % 100:02d}" for a in range(1997, 2020)] + ["2022/23", "2023/24", "2024/25", "2025/26"])
for _t in _TEMPORADAS:
    _a0 = int(_t[:4])
    _a1 = _a0 + 1 if "/" in _t else _a0
    if _t not in _PAGINAS:
        EDICOES.append(_e(_t, _a0, _a1, [], _nome(_t), obs=_SO_CAMPEAO))
        continue
    _pg, _rx, _dep = _PAGINAS[_t]
    _ini = _linha(_pg, _rx, _dep)
    EDICOES.append(_e(_t, _a0, _a1, [(_pg, _ini, _fim(_pg, _ini, _FIM_PREMIER))], _nome(_t)))
# 1974/75: só a tabela final da página (antig74), sem os jogos
EDICOES[next(i for i, x in enumerate(EDICOES) if x.temporada == "1974/75")] = _e(
    "1974/75", 1974, 1975, [], _nome("1974/75"), tabelas=[("antig74", 12, 24)],
    obs="só a tabela final da página (antig74), sem os jogos; o Aston Villa da tabela fica no mesmo clube do Villa Lions / "
        "Aston Villa (Antígua) de hoje (D-138 b), com dúvida: a Wikipédia en dá o clube como fundado em 1968, como Villa "
        "Lions, mas nenhuma fonte liga o Aston Villa de 1974/75 a ele (ATG1-003)")

# 2019/20: abandonado pela pandemia de covid-19, sem campeão (lista da RSSSF: "abandoned")
next(x for x in EDICOES if x.temporada == "2019/20").sem_campeao = (
    "campeonato abandonado (pandemia de covid-19), sem título (lista da RSSSF: \"abandoned\"); a classificação é a tabela da "
    "página no momento da parada (\"Table at abandonment\")")

# 1999/00: a 2ª fase entre os quatro primeiros ("Second Stage (\"Semifinals\")") e as finais (a 1ª abandonada duas vezes)
next(x for x in EDICOES if x.temporada == "1999/00").fases = [(r'^Second Stage \("Semifinals"\)$', "Segunda fase"),
                                                              (r"^(First|Second|Third) Final( Replay)?( \[.*\])?$", "Final")]

# 1997/98 (a página começa na 11ª rodada), 1998/99 ("Partial Results"), 2000/01 (104 dos 132 jogos) e 2001/02 (90 dos 132):
# só parte dos jogos
for _x in EDICOES:
    if _x.temporada in ("1997/98", "1998/99", "2000/01", "2001/02"):
        _x.incompleta = "a página da RSSSF tem só parte dos jogos"
# 2011/12: a página só tem a tabela final da Premier Division
_i = next(i for i, x in enumerate(EDICOES) if x.temporada == "2011/12")
# (D-139 A, ATG1-009): os 90 jogos vêm do ogol (cache da coleta, edição 40804), só com o placar; a tabela da RSSSF é a classificação
EDICOES[_i] = _e("2011/12", 2011, 2012, [], _nome("2011/12"), tabelas=EDICOES[_i].trechos, jogos_ogol="40804",
                 obs="a classificação é a tabela final da página (antig2012), que não tem os jogos; os 90 jogos vêm do ogol, só "
                     "com o placar (D-139; as datas do ogol nas temporadas antigas erram um dia); a soma deles dá a tabela em 7 "
                     "dos 10 clubes, e All Saints United, Willikies e Empire diferem em um gol")

# 1983/84 e 1994/95 (ATG1-010): o rebaixado que a nota dá, sem a posição (entra no fim da classificação, sem números, pela
# explicacoes.REBAIXADOS_OUTRAS_FONTES; a observação da edição repete a frase)
next(x for x in EDICOES if x.temporada == "1983/84").obs += (
    "; o Empire caiu (lista de campeões, [*5]: \"they were first relegated in 1984 but immediately returned\"), em posição que "
    "a página não dá")
next(x for x in EDICOES if x.temporada == "1994/95").obs += (
    "; o Tryum caiu (antig95: \"Tryum FC were relegated in spite of winning their first three matches\"), em posição que a "
    "página não dá")

# 2000/01 (D-140 A, ATG1-019): Police e Lion Hill sem a marca de rebaixado, com a contradição das duas páginas
next(x for x in EDICOES if x.temporada == "2000/01").obs = (
    "Police e Lion Hill Spliff sem a marca de rebaixado: a página diz \"after the season, the relegation of Police and Lion "
    "Hill was annulled; they remain at the 1st level\", mas a 1ª de 2001/02 (antig02) não tem os dois e diz \"Promoted: "
    "Liberta and Lion Hill\" (D-140)")
