"""Identidade dos clubes de Maurício: cada grafia de cada fonte (RSSSF, ogol, Wikipédia) -> um nome de exibição.

- O nome de exibição é o da lista de campeões da RSSSF ou o mais usado pelas páginas recentes ("Fire Brigade SC",
  "Curepipe Starlight SC", "AS Port-Louis 2000"); nome genérico leva a cidade ("Police Club de Port-Louis", "Racing Club
  de Quatre Bornes", "Young Tigers de Saint-Pierre", "Étoile de l'Ouest de Bambous") ou, sem cidade conhecida, o país
  ("Garrison (Maurício)", "Cadets United (Maurício)", "Saint Martin (Maurício)").
- Os que mudaram de nome são um só pela lista da RSSSF: o Cadets Club inclui o Hindu Cadets ("[includes Hindu Cadets]";
  a Wikipédia en chama o campeão de 1985/86 de Hindu Cadets) e o Scouts Club inclui o Muslim Scouts Club ("[includes
  Muslim Scouts Club]").
- Reorganização de 2000 (decisão do Guilherme, 24/12/2026, opção A: seguir a RSSSF, que conta "Titles since 2000
  reorganisation of clubs" à parte): em 2000 os clubes ligados a grupos étnicos ou religiosos foram refeitos por região,
  com fusões e trocas de nome em cadeia (notas da mauri01: "Sunrise Flacq United moves from Flacq to Moka and is renamed
  Olympique de Moka", "Cadets Club is renamed Quatre-Bornes FC", "Fire Brigade SC moves ... and is renamed Vacoas-Phoenix
  FC; later Fire Brigade merged with Real Pamplemousses into Pamplemousses SC", "Young Eagles is renamed Association de
  Rivière du Rempart", "Mahébourg United is renamed Le Grand Port United FC", "Curepipe Cosmos is renamed Curepipe
  Starlight", "Century Welfare Association and Roche Bois Boy Scouts/St. Martin United merged into AS Port Louis 2000").
  Os clubes de depois de 2000 ficam separados dos de antes (o Olympique de Moka do Sunrise Flacq United, o Curepipe
  Starlight do Curepipe SC de 1935 e do Curepipe Cosmos, o Grand Port United do Mahébourg United, o AS Port-Louis 2000 do
  Roche Bois Boy Scouts...): juntar exigiria uma 3ª fonte. Ficam um só os que não mudaram de nome: o US Beau-Bassin/Rose
  Hill ("US Beau Bassin-Rose Hill was not renamed"), o Maurice Espoir ("apparently not renamed") e o Faucon Flacq SC (o
  "Faucon Noir" de 1995/96 e 1996/97, que a Wikipédia fr põe também em 1997/98; o "Faucon SC (Curepipe)" de 1997/98 e o
  "Faucon Flacq SC (Curepipe)" de 1998/99, que se mudou para Flacq e continua com o nome nas páginas de 2001 em diante:
  "Faucon Flacq United", "Faucon Flacq SC").
- Separados (sem nota que os ligue): os Faucons (campeões de 1949 a 1958; a Wikipédia en os liga ao Faucon Flacq SC,
  mas a opção A os mantém à parte) e o Faucon Flacq SC; o Hindu Cadets/Cadets Club e
  o Cadets United (1982/83); o Roche Bois Boy Scouts (R.B.B.S.) e a Entente RBBS/St. Martin (1997/98 e 1998/99, "Entente
  Roche Bois Boy Scouts/St.Martin"); o Curepipe SC (1935) e o Curepipe Starlight; o La Cure Sylvester SC e o La Cure
  Waves (os dois na mesma temporada em 2024/25, em divisões diferentes); o AS Quatre-Bornes e o Sodnac Quatre-Bornes
  United.
- Seleções de base que jogaram a liga (decisão do Guilherme, opção A): o Maurice Espoir (a sub-21, de 1993/94 a 2003/04)
  e o CTNFB sub-19 (o "CTNFB -19 ans" de 2010, do Centre technique national François-Blaquart), com o país Maurício.
- Nomes curtos que dependem do ano: "Curepipe" (2001 a 2003) é o Curepipe Starlight; "Quatre Bornes" (2001 a 2003) é o
  AS Quatre-Bornes; "Moka" e "OM" são o Olympique de Moka; "Faucon" e "Flacq" são o Faucon Flacq SC; "Police" (até
  1998/99) é o Police Club.

REGRAS: (regex sobre a chave do nome, nome de exibição, primeiro ano, último ano), a primeira que casa vale. O ano é o
ano_inicio da temporada.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "comum-africa"))
from rsssf_africa import chave  # noqa: E402

PLU = ("Port Louis", "Port Louis")
CUR = ("Curepipe", "Plaines Wilhems")
QB = ("Quatre Bornes", "Plaines Wilhems")
BBRH = ("Beau Bassin-Rose Hill", "Plaines Wilhems")
VAC = ("Vacoas-Phoenix", "Plaines Wilhems")
FLQ = ("Centre de Flacq", "Flacq")
MOK = ("Moka", "Moka")
MAH = ("Mahébourg", "Grand Port")
NADA = ("", "")

# grafias que não são clube (notas lidas como nome): ficam de fora
EXATOS: dict[str, str] = {n: "" for n in ("Rounds", "missing", "record at withdrawal:")}
# país dos clubes que não são de Maurício (nenhum: todos MRI)
PAIS: dict[str, str] = {}

_PH = r"ph(?:oe|o|e)?nix"   # "Phoenix", "Phœnix" (o "œ" some na chave: "phnix")

_DADOS: list[tuple[str, str, tuple[str, str], int, int]] = [
    # ------------------------------------------------------------------------------------- antes da reorganização de 2000
    ("Curepipe SC", r"curepipe(?: sc)?$", CUR, 1900, 1999),   # ("Curepipe", 1935, na Wikipédia en)
    ("Garrison (Maurício)", r"garrison$", NADA, 1900, 1999),
    ("FC Dodo", r"(?:fc )?dodo(?: curepipe)?$", CUR, 1900, 1999),
    ("Fire Brigade SC", r"fire brigade(?: sc)?(?: rose hill| beau bassin rose hill)?$", BBRH, 1900, 1999),
    ("Collège St. Esprit", r"college (?:st|saint|du saint) esprit$", QB, 1900, 1999),
    ("Faucons", r"faucons$", NADA, 1900, 1999),
    ("Police Club de Port-Louis", r"police(?: club| fc)?(?: port louis)?$", PLU, 1900, 1999),
    ("Racing Club de Quatre Bornes", r"racing club(?: quatre bornes)?$", QB, 1900, 1999),
    ("Cadets United (Maurício)", r"cadets united$", NADA, 1900, 1999),
    ("Cadets Club", r"(?:hindu )?cadets(?: club)?(?: trianon)?(?: quart?re bornes)?$", QB, 1900, 1999),
    ("Scouts Club", r"(?:muslim )?scouts? club(?: port louis)?$", PLU, 1900, 1999),
    ("Sunrise Flacq United", r"sunrise(?: sc)?(?: flacq)?(?: united| fu)?(?: flacq)?$", FLQ, 1900, 1999),
    ("Fuel Youth FC", r"fuel youth(?: fc)?(?: flacq)?$", FLQ, 1900, 1999),
    ("Cassis SC", r"cassis(?: sc)?$", NADA, 1900, 1999),
    ("Mahébourg United", r"mahebourg united$", MAH, 1900, 1999),
    ("Young Tigers de Saint-Pierre", r"young tigers(?: sc)?(?: st| saint)?(?: pierre)?$", ("Saint-Pierre", "Moka"),
     1900, 1999),
    ("Entente RBBS/St. Martin", r"rbbs st ?martin(?: roche bois)?$", PLU, 1900, 1999),
    ("Roche Bois Boy Scouts", r"r ?b ?b ?s(?: port louis)?$|roche bois[e]? boys? scouts$", PLU, 1900, 1999),
    ("Polar Star", r"polar star$", NADA, 1900, 1999),
    ("Curepipe Cosmos", r"curepipe cosmos$", CUR, 1900, 1999),
    ("Olympique de l'Ouest", r"olympique de l ouest$", NADA, 1900, 1999),
    ("Saint Martin (Maurício)", r"saint martin$", NADA, 1900, 1999),
    ("Sainte Brigitte", r"(?:sainte|ste) brigitte$", ("Palma", "Plaines Wilhems"), 1900, 1999),
    # ----------------------------------------------------------------------------- de antes e de depois de 2000 (um só)
    ("US Beau-Bassin/Rose Hill", r"us ?bb ?rh$|us bb rh$|usbb ?rh$|us beau ?bassin(?: rose hill)?$", BBRH, 1900, 2100),
    ("Maurice Espoir", r"maurice espoir(?: moka)?$", MOK, 1900, 2100),
    ("Faucon Flacq SC", r"faucon(?: flacq| noir)?(?: sc| s| united)?(?: curepipe)?$|flacq(?: sc)?$", FLQ, 1994, 2100),
    # ------------------------------------------------------------------------------------- depois da reorganização de 2000
    ("AS Port-Louis 2000", r"(?:as )?port louis 2000$|aspl(?: 2000)?$", PLU, 2000, 2100),
    ("AS Quatre-Bornes", r"(?:as )?quatre bornes$", QB, 2000, 2100),
    ("Sodnac Quatre-Bornes United", r"sodnac(?: q ?b| q bornes| quatre bornes)?(?: united| utd)?$", QB, 2000, 2100),
    ("AS Rivière du Rempart", r"(?:as )?(?:r|riv|riviere)(?: du)? r(?:empart)?$|(?:as )?riviere du rempart$",
     ("Rivière du Rempart", "Rivière du Rempart"), 2000, 2100),
    ("AS Vacoas-Phoenix", rf"(?:as )?(?:de )?vac(?:oas)? ?{_PH}$|as vac ph$|asvp$|asv {_PH}$", VAC, 2000, 2100),
    ("Arsenal Wanderers", r"arsenal w(?:anderers)?$", ("Arsenal", "Pamplemousses"), 2000, 2100),
    ("Black River FC", r"black river(?: fc)?$", ("Bambous", "Rivière Noire"), 2000, 2100),
    ("Roche-Bois Bolton City", r"(?:roche bois )?bolton city(?: roche bois)?$", PLU, 2000, 2100),
    ("Curepipe Starlight SC", r"(?:curepipe|cpe) starlight(?: sc)?$|starlight$|cssc$|curepipe$", CUR, 2000, 2100),
    ("CTNFB Sub-19", r"ctnfb 19 ans$", ("", ""), 2000, 2100),
    ("Cercle de Joachim", r"cercle de joachim(?: sc)?$", CUR, 2000, 2100),
    ("Chamarel SC", r"chamarel(?: sc)?$", ("Chamarel", "Rivière Noire"), 2000, 2100),
    ("Chebel Citizens SC", r"chebel citizens(?: sc)?$", BBRH, 2000, 2100),
    ("Entente Boulet Rouge-Riche Mare Rovers", r"(?:(?:ent|entente) )?boulet rouge(?: riche mare)?(?: rovers)?$|ebrrmr$",
     ("", "Flacq"), 2000, 2100),
    ("Étoile de l'Ouest de Bambous", r"etoile de l ouest(?: bambous)?$", ("Bambous", "Rivière Noire"), 2000, 2100),
    ("Grande Rivière Sud Est Wanderers", r"grse wanderers$|grande riviere sud est wanderers(?: sc)?$",
     ("Grande Rivière Sud Est", "Flacq"), 2000, 2100),
    ("Grand Port United", r"grand ?port(?: u| united| utd)?(?: mahebourg)?$", MAH, 2000, 2100),
    ("La Cure Sylvester SC", r"la cure sylvester(?: sc)?$", ("La Cure", "Port Louis"), 2000, 2100),
    ("La Cure Waves", r"la cure waves?(?: sc)?$", ("La Cure", "Port Louis"), 2000, 2100),
    ("Olympique de Moka", r"(?:olympique )?(?:de )?moka$|om$", MOK, 2000, 2100),
    ("Pamplemousses SC", r"pamplemousses(?: s ?c)?$", ("Pamplemousses", "Pamplemousses"), 2000, 2100),
    ("Petite Rivière Noire FC", r"(?:petite riviere|p r) ?noire(?: fc| sc)?$", ("Petite Rivière Noire", "Rivière Noire"),
     2000, 2100),
    ("Pointe-aux-Sables Mates", r"pointe aux sables mates(?: sc)?$|pas mates$", PLU, 2000, 2100),
    ("Savanne SC", r"savanne(?: sc)?$", ("Souillac", "Savanne"), 2000, 2100),
    ("US Highlands", r"us highlands$", ("Highlands", "Plaines Wilhems"), 2000, 2100),
]

CLUBES: dict[str, tuple[str, str]] = {nome: lugar for nome, _, lugar, _, _ in _DADOS}
REGRAS: list[tuple[str, str, int, int]] = [(rx, nome, a0, a1) for nome, rx, _, a0, a1 in _DADOS]


def _regra(k: str, ano: int) -> str | None:
    for rx, nome, a0, a1 in REGRAS:
        if a0 <= ano <= a1 and re.match(rf"^(?:{rx})", k):
            return nome
    return None


def clube(nome: str, ano: int, cidade: str | None = None) -> str | None:
    """Nome de exibição do clube para a grafia `nome` numa edição de `ano` (None: não reconhecido). O parêntese do fim
    ("Fire Brigade SC (Beau Bassin-Rose Hill)", "Étoile de l'Ouest (Bambous)") vale primeiro como parte do nome; sem regra
    assim, sai."""
    if not nome:
        return None
    if nome.strip() in EXATOS:
        return EXATOS[nome.strip()] or None
    nome = re.sub(r"\s*\[[^\]]*\]", " ", nome)
    nome = re.sub(r"\s*\(\?!?\)", "", nome)
    nome = re.sub(r"[*.\\]+$", "", nome).strip()
    if cidade:
        if (r := _regra(chave(f"{nome} {cidade}"), ano)):
            return r
    if "(" in nome and (r := _regra(chave(nome), ano)):
        return r
    nome = re.sub(r"\s*\([^)]*\)\s*$", "", nome)
    nome = re.sub(r"\s*\([^)]*\)\s*$", "", nome)
    return _regra(chave(nome), ano)
