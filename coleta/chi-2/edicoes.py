"""Edições da 2ª divisão chilena (chi-2): o 2º nível de cada época (escopo A, aprovado pelo Guilherme em 16/12/2026), 89
edições de 1935 a 2026.

- Serie B (1935-1941; sem torneio em 1939): a divisão de baixo da liga profissional (lista de campeões da RSSSF,
  chile2champ.html);
- División de Ascenso (1943-1948) e División de Honor Amateur, DIVHA (1949-1951): D-199 B (Guilherme, 23/12/2026). A
  División de Ascenso foi da Asociación Central de Football até 1945 (o campeão Iberia subiu em 1945) e depois da Asociación
  de Football de Santiago, amadora; a DIVHA (Federación de Football de Chile, 1949-1953) era a maior divisão fora do
  profissional enquanto não houve 2ª profissional (o campeão de 1949 subiu, fundido ao Badminton no Ferrobádminton). A
  lista da RSSSF chama 1943-1949 de DIVHA e não tem 1946 nem 1950-1951 ("not held"): 1946 (Fortín Mapocho), 1950
  (Maestranza Central) e 1951 (Thomas Bata = Soinca Bata) vêm dos historiais das Wikipédias em espanhol e em inglês
  (com notas de La Nación e o Almanaque de Gatica);
- Segunda División (1952-1995), Primera B (1996-2024) e Liga de Ascenso (2025 em diante): uma edição por título da lista
  da RSSSF (até 2020) e do historial do artigo "Liga de Ascenso de Chile" da Wikipédia em espanhol (2021 a 2026, D-30).
  1997 teve dois torneios com campeão (Apertura e Clausura); 2013 e 2017, os torneios de Transición, à parte. O
  "Campeonato de Apertura de la Segunda División" (1969-1990, sem título) fica de fora.
A "Segunda División Profesional" (2012 em diante) é o 3º nível: fica de fora, como a Tercera División.

Fontes dos jogos por edição:
- trechos: [(página da RSSSF, linha inicial, linha final)] na seção da 2ª divisão das páginas anuais da chi-1
  (data/coleta/chi-1/rsssf/, só leitura), com as linhas do texto puro (rsssf_sul.texto);
- wiki: chave da página da Wikipédia em espanhol (data/coleta/chi-2/wikipedia/es_<chave>.txt); wiki_fases "*": a
  Wikipédia é a base e da RSSSF ficam só as fases que ela não tem (de 2012 em diante a RSSSF só resume a Primera B);
- tabelas: trechos da RSSSF lidos só pelas tabelas (edições sem jogos).
"""
from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent.parent
SLUG = "chi-2"
PASTA_DADOS = RAIZ / "data" / "coleta" / SLUG
PASTA_CHI1 = RAIZ / "data" / "coleta" / "chi-1" / "rsssf"
PACOTE = PASTA_DADOS / "pacote"
RELATORIO = RAIZ / "docs" / "coleta" / f"{SLUG}.md"

# título que encerra o trecho numa página (quando a edição não diz a linha final)
# ("Second Level Cup": a copa da 2ª divisão, depois da liga nas páginas de 1984, 1986 e 1990)
FIM_PADRAO = (r"^(Third (Level|Division)|Tercera|Segunda Divisi[oó]n Profesional|Copa |list of|About this document|"
              r"Second Level Cup)")


@dataclass
class Edicao:
    temporada: str                      # "1935", "1997 Apertura", "2013 Transición", "2013/14"
    ano_inicio: int
    ano_fim: int
    trechos: list[tuple[str, int, int | None]]
    nome_oficial: str
    campeao_rsssf: str = ""             # como está em chile2champ.html ("" = o da lista pela temporada)
    obs: str = ""
    fases: list[tuple[str, str]] = field(default_factory=list)   # (regex do título, nome da fase), além do padrão
    nomes: dict[str, str] = field(default_factory=dict)          # grafia -> clube, quando a regra geral erra nesta edição
    soma_de: list[str] = field(default_factory=list)              # (não usado; mantido para o código comum)
    wiki: str | None = None             # chave da página da Wikipédia em espanhol
    wiki_fases: set[str] | str | None = None   # com trechos: fases que vêm da Wikipédia ("*": todas as que ela tem)
    hist: str = ""                      # (não usado)
    ogol: int | None = None             # (não usado)
    espn: tuple[str, str] | None = None  # (não usado)
    tabelas: list[tuple[str, int, int | None]] = field(default_factory=list)   # trechos lidos só pelas tabelas
    ranking: tuple[str, int, int] | None = None   # (não usado)
    torneio: str = ""                   # (não usado)
    chave_wiki: str = ""                # página da Wikipédia da ficha (campeão, vice, artilheiro), quando não é a temporada

    @property
    def pontos_vitoria(self) -> int:
        """2 pontos até 1994; 3 a partir de 1995 (como na 1ª divisão)."""
        return 3 if self.ano_inicio >= 1995 else 2

    @property
    def sem_jogos(self) -> bool:
        return not self.trechos and self.wiki is None


def _e(temporada, ini, fim, trechos, nome, **kw):
    return Edicao(temporada, ini, fim, trechos, nome, **kw)


_SD, _PB = "Segunda División", "Primera B"
_SO_CAMPEAO = "só o campeão (lista da RSSSF); sem jogos nas fontes"
# seção da 2ª divisão nas páginas anuais da RSSSF (1952-1983, 1987-1991, 1996-2011)
# (de 1969 a 1983 a seção abre com o "Campeonato de Apertura", sem título, e a copa curta de 1983: o trecho começa no
# "Campeonato Oficial")
# (1962, 1996 e 1998: o trecho para antes do nível de baixo da página, "Regional Zona Central (Fourth Level)",
# "Chile Third Division", "Chile Third Level")
_TRECHOS = {
    1952: ("chile52", 309, 474), 1953: ("chile53", 282, 441), 1954: ("chile54", 422, 602), 1955: ("chile55", 422, 592),
    1956: ("chile56", 286, 455), 1957: ("chile57", 301, 536), 1958: ("chile58", 387, 621), 1959: ("chile59", 372, 595),
    1960: ("chile60", 412, 635), 1961: ("chile61", 386, 624), 1962: ("chile62", 485, 703), 1963: ("chile63", 434, 718),
    1964: ("chile64", 434, 836), 1965: ("chile65", 437, 840), 1966: ("chile66", 434, 788), 1967: ("chile67", 434, 724),
    1968: ("chile68", 662, 1139), 1969: ("chile69", 710, 997), 1970: ("chile70", 912, 1205), 1971: ("chile71", 619, 902),
    1972: ("chile72", 433, 832), 1973: ("chile73", 434, 717), 1974: ("chile74", 1045, 1352), 1975: ("chile75", 583, 937),
    1976: ("chile76", 473, 1039), 1977: ("chile77", 467, 936), 1978: ("chile78", 863, 1416), 1979: ("chile79", 921, 1476),
    1980: ("chile80", 984, 1629), 1981: ("chile81", 892, 1536), 1982: ("chile82", 929, 1571), 1983: ("chile83", 1646, 2378),
    1996: ("chile96", 798, 1177), 1998: ("chile98", 604, 1002), 1999: ("chile99", 730, 1373), 2000: ("chile00", 845, 1321),
    2001: ("chile01", 721, 1208), 2002: ("chile02", 1138, 2204), 2003: ("chile03", 1226, 2141), 2004: ("chile04", 1424, 2372),
    2005: ("chile05", 1409, 2262), 2006: ("chile06", 1360, 2073), 2007: ("chile07", 1479, 2218), 2008: ("chile08", 1447, 2334),
    2009: ("chile09", 1454, 2443), 2010: ("chile2010", 1428, 2217), 2011: ("chile2011", 1032, 1514),
}
# resumo da Primera B nas páginas de 2012 em diante (tabelas e o playoff de promoção): a Wikipédia é a base
_RESUMO = {"2012": ("chile2012", 200, 301), "2013/14": ("chile2014", 690, 760), "2014/15": ("chile2015", 741, 771),
           "2015/16": ("chile2016", 664, 761), "2016/17": ("chile2017", 588, 624), "2017 Transición": ("chile2017a", 340, 389),
           "2018": ("chile2018", 562, 631), "2019": ("chile2019", 610, 664), "2020": ("chile2020", 656, 718),
           "2021": ("chile2021", 687, 746), "2022": ("chile2022", 549, 619), "2023": ("chile2023", 574, 648),
           "2024": ("chile2024", 788, 865), "2025": ("chile2025", 118, 189)}
def _secao_2a(pagina: str) -> tuple[str, int, int]:
    """CHI2-003, CHI2-004 (24/12/2026): o trecho da 2ª divisão nas páginas de 1984 a 1991 começa no título "Segunda
    División" e vai até a primeira linha do FIM_PADRAO depois dele, haja jogo ou não (1986 só tem tabelas antes da "Second
    Level Cup"); antes eram faixas fixas de linhas. Dá as mesmas linhas de antes nas 8 páginas."""
    import re
    import sys
    sys.path.insert(0, str(RAIZ / "coleta" / "comum-sulamerica"))
    import rsssf_sul
    ls = rsssf_sul.texto(PASTA_CHI1 / f"{pagina}.html")
    ini = next(i for i, l in enumerate(ls) if re.match(r"^Segunda Divisi[oó]n\b", l.strip()))
    fim = next(i for i in range(ini + 1, len(ls)) if re.match(FIM_PADRAO, ls[i].strip(), re.I))
    return (pagina, ini, fim)


_TRECHOS.update({a: _secao_2a(p) for a, p in ((1984, "chilecup84"), (1985, "chilecup85"), (1986, "chilecup86"),
                                                (1987, "chile87"), (1988, "chile88"), (1989, "chile89"),
                                                (1990, "chile90"), (1991, "chile91"))})
# RC5-391 (29/12/2026): os vices de 1935-1941 vêm dos historiais das Wikipédias (CHI2-020); o de 1947 só da lista da RSSSF
_SERIE_B = ("a divisão de baixo da liga profissional; campeão pela lista da RSSSF e vice pelos historiais das Wikipédias "
            "em espanhol e em inglês (a RSSSF só dá o campeão; CHI2-020)")
_ASC = ("División de Ascenso (Asociación Central de Football até 1945, depois a Asociación de Football de Santiago, "
        "amadora); o campeão de 1945 subiu à 1ª divisão. A RSSSF a chama de División de Honor Amateur (D-199 B)")
_DIVHA = ("División de Honor Amateur (Federación de Football de Chile, 1949-1953): a maior divisão fora do profissional "
          "enquanto não houve 2ª profissional; o campeão de 1949 subiu (D-199 B)")
_WIKI_ANT = "campeão pelos historiais das Wikipédias em espanhol e em inglês (a lista da RSSSF diz \"not held\"; D-199 B)"
EDICOES: list[Edicao] = [
    *[_e(str(a), a, a, [], f"Serie B {a}", obs=_SERIE_B) for a in (1935, 1936, 1937, 1938, 1940, 1941)],
    *[_e(str(a), a, a, [], f"División de Ascenso {a}", obs=_ASC) for a in (1943, 1944, 1945)],
    _e("1946", 1946, 1946, [], "División de Ascenso 1946", campeao_rsssf="Fortín Mapocho", obs=_ASC + "; " + _WIKI_ANT),
    _e("1947", 1947, 1947, [], "División de Ascenso 1947",
       obs=_ASC + "; vice Walter Müller só pela lista da RSSSF (fonte única: as Wikipédias não dão o vice de 1947)"),
    _e("1948", 1948, 1948, [], "División de Ascenso 1948", obs=_ASC),
    _e("1949", 1949, 1949, [], "División de Honor Amateur 1949", obs=_DIVHA),
    _e("1950", 1950, 1950, [], "División de Honor Amateur 1950", campeao_rsssf="Maestranza Central", obs=_DIVHA + "; " + _WIKI_ANT),
    _e("1951", 1951, 1951, [], "División de Honor Amateur 1951", campeao_rsssf="Thomas Bata", obs=_DIVHA + "; " + _WIKI_ANT),
    *[_e(str(a), a, a, [_TRECHOS[a]], f"{_SD} {a}") for a in range(1952, 1984)],
    # CHI2-003 (24/12/2026): 1984-1986 com as tabelas das duas zonas e das liguillas e os jogos das finais (antes só as
    # tabelas, e a classificação era a da Zona Norte)
    *[_e(str(a), a, a, [_TRECHOS[a]], f"{_SD} {a}", obs="a fase regular e as liguillas só com as tabelas; jogos das "
         "finais (RSSSF)") for a in range(1984, 1987)],
    *[_e(str(a), a, a, [_TRECHOS[a]], f"{_SD} {a}", obs="a fase regular só com as tabelas; jogos das liguillas (RSSSF)")
      for a in range(1987, 1992)],
    _e("1992", 1992, 1992, [], f"{_SD} 1992", obs=_SO_CAMPEAO),
    _e("1993", 1993, 1993, [], f"{_SD} 1993", tabelas=[("chile93", 696, 729)], obs="só as tabelas (RSSSF)"),
    _e("1994", 1994, 1994, [], f"{_SD} 1994", tabelas=[("chile94", 730, 756)], obs="só as tabelas (RSSSF)"),
    _e("1995", 1995, 1995, [], f"{_SD} 1995", tabelas=[("chile95", 385, 415)], obs="só as tabelas (RSSSF)"),
    _e("1996", 1996, 1996, [_TRECHOS[1996]], f"{_PB} 1996"),
    _e("1997 Apertura", 1997, 1997, [("chile97", 495, 697)], f"{_PB} 1997 (Torneo Apertura)", chave_wiki="1997-A"),
    _e("1997 Clausura", 1997, 1997, [("chile97", 703, 896)], f"{_PB} 1997 (Torneo Clausura)", chave_wiki="1997-C"),
    *[_e(str(a), a, a, [_TRECHOS[a]], f"{_PB} {a}") for a in range(1998, 2012)],
    _e("2012", 2012, 2012, [_RESUMO["2012"]], f"{_PB} 2012", wiki="2012", wiki_fases="*",
       obs="a RSSSF e a Wikipédia só têm as tabelas e as fases finais"),
    _e("2013 Transición", 2013, 2013, [("chile2013", 763, 1037)], f"{_PB} 2013 (Torneo de Transición)", chave_wiki="2013-T"),
    *[_e(f"{a}/{(a + 1) % 100:02d}", a, a + 1, [_RESUMO[f"{a}/{(a + 1) % 100:02d}"]], f"{_PB} {a}/{(a + 1) % 100:02d}",
         wiki=f"{a}-{(a + 1) % 100:02d}", wiki_fases="*") for a in range(2013, 2017)],
    _e("2017 Transición", 2017, 2017, [_RESUMO["2017 Transición"]], f"{_PB} 2017 (Torneo de Transición)", wiki="2017-T",
       wiki_fases="*"),
    *[_e(str(a), a, a, [_RESUMO[str(a)]], f"{_PB} {a}", wiki=str(a), wiki_fases="*") for a in range(2018, 2025)],
    _e("2025", 2025, 2025, [_RESUMO["2025"]], "Liga de Ascenso 2025", wiki="2025", wiki_fases="*",
       campeao_rsssf="Universidad de Concepción", obs="campeão pela Wikipédia em espanhol (a lista da RSSSF vai até 2020)"),
    _e("2026", 2026, 2026, [], "Liga de Ascenso 2026", wiki="2026", campeao_rsssf="Cobreloa",
       obs="campeão pela Wikipédia em espanhol (a lista da RSSSF vai até 2020; D-30: a temporada terminou em 13/12/2026)"),
]
# CHI2-007 (24/12/2026): de 2019 em diante a "Liguilla de Promoción" (o "Promotion Playoff" da RSSSF) é interna da 2ª
# divisão (do 2º ao 7º da tabela; o vencedor ganha a 2ª vaga): não é a promoção contra a 1ª. A 1ª rodada ("First Round",
# 2023-2025) vira quartas de final; a final da promoção de 2019 (o 2º da tabela contra o vencedor da liguilla) é a "Final
# da promoção"
for _ed, _f in (("2019", [(r"^Promotion Final", "Final da promoção")]),
                ("2023", [(r"^First Round", "Quartas de final")]), ("2024", [(r"^First Round", "Quartas de final")]),
                ("2025", [(r"^First Round", "Quartas de final")])):
    next(x for x in EDICOES if x.temporada == _ed).fases = _f
# CHI2-003: a final de 1985 escreve "Transandino" (o Trasandino de Los Andes das tabelas)
next(x for x in EDICOES if x.temporada == "1985").nomes = {"Transandino": "Trasandino"}
# 2021 a 2024: o campeão da lista da Wikipédia (a lista da RSSSF vai até 2020, com 2021 em branco)
for _ed, _c in (("2021", "Coquimbo Unido"), ("2022", "Magallanes"), ("2023", "Cobreloa"), ("2024", "Deportes La Serena")):
    next(x for x in EDICOES if x.temporada == _ed).campeao_rsssf = _c
assert len(EDICOES) == 92, len(EDICOES)   # 89 + 1946, 1950 e 1951 (D-199 B)
# CHI2-015 (25/12/2026): temporadas que terminaram no ano seguinte. As liguillas de 1987 a 1990 foram em janeiro e fevereiro
# do ano seguinte (RSSSF: "Segunda División 1988/89", "1989/90", "1990/91"; a de 1987 em fevereiro de 1988, depois da 1ª
# divisão de 1987), a liguilla de 2019 em janeiro de 2020 ("Promotion Playoff (in 2020)"; foto "Deportes La Serena v Deportes
# Temuco 20200124" na es), a de 2020 em janeiro e fevereiro de 2021 e a promoção de 2021 em janeiro de 2022 (es). Com o
# ano_fim, o leitor comum põe as datas de janeiro a junho no ano seguinte (a fase regular desses anos não tem jogos da RSSSF:
# 1987-1990 só com as tabelas; 2019-2021 com os jogos da Wikipédia)
for _ed in ("1987", "1988", "1989", "1990", "2019", "2020", "2021"):
    _x = next(x for x in EDICOES if x.temporada == _ed)
    _x.ano_fim = _x.ano_inicio + 1
# 1974: a lista da RSSSF (chile2champ) dá o Everton; a página da temporada da própria RSSSF (chile74, "Final Table": Santiago
# Morning "Champions", Everton 2º) e a Wikipédia em espanhol (as duas finais, com a revista Estadio) dão o Santiago Morning
_74 = next(x for x in EDICOES if x.temporada == "1974")
_74.campeao_rsssf = "Santiago Morning"
_74.obs = ("campeão Santiago Morning pela página da temporada da RSSSF (chile74) e pela Wikipédia em espanhol; a lista de "
           "campeões da RSSSF dá o Everton, que foi o vice")
