"""Identidade dos clubes da 1ª divisão da Guiana Francesa: cada grafia -> nome de exibição único no mundo.

Regras (docs/agentes-internacionais-COMECE-AQUI.md, seção 4), decididas em 23/12/2026 com a lista de campeões da RSSSF
(tablesf/frguychamp.html, em data/coleta/guf-1/rsssf/: "Number of Titles" dá o nome e a cidade de cada campeão) e as tabelas
das páginas de 1997/98 em diante, que trazem o nome completo ("ASC Le Geldar", "AJ Saint-Georges"), enquanto os jogos vêm com
o nome curto ("Geldar", "St-Georges"):
- CSC de Cayenne (Club Sportif et Culturel de Cayenne) = CSC Cayenne = CSCC = AS Club Colonial = Club Colonial = Colonial (a
  lista: "CSC de Cayenne [includes 6 as AS Club Colonial (Cayenne)]"; o nome mudou em 2006/07); não é o Club Colonial da
  Martinica;
- ASL Sport Guyanais (Cayenne) = ASL Le Sport Guyanais = Sport Guyanais = Sports Guyanais = AS Sport Guyanais (2002/03) = "ASI
  Sport Guyanais" (1997/98, erro de digitação);
- ASC Le Geldar (Kourou) = Le Geldar = Geldar = ASC Geldar = Geldar Kourou = Geldar de Kourou = Le Geldar Kourou = "ASC Gelder"
  (1999/00) e "Gildar" (1997/98), erros de digitação;
- SC Kouroucien (Kourou) = Kouroucien = SC Kourou (1985/86 a 2002/03: em 2002/03 a página usa os dois nomes para o mesmo
  clube); o KC Kourou de 1981/82, o Kourou FC (2014/15 em diante) e o Geldar são outros clubes;
- AJ Saint-Georges (Cayenne) = Saint-Georges = St-Georges = St.-Georges = St Georges = AJ St-Georges = AJ St George = ASJ Saint
  Georges (1996/97); não é o AS Oyapock nem o FC Oyapock, de Saint-Georges-de-l'Oyapock;
- AS Javouhey (Mana) = AS Jahouvey (a grafia da RSSSF: "AS Jahouvey (Mana)" na lista, no título de 1997/98, que a página dá ao
  ASJ Mana) = ASJ Mana = AOJ Mana (Association omnisports Javouhey de Mana; "AO Javouhey de Mana" no ogol) = "Mana" (1990/91,
  1992/93 e de 2005 em diante): um clube só pela D-219 (opção A, 24/12/2026; GUF1-003): a Wikipédia fr tem um artigo só
  ("Association omnisports Javouhey de Mana", com os títulos de 1994/95 e 1997/98) e o ogol dá ao AOJ Mana o nome "Javouhey";
  o nome certo é Javouhey (a aldeia de Javouhey, em Mana: Wikipédia fr e en, Soccerway, ogol); o "Mana SMA" de 1985/86 e o
  FC Charvein (de Mana) ficam à parte;
- US Matoury = Matoury = "Mantoury" (1997/98, erro de digitação); o ED Matoury (1992/93), o AS Matoury (1985/86) e o AS Etoile
  Matoury (2015/16 em diante) ficam à parte;
- US Macouria = Macouria = "US Marcouria" (1996/97, erro de digitação); o Transit Macouria (= "Transit", 1981/82) e o AC
  Macouria (1985/86) ficam à parte;
- USL Montjoly = Montjoly; US Sinnamary = Sinnamary (o "AS Sinnamary" de 1985/86 fica à parte, sem fonte que ligue os dois);
  EF Iracoubo (Etoile Filante) = Iracoubo; ASC Remire = Remire = Rémire; US Saint-Élie = US Saint Elie = AS Saint-Elie =
  Saint-Elie (o único clube de Saint-Élie; a página de 2000/01 dá o "AS Saint-Elie" como promovido de volta depois do
  rebaixamento do "US Saint Elie" em 1998/99); AJ Balata Abriba = Balata Abriba = AJ Balata = Balata = "AJ Balata Abrida"
  (1999/00); Cosma Foot = Cosma; ASC Agouado = Agouado; ASC Black Stars = Black Stars; ASU Grand Santi = Grand Santi; AS
  Awala = Awala; FC Spatial = Spatial; Olympique de Cayenne = Olympique = Olympique Cayenne; AS Oyapock (2005/06 a 2011/12) e
  FC Oyapock (2018/19 em diante) separados, sem fonte que ligue os dois;
- homônimo de clube do banco leva o país: Racing Club e Red Star (Guiana Francesa);
- cidades da Wikipédia en (Clubs, 2022/23) e fr (2016/17) (GUF1-006, revisão de 24/12): ASC Agouado = Apatou, ASC Karib =
  Cayenne, ASC Ouest = Saint-Laurent-du-Maroni, Loyola OC = Remire-Montjoly, Dynamo de Soula = Macouria, Cosma Foot =
  Saint-Laurent-du-Maroni.

REGRAS: (regex sobre a chave do nome, nome de exibição, primeiro ano, último ano), a primeira que casa vale.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "comum-concacaf"))
from rsssf_concacaf import chave  # noqa: E402

_N = lambda c=None: (c, c, "GUF")   # noqa: E731
_P = " (Guiana Francesa)"
CLUBES: dict[str, tuple[str | None, str | None, str]] = {
    "Racing Club" + _P: _N("Cayenne"), "ASL Sport Guyanais": _N("Cayenne"), "AJ Saint-Georges": _N("Cayenne"),
    "USL Montjoly": _N("Remire-Montjoly"), "CSC de Cayenne": _N("Cayenne"), "ASC Le Geldar": _N("Kourou"),
    "SC Kouroucien": _N("Kourou"), "US Sinnamary": _N("Sinnamary"), "AS Javouhey": _N("Mana"), "US Matoury": _N("Matoury"),
    "US Macouria": _N("Macouria"), "ASC Agouado": _N("Apatou"), "Olympique de Cayenne": _N("Cayenne"),
    "AS Etoile Matoury": _N("Matoury"), "Red Star" + _P: _N("Cayenne"), "EF Iracoubo": _N("Iracoubo"),
    "Transit Macouria": _N("Macouria"), "AC Macouria": _N("Macouria"), "KC Kourou": _N("Kourou"),
    "Saint-Laurent" + _P: _N("Saint-Laurent-du-Maroni"), "Maroni": _N(), "Régina": _N("Régina"),
    "ED Matoury": _N("Matoury"), "AS Matoury": _N("Matoury"), "Mana SMA": _N("Mana"), "AS Sinnamary": _N("Sinnamary"),
    "FC Montsinery": _N("Montsinéry-Tonnegrande"), "US Saint-Élie": _N("Saint-Élie"), "FC Spatial": _N(),
    "AS Awala": _N("Awala-Yalimapo"), "ASC Remire": _N("Remire-Montjoly"), "AJ Balata Abriba": _N("Matoury"),
    "Cosma Foot": _N("Saint-Laurent-du-Maroni"), "AS Oyapock": _N("Saint-Georges-de-l'Oyapock"), "FC Oyapock": _N("Saint-Georges-de-l'Oyapock"),
    "ASC Black Stars": _N(), "ASU Grand Santi": _N("Grand-Santi"), "Kourou FC": _N("Kourou"),
    "ASC Ouest": _N("Saint-Laurent-du-Maroni"), "ASC Karib": _N("Cayenne"), "ASC Arc en Ciel": _N(),
    "Dynamo de Soula": _N("Macouria"), "FC Charvein": _N("Mana"),
    "Loyola OC": _N("Remire-Montjoly"), "USC Montsinery": _N("Montsinéry-Tonnegrande"),
}

REGRAS: list[tuple[str, str, int, int]] = [
    (r"racing club( cayenne)?", "Racing Club" + _P, 1900, 2100),
    (r"(as[li]? )?(le )?sports? guyanais( cayenne)?", "ASL Sport Guyanais", 1900, 2100),
    (r"(as )?(club )?colonial( cayenne)?|csc ?c|csc( de)? cayenne", "CSC de Cayenne", 1900, 2100),
    (r"(asc )?(le )?(geldar|gelder|gildar)( de)?( kourou)?", "ASC Le Geldar", 1900, 2100),
    (r"(sc )?kouroucien( kourou)?|sc kourou", "SC Kouroucien", 1900, 2100),
    (r"kc kourou", "KC Kourou", 1900, 2100), (r"kourou fc", "Kourou FC", 1900, 2100),
    (r"(asj? |aj )?(saint|st) ?georges?( cayenne)?", "AJ Saint-Georges", 1900, 2100),
    # D-219 (GUF1-003): AS Jahouvey (RSSSF) = AS Javouhey = ASJ Mana = AOJ Mana = AO Javouhey de Mana (ogol) = "Mana"
    (r"(asj? |aoj? )?(jahouvey|javouhey)( de)?( mana)?|asj mana|(aoj )?mana", "AS Javouhey", 1900, 2100),
    (r"mana sma", "Mana SMA", 1900, 2100),
    (r"as etoile matoury|etoile matoury", "AS Etoile Matoury", 1900, 2100),
    (r"ed matoury", "ED Matoury", 1900, 2100), (r"as matoury", "AS Matoury", 1900, 2100),
    (r"(us )?(matoury|mantoury)", "US Matoury", 1900, 2100),
    (r"transit( macouria)?", "Transit Macouria", 1900, 2100), (r"ac macouria", "AC Macouria", 1900, 2100),
    (r"(us )?(macouria|marcouria)", "US Macouria", 1900, 2100),
    (r"(usl )?montjoly", "USL Montjoly", 1900, 2100),
    (r"as sinnamary", "AS Sinnamary", 1900, 2100), (r"(us )?sinnamary", "US Sinnamary", 1900, 2100),
    (r"(ef )?iracoubo", "EF Iracoubo", 1900, 2100),
    (r"(asc )?remire", "ASC Remire", 1900, 2100),
    (r"(us |as )?saint ?elie", "US Saint-Élie", 1900, 2100),
    (r"(aj )?balata( abri[bd]a)?", "AJ Balata Abriba", 1900, 2100),
    (r"cosma( foot)?", "Cosma Foot", 1900, 2100), (r"(asc )?agouado", "ASC Agouado", 1900, 2100),
    (r"(asc )?black stars?", "ASC Black Stars", 1900, 2100), (r"(asu )?grand santi", "ASU Grand Santi", 1900, 2100),
    (r"(as )?awala", "AS Awala", 1900, 2100), (r"(fc )?spatial", "FC Spatial", 1900, 2100),
    (r"olympique( de)?( cayenne)?", "Olympique de Cayenne", 1900, 2100),
    (r"(as )?oyapock", "AS Oyapock", 1900, 2014), (r"(fc )?oyapock", "FC Oyapock", 2015, 2100),
    (r"(as )?red star( cayenne)?", "Red Star" + _P, 1900, 2100),
    (r"saint ?laurent", "Saint-Laurent" + _P, 1900, 2100), (r"maroni", "Maroni", 1900, 2100),
    (r"regina", "Régina", 1900, 2100), (r"fc montsinery", "FC Montsinery", 1900, 1999),
    (r"(usc )?montsinery", "USC Montsinery", 2000, 2100),
    (r"(asc )?ouest", "ASC Ouest", 1900, 2100), (r"(asc )?karib", "ASC Karib", 1900, 2100),
    (r"(asc )?arc en ciel", "ASC Arc en Ciel", 1900, 2100), (r"dynamo( de)? soula", "Dynamo de Soula", 1900, 2100),
    (r"(fc )?charvein( mana)?", "FC Charvein", 1900, 2100), (r"loyola( oc)?", "Loyola OC", 1900, 2100),
]

_LIXO = re.compile(r"\s*\([^)]*\)?|\[\[|\]\]|^-\.")   # cidade ou dúvida entre parênteses; "-." de clube sem posição na tabela


def _regra(k: str, ano: int) -> str | None:
    for rx, exib, a0, a1 in REGRAS:
        if a0 <= ano <= a1 and re.fullmatch(f"(?:{rx})", k):
            return exib
    return None


def clube(nome: str, ano: int, cidade: str | None = None) -> str | None:
    """Nome de exibição do clube para a grafia `nome` numa edição de `ano` (None: não reconhecido)."""
    return _regra(chave(_LIXO.sub("", nome.strip())), ano)


assert all(e in CLUBES for _, e, _, _ in REGRAS), [e for _, e, _, _ in REGRAS if e not in CLUBES]
