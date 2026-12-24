"""Identidade dos clubes da Zâmbia: cada grafia de cada fonte (RSSSF, Wikipédia) -> um nome de exibição.

- o nome de exibição é o nome mais usado (a RSSSF recente: "Nkana", "Zesco United", "Power Dynamos");
- as páginas abreviam e erram a grafia ("Kabwe W", "Power Dyn", "Poer Dynamos", "Nchanga Ranchers", "N Kana Red D",
  "Nkwiza", "Nadola Wanderers", "Roan Unted"): cada grafia na regra do clube; o nome da cidade sozinho é o clube dela
  ("Kabwe" = Kabwe Warriors, "Mufulira" = Mufulira Wanderers, "Ndola" = Ndola United, "Kalulushi" = Kalulushi Modern
  Stars, "Nchanga" = Nchanga Rangers, "Roan" = Roan United);
- o mesmo clube com outro nome é um só (decisão D-29 a): Nkana = Nkana FC = Nkana Red Devils = Rhokana (Rokana) United
  (a lista da RSSSF: "Nkana FC [includes Nkana Red Devils]"); Green Buffaloes = Zambia Army ("[includes Zambia Army]");
  Profund Warriors = Profound Warriors; Railway Express = Rail Express; Green Eagles de Kabwe (2008) e de Choma (2011 em
  diante) = Green Eagles; Kabwe Youth Academy = Kabwe Youth Soccer Academy; FC MUZA = MUZA;
- trocas de nome juntadas pela decisão D-106 (ZAM1-D1, opção A, 16/12; o nome da época vai no nomes_fonte como
  "epoca:", importar.EPOCAS): Broken Hill Warriors (até 1965) = Kabwe Warriors (zamb65 "later renamed Kabwe Warriors");
  Bancroft North End (até 1964) = Konkola Blades (zambianfootball.co.zm "now called Konkola Blades"); Profund Warriors
  (até 2011) = NAPSA Stars (zamb2012 "Profund Warriors were renamed NAPSA Stars"); FC Leopards (2025/26) = Prison
  Leopards (zamb2026 "Prison Leopards were renamed FC Leopards"); Chibuluma Modern Stars (2001) = Kalulushi Modern Stars
  (zamb01 "new name for Kalulushi Modern Stars"); Lusaka Celtic (até 2006) = Kafue Celtic (zamb2010 "Lusaka Celtic
  moved to Kafue and were renamed Kafue Celtic");
- separados pela mesma decisão (os dois na mesma temporada): Ndola FC (1962, clube "só de brancos") e Ndola United; Nkwiza
  (Kitwe, 2000) e Nkwazi (Lusaka, da polícia: "Relegated: ... Nkwazi" e "Promoted: ... Nkhwiza (Kitwe)" em zamb99);
- ficaram separados (sem fonte que os junte): City of Lusaka e Lusaka City Council; Circuit Chiefs (1994) e Circuit City
  (2019); Prison Leopards e Nakambala Leopards.

REGRAS: (regex sobre a chave do nome, nome de exibição, primeiro ano, último ano), a primeira que casa vale. O ano é o
ano_inicio da temporada.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "comum-africa"))
from rsssf_africa import chave  # noqa: E402

LUS = ("Lusaka", "Lusaka")
KIT = ("Kitwe", "Copperbelt")
NDO = ("Ndola", "Copperbelt")
KAB = ("Kabwe", "Central")
MUF = ("Mufulira", "Copperbelt")
CHI = ("Chingola", "Copperbelt")
LUA = ("Luanshya", "Copperbelt")
KAL = ("Kalulushi", "Copperbelt")
CHL = ("Chililabombwe", "Copperbelt")
CHO = ("Choma", "Southern")
MAZ = ("Mazabuka", "Southern")
NADA = ("", "")

_F = r"(?: fc)?"
# nome de exibição -> regex (sobre a chave do nome, com o parêntese da cidade quando há), cidade e região, anos
_DADOS: list[tuple[str, str, tuple[str, str], int, int]] = [
    ("Nkana", r"(?:n ?kana|rh?okana)(?: (?:fc|red d(?:evils)?|united))?(?: kitwe)?$", KIT, 1900, 2100),
    ("Green Buffaloes", r"(?:green )?buffaloes(?: lusaka)?$|zambia army(?: lusaka)?$", LUS, 1900, 2100),
    ("Power Dynamos", r"po[w]?er(?: dyn(?:amos)?)?(?: kitwe)?$", KIT, 1900, 2100),
    ("Lusaka Dynamos", r"lu[sk]aka dynamos$", LUS, 1900, 2100),
    ("Zesco United", r"zesco united(?: ndola)?$", NDO, 1900, 2100),
    ("Zanaco", r"zanaco(?: lusaka)?$", LUS, 1900, 2100),
    ("Red Arrows", r"red arrows(?: lusaka)?$", LUS, 1900, 2100),
    ("Young Arrows", r"young arrows(?: lusaka)?$", LUS, 1900, 2100),
    ("Kabwe Warriors", r"kabwe(?: w(?:arr(?:iors)?)?)?$|broken hill warriors$", KAB, 1900, 2100),
    ("Kabwe United", r"kabwe united$", KAB, 1900, 2100),
    ("Kabwe Youth Academy", r"kabwe youth (?:soccer )?academy$", KAB, 1900, 2100),
    ("Mufulira Wanderers", r"mufulira(?: w(?:anderers)?)?$", MUF, 1900, 2100),
    ("Mufulira Blackpool", r"mufulira blackpool$", MUF, 1900, 2100),
    ("Mufulira United", r"mufulira united$", MUF, 1900, 2100),
    ("Nchanga Rangers", r"n ?changa(?: r(?:angers|anchers|anches)?)?(?: chingola)?$", CHI, 1900, 2100),
    ("Nchanga Sports", r"nchanga sports$", CHI, 1900, 2100),
    ("Roan United", r"roan(?: u(?:nited|nted|td)?)?(?: (?:luanshya|chililabombwe))?$", LUA, 1900, 2100),
    ("Ndola United", r"ndola(?: u(?:nited|td))?$", NDO, 1900, 2100),
    ("Ndola Wanderers", r"n[a]?dola wanderers$", NDO, 1900, 2100),
    ("Ndola FC", r"ndola fc$", NDO, 1900, 1965),
    ("Kitwe United", r"kitwe united$", KIT, 1900, 2100),
    ("City of Lusaka", r"city of l(?:usaka)?$|lusaka c$", LUS, 1900, 2100),
    ("Lusaka City Council", r"lusaka (?:city council|cc)$", LUS, 1900, 2100),
    ("Lusaka Tigers", r"lusaka tigers$", LUS, 1900, 2100),
    ("Lusaka Queens Park", r"lusaka queens park$", LUS, 1900, 1970),
    ("Konkola Blades", r"kon[kj]ola(?: bl(?:ades)?)?(?: chililabombwe)?$|bancroft north end$", CHL, 1900, 2100),
    ("Konkola Mine Police", r"konkola mine police(?: chililabombwe)?$", CHL, 1900, 2100),
    ("Kalulushi Modern Stars", r"ka?lu?lushi(?: m(?:odern)?\.? ?st(?:ars)?)?$|kululushi$|"
                               r"chibuluma(?: modern st(?:ars)?)?(?: kalulushi)?$", KAL, 1900, 2100),
    ("Forest Rangers", r"forest r(?:angers)?(?: ndola)?$", NDO, 1900, 2100),
    ("Green Eagles", r"green eagles(?: (?:choma|kabwe))?$", CHO, 1900, 2100),
    ("Young Green Eagles", r"young green eagles(?: kafue)?$", ("Kafue", "Lusaka"), 1900, 2100),
    ("Nkwazi", r"nk?h?wazi(?: (?:fc|sports))?(?: lusaka)?$", LUS, 1900, 2100),
    ("Nkwiza", r"nk?h?wiza(?: kitwe)?$", KIT, 1900, 2100),
    ("Railway Express", r"rail(?:way)? express(?: ndola)?$", NDO, 1900, 2100),
    ("Zamsure", r"zamsure(?: lusaka)?$", LUS, 1900, 2100),
    ("Zamtel", r"zamtel(?: fc)?(?: ndola)?$", NDO, 1900, 2100),
    ("Strike Rovers", r"strike rovers$", NDO, 1900, 2100),
    ("Chambishi", r"chambishi(?: (?:fc|blackburn))?$", KIT, 1900, 2100),
    ("Indeni", r"indeni(?: ndola)?$", NDO, 1900, 2100),
    ("National Assembly", r"national assembly(?: fc)?(?: lusaka)?$", LUS, 1900, 2100),
    ("NAPSA Stars", r"napsa stars(?: lusaka)?$|profo?und(?: w(?:arriors)?)?(?: lusaka)?$", LUS, 1900, 2100),
    ("Nakambala Leopards", r"nakambala leopards(?: mazabuka)?$", MAZ, 1900, 2100),
    ("Prison Leopards", r"prisons? leopards(?: kabwe)?$|(?:fc )?leopards(?: kabwe)?$", KAB, 1900, 2100),
    ("Mutondo Stars", r"mutondo(?: stars)?$", KIT, 1900, 2100),
    ("Buildcon", r"buildcon(?: ndola)?$", NDO, 1900, 2100),
    ("Lumwana Radiants", r"lumwana radiants$", ("Lumwana", "North-Western"), 1900, 2100),
    ("Kansanshi Dynamos", r"kansanshi dynamos$", ("Solwezi", "North-Western"), 1900, 2100),
    ("FC MUZA", r"(?:fc )?muza(?: mazabuka)?$", MAZ, 1900, 2100),
    ("Mines United", r"mines united(?: kabwe)?$", KAB, 1900, 2100),
    ("Choma Eagles", r"choma eagles(?: choma)?$", CHO, 1900, 2100),
    ("Lime Hotspurs", r"lime hotspurs(?: ndola)?$", NDO, 1900, 2100),
    ("Kalewa", r"kalewa(?: ndola)?$", NDO, 1900, 2100),
    ("New Monze Swallows", r"new monze swallows(?: monze)?$", ("Monze", "Southern"), 1900, 2100),
    ("Trident", r"trident(?: kalumbila)?$", ("Kalumbila", "North-Western"), 1900, 2100),
    ("Circuit City", r"circuit city(?: lusaka)?$", LUS, 1900, 2100),
    ("Circuit Chiefs", r"circuit chiefs$", NADA, 1900, 2100),
    ("City Snipers", r"(?:city )?snipers$", NADA, 1900, 2100),
    ("Lifebuoy Strikers", r"lifebuoy(?: strikers)?$", NADA, 1900, 2100),
    ("Afrisports", r"afrisports(?: fc)?(?: kitwe)?$", KIT, 1900, 2100),
    ("Atletico Lusaka", r"atletico lusaka$", LUS, 1900, 2100),
    ("Butondo Western Tigers", r"butondo western tigers$", NADA, 1900, 2100),
    ("Chilanga Heroes", r"chilanga heroes$", NADA, 1900, 2100),
    ("Kafue Celtic", r"kafue celtic$|lusaka celtic$", ("Kafue", "Lusaka"), 1900, 2100),
    ("Ministry of Finance", r"ministry of finance$", LUS, 1900, 2100),
    ("Nkonkola Eagles", r"nkonkola eagles$", NADA, 1900, 2100),
    ("Real Nakonde", r"real nakonde$", ("Nakonde", "Muchinga"), 1900, 2100),
    ("Vitaform United", r"vitaform united$", NADA, 1900, 2100),
    ("Zambia Police", r"zambia police$", LUS, 1900, 2100),
]

CLUBES: dict[str, tuple[str, str]] = {nome: lugar for nome, _, lugar, _, _ in _DADOS}
REGRAS: list[tuple[str, str, int, int]] = [(rx, nome, a0, a1) for nome, rx, _, a0, a1 in _DADOS]
EXATOS: dict[str, str] = {}


def _regra(k: str, ano: int) -> str | None:
    for rx, nome, a0, a1 in REGRAS:
        if a0 <= ano <= a1 and re.match(rf"^(?:{rx})", k):
            return nome
    return None


def clube(nome: str, ano: int, cidade: str | None = None) -> str | None:
    """Nome de exibição do clube para a grafia `nome` numa edição de `ano` (None: não reconhecido). O parêntese do fim
    ("Zanaco (Lusaka)") vale primeiro como parte do nome; sem regra assim, sai."""
    if not nome:
        return None
    if nome.strip() in EXATOS:
        return EXATOS[nome.strip()]
    nome = re.sub(r"\s*\[[^\]]*\]", " ", nome)
    nome = re.sub(r"[*.]+$", "", nome).strip()
    if cidade:
        if (r := _regra(chave(f"{nome} {cidade}"), ano)):
            return r
    if "(" in nome and (r := _regra(chave(nome), ano)):
        return r
    nome = re.sub(r"\s*\([^)]*\)\s*$", "", nome)
    # o nome inteiro primeiro: "Ndola FC" (1962) é outro clube, não o Ndola United que sobra sem o "FC" (ZAM1-019)
    if re.search(r"\s(FC|SC|C)$", nome) and (r := _regra(chave(nome), ano)) == "Ndola FC":
        return r
    nome = re.sub(r"\s+(FC|SC|C)$", "", nome)
    return _regra(chave(nome), ano)
