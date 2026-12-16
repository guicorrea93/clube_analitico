"""Identidade dos clubes da liga tailandesa: cada grafia de cada fonte (RSSSF, ogol, Wikipédia) aponta para um clube.

Nome de exibição: o nome atual do clube (ou o último, se foi desfeito), na grafia da Wikipédia em inglês, sem o nome
do patrocinador (Prachuap, e não PT Prachuap); as siglas e apelidos da RSSSF (PAT, KTB, BBL, "University") vão para o
nome do clube.

Identidade (regra D-29 a: na mesma cidade, a troca de nome é o mesmo clube; a mudança de cidade do mesmo clube também;
a compra da vaga e a refundação geram outro clube; a fusão só continua um clube quando o novo fica com a história
dele). Do agente, pelos artigos dos clubes na Wikipédia em inglês (data/coleta/tha-1/wikipedia/clubes/, consulta de
16/12/2026):
- Uthai Thani = Royal Thai Air Force = Air Force Central = Air Force United ("founded 1937 as Royal Thai Air Force";
  renomeado e levado para Uthai Thani no fim de 2019);
- Buriram United = PEA (Provincial Electricity Authority, 1970) = Buriram PEA (levado de Ayutthaya para Buriram em 2010,
  renomeado em 2012);
- Samut Prakan City = Coke-Bangpra = Pattaya United (Pattaya em 2008, Samut Prakan em 2019);
- Super Power Samut Prakan = Osotspa = Osotspa M-150 Saraburi = Osotspa Samut Prakan (mudanças de cidade e de nome,
  1977-2017);
- Thailand Tobacco Monopoly = TTM Samut Sakhon = TTM Phichit = TTM Chiangmai (mudanças de cidade, 2009-2012);
- Port = Port Authority of Thailand = Thai Port = Singhtarua; Navy = Royal Thai Navy = Rajnavy Rayong = Siam Navy;
  TOT = Telephone Organization of Thailand = TOT-CAT; Army United = Royal Thai Army (até 2010); Police United = Royal
  Thai Police (o "Police" de 1996/97 a 2007); Bangkok Metropolitan Administration = Stock Exchange of Thailand (o
  artigo do RBAC: "SET F.C. played under the name Bangkok Metropolitan Administration F.C." de 1997 em diante);
  Bangkok United = Bangkok University (2009); BBCU = Chula-Sinthana = Chula United; Police Tero = BEC Tero Sasana = Tero Sasana = Singha Tero Sasana; Songkhla United = Wuachon United (2012);
  Chainat Hornbill = Chainat; Ratchaburi Mitr Phol = Ratchaburi; Customs United = Customs Department; Thai Honda =
  Thai Honda Ladkrabang; Nakhon Pathom United = Nakhon Pathom; PTT Rayong = PTT;
- Esan United = Sisaket FC (1999; levado para Ubon Ratchathani e renomeado em 2012) ≠ Sisaket United (o clube novo de
  Sisaket, 2014 em diante): "Si Sa Ket" é o primeiro até 2011 e o segundo depois (POR_ANO);
- separados: Krung Thai Bank ≠ BG Pathum United (o Bangkok Glass "took over the league position and assets of Krung
  Thai Bank" em 2009: compra da vaga); Bangkok Metropolitan Administration ≠ Rattana Bundit (o BMA "fell on hard times
  and were replaced by Rattana Bundit", "their newly formed club", em 2001; o artigo junta os dois e diz que o
  Rattana usa o mesmo escudo: a confirmar); Sinthana ≠ BBCU (na fusão de 2004 o Chula-Sinthana ficou com a
  história do Chula, fundado em 1976 como Bangtoey); Police United ≠ Police Tero (em 2017 o Police United foi desfeito e juntado ao BEC Tero, que
  continuou com a história dele); Khon Kaen (2005) ≠ Khon Kaen United (2014); Chiangmai FC (1999) ≠ Chiangmai United
  (2015); Rayong (2009) ≠ PTT Rayong; Saraburi (2015) é outro clube, não o Osotspa de Saraburi.
"""
from __future__ import annotations

import re
import unicodedata

# nome de exibição -> (cidade, província), a de hoje (ou a última)
CLUBES: dict[str, tuple[str, str]] = {
    "Army United": ("Bangkok", "Bangkok"),
    "Ayutthaya United": ("Ayutthaya", "Phra Nakhon Si Ayutthaya"),
    "Bangkok Bank": ("Bangkok", "Bangkok"),
    "Bangkok Bank of Commerce": ("Bangkok", "Bangkok"),
    "Bangkok Christian College": ("Bangkok", "Bangkok"),
    "Bangkok Metropolitan Administration": ("Bangkok", "Bangkok"),
    "Bangkok United": ("Pathum Thani", "Pathum Thani"),
    "BBCU": ("Bangkok", "Bangkok"),
    "BG Pathum United": ("Pathum Thani", "Pathum Thani"),
    "Buriram United": ("Buriram", "Buriram"),
    "Chainat Hornbill": ("Chai Nat", "Chai Nat"),
    "Chiangmai FC": ("Chiang Mai", "Chiang Mai"),
    "Chiangmai United": ("Chiang Mai", "Chiang Mai"),
    "Chiangrai United": ("Chiang Rai", "Chiang Rai"),
    "Chonburi": ("Chonburi", "Chonburi"),
    "Customs United": ("Bangkok", "Bangkok"),
    "Esan United": ("Ubon Ratchathani", "Ubon Ratchathani"),
    "Kanchanaburi Power": ("Kanchanaburi", "Kanchanaburi"),
    "Khon Kaen": ("Khon Kaen", "Khon Kaen"),
    "Khon Kaen United": ("Khon Kaen", "Khon Kaen"),
    "Krung Thai Bank": ("Bangkok", "Bangkok"),
    "Lampang": ("Lampang", "Lampang"),
    "Lamphun Warriors": ("Lamphun", "Lamphun"),
    "Muangthong United": ("Pak Kret", "Nonthaburi"),
    "Nakhon Pathom United": ("Nakhon Pathom", "Nakhon Pathom"),
    "Nakhon Ratchasima": ("Nakhon Ratchasima", "Nakhon Ratchasima"),
    "Navy": ("Sattahip", "Chonburi"),
    "Nongbua Pitchaya": ("Nong Bua Lamphu", "Nong Bua Lamphu"),
    "Police Tero": ("Bangkok", "Bangkok"),
    "Police United": ("Bangkok", "Bangkok"),
    "Port": ("Bangkok", "Bangkok"),
    "Prachuap": ("Prachuap Khiri Khan", "Prachuap Khiri Khan"),
    "PTT Rayong": ("Rayong", "Rayong"),
    "Rajpracha": ("Nonthaburi", "Nonthaburi"),
    "Rajvithi": ("Bangkok", "Bangkok"),
    "Ratchaburi Mitr Phol": ("Ratchaburi", "Ratchaburi"),
    "Rattana Bundit": ("Bangkok", "Bangkok"),
    "Rayong": ("Rayong", "Rayong"),
    "Samut Prakan City": ("Samut Prakan", "Samut Prakan"),
    "Samut Songkhram": ("Samut Songkhram", "Samut Songkhram"),
    "Saraburi": ("Saraburi", "Saraburi"),
    "Singha-Thamrongthai": ("Bangkok", "Bangkok"),
    "Sinthana": ("Bangkok", "Bangkok"),
    "Sisaket United": ("Sisaket", "Sisaket"),
    "Songkhla United": ("Songkhla", "Songkhla"),
    "Sriracha": ("Sriracha", "Chonburi"),
    "Sukhothai": ("Sukhothai", "Sukhothai"),
    "Super Power Samut Prakan": ("Samut Prakan", "Samut Prakan"),
    "Suphanburi": ("Suphan Buri", "Suphan Buri"),
    "Thai Farmers Bank": ("Bangkok", "Bangkok"),
    "Thai Honda": ("Bangkok", "Bangkok"),
    "Thailand Tobacco Monopoly": ("Bangkok", "Bangkok"),
    "TOT": ("Bangkok", "Bangkok"),
    "Trat": ("Trat", "Trat"),
    "Ubon UMT United": ("Ubon Ratchathani", "Ubon Ratchathani"),
    "Uthai Thani": ("Uthai Thani", "Uthai Thani"),
}

# cidade de cada época do clube que mudou de cidade (regra D-29 a): clube -> [(1º ano, último ano, cidade)], anos =
# ano em que a temporada começa; vai na observação da classificação
CIDADE_POR_ANO: dict[str, list[tuple[int, int, str]]] = {
    "Uthai Thani": [(1996, 2019, "Bangkok e Pathum Thani, como Royal Thai Air Force / Air Force"), (2020, 9999, "Uthai Thani")],
    "Buriram United": [(1996, 2007, "Bangkok, como PEA"), (2008, 2009, "Ayutthaya, como PEA"), (2010, 9999, "Buriram")],
    "Samut Prakan City": [(2008, 2018, "Pattaya, como Pattaya United"), (2019, 9999, "Samut Prakan")],
    "Thailand Tobacco Monopoly": [(1996, 2008, "Bangkok"), (2009, 2009, "Samut Sakhon"), (2010, 2011, "Phichit"),
                                  (2012, 2012, "Chiang Mai")],
    "Esan United": [(1999, 2011, "Sisaket, como Sisaket FC"), (2012, 9999, "Ubon Ratchathani")],
}

# (expressão sobre a chave da grafia, clube); a chave é sem acento, minúscula, sem pontuação
REGRAS: list[tuple[str, str]] = [
    (r"^(royal thai |thai )?air for[c]?e( central| united)?$|^air fore$|^rtaf$|^uthai thani( fc)?$", "Uthai Thani"),
    (r"^(royal thai )?army( united| fc)?( bangkok)?$", "Army United"),
    (r"^ayutthaya (united|fc)$", "Ayutthaya United"),
    (r"^bangkok bank( ltd)?$|^bbl$", "Bangkok Bank"),
    (r"^(bangkok bank of commerce|bangkok bk of commerce|bb of commerce|bbc)$", "Bangkok Bank of Commerce"),
    (r"^(bangkok christian college|bcc)$", "Bangkok Christian College"),
    (r"^(bangkok metro(politan)?( administration)?|bma|stock exchange( of thailand)?|set)$", "Bangkok Metropolitan Administration"),
    (r"^bangkok (united|university)( bangkok)?$|^university$", "Bangkok United"),
    (r"^(bbcu( fc)?|bb cu fc|big bang chula united|chula( united| sinthana)?( chula united)?)$", "BBCU"),
    (r"^(bangkok glass( pathum thani)?|bg pathum united)$", "BG Pathum United"),
    (r"^(buriram (pea|united)( buriram)?|pea|provincial electric(al|ity) authority)$", "Buriram United"),
    (r"^chainat( fc| hornbill)?$", "Chainat Hornbill"),
    (r"^chiangmai( fc)?$", "Chiangmai FC"),
    (r"^chiangmai united$", "Chiangmai United"),
    (r"^chiangrai united$", "Chiangrai United"),
    (r"^chonburi( fc)?( chonburi)?$", "Chonburi"),
    (r"^customs( department| united)?$", "Customs United"),
    (r"^(esan united|sisaket fc)$", "Esan United"),
    (r"^sisaket united$", "Sisaket United"),
    (r"^kanchanaburi (power|fc)$", "Kanchanaburi Power"),
    (r"^khon ?kaen( fc)?$", "Khon Kaen"),
    (r"^khon kaen united$", "Khon Kaen United"),
    (r"^(krung thai( bank)?|ktb)$", "Krung Thai Bank"),
    (r"^lampang( fc)?$", "Lampang"),
    (r"^lamphun warriors?$", "Lamphun Warriors"),
    (r"^muang ?thong( united)?( nonthaburi)?$", "Muangthong United"),
    (r"^nakhon pathom( united)?$", "Nakhon Pathom United"),
    (r"^nakhon ratchasima$", "Nakhon Ratchasima"),
    (r"^((royal thai )?navy( fc)?|rajnav[iy]( rayong)?( rayong)?|siam navy)$", "Navy"),
    (r"^nongbua pitchaya$", "Nongbua Pitchaya"),
    (r"^((singha ?)?(bec )?tero( sasana| sesana)?( bangkok)?|bec|police tero( fc)?)$", "Police Tero"),
    (r"^(police( united)?( pathum thani)?|royal thai police)$", "Police United"),
    (r"^(port( authority)?( of thailand)?( fc)?( bangkok)?|pat|thai port( fc)?( bangkok)?|singhtarua( football club)?)$", "Port"),
    (r"^(pt )?prachuap( fc)?$", "Prachuap"),
    (r"^ptt( rayong)?( rayong)?$", "PTT Rayong"),
    (r"^(ucom )?raj ?pracha$", "Rajpracha"),
    (r"^raj ?vithi( agfatech| fc)?$", "Rajvithi"),
    (r"^ratchaburi( mitr phol)?$", "Ratchaburi Mitr Phol"),
    (r"^rat?tana bundi[rt]( bangkok)?$", "Rattana Bundit"),
    (r"^rayong( fc)?$", "Rayong"),
    (r"^(coke bangpra( chonburi)?|pattaya united( chonburi)?|samut prakan city)$", "Samut Prakan City"),
    (r"^samut songkhram( samut songkhram)?$", "Samut Songkhram"),
    (r"^saraburi$", "Saraburi"),
    (r"^singha thamrongthai$", "Singha-Thamrongthai"),
    (r"^sinthana( fc)?$", "Sinthana"),
    (r"^(songkhla united|wuachon united( songkhla)?)$", "Songkhla United"),
    (r"^sriracha( fc)?$", "Sriracha"),
    (r"^sukhothai( fc)?$", "Sukhothai"),
    (r"^(osot?s?a?pa( fc| m 150)?( saraburi){0,2}|osostpa|osotspa samut prakan|super power samut prakan|samut prakan)$",
     "Super Power Samut Prakan"),
    (r"^suphanburi( fc)?( suphanburi)?$", "Suphanburi"),
    (r"^(thai farmers bank|tfb)$", "Thai Farmers Bank"),
    (r"^(thai ?honda( fc| ladkrabang)?|honda)$", "Thai Honda"),
    (r"^(thailand tobacco monopoly|tobacco( monopoly)?|monopoly tobacco|ttm( samut sakhon| phichit| chiang ?mai| chaingmai)?( phichit| chiang mai)?)$", "Thailand Tobacco Monopoly"),
    (r"^(tot( cat| s c)?( bangkok)?|telephone org(anisation|anization)?( of thailand)?)$", "TOT"),
    (r"^trat( fc)?$", "Trat"),
    (r"^ubon umt( united)?$", "Ubon UMT United"),
]

# grafia -> (clube até o ano, clube depois); ano = ano em que a temporada começa
POR_ANO: dict[str, tuple[int, str, str]] = {
    "si sa ket": (2011, "Esan United", "Sisaket United"),   # RSSSF: o Sisaket FC até 2011, o United depois
    "sisaket": (2011, "Esan United", "Sisaket United"),     # Wikipédia (2010 e 2013 a 2017)
}


def chave(nome: str) -> str:
    s = unicodedata.normalize("NFKD", nome).encode("ascii", "ignore").decode().lower().strip()
    s = re.sub(r"[-().'/,]", " ", s)
    s = re.sub(r"\s+", " ", s).strip()
    s = re.sub(r"\butd\b", "united", s)
    s = re.sub(r"\bbkk\b", "bangkok", s)
    s = re.sub(r"\buniv\b", "university", s)
    s = re.sub(r"^n pathom$", "nakhon pathom", s)
    s = re.sub(r"^s songkhram$", "samut songkhram", s)
    s = re.sub(r"^(scg|insee) ", "", s)            # patrocinador na frente ("SCG Muangthong United", "INSEE Police")
    s = re.sub(r" (mazda|muangthai)$", "", s)       # patrocinador atrás ("Nakhon Ratchasima Mazda", "Sisaket Muangthai")
    return s


def clube(nome: str, tp: str | None = None) -> str | None:
    """Nome de exibição da grafia `nome` na temporada `tp` ("1996/97", "2016"; sem `tp`: o clube de hoje)."""
    k = chave(nome)
    k2 = re.sub(r" (fc|si sa ket)$", "", k) if k.startswith(("si sa ket", "sisaket")) and "united" not in k else k
    if k2 in POR_ANO:
        ate, antes, depois = POR_ANO[k2]
        return antes if tp is not None and int(tp[:4]) <= ate else depois
    return next((c for rx, c in REGRAS if re.search(rx, k)), None)


def cidade_da_epoca(c: str, tp: str) -> str:
    """"jogava em X" para o clube que mudou de cidade, na temporada (CIDADE_POR_ANO; regra D-29 a)."""
    ano = int(tp[:4])
    return next((f"jogava em {cid}" for a, b, cid in CIDADE_POR_ANO.get(c, []) if a <= ano <= b), "")
