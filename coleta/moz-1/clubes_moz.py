"""Identidade dos clubes de Moçambique: cada grafia de cada fonte (RSSSF, ogol, Wikipédia) -> um nome de exibição.

- O nome de exibição é o de hoje ou o mais usado pela RSSSF recente ("Costa do Sol", "Ferroviário de Maputo",
  "UD Songo").
- Os que mudaram de nome são um só, pela lista de títulos da RSSSF (mozchamp.html: "formerly ...") e pelas notas das
  páginas ("now called", "ex-", "new name of"):
  Costa do Sol = Sport Maputo e Benfica = Benfica Maputo ("ex-Sport Maputo e Benfica (now called Clube de Desportos Costa
  do Sol)", 1979; a Wikipédia pt: o nome atual desde 1978); Maxaquene = Sporting Clube de Maputo ("ex-Sporting Clube de
  Maputo (now called Clube de Desportos da Maxaquene)", 1979); Desportivo de Maputo = Grupo Desportivo de Maputo; Liga
  Desportiva de Maputo = Liga Muçulmana ("formerly Liga Desportiva Muçulmana de Maputo"; a Wikipédia pt: o nome novo em
  2014); UD Songo = HCB Songo = Desportivo HCB ("new name of Grupo Desportivo da Hidroeléctrica de Cahora Bassa (Songo)",
  2016); Sporting da Beira = Palmeiras da Beira ("ex-Sporting Clube da Beira (now called Palmeiras da Beira)", 1979; a
  Wikipédia pt: "Em 1978, transformou-se no Palmeiras da Beira" e "re-fundado em 2009 como Sporting Clube da Beira");
  Sporting de Nampula = Namutequeliua ("ex-Sporting Clube de Nampula (now called Namutequeliua de Nampula)", 1979;
  "Namatuqueliua (ex-Sporting) Nampula", 1993); Muhaivire de Nampula = Sport Nampula e Benfica ("ex-Sport Nampula e
  Benfica (now called Muhaivire)", 1979); AD Vilankulo = ENH de Vilankulo, com a troca de nome em 2021 (a RSSSF de 2021:
  "ENH changed name to Associação Desportiva Vilanculo during the season"; o ogol: "ENH de Vilankulos" até 2019 e "AD
  Vilankulo" de 2021 em diante; a Wikipédia pt diz 2020, ano sem campeonato; pesquisa de 25/12); Matchedje de
  Lichinga = Matchedje Niassa; Têxtil do Púnguè =
  GDC Têxtil Púnguè; Cecil de Luabo = CESSEL de Luabo.
- Separados (sem nota que os ligue): o Benfica de Nampula promovido em 2000 e o Muhaivire (ex-Benfica de Nampula, até
  1995); o Vilankulo FC (2010 a 2013) e o ENH (2015 em diante; em 2014 os dois aparecem no campeonato de Inhambane); o
  Migração da Beira (1998/99 e 1999/00) e o Migração da Namaacha (promovido em 2001); o Matchedje de Maputo e o de Mocuba
  (2021 e 2022); os Ferroviários, Estrelas Vermelhas, Matchedjes, Palmeiras, Benficas e Desportivos de cada cidade; o
  Desportivo de Xai-Xai (1993) e o Desportivo de Gaza (1995).
- Nomes do ogol: "LDM de Maputo" e "Liga Desp. Maputo" (a Liga Desportiva de Maputo), "ENH de Vilankulos", "CD Niassa"
  (o Desportivo de Niassa), "1º Maio Quelimane"; "UP de Niassa (Lichinga)" de 2002 a 2005 é o FC Lichinga da RSSSF (o
  ogol usa o código do UP Lichinga de 2017).
- Nomes curtos que dependem do ano: "Palmeiras" é o da Beira (em 1981, na Zona Norte, o de Quelimane: CONSERTA_TEXTO);
  "Estrela Vermelha" é o de Maputo (em 2013 e 2014, o da Beira); "Matchedje" é o de Maputo; "Primeiro de Maio" é o de
  Maputo até 1995 e o de Quelimane de 2015 em diante; "Migração" é o da Beira até 2000 e o da Namaacha depois;
  "Ferroviário" e "Desportivo" sozinhos (1980, 1985, Maputo) são os de Maputo.

REGRAS: (regex sobre a chave do nome, nome de exibição, primeiro ano, último ano), a primeira que casa vale. O ano é o
ano_inicio da temporada.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "comum-africa"))
from rsssf_africa import chave  # noqa: E402

MPC = ("Maputo", "Cidade de Maputo")
MAT = ("Matola", "Maputo")
XIN = ("Xinavane", "Maputo")
MAN = ("Manhiça", "Maputo")
NAM = ("Namaacha", "Maputo")
XAI = ("Xai-Xai", "Gaza")
CHB = ("Chibuto", "Gaza")
INH = ("Inhambane", "Inhambane")
MAX = ("Maxixe", "Inhambane")
VIL = ("Vilankulo", "Inhambane")
BEI = ("Beira", "Sofala")
CHI = ("Chimoio", "Manica")
TET = ("Tete", "Tete")
SON = ("Songo", "Tete")
MOA = ("Moatize", "Tete")
QUE = ("Quelimane", "Zambézia")
MOC = ("Mocuba", "Zambézia")
LUA = ("Luabo", "Zambézia")
NPL = ("Nampula", "Nampula")
NAC = ("Nacala", "Nampula")
ANG = ("Angoche", "Nampula")
PEM = ("Pemba", "Cabo Delgado")
MTP = ("Montepuez", "Cabo Delgado")
LIC = ("Lichinga", "Niassa")
NADA = ("", "")

# grafias que não são clube (notas lidas como nome) e os adversários sem nome na página ("Nampula champions", 1976):
# ficam de fora
EXATOS: dict[str, str] = {n: "" for n in ("some goals):", "Table (based on known results", "Nampula champions",
                                          "Inhambane champions", "Manica e Sofala runners-up")}
# país dos clubes que não são de Moçambique
PAIS: dict[str, str] = {}

_F = r"(?:clube )?fer(?:roviario|rov|r|)"   # "Ferroviário", "Ferr.", "Fer.", "Ferrov.", "Clube Ferroviário"

_DADOS: list[tuple[str, str, tuple[str, str], int, int]] = [
    # ---------------------------------------------------------------------------------------------------- Maputo
    ("Costa do Sol", r"(?:clube de desportos |cd )?(?:da )?costa (?:do )?sol(?: maputo)?$|"
                     r"(?:ex )?(?:sport maputo e )?benfica maputo$|(?:ex )?sport maputo e benfica$", MPC, 1900, 2100),
    ("Maxaquene", r"(?:clube de desportos |cd )?(?:da )?maxaquene(?: maputo)?$", MPC, 1900, 2100),
    ("Ferroviário de Maputo", rf"{_F}(?: de| do)? maputo$", MPC, 1900, 2100),
    ("Ferroviário de Maputo", rf"{_F}$", MPC, 1976, 1990),   # (1980 e 1985: "Ferroviário" sozinho, na zona de Maputo)
    ("Desportivo de Maputo", r"(?:grupo desportivo|gd|desp|desportivo)(?: de| do)? maputo$|"
                             r"grupo desportivo$|desportivo$|desp$", MPC, 1900, 2100),
    ("Matchedje de Mocuba", r"(?:cd )?matchedje(?: de)? mocuba$", MOC, 1900, 2100),
    ("Matchedje de Lichinga", r"matchedje(?: de| niassa)? lichinga$|matchedje niassa$", LIC, 1900, 2100),
    ("Matchedje de Quelimane", r"matchedje(?: de)? quelimane$", QUE, 1900, 2100),
    ("Matchedje de Tete", r"matchedje(?: de)? tete$", TET, 1900, 2100),
    ("Matchedje de Maputo", r"(?:clube de desportos |cd )?matche[dj]je(?: de| do)?(?: maputo)?$|matchejde$", MPC, 1900, 2100),
    ("Estrela Vermelha da Beira", r"(?:ev|estrela vermelha|estr vermelha|est vermelha)(?: da| de)? beira$", BEI, 1900, 2100),
    ("Estrela Vermelha da Beira", r"estrela vermelha$", BEI, 2013, 2014),
    ("Estrela Vermelha de Pemba", r"(?:ev|estrela vermelha)(?: de)? pemba$", PEM, 1900, 2100),
    ("Estrela Vermelha de Lichinga", r"(?:ev|estrela vermelha)(?: de)? lichinga$", LIC, 1900, 2100),
    ("Estrela Vermelha de Quelimane", r"(?:ev|estrela vermelha)(?: de)? quelimane$", QUE, 1900, 2100),
    ("Estrela Vermelha de Inhambane", r"(?:ev|estrela vermelha)(?: de)? inhambane$", INH, 1900, 2100),
    ("Estrela Vermelha de Maputo", r"(?:clube desportivo |clube |cd )?(?:ev|estrela vermelha|estr vermelha|est vermelha)"
                                   r"(?: de| do)?(?: maputo)?$", MPC, 1900, 2100),
    ("Liga Desportiva de Sofala", r"liga desp(?:ortiva)?(?: de)? sofala$", BEI, 1900, 2100),
    ("Liga Desportiva de Maputo", r"liga (?:desportiva |desp |desportiva muculmana |muculmana )?(?:de )?(?:maputo)?$|"
                                  r"liga muculmana$|liga desportiva$|ldm(?: de)?(?: maputo)?$", MPC, 1900, 2100),
    ("Black Bulls", r"(?:associacao )?black bulls(?: maputo)?$", MPC, 1900, 2100),
    ("Académica de Maputo", r"(?:associacao )?academica(?: de)?(?: maputo)?$", MPC, 1900, 2100),
    ("Primeiro de Maio de Quelimane", r"(?:primeiro|1 o|1) (?:de )?maio(?: de)?(?: quelimane)?$", QUE, 2015, 2100),
    ("Primeiro de Maio de Maputo", r"(?:grupo desportivo )?(?:primeiro|1 o) de maio(?: de)?(?: maputo)?$", MPC, 1900, 2014),
    ("Águia d'Ouro", r"aguia d ouro(?: de)?(?: maputo)?$", MPC, 1900, 2100),
    ("Conseng", r"conseng(?: maputo)?$", MPC, 1900, 2100),
    ("Rodoviário", r"rodoviario$", MPC, 1900, 2100),
    ("Flamingos", r"flamingos$", MPC, 1900, 2100),
    ("Ima", r"ima$", MPC, 1900, 2100),
    ("Chamanculo", r"chamanculo$", MPC, 1900, 2100),
    # ------------------------------------------------------------------------------------------- província de Maputo
    ("Incomáti de Xinavane", r"(?:gd |grupo desportivo )?incomati(?: de)?(?: xinavane)?$", XIN, 1900, 2100),
    ("Desportivo da Matola", r"(?:gd )?desportivo(?: da)? matola$", MAT, 1900, 2100),
    ("Atlético Muçulmano da Matola", r"atl(?:etico)? muculmano(?: da)?(?: matola)?$", MAT, 1900, 2100),
    ("Texlom", r"texlom(?: da)?(?: matola| maputo)?$", MAT, 1900, 2100),
    ("Cimentos de Moçambique", r"cimentos(?: de)?(?: mocambique)?$", MAT, 1900, 2100),
    ("Cometal/Mometal", r"cometal(?: mometal)?$", MAT, 1900, 2100),
    ("Maragra", r"(?:clube da )?maragra(?: manhica)?$", MAN, 1900, 2100),
    ("Clube da Manhiça", r"(?:clube da )?manhica$", MAN, 1900, 2100),
    ("Migração da Namaacha", r"migracao(?: da| de)? nama?n?cha$", NAM, 1900, 2100),
    ("Migração da Namaacha", r"migracao$", NAM, 2001, 2100),
    ("Brera Tchumene", r"brera tchumene$", MAT, 1900, 2100),
    # --------------------------------------------------------------------------------------------------------- Gaza
    ("Clube de Gaza", r"clube(?: de)? gaza(?: xai xai)?$", XAI, 1900, 2100),
    ("Ferroviário de Gaza", rf"{_F}(?: de)? gaza(?: xai xai)?$", XAI, 1900, 2100),
    ("Desportivo de Gaza", r"desp(?:ortivo)?(?: de)? gaza$", XAI, 1900, 2100),
    ("Desportivo de Xai-Xai", r"desportivo(?: de)? xai xai$", XAI, 1900, 2100),
    ("Clube de Chibuto", r"(?:clube (?:de |do )?)?chibuto(?: fc)?$", CHB, 1900, 2100),
    ("Tavene", r"tavene(?: fc)?$", XAI, 1900, 2100),
    ("AD Macuácua", r"ad(?: de)? macuacua$", ("Macuácua", "Gaza"), 1900, 2100),
    # ---------------------------------------------------------------------------------------------------- Inhambane
    ("Nova Aliança", r"nova alianca(?: maxixe)?$", MAX, 1900, 2100),
    ("Ferroviário de Inhambane", rf"{_F}(?: de)? inhambane$", INH, 1900, 2100),
    ("AD Vilankulo", r"ad vilanculo$|ad vilankulo$|enh(?: de| fc)?(?: vilankulos?)?$", VIL, 1900, 2100),
    ("Vilankulo FC", r"vilankulo(?: fc)?$", VIL, 1900, 2100),
    ("Wane Pone", r"wane pone(?: inhassoro)?$", ("Inhassoro", "Inhambane"), 1900, 2100),
    # ------------------------------------------------------------------------------------------------ Sofala e Manica
    ("Ferroviário da Beira", rf"{_F}(?: da| de)? beira$", BEI, 1900, 2100),
    ("Sporting da Beira", r"(?:ex )?sporting(?: clube)?(?: da)? beira$|palmeiras(?: da)? beira$", BEI, 1900, 2100),
    ("Palmeiras de Quelimane", r"palmeiras(?: de)? quelimane$", QUE, 1900, 2100),
    ("Sporting da Beira", r"palmeiras$", BEI, 1900, 2100),
    ("Têxtil do Púnguè", r"(?:grupo desportivo da companhia |gd da companhia |gdc )?textil(?: do)?(?: pungue)?(?: beira)?$",
     BEI, 1900, 2100),
    ("Desportivo da Beira", r"desp(?:ortivo)?(?: da)? beira$", BEI, 1900, 2100),
    ("Cultural da Beira", r"cultural(?: da)?(?: beira)?$", BEI, 1900, 2100),
    ("Migração da Beira", r"migracao(?: da)?(?: beira)?$", BEI, 1900, 2000),
    ("Benfica de Macúti", r"benf(?:ica)?(?: de)? macuti$", BEI, 1900, 2100),
    ("Textáfrica", r"(?:grupo desportivo e recreativo |gdr )?textafrica(?: do| de)?(?: chimoio)?$", CHI, 1900, 2100),
    ("Ferroviário de Machipanda", rf"{_F}(?: de)? machipanda$", ("Machipanda", "Manica"), 1900, 2100),
    ("UP Manica", r"up(?: de)? manica$", CHI, 1900, 2100),
    ("Avibela", r"avibela$", NADA, 1900, 2100),
    # ------------------------------------------------------------------------------------------------------- Tete
    ("Chingale de Tete", r"(?:cd )?chingale(?: de)?(?: tete)?$", TET, 1900, 2100),
    ("UD Songo", r"(?:(?:ud|uniao desportiva|uniao)(?: de| do)? )?songo$|(?:gd |desport |desportivo )?hcb(?: de)?(?: songo)?$",
     SON, 1900, 2100),
    ("Desportivo de Tete", r"desp(?:ortivo)?(?: de)? tete$", TET, 1900, 2100),
    ("Sporting de Tete", r"sporting(?: de)? tete$", TET, 1900, 2100),
    ("Ferroviário de Moatize", rf"{_F}(?: de)? moatize$", MOA, 1900, 2100),
    # -------------------------------------------------------------------------------------------------- Zambézia
    ("Ferroviário de Quelimane", rf"{_F}(?: de)? quelimane$", QUE, 1900, 2100),
    ("Benfica de Quelimane", r"(?:sport quelimane e )?benf(?:ica)?(?: de)? quelimane$|sport quelimane e benfica$",
     QUE, 1900, 2100),
    ("Cecil de Luabo", r"(?:cecil|cessel)(?: de)?(?: luabo)?$", LUA, 1900, 2100),
    # ---------------------------------------------------------------------------------------------------- Nampula
    ("Ferroviário de Nampula", rf"{_F}(?: de)? nampula$", NPL, 1900, 2100),
    ("Ferroviário de Nacala", rf"{_F}(?: de)? nacala$", NAC, 1900, 2100),
    ("Sporting de Nampula", r"(?:sp|sporting)(?: clube)?(?: de)? nampula$|nam[au]t[eu]queliua(?: de)?(?: nampula)?$",
     NPL, 1900, 2100),
    ("Muhaivire de Nampula", r"mu(?:hai|ahi)vire(?: de)?(?: nampula)?$|(?:ex )?benfica nampula$|sport nampula e benfica$",
     NPL, 1900, 1995),
    ("Benfica de Nampula", r"benfica(?: de)?(?: nampula)?$", NPL, 1996, 2100),
    ("Desportivo de Nacala", r"desp(?:ortivo)?(?: de)? nacala$", NAC, 1900, 2100),
    ("ECMEP", r"ecmep(?: nampula)?$", NPL, 1900, 2100),
    ("Texmoque", r"texmoque(?: de)?(?: nampula)?$", NPL, 1900, 2100),
    ("Inguri de Angoche", r"inguri(?: de)?(?: angoche)?$", ANG, 1900, 2100),
    # ----------------------------------------------------------------------------------------------- Cabo Delgado
    ("AD Pemba", r"(?:ad|associacao desportiva)(?: de)? pemba$", PEM, 1900, 2100),
    ("Ferroviário de Pemba", rf"{_F}(?: de)? pemba$", PEM, 1900, 2100),
    ("Baía de Pemba", r"baia(?: de)? pemba(?: fc)?$", PEM, 1900, 2100),
    ("Atlético de Montepuez", r"atletico(?: de)? montepuez$", MTP, 1900, 2100),
    # ----------------------------------------------------------------------------------------------------- Niassa
    ("FC Lichinga", r"(?:fc )?(?:de )?lichinga$", LIC, 1900, 2100),
    # (o ogol chama o FC Lichinga de 2002 a 2005 de "UP de Niassa (Lichinga)", com o código do UP Lichinga de 2017; a
    # RSSSF dá o FC Lichinga, como o ogol de 2007 a 2010)
    ("FC Lichinga", r"up(?: de)? niassa(?: lichinga)?$", LIC, 2002, 2005),
    ("Ferroviário de Lichinga", rf"{_F}(?: de)? lichinga$", LIC, 1900, 2100),
    ("Desportivo de Niassa", r"desportivo(?: de)? niassa$|cd niassa$", LIC, 1900, 2100),
    ("Desportivo Shai", r"desp(?:ortivo)? shai(?: lichinga)?$", LIC, 1900, 2100),
    ("UP Lichinga", r"up(?: de)? lichinga$|up(?: de)? niassa(?: lichinga)?$", LIC, 1900, 2100),
    ("Aeroportos de Lichinga", r"aeroportos(?: de)? lichinga$", LIC, 1900, 2100),
    ("Andorinhas de Lichinga", r"andorinhas(?: de)? lichinga$", LIC, 1900, 2100),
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
    ("Costa do Sol (Maputo)", "Ferroviário (Beira)") vale primeiro como parte do nome; sem regra assim, sai."""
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
