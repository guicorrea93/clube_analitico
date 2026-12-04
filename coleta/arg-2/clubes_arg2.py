"""Clubes da 2ª divisão argentina: os do arg-1 e da arg-copa (coleta/arg-copa/clubes_copa.py, que já inclui as regras do
arg-1) mais os que só jogaram o acesso. As regras daqui vêm antes e casam o nome inteiro (as do arg-1 casam o começo do
nome e confundem, no acesso, "Gimnasia y Esgrima (Lanús)" com o Gimnasia La Plata, "Racing Club de Córdoba" com o Racing
Club, "Ferro Carril Oeste (G.Pico)" com o Ferro de Buenos Aires...).

Reservas: "<nome> [R]" (marca da tabela, ler_rsssf) e "<nome> II" viram "<clube> (reservas)", clube à parte (escopo de
25/11/2026). Em 1905, o "B" de um clube que tinha dois times na 2ª divisão vira "<clube> (time B)".

Identidades decididas (com o motivo):
- "Unión" de 1928-1932 é o Unión de Caseros (a página escreve "Unión (Caseros)" nas tabelas); de 1940 em diante, o de Santa Fe;
  "Unión (San Juan)" (1986) é o Unión de Villa Krause (Rawson, San Juan).
- "Retiro" (1928-1931) é o antigo Universal ("Universal was renamed Retiro", arg2-28), a mesma linhagem do arg-1.
- "Nacional" de 1927-1931 é o Nacional de Adrogué (campeão da Intermedia da Asociación em 1926); o "Nacional" das tabelas
  da Intermedia da Amateurs (1923-1926) é outro clube (o de Adrogué jogava a outra liga): "Nacional (Asociación Amateurs)".
- "Liniers" de 1933 em diante é o Social y Deportivo Liniers (fundado em 1931; Primera B 1968-1970 pela Wikipédia); o da
  Amateurs de 1923-1926, anterior à fundação, é outro: "Liniers (Asociación Amateurs)". Do mesmo jeito "Rivadavia" (Amateurs).
- "San Martín" de 1924-1930 é o General San Martín do arg-1 (Buenos Aires); de 2000 em diante, o de Tucumán ("San Martín
  (San Miguel de Tucumán)", campeão de 2007/08).
- "Tiro Federal" (1944-1953 e 2003-2011) é o Tiro Federal de Rosario nos dois períodos (os clubes de Rosario jogaram a 2ª
  divisão de 1939 a 1949; a lista de campeões dá "Tiro Federal Argentino (Rosario)" em 2004/05).
- "Almirante Brown (A)", "Brown (Arr.)" (1997-2002) é o Almirante Brown de Arrecifes; o de Isidro Casanova é o "Almirante Brown".
- "Gimnasia (ER)", "Gimnasia y Esgrima (CU)" é o de Concepción del Uruguay; "Gimnasia y Esgrima (Lanús)" (1930-1934) é o de
  Lanús, outro clube; "Gimnasia y Esgrima" sem cidade de 2000 em diante é o de Jujuy.
- "Asociación Atlética Estudiantes" (2019-2025) é o Estudiantes de Río Cuarto.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "arg-copa"))
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "comum-sulamerica"))
import clubes_copa  # noqa: E402
from rsssf_sul import chave  # noqa: E402

# o clubes_copa põe as pastas do arg-1 e da arg-copa no começo do caminho; elas têm módulos com o mesmo nome dos da arg-2
# (edicoes, explicacoes, ler_rsssf...): saem do caminho depois do import
for _p in list(sys.path):
    if Path(_p).name in ("arg-1", "arg-copa"):
        sys.path.remove(_p)

SEM = ("", "")
BA = "Buenos Aires"
CABA = ("Buenos Aires", "Ciudad de Buenos Aires")
_AM = "Asociación Amateurs"
CLUBES_2: dict[str, tuple[str, str]] = {
    "Comisión de Actividades Infantiles": ("Comodoro Rivadavia", "Chubut"), "Argentino de Rosario": ("Rosario", "Santa Fe"),
    "Ben Hur": ("Rafaela", "Santa Fe"), "La Paternal": CABA, "25 de Mayo": SEM,
    "Boulogne (Argentina)": ("Boulogne Sur Mer", BA), "Almirante Brown de Arrecifes": ("Arrecifes", BA), "Marplatense": SEM,
    "Bella Vista (Argentina)": SEM, "Albion (Argentina)": SEM, "Estrella Blanca": SEM, "Lomas (Argentina)": SEM,
    "Central Argentino": SEM, "Florida (Argentina)": SEM, "Olivos": ("Olivos", BA), "Martínez": ("Martínez", BA),
    "Porteños de Morón": ("Morón", BA), "Deportivo Huracán": SEM, "Sportivo El Progreso": SEM,
    "Defensores de Santos Lugares": ("Santos Lugares", BA), "Villa Ballester": ("Villa Ballester", BA),
    "Estudiantes de Bernal": ("Bernal", BA), "Sportivo Boedo": CABA, "Wilde": ("Wilde", BA), "Deportivo Lomas": SEM,
    "Burzaco": ("Burzaco", BA), "Chacabuco (Argentina)": SEM, "Charley": SEM,
    "Colombres": SEM, "Compañía General": SEM, "Conservación y Tráfico": SEM, "General Belgrano": SEM, "Germinal": SEM,
    "Perla del Plata": SEM, "Piñeyro": ("Piñeyro", BA), "Rañó": SEM, "Sportivo San Isidro": ("San Isidro", BA),
    "Sud América (Argentina)": SEM, "Unión Excursionistas": SEM, "Victoria (Argentina)": SEM, "Villa Acassuso": ("Acassuso", BA),
    "Villa Crespo": CABA, "Flores (Argentina)": SEM, "Progreso (Argentina)": SEM, "Barracas Juniors": CABA,
    "Lomas Juniors": SEM, "Instituto Americano": SEM, "Colegio Militar": SEM, "Tigre Athletic": SEM, "Alumni (1917)": SEM,
    "América (Argentina)": SEM, "Estación Quequén": ("Quequén", BA), "Fernández Oro": ("Fernández Oro", "Río Negro"),
    "General Paz Juniors": ("Córdoba", "Córdoba"), "Gutiérrez Sport Club": ("Mendoza", "Mendoza"),
    "9 de Julio de Rafaela": ("Rafaela", "Santa Fe"), "Unión de Caseros": ("Caseros", BA), "Nacional de Adrogué": ("Adrogué", BA),
    "Nacional (Asociación Amateurs)": SEM, "Liniers (Asociación Amateurs)": SEM, "Rivadavia (Asociación Amateurs)": SEM,
    "Gimnasia y Esgrima de Lanús": ("Lanús", BA), "Honor y Patria de Floresta": CABA, "Huracán de Lanús": ("Lanús", BA),
    "Unión de Mar del Plata": ("Mar del Plata", BA),   # ARG2-003
}
_T = 2100
# (regex sobre a chave do nome, nome de exibição, primeiro ano, último ano); casa o nome inteiro
REGRAS_2: list[tuple[str, str, int, int]] = [
    # ARG2-002 (04/12/2026): de 2024 em diante o Talleres da 2ª divisão é o de Remedios de Escalada (subiu da Primera B
    # Metropolitana 2023; o de Córdoba está na 1ª): "CA Talleres" na RSSSF, "Talleres de Remedios" na ESPN
    (r"(ca )?talleres( de remedios( de escalada)?)?", "Talleres de Remedios de Escalada", 2024, _T),
    # ARG2-003: o "Club Atlético Unión" da B Nacional 2015 é o de Mar del Plata (o de Santa Fe estava na 1ª); "Unión (MDP)"
    (r"club atletico union|union (mdp|mar del plata)", "Unión de Mar del Plata", 2015, 2015),
    (r"union (mdp|mar del plata)|union de mar del plata", "Unión de Mar del Plata", 0, _T),
    # o local do jogo grudado no nome ("Defensa y Justicia (at Argentinos Jrs.)") sai antes, em clube()
    (r"sarmiento( junin)?", "Sarmiento", 1950, _T),
    (r"union (santa fe|sta fe|sf)|union sf", "Unión", 0, _T), (r"union caseros", "Unión de Caseros", 0, _T),
    (r"union", "Unión de Caseros", 1920, 1935), (r"union", "Unión", 1936, _T), (r"union san juan", "Unión de Villa Krause", 0, _T),
    (r"colon( santa fe| sta fe| colon)?", "Colón", 1940, _T),   # "Colón (Colón)" (1957): o de Santa Fe
    (r"(ca )?tiro federal( argentino)?( rosario)?", "Tiro Federal", 1940, _T),
    (r"(atletico|atl|at) (de )?(rafaela|rafarela|rafela)|rafaela", "Atlético Rafaela", 1980, _T),
    (r"comunicaciones", "Comunicaciones (Argentina)", 0, _T),
    (r"(club social y dep )?flandria", "Flandria", 0, _T),
    (r"c a i|cai|c a i comodoro rivadavia|com de act infantiles|c de act infantiles( chubut)?", "Comisión de Actividades Infantiles", 0, _T),
    (r"argentino (de )?(rosario|r)|argentino r|a de rosario", "Argentino de Rosario", 1930, _T),
    (r"argentino", "Argentino de Rosario", 1999, 1999),
    (r"(club atletico )?san miguel", "San Miguel (Argentina)", 1925, _T),
    (r"(deportivo )?laferrere", "Deportivo Laferrere", 0, _T),
    (r"(dep|deportivo|club deportivo) maipu( mza| mendoza)?", "Deportivo Maipú", 1980, _T),
    (r"villa mitre( b blanca| bahia blanca)?", "Villa Mitre", 1990, _T),
    (r"nacional", "Nacional (Asociación Amateurs)", 1919, 1926), (r"nacional", "Nacional de Adrogué", 1927, 1935),
    (r"nacional adrogue", "Nacional de Adrogué", 0, _T),
    (r"san martin", "San Martín de San Juan", 2002, 2002),   # 2002/03: "San Martín 0-1 Gimnasia (J)" (o de Mendoza joga na rodada)
    (r"san martin", "General San Martín", 1920, 1940), (r"san martin|san maartin t|club atletico san martin sc", "San Martín de Tucumán", 1985, _T),
    (r"ca san martin( mendoza)", "San Martín de Mendoza", 2000, _T),
    (r"ca san martin", "San Martín de Tucumán", 2017, _T),   # sem cidade (2017/18, 2025): jogos em casa em San Miguel de Tucumán
    # tabelas das páginas anuais com a sede: "Club Atlético San Martín Sociedad Civil (San Miguel de Tucumán, T)" é o de
    # Tucumán (em 2016/17 o de San Juan estava na 1ª divisão); "(San Juan, J)", o de San Juan
    (r"(club atletico |ca )?san martin( s civil| soc civil| sociedad civil| sc)? san miguel de tucum\w*( t)?", "San Martín de Tucumán", 0, _T),
    (r"(club atletico |ca )?san martin( s civil| soc civil| sociedad civil| sc)? san juan( j)?", "San Martín de San Juan", 0, _T),
    (r"club atletico san martin (sociedad civil|s civil|soc civil)", "San Martín de Tucumán", 2016, 2016),
    (r"ben hur( rafaela)?", "Ben Hur", 0, _T),
    (r"(csyd|club social y deportivo) santamarina|(c y biblioteca|club y biblioteca|cyb) ramon santamarina( .*)?", "Ramón Santamarina", 2000, _T),
    (r"(cs y atletico|club social y atletico) guillermo brown|gmo brown pto madryn|guillermo brown puerto madryn", "Guillermo Brown", 2000, _T),
    (r"liniers", "Liniers (Asociación Amateurs)", 1919, 1926), (r"liniers", "Social y Deportivo Liniers", 1931, _T),
    (r"(indep|independiente) riv(adavia)?( mendoza| mza)?|i rivadavia|independiente rivadavia ?mendoza", "Independiente Rivadavia", 1990, _T),
    (r"rivadavia", "Rivadavia (Asociación Amateurs)", 1919, 1926), (r"rivadavia", "Independiente Rivadavia", 1990, _T),
    (r"independiente", "Independiente Rivadavia", 1999, 1999),   # 1999/00 (Zona Interior): o Independiente de Avellaneda estava na 1ª
    (r"brown", "Almirante Brown de Arrecifes", 1999, 1999),   # 1999/00 (Zona Interior): "Brown 2-1 Cipolletti"
    (r"gutemberg( la plata)?", "Gutenberg", 0, _T),   # o "Gutenberg" do arg-1 (La Plata)
    (r"ituzaingo", "Ituzaingó", 0, _T),
    (r"f c oeste gral pico|ferro carril oeste (g pico|gral pico)", "Ferro Carril Oeste de General Pico", 0, _T),
    (r"la paternal", "La Paternal", 0, _T),
    (r"(dvo|deportivo) merlo( merlo)?", "Deportivo Merlo", 0, _T),
    (r"retiro", "Universal", 1926, 1935),
    (r"25 de mayo", "25 de Mayo", 0, _T), (r"boulogne", "Boulogne (Argentina)", 0, _T),
    (r"(almirante|alte|a) brown (a|arr|arrecifes)|brown (a|arr|arrecifes)|brown de arrecifes", "Almirante Brown de Arrecifes", 0, _T),
    (r"(alte|a) brown", "Almirante Brown de Arrecifes", 1997, 2002), (r"(alte|a) brown|almirante brown buenos aires", "Almirante Brown", 2003, _T),
    (r"atl concepcion tuc", "Atlético Concepción", 0, _T), (r"cipolleti rio negro", "Cipolletti", 0, _T),
    (r"gimn y esg(rima)? jujuy|gimnasia y esg j|gimnasia y esgrima", "Gimnasia de Jujuy", 2000, _T),
    (r"gimn y esg(rima)? jujuy", "Gimnasia de Jujuy", 0, _T),
    (r"guarani a f mis|club deportivo guarani antonio franco", "Guaraní Antonio Franco", 0, _T),
    (r"(def|defensa|d) y j(usticia)?|defensa", "Defensa y Justicia", 1980, _T),
    (r"defensores|def de belgrano", "Defensores de Belgrano", 2000, _T),
    (r"svo italiano", "Deportivo Italiano", 0, _T),   # o Deportivo Italiano, que virou Sportivo Italiano
    (r"(c|cent|central) cord(oba)?( r| rosario)?", "Central Córdoba de Rosario", 1990, 2005),
    # 2015-2019: "Club Atlético Central Córdoba SC/Sociedad Civil" é o de Santiago del Estero (sede na tabela)
    (r"(club atletico |ca )?central cordoba( sc| soc civil| sociedad civil)?( santiago del estero( g)?)?", "Central Córdoba de Santiago del Estero", 2006, _T),
    (r"marplatense", "Marplatense", 0, _T), (r"bella vista", "Bella Vista (Argentina)", 0, _T),
    (r"albion", "Albion (Argentina)", 0, _T), (r"estrella blanca", "Estrella Blanca", 0, _T), (r"lomas", "Lomas (Argentina)", 1930, _T),
    (r"lomas f c", "Lomas (Argentina)", 0, _T), (r"central argentino", "Central Argentino", 0, _T),
    (r"florida", "Florida (Argentina)", 0, _T), (r"olivos", "Olivos", 0, _T), (r"martinez", "Martínez", 0, _T),
    (r"portenos de moron", "Porteños de Morón", 0, _T), (r"deportivo huracan", "Deportivo Huracán", 0, _T),
    (r"sportivo el progreso", "Sportivo El Progreso", 0, _T), (r"progreso", "Progreso (Argentina)", 0, _T),
    (r"(defensores|def) (de )?santos lugares|def ?santos lugares", "Defensores de Santos Lugares", 0, _T),
    (r"villa ballester", "Villa Ballester", 0, _T), (r"estudiantes de bernal", "Estudiantes de Bernal", 0, _T),
    (r"sportivo boedo", "Sportivo Boedo", 0, _T), (r"wilde", "Wilde", 0, _T), (r"deportivo lomas", "Deportivo Lomas", 0, _T),
    (r"alvear caseros", "Alvear", 0, _T), (r"burzaco", "Burzaco", 0, _T), (r"chacabuco", "Chacabuco (Argentina)", 0, _T),   # "Alvear (Caseros)": o Alvear do arg-1
    (r"charley", "Charley", 0, _T), (r"colombres", "Colombres", 0, _T), (r"compania general( ba)?", "Compañía General", 0, _T),
    (r"conservacion y trafico", "Conservación y Tráfico", 0, _T), (r"general belgrano", "General Belgrano", 0, _T),
    (r"germinal", "Germinal", 0, _T), (r"perla del plata", "Perla del Plata", 0, _T), (r"pineyro", "Piñeyro", 0, _T),
    (r"rano", "Rañó", 0, _T), (r"sportivo san isidro", "Sportivo San Isidro", 0, _T),
    (r"sud america", "Sud América (Argentina)", 0, _T), (r"union excursionistas", "Unión Excursionistas", 0, _T),
    (r"victoria", "Victoria (Argentina)", 0, _T), (r"villa acassuso", "Villa Acassuso", 0, _T), (r"villa crespo", "Villa Crespo", 0, _T),
    (r"flores", "Flores (Argentina)", 1915, 1930), (r"barracas juniors", "Barracas Juniors", 0, _T),
    (r"lomas juniors", "Lomas Juniors", 0, _T), (r"instituto americano", "Instituto Americano", 0, _T),
    (r"colegio militar", "Colegio Militar", 0, _T), (r"tigre athletic", "Tigre Athletic", 0, _T),
    (r"alumni", "Alumni (1917)", 1912, 1925), (r"america", "América (Argentina)", 0, 1915),
    (r"argentinos atlanta", "Atlanta-Argentinos Juniors", 0, _T),
    (r"asociacion atletica estudiantes", "Estudiantes de Río Cuarto", 2000, _T),
    (r"club agropecuario argentino( asociacion civil)?", "Agropecuario", 0, _T), (r"club atletico alvarado", "Alvarado", 0, _T),
    (r"club atletico defensores unidos", "Defensores Unidos", 0, _T), (r"club atletico mitre", "Mitre de Santiago del Estero", 0, _T),
    (r"sacachispas( futbol club)?", "Sacachispas (Argentina)", 0, _T),
    (r"estacion quequen( nec| necochea)?", "Estación Quequén", 0, _T), (r"fernandez oro( rio negro)?", "Fernández Oro", 0, _T),
    (r"(general|gral) paz juniors( cordoba)?", "General Paz Juniors", 0, _T), (r"gutierrez sport club( mza)?", "Gutiérrez Sport Club", 0, _T),
    (r"guemes( sgo del estero| sgo estero)?", "Güemes", 0, _T), (r"9 de julio rafaela", "9 de Julio de Rafaela", 0, _T),
    (r"j antoniana|antoniana|juventud", "Juventud Antoniana", 1990, _T), (r"espanol", "Deportivo Español", 1990, _T),
    (r"moron", "Deportivo Morón", 1990, _T), (r"godoy cuz", "Godoy Cruz", 0, _T), (r"intituto cba", "Instituto", 0, _T),
    (r"taalleres cordoba", "Talleres", 0, _T), (r"talleres( c| cba| cordoba)?", "Talleres", 1990, _T),
    (r"racing (de )?cordoba|ca racing cordoba|racing club de cordoba", "Racing de Córdoba", 0, _T),
    (r"quilmes buenos aires", "Quilmes", 0, _T),
    (r"gimnasia (er|entre rios)|gimnasia y esgrima (cu|cdu)", "Gimnasia de Concepción del Uruguay", 0, _T),
    (r"gimnasia y esgrima (l|lanus)|gimnasia y esgrima de lanus", "Gimnasia y Esgrima de Lanús", 0, _T),
    (r"gimnasia y t", "Gimnasia y Tiro", 0, _T), (r"huracan lanus", "Huracán de Lanús", 0, _T),
    (r"belgrano", "Belgrano", 2000, _T),
    (r"estudiantes", "Estudiantes de Buenos Aires", 1999, 2010),
    # Gimnasias e Racing das páginas anuais (a cidade vem da tabela: clube(nome, ano, cidade))
    (r"(club atletico|ca) gimnasia y esgrima (mendoza)( m)?", "Gimnasia de Mendoza", 0, _T),
    (r"(club atletico|ca) gimnasia y esgrima (de )?(san salvador de jujuy|ss jujuy|ssd jujuy|jujuy)( y)?", "Gimnasia de Jujuy", 0, _T),
    (r"(club atletico )?gimnasia esgrima( mendoza( m)?)?", "Gimnasia de Mendoza", 2015, 2015),   # 2015: sem o "y", o de Mendoza
    (r"club atletico gimnasia y esgrima", "Gimnasia de Jujuy", 2014, 2017),   # 2014 a 2017/18: só o de Jujuy
    (r"ca gimnasia y esgrima", "Gimnasia de Jujuy", 2017, 2017),   # 2017/18: os jogos no 23 de Agosto (San Salvador de Jujuy)
    (r"(club de |cd |club )?gimnasia y tiro( asociacion civil)?", "Gimnasia y Tiro", 0, _T),
    (r"ca racing|club atletico racing soc civil|ca racing cordoba", "Racing de Córdoba", 2020, _T),
    # clubes do arg-1 que seguiram na 2ª divisão depois do ano em que as regras dele param
    (r"alvear", "Alvear", 1920, 1940), (r"boca alumni", "Boca Alumni", 1920, 1940), (r"del plata", "Del Plata", 1915, 1940),
    (r"progresista", "Progresista", 1915, 1940), (r"sportsman", "Sportsman", 1915, 1940),
    (r"(sportivo )?acassuso", "Sportivo Acassuso", 1925, _T), (r"sportivo alsina", "Sportivo Alsina", 1920, 1950),
    (r"argentino de quilmes a", "Argentino de Quilmes", 0, _T),
    # grafias da lista de campeões (arg2champ): o Nacional de 1907 é o do arg-1; o Honor y Patria de 1914 (Floresta, Buenos Aires) é
    # outro clube que o de Bernal (campeão de 1926 e 1929; a lista conta os títulos separados)
    (r"nacional a buenos aires", "Nacional de Buenos Aires", 0, _T), (r"river plate a", "River Plate", 0, _T),
    (r"racing club a", "Racing Club", 0, _T), (r"honor y patria (buenos aires|floresta)", "Honor y Patria de Floresta", 0, _T),
    (r"honor y patria bernal", "Honor y Patria", 0, _T),
    # grafias das listas da Wikipédia (segunda fonte do campeão)
    (r"barracas a c", "Barracas Athletic", 0, _T), (r"belgrano a c", "Belgrano Athletic", 0, _T),
    (r"nacional floresta", "Nacional de Buenos Aires", 0, _T), (r"argentino q", "Argentino de Quilmes", 0, _T),
    (r"huracan c", "Huracán de Corrientes", 0, _T), (r"estudiantes ba", "Estudiantes de Buenos Aires", 0, _T),
    (r"argentino b", "Argentino de Lomas", 1920, 1935), (r"acasusso", "Sportivo Acassuso", 0, _T),
    (r"deportivo madryn", "Deportivo Madryn", 0, _T), (r"sarmiento j", "Sarmiento", 0, _T),
    (r"san martin sj", "San Martín de San Juan", 0, _T), (r"argentino de quilmes", "Argentino de Quilmes", 0, _T),
    (r"talleres (re|r e|remedios de escalada)", "Talleres de Remedios de Escalada", 0, _T),
    (r"talleres re lanus", "Unión Talleres-Lanús", 1934, 1934),   # 1934: o time da fusão Talleres-Lanús
    (r"estudiantes (bs as|ba|bs aires|buenos aires)", "Estudiantes de Buenos Aires", 0, _T),
    (r"racing", "Racing de Córdoba", 1990, 2006), (r"alamgro", "Almagro", 0, _T),
    (r"sportivo acassusso", "Sportivo Acassuso", 0, _T),
]
CLUBES = {**clubes_copa.CLUBES, **CLUBES_2}
assert all(e in CLUBES for _, e, _, _ in REGRAS_2), [e for _, e, _, _ in REGRAS_2 if e not in CLUBES]


def _base(nome: str, ano: int) -> str | None:
    nome = re.sub(r"\s*\(at [^)]*\)$", "", nome.strip())   # local do jogo grudado no nome
    k = re.sub(r"\s+", " ", chave(nome)).strip()
    for rx, exib, a0, a1 in REGRAS_2:
        if a0 <= ano <= a1 and re.fullmatch(rx, k):
            return exib
    return clubes_copa.clube(nome, ano)


def clube(nome: str, ano: int, cidade: str | None = None) -> str | None:
    """Nome de exibição para a grafia `nome` numa edição de `ano` (None: não reconhecido); reservas e time B à parte.
    `cidade` (a sede que a tabela mostra ao lado do nome, "(Mendoza, M)") desfaz os homônimos das páginas anuais."""
    nome = nome.strip()
    if cidade:
        k = re.sub(r"\s+", " ", chave(f"{nome} {cidade}")).strip()
        for rx, exib, a0, a1 in REGRAS_2:
            if a0 <= ano <= a1 and re.fullmatch(rx, k):
                return exib
    sufixo = ""
    if nome.endswith(" [R]") or re.search(r"\bII\b", nome):
        sufixo = " (reservas)" + (" B" if re.search(r"\bII B$", nome) else "")
        nome = re.sub(r"\s*(\[R\]|\bII( [AB])?)$", "", nome)
    elif ano <= 1910 and re.search(r" B$", nome):
        sufixo = " (time B)"
        nome = nome[:-2]
    x = _base(nome, ano)
    if x and sufixo:
        x = f"{x}{sufixo}"
        CLUBES.setdefault(x, CLUBES.get(x[: -len(sufixo)], SEM))
    return x
