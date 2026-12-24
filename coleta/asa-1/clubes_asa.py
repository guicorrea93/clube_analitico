"""Identidade dos clubes da Samoa Americana (asa-1): todos de Tutuila (a ilha principal); cada grafia da RSSSF vira um
clube, com a vila (cidade) e a ilha (região).

Decisões aprovadas pelo Guilherme em 15/12/2026, depois de pesquisa a fundo (RSSSF, Wikipédia, ogol):
- times B (e "2") são clubes separados: Pago Youth B, Lion Heart B, Atu'u Broncos B, Vaiala Tongan B, Tafuna Jets B
  ("Tafuna Jets 2" em 2007, "Tafuna Jets B" em 2010); o time A fica com o nome do clube ("Pago Youth A" = Pago Youth);
- "Konica" ganha o país entre parênteses ("Konica (Samoa Americana)", o Konica FC campeão de 2007), porque há um Konica
  em Samoa (sam-1); o Konica Machine (campeão de 1999; "Konica" em 2000 e 2005, "Konika Machine" em 1996/97) e o Konica
  Airbase (2007) são outros clubes, como na lista de campeões da RSSSF (que conta Konica FC e Konica Machine FC à parte);
- "PanSa" = PanSa Soccer Club = PanSa SC = Pansa Men's = PanSa East; "Pago Youth" = Pago Youth A = Pago Pago Youth
  (2004/05); "Fagatogo" (2008) = Fagatogo Blue; "Fagasa Youth" = Fagasa CCCAS Youth; o Tupulaga Fagasa (2024, novo na
  liga pela RSSSF) é outro clube; "Utulei" (2002) = Utulei Youth; "Kiwi Soccers" (Faga'alu) não é o Kiwi de Samoa;
- o "Pago Boys" do ogol de 2013 é o Pago Youth B da RSSSF (mesmos jogos); o Pago Boys de 1996/97 é anterior ao Pago Youth
  (fundado em 2002) e fica como outro clube.

Uso: clube(nome, ano) -> nome de exibição (ou None).
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "comum-oceania"))
from rsssf_oce import chave  # noqa: E402

TU = "Tutuila"
# nome de exibição -> (vila, ilha)
CLUBES: dict[str, tuple[str, str]] = {
    "Tafuna Jets": ("Tafuna", TU), "Tafuna Jets B": ("Tafuna", TU), "Pago Eagles": ("Pago Pago", TU),
    "Nuu'uli": ("Nu'uuli", TU), "Konica Machine": ("Pago Pago", TU), "Konica (Samoa Americana)": ("", TU),
    "Konica Airbase": ("", TU), "Dream Team": ("", TU), "Pago Boys": ("Pago Pago", TU), "PanSa": ("Pago Pago", TU), "Wild Wild West": ("", TU),
    "Utulei Youth": ("Utulei", TU), "Pago Youth": ("Pago Pago", TU), "Pago Youth B": ("Pago Pago", TU), "Manumea": ("", ""),
    "FC SKBC": ("", TU), "Flame On": ("Pago Pago", TU), "Fagasa Youth": ("Fagasa", TU), "Tupulaga Fagasa": ("Fagasa", TU),
    "Peace Brothers": ("Pago Pago", TU), "Manu'ula Heat": ("Pago Pago", TU), "Autali Misasa Katolik": ("Pago Pago", TU),
    "Ilaoa & To'omata": ("Leone", TU), "Aua Old School": ("Aua", TU), "Black Roses": ("Pago Pago", TU),
    "Renegades": ("Pago Pago", TU), "Lion Heart": ("Pago Pago", TU), "Lion Heart B": ("Pago Pago", TU),
    "Fagatogo Blue": ("Fagatogo", TU), "Green Bay": ("Faga'alu", TU), "Kiwi Soccers": ("Faga'alu", TU),
    "Vailoatai Youth": ("Vailoatai", TU), "Lauli'i": ("Lauli'i", TU), "Vaitogi United": ("Vaitogi", TU),
    "Vaiala Tongan": ("", TU), "Vaiala Tongan B": ("", TU), "Atu'u Broncos": ("Atu'u", TU), "Atu'u Broncos B": ("Atu'u", TU),
    "Taputimu Youth": ("Taputimu", TU), "Royal Puma": ("Pago Pago", TU),
}

# (regex sobre chave(nome), nome de exibição, ano inicial, ano final); a primeira que casa vale
REGRAS: list[tuple[str, str, int, int]] = [
    (r"^tafuna jets( (a|fc))?$", "Tafuna Jets", 1970, 2100),
    (r"^tafuna jets (b|2)$", "Tafuna Jets B", 1970, 2100),
    (r"^nuuuli( fc)?$", "Nuu'uli", 1970, 2100),
    (r"^koni[ck]a machine( fc)?$", "Konica Machine", 1970, 2100),
    (r"^konica( fc)?$", "Konica Machine", 1970, 2005),
    (r"^konica( fc)?$", "Konica (Samoa Americana)", 2006, 2100),
    (r"^pansa( (sc|soccer club|mens|men|east))?$", "PanSa", 1970, 2100),
    (r"^utulei( youth)?( fc)?$", "Utulei Youth", 1970, 2100),
    (r"^pago( pago)? youth( a| fc)?$", "Pago Youth", 1970, 2100),
    (r"^pago youth b$", "Pago Youth B", 1970, 2100),
    (r"^pago boys$", "Pago Youth B", 2003, 2100),   # o ogol de 2013 chama o Pago Youth B de "Pago Boys"
    (r"^(fc )?skbc( fc)?$", "FC SKBC", 1970, 2100),
    (r"^flame( on)?$", "Flame On", 1970, 2100),
    (r"^fagasa( cccas)? youth$", "Fagasa Youth", 1970, 2100),
    (r"^manu ?ula heat$", "Manu'ula Heat", 1970, 2100),
    (r"^ilaoa (and )?to ?omata$", "Ilaoa & To'omata", 1970, 2100),
    (r"^black roses( fc)?$", "Black Roses", 1970, 2100),
    (r"^lion heart( a)?$", "Lion Heart", 1970, 2100),
    (r"^lion heart b$", "Lion Heart B", 1970, 2100),
    (r"^fagatogo( blue)?$", "Fagatogo Blue", 1970, 2100),
    (r"^kiwi soccers?( fc)?$", "Kiwi Soccers", 1970, 2100),
    (r"^laulii( soccer)?$", "Lauli'i", 1970, 2100),
    (r"^vaiala tongan?( a)?$", "Vaiala Tongan", 1970, 2100),
    (r"^vaiala tongan? b$", "Vaiala Tongan B", 1970, 2100),
    (r"^atuu broncos( a)?$", "Atu'u Broncos", 1970, 2100),
    (r"^atuu broncos b$", "Atu'u Broncos B", 1970, 2100),
    (r"^taputimu youth( sc)?$", "Taputimu Youth", 1970, 2100),
]
_NOMES_CHAVE = {chave(n): n for n in CLUBES}


def clube(nome: str, ano: int) -> str | None:
    k = chave(re.sub(r"\s*\([^)]*\)\s*$", "", nome))
    for kk in dict.fromkeys((k, re.sub(r" (fc|football club|soccer club|sc)$", "", k))):
        for rx, nome_ex, a0, a1 in REGRAS:
            if a0 <= ano <= a1 and re.match(rx, kk):
                return nome_ex
        if kk in _NOMES_CHAVE:
            return _NOMES_CHAVE[kk]
    return None
