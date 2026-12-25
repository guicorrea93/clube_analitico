"""Identidade dos clubes da 1ª divisão de Saint-Martin (lado francês de São Martinho): cada grafia -> nome de exibição único
no mundo.

Regras (docs/agentes-internacionais-COMECE-AQUI.md, seção 4), decididas em 23/12/2026 com a lista de campeões da RSSSF
(tabless/stmartinchamp.html, em data/coleta/smn-1/rsssf/), as páginas das temporadas (tabless/stmartinAA.html até 2008/09) e
a seção de Saint-Martin das páginas das Antilhas Francesas (tablesf/frantAAAA.html, de 2009/10 em diante); a lista de
participantes de 2005/06 (stmartin06) dá a cidade de cada clube:
- Saint-Louis Stars (Saint-Louis; 20 títulos) = St. Louis Stars = ASC St. Louis Stars = ASC Saint-Louis Stars = St-Louis Stars
  = St.-Louis Stars = St.-Louis (2018/19 e 2020/21) = ASC St-Louis = Saint-Louis ACSM (2024/25); não é o St. Louis Stars dos
  EUA (usa-1), daí o nome hifenizado;
- Junior Stars (Marigot; 17 títulos; "founded May 1965", a lista) = AS Junior Stars = Junior (2018/19: "formerly Junior Stars")
  = Juniors (1970, no grupo B, "withdrew": presumido o mesmo clube, que já existia e foi campeão em 1970/71; a página não diz);
- Orléans Attackers (Quartier d'Orléans; 8 títulos) = Orléans Attackers FC = Orleans Attackers = Attackers = FC Attackers =
  Attackers FC = Attackers SM (a lista separa "Attackers", 2001/02 e 2012/13, de "Orleans Attackers", 2004/05 a 2009/10, mas a
  própria página de 2005/06 chama de "Attackers" o campeão que a lista chama de "Orleans Attackers"); não é o Attackers de
  Antígua (atg-1) nem o de Anguila (aia-1);
- FC Concordia (Concordia, bairro de Marigot) = Concordia; o Concordia de 1970 (grupo A) é presumido o mesmo clube (a página
  não diz);
- FC Marigot (Marigot) = Marigot; em 2016/17 o clube teve dois times na liga, FC Marigot A (o campeão: fica FC Marigot) e
  FC Marigot B (o time B, à parte);
- Juventus de Saint-Martin (Marigot) = Juventus = Juventus de St-Martin = Juventus de St.-Martin = Juventus Saint-Martin;
- Sporting Club (Marigot; campeão de 2000/01) = Sporting-Club; não é o Sporting Club de Port of Spain (tri-1);
- Jah Rebels (Marigot); United Stars (Grand-Case) = United Star = United Stars de Grande-Case; Tigers (Marigot) = Tigers FC;
  Mixte Stars = Saint-Martin Mixte Stars = Mixtes Stars; FC Flamingo = Flamingo; Phoenicks (2020/21);
- 1970 (página de 17/06/1970, as tabelas dos dois grupos): Jeunesse, Panam, Red Star SS, La Flèche, Dynamo e Apollo Stars,
  sem ligação conhecida com os clubes de depois; o grupo B tinha dois clubes do lado holandês da ilha (Sint Maarten), o
  A.R.C. (Antillian Racing Club, fundado em abril de 1970, "continued to play in the league of Saint Martin until at least
  1973") e o Shell, os dois de Cul de Sac: ficam com o país SXM (a liga de Sint Maarten é a sxm-1, de outro agente);
- homônimo de clube do banco (ou de outra liga nova) leva o lugar: Sporting Club (Saint-Martin), Tigers (Saint-Martin) (há um
  Tigers FC nas Ilhas Cayman), Jeunesse (Saint-Martin), Dynamo (Saint-Martin), Shell (Sint Maarten), Panam (Saint-Martin)
  (o "Pan Am" de Aruba, aru-1, tem a mesma chave da D-35: SMN1-002, revisão de 24/12).

REGRAS: (regex sobre a chave do nome, nome de exibição, primeiro ano, último ano), a primeira que casa vale.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "comum-concacaf"))
from rsssf_concacaf import chave  # noqa: E402

_N = lambda c=None: (c, c, "SMN")   # noqa: E731
_H = lambda c=None: (c, c, "SXM")   # noqa: E731   Sint Maarten (lado holandês da ilha)
CLUBES: dict[str, tuple[str | None, str | None, str]] = {
    "Saint-Louis Stars": _N("Saint-Louis"), "Junior Stars": _N("Marigot"), "Orléans Attackers": _N("Quartier d'Orléans"),
    "FC Concordia": _N("Concordia"), "FC Marigot": _N("Marigot"), "FC Marigot B": _N("Marigot"),
    "Juventus de Saint-Martin": _N("Marigot"), "Sporting Club (Saint-Martin)": _N("Marigot"), "Jah Rebels": _N("Marigot"),
    "United Stars": _N("Grand-Case"), "Tigers (Saint-Martin)": _N("Marigot"), "Mixte Stars": _N(), "FC Flamingo": _N(),
    "Phoenicks": _N(),
    "Jeunesse (Saint-Martin)": _N(), "Panam (Saint-Martin)": _N(), "Red Star SS": _N(), "La Flèche": _N(), "Dynamo (Saint-Martin)": _N(),
    "Apollo Stars": _N(),
    "Antillian Racing Club": _H("Cul de Sac"), "Shell (Sint Maarten)": _H("Cul de Sac"),
}

REGRAS: list[tuple[str, str, int, int]] = [
    (r"(asc? )?(saint|st) ?louis( stars)?( acsm)?", "Saint-Louis Stars", 1950, 2100),
    (r"(as )?juniors?( stars)?", "Junior Stars", 1950, 2100),
    (r"(fc )?(orleans )?(attackers|attakers)( fc| sm)?", "Orléans Attackers", 1950, 2100),
    (r"(fc )?concordia", "FC Concordia", 1950, 2100),
    (r"(fc )?marigot b", "FC Marigot B", 1950, 2100),
    (r"(fc )?marigot( a)?", "FC Marigot", 1950, 2100),
    (r"juventus( de)?( saint| st)?( martin)?", "Juventus de Saint-Martin", 1950, 2100),
    (r"sporting( club)?", "Sporting Club (Saint-Martin)", 1950, 2100),
    (r"jah rebels", "Jah Rebels", 1950, 2100),
    (r"united stars?( de grande case)?", "United Stars", 1950, 2100),
    (r"tigers( fc)?", "Tigers (Saint-Martin)", 1950, 2100),
    (r"(saint martin )?mixtes? stars", "Mixte Stars", 1950, 2100),
    (r"(fc )?flamingo", "FC Flamingo", 1950, 2100),
    (r"phoenicks", "Phoenicks", 1950, 2100),
    (r"jeunesse", "Jeunesse (Saint-Martin)", 1950, 2100),
    (r"panam", "Panam (Saint-Martin)", 1950, 2100),
    (r"red star ss", "Red Star SS", 1950, 2100),
    (r"la fleche", "La Flèche", 1950, 2100),
    (r"dynamo", "Dynamo (Saint-Martin)", 1950, 2100),
    (r"apollo stars", "Apollo Stars", 1950, 2100),
    (r"a r c|antillian racing club", "Antillian Racing Club", 1950, 2100),
    (r"shell", "Shell (Sint Maarten)", 1950, 2100),
]

_LIXO = re.compile(r"\s*\([^)]*\)?|\[\[|\]\]|^-\.")   # cidade ou território entre parênteses; "-." de clube sem posição


def _regra(k: str, ano: int) -> str | None:
    for rx, exib, a0, a1 in REGRAS:
        if a0 <= ano <= a1 and re.fullmatch(f"(?:{rx})", k):
            return exib
    return None


def clube(nome: str, ano: int, cidade: str | None = None) -> str | None:
    """Nome de exibição do clube para a grafia `nome` numa edição de `ano` (None: não reconhecido)."""
    return _regra(chave(_LIXO.sub("", nome.strip())), ano)


assert all(e in CLUBES for _, e, _, _ in REGRAS), [e for _, e, _, _ in REGRAS if e not in CLUBES]
