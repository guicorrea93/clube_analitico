"""Identidade dos clubes da liga do Líbano: cada grafia de cada fonte (RSSSF, ogol, Wikipédia, lista de campeões) aponta
para um clube.

Nome de exibição: o nome do clube na grafia da Wikipédia em inglês, sem "SC"/"FC"/"Club", com o "Al-" e o hífen dos
nomes árabes (Al-Ahed, Al-Bourj, Al-Mabarra, Shabab Al-Sahel, Shabab Al-Ghazieh, Harakat Al-Shabab, Riyadi
Al-Abbassieh). Com a cidade quando o nome já é de um clube de outro país ou é um nome árabe comum: Al-Ansar de Beirute
(Al-Ansar de Medina), Al-Nahda de Beirute (Al-Nahda de Dammam, de Buraimi, de Sabha), Al-Tadamon de Tiro, de Beirute e
de Trípoli (Líbano) (Al-Tadamon de Farwaniya; "(Líbano)" porque os clubes de Trípoli da Líbia já estão no banco),
Al-Ahli de Saida, de Sarba e de Nabatieh (os Al-Ahli de Amman, Manama, Trípoli...), Al-Rayyan de Sarafand (o Al-Rayyan
do Catar), Al-Salam de Tiro, Al-Shaala de Tiro, Al-Shabab Al-Arabi de Beirute; Homenetmen de Beirute e Homenmen de
Beirute (o Homenetmen de Amman e o Erebuni-Homenmen da Armênia). Racing Beirut (os Racing da Argentina, da Bélgica...),
Olympic Beirut, Tripoli SC e Sporting Club Beirut já têm a cidade no nome. AUB é o time da American University of
Beirut; DPHB, o da ferrovia Damas-Hama et Prolongements ("Sika (Railways)" na lista da RSSSF). A chave tira o "Al-",
os apóstrofos, os hífens e o "SC"/"FC"/"Club": "Al-Akha'a Ahli", "Akha-Ahly", "Al Akha Ahli" e "Akhaa Ahli Aley" são
o mesmo clube.

Identidade (regra D-29 a: troca de nome na mesma cidade é o mesmo clube; a compra ou a transferência da vaga e a
refundação geram outro clube; a fusão só continua um clube quando o novo fica com a história dele). Do agente, pelos
artigos dos clubes na Wikipédia em inglês (data/coleta/lib-1/wikipedia/clubes/, consulta de 23/12/2026), pelas notas da
RSSSF e pelas tabelas dos artigos das temporadas:
- troca de nome, o mesmo clube:
  - Olympic Beirut = Al-Majd (1992/93, 1999/2000): "Founded as Al Majd Sports Association, the club was renamed Olympic
    Beirut Sporting Club on 4 April 2001" (a RSSSF de 2002/03: "promoted club Al-Majd were renamed Olympic Beirut on
    Jun 15, 2002");
  - Sagesse = Al-Hikma = La Sagesse = Cercle de la Sagesse (1962/63): "Sagesse Sports Club, known as Hekmeh in Arabic
    ... founded in 1943 as Cercle de la Sagesse";
  - Shabab Al-Bourj = Al-Irshad (2007/08): "founded in 1967 as Al Irshad SC, and changed their name to Shabab El Bourj
    SC in 2017"; o artigo da temporada 2007/08 liga o "Al-Irshad" a ele. Confirmado em 24/12/2026: o outro Al-Irshad,
    o de Chehim, não pode ser o de 2007/08 (Wikipédia en "Al Irshad Club Chehim" e ar "الإرشاد شحيم": "receiving their
    official license on 9 November 2009", campeão da 5ª divisão em 2012/13); a Wikipédia ar "نادي شباب البرج" confirma
    "تأسس النادي عام 1967 تحت اسم الإرشاد". O Shabab Al-Bourj e o Al-Bourj (Bourj FC, de 1967, do mesmo bairro)
    são clubes diferentes;
  - Shabab Baalbek = Al-Nabi Sheet (2014/15 a 2017/18) = Bekaa SC (2018/19): "Founded in 1986 as Nabi Chit Sport Club,
    the club was known as Bekaa Sport Club between 2018 and 2020 ... changed its name to Shabab Baalbek SC on 7 June
    2022" (de Nabi Chit para Baalbek, no mesmo distrito do Bekaa);
  - Jwaya = Bint Jbeil ("Founded in 1963 as Bint Jbeil FC"; só joga a 1ª divisão em 2025/26);
  - Sporting Club Beirut = AC Sporting (a RSSSF de 2021/22 escreve "Sporting Club Beirut");
  - Al-Akha'a Al-Ahli = Akhaa Ahli Aley (a fusão de 1990 do Akhaa com o Ahli, de Aley, antes da 1ª participação);
  - Shabiba Mazraa = "Jeunesse sportive" da tabela de 1962/63 do jornal Le Jour (o artigo: "Al Shabiba Mazraa Beirut,
    also historically known as Cercle de la Jeunesse Catholique in French"; Shabiba é "juventude"). Confirmado em
    24/12/2026: o mesmo artigo dá o nome francês do clube, "Jeunesse Sportive de Mazraa";
  - Racing Beirut = Racing Club.
- vaga comprada ou transferida, clubes diferentes:
  - Tripoli SC ≠ Olympic Beirut: "Prior to the 2005–06 season, Koleilat sold the club's license to former national team
    player Walid Kamareddine for $400,000, with the club being relocated to Tripoli" (a Wikipédia tem um artigo só; pela
    D-29 a, a venda da vaga e a mudança de cidade fazem outro clube: o Olympic Beirut fica com o título de 2002/03);
  - Salam Zgharta ≠ Salam Achrafieh (o "Salam" da tabela de 1962/63): "Salam Zgharta was founded in 1971, after a group
    of football enthusiasts bought the licence of former club Salam Achrafieh, based in the Achrafieh district of
    Beirut";
  - Al-Shabab Al-Arabi de Beirute (2017/18): "in 2005 Al Shabab Al Arabi Club Beirut bought the licence of the former
    club" (o Racing Hazmieh); em 2019 foi comprado, mudou para Trípoli e virou Ansar Al-Mawadda (fora do escopo).
- clubes diferentes com nomes parecidos (todos com artigo próprio): Homenetmen e Homenmen (os dois clubes armênios de
  Beirute); Al-Tadamon de Tiro (Tadamon Sour), Al-Tadamon de Beirute (fundado em 1961, dissolvido em 2014) e Al-Tadamon
  de Trípoli (Líbano) (1991/92); Salam Zgharta e Al-Salam de Tiro (Salam Sour); Al-Ahli de Saida, Al-Akha'a Al-Ahli
  (Aley), Al-Ahli de Sarba (Jounieh) e Al-Ahli de Nabatieh; Al-Bourj e Shabab Al-Bourj; Islah Burj Al-Shamali (Tiro;
  2008/09, 2009/10 e 2017/18, "Al Islah Bourg Shamaly" nos artigos das temporadas) e o Al-Irshad.
- nomes sem cidade na RSSSF, pela temporada (`_pela_temporada`): "Tadamon" de 1997/98 em diante é o de Tiro; "Shabab"
  (1998/99 a 2003/04) e "Sahel" são o Shabab Al-Sahel; "Salam" é o Salam Zgharta, menos em 1962/63 (Salam Achrafieh);
  "Al Ahli" de 1997/98 é o de Saida ("[Sidon]" na tabela); o "Tripoli SC" do artigo da Wikipédia de 2002/03 é o
  Olympic Beirut (o artigo do clube é um só).
- erro da Wikipédia: a tabela de 1990/91 tem o "Akhaa Ahli Aley" no lugar do Al-Ahli de Saida (com os mesmos números
  do Al-Ahli de Saida da RSSSF; o Akhaa Ahli Aley só subiu em 1993: "Promoted: Akhaa Ahli Aley, Al-Hikma", RSSSF
  1992/93).
"""
from __future__ import annotations

import re
import unicodedata

# nome de exibição -> (cidade, província, país)
CLUBES: dict[str, tuple[str, str, str]] = {
    "AUB": ("Beirute", "Beirute", "LBN"),
    "Al-Ahed": ("Beirute", "Beirute", "LBN"),
    "Al-Ahli de Nabatieh": ("Nabatieh", "Nabatieh", "LBN"),
    "Al-Ahli de Saida": ("Saida", "Sul", "LBN"),
    "Al-Ahli de Sarba": ("Jounieh", "Monte Líbano", "LBN"),
    "Al-Akha'a Al-Ahli": ("Aley", "Monte Líbano", "LBN"),
    "Al-Ansar de Beirute": ("Beirute", "Beirute", "LBN"),
    "Al-Arz": ("", "", "LBN"),
    "Al-Bourj": ("Bourj el-Barajneh", "Monte Líbano", "LBN"),
    "Al-Ijtimai": ("Trípoli", "Norte", "LBN"),
    "Al-Istiklal": ("", "", "LBN"),
    "Al-Mabarra": ("Beirute", "Beirute", "LBN"),
    "Al-Nahda de Beirute": ("Beirute", "Beirute", "LBN"),
    "Al-Rayyan de Sarafand": ("Sarafand", "Sul", "LBN"),
    "Al-Salam de Tiro": ("Tiro", "Sul", "LBN"),
    "Al-Shaala de Tiro": ("Tiro", "Sul", "LBN"),
    "Al-Shabab Al-Arabi de Beirute": ("Beirute", "Beirute", "LBN"),
    "Al-Tadamon de Beirute": ("Beirute", "Beirute", "LBN"),
    "Al-Tadamon de Tiro": ("Tiro", "Sul", "LBN"),
    "Al-Tadamon de Trípoli (Líbano)": ("Trípoli", "Norte", "LBN"),
    "DPHB": ("Beirute", "Beirute", "LBN"),
    "Fityan Saida": ("Saida", "Sul", "LBN"),
    "Harakat Al-Shabab": ("Trípoli", "Norte", "LBN"),
    "Homenetmen de Beirute": ("Beirute", "Beirute", "LBN"),
    "Homenmen de Beirute": ("Beirute", "Beirute", "LBN"),
    "Islah Burj Al-Shamali": ("Tiro", "Sul", "LBN"),
    "Jwaya": ("Jwaya", "Sul", "LBN"),
    "Nejmeh": ("Beirute", "Beirute", "LBN"),
    "Olympic Beirut": ("Beirute", "Beirute", "LBN"),
    "Racing Beirut": ("Beirute", "Beirute", "LBN"),
    "Riyada Wal Adab": ("Trípoli", "Norte", "LBN"),
    "Riyadi Al-Abbassieh": ("Abbassieh", "Sul", "LBN"),
    "Safa": ("Beirute", "Beirute", "LBN"),
    "Sagesse": ("Beirute", "Beirute", "LBN"),
    "Salam Achrafieh": ("Beirute", "Beirute", "LBN"),
    "Salam Zgharta": ("Zgharta", "Norte", "LBN"),
    "Shabab Al-Bourj": ("Bourj el-Barajneh", "Monte Líbano", "LBN"),
    "Shabab Al-Ghazieh": ("Ghazieh", "Sul", "LBN"),
    "Shabab Al-Sahel": ("Beirute", "Beirute", "LBN"),
    "Shabab Baalbek": ("Baalbek", "Baalbek-Hermel", "LBN"),
    "Shabiba Mazraa": ("Beirute", "Beirute", "LBN"),
    "Sporting Club Beirut": ("Beirute", "Beirute", "LBN"),
    "Tripoli SC": ("Trípoli", "Norte", "LBN"),
}

# chave normalizada (sem acento, minúscula, sem apóstrofo e hífen, sem o "al" do começo e o "sc"/"fc"/"club" do fim)
REGRAS: list[tuple[str, str]] = [
    (r"^(ansar|ansar beirut)$", "Al-Ansar de Beirute"),
    (r"^(nejmeh|nijmeh|nijma|nejma|nejmeh beirut)$", "Nejmeh"),
    (r"^(ahed|ahd|ahd beirut)$", "Al-Ahed"),
    (r"^safa( beirut)?$", "Safa"),
    (r"^(homenetmen|homemetmen|homentmen)( beirut)?$", "Homenetmen de Beirute"),
    (r"^(homenmen|homenmen beirut)$", "Homenmen de Beirute"),
    (r"^(nahda|nahda beirut)$", "Al-Nahda de Beirute"),
    (r"^(american university|aub|american university of beirut)$", "AUB"),
    (r"^(dphb|sika( railways)?)$", "DPHB"),
    (r"^racing( beirut)?$", "Racing Beirut"),
    (r"^(shabib(a|et|eh)?|jeunesse sportive) ?(mazraa)?$", "Shabiba Mazraa"),
    (r"^(olympic|olympic beirut|majd)$", "Olympic Beirut"),
    (r"^(la sagesse|sagesse|cercle de la sagesse|hikma|hikmeh|hekmeh)$", "Sagesse"),
    (r"^tadamon (beirut)$", "Al-Tadamon de Beirute"),
    (r"^tadamon tripoli$", "Al-Tadamon de Trípoli (Líbano)"),
    (r"^tadamon( tyre| sour)?$", "Al-Tadamon de Tiro"),
    (r"^salam (achrafieh|ashrafieh)$", "Salam Achrafieh"),
    (r"^salam (tyre|sour)$", "Al-Salam de Tiro"),
    (r"^salam( zgharta| zghorta)?$", "Salam Zgharta"),
    (r"^(shabab|shabab al sahel|shabab sahel|sahel)$", "Shabab Al-Sahel"),
    (r"^(riy?a?da|reyada|riada) w(a|al)? (al )?adab$", "Riyada Wal Adab"),
    (r"^(akhaa|akha) ?(al )?ahl[iy]( aley)?$", "Al-Akha'a Al-Ahli"),
    (r"^(ahl[iy] (saida|sidon))$", "Al-Ahli de Saida"),
    (r"^ahl[iy] sarba$", "Al-Ahli de Sarba"),
    (r"^ahl[iy] nabatieh$", "Al-Ahli de Nabatieh"),
    (r"^(bourj|borj)$", "Al-Bourj"),
    (r"^(shabab (al |el )?bourj|irshad)$", "Shabab Al-Bourj"),
    (r"^harakat (al )?shabab$", "Harakat Al-Shabab"),
    (r"^arz$", "Al-Arz"),
    (r"^fityan( saida)?$", "Fityan Saida"),
    (r"^shaala( tyre)?$", "Al-Shaala de Tiro"),
    (r"^istiklal$", "Al-Istiklal"),
    (r"^(ijtima[iy]i?|ijtimai tripoli|egtmaaey( tripoli| trablos)?)$", "Al-Ijtimai"),
    (r"^mabarr?ah?$", "Al-Mabarra"),
    (r"^rayyan( sarafand)?$", "Al-Rayyan de Sarafand"),
    (r"^tripoli( sc)?$", "Tripoli SC"),
    (r"^(shabab (al )?ghazieh|chabab ghazieh|ghazieh)$", "Shabab Al-Ghazieh"),
    (r"^(shabab (al |el )?arabi)$", "Al-Shabab Al-Arabi de Beirute"),
    (r"^(islah|islah (al )?(bourj|bourg|borj)( al)? (s|shamali|shimaly|shamaly|shmali))$", "Islah Burj Al-Shamali"),
    (r"^(nabi sheet|nabi chit|bekaa|shabab baalbek)$", "Shabab Baalbek"),
    (r"^(riyadi|reyady) (al )?(abbas+ieh|abbasiyah|abbasiya|abaseya)$", "Riyadi Al-Abbassieh"),
    (r"^(ac )?sporting( club)?( beirut)?$", "Sporting Club Beirut"),
    (r"^jwaya$", "Jwaya"),
]


def chave(nome: str) -> str:
    s = re.sub(r"['´`’‘]", "", nome)
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode().lower().strip()
    s = re.sub(r"[\-/.,()]", " ", s)
    s = re.sub(r"\s+", " ", s).strip()
    s = re.sub(r"\b(sc|fc|scc|csc|club|s c|ac|aa)$", "", s).strip()
    s = re.sub(r"^(al|el)\b\s*", "", s).strip()
    return re.sub(r"\s+", " ", s)


def _pela_temporada(k: str, tp: str | None) -> str | None:
    """As grafias que dependem da temporada."""
    if tp == "1962/63" and k == "salam":
        return "Salam Achrafieh"
    if tp == "1997/98" and k == "ahli":
        return "Al-Ahli de Saida"
    if tp and tp < "2005/06" and k == "tripoli":   # a Wikipédia liga o Olympic Beirut ao artigo do Tripoli SC (2002/03)
        return "Olympic Beirut"
    return None


def clube(nome: str, tp: str | None = None) -> str | None:
    """Nome de exibição da grafia `nome` na temporada `tp`."""
    k = chave(nome)
    c = _pela_temporada(k, tp)
    if c:
        return c
    for rx, c in REGRAS:
        if re.search(rx, k):
            return c
    return None


if __name__ == "__main__":
    import sys
    sys.stdout.reconfigure(encoding="utf-8")
    for n in sys.argv[1:]:
        print(n, "->", chave(n), "->", clube(n))
