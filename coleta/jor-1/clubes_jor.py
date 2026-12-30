"""Identidade dos clubes da liga jordaniana: cada grafia de cada fonte (RSSSF, ogol, Wikipédia) aponta para um clube.

Nome de exibição: o nome do clube na grafia da Wikipédia em inglês, sem "SC"/"FC"; com a cidade quando o nome já é de um
clube de outro país (Al-Faisaly de Amman, Al-Ahli de Amman, Al-Jazeera de Amman, Al-Arabi de Irbid, Al-Hussein de Irbid,
Al-Nasr de Amman, Al-Shabab de Amman, Al-Yarmouk de Amman, Homenetmen de Amman). As grafias variam (Al-Faysali,
Faysali, Al-Faisaly; Al-Wahdat, Wahadat, Al-Wehdat; Al-Buq'aa, Baqa'a): a chave tira o "Al-", os apóstrofos e a cidade.

Identidade (regra D-29 a: troca de nome na mesma cidade é o mesmo clube; a compra ou a transferência da vaga e a
refundação geram outro clube; a fusão só continua um clube quando o novo fica com a história dele). Do agente, pelos
artigos dos clubes na Wikipédia em inglês (data/coleta/jor-1/wikipedia/clubes/, consulta de 22/12/2026), pelas tabelas
"Teams" dos artigos das temporadas e pela lista de campeões da RSSSF (rsssf/jordchamp.html):
- troca de nome, o mesmo clube: Al-Wehdat = Al-Deffatain (1986-1989; RSSSF: "Al-Wahdat [includes Al-Deffatain]";
  Wikipédia: "Al-Wehdat (Al-Deffatain)"); Al-Ahli = Koban Club (1944, RSSSF: "later called Al-Ahli"); Jordan Club = Al-Urdun
  (1944; o campeão "Jordan" de 1946); Ittihad Al-Ramtha = "Ramtha Union" (2002/03); Al-Karmel = Al-Karmal (1988-1997 e
  2009/10, o mesmo artigo); Al-Jalil = Al-Jaleel; Al-Sarhan = "Sama Al-Sarhan" ("also known as Sama Al-Sarhan");
  Shabab Al-Aqaba = "Al-Aqaba" da RSSSF; Al-Fuheis = "Al-Fahis" (2000); Al-Russeifa = "Al-Rusayfi" (1995/96);
- o mesmo clube, com o nome de hoje (decisão D-288 do Guilherme, 30/12/2026; era "a confirmar"): Shabab Al-Ordon (desde
  2002) = Al-Qadisiya (1980-2001) ("established in 2002, but originated from its club Al-Qadisiyah"; a RSSSF
  conta os títulos sob um só nome, "Shabab Al-Ordon Al-Qadisiya", e o clube guarda o "Al-Qadisiya" no nome oficial).
  Onde se procurou, sem prova da fusão ou da refundação (24 e 25/12/2026; cópias em data/cache/ident-jor-1/ e
  data/cache/wiki-ar-jor-1/): os artigos en e ar do clube (a ar só dá a fundação em 2002, pelo guia de entidades civis
  civilsociety-jo.net, organização 444, e diz que o clube vem do Al-Qadisiya); o site oficial (shababalordonclub.com,
  "نبذة عن النادي" e outras páginas, pelo Wayback: não fala do Al-Qadisiya); os artigos ar das temporadas (copiam a RSSSF); o site da federação (jfa.jo: só as notícias da temporada
  atual) e o kooora (só a temporada atual na página; as antigas, de 2007/08 em diante, só pelo aplicativo);
- separados: Moghayer Al-Sarhan ≠ Al-Sarhan (dois artigos); Al-Hussein (Irbid) ≠ Shabab Al-Hussein (Amman) ≠ Al-Sheikh
  Hussein; Al-Ramtha ≠ Ittihad Al-Ramtha; Al-Shabab (1970-1971) ≠ Shabab Al-Hussein ≠ Shabab Al-Ordon.
"""
from __future__ import annotations

import re
import unicodedata

# nome de exibição -> (cidade, província, país)
CLUBES: dict[str, tuple[str, str, str]] = {
    "Ain Karem": ("Amman", "Amman", "JOR"),
    "Al-Ahli de Amman": ("Amman", "Amman", "JOR"),
    "Al-Arabi de Irbid": ("Irbid", "Irbid", "JOR"),
    "Al-Asalah": ("Amman", "Amman", "JOR"),
    "Al-Balqa": ("Amman", "Amman", "JOR"),
    "Al-Baqa'a": ("Ain Al-Basha", "Balqa", "JOR"),
    "Al-Faisaly de Amman": ("Amman", "Amman", "JOR"),
    "Al-Fuheis": ("Fuheis", "Balqa", "JOR"),
    "Al-Hussein de Irbid": ("Irbid", "Irbid", "JOR"),
    "Al-Jalil": ("Irbid", "Irbid", "JOR"),
    "Al-Jazeera de Amman": ("Amman", "Amman", "JOR"),
    "Al-Jeel": ("Amman", "Amman", "JOR"),
    "Al-Karmel": ("Irbid", "Irbid", "JOR"),
    "Al-Nasr de Amman": ("Amman", "Amman", "JOR"),
    "Al-Qawqazi": ("Zarqa", "Zarqa", "JOR"),
    "Al-Ramtha": ("Ar-Ramtha", "Irbid", "JOR"),
    "Al-Russeifa": ("Russeifa", "Zarqa", "JOR"),
    "Al-Salt": ("As-Salt", "Balqa", "JOR"),
    "Al-Sareeh": ("Irbid", "Irbid", "JOR"),
    "Al-Sarhan": ("Badiah Gharbiyah", "Mafraq", "JOR"),
    "Al-Shabab de Amman": ("Amman", "Amman", "JOR"),
    "Al-Sheikh Hussein": ("Al-Aghwar Ash-Shamaliyah", "Irbid", "JOR"),
    "Al-Tura": ("Al-Turrah", "Irbid", "JOR"),
    "Al-Wehdat": ("Amman", "Amman", "JOR"),
    "Al-Yarmouk de Amman": ("Amman", "Amman", "JOR"),
    "Amman": ("Amman", "Amman", "JOR"),
    "Homenetmen de Amman": ("Amman", "Amman", "JOR"),
    "Ittihad Al-Ramtha": ("Ar-Ramtha", "Irbid", "JOR"),
    "Jordan Club": ("Amman", "Amman", "JOR"),
    "Kfarsoum": ("Kufr Soum", "Irbid", "JOR"),
    "Ma'an": ("Ma'an", "Ma'an", "JOR"),
    "Mansheyat Bani Hasan": ("Mafraq", "Mafraq", "JOR"),
    "Moghayer Al-Sarhan": ("Badiah Gharbiyah", "Mafraq", "JOR"),
    "Olympic Club de Amman": ("Amman", "Amman", "JOR"),
    "Orthodoxy": ("Amman", "Amman", "JOR"),
    "Sahab": ("Sahab", "Amman", "JOR"),
    "Shabab Al-Aqaba": ("Aqaba", "Aqaba", "JOR"),
    "Shabab Al-Hussein": ("Amman", "Amman", "JOR"),
    "Shabab Al-Ordon": ("Amman", "Amman", "JOR"),
    "That Ras": ("Al-Karak", "Karak", "JOR"),
}

# chave normalizada (sem acento, minúscula, sem a cidade entre parênteses, sem o "al" e o "sc"/"fc"; ', ´, -, . e / viram
# espaço)
REGRAS: list[tuple[str, str]] = [
    (r"^(faysali|faisaly|faisali)$", "Al-Faisaly de Amman"),
    (r"^(wahdat|wahadat|wehdat|deffatain)$", "Al-Wehdat"),
    (r"^(ahli|ahly|koban club)$", "Al-Ahli de Amman"),
    (r"^hussein( irbid)?$", "Al-Hussein de Irbid"),
    (r"^(jazira|jazirah|jazeera)$", "Al-Jazeera de Amman"),
    (r"^ramtha$", "Al-Ramtha"),
    (r"^arabi$", "Al-Arabi de Irbid"),
    (r"^b[au]q?aa$", "Al-Baqa'a"),
    (r"^(qadisiya|qadissiyyah|qadisiyah)$|^shabab (al )?(o|ordon)( (al )?qadisiya)?$", "Shabab Al-Ordon"),
    (r"^(shabab h|shahab h|shabab (al )?hussein)$", "Shabab Al-Hussein"),
    (r"^kfars(o|ou|u)m$|^kufrsoum$", "Kfarsoum"),
    (r"^that ras$", "That Ras"),
    (r"^yarmouk$", "Al-Yarmouk de Amman"),
    (r"^sareeh$", "Al-Sareeh"),
    (r"^mansheyat( bani hasan)?$", "Mansheyat Bani Hasan"),
    (r"^salt$", "Al-Salt"),
    (r"^aqabah?$|^shabab (al )?aqabah?$", "Shabab Al-Aqaba"),
    (r"^(fc )?maan$", "Ma'an"),
    (r"^(mgaear|moghayer) (al )?sarhan$", "Moghayer Al-Sarhan"),
    (r"^sama (al )?sarhan$|^sarhan$", "Al-Sarhan"),
    (r"^sahab$", "Sahab"),
    (r"^ja[il]+e?e?l$|^jaleel$|^jalil$", "Al-Jalil"),
    (r"^karm[ae]l$", "Al-Karmel"),
    (r"^ittihad( r| ramtha| al ramtha)?$|^ramtha u(nion)?$", "Ittihad Al-Ramtha"),
    (r"^amman$", "Amman"),
    (r"^t[ou]r+a$", "Al-Tura"),
    (r"^asalah$", "Al-Asalah"),
    (r"^shaikh hussain$|^sheikh hussein$", "Al-Sheikh Hussein"),
    (r"^(fahis|fuheis)$", "Al-Fuheis"),
    (r"^(rusayfi|russeifa)$", "Al-Russeifa"),
    (r"^jeel$", "Al-Jeel"),
    (r"^(nasr|naser)$", "Al-Nasr de Amman"),
    (r"^balqaa?$", "Al-Balqa"),
    (r"^ain karem$", "Ain Karem"),
    (r"^olympic club$", "Olympic Club de Amman"),   # há o do Egito
    (r"^orthodoxy$", "Orthodoxy"),
    (r"^(qouqazi|qawqazi|qauqazi|alqauqazi)$", "Al-Qawqazi"),
    (r"^(urdun|jordan( club)?)$", "Jordan Club"),
    (r"^home?n?e?tmen( amman)?$", "Homenetmen de Amman"),
]


def chave(nome: str) -> str:
    s = re.sub(r"['´`]", "", nome)
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode().lower().strip()
    s = re.sub(r"\s*\([^)]*\)$", "", s)                         # "Al-Arabi (Irbid)": a cidade
    s = re.sub(r"[\-/.,]", " ", s)
    s = re.sub(r"\s+", " ", s).strip()
    s = re.sub(r"\b(sc|fc|club)$", "", s).strip() if not re.match(r"^(koban|olympic|jordan) club$", s) else s
    s = re.sub(r"^al\b\s*", "", s).strip()                      # "Al-Wahdat", "Al Faysali"
    s = re.sub(r"(?<=\w) (amman|irbid)$", "", s)                 # "Al Ahli Amman", "Al-Hussein Irbid" (Wikipédia)
    return re.sub(r"\s+", " ", s)


def clube(nome: str, tp: str | None = None) -> str | None:
    """Nome de exibição da grafia `nome` na temporada `tp`."""
    k = chave(nome)
    if k == "shabab":   # 1970 e 1971: o Al-Shabab de Amman; 1999: o Shabab Al-Hussein ("Shabab" nas rodadas)
        return "Al-Shabab de Amman" if tp and tp < "1980" else "Shabab Al-Hussein"
    for rx, c in REGRAS:
        if re.search(rx, k):
            return c
    return None
