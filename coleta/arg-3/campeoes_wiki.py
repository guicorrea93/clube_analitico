"""Segunda fonte do campeão e do vice do 3º nível argentino (arg-3): a ficha das páginas da Wikipédia em espanhol que a
coleta baixou (data/coleta/arg-3/wikipedia/: 2012-13 e 2026). Nos outros anos a lista de campeões da RSSSF é a única fonte
(a Wikipédia em inglês não tem lista do 3º nível; a em espanhol, só a partir de 1986/87, a ver depois).

Uso: campeoes() -> {temporada: campeão}; vices() -> {temporada: vice}; sem_campeao() -> {temporada: motivo}
"""
from __future__ import annotations

import re
from pathlib import Path

PASTA = Path(__file__).resolve().parent.parent.parent / "data" / "coleta" / "arg-3" / "wikipedia"


def _ficha(chave: str, campo: str) -> str:
    arq = PASTA / f"es_{chave}.txt"
    if not arq.exists():
        return ""
    m = re.search(rf"^\|\s*{campo}\s*=\s*(.+)$", arq.read_text(encoding="utf-8"), re.M)
    if not m:
        return ""
    v = re.sub(r"\[\[(?:[^\]|]*\|)?([^\]]*)\]\]", r"\1", m.group(1))
    return re.sub(r"\{\{[^}]*\}\}|<[^>]+>|'''?", "", v).strip()


def campeoes() -> dict[str, str]:
    return {t: c for t, k in (("2012/13", "2012-13"), ("2026", "2026")) if (c := _ficha(k, "campeón"))}


def vices() -> dict[str, str]:
    return {t: c for t, k in (("2012/13", "2012-13"), ("2026", "2026")) if (c := _ficha(k, "subcampeón"))}


def sem_campeao() -> dict[str, str]:
    return {}


# ARG3-017 (23/12/2026): vices das edições sem jogos (1902-1985) pela lista da Wikipédia em espanhol "Tercera categoría del
# fútbol argentino" (https://es.wikipedia.org/wiki/Tercera_categor%C3%ADa_del_f%C3%BAtbol_argentino, coluna "Subcampeón",
# como estava em 16/12/2026), fonte única. Ficam de fora "Se desconoce", "No hubo" e os "X o Y" (a lista não sabe qual).
# temporada -> (nome na lista, nome de exibição do cadastro quando a grafia da lista não é reconhecida pelas regras)
FONTE_VICES_ES = "https://es.wikipedia.org/wiki/Tercera_categor%C3%ADa_del_f%C3%BAtbol_argentino"
VICES_ES: dict[str, tuple[str, str]] = {
    "1902": ("Colegio Nacional del Sud", ""), "1903": ("Lomas Juniors", ""), "1904": ("Alumni III", ""),
    "1905": ("Tiro Federal Argentino (SF)", ""), "1906": ("Gath & Chávez II", ""), "1907": ("Gimnasia y Esgrima II", ""),
    "1908": ("Independiente II", ""), "1910": ("Argentino de Quilmes III", ""), "1911": ("Olivos", ""),
    "1912 Federación": ("Argentino de Vélez Sarsfield", "Vélez Sarsfield"),   # link da lista: Club Atlético Vélez Sarsfield
    "1914 Asociación": ("Germinal", ""), "1916": ("San Telmo", ""), "1917": ("Almagro", ""), "1918": ("Del Plata", ""),
    "1920 Asociación": ("Huracán III", ""), "1920 Amateurs": ("Racing III", ""), "1921 Amateurs": ("Rañó", ""),
    "1924 Amateurs": ("Platense III", ""), "1925 Amateurs": ("Sp. Palermo", "Sportivo Palermo"),
    "1926 Amateurs": ("Villa Fischer", ""), "1927": ("Liniers", ""), "1928": ("Caseros", ""), "1929": ("Libertad", ""),
    "1930": ("Barracas Juniors", ""), "1931": ("Albión", ""), "1933": ("Excursionistas III", ""),
    "1934": ("Almagro III B", ""), "1935": ("25 de mayo", ""), "1936": ("Boulogne", ""), "1937": ("Los Andes", ""),
    "1938": ("Sportivo Palermo", ""), "1939": ("Nueva Chicago", ""), "1940": ("Sportivo Alsina", ""),
    "1941": ("J. J. Urquiza", "Justo José de Urquiza"), "1942": ("Liniers", "Social y Deportivo Liniers"),   # link: CSyD Liniers
    "1943": ("Sportivo Alsina", ""), "1944": ("Argentino de Quilmes", ""), "1945": ("Colegiales", ""),
    "1946": ("Colegiales", ""), "1947": ("Barracas Central", ""), "1948": ("Acassuso", ""),
    "1949": ("J. J. Urquiza", "Justo José de Urquiza"), "1950": ("Tiro Federal (R)", "Tiro Federal"),
    "1951": ("Central Córdoba (R)", ""), "1952": ("Colegiales", ""), "1953": ("Flandria", ""), "1954": ("Colegiales", ""),
    "1955": ("Tiro Federal (R)", "Tiro Federal"), "1956": ("Los Andes", ""), "1957": ("Defensores de Belgrano", ""),
    "1958": ("Argentino de Quilmes", ""), "1959": ("Argentino de Quilmes", ""), "1960": ("Almirante Brown", ""),
    "1961": ("Colón", ""), "1962": ("Villa Dálmine", ""), "1963": ("All Boys", ""), "1964": ("Defensores de Cambaceres", ""),
    "1965": ("Estudiantes (BA)", ""), "1966": ("General Mitre", ""), "1968": ("J. J. Urquiza", "Justo José de Urquiza"),
    "1969": ("Central Córdoba (R)", ""), "1970": ("Argentino de Quilmes", ""), "1971": ("Tigre", ""), "1972": ("Flandria", ""),
    "1973": ("Dock Sud", ""), "1974": ("Sarmiento (J)", ""), "1975": ("El Porvenir", ""), "1976": ("Argentino de Quilmes", ""),
    "1977": ("Deportivo Español", ""), "1978": ("Deportivo Morón", ""), "1979": ("Deportivo Morón", ""),
    "1980": ("Central Córdoba (R)", ""), "1981": ("Chacarita Juniors", ""), "1982": ("Defensores Unidos", ""),
    "1983": ("Almagro", ""), "1984": ("Almagro", ""), "1985": ("Tristán Suárez", ""),
}
