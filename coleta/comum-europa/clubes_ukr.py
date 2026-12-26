"""Cadastro dos clubes ucranianos (ukr-1).

Chave: o nome de exibição no painel, o nome ucraniano de hoje em transliteração inglesa sem a sigla (FC, SC, PFC, MFC)
quando ela não faz parte do nome de uso ("Dynamo Kyiv", "Shakhtar Donetsk", "Dnipro-1"; mas "FC Lviv", "FC Kharkiv", "SC
Odesa"). Os nomes da época (CSKA Kyiv, Metalurh Mariupol, Illichivets, Polihraftekhnika...) ficam em nomes_fonte e nas
entradas "epoca:" do importador.

Identidade (Guilherme, 16/12/2026, identidade 1): um clube por artigo da Wikipédia (em inglês), depois de seguir os
redirecionamentos (consulta de 16/12/2026), com a regra da Europa por cima (D-230, 26/12/2026: clube refundado é OUTRO
clube, D-29 a, mesmo com um artigo só na Wikipédia en):
  - D-232 (26/12/2026, UKR1-011): os refundados à parte, com chave própria, sem os títulos e as temporadas do antigo (a
    Wikipédia uk, a língua do país, tem um artigo para cada um e os usa nas tabelas das temporadas; o ogol dá outro código
    ao Metalist e ao Obolon novos):
      "Karpaty Lviv (2020)" (Карпати (Львів, 2020); na 1ª divisão em 2024/25 e 2025/26; o ogol usa o código do antigo,
      2161: a troca é pela temporada, desde 2020/21) x "Karpaty Lviv" (1963-2021; 1992 a 2019/20);
      "Metalist Kharkiv (2019)" (Металіст (футбольний клуб, 2019); 2022/23; ogol 255012) x "Metalist Kharkiv" (1925-2016,
      ogol 4218; até 2015/16, e a urs-1);
      "Obolon Kyiv (2013)" (Оболонь (футбольний клуб, 2013), o antigo Obolon-Brovar; 2024/25 e 2025/26; ogol 84680) x
      "Obolon Kyiv" (Оболонь (футбольний клуб, 1992); 2002/03 a 2011/12; ogol 2158);
  - Metalist Kharkiv separado do Metalist 1925 Kharkiv (fundado em 2016; o artigo hoje se chama "FC Kharkiv", com o nome
    novo do clube);
  - o FC Kharkiv de 2005/06 a 2008/09 (outro clube, dissolvido em 2010) separado do Metalist 1925, embora o link antigo
    "FC Kharkiv" hoje caia no artigo deste;
  - Kryvbas Kryvyi Rih: o de 1959 a 2013 e o de 2020 num clube só (os links "(1959–2013)" e "(2020)" das temporadas hoje
    redirecionam ao mesmo artigo, que diz que "muitos consideram os dois o mesmo clube");
  - Dnipro (dissolvido em 2019) separado do Dnipro-1; Arsenal Kyiv com o CSKA Kyiv e o CSKA-Borysfen; Mariupol com o
    Metalurh e o Illichivets Mariupol; Hoverla Uzhhorod com o Zakarpattia; Stal Kamianske com o Stal Dniprodzerzhynsk;
    Zirka Kropyvnytskyi com o Zirka Kirovohrad; Oleksandriya com o Polihraftekhnika; Spartak Ivano-Frankivsk com o
    Prykarpattia; Mykolaiv com o Evis (o Karpaty, o Metalist e o Obolon refundados ficam à parte: D-232, acima).

Nas fontes sem link: OGOL (código do ogol -> chave) e PADROES (nome normalizado -> chave; a RSSSF usa transliterações
russas e alemãs nos primeiros anos: "Dinamo Kiev", "Shahter Donezk", "Chernomorez Odessa").
"""
from __future__ import annotations

import re
import unicodedata

CLUBES: dict[str, list] = {
    "Arsenal Kyiv": ["Kyiv", "UKR"],
    "Borysfen Boryspil": ["Boryspil", "UKR"],
    "Bukovyna Chernivtsi": ["Chernivtsi", "UKR"],
    "Chornomorets Odesa": ["Odesa", "UKR"],
    "Desna Chernihiv": ["Chernihiv", "UKR"],
    "Dnipro": ["Dnipro", "UKR"],
    "Dnipro-1": ["Dnipro", "UKR"],
    "Dynamo Kyiv": ["Kyiv", "UKR"],
    "Epitsentr Kamianets-Podilskyi": ["Kamianets-Podilskyi", "UKR"],
    "FC Kharkiv": ["Kharkiv", "UKR"],
    "FC Lviv": ["Lviv", "UKR"],
    "Hoverla Uzhhorod": ["Uzhhorod", "UKR"],
    "Inhulets Petrove": ["Petrove", "UKR"],
    "Karpaty Lviv": ["Lviv", "UKR"],
    "Karpaty Lviv (2020)": ["Lviv", "UKR"],   # D-232: o refundado em 2020, à parte do de 1963
    "Kolos Kovalivka": ["Kovalivka", "UKR"],
    "Kremin Kremenchuk": ["Kremenchuk", "UKR"],
    "Kryvbas Kryvyi Rih": ["Kryvyi Rih", "UKR"],
    "Kudrivka": ["Kudrivka", "UKR"],
    "Livyi Bereh Kyiv": ["Kyiv", "UKR"],
    "LNZ Cherkasy": ["Cherkasy", "UKR"],
    "Mariupol": ["Mariupol", "UKR"],
    "Metalist 1925 Kharkiv": ["Kharkiv", "UKR"],
    "Metalist Kharkiv": ["Kharkiv", "UKR"],
    "Metalist Kharkiv (2019)": ["Kharkiv", "UKR"],   # D-232: o refundado em 2019, à parte do de 1925
    "Metalurh Donetsk": ["Donetsk", "UKR"],
    "Metalurh Zaporizhzhia": ["Zaporizhzhia", "UKR"],
    "Mykolaiv": ["Mykolaiv", "UKR"],
    "Mynai": ["Mynai", "UKR"],
    "Naftovyk Okhtyrka": ["Okhtyrka", "UKR"],
    "Nyva Ternopil": ["Ternopil", "UKR"],
    "Nyva Vinnytsia": ["Vinnytsia", "UKR"],
    "Obolon Kyiv": ["Kyiv", "UKR"],
    "Obolon Kyiv (2013)": ["Kyiv", "UKR"],   # D-232: o ex-Obolon-Brovar, de 2013, à parte do Obolon de 1992
    "Oleksandriya": ["Oleksandriya", "UKR"],
    "Olimpik Donetsk": ["Donetsk", "UKR"],
    "Polissya Zhytomyr": ["Zhytomyr", "UKR"],
    "Poltava": ["Poltava", "UKR"],
    "Rukh Lviv": ["Lviv", "UKR"],
    "SC Odesa": ["Odesa", "UKR"],
    "Sevastopol": ["Sevastopol", "UKR"],
    "Shakhtar Donetsk": ["Donetsk", "UKR"],
    "Spartak Ivano-Frankivsk": ["Ivano-Frankivsk", "UKR"],
    "Stal Alchevsk": ["Alchevsk", "UKR"],
    "Stal Kamianske": ["Kamianske", "UKR"],
    "Tavriya Simferopol": ["Simferopol", "UKR"],
    "Temp Shepetivka": ["Shepetivka", "UKR"],
    "Torpedo Zaporizhzhia": ["Zaporizhzhia", "UKR"],
    "Veres Rivne": ["Rivne", "UKR"],
    "Volyn Lutsk": ["Lutsk", "UKR"],
    "Vorskla Poltava": ["Poltava", "UKR"],
    "Zirka Kropyvnytskyi": ["Kropyvnytskyi", "UKR"],
    "Zorya Luhansk": ["Luhansk", "UKR"],
}

# alvo do link da Wikipédia (como está nas tabelas das temporadas) -> chave
LINKS = {
    "FC Arsenal Kyiv": "Arsenal Kyiv",
    "FC Borysfen Boryspil": "Borysfen Boryspil",
    "FC Bukovyna Chernivtsi": "Bukovyna Chernivtsi", "FSC Bukovyna Chernivtsi": "Bukovyna Chernivtsi",
    "FC Chornomorets Odesa": "Chornomorets Odesa",
    "FC Desna Chernihiv": "Desna Chernihiv",
    "FC Dnipro": "Dnipro", "FC Dnipro Dnipropetrovsk": "Dnipro",
    "SC Dnipro-1": "Dnipro-1",
    "FC Dynamo Kyiv": "Dynamo Kyiv",
    "FC Epitsentr Kamianets-Podilskyi": "Epitsentr Kamianets-Podilskyi",
    "FC Kharkiv": "FC Kharkiv",
    "FC Lviv": "FC Lviv",
    "FC Hoverla Uzhhorod": "Hoverla Uzhhorod", "FC Zakarpattia Uzhhorod": "Hoverla Uzhhorod",
    "FC Inhulets Petrove": "Inhulets Petrove",
    "FC Karpaty Lviv": "Karpaty Lviv",
    "FC Kolos Kovalivka": "Kolos Kovalivka",
    "FC Kremin Kremenchuk": "Kremin Kremenchuk",
    "FC Kryvbas Kryvyi Rih": "Kryvbas Kryvyi Rih", "FC Kryvbas Kryvyi Rih (1959–2013)": "Kryvbas Kryvyi Rih",
    "FC Kryvbas Kryvyi Rih (2020)": "Kryvbas Kryvyi Rih",
    "FC Kudrivka": "Kudrivka",
    "FC Livyi Bereh Kyiv": "Livyi Bereh Kyiv",
    "FC LNZ Cherkasy": "LNZ Cherkasy",
    "FC Mariupol": "Mariupol", "FC Illichivets Mariupol": "Mariupol", "FC Illychivets Mariupol": "Mariupol",
    "FC Metalist 1925 Kharkiv": "Metalist 1925 Kharkiv",
    "FC Metalist Kharkiv": "Metalist Kharkiv", "Metalist Kharkiv": "Metalist Kharkiv",
    "FC Metalurh Donetsk": "Metalurh Donetsk", "Metalurh Donetsk": "Metalurh Donetsk",
    "FC Metalurh Zaporizhzhia": "Metalurh Zaporizhzhia", "FC Metalurh Zaporizhya": "Metalurh Zaporizhzhia",
    "FC Metalurh Zaporizhzhya": "Metalurh Zaporizhzhia", "Metalurh Zaporizhzhia": "Metalurh Zaporizhzhia",
    "MFC Mykolaiv": "Mykolaiv",
    "FC Mynai": "Mynai",
    "FC Naftovyk Okhtyrka": "Naftovyk Okhtyrka", "FC Naftovyk-Ukrnafta Okhtyrka": "Naftovyk Okhtyrka",
    "FC Nyva Ternopil": "Nyva Ternopil", "PFC Nyva Ternopil": "Nyva Ternopil",
    "FC Nyva Vinnytsia": "Nyva Vinnytsia",
    "FC Obolon Kyiv": "Obolon Kyiv",
    "FC Oleksandriya": "Oleksandriya", "PFC Oleksandriya": "Oleksandriya",
    "FC Olimpik Donetsk": "Olimpik Donetsk",
    "FC Polissya Zhytomyr": "Polissya Zhytomyr",
    "SC Poltava": "Poltava",
    "FC Rukh Lviv": "Rukh Lviv",
    "SC Odesa": "SC Odesa",
    "FC Sevastopol": "Sevastopol",
    "FC Shakhtar Donetsk": "Shakhtar Donetsk",
    "FC Spartak Ivano-Frankivsk": "Spartak Ivano-Frankivsk",
    "FC Stal Alchevsk": "Stal Alchevsk",
    "FC Stal Kamianske": "Stal Kamianske", "FC Stal Dniprodzerzhynsk": "Stal Kamianske",
    "SC Tavriya Simferopol": "Tavriya Simferopol",
    "FC Temp Shepetivka": "Temp Shepetivka",
    "FC Torpedo Zaporizhzhia": "Torpedo Zaporizhzhia",
    "NK Veres Rivne": "Veres Rivne",
    "FC Volyn Lutsk": "Volyn Lutsk",
    "FC Vorskla Poltava": "Vorskla Poltava",
    "FC Zirka Kropyvnytskyi": "Zirka Kropyvnytskyi", "FC Zirka Kirovohrad": "Zirka Kropyvnytskyi",
    "FC Zorya Luhansk": "Zorya Luhansk",
}

# código do ogol -> chave
OGOL: dict[str, str] = {
    "2159": "Arsenal Kyiv", "2164": "Borysfen Boryspil", "41976": "Bukovyna Chernivtsi", "2157": "Chornomorets Odesa",
    "15243": "Desna Chernihiv", "1103": "Dnipro", "213305": "Dnipro-1", "141": "Dynamo Kyiv",
    "263553": "Epitsentr Kamianets-Podilskyi", "4219": "Hoverla Uzhhorod", "5890": "FC Kharkiv",
    "213307": "Metalist 1925 Kharkiv", "2165": "Kryvbas Kryvyi Rih", "85604": "Kryvbas Kryvyi Rih", "13621": "FC Lviv",
    "25662": "Stal Kamianske", "46702": "Stal Kamianske", "41915": "Veres Rivne", "263502": "Kudrivka",
    "2163": "Mariupol", "101828": "Inhulets Petrove", "2161": "Karpaty Lviv", "101825": "Kolos Kovalivka",
    "262926": "LNZ Cherkasy", "262925": "Livyi Bereh Kyiv", "4218": "Metalist Kharkiv", "255012": "Metalist Kharkiv (2019)",
    "1126": "Metalurh Donetsk", "2162": "Metalurh Zaporizhzhia", "231083": "Mynai", "9325": "Naftovyk Okhtyrka",
    "2158": "Obolon Kyiv", "84680": "Obolon Kyiv (2013)", "43633": "Olimpik Donetsk", "13965": "Oleksandriya",
    "38513": "Polissya Zhytomyr", "104818": "Rukh Lviv", "2167": "Tavriya Simferopol", "262928": "Poltava",
    "13963": "Sevastopol", "shakhtar-donetsk": "Shakhtar Donetsk", "5891": "Stal Alchevsk", "2166": "Volyn Lutsk",
    "2160": "Vorskla Poltava", "2168": "Zirka Kropyvnytskyi", "7872": "Zorya Luhansk",
    "13969": "Kremin Kremenchuk", "18240": "Mykolaiv", "13879": "Nyva Ternopil", "10793": "Nyva Vinnytsia",
    "38825": "SC Odesa", "13964": "Spartak Ivano-Frankivsk", "41916": "Temp Shepetivka", "41557": "Torpedo Zaporizhzhia",
}

# nome normalizado (sem acento, apóstrofo e pontuação) -> chave, para a RSSSF e o ogol sem código
PADROES: list[tuple[str, str]] = [
    (r"^(dynamo|dinamo) (kyiv|kiev|kyyiv|kyjv|kyjiv|k)$|^(dynamo|dinamo)$", "Dynamo Kyiv"),
    (r"^(sha(kh|h)t[ae]r|sachtar)( donet?s?z?k| donec?c?k)?$", "Shakhtar Donetsk"),
    (r"^(sc )?dnipro ?1$", "Dnipro-1"),
    (r"^(fc )?(dnipro|dnepr)( dnipropetrovsk| dnepropetrovsk)?$", "Dnipro"),
    (r"^(chornomorets|chernomorets|chernomorez|chornomorec|cornomorec)", "Chornomorets Odesa"),
    (r"^karpat[yi]( lviv| lvov)?$", "Karpaty Lviv"),
    (r"^metall?ist 1925", "Metalist 1925 Kharkiv"),
    (r"^metall?ist( kharkiv| harkow| kharkov| xarkiv| charkow)?$", "Metalist Kharkiv"),
    (r"^(fc )?kharkiv$|^(fc )?xarkiv$", "FC Kharkiv"),
    (r"^(arsenal|cska|csca|tsska)( borysfen| borisphen| borisfen| borishphen)?( kyiv| kiev| borispol)?$", "Arsenal Kyiv"),
    (r"^(borysfen|borisfen|borisphen)( boryspil)?$", "Borysfen Boryspil"),
    (r"^(fsc )?(bukovyna|bukovina)", "Bukovyna Chernivtsi"),
    (r"^desna", "Desna Chernihiv"),
    (r"^(epitsentr|epicentr|epicenter)", "Epitsentr Kamianets-Podilskyi"),
    (r"^(fc )?(hoverla|zakarpatt?[iyj]e?a?)", "Hoverla Uzhhorod"),
    (r"^(illichivets|illychivets|illichevets|ilyichevets|metall?ur[hg] mariup|mariupol)", "Mariupol"),
    (r"^(inhulets|ingulets|inhulec)", "Inhulets Petrove"),
    (r"^kolos", "Kolos Kovalivka"),
    (r"^(kremin|kremen)", "Kremin Kremenchuk"),
    (r"^(fc )?(kryvbas|krivbass?)", "Kryvbas Kryvyi Rih"),
    (r"^(fk )?kudrivka", "Kudrivka"),
    (r"^lnz", "LNZ Cherkasy"),
    (r"^(livyi|lyvyi|livyj) bereh", "Livyi Bereh Kyiv"),
    (r"^(fc )?lviv$", "FC Lviv"),
    (r"^metall?ur[hg] donet?s?z?k", "Metalurh Donetsk"),
    (r"^metall?ur[hg] zapor|^metall?ur[hg]$", "Metalurh Zaporizhzhia"),   # ("Metalurg" sozinho: 1994/95)
    (r"^(fc )?myna[iyj]", "Mynai"),
    (r"^(naftovyk|neftianik|neftyanik)", "Naftovyk Okhtyrka"),
    (r"^n[iy]va (ternop|tr$)", "Nyva Ternopil"),
    (r"^n[iy]va (vinn|vynn|vn$)", "Nyva Vinnytsia"),
    (r"^obolon", "Obolon Kyiv"),
    (r"^(p?fc )?(oleksandri[jy]?a|olexandri[jy]?a|alexandri[jy]?a)|^polihraf|^polygraph", "Oleksandriya"),
    (r"^(olimpik|olympik)", "Olimpik Donetsk"),
    (r"^polis+[iyj]a", "Polissya Zhytomyr"),
    (r"^(rukh|rux|ruch)\b", "Rukh Lviv"),
    (r"^sevastopol", "Sevastopol"),
    (r"^(prykarpatt?[iyj]a|prikarpat|spartak iv)", "Spartak Ivano-Frankivsk"),
    (r"^(fc )?stal alchevsk|^stal alchevs", "Stal Alchevsk"),
    (r"^(fc )?stal (kamjanske|kamianske|kamyanske|dniprodzerzhyns|dniprodzerzhins|dneprodzerzhins)", "Stal Kamianske"),
    (r"^temp", "Temp Shepetivka"),
    (r"^torpedo( zapor.*)?$", "Torpedo Zaporizhzhia"),
    (r"^volyn", "Volyn Lutsk"),
    (r"^vorskla", "Vorskla Poltava"),
    (r"^zirka", "Zirka Kropyvnytskyi"),
    (r"^(zorya|zorja|zarya|zaria|zoria)", "Zorya Luhansk"),
    (r"^(evis|mykola[ij]?v|mykolayiv|mykolajiv|nikolaev)", "Mykolaiv"),
    (r"^(nk )?veres", "Veres Rivne"),
    (r"^(ska|sc|sk) odes+a", "SC Odesa"),
    (r"^(sc |sk )?poltava$", "Poltava"),
    (r"^(sc )?tavri[jy]?a", "Tavriya Simferopol"),
]

# a cidade de cada época dos clubes que jogaram longe de casa (D-29 a 1: mudança de cidade é o mesmo clube, com a cidade de
# cada época na observação; UKR1-010). Pelas notas das páginas da RSSSF de 2014/15 a 2025/26 (oekr2015 a oekr2026: "Due to
# on going conflict in the Donbass region teams from that area are based in different cites"; "Due to the war...")
CIDADES_DA_EPOCA: dict[str, str] = {
    "Shakhtar Donetsk": ("cidade de cada época: Donetsk até 2013/14; com a guerra no Donbass, Lviv de 2014/15 ao 1º turno "
                         "de 2016/17, Kharkiv do 2º turno de 2016/17 a 2020/21, Kyiv em 2021/22 e Lviv de 2023/24 a 2025/26 "
                         "(RSSSF; a página de 2022/23 não diz)"),
    "Zorya Luhansk": ("cidade de cada época: Luhansk até 2013/14; com a guerra no Donbass, Zaporizhzhia de 2014/15 a "
                      "2021/22, Kyiv ou Zhytomyr em 2023/24 e Kyiv em 2024/25 e 2025/26 (RSSSF; a página de 2022/23 não "
                      "diz)"),
    "Olimpik Donetsk": ("cidade de cada época: Kyiv (estádio Bannikov) de 2014/15 ao 1º turno de 2016/17, Lviv no 2º turno "
                        "de 2016/17 e Kyiv (estádio Lobanovsky) de 2017/18 a 2020/21, com a guerra no Donbass (RSSSF)"),
    "Stal Kamianske": ("cidade de cada época: jogou no estádio Meteor, em Dnipro, de 2015/16 a 2017/18 (RSSSF)"),
}

# (sem famílias: o Metalist e o Metalist 1925 jogaram juntos em 2022/23, o Dnipro e o Dnipro-1 não se cruzam por nome)
FAMILIAS: list[list[str]] = []


def _ano(t: str) -> int:
    return int(str(t)[:4])


# refundados (D-232): o nome e o link da Wikipédia en são os mesmos do antigo; a chave vem da temporada (o 1º ano do clube
# novo). O antigo não joga a 1ª divisão depois disso (Karpaty até 2019/20, Metalist até 2015/16, Obolon até 2011/12)
REFUNDADOS = {"Karpaty Lviv": (2020, "Karpaty Lviv (2020)"), "Metalist Kharkiv": (2019, "Metalist Kharkiv (2019)"),
              "Obolon Kyiv": (2013, "Obolon Kyiv (2013)")}


def por_temporada(c: str | None, t: str | None) -> str | None:
    """A chave certa na temporada t: o link "FC Kharkiv" e o nome "Kharkiv" são do FC Kharkiv até 2008/09 e do Metalist
    1925 (que hoje se chama FC Kharkiv) depois; o Karpaty, o Metalist e o Obolon refundados (D-232) desde o ano da
    refundação."""
    if c is None or t is None:
        return c
    if c == "FC Kharkiv" and _ano(t) >= 2016:
        return "Metalist 1925 Kharkiv"
    if c in REFUNDADOS and _ano(t) >= REFUNDADOS[c][0]:
        return REFUNDADOS[c][1]
    return c


def _normal(s: str) -> str:
    s = re.sub(r"['’`ʼ]", "", s or "")
    return re.sub(r"\s+", " ", re.sub(r"[^a-z0-9]", " ", unicodedata.normalize("NFKD", s).encode("ascii", "ignore")
                                       .decode().lower())).strip()


_INDICE = {_normal(k): k for k in CLUBES}
_PADROES = [(re.compile(p), c) for p, c in PADROES]


def link(alvo: str | None, nome: str | None = None, temporada: str | None = None) -> str | None:
    if not alvo:
        return None
    a = alvo.strip()
    return por_temporada(LINKS.get(a, a if a in CLUBES else None), temporada)


def esd(nome: str, temporada: str | None = None) -> str | None:
    n = _normal(nome)
    c = None
    # também sem as siglas do tipo de clube na frente ("FC Kremin", "MFK Mykolaiv")
    for x in (n, re.sub(r"^(?:(?:fc|sc|pfc|mfc|mfk|fk|nk|fsc|sk)\s+)+", "", n)):
        c = c or _INDICE.get(x) or next((y for p, y in _PADROES if p.search(x)), None)
    return por_temporada(c if c in CLUBES else None, temporada)


def ogol(codigo: str, temporada: str | None = None) -> str | None:
    return por_temporada(OGOL.get(str(codigo)), temporada)


def familia(chave: str) -> list[str]:
    return next((f for f in FAMILIAS if chave in f), [chave])


def exibicao(chave_clube: str) -> str:
    return chave_clube
