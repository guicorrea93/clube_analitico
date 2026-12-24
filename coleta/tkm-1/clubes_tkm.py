"""Identidade dos clubes da liga do Turcomenistão (Ýokary Liga): cada grafia de cada fonte (RSSSF, ogol, Wikipédia, lista
de campeões) aponta para um clube.

Nome de exibição: o nome do clube na grafia turcomena, com os diacríticos da Wikipédia e da RSSSF de 2006 em diante
(Köpetdag, Nebitçi, Şagadam, Aşgabat, Daşoguz) e sem o "FK"/"FC" (menos no FK Aşgabat, em que o nome é o da cidade), com
a cidade quando o nome sozinho é genérico ou já existe em outro país (Turan Daşoguz: há o Turan Tovuz do Azerbaijão;
Energetik Mary: há os Energetik de Mingəçevir e de Əli-Bayramlı), no padrão dos vizinhos ex-soviéticos (aze-1, uzb-1:
"Energetik Mingəçevir", "Neftchi Fergana"). As grafias mudam de fonte para fonte: a RSSSF usa a transliteração russa
até 2005 (Kopet-Dag Ashkhabad, Nebitchi Nebit-Dag, Shagadam Krasnovodsk, Jeykhun Charjou) e a turcomena depois (Köpetdag,
Nebitçi, Şagadam, com a cidade entre parênteses: "Nebitçi (Balkanabat)"); o ogol escreve sem diacríticos ("FK Sagadam",
"Nebitci FT", "Kopetdag FC"). A chave tira os diacríticos, a cidade entre parênteses e o "FK"/"FC"/"FT".

Identidade (regra D-29 a: troca de nome na mesma cidade é o mesmo clube; a compra ou a transferência da vaga e a
refundação geram outro clube; a fusão só continua um clube quando o novo fica com a história dele). Do agente, pelos
artigos dos clubes na Wikipédia em inglês (data/coleta/tkm-1/wikipedia/clubes/, consulta de 23/12/2026), pelas notas das
páginas da RSSSF ("Name changes before or during season", "renamed", "reverted to their former name"), pelo código do
clube no ogol e pelas tabelas dos artigos das temporadas (o artigo ligado a cada linha, casado com a tabela da RSSSF
pelos números):
- troca de nome, o mesmo clube:
  - Nebitçi = Nebitchi Nebit-Dag = Nebitçi Balkanabat (a cidade de Nebit-Dag passou a se chamar Balkanabat em 2000) =
    FC Balkan (de maio de 2010 a setembro de 2018: "In May 2010 the club changed its name to Balkan Balkanabat ... From
    September 2018 it again received the name Nebitchi") = Nebitçi de novo; o ogol tem o mesmo código (31452) para os
    dois nomes, e a lista de campeões da RSSSF conta um título só ("Balkan Balkanabat (includes Nebitçi Balkanabat)");
  - Köpetdag = Kopetdag Ashabad = Kopet-Dag Ashkhabad (o clube de 1947 das divisões soviéticas; desistiu em 2008 e voltou
    em 2016, "Köpetdag (Aşgabat) [P]");
  - Ahal = Akhal Akdashayak (1992; "disbanded" em 1993) = Akhal Ak-Dashayak (de volta em 1998/99) = Ahal Annau (2004 e
    2005) = Ahal (Ahalskaya oblast, Änew): o artigo "FC Ahal" conta a mesma história ("played in the top division of
    Turkmenistan in 1992, winning bronze ... the following year the team was disbanded. The returning season was 1998–99");
  - Merw = Merv Mary = FK Merv = FK Merw (o artigo "Merw Mary": "1990-until now – Merw Mary");
  - Turan Daşoguz = Zarya-MALS Dashkovuz (1992) = Dashkovuz Tashauz (1993) = Turan Tashauz/Dashhowuz (1994 a 2009) = FK
    Daşoguz (2010 a 2015: "Turan (Daşoguz) were renamed FK Daşoguz during the season") = Turan (2016 e 2017: "FK Daşoguz
    reverted to their former name Turan"); as notas da RSSSF de 1993, 1994, 2010 e 2016 e o artigo "FC Daşoguz";
  - Lebap = Lebap Chardzhou = Exkavatorshchik-Lebap (1996) = Jeykhun Charjou/Türkmenabat (de 1997/98 a 2001: "Lebap
    Charjou changed name to Jeykhun Charjou during the winter break") = Garagum Türkmenabat (2002 a 2004: "Jeykhun renamed
    Garagum"; desistiu em 2004) = Lebap (2008) = Bagtyýarlyk (de julho de 2008 a 2009) = Lebap (2010 a 2012:
    "Bagtyýarlyk reverted to their former name Lebap") = Bagtyýarlyk-Lebap (2013 e 2014); o artigo "FC Lebap" conta a
    linha inteira ("has taken part in the championship of Turkmenistan since 1992 ... From 1996 the club added
    Eskavatorshik to their name ... Jeyhun ... Since 2002, the club has been called Garagum ... did not participate in the
    championship of Turkmenistan until 2008 ... Bagtyyarlyk-Lebap"); ≠ Jeýhun Seýdi (1992, o clube de Seýdi);
  - Şagadam = Shagadam Krasnovodsk/Turkmenbashi (na 2ª divisão em 1993; na 1ª de 1994 em diante); o Khazar de 1992 e
    1993 é outro clube (separados, abaixo);
  - Balkan Nebit-Dag = Arlan Nebit-Dag (1992) = Shazada Nebit-Dag (1992 até 1/7/1993) = Balkan Nebit-Dag (de 1/7/1993 a
    1998; na 1ª divisão em 1992, 1993 e 1997/98, o "Balkan" da fase preliminar): decisão do Guilherme de 24/12/2026, pela
    "История футбольных клубов" (lena-dvorkina.narod.ru, Turkmen.html, cópia do Archive de 2016), que traz o bloco
    «Балкан» (Небит-Даг) 1992-1998 com os nomes «Арлан» (1992), «Шазада» (1992 até 01/07/1993) e «Балкан» (01/07/1993 a
    1998), e pela RSSSF de 1993 ("Arlan Nebit-Dag to Shazada Nebit-Dag to Balkan Nebit-Dag"); o "disappeared" da RSSSF
    de 1994 é a saída da 1ª divisão, e não o fim do clube; fica o último nome; não é o Nebitçi/FC Balkan, que a mesma
    fonte põe à parte (o bloco «Балкан» (Балканабад), o ex-Nebitchi);
  - Büzmeýin = Sport Byuzmeyin (1992) = Byuzmeyin (1993: "Sport Byuzmeyin to Byuzmeyin") = Bezmeyin/Bezmein (de 1995 a
    1997/98);
  - Nisa = Nissa Ashabad (1994, "apparently newly formed"; o artigo: "founded 1994") = Nisa-Çandybil (2006);
  - HTTU = ITTU Aşgabat (2004; "ITTU stands for International Turkish-Turkmen University") = HTTU Aşgabat ("Halkara
    Türkmen Türk Uniwersitedi") = Ýedigen (2016: "HTTU (Aşgabat) were renamed Ýedigen"; o artigo "FC HTTU", fundado em
    2003); fica o nome HTTU, o dos quatro títulos na lista de campeões da RSSSF e da Wikipédia;
  - Asudalyk = Galkan Ashgabat (2000 a 2002: "Galkan renamed Asudalyk; they represent the police");
  - Pagtaçy Çärjew = Khlopkovik/Hlopkovik Chardzhou (1994) = Pakhtachi Charjou (1996, "Pagatchi" na lista da 1ª rodada):
    "hlopkovik" (russo) e "pagtaçy" (turcomeno) são a mesma palavra ("cotonicultor"), na mesma cidade; confirmado em
    24/12/2026 pela "История футбольных клубов" (lena-dvorkina.narod.ru, Turkmen.html, cópia do Archive de 2016): um
    clube só, «Пахтачи» (Чарджоу) 1993-1996, com o nome «Хлопковик» em 1993 e 1994 e «Пахтачи» em 1996;
  - Babadaýhan = Gaiya Babadayhan (1993, na 2ª divisão; 1994: "Gaiya Babadayhan to Babadayhan");
  - Energetik Mary = Energetik (Mary) da RSSSF (2015 a 2024; o artigo "FC Energetik Mary": fundado em 2010 como Kuwwat,
    Mary GES em 2014, Energetik em 2015; as tabelas da Wikipédia de 2015 a 2018 ligam ao redirecionamento "FC Energetik
    Türkmenbaşy", que é o mesmo artigo: o clube fica na vila de Türkmenbaşy, na província de Mary).
- separados:
  - Dagdan ≠ Köpetdag ("Dagdan is in fact Kopet-Dag's B-team", 1997/98; jogou a 1ª divisão de 1997/98 a 2000) ≠
    Köpetdag-2 (o outro time do Köpetdag na fase preliminar de 1997/98, que tinha também o Dagdan);
  - Khazar Türkmenbaşy (Khazar Krasnovodsk em 1992, Khazar Turkmenbashi em 1993) ≠ Şagadam: decisão do Guilherme de
    24/12/2026. A RSSSF de 1993 (turkm93) tem no mesmo ano o "Khazar Turkmenbashi", 7º da 1ª divisão, e o "Shagadam
    Turkmenbashi", 7º da 2ª, com as trocas de nome separadas ("Khazar Krasnovodsk to Khazar Turkmenbashi" e "Shagadam
    Krasnovodsk to Shagadam Turkmenbashi"), e diz para 1994 que "Balkan, Khazar, Kolkozchi and TSHT disappeared, and
    were replaced by ... Shagadam Turkmenbashi (7th in the 1st division)"; a "История футбольных клубов" (Turkmen.html,
    cópia do Archive de 2016) traz dois clubes, o «Хазар» (Красноводск/Туркменбашы) de 1992 e 1993 e o «Шагадам»
    (Туркменбашы), com "1993 — ФК «Шагадам» впервые выступил в чемпионате". Dois times no mesmo ano não são troca de
    nome: o Shagadam ficou com a vaga, e não com o clube. Contra: as Wikipédias en ("Şagadam FK": "In 1992, until June,
    they were playing under the name Neftyanik and then – Hazar. In August 1993 the club was renamed Şagadam") e ru
    põem o Hazar na história do Şagadam, sem explicar os dois times de 1993; a nota vai na classificação dos dois
    (explicacoes.NOTA_CLUBE);
  - Balkan Nebit-Dag ≠ Nebitçi/FC Balkan;
  - Altyn Asyr (fundado em 2008), FK Aşgabat (2006), Talyp Sporty (2007), Gara Altyn (2008; em 2011 "was called Balkan in
    the first round"), Hazyna (2015, extinto em 2016) e Arkadag (fundado em 2023: "Arkadag are a newly founded club from
    the new city of Arkadag") são clubes novos, sem ligação com os antigos;
  - Jeýhun Seýdi (1992) ≠ Lebap; Ýalkym Gazojak (fase preliminar de 1997/98) ≠ Gazçy Gazojak (2003 a 2005), sem fonte que
    ligue os dois.
"""
from __future__ import annotations

import re
import unicodedata

# nome de exibição -> (cidade, província, país)
CLUBES: dict[str, tuple[str, str, str]] = {
    "Ahal": ("Änew", "Ahal", "TKM"),
    "Altyn Asyr": ("Aşgabat", "Aşgabat", "TKM"),
    "Arkadag": ("Arkadag", "Ahal", "TKM"),
    "Arkaç Gyzylarbat": ("Gyzylarbat", "Balkan", "TKM"),
    "Asudalyk": ("Aşgabat", "Aşgabat", "TKM"),
    "Babadaýhan": ("Babadaýhan", "Ahal", "TKM"),
    "Balkan Nebit-Dag": ("Balkanabat", "Balkan", "TKM"),
    "Bereket Tejen": ("Tejen", "Ahal", "TKM"),
    "Büzmeýin": ("Büzmeýin", "Aşgabat", "TKM"),
    "Dagdan": ("Aşgabat", "Aşgabat", "TKM"),
    "Energetik Mary": ("Türkmenbaşy (Mary)", "Mary", "TKM"),
    "FK Aşgabat": ("Aşgabat", "Aşgabat", "TKM"),
    "Gara Altyn": ("Balkanabat", "Balkan", "TKM"),
    "Gazçy Gazojak": ("Gazojak", "Lebap", "TKM"),
    "HTTU": ("Aşgabat", "Aşgabat", "TKM"),
    "Hazyna": ("Aşgabat", "Aşgabat", "TKM"),
    "Jeýhun Seýdi": ("Seýdi", "Lebap", "TKM"),
    "Khazar Türkmenbaşy": ("Türkmenbaşy", "Balkan", "TKM"),
    "Kolhozçy Türkmengala": ("Türkmengala", "Mary", "TKM"),
    "Köpetdag": ("Aşgabat", "Aşgabat", "TKM"),
    "Köpetdag-2": ("Aşgabat", "Aşgabat", "TKM"),
    "Lebap": ("Türkmenabat", "Lebap", "TKM"),
    "Merw": ("Mary", "Mary", "TKM"),
    "Nebitçi": ("Balkanabat", "Balkan", "TKM"),
    "Nisa": ("Aşgabat", "Aşgabat", "TKM"),
    "Pagtaçy Çärjew": ("Türkmenabat", "Lebap", "TKM"),
    "SMM+ Garatamak": ("Garatamak", "Ahal", "TKM"),
    "Şagadam": ("Türkmenbaşy", "Balkan", "TKM"),
    "TSHT Aşgabat": ("Aşgabat", "Aşgabat", "TKM"),
    "Talyp Sporty": ("Aşgabat", "Aşgabat", "TKM"),
    "Turan Daşoguz": ("Daşoguz", "Daşoguz", "TKM"),
    "Umyt Baýramaly": ("Baýramaly", "Mary", "TKM"),
    "Ýalkym Gazojak": ("Gazojak", "Lebap", "TKM"),
}

CIDADES = r"(?: (?:ashabad|ashkhabad|ashgabat|asgabat|nebit dag|nebitdag|balkanabat|mary|mari|marv|krasnovodsk|" \
          r"krasnowodsk|turkmenbashi|turkmenbashy|turkmenbasy|tashauz|dashhowuz|dashowuz|dasoguz|dashaguz|chardzhou|" \
          r"charjou|carjew|turkmenabat|turkmenebat|anew|annau|ahalskaya oblast|ahalskiy velayat|arkadag))?"

# chave normalizada (sem diacrítico, minúscula, sem a cidade entre parênteses e sem "FK"/"FC"/"FT"; ., -, /, ' viram
# espaço) -> clube; as que dependem da temporada ficam em _pela_temporada
REGRAS: list[tuple[str, str]] = [
    (rf"^(kopet ?dag|kopetdag|kop){CIDADES}$", "Köpetdag"),
    (rf"^kopet ?dag 2{CIDADES}$", "Köpetdag-2"),
    (rf"^dagda[nm]{CIDADES}$", "Dagdan"),
    (rf"^(nebitchi|nebitci|neb){CIDADES}$", "Nebitçi"),
    (r"^balkan balkanabat$", "Nebitçi"),
    (rf"^(arlan|shazada){CIDADES}$", "Balkan Nebit-Dag"),
    (rf"^(akhal|ahal)(?: (?:akdashayak|ak dashayak|akdasayak|ak dasayak))?{CIDADES}$", "Ahal"),
    (rf"^(merv|merw|mer){CIDADES}$", "Merw"),
    (r"^(sport )?(byuzmeyin|bezmeyin|bezmein|buzmeyin|byuzmein|buz)$", "Büzmeýin"),
    (rf"^(khazar|hazar|kha){CIDADES}$", "Khazar Türkmenbaşy"),   # 1992 e 1993 (decisão de 24/12/2026)
    (rf"^(shagadam|sagadam){CIDADES}$", "Şagadam"),
    (r"^(zarya mals dashkovuz|zarya mals dasoguz|zar|dashkovuz|dashkovuz tashauz|das)$", "Turan Daşoguz"),
    (rf"^(turan|tur){CIDADES}$", "Turan Daşoguz"),
    (r"^dasoguz$", "Turan Daşoguz"),
    (rf"^(lebap|lebal|leb){CIDADES}$", "Lebap"),
    (rf"^(exkavatorshchik|ekskawatorcy|eskavatorshik)( lebap)?{CIDADES}$", "Lebap"),
    (rf"^(jeykhun|jeyhun|dzheihun|jey){CIDADES}$", "Lebap"),
    (rf"^garagum{CIDADES}$", "Lebap"),
    (rf"^bagtyyarlyk( lebap)?{CIDADES}$", "Lebap"),
    (r"^(dzheik?h?un|jeyhun) (seidi|seydi)$|^dzh$", "Jeýhun Seýdi"),
    (rf"^(nisa|nissa|nis)( candybil)?{CIDADES}$", "Nisa"),
    (rf"^(tsht|tsh){CIDADES}$", "TSHT Aşgabat"),
    (r"^(kolkhozchi|kolkozchi|kolhozcy|kol)( turkmen kala| turkmengala)?$", "Kolhozçy Türkmengala"),
    (r"^(bereket|ber)( tedzhen| tejen)?$", "Bereket Tejen"),
    (r"^(arkach|arkac|ark)( kizyl arvat| gyzylarbat)?$", "Arkaç Gyzylarbat"),
    (r"^(umid|umyt|umb)( bairam ali| bayramaly)?$", "Umyt Baýramaly"),
    (r"^(gaiya )?(babadayhan|bab)( babadayhansky etrap)?$", "Babadaýhan"),
    (rf"^(hlopkovik|khlopkovik|pakhtachi|pagatchi|hlo){CIDADES}$", "Pagtaçy Çärjew"),
    (rf"^(galkan|asudalyk){CIDADES}$", "Asudalyk"),
    (r"^smm\+? ?(plus )?(karatamak|karadamak|garatamak)$", "SMM+ Garatamak"),
    (r"^(gazchi|gazcy) (gaz achak|gaz acak|gazojak)$|^gazcy$|^gazchi$", "Gazçy Gazojak"),
    (rf"^(httu|ittu|yedigen){CIDADES}$", "HTTU"),
    (rf"^(asgabat|ashgabat){CIDADES}$", "FK Aşgabat"),
    (rf"^talyp sporty{CIDADES}$", "Talyp Sporty"),
    (rf"^altyn asyr{CIDADES}$", "Altyn Asyr"),
    (rf"^gara altyn{CIDADES}$", "Gara Altyn"),
    (r"^energetik( mary| turkmenbasy)?$", "Energetik Mary"),
    (rf"^hazyna{CIDADES}$", "Hazyna"),
    (rf"^arkadag{CIDADES}$", "Arkadag"),
    (r"^yalkym( gazachak| gazojak)?$", "Ýalkym Gazojak"),
]


def chave(nome: str) -> str:
    s = unicodedata.normalize("NFKD", nome).encode("ascii", "ignore").decode().lower().strip()
    s = re.sub(r"\s*\([^)]*\)\s*", " ", s)   # a cidade entre parênteses ("Nebitçi (Balkanabat)")
    s = re.sub(r"[.\-/,'`]", " ", s)
    s = re.sub(r"\s+", " ", s).strip()
    s = re.sub(r"^(fk|fc|ft|sk)\s+", "", s)
    s = re.sub(r"\s+(fk|fc|ft|sk)$", "", s)
    return s


def _pela_temporada(k: str, tp: str | None) -> str | None:
    tp = tp or ""
    if k in ("balkan nebit dag", "balkan nebitdag"):   # Nebit-Dag é o nome da cidade até 2000: só o ex-Arlan
        return "Balkan Nebit-Dag"
    if k in ("balkan", "bal", "balkan balkanabat"):
        # 1993 e 1997/98 (o "Balkan" da fase preliminar): o Balkan Nebit-Dag, ex-Arlan e Shazada (decisão de 24/12/2026);
        # de 2010 a 2018 o Nebitçi (FC Balkan; em 2011, o "Balkan" da 1ª rodada era o Gara Altyn, mas a RSSSF de 2011 só
        # tem a tabela)
        return "Balkan Nebit-Dag" if tp in ("1993", "1997/98") else "Nebitçi"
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
