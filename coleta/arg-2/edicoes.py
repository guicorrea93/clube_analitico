"""Edições da 2ª divisão argentina (arg-2): uma por título, como na lista de campeões do segundo nível da RSSSF
(arg2champ.html, "Argentina - Second Level Champions and Winners").

Escopo (ok do Guilherme, 25/11/2026): a 2ª divisão de cada época, de 1899 a 2025, com o nome que a AFA deu em cada era:
- Segunda División (1899-1910), Intermedia (1911-1926), Primera División B (1927-1932), Segunda División (1933-1948),
  Primera B (1949-1985), Nacional B (1986/87-1995/96), Primera B Nacional (1996/97-2018/19) e Primera Nacional (2019/20 em
  diante). A AFA conta a história da Primera Nacional desde 1986/87; a Primera B antiga seguiu como Primera B Metropolitana
  (hoje a 3ª divisão).
- Ligas rivais (1912-1914 Asociación e Federación; 1919-1926 Asociación e Amateurs; 1934 Asociación e Liga): uma edição por
  liga. Em 1931-1933 a Liga profissional não teve 2ª divisão ("not played").
- Times reservas que jogaram a 2ª divisão (1902-1906, 1922-1923, 1934 Liga, 1935, 1936, 1939) entram como clube à parte,
  "<clube> (reservas)", sem somar títulos ao time principal. Nas páginas, a marca é "[R]" na tabela ou "II" no nome.
- 1948 e 2019/20: campeonatos abandonados, sem campeão (entram com os jogos que houve).
- 1976: dois campeonatos no ano, cada um com seu campeão (Platense e Lanús): duas edições. 2014: duas zonas, cada uma com seu
  campeão (Colón e Unión): duas edições.
Ficam de fora (outros torneios na mesma página): Torneo Preparación de 1937 e 1944 (sem título da 2ª divisão), Copa de Honor
de 1964 (sem acesso nem rebaixamento), o torneio de 1933 por duas vagas na 1ª divisão (na página de 1932), o Torneo Apertura
de 1986 e o playoff por uma vaga na Primera A de 1986/87 (transição para a Nacional B), os torneios de reclassificação da
Primera A de 1967-1970 (da 1ª divisão) e as promoções contra a 3ª divisão.

Cada edição diz onde estão os jogos: [(página da RSSSF, linha inicial, linha final)], com as linhas do texto puro
(rsssf_sul.texto). Linha final None: até o primeiro título de outra competição (FIM_PADRAO). Páginas: arg2-<ano> (1903-1905),
arg2-<aa> (1917-1985, 1986/87 = arg2-87 ... 2008/09 = arg2-09), arg2-2010 (2009/10); de 2010/11 em diante, a seção da
2ª divisão nas páginas anuais (arg2011 ... arg2025, em data/coleta/arg-1/rsssf/). Sem página: só campeão (e vice, quando
houver fonte). 2026 (ARG2-013, D-01 e D-30): a RSSSF ainda não tem; jogos e tabelas da Wikipédia em espanhol (Edicao.wiki).
"""
from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent.parent
SLUG = "arg-2"
PASTA_DADOS = RAIZ / "data" / "coleta" / SLUG
PASTA_ARG1 = RAIZ / "data" / "coleta" / "arg-1" / "rsssf"   # páginas anuais de 2010/11 em diante (só leitura)
PACOTE = PASTA_DADOS / "pacote"
RELATORIO = RAIZ / "docs" / "coleta" / f"{SLUG}.md"

# título que encerra o trecho da 2ª divisão numa página (quando a edição não diz a linha final); vale depois do 1º jogo
FIM_PADRAO = (r"^(\d{4}(/\d{2,4})? \((1st|2nd|3rd|4th|5th)|\d{4}(/\d{2,4})?\.$|list of|all-time|About this document|"
              r"Copa de Honor|Torneo Preparaci|Primera A\s+Reclassification|Reclassification(\s*$|\s+tournament)|"
              r"Playoff to confirm participation|"
              r"Promotion/Relegation Playoffs? (2nd|second)/(3rd|third)|Promotion/Relegation Playoff 2nd/3rd|Third Level|"
              r"Primera B Metropolitan|Torneo Argentino|Federal A\b|AFA Third|Metropolitan third)")


@dataclass
class Edicao:
    temporada: str                      # "1912 Asociación", "1976 1º", "1986/87", "2014 Zona A"
    ano_inicio: int
    ano_fim: int
    trechos: list[tuple[str, int, int | None]]
    nome_oficial: str
    campeao_rsssf: str                  # como está em arg2champ.html ("" = sem campeão)
    obs: str = ""
    fases: list[tuple[str, str]] = field(default_factory=list)   # (regex do título, nome da fase), além do padrão
    nomes: dict[str, str] = field(default_factory=dict)          # grafia da página -> clube, quando a regra geral erra nesta edição
    soma_de: list[str] = field(default_factory=list)              # (não usado)
    liga: str = ""                       # "Asociación", "Federación", "Amateurs", "Liga" nos anos de ligas rivais
    reservas_exceto: set[str] = field(default_factory=set)       # todos os times são reservas, menos estes (1934 Liga)
    retirados: set[str] = field(default_factory=set)             # clubes que abandonaram: os jogos deles foram anulados
    # faixas de linhas da página com fase e/ou grupo próprios, aplicadas depois da leitura (zonas sem título que o leitor comum
    # reconheça, grupos de uma fase final): [(página, linha inicial, linha final, fase ou None, grupo ou None)]
    zonas: list[tuple[str, int, int, str | None, str | None]] = field(default_factory=list)
    # ARG2-013: chave da página da Wikipédia em espanhol (data/coleta/arg-2/wikipedia/es_<chave>.txt) com os jogos e as tabelas,
    # quando a RSSSF ainda não traz a temporada (D-30: 2026)
    wiki: str | None = None

    @property
    def pontos_vitoria(self) -> int:
        """2 pontos até 1994/95; 3 a partir de 1995/96 (como a 1ª divisão)."""
        return 3 if self.ano_inicio >= 1995 else 2

    @property
    def sem_jogos(self) -> bool:
        return not self.trechos and self.wiki is None


def _e(temporada, ini, fim, trechos, nome, campeao, obs="", fases=None, nomes=None, liga=""):
    return Edicao(temporada, ini, fim, trechos, nome, campeao, obs, fases or [], nomes or {}, liga=liga)


_SEM_PAGINA = "sem jogos: a RSSSF não tem página deste ano (só o campeão da lista)"
_SD = "Segunda División"
_IN = "Intermedia"
_ASOC = "Asociación Argentina de Football"
_FED = "Federación Argentina de Football"
_AMAT = "Asociación Amateurs de Football"

EDICOES: list[Edicao] = []
# Segunda División, 1899-1910
_CAMP_SD = {1899: "Banfield Athletic", 1900: "Banfield Athletic", 1901: "Barracas Athletic", 1902: "Belgrano Athletic II",
            1903: "Barracas Athletic II", 1904: "Barracas Athletic II", 1905: "América", 1906: "Estudiantes II",
            1907: 'Nacional "A" (Buenos Aires)', 1908: 'River Plate "A"', 1909: "Gimnasia y Esgrima (Buenos Aires)",
            1910: 'Racing Club "A"'}
for _a, _c in _CAMP_SD.items():
    _tem = _a in (1903, 1904, 1905)
    EDICOES.append(_e(str(_a), _a, _a, [(f"arg2-{_a}", 0, None)] if _tem else [], f"{_SD} {_a}", _c, "" if _tem else _SEM_PAGINA))
# Intermedia, 1911-1926 (ligas rivais em 1912-1914 e 1919-1926)
EDICOES.append(_e("1911", 1911, 1911, [], f"{_IN} 1911", "Estudiantes de La Plata", _SEM_PAGINA))
for _a, _ca, _cf in ((1912, "Ferro Carril Oeste (Buenos Aires)", "Tigre"), (1913, "Huracán (Buenos Aires)", "Floresta"),
                     (1914, "Honor y Patria (Buenos Aires)", "Defensores de Belgrano")):
    EDICOES.append(_e(f"{_a} Asociación", _a, _a, [], f"{_ASOC} – {_IN} {_a}", _ca, _SEM_PAGINA, liga="Asociación"))
    EDICOES.append(_e(f"{_a} Federación", _a, _a, [], f"{_FED} – {_IN} {_a}", _cf, _SEM_PAGINA, liga="Federación"))
for _a, _c in ((1915, "Gimnasia y Esgrima La Plata"), (1916, "Sportivo Barracas")):
    EDICOES.append(_e(str(_a), _a, _a, [], f"{_IN} {_a}", _c, _SEM_PAGINA))
for _a, _c in ((1917, "Defensores de Belgrano"), (1918, "Eureka")):
    EDICOES.append(_e(str(_a), _a, _a, [(f"arg2-{_a % 100}", 0, None)], f"{_ASOC} – {_IN} {_a}", _c))
_CAMP_IN = {1919: ("Banfield", "Barracas Central"), 1920: ("El Porvenir", "General Mitre"), 1921: ("Sportivo Dock Sud", "Palermo"),
            1922: ("Boca Juniors II", "Argentino del Sud"), 1923: ("Boca Juniors II", "Liberal Argentino"),
            1924: ("Chacarita Juniors", "Excursionistas"), 1925: ("Sportivo Balcarce", "Talleres (Remedios de Escalada)"),
            1926: ("Nacional (Adrogué)", "Honor y Patria (Bernal)")}
# a página de cada ano traz a Intermedia de uma liga ou das duas: (trecho da Asociación, trecho da Amateurs)
_TRECHOS_IN: dict[int, tuple] = {
    1919: (("arg2-19", 50, None), None),          # o 1º campeonato da Asociación (linha 22) foi suspenso; vale o 2º
    1920: (("arg2-20", 19, 115), ("arg2-20", 115, None)),
    **{_a: (None, (f"arg2-{_a % 100}", 0, None)) for _a in range(1921, 1927)},
}
for _a, (_ca, _cm) in _CAMP_IN.items():
    _ta, _tm = _TRECHOS_IN[_a]
    EDICOES.append(_e(f"{_a} Asociación", _a, _a, [_ta] if _ta else [], f"{_ASOC} – {_IN} {_a}", _ca,
                      "" if _ta else "sem jogos: a página da RSSSF só traz a Intermedia da Amateurs (só o campeão da lista)",
                      liga="Asociación"))
    EDICOES.append(_e(f"{_a} Amateurs", _a, _a, [_tm] if _tm else [], f"{_AMAT} – {_IN} {_a}", _cm,
                      "" if _tm else "sem jogos: a página da RSSSF só traz a Intermedia da Asociación (só o campeão da lista)",
                      liga="Amateurs"))
# Primera División B, 1927-1932 (1931 e 1932: só a Asociación; a Liga profissional não teve 2ª divisão)
for _a, _c in ((1927, "El Porvenir"), (1928, "Colegiales"), (1929, "Honor y Patria (Bernal)"), (1930, "Nueva Chicago")):
    EDICOES.append(_e(str(_a), _a, _a, [(f"arg2-{_a % 100}", 0, None)], f"Primera División B {_a}", _c))
EDICOES += [
    _e("1931", 1931, 1931, [("arg2-31", 0, None)], f"{_ASOC} – Primera División B 1931", "Liberal Argentino",
       "Retiro (o antigo Universal) e Argentino del Sud abandonaram o campeonato; os jogos deles foram anulados (a tabela "
       "não os conta)"),
]
EDICOES[-1].retirados = {"Universal", "Argentino del Sud"}
EDICOES[-1].zonas = [("arg2-31", 364, 444, "Desempate do 2º lugar", "")]   # "Second Place / Playoff" (título em duas linhas)
EDICOES += [
    # a página de 1932 traz depois o torneio de 1933 por duas vagas na 1ª divisão (linha 1069): fica de fora
    _e("1932", 1932, 1932, [("arg2-32", 0, 1069)], f"{_ASOC} – Primera División B 1932", "Sportivo Dock Sud"),
    _e("1933", 1933, 1933, [("arg2-33", 0, None)], f"{_ASOC} – {_SD} 1933", "Ramsar Sport Club"),
    _e("1934 Asociación", 1934, 1934, [("arg2-34", 0, None)], f"{_ASOC} – {_SD} 1934", "Bella Vista", liga="Asociación"),
    _e("1934 Liga", 1934, 1934, [("arg2-34p", 0, None)], f"Liga Argentina de Football – {_SD} 1934", "River Plate II",
       "reservas dos clubes da Liga profissional junto com Quilmes e Tigre (melhor time de 2ª divisão: Quilmes)", liga="Liga"),
]
EDICOES[-1].reservas_exceto = {"Quilmes", "Tigre"}   # nos jogos da página, os reservas vêm sem a marca "[R]"
EDICOES += [
    _e("1935", 1935, 1935, [("arg2-35", 0, None)], f"{_SD} 1935", "Estudiantes de La Plata II",
       "reservas dos clubes da 1ª divisão junto com os de 2ª divisão; campeão: os reservas do Estudiantes (melhor time de 2ª "
       "divisão: Defensores de Belgrano)"),
    _e("1936", 1936, 1936, [("arg2-36", 0, None)], f"{_SD} 1936", "Boca Juniors II",
       "reservas dos clubes da 1ª divisão junto com os de 2ª divisão; campeão: os reservas do Boca (melhor time de 2ª divisão: "
       "Sportivo Dock Sud)"),
    # 1937: o Torneo Preparación (com reservas) vem antes; o título é do "Official Tournament"
    _e("1937", 1937, 1937, [("arg2-37", 511, None)], f"{_SD} 1937", "Almagro"),
    _e("1938", 1938, 1938, [("arg2-38", 0, None)], f"{_SD} 1938", "Argentino de Quilmes"),
    _e("1939", 1939, 1939, [("arg2-39", 0, None)], f"{_SD} 1939", "Banfield",
       "reservas dos clubes da 1ª divisão junto com os de 2ª divisão na 1ª fase; o título e o acesso saíram dos torneios de "
       "promoção e final, só com os de 2ª divisão",
       # "PROMOTION TOURNAMENT" é a tabela só com os pontos entre os clubes de 2ª divisão, dos mesmos jogos da liga
       fases=[(r"^PROMOTION TOURNAMENT", "")]),
]
for _a, _c in ((1940, "Argentinos Juniors"), (1941, "Chacarita Juniors"), (1942, "Rosario Central"), (1943, "Vélez Sarsfield")):
    EDICOES.append(_e(str(_a), _a, _a, [(f"arg2-{_a % 100}", 0, None)], f"{_SD} {_a}", _c))
EDICOES.append(_e("1944", 1944, 1944, [("arg2-44", 165, None)], f"{_SD} 1944", "Gimnasia y Esgrima La Plata"))   # sem o Torneo Preparación
for _a, _c in ((1945, "Tigre"), (1946, "Banfield"), (1947, "Gimnasia y Esgrima La Plata")):
    EDICOES.append(_e(str(_a), _a, _a, [(f"arg2-{_a % 100}", 0, None)], f"{_SD} {_a}", _c))
EDICOES.append(_e("1948", 1948, 1948, [("arg2-48", 0, None)], f"{_SD} 1948", "",
                  "campeonato interrompido pela greve dos jogadores e abandonado, sem campeão (o Argentinos Juniors liderava); "
                  "a AFA devolveu à 1ª divisão os últimos rebaixados (Atlanta e Ferro Carril Oeste) e não houve rebaixamento"))
# Primera B, 1949-1985
_CAMP_B = {1949: "Quilmes", 1950: "Lanús", 1951: "Rosario Central", 1952: "Gimnasia y Esgrima La Plata", 1953: "Tigre",
           1954: "Estudiantes de La Plata", 1955: "Argentinos Juniors", 1956: "Atlanta", 1957: "Central Córdoba (Rosario)",
           1958: "Ferro Carril Oeste (Buenos Aires)", 1959: "Chacarita Juniors", 1960: "Los Andes (Lomas de Zamora)", 1961: "Quilmes",
           1962: "Banfield", 1963: "Ferro Carril Oeste (Buenos Aires)", 1964: "Lanús", 1965: "Colón", 1966: "CA Unión",
           1967: "Defensores de Belgrano", 1968: "Almagro", 1969: "Ferro Carril Oeste (Buenos Aires)",
           1970: "Ferro Carril Oeste (Buenos Aires)",   # D-26 (04/12/2026): o grupo final decidiu título e acesso; a lista dá o Morón, 1º da fase regular
           1971: "Lanús", 1972: "All Boys (Buenos Aires)", 1973: "Banfield", 1974: "Temperley", 1975: "Quilmes",
           1977: "Atlético Estudiantes", 1978: "Ferro Carril Oeste (Buenos Aires)", 1979: "Tigre", 1980: "Sarmiento (Junín)",
           1981: "Nueva Chicago", 1982: "San Lorenzo de Almagro", 1983: "Atlanta", 1984: "Deportivo Español", 1985: "Rosario Central"}
_TRECHOS_B: dict[int, list] = {
    1964: [("arg2-64", 0, 914)],     # a Copa de Honor (linha 914, sem acesso nem rebaixamento) fica de fora
    # o "Relegation Group" (linha 669) vem depois do reclassificatório da Primera A, que fecha o 1º trecho (ARG2-006); o
    # "Reclassification Tournament Primera B" (linha 796) é contra a 3ª divisão e fica de fora
    1970: [("arg2-70", 0, None), ("arg2-70", 669, 790)],
}
# 1974: Torneo Preparación e Copa Campeonato (zonas Norte e Sur, cada um com grupo final) e o grupo dos campeões
_FASES_B: dict[int, list] = {
    1974: [(r"^Torneo Preparaci", "Torneo Preparación"), (r"^Copa Campeonato", "Copa Campeonato"),
           (r"^Final Group \(Torneo Preparaci", "Grupo final do Torneo Preparación"),
           (r"^Final Group \(Copa Campeonato", "Grupo final da Copa Campeonato"), (r"^Championship Group", "Fase final")],
}
# grupos curtos que decidem o acesso, com rodadas (o leitor comum volta à fase de liga no "Round 1" depois de um desempate):
# a fase vem pela faixa de linhas
_DA = "Desempate do acesso"
PROMOCAO = "Desempate da promoção (contra a 1ª divisão)"   # não conta na tabela; os clubes da 1ª ficam fora da classificação
_ZONAS_B: dict[int, list] = {
    1963: [("arg2-63", 578, 625, _DA, "")],    # Tie-break: Ferro, Sarmiento, Unión e San Telmo pela vaga na 1ª divisão
    1964: [("arg2-64", 838, 914, _DA, "")],    # Tie-Break Round: Platense, All Boys, Español, Nueva Chicago e Almagro
    1975: [("arg2-75", 688, 748, "Reducido", "")],   # Tournament for the second promotion place (grupo de 5)
}
for _a, _c in _CAMP_B.items():
    EDICOES.append(_e(str(_a), _a, _a, _TRECHOS_B.get(_a, [(f"arg2-{_a % 100}", 0, None)]), f"Primera B {_a}", _c,
                      fases=_FASES_B.get(_a)))
    EDICOES[-1].zonas = _ZONAS_B.get(_a, [])
    if _a == 1975:   # 1976: dois campeonatos (First e Second Championship), cada um com acesso
        EDICOES += [
            _e("1976 1º", 1976, 1976, [("arg2-76", 0, 483)], "Primera B 1976 – Primer Campeonato", "Platense",
               "primeiro dos dois campeonatos de 1976, cada um com seu campeão e acesso"),
        ]
        # Playoff (linha 370): Almagro, Los Andes e Central Córdoba pela vaga no Promotion Tournament
        EDICOES[-1].zonas = [("arg2-76", 370, 393, "Desempate da vaga", "")]
        EDICOES += [
            _e("1976 2º", 1976, 1976, [("arg2-76", 483, None)], "Primera B 1976 – Segundo Campeonato", "Lanús",
               "segundo dos dois campeonatos de 1976, com o grupo do rebaixamento do ano"),
        ]
# Nacional B (1986/87-1995/96), Primera B Nacional (1996/97-2018/19), Primera Nacional (2019/20 em diante)
_CAMP_N = {1986: "Deportivo Armenio", 1987: "Deportivo Mandiyú", 1988: "Chaco For Ever", 1989: "Huracán (Buenos Aires)",
           1990: "Quilmes", 1991: "Lanús", 1992: "Banfield", 1993: "Gimnasia y Esgrima Jujuy", 1994: "Estudiantes de La Plata",
           1995: "Huracán Corrientes", 1996: "Argentinos Juniors", 1997: "Talleres (Córdoba)", 1998: "Instituto",
           1999: "Huracán (Buenos Aires)", 2000: "Banfield", 2001: "Olimpo", 2002: "Atlético de Rafaela", 2003: "Instituto",
           2004: "Tiro Federal Argentino (Rosario)", 2005: "Godoy Cruz Antonio Tomba", 2006: "Olimpo",
           2007: "San Martín (San Miguel de Tucumán)", 2008: "Atlético Tucumán", 2009: "Olimpo", 2010: "Atlético de Rafaela",
           2011: "River Plate", 2012: "Rosario Central", 2013: "Banfield"}
# zonas e grupos por faixa de linhas (os títulos "Sub-Zona A1", "Zona Interior" e os grupos do grupo final não viram grupo no
# leitor comum)
_FF = "Fase final"
_ZONAS: dict[str, list] = {
    "1996/97": [("arg2-97", 21, 222, None, "A1"), ("arg2-97", 222, 419, None, "A2"), ("arg2-97", 422, 610, None, "B1"),
                ("arg2-97", 610, 803, None, "B2"), ("arg2-97", 1250, 1468, None, "Interior"), ("arg2-97", 1468, 1716, None, "Metropolitana"),
                # rodadas 6 e 14 [Interzonal]: a página lista cada uma nas duas subzonas; o conferir deixa uma cópia (ARG2-017)
                *[("arg2-97", z0, z1, None, "Interzonal") for z0, z1 in ((98, 110), (184, 195), (295, 307), (380, 391),
                                                                        (492, 504), (573, 586), (683, 695), (767, 780))]],
    "1997/98": [("arg2-98", 18, 489, None, "Interior"), ("arg2-98", 489, 952, None, "Metropolitana"),
                ("arg2-98", 955, 1115, _FF, "A"), ("arg2-98", 1115, 1278, _FF, "B"),
                ("arg2-98", 1340, 1499, None, "Interior"), ("arg2-98", 1499, 1662, None, "Metropolitana")],
    # "Promotion/Relegation Playoff(s)" contra a 1ª divisão; o "Interior Relegation Playoff" e o "Playoff against 18th/19th
    # Place" são entre clubes da 2ª
    "2004/05": [("arg2-05", 1141, 1156, PROMOCAO, ""), ("arg2-05", 1186, 1195, "Desempate do rebaixamento", "")],
    "2005/06": [("arg2-06", 1187, 1202, PROMOCAO, "")],
    "2006/07": [("arg2-07", 987, 1003, PROMOCAO, ""), ("arg2-07", 1034, 1038, "Desempate do rebaixamento", "")],
    "2013/14": [("arg2014", 2151, 2154, _DA, "")],   # Independiente x Huracán, empatados em 3º, pela vaga na 1ª divisão
}
# linha onde começa o playoff contra a 3ª divisão (fora do escopo), quando o título não fecha o trecho sozinho
_FIM_N = {1997: 1750, 1998: 908, 2002: 1185, 2003: 1188, 2004: 1197, 2005: 1221, 2006: 1039, 2007: 745}
# 2010/11 em diante: (página anual, início e fim da seção da 2ª divisão)
_ANUAL = {2010: ("arg2011", 784, 1497), 2011: ("arg2012", 1139, 1844), 2012: ("arg2013", 1465, 2160), 2013: ("arg2014", 1444, 2215)}
for _a, _c in _CAMP_N.items():
    _t = f"{_a}/{(_a + 1) % 100:02d}"
    if _a in _ANUAL:
        _tr = [_ANUAL[_a]]
    elif _a == 1986:   # o Torneo Apertura de 1986 e o playoff pela vaga na Primera A (transição) ficam de fora
        _tr = [("arg2-87", 527, None)]
    else:
        _fim = _a + 1
        _tr = [(f"arg2-{_fim % 100:02d}" if _fim < 2010 else f"arg2-{_fim}", 0, _FIM_N.get(_a))]
    _nome = "Nacional B" if _a < 1996 else "Primera B Nacional"
    EDICOES.append(_e(_t, _a, _a + 1, _tr, f"{_nome} {_t}", _c))
    EDICOES[-1].zonas = _ZONAS.get(_t, [])
EDICOES += [
    # 2014: tabelas das duas zonas no começo da seção (linhas 1244 e 1269); jogos da Zona A (1292) e da Zona B (1563)
    # D-49 B (04/12/2026, ARG2-011): sem campeão, como dizem a Wikipédia es e en ("campeón: no hubo"); a RSSSF dá o 1º de cada zona
    _e("2014 Zona A", 2014, 2014, [("arg2015", 1244, 1269), ("arg2015", 1292, 1563)], "Primera B Nacional 2014 – Zona A", "",
       "torneio de transição de 2014 em duas zonas, sem campeão (D-49): subiram os 5 primeiros de cada zona (a RSSSF dá o "
       "Colón, 1º da Zona A, como campeão)"),
    _e("2014 Zona B", 2014, 2014, [("arg2015", 1269, 1290), ("arg2015", 1563, 1816)], "Primera B Nacional 2014 – Zona B", "",
       "torneio de transição de 2014 em duas zonas, sem campeão (D-49): subiram os 5 primeiros de cada zona (a RSSSF dá o "
       "Unión, 1º da Zona B, como campeão)"),
]
# 2014 Zona B: o "5th position playoff" (Huracán 4-1 Atlético Tucumán) é o playoff pelo último acesso
EDICOES[-1].zonas = [("arg2015", 1813, 1816, "Reducido", "")]
EDICOES += [
    _e("2015", 2015, 2015, [("arg2015a", 1012, 1846)], "Primera B Nacional 2015", "Atlético Tucumán"),
    _e("2016", 2016, 2016, [("arg2016", 1046, 1479)], "Primera B Nacional 2016", "Talleres (Córdoba)"),
    _e("2016/17", 2016, 2017, [("arg2017", 1271, 2159)], "Primera B Nacional 2016/17", "AA Argentinos Juniors"),
    _e("2017/18", 2017, 2018, [("arg2018", 939, 1586)], "Primera B Nacional 2017/18", "CA Aldosivi"),
    _e("2018/19", 2018, 2019, [("arg2019", 1202, 1889)], "Primera B Nacional 2018/19", "Arsenal FC"),
    _e("2019/20", 2019, 2020, [("arg2020", 1421, 2093)], "Primera Nacional 2019/20", "",
       "abandonado pela pandemia, sem campeão (Atlanta e San Martín de Tucumán lideravam as zonas)"),
    _e("2020", 2020, 2021, [("arg2020", 2093, 2387)], "Primera Nacional 2020 – Campeonato Transición", "CA Sarmiento"),
    _e("2021", 2021, 2021, [("arg2021", 901, 1943)], "Primera Nacional 2021", "CA Tigre"),
    _e("2022", 2022, 2022, [("arg2022", 1264, 2241)], "Primera Nacional 2022", "CA Belgrano"),
    _e("2023", 2023, 2023, [("arg2023", 1328, 2413)], "Primera Nacional 2023", "CS Independiente Rivadavia"),
    _e("2024", 2024, 2024, [("arg2024", 1296, 2369)], "Primera Nacional 2024", "CA Aldosivi"),
    _e("2025", 2025, 2025, [("arg2025", 1269, 2335)],   # sem o resumo não oficial do alto da seção (1235-1268)
       "Primera Nacional 2025", "CA Gimnasia y Esgrima (Mendoza)",
       "campeão pela final do 1º acesso (Gimnasia de Mendoza 1-1 Deportivo Madryn, 3-0 nos pênaltis); o 2º acesso, pelo reducido, "
       "foi do Estudiantes de Río Cuarto (a lista de campeões da RSSSF vai até 2024; campeão pela página da temporada)"),
    # ARG2-013 (23/12/2026, D-01 e D-30): a temporada terminou em 19/12/2026 (volta da final do reducido); a página arg2026
    # da RSSSF (atualizada em 16/12/2026) ainda não tem a 2ª divisão: jogos e tabelas da Wikipédia em espanhol, conferidos
    # com a ESPN (arg.2); conferir com a RSSSF quando ela publicar
    _e("2026", 2026, 2026, [], "Primera Nacional 2026", "Godoy Cruz",
       "pela Wikipédia em espanhol (a RSSSF ainda não tem; D-30), conferida com a ESPN: campeão Godoy Cruz pela final do 1º "
       "acesso (Godoy Cruz 3-1 Tristán Suárez, em Córdoba, 15/11/2026); o 2º acesso, pelo reducido, foi do Deportivo Madryn "
       "(final contra o Colón, 1-1 e 3-2)",
       nomes={"Ciudad de Bolívar": "Ciudad de Bolívar", "Ciudad de Bolivar": "Ciudad de Bolívar",
              "Mitre (SdE)": "Mitre de Santiago del Estero", "Agropecuario": "Agropecuario", "Güemes (SdE)": "Güemes",
              "Guemes (SdE)": "Güemes"}),
]
EDICOES[-1].wiki = "2026"
