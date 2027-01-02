"""Monta o pacote do Campeonato Japonês (jpn-1) em data/coleta/jpn-1/pacote/ e o relatório docs/coleta/jpn-1.md.

- JSL (1965 a 1991/92): páginas da RSSSF (ler_jsl.py). Todos os jogos vêm da tabela de confrontos (sem data nem rodada;
  em 1988/89 a página traz também as rodadas com data). A classificação é a tabela final publicada.
- J1 (1993 a 2025): J.League Data Site, o site oficial de dados da J.League (ler_jleague.py): todos os jogos com rodada,
  data, hora, estádio, público, árbitro, autores dos gols e cartões; as tabelas oficiais de cada turno e a anual são a
  conferência e a classificação.
- 2026 (torneio especial do 1º semestre, edicoes.py): o mesmo site; grupos EAST e WEST conferidos com as tabelas
  oficiais dos grupos e a classificação de 1 a 20 pelo playoff (especial()); edição não oficial (`oficial` = "não").
- Campeão e vice conferidos com a lista da Wikipédia em inglês (campeoes_wiki.py); placares de 2006 em diante
  conferidos com a ESPN (liga jpn.1).
- Pendências de fonte de 25/12/2026: gols de pênalti e autor do gol contra da J1 (2006 em diante, mais 2026) pelos
  lances da ESPN, só nos jogos em que a lista de gols da ESPN fecha com a da J.League (espn_gols.py); JSL 1977-1979: o
  vencedor dos pênaltis nos empates em que as vitórias e derrotas nos pênaltis da tabela final só deixam uma resposta
  (penaltis_jsl(); vai na observação do jogo, sem o placar da disputa).

Uso: python coleta/jpn-1/importar.py
"""
from __future__ import annotations

import csv
import json
import re
import sys
import unicodedata
from collections import Counter, defaultdict
from datetime import date, datetime, timedelta
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
import espn_gols  # noqa: E402
import ler_jleague  # noqa: E402
import ler_jsl  # noqa: E402
from campeoes_wiki import artilheiros, artilheiros_ja, podio  # noqa: E402
from clubes_jpn import CLUBES, clube  # noqa: E402
from edicoes import EDICOES, TURNOS, Edicao  # noqa: E402
from explicacoes import (ARTILHEIRO_GOLS, AWD, CONSERTA_JSL, EXPLICACOES, MESMO_JOGADOR, SAIU_SEM_CAIR,  # noqa: E402
                         SUSPENSO, TABELA_JSL)

RAIZ = AQUI.parent.parent
PACOTE = RAIZ / "data" / "coleta" / "jpn-1" / "pacote"
RELATORIO = RAIZ / "docs" / "coleta" / "jpn-1.md"
FONTE_JL = "J.League Data Site"
LANCES_ESPN: dict = {}   # ((mandante, visitante), data em Tóquio) -> lances da ESPN (ler_espn)

# nomes como cada fonte escreve: clube -> fonte -> nome -> anos
NOMES: dict[str, dict[str, dict[str, set]]] = defaultdict(lambda: defaultdict(lambda: defaultdict(set)))


def nome_clube(nome: str, fonte: str, ano: int) -> str:
    c = clube(nome)
    if c is None:
        raise SystemExit(f"sem regra de clube: {nome!r} ({fonte}, {ano})")
    NOMES[c][fonte][nome].add(ano)
    return c


def nome_jogador(s: str) -> str:
    """"Takuya TAKAGI" -> "Takuya Takagi"; "PEDRO JUNIOR" -> "Pedro Junior"; "NOMURA Mutsuhiko" -> "Nomura Mutsuhiko"."""
    def tok(t: str) -> str:
        if re.search(r"[a-zà-ÿ]", t) or not re.search(r"[A-ZÀ-Þ]{2}", t):
            return t
        return "-".join(p[:1] + p[1:].lower() for p in t.split("-"))
    return " ".join(tok(t) for t in s.split())


def faixa(anos: set) -> str:
    a = sorted(anos)
    return str(a[0]) if a[0] == a[-1] else f"{a[0]}-{a[-1]}"


# ----------------------------------------------------------------------------------------------------- JSL
def jsl(e: Edicao, proximos: set[str] | None) -> dict:
    t = ler_jsl.ler(e.pagina, CONSERTA_JSL.get(e.pagina))
    ano = e.ano_inicio
    tab = [(l, nome_clube(l.nome, "rsssf", ano)) for l in t.tabela]
    n = len(tab)
    jogos = []
    for j in t.jogos:
        jogos.append({"mandante": nome_clube(j.mandante, "rsssf", ano), "visitante": nome_clube(j.visitante, "rsssf", ano),
                      "gm": j.gm, "gv": j.gv, "rodada": None, "data": None, "obs": ""})
    obs_ed = []
    # 1988/89: rodadas com data, casadas com a tabela de confrontos pelo par de clubes
    if t.rodadas:
        por_par = {(j["mandante"], j["visitante"]): j for j in jogos}
        sem_par, invertidos = [], []
        for r in t.rodadas:
            m_, v_ = nome_clube(r.mandante, "rsssf", ano), nome_clube(r.visitante, "rsssf", ano)
            j = por_par.get((m_, v_))
            if not j or (j["gm"], j["gv"]) != (r.gm, r.gv) or j["rodada"]:
                # a lista de rodadas às vezes inverte o mando: vale a tabela de confrontos, que fecha com a tabela final
                inv = por_par.get((v_, m_))
                if inv and (inv["gm"], inv["gv"]) == (r.gv, r.gm) and not inv["rodada"]:
                    j = inv
                    invertidos.append(f"{r.mandante} {r.gm}-{r.gv} {r.visitante} (rodada {r.rodada}): na tabela de confrontos "
                                      f"o mandante é o {v_}")
                else:
                    sem_par.append(f"{r.mandante} {r.gm}-{r.gv} {r.visitante} (rodada {r.rodada})"); continue
            j["rodada"], j["data"] = r.rodada, r.data
        assert not sem_par, (e.temporada, sem_par)
        obs_ed.append(f"rodada e data dos {len(t.rodadas)} jogos pela lista de rodadas da página")
        if invertidos:
            obs_ed.append("mando invertido na lista de rodadas, vale o da tabela de confrontos (que fecha com a tabela "
                          "final): " + "; ".join(invertidos))
    # pontos por vitória: o mesmo em todas as linhas da tabela
    pen = any(l.v_pen is not None for l, _ in tab)
    cand = Counter()
    for l, _ in tab:
        if l.v:
            cand[(l.pts - (2 * l.v_pen + l.d_pen if pen else l.e)) / l.v] += 1
    pv = int(cand.most_common(1)[0][0])
    # conferência: soma dos jogos x tabela publicada
    calc = defaultdict(lambda: [0, 0, 0, 0, 0, 0])
    for j in jogos:
        for c, gp, gc in ((j["mandante"], j["gm"], j["gv"]), (j["visitante"], j["gv"], j["gm"])):
            x = calc[c]
            x[0] += 1; x[4] += gp; x[5] += gc
            x[1 if gp > gc else 2 if gp == gc else 3] += 1
    difs = []
    for l, c in tab:
        if calc[c] != [l.j, l.v, l.e, l.d, l.gp, l.gc]:
            difs.append(f"{c}: tabela {[l.j, l.v, l.e, l.d, l.gp, l.gc]}, jogos {calc[c]}")
        conta = pv * l.v + (2 * l.v_pen + l.d_pen if pen else l.e)
        if conta != l.pts:
            difs.append(f"{c}: {l.pts} pontos na tabela, {conta} na conta ({pv} por vitória)")
    clf = []
    for l, c in tab:
        sit = "campeao" if l.pos == 1 else ""
        if proximos is not None and c not in proximos and (e.temporada, c) not in SAIU_SEM_CAIR:
            sit = "rebaixado"
        clf.append({"posicao": l.pos, "clube": c, "jogos": l.j, "vitorias": l.v, "empates": l.e, "derrotas": l.d,
                    "gols_pro": l.gp, "gols_contra": l.gc, "pontos": l.pts,
                    "ajuste_pontos": (l.pts - (pv * l.v + l.e)) if pen else "",
                    "situacao": sit, "fonte": f"RSSSF ({t.pagina})",
                    "observacao": "; ".join(filter(None, [f"vitórias nos pênaltis: {l.v_pen}, derrotas nos pênaltis: {l.d_pen}"
                                                          if pen else "", SAIU_SEM_CAIR.get((e.temporada, c), "")]))})
        livro = TABELA_JSL.get(e.temporada, {}).get(c)
        if livro:   # gols do livro oficial da JSL (explicacoes.TABELA_JSL e EXPLICACOES)
            clf[-1].update(livro, fonte=f"RSSSF ({t.pagina}); gols do livro oficial da JSL (日本サッカーリーグ全史)",
                           observacao="gols do livro oficial da JSL; a tabela da RSSSF dá " +
                                      f"{l.gp}-{l.gc}")
    pub = [{"fase": "Liga", "grupo": "", "posicao": l.pos, "nome_fonte": l.nome, "clube": c, "jogos": l.j, "vitorias": l.v,
            "empates": l.e, "derrotas": l.d, "gols_pro": l.gp, "gols_contra": l.gc, "pontos": l.pts,
            "fonte": f"RSSSF ({t.pagina})"} for l, c in tab]
    maximo = max((g for _, _, g in t.artilheiros), default=0)
    art = [{"jogador": nome_jogador(re.sub(r"\s*\[.*$", "", j)), "clube": nome_clube(cl, "rsssf-artilheiros", ano), "gols": g,
            "fonte": f"RSSSF ({t.pagina})"} for j, cl, g in t.artilheiros if g == maximo]
    if pen:
        n_emp, n_ded = penaltis_jsl(jogos, {c: (l.v_pen, l.d_pen) for l, c in tab})
        obs_ed.append("empates decididos nos pênaltis (4 pontos a vitória, 2 a vitória nos pênaltis, 1 a derrota nos "
                      "pênaltis); a tabela de confrontos não diz quem ganhou cada disputa: os jogos ficam como empate"
                      + (f"; em {n_ded} dos {n_emp} empates o vencedor sai das vitórias e derrotas nos pênaltis de cada clube "
                         "na tabela final (só há um jeito de distribuí-las), e vai na observação do jogo, sem o placar da "
                         "disputa" if n_ded else f"; as vitórias e derrotas nos pênaltis da tabela final não decidem nenhum "
                         f"dos {n_emp} empates"))
    formato = f"pontos corridos, {n} clubes, turno e returno"
    return {"jogos": jogos, "fases": [("Liga", "liga", "pontos_corridos")], "clf": clf, "pub": pub, "art": art,
            "difs": difs, "n_tabelas": 1, "pv": pv, "num_clubes": n, "formato": formato, "obs": obs_ed,
            "campeao": tab[0][1], "vice": tab[1][1], "classificacao": f"RSSSF ({t.pagina})", "esperados": n * (n - 1),
            "rodada_ok": False}


def penaltis_jsl(jogos: list[dict], pen: dict[str, tuple[int, int]]) -> tuple[int, int]:
    """JSL 1977-1979 (pendência de fonte de 25/12/2026): a RSSSF não diz quem ganhou a disputa de pênaltis de cada empate,
    mas a tabela final dá as vitórias e derrotas nos pênaltis de cada clube. Procura todas as formas de distribuir os
    vencedores dos empates que dão esses números; o empate que tem o mesmo vencedor em todas ganha a observação. Só
    quando os empates de cada clube são a soma das vitórias e derrotas nos pênaltis da tabela. Devolve (empates, decididos)."""
    emp = [j for j in jogos if j["gm"] == j["gv"]]
    n_emp = Counter()
    for j in emp:
        n_emp[j["mandante"]] += 1; n_emp[j["visitante"]] += 1
    if any(n_emp[c] != v + d for c, (v, d) in pen.items()):
        return len(emp), 0
    vencedores: list[set] = [set() for _ in emp]
    escolha: list[str] = []
    conta = Counter()

    def busca(i: int) -> None:
        if i == len(emp):
            if all(conta[c] == v for c, (v, _) in pen.items()):
                for k, w in enumerate(escolha):
                    vencedores[k].add(w)
            return
        for w in (emp[i]["mandante"], emp[i]["visitante"]):
            if conta[w] < pen[w][0]:
                conta[w] += 1; escolha.append(w)
                busca(i + 1)
                conta[w] -= 1; escolha.pop()

    busca(0)
    n = 0
    for j, ws in zip(emp, vencedores):
        if len(ws) == 1:
            w = next(iter(ws))
            j["obs"] = "; ".join(filter(None, [j["obs"], f"{w} venceu nos pênaltis (placar da disputa desconhecido; o vencedor "
                                                         "sai das vitórias e derrotas nos pênaltis da tabela final, que só "
                                                         "têm uma distribuição possível neste jogo)"]))
            n += 1
    return len(emp), n


# clubes que não estavam na edição seguinte sem ter caído


# ----------------------------------------------------------------------------------------------------- J1
FASE_TURNO = {"J1 Suntory": "1º turno (Suntory Series)", "J1 NICOS": "2º turno (NICOS Series)", "J1 1st": "1º turno",
              "J1 2nd": "2º turno", "J1": "Liga"}


def _data_lista(s: str) -> str | None:
    m = re.search(r"(\d{2})/(\d{2})/(\d{2})", s)
    if not m:
        return None
    a = int(m.group(3))
    return f"{1900 + a if a > 50 else 2000 + a}-{m.group(1)}-{m.group(2)}"


def _placar_lista(s: str) -> tuple:
    m = re.match(r"^(\d+)-(\d+)(?: \(Penalty(\d+)-(\d+)\))?$", s.strip())
    return tuple(int(x) if x is not None else None for x in m.groups()) if m else (None, None, None, None)


def _tabela_oficial(t: dict) -> list[dict]:
    """Linhas da tabela oficial como dicionários, pelo cabeçalho; "tag" = a marca do fim da linha (J2, ACL...)."""
    cab = t["colunas"]
    saida = []
    for l in t["linhas"]:
        d = dict(zip(cab, l))
        d["tag"] = l[-2] if len(l) >= len(cab) else ""
        d["id_clube"] = l[-1]
        pos = d.get("Position") or d.get("Overall Ranking") or ""
        d["pos"] = int(re.sub(r"\D", "", pos)) if re.search(r"\d", pos) and pos != "1or2" else None
        d["pos_txt"] = pos
        saida.append(d)
    return saida


def _num(d: dict, k: str) -> int:
    v = d.get(k, "")
    return int(v) if re.match(r"^-?\d+$", v or "") else 0


def j1(e: Edicao, proximos: set[str] | None, espn: dict) -> dict:
    a = e.ano_inicio
    lista = [x for x in ler_jleague.jogos(a) if x["lista"]["tipo"] in ("J1", "Championship")]
    fora = [x for x in ler_jleague.lista(a) if x["tipo"] == "Playoff"]
    jogos, sem_pagina, gols_dif = [], 0, []
    for x in lista:
        l = x["lista"]
        pag = not x.get("sem_pagina")
        sem_pagina += not pag
        mand = nome_clube(x["mandante"], FONTE_JL, a) if pag else clube(l["mandante"])
        vis = nome_clube(x["visitante"], FONTE_JL, a) if pag else clube(l["visitante"])
        nome_clube(l["mandante"], "jleague-sigla", a); nome_clube(l["visitante"], "jleague-sigla", a)
        gm, gv, pm, pv_ = _placar_lista(l["placar"])
        if pag:
            assert (x["gm"], x["gv"]) == (gm, gv), (a, l, x["gm"], x["gv"])
            assert (x["pen_m"], x["pen_v"]) == (pm, pv_), (a, l, x["pen_m"], x["pen_v"])
        if l["tipo"] == "J1":
            fase = FASE_TURNO[l["torneio"]]
            rod = int(re.search(r"(\d+)\w\w Sec", l["rodada"]).group(1))
        elif "Semi" in l["rodada"]:
            fase, rod = "Semifinal", None
        else:
            fase, rod = "Final", None
        obs = []
        if fase == "Final" or fase == "Semifinal":
            if re.search(r"1st (Leg|Day 1st Sec)|Final 1st Leg|1st Day 1st Sec", l["rodada"]):
                obs.append("jogo de ida")
            elif re.search(r"2nd Leg|1st Day 2nd Sec", l["rodada"]):
                obs.append("jogo de volta")
        if pag and x["prorrogacao"]:
            gols_pr = sum(m + v for nome, m, v in x["tempos"] if nome.startswith("Extra"))
            obs.append("prorrogação" + (" (gol de ouro)" if gols_pr and a <= 2002 and fase != "Final" else "") +
                       ("" if gols_pr else " sem gols"))
        if pm is not None:
            obs.append(f"{mand if pm > pv_ else vis} venceu nos pênaltis por {max(pm, pv_)}-{min(pm, pv_)}")
        j = {"mandante": mand, "visitante": vis, "gm": gm, "gv": gv, "pm": pm, "pv": pv_, "fase": fase, "rodada": rod,
             "data": (x["data"] if pag else None) or _data_lista(l["data"]),
             "hora": (x["hora"] if pag else None) or (l["hora"] or None),
             "estadio": (x["estadio"] if pag else None) or l["estadio"] or None,
             "publico": (x["publico"] if pag else None) or (int(l["publico"].replace(",", "")) if re.match(r"^[\d,]+$", l["publico"]) else None),
             "fonte_id": x["id"], "obs": "; ".join(obs), "gols": [], "cartoes": [],
             "prorrogacao": bool(pag and x["prorrogacao"]), "arbitro": x.get("arbitro") if pag else None}
        if pag:
            lados = {"m": mand, "v": vis}
            sm = sum(1 for g in x["gols"] if g["lado"] == "m")
            if (sm, len(x["gols"]) - sm) == (gm, gv):
                j["gols"] = [dict(g, clube=lados[g["lado"]], jogador=nome_jogador(g["jogador"])) for g in x["gols"]]
            else:
                gols_dif.append(f"{mand} {gm}-{gv} {vis}: {sm}+{len(x['gols']) - sm} autores")
            j["cartoes"] = [dict(c, clube=lados[c["lado"]], jogador=nome_jogador(c["jogador"])) for c in x["cartoes"]]
        if x["id"] in AWD:
            j["especial"] = "awd"
            j["gols_texto"] = "; ".join(f"{nome_jogador(g['jogador'])} ({lados[g['lado']]}) {g['minuto']}'" for g in x["gols"])
            j["obs"] = "; ".join(filter(None, [j["obs"], AWD[x["id"]]]))
            gols_dif[:] = [g for g in gols_dif if not g.startswith(f"{mand} {gm}-{gv} {vis}")]
        jogos.append(j)
    tabs = json.loads((ler_jleague.LISTAS / f"tabelas_{a}.json").read_text(encoding="utf-8"))
    torneios = [t for t in tabs if t["torneio"] != "Overall"]
    anual = next((t for t in tabs if t["torneio"] == "Overall"), None)
    fases_liga = list(dict.fromkeys(j["fase"] for j in jogos if j["fase"] not in ("Final", "Semifinal")))
    assert len(fases_liga) == len(torneios), (a, fases_liga, [t["torneio"] for t in torneios])
    # conferência: cada tabela oficial de turno contra a soma dos jogos do turno, com as regras de pontos do ano
    difs, pub = [], []
    for fase, t in zip(fases_liga, torneios):
        calc = defaultdict(lambda: {"GP": 0, "W": 0, "D": 0, "L": 0, "GF": 0, "GA": 0, "Pts": 0})
        for j in (j for j in jogos if j["fase"] == fase):
            for lado, c, gp, gc, pp, pc in (("m", j["mandante"], j["gm"], j["gv"], j["pm"], j["pv"]),
                                            ("v", j["visitante"], j["gv"], j["gm"], j["pv"], j["pm"])):
                x = calc[c]
                x["GP"] += 1; x["GF"] += gp; x["GA"] += gc
                ganhou = gp > gc or (gp == gc and pp is not None and pp > pc)
                perdeu = gp < gc or (gp == gc and pp is not None and pp < pc)
                x["W" if ganhou else "L" if perdeu else "D"] += 1
                x["Pts"] += pontos_j1(a, ganhou, perdeu, j["prorrogacao"], pp is not None)
        for d in _tabela_oficial(t):
            c = nome_clube(d["Team"], FONTE_JL + " (tabela)", a)
            x = calc[c]
            ofi = {k: _num(d, k) for k in ("GP", "W", "D", "L", "GF", "GA", "Pts") if k in d}
            if any(x[k] != v for k, v in ofi.items()):
                difs.append(f"{fase}, {c}: oficial {ofi}, jogos { {k: x[k] for k in ofi} }")
            pub.append({"fase": fase, "grupo": "", "posicao": d["pos"], "nome_fonte": d["Team"], "clube": c,
                        "jogos": _num(d, "GP"), "vitorias": _num(d, "W"), "empates": _num(d, "D"), "derrotas": _num(d, "L"),
                        "gols_pro": _num(d, "GF"), "gols_contra": _num(d, "GA"), "pontos": d.get("Pts", ""),
                        "fonte": f"{FONTE_JL} ({t['fonte']}: {t['torneio']})"})
    # final e semifinal
    final = [j for j in jogos if j["fase"] == "Final"]
    campeao = vice = None
    if final:
        tot = Counter()
        for j in final:
            tot[j["mandante"]] += j["gm"]; tot[j["visitante"]] += j["gv"]
        a1, a2 = final[0]["mandante"], final[0]["visitante"]
        ult = final[-1]
        if tot[a1] != tot[a2]:
            campeao = a1 if tot[a1] > tot[a2] else a2
        else:   # empate no agregado: pênaltis no 2º jogo (1999, 2004) ou gol fora (2015: Sanfrecce)
            if ult["pm"] is not None:
                campeao = ult["mandante"] if ult["pm"] > ult["pv"] else ult["visitante"]
            else:
                fora_ = Counter()
                for j in final:
                    fora_[j["visitante"]] += j["gv"]
                campeao = a1 if fora_[a1] > fora_[a2] else a2
        vice = a2 if campeao == a1 else a1
    # classificação final
    if len(torneios) == 1:
        base = _tabela_oficial(torneios[0])
        fonte_clf = f"{FONTE_JL} (tabela oficial: {torneios[0]['torneio']})"
    elif anual:
        base = _tabela_oficial(anual)
        fonte_clf = f"{FONTE_JL} (tabela anual oficial: Overall table for the season)"
    else:   # 1993-1998: soma das tabelas dos dois turnos
        soma = {}
        for t in torneios:
            for d in _tabela_oficial(t):
                s = soma.setdefault(clube(d["Team"]), {"Team": d["Team"], **{k: 0 for k in ("GP", "W", "D", "L", "GF", "GA", "Pts")},
                                                       "tag": ""})
                for k in ("GP", "W", "D", "L", "GF", "GA", "Pts"):
                    s[k] = str(int(s[k]) + _num(d, k))
        chave_ord = (lambda d: (-int(d["W"]), -(int(d["GF"]) - int(d["GA"])), -int(d["GF"]))) if a <= 1994 else \
                    (lambda d: (-int(d["Pts"]), -(int(d["GF"]) - int(d["GA"])), -int(d["GF"])))
        base = sorted(soma.values(), key=chave_ord)
        for i, d in enumerate(base, 1):
            d["pos"] = i
        fonte_clf = (f"soma das tabelas oficiais dos dois turnos ({FONTE_JL}), ordenada por "
                     + ("vitórias" if a <= 1994 else "pontos") + ", saldo e gols pró")
    linhas = []
    for d in base:
        c = nome_clube(d["Team"], FONTE_JL + " (tabela)", a)
        linhas.append({"clube": c, "jogos": _num(d, "GP"), "vitorias": _num(d, "W"), "empates": _num(d, "D"),
                       "derrotas": _num(d, "L"), "gols_pro": _num(d, "GF"), "gols_contra": _num(d, "GA"),
                       "pontos": d.get("Pts", "") if a >= 1995 else "", "tag": d.get("tag", ""), "pos": d.get("pos")})
    if campeao:   # o campeão e o vice da final vão para 1º e 2º; os outros seguem a tabela
        linhas.sort(key=lambda l: (l["clube"] != campeao, l["clube"] != vice))
    else:
        campeao, vice = linhas[0]["clube"], linhas[1]["clube"]
    clf = []
    for i, l in enumerate(linhas, 1):
        sit = "campeao" if i == 1 else ""
        if l["tag"] == "J2" or (proximos is not None and l["clube"] not in proximos and (e.temporada, l["clube"]) not in SAIU_SEM_CAIR):
            sit = "rebaixado"
        clf.append({"posicao": i, "clube": l["clube"], "jogos": l["jogos"], "vitorias": l["vitorias"], "empates": l["empates"],
                    "derrotas": l["derrotas"], "gols_pro": l["gols_pro"], "gols_contra": l["gols_contra"],
                    "pontos": l["pontos"], "ajuste_pontos": "", "situacao": sit, "fonte": fonte_clf,
                    "observacao": "; ".join(filter(None, ["vitórias contam as da prorrogação e as dos pênaltis" if a <= 1998
                                                          else "", SAIU_SEM_CAIR.get((e.temporada, l["clube"]), "")]))})
    # artilheiro: gols da liga (sem a final), como a J.League conta
    por_jog = defaultdict(Counter)
    for j in jogos:
        if j["fase"] in ("Final", "Semifinal"):
            continue
        for g in j["gols"]:
            if g["tipo"] != "contra" and g["jogador"]:
                por_jog[g["jogador"]][g["clube"]] += 1
    tot = {p: sum(c.values()) for p, c in por_jog.items()}
    maximo = max(tot.values(), default=0)
    art = [{"jogador": p, "clube": por_jog[p].most_common(1)[0][0], "gols": n, "fonte": f"{FONTE_JL} (soma dos gols da liga)"}
           for p, n in tot.items() if n == maximo]
    # ESPN (2006 em diante): conferência dos placares; nos iguais, pênaltis e autores dos gols contra (espn_gols.py)
    espn_ok, espn_dif, espn_conta = conferir_espn(jogos, espn)
    # ogol (1993-1996 e 2004 em diante; o ogol não tem os jogos de 1997 a 2003): conferência dos placares
    ogol_dif, ogol_ok = [], 0
    arq = RAIZ / "data" / "coleta" / "jpn-1" / "ogol" / f"{a}.json"
    og = {}
    if arq.exists():
        for o in json.loads(arq.read_text(encoding="utf-8")):
            if o["gols_mandante"] is not None and clube(o["mandante"]) and clube(o["visitante"]):
                og[((clube(o["mandante"]), clube(o["visitante"])), o["data"])] = (o["gols_mandante"], o["gols_visitante"])
    for j in jogos:
        k = (j["mandante"], j["visitante"])
        for d in (0, -1, 1):
            dia = (date.fromisoformat(j["data"]) + timedelta(days=d)).isoformat()
            if (k, dia) in og:
                if og[(k, dia)] == (j["gm"], j["gv"]):
                    ogol_ok += 1
                else:
                    ogol_dif.append(f"{j['data']} {k[0]} {j['gm']}-{j['gv']} {k[1]} (ogol {og[(k, dia)][0]}-{og[(k, dia)][1]})")
                break
    n = len({j["mandante"] for j in jogos if j["fase"] not in ("Final", "Semifinal")})
    if a in TURNOS:
        formato = f"dois turnos de pontos corridos ({n} clubes, turno único em cada um)" + (
            "; final entre os campeões dos turnos (ida e volta)" if final and a != 2015 and a != 2016 else
            "; semifinal (jogo único) e final (ida e volta) entre os campeões dos turnos e o melhor da tabela anual" if final else
            "; sem final: o mesmo clube ganhou os dois turnos")
    else:
        formato = f"pontos corridos, {n} clubes, turno e returno"
    fases = [(f, "liga", "pontos_corridos") for f in fases_liga]
    if any(j["fase"] == "Semifinal" for j in jogos):
        fases.append(("Semifinal", "mata_mata", "jogo_unico"))
    if final:
        fases.append(("Final", "mata_mata", "ida_volta"))
    obs_ed = []
    if fora:
        obs_ed.append(f"fora do pacote: {len(fora)} jogo(s) da repescagem J1/J2 (entram com a 2ª divisão)")
    if sem_pagina:
        obs_ed.append(f"{sem_pagina} jogo(s) sem a página do jogo (só a lista: sem autores dos gols nem cartões)")
    return {"jogos": jogos, "fases": fases, "clf": clf, "pub": pub, "art": art, "difs": difs, "n_tabelas": len(torneios),
            "pv": None if a <= 1994 else 3, "num_clubes": n, "formato": formato, "obs": obs_ed, "campeao": campeao,
            "vice": vice, "classificacao": fonte_clf, "esperados": len(lista), "gols_dif": gols_dif,
            "espn": (espn_ok, espn_dif), "ogol": (ogol_ok, ogol_dif), "rodada_ok": a not in TURNOS and a >= 2005,
            "espn_gols": espn_conta}


# ----------------------------------------------------------------------------------------------------- 2026 (especial)
PONTOS_2026 = {"90W": 3, "PKW": 2, "PKL": 1, "90L": 0}
LUGAR = {1: "Final", 2: "Disputa do 3º lugar"}


def especial(e: Edicao, espn: dict) -> dict:
    """2026: o torneio especial do 1º semestre (J1百年構想リーグ; edicoes.py): grupos EAST e WEST com pênaltis em todo empate
    e playoff de ida e volta entre os clubes da mesma posição, que dá a classificação de 1 a 20 (revisão JPN1-003)."""
    a = e.ano_inicio
    jogos, gols_dif = [], []
    for x in ler_jleague.jogos(a):
        l = x["lista"]
        assert not x.get("sem_pagina"), (a, l)
        mand, vis = nome_clube(x["mandante"], FONTE_JL, a), nome_clube(x["visitante"], FONTE_JL, a)
        nome_clube(l["mandante"], "jleague-sigla", a); nome_clube(l["visitante"], "jleague-sigla", a)
        gm, gv, pm, pv_ = _placar_lista(l["placar"])
        assert (x["gm"], x["gv"]) == (gm, gv) and (x["pen_m"], x["pen_v"]) == (pm, pv_), (a, l)
        regional = "REGIONAL ROUND" in l["torneio"]
        obs = []
        if regional:
            fase, grupo = "Fase regional", l["torneio"].split()[-1]
            rod = int(re.search(r"(\d+)\w\w Sec", l["rodada"]).group(1))
        else:
            fase, grupo, rod = "Playoff", "", None   # o nome da disputa sai depois, pela posição nos grupos
            obs.append("jogo de ida" if re.search(r"1st Leg", l["rodada"]) else "jogo de volta")
        if x["prorrogacao"]:
            obs.append("prorrogação")
        if pm is not None:
            obs.append(f"{mand if pm > pv_ else vis} venceu nos pênaltis por {max(pm, pv_)}-{min(pm, pv_)}")
        j = {"mandante": mand, "visitante": vis, "gm": gm, "gv": gv, "pm": pm, "pv": pv_, "fase": fase, "grupo": grupo,
             "rodada": rod, "data": x["data"] or _data_lista(l["data"]), "hora": x["hora"] or l["hora"] or None,
             "estadio": x["estadio"] or l["estadio"] or None, "publico": x["publico"], "fonte_id": x["id"],
             "obs": "; ".join(obs), "gols": [], "cartoes": [], "prorrogacao": x["prorrogacao"], "arbitro": x.get("arbitro")}
        lados = {"m": mand, "v": vis}
        sm = sum(1 for g in x["gols"] if g["lado"] == "m")
        if (sm, len(x["gols"]) - sm) == (gm, gv):
            j["gols"] = [dict(g, clube=lados[g["lado"]], jogador=nome_jogador(g["jogador"])) for g in x["gols"]]
        else:
            gols_dif.append(f"{mand} {gm}-{gv} {vis}: {sm}+{len(x['gols']) - sm} autores")
        j["cartoes"] = [dict(c, clube=lados[c["lado"]], jogador=nome_jogador(c["jogador"])) for c in x["cartoes"]]
        jogos.append(j)
    # tabelas oficiais dos grupos (J.League Data Site) e a conferência com a soma dos jogos (3, 2, 1 e 0 pontos)
    tabs = json.loads((ler_jleague.LISTAS / f"tabelas_{a}.json").read_text(encoding="utf-8"))
    grupos, difs, pub = {}, [], []
    for t in tabs:
        g = t["torneio"].split()[-1]
        calc = defaultdict(Counter)
        for j in (j for j in jogos if j["grupo"] == g):
            for c, gp, gc, pp, pc in ((j["mandante"], j["gm"], j["gv"], j["pm"], j["pv"]),
                                      (j["visitante"], j["gv"], j["gm"], j["pv"], j["pm"])):
                k = "90W" if gp > gc else "90L" if gp < gc else "PKW" if pp > pc else "PKL"
                calc[c].update({"GP": 1, k: 1, "GF": gp, "GA": gc, "Pts": PONTOS_2026[k]})
        grupos[g] = []
        for d in _tabela_oficial(t):
            c = nome_clube(d["Team"], FONTE_JL + " (tabela)", a)
            ofi = {k: _num(d, k) for k in ("GP", "90W", "PKW", "90L", "PKL", "GF", "GA", "Pts")}
            if any(calc[c][k] != v for k, v in ofi.items()):
                difs.append(f"grupo {g}, {c}: oficial {ofi}, jogos { {k: calc[c][k] for k in ofi} }")
            grupos[g].append((d["pos"], c, ofi))
            pub.append({"fase": "Fase regional", "grupo": g, "posicao": d["pos"], "nome_fonte": d["Team"], "clube": c,
                        "jogos": ofi["GP"], "vitorias": ofi["90W"], "empates": ofi["PKW"] + ofi["PKL"], "derrotas": ofi["90L"],
                        "gols_pro": ofi["GF"], "gols_contra": ofi["GA"], "pontos": ofi["Pts"],
                        "fonte": f"{FONTE_JL} ({t['fonte']}: {t['torneio']})"})
    assert sorted(grupos) == ["EAST", "WEST"], grupos.keys()
    # playoff: os clubes da mesma posição nos dois grupos; quem vence fica com a posição ímpar (1º, 3º, ...)
    pos_de = {c: (p, g) for g, ls in grupos.items() for p, c, _ in ls}
    linha = {c: (g, p, ofi) for g, ls in grupos.items() for p, c, ofi in ls}
    final_pos, venc_lugar = {}, {}
    for p in range(1, 11):
        par = [c for c, (pp, _) in pos_de.items() if pp == p]
        js = [j for j in jogos if j["fase"] == "Playoff" and {j["mandante"], j["visitante"]} == set(par)]
        assert len(js) == 2, (p, par, len(js))
        nome = LUGAR.get(p, f"Disputa do {2 * p - 1}º lugar")
        tot = Counter()
        for j in js:
            j["fase"] = nome
            tot[j["mandante"]] += j["gm"]; tot[j["visitante"]] += j["gv"]
        volta = max(js, key=lambda j: j["data"])
        a1, a2 = par
        if tot[a1] != tot[a2]:
            venc = a1 if tot[a1] > tot[a2] else a2
        else:
            assert volta["pm"] is not None, (p, par)
            venc = volta["mandante"] if volta["pm"] > volta["pv"] else volta["visitante"]
        perd = a2 if venc == a1 else a1
        final_pos[venc], final_pos[perd] = 2 * p - 1, 2 * p
        venc_lugar[nome] = (venc, perd)
    clf = []
    for c in sorted(final_pos, key=final_pos.get):
        g, p, ofi = linha[c]
        i = final_pos[c]
        clf.append({"posicao": i, "clube": c, "jogos": ofi["GP"], "vitorias": ofi["90W"], "empates": ofi["PKW"] + ofi["PKL"],
                    "derrotas": ofi["90L"], "gols_pro": ofi["GF"], "gols_contra": ofi["GA"], "pontos": ofi["Pts"],
                    "ajuste_pontos": ofi["Pts"] - (3 * ofi["90W"] + ofi["PKW"] + ofi["PKL"]),
                    "situacao": "campeao" if i == 1 else "",
                    "fonte": f"{FONTE_JL} (posição pelo playoff; números da tabela oficial do grupo {g})",
                    "observacao": f"{p}º do grupo {g}; números da fase regional (vitórias nos pênaltis: {ofi['PKW']}, "
                                  f"derrotas nos pênaltis: {ofi['PKL']}; os empates são os jogos decididos nos pênaltis)"})
    campeao, vice = clf[0]["clube"], clf[1]["clube"]
    # artilheiro: soma dos gols dos 200 jogos
    por_jog = defaultdict(Counter)
    for j in jogos:
        for g in j["gols"]:
            if g["tipo"] != "contra" and g["jogador"]:
                por_jog[g["jogador"]][g["clube"]] += 1
    tot_j = {pl: sum(c.values()) for pl, c in por_jog.items()}
    maximo = max(tot_j.values(), default=0)
    art = [{"jogador": pl, "clube": por_jog[pl].most_common(1)[0][0], "gols": n, "fonte": f"{FONTE_JL} (soma dos gols)"}
           for pl, n in tot_j.items() if n == maximo]
    # ESPN (liga jpn.1, que inclui o torneio especial): placares e, nos iguais, pênaltis e autores dos gols contra
    espn_ok, espn_dif, espn_conta = conferir_espn(jogos, espn)
    fases = [("Fase regional", "grupos", "pontos_corridos", 2)] + \
            [(LUGAR.get(p, f"Disputa do {2 * p - 1}º lugar"), "mata_mata", "ida_volta") for p in range(1, 11)]
    obs_ed = ["torneio especial do 1º semestre de 2026, entre a J1 de 2025 e a de 2026/27 (a liga passou ao calendário "
              "europeu): edição não oficial, com aviso e sem contar título até a J.League dizer se conta (decisão D-53 do "
              "Guilherme); sem rebaixamento; a classificação vem do playoff, com os números da fase regional"]
    return {"jogos": jogos, "fases": fases, "clf": clf, "pub": pub, "art": art, "difs": difs, "n_tabelas": len(tabs),
            "pv": 3, "num_clubes": len(final_pos),
            "formato": "dois grupos regionais de 10 (turno e returno, empate decidido nos pênaltis: 3, 2 e 1 pontos) e "
                       "playoff de ida e volta entre os clubes da mesma posição, que dá a classificação de 1 a 20",
            "obs": obs_ed, "campeao": campeao, "vice": vice, "classificacao": "playoff", "esperados": len(jogos),
            "gols_dif": gols_dif, "espn": (espn_ok, espn_dif), "ogol": (0, []), "rodada_ok": False, "oficial": "não",
            "espn_gols": espn_conta}


def pontos_j1(a: int, ganhou: bool, perdeu: bool, prorrogacao: bool, penaltis: bool) -> int:
    """Pontos de um jogo para um clube, pelas regras de cada época (veja edicoes.py)."""
    if a <= 1994:
        return 0
    if a <= 1996:   # toda vitória vale 3; a derrota nos pênaltis vale 1 (conferido nas tabelas oficiais)
        return 3 if ganhou else 1 if penaltis else 0
    if a <= 1998:
        return (1 if penaltis else 2 if prorrogacao else 3) if ganhou else 0
    if a <= 2002:
        return (2 if prorrogacao else 3) if ganhou else 0 if perdeu else 1
    return 3 if ganhou else 0 if perdeu else 1


def ler_espn() -> dict:
    """{((mandante, visitante), data em Tóquio): (gols mandante, gols visitante)} dos jogos da ESPN (2006 em diante)."""
    saida = {}
    for arq in sorted((RAIZ / "data" / "coleta" / "jpn-1" / "espn").glob("jpn1_*.json")):
        for j in json.loads(arq.read_text(encoding="utf-8")):
            if j["situacao"] not in ("STATUS_FULL_TIME", "STATUS_FINAL_PEN", "STATUS_FINAL_AET") or j["gols_mandante"] in (None, ""):
                continue
            m, v = clube(j["mandante"]), clube(j["visitante"])
            if not (m and v):
                continue
            dia = (datetime.fromisoformat(j["data_hora"].replace("Z", "+00:00")) + timedelta(hours=9)).date().isoformat()
            saida[((m, v), dia)] = (int(j["gols_mandante"]), int(j["gols_visitante"]))
            lances = j["lances"]
            if j["situacao"] == "STATUS_FINAL_PEN":   # a disputa de pênaltis vem depois, como "Penalty - Scored": fora
                n_gols = int(j["gols_mandante"]) + int(j["gols_visitante"])
                idx_gols = [i for i, l in enumerate(lances) if l["gol"]]
                lances = [l for i, l in enumerate(lances) if not l["gol"] or i in idx_gols[:n_gols]]
            LANCES_ESPN[((m, v), dia)] = lances
    return saida


def conferir_espn(jogos: list[dict], espn: dict) -> tuple[int, list[str], Counter]:
    """Placares contra a ESPN e, nos iguais, os pênaltis e os autores dos gols contra (espn_gols.marcar)."""
    dif, ok, conta = [], 0, Counter()
    for j in jogos:
        k = (j["mandante"], j["visitante"])
        for d in (0, -1, 1):
            dia = (date.fromisoformat(j["data"]) + timedelta(days=d)).isoformat()
            if (k, dia) in espn:
                gm_e, gv_e = espn[(k, dia)]
                if (gm_e, gv_e) == (j["gm"], j["gv"]):
                    ok += 1
                    if not j.get("especial"):
                        espn_gols.marcar(j, LANCES_ESPN.get((k, dia), []), conta)
                else:
                    dif.append(f"{j['data']} {k[0]} {j['gm']}-{j['gv']} {k[1]} (ESPN {gm_e}-{gv_e})")
                break
    return ok, dif, conta


# ----------------------------------------------------------------------------------------------------- classificação por rodada
def por_rodada(temporada: str, jogos: list[dict], clf: list[dict]) -> list[dict]:
    clubes = [c["clube"] for c in clf]
    n = len(clubes)
    rebaixados = sum(1 for c in clf if c["situacao"] == "rebaixado")
    acum = {c: [0, 0, 0, 0, 0, 0, 0] for c in clubes}   # pts, j, v, e, d, gp, gc
    saida = []
    for r in sorted({j["rodada"] for j in jogos}):
        for j in (j for j in jogos if j["rodada"] == r):
            for c, gp, gc in ((j["mandante"], j["gm"], j["gv"]), (j["visitante"], j["gv"], j["gm"])):
                x = acum[c]
                x[1] += 1; x[5] += gp; x[6] += gc
                if gp > gc:
                    x[0] += 3; x[2] += 1
                elif gp == gc:
                    x[0] += 1; x[3] += 1
                else:
                    x[4] += 1
        ordem = sorted(clubes, key=lambda c: (-acum[c][0], -(acum[c][5] - acum[c][6]), -acum[c][5], c))
        for i, c in enumerate(ordem, 1):
            x = acum[c]
            zona = "titulo" if i == 1 else "rebaixamento" if i > n - rebaixados else "meio"
            saida.append({"temporada": temporada, "rodada": r, "clube": c, "posicao": i, "pontos": x[0], "jogos": x[1],
                          "vitorias": x[2], "empates": x[3], "derrotas": x[4], "gols_pro": x[5], "gols_contra": x[6],
                          "zona": zona})
    return saida


# ----------------------------------------------------------------------------------------------------- saída
def _chave_grafia(nome: str) -> str:
    """Sem acento, maiúscula, apóstrofo, hífen, ponto e espaço: "Hwang Sun-hong" = "Hwang Sun Hong", "Araújo" =
    "Araujo", "Yoshito Ōkubo" = "Yoshito Okubo"."""
    s = unicodedata.normalize("NFKD", nome)
    return re.sub(r"[^a-z0-9]", "", "".join(ch for ch in s if not unicodedata.combining(ch)).lower())


def juntar_grafias(itens: list[tuple[str, dict]], ordem: list[str]) -> tuple[dict, Counter]:
    """Parecer da revisão de 02/01/2027 (RC5-662, D-313): o mesmo jogador com 2 ou mais grafias no mesmo clube (gols e
    cartões juntos), na mesma temporada ou em temporadas seguidas, fica com um nome só, o mais usado no trecho (no
    empate, o com acento, depois o mais longo). itens: [(temporada, gol ou cartão)], mudados no lugar. Devolve
    {(temporada, clube, chave): nome que fica} e {temporada: jogadores juntados}. Os gols e cartões não mudam."""
    idx = {t: i for i, t in enumerate(ordem)}
    grupos: dict = defaultdict(lambda: defaultdict(Counter))
    for tp, d in itens:
        k = _chave_grafia(d.get("jogador") or "")
        if k:
            grupos[(d["clube"], k)][tp][d["jogador"]] += 1
    troca, juntados = {}, Counter()
    for (cl, _), por in grupos.items():
        tps = sorted(por, key=lambda t: idx[t])
        trechos = [[tps[0]]]
        for t in tps[1:]:
            (trechos[-1].append(t) if idx[t] == idx[trechos[-1][-1]] + 1 else trechos.append([t]))
        for tr in trechos:
            tot = Counter()
            for t in tr:
                tot.update(por[t])
            if len(tot) < 2:
                continue
            fica = max(tot, key=lambda n: (tot[n], sum(1 for ch in n if ord(ch) > 127), len(n), n))
            for t in tr:
                if set(por[t]) != {fica}:
                    juntados[t] += 1
                for n in por[t]:
                    if n != fica:
                        troca[(t, cl, n)] = fica
    for tp, d in itens:
        if d.get("jogador"):
            d["jogador"] = troca.get((tp, d["clube"], d["jogador"]), d["jogador"])
    final = {(tp, d["clube"], _chave_grafia(d["jogador"])): d["jogador"] for tp, d in itens if d.get("jogador")}
    return final, juntados


def escrever(nome: str, campos: list[str], linhas: list[dict]) -> None:
    with (PACOTE / f"{nome}.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=campos, extrasaction="ignore", lineterminator="\n")
        w.writeheader()
        for l in linhas:
            w.writerow({k: ("" if l.get(k) is None else l.get(k)) for k in campos})


def main() -> None:
    sys.stdout.reconfigure(encoding="utf-8")
    PACOTE.mkdir(parents=True, exist_ok=True)
    wiki = podio()
    wiki_art = artilheiros()
    espn = ler_espn()
    participantes: dict[str, set[str]] = {}
    res: dict[str, dict] = {}
    # primeiro sem o rebaixamento (que depende da edição seguinte), depois de novo com ele
    for passo in (1, 2):
        for i, e in enumerate(EDICOES):
            prox = None
            if passo == 2 and i + 1 < len(EDICOES) and e.temporada != "1991/92":
                prox = participantes[EDICOES[i + 1].temporada]
            r = jsl(e, prox) if e.era == "jsl" else especial(e, espn) if e.era == "especial" else j1(e, prox, espn)
            participantes[e.temporada] = {c["clube"] for c in r["clf"]}
            res[e.temporada] = r
    # RC5-662 (D-313): o mesmo jogador com dois nomes (MESMO_JOGADOR, com prova) e as grafias do mesmo jogador no clube
    # (gols e cartões); depois, a soma dos gols da liga por jogador (o artilheiro da J1) de novo, com os nomes que ficam
    itens = [(e.temporada, x) for e in EDICOES for j in res[e.temporada]["jogos"]
             for x in [*j.get("gols", []), *j.get("cartoes", [])]]
    juntos_prova = Counter()
    for tp, x in itens:
        if (tp, x["clube"], x["jogador"]) in MESMO_JOGADOR:
            x["jogador"] = MESMO_JOGADOR[(tp, x["clube"], x["jogador"])]
            juntos_prova[tp] += 1
    nome_final, juntados = juntar_grafias(itens, [e.temporada for e in EDICOES])
    for e in EDICOES:
        r = res[e.temporada]
        if juntos_prova[e.temporada]:
            r["obs"].append("autores e cartões: o Frank Ordenewitz vem também pelo apelido \"Otze\" no site da J.League e "
                            "fica \"Ordenewitz\" (Wikipédia en, Frank Ordenewitz: o apelido e os gols no JEF, D-313)")
        if juntados[e.temporada]:
            r["obs"].append(f"autores e cartões: {juntados[e.temporada]} jogador(es) com 2 grafias no mesmo clube (acento, "
                            "hífen ou espaço) ficam com uma só, a mais usada na temporada ou nas temporadas seguidas no "
                            "clube (D-313, os gols e cartões não mudam)")
        if e.era != "jsl":
            fora = ("Final", "Semifinal") if e.era == "j1" else ()
            por_jog = defaultdict(Counter)
            for j in r["jogos"]:
                if j.get("fase") not in fora:
                    for x in j.get("gols", []):
                        if x["tipo"] != "contra" and x["jogador"]:
                            por_jog[x["jogador"]][x["clube"]] += 1
            tot = {p_: sum(c.values()) for p_, c in por_jog.items()}
            maximo = max(tot.values(), default=0)
            r["art"] = [dict(x, jogador=p_, clube=por_jog[p_].most_common(1)[0][0], gols=n_)
                        for x in r["art"][:1] for p_, n_ in tot.items() if n_ == maximo]
            r["por_jog"] = por_jog
    art_ja = artilheiros_ja()
    ed_l, fa_l, pa_l, go_l, ca_l, cf_l, cr_l, pu_l, ar_l, co_l, rel = [], [], [], [], [], [], [], [], [], [], []
    for e in EDICOES:
        r = res[e.temporada]
        if e.era == "especial":   # fora da lista de campeões da Wikipédia em inglês; a Wikipédia ja dá o mesmo pódio
            obs_conf = (f"campeão {r['campeao']} e vice {r['vice']} pelo playoff (Wikipédia ja, J1百年構想リーグ: os mesmos)")
        else:
            w = wiki.get(e.temporada)
            assert w and w[0][0] == r["campeao"], (e.temporada, r["campeao"], w)
            vice_wiki = w[1][0] if len(w) > 1 else None
            obs_conf = f"campeão {r['campeao']} (Wikipédia, lista de campeões: {w[0][1]})"
            if vice_wiki != r["vice"]:
                obs_conf += f"; vice: {r['vice']} aqui, {vice_wiki} na Wikipédia"
        if r["difs"]:
            obs_conf += "; divergências explicadas no relatório"
        ed_l.append({"temporada": e.temporada, "ano_inicio": e.ano_inicio, "ano_fim": e.ano_fim, "nome_oficial": e.nome_oficial,
                     "num_clubes": r["num_clubes"], "pontos_vitoria": r["pv"], "formato": r["formato"], "campeao": r["campeao"],
                     "vice": r["vice"], "fontes": "RSSSF" if e.era == "jsl" else FONTE_JL,
                     "observacao": "; ".join(r["obs"] + ([EXPLICACOES[e.temporada]] if e.temporada in EXPLICACOES else [])),
                     "oficial": r.get("oficial", "")})
        for o, (f, tipo, serie, *ng) in enumerate(r["fases"], 1):
            fa_l.append({"temporada": e.temporada, "ordem": o, "fase": f, "tipo": tipo, "num_grupos": ng[0] if ng else "",
                         "formato_serie": serie,
                         "criterio": ("pontos (3 na vitória, 2 e 1 nos pênaltis), saldo de gols, gols pró" if e.era == "especial"
                                      else "pontos, saldo de gols, gols pró") if tipo in ("liga", "grupos") else
                                     ("gols no agregado, prorrogação e pênaltis no 2º jogo" if e.era == "especial"
                                      else "gols no agregado, gol fora, pênaltis") if serie == "ida_volta" else
                                     "prorrogação e pênaltis"})
        gols_ed = autores = 0
        fases_nome = {f for f, *_ in r["fases"]}
        for n, j in enumerate(sorted(r["jogos"], key=lambda j: (j.get("data") or "", j.get("fonte_id") or "")) if e.era != "jsl"
                              else r["jogos"], 1):
            pid = f"{e.ano_inicio}-{n:04d}"
            fase = j.get("fase", "Liga")
            assert fase in fases_nome
            obs = j["obs"]
            susp = SUSPENSO.get(str(j.get("fonte_id"))) if e.era != "jsl" else None
            if susp:   # D-259 (RC5-606): a data do início; a do complemento ficou só na ordem do id (o sorted acima)
                j = dict(j, data=susp[0], hora=susp[1])
                obs = (obs + "; " if obs else "") + susp[2]
            if j.get("arbitro"):
                obs = (obs + "; " if obs else "") + f"árbitro: {nome_jogador(j['arbitro'])}"
            pa_l.append({"id": pid, "temporada": e.temporada, "fase": fase, "grupo": j.get("grupo", ""), "rodada": j["rodada"],
                         "data": j["data"],
                         "hora": j.get("hora"), "mandante": j["mandante"], "visitante": j["visitante"], "gols_mandante": j["gm"],
                         "gols_visitante": j["gv"], "penaltis_mandante": j.get("pm"), "penaltis_visitante": j.get("pv"),
                         "resultado_especial": j.get("especial", ""), "estadio": j.get("estadio"), "cidade": "", "publico": j.get("publico"),
                         "fonte": "RSSSF" if e.era == "jsl" else FONTE_JL,
                         "fonte_id": f"jap{e.pagina % 100:02d}" if e.era == "jsl" else j["fonte_id"], "gols_texto": j.get("gols_texto", ""),
                         "observacao": obs})
            gols_ed += j["gm"] + j["gv"]
            for g in j.get("gols", []):
                go_l.append({"partida_id": pid, "clube": g["clube"], "jogador": g["jogador"], "minuto": g["minuto"],
                             "acrescimo": g["acrescimo"], "tipo": g["tipo"],
                             "fonte": FONTE_JL + (f"; ESPN ({g['espn']})" if g.get("espn") else "")})
                autores += 1
            for c in j.get("cartoes", []):
                ca_l.append({"partida_id": pid, "clube": c["clube"], "jogador": c["jogador"], "minuto": c["minuto"],
                             "acrescimo": c["acrescimo"], "cor": c["cor"], "fonte": FONTE_JL})
        for c in r["clf"]:
            cf_l.append(dict(c, temporada=e.temporada))
        if r["rodada_ok"]:
            cr_l += por_rodada(e.temporada, r["jogos"], r["clf"])
        for p in r["pub"]:
            pu_l.append(dict(p, temporada=e.temporada))
        # artilheiro oficial: lista da Wikipédia (a soma por nome da J.League erra quando o jogador tem dois nomes, como
        # "Otze" e "Ordenewitz" em 1994); a RSSSF (JSL) e a soma da J.League (J1) são a conferência
        if e.era == "especial":   # fora da lista da Wikipédia em inglês: a soma dos gols (a Wikipédia ja dá os mesmos)
            oficial = [(x["jogador"], x["clube"], "", x["gols"]) for x in r["art"]]
        else:
            oficial = wiki_art[e.temporada]
        if e.temporada in ARTILHEIRO_GOLS:
            oficial = [(j, cl, txt, ARTILHEIRO_GOLS[e.temporada][0]) for j, cl, txt, _ in oficial]
        # D-324 (02/01/2027): cada artilheiro com duas fontes. JSL: a lista da RSSSF (Top scorers da página) e a da
        # Wikipédia en; onde elas divergem, a Wikipédia ja (日本サッカーリーグ, 個人賞) com a en (D-312: batem aqui e
        # divergem em 2001, Will 20 na en e 24 na ja). J1: a soma dos gols da liga da J.League (95% ou mais com autor) e a
        # lista da Wikipédia en (ou a ja, onde a en erra: ARTILHEIRO_GOLS); o nome é o dos gols (RC5-662)
        gols_l = aut_l = 0
        for j in r["jogos"]:
            if (e.era == "especial" or j.get("fase", "Liga") not in ("Final", "Semifinal")) and not j.get("especial"):
                gols_l += j["gm"] + j["gv"]
                aut_l += sum(1 for x in j.get("gols", []) if x["jogador"])
        cobre = f"{aut_l} de {gols_l} gols {'dos jogos' if e.era == 'especial' else 'da liga'} com autor"
        rs_ok = {(cl, g) for _, cl, _, g in oficial} == {(x["clube"], x["gols"]) for x in r["art"]}
        for jog, cl, _, g in oficial:
            fonte = None
            if e.era == "especial":
                fonte = f"{FONTE_JL} (soma dos gols, {cobre}; Wikipédia ja, J1百年構想リーグ, a mesma) (D-324)"
            elif e.era == "jsl":
                pag = f"jap{e.pagina % 100:02d}"
                if rs_ok:
                    fonte = f"RSSSF ({pag}, Top scorers) e Wikipédia en (List of Japanese football champions) (D-75)"
                elif art_ja.get(e.ano_inicio) == g:
                    rs = "; ".join(f"{x['jogador']} {x['gols']}" for x in r["art"]) or "sem a lista de artilheiros"
                    fonte = (f"Wikipédia en (List of Japanese football champions) e Wikipédia ja (日本サッカーリーグ, 個人賞: "
                             f"{g}得点) (D-312: as duas batem aqui e divergem em 2001, Will 20 na en e 24 na ja; D-324); "
                             f"a RSSSF ({pag}) dá {rs}")
            else:
                cands = [p_ for p_, c in r["por_jog"].items() if sum(c.values()) == g and c[cl]]
                if len(cands) > 1:   # empate no clube: o do nome da lista
                    cands = [p_ for p_ in cands if _chave_grafia(jog).endswith(_chave_grafia(p_))
                             or _chave_grafia(p_).endswith(_chave_grafia(jog))] or cands
                if len(cands) == 1 and aut_l >= 0.95 * gols_l:
                    jog = cands[0]
                    if e.temporada in ARTILHEIRO_GOLS:
                        fonte = (f"soma dos gols da J.League ({cobre}) e Wikipédia ja (Jリーグアウォーズ, 得点王: "
                                 f"{art_ja.get(e.ano_inicio)}) (D-324); a lista de campeões da Wikipédia en dá "
                                 f"{wiki_art[e.temporada][0][3]}")
                    else:
                        fonte = (f"soma dos gols da J.League ({cobre}) e Wikipédia en (List of Japanese football "
                                 "champions) (D-324)")
            if fonte is None:   # D-324: uma fonte só, fica de fora
                r["obs"].append(f"artilheiro fora: só a Wikipédia en (List of Japanese football champions) dá {jog} ({cl}) "
                                f"com {g}; sem a 2ª fonte igual (D-324)")
                ed_l[-1]["observacao"] = "; ".join(r["obs"] + ([EXPLICACOES[e.temporada]] if e.temporada in EXPLICACOES else []))
                continue
            ar_l.append({"temporada": e.temporada, "jogador": jog, "clube": cl, "gols": g, "fonte": fonte})
        outra = "RSSSF" if e.era == "jsl" else "soma dos gols da J.League"
        if {(cl, g) for _, cl, _, g in oficial} != {(x["clube"], x["gols"]) for x in r["art"]}:
            r["art_dif"] = (f"artilheiro na Wikipédia: " + "; ".join(f"{j} ({cl}) {g}" for j, cl, _, g in oficial) +
                            f"; pela {outra}: " + "; ".join(f"{x['jogador']} ({x['clube']}) {x['gols']}" for x in r["art"]))
        r["art"] = [{"jogador": j, "clube": cl, "gols": g} for j, cl, _, g in oficial]
        if e.temporada in ARTILHEIRO_GOLS:
            r["art_dif"] = "gols corrigidos: " + ARTILHEIRO_GOLS[e.temporada][1]
        div = len({d.split(",")[0] for d in r["difs"]}) if r["difs"] else 0
        co_l.append({"temporada": e.temporada, "jogos": len(r["jogos"]), "jogos_esperados": r["esperados"],
                     "tabelas_conferidas": r["n_tabelas"], "tabelas_divergentes": min(div, r["n_tabelas"]), "gols": gols_ed,
                     "gols_com_autor": autores, "observacao": obs_conf})
        rel.append((e, r, gols_ed, autores, obs_conf))
    # grafias do ogol (o agente 1 tira os escudos dos calendários do ogol pelo nome) e da ESPN
    for e in EDICOES:
        if e.era == "jsl":
            continue
        presentes = participantes[e.temporada]
        for fonte, arq in (("ogol", RAIZ / "data" / "coleta" / "jpn-1" / "ogol" / f"{e.ano_inicio}.json"),
                           ("espn", RAIZ / "data" / "coleta" / "jpn-1" / "espn" / f"jpn1_{e.ano_inicio}.json")):
            if arq.exists():
                for j in json.loads(arq.read_text(encoding="utf-8")):
                    for n in (j["mandante"], j["visitante"]):
                        if clube(n) in presentes:
                            nome_clube(n, fonte, e.ano_inicio)
    # clubes
    cl_l = []
    for c in sorted(NOMES):
        cidade, prov = CLUBES[c]
        partes = []
        for fonte, nomes in sorted(NOMES[c].items()):
            for nome, anos in sorted(nomes.items(), key=lambda x: min(x[1])):
                partes.append(f"{fonte}:{nome}:{faixa(anos)}")
        cl_l.append({"clube": c, "regiao": prov, "cidade": cidade, "pais": "JPN", "nomes_fonte": "|".join(partes)})
    (PACOTE / "competicao.json").write_text(json.dumps({
        "slug": "jpn-1", "nome": "Campeonato Japonês", "nome_curto": "Japonês", "tipo": "liga", "nivel": 1, "pais": "JPN",
        "pais_nome": "Japão", "regiao": None, "confederacao": "AFC", "rotulo_painel": "Japonês",
        "menu_painel": "Japão · 1ª divisão", "do_painel": "do Campeonato Japonês", "o_painel": "o Campeonato Japonês",
        "observacao": "Japan Soccer League (JSL, amadora, 1965 a 1991/92) e J.League/J1 (1993 em diante); 1992 sem liga"},
        ensure_ascii=False, indent=1), encoding="utf-8")
    escrever("paises", ["codigo", "nome", "confederacao"], [{"codigo": "JPN", "nome": "Japão", "confederacao": "AFC"}])
    escrever("clubes", ["clube", "regiao", "cidade", "pais", "nomes_fonte"], cl_l)
    escrever("edicoes", ["temporada", "ano_inicio", "ano_fim", "nome_oficial", "num_clubes", "pontos_vitoria", "formato", "campeao",
                         "vice", "fontes", "observacao", "oficial"], ed_l)
    escrever("fases", ["temporada", "ordem", "fase", "tipo", "num_grupos", "formato_serie", "criterio"], fa_l)
    escrever("partidas", ["id", "temporada", "fase", "grupo", "rodada", "data", "hora", "mandante", "visitante", "gols_mandante",
                          "gols_visitante", "penaltis_mandante", "penaltis_visitante", "resultado_especial", "estadio", "cidade",
                          "publico", "fonte", "fonte_id", "gols_texto", "observacao"], pa_l)
    escrever("gols", ["partida_id", "clube", "jogador", "minuto", "acrescimo", "tipo", "fonte"], go_l)
    escrever("cartoes", ["partida_id", "clube", "jogador", "minuto", "acrescimo", "cor", "fonte"], ca_l)
    escrever("classificacao_final", ["temporada", "posicao", "clube", "jogos", "vitorias", "empates", "derrotas", "gols_pro",
                                     "gols_contra", "pontos", "ajuste_pontos", "situacao", "fonte", "observacao"], cf_l)
    escrever("classificacao_rodada", ["temporada", "rodada", "clube", "posicao", "pontos", "jogos", "vitorias", "empates",
                                      "derrotas", "gols_pro", "gols_contra", "zona"], cr_l)
    escrever("tabelas_publicadas", ["temporada", "fase", "grupo", "posicao", "nome_fonte", "clube", "jogos", "vitorias", "empates",
                                    "derrotas", "gols_pro", "gols_contra", "pontos", "fonte"], pu_l)
    escrever("artilheiros", ["temporada", "jogador", "clube", "gols", "fonte"], ar_l)
    escrever("conferencia", ["temporada", "jogos", "jogos_esperados", "tabelas_conferidas", "tabelas_divergentes", "gols",
                             "gols_com_autor", "observacao"], co_l)
    relatorio(rel, cl_l, pa_l, go_l, ca_l)
    print(f"{len(ed_l)} edições, {len(pa_l)} jogos, {len(go_l)} gols com autor, {len(ca_l)} cartões, {len(cl_l)} clubes")
    for e, r, *_ in rel:
        if r["difs"] or r.get("gols_dif") or (r.get("espn") and r["espn"][1]) or (r.get("ogol") and r["ogol"][1]):
            print(e.temporada, "| difs:", r["difs"][:4], "| gols:", r.get("gols_dif", [])[:3], "| espn:", (r.get("espn") or (0, []))[1][:3],
                  "| ogol:", (r.get("ogol") or (0, []))[1][:5])


def relatorio(rel, cl_l, pa_l, go_l, ca_l) -> None:
    from relatorio import escrever_relatorio
    escrever_relatorio(RELATORIO, rel, cl_l, pa_l, go_l, ca_l)


if __name__ == "__main__":
    main()
