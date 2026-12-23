"""Identidade dos clubes da 1ª divisão de Anguila: cada grafia -> nome de exibição único no mundo.

Regras (docs/agentes-internacionais-COMECE-AQUI.md, seção 4), decididas em 22/12/2026 com a lista de campeões da RSSSF
(tablesa/anguillachamp.html, em data/coleta/aia-1/rsssf/) e as notas das páginas das temporadas (anguillaAA.html e
anguillaAAAA.html). Os nomes de patrocinador saem ("Coca Cola", "Sunset", "Sunset Homes"):
- Spartans International (The Valley; campeão em 1997/98 e 2004) = Coca Cola Spartans International (1998/99) = Spartan
  International (2005/06) = Spartan FC = Spartans FC (2006/07 a 2010/11) = Spartans International FC; e A.L.H.C.S. Spartans (o
  time da escola Albena Lake-Hodge Comprehensive School, "ALHCS = Albena Lake-Hodge Comprehensive School") são dois clubes:
  jogam juntos em 1998/99 a 2001/02, 2006/07, 2007/08 e 2008/09;
- ALHCS Spartans = A.LH.C.S. Spartans = A.L.H.C.S. FC = ALHCS FC = ALCHS Spartans (erro de digitação) = ALHCS Spartan FC
  (2012/13 a 2016/17) = ALHCS Spartans Int'l FC (de 2017/18 em diante: a linha da tabela toma o lugar do ALHCS Spartan FC; a
  página não diz se houve fusão com o Spartans International, que não aparece depois de 2011/12, e por isso fica a
  continuação do ALHCS, sem ligar ao campeão de 1997/98 e 2004); de 2012/13 em diante "Spartans", "Spartan Int'l",
  "Spartans Int'l" e "Spartan International" sozinhos (jogos de 2019, 2021 a 2026) são ele;
- Attackers (The Valley-North) = Sunset Attackers = Sunset Homes Attackers FC = Attackers FC (patrocínio);
- Enforcers = Police FC = Police (2017/18: "Police FC were renamed Enforcers FC"; "Police Enforcers" num jogo da copa);
- Uprising = Up Rising; Roaring Lions (Stoney Ground; "Stony Ground" em 2006/07); Kicks United = Kicks U.; Caribbean All
  Stars = Caribbean Allstars; Jam Boyz = Jam Boys(?) (2006/07: "probably Jam Boyz"); Strikers FC = FC Strikers = Strikers;
- times de pouco tempo, sem ligação conhecida: Dolphins e J.T. Stars (1998/99), Full Monty (2005/06 e 2006/07), Cool
  Runnings FC (2004), AFA Development Team (2020), West End Predators, Eagle Claw, East Enders;
- homônimo de clube do banco leva o país: Attackers (Anguila) (há um Attackers em Antígua e Barbuda).

REGRAS: (regex sobre a chave do nome, nome de exibição, primeiro ano, último ano), a primeira que casa vale.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "comum-concacaf"))
from rsssf_concacaf import chave  # noqa: E402

_N = lambda c=None: (c, c, "AIA")   # noqa: E731
_P = " (Anguila)"
CLUBES: dict[str, tuple[str | None, str | None, str]] = {
    "Spartans International": _N("The Valley"), "ALHCS Spartans": _N("The Valley"), "Attackers" + _P: _N("The Valley"),
    "Roaring Lions": _N("Stoney Ground"), "Kicks United": _N("The Valley"), "Doc's United": _N("George Hill"),
    "Salsa Ballers": _N("George Hill"), "Diamond FC": _N(), "Enforcers": _N(), "Uprising": _N(), "Lymers": _N(),
    "West End Predators": _N(), "Eagle Claw": _N(), "East Enders": _N(), "AFA Development Team": _N(), "Dolphins": _N(),
    "Caribbean All Stars": _N(), "J.T. Stars": _N("The Valley"), "Jam Boyz": _N(), "Full Monty": _N("Sandy Ground"),
    "Cool Runnings": _N(), "Strikers FC": _N(),
}

_ALHCS = r"(a ?l ?h ?c ?s|alchs|a lh c s)( spartans?)?( intl| international)?( fc)?"
REGRAS: list[tuple[str, str, int, int]] = [
    (_ALHCS, "ALHCS Spartans", 1950, 2100),
    # de 2012/13 em diante só há um Spartans: o ALHCS
    (r"(coca cola )?spartans?( intl| international)?( fc)?", "ALHCS Spartans", 2012, 2100),
    (r"(coca cola )?spartans?( intl| international)?( fc)?", "Spartans International", 1950, 2011),
    (r"(sunset (homes )?)?attackers( fc)?", "Attackers" + _P, 1950, 2100),
    (r"roaring lions( fc)?", "Roaring Lions", 1950, 2100),
    (r"kicks (u|utd|united)( fc)?", "Kicks United", 1950, 2100),
    (r"docs united( fc)?", "Doc's United", 1950, 2100),
    (r"salsa( ballers)?( fc)?", "Salsa Ballers", 1950, 2100),
    (r"diamond( fc)?", "Diamond FC", 1950, 2100),
    (r"(police )?enforcers( fc)?|police( fc)?", "Enforcers", 1950, 2100),
    (r"up ?rising( fc)?", "Uprising", 1950, 2100),
    (r"lymers( fc)?", "Lymers", 1950, 2100),
    (r"west end( predators)?( fc)?", "West End Predators", 1950, 2100),
    (r"eagle claw( fc)?", "Eagle Claw", 1950, 2100),
    (r"east enders( fc)?", "East Enders", 1950, 2100),
    (r"afa development team", "AFA Development Team", 1950, 2100),
    (r"dolphins( fc)?", "Dolphins", 1950, 2100),
    (r"caribbean all ?stars", "Caribbean All Stars", 1950, 2100),
    (r"j t stars", "J.T. Stars", 1950, 2100),
    (r"jam boy(z|s)", "Jam Boyz", 1950, 2100),
    (r"full monty", "Full Monty", 1950, 2100),
    (r"cool runnings( fc)?", "Cool Runnings", 1950, 2100),
    (r"(fc )?strikers( fc)?", "Strikers FC", 1950, 2100),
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
