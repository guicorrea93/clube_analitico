"""Identidade dos clubes da 1ª divisão das Ilhas Virgens Britânicas: cada grafia -> nome de exibição único no mundo.

Regras (docs/agentes-internacionais-COMECE-AQUI.md, seção 4), decididas em 22/12/2026 com a lista de campeões da RSSSF
(tablesb/brmaagdchamp.html, em data/coleta/vgb-1/rsssf/) e as páginas das temporadas (as tabelas dão o nome completo, os
jogos o curto). A ilha vai na cidade e na região (Tortola ou Virgin Gorda, como a lista e as notas "[from Tortola]" de 2009/10
e 2010/11):
- Islanders FC (Tortola) = Islanders;
- Sugar Boys FC (Virgin Gorda) = Sugar Boys = Sugar Boyz;
- St Lucian Stars (Virgin Gorda) = Lucian Stars (2010/11 em diante);
- Wolues FC (Road Town, Tortola) = Wolues (assim mesmo, com "u", em todas as páginas). A página de 2009/10 e a tabela de
  2010/11 dizem "[from Tortola]", a lista diz "Wolues (Virgin Gorda)"; a Wikipédia en (Wolues FC: "club based in Road Town")
  desempata: Tortola, duas fontes contra uma (revisão de 24/12, VGB1-001). Pode ser o antigo VP Wolves / Virgin Programmers
  Wolves da liga de Tortola, mas nenhuma fonte liga os dois;
- VG Ballstars (Virgin Gorda) = Virgin Gorda Ballstars = Ballstars = Ballstarz = Ball Stars = Ball Starz = VG Ball Stars;
- Virgin Gorda United = VG United (campeão de 2024/25: "VG United (Virgin Gorda)" na lista);
- Panthers FC (Tortola) = Panthers = HBA Panthers = Police Panthers (a lista: "HBA Panthers", campeão de Tortola);
- One Love United (Virgin Gorda) = One Love United FC = One Love;
- Haitian Stars = Haitians Stars; Rebels FC = Rebels; FC Sea Argo = Sea Argo; Positive FC = Positive (no ogol de 2022/23,
  edição 184127, "Rhe Vibe CT105": os 19 jogos com os mesmos adversários e placares, 17 nas mesmas datas e 2 com o ano trocado
  no ogol; revisão de 24/12, VGB1-002); Avengers FC = Avengers;
  East End Eagles = East End; Old Madrid (Tortola); One Caribbean; Hairoun Stars (Virgin Gorda; só 2009/10);
- homônimo de clube do banco leva o país: Haitian Stars (Ilhas Virgens Britânicas; há outro nas Ilhas Virgens Americanas,
  vir-1, 22/12/2026); Lion Heart (Ilhas Virgens Britânicas) (o Lion Heart do banco é de Samoa
  Americana).

REGRAS: (regex sobre a chave do nome, nome de exibição, primeiro ano, último ano), a primeira que casa vale.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "comum-concacaf"))
from rsssf_concacaf import chave  # noqa: E402

_T = ("Tortola", "Tortola", "VGB")
_V = ("Virgin Gorda", "Virgin Gorda", "VGB")
_N = (None, None, "VGB")
_P = " (Ilhas Virgens Britânicas)"
CLUBES: dict[str, tuple[str | None, str | None, str]] = {
    "Islanders FC": _T, "Sugar Boys FC": _V, "St Lucian Stars": _V, "Wolues FC": ("Road Town", "Tortola", "VGB"), "VG Ballstars": _V,
    "Virgin Gorda United": _V, "Panthers FC": _T, "One Love United": _V, "Hairoun Stars": _V, "Old Madrid": _T,
    "Haitian Stars" + _P: _N, "Rebels FC": _N, "East End Eagles": _T, "FC Sea Argo": _N, "One Caribbean": _N,
    "Lion Heart" + _P: _T, "Positive FC": _N, "Avengers FC": _N,
}

REGRAS: list[tuple[str, str, int, int]] = [
    (r"islanders( fc)?", "Islanders FC", 1950, 2100),
    (r"sugar boy(s|z)( fc)?", "Sugar Boys FC", 1950, 2100),
    (r"(st |saint )?lucian stars", "St Lucian Stars", 1950, 2100),
    (r"wolues( fc)?", "Wolues FC", 1950, 2100),
    (r"(vg |virgin gorda )?ball ?star(s|z)", "VG Ballstars", 1950, 2100),
    (r"(virgin gorda|vg) united", "Virgin Gorda United", 1950, 2100),
    (r"(hba |police )?panthers( fc)?", "Panthers FC", 1950, 2100),
    (r"one love( united)?( fc)?", "One Love United", 1950, 2100),
    (r"hairoun stars", "Hairoun Stars", 1950, 2100),
    (r"old madrid", "Old Madrid", 1950, 2100),
    (r"haitians? stars", "Haitian Stars" + _P, 1950, 2100),
    (r"rebels( fc)?", "Rebels FC", 1950, 2100),
    (r"east end( eagles)?", "East End Eagles", 1950, 2100),
    (r"(fc )?sea argo", "FC Sea Argo", 1950, 2100),
    (r"one caribbean", "One Caribbean", 1950, 2100),
    (r"lion heart( fc)?", "Lion Heart" + _P, 1950, 2100),
    (r"positive( fc)?", "Positive FC", 1950, 2100),
    (r"rhe vibe( ct ?105)?", "Positive FC", 2022, 2023),   # o nome do ogol de 2022/23 (VGB1-002)
    (r"avengers( fc)?", "Avengers FC", 1950, 2100),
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
