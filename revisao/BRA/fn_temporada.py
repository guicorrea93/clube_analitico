"""Temporada do Futebol Nacional -> temporada do pacote (revisão BRA)."""
import re


def temporada(slug, t):
    """'1937 (LFRJ)' -> '1937'; '1937 (FMD)' -> '1937 FMD'; '1979 (Especial)' -> '1979 Especial'. None = fora do pacote."""
    m = re.match(r"(\d{4})(?: \((\w+)\))?$", t)
    if not m:
        return None
    ano, liga = m[1], m[2]
    if not liga:
        return ano
    if slug == "bra-rj-1":
        if liga == "LFRJ":
            return ano
        if liga == "Especial":
            return ano + " Especial"
        if liga == "LMDT" and ano != "1924":
            return None  # ligas de subúrbio que a FERJ não conta (fora do pacote)
        if ano in ("1930", "1931", "1932", "1929", "1928", "1927", "1926", "1925") and liga == "AMEA":
            return ano
        return f"{ano} {liga}"
    if slug == "bra-mg-1":
        if ano == "1932":
            return f"{ano} {liga}"
        if liga == "LMDT":
            return ano
        return None  # AMET 1926-1927: fora do pacote
    return f"{ano} {liga}"


