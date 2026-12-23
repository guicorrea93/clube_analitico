"""Identidade dos clubes da 1ª divisão de Bonaire: cada grafia -> nome de exibição único no mundo.

Regras (docs/agentes-internacionais-COMECE-AQUI.md, seção 4), decididas em 23/12/2026 com a lista de campeões da RSSSF
(tablesb/bonairechamp.html, em data/coleta/bon-1/rsssf/: "Number of Championships" dá o nome e o bairro de cada campeão) e
as tabelas das páginas, que trazem o nome completo e o bairro ("SV Real (Rincon)", "SV Uruguay (Antriòl Pabou)"):
- Real Rincon (Rincon) = Real (Rincon) = SV Real = Real Rincón;
- Estrellas (Nort Saliña, Kralendijk) = SV Estrellas = Estrellas (Noord di Saliña) = Estrellas (Nort Saliña Kunuku Bieu);
- Atlétiko Tera Corá = ATC = A.T.C. = Atlétiko (Tera Corá) = Atlétiko Tera Kòrá = SV Atlético (Tera Kòrá) ("aka ATC" nas
  tabelas);
- Atlétiko Flamingo (Nikiboko) = Atlético Flamingo = SV Atlético Flamingo: clube novo em 2008 (a nedant08: "two new clubs
  (Arriba Perú and Atlétiko Flamingo di Nikiboko)"); o Flamingo (Nikiboko) dos anos 60 a 80 fica à parte, Flamingo (Bonaire),
  por falta de fonte que os ligue;
- Juventus, Uruguay e Vitesse (Antriol, Kralendijk) = SV Juventus, SV Uruguay, SV Vitesse; Vespo (Rincon) = SV Vespo; Arriba
  Perú = ASCD Arriba Perú; Young Boys = SV Young Boys;
- clubes só dos anos antigos: S.U.N.T. (Nikiboko/Tera Corà, 1967/68 a 1977), Teach United (1973), Deportivo (o campeão de
  1960/61);
- homônimo de clube do banco ou de outra liga leva o país: Juventus (Itália e outros), Vitesse (Holanda), Uruguay
  (Suriname), Young Boys (Suíça), Independiente (Argentina e outros), Deportivo e Flamingo.

REGRAS: (regex sobre a chave do nome, nome de exibição, primeiro ano, último ano), a primeira que casa vale.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "comum-concacaf"))
from rsssf_concacaf import chave  # noqa: E402

_N = lambda c=None: (c, c, "BOE")   # noqa: E731
_P = " (Bonaire)"
CLUBES: dict[str, tuple[str | None, str | None, str]] = {
    "Real Rincon": _N("Rincon"), "Estrellas": _N("Kralendijk"), "Juventus" + _P: _N("Kralendijk"),
    "Vitesse" + _P: _N("Kralendijk"), "Uruguay" + _P: _N("Kralendijk"), "Vespo": _N("Rincon"),
    "Atlétiko Tera Corá": _N("Kralendijk"), "Atlétiko Flamingo": _N("Kralendijk"), "Flamingo" + _P: _N("Kralendijk"),
    "Arriba Perú": _N("Kralendijk"), "Young Boys" + _P: _N(), "Independiente" + _P: _N(), "S.U.N.T.": _N("Kralendijk"),
    "Teach United": _N(), "Deportivo" + _P: _N(),
}

REGRAS: list[tuple[str, str, int, int]] = [
    (r"(sv )?real( rinc[oó]n)?( rincon)?", "Real Rincon", 1900, 2100),
    (r"(sv )?estrellas?", "Estrellas", 1900, 2100),
    (r"(sv )?juventus", "Juventus" + _P, 1900, 2100),
    (r"(sv )?vitesse", "Vitesse" + _P, 1900, 2100),
    (r"(sv )?uruguay", "Uruguay" + _P, 1900, 2100),
    (r"(sv )?vespo", "Vespo", 1900, 2100),
    (r"(sv )?atletic?k?o flamingo", "Atlétiko Flamingo", 1900, 2100),
    (r"flamingo", "Flamingo" + _P, 1900, 2007),
    (r"flamingo", "Atlétiko Flamingo", 2008, 2100),
    (r"a ?t ?c|(sv )?atletic?k?o( tera (cora|kora))?", "Atlétiko Tera Corá", 1900, 2100),
    (r"(ascd )?arriba peru", "Arriba Perú", 1900, 2100),
    (r"(sv )?young boys", "Young Boys" + _P, 1900, 2100),
    (r"(sv )?independiente( bonaire)?", "Independiente" + _P, 1900, 2100),
    (r"s ?u ?n ?t", "S.U.N.T.", 1900, 2100),
    (r"teach united", "Teach United", 1900, 2100),
    (r"deportivo", "Deportivo" + _P, 1900, 2100),
]

_LIXO = re.compile(r"\s*\([^)]*\)?|\[\[|\]\]|^-\.")   # bairro ou dúvida entre parênteses; "-." de clube sem posição na tabela


def _regra(k: str, ano: int) -> str | None:
    for rx, exib, a0, a1 in REGRAS:
        if a0 <= ano <= a1 and re.fullmatch(f"(?:{rx})", k):
            return exib
    return None


def clube(nome: str, ano: int, cidade: str | None = None) -> str | None:
    """Nome de exibição do clube para a grafia `nome` numa edição de `ano` (None: não reconhecido)."""
    return _regra(chave(_LIXO.sub("", nome.strip())), ano)


assert all(e in CLUBES for _, e, _, _ in REGRAS), [e for _, e, _, _ in REGRAS if e not in CLUBES]
