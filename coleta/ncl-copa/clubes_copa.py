"""Identidade dos clubes da Coupe de Calédonie (ncl-copa): os da ncl-1 (coleta/ncl-1/clubes_ncl.py, carregado com importlib)
e os que só jogam a copa (EXTRA), com cidade e província.

Ordem: ANTES (regras que separam o que a ncl-1 juntaria pelo nome sem prefixo), depois a ncl-1, depois REGRAS (grafias
dos clubes da copa). Decisões do agente (16/12/2026), sem fonte que ligue os clubes:
- "AC Thio" (2000, 2002) é outro clube que o Thio Sport (em 2002 os dois jogaram a mesma rodada);
- "CS Traput" (zona Sul) é outro clube que o JS Traput (Lifou); o "AS Wet" (zona Sul) é o AS Wetr, da Grande Terre ("AS Wet [aka AS Wetr]" na RSSSF de 2007/08: D-171, 23/12/2026); o "ES
  Wetr" da liga de Lifou (2009) é outro clube;
- "US Yaté" (2023) separado do UAC Yaté (1973-1974); "US Gélima" (2003 em diante) separado da USL Gélima (1977-1982);
- "FC Auteuil-Dumbéa" (2016) separado do FC Auteuil e do Dumbéa FC; "Païta FC", "AS Païta" e "US Païta 2000" separados;
- "AS Magenta Le Nickel" (1991, fusão temporária) = AS Magenta (a RSSSF conta o título para o Magenta; a ncl-1 já trata o
  Le Nickel como o Magenta); "CSM" (1967) = Club Sportif Militaire; "Wé" (1959) = Wé-Luécilla (a RSSSF soma os dois);
- "Ouvéa (island selection)" (1956) = a seleção da ilha de Ouvéa ("Seleção de Ouvéa").

Uso: clube(nome, ano) -> nome de exibição (ou None).
"""
from __future__ import annotations

import importlib.util
import re
from pathlib import Path

AQUI = Path(__file__).resolve().parent
_spec = importlib.util.spec_from_file_location("clubes_ncl", AQUI.parent / "ncl-1" / "clubes_ncl.py")
clubes_ncl = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(clubes_ncl)
chave = clubes_ncl.chave

S, N, IL = "Sud", "Nord", "Îles Loyauté"
EXTRA: dict[str, tuple[str, str]] = {
    "AC Canala": ("Canala", N), "AC Thio": ("Thio", S), "AJN Gouaro": ("Bourail", S), "AJS Koindé": ("La Foa", S),
    "AO Népoui": ("Poya", N), "AS Emo Bélep": ("Bélep", N), "AS Goa": ("Ponérihouen", N), "AS Nakéty": ("Canala", N),
    "AS Paolo": ("Koné", N), "AS Ponoz": ("Lifou", IL), "AS Tchambouène": ("", N), "AS Watiwe": ("Touho", N),
    "ES Wetr": ("Lifou", IL), "ASC Boulouparis": ("Boulouparis", S), "Béthel Sport": ("Lifou", IL), "CMO La Foa": ("La Foa", S),
    "CO Main Noire": ("Poindimié", N), "CS Nengone": ("Maré", IL), "CS Traput": ("", S), "Coq d'Or": ("", ""),
    "Djemeu Sport": ("Touho", N), "Drehu AC": ("Lifou", IL), "ES Houaïlou": ("Houaïlou", N), "ES Maréenne": ("Maré", IL),
    "Entente du Nord": ("", N), "Entente du Sud": ("", S), "Espadons de Bélep": ("Bélep", N),
    "Essor de Maré": ("Maré", IL), "Essor Dumbéa": ("Dumbéa", S), "Étoile de Banoutr": ("Ouvéa", IL),
    "FC Auteuil-Dumbéa": ("Dumbéa", S), "FC Nengoné Association": ("Maré", IL), "Goéland Sport Oundjo": ("Voh", N),
    "Inter Bounatcha": ("Ouvéa", IL), "JS Amoa": ("Poindimié", N), "JS Ny": ("", S), "JS Ouvéa": ("Nouméa", S),
    "JS Tindu": ("Nouméa", S), "OC Hmeleck": ("Nouméa", S), "Païta FC": ("Païta", S), "PV Sarraméa": ("Sarraméa", S),
    "SC Ponérihouen": ("Ponérihouen", N), "SC Thuahaïck": ("", S), "SC Xwasu": ("", N), "Seleção de Ouvéa": ("Ouvéa", IL),
    "Sporting Pwevo": ("", N), "Tonnerre de Tchamba": ("Ponérihouen", N), "Uniforme Fayaoué": ("Ouvéa", IL),
    "US Gélima": ("Canala", N), "US Kouergoa": ("", S), "US Païta 2000": ("Païta", S), "US Yaté": ("Yaté", S),
    "Voh Sport": ("Voh", N), "Vook Olympique": ("", ""), "Waawiluu Sport": ("", ""), "Waguelilo Kapital": ("Ouvéa", IL),
    "Wénéki": ("", ""),
}
CLUBES = {**clubes_ncl.CLUBES, **EXTRA}

# (regex sobre chave(nome) sem as notas entre colchetes e parênteses, nome, ano inicial, ano final); antes da ncl-1
ANTES: list[tuple[str, str, int, int]] = [
    (r"^ac thio$", "AC Thio", 1900, 2100),
    (r"^cs traput$", "CS Traput", 1900, 2100),
    (r"^(as )?wet$", "AS Wetr", 1900, 2100),   # D-171
    (r"^(es|entente) wetr$", "ES Wetr", 1900, 2100),   # o da liga de Lifou, à parte (D-171; NCLC-007)
    (r"^us yate$", "US Yaté", 1900, 2100),
    (r"^us gelima$", "US Gélima", 1900, 2100),
    (r"^(fc )?auteuil dumbea$", "FC Auteuil-Dumbéa", 1900, 2100),
    (r"^paita fc$", "Païta FC", 1900, 2100),
    (r"^us paita 2000$", "US Païta 2000", 1900, 2100),
    (r"^as magenta (le nickel|noumea)$", "AS Magenta", 1900, 2100),
    (r"^as fregate mont dore$", "AS Frégate", 1900, 2100),
    (r"^csm$", "Club Sportif Militaire", 1900, 2100),
    (r"^we$", "Wé-Luécilla", 1900, 2100),
    (r"^ouvea island selection$", "Seleção de Ouvéa", 1900, 1960),
    (r"^(js )?ouvea( noumea)?$", "JS Ouvéa", 1961, 2100),
    (r"^essor (de )?mare$", "Essor de Maré", 1900, 2100),
    (r"^essor dumbea$", "Essor Dumbéa", 1900, 2100),
    (r"^(fc nengone association|fcna mare)$", "FC Nengoné Association", 1900, 2100),
    (r"^cs nengone$", "CS Nengone", 1900, 2100),
    (r"^as emo belep$", "AS Emo Bélep", 1900, 2100),
    (r"^espadons de belep$", "Espadons de Bélep", 1900, 2100),
]
REGRAS: list[tuple[str, str, int, int]] = [
    (r"^(as )?kirikutr$", "AS Kirikitr", 1900, 2100),
    (r"^as temana ouelisse$", "AS Témala-Ouélisse", 1900, 2100),
    (r"^mouli sports?$", "AS Mouli", 1900, 2100),
    (r"^trio sport$", "Trio Kedeigne", 1900, 2100),
    (r"^(fa )?gaitcha$", "Gaïtcha FC", 1900, 2100),
    (r"^mt dore$", "AS Mont-Dore", 1900, 2100),
    (r"^hienghene sports$", "Hienghène Sport", 1900, 2100),
    (r"^qanono sports?$", "AS Qanono", 1900, 2100),
    (r"^racing poindimie$", "RC Poindimié", 1900, 2100),
    (r"^belep fc mont dore$", "FC Bélep", 1900, 2100),
    (r"^(scsjb )?nathalo$", "Saint Jean-Baptiste Nathalo", 1900, 2100),
    (r"^(as )?horizon (de )?patho$", "AS Horizon Patho", 1900, 2100),
    (r"^kehdek koumac$", "Kehdek de Koumac", 1900, 2100),
    (r"^koumac$", "RS Koumac", 1900, 2100),
    (r"^e gelima$", "Entente Gélima", 1900, 2100),
    (r"^koniambo$", "Stade Koniambo", 1900, 2100),
    (r"^(usp cuaden|uspc)$", "US Pénélo-Cuaden", 1900, 2100),
    (r"^(asc )?boulouparis$", "ASC Boulouparis", 1900, 2100),
    (r"^(as )?goa$", "AS Goa", 1900, 2100),
    (r"^(as )?ponoz$", "AS Ponoz", 1900, 2100),
    (r"^bethel( sport)?$", "Béthel Sport", 1900, 2100),
    (r"^inter bo?u?n(a|at|ac)c?h?a$", "Inter Bounatcha", 1900, 2100),
    (r"^etoile (de )?ban(ou|u)tr?$", "Étoile de Banoutr", 1900, 2100),
    (r"^goeland sp(ort)? oundjo$", "Goéland Sport Oundjo", 1900, 2100),
    (r"^es mare(enne)?$", "ES Maréenne", 1900, 2100),
    (r"^(a?sc )?ponerihouen$", "SC Ponérihouen", 1900, 2100),
    (r"^(js )?amoa$", "JS Amoa", 1900, 2100),
    (r"^(ao )?nepoui$", "AO Népoui", 1900, 2100),
    (r"^entente (du )?sud$", "Entente du Sud", 1900, 2100),
    (r"^(sc thuahaick|thuahaick sc)$", "SC Thuahaïck", 1900, 2100),
    (r"^p ?v sarramea$", "PV Sarraméa", 1900, 2100),
    (r"^oc hmeleck( noumea)?$", "OC Hmeleck", 1900, 2100),
    (r"^as nakety$", "AS Nakéty", 1900, 2100),
]
_NOMES = {chave(n): n for n in EXTRA}


def limpa(nome: str) -> str:
    return re.sub(r"\s*\[[^\]]*\]|\s*\((?:Nouméa|Touho|Koné|Lifou|Maré|Ouvéa|Ponérihouen|Poindimié)\)", "", nome).strip()


def clube(nome: str, ano: int) -> str | None:
    n = limpa(nome)
    k = chave(n)
    for rx, ex, a0, a1 in ANTES:
        if a0 <= ano <= a1 and re.match(rx, k):
            return ex
    if k in _NOMES:
        return _NOMES[k]
    c = clubes_ncl.clube(n, ano)
    if c:
        return c
    for rx, ex, a0, a1 in REGRAS:
        if a0 <= ano <= a1 and re.match(rx, k):
            return ex
    return None
