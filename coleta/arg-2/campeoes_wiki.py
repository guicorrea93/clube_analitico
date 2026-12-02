"""Campeão e vice da 2ª divisão argentina pela Wikipédia em inglês (segunda fonte do campeão e do vice).

Páginas (wikitexto, baixadas pela API) em data/coleta/arg-2/wikipedia/:
- en_intermedia.txt ("Argentine División Intermedia"): 1911-1926, quando a Intermedia era a 2ª divisão;
- en_primera_b_metropolitana.txt ("Primera B Metropolitana"): 1899-1910 e 1927-1985 (de 1911 a 1926 a lista dela é a da
  "Segunda División", então a 3ª divisão: fica de fora);
- en_primera_nacional.txt ("Primera Nacional"): 1986/87 em diante.
Rótulos: "1912 FAF" -> "1912 Federación", "1919 AAm" -> "1919 Amateurs", "1934 LAF" -> "1934 Liga", o ano sozinho nos anos de
ligas rivais -> "<ano> Asociación", "1976 I"/"1976 II" -> "1976 1º"/"1976 2º", "1986–87" -> "1986/87".

Uso: campeoes() / vices() -> {temporada como em edicoes.py: nome do clube na Wikipédia}; sem_campeao() -> {temporada: nota}
"""
from __future__ import annotations

import re
from pathlib import Path

PASTA = Path(__file__).resolve().parent.parent.parent / "data" / "coleta" / "arg-2" / "wikipedia"
_RIVAIS = {1912, 1913, 1914, 1919, 1920, 1921, 1922, 1923, 1924, 1925, 1926}
_TAG = {"FAF": "Federación", "AAm": "Amateurs", "LAF": "Liga"}


def _limpa(cel: str) -> str:
    cel = re.sub(r"\{\{refn\|.*?\}\}", "", cel)
    cel = re.sub(r"<ref[^>]*>.*?</ref>|<ref[^>]*/>", "", cel)
    cel = re.sub(r"\{\{small\|\(\d+\)\}\}", "", cel)
    cel = re.sub(r"\{\{(?:small|center)\|([^{}]*)\}\}", r"\1", cel)
    cel = re.sub(r"\[\[(?:[^\]|]*\|)?([^\]]*)\]\]", r"\1", cel)
    cel = re.sub(r"^\s*(?:colspan|rowspan|style|width)[^|]*\|", "", cel)
    return re.sub(r"\s+", " ", cel.replace("'''", "").replace("''", "")).strip()


def _linhas(arq: str):
    f = PASTA / arq
    if not f.exists():
        return
    for l in f.read_text(encoding="utf-8").split("\n"):
        if l.startswith("|") and "||" in l and not l.startswith("|-"):
            yield [_limpa(c) for c in l[1:].split("||")]


def _temporada(cel: str, fonte: str) -> str | None:
    m = re.match(r"^(\d{4})(?:\s*[–-]\s*(\d{2,4}))?\s*(FAF|AAm|LAF|II|I)?\b", cel)
    if not m:
        return None
    a, fim, tag = int(m.group(1)), m.group(2), m.group(3)
    if fonte == "nacional":
        return f"{a}/{fim[-2:]}" if fim else str(a)
    if fonte == "intermedia" and not 1911 <= a <= 1926:
        return None
    if fonte == "metropolitana" and (1911 <= a <= 1926 or a >= 1986):
        return None   # a lista da Metropolitana nesses anos é a da 3ª divisão
    if tag in _TAG:
        return f"{a} {_TAG[tag]}"
    if tag in ("I", "II"):
        return f"{a} {'1º' if tag == 'I' else '2º'}"
    if a in _RIVAIS or a == 1934:
        return f"{a} Asociación"
    return str(a)


def _ler() -> tuple[dict[str, str], dict[str, str], dict[str, str]]:
    camp, vice, nada = {}, {}, {}
    for arq, fonte in (("en_intermedia.txt", "intermedia"), ("en_primera_b_metropolitana.txt", "metropolitana"),
                       ("en_primera_nacional.txt", "nacional")):
        for cels in _linhas(arq) or []:
            k = next((i for i, c in enumerate(cels) if _temporada(c, fonte)), None)
            if k is None or k > 2:
                continue
            temp = _temporada(cels[k], fonte)
            resto = [c for c in cels[k + 1:]]
            if not resto or re.fullmatch(r"\d+", resto[0]):   # tabela de níveis ("1899–1910 || 2 || ...")
                continue
            if re.search(r"(?i)not held|no champion|not completed", resto[0]):
                nada[temp] = resto[0]
                continue
            camp.setdefault(temp, resto[0])
            # na lista da Primera Nacional vem o placar da final antes do vice
            v = resto[2] if fonte == "nacional" and len(resto) > 2 else (resto[1] if len(resto) > 1 else "")
            if v:
                vice.setdefault(temp, v)
    return camp, vice, nada


def campeoes() -> dict[str, str]:
    return _ler()[0]


def vices() -> dict[str, str]:
    return _ler()[1]


def sem_campeao() -> dict[str, str]:
    return _ler()[2]
