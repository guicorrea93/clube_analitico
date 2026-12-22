"""Cadastro dos clubes israelenses (isr-1).

Chave: o nome de exibição no painel, o nome em inglês do artigo da Wikipédia sem o "F.C." ("Maccabi Tel Aviv", "Hapoel
Be'er Sheva", "Bnei Yehuda Tel Aviv"; mas "F.C. Ashdod").

Identidade (Guilherme, 16/12/2026, identidade 1): um clube por artigo da Wikipédia (em inglês), depois de seguir os
redirecionamentos (consulta de 16/12/2026): Hakoah Amidar Ramat Gan com o Hakoah Maccabi Ramat Gan; Hapoel Ramat Gan
Givatayim com o Hapoel Ramat Gan; F.C. Ashdod com o Ironi Ashdod; Hapoel Nof HaGalil com o Hapoel Nazareth Illit; o
Hapoel Lod no F.C. Hapoel Lod Beni Regev; o Hapoel Holon no Holon Yermiyahu; separados o Maccabi Ironi Ashdod (até 1999)
e o F.C. Ashdod, o Hapoel Tiberias e o Ironi Tiberias, o Maccabi Nes Tziona e o Sektzia Ness Ziona.

Nas fontes sem link: OGOL (código do ogol -> chave) e PADROES (nome normalizado -> chave; a RSSSF escreve "Maccabi
Tel-Aviv", "Hap. Ironi Kiriat Shmona", "Hakoah Maccabi Ramat-Gan").
"""
from __future__ import annotations

import re
import unicodedata

CLUBES: dict[str, list] = {
    "Beitar Jerusalem": ["Jerusalem", "ISR"],
    "Beitar Nes Tubruk": ["Netanya", "ISR"],
    "Beitar Tel Aviv": ["Tel Aviv", "ISR"],
    "Bnei Sakhnin": ["Sakhnin", "ISR"],
    "Bnei Yehuda Tel Aviv": ["Tel Aviv", "ISR"],
    "F.C. Ashdod": ["Ashdod", "ISR"],
    "Hapoel Lod": ["Lod", "ISR"],
    "Hakoah Amidar Ramat Gan": ["Ramat Gan", "ISR"],
    "Hakoah Tel Aviv": ["Tel Aviv", "ISR"],
    "Hapoel Acre": ["Acre", "ISR"],
    "Hapoel Balfouria": ["Balfouria", "ISR"],
    "Hapoel Be'er Sheva": ["Be'er Sheva", "ISR"],
    "Hapoel Beit She'an": ["Beit She'an", "ISR"],
    "Hapoel HaTzafon Tel Aviv": ["Tel Aviv", "ISR"],
    "Hapoel Hadera": ["Hadera", "ISR"],
    "Hapoel Haifa": ["Haifa", "ISR"],
    "Hapoel Ironi Ashkelon": ["Ashkelon", "ISR"],
    "Hapoel Ironi Kiryat Shmona": ["Kiryat Shmona", "ISR"],
    "Hapoel Jerusalem": ["Jerusalem", "ISR"],
    "Hapoel Kfar Saba": ["Kfar Saba", "ISR"],
    "Hapoel Kiryat Haim": ["Haifa", "ISR"],
    "Hapoel Mahane Yehuda": ["Tel Aviv", "ISR"],
    "Hapoel Marmorek": ["Rehovot", "ISR"],
    "Hapoel Nir Ramat HaSharon": ["Ramat HaSharon", "ISR"],
    "Hapoel Nof HaGalil": ["Nof HaGalil", "ISR"],
    "Hapoel Petah Tikva": ["Petah Tikva", "ISR"],
    "Hapoel Ra'anana": ["Ra'anana", "ISR"],
    "Hapoel Ramat Gan Givatayim": ["Ramat Gan", "ISR"],
    "Hapoel Rishon LeZion": ["Rishon LeZion", "ISR"],
    "Hapoel Tayibe": ["Tayibe", "ISR"],
    "Hapoel Tel Aviv": ["Tel Aviv", "ISR"],
    "Hapoel Tiberias": ["Tiberias", "ISR"],
    "Hapoel Tzafririm Holon": ["Holon", "ISR"],
    "Hapoel Yehud": ["Yehud", "ISR"],
    "Holon Yermiyahu": ["Holon", "ISR"],
    "Ironi Tiberias": ["Tiberias", "ISR"],
    "Maccabi Ahi Nazareth": ["Nazareth", "ISR"],
    "Maccabi Bnei Reineh": ["Reineh", "ISR"],
    "Maccabi Haifa": ["Haifa", "ISR"],
    "Maccabi Herzliya": ["Herzliya", "ISR"],
    "Maccabi Ironi Ashdod": ["Ashdod", "ISR"],
    "Maccabi Jaffa": ["Tel Aviv", "ISR"],
    "Maccabi Kiryat Gat": ["Kiryat Gat", "ISR"],
    "Maccabi Nes Tziona": ["Nes Tziona", "ISR"],
    "Maccabi Netanya": ["Netanya", "ISR"],
    "Maccabi Petah Tikva": ["Petah Tikva", "ISR"],
    "Maccabi Ramat Amidar": ["Ramat Gan", "ISR"],
    "Maccabi Rehovot": ["Rehovot", "ISR"],
    "Maccabi Rishon LeZion": ["Rishon LeZion", "ISR"],
    "Maccabi Sha'arayim": ["Rehovot", "ISR"],
    "Maccabi Tel Aviv": ["Tel Aviv", "ISR"],
    "Maccabi Yavne": ["Yavne", "ISR"],
    "Sektzia Ness Ziona": ["Nes Tziona", "ISR"],
    "Shimshon Tel Aviv": ["Tel Aviv", "ISR"],
}

# alvo do link da Wikipédia (como está nas tabelas das temporadas) -> chave
LINKS = {
    "2011-12 Maccabi Haifa F.C. season": "Maccabi Haifa", "Beitar Tel Aviv": "Beitar Tel Aviv",
    "Bnei Yehuda F.C.": "Bnei Yehuda Tel Aviv", "F.C. Ironi Ashdod": "F.C. Ashdod", "Hapoel Lod F.C.": "Hapoel Lod",
    "Hakoah Maccabi Amidar Ramat Gan F.C.": "Hakoah Amidar Ramat Gan", "Hakoah Maccabi Ramat Gan F.C.": "Hakoah Amidar Ramat Gan",
    "Hapoel Acre A.F.C.": "Hapoel Acre", "Hapoel Ashkelon F.C.": "Hapoel Ironi Ashkelon",
    "Ironi Nir Ramat HaSharon F.C.": "Hapoel Nir Ramat HaSharon", "Hapoel Nazareth Illit F.C.": "Hapoel Nof HaGalil",
    "Hapoel Ramat Gan F.C.": "Hapoel Ramat Gan Givatayim", "Hapoel Ramat Gan Giv'atayim F.C.": "Hapoel Ramat Gan Givatayim",
    "Hapoel Ironi Rishon LeZion F.C.": "Hapoel Rishon LeZion", "Hapoel Holon F.C.": "Holon Yermiyahu",
    "Maccabi Ahi Nazareth F.C.": "Maccabi Ahi Nazareth", "Maccabi Netanya": "Maccabi Netanya",
    "Sektzia Nes Tziona": "Sektzia Ness Ziona", "Hapoel Ra'anana A.F.C.": "Hapoel Ra'anana",
}
for _c in CLUBES:   # o artigo de cada clube: "Maccabi Tel Aviv F.C." (e "F.C. Ashdod")
    LINKS.setdefault(f"{_c} F.C." if not _c.startswith("F.C.") else _c, _c)

# código do ogol -> chave (preenchido pelos calendários; desde 1985/86)
OGOL: dict[str, str] = {
    "1980": "F.C. Ashdod", "1981": "Beitar Jerusalem", "386652": "Beitar Nes Tubruk", "56800": "Beitar Tel Aviv",
    "1979": "Bnei Sakhnin", "1976": "Bnei Yehuda Tel Aviv", "1108": "Hakoah Amidar Ramat Gan", "8957": "Hapoel Acre",
    "9960": "Hapoel Ironi Ashkelon", "229116": "Hapoel Ironi Ashkelon", "hapoel-beer-sheva": "Hapoel Be'er Sheva",
    "308135": "Hapoel Beit She'an", "56669": "Hapoel Hadera", "5782": "Hapoel Haifa", "5136": "Hapoel Jerusalem",
    # o Hapoel Katamon de Jerusalém, que hoje é o Hapoel Jerusalem (o mesmo artigo nas temporadas recentes)
    "105058": "Hapoel Jerusalem",
    "6314": "Hapoel Kfar Saba", "104244": "Hapoel Lod", "22374": "Hapoel Nof HaGalil", "244614": "Hapoel Nof HaGalil",
    "1977": "Hapoel Petah Tikva", "31594": "Hapoel Ra'anana", "8206": "Hapoel Ramat Gan Givatayim",
    "10493": "Hapoel Rishon LeZion", "345772": "Hapoel Tayibe", "1074": "Hapoel Tel Aviv", "386650": "Hapoel Tiberias",
    "8570": "Hapoel Tzafririm Holon", "23004": "Hapoel Nir Ramat HaSharon", "232737": "Ironi Tiberias",
    "9712": "Hapoel Ironi Kiryat Shmona", "1983": "Maccabi Ahi Nazareth", "25068": "Maccabi Ironi Ashdod",
    "233193": "Maccabi Bnei Reineh", "maccabi-haifa": "Maccabi Haifa", "7887": "Maccabi Herzliya", "67146": "Maccabi Jaffa",
    "25922": "Maccabi Kiryat Gat", "1982": "Maccabi Netanya", "1978": "Maccabi Petah Tikva", "85112": "Maccabi Sha'arayim",
    "maccabi-tel-aviv": "Maccabi Tel Aviv", "77332": "Maccabi Yavne", "32455": "Sektzia Ness Ziona",
    "11836": "Shimshon Tel Aviv",
}

# nome normalizado -> chave, para a RSSSF e o ogol sem código
PADROES: list[tuple[str, str]] = [
    (r"^(hap |hapoel )?(ironi )?kiryat shmona", "Hapoel Ironi Kiryat Shmona"),
    (r"^hakoah (maccabi )?(amidar )?ramat gan", "Hakoah Amidar Ramat Gan"),
    (r"^(hap |hapoel )ramat gan", "Hapoel Ramat Gan Givatayim"),
    (r"^bnei yehuda", "Bnei Yehuda Tel Aviv"),
    (r"^(fc |f c )?(ironi )?ashdod$|^fc ashdod|^ironi ashdod", "F.C. Ashdod"),
    (r"^maccabi (ironi )?ashdod", "Maccabi Ironi Ashdod"),
    (r"^(hapoel )?(ironi )?(nazareth illit|nof hagalil)", "Hapoel Nof HaGalil"),
    (r"^(hapoel )?(ironi )?(nir )?ramat hasharon", "Hapoel Nir Ramat HaSharon"),
    (r"^(hapoel )?(ironi )?rishon lezion$|^hapoel (ironi )?rishon", "Hapoel Rishon LeZion"),
    (r"^(hapoel )?(ironi )?ashkelon", "Hapoel Ironi Ashkelon"),
    (r"^(hapoel )?(tzafririm )?holon|^tzafririm", "Hapoel Tzafririm Holon"),
    (r"^(hapoel )?lod", "Hapoel Lod"),
    (r"^(maccabi )?(ahi|akhi) nazareth", "Maccabi Ahi Nazareth"),
    (r"^(maccabi )?bnei reineh", "Maccabi Bnei Reineh"),
    (r"^(sektzia|sk|sc) (nes|ness) (tziona|ziona)", "Sektzia Ness Ziona"),
    (r"^ironi tiberias", "Ironi Tiberias"),
    (r"^(hapoel )?(beer sheva|beersheva|beer sheba)", "Hapoel Be'er Sheva"),
    (r"^(hapoel )?(bnei )?sakhnin", "Bnei Sakhnin"),
    (r"^hapoel balfou?ria", "Hapoel Balfouria"),
    (r"^maccabi (shaarayim|shearaim|shaaraim)", "Maccabi Sha'arayim"),
    (r"^maccabi neth?anya", "Maccabi Netanya"),
    (r"^bnei y[ae]h[ua]da", "Bnei Yehuda Tel Aviv"),
    (r"^beitar (netanya|nes tubruk)", "Beitar Nes Tubruk"),
    (r"^(hapoel )?(ts|tz)afririm", "Hapoel Tzafririm Holon"),
    (r"^ashdod( sc)?$", "F.C. Ashdod"),
    (r"^hapoel naz(a)?r(e)?t(h)? ilit", "Hapoel Nof HaGalil"),
    (r"^hapoel (acco|akko|acre)", "Hapoel Acre"),
    (r"^maccabi (ahi|akhi) naz", "Maccabi Ahi Nazareth"),
    (r"^maccabi bnei (reineh|raina|reine)", "Maccabi Bnei Reineh"),
    (r"^hapoel katamon", "Hapoel Jerusalem"),
]

FAMILIAS: list[list[str]] = []


def por_temporada(c: str | None, t: str | None) -> str | None:
    return c


def _normal(s: str) -> str:
    s = re.sub(r"['’`ʼ]", "", s or "")
    s = re.sub(r"\s+", " ", re.sub(r"[^a-z0-9]", " ", unicodedata.normalize("NFKD", s).encode("ascii", "ignore")
                                   .decode().lower())).strip()
    s = re.sub(r"\bkiriat\b", "kiryat", s)
    s = re.sub(r"\bpetach\b", "petah", s)
    s = re.sub(r"\b(le zion|lezion|letzion|le tzion)\b", "lezion", s)
    s = re.sub(r"\bnes ziona\b", "nes tziona", s)
    s = re.sub(r"^hap\b", "hapoel", s)
    s = re.sub(r"^mac\b", "maccabi", s)
    return re.sub(r"\s+(f c|fc|a f c|afc)$", "", s)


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
    for x in (n, re.sub(r"^(?:fc|f c|ms|sc)\s+", "", n)):
        c = c or _INDICE.get(x) or next((y for p, y in _PADROES if p.search(x)), None)
    return por_temporada(c if c in CLUBES else None, temporada)


def ogol(codigo: str, temporada: str | None = None) -> str | None:
    return por_temporada(OGOL.get(str(codigo)), temporada)


def familia(chave: str) -> list[str]:
    return next((f for f in FAMILIAS if chave in f), [chave])


def exibicao(chave_clube: str) -> str:
    return chave_clube
