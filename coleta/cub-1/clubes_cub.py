"""Identidade dos clubes (e das seleções das províncias) da 1ª divisão de Cuba: cada grafia -> nome de exibição único no mundo.

Regras (docs/agentes-internacionais-COMECE-AQUI.md, seção 4), decididas em 16/12/2026 com a lista de campeões da RSSSF
(tablesc/cubachamp.html, em data/coleta/cub-1/rsssf/), a contagem de títulos dela e as tabelas das páginas:
- até 1977, clubes: Iberia FBC = Iberia Foot Ball Club = Real Iberia (a RSSSF: "Real Iberia [includes Iberia Foot Ball
  Club]"); CD Hispano-América = Hispano América = "Hispano" (1948); CD Centro Gallego = Deportivo Centro Gallego;
- separados por falta de prova de continuidade (decisões do Guilherme de 16/12/2026, opção A; D-29 a e o caso Pas Hamedan):
  D-109 (CUB1-014): o La Habana FC (campeão de 1916) e a "La Habana" / "Habana" de 1965 a 1970/71, seleção da província
  (cuba67: "Centrales, Occidentales and Orientales all were regional selections"; os clubes privados acabaram em 1961), que
  passa a "Habana (seleção provincial)" (a RSSSF conta os dois juntos, "La Habana (includes La Habana FC) (until 1978)", sem
  prova); D-110 (CUB1-015): o Azucareros de 2004/05, 2º time da província de Villa Clara, criado para a vaga do Guantánamo
  (cuba03a: "replaced by Azucareros (2nd team from Villa Clara province)"), passa a "Azucareros (2004)", e o campeão de 1974
  e 1976 fica "Azucareros (Cuba)"; D-111 (CUB1-016): o Industriales dos anos 1960 e 1970 (campeão de 1963, 1964, 1972 e
  1973) fica "Industriales (Cuba)" (o país pela D-35: "Industriales" tem a mesma chave do Industrial-ES do Brasil,
  bra-es-1; revisão de 24/12), e o Industriales (La Habana) de 1999/00 a 2009/10 passa a "Industriales (1999)", até uma 2ª
  fonte (só a Wikipédia en, sem fonte, liga os dois);
- clubes que só aparecem nas páginas de 1912, 1948 e 1949 (CUB1-011, CUB1-018): Euskeria SC (1912), Deportivo España e
  Universidad de La Habana (1948; o "Deportivo España" de Havana não é o Deportivo Español de Santiago de Cuba), Juventud
  Social Ceiba (vice de 1949);
- de 1978 em diante, as províncias, com todas as grafias das páginas ("Ciego de Avila", "Ciego de A", "Isla de la Juv",
  "Sancti Sp", "Pinar Río", "Villa Vlara"...) e a cidade da tabela entre parênteses ("Villa Clara (Zulueta)"); a seleção da
  capital: Ciudad de La Habana (1978 a 2010) = La Habana (2011 em diante, depois da divisão da antiga província), como a
  RSSSF conta ("(Ciudad de) La Habana"); a antiga província de La Habana ("La Habana", "Provincia La Habana", "Prov. La
  Habana", até 2010) é a Provincia de La Habana; Artemisa e Mayabeque (2011 em diante) saíram dela;
- separados: Granjeros (Camagüey) e Camagüey; Azucareros e Villa Clara; os times das regiões dos anos 1960 (Occidentales,
  Centrales, Orientales, Oriente, Las Villas, Mineros, Henequeneros, Vegueros) e as províncias de 1978 em diante, menos
  Pinar del Río, Matanzas e Camagüey, que têm o mesmo nome nas duas épocas;
- homônimo de clube do banco leva o país: Olimpia SC, Deportivo Español, Cerro, Racing, Azucareros, Deportivo España
  (o Deportivo España da Venezuela já está no banco) e Industriales (Cuba).

REGRAS: (regex sobre a chave do nome, nome de exibição, primeiro ano, último ano), a primeira que casa vale.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "comum-concacaf"))
from rsssf_concacaf import chave  # noqa: E402

LH = ("La Habana", "La Habana")
_N = lambda c, p=None: (c, p if p is not None else c, "CUB")   # noqa: E731
_P = " (Cuba)"
CLUBES: dict[str, tuple[str, str, str]] = {
    # clubes (1912-1977)
    "Rovers AC": _N(*LH), "CD Hatüey": _N(*LH), "CD Hispano-América": _N(*LH), "La Habana FC": _N(*LH), "Real Iberia": _N(*LH),
    "Olimpia SC" + _P: _N(*LH), "Fortuna SC": _N(*LH), "Juventud Asturiana": _N(*LH), "Deportivo Español" + _P: _N("Santiago de Cuba"),
    "Habana (seleção provincial)": _N(*LH), "Euskeria SC": _N(*LH), "Deportivo España" + _P: _N(*LH),
    "Universidad de La Habana": _N(*LH), "Juventud Social Ceiba": _N(None, "La Habana"),
    "CD Centro Gallego": _N(*LH), "Deportivo Puentes Grandes": _N(*LH), "Diablos Rojos (Santiago de Cuba)": _N("Santiago de Cuba"),
    "Deportivo San Francisco": _N(*LH), "Casino Español": _N(*LH), "Deportivo Mordazo": _N(*LH), "Cerro" + _P: _N(*LH),
    "Industriales" + _P: _N(*LH), "Industriales (1999)": _N(*LH), "Granjeros": _N("Camagüey"),
    "Azucareros" + _P: _N("Santa Clara", "Villa Clara"), "Azucareros (2004)": _N("Santa Clara", "Villa Clara"), "Racing" + _P: _N(*LH),
    "Deportivo Minas": _N(None, None), "Juventud Católica de Placetas": _N("Placetas", "Villa Clara"),
    # anos 1960 (regiões)
    "Occidentales": _N(None, None), "Centrales": _N(None, None), "Orientales": _N(None, None), "Oriente": _N(None, None),
    "Las Villas": _N(None, None), "Mineros": _N(None, None), "Henequeneros": _N("Matanzas", "Matanzas"), "Vegueros": _N("Pinar del Río", "Pinar del Río"),
    # províncias (1978 em diante; Pinar del Río, Matanzas e Camagüey também nos anos 1960)
    "La Habana": _N(*LH), "Provincia de La Habana": _N(None, "La Habana"), "Villa Clara": _N("Santa Clara", "Villa Clara"),
    "Pinar del Río": _N("Pinar del Río", "Pinar del Río"), "Cienfuegos": _N("Cienfuegos", "Cienfuegos"),
    "Ciego de Ávila": _N("Ciego de Ávila", "Ciego de Ávila"), "Santiago de Cuba": _N("Santiago de Cuba", "Santiago de Cuba"),
    "Camagüey": _N("Camagüey", "Camagüey"), "Holguín": _N("Holguín", "Holguín"), "Granma": _N("Bayamo", "Granma"),
    "Guantánamo": _N("Guantánamo", "Guantánamo"), "Las Tunas": _N("Las Tunas", "Las Tunas"), "Matanzas": _N("Matanzas", "Matanzas"),
    "Sancti Spíritus": _N("Sancti Spíritus", "Sancti Spíritus"), "Isla de la Juventud": _N("Nueva Gerona", "Isla de la Juventud"),
    "Artemisa": _N("Artemisa", "Artemisa"), "Mayabeque": _N("Güines", "Mayabeque"), "FAR": _N(*LH),
    "Cabaiguán": _N("Cabaiguán", "Sancti Spíritus"), "Jatibonico": _N("Jatibonico", "Sancti Spíritus"),
}

REGRAS: list[tuple[str, str, int, int]] = [
    (r"rovers( ac| athletic club)?", "Rovers AC", 1910, 1930), (r"(cd |sc )?hatuey", "CD Hatüey", 1910, 1930),
    (r"(cd )?hispano( ?america)?", "CD Hispano-América", 1910, 1960),
    (r"(la )?habana( fc)?", "La Habana FC", 1910, 1961), (r"(la )?habana", "Habana (seleção provincial)", 1962, 1977),
    (r"euskeria( sc| sporting club)?", "Euskeria SC", 1910, 1930), (r"(deportivo )?espana", "Deportivo España" + _P, 1940, 1960),
    (r"universidad( de la habana)?", "Universidad de La Habana", 1940, 1960),
    (r"juventud social ceiba", "Juventud Social Ceiba", 1940, 1960),
    (r"(real )?iberia( fbc| foot ball club| fc)?", "Real Iberia", 1910, 1960), (r"olimpia( sc)?", "Olimpia SC" + _P, 1910, 1960),
    (r"fortuna( sc)?", "Fortuna SC", 1910, 1960), (r"juventud asturiana", "Juventud Asturiana", 1910, 1960),
    (r"deportivo espanol", "Deportivo Español" + _P, 1910, 1960),
    (r"(cd |deportivo )?centro gallego", "CD Centro Gallego", 1910, 1960),
    (r"(deportivo |cd )?puentes grandes", "Deportivo Puentes Grandes", 1910, 1960),
    (r"diablos rojos", "Diablos Rojos (Santiago de Cuba)", 1940, 1960),
    (r"deportivo san francisco", "Deportivo San Francisco", 1940, 1960), (r"casino espanol", "Casino Español", 1940, 1960),
    (r"deportivo mordazo", "Deportivo Mordazo", 1950, 1970), (r"cerro", "Cerro" + _P, 1950, 1970),
    (r"industriales( la habana)?", "Industriales" + _P, 1960, 1977), (r"industriales( la habana)?", "Industriales (1999)", 1999, 2100),
    (r"granjeros", "Granjeros", 1960, 1980),
    (r"azucareros", "Azucareros" + _P, 1960, 1980), (r"azucareros", "Azucareros (2004)", 2000, 2100), (r"racing", "Racing" + _P, 1910, 1930), (r"deportivo minas", "Deportivo Minas", 1950, 1960),
    (r"juventud catolica de placetas", "Juventud Católica de Placetas", 1950, 1960),
    (r"occidentales", "Occidentales", 1960, 1980), (r"centrales", "Centrales", 1960, 1980), (r"orientales", "Orientales", 1960, 1980),
    (r"oriente", "Oriente", 1960, 1980), (r"las villas", "Las Villas", 1960, 1980), (r"mineros", "Mineros", 1960, 1980),
    (r"henequeneros", "Henequeneros", 1960, 1980), (r"vegueros", "Vegueros", 1960, 1980),
    # a capital: Ciudad de La Habana até 2010, La Habana de 2011 em diante
    (r"ciudad( de)?( la)?( habana| hab| lh)?|cd habana|cuidad habana", "La Habana", 1978, 2010),
    (r"(prov(incia)?( de)?( la)? ?(habana|lh)?)|la habana|habana", "Provincia de La Habana", 1978, 2010),
    (r"(ciudad( de)? )?la habana|habana", "La Habana", 2011, 2100),
    (r"villa (clara|vlara)", "Villa Clara", 1978, 2100), (r"p[i]?nar( del)? r[io]+|pinar rio", "Pinar del Río", 1960, 2100),
    (r"cienfuegos", "Cienfuegos", 1978, 2100), (r"ciego( de)? ?(a|avila)?|ciego avila", "Ciego de Ávila", 1978, 2100),
    (r"santiago( de)?( c| cba| cuba)?", "Santiago de Cuba", 1978, 2100), (r"camaguey", "Camagüey", 1960, 2100),
    (r"holguin", "Holguín", 1978, 2100), (r"granma", "Granma", 1978, 2100), (r"guantanamo", "Guantánamo", 1978, 2100),
    (r"las tunas", "Las Tunas", 1978, 2100), (r"matanzas", "Matanzas", 1960, 2100),
    (r"(sancti|santi|s) ?sp(iritus)?", "Sancti Spíritus", 1978, 2100),
    (r"isla( de)?( la)?( juv(entud)?)?", "Isla de la Juventud", 1978, 2100), (r"artemisa", "Artemisa", 2011, 2100),
    (r"mayabeque", "Mayabeque", 2011, 2100), (r"f a r|far", "FAR", 1978, 2100), (r"cabaiguan", "Cabaiguán", 1978, 2100),
    (r"jatibonico", "Jatibonico", 1978, 2100),
]

_LIXO = re.compile(r"\s*\([^)]*\)?|\[\[|\]\]")   # cidade entre parênteses: "Villa Clara (Zulueta)"


def _regra(k: str, ano: int) -> str | None:
    for rx, exib, a0, a1 in REGRAS:
        if a0 <= ano <= a1 and re.fullmatch(f"(?:{rx})", k):
            return exib
    return None


def clube(nome: str, ano: int, cidade: str | None = None) -> str | None:
    """Nome de exibição do clube para a grafia `nome` numa edição de `ano` (None: não reconhecido)."""
    # "Diablos Rojos (Santiago de Cuba)", "Casino Español (La Habana)" (1955/56): o nome fica sem a cidade
    return _regra(chave(_LIXO.sub("", nome.strip())), ano)


assert all(e in CLUBES for _, e, _, _ in REGRAS), [e for _, e, _, _ in REGRAS if e not in CLUBES]
