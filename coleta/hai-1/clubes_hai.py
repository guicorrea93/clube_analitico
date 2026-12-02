"""Identidade dos clubes da 1ª divisão do Haiti: cada grafia -> nome de exibição único no mundo.

Regras (docs/coleta/plano-de-coleta.md, seção 2.2), decididas em 02/12/2026:
- nome pelo qual o clube é conhecido (Racing Club Haïtien, Violette, Aigle Noir, FICA, Tempête, Baltimore, Don Bosco), com
  as grafias e siglas das páginas ("Racing CH", "Racing G", "ASCAR", "ASGG", "ASSL", "USR", "PNH");
- o mesmo clube: Association Sportive Capoise (Coupe Vincent) / AS Capoise; Victory Sportif Club / Victory SC / Victory FC
  (a página de 2013 diz Jacmel: tratado como o mesmo); US Frères / Frères; AS Saint-Louis du Nord / St-Louis; AS Petit-Goâve
  (2013) / Petit-Goâve FC;
- clubes diferentes: Racing Club Haïtien (Port-au-Prince) e Racing FC (Gonaïves); AS Capoise e JS Capoise (Cap-Haïtien);
  Aigle Noir (Port-au-Prince) e Aigle Rouge (Gonaïves);
- nome que já existe no banco ou em outro pacote: a cidade (conferido com o banco, os pacotes e o teste de carga).

REGRAS: (regex sobre a chave do nome, nome de exibição, primeiro ano, último ano), a primeira que casa vale.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "comum-concacaf"))
from rsssf_concacaf import chave  # noqa: E402

PP, OU = "Port-au-Prince", "Ouest"
_N = {  # nome de exibição -> (cidade, departamento)
    "Racing Club Haïtien": (PP, OU), "Violette": (PP, OU), "Aigle Noir": (PP, OU), "Victory": (PP, OU),
    "Excelsior Club": (PP, OU), "Hatüey Bacardi Club": (PP, OU), "Etoile Haïtienne": (PP, OU),
    "AS Capoise": ("Cap-Haïtien", "Nord"), "FICA": ("Cap-Haïtien", "Nord"), "Union des Sociétés Artibonitiennes": ("Gonaïves", "Artibonite"),
    "USS Saint-Marc": ("Saint-Marc", "Artibonite"), "Don Bosco": ("Pétion-Ville", OU), "Tempête": ("Saint-Marc", "Artibonite"),
    "Baltimore": ("Saint-Marc", "Artibonite"), "Aigle Rouge": ("Gonaïves", "Artibonite"), "Racing des Gonaïves": ("Gonaïves", "Artibonite"),
    "Roulado": ("La Gonâve", OU), "Cavaly": ("Léogâne", OU), "Valencia de Léogâne": ("Léogâne", OU),
    "AS Mirebalais": ("Mirebalais", "Centre"), "América des Cayes": ("Les Cayes", "Sud"), "Juventus des Cayes": ("Les Cayes", "Sud"),
    "Real Hope": ("Cap-Haïtien", "Nord"), "Arcahaie": ("Arcahaie", OU), "Ouanaminthe": ("Ouanaminthe", "Nord-Est"),
    "Cosmopolites": ("Delmas", OU), "Triomphe": ("Liancourt", "Artibonite"), "Petit-Goâve": ("Petit-Goâve", OU),
    "AS Carrefour": ("Carrefour", OU), "Zénith": ("Cap-Haïtien", "Nord"), "Dynamite": ("Saint-Marc", "Artibonite"),
    "US Frères": ("Pétion-Ville", OU), "Carioca": (PP, OU), "AS Grand-Goâve": ("Grand-Goâve", OU),
    "AS Rive Artibonitienne": ("Saint-Marc", "Artibonite"), "AS Saint-Louis du Nord": ("Saint-Louis du Nord", "Nord-Ouest"),
    "ASPDIF": ("Aquin", "Sud"), "AS Sud-Est": ("Jacmel", "Sud-Est"), "US Rivartibonitienne": ("Saint-Marc", "Artibonite"),
    "Police Nationale d'Haïti": (PP, OU), "JS Capoise": ("Cap-Haïtien", "Nord"), "Inter de Grand-Goâve": ("Grand-Goâve", OU),
    "Racine": ("Gros-Morne", "Artibonite"), "US Lajeune": ("Pignon", "Nord"), "Eclair": ("Gonaïves", "Artibonite"),
    "Amateur": (PP, OU), "Topez": (PP, OU), "Riviera": ("Les Cayes", "Sud"), "Juvens": ("Jérémie", "Grand'Anse"),
    "Ajax des Cayes": ("Les Cayes", "Sud"), "Bélier": ("Cap-Haïtien", "Nord"), "Vertières": ("Cap-Haïtien", "Nord"),
    "ASD": ("", "Nord"),   # 1992/93, grupo norte; a página só dá a sigla
}
CLUBES: dict[str, tuple[str, str, str]] = {k: (c, d, "HAI") for k, (c, d) in _N.items()}

REGRAS: list[tuple[str, str, int, int]] = [
    (r"racing( club)? (ch|haitien)|racing ch", "Racing Club Haïtien", 1930, 2100),
    (r"racing (fc|g|des gonaives)?|racing", "Racing des Gonaïves", 1985, 2100),
    (r"violette( ac| athletique club)?", "Violette", 1930, 2100), (r"aigle ?noir( ac| athletique club)?", "Aigle Noir", 1930, 2100),
    (r"victory( sportif club| sc| fc)?", "Victory", 1950, 2100), (r"excelsior( club)?", "Excelsior Club", 1930, 2100),
    (r"hatuey bacardi club", "Hatüey Bacardi Club", 1940, 1955), (r"etoile haitienne", "Etoile Haïtienne", 1930, 1965),
    (r"(association sportive |as )?capoise|asc", "AS Capoise", 1930, 2100), (r"fica", "FICA", 1985, 2100),
    (r"union des societes artibonitiennes", "Union des Sociétés Artibonitiennes", 1930, 1935),
    (r"uss saint marc", "USS Saint-Marc", 1940, 1950), (r"don bosco( fc)?", "Don Bosco", 1950, 2100),
    (r"tempete( fc)?", "Tempête", 1985, 2100), (r"baltimore( sc| fc)?", "Baltimore", 1990, 2100),
    (r"aigle rouge( des gonaives)?", "Aigle Rouge", 1985, 1995), (r"roulado( fc)?", "Roulado", 1990, 2100),
    (r"cavaly( as)?", "Cavaly", 1985, 2100), (r"valencia( fc)?", "Valencia de Léogâne", 1985, 2100),
    (r"(as )?mirebalais", "AS Mirebalais", 2000, 2100), (r"america( fc| des cayes)?", "América des Cayes", 2005, 2100),
    (r"juventus( fc| des cayes)?", "Juventus des Cayes", 2010, 2100),
    (r"real hope( f(ootball)? acad(emy)?)?", "Real Hope", 2010, 2100), (r"arcahaie( fc)?", "Arcahaie", 2015, 2100),
    (r"ouanaminthe( fc)?", "Ouanaminthe", 2010, 2100), (r"cosmopolites( sc)?", "Cosmopolites", 2015, 2100),
    (r"triomphe( fc)?", "Triomphe", 1995, 2100), (r"(as )?petit goave( fc)?", "Petit-Goâve", 2010, 2100),
    (r"(as )?(de )?carrefour|ascar", "AS Carrefour", 2000, 2015), (r"zenith( ac)?", "Zénith", 1995, 2015),
    (r"dynamite( ac)?", "Dynamite", 1995, 2015), (r"(us )?freres", "US Frères", 2000, 2010), (r"carioca( fc)?", "Carioca", 1995, 2010),
    (r"(as )?grand ?goave|asgg", "AS Grand-Goâve", 1995, 2010), (r"(as )?rive artibonitienne|asr", "AS Rive Artibonitienne", 2005, 2010),
    (r"(as )?saint ?louis( du nord)?|st louis|assl", "AS Saint-Louis du Nord", 2005, 2015), (r"aspdif", "ASPDIF", 2005, 2015),
    (r"(as )?sud est|asse", "AS Sud-Est", 2015, 2020), (r"(us )?rivartibonitienne|usr", "US Rivartibonitienne", 2015, 2100),
    (r"police nationale d ?haiti|pnh", "Police Nationale d'Haïti", 2010, 2020), (r"asd", "ASD", 1990, 1995), (r"js capoise|jsc", "JS Capoise", 1990, 2015),
    (r"inter( gg| de grand goave)?", "Inter de Grand-Goâve", 2010, 2020), (r"racine( fc| gm)?", "Racine", 2010, 2020),
    (r"(us )?lajeune", "US Lajeune", 2010, 2020), (r"eclair( ac)?", "Eclair", 1985, 2020), (r"amateur", "Amateur", 1995, 2005),
    (r"topez( fc)?", "Topez", 1995, 2005), (r"riviera", "Riviera", 1985, 1995), (r"juvens", "Juvens", 1985, 1995),
    (r"ajax", "Ajax des Cayes", 1985, 1995), (r"belier", "Bélier", 1985, 1995), (r"vertieres", "Vertières", 1985, 1995),
]
_LIXO = re.compile(r"\[\[|\]\]")


def _regra(k: str, ano: int) -> str | None:
    for kk in (k, re.sub(r"^(club deportivo|c ?d|f ?c|club) ", "", k)):
        for rx, exib, a0, a1 in REGRAS:
            if a0 <= ano <= a1 and re.fullmatch(f"(?:{rx})", kk):
                return exib
    return None


def clube(nome: str, ano: int, cidade: str | None = None) -> str | None:
    """Nome de exibição do clube para a grafia `nome` numa edição de `ano` (None: não reconhecido)."""
    n = _LIXO.sub("", nome.strip())
    return _regra(chave(re.sub(r"\s*\([^)]*\)", "", n)), ano) or _regra(chave(re.sub(r"[()]", "", n)), ano)


assert all(e in CLUBES for _, e, _, _ in REGRAS), [e for _, e, _, _ in REGRAS if e not in CLUBES]
