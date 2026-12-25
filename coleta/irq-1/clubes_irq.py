"""Identidade dos clubes da liga iraquiana: cada grafia de cada fonte (RSSSF, ogol, Wikipédia) aponta para um clube.

Nome de exibição: o nome atual do clube (ou o último, se foi desfeito), na grafia da Wikipédia em inglês, sem "SC"/"FC".
As grafias variam muito (Al-Zawraa, Zawraa, Al-Zawra'a, Al-Zawra´a; Al-Mina'a, Al-Minaa; Arbil, Erbil, Arbeel; Nafit,
Naft, Nafat), e a RSSSF põe a cidade entre parênteses de 2011/12 em diante: a chave tira o "Al-", os apóstrofos e a cidade.

Identidade (regra D-29 a: troca de nome na mesma cidade é o mesmo clube; a compra ou a transferência da vaga e a
refundação geram outro clube; a fusão só continua um clube quando o novo fica com a história dele). Do agente, pelos
artigos dos clubes na Wikipédia em inglês (data/coleta/irq-1/wikipedia/clubes/, consulta de 22/12/2026) e pelas notas da
lista de campeões da RSSSF (rsssf/iraqchamp.html, "Some notes on team names"):
- troca de nome, o mesmo clube: Al-Quwa Al-Jawiya = Al-Tayaran (1968-1991); Al-Talaba = Al-Jami'a (até 1978; "founded
  1969 as Jami'at Baghdad"); Al-Shorta = Quwat Al-Emen Al-Dakhili (1983/84); Amanat Baghdad = Al-Amana = Al-Baladiyat
  ("merged with Al-Baladiyat SC in 1977"; RSSSF: "Baladiyat renamed Amana in 1977"); Al-Tijara = Al-Iktisad ("founded in
  1974 as Al-Iktisad"); Amanat Baghdad = Nadi Baghdad Al-Riyadhi da RSSSF ("on 5 August 2009, Al-Amana SC was renamed
  to Baghdad SC; in 2014, Baghdad SC renamed to Amanat Baghdad SC"); Kirkuk = Wahid Huzairan ("founded as Wahid Huzairan in 1977; in 1991 the club changed its name to
  Kirkuk"); Naft Al-Basra = Naft Al-Junoob ("Nafit Al-Janob" da RSSSF); Al-Naft = Nafit Baghdad;
- separados: Al-Rasheed (1983-1990) ≠ Al-Karkh ("in 1990 the club was dissolved and all its properties as well as its
  place in the top division were transferred to Al-Karkh SC": vaga transferida, outro clube; a RSSSF também conta os 3
  títulos do Al-Rasheed à parte); Al-Kahrabaa (2001, Ministério da Eletricidade) ≠ Al-Sina'at Al-Kahrabaiya ≠ Al-Sinaa;
  Naft Maysan (2003) ≠ Maysan; Babil (1960) ≠ Al-Hilla (1953); Al-Muwasalat (a fusão de 1974/75 do Al-Minaa com o
  Al-Bareed, desfeita em 1975, com artigo próprio) ≠ Al-Minaa; Salahaddin (Tikrit, 1975) ≠ o Salah-Al-Deen do exército
  de 1973; Al-Difaa Al-Jawi ≠ Al-Quwa Al-Jawiya;
- parte 2 (temporadas em fases): Al-Difaa Al-Jawi = Al-Estiqlal ("in the last two seasons in the league the name of the
  club was changed, and it played in the league under the name Al-Estiqlal"); Al-Etisalat = Al-Bareed ("was called
  Al-Bareed before season 2009/10"; o Al-Bareed de 1974/75 entrou na fusão do Al-Muwasalat, que fica à parte); Pires =
  Dasinia (RSSSF 2004/05: "Pires changed name to Dasinia"); Masafi Al-Wasat = Al-Masafi = "Masafi Baghdad" da RSSSF
  ("also known as Al-Masafi Sports Club"); 1988/89, pelos links do artigo da temporada na Wikipédia: Al-Nasr = Al-Ramadi
  ("[[Ramadi FC|Al-Nasr]]") e Al-Hurriya = Al-Amarah ("[[Al-Amara SC|Al-Hurriya]]"); separados: Sirwan ≠ Sirwan Al-Jadid
  (RSSSF 2009/10: "new foundation of Sirwan"), Masafi Al-Janoob (Basra, 2005) ≠ Masafi Al-Wasat;
- 1993/94: a linha "Babil/Iraq U-19" da tabela de confrontos: os jogos marcados com "*" são da seleção sub-19 do Iraque
  (que ocupava a vaga) e os outros, do Babil (fontes.py).
"""
from __future__ import annotations

import re
import unicodedata

# nome de exibição -> (cidade, província, país)
CLUBES: dict[str, tuple[str, str, str]] = {
    "Al-Adala": ("Baghdad", "Baghdad", "IRQ"),
    "Al-Adhamiya": ("Baghdad", "Baghdad", "IRQ"),
    "Al-Amarah": ("Amarah", "Maysan", "IRQ"),
    "Al-Bahri": ("Basra", "Basra", "IRQ"),
    "Al-Dawr Al-Ahli": ("Baghdad", "Baghdad", "IRQ"),
    "Al-Difaa Al-Jawi": ("Baghdad", "Baghdad", "IRQ"),
    "Al-Diwaniya": ("Diwaniya", "Al-Qadisiyyah", "IRQ"),
    "Al-Etisalat": ("Baghdad", "Baghdad", "IRQ"),
    "Al-Furat": ("Suq al-Shuyukh", "Dhi Qar", "IRQ"),
    "Al-Gharraf": ("Al-Gharraf", "Dhi Qar", "IRQ"),
    "Al-Hasanain": ("Baghdad", "Baghdad", "IRQ"),
    "Al-Hilla": ("Hilla", "Babil", "IRQ"),
    "Al-Hindiya": ("Hindiya", "Karbala", "IRQ"),
    "Al-Hudood": ("Baghdad", "Baghdad", "IRQ"),
    "Al-Hussein": ("Baghdad", "Baghdad", "IRQ"),
    "Al-Ittihad de Basra": ("Basra", "Basra", "IRQ"),
    "Al-Jaish": ("Baghdad", "Baghdad", "IRQ"),
    "Al-Jamahir": ("Karbala", "Karbala", "IRQ"),
    "Al-Kadhimiya": ("Baghdad", "Baghdad", "IRQ"),
    "Al-Kahrabaa": ("Baghdad", "Baghdad", "IRQ"),
    "Al-Karkh": ("Baghdad", "Baghdad", "IRQ"),
    "Al-Karma": ("Al-Karmah", "Al Anbar", "IRQ"),
    "Al-Khutoot": ("Baghdad", "Baghdad", "IRQ"),
    "Al-Kufa": ("Kufa", "Najaf", "IRQ"),
    "Al-Kut": ("Kut", "Wasit", "IRQ"),
    "Al-Minaa": ("Basra", "Basra", "IRQ"),
    "Al-Mosul": ("Mosul", "Nineveh", "IRQ"),
    "Al-Muwasalat": ("Baghdad", "Baghdad", "IRQ"),
    "Al-Naft": ("Baghdad", "Baghdad", "IRQ"),
    "Al-Najaf": ("Najaf", "Najaf", "IRQ"),
    "Al-Naqil": ("Baghdad", "Baghdad", "IRQ"),
    "Al-Nasiriya": ("Nasiriyah", "Dhi Qar", "IRQ"),
    "Al-Numaniya": ("Numaniyah", "Wasit", "IRQ"),
    "Al-Qasim": ("Al-Qasim", "Babil", "IRQ"),
    "Al-Quwa Al-Jawiya": ("Baghdad", "Baghdad", "IRQ"),
    "Al-Rafidain": ("Baghdad", "Baghdad", "IRQ"),
    "Al-Ramadi": ("Ramadi", "Al Anbar", "IRQ"),
    "Al-Rasheed": ("Baghdad", "Baghdad", "IRQ"),
    "Al-Salam": ("Baghdad", "Baghdad", "IRQ"),
    "Al-Samawa": ("Samawa", "Al-Muthanna", "IRQ"),
    "Al-Shabab de Baghdad": ("Baghdad", "Baghdad", "IRQ"),
    "Al-Shatra": ("Shatrah", "Dhi Qar", "IRQ"),
    "Al-Shirqat": ("Shirqat", "Saladin", "IRQ"),
    "Al-Shorta": ("Baghdad", "Baghdad", "IRQ"),
    "Al-Shuala": ("Baghdad", "Baghdad", "IRQ"),
    "Al-Sinaa": ("Baghdad", "Baghdad", "IRQ"),
    "Al-Sinaat Al-Kahrabaiya": ("Baghdad", "Baghdad", "IRQ"),
    "Al-Sulaikh": ("Baghdad", "Baghdad", "IRQ"),
    "Al-Taji": ("Taji", "Baghdad", "IRQ"),
    "Al-Talaba": ("Baghdad", "Baghdad", "IRQ"),
    "Al-Thawra": ("Kirkuk", "Kirkuk", "IRQ"),
    "Al-Tijara": ("Baghdad", "Baghdad", "IRQ"),
    "Al-Umal": ("Baghdad", "Baghdad", "IRQ"),
    "Al-Zawraa": ("Baghdad", "Baghdad", "IRQ"),
    "Amanat Baghdad": ("Baghdad", "Baghdad", "IRQ"),
    "Ararat de Erbil": ("Erbil", "Erbil", "IRQ"),
    "Babil": ("Hilla", "Babil", "IRQ"),
    "Balad": ("Balad", "Saladin", "IRQ"),
    "Basra": ("Basra", "Basra", "IRQ"),
    "Diyala": ("Baqubah", "Diyala", "IRQ"),
    "Duhok": ("Duhok", "Duhok", "IRQ"),
    "Erbil": ("Erbil", "Erbil", "IRQ"),
    "Haifa": ("Baghdad", "Baghdad", "IRQ"),
    "Iraq U-19": ("Baghdad", "Baghdad", "IRQ"),
    "Karbalaa": ("Karbala", "Karbala", "IRQ"),
    "Kirkuk": ("Kirkuk", "Kirkuk", "IRQ"),
    "Masafi Al-Janoob": ("Basra", "Basra", "IRQ"),
    "Masafi Al-Wasat": ("Baghdad", "Baghdad", "IRQ"),
    "Maysan": ("Amarah", "Maysan", "IRQ"),
    "Naft Al-Basra": ("Basra", "Basra", "IRQ"),
    "Naft Al-Wasat": ("Najaf", "Najaf", "IRQ"),
    "Naft Maysan": ("Amarah", "Maysan", "IRQ"),
    "Newroz": ("Sulaymaniyah", "Sulaymaniyah", "IRQ"),
    "Peshmerga Sulaymaniya": ("Sulaymaniyah", "Sulaymaniyah", "IRQ"),
    "Pires": ("Duhok", "Duhok", "IRQ"),
    "Salahaddin": ("Tikrit", "Saladin", "IRQ"),
    "Samarra": ("Samarra", "Saladin", "IRQ"),
    "Sirwan": ("Sulaymaniyah", "Sulaymaniyah", "IRQ"),
    "Sulaymaniya": ("Sulaymaniyah", "Sulaymaniyah", "IRQ"),
    "Zakho": ("Zakho", "Duhok", "IRQ"),
}

# chave normalizada (sem acento, minúscula, sem a cidade entre parênteses, sem o "al" e o "sc"/"fc"; ', ´, -, . e / viram
# espaço; as vogais dobradas e as grafias de "Naft" juntas)
REGRAS: list[tuple[str, str]] = [
    (r"^adhamiya$", "Al-Adhamiya"),
    (r"^amarah?$|^hurriya$", "Al-Amarah"),   # Al-Hurriya (1988/89)
    (r"^bahri$", "Al-Bahri"),
    (r"^dawr ahli$", "Al-Dawr Al-Ahli"),
    (r"^(difa?a?|defa?a?) (jawi(ya)?|jw)$|^air defen[cs]e$|^esti[kq]lal$", "Al-Difaa Al-Jawi"),   # "Air Defence" (2000/01, rodada 18)
    (r"^diwani?a?(ya)?$|^diawania$", "Al-Diwaniya"),
    (r"^gharraf$", "Al-Gharraf"),
    (r"^hilla$", "Al-Hilla"),
    (r"^h[eu]?d[eou]+d$", "Al-Hudood"),
    (r"^huss?ain$|^hussein$", "Al-Hussein"),
    (r"^ittihad$", "Al-Ittihad de Basra"),
    (r"^jaish$", "Al-Jaish"),
    (r"^k(h)?a?dh?[io]?mi?y?a$", "Al-Kadhimiya"),
    (r"^kahrabaa?$", "Al-Kahrabaa"),
    (r"^karkh$", "Al-Karkh"),
    (r"^karma?h?$", "Al-Karma"),
    (r"^khutoot$", "Al-Khutoot"),
    (r"^k[ou]+t$", "Al-Kut"),
    (r"^mina?a?$", "Al-Minaa"),
    (r"^mos[iu]l$", "Al-Mosul"),
    (r"^muwasalat$", "Al-Muwasalat"),
    (r"^(naft|nafit|nafat|nafot)( baghdad)?$", "Al-Naft"),
    (r"^najaf$", "Al-Najaf"),
    (r"^naqil$", "Al-Naqil"),
    (r"^(nasiriya|nasiria|nasria|nassriya|nasiriyah)$", "Al-Nasiriya"),
    (r"^qasim$", "Al-Qasim"),
    (r"^(quwa|qowa) (jawi?y?a|jw|jwia)$|^jawia$|^jwia$|^tayaran$", "Al-Quwa Al-Jawiya"),
    (r"^rafa?i?dain$", "Al-Rafidain"),
    (r"^ramadi$|^nasr$", "Al-Ramadi"),   # Al-Nasr (1988/89)
    (r"^rasheed$", "Al-Rasheed"),
    (r"^salam$", "Al-Salam"),
    (r"^samawa$|^simawa$", "Al-Samawa"),
    (r"^shabab$", "Al-Shabab de Baghdad"),
    (r"^sh[ai]r?qat$|^shirqat$", "Al-Shirqat"),
    (r"^sh[ou]rta( bagdad)?$|^quwat emen d(akhili)?$|^qiwa amn dakhili$", "Al-Shorta"),
    (r"^sinaa?$", "Al-Sinaa"),
    (r"^sinaat? (kahrab(aiya)?)$", "Al-Sinaat Al-Kahrabaiya"),
    (r"^s[iu]laikh$|^siliakh$", "Al-Sulaikh"),
    (r"^taji$", "Al-Taji"),
    (r"^talaba$|^jamie?a$", "Al-Talaba"),
    (r"^thawra$", "Al-Thawra"),
    (r"^tijara$|^iktisad$", "Al-Tijara"),
    (r"^umal$", "Al-Umal"),
    (r"^zawra?a?$", "Al-Zawraa"),
    (r"^(amana|amanat baghdad|baladiyat)$|^nadi baghdad( riyadhi)?$|^baghdad$", "Amanat Baghdad"),
    (r"^babil$", "Babil"),
    (r"^basra$", "Basra"),
    (r"^diy?ala$", "Diyala"),
    (r"^d[iu]h[ao]?u?k$|^dihouk$", "Duhok"),
    (r"^(arbil|erbil|arbeel)$", "Erbil"),
    (r"^(haifa|hafia)$", "Haifa"),
    (r"^iraq u ?19$", "Iraq U-19"),
    (r"^karbal?a+$", "Karbalaa"),
    (r"^kirkuk$|^wahid huzairan$", "Kirkuk"),
    (r"^masafi( wasat| baghdad)?$", "Masafi Al-Wasat"),
    (r"^masafi (janob|janoob|junoob)$", "Masafi Al-Janoob"),
    (r"^m[ai]e?i?s[ae]?an$|^maysan$", "Maysan"),
    (r"^(nafit|naft|nafat) (al )?(janob|janoob|junoob|janoub|junob|basra)$", "Naft Al-Basra"),
    (r"^(nafit|naft) (al )?wass?at$", "Naft Al-Wasat"),
    (r"^(nafit|naft) m[ai]?ysan$", "Naft Maysan"),
    (r"^newroz$", "Newroz"),
    (r"^sala?h?a?(ddin|l?deen|deen|eddin)$|^sala diln$|^salah deen$|^salah aldeen$", "Salahaddin"),   # "Salah Aldeen" (1979/80)
    (r"^sama?r+a?a?$|^samra a$|^samara a$", "Samarra"),
    (r"^sul[ai]ma?n?iy?a$|^sulaymaniya$|^sulaimani?y?a$", "Sulaymaniya"),
    (r"^zakho$", "Zakho"),
    (r"^adala$", "Al-Adala"),
    (r"^(bareed|itesalat|etisalat)$", "Al-Etisalat"),
    (r"^furat$", "Al-Furat"),
    (r"^hass?an[ae]?in$", "Al-Hasanain"),
    (r"^hindiya$", "Al-Hindiya"),
    (r"^jamahi?e?r$", "Al-Jamahir"),
    (r"^kufa$", "Al-Kufa"),
    (r"^numaniya$", "Al-Numaniya"),
    (r"^shatra$", "Al-Shatra"),
    (r"^shu?a?la$", "Al-Shuala"),
    (r"^ararat$", "Ararat de Erbil"),   # há o Ararat de Teerã (irn-1)
    (r"^balad$", "Balad"),
    (r"^peshmerga( sulaymaniya)?$", "Peshmerga Sulaymaniya"),
    (r"^(pires|peris|dasinia)$", "Pires"),
    (r"^sirwan$", "Sirwan"),
]


def chave(nome: str) -> str:
    s = re.sub(r"['´`]", "", nome)                               # "Al-Mina'a", "Al-Zawra´a": sem o apóstrofo
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode().lower().strip()
    s = re.sub(r"\s*\([^)]*\)$", "", s)                         # "Al-Talaba (Baghdad)": a cidade
    s = re.sub(r"[\-/.,]", " ", s)
    s = re.sub(r"\s+", " ", s).strip()
    s = re.sub(r"\b(sc|fc)$", "", s).strip()
    s = re.sub(r"\bal\b\s*", "", s).strip()                     # "Al-Zawraa", "Al Diwaniya SC"
    return re.sub(r"\s+", " ", s)


def clube(nome: str, tp: str | None = None) -> str | None:
    """Nome de exibição da grafia `nome` na temporada `tp`."""
    k = chave(nome)
    if k in ("babil iraq u 19",):   # 1993/94: decidido jogo a jogo em fontes.py; aqui, o Babil
        return "Babil"
    if k == "jawia" or k == "jwia":
        return "Al-Quwa Al-Jawiya"
    for rx, c in REGRAS:
        if re.search(rx, k):
            return c
    return None
