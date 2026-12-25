"""Identidade dos clubes da 1ª divisão de São Cristóvão e Névis: cada grafia -> nome de exibição único no mundo.

Regras (docs/agentes-internacionais-COMECE-AQUI.md, seção 4), decididas em 16/12/2026 com a lista de campeões da RSSSF
(tabless/stkittschamp.html, em data/coleta/skn-1/rsssf/) e as tabelas das páginas de temporada (o nome completo de cada ano):
- o mesmo clube com outro nome: Superstars (Champsville) = Village Superstars ("Village Superstars were originally called
  Superstars", nota da lista; "Village Cokes" na fase final de 2001/02, o patrocinador); New Town = Newtown = Newtown United;
  Hotspurs = Garden Hotspurs; Rockets (Cayon) = Cayon Rockets = Cayon FC (as tabelas de 2006/07 a 2017/18 dizem "Cayon FC" e
  nunca têm os dois no mesmo ano; a lista dá os títulos de 2015/16 e 2016/17 ao Cayon Rockets); St Pauls = St. Paul's
  United = St. Pauls United Strikers FC; St Peters = Elco St Peters = St. Peters Strikers FC (2007/08, o único St. Peter's do
  ano); Trinity Strikers = Strikers FC (National Bank Strikers, 2002/03 e 2003/04, sem o outro no mesmo ano) = St. Thomas
  Trinity Strikers = St. Thomas/Trinity Strikers = St. Thomas Trinity United FC (2017/18); Challengers United = KFC
  Trinity/Challengers United (o St. Thomas/Trinity Strikers joga nos mesmos anos); Conaree United = Conaree FC; Mantab United =
  Mantab FC (Tabernacle); WAHS = Washington Archibald High School; CCC Bath United = Bath United (Névis); Patriots FC (Lodge) =
  Lodge Patriots; Parsons FC = Parsons United; Old Road United FC = Old Road FC; CFBC = Clarence Fitzroy Bryant College;
- SPD United (2012/13 a 2016/17) = Saddlers United (2017/18 em diante): um clube só, "Saddlers United", com "SPD United"
  como nome de época (D-210 A, 24/12/2026: "[*] SPD United were renamed Saddlers United", stkitts2018; mesmo cadastro na
  SKNFA, team id 144); a origem é a fusão de 2010 ("SPD = Saddler Parsons and Dieppe Bay", stkitts2011);
- separados (sem fonte de continuidade): Old Road United (2000/01, 2004/05) e United Old Road Jets (2016/17); Saddlers FC
  (2000/01) e Saddlers United (não há prova que ligue os dois por cima da fusão de 2010); Parsons United e Saddlers United;
- 1978 (stkitts78): Del Monte Rovers = Rovers FC; Sun Island Chelsea = Chelsea; Electrofab Soho = Soho (clube novo, de
  Sandy Point);
- homônimo de clube do banco leva o país: Rovers FC, Manchester United, Blackpool, Santos, Benfica e Chelsea (São Cristóvão e
  Névis).

REGRAS: (regex sobre a chave do nome, nome de exibição, primeiro ano, último ano), a primeira que casa vale.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "comum-concacaf"))
from rsssf_concacaf import chave  # noqa: E402

BT = ("Basseterre", "Saint George Basseterre")
_N = lambda c, p: (c, p, "SKN")   # noqa: E731
_P = " (São Cristóvão e Névis)"
CLUBES: dict[str, tuple[str, str, str]] = {
    # 1951/52 a 1978 (a lista e a tabela de 1976)
    "Rovers FC" + _P: _N(*BT), "Manchester United" + _P: _N(*BT), "Blackpool" + _P: _N(*BT), "Santos" + _P: _N(*BT),
    "Rivals": _N(*BT), "Benfica" + _P: _N(*BT), "Chelsea" + _P: _N(*BT), "Nationals": _N(*BT),
    # 1978: Electrofab Soho, campeão da liga de Sandy Point ("Electrofab Soho (Sandy Point league champions)", stkitts78)
    "Soho": _N("Sandy Point Town", "Saint Anne Sandy Point"),
    # clubes da liga
    "Village Superstars": _N("Champsville", "Saint George Basseterre"), "Newtown United": _N(*BT), "Garden Hotspurs": _N(*BT),
    "St. Paul's United": _N(*BT), "Cayon Rockets": _N("Cayon", "Saint Mary Cayon"),
    "St. Peter's": _N("St. Peter's", "Saint Peter Basseterre"), "St. Thomas Trinity Strikers": _N(None, "Trinity Palmetto Point"),
    "Challengers United": _N(None, None), "Conaree": _N("Conaree", "Saint George Basseterre"),
    "Mantab": _N("Tabernacle", "Christ Church Nichola Town"), "Washington Archibald High School": _N(*BT),
    "Bath United": _N("Bath", "Saint John Figtree"), "Lodge Patriots": _N("Lodge", "Saint Mary Cayon"),
    "Parsons United": _N("Parsons", "Saint John Capisterre"), "Saddlers FC": _N("Saddlers", "Saint Paul Capisterre"),
    "Saddlers United": _N("Saddlers", "Saint Paul Capisterre"), "Old Road United": _N("Old Road", "Saint Thomas Middle Island"),
    "United Old Road Jets": _N("Old Road", "Saint Thomas Middle Island"), "Rivers of Living Water": _N(None, None),
    "Sandy Point": _N("Sandy Point Town", "Saint Anne Sandy Point"), "Security Forces United": _N(*BT),
    "Trafalgar Southstars": _N(*BT), "Dieppe Bay Eagles": _N("Dieppe Bay Town", "Saint John Capisterre"),
    "Togetherheads": _N("Ottley's", "Saint Mary Cayon"), "Buckleys United": _N("Buckleys", "Saint George Basseterre"),
    "Mansion FC": _N("Mansion", "Christ Church Nichola Town"), "Blackburns": _N(*BT), "Clarence Fitzroy Bryant College": _N(*BT),
}

REGRAS: list[tuple[str, str, int, int]] = [
    (r"(del monte )?rovers( fc)?", "Rovers FC" + _P, 1950, 1980), (r"manchester united", "Manchester United" + _P, 1950, 1980),
    (r"blackpool", "Blackpool" + _P, 1950, 1980), (r"santos", "Santos" + _P, 1950, 1980), (r"rivals", "Rivals", 1950, 1980),
    (r"benfica", "Benfica" + _P, 1950, 1980), (r"(sun island )?chelsea", "Chelsea" + _P, 1950, 1980),
    (r"(electrofab )?soho", "Soho", 1950, 1980), (r"nationals", "Nationals", 1950, 1980),
    (r"(village |villa )?superstars( fc)?|village (cokes|s)", "Village Superstars", 1970, 2100),
    (r"new ?town( united| u| fc)?( fc)?|newton united", "Newtown United", 1970, 2100),
    (r"(garden )?hotspurs( fc)?", "Garden Hotspurs", 1970, 2100),
    (r"st ?paul ?s( united)?( strikers)?( fc)?( u)?", "St. Paul's United", 1990, 2100),
    (r"(cayon )?rockets( fc)?|cayon( fc)?", "Cayon Rockets", 1990, 2100),
    (r"(elco )?st ?peter ?s( strikers)?( fc)?", "St. Peter's", 1990, 2100),
    (r"(st ?thomas )?(trinity )?strikers( fc)?|(national bank )?strikers|st ?thomas( trinity)?( strikers| united)?( fc)?",
     "St. Thomas Trinity Strikers", 1990, 2100),
    (r"(kfc )?(trinity )?challengers (united|utd)( fc)?", "Challengers United", 2000, 2100),
    (r"conaree( united| fc)?( fc)?", "Conaree", 2000, 2100), (r"mantab( united| fc)?( fc)?", "Mantab", 2000, 2100),
    (r"wahs|washington archibald high school( fc)?", "Washington Archibald High School", 2000, 2100),
    (r"(ccc )?bath united", "Bath United", 2000, 2100), (r"(lodge )?patriots( fc)?", "Lodge Patriots", 2000, 2100),
    (r"parsons( united| fc)?( fc)?", "Parsons United", 2000, 2100), (r"spd united( fc)?", "Saddlers United", 2010, 2100),
    (r"s?addlers united( fc)?", "Saddlers United", 2010, 2100), (r"saddlers( fc)?", "Saddlers FC", 1990, 2009),
    (r"united old road jets", "United Old Road Jets", 2015, 2100), (r"old road( united)?( fc)?", "Old Road United", 1990, 2014),
    (r"rivers of living waters?", "Rivers of Living Water", 2000, 2100), (r"sandy point( fc)?", "Sandy Point", 2000, 2100),
    (r"security forces united", "Security Forces United", 2000, 2100), (r"trafalgar south ?stars", "Trafalgar Southstars", 2000, 2100),
    (r"dieppe bay eagles( fc)?", "Dieppe Bay Eagles", 2000, 2100), (r"togetherheads( fc)?", "Togetherheads", 1990, 2100),
    (r"buckleys united( fc)?", "Buckleys United", 1990, 2100), (r"mansion( fc)?", "Mansion FC", 1990, 2100),
    (r"blackburns( fc)?", "Blackburns", 1970, 2100), (r"cfbc|clarence fitzroy bryant college", "Clarence Fitzroy Bryant College", 2000, 2100),
]

_LIXO = re.compile(r"\s*\([^)]*\)?|\[\[|\]\]")   # cidade entre parênteses: "Newtown United FC (Basseterre)"


def _regra(k: str, ano: int) -> str | None:
    for rx, exib, a0, a1 in REGRAS:
        if a0 <= ano <= a1 and re.fullmatch(f"(?:{rx})", k):
            return exib
    return None


def clube(nome: str, ano: int, cidade: str | None = None) -> str | None:
    """Nome de exibição do clube para a grafia `nome` numa edição de `ano` (None: não reconhecido)."""
    return _regra(chave(_LIXO.sub("", nome.strip())), ano)


assert all(e in CLUBES for _, e, _, _ in REGRAS), [e for _, e, _, _ in REGRAS if e not in CLUBES]
