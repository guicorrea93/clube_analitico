"""Clubes da liga do Sri Lanka: o nome de exibição de cada grafia das fontes (RSSSF, ogol, Wikipédia) e a cidade.

Regra de identidade (D-29 a): troca de nome na mesma cidade = mesmo clube; compra ou transferência da vaga e refundação
= outro clube; fusão só continua um clube quando o novo fica com a história dele. As fontes de identidade são a lista de
campeões da RSSSF (srilankachamp.html, de 11/08/2026: "Defenders FC (Colombo) [includes Army SC]"), a lista de datas de
fundação da RSSSF (srilankafound.html, de 29/10/2025), as notas das páginas de temporada ("[*1] SL Army SC were renamed
Defenders FC", 2018/19), os artigos dos clubes na Wikipédia em inglês (wikipedia/clubes/) e as tabelas da Wikipédia. As
regras foram conferidas casando a tabela da RSSSF com os jogos, e com a tabela da Wikipédia pelos números.

Os casos (decisões do agente pela D-29 a):
- Defenders FC = Army SC = SL Army SC = Sri Lanka Army: "Defenders FC Colombo [founded as Army FC]", 1963 (lista de
  fundação); "[*1] SL Army SC were renamed Defenders FC" (RSSSF 2018/19); "Formed in 1963 as Sri Lanka Army SC, it was
  renamed to Defenders FC in 2018" (Wikipédia). A lista de campeões soma os títulos (2008 e 2018/19). O ogol usa o nome
  atual (Defenders FC) também em 2010/11 e 2011/12. O "Army Bullets" de 1988 (Colombo FL) fica à parte: na copa de
  1998/99 o "Army Bullets SC (Colombo)" e o Army jogaram ao mesmo tempo (grupos 5 e 3/4).
- Blue Eagles SC (Colombo) = Air Force SC = SL Air Force SC: "Air Force (as Blue Eagles)" (RSSSF 2018/19); a Wikipédia
  liga o "Blue Eagles" de 2021 ao artigo do Air Force SC. O "Sri Lanka SC" do ogol (código 66119) é o Air Force: os
  jogos casam com os do SL Air Force da RSSSF (2010/11, rodada 1: Java Lane 2-2 SL Air Force; ogol: Java Lane 2-2 Sri
  Lanka SC) e o ogol não tem outro Air Force; o "Blue Eagle" do ogol em 2021 também.
- Navy Sea Hawks FC = Navy SC = SL Navy SC = Sri Lanka Navy SC = Sea Hawks FC (2021, 2026): "[*2] SL Navy SC were
  renamed Navy Sea Hawks SC" (RSSSF 2018/19); "In 2018, Sri Lanka Navy SC was renamed to Navy Sea Hawks FC"
  (Wikipédia); o ogol usa o mesmo código (66039) para "Navy SC" e "Navy Sea Hawks".
- Sri Lanka Police SC = Police SC = SL Police SC: "Police SC Colombo", 1897 (lista de fundação).
- Civil Security SC = Nandimithra SC: "[*] Nandimithra SC were renamed Civil Security SC" (RSSSF 2016/17; a Wikipédia
  diz "Civil Security Force"); "Nandrimithra" no ogol.
- Ratnam SC = Ratnams SC = Ratnam: de Kotahena, Colombo (1950). "Ratman" (Champions of Champions de 2012, fora) é grafia.
- Old Bens SC = Old Benedictans (1989): "Old Benedictans SC Colombo", 1958 (lista de fundação).
- Matara City SC = Matara SC (2003 a 2004/05): o artigo "Matara SC" da Wikipédia redireciona para o "Matara City Club";
  "Matara SC", 1944 (lista de fundação, sem outro clube de Matara).
- New Young's FC = New Young's SC = New Young SC = New Youngs (Wennappuwa, 1986).
- Jupiters SC = Jupiter SC = Jupiter's SC (Negombo, 1952).
- Upcountry Lions SC = Up Country Lions (Nawalapitiya, 2011).
- Red Star FC (Ratmalana) = Red Stars SC (2018/19): "Red Stars FC Ratmalana", 2010 (lista de fundação; há também um
  "Red Star SC Ratmalana" de 1997, que não jogou a 1ª divisão no escopo).
- Colombo FC: o de 2008 ("not identical with 1880 founded club", lista de fundação).
- York SC: há dois. O da Colombo Football League (1985, 1988 e a Super League de 1989, organizada por ela) é o de
  Colombo ("York SC Colombo", 1985, lista de fundação; "York SC (Colombo)" na copa de 1998/99). O da Bristol League e da
  Premier League (1998/99: "York SC (Kandy)"; 2000/01; 2004/05 a 2007: "Kandy York", "York SC (Kandy)") é o de Kandy
  ("Kandy York SC (Kandy)" na copa de 1998/99, no mesmo torneio do de Colombo). O "York" de 1996 fica com o de Kandy (o
  Bristol League; a confirmar). O vice de 1985 é o de Colombo.
- Youngsters SC (Kandana): o "Young Stars"/"Young Star" de 2000/01 (dois jogos) é o Youngsters SC: não há Young Stars
  na tabela de 22 clubes, e o Youngsters SC está nela (21º); o "Young Stars SC (Kandana)" da copa de 1998/99 é de outra
  divisão. O "XI Youngsters" de 1985 é outro clube ("Eleven Youngsters SC" na copa de 1985/86).
- Renown SC = Renown (Colombo, 1960 na lista de fundação; 1981 na Wikipédia): a página de 1997/98 diz "Renown SC
  (Kandy)" na semifinal, por engano (a lista de campeões: "Renown SC (Colombo)").
- Wanathamulla Youth SC = Wanathamulia Youth SC (2000/01, grafia; a lista de fundação também escreve "Wanathamulia").
- Java Lane SC = "Jave Lane" (2008) e "Jaca Lane" (2002), grafias.
- Blue Star SC (Kalutara, 1978) = Blue Stars.
Nome de exibição: o nome atual sem o patrocínio, com o "SC" ou o "FC" da RSSSF ("Saunders SC", "Colombo FC"). Leva a
cidade entre parênteses, como a RSSSF escreve, o nome que já existe no banco ou em outro pacote: Renown (NZL), Don Bosco
(HAI, PUR), Victory (HAI, MDV), Red Star (FRA, VAN), Crystal Palace (ENG), Blue Eagles (MWI), Municipal (GUA); e os
dois York SC. Conferido no banco (só leitura) e nos clubes.csv dos pacotes em 23/12/2026.

Uso: clube(nome, temporada) -> nome de exibição ou None; CLUBES[exibição] = (cidade, região (província), país).
"""
from __future__ import annotations

import re
import unicodedata

CLUBES: dict[str, tuple[str, str, str]] = {
    "Aluthkade Rangers SC": ("Colombo", "Ocidental", "SRI"),
    "Army Bullets SC": ("Colombo", "Ocidental", "SRI"),
    "Black Square SC": ("Colombo", "Ocidental", "SRI"),
    "Blue Eagles SC (Colombo)": ("Colombo", "Ocidental", "SRI"),
    "Blue Star SC": ("Kalutara", "Ocidental", "SRI"),
    "Civil Security SC": ("Colombo", "Ocidental", "SRI"),
    "Colombo FC": ("Colombo", "Ocidental", "SRI"),
    "Colpetty United SC": ("Colombo", "Ocidental", "SRI"),
    "Cooray SC": ("Colombo", "Ocidental", "SRI"),
    "Crystal Palace SC (Gampola)": ("Gampola", "Central", "SRI"),
    "CTB SC": ("Colombo", "Ocidental", "SRI"),
    "Defenders FC": ("Colombo", "Ocidental", "SRI"),
    "Don Bosco SC (Negombo)": ("Negombo", "Ocidental", "SRI"),
    "High Landers SC": ("Ratnapura", "Sabaragamuwa", "SRI"),
    "Hyline SC": ("Kandy", "Central", "SRI"),
    "Java Lane SC": ("Colombo", "Ocidental", "SRI"),
    "Jupiters SC": ("Negombo", "Ocidental", "SRI"),
    "Kalutara Park SC": ("Kalutara", "Ocidental", "SRI"),
    "Madyamalanka SC": ("", "", "SRI"),
    "Maligawatte Youth SC": ("Colombo", "Ocidental", "SRI"),
    "Matara City SC": ("Matara", "Meridional", "SRI"),
    "Moragasmulla SC": ("Rajagiriya", "Ocidental", "SRI"),
    "Municipal SC (Colombo)": ("Colombo", "Ocidental", "SRI"),
    "Navy Sea Hawks FC": ("Welisara", "Ocidental", "SRI"),
    "Negombo Youth SC": ("Negombo", "Ocidental", "SRI"),
    "New York SC": ("", "", "SRI"),
    "New Young's FC": ("Wennappuwa", "Noroeste", "SRI"),
    "Nomads SC": ("", "", "SRI"),
    "Old Bens SC": ("Colombo", "Ocidental", "SRI"),
    "Pelicans SC": ("Kurunegala", "Noroeste", "SRI"),
    "Pettah United SC": ("Colombo", "Ocidental", "SRI"),
    "Ratnam SC": ("Colombo", "Ocidental", "SRI"),
    "Red Diamonds SC": ("Kandy", "Central", "SRI"),
    "Red Star FC (Ratmalana)": ("Ratmalana", "Ocidental", "SRI"),
    "Renown SC (Colombo)": ("Colombo", "Ocidental", "SRI"),
    "Saunders SC": ("Colombo", "Ocidental", "SRI"),
    "Serendib SC": ("", "", "SRI"),
    "Solid SC": ("Anuradhapura", "Centro-Norte", "SRI"),
    "Sri Lanka Police SC": ("Colombo", "Ocidental", "SRI"),
    "Sunny Mount SC": ("", "", "SRI"),
    "Super Beach SC": ("Kalutara", "Ocidental", "SRI"),
    "Super Sun SC": ("Beruwala", "Ocidental", "SRI"),
    "Thihariya Youth SC": ("Thihariya", "Ocidental", "SRI"),
    "Upcountry Lions SC": ("Nawalapitiya", "Central", "SRI"),
    "Victory SC (Colombo)": ("Colombo", "Ocidental", "SRI"),
    "Wanathamulla Youth SC": ("Colombo", "Ocidental", "SRI"),
    "XI Youngsters SC": ("", "", "SRI"),
    "York SC (Colombo)": ("Colombo", "Ocidental", "SRI"),
    "York SC (Kandy)": ("Kandy", "Central", "SRI"),
    "Youngsters SC": ("Kandana", "Ocidental", "SRI"),
}

YORK_COLOMBO = {"1985", "1988", "1989"}


def _york(tp: str) -> str:
    return "York SC (Colombo)" if tp in YORK_COLOMBO else "York SC (Kandy)"


# chave (sem acento, sem a cidade entre parênteses, sem "SC"/"FC", só letras e números) -> exibição; ou uma função da
# temporada
REGRAS: dict[str, object] = {
    "aluthkaderangers": "Aluthkade Rangers SC",
    "armybullets": "Army Bullets SC",
    "blacksquare": "Black Square SC",
    "airforce": "Blue Eagles SC (Colombo)", "slairforce": "Blue Eagles SC (Colombo)", "blueeagles": "Blue Eagles SC (Colombo)",
    "blueeagle": "Blue Eagles SC (Colombo)", "srilanka": "Blue Eagles SC (Colombo)", "airforcesportsclub": "Blue Eagles SC (Colombo)",
    "bluestar": "Blue Star SC", "bluestars": "Blue Star SC", "bluestarkalutara": "Blue Star SC",
    "civilsecurity": "Civil Security SC", "civilsecurityforce": "Civil Security SC", "nandimithra": "Civil Security SC",
    "nandrimithra": "Civil Security SC",
    "colombo": "Colombo FC",
    "colpettyunited": "Colpetty United SC",
    "cooray": "Cooray SC",
    "crystalpalace": "Crystal Palace SC (Gampola)",
    "ctb": "CTB SC",
    "army": "Defenders FC", "slarmy": "Defenders FC", "srilankaarmy": "Defenders FC", "defenders": "Defenders FC",
    "srilankaarmysportsclubfootball": "Defenders FC", "defendersfootball": "Defenders FC",
    "donbosco": "Don Bosco SC (Negombo)",
    "highlanders": "High Landers SC",
    "hyline": "Hyline SC",
    "javalane": "Java Lane SC", "javelane": "Java Lane SC", "jacalane": "Java Lane SC",
    "jupiter": "Jupiters SC", "jupiters": "Jupiters SC", "jupitersnegombo": "Jupiters SC",
    "kalutarapark": "Kalutara Park SC",
    "madyamalanka": "Madyamalanka SC",
    "maligawatteyouth": "Maligawatte Youth SC", "maligawattayouth": "Maligawatte Youth SC",
    "matara": "Matara City SC", "mataracity": "Matara City SC",
    "moragasmulla": "Moragasmulla SC",
    "municipal": "Municipal SC (Colombo)",
    "navy": "Navy Sea Hawks FC", "slnavy": "Navy Sea Hawks FC", "srilankanavy": "Navy Sea Hawks FC",
    "navyseahawks": "Navy Sea Hawks FC", "seahawks": "Navy Sea Hawks FC", "srilankanavysportsclubfootball": "Navy Sea Hawks FC",
    "negomboyouth": "Negombo Youth SC", "negombo": "Negombo Youth SC", "negomboy": "Negombo Youth SC",
    "nagomboyouth": "Negombo Youth SC", "negamboyouth": "Negombo Youth SC",
    "newyork": "New York SC",
    "newyoung": "New Young's FC", "newyoungs": "New Young's FC",
    "nomads": "Nomads SC",
    "oldbens": "Old Bens SC", "oldbenedictans": "Old Bens SC",
    "pelicans": "Pelicans SC",
    "pettahunited": "Pettah United SC", "pettahu": "Pettah United SC",
    "ratnam": "Ratnam SC", "ratnams": "Ratnam SC", "ratman": "Ratnam SC",
    "reddiamond": "Red Diamonds SC", "reddiamonds": "Red Diamonds SC",
    "redstar": "Red Star FC (Ratmalana)", "redstars": "Red Star FC (Ratmalana)",
    "renown": "Renown SC (Colombo)",
    "saunders": "Saunders SC",
    "serendib": "Serendib SC",
    "solid": "Solid SC",
    "police": "Sri Lanka Police SC", "slpolice": "Sri Lanka Police SC", "srilankapolicesportsclubfootball": "Sri Lanka Police SC",
    "sunnymount": "Sunny Mount SC",
    "superbeach": "Super Beach SC",
    "supersun": "Super Sun SC",
    "thihariyayouth": "Thihariya Youth SC",
    "upcountrylions": "Upcountry Lions SC", "countrylions": "Upcountry Lions SC",
    "victory": "Victory SC (Colombo)",
    "wanathamullayouth": "Wanathamulla Youth SC", "wanathamuliayouth": "Wanathamulla Youth SC",
    "wanathamulla": "Wanathamulla Youth SC",
    "xiyoungsters": "XI Youngsters SC",
    "york": _york, "kandyyork": "York SC (Kandy)", "yorkkandy": "York SC (Kandy)",
    "youngsters": "Youngsters SC",
    "youngstar": lambda tp: "Youngsters SC" if tp == "2000/01" else None,
    "youngstars": lambda tp: "Youngsters SC" if tp == "2000/01" else None,
}


def chave(nome: str) -> str:
    """A chave da grafia: sem acento, sem a cidade entre parênteses (menos o "(Kandy)" do York), sem "SC", "FC",
    "Sports Club" e "Football Club", só letras e números ("Ratnam SC (Kotahena)" -> "ratnam"; "New Young's FC
    (Wennapuwa)" -> "newyoungs")."""
    s = unicodedata.normalize("NFKD", nome).encode("ascii", "ignore").decode().lower()
    if "york" in s and "kandy" in s:
        return "kandyyork"
    if "york" in s and "colombo" in s and "new york" not in s:
        return "yorkcolombo"
    s = re.sub(r"\([^)]*\)", " ", s)
    s = re.sub(r"\b(s\.?c\.?|f\.?c\.?|football club|sports club|club)\b", " ", s)
    s = re.sub(r"\[\[|\]\]", "", s)
    return re.sub(r"[^a-z0-9]", "", s)


def clube(nome: str, tp: str) -> str | None:
    k = chave(nome)
    if k == "yorkcolombo":
        return "York SC (Colombo)"
    r = REGRAS.get(k)
    if r is None and k.endswith("kalutara"):
        r = REGRAS.get(k[:-8])
    if r is None and k.endswith("negombo"):
        r = REGRAS.get(k[:-7])
    if callable(r):
        r = r(tp)
    return r


if __name__ == "__main__":
    import sys
    sys.stdout.reconfigure(encoding="utf-8")
    faltam = {r for r in REGRAS.values() if isinstance(r, str)} - set(CLUBES)
    print("sem CLUBES:", faltam)
