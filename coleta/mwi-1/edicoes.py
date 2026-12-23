"""Edições do campeonato nacional do Malawi (mwi-1): de 1983 a 2025, como a contagem "since 1983" da RSSSF.

Escopo (pesquisa de 23/12/2026, aprovada pelo Guilherme em 23/12, opção A em todas as decisões; registrada em
coleta/comum-africa/COMECE-AQUI.md): o National Playoff (1983 a 1985, entre os 2 primeiros das ligas de Blantyre e de
Lilongwe; em 1985 também o Norte) e a Super League (desde 1986), como a lista da RSSSF (tablesm/malawchamp.html, "Number
of Titles (since 1983) (42)"): 42 edições, todas com campeão.
Decisões do Guilherme (23/12, opção A em todas):
- a série começa em 1983, com o National Playoff (as Wikipédias começam em 1986);
- a National Football League de 1967/68 e 1968/69 (Yamaha Wanderers), a era colonial (NFA/Royle League de 1948 a
  1963/64, Shire Highlands), os regionais de Blantyre (1964/65 a 1966/67 e 1970 a 1982) e a liga da Rodésia e
  Niassalândia de 1961 ficam de fora;
- 1987: o CIVO United campeão, como a lista e as três Wikipédias, sem a tabela da página (a do jornal Notícias de
  9/10/1987, só com os pontos, põe o Wanderers em 1º e a própria RSSSF a põe em dúvida);
- as edições só com o campeão (1983, 1984, 1987 a 1991, 1993 a 1995, 1995/96, 1996/97) entram; a tabela entra quando
  existe, marcada como parcial (1985, 1992, 1997/98, 2004); os jogos parciais (1986, 1998/99 a 2006) entram como estão;
- os rótulos são os das páginas da RSSSF, mesmo mistos (a "2005/06" é a temporada de 2005; a "2013/14" vem antes da
  2014, e a 2015 é a página malaw2015a);
- Berec Power Pack (campeão de 1983) e MDC United são o mesmo clube ("Berec Power Pack were renamed MDC United", 1986).
Ficam de fora a 2026 (em andamento), as copas, as ligas regionais (a 2ª divisão) e os play-offs de acesso.

Temporadas: ano civil de 1983 a 1995; duas metades de 1995/96 a 2002/03; 2004, 2005/06 (fevereiro a dezembro de 2005),
2006, 2007, 2008; duas metades de 2009/10 a 2013/14; ano civil de 2014 a 2019; 2020/21 (novembro de 2020 a outubro de
2021); ano civil de 2022 a 2025.

Fontes dos jogos por edição: a página de cada temporada da RSSSF (malaw83 ... malaw87, malaw92, malaw96 ... malaw99,
malaw00 ... malaw09, malaw2011 ... malaw2025, malaw2015a). trechos: [(página, linha inicial, linha final)]; linha inicial
0: logo depois do título da Super League; linha final None: a copa ou outra competição (FIM_PADRAO, ler_rsssf.FIM_SEMPRE).
O ogol ("Liga do Maláui") tem os jogos de 2017 a 2025 (sem 2022): 2ª fonte (data e placar), casado em outras_fontes.
"""
from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent.parent
SLUG = "mwi-1"
PASTA_DADOS = RAIZ / "data" / "coleta" / SLUG
PACOTE = PASTA_DADOS / "pacote"
RELATORIO = RAIZ / "docs" / "coleta" / f"{SLUG}.md"

# título que encerra o trecho da Super League numa página de temporada: as copas ou outra competição (as notas "NB: ..."
# não)
FIM_PADRAO = (r"^(?![\d\s])(?!NB\b)(?:[^\[(]*\b(?-i:Cup|Cups|Shield|Trophy|Second Level|Lower Levels|Regional)\b|"
              r"list of champions|About this document)")


@dataclass
class Edicao:
    temporada: str                      # "1983", "1995/96", "2025"
    ano_inicio: int
    ano_fim: int
    trechos: list[tuple[str, int, int | None]]
    nome_oficial: str
    campeao_rsssf: str = ""
    obs: str = ""
    fases: list[tuple[str, str]] = field(default_factory=list)
    nomes: dict[str, str] = field(default_factory=dict)
    soma_de: list[str] = field(default_factory=list)              # (não usado)
    wiki: int | None = None                                       # (não usado)
    hist: str = ""                                                # (não usado)
    ogol: int | None = None                                       # (o ogol não é a base de nenhuma edição)
    espn: tuple[str, str] | None = None                           # (não usado)
    tabelas: list[tuple[str, int, int | None]] = field(default_factory=list)
    matriz: str | None = None
    parcial: tuple[str, int, int] | None = None
    cancelada: str = ""
    incompleta: str = ""
    sistema: tuple[int, int, int] = (3, 1, 0)
    ogol_id: int | None = None                                    # edição do ogol (2ª fonte: data e placar)
    ogol_fases: dict[str, tuple[str, str]] = field(default_factory=dict)

    @property
    def pontos(self) -> tuple[int, int, int]:
        return self.sistema

    @property
    def pontos_vitoria(self) -> int:
        return self.pontos[0]

    @property
    def sem_jogos(self) -> bool:
        return not self.trechos and self.ogol is None and self.matriz is None


_LISTA = ([str(a) for a in range(1983, 1996)]
          + ["1995/96", "1996/97", "1997/98", "1998/99", "1999/00", "2000/01", "2001/02", "2002/03"]
          + ["2004", "2005/06", "2006", "2007", "2008"]
          + ["2009/10", "2010/11", "2011/12", "2012/13", "2013/14"]
          + [str(a) for a in range(2014, 2020)] + ["2020/21"] + [str(a) for a in range(2022, 2026)])
# página da RSSSF de cada temporada (de 1988 a 1991 e de 1993 a 1995 não há página: só o campeão da lista)
_PAG = {"1983": "malaw83", "1984": "malaw84", "1985": "malaw85", "1986": "malaw86", "1987": "malaw87",
        "1992": "malaw92", "1995/96": "malaw96", "1996/97": "malaw97", "1997/98": "malaw98", "1998/99": "malaw99",
        "1999/00": "malaw00", "2000/01": "malaw01", "2001/02": "malaw02", "2002/03": "malaw03", "2004": "malaw04",
        "2005/06": "malaw05", "2006": "malaw06", "2007": "malaw07", "2008": "malaw08", "2009/10": "malaw09",
        "2010/11": "malaw2011", "2011/12": "malaw2012", "2012/13": "malaw2013", "2013/14": "malaw2014",
        "2014": "malaw2015", "2015": "malaw2015a"}
_PAG.update({str(a): f"malaw{a}" for a in range(2016, 2020)})
_PAG.update({"2020/21": "malaw2020"})
_PAG.update({str(a): f"malaw{a}" for a in range(2022, 2026)})
# rótulo da lista de campeões da RSSSF -> rótulo da edição (a lista já usa os mesmos rótulos)
ROTULO_LISTA: dict[str, str] = {}


def _nome(t: str) -> str:
    return "National Playoff" if t in ("1983", "1984", "1985") else "Super League of Malawi"


def _edicao(t: str) -> Edicao:
    a0 = int(t[:4])
    a1 = int(t[:2] + t[-2:]) if "/" in t else a0
    if a1 < a0:
        a1 += 100
    pg = _PAG.get(t, "")
    return Edicao(t, a0, a1, [(pg, 0, None)] if pg else [], _nome(t))


EDICOES: list[Edicao] = [_edicao(t) for t in _LISTA]
_POR = {e.temporada: e for e in EDICOES}

# ------------------------------------------------------------------------------------------------ de 1983 a 1997/98
# 1983 e 1984 (National Playoff): a página só traz os participantes e o campeão
for _t, _txt in (("1983", "a página só traz os participantes (Berec Power Pack e Limbe Leaf Wanderers, de Blantyre; "
                          "Civil Service United e CDCC, de Lilongwe) e o campeão (Berec Power Pack, \"won all four "
                          "matches\")"),
                 ("1984", "a página só traz os participantes (Bata Bullets e Limbe Leaf Wanderers, de Blantyre; Civil "
                          "Service United e Silver Strikers, de Lilongwe; \"double round robin\") e o campeão (Limbe "
                          "Leaf Wanderers)")):
    _POR[_t].trechos, _POR[_t].obs = [], _txt
# 1985: só os dois primeiros ("Top Final Table: 1.Silver Strikers / 2.Limbe Leaf Wanderers")
_POR["1985"].trechos = []
_POR["1985"].parcial = ("malaw85", 21, 25)
_POR["1985"].obs = ("a página só traz os seis participantes (dois de Blantyre, dois de Lilongwe e dois do Norte) e os "
                    "dois primeiros (Silver Strikers e Limbe Leaf Wanderers)")
# 1986: um jogo só (1ª rodada) e a "Reported Final Table" (21 jogos por clube, três turnos)
_POR["1986"].trechos = [("malaw86", 12, 40)]
_POR["1986"].incompleta = "jogos incompletos (a página só traz um jogo da 1ª rodada)"
_POR["1986"].obs = ("a classificação é a \"Reported Final Table\" da página (8 clubes, 21 jogos cada); o Red Lions não "
                    "apareceu nos últimos dez jogos (\"all awarded 0-2 against them\")")
# 1987: a tabela da página (só os pontos, do jornal Notícias de 9/10/1987) põe o Wanderers em 1º; a lista da RSSSF e as
# três Wikipédias dão o CIVO United (decisão do Guilherme, 23/12: o CIVO campeão, sem a tabela)
_POR["1987"].trechos = []
_POR["1987"].obs = ("só o campeão (CIVO United, pela lista da RSSSF e pelas Wikipédias): a tabela da página (do jornal "
                    "Notícias de 9/10/1987, só com os pontos) põe o Wanderers em 1º (26 pontos, contra 23 do CIVO) e diz "
                    "\"other sources claim Civo won the championship?!\"; fica de fora (decisão do Guilherme, 23/12)")
for _t in ("1988", "1989", "1990", "1991", "1993", "1994", "1995"):
    _POR[_t].obs = "a RSSSF não tem página da temporada: só o campeão da lista"
# 1992: a tabela do 1º turno, só com os jogos e os pontos ("not known whether a second round was played")
_POR["1992"].trechos = []
_POR["1992"].parcial = ("malaw92", 12, 26)
_POR["1992"].obs = ("a classificação é a tabela da página, de 11 jogos (o 1º turno), só com os pontos: \"it is not known "
                    "whether a second round of 11 matches was played. Bata Bullets won the championship\"")
# 1995/96 e 1996/97: só os participantes e o campeão
_POR["1995/96"].trechos = []
_POR["1995/96"].obs = "a página só traz os 12 participantes (o Spearhead rebaixado) e o campeão (Silver Strikers)"
_POR["1996/97"].trechos = []
_POR["1996/97"].obs = ("a página só traz os 12 participantes e o campeão (\"Limbe Leaf Wanderers\"; a lista: Telecom "
                       "Wanderers, o mesmo clube)")
# 1997/98: tabela incompleta (25 a 30 jogos por clube) com o Bata Bullets em 1º, mas "Champions: Wanderers"
_POR["1997/98"].trechos = []
_POR["1997/98"].parcial = ("malaw98", 12, 30)
_POR["1997/98"].obs = ("a tabela da página está incompleta (25 a 30 jogos por clube) e põe o Bata Bullets em 1º (66 pontos "
                       "em 29 jogos, contra 65 do Telecom Wanderers em 26); a página diz \"Champions: Wanderers\", como a "
                       "lista e a Wikipédia: o Wanderers fica em 1º")

# ------------------------------------------------------------------------------------------------ de 1998/99 a 2006
# 1998/99: a tabela final e a matriz do 2º turno ("Results from second half of the season", parcial)
_POR["1998/99"].trechos = [("malaw99", 12, 32)]
_POR["1998/99"].matriz = "malaw99"
_POR["1998/99"].incompleta = "jogos incompletos (só parte do 2º turno, pela matriz da página)"
_POR["1998/99"].obs = "a página só traz a tabela final e parte dos jogos do 2º turno (uma matriz com células em branco)"
# 1999/00 a 2006: a tabela final e os jogos conhecidos ("Known scores", "Known results")
for _t in ("1999/00", "2000/01", "2001/02", "2002/03", "2004", "2005/06", "2006"):
    _POR[_t].incompleta = "jogos incompletos (só os resultados que a página traz)"
_POR["1999/00"].obs = ("a liga tinha 13 clubes (24 jogos cada); a página só traz os jogos conhecidos (\"Known scores\") e "
                       "a tabela final; o play-off do rebaixamento (ADMARC Tigers e ACT Stars) fica de fora")
_POR["2000/01"].obs = "o play-off do rebaixamento (o CIVO United, 13º, \"saved themselves in the playoffs\") fica de fora"
_POR["2001/02"].obs = ("o play-off dos três últimos com os regionais não decidiu nada: a liga passou a 16 clubes e ninguém "
                       "caiu (\"no teams were relegated\")")
# 2004: sem tabela final completa ("Top of Final Table": a ordem de parte dos clubes, sem os números)
_POR["2004"].parcial = ("malaw04", 368, 384)
_POR["2004"].obs = ("a página não tem a tabela final completa, só o \"Top of Final Table\" (a ordem de 8 dos 14 clubes, sem "
                    "os números); caíram o MZADD Rangers (saiu da liga no meio da temporada) e o Illovo; o Super ESCOM "
                    "e o DWASCO ficaram com a saída do MDC United e a renúncia do Eagles Beaks")
_POR["2005/06"].obs = ("é a temporada de fevereiro a dezembro de 2005 (o rótulo da página é \"2005/06\"); a \"final\" "
                       "CIVO United x Big Bullets de 18/12 não foi jogada e foi dada como derrota para os dois")
for _t, _pg, _fim in (("1999/00", "malaw00", 190), ("2000/01", "malaw01", 272), ("2001/02", "malaw02", 124),
                      ("2002/03", "malaw03", 312), ("2004", "malaw04", 411), ("2005/06", "malaw05", 432),
                      ("2006", "malaw06", 355)):
    _POR[_t].trechos = [(_pg, 12, _fim)]

# a 2005/06 é a temporada de 2005 (fevereiro a dezembro): ver ler_rsssf.ANO_UNICO


# ----------------------------------------------------------------------------------------------------- edições do ogol
# o ogol rotula com o ano de início e o de fim, deslocado: o "2016/17" é a 2017 ("super-league-2017"), o "2017/18" a 2018,
# o "2018/19" a 2019, o "2021/22" a 2022 (sem jogos); 2020/21, 2023, 2024 e 2025 com o mesmo rótulo. Antes de 2017 o ogol
# não tem jogos (e a "2019/20" dele não corresponde a nenhuma temporada da RSSSF)
_OGOL_ROTULO = {"2017": "2016/17", "2018": "2017/18", "2019": "2018/19", "2022": "2021/22"}


def _liga_ogol() -> None:
    import json
    arq = PASTA_DADOS / "ogol" / "edicoes.json"
    if not arq.exists():
        return
    por_nome = {x["nome"]: x["id"] for x in json.loads(arq.read_text(encoding="utf-8"))}
    for e in EDICOES:
        if e.ano_inicio >= 2017:
            e.ogol_id = por_nome.get(_OGOL_ROTULO.get(e.temporada, e.temporada))


_liga_ogol()
