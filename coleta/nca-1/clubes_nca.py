"""Identidade dos clubes da 1ª divisão da Nicarágua: cada grafia -> nome de exibição único no mundo.

Regras (docs/agentes-internacionais-COMECE-AQUI.md, seção 4), decididas em 15/12/2026 com a lista de fundações da RSSSF
(tablesn/nicafound.html, em data/coleta/nca-1/rsssf/) e as notas das páginas de temporada:
- nome pelo qual o clube é conhecido, com as grafias de cada fonte ("Diriangén FC (Diriamba)", "FC Diriangén", "Dirangén";
  "Real (Estelí)", "FC Real", "Estelí"; "Real (Madriz)", "Madriz"; "W. Ferretti", "Ferretti");
- o mesmo clube com outro nome: MINT = Walter Ferretti ("founded 1987 as MINT and renamed Walter Ferretti in 1991", nica07);
  Alcaldía de Managua = Managua FC (nica06); Municipal Jalapa = ART Jalapa (ART Municipal Jalapa, 2011); Export Sébaco =
  Club Sport Sébaco ("Export Sébaco FC were renamed Club Sport Sébaco FC", nica2023); San Francisco FC (San Rafael del Sur,
  2017/18) = Masachapa FC (2023/24): os dois são o FC San Francisco Masachapa, fundado em 2009 (nicafound); FC Chinandega
  (1997-2002) = Chinandega FC (fundado em 1975); Deportivo Ocotal = CD Ocotal; UNAN-Investa (2001/02) = UNAN Managua (o time
  da universidade); Real Matagalpa (1998/99) e Indígenas de Matagalpa (2022 em diante, o apelido) = Matagalpa FC (fundado em
  1995; a RSSSF escreve "Matagalpa" nos jogos e o ogol "Matagalpa FC"); FC Carazo (San Marcos), na tabela de 1998/99 = San
  Marcos dos jogos = San Marcos FC;
- clubes diferentes (nicafound): Deportivo Jalapa (1995-2008) e ART Jalapa (2011); Deportivo Masachapa (1982) e San Francisco
  Masachapa (2009); Real Estelí e Atlético Estelí (2000-2006); Chinandega FC, VCP Chinandega (2006-2010) e Scorpión; Club de
  Sébaco (2001/02), Deportivo Sébaco (CD Sébaco, 2014-2018, dissolvido) e Club Sport Sébaco (Export Sébaco, 2018); Junior de San
  Rafael del Sur (2001/02) e Junior de Managua (2015);
- homônimo de clube do banco ou de outro pacote leva a cidade ou o país: América de Managua, Juventus de Managua, Ferrocarril
  de Managua, Club Atlético de Managua, La Salle (Nicarágua), León (Nicarágua), UCA (Nicarágua).

REGRAS: (regex sobre a chave do nome, nome de exibição, primeiro ano, último ano), a primeira que casa vale.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "comum-concacaf"))
from rsssf_concacaf import chave  # noqa: E402

MGA = ("Managua", "Managua")
_N = lambda c, p: (c, p, "NCA")   # noqa: E731
CLUBES: dict[str, tuple[str, str, str]] = {
    # era amadora (1933-1984: só a lista de campeões)
    "Alas": _N(*MGA), "Club Atlético de Managua": _N(*MGA), "Lido": _N(*MGA), "Ferrocarril de Managua": _N(*MGA),
    "Colegio C-A": _N(*MGA), "Aduana": _N(*MGA), "La Salle (Nicarágua)": _N(*MGA), "La Nica": _N(*MGA),
    "Santa Cecilia": _N("Diriamba", "Carazo"), "Flor de Caña": _N("Chichigalpa", "Chinandega"), "UCA (Nicarágua)": _N(*MGA),
    "Búfalos": _N("Rivas", "Rivas"),
    # Campeonato Nacional
    "Diriangén": _N("Diriamba", "Carazo"), "Real Estelí": _N("Estelí", "Estelí"), "Walter Ferretti": _N(*MGA),
    "América de Managua": _N(*MGA), "Juventus de Managua": _N(*MGA), "Deportivo Masaya": _N("Masaya", "Masaya"),
    "Real Madriz": _N("Somoto", "Madriz"), "Managua FC": _N(*MGA), "Chinandega FC": _N("Chinandega", "Chinandega"),
    "VCP Chinandega": _N("Chinandega", "Chinandega"), "Scorpión": _N("Chinandega", "Chinandega"),
    "Deportivo Ocotal": _N("Ocotal", "Nueva Segovia"), "Deportivo Jalapa": _N("Jalapa", "Nueva Segovia"),
    "ART Jalapa": _N("Jalapa", "Nueva Segovia"), "Deportivo Masachapa": _N("San Rafael del Sur", "Managua"),
    "San Francisco Masachapa": _N("San Rafael del Sur", "Managua"), "Deportivo Bautista": _N(*MGA),
    "San Marcos FC": _N("San Marcos", "Carazo"), "Deportivo Bluefields": _N("Bluefields", "Costa Caribe Sur"),
    "Matagalpa FC": _N("Matagalpa", "Matagalpa"),
    "Masatepe": _N("Masatepe", "Masaya"), "Xilotepelt": _N("Jinotepe", "Carazo"), "Parmalat": _N(*MGA),
    "Atlético Estelí": _N("Estelí", "Estelí"), "Barrio Cuba": _N(*MGA), "UNAN Managua": _N(*MGA),
    "Academia de Policía": _N(*MGA), "Dinamo de Niquinohomo": _N("Niquinohomo", "Masaya"), "León (Nicarágua)": _N("León", "León"),
    "Club de Jinotega": _N("Jinotega", "Jinotega"), "Club de Sébaco": _N("Sébaco", "Matagalpa"),
    "Deportivo Sébaco": _N("Sébaco", "Matagalpa"), "Club Sport Sébaco": _N("Sébaco", "Matagalpa"),
    "Matiguás": _N("Matiguás", "Matagalpa"), "Junior de San Rafael del Sur": _N("San Rafael del Sur", "Managua"),
    "Junior de Managua": _N(*MGA), "Deportivo González": _N("San Marcos", "Carazo"),
    "Hermanos Molina": _N(None, None), "Fox Villa": _N("Jinotepe", "Carazo"), "Nandasmo": _N("Nandasmo", "Masaya"),
    "Las Sabanas": _N("Las Sabanas", "Madriz"), "Rancho Santana": _N("Tola", "Rivas"),
}

REGRAS: list[tuple[str, str, int, int]] = [
    (r"alas", "Alas", 1930, 1990), (r"club atletico|atletico managua", "Club Atlético de Managua", 1930, 1990),
    (r"lido", "Lido", 1930, 1990), (r"ferrocarril", "Ferrocarril de Managua", 1930, 1990), (r"colegio c a", "Colegio C-A", 1930, 1990),
    (r"aduana", "Aduana", 1930, 1990), (r"la salle", "La Salle (Nicarágua)", 1930, 1990), (r"la nica", "La Nica", 1930, 1990),
    (r"santa cecilia", "Santa Cecilia", 1930, 1990), (r"flor de cana", "Flor de Caña", 1930, 1990),
    (r"universidad centroamericana( uca)?|uca", "UCA (Nicarágua)", 1960, 1990), (r"bufalos( coip)?", "Búfalos", 1970, 1990),
    (r"(fc )?diriangen( fc)?|diariangen|dirangen", "Diriangén", 1930, 2100),
    (r"atl(etico)? esteli", "Atlético Estelí", 2000, 2006),
    (r"(fc )?real esteli( fc)?|(fc )?real|esteli( fc)?", "Real Estelí", 1960, 2100),
    (r"(deportivo |cd )?(walter|w) ferretti|ferretti|mint( ps)?", "Walter Ferretti", 1985, 2100),
    (r"(club deportivo )?america( managua)?", "América de Managua", 1970, 2100), (r"juventus( fc)?", "Juventus de Managua", 1975, 2100),
    (r"(deportivo )?masaya( fc)?", "Deportivo Masaya", 1965, 2100),
    (r"real madriz( fc)?|madriz", "Real Madriz", 1995, 2100), (r"(alcaldia de )?managua( fc)?", "Managua FC", 2006, 2100),
    (r"vcp chinandega", "VCP Chinandega", 2006, 2010), (r"scorpion( fc)?", "Scorpión", 2000, 2010),
    (r"(fc )?chinandega( fc)?", "Chinandega FC", 1975, 2100), (r"(deportivo |cd )?ocotal", "Deportivo Ocotal", 2002, 2100),
    (r"(deportivo )?jalapa", "Deportivo Jalapa", 1995, 2010), (r"(art |municipal )?jalapa", "ART Jalapa", 2011, 2100),
    (r"(deportivo )?masachapa", "Deportivo Masachapa", 1982, 2008),
    (r"masachapa( fc)?|san francisco( fc| masachapa)?", "San Francisco Masachapa", 2009, 2100),
    (r"(deportivo )?bautista", "Deportivo Bautista", 1985, 2000), (r"(fc )?san marcos( fc)?", "San Marcos FC", 1982, 2100),
    (r"(deportivo )?bluefields( fc)?", "Deportivo Bluefields", 1997, 2100),
    (r"(real |indigenas de )?matagalpa( fc)?", "Matagalpa FC", 1995, 2100),
    (r"(deportivo |club )?masat(e|a)pe", "Masatepe", 2000, 2010), (r"xilotepelt( fc)?|xinotepelt( fc)?", "Xilotepelt", 1985, 2013),
    (r"parmalat( fc)?", "Parmalat", 2000, 2006), (r"(inter |club )?barrio cu(b|n)a", "Barrio Cuba", 1995, 2005),
    (r"unan( managua| investa)?", "UNAN Managua", 2000, 2100), (r"(academia de )?policia", "Academia de Policía", 2000, 2005),
    (r"dinamo( niquinohomo)?", "Dinamo de Niquinohomo", 2000, 2005), (r"leon", "León (Nicarágua)", 2000, 2005),
    (r"(club de )?jinotega", "Club de Jinotega", 2000, 2005), (r"(club de )?sebaco", "Club de Sébaco", 2000, 2005),
    (r"(deportivo |cd )?sebaco", "Deportivo Sébaco", 2014, 2018),
    (r"((h ?h )?export |cs |club sport )?sebaco( fc)?", "Club Sport Sébaco", 2018, 2100),
    (r"matig?u?as|mataguas|matiguas", "Matiguás", 2000, 2005), (r"(dep(ortivo)? )?junior", "Junior de San Rafael del Sur", 2000, 2005),
    (r"(cd )?junior", "Junior de Managua", 2015, 2100), (r"(dep(ortivo)? )?gonzalez", "Deportivo González", 1990, 2000),
    (r"(fc )?carazo", "San Marcos FC", 1990, 2000), (r"hermanos molina", "Hermanos Molina", 1985, 1995),
    (r"fox villa", "Fox Villa", 2008, 2100), (r"nandasmo( fc)?", "Nandasmo", 2011, 2100),
    (r"(cd |deportivo )?las sabanas", "Las Sabanas", 2009, 2100), (r"rancho santana( fc)?", "Rancho Santana", 2015, 2100),
]

_LIXO = re.compile(r"\s*\([^)]*\)|\[\[|\]\]|^-\.")   # cidade entre parênteses: "Diriangén FC (Diriamba)"; "-.Deportivo Jalapa"


def _regra(k: str, ano: int) -> str | None:
    for rx, exib, a0, a1 in REGRAS:
        if a0 <= ano <= a1 and re.fullmatch(f"(?:{rx})", k):
            return exib
    return None


def clube(nome: str, ano: int, cidade: str | None = None) -> str | None:
    """Nome de exibição do clube para a grafia `nome` numa edição de `ano` (None: não reconhecido)."""
    # "Real (Estelí)" e "Real (Madriz)" (1997-2002): a cidade entre parênteses é que diz o clube
    if m := re.match(r"^\s*(?:FC )?Real\s*\((Estel|Madr)", nome):
        return "Real Estelí" if m.group(1) == "Estel" else "Real Madriz"
    return _regra(chave(_LIXO.sub("", nome.strip())), ano)


assert all(e in CLUBES for _, e, _, _ in REGRAS), [e for _, e, _, _ in REGRAS if e not in CLUBES]
