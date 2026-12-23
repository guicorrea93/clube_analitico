"""Clubes do 3º nível paraguaio (par-3): os da par-2 (coleta/par-2/clubes_par2.py, que já inclui a par-copa e a par-1) mais
os que só jogaram a Primera B. As regras daqui vêm antes e casam o nome inteiro, por faixa de anos.

Times B (reservas) de clubes da 1ª, campeões da Tercera División ("Rubio Ñu (B)", "Sport Colombia (B)"), entram como
"<clube> (reservas)". Nome único no mundo (plano de coleta): cidade antes; sem cidade, "(Paraguai)"; conferido com todos os
pacotes e o banco.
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

# a par-2 tem módulos com os mesmos nomes dos daqui: o clubes_par2 entra pelo caminho do arquivo; a limpeza de módulos dele
# tiraria os daqui em importação (guardados e devolvidos)
_MODS = ("edicoes", "explicacoes", "ler_rsssf", "wikipedia_jogos", "wiki_tabelas", "conferir", "autores", "campeoes_wiki")
_daqui = {m: sys.modules[m] for m in _MODS if m in sys.modules}
_spec = importlib.util.spec_from_file_location("clubes_par2", _AQUI.parent / "par-2" / "clubes_par2.py")
clubes_par2 = importlib.util.module_from_spec(_spec)
sys.modules["clubes_par2"] = clubes_par2
_spec.loader.exec_module(clubes_par2)
sys.modules.update(_daqui)
for _p in list(sys.path):
    if Path(_p).name in ("par-1", "par-2", "par-copa"):
        sys.path.remove(_p)
for _m in _MODS:
    _mod = sys.modules.get(_m)
    if _mod is not None and Path(getattr(_mod, "__file__", "") or ".").resolve().parent != _AQUI:
        del sys.modules[_m]

SEM = ("", "")
_T = 2100
ASU = ("Asunción", "Asunción")
# nome de exibição -> (cidade, departamento)
CLUBES_3: dict[str, tuple[str, str]] = {
    # os três General Caballero da região de Assunção são clubes diferentes (Wikipédia em espanhol: General Caballero Sport
    # Club, de Zeballos Cué, é o "General Caballero" da par-1; Club General Bernardino Caballero, de Campo Grande; Club
    # General Caballero SF, de San Felipe). O de Campo Grande é de Luque, não de Assunção (23/12/2026: Wikipédia "Club
    # General Bernardino Caballero"; es_2012/es_2013 daqui, "Campo Grande, Luque"; RSSSF para04.html "General Caballero
    # (Campo Grande, Luque)"); a mesma cidade da par-copa (clubes_copa.py)
    "General Caballero de Campo Grande": ("Luque", "Central"), "General Caballero de San Felipe": ASU,
    "8 de Diciembre de Caacupé": ("Caacupé", "Cordillera"),   # campeão de 1989; não é o 8 de Diciembre de Caaguazú (par-2)
    "Peñarol (Paraguai)": SEM, "Sport América (Paraguai)": SEM,
    # clubes do interior nos repechajes contra o campeonato do interior (Primera B Nacional)
    "Liga Concepcionera (seleção)": ("Concepción", "Concepción"),   # 2012: a seleção da liga, vice do Nacional B
    "Deportivo Itapuense": ("Encarnación", "Itapúa"), "15 de Mayo de Utapé": ("Utapé", ""),
}
REGRAS_3: list[tuple[str, str, int, int]] = [
    (r"(club )?12 de octubre( de)? (villa aurelia|va)", "12 de Octubre de Villa Aurelia", 0, _T),
    # 2000: a RSSSF dá "Silvio Pettirossi (Encarnación)" na Primera B (da região de Assunção); o clube da Primera B em 2001 é
    # o de Assunção (Barrio Republicano), e o de Encarnación joga a liga do interior: fica o de Assunção (EXPLICACOES)
    (r"silvio pett?irossi( encarnacion)?", "Silvio Pettirossi", 2000, 2000),
    (r"(silvio )?pett?irossi( de)? (encarnacion|enc)", "Pettirossi de Encarnación", 0, _T),
    (r"(club )?(silvio )?pett?irossi( asuncion| de asuncion| barrio republicano)?", "Silvio Pettirossi", 0, _T),
    (r"(club )?12 de octubre( de)? (sd|santo domingo)", "12 de Octubre de Santo Domingo", 0, _T),
    (r"(general |gral |g )?caballero( de)? (zc|zeballos cue)|gczc|general caballero sc", "General Caballero", 0, _T),
    (r"(general |gral |g )?(bernardino )?caballero( de)? (cg|campo grande)|gccg|(club )?general bernardino caballero",
     "General Caballero de Campo Grande", 0, _T),
    (r"(general |gral |g )caballero( de)? (sf|san felipe)", "General Caballero de San Felipe", 0, _T),
    # 2001-2010: o "General Caballero" da Primera de Ascenso é o de Campo Grande (RSSSF 2004-2005: "[Campo Grande, Luque]")
    (r"(general |gral |g )caballero", "General Caballero de Campo Grande", 2001, 2010),
    (r"(club )?(atletico )?juventud( loma pyta| de loma pyta)?", "Atlético Juventud", 0, _T),
    (r"sport america", "Sport América (Paraguai)", 0, _T), (r"(club )?(sport )?colonial", "Sport Colonial", 0, _T),
    # o 3 de Febrero da Primera B é o de Assunção (Ricardo Brugada), não o de Ciudad del Este (par-1)
    (r"(3|tres) (de )?febrero( rb| fbc| ricardo brugada| de asuncion)?", "3 de Febrero de Asunción", 0, _T),
    (r"(club )?pilcomayo( fbc| f b c)?", "Pilcomayo", 0, _T), (r"(club )?3 de noviembre", "3 de Noviembre", 0, _T),
    (r"(club )?1o? de marzo( fdm)?", "1° de Marzo (FDM)", 0, _T),
    (r"(club )?cristobal colon( de)? (jas|j a saldivar|j augusto saldivar)", "Cristóbal Colón de J. Augusto Saldívar", 0, _T),
    (r"(club )?cristobal colon( n| nemby| de nemby)?", "Cristóbal Colón de Ñemby", 0, _T),
    (r"(liga )?concepcionera( de futbol)?", "Liga Concepcionera (seleção)", 0, _T),
    (r"(club )?(sportivo )?limpeno", "Sportivo Limpeño", 0, _T),
    (r"marton ledesma|(club )?(general )?martin ledesma( de)?( capiata)?", "Martín Ledesma", 0, _T),
    (r"24 de sep?tiembre( de)? (vp|valle pucu)", "24 de Setiembre de Valle Pucú", 0, _T),
    (r"24 de sep?tiembre( de)?( asuncion)?", "24 de Setiembre de Asunción", 0, 1999),
    (r"24 de sep?tiembre", "24 de Setiembre de Valle Pucú", 2000, _T),
    (r"capita figari|(club )?capitan figari( de lambare)?", "Capitán Figari", 0, _T),
    (r"(club )?presidentes? hayes", "Presidente Hayes", 0, _T), (r"(deportivo )?itapuense", "Deportivo Itapuense", 0, _T),
    (r"(club )?15 de mayo( de)?( utape)?", "15 de Mayo de Utapé", 0, _T),
    (r"tacuari|tacuary( fbc| football club)?", "Tacuary", 0, _T), (r"(club )?cerro cora", "Cerro Corá", 0, _T),
    (r"(club )?fernando de la mora", "Fernando de la Mora", 0, _T),
    (r"(sportivo )?(coronel )?valois rivarola( fbc| f b c)?", "Valois Rivarola", 0, _T),
    (r"8 de diciembre( de)? caacupe", "8 de Diciembre de Caacupé", 0, _T), (r"(club )?penarol", "Peñarol (Paraguai)", 0, _T),
    (r"(club )?29 de sep?tiembre( de)?( luque)?", "29 de Setiembre", 0, _T),
    (r"(deportivo )?humaita( de)?( roque alonso| mariano roque alonso)?( fbc)?", "Deportivo Humaitá", 0, _T),
    (r"(sportivo )?trinidense", "Sportivo Trinidense", 0, _T), (r"(sportivo )?iteno( de ita)?", "Sportivo Iteño", 0, _T),
    (r"(club )?olimpia( de)? ita", "Olimpia de Itá", 0, _T), (r"general genes( de villa morra)?", "General Genes", 0, _T),
    (r"(deportivo )?pinoza", "Deportivo Pinozá", 0, _T),
    (r"independiente( cg| fbc)?( de)?( campo grande)?", "Independiente de Campo Grande", 0, _T),
    (r"(club )?sport colombia", "Sport Colombia", 0, _T), (r"(club )?oriental", "Club Oriental (Paraguai)", 0, _T),
    (r"(club )?general diaz", "General Díaz", 0, _T), (r"(club )?rubio nu", "Rubio Ñu", 0, _T),
    (r"(deportivo )?recoleta", "Deportivo Recoleta", 0, _T), (r"(club )?(sportivo )?ameliano", "Sportivo Ameliano", 0, _T),
    (r"(club )?(sportivo )?san lorenzo", "Sportivo San Lorenzo", 0, _T),
    (r"(club )?(atletico )?tembetary", "Atlético Tembetary", 0, _T),
    (r"(club )?(atl |atletico )?colegiales", "Atlético Colegiales", 0, _T),
]
CLUBES = ChainMap(CLUBES_3, clubes_par2.CLUBES)
assert all(e in CLUBES for _, e, _, _ in REGRAS_3), [e for _, e, _, _ in REGRAS_3 if e not in CLUBES]


def clube(nome: str, ano: int, cidade: str | None = None) -> str | None:
    """Nome de exibição para a grafia `nome` numa edição de `ano` (None: não reconhecido)."""
    limpo = re.sub(r"\{\{.*$", "", nome).replace("&nbsp;", " ").strip()
    limpo = re.sub(r"\s*\[[^\]]*\]$", "", limpo).strip()
    limpo = limpo.strip("|").split("|")[-1].strip()
    # marcas da tabela da Wikipédia: "(C)" campeão, "(*)", "(#)", "**" notas
    limpo = re.sub(r"\s*\((?:C|[*#\s]+)\)|[*#]+", " ", limpo).strip()
    reservas = bool(re.search(r"\((II|2|B)\)\s*$|\s(II|B)$", limpo))
    base = re.sub(r"\s*\((II|2|B)\)\s*$|\s+(II|B)$", "", limpo).strip() if reservas else limpo
    k = re.sub(r"\s+", " ", chave(base)).strip()
    for rx, exib, a0, a1 in REGRAS_3:
        if a0 <= ano <= a1 and re.fullmatch(rx, k):
            if reservas:
                exib = f"{exib} (reservas)"
                CLUBES_3.setdefault(exib, CLUBES.get(exib[: -len(" (reservas)")], SEM))
            return exib
    return clubes_par2.clube(limpo, ano)
