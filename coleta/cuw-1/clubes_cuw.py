"""Identidade dos clubes da 1ª divisão de Curaçao: cada grafia -> nome de exibição único no mundo.

Regras (docs/coleta/plano-de-coleta.md, seção 2.2), decididas em 02/12/2026:
- nome pelo qual o clube é conhecido (Jong Holland, S.U.B.T., Sithoc, Jong Colombia, Centro Barber, Centro Dominguito), com
  as grafias das páginas, as siglas com e sem pontos ("S.U.B.T", "SUBT") e os prefixos (CRKSV, RKSV, SV, CVV, FC);
- o mesmo clube com outro nome: D.D.V.O. / DVVO; Feijenoord / Feyenoord / Feĳenoord; Wacao / Country Club Wacao; Inter /
  Inter Willemstad; Santa Cruz / Deportivo Santa Cruz; Buena Vista / Real Buena Vista; Mahuma / Centro Dep. Mahuma (anos
  1960);
- clubes diferentes: Centro Deportivo Mahuma (anos 1960) e Centro Hubenil Mahuma (2009); Hubentut Korsou (anos 1980) e
  Hubentut Fortuna;
- nome que já existe no banco ou em outro pacote (conferido em 02/12): a cidade (Veendam, Progreso, Stormvogels, Ajax,
  P.S.V., Arsenal, Independiente, Juliana, Volharding e Deportivo Portugués "de Willemstad"); o Santa Cruz (vila de Santa Cruz, em Curaçao) leva
  a ilha: "Santa Cruz de Curaçao"; o Hercules (anos 1920 a 1940) leva o país, "Hercules (Curaçao)", por causa do Hércules
  da Espanha (trava da D-35, sem acento e caixa, revisão de 24/12).

REGRAS: (regex sobre a chave do nome, nome de exibição, primeiro ano, último ano), a primeira que casa vale.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "comum-concacaf"))
from rsssf_concacaf import chave  # noqa: E402

W = "Willemstad"
_N = {  # nome de exibição -> cidade (região: Curaçao)
    "Jong Holland": W, "S.U.B.T.": W, "Sithoc": "Mahuma", "Jong Colombia": "Boca Samí", "Centro Barber": "Barber",
    "Centro Dominguito": W, "Scherpenheuvel": W, "Undeba": "Banda Abou", "Victory Boys": "Noord Zapateer",
    "Hubentut Fortuna": "Seru Fortuna", "Vesta": W, "Inter Willemstad": W, "Santa Cruz de Curaçao": "Santa Cruz",
    "Real Buena Vista": "Buena Vista", "Atlétiko Saliña": "Saliña", "Centro Hubenil Mahuma": "Mahuma",
    "Centro Deportivo Mahuma": "Mahuma", "Veendam de Willemstad": W, "Wacker": W, "Country Club Wacao": "Wacao",
    "Deportivo Portugués de Willemstad": W, "De Koning": W, "Hubentut Korsou": W,
    "Sparta": W, "Juliana de Willemstad": W, "Volharding de Willemstad": W, "Leonidas": W, "Progreso de Willemstad": W, "Asiento": W,
    "Bismarck": W, "D.F.C.": W, "Paramaribo": W, "Stormvogels de Willemstad": W, "R.C.C.": W, "Transvaal": W,
    "Trappers": W, "Trekvogels": W, "M.V.V.": W, "Go Ahead": W, "Republiek": W, "M.S.Z.": W,
    "Hercules (Curaçao)": W, "M.S.V.": W, "Ajax de Willemstad": W, "Atletico": W, "Be Quick": W,
    "Feijenoord": W, "D.D.V.O.": W, "P.S.V. de Willemstad": W, "Hilversum": W, "Hollandia": W,
    "D.C.C.": W, "Jong Curaçao": W, "Arsenal de Willemstad": W, "Atlantico": W, "Independiente de Willemstad": W,
    "Les Etrangers": W, "Nemesis": W, "Three Stars": W,
}
CLUBES: dict[str, tuple[str, str, str]] = {k: (c, "Curaçao", "CUW") for k, c in _N.items()}

REGRAS: list[tuple[str, str, int, int]] = [
    (r"jong holland", "Jong Holland", 1920, 2100), (r"s ?u ?b ?t", "S.U.B.T.", 1920, 2100), (r"sithoc", "Sithoc", 1940, 2100),
    (r"jong colombia", "Jong Colombia", 1950, 2100),
    (r"(centro )?(deportivo )?barber|centro social deportivo barber", "Centro Barber", 1975, 2100),
    (r"(c ?)?dominguito|centro dominguito", "Centro Dominguito", 1955, 2100), (r"scherpenheuvel", "Scherpenheuvel", 1930, 2100),
    (r"undeba", "Undeba", 1970, 2100), (r"victory boys", "Victory Boys", 1965, 2100),
    (r"hubentu[td] f(ortuna)?|fortuna", "Hubentut Fortuna", 1995, 2100), (r"vesta", "Vesta", 1950, 2100),
    (r"inter( willemstad)?", "Inter Willemstad", 1995, 2100), (r"(deportivo )?(sta|santa) cruz", "Santa Cruz de Curaçao", 1995, 2100),
    (r"(real )?buena vista", "Real Buena Vista", 2005, 2100), (r"atletiko salina", "Atlétiko Saliña", 2020, 2100),
    (r"centro hubenil mahuma|ch mahuma", "Centro Hubenil Mahuma", 2005, 2100),
    (r"(centro dep )?mahuma", "Centro Deportivo Mahuma", 1955, 1975), (r"veendam", "Veendam de Willemstad", 1940, 1990),
    (r"wacker", "Wacker", 1955, 1980), (r"(country club )?wacao", "Country Club Wacao", 1960, 1980),
    (r"(deportivo|dep) portugues", "Deportivo Portugués de Willemstad", 1965, 1990), (r"de koning", "De Koning", 1965, 2000),
    (r"hubentut korsou", "Hubentut Korsou", 1975, 1995),
    (r"sparta", "Sparta", 1920, 1945), (r"juliana", "Juliana de Willemstad", 1920, 1940), (r"volharding", "Volharding de Willemstad", 1920, 1945),
    (r"leonidas", "Leonidas", 1920, 1930), (r"progreso", "Progreso de Willemstad", 1920, 1930), (r"asiento", "Asiento", 1920, 1950),
    (r"bismarck", "Bismarck", 1920, 1940), (r"d ?f ?c", "D.F.C.", 1920, 1935), (r"paramaribo", "Paramaribo", 1920, 1935),
    (r"stormvogels", "Stormvogels de Willemstad", 1920, 1935), (r"r ?c ?c", "R.C.C.", 1925, 1945),
    (r"transvaal", "Transvaal", 1925, 1955), (r"trappers", "Trappers", 1925, 1940), (r"trekvogels", "Trekvogels", 1925, 1940),
    (r"m ?v ?v", "M.V.V.", 1925, 1940), (r"go ahead", "Go Ahead", 1925, 1940),
    (r"republiek", "Republiek", 1925, 1940), (r"m ?s ?z", "M.S.Z.", 1925, 1940), (r"hercules", "Hercules (Curaçao)", 1925, 1945),
    (r"m ?s ?v", "M.S.V.", 1925, 1940), (r"ajax", "Ajax de Willemstad", 1925, 1940), (r"atletico", "Atletico", 1930, 1945),
    (r"be quick", "Be Quick", 1930, 1945), (r"fe(ij|y|ĳ)enoord", "Feijenoord", 1930, 1945),
    (r"d ?d ?v ?o|d ?v ?v ?o", "D.D.V.O.", 1930, 1945), (r"p ?s ?v", "P.S.V. de Willemstad", 1930, 1955),
    (r"hilversum", "Hilversum", 1930, 1945), (r"hollandia", "Hollandia", 1930, 1945), (r"d ?c ?c", "D.C.C.", 1930, 1945),
    (r"jong curacao", "Jong Curaçao", 1930, 1960), (r"arsenal", "Arsenal de Willemstad", 1930, 1945),
    (r"atlantico", "Atlantico", 1930, 1945), (r"independiente", "Independiente de Willemstad", 1935, 1950),
    (r"les etrangers", "Les Etrangers", 1920, 1925), (r"nemesis", "Nemesis", 1920, 1925), (r"three stars", "Three Stars", 1920, 1925),
]
_LIXO = re.compile(r"\[\[|\]\]")


def _regra(k: str, ano: int) -> str | None:
    for kk in (k, re.sub(r"^(c ?r ?k ?s ?v|r ?k ?s ?v|r ?k ?v ?f ?c|s ?v|c ?v ?v|f ?c|s ?c|sport club) ", "", k)):
        for rx, exib, a0, a1 in REGRAS:
            if a0 <= ano <= a1 and re.fullmatch(f"(?:{rx})", kk):
                return exib
    return None


def clube(nome: str, ano: int, cidade: str | None = None) -> str | None:
    """Nome de exibição do clube para a grafia `nome` numa edição de `ano` (None: não reconhecido)."""
    n = _LIXO.sub("", nome.strip())
    # "Jong Colombia (Boca Samí)": sem o que está entre parênteses (a cidade); "Centro (Dominguito)" (1998/99): com ele
    return _regra(chave(re.sub(r"\s*\([^)]*\)", "", n)), ano) or _regra(chave(re.sub(r"[()]", "", n)), ano)


assert all(e in CLUBES for _, e, _, _ in REGRAS), [e for _, e, _, _ in REGRAS if e not in CLUBES]
