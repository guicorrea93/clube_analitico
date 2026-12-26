"""Identidade dos clubes da liga do Bahrein: cada grafia de cada fonte (RSSSF, ogol, Wikipédia, lista de campeões) aponta
para um clube.

Nome de exibição: o nome do clube na grafia da Wikipédia em inglês, sem "SC"/"Club"/"SCC" (Al-Muharraq, Al-Riffa, East
Riffa, Al-Hidd, Malkiya, Sitra, Isa Town, Busaiteen, Budaiya, Al-Khaldiya, A'Ali, Manama Club, Bahrain Club); com a
cidade quando o nome já é de um clube de outro país (Al-Ahli de Manama, Al-Najma de Manama, Al-Shabab de Manama,
Al-Ittihad de Manama, Al-Qadisiya de Manama, Al-Ittifaq de Maqaba, Al-Tadamun de Buri). Sem a cidade conhecida, o
Al-Nasr de 1958/59 e o Al-Khaleej de 1988/89 levam o país: "Al-Nasr (Bahrein)", "Al-Khaleej (Bahrein)" (a confirmar).
"Bahrain Club" é o clube de Muharraq (não a seleção). As grafias variam muito (Besaitin, Besaiteen, Busaiteen; Budaia,
Budaiya; Setra, Sitra; Malikiya, Malkiya; Hadd, Hidd; Essa Town, Isa Town; Jid Hafs, Jad Hafs; Khalidiya, Al
Khalidiya, Al-Khaldiya; Halla, Hala): a chave tira o "Al-", os apóstrofos, o "SC"/"Club"/"SCC" e a cidade.

Identidade (regra D-29 a: troca de nome na mesma cidade é o mesmo clube; a compra ou a transferência da vaga e a
refundação geram outro clube; a fusão só continua um clube quando o novo fica com a história dele). Do agente, pelos
artigos dos clubes na Wikipédia em inglês e em árabe (data/coleta/bhr-1/wikipedia/clubes/ e clubes_ar/, consulta de
23/12/2026), pelas notas da RSSSF (a página de 2002 lista as fusões daquele ano; a lista de campeões, bahchamp.html) e
pelas tabelas dos artigos das temporadas:
- troca de nome, o mesmo clube: Al-Riffa = West Riffa ("founded in 1953 as West Riffa Sports Club. In 2001, the club
  changed its name"; a RSSSF: "Riffa (includes West Riffa)"; em 2002 absorveu o Zallaq, "amalgamation of West Riffa and
  Zallaq"); Bahrain Club = Bahrain (em 2002 absorveu o Al-Khaleej, "amalgamation of Bahrain and Al-Khaleej": fica a
  história do Bahrain, o artigo "founded 1936"); Al-Hidd = Al-Sahel (2002: "amalgamation of Qalali and Hadd"; a
  RSSSF de 2006/07: "Al-Sahel apparently were renamed Al-Hadd during the season"; o artigo do Al-Hidd guarda a
  fundação do Hidd, 1945: o novo ficou com a história do Hidd); Al-Ahli de Manama = Al-Nusoor (o artigo: "formerly known
  as Al Nusoor");
- a linhagem do Al-Najma (artigo em árabe "نادي النجمة (البحرين)", com a fonte do jornal Al-Ayam de 2023, «الفجر» الذي
  استحال هلالاً.. ثم اكتمل «نجمة»): o Al-Arabi (1960) entrou em 1977 na fusão com o Al-Yarmouk, o Al-Walaa e o Al-Watani,
  com o nome Al-Wehda; em 1996 o Al-Wehda se fundiu com o Al-Qadisiya com o nome Al-Hilal (os do Al-Qadisiya voltaram
  depois ao clube deles, em Salmaniya); em 2001 o Al-Hilal se fundiu com o Al-Qadisiya, o Ras Al-Rumman e o Nabih Saleh
  com o nome Al-Najma ("pode-se considerar que o Al-Najma começou como Al-Fajr, depois Al-Arabi, depois Al-Wehda, depois
  Al-Hilal e, por fim, Al-Najma"). O artigo em inglês do Al-Najma diz o mesmo ("merged with Al Wahda ... and Al-Arabi,
  which won ... the 1974–75 Bahraini Premier League; then with Al-Hilal, Al-Qadisiya ... in 2002") e o da liga põe o
  campeão de 1974/75 como "Al-Arabi (Al-Najma SC now)". Fica um clube só: Al-Najma de Manama = Al-Hilal (1996-2001) =
  Al-Wehda (1977-1996) = Al-Arabi (o campeão de 1974/75). A RSSSF diz que o Al-Ittifaq de 2002 tem um "Al-Arabi" entre
  os fundadores: é outro Al-Arabi, o de Daraz, de 1984 (o artigo em inglês do Al-Arabi: "another franchise of Al-Arabi
  formed from mergers of several clubs with Al Ittifaq Daraz in 1984"). Confirmado em 24/12/2026 pelo próprio
  artigo do Al-Ayam (Abdullah Al-Babtain, "com base nos registros oficiais do Reino do Bahrein"; cópia do Archive de
  31/05/2023): nas conquistas do Al-Najma está "الدوري العام ... 1974-1975م" (o título de 1974/75 é da linhagem e o
  clube ficou com a história, D-29 a). A RSSSF conta o título como do "Al-Arabi", sem dizer de quem é hoje; o site
  da federação (BFA) e o kooora não foram achados;
- separados: Al-Qadisiya de Manama (Salmaniya; entrou no Al-Najma em 2001) ≠ Al-Najma; Qalali ≠ Al-Hidd (entrou no
  Al-Sahel em 2002 e voltou a jogar com o próprio nome na 1ª divisão em 2008/09); Al-Shabab de Manama (2001, fusão de
  sete clubes, entre eles o Jidhafs: clube novo, "founded 2001") ≠ Jidhafs; Al-Ittifaq de Maqaba e Al-Tadamun de Buri
  (fusões de 2002, clubes novos); Al-Khaleej (Bahrein) ≠ Bahrain Club; East Riffa ≠ Al-Riffa; Al-Khaldiya (fundado em
  2020) ≠ os outros; Al-Nasr (Bahrein), o campeão de 1958/59, fica como o clube de hoje que a RSSSF e a Wikipédia ligam
  ("Al-Nasr Cultural and Sports Club"), separado do Al-Najma (o artigo em árabe diz que um Al-Nasr de 1958 se fundiu ao
  Al-Wehda daquele tempo no Al-Fajr, mas não liga o título a ele).
- pendências de fonte de 26/12/2026 (cidade e identidade do Al-Nasr e do Al-Khaleej): a busca da Wikipédia em árabe
  (API de busca: "نادي النصر البحرين", "نادي الخليج البحرين") não acha artigo dos dois; a busca na web (kooora, notícias
  em árabe e inglês) não achou a cidade nem o destino dos dois. Nada muda. As grafias do Soccerway ("Malkia", "Al Shabbab") entraram nas regras.
"""
from __future__ import annotations

import re
import unicodedata

# nome de exibição -> (cidade, província, país)
CLUBES: dict[str, tuple[str, str, str]] = {
    "A'Ali": ("A'Ali", "Norte", "BHR"),
    "Al-Ahli de Manama": ("Manama", "Capital", "BHR"),
    "Al-Hala": ("Muharraq", "Muharraq", "BHR"),
    "Al-Hidd": ("Hidd", "Muharraq", "BHR"),
    "Al-Ittifaq de Maqaba": ("Maqaba", "Norte", "BHR"),
    "Al-Ittihad de Manama": ("Manama", "Capital", "BHR"),
    "Al-Khaldiya": ("Riffa", "Sul", "BHR"),
    "Al-Khaleej (Bahrein)": ("", "", "BHR"),
    "Al-Muharraq": ("Muharraq", "Muharraq", "BHR"),
    "Al-Najma de Manama": ("Manama", "Capital", "BHR"),
    "Al-Nasr (Bahrein)": ("", "", "BHR"),
    "Al-Qadisiya de Manama": ("Manama", "Capital", "BHR"),
    "Al-Riffa": ("Riffa", "Sul", "BHR"),
    "Al-Shabab de Manama": ("Manama", "Capital", "BHR"),
    "Al-Tadamun de Buri": ("Buri", "Norte", "BHR"),
    "Bahrain Club": ("Muharraq", "Muharraq", "BHR"),
    "Budaiya": ("Budaiya", "Norte", "BHR"),
    "Busaiteen": ("Busaiteen", "Muharraq", "BHR"),
    "East Riffa": ("Riffa", "Sul", "BHR"),
    "Isa Town": ("Isa Town", "Sul", "BHR"),
    "Jidhafs": ("Jidhafs", "Norte", "BHR"),
    "Malkiya": ("Malkiya", "Norte", "BHR"),
    "Manama Club": ("Manama", "Capital", "BHR"),
    "Qalali": ("Qalali", "Muharraq", "BHR"),
    "Sitra": ("Sitra", "Capital", "BHR"),
}

# chave normalizada (sem acento, minúscula, sem apóstrofo, sem a cidade entre parênteses, sem o "al" e o "sc"/"club")
REGRAS: list[tuple[str, str]] = [
    (r"^muharraq$", "Al-Muharraq"),
    (r"^(west riffa|riffa|bahrain riffa)$", "Al-Riffa"),
    (r"^east riffa$", "East Riffa"),
    (r"^(ahli|ahli manama|nusoor)$", "Al-Ahli de Manama"),
    (r"^bahrain$", "Bahrain Club"),
    (r"^manama$", "Manama Club"),
    (r"^hall?a( muharraq)?$", "Al-Hala"),
    (r"^(hadd|hidd|sahel)$", "Al-Hidd"),
    (r"^b[eu]s[ae]i?t[ie]e?n$", "Busaiteen"),
    (r"^mall?[ie]?k[ie]?(y[ae]h?|a)$", "Malkiya"),   # "Malkia" (Soccerway)
    (r"^khal?i?d[iy]+a?h?$", "Al-Khaldiya"),
    (r"^(najma|hilal|wehda|wahda|arabi)$", "Al-Najma de Manama"),
    (r"^shabb?ab( manama)?$", "Al-Shabab de Manama"),   # "Al Shabbab" (Soccerway)
    (r"^(ittihad|ettihad)( bahrain)?$", "Al-Ittihad de Manama"),
    (r"^(ittifaq|ettifaq)( maqaba)?$", "Al-Ittifaq de Maqaba"),
    (r"^(tadamun|tadamon)( buri| boori)?$", "Al-Tadamun de Buri"),
    (r"^qadis[ie]y+a$", "Al-Qadisiya de Manama"),
    (r"^(e|i)ss?a town$", "Isa Town"),
    (r"^s[ei]tra$", "Sitra"),
    (r"^budai?y?a$", "Budaiya"),
    (r"^qalali$", "Qalali"),
    (r"^aali$", "A'Ali"),
    (r"^j[aie]d+ ?hafs$", "Jidhafs"),
    (r"^khaleej$", "Al-Khaleej (Bahrein)"),
    (r"^nasr$", "Al-Nasr (Bahrein)"),
]


def chave(nome: str) -> str:
    s = re.sub(r"['´`’]", "", nome)
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode().lower().strip()
    s = re.sub(r"\s*\([^)]*\)$", "", s)                         # "Al-Ahli (Manama)": a cidade
    s = re.sub(r"[\-/.,]", " ", s)
    s = re.sub(r"\s+", " ", s).strip()
    s = re.sub(r"\b(sc|fc|scc|csc|club|s c)$", "", s).strip()
    s = re.sub(r"^al\b\s*", "", s).strip()
    return re.sub(r"\s+", " ", s)


def clube(nome: str, tp: str | None = None) -> str | None:
    """Nome de exibição da grafia `nome` na temporada `tp`."""
    k = chave(nome)
    for rx, c in REGRAS:
        if re.search(rx, k):
            return c
    return None


if __name__ == "__main__":
    import sys
    sys.stdout.reconfigure(encoding="utf-8")
    for n in sys.argv[1:]:
        print(n, "->", chave(n), "->", clube(n))
