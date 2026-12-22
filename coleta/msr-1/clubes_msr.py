"""Identidade dos clubes da 1ª divisão de Montserrat: cada grafia -> nome de exibição único no mundo.

Regras (docs/agentes-internacionais-COMECE-AQUI.md, seção 4), decididas em 22/12/2026 com a lista de campeões da RSSSF
(tablesm/montserratchamp.html, em data/coleta/msr-1/rsssf/) e as páginas das temporadas:
- como a RSSSF conta: o "Police" campeão de 1974 separado do Royal Montserrat Police Force (5 títulos de 1995/96 a 2016); o
  Royal Montserrat Police Force = "Police FC" = "Police" das páginas de 1996/97 em diante;
- pelas páginas: Ideal SC = Ideal Boys SC = Ideal Printers ("Ideal Printers (formerly Ideal Boys SC) (Ideal SC)", 2002/03);
  Montserrat Volcano Observatory Tremors = MVO Tremors = Tremors; Seventh Day Adventists Trendsetters = Trendsetters;
- homônimo de clube do banco leva o país: Police (Montserrat).

REGRAS: (regex sobre a chave do nome, nome de exibição, primeiro ano, último ano), a primeira que casa vale.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "comum-concacaf"))
from rsssf_concacaf import chave  # noqa: E402

_N = lambda c=None: (c, c, "MSR")   # noqa: E731
CLUBES: dict[str, tuple[str | None, str | None, str]] = {
    "Police (Montserrat)": _N(), "Royal Montserrat Police Force": _N("Lookout"), "Bata Falcons": _N(), "Ideal SC": _N("Brades"),
    "MVO Tremors": _N("Salem"), "SDA Trendsetters": _N("Lookout"), "Montserrat Secondary School": _N("Woodlands"),
}

REGRAS: list[tuple[str, str, int, int]] = [
    (r"police", "Police (Montserrat)", 1970, 1980),
    (r"(the )?royal montserrat police force( police fc)?|police( fc)?", "Royal Montserrat Police Force", 1990, 2100),
    (r"bata falcons", "Bata Falcons", 1970, 2100),
    (r"ideal( boys| printers)?( sc)?", "Ideal SC", 1990, 2100),
    (r"(montserrat volcano observatory |mvo )?tremors( sc)?|montserrat volcano observatory|mvo", "MVO Tremors", 1990, 2100),
    (r"(the )?(seventh day |seven day )?adventists? trendsetters|trendsetters", "SDA Trendsetters", 1990, 2100),
    (r"montserrat secondary school( fc)?", "Montserrat Secondary School", 1990, 2100),
]

_LIXO = re.compile(r"\s*\([^)]*\)?|\[\[|\]\]")


def _regra(k: str, ano: int) -> str | None:
    for rx, exib, a0, a1 in REGRAS:
        if a0 <= ano <= a1 and re.fullmatch(f"(?:{rx})", k):
            return exib
    return None


def clube(nome: str, ano: int, cidade: str | None = None) -> str | None:
    """Nome de exibição do clube para a grafia `nome` numa edição de `ano` (None: não reconhecido)."""
    return _regra(chave(_LIXO.sub("", nome.strip())), ano)


assert all(e in CLUBES for _, e, _, _ in REGRAS), [e for _, e, _, _ in REGRAS if e not in CLUBES]
