"""Wikipédia russa (e ucraniana) como 3ª fonte da ex-URSS: as páginas de temporada (tabela, matriz de resultados e a
seção "Изменения"), em wikitexto.

Revisão de 26/12/2026 (parecer do lote 1, item 8): a Wikipédia ru tem, para as 9 ligas da antiga URSS, a tabela final de
cada temporada (modelo "ФТ-команда", wikitable com И/В/Н/П/Мячи/О ou o módulo Sports table), a matriz de resultados
(linha = mandante, convenção que bateu 100% onde houve como conferir: geo-1 1994/95 e 1995/96) e a seção "Изменения" (quem
saiu e por quê). Os leitores vêm dos scripts da revisão (revisao/KAZ1/ruwiki_tabelas.py e ruwiki_matriz.py), juntos aqui.

Uso:
    import wiki_ru
    w = wiki_ru.wikitexto_cache("Чемпионат Казахстана по футболу 1996", DADOS / "wikipedia_ru" / "1996.txt")
    tbs = wiki_ru.tabelas(w)          # [[{"pos", "alvo", "rot", "j", "v", "e", "d", "gp", "gc", "pts"}, ...], ...]
    mats = wiki_ru.matrizes(w)        # [[(alvo, rótulo, [células]), ...], ...] (linha = mandante)
    jogos = wiki_ru.jogos_matriz(mats[0])   # [{"m": alvo, "v": alvo, "gm", "gv", "wo": dict | None, "celula"}]
    saidas = wiki_ru.mudancas(w)      # = rebaixados.mudancas_wiki (a página da temporada SEGUINTE)
    mapa = wiki_ru.casar_por_numeros(tbs, classificacao)   # {alvo: chave do clube}, pelos números V/E/D/GP/GC
"alvo" é o título do artigo do clube na ru (o link): é a chave estável para casar com o cadastro (casar_por_numeros vota
pelos números da classificação de todas as temporadas). O título da página da temporada: titulo_temporada(base, t)
("Чемпионат Казахстана по футболу " + "1996"; "1992/93" -> "1992/1993"; "1999/00" -> "1999/2000").
Respeite o site: wikitexto_cache guarda a página e só baixa o que falta (wikipedia.wikitexto espera 3 s e trata o 429).
"""
from __future__ import annotations

import re
from collections import Counter, defaultdict
from pathlib import Path

import fora_de_campo
import rebaixados
import wiki_tabela


def titulo_temporada(base: str, temporada: str) -> str:
    """"1996" -> base + "1996"; "1992/93" -> base + "1992/1993"; "1999/00" -> base + "1999/2000"."""
    t = temporada.strip()
    m = re.fullmatch(r"(\d{4})/(\d{2})", t)
    if m:
        a = int(m.group(1))
        t = f"{a}/{a + 1}"
    return base + t


def wikitexto_cache(titulo: str, arq: Path, lingua: str = "ru") -> str | None:
    """O wikitexto da página (com o redirecionamento), guardado em `arq` (use data/coleta/<slug>/wikipedia_ru/); só baixa
    o que não está guardado. Página que não existe: grava um arquivo vazio e devolve None."""
    arq = Path(arq)
    if arq.exists():
        t = arq.read_text(encoding="utf-8")
        return t or None
    import wikipedia
    t = wikipedia.wikitexto(lingua, titulo)
    arq.parent.mkdir(parents=True, exist_ok=True)
    arq.write_text(t or "", encoding="utf-8")
    return t


def limpa(c: str) -> str:
    c = re.sub(r"<ref[^>]*/>", "", c)
    c = re.sub(r"<ref[^>]*>.*?</ref>", "", c, flags=re.S)
    c = re.sub(r"\{\{(?:comment|Comment|abbr|Comment2)\|([^|}]*)\|[^}]*\}\}", r"\1", c)
    c = re.sub(r"'''?", "", c)
    c = re.sub(r"<[^>]+>", "", c)
    return c.strip()


def link(c: str) -> tuple[str | None, str]:
    """(título do artigo, rótulo) do 1º link que não é de arquivo; sem link, (None, o texto)."""
    for m in re.finditer(r"\[\[([^|\]]+)(?:\|([^\]]+))?\]\]", c):
        if not m.group(1).startswith(("Файл", "File", "Изображение", "Image")):
            return m.group(1).strip(), (m.group(2) or m.group(1)).strip()
    return None, limpa(c)


def _separa(corpo: str) -> list[str]:
    partes, prof, cur = [], 0, ""
    for ch in corpo:
        if ch in "[{":
            prof += 1
        if ch in "]}":
            prof -= 1
        if ch == "|" and prof == 0:
            partes.append(cur)
            cur = ""
        else:
            cur += ch
    partes.append(cur)
    return partes


def _num(s: str | None) -> int | None:
    s = re.sub(r"[^\d\-−–]", "", (s or "").replace("−", "-").replace("–", "-"))
    s = s.lstrip("-") if s.count("-") > 1 else s
    return int(s) if re.fullmatch(r"-?\d+", s) else None


_CEL_ATTR = re.compile(r'^\s*(?:(?:style|align|bgcolor|class|width|rowspan|colspan)\s*=\s*"?[^|"]*"?\s*)+\|(?!\|)')
_NORM = {"O": "О", "Очки": "О", "ГЗ": "Заб", "ГП": "Проп", "Команда": "Клуб", "Игры": "И", "Р/М": "Мячи", "Мячи": "Мячи",
         "М": "Мячи", "Г": "Мячи", "Клуб": "Клуб", "Очк": "О"}


def tabelas(w: str) -> list[list[dict]]:
    """As tabelas de classificação da página: o modelo ФТ-команда (entre ФутболТаблица e ФутболТаблицаКонец), as
    wikitables com И, В, Н, П, Мячи (ou Заб/Проп) e О, e o módulo Sports table (pelo wiki_tabela). Cada linha:
    {"pos", "alvo" (artigo), "rot" (rótulo), "j", "v", "e", "d", "gp", "gc", "pts"} (pts None quando a tabela não tem)."""
    out, bloco = [], []
    for m in re.finditer(r"\{\{ФутболТаблица(?:Конец)?[^}]*\}\}|\{\{ФТ-команда\|((?:[^{}]|\{\{[^{}]*\}\})*)\}\}", w):
        s = m.group(0)
        if s.startswith("{{ФутболТаблица"):
            if bloco:
                out.append(bloco)
            bloco = []
            continue
        partes = _separa(m.group(1))
        pos = _num(partes[0])
        alvo, rot = link(partes[1]) if len(partes) > 1 else (None, "")
        nums = [_num(p) for p in partes[2:] if "=" not in p]
        nums = [n for n in nums if n is not None]
        pts = [p for p in partes if p.strip().startswith("очки=")]
        if len(nums) >= 5 and alvo:
            v, e, d, gp, gc = nums[:5]
            pt = _num(pts[0].split("=", 1)[1]) if pts else None
            bloco.append(dict(pos=pos, alvo=alvo, rot=rot, j=v + e + d, v=v, e=e, d=d, gp=gp, gc=gc, pts=pt))
    if bloco:
        out.append(bloco)
    for tb in re.findall(r"\{\|(.*?)\n\|\}", w, re.S):
        linhas = tb.split("\n")
        heads = []
        for l in linhas:
            if l.startswith("!"):
                for x in re.split(r"!!|\|\|", l[1:]):
                    x = x.replace("'''", "")
                    if "|" in x and "[[" not in x and "{{" not in x:
                        x = x.split("|")[-1]
                    x = limpa(x)
                    heads.append(_NORM.get(x, x))
            elif l.startswith("|-") and heads:
                break
        if "И" not in heads or "О" not in heads or "Клуб" not in heads:
            continue
        i_c = heads.index("Клуб")
        rows = []
        for lin in re.split(r"\n\|-[^\n]*", tb)[1:]:
            lin = lin.strip()
            if not lin.startswith("|"):
                continue
            cel = [_CEL_ATTR.sub("", c) for c in re.split(r"\|\||\n\|", lin[1:])]
            if len(cel) < heads.index("О") + 1:
                continue
            d = {h: limpa(cel[k]) for k, h in enumerate(heads) if k < len(cel)}
            try:
                if "Мячи" in d:
                    gp, gc = re.split(r"[-–:—]", re.sub(r"\s", "", d["Мячи"]))[:2]
                else:
                    gp, gc = d.get("ЗМ") or d.get("Заб"), d.get("ПМ") or d.get("Проп")
                r = dict(j=_num(d["И"]), v=_num(d["В"]), e=_num(d["Н"]), d=_num(d["П"]), gp=_num(gp), gc=_num(gc),
                         pts=_num(d["О"]))
            except (KeyError, ValueError):
                continue
            if None in (r["j"], r["v"], r["e"], r["d"], r["gp"], r["gc"]):
                continue
            alvo, rot = link(cel[i_c])
            if not alvo:
                continue
            pos = None
            for k, v in {"Gold": 1, "Silver": 2, "Bronze": 3}.items():
                if k in cel[0] and ("Файл" in cel[0] or "File" in cel[0]):
                    pos = v
            if pos is None:
                pos = _num(limpa(cel[0]).split("|")[-1])
            r.update(pos=pos, alvo=alvo, rot=rot)
            rows.append(r)
        if rows:
            out.append(rows)
    for tb in wiki_tabela.tabelas(w):   # o módulo Sports table (os modelos "Шаблон:Таблица ..." desde 2015/16)
        rows = []
        for x in tb["times"]:
            alvo, rot = link(x["nome_wiki"])
            if None in (x["vitorias"], x["empates"], x["derrotas"], x["gols_pro"], x["gols_contra"]):
                continue
            pv = tb["pontos_vitoria"]
            rows.append(dict(pos=x["posicao"], alvo=alvo or x["nome"], rot=rot or x["nome"],
                             j=x["vitorias"] + x["empates"] + x["derrotas"], v=x["vitorias"], e=x["empates"],
                             d=x["derrotas"], gp=x["gols_pro"], gc=x["gols_contra"],
                             pts=x["vitorias"] * pv + x["empates"] + (x["ajuste"] or 0)))
        if rows:
            out.append(rows)
    return out


def matrizes(w: str, minimo: int = 6) -> list[list[tuple[str, str, list[str]]]]:
    """As matrizes de resultados: as wikitables com as colunas numeradas 1..N (ou com as siglas), uma linha por clube.
    Cada matriz: [(alvo, rótulo, [células da linha, na ordem das colunas])]; linha = mandante."""
    out = []
    for tb in re.findall(r"\{\|(.*?)\n\|\}", re.sub(r"<!--.*?-->", "", w, flags=re.S), re.S):
        heads = []
        for l in tb.split("\n"):
            if l.startswith("!"):
                for x in re.split(r"!!|\|\|", l[1:]):
                    x = x.replace("'''", "")
                    if "|" in x and "[[" not in x:
                        x = x.split("|")[-1]
                    heads.append(limpa(x))
            elif l.startswith("|-") and heads:
                break
        # colunas numeradas (1..N, também dentro da tabela de classificação: geo-1) ou com as siglas dos clubes ("АКТ",
        # "АСТ"...: kaz-1); ГЗ, ГП, РМ... são colunas da classificação, não siglas
        nums = [k for k, h in enumerate(heads) if re.fullmatch(r"\d+", h)]
        if len(nums) < minimo:
            nums = [k for k, h in enumerate(heads) if re.fullmatch(r"[A-ZА-ЯЁІЇЄҐƏ0-9]{2,5}", h)
                    and h not in ("ГЗ", "ГП", "ЗМ", "ПМ", "РМ", "РГ", "ИО")]
        if len(nums) < minimo:
            continue
        linhas = []
        for lin in re.split(r"\n\|-[^\n]*", tb)[1:]:
            lin = lin.strip()
            if not lin.startswith("|"):
                continue
            cel = [_CEL_ATTR.sub("", c) for c in re.split(r"\|\||\n\|", lin[1:])]
            alvo = rot = None
            ic = None
            for k, c in enumerate(cel[:nums[0] + 1]):
                a, r = link(c)
                if a:
                    alvo, rot, ic = a, r, k
            if not alvo:
                continue
            desloc = nums[0] - (ic + 1)   # as células da matriz começam na coluna do "1"
            vals = cel[ic + 1 + max(desloc, 0): ic + 1 + max(desloc, 0) + len(nums)]
            linhas.append((alvo, rot, vals))
        if len(linhas) >= minimo:
            out.append(linhas)
    return out


def jogos_matriz(matriz: list[tuple[str, str, list[str]]]) -> list[dict]:
    """Os jogos de uma matriz (linha = mandante, coluna k = o clube da linha k): uma célula pode ter vários placares (3 e
    4 turnos). W.O. pela célula ("+:-", "-:+", "[[Walkover|3–0]]") pelo fora_de_campo.celula: gm/gv None e "wo" preenchido
    quando não há placar escrito."""
    res = []
    alvos = [a for a, _, _ in matriz]
    for i, (a, _, vals) in enumerate(matriz):
        for k, v in enumerate(vals):
            if k == i or k >= len(alvos):
                continue
            bruto = limpa(v)
            wo = fora_de_campo.celula(v) or fora_de_campo.celula(bruto)
            placares = re.findall(r"(\d+)\s*[:\-–]\s*(\d+)", bruto)
            if wo and not placares:
                res.append({"m": a, "v": alvos[k], "gm": None, "gv": None, "wo": wo, "celula": bruto})
            for g1, g2 in placares:
                res.append({"m": a, "v": alvos[k], "gm": int(g1), "gv": int(g2), "wo": wo, "celula": bruto})
    return res


def mudancas(w: str) -> list[dict]:
    """A seção "Изменения" (ver rebaixados.mudancas_wiki): use a página da temporada SEGUINTE."""
    return rebaixados.mudancas_wiki(w)


def casar_por_numeros(tabelas_por_temporada: dict[str, list[list[dict]]], classificacao: list[dict]) -> dict[str, str]:
    """{alvo: chave do clube} votando pelos números (V, E, D, GP, GC) de cada linha das tabelas ru contra as linhas da
    classificacao_final do pacote (ou do importador: dicts com temporada, clube, vitorias, empates, derrotas, gols_pro,
    gols_contra), em todas as temporadas. Alvo sem voto fica de fora (o importador casa à mão ou pelo cadastro)."""
    por_t = defaultdict(list)
    for p in classificacao:
        try:
            por_t[p["temporada"]].append(((int(p["vitorias"]), int(p["empates"]), int(p["derrotas"]), int(p["gols_pro"]),
                                           int(p["gols_contra"])), p["clube"]))
        except (ValueError, TypeError, KeyError):
            continue
    voto = defaultdict(Counter)
    for t, tbs in tabelas_por_temporada.items():
        for tb in tbs:
            for r in tb:
                ns = (r["v"], r["e"], r["d"], r["gp"], r["gc"])
                cands = [c for n, c in por_t.get(t, []) if n == ns]
                if len(cands) == 1:
                    voto[r["alvo"]][cands[0]] += 1
    return {a: c.most_common(1)[0][0] for a, c in voto.items()}
