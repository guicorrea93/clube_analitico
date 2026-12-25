"""Identidade dos clubes da 1ª divisão de Turks e Caicos: cada grafia -> nome de exibição único no mundo.

Regras (docs/agentes-internacionais-COMECE-AQUI.md, seção 4), decididas em 22/12/2026 com a lista de campeões da RSSSF
(tablest/turkscaicoschamp.html, em data/coleta/tca-1/rsssf/: a contagem de títulos diz quem inclui quem) e as notas das
páginas das temporadas (troca de nome, fusão, cidade). Todos os clubes são de Providenciales (ilhas Caicos), menos o Grand
Turk United (Cockburn Town, ilha Grand Turk):
- Academy Eagles = AFC Academy (2008/09 a 2014) = Academy (2014/15 a 2017) = Academy Jaguars (2018 a 2019/20: "the senior
  side of Academy were renamed Academy Jaguars") = Academy Eagles (de 2021/22 em diante), como a lista ("8 Academy Eagles
  (includes AFC Academy, Academy Jaguars)"); o time júnior que estreou em 2018 com o nome Academy Eagles ("their junior
  side, new entrants Academy Eagles") e jogou junto com o Jaguars em 2018, 2019 e 2019/20 é outro clube, "Academy Eagles
  (2018)"; o Academy Falcons (2019/20) e o AFC National (2009/10 e 2010/11) também são outros clubes (D-226, opção B, 24/12:
  fica como está; o nome do ogol "Academy Eagles" fica só no Academy Eagles, não no júnior: TCA1-001);
- PWC Athletic = KPMG United FC (2002 a 2005/06; a lista: "PWC Athletic (includes KPMG United FC)"; "KPMS United" é erro de
  digitação de 2002/03);
- SWA Sharks FC = Sharks FC = Sharks (SWA = Simon Wood Associates, o patrocinador: a nota de 2010/11);
- Provopool FC = ProvoPool Celtic (2003/04 a 2005/06; "Celtic" sozinho nas páginas) = ProvoPool FC; em 2009/10 se fundiu com
  o OHS Express ("Provopool merged with OHS Express into Provopool"): o OHS Express (2008/09) fica à parte;
- Teachers FC = Pedagogue FC ("Pedagogue FC renamed Teachers FC", 2013); o Teachers Young Strikers ("Teachers YS",
  2024/25 em diante) é outro clube;
- Trailblazers FC = Mango Reef Trailblazers (2014/15, a fusão com o Flamingo, com os jogos anulados: "MR Trailblazers");
  o Flamingo de 2019 em diante fica como "Flamingo FC" (o Flamingo de 2014/15 só aparece em jogos não disputados);
- Caribbean All Stars FC ("C. All Stars"), Tropic All Stars (1999) e Provo Haitian Stars FC (2006/07) ficam separados: a
  lista conta o título de cada um à parte e só diz que o Tropic e o Caribbean "may have been the same club";
- Masters (2000) e RMC Master Hammer FC (2002/03) ficam separados (nenhuma fonte liga os dois);
- Provo FC (1999 a 2002), Provopool FC e Provo United SC (2024/25) são clubes diferentes;
- Fleches Rapides de North-Side (1999); Catholic Church FC ("Cath Church", "Cat Church"); Pogue Mahone ("Pogoe Mahone" na
  tabela de 2001); Police FC (2001 a 2003/04);
- homônimo de clube do banco leva o país: Police FC (Turks e Caicos).

REGRAS: (regex sobre a chave do nome, nome de exibição, primeiro ano, último ano), a primeira que casa vale.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "comum-concacaf"))
from rsssf_concacaf import chave  # noqa: E402

_N = lambda c=None: (c, c, "TCA")   # noqa: E731
_P = " (Turks e Caicos)"
_PROVO = "Providenciales"
CLUBES: dict[str, tuple[str | None, str | None, str]] = {
    "Tropic All Stars": _N(_PROVO), "Fleches Rapides": _N(_PROVO), "Provo FC": _N(_PROVO), "Caicos Heat": _N(_PROVO),
    "Masters": _N(_PROVO), "Beaches FC": _N(_PROVO), "Sans Complex": _N(_PROVO), "Projetech": _N(_PROVO),
    "Coxco": _N(_PROVO), "Allegro": _N(_PROVO), "Team TCIFA": _N(_PROVO), "Atlas FC": _N(_PROVO), "Pogue Mahone": _N(_PROVO),
    "Police FC" + _P: _N(_PROVO), "SWA Sharks FC": _N(_PROVO), "Johnston": _N(_PROVO), "BWIC": _N(_PROVO),
    "PWC Athletic": _N(_PROVO), "Catholic Church FC": _N(_PROVO), "Parrot Cay FC": _N(_PROVO), "Barefoot FC": _N(_PROVO),
    "Caribbean All Stars FC": _N(_PROVO), "RMC Master Hammer FC": _N(_PROVO), "Provopool FC": _N(_PROVO),
    "Cost Right FC": _N(_PROVO), "Provo Haitian Stars FC": _N(_PROVO), "Caribbean Concrete": _N(_PROVO), "Digi FC": _N(_PROVO),
    "OHS Express": _N(_PROVO), "Academy Eagles": _N(_PROVO), "AFC National": _N(_PROVO), "Cheshire Hall": _N(_PROVO),
    "Teachers FC": _N(_PROVO), "HAB FC": _N(_PROVO), "Rozo FC": _N(_PROVO), "Trailblazers FC": _N(_PROVO),
    "Flamingo FC": _N(_PROVO), "Full Physic FC": _N(_PROVO), "Grand Turk United FC": _N("Cockburn Town"),
    "Small World United FC": _N(_PROVO), "Academy Eagles (2018)": _N(_PROVO), "Academy Falcons": _N(_PROVO),
    "Blue Hills FC": _N(_PROVO), "Provo United SC": _N(_PROVO), "Teachers Young Strikers": _N(_PROVO),
}

REGRAS: list[tuple[str, str, int, int]] = [
    (r"tropic all ?stars", "Tropic All Stars", 1990, 2100),
    (r"fleches? rapides?( de north ?side)?", "Fleches Rapides", 1990, 2100),
    (r"caicos heat( fc)?", "Caicos Heat", 1990, 2100),
    (r"provo( fc)?", "Provo FC", 1990, 2002),
    (r"masters( fc)?", "Masters", 1990, 2100),
    (r"beaches( fc| strikers)?", "Beaches FC", 1990, 2100),
    (r"sans complex", "Sans Complex", 1990, 2100),
    (r"projetech( cosmos)?", "Projetech", 1990, 2100), (r"coxco", "Coxco", 1990, 2100), (r"allegro( fc)?", "Allegro", 1990, 2100),
    (r"team tcifa", "Team TCIFA", 1990, 2100), (r"atlas( fc)?", "Atlas FC", 1990, 2100),
    (r"pog(u|o)e mahone", "Pogue Mahone", 1990, 2100), (r"(rtci )?police( fc)?", "Police FC" + _P, 1990, 2100),
    (r"(swa )?sharks( fc)?", "SWA Sharks FC", 1990, 2100), (r"johnston", "Johnston", 1990, 2100), (r"bwic", "BWIC", 1990, 2100),
    (r"(kpm(g|s))( united)?( fc)?|pwc( athletic)?", "PWC Athletic", 1990, 2100),
    (r"cat(h|holic)? church( fc)?", "Catholic Church FC", 1990, 2100), (r"parrot cay( fc)?", "Parrot Cay FC", 1990, 2100),
    (r"barefoot( fc)?", "Barefoot FC", 1990, 2100),
    (r"(c|caribbean) all ?stars( fc)?", "Caribbean All Stars FC", 1990, 2100),
    (r"(rmc )?master hammer( fc)?", "RMC Master Hammer FC", 1990, 2100),
    (r"provo ?pool( celtic| fc)?|celtics?", "Provopool FC", 1990, 2100),
    (r"cost right( fc)?", "Cost Right FC", 1990, 2100), (r"provo haitian stars( fc)?", "Provo Haitian Stars FC", 1990, 2100),
    (r"caribbean concrete", "Caribbean Concrete", 1990, 2100), (r"digi( fc)?", "Digi FC", 1990, 2100),
    (r"ohs express", "OHS Express", 1990, 2100), (r"afc national", "AFC National", 1990, 2100),
    (r"academy eagles", "Academy Eagles (2018)", 2018, 2019),
    (r"academy falcons", "Academy Falcons", 1990, 2100),
    (r"(afc )?academy( jaguars| eagles)?", "Academy Eagles", 1990, 2100),
    (r"cheshire hall( fc)?", "Cheshire Hall", 1990, 2100),
    (r"teachers (ys|young strikers)", "Teachers Young Strikers", 1990, 2100),
    (r"(teachers|pedagogue)( fc)?", "Teachers FC", 1990, 2100), (r"hab( fc)?", "HAB FC", 1990, 2100),
    (r"rozo( fc)?", "Rozo FC", 1990, 2100),
    (r"((mr|mango reef) )?trailblazers( fc)?", "Trailblazers FC", 1990, 2100),
    (r"flamingo( fc)?", "Flamingo FC", 1990, 2100), (r"full physic( fc)?", "Full Physic FC", 1990, 2100),
    (r"grand turk united( fc)?", "Grand Turk United FC", 1990, 2100),
    (r"small world (united|utd)( fc)?", "Small World United FC", 1990, 2100),
    (r"blue hills( fc)?", "Blue Hills FC", 1990, 2100), (r"provo united( sc)?", "Provo United SC", 1990, 2100),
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
