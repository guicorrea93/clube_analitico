"""Edições da 2ª divisão paraguaia (par-2): o 2º nível de cada época, 1910-2026 (escopo A, ok do Guilherme em 09/12/2026;
2026 pela D-30, PAR2-012),
uma edição por título da lista da RSSSF (para2champ.html):
- Segunda División (1910-1917), División Intermedia (1918-1950), Segunda División (1951-1963) e Primera División de
  Ascenso (1964-1996, a Primera División B da RSSSF, que virou o 3º nível em 1997): só o campeão (lista da RSSSF) e o vice
  (lista da Wikipédia em espanhol, "División Intermedia (Paraguay)"), mais a tabela de 1981 e a final de 1994 das páginas
  anuais da RSSSF;
- División Intermedia (1997-2026). Não houve torneio em 1912, 1922, 1932-1936 e 1947; o de 2020 foi cancelado (pandemia).

Fontes dos jogos por edição:
- trechos: [(página da RSSSF, linha inicial, linha final)] na seção da 2ª divisão das páginas anuais da par-1
  (data/coleta/par-1/rsssf/, só leitura): 1994 (final), 1999 (parcial), 2000-2010;
- wiki: chave da página da Wikipédia em espanhol (data/coleta/par-2/wikipedia/es_<chave>.txt): jogos de 2011-2026 (2017
  parcial: a página só tem as 9 primeiras rodadas); nas edições com trechos, só as fases de wiki_fases; 1998 só os jogos
  das semifinais e da final (as outras fases não têm placar em fonte nenhuma);
- tabelas: trechos da RSSSF lidos só pelas tabelas (1981; 2011-2019, conferência).
"""
from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent.parent
SLUG = "par-2"
PASTA_DADOS = RAIZ / "data" / "coleta" / SLUG
PASTA_PAR1 = RAIZ / "data" / "coleta" / "par-1" / "rsssf"
PASTA_URU1 = PASTA_PAR1   # (nome usado pelo leitor copiado da uru-2)
PACOTE = PASTA_DADOS / "pacote"
RELATORIO = RAIZ / "docs" / "coleta" / f"{SLUG}.md"

FIM_PADRAO = (r"^(Third Level|Tercera|Primera de Ascenso\b.*Third|Primera Divisi[oó]n B\b|Promotion/Relegation Playoffs 2nd/3rd|"
              r"About this document|list of|\d{4}\.?$)")


@dataclass
class Edicao:
    temporada: str                      # "1910", "2013"
    ano_inicio: int
    ano_fim: int
    trechos: list[tuple[str, int, int | None]]
    nome_oficial: str
    campeao_rsssf: str = ""             # campeão como na lista ("" = o da RSSSF pela temporada)
    obs: str = ""
    fases: list[tuple[str, str]] = field(default_factory=list)
    nomes: dict[str, str] = field(default_factory=dict)
    soma_de: list[str] = field(default_factory=list)
    wiki: str | None = None
    wiki_fases: set[str] | None = None
    renomeia: dict[str, str] = field(default_factory=dict)   # fase lida -> fase do pacote, só nesta edição
    wiki_jogos: str | None = None       # página dos jogos da fase regular, quando não é a da temporada (2011: o anexo)
    hist: str = ""
    ogol: int | None = None
    espn: tuple[str, str] | None = None
    tabelas: list[tuple[str, int, int | None]] = field(default_factory=list)
    ranking: tuple[str, int, int] | None = None
    vice: str = ""                      # vice da lista da Wikipédia
    so_campeao: bool = False            # sem jogos nem tabela: só o campeão (e o vice)
    so_tabelas: bool = False            # só as tabelas: edição sem jogos
    etapa: str | None = None            # (não usado na par-2)
    classif_tabela: bool = False        # jogos parciais: a classificação é a tabela final publicada (com todos os clubes)
    parcial: str = ""                   # edição com só parte dos jogos: o que falta (entra no relatório e na observação)

    @property
    def pontos_vitoria(self) -> int:
        """2 pontos até 1994; 3 a partir de 1995 (como na 1ª divisão)."""
        return 3 if self.ano_inicio >= 1995 else 2

    @property
    def sem_jogos(self) -> bool:
        return self.so_tabelas or self.so_campeao or (not self.trechos and self.wiki is None)


def _e(temporada, ini, fim, trechos, nome, **kw):
    return Edicao(temporada, ini, fim, trechos, nome, **kw)


_SO = "só o campeão (lista da RSSSF) e o vice (lista da Wikipédia em espanhol): nenhuma fonte tem os jogos ou a tabela"
_NAO = {1912, 1922, 1932, 1933, 1934, 1935, 1936, 1947, 2020}


def _nome(a: int) -> str:
    if a <= 1917:
        return f"Segunda División {a}"
    if a <= 1950:
        return f"División Intermedia {a}"
    if a <= 1963:
        return f"Segunda División {a}"
    if a <= 1996:   # "Primera División B" na RSSSF; a Wikipédia em espanhol chama a época toda de "Primera División de Ascenso"
        return f"Primera División de Ascenso {a}"
    return f"División Intermedia {a}"


EDICOES: list[Edicao] = []
for _a in range(1910, 1998):
    if _a in _NAO:
        continue
    EDICOES.append(_e(str(_a), _a, _a, [], _nome(_a), so_campeao=True, obs=_SO))
_POR = {e.temporada: e for e in EDICOES}
_POR["1981"].so_campeao, _POR["1981"].so_tabelas = False, True
_POR["1981"].tabelas = [("para81", 333, 352)]
_POR["1981"].obs = "só a tabela final (\"Reported Final Table\" da RSSSF): nenhuma fonte tem os jogos"
_POR["1917"].vice = "Cerro Porteño (B)"   # D-69 a (PAR2-016): o finalista (RSSSF parahist: final 3-2 do Villa del Salto)
_POR["1994"].so_campeao, _POR["1994"].trechos = False, [("para94", 105, 119)]
_POR["1994"].fases = [(r"^Promotion Final", "Final")]
_POR["1994"].parcial = "só a final (três jogos, RSSSF): a fase de pontos não tem jogos nem tabela em fonte nenhuma"
EDICOES += [
    _e("1998", 1998, 1998, [], _nome(1998), wiki="1998",
       parcial="só as semifinais e a final (Wikipédia em espanhol); a fase de grupos e as quartas não têm placar em fonte "
               "nenhuma, e a semifinal Sport Colombia x Sportivo Iteño está sem placar na página"),
    _e("1999", 1999, 1999, [("para99", 424, 440)], _nome(1999),
       parcial="só a 5ª rodada da liguilla final (dois jogos) e a tabela dela (RSSSF): os grupos e as outras rodadas não "
               "têm jogos em fonte nenhuma"),
]
_RSSSF = {2000: ("para00", 535, 792), 2001: ("para01", 561, 897), 2002: ("para02", 615, 1059), 2003: ("para03", 603, 1051),
          2004: ("para04", 637, 934), 2005: ("para05", 672, 971), 2006: ("para06", 835, 1122), 2007: ("para07", 765, 1069),
          2008: ("para08", 735, 1037), 2009: ("para09", 957, 1234), 2010: ("para2010", 921, 1264)}
for _a, _tr in _RSSSF.items():
    EDICOES.append(_e(str(_a), _a, _a, [_tr], _nome(_a), wiki=str(_a), wiki_fases=set()))
_TAB = {2011: ("para2011", 858, 940), 2012: ("para2012", 857, 944), 2013: ("para2013", 861, 950), 2014: ("para2014", 875, 965),
        2016: ("para2016", 905, 939), 2017: ("para2017", 883, 965), 2018: ("para2018", 1006, 1099), 2019: ("para2019", 1041, 1123)}
for _a in [*range(2011, 2020), *range(2021, 2027)]:
    EDICOES.append(_e(str(_a), _a, _a, [], _nome(_a), wiki=str(_a), tabelas=[_TAB[_a]] if _a in _TAB else []))
_POR = {e.temporada: e for e in EDICOES}
_POR["2011"].renomeia = {"Final": "Desempate do título"}   # empate em pontos no 1º lugar: dois jogos extras
_POR["2011"].wiki_jogos = "2011-anexo"   # a página só tem a matriz (sem data e com células erradas)
_POR["2000"].parcial = ("fase de grupos com 65 dos 112 jogos (a RSSSF dá os outros sem placar, com \"lt\"/\"drw\", ou sem "
                        "resultado); da fase final, só a tabela")
_POR["2003"].fases = [(r"^Promotion Playoff$", "Fase final")]   # 2003: o grupo final (título e acesso), não um desempate
_POR["2009"].fases = [(r"^promotion playoff played against", "")]   # 2009: nota no meio do título, não abre fase
_POR["2017"].classif_tabela = True
# PAR2-004 (11/12/2026): 2013 sem um jogo (River Plate x 12 de Octubre) em fonte nenhuma: vale a tabela da RSSSF, que é a
# mesma da Wikipédia em espanhol (Trinidense 3º, Tacuary 4º, Sport Colombia 5º, Independiente CG 6º)
_POR["2013"].classif_tabela = True
_POR["2017"].parcial = ("184 de 240 jogos: as rodadas 1 a 9 (Wikipédia em espanhol, que para aí) e 17 a 30 (Soccerway); as "
                        "rodadas 10 a 16 não estão em fonte nenhuma achada (a RSSSF só tem a tabela)")
# PAR2-012 (D-30): 2026 terminou; a lista da RSSSF vai até 2025: campeão pela Wikipédia em espanhol (ficha e artigo geral)
_POR["2026"].campeao_rsssf = "Deportivo Santaní"
_POR["2026"].obs = "campeão pela Wikipédia em espanhol (a lista da RSSSF vai até 2025)"
assert len(EDICOES) == 108, len(EDICOES)
