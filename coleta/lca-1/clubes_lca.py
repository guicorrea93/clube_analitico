"""Identidade dos clubes da 1ª divisão de Santa Lúcia: cada grafia -> nome de exibição único no mundo.

Regras (docs/agentes-internacionais-COMECE-AQUI.md, seção 4), decididas em 16/12/2026 com a lista de campeões da RSSSF
(tabless/stluciachamp.html, em data/coleta/lca-1/rsssf/) e as páginas das temporadas (a cidade vem delas, entre parênteses
nas tabelas e na lista; sem cidade na página, fica vazia):
- VSADC = VSDAC (Vempers Sports Athletic Dramatic Club, Castries); GSYO = GYSO = Ghetto Stars YO = "Ghetto Stars" (1999) =
  Anse Chastanet GYSO (Ghetto Stars Youth Organization, Soufrière: "GSYO = Ghetto Stars Youth Organization", stlucia05);
  DCYO = DYCO (Dennery); Orion = Cimpex Orion (Gros Islet); Pioneers FC = FC Pioneers (Castries); Nyabinghi = Niabinghi
  (Marchand); Ciceron Seagulls = Seagulls; Roseau Valley Juniors = RV Junior(s); SLSO Monchy United = Monchy United; BAYS FC
  = BAYS (Bexon Active Youth Squad);
- Northern United = Northern United All Stars = Super J Northern United (Gros Islet): a lista de campeões dá os dois nomes
  (2004/05 e 2017 Northern United, 2010 Northern United All Stars) e as tabelas põem os dois na mesma cidade;
- Elite Challengers (Soufrière, 2005/06) = Challengers (Soufrière): o nome do patrocinador, no ano em que o Challengers não
  aparece com o próprio nome (a revisão confirma);
- separados: Platinum FC (Vieux Fort North, campeão de 2018, 2019 e 2021) e o "FC Platinum" de 2005/06, da zona Norte (o
  Platinum da liga de Babonneau, na mesma página: "FC Platinum (Babonneau)"); NYAH (Castries) e Nyabinghi (Marchand); Roseau
  Valley (2005/06, o time do distrito) e Roseau Valley Juniors; Mabouya Valley (2005/06) e os clubes do vale (Rovers United,
  Aux Lyons United, Survivals FC);
- 2005/06: os times com nome de distrito ou bairro (Gros Islet, Anse La Raye, Roseau Valley, South Castries, Mabouya Valley,
  Laborie, Micoud, Mon Repos, Vieux Fort South, Vieux Fort North, Desruisseaux, Canaries) entram com o nome da página;
- homônimo de clube do banco leva o país: Northern United, Police, Juventus e Orion (Santa Lúcia; "Orion" = "Orión" da crc-1
  pela chave sem acento, D-35, LCA1-004);
- cidades sem a página da temporada (LCA1-015): 1987 All Starz e Allez (Anse La Raye), B1 FC (Marchand), T-Valley FC (Bois
  Dinde Jacmel) e Fire Strikers (Desruisseaux) pela lista de fundações da RSSSF (stluciafound.html); GMC United (Gros Islet) e
  Knights SC (Vieux Fort) pela stlucia2019 (Second Division); Victory Eagles SC (Vieux Fort) pela Wikipédia en (List of
  football clubs in Saint Lucia). El Niños FC, Juventus e Ti Rocher ficam sem cidade (nenhuma fonte).

REGRAS: (regex sobre a chave do nome, nome de exibição, primeiro ano, último ano), a primeira que casa vale.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "comum-concacaf"))
from rsssf_concacaf import chave  # noqa: E402

_N = lambda c=None: (c, c, "LCA")   # noqa: E731
_P = " (Santa Lúcia)"
CLUBES: dict[str, tuple[str | None, str | None, str]] = {
    "VSADC": _N("Castries"), "GSYO": _N("Soufrière"), "DCYO": _N("Dennery"), "Orion" + _P: _N("Gros Islet"),
    "Pioneers FC": _N("Castries"), "Nyabinghi": _N("Marchand"), "NYAH": _N("Castries"), "Northern United" + _P: _N("Gros Islet"),
    "Challengers": _N("Soufrière"), "Roots Alley Ballers": _N("Vieux Fort"), "Square United": _N("Vieux Fort"),
    "Lancers": _N("Castries"), "Juventus" + _P: _N(), "Ghetto Lions": _N("Vieux Fort"), "Fire Strikers": _N("Desruisseaux"),
    "Police" + _P: _N("Castries"), "Pakis": _N("Micoud"), "Big Players": _N("Marchand"), "Choppers": _N("Castries"),
    "Faux a Chaux": _N("Castries"), "FC Platinum (Babonneau)": _N("Babonneau"), "Rovers United": _N("Mabouya Valley"),
    "Aux Lyons United": _N("Mabouya Valley"), "Young Roots": _N("Vieux Fort"), "Survivals FC": _N("Mabouya Valley"),
    "Ciceron Seagulls": _N("Castries"), "Roseau Valley Juniors": _N("Roseau Valley"), "Platinum FC": _N("Vieux Fort"),
    "Ti Rocher": _N(), "Allez": _N("Anse La Raye"), "Knights SC": _N("Vieux Fort"), "Uptown Rebels": _N("Vieux Fort"), "Monchy United": _N("Monchy"),
    "El Niños FC": _N(), "GMC United": _N("Gros Islet"), "T-Valley FC": _N("Bois Dinde Jacmel"), "B1 FC": _N("Marchand"),
    "BAYS FC": _N("Bexon"),
    "Victory Eagles SC": _N("Vieux Fort"), "1987 All Starz": _N("Anse La Raye"),
    # 2005/06: times com nome de distrito ou bairro
    "Gros Islet": _N("Gros Islet"), "Anse La Raye": _N("Anse La Raye"), "Roseau Valley": _N("Roseau Valley"),
    "South Castries": _N("Castries"), "Mabouya Valley": _N("Mabouya Valley"), "Laborie": _N("Laborie"), "Micoud": _N("Micoud"),
    "Mon Repos": _N("Mon Repos"), "Vieux Fort South": _N("Vieux Fort"), "Vieux Fort North": _N("Vieux Fort"),
    "Desruisseaux": _N("Desruisseaux"), "Canaries": _N("Canaries"),
}

REGRAS: list[tuple[str, str, int, int]] = [
    (r"vs(ad|da)c( castries)?", "VSADC", 1990, 2100),
    (r"(anse chastanet )?(gsyo|gyso)( fc| soufriere)?|ghetto stars( yo| youth organization)?", "GSYO", 1990, 2100),
    (r"dcyo|dyco", "DCYO", 1990, 2100), (r"(cimpex )?orion", "Orion" + _P, 1990, 2100),
    (r"(fc )?pioneers( fc)?", "Pioneers FC", 1990, 2100), (r"n[iy]abingh[iy]", "Nyabinghi", 1990, 2100),
    (r"nyah( fc)?", "NYAH", 1990, 2100),
    (r"(super j )?northern u(nited)?( all stars)?( fc)?", "Northern United" + _P, 1990, 2100),
    (r"(elite )?challengers( fc)?", "Challengers", 1990, 2100),
    (r"roots alley( b| ballers)?( fc)?", "Roots Alley Ballers", 1990, 2100), (r"square u(nited)?", "Square United", 1990, 2100),
    (r"lancers( fc)?", "Lancers", 1990, 2100), (r"juventus", "Juventus" + _P, 1990, 2100), (r"ghetto lions", "Ghetto Lions", 1990, 2100),
    (r"fire strikers", "Fire Strikers", 1990, 2100), (r"police( fc)?", "Police" + _P, 1990, 2100), (r"pakis( fc)?", "Pakis", 1990, 2100),
    (r"big players( fc)?", "Big Players", 1990, 2100), (r"choppers( united)?", "Choppers", 1990, 2100),
    (r"faux a chau[xd]", "Faux a Chaux", 1990, 2100),
    (r"(fc )?platinum( fc)?", "FC Platinum (Babonneau)", 2005, 2006), (r"(fc )?platinum( fc)?", "Platinum FC", 2007, 2100),
    (r"rovers( u| united)?( fc)?", "Rovers United", 1990, 2100), (r"aux lyons united", "Aux Lyons United", 1990, 2100),
    (r"young roots( fc)?", "Young Roots", 1990, 2100), (r"survivals( fc)?", "Survivals FC", 1990, 2100),
    (r"(ciceron )?seagulls( fc)?", "Ciceron Seagulls", 2010, 2100),
    (r"roseau valley juniors|rv juniors?", "Roseau Valley Juniors", 2010, 2100),
    (r"ti rocher( fc)?", "Ti Rocher", 2010, 2100), (r"allez", "Allez", 1990, 2100), (r"knights( sc)?", "Knights SC", 2010, 2100),
    (r"uptown rebels( sc)?", "Uptown Rebels", 1990, 2100), (r"(slso )?monchy united", "Monchy United", 2010, 2100),
    (r"el ninos( fc)?", "El Niños FC", 2010, 2100), (r"gmc united( fc)?", "GMC United", 2010, 2100),
    (r"t valley( fc)?", "T-Valley FC", 2010, 2100), (r"b1( fc)?", "B1 FC", 2010, 2100), (r"bays( fc)?", "BAYS FC", 2010, 2100),
    (r"victory eagles( sc)?", "Victory Eagles SC", 2010, 2100), (r"(1987 )?all starz( scc)?|all stars 1987", "1987 All Starz", 2010, 2100),
    # 2005/06: os times com nome de distrito ou bairro
    (r"gros islet", "Gros Islet", 2005, 2006), (r"anse la raye", "Anse La Raye", 2005, 2006),
    (r"roseau valley", "Roseau Valley", 2005, 2006), (r"south castries", "South Castries", 2005, 2006),
    (r"mabouya valley", "Mabouya Valley", 2005, 2006), (r"laborie", "Laborie", 2005, 2006), (r"micoud", "Micoud", 2005, 2006),
    (r"mon repos", "Mon Repos", 2005, 2006), (r"vieux fort south", "Vieux Fort South", 2005, 2006),
    (r"vieux fort north", "Vieux Fort North", 2005, 2006), (r"desruisseaux", "Desruisseaux", 2005, 2006),
    (r"canaries", "Canaries", 2005, 2006),
]

# observação do clube (coluna observacao do clubes.csv)
OBS_CLUBE: dict[str, str] = {
    # D-133 A (LCA1-006): separados, com a divergência das fontes
    "Platinum FC": ("clube de Vieux Fort, campeão de 2018, 2019 e 2021: a lista de campeões da RSSSF (\"Platinum FC (Vieux Fort "
                    "North)\"), a RSSSF de 2015 (Southern Zone), a Wikipédia en (\"based in Vieux Fort\") e o The Voice de 20/07/2017 "
                    "o põem em Vieux Fort; a lista de fundações da RSSSF (\"2005 Platinum FC (Babonneau)\") e o ogol (equipe 29125, "
                    "\"FC Platinum Babonneau\") o dão como o clube de Babonneau fundado em 2005. Sem prova de continuidade, fica "
                    "separado do FC Platinum (Babonneau) de 2005/06 (decisão D-133)"),
    "FC Platinum (Babonneau)": ("o FC Platinum da liga de Babonneau (zona Norte de 2005/06; um \"FC Platinum\" joga a Silver "
                                "Division de 2010 e 2011 com clubes de Castries). Fica separado do Platinum FC de Vieux Fort, campeão "
                                "de 2018, 2019 e 2021: a lista de fundações da RSSSF e o ogol põem esse campeão em Babonneau, mas quatro "
                                "fontes o põem em Vieux Fort (decisão D-133)"),
}

_LIXO = re.compile(r"\s*\([^)]*\)?|\[\[|\]\]")   # cidade entre parênteses: "VSADC (Castries)", "Lancers (?)"


def _regra(k: str, ano: int) -> str | None:
    for rx, exib, a0, a1 in REGRAS:
        if a0 <= ano <= a1 and re.fullmatch(f"(?:{rx})", k):
            return exib
    return None


def clube(nome: str, ano: int, cidade: str | None = None) -> str | None:
    """Nome de exibição do clube para a grafia `nome` numa edição de `ano` (None: não reconhecido)."""
    return _regra(chave(_LIXO.sub("", nome.strip())), ano)


assert all(c in CLUBES for c in OBS_CLUBE), [c for c in OBS_CLUBE if c not in CLUBES]
assert all(e in CLUBES for _, e, _, _ in REGRAS), [e for _, e, _, _ in REGRAS if e not in CLUBES]
