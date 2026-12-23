"""Identidade dos clubes da 1ª divisão de Martinica: cada grafia -> nome de exibição único no mundo.

Regras (docs/agentes-internacionais-COMECE-AQUI.md, seção 4), decididas em 23/12/2026 com a lista de campeões da RSSSF
(tablesm/martinchamp.html, em data/coleta/mtq-1/rsssf/: o nome e a cidade de cada campeão), as tabelas das páginas de
2001/02 em diante, que trazem a cidade ("Club Péléen (Morne Rouge)"), e as notas da martinpre61.html:
- Club Franciscain (Le François) = Franciscain = C. Franciscain = Cl. Franciscain = "Club Françiscain", "Club Francisain"
  (erros de digitação); o Stade Franciscain (1949, Groupe Sud) é outro clube;
- Club Colonial (Fort-de-France) = "Club Colonal", "Club Ciolonial" (1952/53, erros de digitação);
- Aiglon du Lamentin = Aiglon = Aiglons = L'Aiglon = "Aiglon (Le Lamartin)" (1999/00, erro de digitação);
- La Gauloise de Trinité = Gauloise (a lista: "Gauloise (Trinité)"; a página de 1982: "La Gauloise [Trinite]"); a La Gauloise
  de Basse-Terre (Guadalupe) é outro clube;
- RC Rivière-Pilote = Racing Club (Rivière-Pilote) = RCR Pilote = Rivière-Pilote = RC Riv.-Pilote = "CS Rivière-Pilote" (2007/08,
  num jogo); o Racing Club de Fort-de-France (1949 a 1952/53, "Racing Club Fort-de-France") é outro: Racing Club (Martinica);
- RC Saint-Joseph = RCS Joseph = RC St-Joseph = Saint-Joseph = St Joseph; o Golden Lion (Saint-Joseph) = Golden Lion FC é outro
  clube da mesma cidade (a lista separa os dois);
- CS Case-Pilote = Case-Pilote = CSC Pilote = C.S. Case Pilote = "US Case Pilote" (2000/01, num jogo);
- Rapid Club Lorrain = RC Lorrain = Lorrain = "Lorraine" (2001/02) = Rapid Club (1949 e 1949/50, Groupe Nord; a página de
  1965/66: "RC (Rapid Club) Lorrain promoted");
- Essor-Préchotain (Le Prêcheur) = Essor (de 1956/57 em diante; a página de 1956/57: "Essor Préchotain"); o Essor de 1924 a
  1932, campeão do Championnat de la Commune, é "Essor (Le Robert)" na página de 1924 e fica à parte: Essor (Le Robert);
- Excelsior (Martinica) = Excelsior (Fort-de-France na lista e nos anos 1940; Schoelcher nos anos 2010);
- Etoile de Basse-Pointe = Etoile = AS Etoile (Basse-Pointe) (de 1976/77 em diante); o Etoile de 1996/97 é o de Guadalupe;
- Réal Tartane (Trinité) = AC Real Tartane = Real Tartane = Réal de Tartane; RC Arlésien (Les Anses-d'Arlet) = RC Arlesian =
  Arlesien; o Anses d'Arlet FC (2008/09, fusão do RC Arlésien com o AS Gallochat) fica à parte;
- Santana (Martinica) (Sainte-Anne) = Santana Club = Santana FC; Renaissance (Martinica) (Sainte-Anne; a nota da RSSSF de que o
  Sainte-Anne Cap 110 seria o novo nome não entra: o Cap 110 só aparece na copa);
- US Diamantinoise = Diamantinoise = "US Diamantinois", "US Diamantoise", "US Diamantonoise" (erros de digitação); Réveil
  Sportif (Gros-Morne) = Réveil-Sportif = "Reveil Sportiv"; Club Péléen (Morne-Rouge) = Peléen; Espoir de Sainte-Luce =
  Espoir = Espoirs; SC Lamentinois = SC Lamentin; AC Vert-Pré = AS Vert-Pré = Vert-Pré; UJ Monnérot = Union des Jeunes
  Monnérot (Robert); US Ducos = US Ducos Durivage = Ducos Durivage = Ducos; Stade Spiritain (Saint-Esprit) = Stade
  Spiritaine = St. Spiritaine = Spiritain = "Stade Soiritain"; Golden Lion = Golden Lion FC;
- separados por falta de fonte que os ligue: JA Trénelle (1987/88 a 1992/93) e CO Trénelle (2019/20 em diante); FR Durivage
  (1992/93) e US Ducos; US Robert e UJ Monnérot (os dois de Le Robert);
- homônimo de clube do banco (ou de Guadalupe, a glp-1) leva o país: Golden Star, Eclair, Excelsior, Racing Club, Santana,
  New Club, New Star, Olympique, Renaissance e Avenir (Martinica);
- 1996/97 (a liga das Antilhas, martinguad97): os 6 clubes de Guadalupe entram como adversários, país GLP, com o nome que a
  coleta da glp-1 usa: Arsenal (Guadalupe) = "Asenal", Racing Club (Guadalupe) = Racing, Red Star (Guadalupe), Etoile de
  Morne-à-l'Eau = Etoile, Siroco = Sirocco, CS Bouillante = Bouillante.

REGRAS: (regex sobre a chave do nome, nome de exibição, primeiro ano, último ano), a primeira que casa vale.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "comum-concacaf"))
from rsssf_concacaf import chave  # noqa: E402

_N = lambda c=None: (c, c, "MTQ")   # noqa: E731
_G = lambda c=None: (c, c, "GLP")   # noqa: E731
_P = " (Martinica)"
CLUBES: dict[str, tuple[str | None, str | None, str]] = {
    "Club Franciscain": _N("Le François"), "Club Colonial": _N("Fort-de-France"), "Golden Star" + _P: _N("Fort-de-France"),
    "Good Luck": _N("Fort-de-France"), "Intrépide": _N("Fort-de-France"), "Aigle Sportif": _N("Fort-de-France"),
    "Aiglon du Lamentin": _N("Le Lamentin"), "La Gauloise de Trinité": _N("Trinité"), "Stade Spiritain": _N("Saint-Esprit"),
    "Samaritaine": _N("Sainte-Marie"), "Assaut": _N("Saint-Pierre"), "US Robert": _N("Le Robert"),
    "CS Case-Pilote": _N("Case-Pilote"), "Eclair" + _P: _N("Rivière-Salée"), "Olympique" + _P: _N("Le Marin"),
    "Excelsior" + _P: _N("Schoelcher"), "Renouveau": _N(), "Renaissance" + _P: _N("Sainte-Anne"),
    "Essor-Préchotain": _N("Le Prêcheur"), "Essor (Le Robert)": _N("Le Robert"), "Racing Club" + _P: _N("Fort-de-France"),
    "RC Rivière-Pilote": _N("Rivière-Pilote"), "RC Saint-Joseph": _N("Saint-Joseph"), "Golden Lion": _N("Saint-Joseph"),
    "CS Vauclinois": _N("Le Vauclin"), "Club Péléen": _N("Morne-Rouge"), "US Marinoise": _N("Le Marin"),
    "Rapid Club Lorrain": _N("Le Lorrain"), "Santana" + _P: _N("Sainte-Anne"), "Réal Tartane": _N("Trinité"),
    "RC Arlésien": _N("Les Anses-d'Arlet"), "Anses d'Arlet FC": _N("Les Anses-d'Arlet"), "New Club" + _P: _N("Petit-Bourg"),
    "New Star" + _P: _N("Ducos"), "Etoile de Basse-Pointe": _N("Basse-Pointe"), "Réveil Sportif": _N("Gros-Morne"),
    "Emulation": _N("Schoelcher"), "US Diamantinoise": _N("Le Diamant"), "Silver Star": _N("Ajoupa-Bouillon"),
    "Gri-Gri": _N("Rivière-Pilote"), "Inter de Sainte-Anne": _N("Sainte-Anne"), "JS Eucalyptus": _N(),
    "CS Bélimois": _N("Le Lamentin"), "AS Morne-des-Esses": _N("Sainte-Marie"), "CO Trénelle": _N("Fort-de-France"),
    "JA Trénelle": _N("Fort-de-France"), "UJ Monnérot": _N("Le Robert"), "US Riveraine": _N(), "AC Vert-Pré": _N(),
    "US Ducos": _N("Ducos"), "FR Durivage": _N(), "Stade Franciscain": _N("Le François"), "CAST": _N("Fort-de-France"),
    "Entente Sportive": _N(), "Avenir" + _P: _N(), "SC Lamentinois": _N("Le Lamentin"), "FC Schoelcher": _N("Schoelcher"),
    "Etendard": _N(), "Espoir de Sainte-Luce": _N("Sainte-Luce"),
    # Guadalupe (1996/97, a liga das Antilhas; os nomes da glp-1)
    "Arsenal (Guadalupe)": _G("Petit-Bourg"), "Racing Club (Guadalupe)": _G("Basse-Terre"),
    "Red Star (Guadalupe)": _G("Baie-Mahault"), "Etoile de Morne-à-l'Eau": _G("Morne-à-l'Eau"), "Siroco": _G("Les Abymes"),
    "CS Bouillante": _G("Bouillante"),
}

REGRAS: list[tuple[str, str, int, int]] = [
    # Guadalupe, só na liga das Antilhas de 1996/97
    (r"a?r?senal", "Arsenal (Guadalupe)", 1996, 1996), (r"racing", "Racing Club (Guadalupe)", 1996, 1996),
    (r"red star", "Red Star (Guadalupe)", 1996, 1996), (r"etoile", "Etoile de Morne-à-l'Eau", 1996, 1996),
    (r"sir+oc+o", "Siroco", 1996, 1996), (r"(cs )?bouillante", "CS Bouillante", 1996, 1996),
    (r"(club|cl|c) ?fran[cs]is?cain|franciscain|club francisain", "Club Franciscain", 1900, 2100),
    (r"stade franciscain", "Stade Franciscain", 1900, 2100),
    (r"club c(i)?ol(o)?n(i)?al", "Club Colonial", 1900, 2100),
    (r"golden star", "Golden Star" + _P, 1900, 2100), (r"good ?luck", "Good Luck", 1900, 2100),
    (r"intrepide", "Intrépide", 1900, 2100), (r"aigle sportif", "Aigle Sportif", 1900, 2100),
    (r"(l |l)?aiglons?( du lamentin| le lamartin| lamentin)?", "Aiglon du Lamentin", 1900, 2100),
    (r"(la )?gauloise( trinite)?", "La Gauloise de Trinité", 1900, 2100),
    (r"(stade |st )?s[op]iritaine?( saint esprit| st esprit)?", "Stade Spiritain", 1900, 2100),
    (r"samaritaine?( sainte marie)?", "Samaritaine", 1900, 2100),
    (r"assaut( saint pierre| st pierre| sainte marie)?", "Assaut", 1900, 2100),
    (r"(us )?robert( le robert)?", "US Robert", 1900, 2100),
    (r"((cs|c s|us) )?case ?pilote|csc pilote|cs case pilote( case pilote)?", "CS Case-Pilote", 1900, 2100),
    (r"eclair( riviere salee?)?", "Eclair" + _P, 1900, 2100),
    (r"olympi(que|c)( marin)?", "Olympique" + _P, 1900, 2100),
    (r"excelsior( schoelcher)?", "Excelsior" + _P, 1900, 2100), (r"renouveau", "Renouveau", 1900, 2100),
    (r"renaissance", "Renaissance" + _P, 1900, 2100),
    (r"essor", "Essor (Le Robert)", 1900, 1945), (r"essor( |-)?(prechotain)?( precheur)?", "Essor-Préchotain", 1946, 2100),
    (r"racing club riviere pilote", "RC Rivière-Pilote", 1900, 2100),   # a lista: "Racing Club (Rivière-Pilote)"
    (r"racing club( fort de france)?", "Racing Club" + _P, 1900, 1960),
    (r"racing club", "RC Rivière-Pilote", 1961, 2100),
    (r"((rc|cs) )?riv(iere)?( |-)?pilote( riviere pilote)?|rcr pilote|pilote|rc riv pilote", "RC Rivière-Pilote", 1900, 2100),
    (r"(rc |rcs )?(saint|st) ?joseph|rcs joseph", "RC Saint-Joseph", 1900, 2100),
    (r"golden lion( fc)?( saint joseph)?", "Golden Lion", 1900, 2100),
    (r"(cs )?vauclin(a?)ois( vauclin)?", "CS Vauclinois", 1900, 2100),
    (r"(club )?peleen( morne rouge)?", "Club Péléen", 1900, 2100),
    (r"us marinoise( le marin| marin)?", "US Marinoise", 1900, 2100),
    (r"(rc|rapid club)( lorrain)?( le lorrain)?|lorraine?", "Rapid Club Lorrain", 1900, 2100),
    (r"santana( club| fc)?( ste anne)?", "Santana" + _P, 1900, 2100),
    (r"(ac )?real (de )?tartane( trinite)?", "Réal Tartane", 1900, 2100),
    (r"(rc )?arles(i|e)[ae]n( les anses darloet)?", "RC Arlésien", 1900, 2100),
    (r"anses darlet( fc)?", "Anses d'Arlet FC", 1900, 2100),
    (r"new ?club( petit bourg)?", "New Club" + _P, 1900, 2100), (r"new star( ducos)?", "New Star" + _P, 1900, 2100),
    (r"(as )?etoile( basse pointe)?", "Etoile de Basse-Pointe", 1900, 2100),
    (r"reveil ?sporti(f|v)( gros morne)?", "Réveil Sportif", 1900, 2100),
    (r"emulation( schoelcher)?", "Emulation", 1900, 2100),
    (r"(us )?diama(n|t)[a-z]*", "US Diamantinoise", 1900, 2100),
    (r"silver star( ajoupa bouillo)?", "Silver Star", 1900, 2100), (r"gri ?gri( riviere pilote)?", "Gri-Gri", 1900, 2100),
    (r"inter de sainte anne", "Inter de Sainte-Anne", 1900, 2100),
    (r"(js )?eucalyptus( eucalypte)?", "JS Eucalyptus", 1900, 2100),
    (r"cs belimois( lamentin)?", "CS Bélimois", 1900, 2100), (r"as morne des esses", "AS Morne-des-Esses", 1900, 2100),
    (r"co trenelle( fort de france)?", "CO Trénelle", 1900, 2100), (r"ja trenelle", "JA Trénelle", 1900, 2100),
    (r"(uj|union des jeunes) monnerot( robert)?", "UJ Monnérot", 1900, 2100),
    (r"us riveraine", "US Riveraine", 1900, 2100), (r"(ac |as )?vert pre", "AC Vert-Pré", 1900, 2100),
    (r"(us )?ducos( |-)?(durivage)?", "US Ducos", 1900, 2100), (r"fr durivage", "FR Durivage", 1900, 2100),
    (r"cast", "CAST", 1900, 2100), (r"entente( sportive)?", "Entente Sportive", 1900, 2100),
    (r"avenir", "Avenir" + _P, 1900, 2100), (r"sc lamentin(ois)?", "SC Lamentinois", 1900, 2100),
    (r"fc schoelcher", "FC Schoelcher", 1900, 2100), (r"etendard", "Etendard", 1900, 2100),
    (r"espoirs?( sainte luce)?", "Espoir de Sainte-Luce", 1900, 2100),
]

_LIXO = re.compile(r"\s*\([^)]*\)?|\[\[|\]\]|^-\.")   # cidade entre parênteses; "-." de clube sem posição na tabela


def _regra(k: str, ano: int) -> str | None:
    for rx, exib, a0, a1 in REGRAS:
        if a0 <= ano <= a1 and re.fullmatch(f"(?:{rx})", k):
            return exib
    return None


def clube(nome: str, ano: int, cidade: str | None = None) -> str | None:
    """Nome de exibição do clube para a grafia `nome` numa edição de `ano` (None: não reconhecido)."""
    return _regra(chave(nome.strip()), ano) or _regra(chave(_LIXO.sub("", nome.strip())), ano)


assert all(e in CLUBES for _, e, _, _ in REGRAS), [e for _, e, _, _ in REGRAS if e not in CLUBES]
