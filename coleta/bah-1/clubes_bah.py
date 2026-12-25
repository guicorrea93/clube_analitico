"""Identidade dos clubes da 1ª divisão das Bahamas: cada grafia -> nome de exibição único no mundo.

Regras (docs/agentes-internacionais-COMECE-AQUI.md, seção 4), decididas em 22/12/2026 com a lista de campeões da RSSSF
(tablesb/bahamachamp.html, em data/coleta/bah-1/rsssf/) e as notas das páginas das temporadas. Os nomes de patrocinador saem
("IM" = Insurance Management, "Cole Albury", "Mosley Burnside", "Beck's", "JS Johnson", "Britam", "Gunite Pool"...):
- Bears FC = IM Bears FC = Beck's Bears = Cole Albury (Insurance) Bears = Mosley Burnside Bears = Tropigas (a lista: "their
  original name of Tropigas, under which they were founded in the mid-1960s, was changed to Beck's Bears");
- United FC = JS Johnson United = Britam United = Nick's Body Shop (a lista: "Britam United now apparently known as United
  FC; they were earlier known as Nick's Body Shop"; a fonte das páginas de 1991/92 e 1992/93, com os títulos do JS Johnson
  United, é a história do United FC: unitedfootballclub.teamsnapsites.com/history); "United FC Orange" (2020) é ele;
- Freeport RFC = Pub on the Mall Red Dogs = Freeport FC (a lista: "played as Pub on the Mall Red Dogs"; antes Cambridge,
  Campari, Paint Fair Corona e Stella Athletic, nomes que não aparecem nas edições daqui);
- University of the Bahamas FC = College of the Bahamas FC = COB = Univ. of the Bahamas Mingoes = UB Mingoes (2017/18:
  "College of the Bahamas FC were renamed University of the Bahamas FC");
- Lyford Cay FC = Lyford Cay Dragons = Westside SC-Renegades FC = Renegades (2017/18: "Lyford Cay FC were renamed Westside
  SC-Renegades FC"; a lista: "Lyford Cay FC (now Westside SC-Renegades FC)"); em 2013/14 "Lyford Cay" sozinho é o Lyford Cay
  Warriors (edicoes.py, nomes da edição), a reserva ("Lyford Cay (aka Lyford Cay Warriors) the reserve team"), que jogou junto;
- Western Warriors SC = Western Warriors SC Titans = Western Warriors Titans = WW Titans (2018/19: "Titans are the first side
  of Western Warriors"; 2024/25: "renamed Western Warriors Titans"); a reserva Western Warriors Gladiators é outro clube;
- Baha Juniors FC = Baha Juniors FC Blue (2018/19: "Blue are the first side of Baha Juniors"); o Baha Juniors Yellow é outro;
- Inter Nassau FC U-17 = Seventeen FC (2023/24: "Seventeen FC were renamed Inter Nassau FC U-17"); o Inter Nassau BLS é outro;
- Breezes Eagles = Breezes FC; Future Stars = Future Stars FC; Abacom United (Marsh Harbour, em Abaco; jogava a liga de Grand
  Bahama);
- separados por falta de fonte que os ligue: Caledonia FC (2008/09) e os Caledonia Celtic/Thistle/United da NPFL (fora daqui;
  o "Caledonia Celtic" do ogol de 2008/09 é só o nome do ogol do Caledonia FC, com os mesmos 12 jogos: BAH1-002);
  Super Stars FC (Nassau) e os Superstars de Grand Bahama; Future Titans FC (2020) e Future Stars; IM Cubs (2014/15) e Bears;
- homônimo de clube do banco leva o país: Boca FC (Bahamas), Future Stars (Bahamas; o de Antígua e Barbuda já está no banco) e
  University of the West Indies (Bahamas; o de Barbados está na brb-1, 22/12/2026).

REGRAS: (regex sobre a chave do nome, nome de exibição, primeiro ano, último ano), a primeira que casa vale.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "comum-concacaf"))
from rsssf_concacaf import chave  # noqa: E402

_N = lambda c="Nassau": (c, c, "BAH")   # noqa: E731
_P = " (Bahamas)"
CLUBES: dict[str, tuple[str | None, str | None, str]] = {
    "Bears FC": _N(), "United FC": _N(), "Freeport RFC": _N("Freeport"), "Cavalier FC": _N(),
    "Abacom United": _N("Marsh Harbour"), "Foto Factory Snappers": _N("Freeport"), "Caledonia FC": _N(), "Sharks FC": _N(),
    "Baha Juniors FC": _N(), "Dynamos FC": _N(), "FC Nassau": _N(), "Lyford Cay FC": _N(),
    "University of the Bahamas FC": _N(), "VBS FC": _N(), "Boca FC" + _P: _N(), "Super Stars FC": _N(), "BahaMar": _N(),
    "Future Stars" + _P: _N(), "Lyford Cay Warriors": _N(), "Breezes Eagles": _N(), "IM Cubs": _N(),
    "University of the West Indies" + _P: _N(), "Western Warriors SC": _N(), "Kickers FC": _N(), "Baha Juniors Yellow": _N(),
    "Western Warriors Gladiators": _N(), "Bahamas First Stars": _N(), "Future Titans FC": _N(), "Inter Nassau FC U-17": _N(),
    "Inter Nassau FC BLS": _N(),
}

REGRAS: list[tuple[str, str, int, int]] = [
    (r"((im|beck s|cole albury( insurance| instrance)?|mosley burnside|nuca) )?bears( fc)?|tropigas", "Bears FC", 1950, 2100),
    (r"(j ?s johnson|britam|jsj)( united| u)?|johnson( u| united)?|united( fc)?( orange)?|nick s body shop", "United FC", 1950, 2100),
    (r"freeport (r ?f ?c|fc|rugby fc)|pub on the mall( red dogs)?", "Freeport RFC", 1950, 2100),
    (r"cavalier( fc| construction)?", "Cavalier FC", 1950, 2100),
    (r"abacom( united)?( fc)?", "Abacom United", 1950, 2100),
    (r"foto factory( snappers)?", "Foto Factory Snappers", 1950, 2100),
    # o "Caledonia Celtic" do ogol de 2008/09 (edição 6301) é o Caledonia FC: os 12 jogos com as mesmas datas, adversários e
    # placares (revisão de 24/12, BAH1-002); só nesse ano, para não juntar o Caledonia Celtic da NPFL
    (r"caledonia celtic", "Caledonia FC", 2008, 2009),
    (r"caledonia( fc)?", "Caledonia FC", 1950, 2100),
    (r"(gunite pool )?sharks( fc)?", "Sharks FC", 1950, 2100),
    (r"baha (juniors|jrs)( fc)?( blue| bl)?|bj blue", "Baha Juniors FC", 1950, 2100),
    (r"baha (juniors|jrs)( fc)? (yellow|ye)|bj yellow", "Baha Juniors Yellow", 1950, 2100),
    (r"dynamos?( fc)?", "Dynamos FC", 1950, 2100),
    (r"(fc )?nassau( fc)?", "FC Nassau", 1950, 2100),
    (r"lyford cay( fc)?( dragons)?|lc dragons|(westside sc ?-? ?)?renegades( fc)?|westside sc renegades( fc)?", "Lyford Cay FC", 1950, 2100),
    (r"lyford cay warriors", "Lyford Cay Warriors", 1950, 2100),
    (r"cob( fc)?|college of the bahamas( fc)?|(univ |university )of the bahamas( fc| mingoes)?|ub( mingoes)?|mingoes",
     "University of the Bahamas FC", 1950, 2100),
    (r"vbs( fc)?|vandyke bethel.*", "VBS FC", 1950, 2100),
    (r"boca( fc)?", "Boca FC" + _P, 1950, 2100),
    (r"super ?stars( fc)?", "Super Stars FC", 1950, 2100),
    (r"baha ?mar", "BahaMar", 1950, 2100),
    (r"future stars( fc)?", "Future Stars" + _P, 1950, 2100),
    (r"breezes( eagles)?( fc)?", "Breezes Eagles", 1950, 2100),
    (r"im cubs|cubs", "IM Cubs", 1950, 2100),
    (r"(university of the west indies|uwi)( fc)?", "University of the West Indies" + _P, 1950, 2100),
    (r"(western warriors|west ?n warriors|w warriors|ww)( sc)?( titans)?|titans", "Western Warriors SC", 1950, 2100),
    (r"(western warriors( sc)? |ww )?gladiators( 14)?", "Western Warriors Gladiators", 1950, 2100),
    (r"kickers( fc)?", "Kickers FC", 1950, 2100),
    (r"bahamas first stars|first stars", "Bahamas First Stars", 1950, 2100),
    (r"future titans( fc)?", "Future Titans FC", 1950, 2100),
    (r"(inter( nassau)?( fc)? )?u ?-? ?17|seventeen( fc)?", "Inter Nassau FC U-17", 1950, 2100),
    (r"(inter( nassau)?( fc)? )?bls", "Inter Nassau FC BLS", 1950, 2100),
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
