"""Cadastro dos clubes galeses (wal-1).

Chave: o nome de exibição no painel, o nome do artigo da Wikipédia sem a sigla (F.C., A.F.C.) ("Bangor City", artigo
Bangor City F.C.; "Barry Town United", artigo Barry Town United F.C.; "Cwmbrân Town", artigo Cwmbrân Town A.F.C.; "Conwy
Borough", artigo Conwy Borough F.C., o Conwy United da liga). País: WAL (todos; o The New Saints e o Oswestry Town, de
Oswestry, na Inglaterra, são clubes da federação galesa e jogaram a liga galesa).

Identidade (Guilherme, 23/12/2026, identidade 1): um clube por artigo da Wikipédia (em inglês), seguindo os
redirecionamentos (consulta de 23/12/2026, data/coleta/wal-1/wikipedia/_redirecionamentos.json): Llansantffraid, TNS
Llansantffraid, Total Network Solutions e The New Saints = The New Saints (um artigo); Barry Town = Barry Town United
(Barry Town F.C. redireciona); Llanelli = Llanelli Town (Llanelli A.F.C. redireciona); Neath Athletic = Neath; NEWI Cefn
Druids, Flexsys Cefn Druids e Elements Cefn Druids (os nomes de patrocínio) = Cefn Druids; Gap Connah's Quay = Connah's
Quay Nomads; Airbus UK = Airbus UK Broughton; Technogroup Welshpool Town = Welshpool Town; Grange Harlequins = Cardiff
Grange Harlequins; Conwy United = Conwy Borough; Port Talbot Athletic = Port Talbot Town; Maesteg Park Athletic = Maesteg
Park. O Inter Cardiff de 1990 a 2000 (Inter Cardiff, Inter CableTel, "Inter Cable-Tel" na RSSSF) é o artigo Inter Cardiff
F.C.; o UWIC Inter Cardiff de 2000/01 (a fusão com o time da UWIC) e o Cardiff Metropolitan University de depois são o
artigo Cardiff Met F.C. (UWIC Inter Cardiff F.C. redireciona). A Wikipédia liga o Inter Cardiff de 1992/93, 1997/98 e
1998/99 ao artigo do UWIC: o importador corrige (LINK_NOME). Ficam separados por terem artigo próprio: Briton Ferry
Athletic e Briton Ferry Llansawel; Penybont (o Bridgend Town não jogou a liga).

Nas fontes sem link: OGOL (código do ogol -> chave) e PADROES (nome normalizado -> chave; a RSSSF escreve "Bangor C",
"Connah's Quay N", "Inter C.T.", "Total N.S.", "Cemaes YM", "Pen-y-Bont", e erra a grafia de alguns: "Abersytwth",
"Carmathen", "Caerws", "Portmadog"; a ESPN, "Cardiff MU", "Llandudno Town", "Pontypridd Town"). Em 2000/01 o "Inter
Cardiff" da RSSSF é o UWIC Inter Cardiff, e o "Briton Ferry" do ogol (um código só) e da RSSSF é o Athletic até 2008/09 e o
Llansawel depois (por_temporada).
"""
from __future__ import annotations

import re
import unicodedata

CLUBES: dict[str, list] = {
    "Abergavenny Thursdays": ["Abergavenny", "WAL"], "Aberystwyth Town": ["Aberystwyth", "WAL"],
    "Afan Lido": ["Port Talbot", "WAL"], "Airbus UK Broughton": ["Broughton", "WAL"], "Bala Town": ["Bala", "WAL"],
    "Bangor City": ["Bangor", "WAL"], "Barry Town United": ["Barry", "WAL"],
    "Briton Ferry Athletic": ["Briton Ferry", "WAL"], "Briton Ferry Llansawel": ["Briton Ferry", "WAL"],
    "Caernarfon Town": ["Caernarfon", "WAL"], "Caersws": ["Caersws", "WAL"], "Cardiff Grange Harlequins": ["Cardiff", "WAL"],
    "Cardiff Met": ["Cardiff", "WAL"], "Carmarthen Town": ["Carmarthen", "WAL"], "Cefn Druids": ["Cefn Mawr", "WAL"],
    "Cemaes Bay": ["Cemaes", "WAL"], "Colwyn Bay": ["Colwyn Bay", "WAL"],
    "Connah's Quay Nomads": ["Connah's Quay", "WAL"], "Conwy Borough": ["Conwy", "WAL"],
    "Cwmbrân Town": ["Cwmbrân", "WAL"], "Ebbw Vale": ["Ebbw Vale", "WAL"], "Flint Town United": ["Flint", "WAL"],
    "Haverfordwest County": ["Haverfordwest", "WAL"], "Holywell Town": ["Holywell", "WAL"],
    "Inter Cardiff": ["Cardiff", "WAL"], "Llandudno": ["Llandudno", "WAL"], "Llanelli Town": ["Llanelli", "WAL"],
    "Llangefni Town": ["Llangefni", "WAL"], "Llanidloes Town": ["Llanidloes", "WAL"], "Maesteg Park": ["Maesteg", "WAL"],
    "Mold Alexandra": ["Mold", "WAL"], "Neath": ["Neath", "WAL"], "Newtown": ["Newtown", "WAL"],
    "Oswestry Town": ["Oswestry", "WAL"], "Penybont": ["Bridgend", "WAL"], "Pontypridd United": ["Pontypridd", "WAL"],
    "Port Talbot Town": ["Port Talbot", "WAL"], "Porthmadog": ["Porthmadog", "WAL"],
    "Prestatyn Town": ["Prestatyn", "WAL"], "Rhayader Town": ["Rhayader", "WAL"], "Rhyl": ["Rhyl", "WAL"],
    "The New Saints": ["Oswestry", "WAL"], "Ton Pentre": ["Ton Pentre", "WAL"], "Welshpool Town": ["Welshpool", "WAL"],
}

# destino do link (o artigo, depois do redirecionamento) -> chave
_ARTIGO = {
    "Abergavenny Thursdays F.C.": "Abergavenny Thursdays", "Aberystwyth Town F.C.": "Aberystwyth Town",
    "Afan Lido F.C.": "Afan Lido", "Airbus UK Broughton F.C.": "Airbus UK Broughton", "Bala Town F.C.": "Bala Town",
    "Bangor City F.C.": "Bangor City", "Barry Town United F.C.": "Barry Town United",
    "Briton Ferry Athletic F.C.": "Briton Ferry Athletic", "Briton Ferry Llansawel A.F.C.": "Briton Ferry Llansawel",
    "Caernarfon Town F.C.": "Caernarfon Town", "Caersws F.C.": "Caersws",
    "Cardiff Grange Harlequins A.F.C.": "Cardiff Grange Harlequins", "Cardiff Met F.C.": "Cardiff Met",
    "Carmarthen Town A.F.C.": "Carmarthen Town", "Cefn Druids A.F.C.": "Cefn Druids", "Cemaes Bay F.C.": "Cemaes Bay",
    "Colwyn Bay F.C.": "Colwyn Bay", "Connah's Quay Nomads F.C.": "Connah's Quay Nomads",
    "Conwy Borough F.C.": "Conwy Borough", "Cwmbrân Town A.F.C.": "Cwmbrân Town", "Ebbw Vale F.C.": "Ebbw Vale",
    "Flint Town United F.C.": "Flint Town United", "Haverfordwest County A.F.C.": "Haverfordwest County",
    "Holywell Town F.C.": "Holywell Town", "Inter Cardiff F.C.": "Inter Cardiff", "Llandudno F.C.": "Llandudno",
    "Llanelli Town A.F.C.": "Llanelli Town", "Llangefni Town F.C.": "Llangefni Town",
    "Llanidloes Town F.C.": "Llanidloes Town", "Maesteg Park A.F.C.": "Maesteg Park", "Mold Alexandra F.C.": "Mold Alexandra",
    "Neath F.C.": "Neath", "Newtown A.F.C.": "Newtown", "Oswestry Town F.C.": "Oswestry Town", "Penybont F.C.": "Penybont",
    "Pontypridd United F.C.": "Pontypridd United", "Port Talbot Town F.C.": "Port Talbot Town",
    "Porthmadog F.C.": "Porthmadog", "Prestatyn Town F.C.": "Prestatyn Town", "Rhayader Town F.C.": "Rhayader Town",
    "Rhyl F.C.": "Rhyl", "The New Saints F.C.": "The New Saints", "Ton Pentre F.C.": "Ton Pentre",
    "Welshpool Town F.C.": "Welshpool Town",
}

# alvo do link da Wikipédia (como está nas tabelas e nas matrizes) -> chave; o destino de cada um pelos redirecionamentos
# de 23/12/2026
LINKS = {
    "Airbus UK F.C.": "Airbus UK Broughton", "Bala Town FC": "Bala Town", "Barry Town F.C.": "Barry Town United",
    "Caernarfon Town": "Caernarfon Town", "Cardiff Metropolitan University F.C.": "Cardiff Met",
    "Carmarthen Town F.C.": "Carmarthen Town", "Cefn Druids F.C.": "Cefn Druids", "Conwy United F.C.": "Conwy Borough",
    "Cwmbran Town A.F.C.": "Cwmbrân Town", "Cwmbran Town F.C.": "Cwmbrân Town",
    "Gap Connah's Quay F.C.": "Connah's Quay Nomads", "Grange Harlequins A.F.C.": "Cardiff Grange Harlequins",
    "Haverfordwest County F.C.": "Haverfordwest County", "Llanelli A.F.C.": "Llanelli Town", "Llanelli F.C.": "Llanelli Town",
    "Maesteg Park F.C.": "Maesteg Park", "NEWI Cefn Druids F.C.": "Cefn Druids", "Neath Athletic A.F.C.": "Neath",
    "Newtown AFC": "Newtown", "Newtown F.C.": "Newtown", "Pontypridd United A.F.C.": "Pontypridd United",
    "Technogroup Welshpool Town F.C.": "Welshpool Town", "UWIC Inter Cardiff F.C.": "Cardiff Met",
}
LINKS.update(_ARTIGO)

# nomes antigos e de patrocínio (Wikipédia, RSSSF e ogol), para os nomes curtos da RSSSF
NOMES_EPOCA: dict[str, list[str]] = {
    "The New Saints": ["Llansantffraid", "TNS Llansantffraid", "Total Network Solutions", "TNS"],
    "Barry Town United": ["Barry Town"],
    "Llanelli Town": ["Llanelli", "Llanelli AFC"],
    "Neath": ["Neath Athletic"],
    "Cefn Druids": ["NEWI Cefn Druids", "Flexsys Cefn Druids", "Elements Cefn Druids"],
    "Connah's Quay Nomads": ["Gap Connah's Quay", "Connah's Quay"],
    "Airbus UK Broughton": ["Airbus UK"],
    "Cardiff Grange Harlequins": ["Grange Quins", "Cardiff Grange Quins", "Grange Harlequins", "Cardiff Harlequins"],
    "Conwy Borough": ["Conwy United", "Conwy Utd"],
    "Inter Cardiff": ["Inter CableTel", "Inter Cable-Tel", "Inter Cable-Tel Cardiff"],
    "Cardiff Met": ["UWIC Inter Cardiff", "Cardiff Metropolitan University", "Cardiff Metropolitan", "UWIC"],
    "Port Talbot Town": ["Port Talbot Athletic", "Port Talbot"],
    "Maesteg Park": ["Maesteg Park Athletic"],
    "Cemaes Bay": ["Cemaes Ynys Mon", "Cemaes YM"],
    "Welshpool Town": ["Technogroup Welshpool Town"],
    "Penybont": ["Pen-y-Bont"],
}

# código do ogol -> chave (preenchido pelos calendários: 1993/94 e desde 1999/00)
OGOL: dict[str, str] = {
    "1059": "The New Saints", "1060": "Cwmbrân Town", "10773": "Inter Cardiff", "104623": "Ebbw Vale",
    "75568": "Conwy Borough", "87221": "Ton Pentre", "98743": "Mold Alexandra", "255628": "Maesteg Park", "100250": "Penybont", "101424": "Llandudno",
    "101506": "Holywell Town", "101508": "Pontypridd United", "101509": "Briton Ferry Llansawel", "105549": "Cardiff Met",
    "12609": "Airbus UK Broughton", "12610": "Llangefni Town", "12611": "Neath", "13313": "Oswestry Town",
    "13617": "Prestatyn Town", "181": "Barry Town United", "2034": "Rhyl", "2035": "Aberystwyth Town", "2036": "Haverfordwest County",
    "2037": "Bangor City", "2038": "Caernarfon Town", "2039": "Newtown", "2040": "Connah's Quay Nomads",
    "2041": "Porthmadog", "2042": "Caersws", "2043": "Port Talbot Town", "2044": "Cefn Druids", "2045": "Welshpool Town",
    "2046": "Afan Lido", "2047": "Carmarthen Town", "30557": "Bala Town", "54908": "Cardiff Grange Harlequins",
    "66980": "Rhayader Town", "68166": "Colwyn Bay", "7834": "Llanelli Town", "84981": "Flint Town United",
}

# nome normalizado (o da RSSSF e o do ogol sem código) -> chave
PADROES: list[tuple[str, str]] = [
    (r"^abe?r[a-z]*t?w[a-z]*th( t| town)?$", "Aberystwyth Town"),   # ("Abersytwth", "Aberytswyth", "Aberystywth")
    (r"^afan lido( fc)?$", "Afan Lido"),
    (r"^airbus( uk)?( broughton)?$", "Airbus UK Broughton"),
    (r"^bala( town| t)?$", "Bala Town"),
    (r"^bangor( c| city)?$", "Bangor City"),
    (r"^barry( t| town)?( united)?$", "Barry Town United"),
    (r"^briton ferry( ath| athletic)?$", "Briton Ferry Athletic"),
    (r"^briton ferry llansawel$", "Briton Ferry Llansawel"),
    (r"^ca(e|n)?r?n?a?e?rfon( t| town)?$|^carnaerfon( t)?$", "Caernarfon Town"),
    (r"^caer?sws$|^caerws$", "Caersws"),
    (r"^(cardiff )?grange (quins|harlequins)$|^cardiff harlequins$", "Cardiff Grange Harlequins"),
    (r"^cardiff (met(ropolitan)?( university)?|mu)$|^uwic( inter cardiff)?$", "Cardiff Met"),   # ("Cardiff MU": a ESPN)
    (r"^carma?r?th?en( t| town)?$", "Carmarthen Town"),
    (r"^((newi|flexsys|elements) )?cefn( druids)?$", "Cefn Druids"),
    (r"^cemaes( bay| ym| ynys mon)?$", "Cemaes Bay"),
    (r"^colwyn bay$", "Colwyn Bay"),
    (r"^(gap )?connah ?s quays?( n| nomads)?$", "Connah's Quay Nomads"),
    (r"^conwy( u| utd| united)?$", "Conwy Borough"),
    (r"^cwmbran( t| town)?$", "Cwmbrân Town"),
    (r"^ebbw vale$", "Ebbw Vale"),
    (r"^f?flint( town)?( u| utd| united)?$", "Flint Town United"),
    (r"^haverfordwest( co| county)?$", "Haverfordwest County"),
    (r"^holywell( t| town)?$", "Holywell Town"),
    (r"^inter[ -]?(cardiff|cable ?tel( cardiff)?|c t)$", "Inter Cardiff"),
    (r"^llandudno( fc| town)?$", "Llandudno"),   # ("Llandudno Town": a ESPN)
    (r"^llanelli( afc| town)?$", "Llanelli Town"),
    (r"^llangefni( town)?$", "Llangefni Town"),
    (r"^llanidloes( town)?$", "Llanidloes Town"),
    (r"^(tns )?llansant?a?ff?raid$|^total (ns|n s|network solutions)$|^tns$|^the new saints$", "The New Saints"),
    (r"^maesteg park( athletic)?$", "Maesteg Park"),
    (r"^mold alexandra$", "Mold Alexandra"),
    (r"^neath( athletic| fc)?$", "Neath"),
    (r"^newtown( afc| fc)?$", "Newtown"),
    (r"^oswestry( town)?$", "Oswestry Town"),
    (r"^pen ?y ?bont$", "Penybont"),
    (r"^pontypridd( united| town)?$", "Pontypridd United"),   # ("Pontypridd Town": o nome até 2022, a ESPN)
    (r"^port talbot( town| athletic)?$", "Port Talbot Town"),
    (r"^(cpd )?portha?madog$|^portmadog$", "Porthmadog"),
    (r"^prestatyn( town)?$", "Prestatyn Town"),
    (r"^rhayad[ae]r( t| town)?$", "Rhayader Town"),
    (r"^rhyl( fc)?$", "Rhyl"),
    (r"^ton pentre$", "Ton Pentre"),
    (r"^welshpool( town| towen)?$|^technogroup welshpool town$", "Welshpool Town"),
    (r"^abergavenny thursdays$", "Abergavenny Thursdays"),
]

# (sem refundados que o ogol junte num código)
FAMILIAS: list[list[str]] = []


def por_temporada(c: str | None, t: str | None) -> str | None:
    """Em 2000/01 o "Inter Cardiff" é o UWIC Inter Cardiff (a fusão de 2000 com o time da UWIC: o artigo Cardiff Met
    F.C.); o Inter Cardiff F.C. acaba em 1999/2000."""
    if c == "Inter Cardiff" and t and int(t[:4]) >= 2000:
        return "Cardiff Met"
    if c in ("Briton Ferry Athletic", "Briton Ferry Llansawel") and t:   # (o ogol e a RSSSF dão os dois como "Briton
        # Ferry", e o ogol com o mesmo código: o Athletic até 2008/09, o Llansawel, da fusão de 2009, depois)
        return "Briton Ferry Athletic" if int(t[:4]) < 2009 else "Briton Ferry Llansawel"
    return c


def _normal(s: str) -> str:
    s = re.sub(r"['’´`ʼ]", "", s or "").replace(".", " ")
    return re.sub(r"\s+", " ", re.sub(r"[^a-z0-9]", " ", unicodedata.normalize("NFKD", s).encode("ascii", "ignore")
                                       .decode().lower())).strip()


_INDICE = {_normal(k): k for k in CLUBES}
_INDICE.update({_normal(a): c for a, c in LINKS.items() if _normal(a) not in _INDICE})
for _c, _ns in NOMES_EPOCA.items():
    for _n in _ns:
        _INDICE.setdefault(_normal(_n), _c)
_PADROES = [(re.compile(p), c) for p, c in PADROES]


def link(alvo: str | None, nome: str | None = None, temporada: str | None = None) -> str | None:
    if not alvo:
        return None
    a = alvo.strip()
    return LINKS.get(a, a if a in CLUBES else None)


def esd(nome: str, temporada: str | None = None) -> str | None:
    n = _normal(nome)
    c = None
    for x in (n, re.sub(r"^(?:fc|afc|cpd)\s+|\s+(?:fc|afc)$", "", n)):
        c = c or _INDICE.get(x)
        if c is None:
            c = next((y for pp, y in _PADROES if pp.search(x)), None)
    return por_temporada(c if c in CLUBES else None, temporada)


def ogol(codigo: str, temporada: str | None = None) -> str | None:
    return por_temporada(OGOL.get(str(codigo)), temporada)


def familia(chave: str) -> list[str]:
    return next((f for f in FAMILIAS if chave in f), [chave])


def exibicao(chave_clube: str) -> str:
    return chave_clube
