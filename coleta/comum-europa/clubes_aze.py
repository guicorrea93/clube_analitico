"""Cadastro dos clubes azerbaijanos (aze-1).

Chave: o nome de exibição no painel, o nome azerbaijano de uso sem a sigla (FK, PFK, İK, PİK) quando ela não faz parte do
nome ("Neftçi Bakı", "Qarabağ", "Kəpəz"; mas "FK Bakı"). Os nomes da época (İnter Bakı, Keşla, Dinamo Bakı, AZAL,
Olimpik-Şüvəlan, Ganja...) ficam em nomes_fonte e nas entradas "epoca:" do importador.

Identidade (Guilherme, 16/12/2026, identidade 1): um clube por artigo da Wikipédia (em inglês), depois de seguir os
redirecionamentos (consulta de 16/12/2026):
  - Şamaxı = Xəzər Universiteti, İnter Bakı e Keşla (o artigo "Shamakhi FK");
  - FK Bakı = Dinamo Bakı, Dinamo-Bakılı e a Academia de Polícia ("FC Baku", dissolvido em 2018);
  - Kəpəz com o FK Gəncə (os links "FK Ganja" redirecionam ao Kəpəz); Şüvəlan = Olimpik e AZAL; İmişli = MKT-Araz;
    Araz-Naxçıvan com o Araz de 2000/01; Standard Sumqayıt = Standard Bakı; ABN Bərdə = Pambıqçı Bərdə; Şahdağ Qusar =
    Neftəqaz e Şahdağ-Samur;
  - separados: Xəzər Sumqayıt (até 2003/04) e Sumqayıt (desde 2011); Lokomotiv İmişli e İmişli; Şirvan Şamaxı (1992) e
    Şamaxı;
  - a seleção sub-18 do Azerbaijão jogou a liga em 1996/97 e 1997/98 ("Azerbaijan U-18").

Nas fontes sem link: OGOL (código do ogol -> chave) e PADROES (nome normalizado -> chave; a RSSSF usa transliterações
russas nos primeiros anos e o alfabeto azerbaijano nos últimos).
"""
from __future__ import annotations

import re
import unicodedata

CLUBES: dict[str, list] = {
    "ABN Bərdə": ["Barda", "AZE"],
    "ANS Pivani Bakı": ["Baku", "AZE"],
    "Adliyyə Bakı": ["Baku", "AZE"],
    "Araz-Naxçıvan": ["Nakhchivan", "AZE"],
    "Avtomobilçi Yevlax": ["Yevlakh", "AZE"],
    "Azerbaijan U-18": ["Baku", "AZE"],
    "Azəri Bakı": ["Baku", "AZE"],
    "Azneftyağ Bakı": ["Baku", "AZE"],
    "Bakılı Bakı": ["Baku", "AZE"],
    "Boz Qurd Samux": ["Samukh", "AZE"],
    "Çıraqqala Siyəzən": ["Siyazan", "AZE"],
    "Daşqın Zaqatala": ["Zaqatala", "AZE"],
    "Energetik Mingəçevir": ["Mingachevir", "AZE"],
    "Energetik Əli-Bayramlı": ["Shirvan", "AZE"],
    "Avey Ağstafa": ["Aghstafa", "AZE"],
    "FK Bakı": ["Baku", "AZE"],
    "Fərid Bakı": ["Baku", "AZE"],
    "Gənclərbirliyi Sumqayıt": ["Sumgait", "AZE"],
    "Göyəzən Qazax": ["Qazax", "AZE"],
    "İmişli": ["Imishli", "AZE"],
    "İnşaatçı Bakı": ["Baku", "AZE"],
    "İnşaatçı Sabirabad": ["Sabirabad", "AZE"],
    "Karat Bakı": ["Baku", "AZE"],
    "Karvan Yevlax": ["Yevlakh", "AZE"],
    "Kəpəz": ["Ganja", "AZE"],
    "Kürmük Qax": ["Qakh", "AZE"],
    "Lokomotiv İmişli": ["Imishli", "AZE"],
    "MOİK Bakı": ["Baku", "AZE"],
    "Muğan Salyan": ["Salyan", "AZE"],
    "Neftçi Bakı": ["Baku", "AZE"],
    "Neftqaz Bakı": ["Baku", "AZE"],
    "Pambıqçı Neftçala": ["Neftchala", "AZE"],
    "Plastik Salyan": ["Salyan", "AZE"],
    "Qarabağ": ["Aghdam", "AZE"],
    "Qəbələ": ["Gabala", "AZE"],
    "Rəvan Bakı": ["Baku", "AZE"],
    "Sabah Bakı": ["Baku", "AZE"],
    "Səbail": ["Baku", "AZE"],
    "Simurq Zaqatala": ["Zaqatala", "AZE"],
    "Standard Sumqayıt": ["Sumgait", "AZE"],
    "Sumqayıt": ["Sumgait", "AZE"],
    "Şahdağ Qusar": ["Qusar", "AZE"],
    "Şamaxı": ["Shamakhi", "AZE"],
    "Şəfa Bakı": ["Baku", "AZE"],
    "Şəmkir": ["Shamkir", "AZE"],
    "Şirvan Kürdəmir": ["Kurdamir", "AZE"],
    "Şirvan Şamaxı": ["Shamakhi", "AZE"],
    "Şüvəlan": ["Baku", "AZE"],
    "Turan Tovuz": ["Tovuz", "AZE"],
    "Ümid Cəlilabad": ["Jalilabad", "AZE"],
    "Viləş Masallı": ["Masally", "AZE"],
    "Xəzər Lənkəran": ["Lankaran", "AZE"],
    "Xəzər Sumqayıt": ["Sumgait", "AZE"],
    "Xəzri Buzovna": ["Baku", "AZE"],
    "Zirə": ["Baku", "AZE"],
}

# alvo do link da Wikipédia (como está nas tabelas das temporadas) -> chave
LINKS = {
    "ABN Bärdä": "ABN Bərdə", "ANS Pivani Bakı FK": "ANS Pivani Bakı", "Adliyya Baku": "Adliyyə Bakı",
    "Araz Nahchivan": "Araz-Naxçıvan", "Araz PFK": "Araz-Naxçıvan", "Araz-Naxçıvan PFK": "Araz-Naxçıvan",
    "Avtomobilçi Yevlax FK": "Avtomobilçi Yevlax", "Azerbaijan national under-18 football team": "Azerbaijan U-18",
    "Azeri Baku FK": "Azəri Bakı", "Azneftyağ Baku FK": "Azneftyağ Bakı", "Bakili Baku": "Bakılı Bakı",
    "Bakılı PFK": "Bakılı Bakı", "Boz Qurd Samukh FK": "Boz Qurd Samux", "Energetik FC": "Energetik Mingəçevir",
    "Energetik Əli-Bayramlı FK": "Energetik Əli-Bayramlı",
    "Baku FC": "FK Bakı", "Dinamo Bakili Baki": "FK Bakı", "Dinamo Bakili Baku": "FK Bakı", "Dinamo Baku": "FK Bakı",
    "FC Baku": "FK Bakı", "FK Baku": "FK Bakı",
    "FK Avei Agstafa": "Avey Ağstafa", "FK Daşqın Zaqatala": "Daşqın Zaqatala", "FK Fərid Baku": "Fərid Bakı",
    "FK Gänclärbirliyi Sumqayit": "Gənclərbirliyi Sumqayıt", "FK Khazar Sumgayit": "Xəzər Sumqayıt",
    "FK Neftqaz Bakı": "Neftqaz Bakı", "FK Pambiqci Neftcala": "Pambıqçı Neftçala",
    "FK Standard Sumgayit": "Standard Sumqayıt", "Standard Baku": "Standard Sumqayıt",
    "FK Masallı": "Viləş Masallı", "FK Viləş Masallı": "Viləş Masallı", "FK Göyazan Qazax": "Göyəzən Qazax",
    "FK MKT Araz": "İmişli", "Imishli FK": "İmişli",
    "FK Ganja": "Kəpəz", "FK Gäncä": "Kəpəz", "Kapaz PFK": "Kəpəz",
    "Karat Baki": "Karat Bakı", "FK Karvan": "Karvan Yevlax", "Karvan FK": "Karvan Yevlax",
    "FK Khazar Lankaran": "Xəzər Lənkəran", "FK Khazar Lenkoran": "Xəzər Lənkəran", "Khazar Lankaran FK": "Xəzər Lənkəran",
    "Khazri Buzovna": "Xəzri Buzovna", "Kürmük Qakh FK": "Kürmük Qax", "Lokomotiv Imisli": "Lokomotiv İmişli",
    "MOIK Baku": "MOİK Bakı", "FK Mughan": "Muğan Salyan",
    "Neftchi Baku PFK": "Neftçi Bakı", "Neftçi PFK": "Neftçi Bakı", "PFC Neftchi Baku": "Neftçi Bakı",
    "Plastik Salyan FK": "Plastik Salyan", "Gabala FK": "Qəbələ", "Gabala SC": "Qəbələ",
    "FK Karabakh": "Qarabağ", "Qarabağ FK": "Qarabağ", "Ravan Baku FK": "Rəvan Bakı", "Ravan Baku": "Rəvan Bakı",
    "Sabah FC (Azerbaijan)": "Sabah Bakı", "Sabah FK": "Sabah Bakı", "Sabah FK (Azerbaijan)": "Sabah Bakı",
    "Sabail FK": "Səbail", "Səbail FK": "Səbail", "Shafa Baku": "Şəfa Bakı",
    "FC Sahdag Qusar": "Şahdağ Qusar", "FK Shahdag-Samur Qusar": "Şahdağ Qusar", "Shahdag Qusar FK": "Şahdağ Qusar",
    "FC Inter Baku": "Şamaxı", "Hazar Universiteti Baki": "Şamaxı", "Inter Baku PIK": "Şamaxı", "Inter Baku": "Şamaxı",
    "Keşla FK": "Şamaxı", "Khazar Universiteti Baku": "Şamaxı", "Shamakhi FK": "Şamaxı",
    "FK Shamkir": "Şəmkir", "Shamkir FK": "Şəmkir", "Shamkir FC": "Şəmkir",
    "AZAL PFC Baku": "Şüvəlan", "AZAL PFK": "Şüvəlan", "Olimpik-Shuvalan PFC Baku": "Şüvəlan", "Shuvalan FK": "Şüvəlan",
    "Simurq PFC": "Simurq Zaqatala", "Simurq PIK": "Simurq Zaqatala", "Sumgayit FK": "Sumqayıt",
    "PFC Turan Tovuz": "Turan Tovuz", "Turan Tovuz": "Turan Tovuz", "Turan-T IK": "Turan Tovuz", "Turan-Tovuz IK": "Turan Tovuz", "Zira FK": "Zirə",
    "Çıraqqala Siyəzən FK": "Çıraqqala Siyəzən", "Ümid FK": "Ümid Cəlilabad", "İnşaatçı Baku FK": "İnşaatçı Bakı",
    "İnşaatçı Sabirabad FK": "İnşaatçı Sabirabad", "Şirvan Kürdəmir FK": "Şirvan Kürdəmir",
    "Şirvan Şamaxı FK": "Şirvan Şamaxı",
}

# código do ogol -> chave (preenchido pelos calendários; desde 2003/04)
OGOL: dict[str, str] = {
    "12655": "ABN Bərdə", "12393": "Şüvəlan", "278574": "Araz-Naxçıvan", "1767": "FK Bakı", "1770": "Adliyyə Bakı",
    "1766": "Bakılı Bakı", "27679": "Kəpəz", "303827": "Göyəzən Qazax", "12656": "Viləş Masallı", "25617": "Muğan Salyan",
    "12654": "Qəbələ", "302943": "Şəfa Bakı", "36450": "Gənclərbirliyi Sumqayıt", "303826": "Gənclərbirliyi Sumqayıt",
    "296562": "İmişli", "5286": "İmişli", "5285": "Şamaxı", "326061": "Şamaxı", "303828": "Karat Bakı",
    "5284": "Karvan Yevlax", "1764": "Xəzər Lənkəran", "1761": "Neftçi Bakı", "1768": "MOİK Bakı", "qarabag": "Qarabağ",
    "58593": "Rəvan Bakı", "224820": "Sabah Bakı", "361635": "Şahdağ Qusar", "208310": "Səbail", "1763": "Şəmkir",
    "12653": "Simurq Zaqatala", "1769": "Standard Sumqayıt", "63352": "Sumqayıt", "1773": "Turan Tovuz", "102069": "Zirə",
}

# nome normalizado (sem acento, apóstrofo e pontuação; ə -> e, ı -> i) -> chave, para a RSSSF e o ogol sem código
PADROES: list[tuple[str, str]] = [
    (r"^(neft[cs]h?i|neftchi)( bak[iu])?$", "Neftçi Bakı"),
    (r"^(qarabag|garabagh?|karabakh?|karabah)( a)?( agdam| aghdam)?( azersun| azarsun)?$|^qarabag azersun|^qarabag azarsun",
     "Qarabağ"),
    (r"^turan( t)?( tovuz| tauz)?$", "Turan Tovuz"),
    (r"^(kapaz|kepez|kyapaz|kapaz ganca|kepez gence)( gyandzha| ganca| gence| ganja)?$|^(fk )?(ganca|gence|ganja)$", "Kəpəz"),
    (r"^(fk )?(samkir|shamkir|semkir)$", "Şəmkir"),
    (r"^(fk |fc )?(baki|baku)$|^dinamo( bakili)? bak[iu]|^dinamo$|^police academy", "FK Bakı"),
    (r"^(xazar|xezer|khazar|hazar)[ -](lenkoran|lankaran|lenkeran|lenkaran)", "Xəzər Lənkəran"),
    (r"^(xazar|xezer|khazar|hazar) (sumqayit|sumgayit|sumgait|symgayit)|^kimyachi", "Xəzər Sumqayıt"),
    (r"^(inter|xazar universiteti|xezer universiteti|khazar university|hazar universiteti)( baki| baku)?$|^kesla|^shamakhi$|^samaxi$",
     "Şamaxı"),
    (r"^sabah", "Sabah Bakı"),
    (r"^(sabail|sebail)", "Səbail"),
    (r"^(zira|zire)", "Zirə"),
    (r"^(gabala|qabala|qebele)", "Qəbələ"),
    (r"^(sumqayit|sumgayit|sumgait)$", "Sumqayıt"),
    (r"^(standard|standart)", "Standard Sumqayıt"),
    (r"^(azal|olimpik|shuvalan|suvelan)", "Şüvəlan"),
    (r"^simurq", "Simurq Zaqatala"),
    (r"^(mugan|mughan)", "Muğan Salyan"),
    (r"^karvan", "Karvan Yevlax"),
    (r"^(ravan|revan)", "Rəvan Bakı"),
    (r"^(araz)( naxcivan| nahchivan| nakhichevan| naxcivan)?$", "Araz-Naxçıvan"),
    (r"^(mkt araz|imisli|imishli)$", "İmişli"),
    (r"^lokomotiv (imisli|imishli)", "Lokomotiv İmişli"),
    (r"^(moik|oik)", "MOİK Bakı"),
    (r"^(shafa|safa|sefa)", "Şəfa Bakı"),
    (r"^(shahdag|sahdag|shakhdag)|^neftegaz|^nefteqaz", "Şahdağ Qusar"),
    (r"^(vilas|vilash|vilyash|viles)|^(fk )?masall", "Viləş Masallı"),
    (r"^(goyazan|goyezen|goyazan qazax)", "Göyəzən Qazax"),
    (r"^bakili", "Bakılı Bakı"),
    (r"^(adliyya|adliyye)", "Adliyyə Bakı"),
    (r"^karat", "Karat Bakı"),
    (r"^(genclerbirliyi|ganclarbirliyi)", "Gənclərbirliyi Sumqayıt"),
    (r"^(kur|kur nur|energetik mingachevir|energetik mingecevir|kur mingechaur)$", "Energetik Mingəçevir"),
    (r"^energetik (ali|eli)", "Energetik Əli-Bayramlı"),
    (r"^(xazri|xezri|khazri)", "Xəzri Buzovna"),
    (r"^(fahlasi|bak[iu] fahlasi|nicat|ans pivani)", "ANS Pivani Bakı"),
    (r"^(pambygchi|pambiqci|pambyqchi|pambigchi) (barda|berde)|^abn|^qarabag barda|^qarabag berde", "ABN Bərdə"),
    (r"^(pambiqci|pambygchi) neft", "Pambıqçı Neftçala"),
    (r"^azerbaijan u ?18|^u 18", "Azerbaijan U-18"),
    (r"^(azeri|azery)", "Azəri Bakı"),
    (r"^(azneftyag|taraggi)", "Azneftyağ Bakı"),
    (r"^(inshaatchi|insaatci) (baku|baki)", "İnşaatçı Bakı"),
    (r"^(inshaatchi|insaatci) sabirabad", "İnşaatçı Sabirabad"),
    (r"^(kurmuk|kyurmyuk)", "Kürmük Qax"),
    (r"^(umid|umud)", "Ümid Cəlilabad"),
    (r"^(daskin|dashgin|dasqin)", "Daşqın Zaqatala"),
    (r"^(avei|avey)", "Avey Ağstafa"),
    (r"^(avtomobilci|avtomobilist|avtomibilist)", "Avtomobilçi Yevlax"),
    (r"^(ciraqqala|chyrakgala|chiraggala)", "Çıraqqala Siyəzən"),
    (r"^plastik", "Plastik Salyan"),
    (r"^(boz qurd|bozgurd)", "Boz Qurd Samux"),
    (r"^(ferid|farid)", "Fərid Bakı"),
    (r"^neftqaz", "Neftqaz Bakı"),
    (r"^shirvan (shemakha|samaxi|shamakhi)|^sirvan samaxi", "Şirvan Şamaxı"),
    (r"^shirvan (kurdamir|kyurdamir)|^sirvan kurdemir", "Şirvan Kürdəmir"),
]

FAMILIAS: list[list[str]] = []


def por_temporada(c: str | None, t: str | None) -> str | None:
    return c


def ogol(codigo: str, temporada: str | None = None) -> str | None:
    """O código 278574 ("Araz FK") é o MKT-Araz de İmişli até 2006/07 e o Araz-Naxçıvan desde 2014/15."""
    c = OGOL.get(str(codigo))
    if str(codigo) == "278574" and temporada and int(str(temporada)[:4]) < 2014:
        c = "İmişli"
    return por_temporada(c, temporada)


def _normal(s: str) -> str:
    s = re.sub(r"['’`ʼ]", "", s or "")
    s = s.replace("ə", "e").replace("Ə", "E").replace("ı", "i").replace("İ", "I")
    return re.sub(r"\s+", " ", re.sub(r"[^a-z0-9]", " ", unicodedata.normalize("NFKD", s).encode("ascii", "ignore")
                                       .decode().lower())).strip()


_INDICE = {_normal(k): k for k in CLUBES}
_PADROES = [(re.compile(p), c) for p, c in PADROES]


def link(alvo: str | None, nome: str | None = None, temporada: str | None = None) -> str | None:
    if not alvo:
        return None
    a = alvo.strip()
    return por_temporada(LINKS.get(a, a if a in CLUBES else None), temporada)


def esd(nome: str, temporada: str | None = None) -> str | None:
    n = _normal(nome)
    c = None
    # também sem as siglas do tipo de clube na frente e no fim ("FK Şamkir", "Kapaz PFK")
    for x in (n, re.sub(r"^(?:(?:fk|pfk|fc|pfc|ik|pik|sk)\s+)+|\s+(?:fk|pfk|fc|pfc|ik|pik)$", "", n)):
        c = c or _INDICE.get(x) or next((y for p, y in _PADROES if p.search(x)), None)
    return por_temporada(c if c in CLUBES else None, temporada)


def familia(chave: str) -> list[str]:
    return next((f for f in FAMILIAS if chave in f), [chave])


def exibicao(chave_clube: str) -> str:
    return chave_clube
