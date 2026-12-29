"""Segunda fonte do campeão e do vice da bol-2 (docstring corrigida em 25/12/2026, BOL2-023; o código veio da per-2): a ficha ("campeón" ou "primero", "subcampeón" ou "segundo") da página de cada temporada
da Wikipédia em espanhol (data/coleta/bol-2/wikipedia/es_<chave>.txt).

Uso: campeoes() -> {temporada: campeão}; vices() -> {temporada: vice}; python coleta/bol-2/campeoes_wiki.py (lista)
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
from edicoes import EDICOES, PASTA_DADOS  # noqa: E402


def _ficha(chave: str, campo: str) -> str:
    arq = PASTA_DADOS / "wikipedia" / f"es_{chave}.txt"
    if not arq.exists():
        return ""
    t = arq.read_text(encoding="utf-8")
    # ([ \t]* e não \s*: com o campo vazio, \s* pulava para a linha de baixo, 2018)
    m = re.search(rf"^\|[ \t]*{campo}[ \t]*=[ \t]*(.*)$", t, re.M | re.I)
    if not m:
        return ""
    # ven-2: o escudo antes do nome ("[[Archivo:...|15px]]") sai
    v = re.sub(r"\[\[(?:Archivo|File|Imagen):[^\]]*\]\]", " ", m.group(1))
    v = re.sub(r"\{\{bandera\|[^}]*\}\}|\{\{[^{}]*\}\}|<ref.*?(</ref>|/>)|<[^>]+>|\(.*?\)", " ", v)
    links = re.findall(r"\[\[(?:[^\]|]*\|)?([^\]]*)\]\]", v)
    return (links[0] if links else re.sub(r"[\[\]{}'|]", " ", v)).strip()


def _chave(temporada: str) -> str:
    """Página da ficha: a da edição (chave_wiki: 1997 Apertura e Clausura, Transición de 2013 e 2017) ou a temporada."""
    e = next((x for x in EDICOES if x.temporada == temporada), None)
    return (e.chave_wiki or e.wiki or temporada.replace("/", "-")) if e else temporada.replace("/", "-")


def campeoes() -> dict[str, str]:
    return {e.temporada: c for e in EDICOES if (c := _ficha(_chave(e.temporada), "campeón") or _ficha(_chave(e.temporada), "primero"))}


def vices() -> dict[str, str]:
    saida = {}
    for e in EDICOES:
        v = _ficha(_chave(e.temporada), "subcampeón") or _ficha(_chave(e.temporada), "segundo")
        if v:
            saida[e.temporada] = v
    return saida


def artilheiros() -> dict[str, tuple[str, list[str], int]]:
    """ven-2: o artilheiro da temporada pela ficha ("est_nombre1 = Goleador", "est1 = [[José Morr]] (12)<br/>[[Unión Lara FC]]
    <br/>[[Portuguesa]]"): {temporada: (jogador, [clubes como na ficha], gols)}. A ficha traz o dado de 2002/03 a 2016."""
    saida = {}
    for e in EDICOES:
        arq = PASTA_DADOS / "wikipedia" / f"es_{_chave(e.temporada)}.txt"
        if not arq.exists():
            continue
        t = arq.read_text(encoding="utf-8")
        rot = re.search(r"^\|[ \t]*est_nombre1[ \t]*=[ \t]*(.*)$", t, re.M)
        val = re.search(r"^\|[ \t]*est1[ \t]*=[ \t]*(.*)$", t, re.M)
        if not (rot and val and re.search(r"goleador", rot.group(1), re.I)):
            # per-2: o campo "goleador = [[Juan Luna Custodio|Juan Luna]] (18)" (sem o clube)
            val = re.search(r"^\|[ \t]*goleador[ \t]*=[ \t]*(.*\S.*)$", t, re.M)
            if not val:
                continue
        links = [(alvo, (txt or alvo).strip()) for alvo, txt in re.findall(r"\[\[([^\]|]+)(?:\|([^\]]*))?\]\]", val.group(1))]
        gols = re.search(r"\]\]\s*\((\d+)\)", val.group(1))
        if links and gols:
            saida[e.temporada] = (links[0][1], [x[1] for x in links[1:]], int(gols.group(1)))
    return saida


def _nome(cel: str) -> str:
    """Nome do jogador numa célula da Wikipédia: sem a bandeira, as notas e as marcas; o texto do link, se houver."""
    v = re.sub(r"<ref.*?(</ref>|/>|$)", " ", cel)
    v = re.sub(r"\{\{bandera\|[^}]*\}\}|\{\{[^{}]*\}\}|<[^>]+>|\(.*?\)", " ", v, flags=re.I)
    links = re.findall(r"\[\[(?:[^\]|]*\|)?([^\]]*)\]\]", v)
    return re.sub(r"\s+", " ", (links[0] if links else re.sub(r"[\[\]{}'|]", " ", v))).strip(" '")


def goleadores_lista() -> dict[str, tuple[str, int]]:
    """BOL2-019 (25/12/2026): a coluna do goleador da lista de campeões do artigo "Copa Simón Bolívar (ascenso)" da
    Wikipédia em espanhol (data/coleta/bol-2/wikipedia/es_ascenso.txt, o wikitexto que a revisão baixou em 16/12/2026,
    data/cache/revisao/BOL2/es_ascenso.json): {temporada: (jogador, gols)}, só as linhas com "(N goles)"."""
    arq = PASTA_DADOS / "wikipedia" / "es_ascenso.txt"
    if not arq.exists():
        return {}
    saida = {}
    for l in arq.read_text(encoding="utf-8").splitlines():
        cel = l.split("||")
        if len(cel) < 8 or not re.match(r"^\|\d+\.", cel[0]):
            continue
        tm = re.search(r"(\d{4}(?:/\d{2})?)\]?\]?\s*$", re.sub(r"\[\[[^\]|]*\|", "", cel[1]).strip())
        g = re.search(r"\((\d+) goles\)", cel[7])
        if tm and g:
            saida[tm.group(1)] = (_nome(cel[7].split("(")[0]), int(g.group(1)))
    return saida


def goleador_temporada(temporada: str) -> tuple[str, str, int] | None:
    """BOL2-019: o 1º da seção "Goleadores" da página da temporada (Wikipédia es), ou o campo "maximo_goleador" da ficha:
    (jogador, clube como na página, gols). Células numa linha só ("| X || Clube || 14") ou uma por linha."""
    arq = PASTA_DADOS / "wikipedia" / f"es_{_chave(temporada)}.txt"
    if not arq.exists():
        return None
    t = arq.read_text(encoding="utf-8")
    ficha = None
    if m := re.search(r"^\|[ \t]*maximo_goleador[ \t]*=[ \t]*(.*\S.*)$", t, re.M):
        if g := re.search(r"\((\d+)\)", m.group(1)):
            clube = re.findall(r"\[\[(?:[^\]|]*\|)?([^\]]*)\]\]", m.group(1)[g.end():])
            ficha = (_nome(m.group(1)[:g.start()]), (clube[-1] if clube else ""), int(g.group(1)))
    m = re.search(r"^=+\s*Goleadores\s*=+\s*$", t, re.M)
    if not m:
        return ficha
    cels: list[str] = []
    for l in t[m.end():].splitlines():
        s = l.strip()
        if s.startswith("|}") or s.startswith("=="):
            break
        if s.startswith("|-"):
            if cels:
                break
            continue
        if s.startswith("|") and not s.startswith("|+"):
            cels += [c.split("|")[-1] if re.match(r"\s*align\s*=", c) else c for c in s[1:].split("||")]
    if len(cels) < 3:
        return ficha
    gols = next((int(re.sub(r"\D", "", c)) for c in cels[2:] if re.fullmatch(r"\s*'*\s*\d+\s*'*\s*", c)), None)
    if gols is None:
        return ficha
    cl = re.sub(r"\[\[(?:Archivo|File):[^\]]*\]\]", "", cels[1])
    secao = (_nome(cels[0]), _nome(cl), gols)
    # a ficha sem o clube (2022): o clube da seção, se ela der o mesmo jogador e os mesmos gols
    if ficha and not ficha[1] and secao[2] == ficha[2] and secao[0] == ficha[0]:
        return secao
    return ficha or secao


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    c, v = campeoes(), vices()
    for e in EDICOES:
        print(f"{e.temporada:8s} {c.get(e.temporada, '-'):35s} {v.get(e.temporada, '-')}")
