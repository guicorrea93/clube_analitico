"""Identidade dos clubes de Comores: cada grafia de cada fonte (RSSSF, ogol, Wikipédia) -> um nome de exibição.

- O nome de exibição é o mais usado pela RSSSF recente, com a cidade nos nomes genéricos ou repetidos, como os títulos
  dos artigos da Wikipédia ("Coin Nord de Mitsamiouli", "Volcan Club de Moroni", "Etoile d'Or de Mirontsy"). A região é a
  ilha (Ngazidja = Grande Comore, Ndzuani = Anjouan, Mwali = Mohéli), como a RSSSF agrupa os clubes.
- Os nomes que variam são um só: Apache Club = Apaches Club (Mitsamiouli); Komorozine = AS Komorozine = Comorozine
  (Domoni); Steal Nouvel = Steal Nouvel FC de Sima; Djabal FC = Djabal Club = Tout Puissant Djabal ("[*] aka Tout Puissant
  Djabal", 2012) = Djabal Football Club d'Iconi; Fomboni Club = Fomboni FC = Fomboni Football Club; Ngazi Sport = Ngazi
  Sports = "Ngazi" (ogol); US Zilimadjou = Union Sportive de Zilimadjou = "Zilimadjou"; AJSM (Mutsamudu) = Association de
  la Jeunesse Sportive de Mutsamudu (Wikipédia fr); Belle Lumière (Djaezi, também escrito Djoiezi) = Belle-Lumière de
  Djoiezi.
- O Etoile du Sud é de Foumbouni (Ngazidja; a lista: "Etoile du Sud (Foumboni)") e não tem nada a ver com o Fomboni FC
  (Mwali); a Wikipédia en liga o artigo "Étoile du Sud de Fomboni", mas a cidade é Foumbouni (lista da RSSSF de clubes
  de Ngazidja, Wikipédia fr): "Etoile du Sud de Foumbouni".
- O Ngazi Sport da fase nacional é o de Mirontsy (Ndzuani); há um "Ngazi (Mvuni)" em Ngazidja, que não joga a fase
  nacional: daí "Ngazi Sport de Mirontsy".
- Nomes genéricos ganham a cidade, mesmo sem colisão hoje (outros agentes coletam ao mesmo tempo): "Etoile d'Or de
  Mirontsy", "Etoile du Centre de Salamani", "FCN Espoir de Nioumachoua", "Ouragan Club de Bangoma", "Belle Lumière de
  Djoiezi".

REGRAS: (regex sobre a chave do nome, nome de exibição, primeiro ano, último ano), a primeira que casa vale. O ano é o
ano_inicio da temporada. As grafias com apóstrofo chegam de dois jeitos: a chave tira o apóstrofo ("d'Or" -> "dor") e o
ler_rsssf o troca por espaço ("d Or"): as regras aceitam os dois.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "comum-africa"))
from rsssf_africa import chave  # noqa: E402

NGA, NDZ, MWA = "Ngazidja", "Ndzuani", "Mwali"

# grafias que não são clube (notas lidas como nome): ficam de fora
EXATOS: dict[str, str] = {}
# país dos clubes que não são de Comores
PAIS: dict[str, str] = {}

_DADOS: list[tuple[str, str, tuple[str, str], int, int]] = [
    # ------------------------------------------------------------------------------------------------- Ngazidja
    ("Coin Nord de Mitsamiouli", r"coin nord(?: de)?(?: mitsamiouli| mitsamihuli)?$", ("Mitsamiouli", NGA), 1900, 2100),
    ("Etoile du Sud de Foumbouni", r"etoile du sud(?: de)?(?: foumbouni| foumboni| fomboni)?$", ("Foumbouni", NGA), 1900,
     2100),
    ("US Zilimadjou", r"(?:us |union sportive(?: de)? )?zilimadjou(?: moroni)?$", ("Moroni", NGA), 1900, 2100),
    ("Elan Club de Mitsoudjé", r"elan(?: club)?(?: de)?(?: mitsoudje| mitsudje)?$", ("Mitsoudjé", NGA), 1900, 2100),
    ("Volcan Club de Moroni", r"volcan(?: club)?(?: des comores)?(?: de)?(?: moroni)?$", ("Moroni", NGA), 1900, 2100),
    ("Apaches Club de Mitsamiouli", r"apaches?(?: club)?(?: de)?(?: mitsamiouli)?$", ("Mitsamiouli", NGA), 1900, 2100),
    ("Djabal FC", r"(?:tout puissant )?djabal(?: fc| club| football club)?(?: d iconi| diconi| iconi)?$", ("Iconi", NGA),
     1900, 2100),
    ("Enfants des Comores", r"enfants des comores(?: de)?(?: vouvouni| vuvuni)?(?: bamabao| bambao)?$",
     ("Vouvouni", NGA), 1900, 2100),
    ("Ngaya Club", r"ngaya(?: club)?(?: de)?(?: mde)?$", ("Mdé", NGA), 1900, 2100),
    ("FC Malé", r"(?:fc )?male$", ("Malé", NGA), 1900, 2100),
    # -------------------------------------------------------------------------------------------------- Ndzuani
    ("AJSM Mutsamudu", r"ajsm(?: mutsamudu)?$|ajs(?: de)? mutsamudu$|association de la jeunesse sportive de mutsamudu$",
     ("Mutsamudu", NDZ), 1900, 2100),
    ("Ngazi Sport de Mirontsy", r"ngazi(?: sports?)?(?: de)?(?: mirontsy| mirontsi)?$", ("Mirontsy", NDZ), 1900, 2100),
    ("Etoile d'Or de Mirontsy", r"etoile d ?or(?: de)?(?: mirontsy| mirontsi)?(?: fc)?$", ("Mirontsy", NDZ), 1900, 2100),
    ("Steal Nouvel de Sima", r"steal nouvel(?: fc)?(?: de)?(?: sima)?$", ("Sima", NDZ), 1900, 2100),
    ("Komorozine de Domoni", r"(?:as )?(?:komorozine|comorozine)(?: de)?(?: domoni)?$", ("Domoni", NDZ), 1900, 2100),
    ("FC Ouani", r"(?:fc )?ouani$", ("Ouani", NDZ), 1900, 2100),
    ("FC Djomakawé", r"(?:fc )?djomakawe(?: ongojou)?$", ("Ongojou", NDZ), 1900, 2100),
    ("Gombessa Sport", r"gombessa(?: sports?)?(?: de)?(?: mutsamudu)?$", ("Mutsamudu", NDZ), 1900, 2100),
    ("Faigaffe Club", r"faigaffe(?: club)?(?: ouani)?$", ("Ouani", NDZ), 1900, 2100),
    # ---------------------------------------------------------------------------------------------------- Mwali
    ("Fomboni FC", r"fomboni(?: club| fc| football club)?(?: fomboni)?$", ("Fomboni", MWA), 1900, 2100),
    ("Belle Lumière de Djoiezi", r"belle lumiere(?: de)?(?: djaezi| djoiezi)?$", ("Djoiezi", MWA), 1900, 2100),
    ("Ouragan Club de Bangoma", r"ouragan(?: club)?(?: de)?(?: bangoma)?$", ("Bangoma", MWA), 1900, 2100),
    ("FCN Espoir de Nioumachoua", r"(?:fcn )?espoir(?: de)?(?: nioumachoua)?$", ("Nioumachoua", MWA), 1900, 2100),
    ("Etoile du Centre de Salamani", r"etoile du centre(?: de)?(?: salamani)?$", ("Salamani", MWA), 1900, 2100),
]

CLUBES: dict[str, tuple[str, str]] = {nome: lugar for nome, _, lugar, _, _ in _DADOS}
REGRAS: list[tuple[str, str, int, int]] = [(rx, nome, a0, a1) for nome, rx, _, a0, a1 in _DADOS]


def _regra(k: str, ano: int) -> str | None:
    for rx, nome, a0, a1 in REGRAS:
        if a0 <= ano <= a1 and re.match(rf"^(?:{rx})", k):
            return nome
    return None


def clube(nome: str, ano: int, cidade: str | None = None) -> str | None:
    """Nome de exibição do clube para a grafia `nome` numa edição de `ano` (None: não reconhecido). Os parênteses do fim
    (a cidade: "Coin Nord (Mitsamiouli)") valem primeiro como parte do nome; sem regra assim, saem."""
    if not nome:
        return None
    if nome.strip() in EXATOS:
        return EXATOS[nome.strip()] or None
    nome = re.sub(r"\s*\[[^\]]*\]", " ", nome)
    nome = re.sub(r"\s*\(\?!?\)", "", nome)
    nome = re.sub(r"[*.]+$", "", nome).strip()
    if cidade:
        if (r := _regra(chave(f"{nome} {cidade}"), ano)):
            return r
    if "(" in nome and (r := _regra(chave(nome), ano)):
        return r
    nome = re.sub(r"\s*\([^)]*\)\s*$", "", nome)
    nome = re.sub(r"\s*\([^)]*\)\s*$", "", nome)
    return _regra(chave(nome), ano)
