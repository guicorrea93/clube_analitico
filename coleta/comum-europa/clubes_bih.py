"""Cadastro dos clubes bósnios (bih-1).

Chave: o nome de exibição no painel, o nome do artigo da Wikipédia (en) sem a sigla (FK, NK, HNK, HŠK, OFK) e sem o ano
dos refundados ("Sarajevo", "Željezničar Sarajevo", "Zrinjski Mostar", "Široki Brijeg"; "Glasinac Sokolac", artigo OFK
Glasinac 2011; "Troglav Livno", artigo NK Troglav 1918 Livno). O Borac Banja Luka tem a mesma chave do clubes_srb.py
(jogou a liga da RF Iugoslávia em 1992/93). País: BIH.

Identidade (Guilherme, 22/12/2026, identidade 1): um clube por artigo da Wikipédia (em inglês), seguindo os
redirecionamentos (consulta de 22/12/2026): o NK Zenica (o ZSK de 1994/95, "Zenica" até 1998/99) com o NK Đerzelez
(1999/00 e 2000/01); o FK Bosna Visoko com o NK Bosna Visoko; o NK Brotnjo com o HNK Brotnjo; o NK Posušje com o HŠK
Posušje; o HNK Ljubuški com o NK Ljubuški; o GOŠK Gabela com o NK GOŠK Gabela; o FK Olimpic com o FK Olimpik; o FK
Glasinac Sokolac com o OFK Glasinac 2011; o NK Troglav Livno com o NK Troglav 1918 Livno; o FK Alfa Modriča (o "Modriča
Maksima" da RSSSF) com o FK Modriča. Exceção aprovada: o "Drina Zvornik (Živinice)" das ligas bosníacas de 1996/97 a
1999/00, clube de refugiados de Zvornik em Živinice (link vermelho "FK Drina Zvornik-Živinice"), fica separado do FK
Drina Zvornik sérvio (desde 2010/11 na Premijer Liga), dono do artigo.

Clubes sem artigo em inglês (links vermelhos ou para a Wikipédia bósnia, ":bs:"), com chave própria pelo nome do link:
Rudar Breza, Rudar Zenica, Vrbanjuša Sarajevo, Zmaj od Bosne, Natron Maglaj e Usora Žabljak (o "Usora (Žepče)" de
1994/95), além do Drina Zvornik (Živinice).

Nas fontes sem link: OGOL (código do ogol -> chave) e PADROES (nome normalizado -> chave; a RSSSF escreve "Zeljeznicar",
"Rudar /K/", "Zmaj od B.", "Dzerdelez Zenica", "Modrica Maksima").
"""
from __future__ import annotations

import re
import unicodedata

CLUBES: dict[str, list] = {
    "BSK Banja Luka": ["Banja Luka", "BIH"], "Borac Banja Luka": ["Banja Luka", "BIH"],
    "Bosna Visoko": ["Visoko", "BIH"], "Brotnjo": ["Čitluk", "BIH"], "Budućnost Banovići": ["Banovići", "BIH"],
    "Drina Zvornik": ["Zvornik", "BIH"], "Drina Zvornik (Živinice)": ["Živinice", "BIH"],
    "GOŠK Gabela": ["Gabela", "BIH"], "Glasinac Sokolac": ["Sokolac", "BIH"], "Gradina": ["Srebrenik", "BIH"],
    "Grude": ["Grude", "BIH"], "Igman Konjic": ["Konjic", "BIH"], "Iskra Bugojno": ["Bugojno", "BIH"],
    "Jedinstvo Bihać": ["Bihać", "BIH"], "Kiseljak": ["Kiseljak", "BIH"], "Kozara Gradiška": ["Gradiška", "BIH"],
    "Krajina Cazin": ["Cazin", "BIH"], "Krupa": ["Krupa na Vrbasu", "BIH"], "Laktaši": ["Laktaši", "BIH"],
    "Leotar": ["Trebinje", "BIH"], "Ljubuški": ["Ljubuški", "BIH"], "Metalleghe-BSI": ["Jajce", "BIH"],
    "Mladost Doboj Kakanj": ["Kakanj", "BIH"], "Mladost Gacko": ["Gacko", "BIH"],
    "Mladost Velika Obarska": ["Velika Obarska", "BIH"], "Modriča": ["Modriča", "BIH"],
    "Natron Maglaj": ["Maglaj", "BIH"], "Olimpik": ["Sarajevo", "BIH"], "Orašje": ["Orašje", "BIH"],
    "Posušje": ["Posušje", "BIH"], "Radnik Bijeljina": ["Bijeljina", "BIH"], "Radnik Hadžići": ["Hadžići", "BIH"],
    "Radnički Lukavac": ["Lukavac", "BIH"], "Rudar Breza": ["Breza", "BIH"], "Rudar Kakanj": ["Kakanj", "BIH"],
    "Rudar Prijedor": ["Prijedor", "BIH"], "Rudar Ugljevik": ["Ugljevik", "BIH"], "Rudar Zenica": ["Zenica", "BIH"],
    "Sarajevo": ["Sarajevo", "BIH"], "Slaven Živinice": ["Živinice", "BIH"],
    "Slavija Sarajevo": ["Istočno Sarajevo", "BIH"], "Sloboda Tuzla": ["Tuzla", "BIH"], "Sloga Doboj": ["Doboj", "BIH"],
    "TOŠK Tešanj": ["Tešanj", "BIH"], "Travnik": ["Travnik", "BIH"], "Troglav Livno": ["Livno", "BIH"],
    "Turbina Jablanica": ["Jablanica", "BIH"], "Tuzla City": ["Tuzla", "BIH"], "Usora Žabljak": ["Žabljak (Usora)", "BIH"],
    "Velež Mostar": ["Mostar", "BIH"], "Vitez": ["Vitez", "BIH"], "Vrbanjuša Sarajevo": ["Sarajevo", "BIH"],
    "Zmaj od Bosne": ["Tuzla", "BIH"], "Zrinjski Mostar": ["Mostar", "BIH"], "Zvijezda 09": ["Bijeljina", "BIH"],
    "Zvijezda Gradačac": ["Gradačac", "BIH"], "Čapljina": ["Čapljina", "BIH"], "Čelik Zenica": ["Zenica", "BIH"],
    "Đerzelez": ["Zenica", "BIH"], "Široki Brijeg": ["Široki Brijeg", "BIH"], "Žepče": ["Žepče", "BIH"],
    "Željezničar Sarajevo": ["Sarajevo", "BIH"],
}

# alvo do link da Wikipédia (como está nas tabelas e nas matrizes das temporadas) -> chave
LINKS = {
    "FK BSK Banja Luka": "BSK Banja Luka", "FK Borac Banja Luka": "Borac Banja Luka", "FK Bosna Visoko": "Bosna Visoko",
    "NK Bosna Visoko": "Bosna Visoko", "NK Brotnjo": "Brotnjo", "HNK Brotnjo": "Brotnjo",
    "FK Budućnost Banovići": "Budućnost Banovići", "FK Drina Zvornik": "Drina Zvornik",
    "FK Drina Zvornik-Živinice": "Drina Zvornik (Živinice)", "GOŠK Gabela": "GOŠK Gabela", "NK GOŠK Gabela": "GOŠK Gabela",
    "FK Glasinac Sokolac": "Glasinac Sokolac", "OFK Glasinac 2011": "Glasinac Sokolac", "OFK Gradina": "Gradina",
    "HNK Grude": "Grude", "FK Igman Konjic": "Igman Konjic", "NK Iskra Bugojno": "Iskra Bugojno",
    "NK Jedinstvo Bihać": "Jedinstvo Bihać", "NK Kiseljak": "Kiseljak", "FK Kozara Gradiška": "Kozara Gradiška",
    "FK Krajina Cazin": "Krajina Cazin", "FK Krupa": "Krupa", "FK Laktaši": "Laktaši", "FK Leotar": "Leotar",
    "HNK Ljubuški": "Ljubuški", "NK Ljubuški": "Ljubuški", "NK Metalleghe-BSI": "Metalleghe-BSI",
    "FK Mladost Doboj Kakanj": "Mladost Doboj Kakanj", "FK Mladost Gacko": "Mladost Gacko",
    "FK Mladost Velika Obarska": "Mladost Velika Obarska", "FK Modriča": "Modriča", "FK Alfa Modriča": "Modriča",
    ":bs:NK Natron Maglaj": "Natron Maglaj", "NK Natron Maglaj": "Natron Maglaj", "FK Olimpik": "Olimpik",
    "FK Olimpic": "Olimpik", "FK Olimpic Sarajevo": "Olimpik", "HNK Orašje": "Orašje", "NK Posušje": "Posušje",
    "HŠK Posušje": "Posušje", "FK Radnik Bijeljina": "Radnik Bijeljina", "FK Radnik Hadžići": "Radnik Hadžići",
    "FK Radnički Lukavac": "Radnički Lukavac", "FK Rudar Breza": "Rudar Breza", ":bs:FK Rudar Breza": "Rudar Breza",
    "FK Rudar Kakanj": "Rudar Kakanj", "FK Rudar Prijedor": "Rudar Prijedor", "FK Rudar Ugljevik": "Rudar Ugljevik",
    "FK Rudar Zenica": "Rudar Zenica", "FK Sarajevo": "Sarajevo", "NK Slaven Živinice": "Slaven Živinice",
    "FK Slavija Sarajevo": "Slavija Sarajevo", "FK Sloboda Tuzla": "Sloboda Tuzla", "FK Sloga Doboj": "Sloga Doboj",
    "NK TOŠK Tešanj": "TOŠK Tešanj", "NK Travnik": "Travnik", "NK Troglav Livno": "Troglav Livno",
    "NK Troglav 1918 Livno": "Troglav Livno", "FK Turbina Jablanica": "Turbina Jablanica", "FK Tuzla City": "Tuzla City",
    "NK Usora Žabljak": "Usora Žabljak", ":bs:NK Usora Žabljak": "Usora Žabljak", "FK Velež Mostar": "Velež Mostar",
    "NK Vitez": "Vitez", "FK Vrbanjuša Sarajevo": "Vrbanjuša Sarajevo", ":bs:FK Vrbanjuša": "Vrbanjuša Sarajevo",
    "FK Zmaj od Bosne": "Zmaj od Bosne", "HŠK Zrinjski Mostar": "Zrinjski Mostar", "FK Zvijezda 09": "Zvijezda 09",
    "NK Zvijezda Gradačac": "Zvijezda Gradačac", "NK Zvijezda Gradacac": "Zvijezda Gradačac",
    "HNK Čapljina": "Čapljina", "NK Čelik Zenica": "Čelik Zenica", "NK Zenica": "Đerzelez", "NK Đerzelez": "Đerzelez",
    "NK Široki Brijeg": "Široki Brijeg", "NK Žepče": "Žepče", "FK Željezničar Sarajevo": "Željezničar Sarajevo",
    # (links dos quadros de resultados e das matrizes: o FK Leotar Trebinje e o NK Gradina Srebrenik redirecionam para o
    # FK Leotar e o OFK Gradina; os vermelhos "NK Usora" e "NK Zmaj od Bosne" são os clubes que a tabela da mesma
    # temporada liga a ":bs:NK Usora Žabljak" e a "FK Zmaj od Bosne")
    "FK Leotar Trebinje": "Leotar", "NK Gradina Srebrenik": "Gradina", "NK Usora": "Usora Žabljak",
    "NK Zmaj od Bosne": "Zmaj od Bosne",
}

# código do ogol -> chave (preenchido pelos calendários; desde 2002/03)
OGOL: dict[str, str] = {
    "1808": "Borac Banja Luka", "4260": "Budućnost Banovići", "27598": "Drina Zvornik", "288951": "Modriča",
    "1810": "Modriča", "66420": "BSK Banja Luka", "1813": "Glasinac Sokolac", "60335": "Igman Konjic",
    "58781": "Kozara Gradiška", "105068": "Krupa", "15339": "Laktaši", "29862": "Radnik Bijeljina",
    "42624": "Rudar Prijedor", "1812": "Rudar Ugljevik", "1020": "Sarajevo", "4261": "Slavija Sarajevo",
    "1805": "Sloboda Tuzla", "14272": "GOŠK Gabela", "1803": "Orašje", "1806": "Posušje", "166": "Leotar",
    "100804": "Mladost Doboj Kakanj", "60480": "Mladost Gacko", "84639": "Mladost Velika Obarska", "27597": "Bosna Visoko",
    "1814": "Brotnjo", "1811": "Čelik Zenica", "72739": "Gradina", "14271": "Jedinstvo Bihać",
    "105284": "Metalleghe-BSI", "1802": "Široki Brijeg", "73894": "Vitez", "1804": "Žepče",
    "15338": "Zvijezda Gradačac", "31376": "Olimpik", "30960": "Sloga Doboj", "1809": "Travnik",
    "229586": "Tuzla City", "8218": "Velež Mostar", "1037": "Željezničar Sarajevo", "zrinjski-mostar": "Zrinjski Mostar",
    "232335": "Zvijezda 09",
    # (o "Novi Travnik" do ogol de 2003/04 a 2007/08, código 109149, é o NK Travnik: OGOL_CLUBE_ERRADO no importador)
}

# nome normalizado (o da RSSSF: "zeljeznicar", "rudar k", "zmaj od b") -> chave, para a RSSSF e o ogol sem código
PADROES: list[tuple[str, str]] = [
    (r"^zeljeznicar( sarajevo)?$", "Željezničar Sarajevo"),
    (r"^(fk )?sarajevo( sarajevo)?$", "Sarajevo"),
    (r"^celik( zenica)?$", "Čelik Zenica"),
    (r"^sloboda( tuzla)?$", "Sloboda Tuzla"),
    (r"^velez( mostar)?$", "Velež Mostar"),
    (r"^borac( banja luka| bl)?$", "Borac Banja Luka"),
    (r"^bsk( banja luka)?$", "BSK Banja Luka"),
    (r"^(hsk )?zrinj?ski( mostar)?$", "Zrinjski Mostar"),
    (r"^siroki( brijeg)*$", "Široki Brijeg"),
    (r"^posusje", "Posušje"),
    (r"^brotnjo", "Brotnjo"),
    (r"^orasje", "Orašje"),
    (r"^leotar", "Leotar"),
    (r"^rudar (k|kakanj)$", "Rudar Kakanj"),
    (r"^rudar (b|breza)$", "Rudar Breza"),
    (r"^rudar (z|zenica)$", "Rudar Zenica"),
    (r"^rudar (u|ugljevik)$", "Rudar Ugljevik"),
    (r"^rudar (p|prijedor)$", "Rudar Prijedor"),
    (r"^(zsk|zenica)( zenica)?$|^d[jz]?[zd]?er[zd]elez", "Đerzelez"),
    (r"^bosna( visoko)?$", "Bosna Visoko"),
    (r"^(nk )?jedinstvo( bihac)?$", "Jedinstvo Bihać"),
    (r"^olimpi[kc]( sarajevo)?$", "Olimpik"),
    (r"^(radnicki )?lukavac( lukavac)?$|^radnicki lukavac", "Radnički Lukavac"),
    (r"^gradina", "Gradina"),
    (r"^zmaj od b", "Zmaj od Bosne"),
    (r"^drina zvornik zivinice|^drina zivinice", "Drina Zvornik (Živinice)"),
    (r"^drina( zvornik)?$", "Drina Zvornik"),
    (r"^iskra( bugojno)?$", "Iskra Bugojno"),
    (r"^travnik( travnik)?$|^novi travnik$", "Travnik"),
    (r"^turbina", "Turbina Jablanica"),
    (r"^vrbanjusa", "Vrbanjuša Sarajevo"),
    (r"^buducnost( banovici)?$", "Budućnost Banovići"),
    (r"^usora", "Usora Žabljak"),
    (r"^natron", "Natron Maglaj"),
    (r"^slaven( zivinice)?$", "Slaven Živinice"),
    (r"^krajina( cazin)?$", "Krajina Cazin"),
    (r"^tosk", "TOŠK Tešanj"),
    (r"^gosk", "GOŠK Gabela"),
    (r"^kiseljak", "Kiseljak"),
    (r"^capljina", "Čapljina"),
    (r"^ljubuski", "Ljubuški"),
    (r"^troglav", "Troglav Livno"),
    (r"^grude", "Grude"),
    (r"^(zovko )?zepce", "Žepče"),
    (r"^radnik (h|hadzici)$", "Radnik Hadžići"),
    (r"^radnik( bijeljina)?$", "Radnik Bijeljina"),
    (r"^glasinac", "Glasinac Sokolac"),
    (r"^kozara", "Kozara Gradiška"),
    (r"^mladost (g|gacko)$", "Mladost Gacko"),
    (r"^mladost (dk|doboj|doboj kakanj|kakanj)$", "Mladost Doboj Kakanj"),
    (r"^mladost (vo|velika obarska)$", "Mladost Velika Obarska"),
    (r"^(alfa )?modrica", "Modriča"),
    (r"^slavija", "Slavija Sarajevo"),
    (r"^laktasi", "Laktaši"),
    (r"^zvijezda (gradacac|g)$", "Zvijezda Gradačac"),
    (r"^zvijezda 09", "Zvijezda 09"),
    (r"^vitez", "Vitez"),
    (r"^krupa", "Krupa"),
    (r"^metalleghe", "Metalleghe-BSI"),
    (r"^tuzla city", "Tuzla City"),
    (r"^igman", "Igman Konjic"),
    (r"^sloga( doboj)?$", "Sloga Doboj"),
]

# (sem refundados que o ogol junte num código)
FAMILIAS: list[list[str]] = []


def por_temporada(c: str | None, t: str | None) -> str | None:
    """O "Drina" das ligas bosníacas (até 1999/00) é o Drina Zvornik de Živinice; o "Zvijezda" de antes de 2018/19, o
    de Gradačac."""
    if t and c == "Drina Zvornik" and t < "2002/03":
        return "Drina Zvornik (Živinice)"
    if t and c == "Zvijezda 09" and t < "2018/19":
        return "Zvijezda Gradačac"
    return c


def _normal(s: str) -> str:
    s = re.sub(r"['’`ʼ.]", "", s or "")
    s = s.replace("đ", "dj").replace("Đ", "Dj")
    return re.sub(r"\s+", " ", re.sub(r"[^a-z0-9]", " ", unicodedata.normalize("NFKD", s).encode("ascii", "ignore")
                                       .decode().lower())).strip()


_INDICE = {_normal(k): k for k in CLUBES}
_INDICE.update({_normal(a): c for a, c in LINKS.items() if _normal(a) not in _INDICE})
# (o nome com a cidade, como nas tabelas da RSSSF: "Celik (Zenica)", "FK Leotar (Trebinje)")
_INDICE.update({_normal(f"{k} {v[0]}"): k for k, v in CLUBES.items() if _normal(f"{k} {v[0]}") not in _INDICE})
_PADROES = [(re.compile(p), c) for p, c in PADROES]


def link(alvo: str | None, nome: str | None = None, temporada: str | None = None) -> str | None:
    if not alvo:
        return None
    a = alvo.strip()
    return por_temporada(LINKS.get(a, a if a in CLUBES else None), temporada)


def esd(nome: str, temporada: str | None = None) -> str | None:
    n = _normal(nome)
    c = None
    for x in (n, re.sub(r"^(?:fk|ofk|fc|sfk|nk|hnk|hsk|ofk)\s+", "", n)):
        c = c or _INDICE.get(x)
        if c is None:
            c = next((y for pp, y in _PADROES if pp.search(x)), None)
    return por_temporada(c if c in CLUBES else None, temporada)


def ogol(codigo: str, temporada: str | None = None) -> str | None:
    return por_temporada(OGOL.get(str(codigo)), temporada)


def familia(chave: str) -> list[str]:
    return next((f for f in FAMILIAS if chave in f), [chave])


def exibicao(chave_clube: str) -> str:
    return chave_clube
