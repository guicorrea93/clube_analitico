"""Identidade dos clubes da 1ª divisão de Trinidad e Tobago: cada grafia -> nome de exibição único no mundo.

Regras (docs/coleta/plano-de-coleta.md, seção 2.2), decididas em 02/12/2026:
- nome pelo qual o clube é conhecido (Defence Force, W Connection, San Juan Jabloteh, Joe Public, Central FC), com os
  patrocinadores e grafias das páginas ("CL Financial San Juan Jabloteh", "Neal & Massy Caledonia AIA", "PFCC");
- o mesmo clube: Regiment (1965-1970) = Defence Force (a RSSSF soma os dois); Williams Connection = W Connection; Superstar
  Rangers = St. Ann's Rangers (renomeado em 2008); Fire Services = Arima Fire; Caledonia AIA (Courts, AIA/Fire, Neal & Massy) =
  Morvant Caledonia United; Point Fortin CC / Civic Centre / PFCC; South / San Fernando Starworld Strikers; South West Drillers /
  SW Drillers; FC South End / South End; Ma Pau;
- clubes diferentes, pela regra do plano (mudança de cidade = outro clube): North East Stars (Sangre Grande) e AC Port of
  Spain (o mesmo clube mudado para Port of Spain; a RSSSF soma os dois: divergência no relatório); Police FC e Miscellaneous
  Police; Trintoc e United Petrotrin; Local Forces (1908-1911) e Defence Force; Tesoro Palo Seco (1978, 1981) e United
  Petrotrin; Forest Reserve Estate Police (1982, 1983) e Police FC; CCI Falcons (1976) e Central Falcons;
- vices só da lista da Wikipédia ou das páginas da RSSSF (TRI1-010, 09/12/2026): Belmont Battalion ("Belmot" na página),
  Providence, CCI Falcons, Tesoro Palo Seco ("Tesero" na Wikipédia), Forest Reserve Estate Police, La Brea Angels, ECM Motown;
- nome que já existe no banco ou em outro pacote: a cidade (conferido com o banco, os pacotes e o teste de carga).

REGRAS: (regex sobre a chave do nome, nome de exibição, primeiro ano, último ano), a primeira que casa vale.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "comum-concacaf"))
from rsssf_concacaf import chave  # noqa: E402

POS = ("Port of Spain", "Trinidad")
_N = {  # nome de exibição -> (cidade, ilha)
    "Defence Force": ("Chaguaramas", "Trinidad"), "W Connection": ("Point Lisas", "Trinidad"),
    "San Juan Jabloteh": ("San Juan", "Trinidad"), "Joe Public": ("Arouca", "Trinidad"), "Central FC": ("California", "Trinidad"),
    "Police FC": ("St. James", "Trinidad"), "North East Stars": ("Sangre Grande", "Trinidad"), "AC Port of Spain": POS,
    "Caledonia AIA": ("Morvant", "Trinidad"), "St. Ann's Rangers": POS, "Arima Fire": ("Arima", "Trinidad"),
    "Point Fortin Civic": ("Point Fortin", "Trinidad"), "United Petrotrin": ("Palo Seco", "Trinidad"), "Trintoc": POS,
    "Club Sando": ("San Fernando", "Trinidad"), "La Horquetta Rangers": ("La Horquetta", "Trinidad"),
    "1976 FC Phoenix": ("Plymouth", "Tobago"), "Cunupia FC": ("Cunupia", "Trinidad"), "Eagles FC": ("Couva", "Trinidad"),
    "Petit Valley/Diego Martin United": ("Diego Martin", "Trinidad"), "T&TEC": POS, "Tobago United": ("Scarborough", "Tobago"),
    "Miscellaneous Police": POS, "Prison Service": POS, "Ma Pau": ("Woodbrook", "Trinidad"), "FC South End": ("Point Fortin", "Trinidad"),
    "Starworld Strikers": ("San Fernando", "Trinidad"), "South West Drillers": ("Palo Seco", "Trinidad"),
    "South West Institute of Football": ("San Fernando", "Trinidad"), "Doc's Khelwalaas": ("Marabella", "Trinidad"),
    "Futgof": POS, "Uprising Youths": POS, "Carib FC": POS, "Central Falcons": ("Chaguanas", "Trinidad"),
    "Queen's Park de Port of Spain": POS, "ASL Sports": POS, "Local Forces": POS, "Casuals": POS, "Clydesdale": POS, "Shamrock": POS,
    "Queen's Royal College": POS, "St. Mary's": POS, "Majestic": POS, "Nemesis de Port of Spain": POS, "Royal Sussex": POS,
    "Sporting Club": POS, "Maple": POS, "Everton de Port of Spain": POS, "Strollers": POS, "Notre Dame": POS, "Colts": POS,
    "Fleet Air Arm": POS, "Malvern": POS, "Paragon": POS, "Belmont Battalion": POS, "Providence": POS,
    "CCI Falcons": POS, "Tesoro Palo Seco": ("Palo Seco", "Trinidad"), "Forest Reserve Estate Police": ("Fyzabad", "Trinidad"),
    "La Brea Angels": ("La Brea", "Trinidad"), "ECM Motown": POS,
}
CLUBES: dict[str, tuple[str, str, str]] = {k: (c, d, "TRI") for k, (c, d) in _N.items()}

REGRAS: list[tuple[str, str, int, int]] = [
    (r"defence( force)?|regiment", "Defence Force", 1960, 2100),
    (r"(vibe ct 105 ?)?(williams|w) ?connection( f ?c)?( couva)?", "W Connection", 1995, 2100),
    (r"(cl financial |clico )?(san juan|s juan|sj) jab(l(oteh)?)?( r ?c)?|jabloteh", "San Juan Jabloteh", 1995, 2100),
    (r"joe public", "Joe Public", 1995, 2100), (r"central( fc)?", "Central FC", 2010, 2100),
    (r"police( fc)?", "Police FC", 1960, 2100),
    (r"(national quarries )?(north east|ne) stars", "North East Stars", 2000, 2018), (r"ac port of spain", "AC Port of Spain", 2019, 2100),
    (r"(courts |neal massy |morvant )?caledonia( aia)?( fire| united)?|aia caledonia", "Caledonia AIA", 1995, 2100),
    (r"(superstar |st ?anns? )?rangers", "St. Ann's Rangers", 1995, 2018),
    (r"(morvant )?arima fire|fire services?", "Arima Fire", 1995, 2010),
    (r"p(oin)?t fortin( civic( centre)?| cc)?|pfcc", "Point Fortin Civic", 1995, 2100),
    (r"u(nited|td) petrotr?in", "United Petrotrin", 1990, 2010), (r"trini?toc", "Trintoc", 1980, 1995),
    (r"club sando", "Club Sando", 2010, 2100), (r"la horquetta rangers", "La Horquetta Rangers", 2015, 2100),
    (r"1976 fc phoenix|fc phoenix 1976", "1976 FC Phoenix", 2020, 2100), (r"cunupia", "Cunupia FC", 2015, 2100), (r"eagles", "Eagles FC", 2020, 2100),
    (r"petit valley ?/? ?diego martin united", "Petit Valley/Diego Martin United", 2020, 2100), (r"t ?t ?tec|t tec", "T&TEC", 2010, 2015),
    (r"tobago u(nited)?", "Tobago United", 2000, 2015), (r"miscellaneous police", "Miscellaneous Police", 2020, 2100),
    (r"prison service", "Prison Service", 2020, 2100), (r"ma pau( sc| stars)?", "Ma Pau", 2005, 2020),
    (r"(fc )?south end", "FC South End", 2005, 2015), (r"(south |san fernando )?starworld strikers|strikers", "Starworld Strikers", 2000, 2010),
    (r"(south west|sw) drillers|drillers", "South West Drillers", 2000, 2010),
    (r"south west institute of football|swif", "South West Institute of Football", 2000, 2010),
    (r"docs? khel?walaas", "Doc's Khelwalaas", 1995, 2005), (r"futgof", "Futgof", 1995, 2005),
    (r"uprising youths", "Uprising Youths", 1995, 2000), (r"carib( fc)?", "Carib FC", 1995, 2000),
    (r"(central )?falcons", "Central Falcons", 1995, 2000), (r"queens park", "Queen's Park de Port of Spain", 1915, 2000),
    (r"(bwia )?asl sports( club)?", "ASL Sports", 1980, 1985), (r"local forces", "Local Forces", 1905, 1915), (r"casuals", "Casuals", 1905, 1950),
    (r"clydesdale", "Clydesdale", 1905, 1920), (r"shamrock", "Shamrock", 1905, 1970),
    (r"queens royal college", "Queen's Royal College", 1905, 1950), (r"st ?marys", "St. Mary's", 1905, 1950),
    (r"majestic", "Majestic", 1905, 1915), (r"nemesis", "Nemesis de Port of Spain", 1905, 1915), (r"royal sussex", "Royal Sussex", 1915, 1925),
    (r"sporting club", "Sporting Club", 1920, 1960), (r"maple( club)?", "Maple", 1920, 1975), (r"everton", "Everton de Port of Spain", 1925, 1935),
    (r"strollers", "Strollers", 1925, 1935), (r"notre dame", "Notre Dame", 1935, 1960), (r"colts", "Colts", 1940, 1960),
    (r"fleet air arm", "Fleet Air Arm", 1940, 1945), (r"malvern( united)?", "Malvern", 1945, 1985), (r"paragon", "Paragon", 1960, 1970),
    # vices da lista da Wikipédia en e das páginas da RSSSF (TRI1-010, 09/12/2026)
    (r"belmo?n?t battalion", "Belmont Battalion", 1935, 1945), (r"providence", "Providence", 1950, 1960),
    (r"cci falcons", "CCI Falcons", 1970, 1985), (r"tes[eo]ro( palo seco)?( sports club)?", "Tesoro Palo Seco", 1970, 1990),
    (r"forest reserve( estate)? police", "Forest Reserve Estate Police", 1980, 1990), (r"la brea angels", "La Brea Angels", 1980, 1995),
    (r"ecm( motown)?( united| sports)?", "ECM Motown", 1980, 2000),
]
_LIXO = re.compile(r"\[\[|\]\]")


def _regra(k: str, ano: int) -> str | None:
    for kk in (k, re.sub(r" (f ?c|s ?c)$", "", k)):
        for rx, exib, a0, a1 in REGRAS:
            if a0 <= ano <= a1 and re.fullmatch(f"(?:{rx})", kk):
                return exib
    return None


def clube(nome: str, ano: int, cidade: str | None = None) -> str | None:
    """Nome de exibição do clube para a grafia `nome` numa edição de `ano` (None: não reconhecido)."""
    n = _LIXO.sub("", nome.strip())
    return _regra(chave(re.sub(r"\s*\([^)]*\)", "", n)), ano) or _regra(chave(re.sub(r"[()]", "", n)), ano)


assert all(e in CLUBES for _, e, _, _ in REGRAS), [e for _, e, _, _ in REGRAS if e not in CLUBES]
