"""Identidade dos clubes da liga dos Emirados: cada grafia de cada fonte (RSSSF, ogol, Wikipédia) aponta para um clube.

Nome de exibição: o nome árabe com hífen, na grafia do ogol (o nome pelo qual o clube é conhecido no Brasil). Homônimo
de clube de outro país leva a cidade (plano único, 2.2): Al-Wahda de Abu Dhabi, Al-Nasr de Dubai, Al-Shabab de Dubai
(o Al-Shabab puro é o saudita), Al-Arabi de Umm Al Quwain, Al-Urooba de Fujairah.

Identidade (decisão do Guilherme, 25/11/2026):
- Shabab Al-Ahli = Al-Ahli de Dubai (a fusão de 2017 com o Al-Shabab e o Dubai CSC continua o Al-Ahli, que conta os
  títulos dele); o Al-Shabab de Dubai (Al-Shabab Al-Arabi de 2012 a 2017) e o Dubai CSC são clubes separados;
- Sharjah = Al-Oroba (o campeão de 1973/74; troca de nome na mesma cidade);
- Al-Shaab (Sharjah) é separado (fechou em 2017, juntando-se ao Sharjah);
- Emirates Club = Oman Club (Ras Al Khaimah, 1969; Al Qadsia em 1982; Emirates em 1984): mesma linhagem e cidade; o Ras Al
  Khaimah Club, que se juntou a ele em 2011, fica separado (como na fusão de Dubai);
- Khor Fakkan = Al-Khaleej de Khor Fakkan (1981; novo nome em 2017);
- Al-Urooba de Fujairah (Mirbah e Qidfa, 1972) não é o Al-Oroba do Sharjah;
- Dibba Al-Fujairah (Dibba FC, 1967) e Dibba Al-Hisn (1980, emirado de Sharjah) são clubes diferentes;
- Ittihad Kalba = Kalba Union (a RSSSF dos anos 1990 traduz o nome); Al-Fujairah = Al-Ahli de Fujairah.
Fonte das identidades: os artigos dos clubes na Wikipédia em inglês (consulta de 02/12/2026).

CLUBES: nome de exibição -> (cidade, emirado). REGRAS: (regex sobre a grafia, sem "Al"/"Al-"/"Club"/"FC"/"SC", em
minúsculas) -> nome. Grafia sem regra é erro (de propósito).
"""
from __future__ import annotations

import re
import unicodedata

CLUBES: dict[str, tuple[str, str]] = {
    "Al-Ain": ("Al-Ain", "Abu Dhabi"),
    "Al-Wahda de Abu Dhabi": ("Abu Dhabi", "Abu Dhabi"),
    "Al-Jazira": ("Abu Dhabi", "Abu Dhabi"),
    "Baniyas": ("Abu Dhabi", "Abu Dhabi"),
    "Al-Dhafra": ("Madinat Zayed", "Abu Dhabi"),
    "Al-Wasl": ("Dubai", "Dubai"),
    "Al-Nasr de Dubai": ("Dubai", "Dubai"),
    "Shabab Al-Ahli": ("Dubai", "Dubai"),
    "Al-Shabab de Dubai": ("Dubai", "Dubai"),
    "Dubai CSC": ("Dubai", "Dubai"),
    "Hatta": ("Hatta", "Dubai"),
    "Sharjah": ("Sharjah", "Sharjah"),
    "Al-Shaab": ("Sharjah", "Sharjah"),
    "Khor Fakkan": ("Khor Fakkan", "Sharjah"),
    "Ittihad Kalba": ("Kalba", "Sharjah"),
    "Dibba Al-Hisn": ("Dibba Al-Hisn", "Sharjah"),
    "Al-Bataeh": ("Al-Bataeh", "Sharjah"),
    "Ajman": ("Ajman", "Ajman"),
    "Al-Arabi de Umm Al Quwain": ("Umm Al Quwain", "Umm Al Quwain"),
    "Emirates Club": ("Ras Al Khaimah", "Ras Al Khaimah"),
    "Ras Al Khaimah": ("Ras Al Khaimah", "Ras Al Khaimah"),
    "Al-Fujairah": ("Fujairah", "Fujairah"),
    "Dibba Al-Fujairah": ("Dibba Al-Fujairah", "Fujairah"),
    "Al-Urooba de Fujairah": ("Qidfa", "Fujairah"),
}

REGRAS: list[tuple[str, str]] = [
    (r"^ain$", "Al-Ain"),
    (r"^wahda$", "Al-Wahda de Abu Dhabi"),
    (r"^jaz[ie]e?ra$", "Al-Jazira"),
    (r"^bani ?yas$|^baniyas$", "Baniyas"),
    (r"^dhafra$", "Al-Dhafra"),
    (r"^wasl$", "Al-Wasl"),
    (r"^nasr( \(?dubai\)?)?$", "Al-Nasr de Dubai"),
    (r"^(shabab ?/? ?ahli|shabab al[- ]ahli( dubai)?|ahl[iy]( \(?dubai\)?| club)?)$", "Shabab Al-Ahli"),
    (r"^(shabab( dubai)?|shabab ?/? ?arabi|shabab al-arabi)$", "Al-Shabab de Dubai"),
    (r"^dubai( club| csc)?$", "Dubai CSC"),
    (r"^hatta( club)?$", "Hatta"),
    (r"^(s[hj]arjah|oroba( \(sharjah\))?)$", "Sharjah"),   # Al-Oroba: o nome do Sharjah até 1974
    (r"^sha'?ab$", "Al-Shaab"),
    (r"^(khor ?fakkan|khal[ei]e?j)$", "Khor Fakkan"),
    (r"^(ittihad( \(?kalba\)?| k)?|ittihad kalba|kalba (u|union|utd\.?))$", "Ittihad Kalba"),   # "Ittihad K": uae97
    (r"^dibba al-h(isn|essen|\.)?$", "Dibba Al-Hisn"),
    (r"^bataeh$", "Al-Bataeh"),
    (r"^ajman$", "Ajman"),
    (r"^arabi$", "Al-Arabi de Umm Al Quwain"),
    (r"^emirates( club)?$", "Emirates Club"),
    (r"^(r\.? ?khaima|ras al[- ]kh[ae]i?ma[h]?)$", "Ras Al Khaimah"),
    (r"^oman( \(ras al-khaimah\))?$", "Emirates Club"),   # Oman Club: o nome do Emirates Club de 1969 a 1982
    (r"^(ahl[iy] (f|fujeira|fujairah)|fujeira|fujairah)$", "Al-Fujairah"),
    (r"^dibba( al fujairah)?$", "Dibba Al-Fujairah"),
    (r"^(urooba|oruba)$", "Al-Urooba de Fujairah"),
]


def chave(nome: str) -> str:
    s = unicodedata.normalize("NFKD", nome).encode("ascii", "ignore").decode().lower().strip()
    s = re.sub(r"\b(fc|sc|club)\b$", "", s).strip()
    s = re.sub(r"^al[- ]", "", s)
    return re.sub(r"\s+", " ", s).strip(" -.")


def clube(nome: str) -> str | None:
    k = chave(nome)
    for rx, c in REGRAS:
        if re.search(rx, k):
            return c
    return None


if __name__ == "__main__":
    import sys
    sys.stdout.reconfigure(encoding="utf-8")
    for n in sys.argv[1:]:
        print(n, "->", clube(n))
