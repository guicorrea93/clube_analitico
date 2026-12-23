"""Identidade dos clubes da Guiné-Bissau: cada grafia de cada fonte (RSSSF, ogol, Wikipédia) -> um nome de exibição.

- O nome de exibição é o de hoje ou o mais usado pela RSSSF recente, com a cidade ("Benfica de Bissau", "Sporting de
  Bafatá", "Os Balantas de Mansôa"); os nomes genéricos levam a cidade mesmo sem colisão hoje com outro país.
- Os que mudaram de nome são um só, pelas notas da lista de participantes das páginas da RSSSF:
  Sporting da Guiné-Bissau = Sporting Clube de Bissau ("later renamed Sporting Clube da Guiné-Bissau"); Mavegro FC =
  Ténis Clube de Bissau ("On Dec 13, 1994 renamed Mavegro Futebol Clube"; nas divisões de baixo, de 2021/22 em diante,
  joga como "Fidjus di Bideras - Ténis Clube de Bissau"); Nuno Tristão de Bula = Bula FC ("On 18/12/2007 Bula Futebol
  Clube renamed Nuno Tristão FC which was its original name"); Estrela Negra de Bolama = Bombeiros Voluntários de Bolama
  ("later renamed Club de Regatas de Estrela Negra de Bolama"); Estrela Negra de Bissau = FARP ("FARP ... later renamed
  Grupo Desportivo, Recreativo e Cultural Estrela Negra de Bissau"); FC Quínara = FC Buba ("older name Futebol Clube de
  Buba"); Desportivo de Gabú = CDR Gabú (Clube Desportivo e Recreativo de Gabú); FC Cuntum = Cavalos Brancos de Cuntum
  ("Futebol Clube Cavalos Brancos de Cuntum"); Tigres de Fronteira = Tigres de São Domingos ("Tigres de Fronteira, São
  Domingos"); Bijagós FC = Tubarões de Bubaque ("Bijagós Futebol Clube [aka Tubarões]", Bubaque); Os Arados de Nhacra =
  Desportivo Arados de Nhacra.
- Separados (sem nota que os ligue): o Ingoré de 1995 a 1997 e a Académica de Ingoré (2011/12 a 2013); os Tubarões de
  Canhabaque e os de Darsalame (das divisões de baixo) e o Bijagós FC de Bubaque.
- Nomes curtos das páginas antigas (1990/91 a 1997, 2002 e 2010/11): "Sporting" é o Sporting de Bissau (o de Bafatá é
  "Sp. Bafatá" ou "Bafatá"); "Benfica" o de Bissau; "Estrela Negra" sozinho, o de Bissau; "Atlético" e "Bissorã", o
  Atlético de Bissorã; "Porto" é o Portos de Bissau.

REGRAS: (regex sobre a chave do nome, nome de exibição, primeiro ano, último ano), a primeira que casa vale. O ano é o
ano_inicio da temporada.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "comum-africa"))
from rsssf_africa import chave  # noqa: E402

BIS = ("Bissau", "Sector Autónomo de Bissau")
BAF = ("Bafatá", "Bafatá")
BMB = ("Bambadinca", "Bafatá")
CTB = ("Contuboel", "Bafatá")
GAB = ("Gabú", "Gabú")
SON = ("Sonaco", "Gabú")
BOL = ("Bolama", "Bolama-Bijagós")
BUB = ("Bubaque", "Bolama-Bijagós")
BUL = ("Bula", "Cacheu")
CAN = ("Canchungo", "Cacheu")
CAC = ("Cacheu", "Cacheu")
ING = ("Ingoré", "Cacheu")
PEL = ("Pelundo", "Cacheu")
SDO = ("São Domingos", "Cacheu")
MSO = ("Mansôa", "Oio")
MSB = ("Mansabá", "Oio")
BSR = ("Bissorã", "Oio")
FAR = ("Farim", "Oio")
BIN = ("Binar", "Oio")
NHA = ("Nhacra", "Oio")
BUBA = ("Buba", "Quínara")
TIT = ("Tite", "Quínara")
CAT = ("Catió", "Tombali")
CCN = ("Cacine", "Tombali")
CUB = ("Cubucaré", "Tombali")
PRA = ("Prabis", "Biombo")
NADA = ("", "")

# grafias que não são clube (notas lidas como nome): ficam de fora
EXATOS: dict[str, str] = {}
# país dos clubes que não são da Guiné-Bissau
PAIS: dict[str, str] = {}

_DADOS: list[tuple[str, str, tuple[str, str], int, int]] = [
    # ---------------------------------------------------------------------------------------------------- Bissau
    ("Sporting da Guiné-Bissau", r"(?:sp|sporting)(?: clube)?(?: da| de| do)? (?:guine bissau|bissau|gb|cb)(?: bissau)?$|"
                                 r"sporting$", BIS, 1900, 2100),
    ("Benfica de Bissau", r"(?:sport )?(?:bissau e )?benfica(?: de| do)?(?: bissau)?$|sb benfica$|sport bissau e benfica$",
     BIS, 1900, 2100),
    ("UDIB", r"udib(?: bissau)?$|uniao desportiva internacional(?: de)?(?: bissau)?$|internacional$|uniao(?: de)? bissau$", BIS, 1900, 2100),
    ("Portos de Bissau", r"(?:sport clube dos |sport |sc |sp )?portos?(?: de| do)?(?: bissau)?$", BIS, 1900, 2100),
    ("Ajuda Sport Clube", r"ajuda(?: sport| sporting)?(?: clube| sc| c)?(?: de)?(?: bissau)?$", BIS, 1900, 2100),
    ("Mavegro FC", r"(?:fc |futebol clube )?mavegro(?: fc| futebol clube)?(?: de)?(?: bissau)?$|"
                   r"tenis clube(?: de)?(?: bissau)?$|fc tenis clube(?: de)?(?: bissau)?$", BIS, 1900, 2100),
    ("Estrela Negra de Bissau", r"(?:gdrc |grupo desportivo recreativo e cultural )?(?:estrela negra|est negra|en)(?: de| da)?"
                                r" bissau$|farp$|gdrc farp$|estrela negra$", BIS, 1900, 2100),
    ("Flamengo de Pefine", r"flamengo(?: fc| futebol clube)?(?: de)?(?: pefine)?(?: fc)?$", BIS, 1900, 2100),
    ("FC Cuntum", r"(?:fc |futebol clube )?(?:de )?(?:cavalos brancos(?: de)? )?cuntum(?: fc| futebol clube)?$|"
                  r"(?:fc )?cavalos brancos(?: de)?(?: cuntum)?$", ("Cuntum", "Sector Autónomo de Bissau"), 1900, 2100),
    ("Cupelum FC", r"cupelum(?: fc| futebol clube)?(?: de cima)?$", ("Cupelum de Cima", "Sector Autónomo de Bissau"),
     1900, 2100),
    ("FC Cumura", r"(?:fc |futebol clube )?(?:de )?cumura$", ("Cumura", "Sector Autónomo de Bissau"), 1900, 2100),
    ("Jagudis", r"jagudis$", BIS, 1900, 2100),
    ("Agril", r"agril$", BIS, 1900, 2100),
    ("Blofib", r"blofib$", BIS, 1900, 2100),
    ("Prabis", r"prabis$", PRA, 1900, 2100),
    # ---------------------------------------------------------------------------------------------------- Bafatá
    ("Sporting de Bafatá", r"(?:sp|sc|sporting)(?: clube)?(?: de| do)? bafata$|bafata$", BAF, 1900, 2100),
    ("Háfia FC de Bafatá", r"hafia(?: fc| futebol club| futebol clube)?(?: de)?(?: bafata)?$", BAF, 1900, 2100),
    ("Lagartos de Bambadinca", r"(?:os )?lagartos(?: fc| futebol clube)?(?: de)?(?: bambadinca)?$|bambadinca$", BMB,
     1900, 2100),
    ("Contuboel", r"(?:cd )?contuboel$", CTB, 1900, 2100),
    # ------------------------------------------------------------------------------------------------------ Gabú
    ("Desportivo de Gabú", r"(?:clube |c )?(?:cdr|gdr|desp|desportivo|clube desportivo(?: e)? recreativo)(?: de)? gabu$|"
                           r"gabu$", GAB, 1900, 2100),
    ("FC Sonaco", r"(?:fc |futebol clube )?(?:de )?sonaco$", SON, 1900, 2100),
    # ----------------------------------------------------------------------------------------------------- Bolama
    ("Estrela Negra de Bolama", r"(?:club de regatas(?: de)? )?(?:estrela negra|est negra|en)(?: de| da)? bolama$|"
                                r"bombeiros(?: voluntarios)?(?: de)?(?: bolama)?$|bolama$", BOL, 1900, 2100),
    ("Bijagós FC", r"(?:fc )?bijagos(?: fc| futebol clube)?(?: bubaque)?$|tubaroes(?: fc)?(?: bubaque)?(?: bijagos)?$",
     BUB, 1900, 2100),
    # ----------------------------------------------------------------------------------------------------- Cacheu
    ("Nuno Tristão de Bula", r"(?:nuno tristao|nt)(?: fc| futebol clube)?(?: de)?(?: bula)?$|bula(?: fc| futebol clube)?$",
     BUL, 1900, 2100),
    ("FC Canchungo", r"(?:fc |futebol clube )?(?:de )?c(?:an|ant)chungo$", CAN, 1900, 2100),
    ("FC Pelundo", r"(?:fc |futebol clube )?(?:de )?pelundo$", PEL, 1900, 2100),
    ("Tigres de Fronteira", r"(?:fc )?tigres?(?: de)?(?: fronteira)?(?: de)?(?: sao domingos)?$", SDO, 1900, 2100),
    ("Académica de Ingoré", r"academica(?: de)? ingore$", ING, 1900, 2100),
    ("Ingoré", r"ingore$", ING, 1900, 2100),
    ("Cacheu", r"cacheu$", CAC, 1900, 2100),
    # -------------------------------------------------------------------------------------------------------- Oio
    ("Os Balantas de Mansôa", r"(?:clube de futebol |cf )?(?:os )?balantas(?: de)?(?: mansoa)?$", MSO, 1900, 2100),
    ("ADR Mansabá", r"(?:adr|desp|desportivo|adr desportivo|associacao desportiva e recreativa)?(?: de)? ?mansaba$", MSB, 1900, 2100),
    ("Atlético de Bissorã", r"(?:atletico|at)(?: clube)?(?: de)?(?: bissora)?$|bissora$", BSR, 1900, 2100),
    ("Desportivo de Farim", r"(?:cdr |desp |desportivo |desportivo recreativo cultural |clube desportivo e recreativo )?"
                            r"(?:de )?farim$", FAR, 1900, 2100),
    ("Binar FC", r"binar(?: fc| futebol clube)?$", BIN, 1900, 2100),
    ("Os Arados de Nhacra", r"(?:desportivo )?(?:os )?arr?ados?(?: fc| futebol clube)?(?: de)?(?: nhacra)?$|nhacra$|afc(?: de)? nhacra$", NHA,
     1900, 2100),
    # ---------------------------------------------------------------------------------------------- Quínara e Tombali
    ("FC Quínara", r"(?:fc )?(?:de )?quinara(?: fc)?$|(?:fc )?(?:de )?buba$", BUBA, 1900, 2100),
    ("Tite", r"tite$", TIT, 1900, 2100),
    ("FC Tombali", r"(?:fc )?tombali$", CAT, 1900, 2100),
    ("Massaf SC de Cacine", r"massaf(?: sc| sport clube)?(?: de)?(?: cacine)?$", CCN, 1900, 2100),
    ("Estrela de Cantanhez", r"(?:est|estrela)(?: de)? cantanhe[zs](?: fc| futebol clube)?$", CUB, 1900, 2100),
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
    ("Nuno Tristão Futebol Clube (Bula)", "FC Cavalos Brancos (Cuntum)") vale primeiro como parte do nome; sem regra
    assim, sai."""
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
    nome = re.sub(r"\s+(FC|SC|C)$", "", nome)
    return _regra(chave(nome), ano)
