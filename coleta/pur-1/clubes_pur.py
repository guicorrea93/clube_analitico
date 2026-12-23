"""Identidade dos clubes da 1ª divisão de Porto Rico: cada grafia -> nome de exibição único no mundo.

Regras (docs/agentes-internacionais-COMECE-AQUI.md, seção 4), decididas em 16/12/2026 com a lista de campeões da RSSSF
(tablesp/p-ricochamp.html, em data/coleta/pur-1/rsssf/) e as tabelas das páginas de temporada (o nome completo de cada ano):
- o mesmo clube com outro nome: Academia de Quintana = CAF Quintana = Quintana FC = Quintana = "Academia" / "Académica"
  (2008-2009); Atléticos Fraigcomar (Rio Piedras, tabela de 1998/99) = CF Fraigcomar = Fraigcomar; Nacional (Carolina) =
  Club Nacional de Carolina = "Carolina" (o único de Carolina no Torneo Nacional de 1998/99); Balompié Lincoln = CF
  Bayamón-Lincoln = "Bayamón" até 2002; Atléticos (Rio Piedras) = Club Atléticos de Rio Piedras = "Rio Piedras" (1998/99) =
  "Atlético" (2001/02); Atléticos de Levittown FC = Atlético Levittown = Levittown; Gigantes de Carolina = Carolina Gigantes
  FC = Puerto Rico Giants de Carolina = Giants; Huracanes de Caguas = Caguas Huracán = Huracán; Criollos de Caguas =
  Criollos FC = Caguas Criollos; Tornados de Humacao = Pachuca Tornados de Humacao (2008) = Tornados FC; CA River Plate =
  River Plate Ponce = River Plate PR; Sevilla FC Puerto Rico = Sevilla FC (Bayamón); Metropolitan Football Academy =
  Metropolitan FA; Guaynabo Fluminense FC = Fluminense; Yabuco SUAL = Yabuco FC; PR United Sporting Club = Puerto Rico
  United (2010: "Puerto Rico United SC (Aguada)", a cidade da página); Spartans = SPDP Spartans; Millonarios FC (tabela
  de 1957/58 e futbolboricua; a lista escreve "Millionarios FC", PUR1-015); Diablos Rojos (los Suizos) = Suizos FC; Fenix SC = Fénix FC (Vega Baja); Taurinos EFTC = Escuela de Futbol Taurinos de Cayey;
  Sporting (San Juan) = Club Sporting = SC San Juan; Roosevelt FC (os títulos de 1967 a 1973) = CF Roosevelt = Club
  Roosevelt de Fútbol (Hato Rey); Guayama FC (títulos de 1971, 1974 e 1991) = Guayama FC (2012 em diante); Don Bosco FC
  (títulos de 1963 a 1994) = Don Bosco FC (2016 em diante; de San Juan, comunidade Cantera, PUR1-016);
- revisão de 16/12 (decisões do Guilherme D-119 a D-122, opção A; nomes de época pela D-03):
  - San Juan FC (títulos de 1915 e 1920) = Real San Juan FC (o título de "Real" veio em 20/01/1921; D-119, PUR1-003);
  - Interguayamés FC (1964), Atlético Guayamés (1976, 1977), Brujos de Guayama (1982 a 1987) e Guayama Cruz Azul (1990) =
    Guayama FC (futbolboricua e Wikipédia en; D-120, PUR1-004);
  - Vaqueros de Bayamón (2005) = Bayamón FC (fundado em 1999, campeão da Liga Mayor como "Vaqueros"; D-121, PUR1-005);
  - o "Guaynabo" do Apertura 2023 é o Guaynabo Gol (Wikipédia en e ogol; D-122, PUR1-006);
- dois Leones: o de Ponce (Leones FC, campeão de 2011; FC Leones 2014: a Wikipédia en liga o de 2014 ao de Maunabo, a RSSSF
  dá Ponce, PUR1-019) e o de Maunabo (Leones de Maunabo, 2013 e 2015);
- clubes diferentes: Atléticos de Rio Piedras (até 2001/02) e Atléticos de Levittown (2005 em diante); Bayamón-Lincoln (até
  2002), Bayamón FC (2005 em diante) e Sevilla FC (Bayamón); San Juan FC (Real San Juan) dos títulos de 1915 e 1920 e
  San Juan FC de 2024 em diante; Guaynabo Fluminense, San Francisco Guaynabo, Guaynabo Gol e Guaynabo FC; Huracanes, Criollos
  e Caguas Sporting (Caguas); o "Club de Fútbol (Maunabo)" de 2001/02 (CF Maunabo) e os Leones de Maunabo (nenhuma fonte
  liga os dois; D-123, PUR1-017); Fajardo FC (Supercopa DirecTV 2010) e Atlético Fajardo (2016): nenhuma fonte liga os dois;
- Puerto Rico Islanders (o clube da USL, de Bayamón; vice de 2010) não é o "Islanders (San Juan)" da Liga Mayor (fora);
- homônimo de clube do banco leva o país: River Plate Ponce, Sevilla FC (Porto Rico), Don Bosco (Porto Rico), España FC
  (Porto Rico), Deportivo Español (Porto Rico).

REGRAS: (regex sobre a chave do nome, nome de exibição, primeiro ano, último ano), a primeira que casa vale.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "comum-concacaf"))
from rsssf_concacaf import chave  # noqa: E402

SJ = ("San Juan", "San Juan")
_N = lambda c, p=None: (c, p if p is not None else c, "PUR")   # noqa: E731
_P = " (Porto Rico)"
CLUBES: dict[str, tuple[str, str, str]] = {
    # Torneo Nacional Superior, só a lista (1911-1994)
    "Minerva FC": _N(*SJ), "Celtics FC": _N(*SJ),"España FC" + _P: _N(*SJ),
    "Real San Juan FC": _N(*SJ), "Arecibo FC": _N("Arecibo"), "América FC (Porto Rico)": _N(*SJ),
    "Arqueros Verdes": _N(None, None), "Santurce FC": _N(*SJ), "Caribes FC": _N(*SJ), "Millonarios FC": _N(None, None),
    "Suizos FC": _N(None, None), "Atlético de Añasco": _N("Añasco"), "Don Bosco" + _P: _N(*SJ),
    "Deportivo Español" + _P: _N(*SJ), "Roosevelt FC": _N(*SJ), "Guayama FC": _N("Guayama"),
    "Academia Quintana": _N(*SJ), "Remanso FC": _N(None, None),
    "YaMa Sun Oil": _N(None, None), "Bucaneros de Arroyo": _N("Arroyo"),
    # Torneo Nacional Superior 1998/99 a 2001/02
    "Nacional de Carolina": _N("Carolina"), "Fraigcomar": _N(*SJ), "Sporting San Juan": _N(*SJ),
    "Guayacanes de Guayanilla": _N("Guayanilla"), "Vega Alta FC": _N("Vega Alta"), "Atléticos de Río Piedras": _N(*SJ),
    "Piratas de Cabo Rojo": _N("Cabo Rojo"), "Bayamón-Lincoln": _N("Bayamón"), "CF Añasco": _N("Añasco"),
    "Llaneros de Toa Baja": _N("Toa Baja"), "Leones de Maunabo": _N("Maunabo"),
    "CF Maunabo": _N("Maunabo"),
    # Campeonato Nacional, PRSL, Liga Nacional
    "Huracanes de Caguas": _N("Caguas"), "Gigantes de Carolina": _N("Carolina"), "Magic de San Juan": _N(*SJ),
    "Mayagüez FC": _N("Mayagüez"), "Atléticos de Levittown": _N("Toa Baja"),
    "San Francisco Guaynabo": _N("Guaynabo"), "Tornados de Humacao": _N("Humacao"), "Galaxy (San Juan)": _N(*SJ),
    "Sevilla FC" + _P: _N("Bayamón"), "River Plate Ponce": _N("Ponce"), "Atlético San Juan FC": _N(*SJ),
    "Guaynabo Fluminense": _N("Guaynabo"), "Bayamón FC": _N("Bayamón"), "Leones FC (Ponce)": _N("Ponce"),
    "Puerto Rico Islanders": _N("Bayamón"), "Fajardo FC": _N("Fajardo"),
    "Puerto Rico United": _N("Aguada"), "Criollos de Caguas": _N("Caguas"), "EFBR": _N("Cidra"), "Universitarios FC": _N(*SJ),
    "Alianza Indios-Yagüez": _N("Mayagüez"), "Yabuco SUAL": _N("Yabucoa"), "Alianza Yabucoeña": _N("Yabucoa"),
    "Brazilian Soccer Academy": _N("Arecibo"), "Fénix (Vega Baja)": _N("Vega Baja"), "Isabela SC": _N("Isabela"),
    "Koricancha FC": _N("Hatillo"), "Spartans (San Juan)": _N(*SJ),
    # PRSL 2016 e Liga Puerto Rico
    "Metropolitan FA": _N(*SJ), "Atlético Fajardo": _N("Fajardo"), "Ballista FC": _N(None, None), "CD Barbosa": _N(None, None),
    "Leal Arecibo FC": _N("Arecibo"), "Yabuco Isabela FC": _N("Isabela"), "Caguas Sporting FC": _N("Caguas"),
    "Guaynabo Gol": _N("Guaynabo"), "Mirabelli Soccer Academy": _N(None, None), "Puerto Rico Sol": _N(None, None),
    "Guaynabo FC": _N("Guaynabo"), "Caribe Soccer": _N(None, None), "MK Elite": _N(None, None), "San Juan FC": _N(*SJ),
    "Puerto Rico Surf SC": _N(None, None), "DS Edusoccer": _N(None, None), "Taurinos de Cayey": _N("Cayey"), "Ponce FC": _N("Ponce"),
}

REGRAS: list[tuple[str, str, int, int]] = [
    (r"minerva( fc)?", "Minerva FC", 1900, 1950), (r"celtics?( fc)?", "Celtics FC", 1900, 1950),
    (r"san juan( fc)?", "Real San Juan FC", 1900, 1930),   # D-119: o San Juan FC de 1915 e 1920 é o Real San Juan
    (r"espana( fc)?", "España FC" + _P, 1900, 1950),
    (r"real san juan( fc| fbc)?", "Real San Juan FC", 1900, 1950), (r"arecibo( fc)?", "Arecibo FC", 1900, 1950),
    (r"america( fc)?", "América FC (Porto Rico)", 1940, 1950), (r"arqueros verdes", "Arqueros Verdes", 1940, 1960),
    (r"santurce( fc)?", "Santurce FC", 1940, 1960), (r"caribes?( fc)?", "Caribes FC", 1940, 1960),
    (r"mill?i?onarios( fc)?", "Millonarios FC", 1950, 1970), (r"suizos( fc)?|diablos rojos", "Suizos FC", 1950, 1970),
    (r"atletico de anasco", "Atlético de Añasco", 1950, 1970), (r"don bosco( fc)?", "Don Bosco" + _P, 1960, 2100),
    (r"deportivo espanol", "Deportivo Español" + _P, 1960, 1970), (r"interguayames( fc)?", "Guayama FC", 1960, 1970),
    (r"(cf |club )?roosevelt( fc| de futbol)?", "Roosevelt FC", 1960, 2005), (r"guayama( fc)?", "Guayama FC", 1970, 2100),
    (r"(caf |academia (de )?)?quintana( fc)?|academia|academica|academia quintana( fc)?", "Academia Quintana", 1970, 2100),
    (r"atletico guayames", "Guayama FC", 1970, 1980), (r"remanso( fc)?", "Remanso FC", 1970, 1990),
    (r"yama sun oil", "YaMa Sun Oil", 1970, 1990), (r"(los )?brujos( de)?( guayama)?", "Guayama FC", 1980, 2000),
    (r"(guayama )?cruz azul( guayama)?", "Guayama FC", 1985, 1995),
    (r"bucaneros de arroyo", "Bucaneros de Arroyo", 1990, 2000),
    (r"(cf |club )?nacional( de)?( carolina)?|carolina", "Nacional de Carolina", 1995, 2004),
    (r"(atleticos |cf )?fraigcomar", "Fraigcomar", 1995, 2100),
    (r"(club |sc )?sporting( de)?( san juan)?|sc san juan", "Sporting San Juan", 1995, 2004),
    (r"(club )?guayacanes( de)?( guayanilla)?|guayanilla", "Guayacanes de Guayanilla", 1995, 2004),
    (r"(cf |club de futbol )?vega alta|maceteros", "Vega Alta FC", 1995, 2004),
    (r"(club (de futbol )?)?atleticos( de)?( rio piedras)?|rio piedras|atletico( de rio piedras)?", "Atléticos de Río Piedras", 1995, 2004),
    (r"piratas|cabo rojo", "Piratas de Cabo Rojo", 1995, 2004),
    (r"balompie lincoln|(club de futbol )?bayamon( lincoln)?|lincoln( bayamon)?", "Bayamón-Lincoln", 1995, 2004),
    (r"cf anasco", "CF Añasco", 1995, 2004), (r"(club )?llaneros( de)?( toa baja)?", "Llaneros de Toa Baja", 1995, 2004),
    (r"(club de futbol |cf )?maunabo", "CF Maunabo", 1995, 2004),   # D-123: o de 2001/02 à parte dos Leones
    (r"(club de futbol )?maunabo|(fc )?leones( de)? maunabo|leones fc maunabo", "Leones de Maunabo", 1995, 2100),
    (r"leones", "Leones de Maunabo", 2013, 2013), (r"leones", "Leones de Maunabo", 2015, 2015),
    (r"(fc )?leones( fc)?( ponce)?", "Leones FC (Ponce)", 2005, 2100),
    (r"huracan(es)?( fc)?( de)?( caguas)?|caguas huracan|bairoa huricanes caguas", "Huracanes de Caguas", 2004, 2012),
    (r"(carolina |puerto rico )?gigantes( fc)?( de)?( carolina)?|(puerto rico )?giants( de carolina)?|carolina gigantes fc",
     "Gigantes de Carolina", 1995, 2100),
    (r"magic( de san juan)?", "Magic de San Juan", 2004, 2006), (r"mayaguez( fc)?", "Mayagüez FC", 2004, 2100),
    (r"vaqueros( de)?( bayamon)?", "Bayamón FC", 1995, 2006),   # D-121: nome de época do Bayamón FC
    (r"atleticos?( de)? levittown( fc)?|levittown|atleticos", "Atléticos de Levittown", 2005, 2100),
    (r"san francisco( guaynabo)?", "San Francisco Guaynabo", 2005, 2008),
    (r"(pachuca )?tornados( de)?( humacao)?( fc)?", "Tornados de Humacao", 1995, 2100), (r"galaxy", "Galaxy (San Juan)", 2005, 2008),
    (r"sevilla( fc)?( puerto rico)?", "Sevilla FC" + _P, 2008, 2100),
    (r"(ca )?river plate( ponce| pr)?", "River Plate Ponce", 2008, 2100),
    (r"atletico( de)? san juan( fc)?|atletico", "Atlético San Juan FC", 2008, 2010),
    (r"(guaynabo )?fluminense( fc)?", "Guaynabo Fluminense", 2008, 2010), (r"bayamon( fc)?", "Bayamón FC", 2009, 2100),
    (r"(pr|puerto rico) united( sporting club| sc)?", "Puerto Rico United", 2010, 2100), (r"united", "Puerto Rico United", 2010, 2010),
    (r"(puerto rico )?islanders", "Puerto Rico Islanders", 2010, 2010), (r"fajardo( fc)?", "Fajardo FC", 2010, 2010),
    (r"(caguas )?criollos( de caguas)?( fc)?", "Criollos de Caguas", 2012, 2100), (r"efbr", "EFBR", 2012, 2100),
    (r"universitarios( fc)?", "Universitarios FC", 2012, 2100), (r"alianza indios yaguez", "Alianza Indios-Yagüez", 2012, 2100),
    (r"yabuco( sual| fc)?", "Yabuco SUAL", 2014, 2015), (r"alianza yabucoena", "Alianza Yabucoeña", 2014, 2100),
    (r"brazilian (sa|soccer academy)", "Brazilian Soccer Academy", 2014, 2100), (r"fenix( sc| fc)?", "Fénix (Vega Baja)", 2014, 2100),
    (r"isabela sc", "Isabela SC", 2014, 2100), (r"koricancha( fc)?", "Koricancha FC", 2014, 2100),
    (r"(spdp )?spartans", "Spartans (San Juan)", 2014, 2100),
    (r"metropolitan( fa| football academy)?", "Metropolitan FA", 2016, 2100), (r"atletico fajardo", "Atlético Fajardo", 2016, 2100),
    (r"ballista( fc)?", "Ballista FC", 2016, 2100), (r"cd barbosa", "CD Barbosa", 2016, 2100),
    (r"leal arecibo( fc)?", "Leal Arecibo FC", 2016, 2100), (r"yabuco isabela( fc)?", "Yabuco Isabela FC", 2016, 2100),
    (r"yabuco( fc)?", "Yabuco SUAL", 2016, 2016),
    (r"caguas sporting( fc)?", "Caguas Sporting FC", 2016, 2100), (r"guaynabo gol", "Guaynabo Gol", 2016, 2100),
    (r"mirabelli( soccer academy)?", "Mirabelli Soccer Academy", 2016, 2100), (r"puerto rico sol", "Puerto Rico Sol", 2016, 2100),
    (r"guaynabo( fc)?", "Guaynabo Gol", 2023, 2023),   # D-122: o "Guaynabo" do Apertura 2023 (o 2023 Clausura não tem)
    (r"guaynabo( fc)?", "Guaynabo FC", 2023, 2100), (r"caribe soccer", "Caribe Soccer", 2016, 2100),
    (r"mk elite", "MK Elite", 2016, 2100), (r"san juan( fc)?", "San Juan FC", 2016, 2100),
    (r"puerto rico surf( sc)?", "Puerto Rico Surf SC", 2016, 2100), (r"ds edusoccer", "DS Edusoccer", 2016, 2100),
    (r"taurinos( eftc)?|escuela de futbol taurinos de cayey", "Taurinos de Cayey", 2016, 2100), (r"ponce( fc)?", "Ponce FC", 2016, 2100),
]

_LIXO = re.compile(r"\s*\([^)]*\)?|\[\[|\]\]")   # cidade entre parênteses: "Academia Quintana (Hato Rey)"


def _regra(k: str, ano: int) -> str | None:
    for rx, exib, a0, a1 in REGRAS:
        if a0 <= ano <= a1 and re.fullmatch(f"(?:{rx})", k):
            return exib
    return None


def clube(nome: str, ano: int, cidade: str | None = None) -> str | None:
    """Nome de exibição do clube para a grafia `nome` numa edição de `ano` (None: não reconhecido)."""
    # "Leones FC (Maunabo)", "Leones FC (Ponce)", "Huracán (Caguas)": a cidade entre parênteses é que diz o clube
    if m := re.match(r"^\s*(?:FC )?Leones(?: FC)?\s*\((Maunabo|Ponce)", nome):
        return "Leones de Maunabo" if m.group(1) == "Maunabo" else "Leones FC (Ponce)"
    # "Diablos Rojos (los Suizos)" (tabela de 1957/58) = Suizos FC, campeão de 1960
    if re.match(r"^\s*Diablos Rojos", nome):
        return "Suizos FC"
    # "Club de Fútbol (Maunabo)", "Club de Fútbol (Vega Alta)" (tabela de 2001/02): o nome é a cidade
    if m := re.match(r"^\s*Club de F.tbol\s*\((Maunabo|Vega Alta)\)", nome):
        if m.group(1) == "Vega Alta":
            return "Vega Alta FC"
        return "CF Maunabo" if ano <= 2004 else "Leones de Maunabo"   # D-123 (PUR1-017)
    return _regra(chave(_LIXO.sub("", nome.strip())), ano)


assert all(e in CLUBES for _, e, _, _ in REGRAS), [e for _, e, _, _ in REGRAS if e not in CLUBES]
