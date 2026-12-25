"""Clubes da 2ª divisão peruana (per-2): as regras daqui vêm antes das da 1ª divisão (coleta/per-1/clubes_per.py), que
valem para os clubes que já estão nela. Casam o nome inteiro, por faixa de anos.

Times reservas de clubes da 1ª ("Sporting Cristal B") entram como clube à parte, "<clube> (reservas)", como nas outras 2ªs
divisões. Nome único no mundo (plano de coleta): cidade antes; sem cidade, "(Peru)"; conferido com todos os pacotes e o banco.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

_AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(_AQUI.parent / "comum-sulamerica"))
sys.path.insert(0, str(_AQUI.parent / "per-1"))
import clubes_per  # noqa: E402
from rsssf_sul import chave  # noqa: E402

# a pasta da per-1 no sys.path: os nomes de módulo (edicoes, explicacoes, ler_rsssf...) coincidem com os da per-2; sai
while str(_AQUI.parent / "per-1") in sys.path:
    sys.path.remove(str(_AQUI.parent / "per-1"))
for _m in ("edicoes", "explicacoes", "ler_rsssf", "wikipedia_jogos", "conferir", "autores"):
    _mod = sys.modules.get(_m)
    if _mod is not None and Path(getattr(_mod, "__file__", "") or ".").resolve().parent != _AQUI:
        del sys.modules[_m]

SEM = ("", "")
_T = 2100
# nome de exibição -> (cidade, região): clubes que só jogaram a 2ª divisão (cidade pela tabela da RSSSF, "Santos FC (Nasca)").
# Identidade: Olímpico Somos Perú virou Olímpico Aurora Miraflores em 2006 (nota da RSSSF: mesmo clube, com o nome dos
# títulos de 2004 e 2005); "Aviación FAP" (campeão de 2000) e "Deportivo Aviación" (1999-2008) são o Deportivo Coopsol
# (RSSSF peru09: "Deportivo Aviación were renamed Deportivo Coopsol"; decisão do Guilherme, 23/12/2026: o nome atual);
# o "Deportivo Coopsol" de 2000, renomeado Sport Coopsol em 2001 (RSSSF peru01), é outro clube de Lima: "Sport Coopsol"
# (2000-2003, campeão de 2003; em 2004 a vaga na 1ª foi vendida à Universidad San Martín); o Telefunken 20 fica à parte
# (venda de vaga); o Coopsol Trujillo (o UPAO de 2000) é o da 1ª divisão (coleta/per-1/clubes_per.py); o Cultural Santa
# Rosa (Andahuaylas, 2015-2021) é o Los Chankas (RSSSF peru2021: "on Aug 19 Club Deportivo Cultural Santa Rosa PNP were
# renamed Club Deportivo Los Chankas CYC"; decisão de 23/12/2026: um clube só, com o nome atual); "Yurimaguas" (2000-2001) é o Hijos de
# Yurimaguas; "Meteor-Lawn Tennis" (1993-1994) é o Lawn Tennis (campeão de 1997) e "Meteor-Junín" (1998), o Meteor; o
# Willy Serrato saiu de Olmos para Pacasmayo em 2017 e virou "Serrato Pacasmayo" em 2018 (um clube só); "Sport Chavelines Jr"
# (2022) é o Sport Chavelines; "Juventud Villa del Mar" e "Villa del Mar" são o Defensor Villa del Mar; "Estudiantil CNI"
# é o CNI; "U" de América (2000), "U América FC" (2011) e "Universitario de América" (1996-1997) são um clube só; "América" (2000-2001) é o América Cochahuayco (campeão de 1999, que perdeu o playoff da promoção).
# PER2-017 (parecer de 23/12/2026, parte 2b): o UCV Moquegua (per-3 2023, per-2 2024) é o Deportivo Moquegua (RSSSF
# peru2025: "NB: UCV Moquegua changed name to Deportivo Moquegua"; troca de nome na mesma cidade, D-29 a 3): um clube só,
# com o nome atual.
_L = ("Lima", "Lima")
CLUBES_2: dict[str, tuple[str, str]] = {
    "ADA Jaén": ("Jaén", "Cajamarca"), "Hijos de Acosvinchos": _L, "Alfredo Salinas": ("Espinar", "Cusco"),
    "Alianza Cristiana": ("Iquitos", "Loreto"), "Alianza Unicachi": ("Puno", "Puno"), "Universitario de América": _L,
    "Atlético Independiente": SEM, "Aurora Chancayllo": SEM, "Sport Coopsol": _L, "Deportivo Coopsol": _L, "Bella Esperanza": _L,
    "Bentín Tacna Heroica": ("Tacna", "Tacna"), "Willy Serrato": ("Pacasmayo", "La Libertad"),
    "Comerciantes FC": ("Iquitos", "Loreto"),
    "Defensor San Alejandro": ("Pucallpa", "Ucayali"), "Defensor Mayta Cápac": SEM, "Defensor Villa del Mar": _L,
    "Deportivo Hualgayoc": ("Hualgayoc", "Cajamarca"), "Deportivo Moquegua": ("Moquegua", "Moquegua"),
    "Deportivo Curibamba": ("Andahuaylas", "Apurímac"), "Deportivo Zúñiga": _L, "Enrique Lau Chun": _L,
    "FC Cajamarca": ("Cajamarca", "Cajamarca"), "FC San Marcos": ("Huari", "Áncash"), "IDUNSA": ("Arequipa", "Arequipa"),
    "Huracán San Agustín": SEM, "José Carlos Mariátegui": SEM, "Juventud Chorrillos": _L, "Unión Lazo": _L,
    "La Peña Sporting": _L, "Mariscal Sucre de Paramonga": ("Paramonga", "Lima"), "Mixto Estudiantil": SEM,
    "Municipal Chorrillos": _L, "Olímpico Somos Perú": _L, "Real Academia": _L,
    "Universidad San Marcos": _L, "Santa Marina": SEM, "Santos FC (Peru)": ("Nasca", "Ica"), "Somos Aduanas": _L,
    "Sport Águila": ("Huancayo", "Junín"), "Sport Agustino": _L, "Sport Chavelines": ("Pacasmayo", "La Libertad"),
    "Sport Victoria": ("Ica", "Ica"), "Tecnológico Suiza Campo Verde": ("Pucallpa", "Ucayali"), "Telefunken 20": SEM,
    "Unión de Campeones": SEM, "Unión Supe": ("Supe", "Lima"),
    "Virgen de Chapi": _L, "Sportivo Uruguay": _L,
    # PER2-002, PER2-003, PER2-021 (parecer de 23/12/2026, parte 2b): os clubes das tabelas da División Intermedia de 1930 e
    # 1933 (RSSSF peru30 e peru33) e os vices de 1928 e 1929 da lista; cidade pela Wikipédia em espanhol ("División
    # Intermedia 1930 (Perú)": 13 de Lima, 5 do Callao e 2 de Chorrillos; Alianza Cóndor de La Victoria, Miguel Grau do
    # Rímac). O "Miguel Grau" de Lima leva a cidade (há o Miguel Grau de Abancay na per-3; o "Miguel Grau" da per-1 a
    # partir de 1919 é o Atlético Grau de Piura, que não jogou as ligas de Lima). Juventud Gloria e Juventud Soledad
    # (1933, "ligas de Lima, Rímac e Balnearios") ficam em Lima
    "Alianza Cóndor": _L, "Federico Fernandini": ("Callao", "Callao"), "Unión Estrella": ("Callao", "Callao"),
    "Juventud Perú": _L, "Atlético Lusitania": _L, "Intelectual Raymondi": _L, "Miguel Grau (Lima)": _L,
    "Jesús M. Salazar": ("Callao", "Callao"), "Peruvian Boys": _L, "Juventud Gloria": _L, "Juventud Soledad": _L,
    "Obrero Chorrillos": _L,
}
# (regex sobre a chave do nome, nome de exibição, primeiro ano, último ano); a primeira que casa vale
REGRAS_2: list[tuple[str, str, int, int]] = [
    # PER2-002, PER2-003, PER2-021 (parte 2b): Intermedia de 1926-1940 ("Miguol Grau" e "Tntelectual Raymondi" são
    # digitação da RSSSF; "Unión Miraflors", vice de 1920 na lista; o "Sport Huáscar" de 1933 é o Sport Huascar, vice de
    # 1918, mesmo nome na RSSSF; a Wikipédia em espanhol o liga ao "Huáscar Barranco")
    (r"alianza condor", "Alianza Cóndor", 1926, 1940), (r"federico fernandini", "Federico Fernandini", 1926, 1940),
    (r"union estrella", "Unión Estrella", 1926, 1940), (r"juventud peru", "Juventud Perú", 1926, 1940),
    (r"atletico lusitania", "Atlético Lusitania", 1926, 1940), (r"[it]ntelectual ra[iy]mondi", "Intelectual Raymondi", 1926, 1940),
    (r"migu[eo]l grau", "Miguel Grau (Lima)", 1926, 1940), (r"jesus m salazar", "Jesús M. Salazar", 1926, 1940),
    (r"peruvian boys", "Peruvian Boys", 1926, 1940), (r"juventud gloria", "Juventud Gloria", 1926, 1940),
    (r"juventud soledad", "Juventud Soledad", 1926, 1940), (r"obrero chorr?illos", "Obrero Chorrillos", 1926, 1940),
    (r"sport huascar", "Sport Huascar", 1931, 1940), (r"union miraflors", "Unión Miraflores", 1912, 1925),
    # PER2-010 (parte 2b): em 2001 a mesma página chama o Olímpico Somos Perú também de "Olímpico San Luis" (5 jogos; a
    # tabela final tem 16 clubes, com o Olímpico Somos Perú em 13º com 30 jogos)
    (r"olimpico san luis", "Olímpico Somos Perú", 2001, 2001),
    # PER2-018 (parte 2b): o "Univ. Cesar vallejo Moquegua" das tabelas de 2024 é o U.C.V. Moquegua dos jogos, não o César
    # Vallejo de Trujillo (que jogou a 1ª divisão em 2024: "Univ. Cesar Vallejo (Trujillo)", 17º, rebaixado)
    (r"univ cesar vallejo moquegua", "Deportivo Moquegua", 0, _T),
    (r"a ?d ?a jaen", "ADA Jaén", 0, _T), (r"(hijos de )?acosvinchos", "Hijos de Acosvinchos", 0, _T),
    (r"alfredo salinas?", "Alfredo Salinas", 0, _T), (r"alianza cristiana", "Alianza Cristiana", 0, _T),
    (r"(alianza )?unicachi", "Alianza Unicachi", 0, _T), (r"america", "América Cochahuayco", 2000, 2001),
    (r"america cochahuyaco", "América Cochahuayco", 0, _T), (r"(u|u de|universitario de) america( fc)?", "Universitario de América", 0, _T),
    (r"(s )?ancash", "Sport Áncash", 2010, _T), (r"atlantico grau", "Atlético Grau", 0, _T),
    (r"atletico independiente", "Atlético Independiente", 0, _T), (r"aurora( chancayllo)?", "Aurora Chancayllo", 2000, 2002),
    (r"(deportivo )?aviacion( f ?a ?p| fap| coopsol)?", "Deportivo Coopsol", 1995, _T), (r"bella esperanza", "Bella Esperanza", 0, _T),
    (r"bentin tacna heroica", "Bentín Tacna Heroica", 0, _T),
    (r"(c d )?serrato pacasmayo|willy serrato", "Willy Serrato", 0, _T), (r"comerciantes (fc|futbol club)", "Comerciantes FC", 0, _T),
    (r"cultural santa rosa( pnp)?", "Los Chankas", 0, _T), (r"def(ensor)? san alejandro", "Defensor San Alejandro", 0, _T),
    (r"defensor mayta capac", "Defensor Mayta Cápac", 0, _T),
    (r"(defensor |juv |juventud )?villa del mar", "Defensor Villa del Mar", 0, _T),
    (r"dep academia cantolao", "Academia Cantolao", 0, _T), (r"(dep|deportivo|sport) coopsol|coopsol", "Sport Coopsol", 2000, 2003),
    (r"(dep|deportivo) coopsol|coopsol", "Deportivo Coopsol", 2009, _T),
    (r"(dep|deportivo) hualgayoc", "Deportivo Hualgayoc", 0, _T), (r"(dep|deportivo) moquegua", "Deportivo Moquegua", 0, _T),
    (r"dep san simon", "San Simón", 0, _T), (r"deportivo a ?e ?l ?u", "AELU", 0, _T),
    (r"deportivo curibamba", "Deportivo Curibamba", 0, _T), (r"deportivo zuniga", "Deportivo Zúñiga", 0, _T),
    (r"enrique lau chun", "Enrique Lau Chun", 0, _T), (r"estudiantil cni", "CNI", 0, _T),
    (r"fc cajamarca", "FC Cajamarca", 0, _T), (r"fc (san )?marcos", "FC San Marcos", 2020, _T),
    (r"(hijos )?yurimaguas", "Hijos de Yurimaguas", 1995, _T), (r"idunsa", "IDUNSA", 0, _T),
    (r"huracan san agustin", "Huracán San Agustín", 0, _T), (r"jose carlos mariategui", "José Carlos Mariátegui", 0, _T),
    (r"juventud chorr?illos", "Juventud Chorrillos", 0, _T), (r"union lazo", "Unión Lazo", 0, _T),
    (r"la pena (sc|sporting( club)?)", "La Peña Sporting", 0, _T), (r"lawn tennis|meteor lawn tennis", "Lawn Tennis", 1980, _T),
    (r"meteor junin", "Meteor Sport Club", 0, _T), (r"m sucre de paramonga", "Mariscal Sucre de Paramonga", 0, _T),
    (r"minero", "Atlético Minero", 2005, _T), (r"mixto estudiantil", "Mixto Estudiantil", 0, _T),
    (r"municipal chorrillos", "Municipal Chorrillos", 0, _T),
    (r"olimpico( somos( peru)?| aurora( miraflores)?)?", "Olímpico Somos Perú", 1995, 2010),
    (r"pirata f ?c", "Pirata FC", 0, _T), (r"real academia", "Real Academia", 0, _T),
    (r"(univ |universidad )?(de )?san marcos", "Universidad San Marcos", 1995, 2015), (r"santa marina", "Santa Marina", 0, _T),
    (r"santos f ?c", "Santos FC (Peru)", 0, _T), (r"somos aduanas?", "Somos Aduanas", 0, _T),
    (r"sport aguila", "Sport Águila", 0, _T), (r"sport agustino", "Sport Agustino", 0, _T),
    (r"sport chavelines( jr)?", "Sport Chavelines", 0, _T), (r"sport victoria", "Sport Victoria", 0, _T),
    (r"tecn(ologico)? (suiza )?campo verde", "Tecnológico Suiza Campo Verde", 0, _T), (r"telefunken 20", "Telefunken 20", 0, _T),
    (r"u ?c ?v moquegua", "Deportivo Moquegua", 0, _T), (r"union de campeones", "Unión de Campeones", 0, _T),
    # campeões da lista da RSSSF: "ADO (Atlético Deportivo Olimpico)" (1970) é o Atlético Olímpico; "Gonzáles Prada"
    # (1983, 1984) é o Unión Gonzales Prada; o Sportivo Uruguay (1929, Intermedia) só está na lista
    (r"ado( atletico deportivo olimpico)?", "Atlético Olímpico", 1960, 1980), (r"gonzales prada", "Unión Gonzales Prada", 0, _T),
    (r"sportivo uruguay", "Sportivo Uruguay", 0, 1950),
    (r"juan pablo ii( college)?", "Juan Pablo II", 0, _T), (r"union supe", "Unión Supe", 0, _T), (r"unive cesar vallejo", "César Vallejo", 0, _T),
    (r"union gonzalez prada", "Unión Gonzales Prada", 0, _T), (r"virgen de chapi", "Virgen de Chapi", 0, _T),
]
CLUBES = {**clubes_per.CLUBES, **CLUBES_2}
assert all(e in CLUBES for _, e, _, _ in REGRAS_2), [e for _, e, _, _ in REGRAS_2 if e not in CLUBES]

# (sem "II": o "Juan Pablo II" não é reserva; com as aspas tipográficas, "Sport Huancayo “B”", 2026)
_RESERVA = re.compile(r"^(.*?\S)\s+(?:\"B\"|'B'|“B”|B)$")


def clube(nome: str, ano: int, cidade: str | None = None) -> str | None:
    """Nome de exibição para a grafia `nome` numa edição de `ano` (None: não reconhecido)."""
    nome = re.sub(r"\{\{.*$", "", nome).strip()
    nome = re.sub(r"\s*\[[^\]]*\]$", "", nome).strip()   # notas grudadas no nome
    nome = nome.split("|")[-1].strip()   # link inteiro da Wikipédia: vale o texto mostrado
    nome = re.sub(r"\s*\([^)]*\)$|\*+$", "", nome).strip()   # cidade da RSSSF ("Cobresol (Moquegua)") e chamada
    if m := _RESERVA.match(nome):   # "Sporting Cristal B": reservas
        x = clube(m.group(1), ano)
        if x is None:
            return None
        x = x if x.endswith(" (reservas)") else f"{x} (reservas)"
        CLUBES.setdefault(x, CLUBES.get(x[: -len(" (reservas)")], SEM))
        return x
    k = re.sub(r"\s+", " ", chave(nome)).strip()
    k = re.sub(r" ([fsc]) c$", r" \1c", k)   # "F. C.", "S. C.", "C. F." juntos
    for rx, exib, a0, a1 in REGRAS_2:
        if a0 <= ano <= a1 and re.fullmatch(rx, k):
            return exib
    return clubes_per.clube(nome, ano)
