"""Identidade dos clubes da 1ª divisão de Dominica: cada grafia -> nome de exibição único no mundo.

Regras (docs/agentes-internacionais-COMECE-AQUI.md, seção 4), decididas em 22/12/2026 com a lista de campeões da RSSSF
(tablesd/domichamp.html, em data/coleta/dma-1/rsssf/) e as notas de troca de nome das páginas das temporadas. Os nomes de
patrocinador saem ("DCP", "Harris Paints", "KFC", "Promex", "Heineken", "Coca Cola", "Sagicor", "Scotia Bank", "Happi",
"CCCUL", "RC Grand Bazaar", "RIC", "Antilles", "Petro Caribe", "LIME", "Cable & Wireless", "NAGICO", "Kairi FM"...):
- Harlem United (Newtown) = Harlem Rovers (até 1978) = Harlem Bombers/DCP Harlem Bombers (até 2002) = Harlem United, Harris
  Paints Harlem, KFC, Caribbean Cool e Promex Harlem United (a lista: "called Harlem Rovers until 1978 and Harlem Bombers until
  2002"); o "Harlem Rocks" (reserva, 2002/03) e o "Harlem United SC B" são de baixo e ficam de fora;
- Cedar United (Newtown) = Thunderbirds (até 1964) = Domfruit Rovers (1965 a 1967) ("Thunderbirds renamed Domfruit Rovers",
  "Domfruit Rovers renamed Cedar United"; a lista: "4 Cedar United [2 as Domfruit Rovers and 1 as Thunderbirds]");
- Combermere SC (Roseau) = L.I.A.T. (1968: "LIAT aka Combermere") = Emeralds SC (1969 a 1971: "Combermere SC renamed Emeralds
  SC");
- Saints SC (Goodwill) = Heineken Saints = Coca Cola Saints; o ACS Zebians (Zebbians), também de Goodwill, é outro clube (os
  dois jogam juntos em 1997);
- Kensborough United (Roseau) = Kensbro SC = Antilles Kensbro = RIC Kensboro/Kensbro (a lista: "5 Antilles Kensborough [4 as
  Kensborough United]"); o ACS Kens (1976 a 1979) é outro clube: joga contra o Kensborough United em 1977, 1978 e 1979;
- Potters United (Pottersville) = 7up Potters = C&BM Potters = C+M Motors Potters = Potters SC; a "Gutter Crowns/Potters United"
  de 1977 (time juntado dos dois) fica à parte;
- Gutter Crowns (Gutter) = Gutter Crown; Halcyon = Halcyons (Goodwill);
- Kubuli All Stars (Saint Joseph) = St. Joseph (2001 e 2001/02: o campeão de 2001/02 na página é o "St. Joseph", na lista o
  "Kubuli All Stars FC (Saint Joseph)") = Starrin and Sons St. Joseph (2009/10) = Bottlers Saint Joseph (1987 e 1988: o clube
  de Saint Joseph com o nome do patrocinador, como os outros; D-215, opção A: juntos, com a observação "ligado pelo nome da
  vila e do patrocinador"); o Exodus FC (Saint Joseph) é outro clube;
- Pointe Michel FC = Dennis Labassiere Pointe Michel (1987, 1988) = Madech, Cable & Wireless (C&W), LIME, Sam Martin e Petro
  Caribe Pointe Michel; o DS FC (Pointe Michel, de 2025) é outro clube;
- Bath Estate FC (Roseau) = Centre Bath Estate (a lista) = Madech Bath Estate (1987, 1988) = Labour Bath Estate (2004/05,
  rebaixado; volta em 2006/07) = 4D Bath Estate = Scotia Bank Bath Estate = Happi Bath Estate;
- Dublanc FC = Dublanc Strikers (2000; "Strikers" em 2001 e 2001/02) = RC Grand Bazaar Dublanc = Dublanc SC = CCCUL Dublanc (a
  lista: "Dublanc FC [includes Dublanc Strikers SC]"); o Superwoods United (Dublanc), vice de 1999, fica à parte por falta de
  fonte que o ligue;
- South East FC (La Plaine) = South East Combined (2001, 2001/02) = Sagicor South East (United);
- Portsmouth Bombers = Bombers (2001/02) = Indian River Inn, Fone Shack, NAGICO, Northern, Northern Concrete & Steel e LA
  Enterprises Bombers (de Portsmouth: não é o Harlem Bombers); o "Portsmouth" de 1978 fica à parte;
- Aicons FC = Quick Zone Icons (2009/10; o "Quik Zone AI-Cons" da liga de Newtown, promovido em 2009);
- Exodus FC (Saint Joseph) = Kairi FM e Kelver Darroux Exodus; Middleham United (Cockrane) = Signman e Dr. Mac Middleham United;
  Mahaut Soca Strikers = Belfast Estate (Mahaut) Soca Strikers = Mahaut Soccer Strikers SC = "Mahaut";
- separados por falta de fonte que os ligue: Guinness Stars (1986 a 1988) e Blue Stars (1999 a 2001/02; a Mackeson Soccer
  Championship de 1986 tem um "Guinness Blue Stars"); JD Rocks (Newtown, 1988) e Black Rocks (Roseau, campeão de 1996);
  7up Crusaders (1969, 1971) e o Roundabout Crusaders da 2ª divisão; Los Santos (1969, 1970) e o Saints SC (os dois jogam em
  1969 e 1970);
- homônimo de clube do banco leva o país: Arsenal, Empire, Shamrock, Blackburns e Portsmouth (Dominica).

REGRAS: (regex sobre a chave do nome, nome de exibição, primeiro ano, último ano), a primeira que casa vale.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "comum-concacaf"))
from rsssf_concacaf import chave  # noqa: E402

_N = lambda c=None: (c, c, "DMA")   # noqa: E731
_P = " (Dominica)"
CLUBES: dict[str, tuple[str | None, str | None, str]] = {
    "Combermere SC": _N("Roseau"), "Arsenal" + _P: _N(), "Blackburns" + _P: _N(), "Spartans SC": _N("Laudat"),
    "Cedar United": _N("Newtown"), "Empire" + _P: _N(), "Shamrock" + _P: _N(), "Dominica Grammar School": _N("Roseau"),
    "St Mary's Academy": _N("Roseau"), "Saints SC": _N("Goodwill"), "Celtic United": _N("Roseau"), "Harlem United": _N("Newtown"),
    "7up Crusaders": _N(), "Los Santos": _N(), "Halcyon": _N("Goodwill"), "Paragons": _N("Roseau"),
    "Kensborough United": _N("Roseau"), "ACS Kens": _N("Roseau"), "Gutter Crowns": _N("Gutter"), "Spurs": _N("Newtown"),
    "Potters United": _N("Pottersville"), "Gutter Crowns/Potters United": _N(), "Portsmouth" + _P: _N("Portsmouth"),
    "Guinness Stars": _N("Roseau"), "Kubuli All Stars": _N("Saint Joseph"), "Pointe Michel FC": _N("Pointe Michel"),
    "Bath Estate FC": _N("Roseau"), "CJ Harve Stars": _N("Newtown"), "JD Rocks": _N("Newtown"), "Black Rocks": _N("Roseau"),
    "ACS Zebians": _N("Goodwill"), "Grand Fond": _N("Grand Fond"), "Superwoods United": _N("Dublanc"),
    "Blue Stars": _N("Roseau"), "Woodbridge SC": _N("Fond Colé"), "Dublanc FC": _N("Dublanc"), "South East FC": _N("La Plaine"),
    "Portsmouth Bombers": _N("Portsmouth"), "Itassi": _N(), "Bath Road Ambassadors": _N("Roseau"), "Aicons FC": _N("Newtown"),
    "Wacky Rollers": _N("Layou"), "Exodus FC": _N("Saint Joseph"), "Middleham United": _N("Cockrane"),
    "Mahaut Soca Strikers": _N("Mahaut"), "East Central FC": _N("Castle Bruce"), "WE United": _N("Castle Bruce"),
    "LA Stars": _N(), "DS FC": _N("Pointe Michel"), "Mighty Avengers": _N(),
}

REGRAS: list[tuple[str, str, int, int]] = [
    (r"combermere( sc)?|l i a t|liat|emeralds?( sc)?", "Combermere SC", 1950, 2100),
    (r"arsenals?", "Arsenal" + _P, 1950, 2100), (r"blackburns?", "Blackburns" + _P, 1950, 2100),
    (r"spartans( sc)?", "Spartans SC", 1950, 2100),
    (r"thunderbirds|domfruit rovers|cedar united", "Cedar United", 1950, 2100),
    (r"empire", "Empire" + _P, 1950, 2100), (r"shamrock", "Shamrock" + _P, 1950, 2100),
    (r"d g s|dominica(n)? grammar school", "Dominica Grammar School", 1950, 2100),
    (r"s m a|st mary s academy", "St Mary's Academy", 1950, 2100),
    (r"(heineken |coca cola )?saints( sc)?", "Saints SC", 1950, 2100),
    (r"celtic united", "Celtic United", 1950, 2100),
    (r"(dcp |harris (paints|points) |kfc |caribbean cool |promex )?harlem( rovers| bombers| united| u)?( sc)?", "Harlem United", 1950, 2100),
    (r"7 ?up crusaders", "7up Crusaders", 1950, 2100), (r"los santos", "Los Santos", 1950, 2100),
    (r"halcyons?", "Halcyon", 1950, 2100), (r"paragons", "Paragons", 1950, 2100),
    (r"acs kens", "ACS Kens", 1950, 2100),
    (r"(antilles |ric )?kens(borough|boro|bro)( united| u| sc| fc)?", "Kensborough United", 1950, 2100),
    (r"gutter crowns potters united", "Gutter Crowns/Potters United", 1950, 2100),
    (r"gutter c(r|i)owns?", "Gutter Crowns", 1950, 2100), (r"spurs", "Spurs", 1950, 2100),
    (r"(7up |c bm |c m motors |c and m motors )?potters( united| sc)?", "Potters United", 1950, 2100),
    (r"portsmou(i)?th", "Portsmouth" + _P, 1950, 2100),
    (r"guinness stars", "Guinness Stars", 1950, 2100),
    (r"(bottlers |starrin (and|&) sons )?(saint|st) joseph|kubuli all stars( fc| st joseph)?", "Kubuli All Stars", 1950, 2100),
    (r"(dennis labassiere |madech |cable (and |&)?wireless |c w |lime |sam martin |petro caribe )?point(e)? michel( fc)?|"
     r"cable wireless pte michel", "Pointe Michel FC", 1950, 2100),
    (r"(madech |labour |4 ?d |centre |scotia bank |happi )?bath estate( fc)?", "Bath Estate FC", 1950, 2100),
    (r"c ?j harve stars", "CJ Harve Stars", 1950, 2100), (r"jd rocks", "JD Rocks", 1950, 2100),
    (r"(vita malt )?black rocks", "Black Rocks", 1950, 2100),
    (r"(a c s |acs )?zeb(b)?ians", "ACS Zebians", 1950, 2100), (r"grand fond", "Grand Fond", 1950, 2100),
    (r"superwoods( u| united)?", "Superwoods United", 1950, 2100),
    (r"(ric )?blue ?stars( sc)?", "Blue Stars", 1950, 2100), (r"woodbridge( sc)?", "Woodbridge SC", 1950, 2100),
    (r"strikers", "Dublanc FC", 2000, 2002),
    (r"(rc grand baza(a)?r |cccul )?dublanc( strikers)?( sc| fc| football club)?", "Dublanc FC", 1950, 2100),
    (r"(sagicor )?south ?east( combined| united| fc)?", "South East FC", 1950, 2100),
    (r"(indian river inn |fon(e|d) shack |nagico |northern |northern concrete steel |la enterprises? )?bombers( united)?",
     "Portsmouth Bombers", 2001, 2100),
    (r"(vie(i)?lle case credit union )?itassi", "Itassi", 1950, 2100),
    (r"bath road ambassadors", "Bath Road Ambassadors", 1950, 2100),
    (r"(quick zone )?a?icons( fc| football club)?", "Aicons FC", 1950, 2100),
    (r"wacky rollers( sc| sports club)?", "Wacky Rollers", 1950, 2100),
    (r"(kairi fm |kelver darroux )?exodus( fc| football club)?", "Exodus FC", 1950, 2100),
    (r"(signman |dr mac )?middleham( united)?( fc)?|signman", "Middleham United", 1950, 2100),
    (r"(belfast estate )?(mahaut )?soc(a|cer) strikers( sc)?|mahaut", "Mahaut Soca Strikers", 1950, 2100),
    (r"east central( fc)?", "East Central FC", 1950, 2100), (r"we united( fc)?", "WE United", 1950, 2100),
    (r"l ?a stars( fc)?", "LA Stars", 1950, 2100), (r"ds fc", "DS FC", 1950, 2100),
    (r"mighty avengers( fc)?", "Mighty Avengers", 1950, 2100),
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
