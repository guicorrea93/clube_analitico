"""Cadastro dos clubes albaneses (alb-1).

Chave: o nome de exibição no painel, o nome do artigo da Wikipédia sem a sigla (KF, FK, KS, FC, SK) e sem o ano dos
refundados ("Tirana", artigo KF Tirana; "Dinamo City", FC Dinamo City, o Dinamo Tiranë de 1950 a 2021/22; "Partizani
Tirana", FK Partizani Tirana; "Vllaznia", KF Vllaznia; "Flamurtari", Flamurtari FC, com o clube refundado; "Bylis", KF
Bylis). O AF Elbasani (2024/25 e 2025/26, artigo próprio) fica com a sigla, para não se confundir com o KF Elbasani
("Elbasani"). País: ALB (todos).

Identidade (Guilherme, 23/12/2026, identidade 1): um clube por artigo da Wikipédia (em inglês), seguindo os
redirecionamentos (consulta de 23/12/2026, data/coleta/alb-1/wikipedia/_redirecionamentos.json): os nomes do regime
comunista ficam com o clube do artigo para onde o link vai (17 Nëntori e Puna Tiranë = Tirana; Labinoti, Urani, Bashkimi
Elbasanas e Puna Elbasan = Elbasani; Lokomotiva, Durrësi, Ylli i Kuq e Puna Durrës = Teuta; Bashkimi Shkodran, Shkodra e
Puna Shkodër = Vllaznia; Ismail Qemali, Sportklub Vlora, Vlora e Puna Vlorë = Flamurtari; Dinamo Korça, Korça e Puna
Korçë = Skënderbeu; Shqiponja e Puna Gjirokastër = Luftëtari; Traktori = Lushnja; Spartak Kuçova e Naftëtari Qyteti
Stalin = Naftëtari; Dragoi, Spartaku Pogradec e Ylli i Kuq Pogradec = Pogradeci; Muzaka e Puna Berat = Tomori; 8 Nëntori
e Shijaku = Erzeni; Bardhyli e Lezha = Besëlidhja Lezhë; 24 Maji = Përmeti; 31 Korriku = Burreli; Punëtori = Albpetrol;
Albania Tabak = Sopoti). Os nomes de 1949, só a cidade (Shkodra, Durrësi, Kavaja, Korça, Elbasani, Fieri, Vlora,
Tirana), são os clubes das cidades, pelos links da Wikipédia de 1949 e 1950 e pela RSSSF.

UMA exceção à identidade 1 (Guilherme, 23/12/2026): a Dinamo Durrës (1953 a 1955; o link "Dinamo Durrësi" é vermelho e
"Dinamo Durrës" redireciona para o KF Teuta) fica separada do Teuta, porque as duas jogaram a liga de 1955 (a Dinamo e a
Puna Durrës, a atual Teuta). Os outros links vermelhos (Dinamo Shkodra, Dinamo Vlora, Spartaku Korçë, Spartaku Shkodër)
e os nomes sem link de 1945 (Liria Korçë e Ylli Shkodër, dissolvidos depois da temporada: RSSSF, alba45.html) são clubes
à parte, com o nome da Wikipédia.

Nas fontes sem link: OGOL (código do ogol -> chave) e PADROES (nome normalizado -> chave; a RSSSF escreve "SK. Tirana",
"17 Nandori", "Vllaznja Shkodër", "Dianmo Tiranë", "IQ/Flamurtari"). NOMES_EPOCA: os nomes antigos de cada clube, para os
nomes curtos das matrizes e das rodadas da RSSSF ("Dinamo" em 1948 é o Dinamo Korça, hoje Skënderbeu).
"""
from __future__ import annotations

import re
import unicodedata

CLUBES: dict[str, list] = {
    "AF Elbasani": ["Elbasan", "ALB"], "Albpetrol": ["Patos", "ALB"], "Apolonia": ["Fier", "ALB"],
    "Besa Kavajë": ["Kavajë", "ALB"], "Besëlidhja Lezhë": ["Lezhë", "ALB"], "Burreli": ["Burrel", "ALB"],
    "Bylis": ["Ballsh", "ALB"], "Dinamo City": ["Tirana", "ALB"], "Dinamo Durrës": ["Durrës", "ALB"],
    "Dinamo Shkodra": ["Shkodër", "ALB"], "Dinamo Vlora": ["Vlorë", "ALB"], "Egnatia": ["Rrogozhinë", "ALB"],
    "Elbasani": ["Elbasan", "ALB"], "Erzeni": ["Shijak", "ALB"], "Flamurtari": ["Vlorë", "ALB"],
    "Gramozi": ["Ersekë", "ALB"], "Iliria": ["Fushë-Krujë", "ALB"], "Kamza": ["Kamëz", "ALB"],
    "Kastrioti": ["Krujë", "ALB"], "Korabi": ["Peshkopi", "ALB"], "Kukësi": ["Kukës", "ALB"], "Laçi": ["Laç", "ALB"],
    "Liria Korçë": ["Korçë", "ALB"], "Luftëtari": ["Gjirokastër", "ALB"],
    'Luftëtari i Sh.B.O. "Enver Hoxha"': ["Tirana", "ALB"], "Lushnja": ["Lushnjë", "ALB"],
    "Naftëtari": ["Kuçovë", "ALB"], "Partizani Tirana": ["Tirana", "ALB"], "Pogradeci": ["Pogradec", "ALB"],
    "Përmeti": ["Përmet", "ALB"], "Selenica": ["Selenicë", "ALB"], "Shkumbini": ["Peqin", "ALB"],
    "Shkëndija Tiranë": ["Tirana", "ALB"], "Skënderbeu": ["Korçë", "ALB"], "Sopoti": ["Librazhd", "ALB"],
    "Spartak Tirana": ["Tirana", "ALB"], "Spartaku Korçë": ["Korçë", "ALB"], "Spartaku Shkodër": ["Shkodër", "ALB"],
    "Studenti": ["Tirana", "ALB"], "Tekstilisti Stalin": ["Tirana", "ALB"], "Teuta": ["Durrës", "ALB"],
    "Tirana": ["Tirana", "ALB"], "Tomori": ["Berat", "ALB"], "Tërbuni": ["Pukë", "ALB"], "Vllaznia": ["Shkodër", "ALB"],
    "Vora": ["Vorë", "ALB"], "Ylli Shkodër": ["Shkodër", "ALB"],
}

# destino do link (o artigo, depois do redirecionamento) -> chave
_ARTIGO = {
    "AF Elbasani": "AF Elbasani", "FC Dinamo City": "Dinamo City", "FC Gramozi": "Gramozi", "FC Kamza": "Kamza",
    "FK Apolonia": "Apolonia", "FK Kukësi": "Kukësi", "FK Partizani Tirana": "Partizani Tirana", "FK Tomori": "Tomori",
    "Flamurtari FC": "Flamurtari", "KF Albpetrol": "Albpetrol", "KF Besa Kavajë": "Besa Kavajë",
    "KF Besëlidhja Lezhë": "Besëlidhja Lezhë", "KF Bylis": "Bylis", "KF Egnatia": "Egnatia", "KF Elbasani": "Elbasani",
    "KF Erzeni": "Erzeni", "KF Iliria": "Iliria", "KF Laçi": "Laçi", "KF Naftëtari": "Naftëtari", "KF Përmeti": "Përmeti",
    "KF Selenica": "Selenica", "KF Shkumbini": "Shkumbini", "KF Skënderbeu": "Skënderbeu", "KF Sopoti": "Sopoti",
    "KF Spartak Tirana": "Spartak Tirana", "KF Teuta": "Teuta", "KF Tirana": "Tirana", "KF Tërbuni": "Tërbuni",
    "KF Vllaznia": "Vllaznia", "KS Burreli": "Burreli", "KS Kastrioti": "Kastrioti", "KS Korabi": "Korabi",
    "KS Lushnja": "Lushnja", "KS Pogradeci": "Pogradeci", "KS Studenti": "Studenti", "Luftëtari FC": "Luftëtari",
    'Luftëtari i Sh.B.O. "Enver Hoxha"': 'Luftëtari i Sh.B.O. "Enver Hoxha"', "Shkëndija Tiranë": "Shkëndija Tiranë",
    "Tekstilisti Stalin": "Tekstilisti Stalin", "Vora FK": "Vora",
}

# alvo do link da Wikipédia (como está nas tabelas e nas matrizes das temporadas) -> chave; os links vermelhos com o
# nome deles (a Dinamo Durrës, exceção aprovada)
LINKS = {
    "AF Elbasani": "AF Elbasani", "Bashkimi Shkodran": "Vllaznia", "Besa Kavajë": "Besa Kavajë",
    "Besëlidhja Lezhë": "Besëlidhja Lezhë", "Bylis Ballsh": "Bylis", "FC Dinamo City": "Dinamo City",
    "FC Kamza": "Kamza", "FK Apolonia Fier": "Apolonia", "FK Dinamo Tirana": "Dinamo City", "FK Egnatia": "Egnatia",
    "FK Kukësi": "Kukësi", "FK Partizani Tirana": "Partizani Tirana", "FK Tomori Berat": "Tomori",
    "Flamurtari FC": "Flamurtari", "Flamurtari Vlorë": "Flamurtari", "KF Albpetrol": "Albpetrol",
    "KF Apolonia": "Apolonia", "KF Apolonia Fier": "Apolonia", "KF Besa Kavajë": "Besa Kavajë",
    "KF Besëlidhja Lezhë": "Besëlidhja Lezhë", "KF Burreli": "Burreli", "KF Bylis": "Bylis", "KF Bylis Ballsh": "Bylis",
    "KF Egnatia": "Egnatia", "KF Egnatia Rrogozhinë": "Egnatia", "KF Elbasani": "Elbasani", "KF Erzeni": "Erzeni",
    "KF Erzeni Shijak": "Erzeni", "KF Kastrioti": "Kastrioti", "KF Korabi Peshkopi": "Korabi", "KF Laçi": "Laçi",
    "KF Luftëtari": "Luftëtari", "KF Luftëtari Gjirokastër": "Luftëtari", "KF Lushnja": "Lushnja",
    "KF Naftëtari": "Naftëtari", "KF Pogradeci": "Pogradeci", "KF Përmeti": "Përmeti", "KF Shkumbini": "Shkumbini",
    "KF Skënderbeu Korçë": "Skënderbeu", "KF Spartaku Tiranë": "Spartak Tirana", "KF Tekstilisti Stalin": "Tekstilisti Stalin",
    "KF Teuta": "Teuta", "KF Teuta Durrës": "Teuta", "KF Tirana": "Tirana", "KF Tomori": "Tomori",
    "KF Tërbuni Pukë": "Tërbuni", "KF Vllaznia Shkodër": "Vllaznia", "KF Vora": "Vora", "KS Burreli": "Burreli",
    "KS Elbasani": "Elbasani", "KS Gramozi Ersekë": "Gramozi", "KS Iliria": "Iliria", "KS Kastrioti": "Kastrioti",
    "KS Lushnja": "Lushnja", "KS Pogradeci": "Pogradeci", "KS Selenicë": "Selenica", "KS Studenti": "Studenti",
    "KS Tekstilisti Stalin Yzberisht": "Tekstilisti Stalin", "KS Teuta Durrës": "Teuta", "Korabi Peshkopi": "Korabi",
    "Luftëtari Enver Hoxha Tiranë": 'Luftëtari i Sh.B.O. "Enver Hoxha"', "Luftëtari Gjirokastër": "Luftëtari",
    "Luftëtari Gjirokastër FC": "Luftëtari", 'Luftëtari i Sh.B.O. "Enver Hoxha"': 'Luftëtari i Sh.B.O. "Enver Hoxha"',
    "Naftëtari Kuçovë": "Naftëtari", "Shkendija Tirane": "Shkëndija Tiranë", "Shkumbini Peqin": "Shkumbini",
    "Shkëndija Tiranë": "Shkëndija Tiranë", "Sopoti Librazhd": "Sopoti", "Sportklub Vlorë": "Flamurtari",
    "Tomori Berat": "Tomori", "Vllaznia Shkodër": "Vllaznia",
    # links vermelhos (23/12/2026)
    "Dinamo Durrësi": "Dinamo Durrës", "Dinamo Shkodra": "Dinamo Shkodra", "Dinamo Vlora": "Dinamo Vlora",
    "Spartaku Korçë": "Spartaku Korçë", "Spartaku Shkodër": "Spartaku Shkodër",
}
LINKS.update(_ARTIGO)

# nomes antigos (Wikipédia e RSSSF), para os nomes curtos das matrizes e rodadas da RSSSF (nome_rs_curto no importador)
NOMES_EPOCA: dict[str, list[str]] = {
    "Tirana": ["SK Tirana", "17 Nëntori", "17 Nandori", "Puna Tiranë"],
    "Dinamo City": ["Dinamo Tiranë", "Olimpik Tiranë"],
    "Partizani Tirana": ["Partizani Tiranë"],
    "Vllaznia": ["Bashkimi Shkodran", "Puna Shkodër", "Shkodra"],
    "Skënderbeu": ["Dinamo Korça", "Korça", "Puna Korçë"],
    "Flamurtari": ["Sportklub Vlora", "Ismail Qemali", "IQ Flamurtari", "Puna Vlorë", "Vlora"],
    "Teuta": ["Durrësi", "Lokomotiva", "Puna Durrës", "Ylli i Kuq"],
    "Elbasani": ["Urani", "Bashkimi Elbasanas", "Bashkimi", "Labinoti", "Puna Elbasan", "SK Elbasani"],
    "Besa Kavajë": ["Kavaja", "Puna Kavajë"],
    "Besëlidhja Lezhë": ["Bardhyli", "Lezha", "Puna Lezhë"],
    "Apolonia": ["Fieri", "Puna Fier"],
    "Tomori": ["Muzaka", "Puna Berat"],
    "Albpetrol": ["Punëtori"],
    "Erzeni": ["8 Nëntori", "8 Nentori", "Shijaku", "Puna Shijak"],
    "Naftëtari": ["Spartaku Kuçovë", "Spartak Kuçova", "Puna Qyteti Stalin", "Spartaku Qyteti Stalin"],
    "Përmeti": ["24 Maji"],
    "Sopoti": ["Albania Tabak"],
    "Spartak Tirana": ["Spartaku Tiranë", "Spartaku"],
    "Burreli": ["31 Korriku"],
    "Lushnja": ["Traktori", "Puna Lushnjë"],
    "Pogradeci": ["Dragoi", "Spartaku Pogradec", "Ylli i Kuq Pogradec"],
    "Luftëtari": ["Shqiponja", "Puna Gjirokastër"],
    'Luftëtari i Sh.B.O. "Enver Hoxha"': ["Luftëtari Tiranë"],
    "Tekstilisti Stalin": ["Tekstilisti Yzberish", "Tekstilisti"],
    "Dinamo Durrës": ["Dinamo Durrësi"],
}

# código do ogol -> chave (preenchido pelos calendários; desde 1997/98). O Luftëtari tem dois códigos (28163, o
# "Shqiponja" de 1997/98 a 1999/00, e 9640): o mesmo artigo da Wikipédia
OGOL: dict[str, str] = {
    "295331": "AF Elbasani", "10241": "Albpetrol", "9434": "Apolonia", "1740": "Besa Kavajë", "13436": "Besëlidhja Lezhë",
    "22773": "Burreli", "10821": "Bylis", "1029": "Dinamo City", "5278": "Egnatia", "1739": "Elbasani", "12439": "Erzeni",
    "1742": "Flamurtari", "22770": "Gramozi", "19364": "Kamza", "13435": "Kastrioti", "48832": "Korabi", "42155": "Kukësi",
    "5279": "Laçi", "28163": "Luftëtari", "9640": "Luftëtari", "1738": "Lushnja", "partizani-tirana": "Partizani Tirana",
    "22790": "Pogradeci", "1741": "Shkumbini", "6369": "Skënderbeu", "22776": "Sopoti", "1737": "Teuta", "176": "Tirana",
    "10779": "Tomori", "22772": "Tërbuni", "1028": "Vllaznia", "232001": "Vora",
}

# nome normalizado (o da RSSSF e o do ogol sem código) -> chave
PADROES: list[tuple[str, str]] = [
    (r"^af elbasani", "AF Elbasani"),
    (r"^(af )?vora( vore)?$", "Vora"),
    (r"^dinamo (korce|korca)$", "Skënderbeu"),
    (r"^dinamo (durres|durresi)$", "Dinamo Durrës"),
    (r"^dinamo (shkoder|shkodra)$", "Dinamo Shkodra"),
    (r"^dinamo (vlore|vlora)$", "Dinamo Vlora"),
    (r"^(fc |fk )?(dinamo|dianmo)( tirane?| city( tirane?)?)?$|^olimpik( tirane?)?$", "Dinamo City"),
    (r"^(sk |kf |sportklub )?tirana( tirane)?$|^17 n(e|a)n(t|d)ori( tirane)?$|^puna tirane?$", "Tirana"),
    (r"^(fk |kf )?partizani( tirane?| tirana)?$", "Partizani Tirana"),
    (r"^(kf )?vllazn[ij]a( shkoder| skhoder| shkodra)?$|^bashkimi (shkodran|shodran|skodran)( shkoder)?$|"
     r"^puna shkoder$|^shkodra$", "Vllaznia"),
    (r"^(kf )?skenderbeu( korce| korca)?$|^puna korce$|^korca$|^(ks )?skenderneu", "Skënderbeu"),
    (r"^flamurtari( fc)?( vlore| vlora)?$|^ismail qemali( vlore| vl)?$|^iq flamurtari$|^puna vlore$|"
     r"^(sk )?vlora( vlore)?$|^sportklub vlor", "Flamurtari"),
    (r"^(kf )?teuta( durres)?$|^durresi( durres)?$|^lokomotiva( durres)?$|^puna durres$|^ylli i kuq( durres)?$|"
     r"^teuta ylli i kuq$", "Teuta"),
    (r"^(kf |ks |sk |fk )?elbasani( elbasan)?$|^labinoti( elbasan)?$|^puna elbasan$|^urani( elbasan)?$|"
     r"^bashkimi( elbasanas)?( elbasan)?$", "Elbasani"),
    (r"^(fc |kf )?besa( kavaje)?$|^basa kavaje$|^(sk )?kavaja( kavaje)?$|^puna kavaje$", "Besa Kavajë"),
    (r"^(kf )?beselidhja( lezhe)?$|^bardhyli( lezhe)?$|^lezha$|^puna lezhe$", "Besëlidhja Lezhë"),
    (r"^(kf )?bylis( ballsh| ballshi)?$", "Bylis"),
    (r"^(fk |fc )?kamza$", "Kamza"),
    (r"^(fk )?apolonia( fier)?$|^fieri$|^puna fier$", "Apolonia"),
    (r"^(fk |kf )?egnatia( rrogozhine)?$", "Egnatia"),
    (r"^(fk )?kukesi$", "Kukësi"),
    (r"^(fk )?tomori( berat)?$|^muzaka( berat)?$|^puna berat$", "Tomori"),
    (r"^albpetrol( patos)?$|^punetori( patos)?$", "Albpetrol"),
    (r"^(kf )?erzeni( shijak)?$|^8 nentori( shijak)?$|^shijaku$|^puna shijak$", "Erzeni"),
    (r"^(ks )?iliria( fushe ?kruje)?$", "Iliria"),
    (r"^(kf |ks )?laci$", "Laçi"),
    (r"^naftetari( qyteti stalin| kucove)?$|^spartaku? (kucove|kucova|qyteti stalin)$|^puna qyteti stalin$|"
     r"^kucova spartaku$", "Naftëtari"),
    (r"^24 maji( permet)?$", "Përmeti"),
    (r"^(ks )?selenica$", "Selenica"),
    (r"^(shkumbini|skhumbini)( peqin)?$", "Shkumbini"),
    (r"^sopoti( librazhd)?$|^albania tabak( librazhd)?$", "Sopoti"),
    (r"^spartaku? tirane?$", "Spartak Tirana"),
    (r"^(fk )?terbuni( puke)?$", "Tërbuni"),
    (r"^(ks )?burreli$|^31 korriku( burrel)?$", "Burreli"),
    (r"^(ks )?kastrioti( kruje)?$", "Kastrioti"),
    (r"^(ks )?korabi( peshkopi)?$", "Korabi"),
    (r"^(ks |fc )?lushnj[ae]$|^traktori( lushnje)?$|^puna lushnje$", "Lushnja"),
    (r"^(ks )?pogradeci$|^dragoi( pogradec)?$|^spartaku? pogradec$|^ylli i kuq pogradec$", "Pogradeci"),
    (r"^studenti( tirane)?$", "Studenti"),
    (r"^luftetari tirane$", 'Luftëtari i Sh.B.O. "Enver Hoxha"'),
    (r"^(ks )?luftetari( gjirokaster)?$|^shqiponja( gjirokaster)?$|^puna gjirokaster$", "Luftëtari"),
    (r"^shkendija( tirane)?$", "Shkëndija Tiranë"),
    (r"^tekstilisti( yzberish| stalin( tir)?)?$", "Tekstilisti Stalin"),
    (r"^(fc )?gramozi( erseke)?$", "Gramozi"),
    (r"^liria( korce)?$", "Liria Korçë"),
    (r"^ylli( shkoder)?$", "Ylli Shkodër"),
    (r"^spartaku korce$", "Spartaku Korçë"),
    (r"^spartaku shkoder$", "Spartaku Shkodër"),
]

# (sem refundados que o ogol junte num código)
FAMILIAS: list[list[str]] = []


def por_temporada(c: str | None, t: str | None) -> str | None:
    return c


def _normal(s: str) -> str:
    s = re.sub(r"['’`ʼ\"]", "", s or "").replace(".", " ")   # ("SK.Tirana" = "SK Tirana")
    s = re.sub(r"\((.*?)\)", r" \1 ", s)
    return re.sub(r"\s+", " ", re.sub(r"[^a-z0-9]", " ", unicodedata.normalize("NFKD", s).encode("ascii", "ignore")
                                       .decode().lower())).strip()


_INDICE = {_normal(k): k for k in CLUBES}
_INDICE.update({_normal(a): c for a, c in LINKS.items() if _normal(a) not in _INDICE})
_PADROES = [(re.compile(p), c) for p, c in PADROES]


def link(alvo: str | None, nome: str | None = None, temporada: str | None = None) -> str | None:
    if not alvo:
        return None
    a = alvo.strip()
    return LINKS.get(a, a if a in CLUBES else None)


def esd(nome: str, temporada: str | None = None) -> str | None:
    n = _normal(nome)
    c = None
    for x in (n, re.sub(r"^(?:fk|kf|ks|sk|fc)\s+", "", n)):
        if c is None:
            c = next((y for pp, y in _PADROES if pp.search(x)), None)
        c = c or _INDICE.get(x)
    return por_temporada(c if c in CLUBES else None, temporada)


def ogol(codigo: str, temporada: str | None = None) -> str | None:
    return por_temporada(OGOL.get(str(codigo)), temporada)


def familia(chave: str) -> list[str]:
    return next((f for f in FAMILIAS if chave in f), [chave])


def exibicao(chave_clube: str) -> str:
    return chave_clube
