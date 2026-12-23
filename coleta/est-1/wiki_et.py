"""Leitor dos jogos da Wikipédia em estoniano (o mata-mata de 1921 a 1928, est-1).

Os artigos ("1924. aasta Eesti jalgpalli meistrivõistluste 1. klass") trazem cada jogo num modelo "Jalgpallimatš
kokkupandav" (ou "Jalgpallimatš", 1928): kuupäev (data, "28. august" ou "25. september 1921"), aeg (hora),
meeskond1/meeskond2 (os clubes, com o link), tulemus (o placar "3 : 2"; "+ : -" é W.O.; "1 : 1 ([[Lisaaeg|la]])" teve prorrogação), väravad1/väravad2 (os autores, com o
modelo {{värav|minuto|pen.|minuto}}), staadion, asukoht (cidade), pealtvaatajaid (público) e kohtunik (árbitro). A seção do
artigo dá a fase ("Poolfinaalid", "Finaal"); a nota com "‡" depois do modelo explica o jogo.

Uso como biblioteca: jogos(texto, ano) -> [dict]
"""
from __future__ import annotations

import re
from datetime import date

MESES = {"jaanuar": 1, "veebruar": 2, "märts": 3, "aprill": 4, "mai": 5, "juuni": 6, "juuli": 7, "august": 8,
         "september": 9, "oktoober": 10, "november": 11, "detsember": 12}


def _fecha(txt: str, i: int) -> int:
    """O fim do modelo que começa em i (os "{{" e "}}" aninhados)."""
    d, k = 0, i
    while k < len(txt):
        if txt.startswith("{{", k):
            d += 1
            k += 2
        elif txt.startswith("}}", k):
            d -= 1
            k += 2
            if d == 0:
                return k
        else:
            k += 1
    return len(txt)


def _campos(bloco: str) -> dict[str, str]:
    """Os campos do modelo ("| kuupäev = 28. august"), com os modelos e links de dentro inteiros."""
    corpo = bloco[2:-2]
    partes, nivel, atual = [], 0, ""
    k = 0
    while k < len(corpo):
        if corpo.startswith("{{", k) or corpo.startswith("[[", k):
            nivel += 1
            atual += corpo[k:k + 2]
            k += 2
            continue
        if corpo.startswith("}}", k) or corpo.startswith("]]", k):
            nivel -= 1
            atual += corpo[k:k + 2]
            k += 2
            continue
        if corpo[k] == "|" and nivel == 0:
            partes.append(atual)
            atual = ""
        else:
            atual += corpo[k]
        k += 1
    partes.append(atual)
    res = {}
    for p in partes[1:]:
        if "=" in p:
            c, v = p.split("=", 1)
            res[c.strip()] = v.strip()
    return res


def _link(v: str) -> tuple[str | None, str]:
    """"[[Tallinna VS Sport]]" -> ("Tallinna VS Sport", "Tallinna VS Sport"); "[[A|B]]" -> ("A", "B")."""
    m = re.search(r"\[\[([^\]|]+)(?:\|([^\]]*))?\]\]", v or "")
    if not m:
        nome = re.sub(r"<[^>]+>|'''?", "", v or "").strip()
        return None, nome
    return m.group(1).strip(), (m.group(2) or m.group(1)).strip()


def _data(v: str, ano: int) -> str | None:
    """"28. august" (o ano da temporada) ou "25. september 1921"."""
    m = re.match(r"^\s*(\d{1,2})\.\s*([a-zõäöü]+)\s*(\d{4})?", v or "", flags=re.I)
    if not m or m.group(2).lower() not in MESES:
        return None
    try:
        return date(int(m.group(3) or ano), MESES[m.group(2).lower()], int(m.group(1))).isoformat()
    except ValueError:
        return None


def gols(v: str) -> list[tuple] | None:
    """Os autores de um lado: "[[Heinrich Paal]] {{värav|10||70}}<br>[[Vladimir Tell]] {{värav|63}}" -> [(Heinrich Paal, 10,
    None, normal), (Heinrich Paal, 70, ...), (Vladimir Tell, 63, ...)]. "??" é o minuto (ou o jogador) desconhecido: o
    minuto fica vazio; o jogador desconhecido torna o lado incompleto (None). "pen." marca o pênalti do minuto de antes."""
    v = re.sub(r"<!--.*?-->", "", v or "", flags=re.S).strip()
    if not v:
        return []
    res = []
    for item in re.split(r"<br\s*/?>", v):
        item = item.strip()
        if not item:
            continue
        # (o modelo da Wikipédia em inglês é o {{goal|21}}, às vezes um por gol: "{{goal|21}} {{goal|25}}")
        mv = re.findall(r"\{\{\s*(?:värav|goal)\s*\|(.*?)\}\}", item, flags=re.S)
        if not mv:
            return None
        nome = re.sub(r"\{\{.*?\}\}", "", item).strip()
        _, nome = _link(nome) if "[[" in nome else (None, nome)
        nome = re.sub(r"'''?", "", nome).strip()
        if not nome or "?" in nome:
            return None
        partes = [p.strip() for x in mv for p in re.sub(r"\[\[[^\]|]*\|([^\]]*)\]\]", r"\1", x).split("|")]
        minutos = []
        for p in partes:
            if re.fullmatch(r"\d{1,3}", p) or p in ("??", "?", "minut1"):
                minutos.append([int(p) if p.isdigit() else None, "normal"])
            elif re.fullmatch(r"(?i)pen\.?|penalti", p) and minutos:
                minutos[-1][1] = "penalti"
            elif re.fullmatch(r"(?i)o\.?v\.?|omavärav|og", p) and minutos:
                minutos[-1][1] = "contra"
        if not minutos:
            minutos = [[None, "normal"]]
        res += [(nome, mi, None, tp) for mi, tp in minutos]
    return res


def jogos(txt: str, ano: int) -> list[dict]:
    """Os jogos do artigo, na ordem, com a seção (a fase) e a nota "‡" de cada um."""
    secoes = [(m.start(), m.group(2).strip(), len(m.group(1))) for m in re.finditer(r"(?m)^(=+)\s*(.*?)\s*=+\s*$", txt)]
    res = []
    for m in re.finditer(r"\{\{\s*Jalgpallimatš(?:\s+kokkupandav)?\s*\n", txt):
        fim = _fecha(txt, m.start())
        c = _campos(txt[m.start():fim])
        secao = next((s for i, s, _ in reversed(secoes) if i < m.start()), "")
        secao2 = next((s for i, s, n in reversed(secoes) if i < m.start() and n == 2), "")   # (a seção de cima)
        a, na = _link(c.get("meeskond1", ""))
        b, nb = _link(c.get("meeskond2", ""))
        tul = c.get("tulemus", "")
        tul_l = re.sub(r"<sup>.*?</sup>", "", tul)
        pl = re.search(r"(\d+)\s*:\s*(\d+)", tul_l)
        wo = re.search(r"([+-])\s*:\s*([+-])", tul_l)
        # a nota "‡" (ou "*") logo depois do modelo, até o próximo modelo ou seção
        depois = txt[fim:]
        prox = re.search(r"(?m)\{\{\s*Jalgpallimatš|^=", depois)
        trecho = depois[:prox.start()] if prox else depois
        nota = None
        if "‡" in tul or re.search(r"(?m)^\*", trecho):
            nt = re.sub(r"<[^>]+>|'''?|\{\{.*?\}\}", "", trecho)
            nt = re.sub(r"\[\[[^\]|]*\|([^\]]*)\]\]|\[\[([^\]]*)\]\]", lambda x: x.group(1) or x.group(2), nt)
            nota = re.sub(r"\s+", " ", nt.replace("‡", "")).strip(" *-") or None
        pub = re.sub(r"\D", "", c.get("pealtvaatajaid", ""))
        res.append({"secao": secao, "secao2": secao2, "data": _data(c.get("kuupäev", ""), ano), "hora": c.get("aeg") or None,
                    "a": a, "na": na, "b": b, "nb": nb,
                    "gm": int(pl.group(1)) if pl else None, "gv": int(pl.group(2)) if pl else None,
                    "wo": (wo.group(1), wo.group(2)) if wo and not pl else None,
                    "vabapaase": bool(re.search(r"(?i)vabapääse", tul + c.get("meeskond2", ""))) or not b,
                    "la": bool(re.search(r"(?i)lisaaeg|\bla\b", tul)),
                    "gols": (gols(c.get("väravad1", "")), gols(c.get("väravad2", ""))),
                    "estadio": _link(c.get("staadion", ""))[1] or None, "cidade": _link(c.get("asukoht", ""))[1] or None,
                    "publico": int(pub) if pub else None, "arbitro": _link(c.get("kohtunik", ""))[1] or None,
                    "nota": nota})
    return res
