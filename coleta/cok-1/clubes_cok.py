"""Identidade dos clubes das Ilhas Cook (cok-1): todos de Rarotonga; cada grafia da RSSSF vira um clube, com a vila (cidade)
e a ilha (região).

Decisões aprovadas pelo Guilherme em 02/12/2026, depois de pesquisa a fundo (RSSSF, Wikipédia, ogol, federação):
- "Puaikura" = Arorangi FC (renomeado em 2013; a RSSSF soma os títulos: "Puaikura FC [includes Arorangi FC]"; em 2001 a
  página usa os dois nomes);
- "Nikao Sokattak" (Nikao, Sokattack, Sokattack Nikao, Nikao Sokattack);
- "Tupapa Maraerenga" (Tupapa, Tupapa FC);
- "Matavera" = Matavera-Ngatangiia (o nome desde 2019; mesmo código no ogol);
- Avatiu, Takuvaine, Titikaveka; "PTC Coconuts" (campeão de 1995) é clube à parte;
- times B: em 2000 a liga teve times A e B de Nikao, Avatiu e Arorangi; os A são o próprio clube, e os B entram como clubes à
  parte, só nesse ano ("Nikao Sokattak B", "Avatiu B", "Puaikura B").

Uso: clube(nome, ano) -> nome de exibição (ou None).
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "comum-oceania"))
from rsssf_oce import chave  # noqa: E402

RAR = "Rarotonga"
# nome de exibição -> (vila, ilha)
CLUBES: dict[str, tuple[str, str]] = {
    "Tupapa Maraerenga": ("Avarua", RAR), "Nikao Sokattak": ("Avarua", RAR), "Avatiu": ("Avarua", RAR),
    "Takuvaine": ("Avarua", RAR), "Puaikura": ("Arorangi", RAR), "Titikaveka": ("Titikaveka", RAR),
    "Matavera": ("Matavera", RAR), "PTC Coconuts": ("", RAR),
    "Nikao Sokattak B": ("Avarua", RAR), "Avatiu B": ("Avarua", RAR), "Puaikura B": ("Arorangi", RAR),
}

# (regex sobre chave(nome), nome de exibição, ano inicial, ano final); a primeira que casa vale
REGRAS: list[tuple[str, str, int, int]] = [
    (r"^(nikao|sokattac?k|sockattack)( (nikao|sokattac?ks?|sockattack))?( fc)? b$", "Nikao Sokattak B", 2000, 2000),
    (r"^avatiu( fc)? b$", "Avatiu B", 2000, 2000),
    (r"^arorangi( fc)? b$", "Puaikura B", 2000, 2000),
    (r"^(nikao|sokattac?k|sockattack)( (nikao|sokattac?ks?|sockattack))?( fc)?( a)?$", "Nikao Sokattak", 1950, 2100),
    (r"^(tupapa|tupapu)( maraerenga)?( fc)?$", "Tupapa Maraerenga", 1950, 2100),
    (r"^(arorangi|arurangi|puaikura|puaikara)( fc)?( a)?$", "Puaikura", 1950, 2100),
    (r"^matavera( ngat\w*)?( fc)?$", "Matavera", 1950, 2100),
    (r"^(avatiu|ataviu)( fc)?( a)?$", "Avatiu", 1950, 2100),
    (r"^(ptc|pts) coconuts$", "PTC Coconuts", 1950, 2100),
    (r"^takuvaine( (fc|sc|tutakimoa fc))?$", "Takuvaine", 1950, 2100),
    (r"^titikaveka( fc)?$", "Titikaveka", 1950, 2100),
]
_NOMES_CHAVE = {chave(n): n for n in CLUBES}


def clube(nome: str, ano: int) -> str | None:
    k = chave(re.sub(r"\s*\([^)]*\)\s*$", "", nome))
    for kk in dict.fromkeys((k, re.sub(r" (fc|football club)$", "", k))):
        for rx, nome_ex, a0, a1 in REGRAS:
            if a0 <= ano <= a1 and re.match(rx, kk):
                return nome_ex
        if kk in _NOMES_CHAVE:
            return _NOMES_CHAVE[kk]
    return None
