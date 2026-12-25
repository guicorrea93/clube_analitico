"""Identidade dos clubes da 1ª divisão de Guadalupe: cada grafia -> nome de exibição único no mundo.

Regras (docs/agentes-internacionais-COMECE-AQUI.md, seção 4), decididas em 23/12/2026 com a lista de campeões da RSSSF
(tablesg/guadchamp.html, em data/coleta/glp-1/rsssf/: o nome e a cidade de cada campeão) e as tabelas das páginas de 1999/00
em diante, que trazem a cidade ("Etoile (Morne-à-l'Eau)", "CSM (Moule)"):
- CS Moulien (Le Moule) = CSM = CS Moule = Moule = Le Moule; é outro clube que o AS Le Moule (2024/25; "AS Moulienne" no
  ogol, com os 26 jogos dele em 2024/25: revisão de 24/12, GLP1-006), o Dynamo (Le Moule) e o AS Nénuphars (Le Moule);
- Juventus (Guadalupe) = ASG Juventus = Juventus de Sainte-Anne; é outro clube que o Juventa (Abymes) e o Intrépide
  (Sainte-Anne);
- Etoile de Morne-à-l'Eau = Etoile = "Etoile Morne" e "Etoile Mome" (2000/01, erro de digitação); é outro que o Zénith e o
  Olympic Morne-à-l'Eau, da mesma cidade, e o Etoile du Carmel (Basse-Terre);
- Solidarité Scolaire = Solidarite Sc. = Scolaire: de Pointe-à-Pitre na lista e até 1999/00, de Baie-Mahault de 2005/06
  em diante (o mesmo clube, que mudou de cidade; fica a cidade de agora);
- Red Star (Guadalupe) = Red-Star: de Pointe-à-Pitre na lista e em 1999/00, 2000/01, 2015/16 e 2016/17, de Baie-Mahault nas
  outras páginas (o mesmo clube; fica Baie-Mahault, a das páginas mais recentes);
- em Baie-Mahault: USBM = US Baie-Mahault = US Baie-Mahaultienne (nota [*5] da lista); SC Baie-Mahault = Sporting Club B/M
  (2020/21 a 2022/23: "SC Baie-Mahault" nas tabelas e "Sporting Club B/M" nos jogos do mesmo ano, o mesmo clube);
- JS Capesterre (Capesterre-de-Marie-Galante, campeão de 1983/84) = JSC; é outro que o CS Capesterrien (Capesterre-Belle-
  Eau) = CSC;
- Amical Club (Grand-Bourg de Marie-Galante) = Amical; é outro que o CA Marquisat (Capesterre-Belle-Eau) = Club Amical
  Marquisat = C.A. Marquisat = CAM;
- Olympic Marie-Galante (Olympic MG) e Olympic Morne-à-l'Eau (Olympic MAL, Olympique) são clubes diferentes;
- Phare du Canal (Petit-Canal) = Phare = "Phare du Cana", "Phare de Canal"; Siroco (Abymes) = Sirocco = "Siroco (Gosier)"
  (2000/01, presumido o mesmo); AS Redoutable = Redoutable = Redoubtable; JS Vieux-Habitants = JSVH; USR (Sainte-Rose) = US
  Ste.-Rose = US Rosienne (2000/01: "Union Sportive Rosienne", presumido o mesmo) = "USR Sainte-Rose" (ogol, 2017/18 a
  2021/22; GLP1-006); US Ansoise (Anse-Bertrand; a lista
  escreve "Anse-Betrand") = Ansoise; AS Gosier = Gosier = "US Gosier" (2000/01, presumido o mesmo); AS Dragon (Guadalupe,
  Gosier) = Dragon; Evolucas (Lamentin; Petit-Bourg de 2009/10 em diante) = "Evoculas" (erro de digitação); Jeunesse
  Evolution (Abymes) = Evolution = Jeunesse (2002/03); AO Gourbeyrienne = Gourbeyrienne; USC Bananier = USCB; Stade
  Lamentinois = Stade Lamentinoise; Frégate (Deshaies) = La Frégate; AJSS (Les Saintes) = A.J.S.S.; Arsenal (Guadalupe,
  Petit-Bourg) = Arsenal Club = "Arsenal (Grand-Bois)" (1999/00) = "Asenal" (1996/97, erro de digitação); Racing Club
  (Guadalupe, Basse-Terre) = Racing = "Rcaing Club" (1999/00, erro de digitação); La Gauloise de Basse-Terre = Gauloise;
- separados por falta de fonte que os ligue: AJCS (Terre-de-Haut, 2000/01) e o AJSS (Les Saintes); o "Sporting" de 1987/88
  e o SC Baie-Mahault;
- homônimo de clube do banco leva o país: Racing Club, Red Star, Arsenal, Juventus, Zénith e AS Dragon (Guadalupe); o Etoile
  e La Gauloise levam a cidade, como o nome oficial ("Etoile de Morne-à-l'Eau", "La Gauloise de Basse-Terre"), porque a
  Martinica também tem um Etoile e um La Gauloise (Trinité);
- 1996/97 (liga conjunta das Antilhas): os 6 clubes da Martinica entram como adversários, país MTQ, com o nome da página
  (Club Franciscain, Aiglon du Lamentin, Rapid Club Lorrain, RC Rivière-Pilote, US Robert e CS Vauclinois, com os nomes da mtq-1; "Lorrain", "Pilote", "Robert" e "Vauclinois"
  na 2ª metade da página); o agente da mtq-1 acerta os nomes entre as duas ligas.

REGRAS: (regex sobre a chave do nome, nome de exibição, primeiro ano, último ano), a primeira que casa vale.
- homônimo com o país: Intrépide (Guadalupe), de Sainte-Anne (o Intrépide da Martinica, de Fort-de-France, é outro clube).
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "comum-concacaf"))
from rsssf_concacaf import chave  # noqa: E402

_N = lambda c=None: (c, c, "GLP")   # noqa: E731
_M = lambda c=None: (c, c, "MTQ")   # noqa: E731
_P = " (Guadalupe)"
CLUBES: dict[str, tuple[str | None, str | None, str]] = {
    "CS Moulien": _N("Le Moule"), "Racing Club" + _P: _N("Basse-Terre"), "AS Redoutable": _N("Pointe-à-Pitre"),
    "Cygne Noir": _N("Basse-Terre"), "Red Star" + _P: _N("Baie-Mahault"), "Arsenal" + _P: _N("Petit-Bourg"),
    "CS Capesterrien": _N("Capesterre-Belle-Eau"), "Juventus" + _P: _N("Sainte-Anne"),
    "La Gauloise de Basse-Terre": _N("Basse-Terre"), "Etoile de Morne-à-l'Eau": _N("Morne-à-l'Eau"),
    "Zénith" + _P: _N("Morne-à-l'Eau"), "JS Capesterre": _N("Capesterre-de-Marie-Galante"), "US Ansoise": _N("Anse-Bertrand"),
    "Solidarité Scolaire": _N("Baie-Mahault"), "Phare du Canal": _N("Petit-Canal"), "AS Gosier": _N("Gosier"),
    "JS Vieux-Habitants": _N("Vieux-Habitants"), "Evolucas": _N("Lamentin"), "AJSS": _N("Terre-de-Haut"),
    "USR": _N("Sainte-Rose"), "Amical Club": _N("Grand-Bourg"), "Siroco": _N("Les Abymes"),
    "Stade Lamentinois": _N("Lamentin"), "AS Dragon" + _P: _N("Gosier"), "Frégate": _N("Deshaies"),
    "Intrépide (Guadalupe)": _N("Sainte-Anne"), "Fumerolles": _N("Saint-Claude"), "Jeunesse Evolution": _N("Les Abymes"),
    "Olympic Morne-à-l'Eau": _N("Morne-à-l'Eau"), "Olympic Marie-Galante": _N(), "Rapid Club": _N("Petit-Canal"),
    "Camaz 89": _N("Capesterre-Belle-Eau"), "CA Marquisat": _N("Capesterre-Belle-Eau"),
    "Etoile du Carmel": _N("Basse-Terre"), "SC Baie-Mahault": _N("Baie-Mahault"), "US Baie-Mahault": _N("Baie-Mahault"),
    "UNAR": _N("Les Abymes"), "AO Gourbeyrienne": _N("Gourbeyre"), "CERFA": _N("Les Abymes"), "Dynamo": _N("Le Moule"),
    "Club Sport de Saint-François": _N("Saint-François"), "USC Bananier": _N("Capesterre-Belle-Eau"),
    "AS Le Moule": _N("Le Moule"), "US Cambrefort": _N("Capesterre-Belle-Eau"), "CS Bouillante": _N("Bouillante"),
    "AS Nénuphars": _N("Le Moule"), "AJCS": _N("Terre-de-Haut"), "AZ 83": _N(), "Indomptable": _N(),
    "Sporting" + _P: _N(), "AC Saint-Robert": _N("Basse-Terre"), "Jeunesse de Trois-Rivières": _N("Trois-Rivières"),
    # Martinica (1996/97, a liga conjunta das Antilhas)
    "Club Franciscain": _M("Le François"), "Aiglon du Lamentin": _M("Le Lamentin"), "Rapid Club Lorrain": _M("Le Lorrain"),
    "RC Rivière-Pilote": _M("Rivière-Pilote"), "US Robert": _M("Le Robert"), "CS Vauclinois": _M("Le Vauclin"),
}

REGRAS: list[tuple[str, str, int, int]] = [
    (r"(cs ?m|cs moul(e|ien)|(le )?moule)", "CS Moulien", 1900, 2100),
    (r"(rcaing|racing)( club)?", "Racing Club" + _P, 1900, 2100),
    (r"(as )?redou(b)?table", "AS Redoutable", 1900, 2100), (r"cygne noir", "Cygne Noir", 1900, 2100),
    (r"red ?star", "Red Star" + _P, 1900, 2100), (r"a?(r)?senal( club)?", "Arsenal" + _P, 1900, 2100),
    (r"(cs capesterrien|csc)", "CS Capesterrien", 1900, 2100), (r"(asg )?juventus( de sainte anne)?", "Juventus" + _P, 1900, 2100),
    (r"(la )?gauloise", "La Gauloise de Basse-Terre", 1900, 2100),
    (r"etoile( mo(rn|m)e)?( de morne a leau)?", "Etoile de Morne-à-l'Eau", 1900, 2100),
    (r"zenith", "Zénith" + _P, 1900, 2100), (r"js capesterre|jsc", "JS Capesterre", 1900, 2100),
    (r"(us )?ansoise", "US Ansoise", 1900, 2100), (r"solidarite( sc| scolaire)?|scolaire", "Solidarité Scolaire", 1900, 2100),
    (r"phare( d[ue] (c|cana|canal))?", "Phare du Canal", 1900, 2100), (r"(as |us )?gosier", "AS Gosier", 1900, 2100),
    (r"jsvh|js vieux habitants", "JS Vieux-Habitants", 1900, 2100), (r"evo(lucas|culas)", "Evolucas", 1900, 2100),
    (r"a ?j ?s ?s", "AJSS", 1900, 2100), (r"usr( sainte rose)?|us ste rose|us rosienne", "USR", 1900, 2100),
    (r"amical( club)?", "Amical Club", 1900, 2100), (r"sir+oc+o", "Siroco", 1900, 2100),
    (r"stade l(amentinoise?)?", "Stade Lamentinois", 1900, 2100), (r"(a?as )?dragon", "AS Dragon" + _P, 1900, 2100),
    (r"(la )?fregate", "Frégate", 1900, 2100), (r"intrepide( ste a)?", "Intrépide (Guadalupe)", 1900, 2100),
    (r"fumerolles", "Fumerolles", 1900, 2100), (r"(jeunesse )?evolution|jeunesse", "Jeunesse Evolution", 1900, 2100),
    (r"olympi(c|que)( mal| morne a leau)?", "Olympic Morne-à-l'Eau", 1900, 2100),
    (r"olympic mg", "Olympic Marie-Galante", 1900, 2100), (r"rapid( club)?", "Rapid Club", 1900, 2100),
    (r"camaz 89", "Camaz 89", 1900, 2100), (r"(c ?a|club amical) marquisat|cam", "CA Marquisat", 1900, 2100),
    (r"etoile du carmel", "Etoile du Carmel", 1900, 2100),
    (r"sc baie mahault|sporting club b ?m", "SC Baie-Mahault", 1900, 2100),
    (r"usbm|us baie mahault", "US Baie-Mahault", 1900, 2100), (r"unar", "UNAR", 1900, 2100),
    (r"(ao )?gourbeyrienne", "AO Gourbeyrienne", 1900, 2100), (r"cerfa", "CERFA", 1900, 2100),
    (r"dynamo", "Dynamo", 1900, 2100), (r"club sport( de saint francois)?", "Club Sport de Saint-François", 1900, 2100),
    (r"usc bananiers?|uscb", "USC Bananier", 1900, 2100), (r"as le moule|as moulienne", "AS Le Moule", 1900, 2100),
    (r"us cambrefort", "US Cambrefort", 1900, 2100), (r"(cs )?bouillante", "CS Bouillante", 1900, 2100),
    (r"(as )?nenuphars", "AS Nénuphars", 1900, 2100), (r"ajcs", "AJCS", 1900, 2100), (r"az (83|eighty three)", "AZ 83", 1900, 2100),
    (r"indomptable", "Indomptable", 1900, 2100), (r"sporting", "Sporting" + _P, 1900, 2100),
    (r"ac saint robert", "AC Saint-Robert", 1900, 2100), (r"jeunesse de trois rivieres", "Jeunesse de Trois-Rivières", 1900, 2100),
    # Martinica
    (r"club franciscain", "Club Franciscain", 1900, 2100), (r"aiglon( du lamentin)?", "Aiglon du Lamentin", 1900, 2100),
    (r"(rc |rapid club )?lorrain", "Rapid Club Lorrain", 1900, 2100), (r"(rcr )?pilote", "RC Rivière-Pilote", 1900, 2100),
    (r"(us )?robert", "US Robert", 1900, 2100), (r"(cs )?vauclinois", "CS Vauclinois", 1900, 2100),
]

_LIXO = re.compile(r"\s*\([^)]*\)?|\[\[|\]\]|^-\.")   # cidade entre parênteses; "-." de clube sem posição na tabela


def _regra(k: str, ano: int) -> str | None:
    for rx, exib, a0, a1 in REGRAS:
        if a0 <= ano <= a1 and re.fullmatch(f"(?:{rx})", k):
            return exib
    return None


def clube(nome: str, ano: int, cidade: str | None = None) -> str | None:
    """Nome de exibição do clube para a grafia `nome` numa edição de `ano` (None: não reconhecido)."""
    return _regra(chave(_LIXO.sub("", nome.strip())), ano)


assert all(e in CLUBES for _, e, _, _ in REGRAS), [e for _, e, _, _ in REGRAS if e not in CLUBES]
