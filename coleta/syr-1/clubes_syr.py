"""Identidade dos clubes da liga da Síria: cada grafia de cada fonte (RSSSF, ogol, Wikipédia, lista de campeões) aponta
para um clube.

Nome de exibição: o nome do clube na grafia da RSSSF (a fonte das 55 edições), sem "SC"/"Club"; o nome atual quando o
clube mudou de nome (a tabela da RSSSF de 2025/26: Homs Al-Fidaa, Al-Ahli de Damasco); com a cidade, em português,
quando o nome já é de um clube de outro país no banco ou nos pacotes (Al-Jaish de Damasco, Al-Shorta de Damasco,
Al-Wahda de Damasco, Al-Ittihad de Alepo, Al-Ahli de Damasco, Al-Jazira de Hasaka, Al-Arabi de
Sweida, Al-Sahel de Tartus) ou de outro clube da Síria (Al-Shorta de Alepo); "Alepo" é a forma portuguesa (Wikipédia
em português, "Alepo"; conferido em 24/12/2026). Sem a cidade conhecida, o Al-Nasr de
1976/77 a 1979/80 leva o país: "Al-Nasr (Síria)". As grafias variam muito (Hottin, Hottine; Teshrin, Teshrine,
Tishreen; Al-Shorta, Al-Shourta; Al-Foutoua, Al-Futuwa, Al-Fotuwa; Al-Horriya, Al-Hurriya; Jabala, Jabla, Jableh;
Al-Nwa'ir, Al-Nawair; Al-Sho'ola, Al-Shouleh, Al-Shoala, Al-Shoulah): a chave tira o "Al-", os apóstrofos, o
"SC"/"Club" e a cidade entre parênteses ou colchetes (que fica à parte, para os nomes que dependem dela).

Identidade (regra D-29 a: troca de nome na mesma cidade é o mesmo clube; a compra ou a transferência da vaga e a
refundação geram outro clube; a fusão só continua um clube quando o novo fica com a história dele). Do agente, pela
página das trocas de nome da RSSSF (syr72.html: "Between the 1969/70 and 1972/73 seasons ... many clubs changed name
following a national sports reform"), pela lista de fundação (syrfound.html), pela lista de campeões (syrchamp.html,
"Al-Ittihad (Aleppo) [formerly known as Al-Ahly (Aleppo)]", "Al-Foutoua [formerly known as Ghazy]", "Homs Al-Fidaa
[previously known as Al-Wathba]", "Al-Horriya [previously known as Al-Arabi]", "Al-Yarmouk [previously known as
Al-Soori]") e pelos artigos dos clubes na Wikipédia em inglês (data/coleta/syr-1/wikipedia/clubes/):
- troca de nome, o mesmo clube (a reforma de 1971/72 e as de 2025):
  - Al-Ittihad de Alepo = Al-Ahly (Aleppo) (1966/67 a 1969/70) = Al-Ittihad (1972) = Ahli Aleppo / Al-Ittihad Ahli
    (2025): a RSSSF conta os 8 títulos juntos;
  - Al-Ahli de Damasco = Al-Ahly (Damascus) (até 1970) = Al-Majd (1972 a 2025; syrfound: "Al-Majd SC - Damascus
    (founded as Al-Ahly)") = Damascus Al-Ahli (2025; a RSSSF de 2025/26: "Al-Ahli (Damascus)");
  - Homs Al-Fidaa = Al-Fidaa (Homs) (até 1970) = Al-Wathba (1972 a 2025; syrfound: "Al-Wathba - Homs (founded as
    Alfedaa Club)"; a RSSSF de 2025/26: "Al-Wathba were renamed Homs Al-Fidaa");
  - Al-Karama = Al-Wahda (Homs) (1968/69 e 1969/70) = Khalid bin Walid (syrfound: "changed to Al-Wahda in 1957 and then
    Al-Karama in 1971");
  - Al-Wahda de Damasco = Al-Qasioun (Damascus) (até 1970; syrfound: "Al-Qasioun ... now known as Al-Wahda");
  - Al-Foutoua = Al-Ghazy (Deir ez-Zor) (até 1970);
  - Al-Horriya = Al-Arabi (Aleppo) (1969/70; syrfound: "formed as Al-Arabi Sports Club and changed name on 10/08/1972");
  - Homenetmen Aleppo = Al-Soori (Aleppo) (até 1970) = Al-Yarmouk (1971 a 1981/82): o artigo da Wikipédia ("Homenetmen
    Aleppo Club, formerly known as Al-Yarmouk ... Between 1925 and 1946 ... Homenetmen Aleppo ... In 1946, the name was
    changed to Al-Nadi As-Souri ... until 1971 when it was renamed Al-Yarmouk"); o nome de hoje, como o Homs Al-Fidaa e
    o Al-Ahli de Damasco;
  - Al-Jazira de Hasaka = Al-Hasaka (Hasaka) (até 1970); a RSSSF põe o "Al-Jazira" de 2009/10 e 2010/11 em Damasco
    (os jogos da guerra), mas é o mesmo clube: a Wikipédia liga o "Al-Jazeera" dessas temporadas ao "Al-Jazeera SC
    Hasakah";
  - Al-Jihad = Al-Shabiba (Qamishli, 1971); Al-Taliya = Omayya (Hama, 1971; é outro clube que o Umayya de Idlib);
  - Hottin = Al-Sahel (Latakia) (1966/67; syr72: "Al-Sahel were renamed Hottin"; é outro clube que o Al-Sahel de Tartus
    de 2018/19 em diante, fundado em 1970);
  - Teshrin = Al-Jalaa (Latakia) (1967/68) = Al-Qadisiya (Latakia) (1974/75 e 1975/76): syr72 ("Al-Jalaa were renamed
    Al-Qadisiya"); a fusão com o Al-Nahda em 1976 continua o clube (syrfound: "Teshrine Sports Club - Latakia (formed
    as Al-Qadissiya and renamed Teshrine in 1976 after merger with Nahda)", a fundação de 1947 do Qadisiya);
  - Al-Shoulah (Daraa) = Al-Sho'ola (1991/92) = Al-Shouleh (1993/94) = Al-Shoala (1997/98);
  - Musfat Baniyas = Baniyas Refinery (a Wikipédia: "Musfat Baniyas"); Al-Herafyeen = Herafio (Alepo); Afrin = Efrin;
    Al-Nidal = Al-Nidhal (Damasco; os anos 70 e 2014/15 e 2015/16);
- refundação, outro clube: Barada (1967/68 a 1969/70, os 2 títulos) ≠ Barada (1992) (1995/96): a RSSSF diz em syr72
  que o Barada "were dissolved" depois de 1969/70, e o artigo da Wikipédia, que o clube "dissolved in 1972, but was later
  reestablished in 1992"; pela D-29 a, a refundação é outro clube (como o Kokand 1912 do Uzbequistão). A lista de
  campeões da RSSSF põe os títulos no "Barada (Damascus) [temporarily known as Thowra]", sem dizer de quem são hoje.
  Confirmado em 24/12/2026 pelo site do clube (baradaclub.net, "بردى شيخ الأندية السورية", cópia do Archive de
  20/12/2017): a licença do Barada foi cancelada em 1972 pela lei 38 e ele entrou na fusão do Al-Thawra (com Al-Fityan,
  Suriya, Al-Nidaa e Al-Midan); o clube "voltou à luz em 1992 com o mesmo nome" ("التأسيس الثاني", a 2ª fundação). É
  refundação: os 2 títulos ficam no Barada (1926); a Wikipédia em árabe ("نادي بردى") diz o mesmo ("تم حل الفريق في
  عام 1972 ... تم إعادة تأسيسه لاحقًا في عام 1992");
- separados: Al-Shorta de Damasco ≠ Al-Shorta de Alepo (syrfound: "Al-Shourta SC - Aleppo (dissolved 2002)"; jogaram
  juntos de 1993/94 a 1995/96 e de 1998/99 a 2000/01); Al-Arabi de Sweida (1986/87) ≠ Al-Horriya; Umayya (Idlib, 1991/92
  em diante) ≠ Al-Taliya; Al-Sahel de Tartus ≠ Hottin; Al-Nasr (Síria) (1976/77 a 1979/80), sem a cidade.
"""
from __future__ import annotations

import re
import unicodedata

# nome de exibição -> (cidade, província, país)
CLUBES: dict[str, tuple[str, str, str]] = {
    "Afrin": ("Afrin", "Alepo", "SYR"),
    "Al-Ahli de Damasco": ("Damasco", "Damasco", "SYR"),
    "Al-Arabi de Sweida": ("Sweida", "Sweida", "SYR"),
    "Al-Foutoua": ("Deir ez-Zor", "Deir ez-Zor", "SYR"),
    "Al-Herafyeen": ("Alepo", "Alepo", "SYR"),
    "Al-Horriya": ("Alepo", "Alepo", "SYR"),
    "Al-Ittihad de Alepo": ("Alepo", "Alepo", "SYR"),
    "Al-Jaish de Damasco": ("Damasco", "Damasco", "SYR"),
    "Al-Jazira de Hasaka": ("Hasaka", "Hasaka", "SYR"),
    "Al-Jihad": ("Qamishli", "Hasaka", "SYR"),
    "Al-Karama": ("Homs", "Homs", "SYR"),
    "Al-Mayadin": ("Mayadin", "Deir ez-Zor", "SYR"),
    "Al-Mouhafaza": ("Damasco", "Damasco", "SYR"),
    "Al-Nasr (Síria)": ("", "", "SYR"),
    "Al-Nawair": ("Hama", "Hama", "SYR"),
    "Al-Nidal": ("Damasco", "Damasco", "SYR"),
    "Al-Ommal": ("Alepo", "Alepo", "SYR"),
    "Al-Sahel de Tartus": ("Tartus", "Tartus", "SYR"),
    "Al-Shorta de Alepo": ("Alepo", "Alepo", "SYR"),
    "Al-Shorta de Damasco": ("Damasco", "Damasco", "SYR"),
    "Al-Shoulah": ("Daraa", "Daraa", "SYR"),
    "Al-Taliya": ("Hama", "Hama", "SYR"),
    "Al-Wahda de Damasco": ("Damasco", "Damasco", "SYR"),
    "Al-Yaqaza": ("Deir ez-Zor", "Deir ez-Zor", "SYR"),
    "Barada": ("Damasco", "Damasco", "SYR"),
    "Barada (1992)": ("Damasco", "Damasco", "SYR"),
    "Harjaleh": ("Harjaleh", "Rif Dimashq", "SYR"),
    "Homenetmen Aleppo": ("Alepo", "Alepo", "SYR"),
    "Homs Al-Fidaa": ("Homs", "Homs", "SYR"),
    "Hottin": ("Latáquia", "Latáquia", "SYR"),
    "Jabala": ("Jableh", "Latáquia", "SYR"),
    "Khan Shaykhun": ("Khan Shaykhun", "Idlib", "SYR"),
    "Musfat Baniyas": ("Baniyas", "Tartus", "SYR"),
    "Qardaha": ("Qardaha", "Latáquia", "SYR"),
    "Teshrin": ("Latáquia", "Latáquia", "SYR"),
    "Umayya": ("Idlib", "Idlib", "SYR"),
}

# chave normalizada (sem acento, minúscula, sem apóstrofo, sem a cidade, sem o "al" e o "sc"/"club") -> clube, quando o
# nome não depende da cidade nem da temporada
REGRAS: list[tuple[str, str]] = [
    (r"^(jaish|army( club)?|jaish( cc| damascus)?|jaish (sc )?(damascus|syria))$", "Al-Jaish de Damasco"),
    (r"^(karam[ah]+|khalid bin walid)( homs)?$", "Al-Karama"),
    (r"^(qasioun|wahda damascus|wahda sc damascus|wahda syria)$", "Al-Wahda de Damasco"),
    (r"^(ghazy|foutoua|futuwa|fotuwa|fotoua|futowa|fotowa)( deir ez zor)?$", "Al-Foutoua"),
    (r"^(horriya|hurriya|hurreya|hurriya sc)$", "Al-Horriya"),
    (r"^(soori|yarmouk|homenetmen aleppo)$", "Homenetmen Aleppo"),
    (r"^(hasaka|jazeera|jazira|jazeera hasakah|jazeera sc hasakah|jazeera syria)$", "Al-Jazira de Hasaka"),
    (r"^(jihad|jehad|shabiba)( sc)?( qamishli)?$", "Al-Jihad"),
    (r"^(taliya|taliya sc)$", "Al-Taliya"),
    (r"^(hottine?|hutteen( latakia)?)$", "Hottin"),
    (r"^(teshrine?|tishreen|jalaa|qadisiya|teshrin)$", "Teshrin"),
    (r"^(fidaa|wathbah?|homs (al )?fidaa)$", "Homs Al-Fidaa"),
    (r"^(majd|majd damascus|majd sc|damascus (al )?ahli)$", "Al-Ahli de Damasco"),
    (r"^(ittihad|ittihad aleppo|ittihad sc aleppo|ittihad ahli( of aleppo)?|ahli aleppo|ittihad ahli of aleppo)$",
     "Al-Ittihad de Alepo"),
    (r"^(sho ?ola|shouleh|shoala|shoulah|shouleh sc syria)$", "Al-Shoulah"),
    (r"^(mayadine?|mayadeen)$", "Al-Mayadin"),
    (r"^(mouhafaza|muhafaza)$", "Al-Mouhafaza"),
    (r"^(yaqaza|yaqza)$", "Al-Yaqaza"),
    (r"^(nidal|nidhal|neddal)$", "Al-Nidal"),
    (r"^ommal$", "Al-Ommal"),
    (r"^(nwa ?ir|nawair|nawair sc|nawaeir)$", "Al-Nawair"),
    (r"^(o?umayya|omayya( idlib)?|omaya)$", "Umayya"),
    (r"^(jabla|jabala|jableh)$", "Jabala"),
    (r"^(qardaha|qarhada)$", "Qardaha"),
    (r"^(efrin|afrin)$", "Afrin"),
    (r"^(musfat b|musfat banyas|musfat baniyas|baniyas refinery)$", "Musfat Baniyas"),
    (r"^(herafio|herafyeen)$", "Al-Herafyeen"),
    (r"^(harjaleh|horgelah)$", "Harjaleh"),
    (r"^khan shaykhun$", "Khan Shaykhun"),
    (r"^nasr$", "Al-Nasr (Síria)"),
]
CIDADES = {"aleppo": "Alepo", "a": "Alepo", "lataqiya": "Latáquia", "latakia": "Latáquia", "damascus": "Damasco",
           "d": "Damasco", "homs": "Homs", "hama": "Hama", "sweyda": "Sweida", "tartus": "Tartus", "idlib": "Idlib"}


def _ascii(nome: str) -> str:
    s = re.sub(r"['´`’]", "", nome)
    return unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode().lower().strip()


def chave(nome: str) -> tuple[str, str]:
    """(chave, cidade) do nome: "Al-Ahly (Damascus)" -> ("ahly", "Damasco"); "A Shourta" -> ("shourta", "Alepo")."""
    s = _ascii(nome)
    cidade = ""
    m = re.search(r"\s*[(\[]([^)\]]*)[)\]]\s*$", s)
    if m:
        cidade, s = m.group(1).strip(), s[:m.start()]
    s = re.sub(r"[\-/.,]", " ", s)
    s = re.sub(r"\s+", " ", s).strip()
    m = re.fullmatch(r"(a|d) (shou?rta)|(shou?rta) (a|d)", s)   # "A Shourta", "Shourta D" (1998/99, 2000/01)
    if m:
        cidade, s = (m.group(1) or m.group(4)), (m.group(2) or m.group(3))
    s = re.sub(r"\b(sc|fc|club|cc|s c|sports club|sporting club)$", "", s).strip()
    s = re.sub(r"^al\b\s*", "", s).strip()
    s = s.replace("kalrama", "karama")   # "Al Kalrama" (1996/97)
    return re.sub(r"\s+", " ", s), CIDADES.get(cidade, cidade.title() if cidade else "")


def clube(nome: str, tp: str | None = None) -> str | None:
    """Nome de exibição da grafia `nome` na temporada `tp` ("1966/67", "2013")."""
    k, cidade = chave(nome)
    ano = int(tp[:4]) if tp else 2000
    if re.fullmatch(r"b?aradd?a", k):   # o de 1967/68 a 1969/70 e a refundação de 1992 (1995/96)
        return "Barada" if ano < 1990 else "Barada (1992)"
    if re.fullmatch(r"(ai )?majd", k):   # "AI Majd" (1996/97)
        return "Al-Ahli de Damasco"
    if re.fullmatch(r"ahl[iy]", k):   # Al-Ahly de Aleppo e de Damasco (até 1970); Al-Ahli (Damascus) em 2025/26
        if cidade == "Alepo" or (not cidade and 2023 <= ano <= 2024):   # a Wikipédia de 2023-24: "Al-Ahli" (o Ittihad)
            return "Al-Ittihad de Alepo"
        if cidade == "Damasco" or ano >= 2025:
            return "Al-Ahli de Damasco"
        return None
    if re.fullmatch(r"wahda|wehda", k):   # Al-Wahda (Homs) até 1970 é o Al-Karama; depois, o de Damasco
        if cidade == "Homs" or (not cidade and ano < 1971):
            return "Al-Karama"
        return "Al-Wahda de Damasco"
    if re.fullmatch(r"arabi", k):
        if cidade == "Alepo" or (not cidade and ano < 1971):
            return "Al-Horriya"
        if cidade == "Sweida" or (not cidade and ano == 1986):
            return "Al-Arabi de Sweida"
        return None
    if re.fullmatch(r"sahel", k):   # o de Latakia (1966/67) é o Hottin; o de Tartus sobe em 2018/19
        return "Hottin" if cidade == "Latáquia" or ano < 1971 else "Al-Sahel de Tartus"
    if re.fullmatch(r"sh[ou]u?rta|shurta|police", k):
        if cidade == "Alepo":
            return "Al-Shorta de Alepo"
        return "Al-Shorta de Damasco"
    if re.fullmatch(r"shorta (sc )?(damascus|syria)|shurta cc damascus|shorta sc syria", k):
        return "Al-Shorta de Damasco"
    if re.fullmatch(r"ommal( aleppo)?", k):
        return "Al-Ommal"
    for rx, c in REGRAS:
        if re.search(rx, k):
            return c
    return None


if __name__ == "__main__":
    import sys
    sys.stdout.reconfigure(encoding="utf-8")
    for n in sys.argv[2:]:
        print(n, "->", chave(n), "->", clube(n, sys.argv[1]))
