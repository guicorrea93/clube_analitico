"""Identidade dos clubes de Vanuatu (van-1): cada grafia da RSSSF vira um clube, com cidade e província (região).

Decisões (recomendação mandada ao Guilherme em 26/11/2026, aceita com o "continue" de 02/12/2026; o resto pela regra do
plano único: na mesma cidade, troca de nome é o mesmo clube):
- a associação de cada clube vem das listas de participantes da RSSSF: PVFA = Port Vila (província de Shefa), LFA =
  Luganville (Sanma), SFA = Sanma, SHFA = Shefa, MFA = Malampa, PFA = Penama, TFA = Tafea, TOFA = Torba;
- "ABM Galaxy" (o Galaxy FC de Port Vila, do Au Bon Marché; o banco já tem outros Galaxy); "Amicale" (Port Vila; o
  "Amicale Sola", de Torba, é outro); "Classic" (Luganville) e "Classic Kapalpal" (Tafea) separados; "Siaraga" (o de
  Luganville, o único que jogou o nacional: 2013 e 2022/23); "Malampa Revivors" (Luganville) e "Malampa FC" (East Malo,
  Sanma) separados; "Spirit 08" (Port Vila), "Spirit 11" (Torba) e "Spirit FC" (Penama) separados;
- grafias do mesmo clube: "Highlands" ("Hi-Lands", Tafea), "Mangde" ("Magde", Torba), "Eastern Star" ("Easthern Star",
  Sanma), "Amicale" ("Amical");
- dois Rainbow: o de Sanma (2016) e o de Torba (2022/23 e 2024): "Rainbow Sanma" e "Rainbow Torba";
- homônimos de clubes de outros países já no banco: "Santos Luganville" (o Santos é do Brasil), "Rangers (Vanuatu)" (Penama,
  cidade desconhecida; o Rangers é da Escócia), "Red Star (Vanuatu)" (Shefa, cidade desconhecida; o Red Star é da França) e
  "AS Concord" (o nome da tabela; o Concord é da Nigéria).

Uso: clube(nome, ano) -> nome de exibição (ou None).
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "comum-oceania"))
from rsssf_oce import chave  # noqa: E402

PV, LUG = ("Port Vila", "Shefa"), ("Luganville", "Sanma")
SAN, SHE, MAL, PEN, TAF, TOR = (("", p) for p in ("Sanma", "Shefa", "Malampa", "Penama", "Tafea", "Torba"))
# nome de exibição -> (cidade, província)
CLUBES: dict[str, tuple[str, str]] = {
    **{n: PV for n in ("Amicale", "Erakor Golden Star", "Tafea", "Ifira Black Bird", "ABM Galaxy", "Tupuji Imere",
                       "Teouma Academy", "Spirit 08", "Shepherds United", "Seveners United")},
    **{n: LUG for n in ("Santos Luganville", "Siaraga", "Malampa Revivors", "Vaum United", "Classic", "Torba United")},
    "Lenuke": ("Weso", "Malampa"),
    **{n: MAL for n in ("Uripiv", "Atsal", "Capro", "Pelala", "Akamb", "Police", "Fanla")},
    **{n: PEN for n in ("Blue Rovers", "Arato", "X United", "Bubuky", "Rangers (Vanuatu)", "AS Concord", "RueRue",
                        "Tanabululuana", "Spirit FC", "LLC", "Loran")},
    **{n: SAN for n in ("Western Star", "Tutuba", "Wayalo", "Big Bay", "Eastern Star", "Rainbow Sanma", "Patvuti",
                        "Matevulu", "Vanuabulu")},
    "Malampa FC": ("East Malo", "Sanma"),
    **{n: SHE for n in ("Malnaruru", "Elluck", "Paunagisu", "Milo", "Fenua Temanu Bakou", "Iwoka", "Eraniao Elau Egis",
                        "Tenuku", "Red Star (Vanuatu)", "Eastern Sun", "Whitesands")},
    **{n: TAF for n in ("Nalkutan", "Highlands", "Medics", "LL Echo", "Piaurupu", "Kraisua", "Classic Kapalpal",
                        "M3 United", "Wings")},
    **{n: TOR for n in ("Green Perrut", "Spirit 11", "Mangde", "Amicale Sola", "Waterfall", "Nere", "Rocky", "Koum",
                        "Rainbow Torba")},
    **{n: ("", "") for n in ("Eastland", "Tanmet", "Wanmolmol", "Eastern Nesia")},
}

# (regex sobre chave(nome), nome de exibição, ano inicial, ano final); a primeira que casa vale
REGRAS: list[tuple[str, str, int, int]] = [
    (r"^(abm )?galaxy( fc)?$", "ABM Galaxy", 2014, 2100),
    (r"^amicale? sola( fc)?$", "Amicale Sola", 2010, 2100),
    (r"^amicale?( fc)?$", "Amicale", 2010, 2100),
    (r"^classic kapalpal( fc)?$", "Classic Kapalpal", 2010, 2100),
    (r"^sia ?raga( fc)?$", "Siaraga", 2010, 2100),
    (r"^hi ?lands( fc)?$|^highlands( fc)?$", "Highlands", 2010, 2100),
    (r"^ma[n]?gde( fc)?$", "Mangde", 2010, 2100),
    (r"^easth?ern star( fc)?$", "Eastern Star", 2010, 2100),
    (r"^rainbow( fc)?$", "Rainbow Sanma", 2016, 2016),
    (r"^rainbow( fc)?$", "Rainbow Torba", 2022, 2100),
    (r"^santos( fc)?$", "Santos Luganville", 2010, 2100),
    (r"^rangers( fc)?$", "Rangers (Vanuatu)", 2010, 2100),
    (r"^red star( fc)?$", "Red Star (Vanuatu)", 2010, 2100),
    (r"^(as )?concord( fc)?$", "AS Concord", 2010, 2100),
    (r"^spirit( fc)?$", "Spirit FC", 2020, 2100),
    (r"^malampa( fc)?$", "Malampa FC", 2023, 2100),
    (r"^erakor( golden star)?( fc)?$", "Erakor Golden Star", 2010, 2100),
    (r"^ifira( black bird)?( fc)?$", "Ifira Black Bird", 2010, 2100),
    (r"^(vanuatu )?police( fc)?$", "Police", 2010, 2100),   # ogol: "Vanuatu Police"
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
