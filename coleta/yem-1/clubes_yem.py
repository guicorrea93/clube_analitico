"""Identidade dos clubes da liga do Iêmen: cada grafia de cada fonte (RSSSF, ogol, Wikipédia, lista de campeões) aponta
para um clube.

Nome de exibição: o nome do clube na grafia da RSSSF, sem "SC"/"Club", com hífen no "Al-". Muitos nomes se repetem
dentro do país (Al-Ahli, Al-Wahda, Al-Sha'ab, Al-Taliya, Al-Tadamun) e com outros países (Al-Ahli, Al-Wahda, Al-Hilal,
Al-Ittihad, Al-Shabab, Al-Shorta, Al-Minaa, Al-Majd, Al-Najma, Al-Nasr, Al-Salam, Al-Rasheed, Al-Taawun, Al-Urooba,
Al-Ain, Al-Intilaq, Al-Fath já estão no banco ou nos pacotes): esses levam a cidade em português, "Al-Ahli de Sanaa",
"Al-Wahda de Áden", "Al-Sha'ab de Ibb", "Al-Hilal de Hodeida". Os nomes que já dizem a região ficam como são
("Al-Sha'ab Hadramaut", "Al-Tadamun Hadramaut", "Hassan Abyan"). Os clubes que só aparecem na fase regional de
2019/20 levam a cidade que o YemSport (a fonte da RSSSF) põe no nome: "Al-Ain de Abyan", "Al-Intilaq de Lahij", "Al-Fath
de Dhamar", "Al-Tadamun de Al-Qaida" (antes "(Iêmen)", sem a cidade; decisão do Guilherme de 24/12/2026).

As páginas abreviam muito, com a cidade numa letra: "Wahda S" (Sanaa) e "Wahda A" (Áden), "Sha'ab I" (Ibb), "Sha'ab M"
ou "Sha'ab H" (Hadramaut, de Mukalla), "Sha'ab S" (Sanaa), "Ahli H" (Hodeida), "Ahli T" (Taiz), "Shabab B" (Al-Bayda),
"Shabab J" (Shabab Al-Jeel), "Nasir D" (Al-Dhale), "Tadamun S" (Shabwa). A chave tira o "Al-", os apóstrofos e o
"SC"/"Club", e a cidade (entre parênteses, colada ou numa letra) fica à parte. Os nomes sem a cidade dependem da
temporada (`_sem_cidade`): "Ahli" é o de Sanaa (o único Al-Ahli na liga de 1997/98, 1998/99, 2002, 2005 a 2007);
"Wahda" é o de Sanaa (1997/98, 2002) ou o de Áden (2008/09); o "H" do "Sha'ab H" é Hadramaut (o do "Ahli H" e do
"Hilal H" é Hodeida); o "S" do "Tadamun S" (2006) é Shabwa. O "Shabab H" de 2005 é um erro de digitação do "Sha'ab H"
(explicacoes.CONSERTA_TEXTO).

Identidade (regra D-29 a: troca de nome na mesma cidade é o mesmo clube; a compra ou a transferência da vaga e a
refundação geram outro clube; a fusão só continua um clube quando o novo fica com a história dele). Do agente, pela
lista de campeões e pelas páginas da RSSSF, pelo artigo da liga e pelos artigos dos clubes na Wikipédia em inglês
(data/coleta/yem-1/wikipedia/clubes/), conferido casando a tabela da RSSSF com os jogos e com a tabela da Wikipédia
pelos números:
- troca de nome ou grafia, o mesmo clube:
  - Al-Yarmuk Al-Rawda = Al-Yarmouk (Sanaa) (1990/91 a 1993/94 e 2019/20): a nota do artigo da liga ("Al Yarmuk Al
    Rawda won championships in 1989 and 1990 as Al Yarmouk Sanaa") e o artigo do clube (títulos do Norte de 1989 e
    1990); a Wikipédia de 1993-94 liga o "Al-Yarmuk Sana'a" ao artigo do Yarmuk Al-Rawda;
  - Al-Tilal = Al-Ittihad Al-Mohammadi (Áden, 1905; a lista de campeões da RSSSF: "Al-Ittihad Al-Mohammadi (nowadays
    called Al-Tilal)");
  - Al-Shula = Al-Shoala = Al-Sho'ola = Shula (Áden; o artigo "Al-Shula", fundado em 1968, distinto do Al-Shouleh da
    Síria); Al-Zohra = Al-Zuhra (Sanaa); 22 May = May 22 (Sanaa); Najm Saba = Najim Sabaa (Dhamar);
  - Al-Zohra (Sanaa, 1990/91 a 2000/01) e 22 May (Sanaa, de 2002/03 em diante) ficam dois clubes, por falta de prova
    (D-266, YEM1-001, 02/01/2027). Os indícios de que são o mesmo: a Wikipédia ar (lista de campeões do Norte, 1979/80)
    liga o "الزهراء اليمني" ao artigo "نادي 22 مايو"; o 22 May é "fundado em 2001" (artigos ar e en), o ano depois da
    última temporada do Al-Zohra; o Muhammad al-Azazy, artilheiro de 1993/94 pelo Al-Zohra, marca pelo 22 May de
    2002/03 em diante. Nenhuma fonte diz troca de nome ou refundação: o artigo ar do 22 May (consulta de 02/01/2027) não
    dá nome anterior nem história; a página do kooora (team=1761) não abre (404); a busca na imprensa iemenita (althawra-
    news.net) só acha o "22 مايو" entre os clubes de 2014. Reabre com fonte nova;
  - Al-Tadamun Hadramaut = Al-Tadamon (Mukalla) (1990/91, 1991/92) = Tadamun Mukalla (2023/24): a mesma cidade; a
    Wikipédia de 2023-24 liga ao artigo "Al-Tadamun Hadramaut" (fundado em 1959, em Mukalla);
  - Al-Samoon = Al-Samoun (Shihr) (1990/91, 1991/92) = Samoon (2023/24): o mesmo nome, de Hadramaut (a confirmar: a
    Wikipédia liga a um artigo de desambiguação, "Samaon");
  - Al-Salam de Al-Garfa = Salam (al-Garfa) (2009/10, 2023/24) = Al-Salam do grupo de Mukalla da fase regional de
    2019/20 (o grupo de Hadramaut, com o Al-Shibam). Confirmado em 24/12/2026 pelo YemSport, a fonte da RSSSF
    (yemsport.com/t.asp?id=212, cópias do Archive de 2021): o "تجمع المكلا" tem o "سلام الغرفة" (Salam Al-Garfa) e
    os jogos dele (2-1 no Al-Jazaa em 20/09/2019, 0-3 com o Sha'ab Hadramaut);
  - Al-Ahli de Hodeida = Al-Ahly (Hudayda) (2019/20);
  - Al-Nasir de Al-Dhale = Al-Nasir (al-Dalaa) (2007) = "Al-Nasr (Aden)" do grupo Aden 2 da fase regional de 2019/20:
    o YemSport (t.asp?id=212, cópias do Archive de 2021) dá "نصر الضالع" (Nasr Al-Dhale) na lista e nos jogos do grupo
    (Wahda Aden 4-1 Nasr Al-Dhale, 05/08/2019) e nenhum Nasr de Áden; a lista de fundação da RSSSF tem "1945 Al-Nassr
    SC (Ad-Dali)". Decisão do Guilherme de 24/12/2026 (antes, um "Al-Nasr de Áden" à parte);
- as cidades da fase regional de 2019/20, pelo YemSport (t.asp?id=212&S=0 e &S=-2, em data/cache/ident-yem-1/): "العين
  أبين" (Al-Ain de Abyan, grupo Aden 2), "الإنطلاق لحج" (Al-Intilaq de Lahij, grupo Aden 1), "فتح ذمار" (Al-Fath de
  Dhamar, grupo Sanaa 2; a RSSSF yemenfound tem "1970 Fath (Dhamar)"), "تضامن القاعدة" (Al-Tadamun de Al-Qaida, de
  Al-Qa'idah, grupo de Ibb) e "الجزع المهرة" (o Al-Jazaa, de Al-Mahra, no grupo de Mukalla); os jogos batem com a RSSSF
  (Shamsan 4-0 Intilaq, 22 May 7-1 Fath, Ittihad Ibb 3-1 Tadamun). Decisão do Guilherme de 24/12/2026;
- separados (os dois na mesma tabela): Al-Ahli de Hodeida ≠ Al-Hilal de Hodeida (os dois em 2000/01 e no grupo de
  Hudaydah de 2019/20; a Wikipédia de 1983-84, 1994-95, 1997-98 e 1999-2000 liga o "Al-Ahli Hudayda" ao artigo do
  Al-Hilal Al-Sahili, um erro, e o ogol de 2021 chama o Al-Hilal de "Al Ahli Hudayda"); Al-Mukalla ≠ Al-Sha'ab
  Hadramaut (1990/91); Al-Wahda de Sanaa ≠ Al-Wahda de Áden; Al-Sha'ab de Ibb ≠ Al-Sha'ab de Sanaa ≠ Al-Sha'ab
  Hadramaut; Al-Ahli de Sanaa ≠ de Taiz ≠ de Hodeida ≠ de Ghayl Ba Wazir; Al-Taliya de Taiz ≠ Al-Taliya de Lahij;
  Al-Tadamun Hadramaut ≠ Al-Tadamun de Shabwa ≠ Al-Tadamun de Al-Qaida (o do grupo de Ibb de 2019/20); Shabab Al-Jeel
  (Hodeida) ≠ Al-Jeel Al-Saeid (Abyan) ≠ Al-Shabab de Hodeida (1990/91) ≠ Al-Shabab de Al-Bayda;
- nenhuma compra de vaga ou refundação conhecida entre os clubes do pacote.
"""
from __future__ import annotations

import re
import unicodedata

# nome de exibição -> (cidade, província, país)
CLUBES: dict[str, tuple[str, str, str]] = {
    "22 May": ("Sanaa", "Sanaa", "YEM"),
    "Al-Ahli de Ghayl Ba Wazir": ("Ghayl Ba Wazir", "Hadramaut", "YEM"),
    "Al-Ahli de Hodeida": ("Hodeida", "Hodeida", "YEM"),
    "Al-Ahli de Sanaa": ("Sanaa", "Sanaa", "YEM"),
    "Al-Ahli de Taiz": ("Taiz", "Taiz", "YEM"),
    "Al-Ain de Abyan": ("", "Abyan", "YEM"),
    "Al-Fath de Dhamar": ("Dhamar", "Dhamar", "YEM"),
    "Al-Hilal de Hodeida": ("Hodeida", "Hodeida", "YEM"),
    "Al-Intilaq de Lahij": ("", "Lahij", "YEM"),
    "Al-Ittihad de Ibb": ("Ibb", "Ibb", "YEM"),
    "Al-Jazaa": ("", "Al-Mahra", "YEM"),
    "Al-Jeel Al-Saeid": ("", "Abyan", "YEM"),
    "Al-Khanfar": ("Jaar", "Abyan", "YEM"),
    "Al-Majd de Sanaa": ("Sanaa", "Sanaa", "YEM"),
    "Al-Minaa de Áden": ("Áden", "Áden", "YEM"),
    "Al-Mukalla": ("Mukalla", "Hadramaut", "YEM"),
    "Al-Najma de Dhamar": ("Dhamar", "Dhamar", "YEM"),
    "Al-Nasir de Al-Dhale": ("Al-Dhale", "Al-Dhale", "YEM"),
    "Al-Rasheed de Taiz": ("Taiz", "Taiz", "YEM"),
    "Al-Salam de Al-Garfa": ("Al-Garfa", "Hadramaut", "YEM"),
    "Al-Samoon": ("Al-Shihr", "Hadramaut", "YEM"),
    "Al-Saqr": ("Taiz", "Taiz", "YEM"),
    "Al-Sha'ab Hadramaut": ("Mukalla", "Hadramaut", "YEM"),
    "Al-Sha'ab de Ibb": ("Ibb", "Ibb", "YEM"),
    "Al-Sha'ab de Sanaa": ("Sanaa", "Sanaa", "YEM"),
    "Al-Shabab de Al-Bayda": ("Al-Bayda", "Al-Bayda", "YEM"),
    "Al-Shabab de Hodeida": ("Hodeida", "Hodeida", "YEM"),
    "Al-Sharara": ("", "Lahij", "YEM"),
    "Al-Shibam": ("Shibam", "Hadramaut", "YEM"),
    "Al-Shorta de Áden": ("Áden", "Áden", "YEM"),
    "Al-Shula": ("Áden", "Áden", "YEM"),
    "Al-Siham": ("", "Hodeida", "YEM"),
    "Al-Taawun de Ba'dan": ("Ba'dan", "Ibb", "YEM"),
    "Al-Tadamun de Al-Qaida": ("Al-Qa'idah", "Ibb", "YEM"),
    "Al-Tadamun Hadramaut": ("Mukalla", "Hadramaut", "YEM"),
    "Al-Tadamun de Shabwa": ("", "Shabwa", "YEM"),
    "Al-Taliya de Lahij": ("Lahij", "Lahij", "YEM"),
    "Al-Taliya de Taiz": ("Taiz", "Taiz", "YEM"),
    "Al-Tilal": ("Áden", "Áden", "YEM"),
    "Al-Urooba de Zabid": ("Zabid", "Hodeida", "YEM"),
    "Al-Wahda de Sanaa": ("Sanaa", "Sanaa", "YEM"),
    "Al-Wahda de Áden": ("Áden", "Áden", "YEM"),
    "Al-Yarmuk Al-Rawda": ("Sanaa", "Sanaa", "YEM"),
    "Al-Zohra": ("Sanaa", "Sanaa", "YEM"),
    "Fahman": ("Mudiyah", "Abyan", "YEM"),
    "Hassan Abyan": ("", "Abyan", "YEM"),
    "Najm Saba": ("Dhamar", "Dhamar", "YEM"),
    "Shabab Al-Babs": ("", "Hodeida", "YEM"),
    "Shabab Al-Jeel": ("Hodeida", "Hodeida", "YEM"),
    "Shabab Al-Mansoura": ("Áden", "Áden", "YEM"),
    "Shamsan": ("Áden", "Áden", "YEM"),
}

# a cidade de cada grafia (por extenso, ou a letra das abreviações) -> o código usado nas regras
CIDADE = {
    "s": "san", "sana": "san", "sanaa": "san", "sana a": "san", "sanaa a": "san",
    "a": "ade", "aden": "ade",
    "i": "ibb", "ibb": "ibb",
    "m": "had", "mukalla": "had", "hadramaut": "had", "hadramout": "had", "hadramawt": "had", "h m": "had",
    "h": "hud", "hudayda": "hud", "hudaydah": "hud", "hudeida": "hud", "hudaida": "hud", "hodeidah": "hud",
    "t": "tai", "taizz": "tai", "taiz": "tai",
    "b": "bay", "baydaa": "bay", "baydha": "bay", "bayda": "bay", "al baydaa": "bay", "al bayda": "bay",
    "lahaj": "lah", "lahij": "lah", "ghayl": "gha", "shihr": "shi", "zabid": "zab", "garfa": "gar", "al garfa": "gar",
    "gharfa": "gar", "d": "dal", "dalaa": "dal", "al dalaa": "dal", "mudiyah": "mud", "abyan": "aby", "badan": "bad",
    "baadan": "bad", "baa dan": "bad", "shabwa": "sha", "damar": "dha", "dhamar": "dha", "thomar": "dha",
    "j": "jeel", "r": "raw", "rawda": "raw", "mu": "had",
}

# (regex da chave sem a cidade, cidade ou None para qualquer) -> clube; a primeira que casa vale
REGRAS: list[tuple[str, str | None, str]] = [
    (r"^ahli$", "san", "Al-Ahli de Sanaa"),
    (r"^ahli$", "hud", "Al-Ahli de Hodeida"),
    (r"^ahli$", "tai", "Al-Ahli de Taiz"),
    (r"^ahli$", "gha", "Al-Ahli de Ghayl Ba Wazir"),
    (r"^ahli (sanaa|sana|club sana a)$", None, "Al-Ahli de Sanaa"),
    (r"^ahli (al )?(hudayda|hudaydah|hudeida|hudaida)$", None, "Al-Ahli de Hodeida"),
    (r"^ahli (taizz|taiz)( s c)?$", None, "Al-Ahli de Taiz"),
    (r"^w[ae]hda$", "san", "Al-Wahda de Sanaa"),
    (r"^w[ae]hda$", "ade", "Al-Wahda de Áden"),
    (r"^w[ae]hda (sanaa|sana|sana a|scc)$", None, "Al-Wahda de Sanaa"),
    (r"^w[ae]hda (aden)$", None, "Al-Wahda de Áden"),
    (r"^shaab$", "ibb", "Al-Sha'ab de Ibb"),
    (r"^shaab$", "san", "Al-Sha'ab de Sanaa"),
    (r"^shaab$", "had", "Al-Sha'ab Hadramaut"),
    (r"^shaab (ibb|ibb scc)$", None, "Al-Sha'ab de Ibb"),
    (r"^shaab (sanaa|sana|sana a)$", None, "Al-Sha'ab de Sanaa"),
    (r"^shaab (hadramaut|hadramout|h)$", None, "Al-Sha'ab Hadramaut"),
    (r"^shabab$", "bay", "Al-Shabab de Al-Bayda"),
    (r"^shabab$", "hud", "Al-Shabab de Hodeida"),
    (r"^s[bh]abab$", "jeel", "Shabab Al-Jeel"),   # "Sbabab J" (2002/03, erro de digitação)
    (r"^shabab (baydaa|baydha|bayda|al bayda|al baydaa)$", None, "Al-Shabab de Al-Bayda"),
    (r"^s[bh]abab (al )?jeel( hudayda)?$", None, "Shabab Al-Jeel"),
    (r"^shabab (al )?babs$", None, "Shabab Al-Babs"),
    (r"^shabab (al )?mansoura$", None, "Shabab Al-Mansoura"),
    (r"^jeel (al )?saeid$", None, "Al-Jeel Al-Saeid"),
    (r"^hilal( (hudayda|hudaydah|hudeida|al sahili|hodeidah))?$", None, "Al-Hilal de Hodeida"),
    (r"^ittihad( (ibb|scc|scc ibb|scc yemen))?$", None, "Al-Ittihad de Ibb"),
    (r"^ta?li[y']?a+( (taizz|taiz))?$", "tai", "Al-Taliya de Taiz"),
    (r"^ta?li[y']?a+$", "lah", "Al-Taliya de Lahij"),
    (r"^ta?li[y']?a+( (taizz|taiz))?$", None, "Al-Taliya de Taiz"),
    (r"^taliat taiz$", None, "Al-Taliya de Taiz"),
    (r"^tadam[ou]n$", "had", "Al-Tadamun Hadramaut"),
    (r"^tadam[ou]n (mukalla|hadramaut|hadramawt)$", None, "Al-Tadamun Hadramaut"),
    (r"^tdamn hadramawt$", None, "Al-Tadamun Hadramaut"),
    (r"^tadam[ou]n$", "sha", "Al-Tadamun de Shabwa"),
    (r"^tadam[ou]n (s|shabwa)$", None, "Al-Tadamun de Shabwa"),
    (r"^tilal( (aden|sc))?$", None, "Al-Tilal"),
    (r"^minaa?( aden)?$", None, "Al-Minaa de Áden"),
    (r"^mena( aden)?$", None, "Al-Minaa de Áden"),
    (r"^shamsan( aden)?$", None, "Shamsan"),
    (r"^khanfar$", None, "Al-Khanfar"),
    (r"^najma$", None, "Al-Najma de Dhamar"),
    (r"^shu?o?rta( aden)?$", None, "Al-Shorta de Áden"),
    (r"^yarmo?u?k( (sanaa|sana a|al rawda|rawda))?$", None, "Al-Yarmuk Al-Rawda"),
    (r"^yarmu?k al rawda$", None, "Al-Yarmuk Al-Rawda"),
    (r"^sh?o?u?l[ae]h?( aden)?$", None, "Al-Shula"),
    (r"^shoala( aden)?$", None, "Al-Shula"),
    (r"^mukalla$", None, "Al-Mukalla"),
    (r"^saqr( (taizz|taiz|sc))?$", None, "Al-Saqr"),
    (r"^hassan( abyan)?$", None, "Hassan Abyan"),
    (r"^sam[ao]o?u?n$", None, "Al-Samoon"),
    (r"^majd( sana)?$", None, "Al-Majd de Sanaa"),
    (r"^sharara( lahaj)?$", None, "Al-Sharara"),
    (r"^siham$", None, "Al-Siham"),
    (r"^z[ou]h?ra( (sana|sana a|sanaa))?$", None, "Al-Zohra"),
    (r"^(may 22|22 may)( (sanaa|sana|sana a))?$", None, "22 May"),
    (r"^taaw[ou]n( (baadan|badan))?$", None, "Al-Taawun de Ba'dan"),
    (r"^rash[e]?ee?d( (taizz|taiz|ta izz))?$", None, "Al-Rasheed de Taiz"),
    (r"^nasi?r$", "dal", "Al-Nasir de Al-Dhale"),
    (r"^nasr$", "ade", "Al-Nasir de Al-Dhale"),   # o "Al-Nasr (Aden)" de 2019/20 é o "نصر الضالع" (YemSport)
    (r"^(urooba|oruba)( zabid)?$", None, "Al-Urooba de Zabid"),
    (r"^salam( (garfa|al garfa|al gharfa))?$", None, "Al-Salam de Al-Garfa"),
    (r"^naji?m sa?ba+$", None, "Najm Saba"),
    (r"^najm sba$", None, "Najm Saba"),
    (r"^fahman( (abyan|scc))?$", None, "Fahman"),
    (r"^ain$", None, "Al-Ain de Abyan"),
    (r"^intilaq$", None, "Al-Intilaq de Lahij"),
    (r"^fath$", None, "Al-Fath de Dhamar"),
    (r"^shibam$", None, "Al-Shibam"),
    (r"^jazaa$", None, "Al-Jazaa"),
]


def _sem_acento(s: str) -> str:
    return "".join(c for c in unicodedata.normalize("NFKD", s) if not unicodedata.combining(c))


def chave(nome: str) -> tuple[str, str]:
    """"Al-Sha'ab (Ibb)" -> ("shaab", "ibb"); "Wahda S" -> ("wahda", "san"); "Al-Sha'ab Hadramaut" -> ("shaab
    hadramaut", ""); "Ahly (S)" -> ("ahli", "san")."""
    s = _sem_acento(nome).lower().strip()
    s = s.replace("’", "'").replace("`", "'")
    cidade = ""
    m = re.search(r"\s*[(\[]([^)\]]*)[)\]]\s*$", s)
    if m:
        cidade, s = m.group(1).strip(), s[:m.start()]
    s = re.sub(r"\[\[[^|\]]*\|", "", s)
    s = s.replace("'", "").replace("’", "")
    s = re.sub(r"[\-/.,]", " ", s)
    s = re.sub(r"\s+", " ", s).strip()
    s = re.sub(r"\b(sc|fc|club|cc|s c|sports club|sporting club)$", "", s).strip()
    s = re.sub(r"^(al|a|el)\b\s*", "", s).strip()
    s = re.sub(r"\bahly\b", "ahli", s)
    s = re.sub(r"\bsha a?b\b|\bshaa?b\b", "shaab", s)
    cid = re.sub(r"[\-'.]", " ", cidade)
    cid = re.sub(r"\s+", " ", cid).strip()
    cod = CIDADE.get(cid, "")
    if not cod:   # a cidade numa letra colada ao nome ("Wahda S", "Sha'ab I", "Shaab H (M)", "Yarmuk R")
        m = re.fullmatch(r"(.+?) ([a-z]{1,2})", s)
        if m and m.group(2) in CIDADE and m.group(1) not in ("may",):
            s, cod = m.group(1), CIDADE[m.group(2)]
            if cid:   # "Shaab H (M)": a letra é do nome; vale a cidade entre parênteses
                cod = CIDADE.get(cid, cod)
    if s == "tadamun" and cod == "san":   # "Tadamun S" (2006): o S é de Shabwa (não há Al-Tadamun de Sanaa)
        cod = "sha"
    if s == "shaab h" or (s == "shaab" and cod == "hud" and cid == ""):   # "Sha'ab H" (2005 a 2009/10) é o de Hadramaut
        s, cod = "shaab", "had"
    return re.sub(r"\s+", " ", s), cod


def _sem_cidade(k: str, tp: str | None) -> str | None:
    """O clube das grafias sem a cidade que dependem da temporada."""
    if k == "ahli":
        if tp in ("1997/98", "1998/99", "2002", "2005", "2006", "2007", "2003/04"):
            return "Al-Ahli de Sanaa"
        return None
    if k in ("wahda", "wehda"):
        if tp in ("1997/98", "2002", "1994/95", "1996/97", "2021", "2023/24"):   # 2021 e 2023/24: o "Al Wahda SC" do ogol
            return "Al-Wahda de Sanaa"
        if tp in ("2008/09", "2019/20"):   # o ogol de 2019/20 ("Al-Wehda", a final) e a RSSSF de 2008/09
            return "Al-Wahda de Áden"
        return None
    if k == "shaab":
        return None
    if k == "tadamun" or k == "tadamon":
        if tp == "2019/20":   # o do grupo de Ibb da fase regional
            return "Al-Tadamun de Al-Qaida"
        if tp == "2006":   # "Tadamun" e "Tadamun S": o de Shabwa, o único Al-Tadamun da tabela
            return "Al-Tadamun de Shabwa"
        return None
    return None


def clube(nome: str, tp: str | None = None) -> str | None:
    """Nome de exibição da grafia `nome` na temporada `tp` ("1990/91", "2002")."""
    k, cod = chave(nome)
    if k in ("wahda", "wehda") and cod == "" and tp == "2019/20" and nome.strip() == "Al-Wehda":
        return "Al-Wahda de Áden"
    for rx, cid, c in REGRAS:
        if re.search(rx, k) and (cid is None or cid == cod):
            if cid is None and cod and re.fullmatch(r"ahli|w[ae]hda|shaab|shabab|tadam[ou]n|nasi?r|nasr", k):
                continue   # a regra sem cidade não vale para o nome que precisa dela
            return c
    if not cod:
        return _sem_cidade(k, tp)
    return None


if __name__ == "__main__":
    import sys
    sys.stdout.reconfigure(encoding="utf-8")
    for n in sys.argv[2:]:
        print(n, "->", chave(n), "->", clube(n, sys.argv[1]))
