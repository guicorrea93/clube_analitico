"""Leitor da copa Svenska Mästerskapet (1896-1925) na Wikipédia em sueco ("Svenska mästerskapet i fotboll 1912").

Cada jogo está num modelo {{Resultat |datum = 14 juni 1912 |lag1 = [[GAIS]] |resultat = 2 – 1 |lag2 = [[IK Wega]] |efl =
|arena = ?, [[Göteborg]] |publik = |domare = }}, debaixo da seção da fase ("===Kvalomgång 1===", "===Semifinaler===",
"=== Final ==="). W.O.: "([[Walk over|w.o.]])" depois do clube que venceu, sem placar ("resultat =  – "). Prorrogação:
"efl = ja". O jogo seguinte do mesmo par na mesma fase é o jogo de desempate (omspel).
"""
from __future__ import annotations

import re
from pathlib import Path

MESES = {m: i for i, m in enumerate(["januari", "februari", "mars", "april", "maj", "juni", "juli", "augusti", "september",
                                     "oktober", "november", "december"], 1)}


def _fecha(s: str, i: int) -> int:
    """Fim do modelo que abre em s[i] ("{{"), contando os aninhados."""
    n = 0
    k = i
    while k < len(s):
        if s.startswith("{{", k):
            n += 1
            k += 2
        elif s.startswith("}}", k):
            n -= 1
            k += 2
            if n == 0:
                return k
        else:
            k += 1
    return len(s)


def _campos(bloco: str) -> dict[str, str]:
    """Campos de primeiro nível do modelo (os "|" dentro de [[...]] e {{...}} não separam)."""
    corpo = bloco[2:-2]
    partes, atual, prof = [], "", 0
    k = 0
    while k < len(corpo):
        dois = corpo[k:k + 2]
        if dois in ("{{", "[["):
            prof += 1
            atual += dois
            k += 2
            continue
        if dois in ("}}", "]]"):
            prof -= 1
            atual += dois
            k += 2
            continue
        if corpo[k] == "|" and prof == 0:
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
            res[c.strip().lower()] = v.strip()
    return res


def _sem_refs(s: str) -> str:
    s = re.sub(r"<ref[^>/]*/>", "", s)
    return re.sub(r"<ref[^>]*>.*?</ref>", "", s, flags=re.S)


def clube(cel: str) -> tuple[str | None, str, bool]:
    """(alvo do link, nome visível, venceu por W.O.)."""
    s = _sem_refs(cel)
    wo = bool(re.search(r"(?i)walk ?over|w\.o\.", s))
    s = re.sub(r"\(\s*\[\[[^\]]*(?:walk ?over|w\.o\.)[^\]]*\]\]\s*\)", "", s, flags=re.I)
    m = re.search(r"\[\[([^\]|]+)(?:\|([^\]]*))?\]\]", s)
    if not m:
        nome = re.sub(r"\{\{[^{}]*\}\}|'''?|\(.*?\)", "", s).strip()
        return None, nome, wo
    return m.group(1).strip(), (m.group(2) or m.group(1)).strip(), wo


def data_iso(s: str, ano: int) -> str | None:
    s = re.sub(r"\[\[|\]\]", "", _sem_refs(s or ""))
    m = re.search(r"(\d{1,2})\s+([a-zåäö]+)(?:\s+(\d{4}))?", s.lower())
    if not m or m.group(2) not in MESES:
        m2 = re.search(r"Sportdatum\|(\d{4})\|(\d{1,2})\|(\d{1,2})", s)
        return f"{m2.group(1)}-{int(m2.group(2)):02d}-{int(m2.group(3)):02d}" if m2 else None
    return f"{m.group(3) or ano}-{MESES[m.group(2)]:02d}-{int(m.group(1)):02d}"


def _inteiro(s: str) -> int | None:
    m = re.search(r"\d[\d\s ]*", re.sub(r"<[^>]+>", "", _sem_refs(s or "")))
    return int(re.sub(r"\D", "", m.group(0))) if m else None


def jogos(texto: str, ano: int) -> list[dict]:
    """Jogos da página, na ordem, com a fase pela seção mais próxima acima."""
    res = []
    # o título da seção pode ter uma nota com "=" dentro ("===Semifinaler<ref>{{webbref|url=...}}</ref>===", 1919; SWE1-001)
    secoes = [(m.start(), _sem_refs(m.group(2)).strip()) for m in re.finditer(r"^(={2,4})(?!=)\s*(.+?)\s*\1\s*$", texto, re.M)]
    for m in re.finditer(r"\{\{\s*Resultat(?: med trupp)?\s*(?=\|)", texto):   # (não o "Resultat med trupp/fotboll")
        bloco = texto[m.start():_fecha(texto, m.start())]
        c = _campos(bloco)
        fase = next((n for p, n in reversed(secoes) if p < m.start()), "")
        am, nm, wm = clube(c.get("lag1", ""))
        av, nv, wv = clube(c.get("lag2", ""))
        pl = re.search(r"(\d+)\s*[–-]\s*(\d+)", _sem_refs(c.get("resultat", "")))
        # autores: "[[Bror Carlsson|Carlsson]] {{mål|9}}", "{{mål|33|str}}" (pênalti), "{{mål|50|sm}}" (contra)
        gols = []
        for k in ("mål1", "mål2"):
            lista = []
            for alvo, args in re.findall(r"\[\[([^\]|]*)(?:\|[^\]]*)?\]\]\s*\{\{\s*mål\s*\|([^{}]*)\}\}", _sem_refs(c.get(k, ""))):
                a = [x.strip() for x in args.split("|")]
                mi = re.match(r"(\d+)(?:\+(\d+))?", a[0] if a else "")
                n = re.sub(r"\s*\([^)]*\)$", "", alvo).strip()   # o nome do artigo, sem "(fotbollsspelare)"
                lista.append((n, int(mi.group(1)) if mi else None, int(mi.group(2)) if mi and mi.group(2) else None,
                              "penalti" if "str" in a[1:] else "contra" if {"sm", "självmål"} & set(a[1:]) else "normal"))
            gols.append(lista)
        res.append({"fase_sv": fase, "data": data_iso(c.get("datum", ""), ano), "am": am, "nm": nm, "av": av, "nv": nv,
                    "gm": int(pl.group(1)) if pl else None, "gv": int(pl.group(2)) if pl else None,
                    "gols": gols, "wo": "dois" if wm and wv else "m" if wm else "v" if wv else None, "prorrogacao": c.get("efl", "").lower() in ("ja", "yes", "j"),
                    "arena": re.sub(r"\[\[(?:[^\]|]*\|)?([^\]]*)\]\]", r"\1", _sem_refs(c.get("arena", ""))).strip(" ?,") or None,
                    "publico": _inteiro(c.get("publik", "")), "arbitro": re.sub(
                        r"\[\[(?:[^\]|]*\|)?([^\]]*)\]\]", r"\1", _sem_refs(c.get("domare", ""))).strip() or None})
    return res


def ler(arq: Path, ano: int) -> list[dict]:
    return jogos(arq.read_text(encoding="utf-8"), ano)
