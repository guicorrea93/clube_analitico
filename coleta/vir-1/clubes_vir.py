"""Identidade dos clubes da 1ª divisão das Ilhas Virgens Americanas: cada grafia -> nome de exibição único no mundo.

Regras (docs/agentes-internacionais-COMECE-AQUI.md, seção 4), decididas em 22/12/2026 com a lista de campeões da RSSSF
(tablesu/usamaagdchamp.html, em data/coleta/vir-1/rsssf/) e as páginas das temporadas (usamaagd*.html). A região é a ilha
(Saint Croix ou Saint Thomas); a cidade, quando a página dá ("Helenites SC (Groveplace)", "Rovers FC (Christiansted)"):
- como a lista conta: United We Stand = UWS = UWS Upsetters (SC) = United We Stand Upsetters SC = UWS SC (a lista: "UWS (United
  We Stand; includes UWS Upsetters)", 1 título e 3 vices: 2001/02, 2018/19 e 2022/23); o "UWS Gunners" de 2004 a 2007, que
  convive com o UWS Upsetters em 2006/07, não joga a fase nacional;
- Helenites = Hellenites = Helenites SC (Groveplace); Rovers = Rovers FC = Rovers SC (Christiansted); Unique = Unique FC = Unique
  and Tropical FC = Unique Tropical SC (Christiansted; o "Unique" de Saint Thomas dos anos 70 é outro e não joga a fase
  nacional); Skills = Skills FC = Consumer(s) Skills; Chelsea = Chelsea United SC; MI Roc Masters = M.I. Roc Masters = MIC Roc
  Masters = Roc Masters; Waitikubuli United = Waitukubuli Utd = TSG Kairi United (a página de 2001/02: "Waitikubuli were
  renamed TSG Kairi United around this time"; o nome Waitikubuli volta depois); Laraza = La Raza = LRVI FC (Laraza Virgin
  Islands, Charlotte Amalie); Positive Vibes = Pos. Vibes = "Positive Vives" (erro da página); CAPA = Champion Athletic
  Performance Academy (Christiansted, 2025);
- separados por falta de fonte que os ligue: Positive Vibes, Haitian Victory (2013/14 a 2015/16) e Positive Vibes Victory
  ("Pos. Vibes Victory", "Positive Vibes V.", 2016/17: pode ser a fusão dos dois, mas nenhuma página diz); Haitian Stars
  (campeão de 2001/02), Haitian Superstars (2007/08, só na liga de Saint Thomas) e Haitian Victory; New Vibes e Positive
  Vibes são clubes diferentes (os dois jogam a mesma liga e se enfrentam);
- homônimo de clube do banco leva o país: Haitian Stars (Ilhas Virgens Americanas; há outro nas Ilhas Virgens Britânicas,
  vgb-1, 22/12/2026); Rovers (Ilhas Virgens Americanas) (há o Rovers FC do México e o de São Cristóvão e
  Névis).

REGRAS: (regex sobre a chave do nome, nome de exibição, primeiro ano, último ano), a primeira que casa vale.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "comum-concacaf"))
from rsssf_concacaf import chave  # noqa: E402

_SC, _ST = "Saint Croix", "Saint Thomas"
_N = lambda ilha, cidade=None: (cidade, ilha, "VIR")   # noqa: E731
_P = " (Ilhas Virgens Americanas)"
CLUBES: dict[str, tuple[str | None, str | None, str]] = {
    "Helenites": _N(_SC, "Groveplace"), "Rovers" + _P: _N(_SC, "Christiansted"), "Unique": _N(_SC, "Christiansted"),
    "Chelsea United": _N(_SC), "Skills": _N(_SC), "Prankton": _N(_SC, "Frederiksted"), "CAPA": _N(_SC, "Christiansted"),
    "United We Stand": _N(_ST, "Charlotte Amalie"), "MI Roc Masters": _N(_ST), "Waitikubuli United": _N(_ST),
    "Haitian Stars" + _P: _N(_ST), "Positive Vibes": _N(_ST), "New Vibes": _N(_ST, "Charlotte Amalie"), "Togetherness": _N(_ST),
    "Raymix": _N(_ST), "Haitian Victory": _N(_ST), "Positive Vibes Victory": _N(_ST), "Laraza": _N(_ST, "Charlotte Amalie"),
}

REGRAS: list[tuple[str, str, int, int]] = [
    (r"h(e|el)l?enites( sc)?", "Helenites", 1990, 2100),
    (r"rovers( fc| sc| united( sc)?)?", "Rovers" + _P, 1990, 2100),
    (r"unique( fc| and tropical( fc)?| tropical( sc)?)?", "Unique", 1990, 2100),
    (r"chelsea( united)?( sc)?", "Chelsea United", 1990, 2100),
    (r"(consumers? )?skills( fc)?", "Skills", 1990, 2100),
    (r"prankton( united| sc)?", "Prankton", 1990, 2100),
    (r"capa|champion athletic performance academy", "CAPA", 1990, 2100),
    (r"(united we stand|uws|usw)( upsetters)?( sc)?", "United We Stand", 1990, 2100),
    (r"(m ?i ?c? )?roc(k)? masters( sc)?", "MI Roc Masters", 1990, 2100),
    (r"wait(i|u)kub(u|i)li( united| utd)?( sc)?|tsg kairi( united| u)?", "Waitikubuli United", 1990, 2100),
    (r"haitian stars( sc)?", "Haitian Stars" + _P, 1990, 2100),
    (r"pos(itive)? vibes (victory|v)", "Positive Vibes Victory", 1990, 2100),
    (r"(pos(itive)?|positive) vi(b|v)es( sc)?", "Positive Vibes", 1990, 2100),
    (r"new vibes( sc)?", "New Vibes", 1990, 2100),
    (r"togetherness( fc| sc)?", "Togetherness", 1990, 2100),
    (r"raymix( fc| sc)?", "Raymix", 1990, 2100),
    (r"(haitian|ht) victory", "Haitian Victory", 1990, 2100),
    (r"la ?raza|lrvi( fc)?", "Laraza", 1990, 2100),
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
