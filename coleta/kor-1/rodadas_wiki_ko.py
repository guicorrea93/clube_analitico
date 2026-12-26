"""Rodada dos jogos da liga de 1984 a 2012 pelo calendário da Wikipédia em coreano (decisão D-252 do Guilherme, 26/12/2026).

Antes de 2013 o portal da K League não dá a rodada. As páginas "NNNN년 K리그의 경기 결과" (cache em
data/cache/wikipedia-ko-kor-1/, baixar_wikipedia.py --ko) dão os jogos de cada ano por rodada ("== 1라운드 =="; em 1984 o
campo "라운드 = 전기 1R" de cada jogo, porque as seções são as séries de cada cidade), com o jogo adiado na rodada original
(ele fica nela, como o site oficial faz de 2013 em diante). Na amostra da revisão (revisao/RC6/AS9/kor_rodada.py) a rodada
da Wikipédia em coreano bateu com a do transfermarkt nos 570 jogos que casaram (2000, 2003, 2009).

Casamento com os jogos do portal, ano a ano: o nome do clube na Wikipédia vai ao clube do pacote pelos jogos do mesmo dia e
placar (únicos no ano); depois cada jogo da Wikipédia vai ao jogo do portal do mesmo turno (전기/춘계 = 1º turno,
후기/추계 = 2º turno; 2012: 정규리그 = Liga, 스플릿 리그 = Grupos finais) com o mesmo mandante e visitante: o do mesmo dia;
se não houver, o do mesmo placar mais perto (até 7 dias); se não, o mais perto (até 3 dias). Onde a página erra um dos
clubes (2004, 2006, 2009, 2011, 2012: um clube trocado, o outro clube, o dia e o placar iguais ao portal) ou troca o mando
(1984), vale o jogo do portal do mesmo dia e placar com um clube em comum, se for um só. Jogo repetido na página (2011) conta
uma vez. Onde a Wikipédia não tem o jogo, fica a rodada de antes (a ordem do jogo de cada clube, importar.rodadas_por_ordem).
"""
from __future__ import annotations

import re
import urllib.parse
from collections import Counter, defaultdict
from datetime import date
from functools import lru_cache
from pathlib import Path

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parent.parent
CACHE = RAIZ / "data" / "cache" / "wikipedia-ko-kor-1"
ANOS = range(1984, 2013)
TURNO = {"전기리그": "1º turno", "춘계리그": "1º turno", "후기리그": "2º turno", "추계리그": "2º turno",
         "정규리그": "Liga", "스플릿리그": "Grupos finais"}


def _nome(s: str) -> str:
    m = re.search(r"\[\[([^|\]]+)(?:\|[^\]]*)?\]\]", s or "")
    return re.sub(r"\s+", "", m.group(1) if m else (s or ""))


@lru_cache(maxsize=None)
def jogos_ko(ano: int) -> tuple[dict, ...]:
    arq = CACHE / (urllib.parse.quote(f"{ano}년_K리그의_경기_결과", safe="") + ".txt")
    if ano not in ANOS or not arq.exists():
        return ()
    secao, rodada, saida, vistos = None, None, [], set()
    for tok in re.split(r"(?m)(^=+[^=\n]+=+\s*$|\{\{축구 경기 정보2?\s*\n.*?\n\}\})", arq.read_text(encoding="utf-8"), flags=re.S):
        h = re.match(r"(=+)\s*([^=]+?)\s*=+\s*$", tok or "")
        if h:
            m = re.fullmatch(r"(\d+)\s*라운드", h.group(2))
            if m:
                rodada = int(m.group(1))
            elif len(h.group(1)) <= 2:   # seção de cima (turno, "외부 링크"); as de 1984 por cidade têm 4 "="
                secao, rodada = re.sub(r"\s+", "", h.group(2)), None
            continue
        if not (tok or "").startswith("{{축구"):
            continue
        c = {}
        for linha in tok.split("\n|"):
            if "=" in linha:
                k, v = linha.split("=", 1)
                c[k.strip()] = v.strip()
        r = rodada
        if r is None and (m := re.search(r"(\d+)R", c.get("라운드", ""))):
            r = int(m.group(1))
        d = re.search(r"(?:(\d{4})년\s*)?(\d+)월\s*(\d+)일", c.get("날짜", ""))
        sc = re.match(r"\s*(\d+)\s*[-–:]\s*(\d+)", re.sub(r"\[\[[^|\]]*\|([^\]]*)\]\]", r"\1", c.get("득점", "")))
        if r is None or not d:
            continue
        j = {"fase": TURNO.get(secao, "Liga"), "rodada": r, "data": date(int(d.group(1) or ano), int(d.group(2)), int(d.group(3))),
             "m": _nome(c.get("팀1", "")), "v": _nome(c.get("팀2", "")),
             "placar": (int(sc.group(1)), int(sc.group(2))) if sc else None}
        k = tuple(j.values())
        if k in vistos:   # jogo repetido na página (2011)
            continue
        vistos.add(k)
        saida.append(j)
    return tuple(saida)


def aplicar(ano: int, jogos: list[dict]) -> tuple[Counter, list[str]]:
    """Põe em cada jogo da liga (fases '1º turno', '2º turno', 'Liga', 'Grupos finais') a rodada da Wikipédia em coreano.
    Devolve a contagem (igual, nova, muda, sem a ko) e as notas dos casos à parte (clube errado na página, sem casar)."""
    ko = jogos_ko(ano)
    conta, notas = Counter(), []
    if not ko:
        return conta, notas
    liga = [j for j in jogos if j["fase"] in ("1º turno", "2º turno", "Liga", "Grupos finais")]
    placar = lambda j: (j["gm"], j["gv"]) if j["gm"] is not None else None   # noqa: E731
    dia = lambda j: date.fromisoformat(j["data"])   # noqa: E731
    # nome da Wikipédia -> clube do pacote, pelos jogos do mesmo dia e placar
    idx = defaultdict(list)
    for j in jogos:
        if placar(j) is not None:
            idx[(dia(j), placar(j))].append(j)
    votos = defaultdict(Counter)
    for k in ko:
        if k["placar"] and len(c := idx.get((k["data"], k["placar"]), [])) == 1:
            votos[k["m"]][c[0]["mandante"]] += 1
            votos[k["v"]][c[0]["visitante"]] += 1
    mapa = {}
    for n, c in votos.items():
        (cl, q), = c.most_common(1)
        if q >= 0.8 * sum(c.values()) and (q >= 3 or q == sum(c.values())):
            mapa[n] = cl
    usados, sobra = set(), []
    for k in ko:
        m, v = mapa.get(k["m"]), mapa.get(k["v"])
        cands = [j for j in liga if j["fase"] == k["fase"] and (j["mandante"], j["visitante"]) == (m, v) and id(j) not in usados]
        perto = lambda lst, n: sorted((j for j in lst if abs((dia(j) - k["data"]).days) <= n),   # noqa: E731
                                      key=lambda j: abs((dia(j) - k["data"]).days))[:1]
        achou = ([j for j in cands if dia(j) == k["data"]][:1] or perto([j for j in cands if placar(j) == k["placar"]], 7)
                 or perto(cands, 3))
        if not achou:
            sobra.append(k)
            continue
        _pos(achou[0], k, conta, usados)
    for k in sobra:   # um clube errado na página ou o mando trocado: mesmo dia, mesmo placar, um clube em comum
        m, v = mapa.get(k["m"]), mapa.get(k["v"])
        cands = [j for j in liga if j["fase"] == k["fase"] and id(j) not in usados and dia(j) == k["data"]
                 and ({j["mandante"], j["visitante"]} & {m, v}) and k["placar"]
                 and (placar(j) == k["placar"] or (j["mandante"], j["visitante"]) == (v, m) and placar(j) == k["placar"][::-1])]
        if len(cands) != 1:
            conta["sem casar"] += 1
            notas.append(f"{k['data']} {k['m']} {k['placar']} {k['v']} ({k['rodada']}ª rodada): sem jogo do portal")
            continue
        j = cands[0]
        notas.append(f"{j['data']} {j['mandante']} x {j['visitante']}: a Wikipédia em coreano escreve {k['m']} x {k['v']} "
                     f"({k['rodada']}ª rodada)")
        _pos(j, k, conta, usados)
    conta["jogo da liga sem a ko"] = sum(1 for j in liga if id(j) not in usados)
    # conferência: um clube só uma vez em cada rodada de cada fase
    vez = Counter((j["fase"], j["rodada"], c) for j in liga for c in (j["mandante"], j["visitante"]) if j["rodada"])
    for (f, r, c), n in vez.items():
        if n > 1:
            notas.append(f"{f} {r}ª rodada: {c} em {n} jogos")
    return conta, notas


def _pos(j: dict, k: dict, conta: Counter, usados: set) -> None:
    usados.add(id(j))
    conta["igual" if j["rodada"] == k["rodada"] else "nova" if not j["rodada"] else "muda"] += 1
    j["rodada"] = k["rodada"]
