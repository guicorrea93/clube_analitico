"""Clubes do 3º nível uruguaio (uru-3): os da uru-2 (coleta/uru-2/clubes_uru2.py, que já inclui a uru-copa e a uru-1) mais os
que só jogaram o 3º nível. As regras daqui vêm antes e casam o nome inteiro, por faixa de anos (como as da uru-2).

Nome único no mundo (plano de coleta): cidade antes; sem cidade, "(Uruguai)"; conferido com todos os pacotes e o banco.
"""
from __future__ import annotations

import importlib.util
import re
import sys
from collections import ChainMap
from pathlib import Path

_AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(_AQUI.parent / "comum-sulamerica"))
from rsssf_sul import chave  # noqa: E402

# a uru-2 tem módulos com os mesmos nomes dos daqui (edicoes, explicacoes, ler_rsssf...): o clubes_uru2 entra pelo caminho do
# arquivo, e o que ele trouxer de outra pasta sai de sys.modules e do caminho
_MODS = ("edicoes", "explicacoes", "ler_rsssf", "wikipedia_jogos", "wiki_tabelas", "conferir", "autores", "campeoes_wiki")
# (a limpeza do clubes_uru2 tira de sys.modules os módulos que não são da pasta dele, inclusive os daqui em importação: voltam)
_daqui = {m: sys.modules[m] for m in _MODS if m in sys.modules}
_spec = importlib.util.spec_from_file_location("clubes_uru2", _AQUI.parent / "uru-2" / "clubes_uru2.py")
clubes_uru2 = importlib.util.module_from_spec(_spec)
sys.modules["clubes_uru2"] = clubes_uru2
_spec.loader.exec_module(clubes_uru2)
sys.modules.update(_daqui)
for _p in list(sys.path):
    if Path(_p).name in ("uru-1", "uru-2", "uru-copa"):
        sys.path.remove(_p)
for _m in ("edicoes", "explicacoes", "ler_rsssf", "wikipedia_jogos", "wiki_tabelas", "conferir", "autores", "campeoes_wiki"):
    _mod = sys.modules.get(_m)
    if _mod is not None and Path(getattr(_mod, "__file__", "") or ".").resolve().parent != _AQUI:
        del sys.modules[_m]

SEM = ("", "")
MVD = ("Montevideo", "Montevideo")
_T = 2100
# nome de exibição -> (cidade, departamento)
CLUBES_3: dict[str, tuple[str, str]] = {
    "Coraceros Polo Club": MVD, "Los Gorriones": MVD, "Deportivo LSM": MVD,
    # "Club Deportivo Italiano" (a RSSSF escreve assim nos goleadores de 2002): outro clube que o Sportivo Italiano de 1985
    "Deportivo Italiano de Montevideo": MVD,
    # campeões dos anos sem jogos (listas da RSSSF): clubes de Montevideo que não aparecem em outra coleta
    "Worcester de Montevideo": MVD, "Washington de Montevideo": MVD, "Tiro Federal de Montevideo": MVD,
    "Maroñas de Montevideo": MVD, "Deportivo Juventud de Montevideo": MVD, "Última Hora de Montevideo": MVD,
    "Bolton Wanderers de Montevideo": MVD, "Universidad Mayor de Montevideo": MVD,
    # D-145 A (parte 3b, 26/12/2026): campeão da Intermedia da Liga Amateur de 1933 (Wikipédia es, Tercera categoría); sem
    # prova de que seja o Olimpia de Montevideo da uru-1 (que se fundiu no River Plate em 1932): cadastro à parte
    "Montevideo Olimpia": MVD,
}
# (regex sobre a chave do nome, nome de exibição, primeiro ano, último ano); a primeira que casa vale
REGRAS_3: list[tuple[str, str, int, int]] = [
    # campeões das listas da RSSSF (o nome vem sem os prefixos "C.A.", "Club Social y Deportivo"... e sem "F.C.": _base)
    (r"huracan( fc)?( paso de la arena( montevideo)?)?", "Huracán de Paso de la Arena", 1954, _T),
    (r"huracan del p ?a", "Huracán de Paso de la Arena", 1954, _T),   # 2000: "Huracán del P.A" na tabela
    (r"c ?s italiano", "Sportivo Italiano de Montevideo", 0, _T),
    (r"canillitas( del uruguay)?", "Canillitas", 0, _T),
    (r"(club )?oriental de futbol", "Oriental de La Paz", 0, _T),
    (r"rosarino central", "Rosarino Central", 0, _T),
    (r"oriental", "Oriental", 0, 1939),
    (r"juventud( las piedras( canelones)?)?", "Juventud de Las Piedras", 1980, _T),
    (r"torque", "Montevideo City Torque", 2000, _T),
    (r"artigas", "Artigas de Montevideo", 1900, _T),
    (r"uruguay montevideo", "Uruguay Montevideo", 0, _T),
    (r"san carlos", "San Carlos de Montevideo", 1930, 1950),
    (r"worcester", "Worcester de Montevideo", 0, 1940), (r"washington", "Washington de Montevideo", 0, 1940),
    (r"tiro federal", "Tiro Federal de Montevideo", 0, 1940), (r"maronas", "Maroñas de Montevideo", 0, 1941),
    (r"deportivo juventud", "Deportivo Juventud de Montevideo", 0, 1943),
    # vices da Wikipédia es de 1913-1993 (URU3-015, parte 3b): os nomes que as regras de cima não pegavam nesses anos
    (r"sayago", "Sayago", 1913, 1919), (r"basanez", "Basáñez", 1920, 1929), (r"montevideo olimpia", "Montevideo Olimpia", 1930, 1940),
    (r"ultima hora", "Última Hora de Montevideo", 0, 1940), (r"bolton wanderers", "Bolton Wanderers de Montevideo", 0, 1940),
    (r"universidad mayor", "Universidad Mayor de Montevideo", 0, _T),
    (r"(ca )?alto peru", "Alto Perú", 0, _T),
    (r"(ca )?platense", "Platense de Montevideo", 0, _T),
    (r"(ca |cd |ccyd )?(parque|pque)( d(el)?)?( plata|p)?", "Parque del Plata", 0, _T),
    (r"(ca )?oriental( la paz| lp| de l ?p)?", "Oriental de La Paz", 1940, _T),
    (r"(ca )?terremoto", "Terremoto", 0, _T),
    (r"(csyd )?(los )?halcones", "Los Halcones", 0, _T),
    (r"coraceros polo( club)?", "Coraceros Polo Club", 0, _T),
    (r"(ca )?los gorriones", "Los Gorriones", 0, _T),
    (r"deportivo (lsm|luis suarez messi)", "Deportivo LSM", 0, _T),
    (r"deutscher fk( montevideo)?", "Deutscher FK", 0, _T),
    (r"(sportivo )?bella italia", "Bella Italia", 0, _T),
    (r"canadian( keguay)?", "Canadian", 0, _T),
    # URU3-018 (parte 3b, 25/12/2026): nas tabelas de 2006 e 2007 da RSSSF (uru3-06, uru3-08) "CSyD Huracán" sem o "Buceo" é
    # o de Paso de la Arena ("[Paso de la Arena, Montevideo]" ao lado; o Huracán Buceo de 2006 está em "-.CSyD Huracán Buceo
    # excluded" e não joga 2007)
    (r"csyd huracan", "Huracán de Paso de la Arena", 2006, 2008),
    (r"csyd huracan( buceo)?", "Huracán Buceo", 0, _T),
    (r"(centro atletico )?lito", "Lito", 0, _T),
    (r"boston r", "Boston River", 0, _T),
    (r"uruguay (m ?video|montev|mvdeo)", "Uruguay Montevideo", 0, _T),
    # "Italiano" sozinho de 1990 em diante: o Deportivo Italiano ("CD Italiano" nos jogos de 2022-2026, "Dep. Italiano" em
    # 1999-2002); o Sportivo Italiano (campeão de 1985) vem como "C.S. Italiano"
    (r"(cd |d |dep |deportivo )?italiano", "Deportivo Italiano de Montevideo", 1990, _T),
]
# (ChainMap: os reservas que o clubes_uru2 acrescenta ao dicionário dele aparecem aqui também)
CLUBES = ChainMap(CLUBES_3, clubes_uru2.CLUBES)
assert all(e in CLUBES for _, e, _, _ in REGRAS_3), [e for _, e, _, _ in REGRAS_3 if e not in CLUBES]


def _regra(nome: str, ano: int) -> str | None:
    k = re.sub(r"\s+", " ", chave(nome)).strip()
    k = re.sub(r"\b([fsc]) c\b", r"\1c", k)   # "F. C.", "S. C." juntos
    for rx, exib, a0, a1 in REGRAS_3:
        if a0 <= ano <= a1 and re.fullmatch(rx, k):
            return exib
    return None


def clube(nome: str, ano: int, cidade: str | None = None) -> str | None:
    """Nome de exibição para a grafia `nome` numa edição de `ano` (None: não reconhecido)."""
    nome = nome.strip()
    if cidade and (x := _regra(f"{nome} {cidade}", ano)):
        return x
    if x := _regra(nome, ano) or _regra(re.sub(r"\s*\([^)]*\)\s*$", "", nome), ano) or clubes_uru2.clube(nome, ano, cidade):
        return x
    b = _base(nome)
    return (_regra(b, ano) or clubes_uru2.clube(b, ano)) if b != nome else None


def _base(nome: str) -> str:
    """Nome das listas da RSSSF sem os prefixos e sufixos formais ("C:A: Fénix", "Club Social y Deportivo Villa Española",
    "Salus F.C.", "La Luz Tacurú F.C. (former La Luz)")."""
    n = re.sub(r"\s*\(former [^)]*\)", "", nome)
    n = re.sub(r"^(C\.A\.|C:A:|C\.S\.(?= [A-Z][a-z]{3})|I\.A\.|Club Social y Deportivo|Club Atl[eé]tico|Centro Atl[eé]tico|"
               r"Club(?! Oriental))\s+", "", n)
    n = re.sub(r"\s+(F\.C\.|S\.C\.|FC)(?=\s*(\(|$))", "", n)
    return n.strip()
