"""Identidade dos clubes de Samoa (sam-1): todos de Upolu; cada grafia da RSSSF vira um clube, com a vila (cidade) e a ilha
(região).

Decisões aprovadas pelo Guilherme em 02/12/2026, depois de pesquisa a fundo (RSSSF, Wikipédia, ogol):
- "Kiwi" = Kiwi SC = Vailima Kiwi FC (Malifa; um código só no ogol);
- "Sogi" = Gold Star (Sogi) = Goldstar Sogi FC = Sogi SC;
- "Lepea" = Strickland Brothers (Lepea) = Strickland Brothers Lepea = Lepea SC/FC; e o Tuanaimoto Breeze, campeão de 2005,
  é o Lepea com outro nome (Wikipédia e nota da RSSSF de 2004: "Lepea apparently renamed Tuanaimato Breeze");
- "Lupe ole Soaga" (Lupe o le Soaga, Lupe Ole Soaga; Magiagi); "Moaula United" (Moaula, Mouala, Moaula FC); "Moata'a"
  (Moataa); "Fa'atoia United" (Faatoia, Faiatoia); "Vaivase-Tai" (Vaivasetai, Vaivase FC; o Vaivase-Uta é outro clube);
  "Vaitele-Uta" (BSL Vaitele Uta); "Lotopa" (Lotopa Rams em 2026); "Togafuafua" (Saints, SC, FC); "Sinamoga" (OSM
  Sinamoga); "One Way Wind" (Moamoa Roosters por alguns meses em 2016; sem ligação com o Moamoa de 1999-2008);
- "Titavi" (2000: o combinado de elite, como clube) e "Samoa U-20" (a seleção sub-20, na liga de 2000);
- homônimos de outros países já no banco: "Central United (Samoa)" (AST Central United; o Central United é da Nova
  Zelândia) e "Cruz Azul (Samoa)" (o Cruz Azul é do México); cidade desconhecida nos dois.

Uso: clube(nome, ano) -> nome de exibição (ou None).
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "comum-oceania"))
from rsssf_oce import chave  # noqa: E402

UP = "Upolu"
# nome de exibição -> (vila, ilha)
CLUBES: dict[str, tuple[str, str]] = {
    "Kiwi": ("Malifa", UP), "Sogi": ("Sogi", UP), "Lepea": ("Lepea", UP), "Lupe ole Soaga": ("Magiagi", UP),
    "Moaula United": ("Motauto", UP), "Moata'a": ("Moata'a", UP), "Fa'atoia United": ("", UP), "Vaivase-Tai": ("Vaivase Tai", UP),
    "Vaivase-Uta": ("", UP), "Vaitele-Uta": ("", UP), "Lotopa": ("Lotopa", UP), "Togafuafua": ("", UP), "Sinamoga": ("", UP),
    "One Way Wind": ("", UP), "Moamoa": ("Moamoa", UP), "Moamoatai": ("", UP), "Titavi": ("", UP), "Samoa U-20": ("Apia", UP),
    "Central United (Samoa)": ("", UP), "Cruz Azul (Samoa)": ("", UP), "Adidas": ("Alamagoto", UP), "Alamagoto": ("Alamagoto", UP),
    "Apia Youth": ("Apia", UP), "Brothers United": ("", UP), "Lion of Judah": ("Aele", UP), "Alafua": ("Alafua", UP),
    "FOPA": ("", UP), "YFC": ("", UP), "Laiovaea": ("", UP), "SCOPA": ("Apia", UP), "Hosanna": ("", UP), "Konica": ("", UP),
    "Maagao": ("", UP), "Vaiala": ("Vaiala", UP), "Leauvaa": ("Leauvaa", UP), "Faleasi'u": ("Faleasi'u", UP),
    "USP": ("Alafua", UP), "Vaimoso": ("Vaimoso", UP), "Vaiusu": ("Vaiusu", UP), "Vaitoloa": ("Vaitoloa", UP),
    "Vaipuna": ("", UP),
}

# (regex sobre chave(nome), nome de exibição, ano inicial, ano final); a primeira que casa vale
REGRAS: list[tuple[str, str, int, int]] = [
    (r"^(vailima )?kiwi( (fc|sc|soccer club))?$", "Kiwi", 1970, 2100),
    (r"^(g ?star |gold ?star )?sogi( (fc|sc))?$|^gold ?star$", "Sogi", 1970, 2100),
    (r"^(strickland brothers )?lepea( (fc|sc))?$|^strickland brothers$|^(tuanaimoto|tuanaimato|tunaimato)( br(eeze)?)?$",
     "Lepea", 1970, 2100),
    (r"^lupe( (o le|ole|o) soaga)?( sc)?$", "Lupe ole Soaga", 1970, 2100),
    (r"^m(oa|ou)[ua]?la( united)?( (fc|sc))?$", "Moaula United", 1970, 2100),
    (r"^moata ?a( (fc|sc|soccer( club)?))?$", "Moata'a", 1970, 2100),
    (r"^(faatoia|fa atoia|faiatoia|fagatoia)( u(nited)?)?( fc)?$", "Fa'atoia United", 1970, 2100),
    (r"^vaivase ?tai( fc)?$|^vaivase( fc)?$", "Vaivase-Tai", 1970, 2100),
    (r"^vaivase ?uta$", "Vaivase-Uta", 1970, 2100),
    (r"^(bsl )?vaitele ?uta( sc)?$", "Vaitele-Uta", 1970, 2100),
    (r"^lotopa( rams)?( sc)?$", "Lotopa", 1970, 2100),
    (r"^tog[au]fuafua( (saints|sc|fc))?$", "Togafuafua", 1970, 2100),
    (r"^(osm )?sinamoga$", "Sinamoga", 1970, 2100),
    (r"^one way wind$|^moamoa roosters$", "One Way Wind", 2010, 2100),
    (r"^moa ?moa$", "Moamoa", 1970, 2100),
    (r"^(national )?u(nder)? ?20$", "Samoa U-20", 2000, 2000),
    (r"^(ast )?central( u(nited)?)?( fc)?$", "Central United (Samoa)", 1970, 2100),
    (r"^g?[cg]ruz azull?$", "Cruz Azul (Samoa)", 1970, 2100),
    (r"^adidas( (sc|soccer club))?$", "Adidas", 1970, 2100),
    (r"^scopa$|^samoa college old pupils association$", "SCOPA", 1970, 2100),
    (r"^alamagoto( fc)?$", "Alamagoto", 1970, 2100),
    (r"^usp( (fc|soccer club))?$|^university (of )?(the )?south pacific$", "USP", 1970, 2100),
    (r"^vaipuna( sc)?$", "Vaipuna", 1970, 2100),
    (r"^vaiusu( sc)?$|^vaisue$", "Vaiusu", 1970, 2100),
    (r"^vaitoloa( (fc|sc|united( fc)?))?$", "Vaitoloa", 1970, 2100),
    (r"^vaimoso( sc)?$", "Vaimoso", 1970, 2100),
    (r"^leauvaa( sc)?$|^leuvaa( sc)?$", "Leauvaa", 1970, 2100),
    (r"^brothers united( fc)?$", "Brothers United", 1970, 2100),
    (r"^lion of judah( fc)?$", "Lion of Judah", 1970, 2100),
    (r"^faleasi ?u( fc)?$", "Faleasi'u", 1970, 2100),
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
