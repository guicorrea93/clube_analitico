"""Identidade dos clubes da Guiné: cada grafia de cada fonte (RSSSF, Wikipédia) -> um nome de exibição.

- o nome de exibição é o nome mais usado (a RSSSF recente: "Horoya AC", "Hafia FC", "CI Kamsar"; "AS Kaloum Star" como
  na lista de campeões);
- as páginas abreviam e erram a grafia ("ASK", "CIK", "COK", "UCK", "Gayan", "Baroka", "Ashanti KB", "Fello-Star"): cada
  grafia na regra do clube; o nome da cidade sozinho é o clube dela ("Kamsar" = CI Kamsar, "Sangaredi" = ASM Sangarédi,
  "Faranah" = Sankaran FC, "Kissidougou" = Niandan FC; "Kankan", em 2008, = UC Kankan: a tabela da página o chama assim);
- o mesmo clube com outro nome é um só (decisão D-29 a): Conakry II = Hafia FC e Conakry I = AS Kaloum Star (a lista da
  RSSSF: "Hafia FC [includes Conakry II]", "AS Kaloum Star [includes Conakry I]"; decisão do Guilherme, 16/12/2026);
  Gbenko Milo = Milo FC; CO Coyah = Académie SOAR (a página de 2019/20: "CO Coyah were renamed Académie SOAR de Guinée");
  Renaissance FC (2016 a 2018) = FC Renaissance (2022 em diante);
- nomes que já existem no banco levam a cidade (como o "Etoile du Congo de Brazzaville"): "Satellite FC de Conakry" (o
  Satellite FC de Abidjan está na civ-1), "Milo FC de Kankan", "FC Renaissance de Conakry";
- ficaram separados (sem fonte que os junte): Conakry 2e arrondissement (campeão de 1970, saído da divisão do Conakry I);
  Baraka SSG (até 2007) e AS Baraka Djoma (2008 em diante; a página: "merge between Baraka and Djoma"); Atlético Coléah
  e Eléphant Coléah (os dois na 1ª divisão de 2017/18); Etoile de Guinée e Atlético Coléah ("Athlético Etoile de
  Coléah"); CI Kamsar e RCC Kamsar.

REGRAS: (regex sobre a chave do nome, nome de exibição, primeiro ano, último ano), a primeira que casa vale. O ano é o
ano_inicio da temporada.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "comum-africa"))
from rsssf_africa import chave  # noqa: E402

CKY = ("Conakry", "Conakry")
KAN = ("Kankan", "Kankan")
LAB = ("Labé", "Labé")
KIN = ("Kindia", "Kindia")
BOK = ("Boké", "Boké")
KAM = ("Kamsar", "Boké")
NADA = ("", "")

_C = r"(?: (?:conakry|kankan|labe|kindia|boke|kamsar|sangaredi|siguiri|dabola|beyla|dubreka|kissidougou|faranah))?"
# nome de exibição -> regex (sobre a chave do nome, com o parêntese da cidade quando há), cidade e região, anos
_DADOS: list[tuple[str, str, tuple[str, str], int, int]] = [
    ("Conakry 2e arrondissement", r"conakry 2e arrondissement$", CKY, 1900, 2100),
    ("Hafia FC", r"hafia(?: (?:fc|football club))?" + _C + r"$|conakry ii" + _C + r"$", CKY, 1900, 2100),
    ("AS Kaloum Star", r"(?:as |association sportive du )?kaloum(?: stars?)?" + _C + r"$|ask$|conakry i" + _C + r"$",
     CKY, 1900, 2100),
    ("Horoya AC", r"horoya(?: (?:ac|athletique club|football club))?" + _C + r"$", CKY, 1900, 2100),
    ("ASFAG", r"asfag(?: association sportive des forces armees de guinee)?" + _C + r"$|"
              r"(?:as |association (?:sportive )?des )?forces armees(?: de guinee| guineennes)?(?: asfag)?" + _C + r"$",
     CKY, 1900, 2100),
    ("Satellite FC de Conakry", r"satellite(?: (?:fc|football club))?" + _C + r"$", CKY, 1900, 2100),
    ("Fello Star", r"fello[ -]?stars?" + _C + r"$", LAB, 1900, 2100),
    ("Milo FC de Kankan", r"(?:fc )?(?:gbenko )?(?:kankan )?milo(?: (?:fc|football club|club de kankan))?" + _C + r"$|"
                r"gbenko kankan milo$", KAN, 1900, 2100),
    ("UC Kankan", r"(?:uc|uck|uni(?:versite)? club|universite)(?: de)?(?: kankan)?$|universite club kankan$", KAN, 1900,
     2100),
    ("UC Kankan", r"kankan$", KAN, 2008, 2008),
    ("CI Kamsar", r"(?:ci|cik|club industriel)(?: de)?(?: kamsar)?$|kamsar$", KAM, 1900, 2100),
    ("RCC Kamsar", r"rcc kamsar$", KAM, 1900, 2100),
    ("ASM Sangarédi", r"(?:asm|as |as des |association sportive des )?mineurs(?: de)?(?: sangar[ei]n?di)?" + _C + r"$|"
                      r"asm sangaredi$|sangaredi$", ("Sangarédi", "Boké"), 1900, 2100),
    ("CO Kakandé", r"(?:cok|co|club olympique)(?: de)?(?: kak?n?ka?nde)?(?: boke)?(?: cok)?$|cok(?: de)? boke$",
     BOK, 1900, 2100),
    ("Gangan FC", r"(?:fc )?ga[ny][ga]?an(?: (?:fc|football club))?" + _C + r"$", KIN, 1900, 2100),
    ("Friguiagbé FC", r"friguia?g?be(?: fc)?" + _C + r"$", KIN, 1900, 2100),
    ("Atlético Coléah", r"(?:fgf )?at?h?l[eé]tico(?: (?:etoile )?(?:de )?coleah)?" + _C + r"$|coleah$", CKY, 1900, 2100),
    ("Eléphant Coléah", r"(?:fc )?elephant(?: de)? coleah$", CKY, 1900, 2100),
    ("Etoile de Guinée", r"etoile(?: de)?(?: guinee)?" + _C + r"$", CKY, 1900, 2100),
    ("Baraka SSG", r"bar[ao]ka(?: ssg)?" + _C + r"$", CKY, 1900, 2007),
    ("AS Baraka Djoma", r"(?:as )?bar[ao]ka(?: djoma)?(?: ssg)?" + _C + r"$", CKY, 2008, 2100),
    ("AS Baté Nafadji", r"(?:as )?bat[eè](?: nafadji)?$", CKY, 1900, 2100),
    ("Ashanti GB", r"(?:as )?ashanti(?: (?:gb|kb|boys|golden boys|siguiri))?(?: goldfield)?(?: siguiri)?$",
     ("Siguiri", "Kankan"), 1900, 2100),
    ("Espoir de Labé", r"espoir(?: de)?(?: labe)?$", LAB, 1900, 2100),
    ("Sankaran FC", r"sankaran(?: fc)?" + _C + r"$|faranah$", ("Faranah", "Faranah"), 1900, 2100),
    ("Niandan FC", r"(?:fc )?niandan(?: fc)?" + _C + r"$|kissidougou$", ("Kissidougou", "Faranah"), 1900, 2100),
    ("Makona", r"makona" + r"(?: gu[eé]ck[eé]dou)?$", ("Guéckédou", "Nzérékoré"), 1900, 2100),
    ("Sifo FC", r"sifo(?: fc)?" + _C + r"$", ("Dabola", "Faranah"), 1900, 2100),
    ("Simandou FC", r"simandou(?: fc)?" + _C + r"$", ("Beyla", "Nzérékoré"), 1900, 2100),
    ("Soumba FC", r"soumba(?: fc)?" + _C + r"$", ("Dubréka", "Kindia"), 1900, 2100),
    ("Ratoma", r"ratoma$", CKY, 1900, 2100),
    ("Santoba FC", r"santoba(?: fc)?$", CKY, 1900, 2100),
    ("FC Séquence", r"(?:fc )?sequence$", CKY, 1900, 2100),
    ("Tabounsou FC", r"tabounsou(?: fc)?$", ("Forécariah", "Kindia"), 1900, 2100),
    ("Flamme Olympique", r"flamme olympique$", CKY, 1900, 2100),
    ("Wakriya AC", r"wakriya(?: ac)?$", BOK, 1900, 2100),
    ("Académie SOAR", r"academie soar$|co coyah$", ("Coyah", "Kindia"), 1900, 2100),
    ("FC Renaissance de Conakry", r"(?:fc )?renaissance(?: fc)?$", CKY, 1900, 2100),
    ("Loubha FC", r"loubha(?: fc)?$", NADA, 1900, 2100),
    ("Guinée Foot Elite", r"guinee foot elite$", NADA, 1900, 2100),
    ("Karfamoriah FC", r"karfamoriah?(?: fc)?$", KAN, 1900, 2100),
    # vices das finais de 1980 e 1982 (lista de campeões da RSSSF, sem a cidade; D-115 A, GUI1-003)
    ("Gbessia FC", r"gbessia(?: fc)?$", NADA, 1900, 2100),
    ("Kakimbo FC", r"kakimbo(?: fc)?$", NADA, 1900, 2100),
]

# observação do cadastro (vai para o clubes.csv)
OBS_CLUBE: dict[str, str] = {
    # (GUI1-016, D-29 a (1)) a Wikipédia en: "formerly known as CO Coyah ... located in Ratoma", "changed its name ... in
    # 2019"; a fr: "anciennement Club olympique de Coyah", siège Ratoma (Conakry)
    "Académie SOAR": "CO Coyah (Coyah) até 2018; Académie SOAR (Ratoma, Conakry) desde 2019 (Wikipédias en e fr; a página "
                     "da RSSSF de 2019/20: \"CO Coyah were renamed Académie SOAR de Guinée\")",
    # (GUI1-017, D-116 A) um clube só, como as três fontes contam (a própria RSSSF soma os títulos)
    "Hafia FC": "Conakry II até 1970 (a RSSSF: \"Hafia FC [includes Conakry II]\"); dissolvido em 1980 e refundado em 1983 "
                "(RSSSF, guineachamp.html), com o mesmo nome: um clube só, como a RSSSF e as Wikipédias en e fr contam os "
                "títulos (decisão D-116 A)",
    "Horoya AC": "dissolvido em 1980 e refundado em 1983 (RSSSF, guineachamp.html), com o mesmo nome: um clube só, como a "
                 "RSSSF e as Wikipédias en e fr contam (decisão D-116 A)",
}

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
    ("Hafia FC (Conakry)") vale primeiro como parte do nome; sem regra assim, sai."""
    if not nome:
        return None
    if nome.strip() in EXATOS:
        return EXATOS[nome.strip()]
    nome = re.sub(r"\s*\[[^\]]*\]", " ", nome)
    nome = re.sub(r"\s*\(\?!?\)", "", nome)   # "AS Kaloum (?!)"
    nome = re.sub(r"[*.]+$", "", nome).strip()
    if cidade:
        if (r := _regra(chave(f"{nome} {cidade}"), ano)):
            return r
    if "(" in nome and (r := _regra(chave(nome), ano)):
        return r
    nome = re.sub(r"\s*\([^)]*\)\s*$", "", nome)
    nome = re.sub(r"\s*\([^)]*\)\s*$", "", nome)   # "AS Ashanti Golden Boys (Goldfield) (Siguiri)"
    nome = re.sub(r"\s+(FC|SC|C)$", "", nome)
    return _regra(chave(nome), ano)
