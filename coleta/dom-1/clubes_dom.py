"""Identidade dos clubes da 1ª divisão da República Dominicana: cada grafia -> nome de exibição único no mundo.

Regras (docs/agentes-internacionais-COMECE-AQUI.md, seção 4), decididas em 16/12/2026 com a lista de campeões da RSSSF
(tablesd/domrepchamp.html, em data/coleta/dom-1/rsssf/), as notas das páginas de temporada e a Wikipédia (en):
- o mesmo clube com outro nome:
  - CD Pantoja = Deportivo Pantoja = Atlético Pantoja (a RSSSF conta os títulos juntos: "[includes CD Pantoja]");
  - Barcelona FC = Atlético Barcelona = Barcelona Atlético (a RSSSF: "[includes Barcelona FC]");
  - Escuela de Jorge Bauger = Bauger FC ("Escuela Jorge Bauger were renamed Bauger FC", domrep2010);
  - Don Bosco (Moca) = FC Don Bosco (Moca) = Moca FC: a RSSSF diz que o Moca "reportedly won the national championship on
    13 occasions (as of March 2015)", que são os 9 do Moca FC (1975-1995) mais os 4 do Don Bosco (1999, 2010, 2012/13, 2014);
    a Wikipédia (en, "Moca FC") dá o Estadio Don Bosco Moca como a casa do Moca FC de 1971 a 2014. Nos jogos de 2007 a 2014
    a página escreve "Moca";
  - Don Bosco (Jarabacoa) = SDB Jarabacoa ("Don Bosco (Jarabacoa) were renamed SDB Jarabacoa", domrep2010) = Jarabacoa
    (2005, 2007) = Don Bosco Jarabacoa (campeão do Nacional de 2005, vice da Liga Mayor em 2012/13 e 2014);
  - Bancredicard (campeão de 1991, 1992 e 1994) = Barcelona Atlético (D-82, opção A, 16/12/2026; DOM1-005): a Wikipédia
    (es, "CBA Santo Domingo Fútbol Club") diz que o clube fundado em 1989 "se llamaría Bancredicard FC" e que em 2004, "al
    desaparecer Bancrédito", passou a "Club Barcelona Atlético (CBA)"; "Bancredicard" fica como nome de época (o
    importar.py o põe nos nomes do clube);
  - Romana FC (2014) = Delfines del Este ("Romana FC were renamed Delfines del Este", domrep2015);
  - Universidad O&M = Universidad Organización y Métodos = Universidad Dominicana O & M; ISA = Universitario del ISA
    (Instituto Superior de Agricultura); Villa Tapia = Los 30 de Villa Tapia; SPM = San Pedro de Macorís; San Juan = San
    Juan de la Maguana; Casa España = Casa de España; Moca B = Moca FC B; "La Vega" nos jogos da Liga Mayor de 2014 =
    Domingo Savio (La Vega) da tabela;
- clubes diferentes (sem fonte de continuidade): San Cristóbal FC (até 2014) e Atlético San Cristóbal (criado em 2014/15,
  Wikipédia en); Domingo Savio (La Vega) e Atlético Vega Real (2014); Puerto Plata e Atlántico FC (2015); Bayaguana e
  Inter RD (Bayaguana, 2018); FC Santos (San Cristóbal, 1997) e San Cristóbal FC; e, pelas decisões do Guilherme de
  16/12/2026 (docs/revisao/decisoes-guilherme.md, todas opção A):
  - D-81 (DOM1-001): Don Bosco Jarabacoa (2005-2014) e Jarabacoa FC (LDF, 2018 em diante): a Wikipédia en ("Don Bosco
    Jarabacoa FC": "Not to be confused with Jarabacoa FC") e a es ("Jarabacoa FC", fundado em 2017) os separam;
  - D-83 (DOM1-006): "La Romana" de 2005 e 2007 (cadastro "La Romana") e Delfines del Este (fundado em 2014, Wikipédia es;
    só o Romana FC de 2014 é o Delfines);
  - D-85 (DOM1-016): Baninter (Jarabacoa, vice de 1994, campeão de 2001/02 e 2002/03) e Don Bosco Jarabacoa, até uma 2ª
    fonte (só a Wikipédia es, sem citação, dá os títulos de 2001-02 e 2002-03 ao "SDB Jarabacoa"; a en diz que o Don Bosco
    "won its first title in 2005");
  - D-86 (DOM1-017): Salcedo (2005) e Salcedo FC (2025/26): só a data de fundação (1992, Wikipédia es) não liga os dois;
- nos Campeonatos Nacionais de 2005 e 2006 jogam equipes das províncias e das universidades ("La Vega", "Santiago", "Azua",
  "UCN"), e em 2006 a seleção sub-17 ("Under-17"): ficam com o nome da página. O de 2006 (Torneo Nacional Superior) é
  todo de seleções provinciais (zonas com "Distrito Nacional", "San Cristóbal", "Azua", domrep07): pela D-84 (opção A;
  DOM1-007) nenhuma equipe de 2006 se liga a clube; as que têm o nome de um clube de outro ano ficam num cadastro de
  2006, "<nome da página> (seleção provincial)" (a Wikipédia es chama o campeão de "La Vega (selección provincial)"):
  San Cristóbal, La Romana, Puerto Plata, Bayaguana, Salcedo e Castillo;
- homônimo de clube do banco leva o país: Sporting (República Dominicana), Santos (República Dominicana), San Cristóbal FC
  (República Dominicana) e Atlético San Cristóbal (República Dominicana) (os dois nomes são de clubes da Venezuela).

REGRAS: (regex sobre a chave do nome, nome de exibição, primeiro ano, último ano), a primeira que casa vale.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "comum-concacaf"))
from rsssf_concacaf import chave  # noqa: E402

SD = ("Santo Domingo", "Distrito Nacional")
_N = lambda c, p: (c, p, "DOM")   # noqa: E731
CLUBES: dict[str, tuple[str, str, str]] = {
    # Campeonato Nacional (1970-2000/01: só a lista de campeões)
    "España FC": _N(*SD), "PUCMM": _N("Santiago de los Caballeros", "Santiago"), "UASD": _N(*SD),
    "Baninter": _N("Jarabacoa", "La Vega"), "San Cristóbal FC (República Dominicana)": _N("San Cristóbal", "San Cristóbal"),
    "Santos (República Dominicana)": _N("San Cristóbal", "San Cristóbal"), "Domingo Savio": _N("La Vega", "La Vega"),
    "Moca FC": _N("Moca", "Espaillat"), "Atlético Pantoja": _N(*SD),
    # Campeonato Nacional 2005 e 2006 (equipes das províncias e das universidades)
    "Don Bosco Jarabacoa": _N("Jarabacoa", "La Vega"), "La Romana": _N("La Romana", "La Romana"),
    "La Vega": _N("La Vega", "La Vega"), "Moca FC B": _N("Moca", "Espaillat"),
    # Torneo Nacional de 2006: seleções provinciais com o nome de um clube de outro ano (D-84)
    "San Cristóbal (seleção provincial)": _N("San Cristóbal", "San Cristóbal"),
    "La Romana (seleção provincial)": _N("La Romana", "La Romana"),
    "Puerto Plata (seleção provincial)": _N("Puerto Plata", "Puerto Plata"),
    "Bayaguana (seleção provincial)": _N("Bayaguana", "Monte Plata"),
    "Salcedo (seleção provincial)": _N("Salcedo", "Hermanas Mirabal"),
    "Castillo (seleção provincial)": _N("Castillo", "Duarte"),
    "Puerto Plata": _N("Puerto Plata", "Puerto Plata"), "Castillo": _N("Castillo", "Duarte"), "Mao": _N("Mao", "Valverde"),
    "Salcedo": _N("Salcedo", "Hermanas Mirabal"),
    "Bayaguana": _N("Bayaguana", "Monte Plata"), "Sporting (República Dominicana)": _N(*SD),
    "Flamingo de Mendoza": _N("Santo Domingo Este", "Santo Domingo"), "UCE": _N("San Pedro de Macorís", "San Pedro de Macorís"),
    "ISA": _N("Santiago de los Caballeros", "Santiago"), "Santiago": _N("Santiago de los Caballeros", "Santiago"),
    "Sánchez Ramírez": _N("Cotuí", "Sánchez Ramírez"), "Nagua": _N("Nagua", "María Trinidad Sánchez"),
    "UCN": _N("San Francisco de Macorís", "Duarte"), "San Pedro de Macorís": _N("San Pedro de Macorís", "San Pedro de Macorís"),
    "República Dominicana Sub-17": _N(*SD), "Universidad O&M": _N(*SD),
    "San Juan de la Maguana": _N("San Juan de la Maguana", "San Juan"), "Azua": _N("Azua", "Azua"),
    # Liga Mayor
    "Barcelona Atlético": _N(*SD), "Casa de España": _N(*SD), "Montellano": _N("Montellano", "Puerto Plata"),
    "Bauger FC": _N(*SD), "Escuela Bob": _N(*SD), "30 de Villa Tapia": _N("Villa Tapia", "Hermanas Mirabal"),
    # Liga Dominicana de Fútbol
    "Cibao FC": _N("Santiago de los Caballeros", "Santiago"), "Atlántico FC": _N("Puerto Plata", "Puerto Plata"),
    "Delfines del Este": _N("La Romana", "La Romana"), "Atlético Vega Real": _N("La Vega", "La Vega"),
    "Atlético San Cristóbal (República Dominicana)": _N("San Cristóbal", "San Cristóbal"), "Atlético San Francisco": _N("San Francisco de Macorís", "Duarte"),
    "Inter RD": _N("Bayaguana", "Monte Plata"), "Salcedo FC": _N("Salcedo", "Hermanas Mirabal"),
    "Jarabacoa FC": _N("Jarabacoa", "La Vega"),
}

REGRAS: list[tuple[str, str, int, int]] = [
    (r"espana( fc)?", "España FC", 1970, 1980), (r"p?ucmm", "PUCMM", 1970, 1980),
    (r"universidad autonoma|uasd", "UASD", 1970, 1995), (r"bancredicard", "Barcelona Atlético", 1985, 2003),   # D-82
    # 2006: seleções provinciais (D-84), antes das regras dos clubes de mesmo nome
    (r"san cristobal( fc)?", "San Cristóbal (seleção provincial)", 2006, 2006),
    (r"(la )?romana( fc)?", "La Romana (seleção provincial)", 2006, 2006),
    (r"puerto plata|puetro plata", "Puerto Plata (seleção provincial)", 2006, 2006),
    (r"bayaguana", "Bayaguana (seleção provincial)", 2006, 2006),
    (r"salcedo", "Salcedo (seleção provincial)", 2006, 2006), (r"castillo", "Castillo (seleção provincial)", 2006, 2006),
    (r"baninter", "Baninter", 1990, 2003), (r"(fc )?santos", "Santos (República Dominicana)", 1995, 2000),
    (r"atletico san cristobal", "Atlético San Cristóbal (República Dominicana)", 2015, 2100),
    (r"san cristobal( fc)?", "San Cristóbal FC (República Dominicana)", 1990, 2014),
    (r"(cd )?domingo savio", "Domingo Savio", 1995, 2014),
    (r"moca( fc)? ?b", "Moca FC B", 2005, 2005), (r"(fc )?moca( fc)?", "Moca FC", 1970, 2100),
    (r"(fc )?don bosco", "Moca FC", 1995, 2008),
    (r"don bosco|sdb jarabacoa|jarabacoa( fc)?", "Don Bosco Jarabacoa", 2005, 2014),   # D-81
    (r"jarabacoa( fc)?", "Jarabacoa FC", 2015, 2100),
    (r"(cd |dep |deportivo |atletico )?pantoja", "Atlético Pantoja", 2000, 2100),
    (r"(atletico )?barcelona( fc| atletico)?", "Barcelona Atlético", 2007, 2100),
    (r"(escuela (de )?(jorge )?)?bauger( fc)?", "Bauger FC", 2007, 2100), (r"escuela bob", "Escuela Bob", 2014, 2014),
    (r"(universidad )?oym|universidad dominicana o m|universidad o y m|universidad organizacion y metodos( sd)?",
     "Universidad O&M", 2005, 2100),
    (r"la vega", "La Vega", 2005, 2006), (r"la vega", "Domingo Savio", 2007, 2014), (r"puerto plata|puetro plata", "Puerto Plata", 2005, 2014),
    (r"castillo", "Castillo", 2005, 2006), (r"mao", "Mao", 2005, 2006), (r"salcedo fc", "Salcedo FC", 2015, 2100),
    (r"salcedo", "Salcedo", 2005, 2006), (r"(la )?romana( fc)?", "La Romana", 2005, 2007),   # D-83
    (r"(la )?romana( fc)?", "Delfines del Este", 2008, 2014), (r"bayaguana", "Bayaguana", 2005, 2014),
    (r"inter rd", "Inter RD", 2015, 2100), (r"sporting", "Sporting (República Dominicana)", 2005, 2014),
    (r"flamingo( de mendoza)?", "Flamingo de Mendoza", 2005, 2005), (r"uce", "UCE", 2005, 2006),
    (r"(universitario del )?isa", "ISA", 2005, 2014), (r"santiago", "Santiago", 2005, 2006),
    (r"sanchez( ramirez)?", "Sánchez Ramírez", 2005, 2006), (r"nagua", "Nagua", 2005, 2006), (r"ucn", "UCN", 2005, 2006),
    (r"spm|san pedro de macoris", "San Pedro de Macorís", 2005, 2006), (r"under 17", "República Dominicana Sub-17", 2006, 2006),
    (r"san juan( de la maguana)?", "San Juan de la Maguana", 2005, 2006), (r"azua", "Azua", 2005, 2006),
    (r"casa (de )?espana", "Casa de España", 2003, 2014), (r"montellano", "Montellano", 2003, 2014),
    (r"(los )?(30 (fc )?de )?villa tapia", "30 de Villa Tapia", 2014, 2014),
    (r"cibao( fc)?", "Cibao FC", 2015, 2100), (r"atlantico( fc)?", "Atlántico FC", 2015, 2100),
    (r"delfines( del este)?", "Delfines del Este", 2015, 2100), (r"(atletico )?vega real", "Atlético Vega Real", 2014, 2100),
    (r"atletico san francisco", "Atlético San Francisco", 2015, 2100),
]

_LIXO = re.compile(r"\s*\([^)]*\)|\[\[|\]\]")   # cidade entre parênteses: "Moca FC (Moca)"


def _regra(k: str, ano: int) -> str | None:
    for rx, exib, a0, a1 in REGRAS:
        if a0 <= ano <= a1 and re.fullmatch(f"(?:{rx})", k):
            return exib
    return None


def clube(nome: str, ano: int, cidade: str | None = None) -> str | None:
    """Nome de exibição do clube para a grafia `nome` numa edição de `ano` (None: não reconhecido)."""
    # "Don Bosco (Moca)" e "Don Bosco (Jarabacoa)" (2009-2014): a cidade entre parênteses é que diz o clube; "Don Bosco" sem
    # cidade: em 2009 o de Jarabacoa (a tabela), de 2010 a 2014 o de Moca
    if m := re.match(r"^\s*(?:FC |SDB )?Don Bosco\s*\((Moca|Jarabacoa)", nome):
        return "Moca FC" if m.group(1) == "Moca" else "Don Bosco Jarabacoa"
    if re.fullmatch(r"\s*Don Bosco\s*", nome) and ano >= 2010:
        return "Moca FC"
    return _regra(chave(_LIXO.sub("", nome.strip())), ano)


assert all(e in CLUBES for _, e, _, _ in REGRAS), [e for _, e, _, _ in REGRAS if e not in CLUBES]
