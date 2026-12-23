"""Edições do 3º nível argentino (arg-3): uma por título, como na lista de campeões do terceiro nível da RSSSF
(arg3champ.html, "Argentina - Third Level Champions").

Escopo A (ok do Guilherme, 16/12/2026): o 3º nível de cada época, de 1900 a 2026, com o nome que ele teve:
- Tercera División (1900-1910), Segunda División (1911-1926), División Intermedia (1927-1932), Tercera División (1933-1949),
  Primera División Amateur (1950-1961), Segunda División (1962-1973), Primera División C (1974-1985) e Primera B
  Metropolitana (1986/87 em diante; os clubes diretamente filiados à AFA).
- Ligas rivais (1912-1914 Asociación e Federación; 1919-1926 Asociación e Amateurs): uma edição por liga. Em 1931-1934 a
  Liga profissional não teve 3º nível ("not played"): uma edição só, a da Asociación.
- Times reservas e terceiros times que jogaram (e ganharam) o 3º nível: "II" e "III" no nome; "A", "B", "C": o clube tinha
  vários times no mesmo nível.
- 1967: sem campeão ("not awarded"). 2014: dois grupos, duas edições, sem campeão (D-153, 23/12/2026: como a D-49 da
  arg-2; subiram Chacarita, Los Andes e Villa Dálmine). 2019/20 (cancelado, sem campeão) e o Torneo Transición 2020
  (Almirante Brown campeão, sem vice) são duas edições (D-154, 23/12/2026: como a arg-2).
- 1920 Asociación: campeão Dock Sud (D-155: a AFA, pela Wikipédia es; a RSSSF dá o Sportivo Avellaneda II).
Fora do escopo: o 3º nível do interior (Torneo del Interior, Argentino A, Federal A: competição paralela, a ver depois), os
Torneos Zonales Noroeste e Sureste de 1986/87 a 1992/93 (acesso à Nacional B com os clubes do interior), os Relegation
Tournaments e os playoffs contra a 4ª divisão (vão com a 4ª), o Torneo Apertura de 1986 da Primera C (transição) e os
torneios de reclassificação de 1995/96. As promoções contra a 2ª divisão entram ("Desempate da promoção (contra a 2ª
divisão)"), como as da arg-2 contra a 1ª.

Cada edição diz onde estão os jogos: [(página da RSSSF, linha inicial, linha final)], com as linhas do texto puro
(rsssf_sul.texto). Páginas: arg3-<aa> (1986/87 = arg3-87 ... 2008/09 = arg3-09) e arg3-2010 (2009/10), em
data/coleta/arg-3/rsssf/; de 2010/11 em diante, a seção da Primera B nas páginas anuais (arg2011 ... arg2025, em
data/coleta/arg-1/rsssf/). 2012/13 (a página anual não traz o 3º nível) e 2026: Wikipédia em espanhol. Sem página: só o
campeão da lista.
"""
from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent.parent
SLUG = "arg-3"
PASTA_DADOS = RAIZ / "data" / "coleta" / SLUG
PASTA_ARG1 = RAIZ / "data" / "coleta" / "arg-1" / "rsssf"   # páginas anuais de 2010/11 em diante (só leitura)
PACOTE = PASTA_DADOS / "pacote"
RELATORIO = RAIZ / "docs" / "coleta" / f"{SLUG}.md"

# título que encerra o trecho numa página (quando a edição não diz a linha final); vale depois do 1º jogo
FIM_PADRAO = (r"^(\d{4}(/\d{2,4})? \((1st|2nd|3rd|4th|5th)|\d{4}(/\d{2,4})?\.$|list of|all-time|About this document|"
              r"TORNEO ZONAL|TORNEO$|Torneo Zonal|Relegation Tournament|Reclassification tournament|"
              r"Promotion/Relegation Playoffs? 3rd/4th|Torneo Argentino|Torneo Federal|Fourth Level|AFA Fourth|"
              r"Metropolitan fourth)")


@dataclass
class Edicao:
    temporada: str                      # "1912 Asociación", "1986/87", "2014 Grupo A"
    ano_inicio: int
    ano_fim: int
    trechos: list[tuple[str, int, int | None]]
    nome_oficial: str
    campeao_rsssf: str                  # como está em arg3champ.html ("" = sem campeão)
    obs: str = ""
    fases: list[tuple[str, str]] = field(default_factory=list)   # (regex do título, nome da fase), além do padrão
    nomes: dict[str, str] = field(default_factory=dict)          # grafia da página -> clube, quando a regra geral erra nesta edição
    soma_de: list[str] = field(default_factory=list)              # (não usado)
    liga: str = ""                       # "Asociación", "Federación", "Amateurs" nos anos de ligas rivais
    reservas_exceto: set[str] = field(default_factory=set)       # (não usado na arg-3)
    retirados: set[str] = field(default_factory=set)             # clubes que abandonaram: os jogos deles foram anulados
    # faixas de linhas com fase e/ou grupo próprios, aplicadas depois da leitura: [(página, linha inicial, linha final, fase
    # ou None, grupo ou None)]
    zonas: list[tuple[str, int, int, str | None, str | None]] = field(default_factory=list)
    wiki: str | None = None              # chave da página da Wikipédia em espanhol (jogos), quando a RSSSF não tem
    campeao_decisao: str = ""            # campeão por decisão do Guilherme, no lugar do da lista da RSSSF (D-155)

    @property
    def pontos_vitoria(self) -> int:
        """2 pontos até 1994/95; 3 a partir de 1995/96 (como a 1ª divisão)."""
        return 3 if self.ano_inicio >= 1995 else 2

    @property
    def sem_jogos(self) -> bool:
        return not self.trechos and self.wiki is None


def _e(temporada, ini, fim, trechos, nome, campeao, obs="", fases=None, nomes=None, liga=""):
    return Edicao(temporada, ini, fim, trechos, nome, campeao, obs, fases or [], nomes or {}, liga=liga)


_SEM = "sem jogos: a RSSSF só tem o campeão (lista de campeões)"
_SEM_TAB = "sem jogos: a RSSSF só tem a tabela final (arg3hist.html)"
_ASOC = "Asociación Argentina de Football"
_FED = "Federación Argentina de Football"
_AMAT = "Asociación Amateurs de Football"

EDICOES: list[Edicao] = []
# Tercera División (1900-1910) e Segunda División (1911-1926), com as ligas rivais
_CAMP_1 = {1900: "English High School III", 1901: "Alumni III", 1902: "Lomas Juniors", 1903: 'Club de Estudiantes III "C"',
           1904: 'Club de Estudiantes III "B"', 1905: "Alumni III", 1906: "Club de Gimnasia y Esgrima", 1907: 'Atlanta "A"',
           1908: 'Banfield FC "A"', 1909: "Ferro Carril Oeste II", 1910: "Instituto Americano II"}
for _a, _c in _CAMP_1.items():
    EDICOES.append(_e(str(_a), _a, _a, [], f"Tercera División {_a}", _c, _SEM))
EDICOES.append(_e("1911", 1911, 1911, [], "Segunda División 1911", 'Riachuelo "B"', _SEM))
for _a, _ca, _cf in ((1912, "Banfield", "Tigre II"), (1913, "Ferro Carril Oeste III", "Estudiantes de La Plata III"),
                     (1914, "San Lorenzo de Almagro", "Tigre Juniors")):
    EDICOES.append(_e(f"{_a} Asociación", _a, _a, [], f"{_ASOC} – Segunda División {_a}", _ca, _SEM, liga="Asociación"))
    EDICOES.append(_e(f"{_a} Federación", _a, _a, [], f"{_FED} – Segunda División {_a}", _cf, _SEM, liga="Federación"))
for _a, _c in ((1915, "Martínez"), (1916, "Huracán III"), (1917, "Sportivo Palermo"), (1918, "San Fernando")):
    EDICOES.append(_e(str(_a), _a, _a, [], f"Segunda División {_a}", _c, _SEM))
for _a, _ca, _cm in ((1919, "El Porvenir", "Sportivo Barracas III"), (1920, "Sportivo Avellaneda II", "Oriente del Sud"),
                     (1921, "Huracán III", "Villa Crespo"), (1922, "Central Argentino II", "Nacional FC"),
                     (1923, "Bristol", "Villa Acassuso"), (1924, "Leandro N. Alem", "Racing Club III"),
                     (1925, "Sportivo Balcarce II", "Perla del Plata"), (1926, "Libertad", "Racing Club III")):
    EDICOES.append(_e(f"{_a} Asociación", _a, _a, [], f"{_ASOC} – Segunda División {_a}", _ca, _SEM, liga="Asociación"))
    EDICOES.append(_e(f"{_a} Amateurs", _a, _a, [], f"{_AMAT} – Segunda División {_a}", _cm, _SEM, liga="Amateurs"))
# División Intermedia (1927-1932) e Tercera División (1933-1949); 1931-1934 só a Asociación (a Liga não teve 3º nível)
_CAMP_2 = {1927: "Unión (Caseros)", 1928: "Acassuso", 1929: "Gimnasia y Esgrima de Lanús", 1930: "La Paternal",
           1931: "25 de Mayo", 1932: "Sportivo Alsina", 1933: "Sportivo Alsina III", 1934: "Excursionistas III",
           1935: "Progresista", 1936: "Sportivo Alsina", 1937: "Sportivo Acassuso", 1938: "Los Andes", 1939: "Boulogne",
           1940: "Nueva Chicago", 1941: "Sportivo Alsina", 1942: "Atlético Estudiantes", 1943: "El Porvenir",
           1944: "Barracas Central", 1945: "Argentino de Quilmes", 1946: "All Boys", 1947: "Colegiales",
           1948: "Barracas Central", 1949: "San Telmo"}
for _a, _c in _CAMP_2.items():
    _nome = "División Intermedia" if _a <= 1932 else "Tercera División"
    _obs = _SEM_TAB if _a >= 1937 else _SEM
    if 1931 <= _a <= 1934:
        _nome, _obs = f"{_ASOC} – {_nome}", _obs + "; a Liga profissional não teve 3º nível"
    EDICOES.append(_e(str(_a), _a, _a, [], f"{_nome} {_a}", _c, _obs))
# Primera División Amateur (1950-1961), Segunda División (1962-1973), Primera C (1974-1985)
_CAMP_3 = {1950: "All Boys", 1951: "Tiro Federal Argentino", 1952: "Central Córdoba", 1953: "Defensores de Belgrano",
           1954: "El Porvenir", 1955: "Colegiales", 1956: "San Telmo", 1957: "Los Andes", 1958: "Defensores de Belgrano",
           1959: "Deportivo Morón", 1960: "Deportivo Español", 1961: "San Telmo", 1962: "Deportivo Italiano",
           1963: "Villa Dálmine", 1964: "Arsenal de Sarandí", 1965: "Almirante Brown", 1966: "Atlético Estudiantes",
           1967: "", 1968: "Comunicaciones", 1969: "Comunicaciones", 1970: "Talleres (Remedios de Escalada)", 1971: "Almagro",
           1972: "Defensores de Belgrano", 1973: "Central Córdoba", 1974: "Deportivo Italiano", 1975: "Villa Dálmine",
           1976: "Deportivo Armenio", 1977: "Sarmiento", 1978: "Talleres (Remedios de Escalada)", 1979: "Deportivo Español",
           1980: "Deportivo Morón", 1981: "Lanús", 1982: "Villa Dálmine", 1983: "Argentino (Rosario)", 1984: "San Miguel",
           1985: "Defensa y Justicia"}
for _a, _c in _CAMP_3.items():
    _nome = "Primera División Amateur" if _a <= 1961 else "Segunda División" if _a <= 1973 else "Primera División C"
    _obs = _SEM_TAB if _a <= 1969 else _SEM
    if _a == 1967:
        _obs += "; título não atribuído (\"not awarded\")"
    EDICOES.append(_e(str(_a), _a, _a, [], f"{_nome} {_a}", _c, _obs))

# Primera B Metropolitana, 1986/87-2009/10: (página, linha inicial, linha final) de cada temporada. Cortes: a tabela do
# promédio e o que vem depois (Torneos Zonales, Relegation Tournament, playoff contra a Primera C), salvo onde o playoff do
# 2º acesso ("reducido") vem depois do promédio (1993/94-1997/98: o trecho vai até os Zonales ou o fim)
_CAMP_M = {1986: "Quilmes", 1987: "Talleres (Remedios de Escalada)", 1988: "Villa Dálmine", 1989: "Deportivo Morón",
           1990: "Central Córdoba", 1991: "Ituzaingó", 1992: "All Boys", 1993: "Chacarita Juniors", 1994: "Atlanta",
           1995: "Deportivo Italiano", 1996: "Defensa y Justicia", 1997: "El Porvenir", 1998: "Argentino (Rosario)",
           1999: "Atlético Estudiantes", 2000: "Defensores de Belgrano", 2001: "Deportivo Español",
           2002: "Ferro Carril Oeste", 2003: "Sarmiento", 2004: "Tigre", 2005: "Platense", 2006: "Almirante Brown",
           2007: "All Boys", 2008: "Sportivo Italiano", 2009: "Almirante Brown"}
_TRECHOS_M: dict[int, list] = {
    1986: [("arg3-87", 496, 1043)],   # sem o Torneo Apertura da Primera C de 1986 (linhas 24-495, transição)
    1987: [("arg3-88", 22, 545)], 1988: [("arg3-89", 22, 647)], 1989: [("arg3-90", 22, 616)],
    1990: [("arg3-91", 22, 515)], 1991: [("arg3-92", 22, 585)], 1992: [("arg3-93", 22, 570)],
    1993: [("arg3-94", 19, 784)], 1994: [("arg3-95", 19, 766)], 1995: [("arg3-96", 19, 841)],
    1996: [("arg3-97", 19, 1013)], 1997: [("arg3-98", 19, 872)], 1998: [("arg3-99", 7, 533)],
    1999: [("arg3-00", 7, 483)], 2000: [("arg3-01", 3, 640)], 2001: [("arg3-02", 3, 790)],
    2002: [("arg3-03", 3, 887)], 2003: [("arg3-04", 3, 855)], 2004: [("arg3-05", 3, 136)],
    2005: [("arg3-06", 3, 856)], 2006: [("arg3-07", 3, 920)], 2007: [("arg3-08", 3, 793)],
    2008: [("arg3-09", 3, 795)], 2009: [("arg3-2010", 3, 749)],
}
# o playoff do 2º acesso ("reducido") e a promoção contra a 2ª divisão por faixa de linhas, onde o título não basta ao
# leitor ("Promotion Playoff" é ora o reducido, ora a promoção; subfases sem título): (página, início, fim, fase, grupo)
PROMOCAO = "Desempate da promoção (contra a 2ª divisão)"   # não conta na tabela; os clubes da 2ª ficam fora da classificação
_R1, _R2, _R3 = "Reducido: 1ª fase", "Reducido: 2ª fase", "Reducido: 3ª fase"
_RQ, _RS, _RF = "Reducido: quartas de final", "Reducido: semifinal", "Reducido: final"
_ZONAS: dict[str, list] = {
    "1988/89": [("arg3-89", 486, 544, "Reducido", "A"), ("arg3-89", 544, 598, "Reducido", "B"),
                ("arg3-89", 598, 607, _RS, ""), ("arg3-89", 607, 619, _RF, "")],
    "1999/00": [("arg3-00", 446, 453, _R1, ""), ("arg3-00", 453, 458, _R2, ""), ("arg3-00", 458, 470, _RS, ""),
                ("arg3-00", 470, 480, _RF, "")],
    "2000/01": [("arg3-01", 598, 605, _R1, ""), ("arg3-01", 605, 611, _R2, ""), ("arg3-01", 611, 623, _RS, ""),
                ("arg3-01", 623, 635, _RF, "")],
    "2001/02": [("arg3-02", 725, 746, _R1, ""), ("arg3-02", 746, 760, _R2, ""), ("arg3-02", 760, 774, _RS, ""),
                ("arg3-02", 774, 786, _RF, "")],
    "2002/03": [("arg3-03", 827, 845, _RQ, ""), ("arg3-03", 845, 861, _RS, ""), ("arg3-03", 861, 873, _RF, ""),
                ("arg3-03", 873, 885, PROMOCAO, "")],
    "2003/04": [("arg3-04", 826, 836, _R1, ""), ("arg3-04", 836, 845, _RF, ""), ("arg3-04", 845, 854, PROMOCAO, "")],
    # 2004/05 (ARG3-001): a tabela "Total" (Apertura + Clausura, linhas 60-83) é da temporada regular, não do Clausura
    "2004/05": [("arg3-05", 60, 84, "", None),
                ("arg3-05", 86, 103, _R1, ""), ("arg3-05", 103, 115, _R2, ""), ("arg3-05", 115, 125, _R3, ""),
                ("arg3-05", 125, 135, PROMOCAO, "")],
    # 2005/06 (ARG3-015): a 2ª fase (linhas 586-825, turno único contra os 11 da outra zona) e a tabela final não têm grupo;
    # na 1ª fase o grupo sai da zona dos dois clubes (explicacoes.GRUPO_PELA_ZONA)
    "2005/06": [("arg3-06", 586, 826, None, ""),
                ("arg3-06", 826, 832, _RQ, ""), ("arg3-06", 832, 836, _RS, ""), ("arg3-06", 836, 840, _RF, ""),
                ("arg3-06", 841, 856, PROMOCAO, "")],
    "2006/07": [("arg3-07", 888, 898, _R1, ""), ("arg3-07", 898, 902, _RS, ""), ("arg3-07", 902, 906, _RF, ""),
                ("arg3-07", 907, 917, PROMOCAO, "")],
    "2007/08": [("arg3-08", 746, 758, _RQ, ""), ("arg3-08", 758, 772, _RS, ""), ("arg3-08", 772, 782, _RF, ""),
                ("arg3-08", 782, 791, PROMOCAO, "")],
    "2008/09": [("arg3-09", 754, 764, _RQ, ""), ("arg3-09", 764, 774, _RS, ""), ("arg3-09", 774, 784, _RF, ""),
                ("arg3-09", 784, 793, PROMOCAO, "")],
    "2009/10": [("arg3-2010", 729, 733, _RS, ""), ("arg3-2010", 733, 737, _RF, ""), ("arg3-2010", 739, 748, PROMOCAO, "")],
    "2010/11": [("arg2011", 1497, 1510, PROMOCAO, "")],
    # 2019/20: Apertura e Clausura (interrompidos pela pandemia). D-154 (23/12/2026): o Campeonato Transición de 2020-21 é
    # outra edição ("2020"): 1º acesso (classificação), 2º acesso (dois grupos e mata-mata) e o 3º acesso, contra o Madryn
    # (do Federal A)
    "2019/20": [("arg2020", 2421, 2677, "Apertura", None), ("arg2020", 2677, 2828, "Clausura", None)],
    "2020": [("arg2020", 2845, 2885, "Transición: 1º acesso", ""),
             ("arg2020", 2885, 2925, "Reducido", "A"), ("arg2020", 2925, 2962, "Reducido", "B"),
             ("arg2020", 2962, 2968, _RQ, ""), ("arg2020", 2968, 2972, _RS, ""), ("arg2020", 2972, 2975, _RF, ""),
             ("arg2020", 2975, 2986, "Desempate do 3º acesso (contra o Federal A)", "")],
    "2021": [("arg2021", 1973, 2190, "Apertura", None), ("arg2021", 2190, 2426, "Clausura", None)],
    "2022": [("arg2022", 2266, 2486, "Apertura", None), ("arg2022", 2486, 2713, "Clausura", None),
             ("arg2022", 2735, 2742, _R1, ""), ("arg2022", 2742, 2746, _R2, ""), ("arg2022", 2746, 2750, _RS, ""),
             ("arg2022", 2750, 2758, _RF, "")],
    "2023": [("arg2023", 2436, 2663, "Apertura", None), ("arg2023", 2663, 2893, "Clausura", None),
             # ARG3-013: o 3º acesso de 2023 é contra o Douglas Haig, do Federal A (fora da classificação)
             ("arg2023", 2913, 2919, "Final", ""), ("arg2023", 2944, 2951, "Desempate do 3º acesso (contra o Federal A)", "")],
    "2024": [("arg2024", 2397, 2757, "Apertura", None), ("arg2024", 2757, 3109, "Clausura", None),
             ("arg2024", 3134, 3146, "Final", "")],
    "2025": [("arg2025", 2368, 2699, "Apertura", None), ("arg2025", 2699, 3022, "Clausura", None)],
}
for _a, _c in _CAMP_M.items():
    _t = f"{_a}/{(_a + 1) % 100:02d}"
    EDICOES.append(_e(_t, _a, _a + 1, _TRECHOS_M[_a], f"Primera B Metropolitana {_t}", _c))
    EDICOES[-1].zonas = _ZONAS.get(_t, [])
EDICOES += [
    _e("2010/11", 2010, 2011, [("arg2011", 1514, 2314), ("arg2011", 1497, 1510)], "Primera B Metropolitana 2010/11", "Atlanta"),
    _e("2011/12", 2011, 2012, [("arg2012", 1864, 2749)], "Primera B Metropolitana 2011/12", "Sarmiento"),
    _e("2012/13", 2012, 2013, [], "Primera B Metropolitana 2012/13", "Villa San Carlos",
       "a página anual da RSSSF não traz o 3º nível: jogos pela Wikipédia em espanhol"),
    _e("2013/14", 2013, 2014, [("arg2014", 2224, 3074)], "Primera B Metropolitana 2013/14", "Nueva Chicago"),
    # 2014: dois grupos; tabelas no alto da seção (1880-1912), jogos do Grupo A (1939) e do Grupo B (2174); o Torneo Reducido
    # (2406, com clubes dos dois grupos) vai com o Grupo B. D-153 B (23/12/2026, ARG3-008): sem campeão, como a D-49 da arg-2
    # (a Wikipédia es: "No hubo"); a RSSSF dá o 1º de cada grupo
    _e("2014 Grupo A", 2014, 2014, [("arg2015", 1880, 1898), ("arg2015", 1939, 2174)],
       "Primera B Metropolitana 2014 – Grupo A", "",
       "torneio de transição de 2014 em dois grupos, sem campeão (D-153): subiram o 1º de cada grupo (Chacarita Juniors e "
       "Los Andes) e o vencedor do Reducido (Villa Dálmine); a RSSSF dá o Chacarita, 1º do Grupo A, como campeão"),
    _e("2014 Grupo B", 2014, 2014, [("arg2015", 1898, 1913), ("arg2015", 2174, 2424)],
       "Primera B Metropolitana 2014 – Grupo B", "",
       "torneio de transição de 2014 em dois grupos, sem campeão (D-153): subiram o 1º de cada grupo (Chacarita Juniors e "
       "Los Andes) e o vencedor do Reducido (Villa Dálmine); a RSSSF dá o Los Andes, 1º do Grupo B, como campeão; com o "
       "Torneo Reducido do ano (pelo 3º acesso, com clubes dos dois grupos)"),
    _e("2015", 2015, 2015, [("arg2015a", 1855, 2713)], "Primera B Metropolitana 2015", "Brown"),
    _e("2016", 2016, 2016, [("arg2016", 1488, 1864)], "Primera B Metropolitana 2016", "Flandria"),
    _e("2016/17", 2016, 2017, [("arg2017", 2168, 2877)], "Primera B Metropolitana 2016/17", "Club Deportivo Morón"),
    _e("2017/18", 2017, 2018, [("arg2018", 1595, 2203)], "Primera B Metropolitana 2017/18", "Club Atlético Platense"),
    _e("2018/19", 2018, 2019, [("arg2019", 1898, 2601)], "Primera B Metropolitana 2018/19", "Club Atlético Barracas Central"),
    # D-154 A (23/12/2026, ARG3-007 e ARG3-006): 2019/20 cancelado, sem campeão (como a arg-2), e o Torneo Transición 2020 à
    # parte (dez/2020 a fev/2021): com a edição certa, o leitor põe dez em 2020 e jan-fev em 2021, e o Clausura em 2020
    _e("2019/20", 2019, 2020, [("arg2020", 2394, 2840)], "Primera B Metropolitana 2019/20", "",
       "cancelado pela pandemia, sem campeão nem rebaixamento (D-154; a Wikipédia es: \"Cancelado sin definición\"): o "
       "Apertura foi jogado e o Clausura, interrompido; o título e os acessos saíram do Torneo Transición (edição 2020)"),
    _e("2020", 2020, 2021, [("arg2020", 2840, 2986)], "Primera B Metropolitana 2020 – Torneo Transición", "Club Almirante Brown",
       "Torneo Transición (dez/2020 a fev/2021), separado do 2019/20 cancelado (D-154): campeão Almirante Brown, sem vice "
       "(a Wikipédia es: \"subcampeón: No hubo\"); subiram também o Tristán Suárez (vencedor do Reducido) e o San Telmo"),
    _e("2021", 2021, 2021, [("arg2021", 1941, 2453)], "Primera B Metropolitana 2021", "Club Social y Deportivo Flandria"),
    _e("2022", 2022, 2022, [("arg2022", 2241, 2763)], "Primera B Metropolitana 2022", "Club Atlético Defensores Unidos"),
    _e("2023", 2023, 2023, [("arg2023", 2413, 2951)], "Primera B Metropolitana 2023",
       "Club Atlético Talleres (Remedios de Escalada)"),
    _e("2024", 2024, 2024, [("arg2024", 2369, 3183)], "Primera B Metropolitana 2024", "Club Atlético Colegiales"),
    _e("2025", 2025, 2025, [("arg2025", 2335, 3087)], "Primera B Metropolitana 2025", "CA Ferrocarril Midland",
       "a lista de campeões da RSSSF vai até 2024: campeão pela página da temporada (o Midland ganhou o Apertura e o "
       "Clausura e subiu direto, sem final)"),
    _e("2026", 2026, 2026, [], "Primera B Metropolitana 2026", "Excursionistas",
       "pela Wikipédia em espanhol (a RSSSF ainda não tem; D-30): campeão Excursionistas; falta a volta da final do reducido "
       "(até 19/12/2026)"),
]
for _x in EDICOES:
    if _x.temporada in ("2010/11", "2019/20", "2020", "2021", "2022", "2023", "2024", "2025"):
        _x.zonas = _ZONAS[_x.temporada]
    if _x.temporada in ("2012/13", "2026"):
        _x.wiki = _x.temporada.replace("/", "-")

# D-155 A (23/12/2026, ARG3-009): 1920 da Asociación: campeão o Dock Sud (Biblioteca da AFA, livro 43, pela Wikipédia es
# "Campeonato de Segunda División 1920"); a lista da RSSSF dá o "Sportivo Avellaneda II", que nem está entre os participantes
_DECIDIDO = {"1920 Asociación": "Dock Sud"}
# observações das edições sem jogos (achados da revisão ARG3, 16/12/2026; ok do Guilherme 23/12/2026)
_OBS_EXTRA = {
    "1920 Asociación": "campeão Dock Sud (D-155: a AFA, pela Wikipédia es, que o dá campeão vencendo o Huracán III na final; "
                       "a lista da RSSSF dá o Sportivo Avellaneda II, que não está entre os participantes)",
    "1923 Amateurs": "campeão com o nome de época Villa Acassuso (o Sportivo Acassuso de hoje, que usou esse nome de 1922 a "
                     "1925; Wikipédia es do Club Atlético Acassuso; D-29 a 3)",
    "1924 Asociación": "o campeão \"Leandro N. Alem\" é outro clube, não o de General Rodríguez (fundado em 1925, pela "
                       "Wikipédia es do clube; a lista da es dá \"Leandro N. Alem (M)\", sem link): clube à parte, sem cidade",
    # ARG3-018: designação do time pela lista da Wikipédia es ("Tercera categoría"), à espera de 3ª fonte
    "1904": "a lista da Wikipédia es dá \"Estudiantes IV\" (quarto time); fica o da RSSSF (III \"B\")",
    "1905": "a lista da Wikipédia es dá \"Alumni II\" (reservas); fica o da RSSSF (Alumni III)",
    "1907": "a lista da Wikipédia es dá \"Atlanta\", sem designação; fica o da RSSSF (Atlanta \"A\")",
    "1908": "a lista da Wikipédia es dá \"Banfield\", sem designação; fica o da RSSSF (Banfield FC \"A\")",
    "1911": "a lista da Wikipédia es dá \"Riachuelo II\" (reservas), com link para o Club Sportivo Barracas (o Riachuelo "
            "se fundiu a ele em 1913); fica o da RSSSF (Riachuelo \"B\")",
    # ARG3-001
    "2004/05": "jogos da fase regular sem fonte (a RSSSF e a Wikipédia es só têm as tabelas do Apertura, do Clausura e a "
               "\"Total\"): a classificação é a tabela \"Total\" da RSSSF (21 clubes, na ordem dela) com os jogos do Reducido "
               "somados (D-02); vice Platense, vencedor do Reducido (a Wikipédia es: subcampeón Platense)",
}
for _x in EDICOES:
    _x.campeao_decisao = _DECIDIDO.get(_x.temporada, "")
    if _x.temporada in _OBS_EXTRA:
        _x.obs = "; ".join(t for t in (_x.obs, _OBS_EXTRA[_x.temporada]) if t)
