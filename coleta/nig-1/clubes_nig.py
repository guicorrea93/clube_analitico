"""Identidade dos clubes do Níger: cada grafia de cada fonte (RSSSF, ogol, Wikipédia) -> um nome de exibição.

- O nome de exibição é o de hoje ou o mais usado pela RSSSF recente ("Sahel SC", "AS FAN", "AS GNN", "ASN Nigelec").
- Os que mudaram de nome são um só, pelas notas da lista de títulos da RSSSF (nigerchamp.html) e pelas decisões do
  Guilherme (23/12/2026, opção A):
  Olympic FC = Secteur 6 ("Olympic FC was formed in 1974 from Secteur 6"; os 5 títulos de 1966 a 1970 contam para ele);
  Sahel SC = Secteur 7 ("Sahel SC was formed in 1974 from Secteur 7"; o título de 1973); AS GNN = AS-FNIS ("AS-FNIS
  (Forces Nationales d'Intervention et Sécurité) renamed ASGNN (Garde Nationale Nigérienne) in 2010"; a lista: "AS Garde
  Nationale (Niamey) [includes 2 titles as AS FNIS]"). O nome da época (Secteur 6, Secteur 7, AS-FNIS) vai no
  nomes_fonte como "epoca:" (importar.EPOCAS). As três identidades estão confirmadas (pesquisa de pendências de fonte,
  25/12/2026; a RFI também dá AS GNN = AS FNIS): não estão mais "a conferir".
- Mesmas siglas com grafias diferentes: AS FAN = ASFAN = AS-FAN (Forces Armées Nigériennes); US Gendarmerie Nationale =
  USGN = USG = US GN = "Gendarmerie"; ASN Nigelec = AS NIGELEC = NIGELEC; JS Ténéré = JST = Jeunesse Sportive du
  Ténéré = "Ténéré"; Alkali Nassara = Nassara AC = Nassara Alkali Club = "Nassara" (Zinder); Tagour Provincial Club =
  Tagour PC = Tagour Club (Dosso); Soniantcha FC = AS Sonintcha (Tillabéri); Niima FC = Niima du Manga (Diffa); Aigle
  d'Agadez = Aigles = Aigle; AS Douanes de Niamey = AS Douanes = Douane(s) ("AS Douanes (Tillabéry)" em 2004 e 2004/05,
  a região em volta de Niamey); AS Police de Niamey = AS Police = Police.
- Nomes com a cidade (o mesmo nome já existe em outro país): AS Douanes de Niamey (AS Douanes da mtn-1 e da gab-1) e AS
  Police de Niamey (AS Police da mli-1 e da ben-1).
- Separados: o Ader FC de Tahoua (1988 a 2010/11) e a JS Ader (2019/20 e 2020/21, "JS Ader (Ader)"); o AS CBK e o
  Gourama FC, os dois de Birni N'Konni.
- Nomes curtos: "Olympic", "Olympique" é o Olympic FC; "Sahel" o Sahel SC; "Espoir" o Espoir FC de Zinder; "Police" o
  AS Police de Niamey; "Douane" o AS Douanes de Niamey; "Racing" o Racing FC de Boukoki.

REGRAS: (regex sobre a chave do nome, nome de exibição, primeiro ano, último ano), a primeira que casa vale. O ano é o
ano_inicio da temporada.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "comum-africa"))
from rsssf_africa import chave  # noqa: E402

NIA = ("Niamey", "Niamey")
AGA = ("Agadez", "Agadez")
ARL = ("Arlit", "Agadez")
ZIN = ("Zinder", "Zinder")
MAR = ("Maradi", "Maradi")
TAH = ("Tahoua", "Tahoua")
KON = ("Birni N'Konni", "Tahoua")
DOS = ("Dosso", "Dosso")
GAY = ("Gaya", "Dosso")
DIF = ("Diffa", "Diffa")
TIL = ("Tillabéri", "Tillabéri")
NADA = ("", "")

# grafias que não são clube (notas lidas como nome): ficam de fora
EXATOS: dict[str, str] = {n: "" for n in ("Table (based on known results",)}
# país dos clubes que não são do Níger
PAIS: dict[str, str] = {}

_DADOS: list[tuple[str, str, tuple[str, str], int, int]] = [
    # --------------------------------------------------------------------------------------------------- Niamey
    ("Olympic FC", r"secteur 6$|olympi(?:c|que)(?: fc| football club)?(?: niamey)?$", NIA, 1900, 2100),
    ("Sahel SC", r"secteur 7$|sahel(?: sc| fc| sporting club| sporting)?(?: niamey)?$", NIA, 1900, 2100),
    ("AS FAN", r"as ?fan(?: niamey)?$|association sportive des forces armees nigeriennes$", NIA, 1900, 2100),
    ("AS GNN", r"as ?f(?:n|in)is(?: niamey)?$|as ?gnn(?: niamey)?$|as garde nationale(?: niamey)?$|"
               r"association sportive de la garde nationale nigerienne$", NIA, 1900, 2100),
    ("US Gendarmerie Nationale", r"(?:us ?gn|usg|us gendarmerie|union sportive (?:de la )?gendarmerie nationale)"
                                 r"(?: nationale)?(?: gendarmerie)?(?: niamey| tillaberi)?$|gendarmerie$", NIA, 1900, 2100),
    ("ASN Nigelec", r"(?:asn |as )?nigelec(?: niamey)?$", NIA, 1900, 2100),
    ("AS SONIDEP", r"(?:as )?sonidep(?: niamey)?$", NIA, 1900, 2100),
    ("AS Douanes de Niamey", r"(?:as )?douanes?(?: de niamey)?(?: niamey| tillabery| tillaberi)?$", NIA, 1900, 2100),
    ("AS Police de Niamey", r"(?:as )?police(?: de)?(?: niamey)?$", NIA, 1900, 2100),
    ("AS Niamey", r"as niamey$", NIA, 1900, 2100),
    ("JS Ténéré", r"(?:js|jeunesse sportive du) tenere(?: niamey)?$|jst$|tenere$", NIA, 1900, 2100),
    ("Zumunta AC", r"zumunta(?: ac| athletic club| athletique club)?(?: niamey)?$", NIA, 1900, 2100),
    ("Liberté FC", r"liberte(?: fc)?(?: niamey)?$", NIA, 1900, 2100),
    ("Kandadji Sport", r"kandadji(?: sport)?(?: niamey)?$", NIA, 1900, 2100),
    ("Racing FC de Boukoki", r"(?:as )?racing(?: fc)?(?: de boukoki)?(?: niamey)?$", NIA, 1900, 2100),
    ("AS Renaissance", r"(?:as )?renaissance(?: niamey)?$", NIA, 1900, 2100),
    ("AS UAM", r"as uam(?: niamey)?$", NIA, 1900, 2100),
    ("AS ZAM", r"as zam(?: de goudel)?(?: niamey)?$", NIA, 1900, 2100),
    # -------------------------------------------------------------------------------------------------- Agadez
    ("Akokana FC", r"akokana(?: fc)?(?: d arlit| arlit| agadez)?$", ARL, 1900, 2100),
    ("Urana FC", r"urana(?: fc)?(?: d arlit| arlit| agadez)?$", ARL, 1900, 2100),
    ("Aigle d'Agadez", r"aigles?(?: d agadez| de l air)?(?: agadez)?$", AGA, 1900, 2100),
    ("Abzin FC", r"abzin(?: fc)?(?: agadez)?$", AGA, 1900, 2100),
    ("Générateur FC", r"generateur(?: fc)?(?: agadez)?$", AGA, 1900, 2100),
    ("Baguezam", r"baguezam$", AGA, 1900, 2100),
    # -------------------------------------------------------------------------------------------------- Zinder
    ("Espoir FC", r"espoir(?: fc)?(?: zinder)?$", ZIN, 1900, 2100),
    ("Alkali Nassara", r"(?:alkali )?nassara(?: ac| athletic club| alkali club| alkali| club)?(?: zinder)?$|"
                       r"alkali (?:nassara|nc)(?: club| fc)?(?: zinder)?$", ZIN, 1900, 2100),
    ("ASAF", r"asaf(?: zinder| de zinder)?$", ZIN, 1900, 2100),
    # -------------------------------------------------------------------------------------------------- Maradi
    ("Jangorzo FC", r"jangorzo(?: fc)?(?: maradi)?$", MAR, 1900, 2100),
    ("Dan Baskoré", r"dan ?baskore(?: fc)?(?: maradi| de maradi)?$", MAR, 1900, 2100),
    ("Dan Kassawa FC", r"dan ?kassawa(?: fc)?(?: maradi)?$", MAR, 1900, 2100),
    ("Wombèye AC", r"wombeye(?: ac)?(?: maradi)?$", MAR, 1900, 2100),
    # -------------------------------------------------------------------------------------------------- Tahoua
    ("Dan Gourmou FC", r"dan ?gourmou(?: fc)?(?: tahoua)?$", TAH, 1900, 2100),
    ("Ader FC", r"ader(?: fc)?(?: tahoua)?$", TAH, 1900, 2100),
    ("JS Ader", r"js ader(?: ader)?$", ("", "Tahoua"), 1900, 2100),
    ("JS Tahoua FC", r"js tahoua(?: fc)?(?: tahoua)?$", TAH, 1900, 2100),
    ("AS CBK", r"(?:as ?)?cbk(?: de birni n konni)?(?: tahoua)?$", KON, 1900, 2100),
    ("Gourama FC", r"gourama(?: fc)?(?: de birni n konni| konni)?(?: tahoua)?$", KON, 1900, 2100),
    ("Malbaza FC", r"malbaza(?: fc)?(?: malbaza)?$", ("Malbaza", "Tahoua"), 1900, 2100),
    ("AS Madaoua", r"(?:as )?madaoua(?: fc)?(?: tahoua)?$", ("Madaoua", "Tahoua"), 1900, 2100),
    # --------------------------------------------------------------------------------------------------- Dosso
    ("Entente FC", r"entente(?: fc)?(?: dosso)?$", DOS, 1900, 2100),
    ("Tagour Provincial Club", r"tagour(?: provincial club| pc| club)?(?: dosso)?$", DOS, 1900, 2100),
    ("National Dendi", r"(?:national )?dendi(?: de gaya| gaya)?(?: fc)?(?: dosso)?$", GAY, 1900, 2100),
    # ------------------------------------------------------------------------------------------------ Tillabéri
    ("Soniantcha FC", r"(?:as )?sonia?n?tcha(?: fc)?(?: tillaberi)?$", TIL, 1900, 2100),
    ("Askia FC", r"askia(?: fc)?(?: de tera)?$", ("Téra", "Tillabéri"), 1900, 2100),
    # ---------------------------------------------------------------------------------------------------- Diffa
    ("Niima FC", r"ni ?i?ma(?: fc)?(?: du manga)?(?: diffa)?$", DIF, 1900, 2100),
    ("Lada FC", r"lada(?: fc)?(?: diffa)?$", DIF, 1900, 2100),
    # ------------------------------------------------------------------------------------- 1988 (sem a cidade)
    ("Rahama", r"rahama$", NADA, 1900, 2100),
    ("Fadelco", r"fadelco$", NADA, 1900, 2100),
    ("Niya", r"niya$", NADA, 1900, 2100),
    ("Yadio", r"yadio$", NADA, 1900, 2100),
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
    ("Olympic FC (Niamey)", "Urana FC (Arlit)") vale primeiro como parte do nome; sem regra assim, sai."""
    if not nome:
        return None
    if nome.strip() in EXATOS:
        return EXATOS[nome.strip()] or None
    nome = re.sub(r"\s*\[[^\]]*\]", " ", nome)
    nome = re.sub(r"\s*\(\?!?\)", "", nome)
    nome = re.sub(r"\s*\(\d+\?\)\s*$", "", nome)   # "Sahel FC Niamey (46?)": os pontos que a página põe em dúvida
    nome = re.sub(r"[*.]+$", "", nome).strip()
    if cidade:
        if (r := _regra(chave(f"{nome} {cidade}"), ano)):
            return r
    if "(" in nome and (r := _regra(chave(nome), ano)):
        return r
    nome = re.sub(r"\s*\([^)]*\)\s*$", "", nome)
    nome = re.sub(r"\s*\([^)]*\)\s*$", "", nome)
    nome = re.sub(r"\s+(FC|SC|C)$", "", nome)
    return _regra(chave(nome), ano)
