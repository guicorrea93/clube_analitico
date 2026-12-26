"""Identidade dos clubes da liga omanita: cada grafia de cada fonte (RSSSF, ogol, Wikipédia) aponta para um clube.

Nome de exibição: o nome do clube na grafia da Wikipédia em inglês, sem "SC"/"Club"; com a cidade quando o nome já é de
um clube de outro país (Al-Nasr de Salalah, Al-Ittihad de Salalah, Al-Oruba de Sur, Al-Wahda de Sur, Al-Shabab de
Barka, Al-Nahda de Buraimi, Al-Salam de Sohar, Al-Shorta de Muscat; Al-Bashaer de Omã, sem a cidade conhecida). As
grafias variam muito (Zofar = Dhofar; Al-Oruba, Al-Urooba, Arouba, Arooba, Al Uruba; Seeb, Al-Seeb, Al Seib; Khaboora,
Khabourah, Al-Khaburah; Musna'a, Masnaah, Al-Musannah; Tali'aa, Talee'a, Taliya): a chave tira o "Al-", os apóstrofos
e o "SC"/"Club".

Identidade (regra D-29 a: troca de nome na mesma cidade é o mesmo clube; a compra ou a transferência da vaga e a
refundação geram outro clube; a fusão só continua um clube quando o novo fica com a história dele). Do agente, pelos
artigos dos clubes na Wikipédia em inglês (data/coleta/oma-1/wikipedia/clubes/, consulta de 23/12/2026), pelas notas
das páginas da RSSSF e pela lista de campeões da RSSSF (rsssf/omanchamp.html):
- troca de nome, o mesmo clube: Salalah = Al-Hilal (Salalah; a Wikipédia: "rename the club as 'Salalah' ... rather
  than being named Al-Hilal ... in 2010", e o vice da 1ª divisão de 2009/10 é o Hilal da RSSSF, finalista contra o
  Ahli/Sidab). A nota da RSSSF de 2010/11 ("promoted side Al-Itihad were renamed Salalah") está errada: na mesma página
  (copa de 2010/11) jogam o Salalah e o Itihad, e na 1ª divisão de 2009/10 o Itihad perdeu a semifinal e o 3º lugar;
  o Al-Ittihad de Salalah (1985/86 a 2004/05 e de 2020/21 em diante, "Al-Itihad") é outro clube, com artigo próprio;
- fusão que continua um clube (o novo fica com a história): Muscat = Rowi/Ruwi (RSSSF 2003/04: "Rowi and Bustan merged
  to form Muscat during the season", o mesmo time na tabela, "Muscat (formerly Rowi)"; a Wikipédia dá ao Muscat os
  títulos do Ruwi de 1977/78 e 2002/03; a lista da RSSSF conta os dois à parte: "does not include titles of Rowi").
  O Al-Bustan fica separado. Ahli Sidab = Al-Ahli (Muscat) (fusão do Al-Ahli com o Sidab em 18/04/2004; a Wikipédia dá
  ao Ahli Sidab o título do Al-Ahli de 1981/82 e o vice de 1983/84); o Sidab (Sedab, Sadab) fica separado. A RSSSF
  conta à parte. Confirmado em 24/12/2026 que os novos ficaram com a história: o jornal Al-Jazirah (27/08/2006,
  "فريق مسقط العماني في سطور") diz que o Muscat nasceu em 15/02/2004 da fusão do Rowi com o Bustan e põe nas
  conquistas dele a liga de 1977 e a de 2002 (as do Rowi); a página do Ahli Sidab no site da federação (ofa.om,
  clubs.aspx?id=26, cópia do Archive de 01/06/2023) fala das conquistas "antes e depois da fusão" e lista as Copas do
  Sultão de 1972, 1982, 1983, 1984 e 1988 (as do Al-Ahli);
- fusão em que o nome fica: Nizwa (2002/03: "Nazwa are a merger of Nazwa and Barkat Al-Moz") = o Nizwa de 2020/21
  (o mesmo artigo da Wikipédia). Confirmado em 24/12/2026: o Nizwa Club é de 1970 (RSSSF, tableso/omanfound.html); o
  jornal Oman Daily (omandaily.om, artigos 1207361 e 1217465, lidos pela busca: o site não abre daqui) diz que o
  Nizwa de hoje é a fusão de 2002 com o Barkat Al-Moz, ainda em vigor (sócios pedem desfazê-la); o Barkat Al-Moz
  nunca jogou a 1ª divisão;
- clube novo de fusão: Al-Nahda de Buraimi (2003: "amalgamation of Buraimi and Mehdha"; a lista da RSSSF diz "Al-Nahda
  (Nizwa)", mas o clube é de Al-Buraimi, como a Wikipédia e a nota da RSSSF de 2003/04): o Buraimi (1995/96 e 1997/98)
  fica separado; Al-Salam de Sohar (2002: "merger of Shenas and Lowa");
- o mesmo clube com grafias diferentes: Al-Wahda de Sur = "Al-Wuhda" (2023/24, o mesmo artigo e o ogol "Al-Wahda SC");
  Al-Musannah = "Musna'a" (1987/88); Al-Shabab de Barka (Wikipédia: "based in Barka", fundado em 2003; o ogol: "Al-Shabab
  Seeb");
- separados: Al-Bashaer ≠ Bosher (os dois jogam a copa de 2010/11; em 2022/23 a Wikipédia liga o "Al-Bashaeer" ao
  artigo do Bosher, mas a RSSSF e o ogol dão o Al-Bashaer).
- a cidade do Al-Bashaer (pendência de fonte, 26/12/2026): o clube nasceu em 29/06/2002 da fusão do clube de Adam com o
  de Manah, dois wilayats da Ad Dakhiliyah (Oman Daily, artigos 1207361, "Adam e Manah, e deles nasceu o Al-Bashaer em
  2002", e 1215378, de 21/11/2026: a assembleia aprovou desfazer a fusão; o 1204137, de 07/06/2026, fala da reunião no
  gabinete do wali de Adam e das instalações novas em Adam; cópias do Archive em data/cache/ident-oma-1/). Fica a
  região Ad Dakhiliyah; a cidade fica vazia, porque o clube é dos dois wilayats e nenhuma fonte diz a sede.
"""
from __future__ import annotations

import re
import unicodedata

# nome de exibição -> (cidade, província, país)
CLUBES: dict[str, tuple[str, str, str]] = {
    "Ahli Sidab": ("Muscat", "Muscat", "OMA"),
    "Al-Adjaia": ("Muscat", "Muscat", "OMA"),
    "Al-Bashaer de Omã": ("", "Ad Dakhiliyah", "OMA"),   # dos dois wilayats, Adam e Manah (docstring)
    "Al-Bustan": ("Muscat", "Muscat", "OMA"),
    "Al-Ittihad de Salalah": ("Salalah", "Dhofar", "OMA"),
    "Al-Khaburah": ("Al-Khaburah", "Al Batinah North", "OMA"),
    "Al-Masam": ("Muscat", "Muscat", "OMA"),
    "Al-Mudhaibi": ("Al-Mudhaibi", "Ash Sharqiyah North", "OMA"),
    "Al-Musannah": ("Al-Musannah", "Al Batinah South", "OMA"),
    "Al-Nahda de Buraimi": ("Al-Buraimi", "Al Buraimi", "OMA"),
    "Al-Nasr de Salalah": ("Salalah", "Dhofar", "OMA"),
    "Al-Oruba de Sur": ("Sur", "Ash Sharqiyah South", "OMA"),
    "Al-Rustaq": ("Rustaq", "Al Batinah South", "OMA"),
    "Al-Salam de Sohar": ("Sohar", "Al Batinah North", "OMA"),
    "Al-Seeb": ("Seeb", "Muscat", "OMA"),
    "Al-Shabab de Barka": ("Barka", "Al Batinah South", "OMA"),
    "Al-Shorta de Muscat": ("Muscat", "Muscat", "OMA"),
    "Al-Suwaiq": ("Al-Suwaiq", "Al Batinah North", "OMA"),
    "Al-Tali'aa": ("Sur", "Ash Sharqiyah South", "OMA"),
    "Al-Wahda de Sur": ("Sur", "Ash Sharqiyah South", "OMA"),
    "Bahla": ("Bahla", "Ad Dakhiliyah", "OMA"),
    "Bosher": ("Bawshar", "Muscat", "OMA"),
    "Buraimi": ("Al-Buraimi", "Al Buraimi", "OMA"),
    "Dhofar": ("Salalah", "Dhofar", "OMA"),
    "Fanja": ("Fanja", "Ad Dakhiliyah", "OMA"),
    "Ibri": ("Ibri", "Ad Dhahirah", "OMA"),
    "Ja'lan": ("Ja'lan Bani Bu Hassan", "Ash Sharqiyah South", "OMA"),
    "Majees": ("Majees", "Al Batinah North", "OMA"),
    "Mirbat": ("Mirbat", "Dhofar", "OMA"),
    "Muscat": ("Muscat", "Muscat", "OMA"),
    "Muttrah": ("Muttrah", "Muscat", "OMA"),
    "Nizwa": ("Nizwa", "Ad Dakhiliyah", "OMA"),
    "Oman Club": ("Muscat", "Muscat", "OMA"),
    "Quriyat": ("Quriyat", "Muscat", "OMA"),
    "Saham": ("Saham", "Al Batinah North", "OMA"),
    "Salalah": ("Salalah", "Dhofar", "OMA"),
    "Samail": ("Samail", "Ad Dakhiliyah", "OMA"),
    "Sidab": ("Muscat", "Muscat", "OMA"),
    "Sohar": ("Sohar", "Al Batinah North", "OMA"),
    "Sur": ("Sur", "Ash Sharqiyah South", "OMA"),
}

# chave normalizada (sem acento, minúscula, sem a cidade entre parênteses, sem o "al" e o "sc"/"club"; os apóstrofos
# somem; -, ., / viram espaço)
REGRAS: list[tuple[str, str]] = [
    (r"^(zofar|dhofar)( salalah)?$", "Dhofar"),
    (r"^fanja$", "Fanja"),
    (r"^nasr$", "Al-Nasr de Salalah"),
    (r"^se+i?b$", "Al-Seeb"),
    (r"^nahda$", "Al-Nahda de Buraimi"),
    (r"^(o|u|a)r(u|oo|ou)ba$", "Al-Oruba de Sur"),
    (r"^suwaiq$", "Al-Suwaiq"),
    (r"^sur$", "Sur"),
    (r"^oman$", "Oman Club"),
    (r"^(rowi|ruwi|rawi|muscat)$", "Muscat"),
    (r"^(ahli|ahly|ahli s[ei]dab)$", "Ahli Sidab"),
    (r"^s[eai]dab$", "Sidab"),
    (r"^i?t+ihad$", "Al-Ittihad de Salalah"),
    (r"^(hilal|salalah)$", "Salalah"),
    (r"^shabab( seeb)?$", "Al-Shabab de Barka"),
    (r"^(masnaah?|musnaa|musannah|mussanah)$", "Al-Musannah"),
    (r"^khab(oo|ou|u)rah?$", "Al-Khaburah"),
    (r"^(taleea|taliaa|taliya)$", "Al-Tali'aa"),
    (r"^saham$", "Saham"),
    (r"^sohar$", "Sohar"),
    (r"^bahla$", "Bahla"),
    (r"^ibri$", "Ibri"),
    (r"^samail$", "Samail"),
    (r"^m(a)?jees$", "Majees"),
    (r"^m[ei]rbat$", "Mirbat"),
    (r"^rustaq$", "Al-Rustaq"),
    (r"^mudhaibi$", "Al-Mudhaibi"),
    (r"^jal(a|aa)n$", "Ja'lan"),
    (r"^n[ai]zwa$", "Nizwa"),
    (r"^salam$", "Al-Salam de Sohar"),
    (r"^w[au]hda$", "Al-Wahda de Sur"),
    (r"^(bosh[ae]r|bawshar|bowsher)$", "Bosher"),
    (r"^bash(a|ay|ae)e?[ei]?r$", "Al-Bashaer de Omã"),
    (r"^bustan$", "Al-Bustan"),
    (r"^sh(o|ou)rta$", "Al-Shorta de Muscat"),
    (r"^mut+rah$", "Muttrah"),
    (r"^masam$", "Al-Masam"),
    (r"^(edjaia|adjaia)$", "Al-Adjaia"),
    (r"^(boraimi|brimi|buraimi)$", "Buraimi"),
    (r"^qur(a|i)y+at$", "Quriyat"),
]


def chave(nome: str) -> str:
    s = re.sub(r"['´`’]", "", nome)
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode().lower().strip()
    s = re.sub(r"\s*\([^)]*\)$", "", s)                         # "Al-Nasr (Salala)": a cidade
    s = re.sub(r"[\-/.,]", " ", s)
    s = re.sub(r"\s+", " ", s).strip()
    s = re.sub(r"(\s(sc|fc|club|s c s c))+$", "", s).strip()
    s = re.sub(r"^al\b\s*", "", s).strip()                      # "Al-Nasr", "Al Seeb"
    return re.sub(r"\s+", " ", s)


def clube(nome: str, tp: str | None = None) -> str | None:
    """Nome de exibição da grafia `nome` na temporada `tp`."""
    k = chave(nome)
    # 2022/23: a Wikipédia escreve "Bosher Club" (o link do artigo) para o Al-Bashaer, que a RSSSF ("Bashayer") e o
    # ogol ("Al Bashaer") dão na liga; o Bosher não jogou a 1ª divisão em 2022/23
    if tp == "2022/23" and k == "bosher":
        return "Al-Bashaer de Omã"
    for rx, c in REGRAS:
        if re.search(rx, k):
            return c
    return None
