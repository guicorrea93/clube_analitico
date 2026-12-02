"""Clubes da 2ª divisão uruguaia (uru-2): as regras daqui vêm antes das da Copa AUF Uruguay (coleta/uru-copa/clubes_copa.py)
e da 1ª divisão (coleta/uru-1/clubes_uru.py), que valem para os clubes que já estão nelas. Casam o nome inteiro, por faixa de
anos.

Times reservas de clubes da 1ª (a Segunda División de 1903-1914 os tinha: "C.U.R.C.C. (II)", "Nacional (II)") entram como
clube à parte, "<clube> (reservas)", como na 2ª divisão argentina.
Nome único no mundo (plano de coleta): cidade antes; sem cidade, "(Uruguai)"; conferido com todos os pacotes e o banco.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

_AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(_AQUI.parent / "comum-sulamerica"))
sys.path.insert(0, str(_AQUI.parent / "uru-copa"))
import clubes_copa  # noqa: E402
from rsssf_sul import chave  # noqa: E402

# clubes_copa põe as pastas da uru-1 e da uru-copa no sys.path: os nomes de módulo (edicoes, explicacoes, ler_rsssf...)
# coincidem com os da uru-2; tira as duas depois do import
for _p in [str(_AQUI.parent / "uru-1"), str(_AQUI.parent / "uru-copa")]:
    while _p in sys.path:
        sys.path.remove(_p)
for _m in ("edicoes", "explicacoes", "ler_rsssf", "wikipedia_jogos", "conferir", "autores", "campeoes_wiki"):
    _mod = sys.modules.get(_m)
    if _mod is not None and str(_AQUI) not in str(getattr(_mod, "__file__", "")):
        del sys.modules[_m]

SEM = ("", "")
MVD = ("Montevideo", "Montevideo")
_T = 2100
# nome de exibição -> (cidade, departamento). Identidade pelo artigo da Wikipédia em espanhol linkado nas páginas de
# temporada: "Huracán" de 2010-11 a 2016 é o Huracán FC de Paso de la Arena (fundado em 1954), não o Huracán Buceo; "Platense
# Wanderers" (1995) é o Platense; o Artigas de 2025 é o Club Atlético Artigas de Montevideo (o grupo que o gerencia levou o
# mando para o departamento de Artigas). Bahía, San Carlos e Wilson (Primera B de 1942-1953) não têm artigo: até os anos 1990
# a Primera B era só de clubes de Montevideo.
CLUBES_2: dict[str, tuple[str, str]] = {
    "Bahía de Montevideo": MVD, "Canillitas": MVD, "Olivol": MVD, "San Carlos de Montevideo": MVD, "Wilson": MVD,
    "Huracán de Paso de la Arena": MVD,
}
# (regex sobre a chave do nome, nome de exibição, primeiro ano, último ano); a primeira que casa vale
REGRAS_2: list[tuple[str, str, int, int]] = [
    (r"(ca )?artigas( \(?artigas\)?)?", "Artigas de Montevideo", 1940, _T), (r"bahia", "Bahía de Montevideo", 0, _T),
    (r"canillitas", "Canillitas", 0, _T), (r"olivol", "Olivol", 0, _T), (r"wilson", "Wilson", 1932, 1960),
    (r"san carlos", "San Carlos de Montevideo", 1940, 1950),
    (r"(c |club )?oriental( df)?( \(?la paz\)?| de la paz)?", "Oriental de La Paz", 1940, _T),
    (r"(aa )?durazno( fc)?( \(?durazno\)?)?", "Durazno FC", 0, _T), (r"(csyd )?cooper( \(?montevideo\)?)?", "Cooper", 0, _T),
    (r"canadian( sc)?", "Canadian", 0, _T), (r"colon( fc)?", "Colón de Montevideo", 1932, _T),
    (r"(deportivo |sportivo )?italiano", "Sportivo Italiano de Montevideo", 0, _T), (r"(ia )?potencia", "Potencia", 0, _T),
    (r"la luz( fc)?", "La Luz", 1932, _T), (r"mar de fondo( fc)?", "Mar de Fondo", 0, _T),
    (r"platense( wanderers| w)?", "Platense de Montevideo", 1932, _T), (r"salus( fc)?", "Salus", 0, _T),
    (r"uruguay( m| montevideo)?( fc)?", "Uruguay Montevideo", 1940, _T), (r"(ca )?villa teresa", "Villa Teresa", 1960, _T),
    (r"deportivo m", "Deportivo Maldonado", 0, _T), (r"iasa", "Sud América", 0, _T),
    (r"salto( fc)?( \(?salto\)?)?", "Salto FC", 0, _T),
    (r"(csyd )?frontera( rivera)?( chico| ch)?", "Frontera Rivera", 0, _T),
    (r"huracan( fc| football club)?( \(?(paso de la arena|paso arena|pa)\)?| del paso de la arena| paso de la arena| pa)",
     "Huracán de Paso de la Arena", 0, _T),
    (r"huracan( fc| football club)?( \(?d\)?)?", "Huracán de Paso de la Arena", 2010, 2017),
    (r"sportivo huracan( fc)?", "Huracán de Paso de la Arena", 0, _T),
    (r"huracan", "Huracán de Paso de la Arena", 1993, 1993),   # 1993: a RSSSF dá "Huracán (PA)"; o Buceo jogou a 2ª em 1994
]
CLUBES = {**clubes_copa.CLUBES, **CLUBES_2}
assert all(e in CLUBES for _, e, _, _ in REGRAS_2), [e for _, e, _, _ in REGRAS_2 if e not in CLUBES]


def clube(nome: str, ano: int, cidade: str | None = None) -> str | None:
    """Nome de exibição para a grafia `nome` numa edição de `ano` (None: não reconhecido)."""
    nome = re.sub(r"\{\{.*$", "", nome).strip()
    nome = re.sub(r"\s*\[[^\]]*\]$", "", nome).strip()
    nome = nome.split("|")[-1].strip()   # link inteiro da Wikipédia: vale o texto mostrado
    reservas = bool(re.search(r"\((II|2)\)\s*$|\bII$", nome))
    if reservas:
        nome = re.sub(r"\s*\((II|2)\)\s*$|\s+II$", "", nome).strip()
    k = re.sub(r"\s+", " ", chave(nome)).strip()
    x = None
    for rx, exib, a0, a1 in REGRAS_2:
        if a0 <= ano <= a1 and re.fullmatch(rx, k):
            x = exib
            break
    else:
        x = clubes_copa.clube(nome, ano)
    if x and reservas:
        x = f"{x} (reservas)"
        CLUBES.setdefault(x, CLUBES.get(x[: -len(" (reservas)")], SEM))
    return x
