"""Identidade dos clubes da Guiné Equatorial: cada grafia de cada fonte (RSSSF, ogol, Wikipédia) -> um nome de exibição.

- O nome de exibição é o mais usado pela RSSSF recente ("Sony de Elá Nguema", "Leones Vegetarianos", "Deportivo
  Mongomo"). Os nomes genéricos (Real..., Deportivo..., Estrella..., Inter..., Santa..., datas) levam a cidade que a
  RSSSF dá ("Dragón FC de Bata", "The Panther (Luba)", "Real Castel (Mongomo)", "15 de Agosto (Akonibe)") ou, sem
  cidade na fonte, o país ("Santa Rosa (Guiné Equatorial)", "Real Sociedad (Guiné Equatorial)"), para não confundir com
  clubes de outros países.
- Cidade (CLUBES) só quando a RSSSF a dá; sem ela, vazia. O Akonanguí fica sem cidade: a lista de campeões dá Malabo, a
  página de 2008 dá Bata e a de 2018/19 dá Ebebiyin. O Racing de Micomeseng fica em Bata, como na lista.
- Os que mudaram de nome são um só, pelas notas das páginas da RSSSF e pelo escopo aprovado em 23/12/2026:
  Sony de Elá Nguema = CD Elá Nguema (a lista de campeões) = Deportivo Elá Nguema (a tabela de 1990, com o campeão em
  1º); Leones Vegetarianos = Vegetarianos FC; 15 de Agosto = Quince de Agosto (Akonibe); Diablo Rojo de Niefang = UD
  Estrella Roja ("after the season, UD Estrella Roja changed name to Diablo Rojo de Niefang", 2023/24); Futuro Kings =
  Estrellas del Futuro ("Estrellas del Futuro were renamed Futuro Kings after a merger with basketball club Malabo Kings
  BC", 2017/18); Fundación Bata = FC Bata = Fundación FC Bata; Real Equis Balompié = Real X Balompié = Real X de Malabo;
  Café Bank Sportif = Café Band Sportif; Deportivo Unidad = Club Deportivo Atlético Unidad; Águilas Verdes de
  Guadalupe = Águilas de Guadalupe; Nsok-Nsomo = Nzog-Nzomo; Real Castel = Real Castell; Real Bumudi = Real Bomudi;
  Recreativo Lampert = Rec. Lampert; Malabo United = AD Malabo United.
- Separados (sem nota que os ligue): o Deportivo Mongomo, a AD Mongomo (Academia Deportiva de Mongomo) e os Dragons
  Mongomo (só na tabela continental de 1987); a Estrella Roja da tabela insular de 1990 e a UD Estrella Roja (2017/18 em
  diante); a Unión Vesper e o Inter Vesper (2019/20 a 2021/22); a Futuro Kings (dissolvida depois de 2023) e a Estrella
  de Futuro (promovida em 2023); o Real Teka (Lampert) e o Recreativo Lampert.
- O Real Rebola campeão de 1979 ("apparently was dissolved soon afterwards") e o de 1990 e de 2017/18 em diante ficam um
  só: o mesmo nome e o mesmo lugar, e a tabela insular de 1990 mostra o clube em atividade.

REGRAS: (regex sobre a chave do nome, nome de exibição, primeiro ano, último ano), a primeira que casa vale. O ano é o
ano_inicio da temporada.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "comum-africa"))
from rsssf_africa import chave  # noqa: E402

MAL = ("Malabo", "Bioko Norte")
REB = ("Rebola", "Bioko Norte")
LUB = ("Luba", "Bioko Sur")
BAT = ("Bata", "Litoral")
MBI = ("Mbini", "Litoral")
KOG = ("Kogo", "Litoral")
MON = ("Mongomo", "Wele-Nzas")
AKO = ("Akonibe", "Wele-Nzas")
ANI = ("Añisok", "Wele-Nzas")
NSO = ("Nsork", "Wele-Nzas")
EVI = ("Evinayong", "Centro Sur")
NIE = ("Niefang", "Centro Sur")
EBE = ("Ebebiyin", "Kié-Ntem")
NADA = ("", "")

# grafias que não são clube (notas lidas como nome) e o adversário sem nome na página ("The Panther drw ???", 2012):
# ficam de fora
EXATOS: dict[str, str] = {n: "" for n in ("???", "[?]", "?")}
# país dos clubes que não são da Guiné Equatorial
PAIS: dict[str, str] = {}

_DADOS: list[tuple[str, str, tuple[str, str], int, int]] = [
    # --------------------------------------------------------------------------------------------- Bioko (Insular)
    ("Sony de Elá Nguema", r"(?:club deportivo |cd )?(?:sony(?: cf)?(?: de)? )?ela nguema$|sony$|sony de$|"
                           r"deportivo ela nguema$", MAL, 1900, 2100),
    ("Atlético Malabo", r"(?:at|atl|atletico)(?: de)? malabo$", MAL, 1900, 2100),
    ("Café Bank Sportif", r"cafe (?:ban[dk] )?e?sportif$", MAL, 1900, 2100),
    ("Renacimiento FC", r"renac?imiento(?: fc| futbol club)?$|renascimento$", MAL, 1900, 2100),
    ("Leones Vegetarianos", r"(?:leones(?: de)? )?vegetari(?:an)?os(?: fc)?$|leones vegetarianos(?: fc)?$", MAL, 1900, 2100),
    ("Deportivo Unidad (Malabo)", r"(?:club deportivo atletico |cd atletico |dep |dvo |deportivo )?unidad$", MAL, 1900, 2100),
    ("The Panther (Luba)", r"(?:the |el )?(?:panther|phanter|panter)(?: fc| club futbol| cf)?(?: luba)?$", LUB, 1900, 2100),
    ("Atlético Semu", r"(?:at |atletico )?semu(?: fc)?$", MAL, 1900, 2100),
    ("Real Equis Balompié (Malabo)", r"(?:ad |asociacion deportiva )?real (?:equis|x)(?: balompie| balon pie| de malabo)?$", MAL,
     1900, 2100),
    ("Cano Sport Academy", r"cano sport(?: academy)?$", MAL, 1900, 2100),
    ("Real Rebola", r"real rebola(?: fc)?$", REB, 1900, 2100),
    ("Deportivo UNGE", r"deportivo unge$", NADA, 1900, 2100),
    ("Rayo Lasser", r"rayos? las+er$", NADA, 1900, 2100),
    ("Santa Rosa (Guiné Equatorial)", r"santa rosa(?: fc)?$", NADA, 1900, 2100),
    ("Inter Junior (Guiné Equatorial)", r"inter junior$", NADA, 1900, 2100),
    ("Ateneo FC (Guiné Equatorial)", r"ateneo(?: fc| futbol club)?$", NADA, 1900, 2100),
    ("Deportivo Ebenezer", r"(?:deportivo |dvo )?ebenezer(?: fc)?$", NADA, 1900, 2100),
    ("San Kuma Sport", r"san kuma(?: sport)?$", NADA, 1900, 2100),
    ("Once Esperanzas (Guiné Equatorial)", r"(?:once|11) esperanzas?$", NADA, 1900, 2100),
    ("Lavis FC de Ekuku", r"lavis(?: fc)?(?: de)?(?: ekuku)?$", NADA, 1900, 2100),
    ("Recreativo Lampert", r"(?:recreativo|rec) lampert$", NADA, 1900, 2100),
    ("Real Teka (Lampert)", r"real teka(?: fc)?(?: lampert)?$", NADA, 1900, 2100),
    ("UD Santa María (Guiné Equatorial)", r"(?:ud |union deportiva )?santa maria$", NADA, 1900, 2100),
    ("Ceiba FC (Guiné Equatorial)", r"ceiba(?: fc)?$", NADA, 1900, 2100),
    ("Santa Isabel FC (Guiné Equatorial)", r"santa isabel(?: fc)?$", NADA, 1900, 2100),
    ("Malabo United", r"(?:ad )?malabo united(?: fc)?$", MAL, 1900, 2100),
    ("Nueva Zaragoza (Sampaka)", r"nueva zaragoza(?: sampaka)?$", NADA, 1900, 2100),
    ("Sport Pison", r"sport pison$", NADA, 1900, 2100),
    ("Sporting de Guinea Ecuatorial", r"sporting de g ?e$|sporting de guinea ecuatorial$", NADA, 1900, 2100),
    ("AD Abuela Mercedes Machindi", r"ad abuela mercedes(?: m|machindi)?$", NADA, 1900, 2100),
    ("San Francisco FC (Guiné Equatorial)", r"san francisco(?: fc)?$", NADA, 1900, 2100),
    ("Catedral FC (Guiné Equatorial)", r"catedral(?: fc)?$", NADA, 1900, 2100),
    ("Mongomeyen", r"m[ao]ngomeyen$", NADA, 1900, 2100),
    # (a tabela insular de 1990: Lage, Libertad, Estrella Roja, Real Basakato, AS Junior, GCHQ, Bariobe)
    ("Lage", r"lage$", NADA, 1900, 2100),
    ("Libertad (Guiné Equatorial)", r"libertad$", NADA, 1900, 2100),
    ("Estrella Roja (1990)", r"estrella roja$", NADA, 1900, 2000),
    ("Real Basakato", r"real basakato$", ("Basakato", "Bioko Sur"), 1900, 2100),
    ("AS Junior (Guiné Equatorial)", r"as junior$", NADA, 1900, 2100),
    ("GCHQ", r"gchq$", NADA, 1900, 2100),
    ("Bariobe", r"bariobe$", NADA, 1900, 2100),
    # ------------------------------------------------------------------------------------------- Continente (Río Muni)
    ("Deportivo Mongomo", r"(?:club |cd )?(?:deportivo|dep|dvo)(?: de)? mongomo$", MON, 1900, 2100),
    ("AD Mongomo", r"(?:ad|academia deportiva)(?: de)? mongomo$", MON, 1900, 2100),
    ("Akonanguí FC", r"(?:fc )?akonangui(?: fc| futbol club| f o)?(?: or nato de akurema)?$", NADA, 1900, 2100),
    ("Dragón FC de Bata", r"dragon(?:s)?(?: fc| cf| club futbol| futbol club)?(?: de)?(?: bata)?$", BAT, 1900, 2100),
    ("Racing de Micomeseng", r"racing(?: football club| fc)?(?: de)?(?: micom(?:i?n?s|es)eng)?$", BAT, 1900, 2100),
    ("15 de Agosto (Akonibe)", r"(?:fc )?(?:quince|quinze|15)(?: de)? agosto(?: de)?(?: akonibe)?$|akonibe$", AKO, 1900, 2100),
    ("Fundación Bata", r"fundacion(?: fc)? bata$|fc bata$", BAT, 1900, 2100),
    ("Unión Vesper", r"union vesper(?: de bata)?$", BAT, 1900, 2100),
    ("Inter Vesper", r"inter vesper$", NADA, 1900, 2100),
    ("Estrella de Añisok", r"estrella(?: de)? an[iy][sz]ok$", ANI, 1900, 2100),
    ("Real Boncoro de Kogo", r"real bon[ck]oro(?: fc| de kogo)?$", KOG, 1900, 2100),
    ("Deportivo Evinayong", r"deportivo(?: de)? evinayong$", EVI, 1900, 2100),
    ("Real Sanidad (Evinayong)", r"real sanidad(?: de)?(?: evinayong| ndjong melen bata)?$", EVI, 1900, 2100),
    ("San Pedro Claver (Ebebiyin)", r"san pedro claver[t]?(?: de)?(?: ebebiyin)?$", EBE, 1900, 2100),
    ("Águilas Verdes de Guadalupe", r"aguilas(?: verdes)?(?: de)?(?: guadalupe)?$", BAT, 1900, 2100),
    ("Robella Inter", r"robella inter(?: fc)?(?: de bata)?$", BAT, 1900, 2100),
    ("AD Mesi Nkulu", r"(?:ad|academia deportiva)(?: de)? mesi nkulu(?: de)?(?: ebibeyin| ebebiyin)?$|mesi nkulu$", EBE,
     1900, 2100),
    ("Nsok-Nsomo FC", r"n[sz]o[kg] n[sz]omo(?: fc| futbol club)?(?: de mbini)?$", MBI, 1900, 2100),
    ("Real Castel (Mongomo)", r"real castell?(?: de mongomo)?$", MON, 1900, 2100),
    ("Atlético Campo Amor", r"(?:at |atl |atletico )?campo amor(?: fc)?$", NADA, 1900, 2100),
    ("San Pablo de Nsork", r"san pablo(?: de)?(?: nsork)?$|nsork$", NSO, 1900, 2100),
    ("Atlético Bata", r"(?:at |atletico )bata(?: fc)?$", BAT, 1900, 2100),
    ("Futuro Kings", r"(?:est|estrellas?)(?: del)? futuro$|futuro kings(?: fc)?(?: de mongomo)?$", MON, 2016, 2016),
    ("Futuro Kings", r"futuro kings(?: fc)?(?: de mongomo)?$", MON, 1900, 2100),
    ("Estrella de Futuro (Guiné Equatorial)", r"estrellas? (?:de|del) futuro$", NADA, 2017, 2100),
    ("Real Bumudi (Guiné Equatorial)", r"real b[ou]mudi$", NADA, 1900, 2100),
    ("Inter Dimbala", r"inter dimbala(?: fc)?$", NADA, 1900, 2100),
    ("Deportivo Niefang", r"(?:deportivo |dvo )?niefang$", NIE, 1900, 2100),
    ("Diablo Rojo de Niefang", r"(?:ud )?estrella roja$|diablo rojo(?: de)?(?: niefang)?$", NIE, 2001, 2100),
    ("Deportivo Anoney", r"deportivo anoney$", NADA, 1900, 2100),
    ("Hacia Club Mbedumu", r"hacia(?: club)?(?: mbedumu)?$", NADA, 1900, 2100),
    ("Inter Litoral (Guiné Equatorial)", r"inter litt?oral(?: academy)?$", NADA, 1900, 2100),
    ("Bata City Sport", r"bata city(?: sport)?$", BAT, 1900, 2100),
    ("EDSA", r"edsa$|equatorial dreams sport academy$", NADA, 1900, 2100),
    ("Akurenam FC", r"akurenam(?: fc)?$", ("Akurenam", "Centro Sur"), 1900, 2100),
    ("Real Sociedad (Guiné Equatorial)", r"real sociedad(?: fc)?$", NADA, 1900, 2100),
]

CLUBES: dict[str, tuple[str, str]] = {nome: lugar for nome, _, lugar, _, _ in _DADOS}
REGRAS: list[tuple[str, str, int, int]] = [(rx, nome, a0, a1) for nome, rx, _, a0, a1 in _DADOS]


def _regra(k: str, ano: int) -> str | None:
    for rx, nome, a0, a1 in REGRAS:
        if a0 <= ano <= a1 and re.match(rf"^(?:{rx})", k):
            return nome
    return None


def clube(nome: str, ano: int, cidade: str | None = None) -> str | None:
    """Nome de exibição do clube para a grafia `nome` numa edição de `ano` (None: não reconhecido). O parêntese do fim
    ("Real Teka FC (Lampert)", "Diablo Rojo (Niefang)") vale primeiro como parte do nome; sem regra assim, sai."""
    if not nome:
        return None
    if nome.strip() in EXATOS:
        return EXATOS[nome.strip()] or None
    nome = re.sub(r"\s*\[[^\]]*\]", " ", nome)
    nome = re.sub(r"\s*\(\?!?\)", "", nome)
    nome = re.sub(r"[*.]+$", "", nome).strip()
    if cidade:
        if (r := _regra(chave(f"{nome} {cidade}"), ano)):
            return r
    if "(" in nome and (r := _regra(chave(nome), ano)):
        return r
    nome = re.sub(r"\s*\([^)]*\)\s*$", "", nome)
    nome = re.sub(r"\s*\([^)]*\)\s*$", "", nome)
    nome = re.sub(r"\s+(FC|SC|CF)$", "", nome)
    return _regra(chave(nome), ano)
