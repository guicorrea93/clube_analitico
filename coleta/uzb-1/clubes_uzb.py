"""Identidade dos clubes da liga uzbeque: cada grafia de cada fonte (RSSSF, ogol, Wikipédia) aponta para um clube.

Nome de exibição: o nome atual do clube (ou o último, se foi desfeito), na grafia da Wikipédia em inglês, sem "FC" e
sem "FK". As grafias variam muito entre as fontes e as épocas (Paxtakor, Pakhtakor; Farg'ona, Fergana; Novbakhor,
Navbahor, Nawbahor; So'g'diyona, Sogdiana, Sugdiyona), e de 2023 em diante a RSSSF põe a cidade entre parênteses.

Identidade (regra D-29 a: na mesma cidade, a troca de nome é o mesmo clube; mudança de cidade é o mesmo clube, com a
cidade de cada época na observação; a compra da vaga e a refundação geram outro clube; a fusão só continua um clube
quando o novo fica com a história dele). Do agente, pelos artigos dos clubes na Wikipédia em inglês
(data/coleta/uzb-1/wikipedia/clubes/, consulta de 16/12/2026) e pelas listas da RSSSF de trocas de nome
(rsssf/oez-names.html) e de datas de fundação (rsssf/oezfound.html):
- troca de nome, o mesmo clube: Buxoro = Nurafshon (1989-1997); Andijon = Navro'z; Dinamo Samarqand = Maroqand (1992)
  = Dinamo (1993-1997) = Afrosiyob (1997) = FK Samarqand (1998-2000) = Samarqand-Dinamo (2000-2008); Do'stlik =
  Politotdel (1993-1995); Surxon = A.S.K. (1994-1996) = "Surxon-2011" da RSSSF (2019-2021; o artigo da Wikipédia é um
  só, de 1968 em diante); Xorazm = Dinamo Urganch (1993-1996); Kosonsoy = Kosonsoychi = Kushon (1993); Guliston =
  Shifokor (até 1994); Orol Nukus = Aral = Turon Nukus (2000-2001); Qizilqum = Progress; Metallurg Bekobod; Bunyodkor
  = Quruvchi (2005-2008, trocou de nome no meio de 2008); OKMK = AGMK = O.T.M.K. = Olmaliq FK (2009-2017); Angren =
  Semurg' (2000-2001); Shahrixon = Shahrixonchi; Kimyogar Chirchiq = Chirchiq FK (1992-1995; fundado como Khimik
  Chirchik, 1962);
- o "Paxtakor-79" de 1992 não é o Pakhtakor: é o time do exército (SKA Tashkent), que virou fazenda do Pakhtakor em
  1992 e jogou como MHSK de 1993 a 1998 (Wikipédia "MHSK Tashkent" e RSSSF: "M.X.S.K Toshkent 1992- PAXTAKOR-79");
- refundação, outro clube: o Kokand (Temiryo'lchi Qo'qon de 1992 a 2001, Qo'qon de 2002 a 2008, Bunyodkor-Kokand
  de 2009 a 2011), que "em 2010-2011 deixou de existir", e o Kokand 1912, "revivido" em 2012 (Wikipédia "FC Kokand
  1912", o mesmo artigo para os dois);
- separados: Kimyogar Olmaliq (1992) ≠ OKMK (fundado em 2004, segundo a Wikipédia; a RSSSF de 2007 dá "Olmaliq FK
  1992- KIMYOGAR Olmaliq", antes da troca de nome do O.T.M.K. em 2009); Zarafshon Navoiy (1965) ≠ Qizilqum
  (Zarafshon, hoje em Navoiy); Yangiyer ≠ Guliston; Turon Yaypan (2017) ≠ Orol Nukus ("Turon" de 2000 e 2001);
  Uz-Dong-Joo ≠ Andijon;
- a confirmar: o "FK Guliston" de 2000 (a RSSSF de 1999 diz que o Yangiyer "mudou para Guliston e trocou de nome"; o
  artigo da Wikipédia do Guliston conta o 2000 como temporada dele, e é o que fica); Kimyogar Chirchiq = Chirchiq FK
  (mesma cidade, a RSSSF só tem o Qimyogar Chirchiq na lista de fundação); Kimyogar Olmaliq ≠ OKMK.
"""
from __future__ import annotations

import re
import unicodedata

# nome de exibição -> (cidade, região, país)
CLUBES: dict[str, tuple[str, str, str]] = {
    "Akademiya Tashkent": ("Tashkent", "Tashkent", "UZB"),
    "Andijon": ("Andijan", "Andijan", "UZB"),
    "Angren": ("Angren", "Tashkent Region", "UZB"),
    "Atlaschi": ("Margilan", "Fergana", "UZB"),
    "Bukhara": ("Bukhara", "Bukhara", "UZB"),
    "Bunyodkor": ("Tashkent", "Tashkent", "UZB"),
    "Chilanzar": ("Tashkent", "Tashkent", "UZB"),
    "Dinamo Samarqand": ("Samarkand", "Samarkand", "UZB"),
    "Dustlik": ("Yangibozor", "Tashkent Region", "UZB"),
    "Guliston": ("Guliston", "Sirdaryo", "UZB"),
    "Khorazm": ("Urgench", "Khorezm", "UZB"),
    "Kimyogar Chirchiq": ("Chirchiq", "Tashkent Region", "UZB"),
    "Kimyogar Olmaliq": ("Olmaliq", "Tashkent Region", "UZB"),
    "Kokand": ("Kokand", "Fergana", "UZB"),
    "Kokand 1912": ("Kokand", "Fergana", "UZB"),
    "Kosonsoy": ("Kosonsoy", "Namangan", "UZB"),
    "Lokomotiv Tashkent": ("Tashkent", "Tashkent", "UZB"),
    "MHSK": ("Tashkent", "Tashkent", "UZB"),
    "Mash'al Mubarek": ("Mubarek", "Qashqadaryo", "UZB"),
    "Metallurg Bekabad": ("Bekabad", "Tashkent Region", "UZB"),
    "Nasaf": ("Qarshi", "Qashqadaryo", "UZB"),
    "Navbahor Namangan": ("Namangan", "Namangan", "UZB"),
    "Neftchi Fergana": ("Fergana", "Fergana", "UZB"),
    "OKMK": ("Olmaliq", "Tashkent Region", "UZB"),
    "Obod": ("Tashkent", "Tashkent", "UZB"),
    "Olympic Tashkent": ("Tashkent", "Tashkent", "UZB"),
    "Orol Nukus": ("Nukus", "Karakalpakstan", "UZB"),
    "Pakhtakor": ("Tashkent", "Tashkent", "UZB"),
    "Qizilqum": ("Zarafshan", "Navoiy", "UZB"),
    "Sementchi Kuvasoy": ("Kuvasoy", "Fergana", "UZB"),
    "Shahrixon": ("Shahrixon", "Andijan", "UZB"),
    "Shurtan Guzar": ("G'uzor", "Qashqadaryo", "UZB"),
    "Sogdiana Jizzakh": ("Jizzakh", "Jizzakh", "UZB"),
    "Surkhon Termez": ("Termez", "Surxondaryo", "UZB"),
    "To'palang Sariosiyo": ("Sariosiyo", "Surxondaryo", "UZB"),
    "Traktor Tashkent": ("Tashkent", "Tashkent", "UZB"),
    "Turon Yaypan": ("Yaypan", "Fergana", "UZB"),
    "Uz-Dong-Joo": ("Andijan", "Andijan", "UZB"),
    "Vobkent": ("Vobkent", "Bukhara", "UZB"),
    "Yangiyer": ("Yangiyer", "Sirdaryo", "UZB"),
    "Zarafshon Navoiy": ("Navoiy", "Navoiy", "UZB"),
}

# chave normalizada (sem acento, minúscula, sem "FK"/"FC", sem a cidade entre parênteses; ', -, . e / viram espaço)
REGRAS: list[tuple[str, str]] = [
    (r"^(pa ?(x|kh|hk)takor|pahktakor) 79( (toshkent|tashkent))?$|^m ?(x|h) ?s ?k( (toshkent|tashkent))?$", "MHSK"),
    (r"^(pa(x|kh|hk)takor|pahktakor)( (toshkent|tashkent))?$", "Pakhtakor"),
    (r"^neftchi( (farg ?ona|fergh?ana))?$", "Neftchi Fergana"),
    (r"^(navbahor|navbakhor|novbakhor|nawbahor)( namangan)?$", "Navbahor Namangan"),
    (r"^(so ?g ?d ?iyona|sogdiana|sugdiyona)( (jizzax|jizak|jizzakh|jizzox))?$", "Sogdiana Jizzakh"),
    (r"^(nurafshon|buxoro|bukhara|bukhoro|fj buxoro)( (buxoro|bukhara))?$", "Bukhara"),
    (r"^(temiryo ?lchi|temiryulchi)( (qo ?qon|kokand))?$", "Kokand"),
    (r"^uz ?dong ?j(oo|u)( andijon)?$", "Uz-Dong-Joo"),
    (r"^(navro ?z|navruz|andijon|andijan|andizhan)( (andijon|andijan))?$", "Andijon"),
    (r"^(maroqand|afrosiab|afrosiyob)( (samarqand|samarkand))?$|^(samarkand|samarqand)( (d|dinamo))?$|"
     r"^(dinamo|dynamo)( (s|samarqand|samarkand))?$", "Dinamo Samarqand"),
    (r"^dinamo (u|urganch)$|^(khorezm|xorazm|khorazm)( (urgench|urganch))?$", "Khorazm"),
    (r"^(kosonsoychi|kushon|kosonsoy|kasansay|kasansai)( (kosonsoy|kasansai))?$", "Kosonsoy"),
    (r"^(shifokor|guliston|gulistan)( guliston)?$", "Guliston"),
    (r"^(yangiyer|yangier)( yangier)?$", "Yangiyer"),
    (r"^(orol|aral|turon nukus|turan)( nukus)?$", "Orol Nukus"),
    (r"^(surxon|surkhan|surkhon|a ?s ?k)( 2011)?( (termiz|termez))?$|^termez$", "Surkhon Termez"),
    (r"^(politotdel|do ?stlik|dustlik)( (toshkent|tashkent|tash)\b.*)?$", "Dustlik"),
    (r"^(qizilqum|qyzylqum|kyzylkum)( (zarafshon|navoiy))?( pfk)?$", "Qizilqum"),
    (r"^(zarafshon|zarafshan)( (navoi|nawoyi|navoiy))?$", "Zarafshon Navoiy"),
    (r"^(bunyodkor|quruvchi|kuruvchi)( (toshkent|tashkent))?$", "Bunyodkor"),
    (r"^kimyogar olmaliq$", "Kimyogar Olmaliq"),
    (r"^(chirchiq|qimyogar chirchiq|kimyogar chirchiq|qimyogar)$", "Kimyogar Chirchiq"),
    (r"^(o ?t ?m ?k|o ?k ?m ?k|agmk|olmaliq)( olmaliq)?$", "OKMK"),
    (r"^mash ?al( (muborak|mubarek))?$", "Mash'al Mubarek"),
    (r"^(sho ?rtan|shortan|shurtan)( (g ?uzor|guzar))?$", "Shurtan Guzar"),
    (r"^(metallurg|metalourg)( (bekobod|bekabad))?$", "Metallurg Bekabad"),
    (r"^nasaf( (qarshi|karshi|qarchi))?$", "Nasaf"),
    (r"^l?lokomotiv( (toshkent|tashkent))?$", "Lokomotiv Tashkent"),
    (r"^traktor( (toshkent|tashkent))?$", "Traktor Tashkent"),
    (r"^atlaschi( (marg ?ilon|margilan))?$", "Atlaschi"),
    (r"^shahrixonchi( shahrixon)?$", "Shahrixon"),
    (r"^semurg( angren)?$", "Angren"),
    (r"^(academia|akademiya)( (toshkent|tashkent))?$", "Akademiya Tashkent"),
    (r"^sementchi( (quvasoy|kuvasoy|kuvasay))?$", "Sementchi Kuvasoy"),
    (r"^chilanzar( tashkent)?$", "Chilanzar"),
    (r"^(to ?p[ao]lang|tupolang)( sariosiyo)?$", "To'palang Sariosiyo"),
    (r"^vobkent$", "Vobkent"),
    (r"^obod( toshkent)?$", "Obod"),
    (r"^turon yaypan$", "Turon Yaypan"),
    (r"^(olympic|olimpik)( (toshkent|tashkent))?$", "Olympic Tashkent"),
]


def chave(nome: str) -> str:
    s = unicodedata.normalize("NFKD", nome).encode("ascii", "ignore").decode().lower().strip()
    s = re.sub(r"\s*\([^)]*\)$", "", s)                         # "Bunyodkor (Toshkent)": a cidade (2023 em diante)
    s = re.sub(r"\s+reg\.?$|\s+region$|\s+vil\.?$", "", s)      # "Do'stlik Toshkent reg."
    s = re.sub(r"['`\-/.,]", " ", s)
    s = re.sub(r"\s+", " ", s).strip()
    s = re.sub(r"^(fk|fc|pfk|pfc) |\s(fk|fc|pfk|pfc)$", "", s).strip()
    s = re.sub(r" (fk|fc) ", " ", s)                            # "Xorazm FK Urganch"
    return s


def clube(nome: str, tp: str | None = None) -> str | None:
    """Nome de exibição da grafia `nome` na temporada `tp` (os nomes curtos que mudam de dono com o tempo)."""
    k = chave(nome)
    a = int(tp[:4]) if tp else None
    if re.fullmatch(r"(qo ?qon|qoqon|kokand)( 1912)?", k):   # o Kokand até 2011, o Kokand 1912 de 2012 em diante
        return "Kokand" if a and a <= 2011 else "Kokand 1912"
    if k == "kimyogar":   # 1992: o de Olmaliq; 2000 e 2001: o de Chirchiq
        return "Kimyogar Olmaliq" if a == 1992 else "Kimyogar Chirchiq"
    if k == "turon":   # 2000 e 2001: o de Nukus; de 2021 em diante: o de Yaypan
        return "Orol Nukus" if a and a <= 2001 else "Turon Yaypan"
    for rx, c in REGRAS:
        if re.search(rx, k):
            return c
    return None
