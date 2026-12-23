"""Cadastro dos clubes kosovares (kvx-1).

Chave: o nome de exibição no painel, o nome do artigo da Wikipédia (em inglês) sem a sigla (FC, KF, SC) e sem o ano dos
refundados ("Prishtina", artigo FC Prishtina; "Besa Peja", FC Besa Peja; "Gjilani", SC Gjilani; "Feronikeli", FC
Feronikeli 74; "KEK-u", FC KEK-u; "Vëllaznimi Gjakovë", KF Vëllaznimi Gjakovë). País: KVX.

Identidade (Guilherme, 23/12/2026, identidade 1): um clube por artigo da Wikipédia, seguindo os redirecionamentos
(consulta de 23/12/2026, data/coleta/kvx-1/wikipedia/_redirecionamentos.json):
- o "Prishtina KF" da RSSSF é o artigo FC Prishtina, a chave "Prishtina" do clubes_yug.py; o FK Priština do clubes_srb.py
  (o clube sérvio dos anos 1990, artigo "FK Priština") é outro clube e não entra;
- o KF Trepça (chave "Trepça" do clubes_yug.py) e o KF Trepça '89 (o Minatori '89 até 1999/00: "KF Minatori '89"
  redireciona para ele) ficam separados;
- o Kosova de Vushtrri, o Llamkos Kosova e o Vushtrria são o artigo FC Vushtrria ("KF Kosova Vushtrri" e "KF Llamkos
  Kosova" redirecionam para ele); o Kosova de Prishtinë é o artigo KF Kosova VR Prishtinë ("KF Kosova Prishtinë"
  redireciona para ele);
- o Gjilani '95 (1996/97) e o Gjilani KF são o SC Gjilani (o artigo: "formed in 1995"); o Drita, de Gjilan também, é
  outro clube (FC Drita);
- o Feronikeli de 1996/97 é o FC Feronikeli 74 ("KF Feronikeli" redireciona para ele);
- o "Kitka" da tabela de 1996/97 fica no KF Kika: não há artigo "KF Kitka", o nome de 1999/00 é "Kika" e o KF Kika (de
  Hogosht) jogou a liga dos anos 1990 (o artigo dá o vice de 1992/93);
- sem artigo em inglês (chave pelo nome da RSSSF, com a cidade): Skenderaj (1996/97) e Getoari (Prizren, 2003/04).
Nome de exibição repetido noutro país: o Flamurtari de Prishtinë fica "Flamurtari (Prishtinë)" (o Flamurtari de Vlorë,
da Albânia, tem o mesmo nome).

Nas fontes sem link: OGOL (código do ogol -> chave) e PADROES (nome normalizado -> chave; a RSSSF escreve "Kosova (P)",
"Kosova V", "Trepça 89", "KEK-u (Kastriot, Prishtinë)", "Flmurtari").
"""
from __future__ import annotations

import re
import unicodedata

CLUBES: dict[str, list] = {
    "2 Korriku": ["Pristina", "KVX"], "Arbëria": ["Dobrajë", "KVX"], "Ballkani": ["Suharekë", "KVX"],
    "Besa Peja": ["Pejë", "KVX"], "Besiana": ["Podujevë", "KVX"], "Besëlidhja Prishtinë": ["Pristina", "KVX"],
    "Drenica": ["Skenderaj", "KVX"], "Drita": ["Gjilan", "KVX"], "Dukagjini": ["Klinë", "KVX"],
    "Ferizaj": ["Ferizaj", "KVX"], "Feronikeli": ["Drenas", "KVX"], "Flamurtari": ["Pristina", "KVX"],
    "Fushë Kosova": ["Fushë Kosovë", "KVX"], "Getoari": ["Prizren", "KVX"], "Gjilani": ["Gjilan", "KVX"],
    "Hajvalia": ["Pristina", "KVX"], "Hysi": ["Podujevë", "KVX"], "Istogu": ["Istog", "KVX"],
    "KEK-u": ["Obiliq", "KVX"], "Kika": ["Hogosht", "KVX"], "Kosova VR Prishtinë": ["Pristina", "KVX"],
    "Lepenci": ["Kaçanik", "KVX"], "Liria Prizren": ["Prizren", "KVX"], "Llapi": ["Podujevë", "KVX"],
    "Malisheva": ["Malishevë", "KVX"], "Prishtina": ["Pristina", "KVX"], "Prishtina e Re": ["Pristina", "KVX"],
    "Rahoveci": ["Rahovec", "KVX"], "Shqiponja": ["Pejë", "KVX"], "Skenderaj": ["Skenderaj", "KVX"],
    "Suhareka": ["Suharekë", "KVX"], "Trepça": ["Mitrovica", "KVX"], "Trepça '89": ["Mitrovica", "KVX"],
    "Ulpiana": ["Lipjan", "KVX"], "Uniteti": ["Viti", "KVX"], "Vllaznia Pozheran": ["Pozheran", "KVX"],
    "Vushtrria": ["Vushtrri", "KVX"], "Vëllaznimi Gjakovë": ["Gjakovë", "KVX"], "Vëllazëria": ["Zhur", "KVX"],
}

# nome de exibição diferente da chave (o mesmo nome noutro país)
EXIBICAO = {"Flamurtari": "Flamurtari (Prishtinë)"}

# alvo do link da Wikipédia (como está nas tabelas e nas matrizes das temporadas) -> chave
LINKS = {
    "FC Prishtina": "Prishtina", "FC Besa Peja": "Besa Peja", "FC Besa Pejë": "Besa Peja", "KF Besa Pejë": "Besa Peja",
    "SC Gjilani": "Gjilani", "KF Gjilani": "Gjilani", "KF Liria": "Liria Prizren", "KF Liria Prizren": "Liria Prizren",
    "FC 2 Korriku": "2 Korriku", "KF 2 Korriku": "2 Korriku", "KF Flamurtari": "Flamurtari",
    "FC Ballkani": "Ballkani", "KF Ballkani": "Ballkani", "FC Drita": "Drita", "KF Drita": "Drita",
    "FC Ferizaj": "Ferizaj", "FC  Ferizaj": "Ferizaj", "KF Ferizaj": "Ferizaj", "FC Feronikeli 74": "Feronikeli",
    "KF Feronikeli": "Feronikeli", "FC KEK-u": "KEK-u", "KF KEK": "KEK-u", "FC Llapi": "Llapi", "KF Llapi": "Llapi",
    "FC Suhareka": "Suhareka", "FC Vushtrria": "Vushtrria", "KF Vushtrria": "Vushtrria",
    "KF Kosova Vushtrri": "Vushtrria", "KF Llamkos Kosova": "Vushtrria", "KF Arbëria": "Arbëria",
    "KF Besiana": "Besiana", "KF Drenica": "Drenica", "KF Dukagjini": "Dukagjini", "FC Fushë Kosova": "Fushë Kosova",
    "KF Fushë Kosova": "Fushë Kosova", "FC Hajvalia": "Hajvalia", "KF Hajvalia": "Hajvalia", "KF Hysi": "Hysi",
    "KF Istogu": "Istogu", "KF Lepenci": "Lepenci", "KF Malisheva": "Malisheva", "KF Prishtina e Re": "Prishtina e Re",
    "KF Shqiponja": "Shqiponja", "KF Trepça": "Trepça", "KF Trepça '89": "Trepça '89", "KF Trepça'89": "Trepça '89",
    "KF Minatori '89": "Trepça '89", "KF Ulpiana": "Ulpiana", "KF Vllaznia Pozheran": "Vllaznia Pozheran",
    "KF Vëllaznimi": "Vëllaznimi Gjakovë", "KF Vëllaznimi Gjakovë": "Vëllaznimi Gjakovë", "KF Kika": "Kika",
    "KF Uniteti": "Uniteti", "KF Rahoveci": "Rahoveci", "KF Vëllazëria": "Vëllazëria",
    "KF Besëlidhja Prishtinë": "Besëlidhja Prishtinë", "KF Besëlidhja": "Besëlidhja Prishtinë",
    "KF Kosova VR Prishtinë": "Kosova VR Prishtinë", "KF Kosova Prishtinë": "Kosova VR Prishtinë",
}

# código do ogol -> chave (preenchido pelos calendários; desde 2016/17)
OGOL: dict[str, str] = {
    "240294": "Arbëria", "28152": "Vushtrria", "kf-ballkani": "Ballkani", "28150": "Besa Peja", "28149": "Drenica",
    "28160": "Drita", "242715": "Dukagjini", "28154": "Ferizaj", "101133": "Feronikeli", "28161": "Fushë Kosova",
    "28153": "Gjilani", "102522": "Llapi", "28146": "Prishtina", "29002": "Trepça '89", "258697": "Malisheva",
    "28151": "Ulpiana", "62797": "Liria Prizren", "307404": "Prishtina e Re", "307402": "Suhareka", "28162": "KEK-u",
    "28148": "Flamurtari", "97750": "Hajvalia", "214742": "Vllaznia Pozheran", "28147": "Vëllaznimi Gjakovë",
    "28155": "Trepça",
}

# nome normalizado (o da RSSSF, com ou sem a cidade: "kosova kf vushtrri", "trepca 89", "kek u kastriot prishtine") ->
# chave, para a RSSSF e o ogol sem código
PADROES: list[tuple[str, str]] = [
    (r"^(kf )?prishtina( kf)?( prishtine)?$", "Prishtina"),
    (r"^(kf )?besa( kf)?( peje| peja)?$", "Besa Peja"),
    (r"^(sc |kf )?gjilani( kf| 95)?( gjilan)?$", "Gjilani"),
    (r"^(kf )?liria( kf)?( prizren)?$", "Liria Prizren"),
    (r"^beselidhja( prishtine)?$", "Besëlidhja Prishtinë"),
    (r"^2 korriku( kastriot)?( prishtine| pr)?$", "2 Korriku"),
    (r"^(kf )?(flamurtari|flmurtari|flamrtari)( kf)?( prishtine)?$", "Flamurtari"),
    (r"^kosov[ao]( kf)? (vushtrri|vushtri|v)$|^(kf )?llamkos kosova( vushtrri| vushtri)?$|^(kf |fc )?vushtrria( vushtrri)?$",
     "Vushtrria"),
    (r"^kosov[ao]( kf)? (prishtine|p)$|^kovosa p$|^kosova vr", "Kosova VR Prishtinë"),
    (r"^(kf |fc )?llapi( kf)?( besiane)?( podujeve)?$", "Llapi"),
    (r"^minatori 89$|^(kf )?trepca ?(89|98)( kf)?( mitrovice)?$", "Trepça '89"),
    (r"^(kf )?trepca( mitrovice)?$", "Trepça"),
    (r"^(kf )?v[e]?ll?aznimi( gjakove)?$", "Vëllaznimi Gjakovë"),
    (r"^uniteti$", "Uniteti"),
    (r"^(kf |fc )?ballkani( therande| suhareke)?$", "Ballkani"),
    (r"^(kf )?kit?ka$", "Kika"),
    (r"^(kf |fc )?feronikeli( 74)?( drenas)?$", "Feronikeli"),
    (r"^(kf )?ulpiana( lypian| lipljan| lipjan)?$", "Ulpiana"),
    (r"^(kf )?duk\w*ini( kline| kl)?$", "Dukagjini"),
    (r"^skenderaj$", "Skenderaj"),
    (r"^(kf |fc )?drita( kf)?( gjilan)?$", "Drita"),
    (r"^besiana( podujeve)?$", "Besiana"),
    (r"^(kf |fc )?ferizaji?( kf)?( ferizaj)?$", "Ferizaj"),
    (r"^(kf )?drenica( kf)?( skenderaj)?$", "Drenica"),
    (r"^rahoveci( kf)?$", "Rahoveci"),
    (r"^vellazeria( zhur prizren| zh)?$", "Vëllazëria"),
    (r"^getoari( prizren)?$", "Getoari"),
    (r"^(kf |fc )?kek( u)?( kastrioti?)?( prishtine)?$", "KEK-u"),
    (r"^(kf )?hysi( millosheve| podujeve)?$", "Hysi"),
    (r"^(kf )?shqiponja( kosova steel)?( peje)?$", "Shqiponja"),
    (r"^(kf |fc )?fushe kosova( fushe kosove)?$", "Fushë Kosova"),
    (r"^(kf )?istogu( burim)?$", "Istogu"),
    (r"^(kf |fc )?hajvalia( 1947)?$", "Hajvalia"),
    (r"^(kf )?lepenci( kacanik)?$", "Lepenci"),
    (r"^(kf )?vllaznia( pozhoran| pozheran| pozh)?$", "Vllaznia Pozheran"),
    (r"^(kf )?arberia( dobraje| d)?$", "Arbëria"),
    (r"^(kf )?(uv )?malisheva$", "Malisheva"),
    (r"^(kf |fc )?suhareka( suhareke)?$", "Suhareka"),
    (r"^(kf )?prisht(ina)? e re( hajvali)?$", "Prishtina e Re"),
]

# (sem refundados que o ogol junte num código)
FAMILIAS: list[list[str]] = []


def por_temporada(c: str | None, t: str | None) -> str | None:
    return c


def _normal(s: str) -> str:
    s = re.sub(r"['’`ʼ´.]", "", s or "")
    s = s.replace("đ", "dj").replace("Đ", "Dj")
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
    for x in (n, re.sub(r"^(?:kf|fc|sc|fk)\s+", "", n)):
        c = c or _INDICE.get(x)
        if c is None:
            c = next((y for pp, y in _PADROES if pp.search(x)), None)
    return por_temporada(c if c in CLUBES else None, temporada)


def ogol(codigo: str, temporada: str | None = None) -> str | None:
    return por_temporada(OGOL.get(str(codigo)), temporada)


def familia(chave: str) -> list[str]:
    return next((f for f in FAMILIAS if chave in f), [chave])


def exibicao(chave_clube: str) -> str:
    return EXIBICAO.get(chave_clube, chave_clube)
