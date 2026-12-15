"""Identidade dos clubes de Tonga (tga-1): todos de Tongatapu (a ilha principal); cada grafia da RSSSF vira um clube, com a
vila (cidade) e a ilha (região).

Decisões aprovadas pelo Guilherme em 15/12/2026, depois de pesquisa a fundo (RSSSF, Wikipédia, ogol):
- Lotoha'apai: um clube só, com o nome atual "Lotoha'apai United" (SC Lotoha'apai, Loto Ha'apai FC, Lotoha'apai SC,
  "Loto Ha'apai FC (Veitongo)" na lista de campeões: o clube é da vila de Veitongo, fundado em 1970); separado do Veitongo
  FC (os dois jogam a mesma liga em 2019, 2021-2023); o "Lotoha'apai Dragon" (2003) é outro clube;
- times da mesma vila: Kolofo'ou No.1 = Kolofo'ou e Kolofo'ou No.2 = Kolofo'ou B (o Kolofo'ou United, 1984-85, é outro
  clube); Veitongo A, No.1 e I = Veitongo (o II, 1977/78, seria o Veitongo B); Houmakelikao B e Navutoka B (1990) separados;
  Ha'ateiho No.1, Mu'a No.1, Peau Ma'a No.1 e Langi Leka No.1 (1970/71, Divisão A) = o clube (os No.2 jogavam a
  Divisão B, fora);
- Ngele'ia = "Ngele'ia (Kolofou)" = Ngele'ia FC = Ngele'ia Warlords; Navutoka = "Nautoka" (2002, 2003: erro de
  digitação); 'Ahau = Ahi 'o Ulakai = "Ahi 'o Ulakai (Ahau)" = Ahi-'o-Ulakai; Ha'amoko United = Ha'amoko United Youth
  (2013); Marist = Marist FC = Marist Prems ("Marist FC (Ma'ufanga)" na lista de campeões), separado do Folaha (Kauvai,
  "Folaha Marist Kauvai"); Fasi moe Afi = Fasi & Afi; Kolomotu'a = 'Ikale Kolomotu'a; Halafuoleva = Halafualeva;
  Fahefa = Hihifo Gents (2021);
- homônimos ganham o país entre parênteses: "Marist (Tonga)" (há um Marist nas Ilhas Salomão, sol-1) e "Satellite
  (Tonga)" (1985; há um Satellite FC na Costa do Marfim).

Uso: clube(nome, ano) -> nome de exibição (ou None).
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "comum-oceania"))
from rsssf_oce import chave  # noqa: E402

TT = "Tongatapu"
# nome de exibição -> (vila, ilha)
CLUBES: dict[str, tuple[str, str]] = {
    "Kolofo'ou": ("Kolofo'ou", TT), "Kolofo'ou B": ("Kolofo'ou", TT), "Kolofo'ou United": ("Kolofo'ou", TT),
    "Ha'ateiho": ("Ha'ateiho", TT), "Mu'a": ("Mu'a", TT), "Ma'ufanga": ("Ma'ufanga", TT), "Funga'onetaka": ("", TT),
    "Vai-ko-Latai": ("", TT), "Peau Ma'a": ("", TT), "Langi Leka": ("", TT), "Malimali-'a-Ma'ama": ("", TT),
    "Kolomotu'a": ("Nuku'alofa", TT), "Royal Guards": ("Nuku'alofa", TT), "Veitongo": ("Veitongo", TT),
    "Ngele'ia": ("Kolofo'ou", TT), "Navutoka": ("Navutoka", TT), "Navutoka B": ("Navutoka", TT), "Manuka": ("", TT),
    "Muniao": ("", TT), "Paionia": ("", TT), "Tofoa": ("Tofoa", TT), "'Atenisi United": ("Nuku'alofa", TT),
    "Va'epopua": ("Va'epopua", TT), "Halamaumau Koula": ("", TT), "Satellite (Tonga)": ("", TT), "Halaoloveti": ("", TT),
    "Halafuoleva": ("Halafuoleva", TT), "Sparkles 85": ("", TT), "Lotoha'apai United": ("Veitongo", TT),
    "Lotoha'apai Dragon": ("Veitongo", TT), "Houmakelikao": ("Houmakelikao", TT), "Houmakelikao B": ("Houmakelikao", TT),
    "Halapili": ("", TT), "British Petroleum": ("", TT), "Popua": ("Popua", TT), "Kumifonua": ("", TT), "'Ahau": ("'Ahau", TT),
    "Marist (Tonga)": ("Ma'ufanga", TT), "Ha'amoko United": ("Ha'amoko", TT), "Longoteme": ("Longoteme", TT),
    "Fahefa": ("Fahefa", TT), "Lavengatonga": ("Lavengatonga", TT), "Folaha": ("Folaha", TT), "Fasi moe Afi": ("", TT),
    "Nukuhetulu": ("Nukuhetulu", TT), "Vaolongolongo": ("", TT),
}

# (regex sobre chave(nome), nome de exibição, ano inicial, ano final); a primeira que casa vale
REGRAS: list[tuple[str, str, int, int]] = [
    (r"^kolofoou( no ?1| a)?$", "Kolofo'ou", 1960, 2100),
    (r"^kolofoou (no ?2|b)$", "Kolofo'ou B", 1960, 2100),
    (r"^haateiho( no ?1)?$", "Ha'ateiho", 1960, 2100),
    (r"^mua( no ?1)?$", "Mu'a", 1960, 2100),
    (r"^funga ?onetaka$", "Funga'onetaka", 1960, 2100),
    (r"^peau ?maa( no ?1)?$", "Peau Ma'a", 1960, 2100),
    (r"^langi leka( no ?1)?$", "Langi Leka", 1960, 2100),
    (r"^malimali a (maama|mamaama)$", "Malimali-'a-Ma'ama", 1960, 2100),
    (r"^(ikale )?kolomotua$", "Kolomotu'a", 1960, 2100),
    (r"^veitongo( no ?1| a| i)?$", "Veitongo", 1960, 2100),
    (r"^ngeleia( warlords)?$", "Ngele'ia", 1960, 2100),
    (r"^na(vu|u)toka$", "Navutoka", 1960, 2100),
    (r"^(sc )?loto ?haapai( sc| united)?$", "Lotoha'apai United", 1960, 2100),
    (r"^((loto ?haapai|lotoh) )?dragon$", "Lotoha'apai Dragon", 1960, 2100),
    (r"^(ahi o ulakai( ahau)?|ahau)$", "'Ahau", 1960, 2100),
    (r"^marist( prems)?$", "Marist (Tonga)", 1960, 2100),
    (r"^haamoko( united)?( youth)?$", "Ha'amoko United", 1960, 2100),
    (r"^atenisi( united)?$", "'Atenisi United", 1960, 2100),
    (r"^va ?e ?popua$", "Va'epopua", 1960, 2100),
    (r"^halamaumau ?koula$", "Halamaumau Koula", 1960, 2100),
    (r"^satellite$", "Satellite (Tonga)", 1960, 2100),
    (r"^hala ?fu[ao]leva$", "Halafuoleva", 1960, 2100),
    (r"^hala ?pili$", "Halapili", 1960, 2100),
    (r"^fasi( moe| mo e)? afi$", "Fasi moe Afi", 1960, 2100),
    (r"^(fahefa|hihifo gents)$", "Fahefa", 1960, 2100),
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
