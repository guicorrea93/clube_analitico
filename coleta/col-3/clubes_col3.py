"""Clubes do 3º nível colombiano (col-3): os da col-2 (coleta/col-2/clubes_col2.py, que já inclui a col-copa e a col-1) mais
os que só jogaram a Primera C. As regras daqui vêm antes e casam o nome inteiro, por faixa de anos.

Times de base dos clubes profissionais ("Millonarios B", "América B") entram como "<clube> (reservas)", como na col-2.
Nome único no mundo (plano de coleta): cidade antes; sem cidade, "(Colômbia)"; conferido com todos os pacotes e o banco.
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

# a col-2 tem módulos com os mesmos nomes dos daqui: o clubes_col2 entra pelo caminho do arquivo; a limpeza de módulos dele
# tiraria os daqui em importação (guardados e devolvidos)
_MODS = ("edicoes", "explicacoes", "ler_rsssf", "wikipedia_jogos", "wiki_tabelas", "conferir", "autores", "campeoes_wiki")
_daqui = {m: sys.modules[m] for m in _MODS if m in sys.modules}
_spec = importlib.util.spec_from_file_location("clubes_col2", _AQUI.parent / "col-2" / "clubes_col2.py")
clubes_col2 = importlib.util.module_from_spec(_spec)
sys.modules["clubes_col2"] = clubes_col2
_spec.loader.exec_module(clubes_col2)
sys.modules.update(_daqui)
for _p in list(sys.path):
    if Path(_p).name in ("col-1", "col-2", "col-copa"):
        sys.path.remove(_p)
for _m in _MODS:
    _mod = sys.modules.get(_m)
    if _mod is not None and Path(getattr(_mod, "__file__", "") or ".").resolve().parent != _AQUI:
        del sys.modules[_m]

SEM = ("", "")
_T = 2100
# nome de exibição -> (cidade, departamento)
_BOG = ("Bogotá", "Bogotá D.C.")
CLUBES_3: dict[str, tuple[str, str]] = {
    "Milán de Bogotá": _BOG, "Deportivo Junior de Bogotá": _BOG, "Compensar": _BOG,
    "Real San Jorge": ("Montelíbano", "Córdoba"), "Paz y Futuro": ("Cúcuta", "Norte de Santander"),
    "Boca Juniors de Soledad": ("Soledad", "Atlántico"), "Boca Juniors de Sincelejo": ("Sincelejo", "Sucre"),
    "Palmares FC": ("Villanueva", "Casanare"), "Electrohuila FC": ("Neiva", "Huila"),
    # 2021-2026 (Primera C amadora): campeões e vices da ficha da Wikipédia
    "Filipenses": ("Turbo", "Antioquia"), "Unión Pacífico Sur": ("Tumaco", "Nariño"), "Total Soccer": ("Medellín", "Antioquia"),
    "Equipo Azul": ("Valledupar", "Cesar"), "Ciamen FC": ("Cúcuta", "Norte de Santander"),
    "La Cantera de Dosquebradas": ("Dosquebradas", "Risaralda"),
    # 2000 (grupo semifinal): Corporación Supía ("Corsupia", "CD Supía") e Corpach (sem fonte para a cidade)
    "Corporación Supía": ("Supía", "Caldas"), "Corpach": SEM,
    # 2007, grupo A (COL3-006; a cidade é a do nome; a de La Tebaida, a bandeira do Quindío da Wikipédia em espanhol, que
    # dá o La Tebaida F. C. campeão de 2005)
    "La Tebaida FC": ("La Tebaida", "Quindío"), "Deportivo Yondó": ("Yondó", "Antioquia"),
    "Carpas Ocaña": ("Ocaña", "Norte de Santander"),
}
# (regex sobre a chave do nome, nome de exibição, primeiro ano, último ano); a primeira que casa vale
REGRAS_3: list[tuple[str, str, int, int]] = [
    (r"milan( fc)?( bogota)?", "Milán de Bogotá", 0, _T),
    (r"deportivo junior( bogota)?", "Deportivo Junior de Bogotá", 1990, 2010),
    (r"compensar( bogota)?", "Compensar", 0, _T),
    # o "Chicó FC" de Bogotá, campeão de 2000, é o Boyacá Chicó (a col-2 trata o Chicó FC da Primera B como ele)
    (r"chico( fc)?( bogota)?", "Boyacá Chicó", 1990, 2001),
    (r"real san jorge( montelibano)?", "Real San Jorge", 0, _T),
    (r"paz y futuro( fc)?( cucuta)?", "Paz y Futuro", 0, _T),
    (r"boca juniors( de)? soledad", "Boca Juniors de Soledad", 0, _T),
    (r"boca juniors( de)? sincelejo", "Boca Juniors de Sincelejo", 0, _T),
    (r"palmares( fc)?( villanueva)?", "Palmares FC", 0, _T),
    (r"(ehc gobernacion )?electrohuila( fc)?( neiva)?", "Electrohuila FC", 0, _T),
    (r"universidad autonoma del caribe( barranquilla)?|uniautonoma( fc)?", "Uniautónoma", 0, _T),
    (r"deportivo dinastia( riosucio)?", "Deportes Dinastía", 0, _T),
    (r"alianza llanos( villavicencio)?", "Alianza Llanos", 0, _T),
    (r"filipenses", "Filipenses", 0, _T), (r"union pacifico sur", "Unión Pacífico Sur", 0, _T),
    (r"total soccer", "Total Soccer", 0, _T), (r"equipo azul( fc)?", "Equipo Azul", 0, _T),
    (r"ciamen( fc)?", "Ciamen FC", 0, _T), (r"la cantera", "La Cantera de Dosquebradas", 2020, _T),
    # 1992 (D-204 B): o vice "Ferro Club" da Wikipédia em espanhol (Risaralda) é o Ferroclub campeão de 1994 (RSSSF), que a
    # col-2 trata como o Santa Rosa de Cabal FC
    (r"ferro ?club", "Santa Rosa de Cabal FC", 1990, 1997),
    (r"la tebaida( fc)?", "La Tebaida FC", 0, _T), (r"(deportivo )?yondo", "Deportivo Yondó", 0, _T),
    (r"carpas( ocana)?", "Carpas Ocaña", 0, _T),
]
# (ChainMap: os reservas que o clubes_col2 acrescenta ao dicionário dele aparecem aqui também)
CLUBES = ChainMap(CLUBES_3, clubes_col2.CLUBES)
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
    # time de base de clube profissional ("Millonarios B", 'Tigres "B"'): "<clube> (reservas)"; "Corpereira" (1999) é o
    # Deportivo Pereira (a Wikipédia dá "Deportivo Pereira B")
    if re.fullmatch(r"(?i)corpereira", nome):
        nome = "Deportivo Pereira B"
    if m := re.match(r'^(.*?\S)\s+["“]?B["”]?$', nome):
        x = clube(m.group(1), ano)
        if x is None:
            return None
        x = x if x.endswith(" (reservas)") else f"{x} (reservas)"
        CLUBES.setdefault(x, CLUBES.get(x[: -len(" (reservas)")], SEM))
        return x
    return _regra(nome, ano) or _regra(re.sub(r"\s*\([^)]*\)\s*$", "", nome), ano) or clubes_col2.clube(nome, ano, cidade)
