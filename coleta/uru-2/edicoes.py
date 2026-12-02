"""Edições da 2ª divisão uruguaia (uru-2): a 2ª divisão de cada época, de 1903 a 2025 (escopo A, ok do Guilherme em 02/12/2026).

- Segunda División (1903-1914): reservas dos clubes da 1ª misturados com primeiros times; 1904 sem torneio (guerra civil).
- Divisional Intermedia (1915-1931): 1925 não terminou, 1926 não foi jogada (Laudo Serrato), 1930 sem torneio.
- Liga Uruguaya de Football Amateur (1932-1934): com o profissionalismo, os clubes da Intermedia jogaram a Primera División
  da liga amadora, o 2º nível de fato (a Intermedia da liga amadora era o 3º); 1935 sem torneio.
- Divisional Intermedia (1936-1941), de novo ligada à 1ª (repescagem contra o último da 1ª de 1937 a 1940).
- Primera "B" / Segunda División Profesional (1942-2025): uma edição por título da lista da RSSSF (uru2champ.html), mais
  1948 (abandonado, sem campeão) e o torneio de transição de 2016. Calendário europeu de 2006/07 a 2015/16 (a lista da RSSSF
  põe o ano do fim: 2010 = 2009/10); 2006 foi o "Torneo Especial" do 1º semestre.

Antes de 1942 só há o campeão (listas da Wikipédia em espanhol): as edições entram sem jogos.
Fontes dos jogos por edição:
- trechos: [(página da RSSSF, linha inicial, linha final)] na seção da 2ª divisão das páginas anuais da uru-1
  (data/coleta/uru-1/rsssf/, só leitura): 1942-1956, 1965, 1969, 1983-1998 e 2009/10-2025;
- wiki: chave da página da Wikipédia em espanhol (data/coleta/uru-2/wikipedia/es_<chave>.txt): base de 1960, 1970, 2005 e
  2006; nas edições com trechos, só as tabelas (conferência) e as fases de wiki_fases;
- tabelas: trechos da RSSSF lidos só pelas tabelas (1957-1959).
"""
from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent.parent
SLUG = "uru-2"
PASTA_DADOS = RAIZ / "data" / "coleta" / SLUG
PASTA_URU1 = RAIZ / "data" / "coleta" / "uru-1" / "rsssf"
PACOTE = PASTA_DADOS / "pacote"
RELATORIO = RAIZ / "docs" / "coleta" / f"{SLUG}.md"

# título que encerra o trecho numa página (quando a edição não diz a linha final)
FIM_PADRAO = (r"^(Third Level|Tercera|Intermedia|Divisi[oó]n Extra|Divisional Extra|Segunda Divisi[oó]n (B|Amateur)|Segunda Divisional|"
              r"Primera Divisi[oó]n Amateur|Primera Divisional Amateur|Divisional [CD]\b|Uruguay Third Level|Uruguay LMAF|"
              r"Liga Metropolitana|Divisi[oó]n de Aficionados|OFI \d{4}|Promotion/Relegation Playoffs? 2nd/3rd|"
              r"Since this leaves the second division|About this document|list of|\d{4}(/\d{2})?\.$)")


@dataclass
class Edicao:
    temporada: str                      # "1903", "1932 Liga Amateur", "2009/10", "2016"
    ano_inicio: int
    ano_fim: int
    trechos: list[tuple[str, int, int | None]]
    nome_oficial: str
    campeao_rsssf: str = ""             # campeão como na fonte da lista ("" = o da RSSSF pela temporada)
    obs: str = ""
    fases: list[tuple[str, str]] = field(default_factory=list)   # (regex do título, nome da fase), além do padrão
    nomes: dict[str, str] = field(default_factory=dict)          # grafia -> clube, quando a regra geral erra nesta edição
    soma_de: list[str] = field(default_factory=list)              # (não usado; mantido para o código comum)
    wiki: str | None = None             # chave da página da Wikipédia em espanhol
    wiki_fases: set[str] | None = None  # com trechos: fases que vêm só da Wikipédia (None: nenhuma)
    hist: str = ""                      # (não usado)
    ogol: int | None = None             # (não usado: o ogol só tem a 1ª divisão)
    espn: tuple[str, str] | None = None  # (não usado: a liga uru.2 da ESPN não tem jogos)
    tabelas: list[tuple[str, int, int | None]] = field(default_factory=list)   # trechos lidos só pelas tabelas
    ranking: tuple[str, int, int] | None = None   # (não usado na uru-2)
    vice: str = ""                      # vice da lista da Wikipédia (antes de 1942)
    so_campeao: bool = False            # edição sem jogos nem tabela: só o campeão
    so_tabelas: bool = False            # a página da Wikipédia só tem as tabelas (2005, 2006): edição sem jogos

    @property
    def pontos_vitoria(self) -> int:
        """2 pontos até 1994; 3 a partir de 1995 (como na 1ª divisão)."""
        return 3 if self.ano_inicio >= 1995 else 2

    @property
    def sem_jogos(self) -> bool:
        return self.so_tabelas or (not self.trechos and self.wiki is None)


def _e(temporada, ini, fim, trechos, nome, **kw):
    return Edicao(temporada, ini, fim, trechos, nome, **kw)


_W = "lista de campeões da Wikipédia em espanhol"
EDICOES: list[Edicao] = []
# Segunda División (1903-1914): "Segunda División de Uruguay (1903-1914)"
for _a, _c, _v in [(1903, "River Plate FC", ""), (1905, "River Plate FC", ""), (1906, "River Plate FC", ""),
                   (1907, "Bristol", ""), (1908, "Central", ""), (1909, "C.U.R.C.C. (II)", ""), (1910, "Nacional (II)", ""),
                   (1911, "Universal", ""), (1912, "Reformers", ""), (1913, "Independencia", ""), (1914, "Defensor", "Bristol")]:
    EDICOES.append(_e(str(_a), _a, _a, [], f"Segunda División {_a}", campeao_rsssf=_c, vice=_v, so_campeao=True,
                      obs=f"só o campeão ({_W}: Segunda División de Uruguay 1903-1914)" +
                          ("; o campeão é o segundo time (reservas) de um clube da 1ª" if "(II)" in _c else "")))
# Divisional Intermedia (1915-1931) e Liga Amateur (1932-1934): "Divisional Intermedia de Fútbol de Uruguay"
for _a, _c, _v in [(1915, "Dublin", ""), (1916, "Charley", ""), (1917, "Misiones", ""), (1918, "Belgrano", ""),
                   (1919, "Liverpool", "Misiones"), (1920, "Lito", ""), (1921, "Rampla Juniors", ""), (1922, "Bella Vista", "Fénix"),
                   (1923, "Racing", ""), (1924, "Capurro", ""), (1927, "Colón", ""), (1928, "Central", ""), (1929, "Racing", ""),
                   (1931, "Colón", "")]:
    EDICOES.append(_e(str(_a), _a, _a, [], f"Divisional Intermedia {_a}", campeao_rsssf=_c, vice=_v, so_campeao=True,
                      obs=f"só o campeão ({_W}: Divisional Intermedia)" + ("; o Colón não subiu (1932: profissionalismo)" if _a == 1931 else "")))
for _a, _c, _v in [(1932, "Misiones", ""), (1933, "Colón", "Progreso"), (1934, "Liverpool", "Montevideo Olimpia")]:
    EDICOES.append(_e(f"{_a} Liga Amateur", _a, _a, [], f"Liga Uruguaya de Football Amateur {_a} – Primera División",
                      campeao_rsssf=_c, vice=_v, so_campeao=True,
                      obs=f"só o campeão ({_W}: Liga Uruguaya de Football Amateur); com a 1ª divisão profissional (1932), os "
                          "clubes da Intermedia jogaram a Primera División da liga amadora, o 2º nível de fato"))
for _a, _c, _v in [(1936, "Liverpool", "Colón"), (1937, "Liverpool", "Cerro"), (1938, "Progreso", ""), (1939, "Progreso", "Cerro"),
                   (1940, "Cerro", ""), (1941, "Cerro", "")]:
    EDICOES.append(_e(str(_a), _a, _a, [], f"Divisional Intermedia {_a}", campeao_rsssf=_c, vice=_v, so_campeao=True,
                      obs=f"só o campeão ({_W}: Divisional Intermedia)" +
                          ("; não houve acesso" if _a in (1936, 1941) else "; o campeão perdeu a repescagem e não subiu" if _a in (1938, 1939, 1940) else "")))

# Primera "B" / Segunda División Profesional (1942-2025)
_RSSSF = {1942: ("uru42", 175, 295), 1943: ("uru43", 175, 330), 1944: ("uru44", 203, 323), 1945: ("uru45", 176, 295),
          1946: ("uru46", 175, 295), 1947: ("uru47", 192, 316), 1948: ("uru48", 124, 203), 1949: ("uru49", 176, 296),
          1950: ("uru50", 190, 322), 1951: ("uru51", 175, 327), 1952: ("uru52", 195, 327), 1953: ("uru53", 175, 346),
          1954: ("uru54", 175, 349), 1955: ("uru55", 175, 347), 1956: ("uru56", 175, 348), 1965: ("uru65", 165, 287),
          1969: ("uru69", 279, 396), 1983: ("uru83", 54, 148), 1984: ("uru84", 60, 151), 1985: ("uru85", 29, 123),
          1986: ("uru86", 33, 148), 1987: ("uru87", 31, 152), 1988: ("uru88", 44, 157), 1989: ("uru89", 30, 142),
          1990: ("uru90", 60, 172), 1991: ("uru91", 63, 159), 1992: ("uru92", 65, 254), 1993: ("uru93", 78, 196),
          1994: ("uru94", 397, 517), 1995: ("uru95", 448, 587), 1996: ("uru96", 596, 830), 1997: ("uru97", 395, 832),
          1998: ("uru98", 402, 1070)}
_TABELAS = {1957: ("uru57", 175, 265), 1958: ("uru58", 175, 264), 1959: ("uru59", 195, 288)}
_WIKI_B = {*range(1942, 1956), 1960, 1970, 1993, 1995}
for _a in range(1942, 2006):
    _nome = f"Primera División \"B\" {_a}" if _a < 1996 else f"Segunda División Profesional {_a}"
    _tr = [_RSSSF[_a]] if _a in _RSSSF else []
    _tab = [_TABELAS[_a]] if _a in _TABELAS else []
    _wk = str(_a) if _a in _WIKI_B or _a == 2005 else None
    _so = not _tr and not _tab and _wk is None
    EDICOES.append(_e(str(_a), _a, _a, _tr, _nome, wiki=_wk, wiki_fases=set() if _tr else None, tabelas=_tab, so_campeao=_so,
                      obs="só o campeão (nem a RSSSF nem a Wikipédia têm os jogos ou a tabela)" if _so else ""))
_POR = {e.temporada: e for e in EDICOES}
_POR["1948"].obs = "campeonato abandonado (greve dos jogadores); sem campeão"
# 1992: liguilha do acesso ("Promotion Playoff"; nos jogos, "Poromotion Round") e grupo do rebaixamento depois da 1ª fase
_POR["1992"].fases = [(r"^All Results", ""), (r"^(Promotion Playoff|Poromotion Round)", "Fase final"),
                      (r"^Relegation (Playoff|Round)", "Grupo do rebaixamento")]
_POR["2005"].so_tabelas = True
_POR["2005"].obs = "só as tabelas (Apertura, Clausura e anual) da Wikipédia em espanhol: nenhuma fonte tem os jogos"
EDICOES.append(_e("2006", 2006, 2006, [], "Segunda División Profesional 2006 – Torneo Especial", wiki="2006", so_tabelas=True,
                  obs="torneio especial do 1º semestre, de transição para o calendário europeu; só a tabela (Wikipédia em "
                      "espanhol): nenhuma fonte tem os jogos"))
for _a in range(2006, 2016):
    _t = f"{_a}/{(_a + 1) % 100:02d}"
    if _a < 2009:
        EDICOES.append(_e(_t, _a, _a + 1, [], f"Segunda División Profesional {_t}", so_campeao=True,
                          obs="só o campeão (nem a RSSSF nem a Wikipédia têm os jogos ou a tabela)"))
        continue
    EDICOES.append(_e(_t, _a, _a + 1, [], f"Segunda División Profesional {_t}", wiki=f"{_a}-{(_a + 1) % 100:02d}", wiki_fases=set()))
_ANUAL = {2009: ("uru2010", 880, 1429), 2010: ("uru2011", 857, 1279), 2011: ("uru2012", 778, 1312), 2012: ("uru2013", 771, 1326),
          2013: ("uru2014", 841, 1392), 2014: ("uru2015", 799, 1467), 2015: ("uru2016", 780, 1346)}
for _e_ in EDICOES:
    if _e_.ano_inicio in _ANUAL and "/" in _e_.temporada:
        _e_.trechos = [_ANUAL[_e_.ano_inicio]]
EDICOES.append(_e("2016", 2016, 2016, [("uru2016a", 366, 628)], "Segunda División Profesional 2016 – Torneo de Transición",
                  wiki="2016", wiki_fases=set(), obs="torneio de transição de volta ao calendário anual"))
_ANOS = {2017: ("uru2017", 1080, 1736), 2018: ("uru2018", 1034, 1569), 2019: ("uru2019", 1059, 1506), 2020: ("uru2020", 1175, 1638),
         2021: ("uru2021", 882, 1909), 2022: ("uru2022", 1097, 1708), 2023: ("uru2023", 1120, 1904), 2024: ("uru2024", 1044, 1821),
         2025: ("uru2025", 1046, 1813)}
for _a, _tr in _ANOS.items():
    EDICOES.append(_e(str(_a), _a, _a + 1 if _a == 2020 else _a, [_tr], f"Segunda División Profesional {_a}", wiki=str(_a),
                      wiki_fases=set(), obs="temporada esticada até 2021 pela pandemia" if _a == 2020 else ""))
