"""Identidade dos clubes da copa da FTF (tah-copa): os da tah-1 (coleta/tah-1/clubes_tah.py, carregado com importlib) e os
que só jogam a copa (EXTRA), com cidade e ilha; também as grafias do calendário da FTF ("AS T.HINANO", "AS O.M", "AS TFC").

Decisões do agente (16/12/2026):
- "AS Postes" (1968, 1985, 1986) = AS PTT (a Wikipédia em francês escreve "AS PTT");
- "Tefana A" (2014) = AS Tefana; "Tefana B" (2014, o time reserva) é outro clube ("AS Tefana B");
- "Paea" de 1969 e 1970 = AS Manu-Ura (a tah-1 já liga o "Paea" de 1971; "A.S. Manu Ura de Paea");
- "Papeari" (1969-1970) separado do AS Juventus (de Papeari, 2001 em diante): nenhuma fonte liga os dois;
- "Entente Tefana/CSA" (1969-1970, a entente do Tefana com o CSA) separada do AS Tefana; "ASPT" = AS PTT ("A.S.P.T. aka
  A.S. Postes", RSSSF tahiti69 e tahiti70; TAHC-003); "ASTG" como a RSSSF escreve (a sigla não é explicada);
- "Marine" (1938) e "CAICT" (1945, Compagnie Autonome d'Infanterie Coloniale de Tahiti): times militares.

Uso: clube(nome, ano) -> nome de exibição (ou None).
"""
from __future__ import annotations

import importlib.util
import re
from pathlib import Path

AQUI = Path(__file__).resolve().parent
_spec = importlib.util.spec_from_file_location("clubes_tah", AQUI.parent / "tah-1" / "clubes_tah.py")
clubes_tah = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(clubes_tah)
chave = clubes_tah.chave

T, M = "Tahiti", "Mooréa"
EXTRA: dict[str, tuple[str, str]] = {
    "ASTG": ("", T), "AS Arearii": ("Rurutu", "Austrais"), "AS Hitiaa": ("Hitiaa", T),
    "AS Jeunesse Marquisienne": ("Taiohae", "Marquesas"), "AS Mahaena": ("Mahaena", T), "AS Mahitoa": ("", T),
    "AS Maire Nui": ("", T), "AS Mapua Ura": ("", T), "AS Naiki": ("", T), "AS Otesse": ("", T),
    "AS Poumaka": ("", "Marquesas"), "AS Saint-Étienne (Ua Pou)": ("Hakahau", "Marquesas"), "AS Samine": ("Uturoa", "Raiatea"),
    "AS Tautira": ("Tautira", T), "AS Teahupoo": ("Teahupoo", T), "AS Tearaa": ("", M), "AS Tefana B": ("Faaa", T),
    "AS Teva FC": ("", T), "AS Tiare Anani": ("", M), "AS Tiare Hinano": ("", M), "AS Tiarei": ("Tiarei", T),
    "AS Tohiea": ("", M), "AS Tropic": ("", T), "AS Vaiari Nui": ("", T), "AS Vaihi": ("", M), "AS Vaiotaha": ("", M),
    "Brasserie de Tahiti": ("Papeete", T), "CAICT": ("Papeete", T), "Entente Tefana/CSA": ("Faaa", T), "Marine": ("Papeete", T),
    "Papeari": ("Papeari", T), "Plastiserd": ("", T), "Tahatiri": ("", ""), "Team Faehiri": ("", ""),
    "Team Mato": ("", "Huahine"), "Team Terapu": ("", "Tahaa"), "Z'Alamort": ("", T),
}
CLUBES = {**clubes_tah.CLUBES, **EXTRA}

# (regex sobre chave(nome) sem "as " e sem os parênteses, nome, ano inicial, ano final); antes da tah-1
REGRAS: list[tuple[str, str, int, int]] = [
    (r"^a s p t$", "AS PTT", 1900, 2100),   # "A.S.P.T. aka A.S. Postes" (RSSSF tahiti69 e tahiti70; TAHC-003)
    (r"^a s t g$", "ASTG", 1900, 2100),
    (r"^c a i c t$", "CAICT", 1900, 2100), (r"^marine$", "Marine", 1900, 2100),
    (r"^ent tefana c s a$", "Entente Tefana/CSA", 1900, 2100),
    (r"^paea$", "AS Manu-Ura", 1969, 1971), (r"^papeari$", "Papeari", 1900, 1999),
    (r"^juventus de papeari$", "AS Juventus", 1900, 2100),
    (r"^postes$", "AS PTT", 1900, 2100),
    (r"^tefana a$", "AS Tefana", 1900, 2100), (r"^tefana b$", "AS Tefana B", 1900, 2100),
    (r"^(js|j|jns) tahitiens$|^j t$", "AS Jeunes Tahitiens", 1900, 2100),
    (r"^mataeia$", "AS Mataiea", 1900, 2100),
    (r"^papara( fc)?$", "AS Papara", 1900, 2100), (r"^papenoo( fc)?$", "AS Papenoo", 1900, 2100),
    (r"^(t |tamarii )?punaruu$", "AS Tamarii Punaruu", 1900, 2100),
    (r"^(t |tamarii )?tapuhute$", "AS Tapuhute", 1900, 2100),
    (r"^(t |tamarii )?temanava$|^temenava$", "AS Tamarii Temanava", 1900, 2100),
    (r"^(tahiti tiare|tiari tahiti|t tahiti|tiare tahiti)$", "AS Tiare Tahiti", 1900, 2100),
    (r"^(tiare|t) anani$", "AS Tiare Anani", 1900, 2100), (r"^(tiare|t) hinano$", "AS Tiare Hinano", 1900, 2100),
    (r"^tohi(e|v|ve)?a( fc| football club)?$", "AS Tohiea", 1900, 2100),
    (r"^tamarii faa1a$", "AS Tamarii Faa'a", 1900, 2100),
    (r"^(olympique mahina|o m|om|ol mahina)$", "AS Olympic Mahina", 1900, 2100),
    (r"^(t f c|tfc)$", "AS Taiarapu", 1900, 2100),
    (r"^(j|jeunesse) marquisienne$", "AS Jeunesse Marquisienne", 1900, 2100),
    (r"^saint etienne( des marquises)?$", "AS Saint-Étienne (Ua Pou)", 1900, 2100),
    (r"^samine$", "AS Samine", 1900, 2100), (r"^arearii$", "AS Arearii", 1900, 2100),
    (r"^hitia?a$", "AS Hitiaa", 1900, 2100), (r"^mahitoa$", "AS Mahitoa", 1900, 2100),
    (r"^maire nui$", "AS Maire Nui", 1900, 2100), (r"^mapua ura$", "AS Mapua Ura", 1900, 2100),
    (r"^naiki$", "AS Naiki", 1900, 2100), (r"^otesse$", "AS Otesse", 1900, 2100),
    (r"^poumaka$", "AS Poumaka", 1900, 2100), (r"^tearaa$", "AS Tearaa", 1900, 2100),
    (r"^teva fc$", "AS Teva FC", 1900, 2100), (r"^tiarei$", "AS Tiarei", 1900, 2100),
    (r"^tropic$", "AS Tropic", 1900, 2100), (r"^vaiar?ii? nui$|^vaiarii$", "AS Vaiari Nui", 1900, 2100),
    (r"^vaihi$", "AS Vaihi", 1900, 2100), (r"^vaiotaha$", "AS Vaiotaha", 1900, 2100),
    (r"^brasserie (de )?tahiti$", "Brasserie de Tahiti", 1900, 2100),
    (r"^mahaena$", "AS Mahaena", 1900, 2100), (r"^tautira$", "AS Tautira", 1900, 2100),
    (r"^teahupoo$", "AS Teahupoo", 1900, 2100), (r"^zalamort$", "Z'Alamort", 1900, 2100),
    (r"^plastiserd$", "Plastiserd", 1900, 2100), (r"^tahatiri$", "Tahatiri", 1900, 2100),
    (r"^team (faehiri|mato|terapu)$", None, 1900, 2100),
]


def limpa(nome: str) -> str:
    return re.sub(r"\s*\[[^\]]*\]|\s*\([^)]*\)", "", nome).strip()


def clube(nome: str, ano: int) -> str | None:
    n = limpa(nome)
    k = re.sub(r"^as ", "", chave(n))
    for rx, ex, a0, a1 in REGRAS:
        if a0 <= ano <= a1 and re.match(rx, k):
            return ex or "Team " + k.split()[1].capitalize()
    return clubes_tah.clube(n, ano)
