"""Monta o pacote da liga das Ilhas Marianas do Norte (nmi-1) em data/coleta/nmi-1/pacote/.

- Edições: o escopo aprovado pelo Guilherme em 23/12/2026 (opção A, 33 edições): a lista de campeões da RSSSF inteira,
  de 2006/07 a 2026, um torneio (Spring ou Fall) por edição, como o Apertura e o Clausura do Belize (campeoes.py): os 31
  títulos e 2018 Fall e 2020 Spring, abandonados, sem campeão, com a tabela do abandono. Fora: 2005 (cancelado), 2015
  Fall e 2020 Fall (não disputados), a divisão B (Division B, Division 2, MSL 2), as copas, o Marianas Club Championship
  e o futebol feminino.
- Jogos: da RSSSF (fontes.py), com a data (o ano pela edição, ler_rsssf.ano_da_data), a rodada, a fase e o estádio. Os
  resultados sem placar ("bt", "lt", "drw") e os W.O. entram com o código de resultado_especial (vit_m, vit_v, emp,
  wo_m, wo_v, awd); os "-" e "n/p" ficam fora (na observação). Os playoffs são fases da edição (decisão do Guilherme):
  quartas, semifinal, 3º lugar, final; 2014 Fall com a M-League Cup; 2022 Fall com os "jogos finais".
  2021 Fall: os 15 jogos da fase regular, que a RSSSF não tem, das notas do Saipan Tribune e do Marianas Variety
  republicadas no site da NMIFA (explicacoes.JOGOS_NMIFA; cache em data/coleta/nmi-1/nmifa/posts.json), com o id depois
  dos jogos da RSSSF (os ids de antes não mudam).
- Classificação: a tabela final da RSSSF (ou a do abandono, ou a última que houver: CLASSIFICACAO), com o campeão e o
  vice (o finalista) em cima, depois a fase alcançada no playoff (D-02, D-263: o 3º e o 4º pela disputa do 3º lugar; os
  perdedores da semifinal, os das quartas e os da rodada preliminar, cada um na ordem da tabela) e os outros na ordem da
  tabela, como no aus-1; os números são os da fase regular. 2011 só
  com o campeão (o carregador põe o campeão em 1º).
- Conferência: a tabela calculada dos jogos x a da RSSSF; a tabela e a matriz da Wikipédia x a RSSSF; o campeão do ogol
  (só o campeão: as edições do ogol não têm jogos).

Uso: python coleta/nmi-1/importar.py [temporada ...]   (ex.: "2012 Fall" 2026)
"""
from __future__ import annotations

import csv
import json
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
import fontes as F  # noqa: E402
import ler_rsssf  # noqa: E402
import wiki  # noqa: E402
from campeoes import lista  # noqa: E402
from clubes_nmi import CLUBES, clube  # noqa: E402
from explicacoes import (ARTILHEIRO, ARTILHEIRO_FORA, CLASSIFICACAO_EXTRA, CONSERTA_TEXTO, JOGOS_NMIFA,  # noqa: E402
                         OBS_JOGO, REBAIXADOS_NOTA, SEM_VICE, TABELA_RSSSF, TEXTO_TEMPORADA)
from ler_rsssf import anos  # noqa: E402

RAIZ = AQUI.parent.parent
DADOS = RAIZ / "data" / "coleta" / "nmi-1"
PACOTE = DADOS / "pacote"
ORDEM_FASE = ["Liga", "Rodada preliminar", "Quartas de final", "Semifinal", "Disputa do 5º lugar", "Disputa do 3º lugar",
              "Final", "Jogos finais"]
TITULO_FINAL = re.compile(r"^(Final Table|Final Standings|Table at abandonment|Top Final Table|Final Ranking)")
# a tabela da classificação, quando não é a última de título "final": temporada -> título
CLASSIFICACAO = {"2008 Spring": "Top of Table", "2011": None, "2023 Spring": None}
# a classificação pelo playoff (sem os números): campeão, vice, vencedor e perdedor do 3º lugar
PELO_PLAYOFF = {"2008 Fall", "2023 Spring"}
# os jogos com clube de fora da tabela ficam de fora (2013/14: os "Inter-Division Matches" com a divisão 2)
SO_DA_TABELA = {"2013/14"}
# tabelas publicadas além da da classificação (a última completa ou a do meio): temporada -> títulos
TABELAS_EXTRA = {"2008 Spring": ["Table"], "2010": ["Table"], "2011": ["Table"], "2023 Spring": ["Table (Apr 5)"],
                 "2023 Fall": ["Reported Table (Nov 6)"], "2013/14": []}
NOME_FASE_PT = {"Rodada preliminar": "rodada preliminar", "Quartas de final": "quartas de final", "Semifinal": "semifinal",
                "Disputa do 5º lugar": "disputa do 5º lugar", "Disputa do 3º lugar": "disputa do 3º lugar", "Final": "final",
                "Jogos finais": "jogos finais"}


def _tabelas(tp: str) -> list[list[dict]]:
    """As tabelas do trecho com o clube; as repetidas (a RSSSF põe a final no começo e no fim) saem."""
    saida, vistas = [], set()
    for t in ler_rsssf.pagina(tp)["tabelas"]:
        k = tuple((x["pos"], x["nome"], x["jogos"], x["pontos"]) for x in t)
        if k in vistas:
            continue
        vistas.add(k)
        saida.append([dict(x, clube=F._c(x["nome"], tp)) for x in t])
    return saida


def tabela_calc(jogos: list[dict]) -> dict[str, dict]:
    t = defaultdict(lambda: {"jogos": 0, "v": 0, "e": 0, "d": 0, "gp": 0, "gc": 0, "pontos": 0, "sem_gols": 0})
    for j in jogos:
        res = j["esp"]
        if j["gm"] is not None:
            gm, gv = j["gm"], j["gv"]
            r = "m" if gm > gv else "v" if gv > gm else "e"
        else:
            r = {"vit_m": "m", "wo_m": "m", "vit_v": "v", "wo_v": "v", "emp": "e"}[res]
        for c, lado, gp, gc in ((j["mandante"], "m", j["gm"], j["gv"]), (j["visitante"], "v", j["gv"], j["gm"])):
            x = t[c]
            x["jogos"] += 1
            if gp is None:
                x["sem_gols"] += 1
            else:
                x["gp"] += gp
                x["gc"] += gc
            k = "e" if r == "e" else "v" if r == lado else "d"
            x[k] += 1
            x["pontos"] += 3 if k == "v" else 1 if k == "e" else 0
    return t


def _final(jogos: list[dict], fase: str) -> tuple[str | None, str | None]:
    """(vencedor, perdedor) do jogo único da fase."""
    js = [j for j in jogos if j["fase"] == fase]
    if len(js) != 1:
        return None, None
    j = js[0]
    if j["gm"] is not None and j["gm"] != j["gv"]:
        m_ganhou = j["gm"] > j["gv"]
    elif j["pm"] is not None:
        m_ganhou = j["pm"] > j["pv"]
    elif j["esp"] in ("vit_m", "wo_m", "vit_v", "wo_v"):
        m_ganhou = j["esp"].endswith("_m")
    else:
        return None, None
    return (j["mandante"], j["visitante"]) if m_ganhou else (j["visitante"], j["mandante"])


def _perdedor(j: dict) -> str | None:
    """O perdedor do jogo único do mata-mata (pelo placar, pelos pênaltis ou pelo código do resultado sem placar)."""
    if j["gm"] is not None and j["gm"] != j["gv"]:
        m_ganhou = j["gm"] > j["gv"]
    elif j["pm"] is not None:
        m_ganhou = j["pm"] > j["pv"]
    elif j["esp"] in ("vit_m", "wo_m", "vit_v", "wo_v"):
        m_ganhou = j["esp"].endswith("_m")
    else:
        return None
    return j["visitante"] if m_ganhou else j["mandante"]


def _pelo_mata_mata(jogos: list[dict], topo: list[str], tabela: list[str], nota: dict) -> list[str]:
    """A ordem depois do campeão e do vice pela fase alcançada no playoff (D-02, D-263, regra comum de 30/12/2026): o 3º e
    o 4º pela disputa do 3º lugar; depois os perdedores da semifinal, os das quartas e os da rodada preliminar, cada
    grupo na ordem da tabela da fase regular (uma tabela só, a última fase de liga que todos jogaram: D-268); os outros
    seguem a tabela (no importar). Só os clubes da tabela; a nota de cada um vai em "nota"."""
    saida = list(topo)
    for fase, n in (("Disputa do 3º lugar", "3º"), ("Disputa do 5º lugar", "5º")):
        g, p = _final(jogos, fase)
        for c, txt in ((g, f"venceu a disputa do {n} lugar"), (p, f"perdeu a disputa do {n} lugar")):
            if c and c not in saida and c in tabela:
                saida.append(c)
                nota[c] = txt
    for fase in ("Semifinal", "Quartas de final", "Rodada preliminar"):
        fora = {c for j in jogos if j["fase"] == fase and (c := _perdedor(j))}
        for c in [c for c in tabela if c in fora and c not in saida]:
            saida.append(c)
            nota[c] = f"eliminado na {NOME_FASE_PT[fase]}" if fase != "Quartas de final" else "eliminado nas quartas de final"
    return saida[len(topo):]


def edicao(of: dict) -> dict:
    tp, camp = of["temporada"], of["campeao"]
    r = {"tp": tp, "of": of, "jogos": [], "clf": [], "pub": [], "fases": [], "difs": [], "obs": [], "conf": {},
         "fonte_jogos": "nenhuma", "esperados": None, "formato": "", "n": 0, "vice": None}
    if tp in TEXTO_TEMPORADA:
        r["obs"].append(TEXTO_TEMPORADA[tp])
    tabs = _tabelas(tp)
    fid = ler_rsssf.TRECHO[tp][0][:-5]
    # a tabela da classificação
    titulo = CLASSIFICACAO.get(tp, "")
    if titulo == "":
        finais = [t for t in tabs if TITULO_FINAL.match(t[0]["titulo"])]
        tab = (finais or tabs or [[]])[-1]
    elif titulo is None:
        tab = []
    else:
        tab = [t for t in tabs if t[0]["titulo"] == titulo][-1]
    div = {x["clube"] for t in tabs for x in t} if tp in SO_DA_TABELA else None
    jogos, sem, fora = F.rsssf_jogos(tp, div)
    if jogos:
        r["fonte_jogos"] = "RSSSF"
    if tp in JOGOS_NMIFA:   # os jogos que a RSSSF não tem (explicacoes.JOGOS_NMIFA), com o id depois dos da RSSSF
        jogos += [nmifa_jogo(x, tp, k) for k, x in enumerate(JOGOS_NMIFA[tp])]
        r["fonte_jogos"] = "RSSSF e NMIFA (notas do Saipan Tribune e do Marianas Variety)"
    for j in jogos:
        nota = OBS_JOGO.get((tp, j["fase"], j["mandante"], j["visitante"]))
        if nota:
            j["obs"].append(nota)
    if sem:
        r["obs"].append("sem resultado na RSSSF, fora dos jogos (\"-\" ou \"n/p\": não jogado ou sem o resultado): "
                        + "; ".join(f"{x['mandante']} x {x['visitante']}" + (f" ({x['data']})" if x["data"] else "")
                                    for x in sem))
    if fora:
        r["obs"].append(f"{len(fora)} jogos com clubes da divisão 2 (\"Inter-Division Matches\"), fora do pacote: "
                        + "; ".join(f"{x['mandante']} {x['gm']}-{x['gv']} {x['visitante']}" for x in fora))
    for j in jogos:
        if j["autores"]:
            j["gols"], j["gols_texto"] = autores(j)
    liga = [j for j in jogos if j["fase"] == "Liga"]
    repetidos = [f"{m} x {v}" for (m, v), k in Counter((j["mandante"], j["visitante"]) for j in liga).items() if k > 1]
    if repetidos:
        r["obs"].append(f"a lista da RSSSF põe o mesmo clube na frente em mais de um jogo de {len(repetidos)} par(es) "
                        f"({'; '.join(repetidos)}): a liga joga num campo só por vez (o Oleai Sports Complex, o Hopwood "
                        f"Middle School, o NMI Soccer Training Center), e o mandante é só o da lista")
    # vice: o perdedor da final; senão o 2º da tabela
    ganhou, perdeu = _final(jogos, "Final")
    if camp and ganhou and ganhou != camp:
        r["difs"].append(f"o vencedor da final ({ganhou}) não é o campeão da lista ({camp})")
    vice = perdeu if camp and ganhou == camp else None
    # a classificação
    ordem = []
    nota_mm: dict[str, str] = {}   # a fase alcançada no playoff (_pelo_mata_mata)
    if tp in PELO_PLAYOFF:
        g3, p3 = _final(jogos, "Disputa do 3º lugar")
        ordem = [(c, None) for c in (camp, vice, g3, p3) if c]
        if tp == "2008 Fall":   # a ordem da fase de grupo (sem os números) fica em tabelas_publicadas
            r["pub_tabs"] = [tabs[0]]
    else:
        linhas = [dict(x) for x in tab]
        if tp in CLASSIFICACAO_EXTRA:   # os que faltam na tabela, sem os números (explicacoes.CLASSIFICACAO_EXTRA)
            for c, fonte, *nums in CLASSIFICACAO_EXTRA[tp]:   # com a campanha, quando a fonte a dá (2021 Fall)
                x = {"clube": c, "nome": c, "jogos": None, "v": None, "e": None, "d": None, "gp": None, "gc": None,
                     "pontos": None, "obs": "", "fonte_extra": fonte}
                x.update(nums[0] if nums else {})
                linhas.append(x)
        if not vice and camp and tp not in SEM_VICE:
            outros = [x["clube"] for x in linhas if x["clube"] != camp]
            vice = outros[0] if outros else None
        topo = [c for c in (camp, vice) if c] + _pelo_mata_mata(jogos, [c for c in (camp, vice) if c],
                                                                [x["clube"] for x in linhas], nota_mm)
        ordem = [(x["clube"], x) for c in topo for x in linhas if x["clube"] == c] + \
                [(x["clube"], x) for x in linhas if x["clube"] not in topo]
        r["pub_tabs"] = ([tab] if tab else []) + [t for t in tabs if t is not tab and t[0]["titulo"] in TABELAS_EXTRA.get(tp, [])]
    r["vice"] = vice
    for i, (c, x) in enumerate(ordem, 1):
        x = x or {}
        ajuste = ""
        if x.get("pontos") is not None and x.get("v") is not None and x["pontos"] != 3 * x["v"] + x["e"]:
            ajuste = x["pontos"] - (3 * x["v"] + x["e"])
            r["obs"].append(f"{c}: {ajuste:+d} ponto(s) na tabela da RSSSF")
        sit = "campeao" if c == camp else "rebaixado" if re.search(r"(?i)relegated", x.get("obs", "")) else ""
        obs = "campeão (venceu a final)" if c == camp and ganhou == camp else \
              "vice (perdeu a final)" if c == vice and ganhou == camp else ""
        obs = obs or nota_mm.get(c, "")
        if sit == "rebaixado":
            obs = "; ".join(x for x in (obs, REBAIXADOS_NOTA[(tp, c)]) if x)   # a prova (explicacoes.REBAIXADOS_NOTA)
        if tp in PELO_PLAYOFF:
            obs = {1: "campeão (venceu a final)", 2: "vice (perdeu a final)", 3: "venceu a disputa do 3º lugar",
                   4: "perdeu a disputa do 3º lugar"}.get(i, "")
        fonte = x.get("fonte_extra") or (f"RSSSF ({fid}: {x['titulo']})" if x.get("titulo") else f"RSSSF ({fid}: playoff)")
        r["clf"].append({"posicao": i, "clube": c, "jogos": x.get("jogos"), "vitorias": x.get("v"), "empates": x.get("e"),
                         "derrotas": x.get("d"), "gols_pro": x.get("gp"), "gols_contra": x.get("gc"),
                         "pontos": x.get("pontos"), "ajuste_pontos": ajuste, "situacao": sit, "fonte": fonte,
                         "observacao": obs})
    for t in r.get("pub_tabs", []):
        for x in t:
            r["pub"].append({"fase": "Liga", "grupo": "", "posicao": x["pos"], "nome_fonte": x["nome"], "clube": x["clube"],
                             "jogos": x["jogos"], "vitorias": x["v"], "empates": x["e"], "derrotas": x["d"],
                             "gols_pro": x["gp"], "gols_contra": x["gc"], "pontos": x["pontos"],
                             "fonte": f"RSSSF ({fid}: {x['titulo'] or 'Table'})"})
    # participantes
    part = {c for c, _ in ordem} | {j[k] for j in jogos for k in ("mandante", "visitante")} | \
           {x["clube"] for t in tabs for x in t}
    r["n"] = len(part)
    # tabela calculada x a da RSSSF (só os números que a RSSSF dá)
    calc = tabela_calc(liga)
    for x in tab if liga else []:   # sem os jogos da fase regular (2013 Spring, 2016 Spring) não há o que conferir
        if x["jogos"] is None and x["pontos"] is None:
            continue
        cc = calc.get(x["clube"], {"jogos": 0, "v": 0, "e": 0, "d": 0, "gp": 0, "gc": 0, "pontos": 0, "sem_gols": 0})
        campos = [k for k in ("jogos", "v", "e", "d", "pontos") if x[k] is not None]
        if not cc["sem_gols"]:
            campos += [k for k in ("gp", "gc") if x[k] is not None]
        a, b = tuple(x[k] for k in campos), tuple(cc[k] for k in campos)
        if a != b:
            r["difs"].append(f"tabela, {x['clube']}: RSSSF {dict(zip(campos, a))}, jogos {dict(zip(campos, b))}")
    # os jogos esperados da fase regular: pela tabela, quando ela tem todos os clubes; senão, pelos jogos do 1º (todos
    # jogam o mesmo número de vezes: 2008 Spring, 2010, 2021 Fall, 2023 Fall)
    n_liga = len({x["clube"] for t in tabs for x in t} | {j[k] for j in liga for k in ("mandante", "visitante")})
    esperados_liga = None
    if liga and tab and all(x["jogos"] is not None for x in tab):
        esperados_liga = sum(x["jogos"] for x in tab) // 2 if len(tab) == n_liga else n_liga * tab[0]["jogos"] // 2
    if esperados_liga is not None:
        r["esperados"] = esperados_liga + sum(1 for j in jogos if j["fase"] != "Liga")
    # RSSSF x Wikipédia (tabela e matriz)
    conferir_wiki(r, tab, liga)
    if tp in TABELA_RSSSF:
        r["obs"].append(TABELA_RSSSF[tp])
    if tp in ARTILHEIRO_FORA:
        r["obs"].append(ARTILHEIRO_FORA[tp])
    r["jogos"] = jogos
    fases = [f for f in ORDEM_FASE if any(j["fase"] == f for j in jogos)]
    r["fases"] = [(f, "liga" if f == "Liga" else "mata_mata", "pontos_corridos" if f == "Liga" else "jogo_unico")
                  for f in fases]
    r["formato"] = formato(r, tab, liga, fases)
    return r


def nmifa_jogo(x: dict, tp: str, k: int) -> dict:
    """O jogo de explicacoes.JOGOS_NMIFA no formato de fontes.rsssf_jogos (fase "Liga"; "novo": o id vem depois dos da
    RSSSF, para os ids de antes não mudarem)."""
    lados = (x["mandante"], x["visitante"])
    gols = []
    for lado, nome, mi, tipo in x.get("gols", []):
        mi, ac = mi if isinstance(mi, tuple) else (mi, None)
        gols.append({"clube": lados[lado == "v"], "jogador": nome, "minuto": mi, "acrescimo": ac, "tipo": tipo,
                     "fonte": "NMIFA"})
    if gols:
        assert (sum(g["clube"] == lados[0] for g in gols), sum(g["clube"] == lados[1] for g in gols)) ==                (x["gm"], x["gv"]), (tp, x)
    post = next(p for p in nmifa_posts() if p["id"] == x["post"])
    return {"mandante": x["mandante"], "visitante": x["visitante"], "gm": x.get("gm"), "gv": x.get("gv"), "pm": None,
            "pv": None, "prorrogacao": False, "data": x["data"], "rodada": None, "fase": "Liga", "grupo": "",
            "estadio": "NMI Soccer Training Center", "cidade": "Koblerville", "fonte": "NMIFA",
            "fonte_id": post["link"].split("nmifa.com/")[1].strip("/"), "autores": "", "nota": "", "esp": x.get("esp", ""),
            "campo": None, "obs": [x["nota"]], "gols": gols, "gols_texto": x.get("gols_texto", ""), "linha": "",
            "ordem": (x["data"] or x["data_ordem"], 10000 + k), "novo": True,
            **({"data_ordem": x["data_ordem"]} if x.get("data_ordem") and not x["data"] else {})}


_POSTS: list[dict] = []


def nmifa_posts() -> list[dict]:
    """As notas da NMIFA guardadas em data/coleta/nmi-1/nmifa/posts.json (id, data, link, título e texto)."""
    if not _POSTS:
        _POSTS.extend(json.loads((DADOS / "nmifa" / "posts.json").read_text(encoding="utf-8")))
    return _POSTS


def conferir_wiki(r: dict, tab: list[dict], liga: list[dict]) -> None:
    tp = r["tp"]
    wt = {x["clube"]: x for x in wiki.tabela(tp) if x["clube"]}
    if tp in wiki.TABELA_EXTRA:   # a tabela da 8ª rodada de 2008 Spring x a "Table" da RSSSF
        nossa = next((t for t in _tabelas(tp) if t[0]["titulo"] == "Table"), [])
        we = {x["clube"]: x for x in wiki.tabela(tp, wiki.TABELA_EXTRA[tp])}
        r["conf"]["Wikipédia (tabela da 8ª rodada)"] = sum(
            1 for x in nossa if x["clube"] in we and (x["jogos"], x["v"], x["e"], x["d"], x["gp"], x["gc"]) ==
            tuple(we[x["clube"]][k] for k in ("jogos", "v", "e", "d", "gp", "gc")))
    if wt and tab and any(w["jogos"] is not None for w in wt.values()):
        ok = 0
        for x in tab:
            w = wt.get(x["clube"])
            if not w:
                r["difs"].append(f"tabela da Wikipédia sem {x['clube']}")
                continue
            campos = [k for k in ("jogos", "v", "e", "d", "gp", "gc") if x[k] is not None and w[k] is not None]
            if not campos:
                continue
            a, b = tuple(x[k] for k in campos), tuple(w[k] for k in campos)
            if a != b:
                r["difs"].append(f"tabela RSSSF x Wikipédia, {x['clube']}: {dict(zip(campos, a))} x {dict(zip(campos, b))}")
            else:
                ok += 1
        for c in sorted(set(wt) - {x["clube"] for x in tab}):
            r["difs"].append(f"tabela da Wikipédia com {c}, fora da tabela da RSSSF")
        r["conf"]["Wikipédia"] = ok
    mz = wiki.matriz(tp)
    if mz:
        # por par de clubes (com dois turnos, os placares do par sem a ordem)
        iguais = 0
        nossos = defaultdict(list)
        for j in liga:
            if j["gm"] is not None:
                nossos[(j["mandante"], j["visitante"])].append(j)
        for par, js in nossos.items():
            resto = list(mz.get(par, []))
            # a matriz de 2008 Spring e a de 2010 têm um jogo só por par (o 1º turno): o 2º jogo do par não é diferença
            so_um = len(js) > len(mz.get(par, []))
            for j in js:
                if (j["gm"], j["gv"]) in resto:
                    resto.remove((j["gm"], j["gv"]))
                    iguais += 1
                elif par in mz and not so_um:
                    r["difs"].append(f"{j['data']} {j['mandante']} {j['gm']}-{j['gv']} {j['visitante']} (matriz da "
                                     f"Wikipédia: {', '.join(f'{a}-{b}' for a, b in mz[par])})")
        r["conf"]["matriz da Wikipédia"] = iguais


def formato(r: dict, tab: list[dict], liga: list[dict], fases: list[str]) -> str:
    tp = r["tp"]
    if tp in FORMATO:
        s = FORMATO[tp]
    else:
        n = len(tab) or r["n"]
        jc = max((x["jogos"] or 0 for x in tab), default=0)
        voltas = round(jc / (n - 1)) if n > 1 and jc else 0
        turnos = {1: "turno único", 2: "turno e returno", 3: "três turnos"}.get(voltas, "")
        s = f"pontos corridos, {n} clubes" + (f", {turnos}" if turnos else "")
    po = [NOME_FASE_PT[f] for f in fases if f != "Liga"]
    if po and "playoff" not in s and "jogos finais" not in s:
        s += (" e jogos finais" if po == ["jogos finais"] else " e playoff (" + ", ".join(po[:-1]) + (" e " if len(po) > 1 else "") + po[-1] + ")")
    if not r["of"]["campeao"]:
        s += " (abandonada: a tabela do abandono)"
    if r["jogos"] and (r["esperados"] and len(r["jogos"]) < r["esperados"] or tp in INCOMPLETOS):
        s = "jogos incompletos; " + s
    return s


# o formato escrito à mão, onde a tabela não diz (sem os jogos de cada clube)
FORMATO = {
    "2008 Spring": "pontos corridos, 6 clubes, turno e returno (a tabela final tem 9 jogos de cada: a 10ª rodada não "
                   "aparece na RSSSF)",
    "2013 Spring": "sem jogos (só os 2 primeiros da tabela final, com 10 jogos cada)",
    "2016 Spring": "sem jogos (só a tabela de 21/04, com 5 clubes e 6 ou 7 jogos cada)",
    "2008 Fall": "fase de grupo com 4 clubes (só a ordem final) e playoff (semifinal, disputa do 3º lugar e final)",
    "2010": "pontos corridos, 8 clubes, turno e returno",
    "2011": "pontos corridos, 6 clubes, turno e returno",
    "2016 Fall": "pontos corridos, 6 clubes, turno único",
    "2021 Fall": "pontos corridos, 6 clubes, turno único",
    "2022 Spring": "fase regular, 5 clubes (tabela de 3/06) e playoff com 8 clubes (5 da divisão A e 3 da divisão B; só a final)",
    "2023 Spring": "pontos corridos, 6 clubes, turno e returno",
    "2023 Fall": "pontos corridos, 6 clubes, turno e returno",
}
# as edições com só parte dos jogos (a tabela não dá o número de jogos de cada clube, ou a fase regular falta)
INCOMPLETOS = {"2008 Fall", "2010", "2011", "2016 Fall", "2022 Spring", "2023 Spring", "2023 Fall"}


def autores(j: dict) -> tuple[list[dict], str]:
    """Os autores da linha de baixo do jogo; sem fechar com o placar, ficam em gols_texto."""
    lados = ler_rsssf.autores(j["autores"])
    txt = j["autores"].strip("[] ")
    if lados is None or j["gm"] is None or j["esp"] == "awd":
        return [], txt
    if len(lados) == 1:   # sem ";": todos do lado que fez gol
        lados = [lados[0], []] if j["gm"] and not j["gv"] else [[], lados[0]] if j["gv"] and not j["gm"] else []
    if len(lados) != 2 or (len(lados[0]), len(lados[1])) != (j["gm"], j["gv"]):
        return [], txt
    gols = []
    for i, lado in enumerate(lados):
        for nome, mi, ac, tipo in lado:
            gols.append({"clube": (j["mandante"], j["visitante"])[i], "jogador": nome, "minuto": mi, "acrescimo": ac,
                         "tipo": tipo, "fonte": "RSSSF"})
    return gols, ""


def escrever(nome: str, campos: list[str], linhas: list[dict]) -> None:
    with (PACOTE / f"{nome}.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=campos, extrasaction="ignore", lineterminator="\n")
        w.writeheader()
        for l in linhas:
            w.writerow({k: ("" if l.get(k) is None else l.get(k)) for k in campos})


def nome_oficial(tp: str) -> str:
    """Os nomes da época, sem o patrocinador: Northern Mariana Islands Invitational Championship (2006/07 a 2009), NMIFA
    Men's Invitational Football League (2010, 2011), M-League Division 1 (2012 a 2020; "Division A" de 2016 Fall em
    diante) e Marianas Soccer League 1 (2021 em diante)."""
    ano = int(tp[:4])
    if ano <= 2009:
        return f"Northern Mariana Championship {tp}"
    if ano <= 2011:
        return f"NMIFA Men's League {tp}"
    if ano <= 2020:
        return f"M-League Division 1 {tp}"
    return f"Marianas Soccer League 1 {tp}"


def conferir_ogol(res: list[dict]) -> dict[str, str]:
    """O campeão de cada edição anual do ogol x os das edições do ano (as que começam ou terminam nele)."""
    saida = {}
    for o in F.ogol_campeoes():
        if not o["campeao"]:
            continue
        ano = int(o["rotulo"][:4])
        do_rotulo = {ano, ano + 1} if "/" in o["rotulo"] else {ano}   # "2014/15", "2020/21": os dois anos
        c = clube(o["campeao"]) or o["campeao"]
        nossas = [r for r in res if do_rotulo & set(anos(r["tp"]))]
        if not nossas:
            continue
        if any(r["of"]["campeao"] == c for r in nossas):
            for r in nossas:
                if r["of"]["campeao"] == c:
                    r["conf"]["ogol (campeão)"] = f"igual ({o['campeao']}, edição \"{o['rotulo']}\")"
        else:
            for r in nossas:
                r["difs"].append(f"o ogol (edição \"{o['rotulo']}\", só com o campeão) dá {o['campeao']}")
            saida[o["rotulo"]] = o["campeao"]
    return saida


def main() -> None:
    sys.stdout.reconfigure(encoding="utf-8")
    PACOTE.mkdir(parents=True, exist_ok=True)
    so = set(sys.argv[1:])
    res = [edicao(o) for o in lista() if not so or o["temporada"] in so]
    conferir_ogol(res)
    for r in res:
        r["obs"] += [f"correção na página da RSSSF: {motivo}" for (t, _), (_, _, motivo) in CONSERTA_TEXTO.items()
                     if t == r["tp"]]
    ed_l, fa_l, pa_l, go_l, cf_l, pu_l, ar_l, co_l = [], [], [], [], [], [], [], []
    usados = set()
    nomes_fonte = defaultdict(lambda: defaultdict(set))
    for r in res:
        of, tp = r["of"], r["tp"]
        ini, fim = anos(tp)
        if of["campeao"]:
            usados.add(of["campeao"])
            nomes_fonte[of["campeao"]]["rsssf"].add((re.sub(r"\s*\(.*", "", of["nome_lista"]), ini))
        ed_l.append({"temporada": tp, "ano_inicio": ini, "ano_fim": fim, "nome_oficial": nome_oficial(tp),
                     "num_clubes": r["n"] or "", "pontos_vitoria": 3, "formato": r["formato"],
                     "campeao": of["campeao"] or "", "vice": r["vice"] or "", "co_campeao": "",
                     "fontes": "lista de campeões (RSSSF)" + (f"; jogos: {r['fonte_jogos']}" if r["jogos"] else "")
                               + ("; tabela: RSSSF" if r["pub"] else "")
                               + ("; Wikipédia (conferência)" if any(k.startswith("Wikipédia") or k.startswith("matriz")
                                                                     for k in r["conf"]) else "")
                               + ("; ogol (campeão)" if "ogol (campeão)" in r["conf"] else ""),
                     "observacao": "; ".join(r["obs"])})
        for o, (f, tipo, serie) in enumerate(r["fases"], 1):
            fa_l.append({"temporada": tp, "ordem": o, "fase": f, "tipo": tipo, "num_grupos": "", "formato_serie": serie,
                         "criterio": "pontos, saldo de gols, gols pró" if tipo == "liga" else "prorrogação e pênaltis"})
        gols_ed = autores_ed = 0
        # pela fase e pela data; o jogo sem data fica onde a página o põe (depois do jogo de cima)
        def chave(j: dict) -> tuple:
            return (ORDEM_FASE.index(j["fase"]), (j["data_ordem"] if "data_ordem" in j else j["data"]) or j["ordem"][0],
                    j["ordem"][1])
        # o id pela ordem dos jogos da RSSSF; os de outra fonte (JOGOS_NMIFA, "novo") ganham os números seguintes, para os
        # ids de antes não mudarem; o arquivo sai na ordem dos jogos
        base = tp.replace("/", "").replace(" ", "-").lower()
        velhos = sorted([j for j in r["jogos"] if not j.get("novo")], key=chave)
        novos = sorted([j for j in r["jogos"] if j.get("novo")], key=chave)
        num = {id(j): k for k, j in enumerate(velhos + novos, 1)}
        jogos = sorted(r["jogos"], key=chave)
        for j in jogos:
            pid = f"{base}-{num[id(j)]:04d}"
            obs = list(j["obs"])
            if j["prorrogacao"]:
                obs.append("com prorrogação")
            if j["pm"] is not None:
                obs.append(f"{j['mandante'] if j['pm'] > j['pv'] else j['visitante']} venceu nos pênaltis por "
                           f"{max(j['pm'], j['pv'])}-{min(j['pm'], j['pv'])}")
            if j["esp"] == "awd" and j["campo"]:
                obs.append(f"decidido fora de campo: placar dado; {j['campo'][0]}-{j['campo'][1]} em campo")
            if j["gols_texto"]:
                obs.append("autores da RSSSF que não fecham com o placar, em gols_texto" if j["fonte"] == "RSSSF" else
                           "autores da nota em gols_texto (ela não dá todos, ou sem o autor de um gol)")
            pa_l.append({"id": pid, "temporada": tp, "fase": j["fase"], "grupo": "", "rodada": j["rodada"],
                         "data": j["data"], "hora": "", "mandante": j["mandante"], "visitante": j["visitante"],
                         "gols_mandante": j["gm"], "gols_visitante": j["gv"], "penaltis_mandante": j["pm"],
                         "penaltis_visitante": j["pv"], "resultado_especial": j["esp"], "estadio": j["estadio"],
                         "cidade": j["cidade"], "publico": "", "fonte": j["fonte"], "fonte_id": j["fonte_id"],
                         "gols_texto": j["gols_texto"], "observacao": "; ".join(obs)})
            gols_ed += (j["gm"] or 0) + (j["gv"] or 0)
            for g in j["gols"]:
                go_l.append(dict(g, partida_id=pid))
                autores_ed += 1
        for c in r["clf"]:
            cf_l.append(dict(c, temporada=tp))
        for p in r["pub"]:
            pu_l.append(dict(p, temporada=tp))
        for a in ARTILHEIRO.get(tp, []):
            ar_l.append(dict(a, temporada=tp))
        tem_dif = any(d.startswith("tabela,") for d in r["difs"])
        co_l.append({"temporada": tp, "jogos": len(jogos), "jogos_esperados": r["esperados"] or "",
                     "tabelas_conferidas": 1 if r["pub"] else 0, "tabelas_divergentes": 1 if tem_dif else 0,
                     "gols": gols_ed, "gols_com_autor": autores_ed, "observacao": "; ".join(r["difs"][:3])})
        # clubes usados e os nomes de cada fonte
        p = ler_rsssf.pagina(tp)
        for x in [y for t in p["tabelas"] for y in t] + p["jogos"]:
            for nm in ([x["nome"]] if "nome" in x else [x["mandante"], x["visitante"]]):
                c = clube(nm, tp)
                nomes_fonte[c]["rsssf"].add((nm, ini))
        for x in wiki.tabela(tp):
            if x["clube"]:
                nomes_fonte[x["clube"]]["wikipedia"].add((x["nome"], ini))
        usados |= {c["clube"] for c in r["clf"]} | {p_["clube"] for p_ in r["pub"]} | \
                  {j[k] for j in jogos for k in ("mandante", "visitante")} | {a["clube"] for a in ARTILHEIRO.get(tp, []) if a["clube"]}
    for o in F.ogol_campeoes():
        if o["campeao"] and clube(o["campeao"]) in usados:
            nomes_fonte[clube(o["campeao"])]["ogol"].add((o["campeao"], int(o["rotulo"][:4])))
    cl_l = []
    for c in sorted(usados):
        cidade, regiao, pais = CLUBES[c]
        partes = []
        for fonte, s in sorted(nomes_fonte[c].items()):
            por = defaultdict(set)
            for nm, a in s:
                por[nm].add(a)
            for nm, anos_ in sorted(por.items(), key=lambda x: (min(x[1]), x[0])):
                partes.append(f"{fonte}:{nm}:{min(anos_) if min(anos_) == max(anos_) else f'{min(anos_)}-{max(anos_)}'}")
        cl_l.append({"clube": c, "regiao": regiao, "cidade": cidade, "pais": pais, "nomes_fonte": "|".join(partes)})
    (PACOTE / "competicao.json").write_text(json.dumps({
        "slug": "nmi-1", "nome": "Campeonato Norte-Marianense", "nome_curto": "Norte-Marianense", "tipo": "liga",
        "nivel": 1, "pais": "NMI", "pais_nome": "Ilhas Marianas do Norte", "regiao": None, "confederacao": "AFC",
        "rotulo_painel": "Norte-Marianense", "menu_painel": "Ilhas Marianas do Norte · 1ª divisão",
        "do_painel": "do Campeonato Norte-Marianense", "o_painel": "o Campeonato Norte-Marianense",
        "observacao": "a liga nacional da NMIFA: o Invitational Championship e a Men's League (2006/07 a 2011), a "
                      "M-League Division 1 (2012 a 2020) e a Marianas Soccer League 1 (2021 em diante); um torneio "
                      "(Spring ou Fall) por edição, dois por ano de 2012 a 2025; 2018 Fall e 2020 Spring abandonadas, "
                      "sem campeão"},
        ensure_ascii=False, indent=1), encoding="utf-8")
    escrever("paises", ["codigo", "nome", "confederacao"],
             [{"codigo": "NMI", "nome": "Ilhas Marianas do Norte", "confederacao": "AFC"}])
    escrever("clubes", ["clube", "regiao", "cidade", "pais", "nomes_fonte"], cl_l)
    escrever("edicoes", ["temporada", "ano_inicio", "ano_fim", "nome_oficial", "num_clubes", "pontos_vitoria", "formato",
                         "campeao", "vice", "co_campeao", "fontes", "observacao"], ed_l)
    escrever("fases", ["temporada", "ordem", "fase", "tipo", "num_grupos", "formato_serie", "criterio"], fa_l)
    escrever("partidas", ["id", "temporada", "fase", "grupo", "rodada", "data", "hora", "mandante", "visitante",
                          "gols_mandante", "gols_visitante", "penaltis_mandante", "penaltis_visitante", "resultado_especial",
                          "estadio", "cidade", "publico", "fonte", "fonte_id", "gols_texto", "observacao"], pa_l)
    escrever("gols", ["partida_id", "clube", "jogador", "minuto", "acrescimo", "tipo", "fonte"], go_l)
    escrever("cartoes", ["partida_id", "clube", "jogador", "minuto", "acrescimo", "cor", "fonte"], [])
    escrever("classificacao_final", ["temporada", "posicao", "clube", "jogos", "vitorias", "empates", "derrotas", "gols_pro",
                                     "gols_contra", "pontos", "ajuste_pontos", "situacao", "fonte", "observacao"], cf_l)
    escrever("classificacao_rodada", ["temporada", "rodada", "clube", "posicao", "pontos", "jogos", "vitorias", "empates",
                                      "derrotas", "gols_pro", "gols_contra", "zona"], [])
    escrever("tabelas_publicadas", ["temporada", "fase", "grupo", "posicao", "nome_fonte", "clube", "jogos", "vitorias",
                                    "empates", "derrotas", "gols_pro", "gols_contra", "pontos", "fonte"], pu_l)
    escrever("artilheiros", ["temporada", "jogador", "clube", "gols", "fonte"], ar_l)
    escrever("conferencia", ["temporada", "jogos", "jogos_esperados", "tabelas_conferidas", "tabelas_divergentes", "gols",
                             "gols_com_autor", "observacao"], co_l)
    print(f"{len(ed_l)} edições, {len(pa_l)} jogos, {len(go_l)} gols com autor, {len(cl_l)} clubes")
    for r in res:
        print(r["tp"], "|", r["fonte_jogos"], "| jogos", len(r["jogos"]), "esp", r["esperados"], "| conf", r["conf"],
              "| difs", len(r["difs"]), r["difs"][:6])
    json.dump([{"temporada": r["tp"], "difs": r["difs"], "obs": r["obs"], "conf": r["conf"],
                "fonte_jogos": r["fonte_jogos"], "formato": r["formato"]} for r in res],
              open(DADOS / "conferencia_detalhe.json", "w", encoding="utf-8"), ensure_ascii=False, indent=0)


if __name__ == "__main__":
    main()
