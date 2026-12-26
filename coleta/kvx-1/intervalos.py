"""Intervalo de datas nas rodadas da RSSSF (D-228, regra comum do Guilherme, 25/12/2026).

A página da temporada às vezes dá só os dias da rodada, não o de cada jogo: "Round 3 [Aug 13-15]", "[Nov 20,21]" solto
na margem, "[Apr 30, May 1]". A regra: o jogo sob intervalo fica SEM DATA, com a observação "data entre 20 e 21/11 (a
página dá só o intervalo)" (ou "data entre 30/11 e 01/12 (...)" quando atravessa o mês). Se outra fonte da coleta dá o
dia de cada jogo, fica esse dia; se ele cair fora do intervalo, a observação diz. Quando a outra fonte (o ogol) põe
todos os jogos do intervalo num dia só, esse é o dia da rodada, não o do jogo: o jogo fica sem data, como no cze-1
(D-228, RC5-129 e CZE1-002), e a observação diz o dia que o ogol dá.

A mesma cópia está em coleta/svn-1, bih-1, kvx-1 e alb-1 (as ligas da coleta Europa com intervalo nas rodadas da
RSSSF). Uso: blocos(texto, ano0, ini, fim) lê os blocos de intervalo do trecho da liga; aplicar(jogos, blocos, nomes,
fonte) casa os jogos do bloco com os do pacote (a mesma rodada e o mesmo par; o placar desempata) e aplica a regra.
"""
from __future__ import annotations

import re
from collections import Counter
from datetime import date

MESES = {m: i for i, m in enumerate("jan feb mar apr may jun jul aug sep oct nov dec".split(), 1)}
_M = r"(?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)[a-z]*\.?"
# "[Nov 20,21]", "[Oct 2-4]", "[Mar 25,26,28]", "[Sep 30, Oct 1]", "[Oct 30-Nov 1]" (o "and" de duas datas é de ida e
# volta da copa, e fica de fora: a liga não o usa)
INTERVALO = re.compile(rf"\[\s*({_M})\s*(\d{{1,2}})((?:\s*[-,]\s*(?:{_M}\s*)?\d{{1,2}})+)\s*\]")
DATA_1 = re.compile(rf"^\[\s*({_M})\s*(\d{{1,2}})\s*\]$")
# linha de jogo na margem: "Velenje      2-0 Dravograd", "Besa  2–0 Getoari", "Olimpik  - Travnik  1-1" e as sem placar
JOGO = re.compile(r"^(\S.*?)\s+(?:(\d+)\s*[-–:]\s*(\d+)|n/p|awd|abd)\s+(\S.*?)\s*(?:\[(.*?)\]?)?\s*$")
JOGO_TRACO = re.compile(r"^(\S.*?)\s+-\s+(\S.*?)\s+(\d+)\s*[-:]\s*(\d+)\b\s*(?:\[(.*?)\]?)?\s*$")


def _mes(s: str) -> int | None:
    return MESES.get(s[:3].lower())


def _dia(ano0: int, mes: int, dia: int) -> str | None:
    try:
        return date(ano0 + (1 if mes < 7 else 0), mes, dia).isoformat()
    except ValueError:
        return None


def intervalo_de(s: str, ano0: int) -> tuple[str, str] | None:
    """(1º dia, último dia) do intervalo entre colchetes em `s`; o ano é o da temporada de julho em diante e o seguinte
    antes de julho. None se não houver intervalo ou se um dia não existir."""
    m = INTERVALO.search(s)
    if not m:
        return None
    m1 = m2 = _mes(m.group(1))
    dias = re.findall(rf"(?:({_M})\s*)?(\d{{1,2}})", m.group(3))
    for palavra, _ in dias:
        if palavra:
            m2 = _mes(palavra)
    d1, d2 = _dia(ano0, m1, int(m.group(2))), _dia(ano0, m2, int(dias[-1][1]))
    return (d1, d2) if d1 and d2 and d1 < d2 else None


def dias_intervalo(iv: tuple[str, str]) -> str:
    """"20 e 21/11"; se atravessa o mês, "30/11 e 01/12"."""
    d1, d2 = date.fromisoformat(iv[0]), date.fromisoformat(iv[1])
    if (d1.year, d1.month) == (d2.year, d2.month):
        return f"{d1.day} e {d2.day}/{d2.month:02d}"
    return f"{d1.day:02d}/{d1.month:02d} e {d2.day:02d}/{d2.month:02d}"


def texto_intervalo(iv: tuple[str, str]) -> str:
    return f"data entre {dias_intervalo(iv)} (a página dá só o intervalo)"


def _limpo(s: str) -> str:
    return re.split(r"\s{2,}|\t", s.strip())[0].strip(" -")


def blocos(texto: str, ano0: int, ini: str | None = None, fim: str | None = None) -> list[dict]:
    """Os blocos de intervalo do trecho da liga (da linha que casa `ini`, ou do começo, até a que casa `fim`): [{"rodada",
    "iv", "cabecalho", "jogos": [{"a", "b", "gm", "gv", "data"}]}]. O cabeçalho começa na margem: "Round 3 [Aug 13-15]" ou
    "[Nov 20,21]" sozinho (a linha recuada entre colchetes é a dos autores dos gols). O bloco acaba no próximo cabeçalho
    de rodada ou de data. "data" é o dia próprio que a linha do jogo traz ("[Aug 7]" no fim), quando traz."""
    res, rodada, bloco, dentro = [], None, None, ini is None
    for l in texto.split("\n"):
        st = l.strip()
        if not st:
            continue
        if not dentro:
            dentro = bool(re.search(ini, l))
            continue
        if fim and re.search(fim, l):
            break
        if l[:1].isspace():
            continue   # (autores dos gols e continuação de nota)
        m = re.match(r"(?i)^round\s+(\d+|\?)\s*(.*)$", st)
        if m:   # ("Round ?": a rodada que a página não numera)
            rodada = int(m.group(1)) if m.group(1).isdigit() else None
            iv = intervalo_de(m.group(2), ano0) if m.group(2).startswith("[") else None
            bloco = {"rodada": rodada, "iv": iv, "cabecalho": st, "jogos": []} if iv else None
            if bloco:
                res.append(bloco)
            continue
        if re.match(rf"^\[\s*{_M}\s*\d", st):   # (também "[Nov 3?]", a data incerta: outro cabeçalho, acaba o bloco)
            iv = intervalo_de(st, ano0) if INTERVALO.fullmatch(st) else None
            bloco = {"rodada": rodada, "iv": iv, "cabecalho": st, "jogos": []} if iv else None
            if bloco:
                res.append(bloco)
            continue
        if bloco is None:
            continue
        if re.search(r"\d+\s+\d+\s+\d+\s+\d+\s+\d+\s*[-:]\s*\d+", st) or re.match(r"^-?\d+\.", st):
            bloco = None   # (linha de tabela: acabou a rodada)
            continue
        m = JOGO_TRACO.match(st)
        if m:
            a, b, gm, gv, nota = m.group(1), m.group(2), m.group(3), m.group(4), m.group(5)
        else:
            m = JOGO.match(st)
            if not m:
                if not re.search(r"\d", st) and len(st) <= 70 and not re.match(r"^[-=_ ]+$", st):
                    bloco = None   # (título de seção)
                continue
            a, gm, gv, b, nota = m.group(1), m.group(2), m.group(3), m.group(4), m.group(5)
        d = None
        md = DATA_1.match(f"[{(nota or '').split(',')[0].strip()}]") if nota else None
        if md:
            d = _dia(ano0, _mes(md.group(1)), int(md.group(2)))
        bloco["jogos"].append({"a": _limpo(a), "b": _limpo(b), "gm": int(gm) if gm else None,
                               "gv": int(gv) if gv else None, "data": d})
    return [b for b in res if b["jogos"]]


def _junta(obs: str | None, txt: str) -> str:
    return "; ".join(x for x in (obs, txt) if x)


def aplicar(jogos: list[dict], bls: list[dict], nomes, fonte: str = "ogol", chave_obs: str = "obs") -> tuple[Counter, list]:
    """Casa os jogos de cada bloco com os do pacote (`jogos`: dicts com "m", "v", "gm", "gv", "rodada", "data", "hora" e a
    observação em `chave_obs`) e aplica a D-228. `nomes(nome_da_rssf)` devolve o conjunto de chaves de clube possíveis.
    Devolve (contagem, jogos da RSSSF sem par). O jogo que perde a data guarda a de antes em "_data_ord" (para a ordem)."""
    n, sem_par, usados = Counter(), [], set()
    for bl in bls:
        lst = []
        for g in bl["jogos"]:
            if g["data"]:
                n["com o dia na própria linha"] += 1
                continue
            A, B = nomes(g["a"]), nomes(g["b"])

            def cand(m_, v_, placar):
                c_ = [j for j in jogos if id(j) not in usados and (bl["rodada"] is None or j.get("rodada") == bl["rodada"])
                      and j["m"] in m_ and j["v"] in v_]
                if g["gm"] is None:   # (o jogo sem placar na página, "abd" ou "n/p", só casa com o sem placar no pacote)
                    return [j for j in c_ if j["gm"] is None or j.get("especial")]
                if len(c_) > 1:
                    c_ = [j for j in c_ if (j["gm"], j["gv"]) == placar] or c_
                return c_
            c = cand(A, B, (g["gm"], g["gv"]))
            if not c and g["gm"] is not None:   # (o mando ao contrário na página, com o mesmo placar visto de cada clube)
                c = [j for j in cand(B, A, (g["gv"], g["gm"])) if (j["gm"], j["gv"]) == (g["gv"], g["gm"])]
            if len(c) != 1 and g["gm"] is None:
                n["sem placar na página, sem par no pacote (abandonado e jogado de novo)"] += 1
                continue
            if len(c) != 1:
                sem_par.append(f"rodada {bl['rodada']} {bl['cabecalho']}: {g['a']} x {g['b']} ({len(c)} candidatos)")
                continue
            usados.add(id(c[0]))
            lst.append(c[0])
        com_data = [j for j in lst if j.get("data")]
        dias = {j["data"] for j in com_data}
        rodada_toda = len(com_data) > 1 and len(dias) == 1
        for j in lst:
            n["sob intervalo"] += 1
            iv = bl["iv"]
            if not j.get("data"):
                j[chave_obs] = _junta(j.get(chave_obs), texto_intervalo(iv))
                n["sem data"] += 1
            elif rodada_toda:
                d = date.fromisoformat(j["data"])
                j[chave_obs] = _junta(j.get(chave_obs), f"{texto_intervalo(iv)}; o {fonte} põe os {len(com_data)} jogos do "
                                                        f"intervalo em {d.day:02d}/{d.month:02d}/{d.year}, o dia da rodada")
                j["_data_ord"], j["data"], j["hora"] = j["data"], None, None
                n["sem data"] += 1
                n[f"sem data (o {fonte} põe a rodada num dia só)"] += 1
            elif not iv[0] <= j["data"] <= iv[1]:
                j[chave_obs] = _junta(j.get(chave_obs), f"a RSSSF dá só o intervalo (entre {dias_intervalo(iv)}); a data do "
                                                        f"{fonte}, que fica, cai fora dele")
                n["data exata de outra fonte"] += 1
                n["fora do intervalo"] += 1
            else:
                n["data exata de outra fonte"] += 1
    return n, sem_par
