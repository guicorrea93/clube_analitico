"""Identidade dos clubes da Mauritânia: cada grafia de cada fonte (RSSSF, ogol, Wikipédia) -> um nome de exibição.

- o nome de exibição é o nome atual ou o mais usado pela RSSSF recente ("FC Nouadhibou", "ASC SNIM", "ASAC Concorde");
- as páginas abreviam os nomes nas rodadas ("Garde", "Armée", "Police", "Ksar", "King s", "Nouadhibou"): cada grafia na
  regra do clube; "Trarza" sozinho é o Trarza da 1ª divisão do ano (FC Trarza até 2009, FC Trarza Nadi Sporting, que se
  chamava FC Legwareb-Trarza, de 2011/12 a 2013/14);
- o mesmo clube com outro nome é um só (decisão D-29 a), pelas notas das páginas da RSSSF:
  ASC SNIM = CF Cansado ("ASC SNIM were renamed CF Cansado", 2010; a lista: "CF Cansado (includes ASC SNIM)"; de 2014/15
  em diante, ASC SNIM de novo) = Port de la SNIM de l'Armée (1991 a 1993: o vencedor da copa de 1992, que a página de 2000
  chama de "ASC SNIM (winners 1992)");
  FC Tevragh-Zeïne = FC Khaïry ("FC Khaïry were renamed ASC Tevragh Zeïna in January 2009");
  Chemal FC = ASC Tidjikja = FC Tidjikja Sabkha = El Ahmedi ("ASC Tidjikja older name: ASC El Ahmedi"; "ASC Tidjikja were
  renamed Chemal FC", 2022/23);
  Nouakchott King's = ASC Zem-Zem = NASR Zem Zem = NASR de Sebkha ("ASC Zem-Zem older name: ASC NASR de Sebkha"; "ASC
  Zem-Zem changed name to Nouakchott King's", 2016/17);
  FC Ksar = ACS Ksar = ASC Sonader Ksar ("ACS Ksar were renamed FC Ksar", 2023/24; a lista: "ACS Ksar (includes ASC Sonader
  Ksar)");
  ASC Police = ASC Corpus Police (o nome da RSSSF de 2011/12 a 2022/23; a mesma polícia de Nouakchott, "Police" nas
  rodadas); AS Armée Nationale = ASC Armée = AS Forces Armées (ASFA, 1988 a 1991: os 10 clubes de 1991 e de 1992 são os
  mesmos, com a ASFA no lugar do ASC Armée); Trarza AC Médine = FC Médine Trarza (o ogol: "Médine Trarza", 2019 a 2023);
  ASC Gendrim = AS Gendarmerie ("ASC Gendrim is Gendarmerie team", 2004; as rodadas de 2002 usam os dois nomes; MTN1-004);
  FC Trarza Nadi Sporting = FC Legwareb-Trarza ("Le FC Legwareb-Trarza change de nom durant l'intersaison et devient le
  Nadi Sporting Trarza", Wikipédia fr 2013-2014; MTN1-005);
- os dois clubes do Sudão de 2024/25 (convidados) levam o nome que já têm no banco (sdn-1): "Al-Hilal de Omdurman" e
  "Al-Merreikh" (PAIS: SDN);
- ficaram separados (sem fonte que os junte): SDPA Trarza (campeão de 1999), FC Trarza (2006/07 a 2009), FC Trarza
  Nadi Sporting e Trarza AC Médine (todos de Rosso); Amicale Douanes (1988) e AS Douanes (2021 em diante); Ittihad Assaba
  (Kiffa) e ASC Itihad de Sélibaby; Port Autonome de Nouadhibou e FC Nouadhibou. Decisão do Guilherme D-148 A (MTN1-D2,
  MTN1-019): separados, até uma fonte que diga "mudou de nome", nestes quatro pares:
  - FC Trarza (2006/07 a 2009; caiu em 2009) x FC Trarza Nadi Sporting (o FC Legwareb-Trarza subiu em 2011, "Promu de
    D2"): o Soccerway usa o mesmo clube (id QaV9tzgs) para o FC Trarza de 2009 e o de 2011-2012, mas confunde clubes
    nesta liga (chama o Zem Zem de "Teyarett" em 2011-2012);
  - Trarza AC Médine (subiu em 2019 como "ASC Médine (Rosso)") x FC Trarza Nadi Sporting: a Wikipédia en liga o "ASC
    Médine Trarza" a um esboço confuso ("ASC Trarza Nadi Sporting");
  - ADK Moderne (Kaédi; caiu em 2015) x Kaédi FC (subiu em 2017 como campeão da 2ª divisão): o Soccerway usa o mesmo
    clube ("Kaedi", id ETK1WIMp);
  - Amicale Douanes (1988; "AS Amical Douanes" de 1998 a 2000) x AS Douanes (2021/22 em diante): só o nome.

REGRAS: (regex sobre a chave do nome, nome de exibição, primeiro ano, último ano), a primeira que casa vale. O ano é o
ano_inicio da temporada.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "comum-africa"))
from rsssf_africa import chave  # noqa: E402

NKC = ("Nouakchott", "Nouakchott")
NDB = ("Nouadhibou", "Dakhlet Nouadhibou")
ROS = ("Rosso", "Trarza")
ZOU = ("Zouérate", "Tiris Zemmour")
KAE = ("Kaédi", "Gorgol")
KIF = ("Kiffa", "Assaba")
SEL = ("Sélibaby", "Guidimaka")
ATA = ("Atar", "Adrar")
OMD = ("Omdurman", "Cartum")
NADA = ("", "")

_C = r"(?: (?:nouakchott|nouadhibou|rosso|sebkha|sebhka|sabkha|zouerate?|kaedi|kiffa|selibaby|atar|teyarett|omdurman))?"
# nome de exibição -> regex (sobre a chave do nome, com o parêntese da cidade quando há), cidade e região, anos
EXATOS: dict[str, str] = {"unknown team": ""}
# país dos clubes que não são da Mauritânia (os convidados de 2024/25)
PAIS: dict[str, str] = {"Al-Hilal de Omdurman": "SDN", "Al-Merreikh": "SDN"}

_DADOS: list[tuple[str, str, tuple[str, str], int, int]] = [
    ("FC Nouadhibou", r"(?:fc |football club(?: de)? )?nouadhibou(?: asjn)?$|asj nouadhibou$", NDB, 1900, 2100),
    ("Port Autonome de Nouadhibou", r"(?:asc )?port autonome(?: de nouadhibou)?(?: pan)?$", NDB, 1900, 2100),
    ("ASC SNIM", r"(?:asc |cf )?(?:asc )?snim(?: fc)?(?: de)?" + _C + r"(?: cansado)?" + _C + r"$|"
                 r"(?:cf )?cansado" + _C + r"$|port de la snim de l armee$", NDB, 1900, 2100),
    ("FC Tevragh-Zeïne", r"(?:asc )?(?:fc )?tevragh[ -]?zei?ne?a?" + _C + r"$|(?:fc )?tevra$|(?:fc )?khairy$", NKC, 1900,
     2100),
    ("Chemal FC", r"chemal(?: fc)?$|(?:asc |fc )?tidjikja(?: sabkha)?" + _C + r"$|(?:asc )?(?:el )?ahmedi(?: fc)?" + _C + r"$",
     NKC, 1900, 2100),
    ("Nouakchott King's", r"(?:nouakchott )?kings?(?: s)?$|(?:asc )?(?:nasr )?zem ?zem" + _C + r"$|"
                          r"(?:asc |al )?nasr(?: de)?" + _C + r"$", NKC, 1900, 2100),
    ("FC Ksar", r"(?:acs |asc |as |fc )?(?:sonader )?ksar(?: sonader)?" + _C + r"$", NKC, 1900, 2100),
    ("ASC Police", r"(?:asc |as |a s )?(?:corpus )?police" + _C + r"$", NKC, 1900, 2100),
    ("AS Garde Nationale", r"(?:asc |as )?garde(?: nationale?)?" + _C + r"$|(?:asc )?national guard$", NKC, 1900, 2100),
    ("AS Armée Nationale", r"(?:asc |as |sc )?armee(?: nationale)?(?: mauritanienne)?" + _C + r"$|"
                           r"as forces armees(?: asfa)?$", NKC, 1900, 2100),
    ("ASAC Concorde", r"(?:asac |asa |as |asc )?concorde" + _C + r"$", NKC, 1900, 2100),
    # (o "AS Gendarmerie" das rodadas 21, 25 e 27 de 2002 é o ASC Gendrim: "ASC Gendrim is Gendarmerie team", maur04;
    # MTN1-004)
    ("ASC Gendrim", r"(?:asc )?gendrim" + _C + r"$|(?:as )?gendarmerie$", NKC, 1900, 2100),
    ("ASC Kédia", r"(?:asc )?kedia(?: de)?" + _C + r"$", ZOU, 1900, 2100),
    ("ASC Mauritel", r"(?:asc )?mauritel(?: mobiles?)?(?: fc)?" + _C + r"$", NKC, 1900, 2100),
    ("ASC Air Mauritanie", r"(?:asc )?air mauritanie(?: ascam)?" + _C + r"$|ascam$", NKC, 1900, 2100),
    ("ASC Entente Sebkha", r"(?:asc )?entente(?: fc)?(?: de)?(?: sebkha| sabkha)?" + _C + r"$", NKC, 1900, 2100),
    ("Delta FC", r"delta(?: fc)?(?: teyarett)?$", NKC, 1900, 2100),
    ("Terrouzi FC", r"terr?o?u?zi(?: fc)?" + _C + r"$", ROS, 1900, 2100),
    ("ACAS Teyarett", r"acas(?: de)? teyarett$", NKC, 1900, 2100),
    ("ACAS Teyarett", r"teyarett$", NKC, 2005, 2005),
    ("SDPA Trarza", r"s[dp][pd]a (?:trarza|rosso)" + _C + r"$", ROS, 1900, 2100),
    ("Trarza AC Médine", r"(?:fc )?medine trarza$|trarza ac(?: medine(?: de rosso)?)?$", ROS, 1900, 2100),
    # (o FC Legwareb-Trarza de 2011/12 e 2012/13 é o FC Trarza Nadi Sporting: "Le FC Legwareb-Trarza change de nom durant
    # l'intersaison et devient le Nadi Sporting Trarza", Wikipédia fr 2013-2014; MTN1-005)
    ("FC Trarza Nadi Sporting", r"(?:fc )?legwareb trarza" + _C + r"$", ROS, 1900, 2100),
    ("FC Trarza Nadi Sporting", r"trarza$", ROS, 2011, 2012),
    ("FC Trarza Nadi Sporting", r"(?:fc )?trarza nadi sporting" + _C + r"$|nadi sporting trarza$", ROS, 1900, 2100),
    ("FC Trarza Nadi Sporting", r"trarza$", ROS, 2013, 2013),
    ("FC Trarza", r"(?:fc )?trarza" + _C + r"$", ROS, 1900, 2010),
    ("ASC Imraguens", r"(?:asc |as )?im[a]?raguens" + _C + r"$", NDB, 1900, 2100),
    ("Ittihad Assaba", r"(?:asc )?(?:ittihad )?assaba(?: sc| sport club)?$|ittihad assaba sc$", KIF, 1900, 2100),
    ("ASC Itihad de Sélibaby", r"(?:asc )?itihad(?: selibaby)?$|selibaby$", SEL, 1900, 2100),
    ("ADK Moderne", r"(?:adk )?moderne" + _C + r"$", KAE, 1900, 2100),
    ("ASC Guemeul", r"(?:asc |fc )?guemeul(?: de satara)?" + _C + r"$", ROS, 1900, 2100),
    ("UC Lasa", r"(?:uc )?lasa" + _C + r"$", NDB, 1900, 2100),
    ("AJ Riadh", r"aj riadh$|(?:amicale|academie) jeunesse(?: riadh)?$", NKC, 1900, 2100),
    ("FC Deuz", r"(?:fc )?deuz$", NKC, 1900, 2100),
    ("FC Teïssir", r"(?:fc )?teissir(?: d atar)?$", ATA, 1900, 2100),
    ("FC Toujounine", r"(?:fc )?toujounine$", NKC, 1900, 2100),
    ("FC Sahel", r"(?:fc )?sahel$", NDB, 1900, 2100),   # ("FC Sahel (Nouadhibou) ... Promoted", maur2019; MTN1-018)
    ("JAHE El Mina", r"jahe(?: el mina)?$", NKC, 1900, 2100),
    ("FC Gourel Sangué", r"(?:fc )?gourel sangue" + _C + r"$", KAE, 1900, 2100),
    ("FC Inter Nouakchott", r"(?:fc )?inter nouakchott$", NKC, 1900, 2100),
    ("Kaédi FC", r"kaedi(?: fc| football club)?$", KAE, 1900, 2100),
    ("ASC Entou", r"(?:asc |as )?entou(?: de kiffa)?$", KIF, 1900, 2100),
    ("FC Nzidane", r"(?:fc )?n ?zidane$", NADA, 1900, 2100),
    ("AS Pompiers", r"(?:as )?pompiers$", NKC, 1900, 2100),
    ("AS Douanes", r"(?:as )?douanes$", NKC, 2010, 2100),
    ("Amicale Douanes", r"(?:as )?amicale? douanes$", NKC, 1900, 2100),
    ("ASC Touldé", r"(?:asc )?toulde$", NADA, 1900, 2100),
    ("Nouakchott Académie", r"nouakchott academ(?:ie|y)$", NKC, 1900, 2100),
    ("ASC Dar Naïm", r"(?:asc )?dar naim$", NKC, 1900, 2100),
    ("ASC Dar El Barka", r"(?:asc )?dar el barka$", NADA, 1900, 2100),
    ("AMSME", r"amsme$", NKC, 1900, 2100),   # ("AMSME d El Mina (Sebkha)", maur07: El Mina, Nouakchott; MTN1-018)
    ("JA SOCOGIM", r"(?:ja )?(?:asc )?socogim$", NKC, 1900, 2100),
    ("ASC Oasis d'Atar", r"(?:asc )?oasis(?: d atar)?$", ATA, 1900, 2100),
    ("SMCP", r"smcp" + _C + r"$", NDB, 1900, 2100),
    ("ASC CNSS", r"(?:asc )?cnss$|caisse nationale securite sociale(?: cnss)?$", NKC, 1900, 2100),
    ("ASC PTT", r"(?:asc |as )?ptt$|as postes telegrammes telephones$", NKC, 1900, 2100),
    ("Gharmata", r"gharmata$", NADA, 1900, 2100),
    ("ASC Sonalec", r"(?:asc )?sonalec" + _C + r"$", NKC, 1900, 2100),
    ("Al-Hilal de Omdurman", r"al hilal(?: omdurman)?$", OMD, 1900, 2100),
    ("Al-Merreikh", r"al merreikh(?: omdurman)?$", OMD, 1900, 2100),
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
    ("ACS Ksar (Nouakchott)") vale primeiro como parte do nome; sem regra assim, sai."""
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
