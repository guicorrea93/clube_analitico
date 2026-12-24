"""Identidade dos clubes da liga da Cisjordânia: cada grafia de cada fonte (RSSSF, ogol, Wikipédia, lista de campeões)
aponta para um clube.

Nome de exibição: o nome do clube na grafia do artigo da Wikipédia em inglês (Hilal Al-Quds, Jabal Al-Mukaber, Markaz
Balata, Markaz Shabab Al-Am'ari, Shabab Al-Dhahiriya, Taraji Wadi Al-Nes, Shabab Al-Khadr, Shabab Al-Samu...) ou, sem
artigo, na da RSSSF. O nome da cidade vai na grafia da RSSSF, a mesma em todos os clubes: "Al-Khalil" (Hebron; a
Wikipédia escreve "Ahli Al-Khaleel" e "Shabab Al-Khalil") e "Tulkarm" (a Wikipédia: "Markaz Tulkarem", "Thaqafi
Tulkarem"). Nenhum nome se repete no banco nem nos outros pacotes (conferido em 23/12/2026): os nomes árabes comuns
levam a cidade, como já vêm nas fontes (Al-Arabi Beit Safafa, Ahli Al-Khalil, Ahli Qalqilya, Islami Bethlehem, Hilal
Al-Quds, Hilal Ariha); o YMCA leva a cidade ("YMCA Jerusalem", como na RSSSF de 1981/82). Os clubes de Jerusalém
Oriental (Hilal Al-Quds, Jabal Al-Mukaber, Silwan, Sur Baher, Abu Dis, Al-Arabi Beit Safafa, YMCA Jerusalem) entram com
o país PLE.

As grafias mudam muito: a RSSSF de 2005/06 usa a transliteração da federação (Yata, Salwan, Jabal Al-Mokaper, Hilal
Al-Makdesi, Al-Khedher, Al-Dhahriah, Thagafi Tulkarem), a de 2008/09 em diante outra (Jabal Mukabar, Al-Thahriyeh, Wadi
Al-Neiss, Thagafi Tulkarm), o ogol uma terceira (Shabab Al Thahrea, Shabab Al-Khaleel, Shabab Al Amari) e as páginas
antigas trazem o nome árabe inteiro ("Nadi Shabab al-Khalil [Hebron SC]", "Markaz Ashabab al-Ijtima'i Tulkarm [Youth
Social Center]"). A chave tira os acentos, as aspas, o que vem entre colchetes, as cidades entre parênteses, os
prefixos "Nadi"/"Al-Nadi" (clube) e os hífens.

Identidade (regra D-29 a: troca de nome na mesma cidade é o mesmo clube; a compra ou a transferência da vaga e a
refundação geram outro clube; a fusão só continua um clube quando o novo fica com a história dele). Do agente, pelas
notas da RSSSF (lista de campeões paleschamp.html, lista de fundação palesfound.html e as páginas das temporadas) e pelos
artigos dos clubes na Wikipédia em inglês (data/coleta/ple-1/wikipedia/clubes/, consulta de 23/12/2026), conferidas
casando a tabela da RSSSF com os jogos, com a tabela da Wikipédia e com os jogos do ogol pelos números:
- Shabab Al-Dhahiriya = Al-Thahriyeh (RSSSF) = Al-Dhahriah/Al-Dhariah (2005/06) = Shabab Al Thahrea (ogol) = Shabab
  Azthahiryya (1986/87) = Shabab Al-Zahiriyya (copa de 1983): o clube de ad-Dhahiriya, perto de Hebron (o artigo:
  "founded 1974 as Al-Dhahiriya Youth Football Club"; a lista de campeões conta 2 títulos do "Al-Thahriyeh"). A tabela
  da Wikipédia põe o "Shabab Al-Dhahiriya SC" na linha do Al-Thahriyeh da RSSSF em todas as temporadas.
- Taraji Wadi Al-Nes = Wadi Al-Neiss (RSSSF, ogol) = Wadi Al-Nes (2005/06) = Tarji Wadi Al-Nes: o clube da aldeia de
  Wadi Al-Nes, perto de Belém (a lista de fundação: "Wadi Al-Neiss YC 1974 Bethlehem"; o artigo dá 1984). Os três
  títulos da lista (2006/07, 2008/09, 2013/14) são dele.
- Markaz Shabab Al-Am'ari = Shabab Al-Am'ari (RSSSF) = Shabab Al Amari (ogol) = "Shabab al-Amaari" (1997): o clube do
  campo de refugiados de Al-Am'ari, em Ramallah/Al-Bireh (o artigo: "founded in 1953 at Al-Am'ari refugee camp ... West
  Bank Premier League trophy two times in 1997 and 2011").
- Markaz Balata = "Markaz ash-Shabab al Ijtima'i [Balata]" (1981/82) = "Shabab Balata" (a RSSSF de 2005/06: "earlier
  listed as Shabab Balata; possibly changed name"): o centro da juventude do campo de Balata, em Nablus (o artigo:
  "Markaz Shabab Balata ... Founded in 1954"; a lista de fundação: "Nadi Shabab Balatah 1950 Nablus").
- Markaz Tulkarm = "Markaz-Tulkarm" (1980) = "Markaz Ashabab al-Ijtima'i Tulkarm [Youth Social Center]" (1981/82) =
  "Markaz Shabab Tulkarm" (1984; a Wikipédia de 2010/11 e 2011/12) = Markaz Tulkarem: o centro da juventude de Tulkarm (a
  lista de campeões conta 2 títulos do "Markaz Tulkarm", 1980 e 1984). Não é o Thaqafi Tulkarm.
- Thaqafi Tulkarm = Thagafi Tulkarm/Tulkarem (RSSSF) = "Al-Nadi al-Thaqafi Tulkarim [Cultural SC]" (1981/82) = "Thaqafi
  Tulkarm" (1985/86) = Thaqafi Tulkarem (ogol, Wikipédia): o clube cultural de Tulkarm (o artigo: fundado em 1970).
- Shabab Al-Khalil = "Nadi Shabab al-Khalil [Hebron SC]" (1981/82) = Shabab Al-Khaleel (2005/06, ogol): o clube da
  juventude de Hebron (o artigo: fundado em 1943; a lista de fundação: 1944). Seis títulos na lista. Não é o Ahli
  Al-Khalil (outro clube de Hebron, fundado em 1974).
- Hilal Al-Quds = "Hilal Al-Makdesi (Jerusalem)" (2005/06; "maqdisi" é "de Jerusalém", e a tabela dá "[Jerusalem]"):
  o clube de Jerusalém Oriental fundado em 1972 (o artigo; a lista de fundação: "Al-Hilal Al-Quds 1972"). Não é o
  Jabal Al-Mukaber nem o Silwan, também de Jerusalém Oriental.
- Jabal Al-Mukaber = Jabal Mukabar (RSSSF, ogol) = Jabal Al-Mokaper (2005/06): o clube do bairro de Jabel Mukaber, em
  Jerusalém Oriental (o artigo dá 1996; joga em Al-Ram).
- Silwan = Silwan SC = Salwan (2005/06): o clube do bairro de Silwan, em Jerusalém Oriental, campeão de 1976/77 (a lista
  de campeões conta o título do "Silwan" de 1976/77 e o mesmo nome sobe da 2ª divisão em 2014/15). A lista de fundação
  dá 1992 ("Nadi Silwan ... 1992"), depois do título de 1976/77. Confirmado um clube só em 24/12/2026: a Wikipédia em
  árabe ("نادي سلوان", com a PalSport) dá a fundação em 13/10/1965, em Jerusalém, e a história seguida até hoje, com
  "1977م: أهم الإنجازات وهي الفوز ببطولة الدوري الفلسطيني" (o título de 1976/77); o 1992 da RSSSF não é refundação.
- Mosaset Al-Bireh = Al-Bireh/Al-Birah (RSSSF, ogol) = Al-Bireh Institute/Institution, Shabab Al-Bireh Institute e
  Shabab Al-Bireh (a Wikipédia, na linha do Al-Bireh da RSSSF, conforme o ano) = "Mu'assassat al-Bireh" (1981/82;
  "mu'assasa" é "instituição"): o clube de Al-Bireh, ao lado de Ramallah. O nome é o do artigo da liga na Wikipédia
  ("Mosaset Al-Bireh Club", 9º de 2021/22, a linha do Al-Bireh da RSSSF). A lista de fundação da RSSSF dá um "Shabab
  Al-Bireh 1964 Ramallah", o mesmo clube com o nome curto (confirmado em 24/12/2026: o nome árabe é "مؤسسة شباب
  البيرة", Mu'assasat Shabab al-Bireh, e a Wikipédia em árabe, com a página do clube na federação, pfa.ps, cópia do
  Archive de 02/05/2011, dá 1964 como o ano da "مجموعة البيرة الأولى", que se fundiu ao Al-Bireh Al-Ahli em 1976 com o
  nome de hoje). O "Al-Bireh Group (Al-Bireh)", 4º de 1976/77 (a Wikipédia: "Al-Beireh Group"), é o mesmo clube: é a
  "مجموعة البيرة الأولى" ("o Primeiro Grupo de Al-Bireh", de 1964) antes ou na hora da fusão de 1976. A federação
  (pfa-club7.html) conta a história da "Group" como a do clube, e o 1964 da lista de fundação da RSSSF é o ano dela.
  Pela D-29 a, a fusão continua a "Group", porque o clube novo fica com a história dela. Decisão do Guilherme de
  24/12/2026 (antes, um clube à parte).
- Duwwara = Shabab Dura (a Wikipédia de 2014/15 a 2016/17, na linha do Duwwara da RSSSF, com os mesmos números) = Duwwara
  SC: o clube de Dura, perto de Hebron (o artigo do Shabab Dura: fundado em 1943).
- Ahli Al-Khalil = Ahli Al-Khaleel (2005/06, Wikipédia) = Al-Ahli Al-Khalil (2008/09): o Al-Ahli de Hebron (o artigo:
  fundado em 1974).
- Ahli Qalqilya = Al-Ahli Qalqilya (2019/20) = "Al-ahli SC" (ogol de 2019/20, o mesmo código de equipe nos jogos dele) =
  "Al-Nadi al Ahli Qalqilia" (1981/82): o Al-Ahli de Qalqilya. Não é o Islami Qalqilya.
- Islami Bethlehem = "Nadi Islami Beithlehem [Islamic Club of Bethlehem]" (1981/82) = "Islamic Club of Bethlehem"
  (1985/86 e 1986/87) = "Al-Islam" (2005/06): o clube islâmico de Belém. O "Al-Islam" de 2005/06 é ele, e não o Islami
  Qalqilya: o Islami Bethlehem está na 1ª divisão de 2008/09 (sem ter subido em 2006/07 a 2007/08, que não tiveram liga)
  e o Islami Qalqilya joga a 2ª divisão de 2008/09 (a confirmar).
- Hittin Nablus = "Hittin Club Nablus" (1981/82) = "Majmoo'at Hittin" (1984, "o grupo Hittin"): o clube Hittin de
  Nablus (a lista de fundação: "Nadi Al-Hattein, Hattein SC, 1959 Nablus").
- Shabab Yatta = Yatta = Yata (2005/06) = Yatta FC (ogol): o clube de Yatta, perto de Hebron (o artigo: fundado em 1982).
- Shabab Al-Khadr = Al-Khader = Al-Khedher (2005/06) = Shabab Al-Khader: o clube de Al-Khader, perto de Belém (o artigo).
- Shabab Al-Samu = Shabab Al-Smoa (RSSSF) = Shabab Alsamu (ogol, Wikipédia): o clube de as-Samu, perto de Hebron.
- Shabab Al-Ubeidieh = Shabab Al-Ubeidi (2023/24, o nome cortado na lista dos jogos) = Shabab Al-Obaideya (ogol) =
  Shabab Al-Ibedea, Shabab Al-Ubaidiya (Wikipédia): o clube de al-Ubeidiya, perto de Belém.
- Al-Quwaat Al-Falistinia = "Palestinian Forces" (a RSSSF de 2019/20: "aka Al-Quwaat Al-Falistinia"): o time das forças
  de segurança palestinas.
- Sur Baher = "Sur Baher (Al-Maqdesi)" (2008/09); Abu Dis = Abu Dees; Markaz Askar = "Markaz Azkar" (2005/06, erro de
  digitação: o Markaz Askar joga as outras rodadas); Hilal Ariha = Hilal Areeha (Jericó); Al-Arabi Beit Safafa =
  "Al-Arabi" (2005/06) = "Al-Arabi (Beit Safafa)" (2008/09) = "Arabi Club Beit Safafa" (1981/82); YMCA Jerusalem = "YMCA
  (Jerusalem)" (1976/77) = "YMCA" (1984).
- "Shabab Azzaririya", 10º de 1981/82, fica à parte, sem ligação conhecida: pode ser o Shabab Al-Dhahiriya (com o "h"
  trocado por "r") ou um clube de al-Eizariya (Betânia); nenhuma fonte diz qual (a confirmar).
"""
from __future__ import annotations

import re
import unicodedata

JER = ("Jerusalém", "Jerusalém")
HEB = ("Hebron", "Hebron")
# nome de exibição -> (cidade, região (província da Cisjordânia), país)
CLUBES: dict[str, tuple[str, str, str]] = {
    "Abu Dis": ("Abu Dis", "Jerusalém", "PLE"),
    "Ahli Al-Khalil": HEB + ("PLE",),
    "Ahli Qalqilya": ("Qalqilya", "Qalqilya", "PLE"),
    "Al-Arabi Beit Safafa": ("Beit Safafa", "Jerusalém", "PLE"),
    "Al-Quwaat Al-Falistinia": ("", "", "PLE"),
    "Al-Sawahreh": ("Al-Sawahreh", "Jerusalém", "PLE"),
    "Beit Ummar": ("Beit Ummar", "Hebron", "PLE"),
    "Duwwara": ("Dura", "Hebron", "PLE"),
    "Hilal Al-Quds": JER + ("PLE",),
    "Hilal Ariha": ("Jericó", "Jericó", "PLE"),
    "Hittin Nablus": ("Nablus", "Nablus", "PLE"),
    "Islami Bethlehem": ("Belém", "Belém", "PLE"),
    "Islami Qalqilya": ("Qalqilya", "Qalqilya", "PLE"),
    "Ittihad Nablus": ("Nablus", "Nablus", "PLE"),
    "Jabal Al-Mukaber": JER + ("PLE",),
    "Jenin": ("Jenin", "Jenin", "PLE"),
    "Markaz Askar": ("Nablus", "Nablus", "PLE"),
    "Markaz Balata": ("Nablus", "Nablus", "PLE"),
    "Markaz Shabab Al-Am'ari": ("Al-Bireh", "Ramallah e Al-Bireh", "PLE"),
    "Markaz Tulkarm": ("Tulkarm", "Tulkarm", "PLE"),
    "Mosaset Al-Bireh": ("Al-Bireh", "Ramallah e Al-Bireh", "PLE"),
    "Shabab Al-Dhahiriya": ("ad-Dhahiriya", "Hebron", "PLE"),
    "Shabab Al-Khadr": ("Al-Khader", "Belém", "PLE"),
    "Shabab Al-Khalil": HEB + ("PLE",),
    "Shabab Al-Samu": ("as-Samu", "Hebron", "PLE"),
    "Shabab Al-Ubeidieh": ("al-Ubeidiya", "Belém", "PLE"),
    "Shabab Azzaririya": ("", "", "PLE"),
    "Shabab Yatta": ("Yatta", "Hebron", "PLE"),
    "Silwan": JER + ("PLE",),
    "Sur Baher": JER + ("PLE",),
    "Taraji Wadi Al-Nes": ("Wadi Al-Nes", "Belém", "PLE"),
    "Thaqafi Tulkarm": ("Tulkarm", "Tulkarm", "PLE"),
    "Tubas": ("Tubas", "Tubas", "PLE"),
    "YMCA Jerusalem": JER + ("PLE",),
}

# chave normalizada (sem acento, minúscula, sem aspas, sem "nadi"/"al nadi", hífen como espaço)
REGRAS: list[tuple[str, str]] = [
    (r"^(shabab )?(al thahriyeh|al dhah?riah|al dhahiriya|al thahrea|azthahiryya|al zahiriyya|zahiriya|al thahriyeh)$",
     "Shabab Al-Dhahiriya"),
    (r"^(taraji |tarji )?wadi al ne(iss|s)$", "Taraji Wadi Al-Nes"),
    (r"^(markaz )?shabab al ?am ?a?ar?i$", "Markaz Shabab Al-Am'ari"),
    (r"^(markaz balata|merkaz balata|markaz ash shabab al ijtimai|shabab balata|markaz shabab balata)$", "Markaz Balata"),
    (r"^(markaz|merkaz|markaz shabab|markaz ashabab al ijtimai) tulkar(e|i)?m$", "Markaz Tulkarm"),
    (r"^(al )?th(a|i)(g|q|k)afi tulkar(e|i)?m$", "Thaqafi Tulkarm"),
    (r"^shabab al khal(i|ee)l$", "Shabab Al-Khalil"),
    (r"^(al )?ahli al khal(i|ee)l$", "Ahli Al-Khalil"),
    (r"^hilal al (quds|makdesi|maqdisi)$", "Hilal Al-Quds"),
    (r"^jabal (al )?(mukabar|mukaber|mokaper)$", "Jabal Al-Mukaber"),
    (r"^(silwan|salwan)$", "Silwan"),
    (r"^(shabab )?al bi(re|ra)h( institute| institution)?$|^shabab al bireh institute$|^(muassassat|mosaset) al bireh$",
     "Mosaset Al-Bireh"),
    (r"^al bireh group$", "Mosaset Al-Bireh"),  # 1976/77
    (r"^(al )?ahli (sc|qalqili?y?ah?)$", "Ahli Qalqilya"),
    (r"^islami qalqil(i)?yah?$", "Islami Qalqilya"),
    (r"^(islami beith?lehem|islamic club of bethlehem|islam[iy] bethlehem|al islam)$", "Islami Bethlehem"),
    (r"^(hittin( club)? nablus|majmooat hittin)$", "Hittin Nablus"),
    (r"^(shabab )?yatt?a( fc)?$", "Shabab Yatta"),
    (r"^(shabab )?al kh(a|e)(d|dh)(e|i)?r$|^shabab al khadr$", "Shabab Al-Khadr"),
    (r"^shabab al ?s(moa|amu)$", "Shabab Al-Samu"),
    (r"^shabab al (ubeidieh|ubeidi|obaideya|ibedea|ubaidiya)$", "Shabab Al-Ubeidieh"),
    (r"^(palestinian forces|al quwaat al falistinia)$", "Al-Quwaat Al-Falistinia"),
    (r"^sur bah?er$", "Sur Baher"),
    (r"^abu d(ee|i)s$", "Abu Dis"),
    (r"^markaz (shabab )?(askar|azkar)$", "Markaz Askar"),
    (r"^hilal (ariha|areeha)$", "Hilal Ariha"),
    (r"^(al )?arabi( club)?( beit safafa)?$", "Al-Arabi Beit Safafa"),
    (r"^ymca( jerusalem)?$", "YMCA Jerusalem"),
    (r"^ittihad nablus$", "Ittihad Nablus"),
    (r"^jenin$", "Jenin"),
    (r"^(shabab )?beit ummar( football)?$", "Beit Ummar"),
    (r"^(duwwara|shabab dura)$", "Duwwara"),
    (r"^tubas$", "Tubas"),
    (r"^al sawahr(eh|a)$", "Al-Sawahreh"),
    (r"^shabab azzaririya$", "Shabab Azzaririya"),
]


def chave(nome: str) -> str:
    s = re.sub(r"['´`’\"“”]", "", nome)
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode().lower().strip()
    s = re.sub(r"\s*\[[^\]]*\]", "", s)                          # "Nadi Shabab al-Khalil [Hebron SC]"
    s = re.sub(r"\s*\((jerusalem|al khalil|al-khalil|al bireh|al-bireh|beit safafa|al maqdesi|al-maqdesi|"
               r"champions|palestine|football club)\)",lambda m: " beit safafa" if "safafa" in m.group(1) else "", s)
    s = re.sub(r"[()]", " ", s)
    s = re.sub(r"[\-/.,?]", " ", s)
    s = re.sub(r"\s+", " ", s).strip()
    s = re.sub(r"^(al nadi|nadi) ", "", s)                       # "Al-Nadi al-Thaqafi Tulkarim", "Nadi Islami ..."
    s = re.sub(r"^(al nadi al|nadi al) ", "al ", s)
    s = re.sub(r"\b(fc|f c|club|sc|sport club)$", "", s).strip()
    return re.sub(r"\s+", " ", s)


def clube(nome: str, tp: str | None = None) -> str | None:
    """Nome de exibição da grafia `nome` na temporada `tp`."""
    k = chave(nome)
    if k == "al ahli" and tp == "2019/20":   # "Al-ahli SC" do ogol: o Ahli Qalqilya (o único Al-Ahli da temporada)
        return "Ahli Qalqilya"
    for rx, c in REGRAS:
        if re.search(rx, k):
            return c
    return None


if __name__ == "__main__":
    import sys
    sys.stdout.reconfigure(encoding="utf-8")
    for n in sys.argv[1:]:
        print(n, "->", chave(n), "->", clube(n))
