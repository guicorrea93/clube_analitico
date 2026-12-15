"""Monta o pacote do Campeonato dos Emirados Árabes Unidos (uae-1) em data/coleta/uae-1/pacote/ e o relatório
docs/coleta/uae-1.md.

- Edições: as 53 temporadas de 1973/74 a 2025/26 (escopo aprovado pelo Guilherme em 25/11/2026), campeão e vice da lista
  da Wikipédia conferidos com a da RSSSF (campeoes_wiki.py); 1990/91 e 2019/20 sem campeão.
- Jogos: da RSSSF até 2005/06 (fase de liga completa em 1997/98-2005/06; 1993/94 pela tabela de confrontos; 2004/05
  incompleta) e do ogol de 2006/07 em diante (a RSSSF completa o jogo que falta no ogol e confere os placares).
- Fases especiais (FASES): 1997/98 (duas fases, a segunda com pontos de bônus), 2003/04 (grupos, grupo final e playoffs de
  classificação), desempate do título em 1989/90, 1993/94 e 2005/06 (fase "Desempate do título", fora da tabela).
- Classificação: a tabela da RSSSF, com o campeão e o vice da lista oficial em cima (1997/98: a 2ª fase e depois a 1ª;
  2003/04: o grupo final e os playoffs de classificação). Os números são os da tabela da RSSSF.
- Conferência: a tabela calculada dos jogos contra a da RSSSF; RSSSF x ogol nos placares.
- Correções com a prova (revisão de 03/12/2026) em explicacoes.py: placar do ogol, jogo decidido fora de campo que a
  RSSSF não marca e a linha da tabela que muda com ele.

Uso: python coleta/uae-1/importar.py [fim ...]   (fim = ano em que a temporada termina)
"""
from __future__ import annotations

import csv
import json
import re
import sys
from collections import Counter, defaultdict
from datetime import date
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
import explicacoes as E  # noqa: E402
import fontes as F  # noqa: E402
sys.path.insert(0, str(AQUI.parent / "comum-asia"))
import transfermarkt as TM  # noqa: E402
from campeoes_wiki import lista  # noqa: E402
from clubes_uae import CLUBES, clube  # noqa: E402

RAIZ = AQUI.parent.parent
DADOS = RAIZ / "data" / "coleta" / "uae-1"
PACOTE = DADOS / "pacote"
ORDEM_FASE = {"Liga": 0, "Primeira fase": 0, "Segunda fase": 1, "Grupo final": 1, "Disputa do 5º lugar": 2,
              "Disputa do 7º lugar": 2, "Disputa do 9º lugar": 2, "Disputa do 11º lugar": 2, "Desempate do título": 3}
DESEMPATE = {1990, 1994, 2006}   # jogo extra do título, fora da tabela
TEXTO_TEMPORADA = {
    1996: "a \"Super League\" dos 6 primeiros, disputada depois da liga e ganha pelo Al-Nasr, é outro torneio: o campeão "
          "oficial de 1995/96 é o Sharjah, 1º da liga (lista oficial)",
    1998: "duas fases: a 1ª com 10 clubes; os 8 primeiros foram à 2ª com bônus de 3, 2 e 1 ponto aos três primeiros da 1ª "
          "fase (o bônus está no ajuste_pontos)",
    2004: "fase de grupos (2 grupos de 6), grupo final dos 2 primeiros de cada grupo e playoffs de ida e volta pelo 5º, 7º, "
          "9º e 11º lugares; sem rebaixamento",
    2020: "temporada abandonada pela covid (lista oficial: cancelada); jogos e tabela até a parada, sem campeão",
}


def tabela(jogos: list[dict], pv: int) -> dict[str, dict]:
    t = defaultdict(lambda: {"jogos": 0, "vitorias": 0, "empates": 0, "derrotas": 0, "gols_pro": 0, "gols_contra": 0, "pontos": 0})
    for j in jogos:
        for c, gp, gc in ((j["mandante"], j["gm"], j["gv"]), (j["visitante"], j["gv"], j["gm"])):
            x = t[c]
            x["jogos"] += 1
            x["gols_pro"] += gp
            x["gols_contra"] += gc
            x["vitorias" if gp > gc else "derrotas" if gp < gc else "empates"] += 1
            x["pontos"] += pv if gp > gc else 1 if gp == gc else 0
    return t


def pontos_vitoria(tab: list[dict]) -> int | None:
    linhas = [x for x in tab if x.get("v") is not None]
    for pv in (2, 3):
        if linhas and sum(x["pontos"] == pv * x["v"] + x["e"] for x in linhas) >= 0.6 * len(linhas):
            return pv
    return None


def fase_do_jogo(fim: int, j: dict) -> str:
    b = (j["bloco"] + " " + j["secao"]).lower()
    if fim in DESEMPATE and re.search(r"playoff", b):
        return "Desempate do título"
    if fim == 1998:
        return "Segunda fase" if "second stage" in b else "Primeira fase"
    if fim == 2004:
        for n in ("fifth", "seventh", "ninth", "eleventh"):
            if n in b:
                return {"fifth": "Disputa do 5º lugar", "seventh": "Disputa do 7º lugar", "ninth": "Disputa do 9º lugar",
                        "eleventh": "Disputa do 11º lugar"}[n]
        return "Grupo final" if "championship" in b else "Primeira fase"
    return "Liga"


def edicao(of: dict) -> dict:
    fim = of["fim"]
    r = {"of": of, "fim": fim, "jogos": [], "clf": [], "pub": [], "fases": [], "difs": [], "obs": [], "conf": {},
         "fonte_jogos": "nenhuma", "pv": None, "esperados": None, "formato": ""}
    if fim in TEXTO_TEMPORADA:
        r["obs"].append(TEXTO_TEMPORADA[fim])
    tabs = F.rsssf_tabelas(fim)
    if fim == 1996:
        tabs = tabs[:1]
    if fim == 2012:
        tabs = tabs[:1]
    for t in tabs:
        for x in t:
            cor = E.TABELA_RSSSF.get((fim, x["clube"]))
            if cor:   # tabelas_publicadas fica com o número da RSSSF
                x["publicada"] = dict(x)
                x.update({k: v for k, v in cor.items() if k != "motivo"})
                x["obs_cor"] = cor["motivo"]
    base = [x for t in tabs for x in t]
    pv = pontos_vitoria(base)
    r["pv"] = pv
    # jogos
    rj = F.rsssf_jogos(fim)
    for j in rj:
        j["fase"] = fase_do_jogo(fim, j)
    liga_r = [j for j in rj if j["fase"] != "Desempate do título"]
    desempate = [j for j in rj if j["fase"] == "Desempate do título"]
    og = F.ogol(fim)
    n = len({x["clube"] for x in tabs[0]}) if tabs else 0
    esperados = {1974: 3, 1998: 146, 1999: 198, 2004: 80}.get(fim, n * (n - 1) if n else None)   # 1973/74: triangular
    r["esperados"] = esperados
    if fim == 1994:
        liga, r["fonte_jogos"] = F.rsssf_confrontos(fim), "RSSSF (tabela de confrontos)"
    elif fim >= 2007 and og:
        liga, r["fonte_jogos"] = og, "ogol"
        if esperados and len(og) < esperados and liga_r:   # o jogo que falta no ogol vem da RSSSF
            tem = {(j["mandante"], j["visitante"]) for j in og}
            falta = [j for j in liga_r if (j["mandante"], j["visitante"]) not in tem]
            if len(og) + len(falta) <= esperados:
                liga = og + falta
                for j in falta:
                    j["obs"].append("o ogol não tem este jogo: entra pela RSSSF")
                r["obs"].append(f"{len(falta)} jogo(s) que faltam no ogol entraram pela RSSSF")
    elif liga_r and esperados and (len(liga_r) >= 0.85 * esperados or fim == 1974):
        liga, r["fonte_jogos"] = liga_r, "RSSSF"
        if len(liga_r) < esperados:
            r["obs"].append(f"a RSSSF tem {len(liga_r)} dos {esperados} jogos da fase de liga")
    elif fim == 2020 and liga_r:
        liga, r["fonte_jogos"] = (og or liga_r), "ogol" if og else "RSSSF"
    else:
        liga = []
        if liga_r:
            r["obs"].append(f"a RSSSF tem só {len(liga_r)} jogo(s) da liga: ficam de fora")
    if fim == 2020 and og:
        liga, r["fonte_jogos"] = og, "ogol"
    # grupos de 2003/04
    grupos = {}
    if fim == 2004:
        for g, t in zip("12", tabs[:2]):
            for x in t:
                grupos[x["clube"]] = g
        for j in liga:
            if j["fase"] == "Primeira fase":
                j["grupo"] = grupos.get(j["mandante"], "")   # o painel escreve "Grupo 1"
    # jogo decidido fora de campo na RSSSF ("awd"): vale o placar dado, também sobre o ogol
    for x in (x for x in liga_r if x["awd"]):
        alvo = next((j for j in liga if (j["mandante"], j["visitante"]) == (x["mandante"], x["visitante"])), None)
        if alvo is not None and alvo is not x:
            alvo.update(gm=x["gm"], gv=x["gv"], awd=True, campo=x["campo"])
    # placares corrigidos e jogos decididos fora de campo que a RSSSF não marca (explicacoes.py)
    for j in liga:
        par = (fim, j["mandante"], j["visitante"])
        if par in E.OGOL_CORRIGE:
            cor = E.OGOL_CORRIGE[par]
            j.update(gm=cor["gm"], gv=cor["gv"], corrigido=True)
            j["obs"].append(f"placar corrigido: {cor['motivo']}")
        elif par in E.AWD:
            cor = E.AWD[par]
            j.update(gm=cor["gm"], gv=cor["gv"], awd=True, campo=cor["campo"], corrigido=True)
            j["obs"].append(cor["motivo"])
    # onde o ogol e a RSSSF discordam, fica o placar que fecha a tabela da RSSSF
    tab0 = {x["clube"]: x for x in (tabs[0] if tabs else []) if x.get("v") is not None}
    if r["fonte_jogos"] == "ogol" and liga_r and tab0 and pv:
        idx = {(x["mandante"], x["visitante"]): x for x in liga_r}

        def erros() -> int:
            calc = tabela([j for j in liga if j["fase"] == "Liga"], pv)
            return sum(1 for c, x in tab0.items() if (calc[c]["gols_pro"], calc[c]["gols_contra"], calc[c]["vitorias"],
                                                     calc[c]["empates"]) != (x["gp"], x["gc"], x["v"], x["e"]))
        base_err = erros()
        for j in liga:
            x = idx.get((j["mandante"], j["visitante"]))
            if x and j["fonte"] == "ogol" and not j.get("awd") and not j.get("corrigido") and (x["gm"], x["gv"]) != (j["gm"], j["gv"]):
                antes = (j["gm"], j["gv"])
                j["gm"], j["gv"] = x["gm"], x["gv"]
                novo = erros()
                if novo < base_err:
                    base_err = novo
                    j["obs"].append(f"placar da RSSSF ({x['gm']}-{x['gv']}; o ogol dá {antes[0]}-{antes[1]}): a tabela da RSSSF fecha com ele")
                    r["obs"].append(f"{j['mandante']} x {j['visitante']}: placar da RSSSF (o ogol dá {antes[0]}-{antes[1]})")
                else:
                    j["gm"], j["gv"] = antes
    # data do transfermarkt nos jogos do ogol (o ogol grava o dia seguinte nos jogos da noite; revisão de 03/12/2026,
    # IRN1-002 e UAE1-006): vale quando o par aparece uma vez na página e a data fica a até 3 dias da do ogol ou o placar é o mesmo
    # (reconferência de 10/12: rodadas inteiras com a data da seguinte no ogol, Irã 2018/19), ou a do
    # ogol cai fora da temporada, como em 2006/07, com o ano errado)
    if r["fonte_jogos"] == "ogol":
        tm = TM.jogos("uae-1", fim, liga)
        por_rsssf = {(x["mandante"], x["visitante"]): x for x in liga_r}
        trocadas = Counter()
        for j in liga:
            if j["fonte"] != "ogol" or not j["data"]:
                continue
            fora = not (f"{fim - 1}-07-01" <= j["data"] <= f"{fim}-08-31")
            t_tm = tm.get((j["mandante"], j["visitante"]))
            nova, fonte = (t_tm["data"] if t_tm else None), "transfermarkt"
            x_r = por_rsssf.get((j["mandante"], j["visitante"]))
            if nova and not (f"{fim - 1}-07-01" <= nova <= f"{fim}-08-31"):
                nova = None   # o transfermarkt também erra o ano (Emirados 2013/14 e 2020/21): fica a do ogol
            elif nova and not fora and abs((date.fromisoformat(nova) - date.fromisoformat(j["data"])).days) > 3:
                if (t_tm["gm"], t_tm["gv"]) != (j["gm"], j["gv"]):
                    nova = None   # longe e com outro placar: outro jogo do mesmo par (mando trocado); fica a do ogol
                elif x_r and x_r["data"] == j["data"]:
                    nova = None   # a RSSSF tem a data do jogo e é a do ogol
            if nova and nova != j["data"]:
                j["obs"].append(f"data do {fonte} (o ogol dá {j['data']})")
                j["data"] = nova
                trocadas[fonte] += 1
        for fonte, qtd in trocadas.items():
            r["obs"].append(f"{qtd} data(s) do {fonte} no lugar das do ogol (o dia seguinte nos jogos da noite ou a data da "
                            "rodada seguinte)")
    # placares RSSSF x ogol
    if r["fonte_jogos"] == "ogol" and liga_r:
        idx = {(x["mandante"], x["visitante"]): x for x in liga_r}
        ok = 0
        for j in liga:
            x = idx.get((j["mandante"], j["visitante"]))
            if x and j["fonte"] == "ogol" and not j.get("corrigido"):   # corrigido (CORRIGE): a obs do jogo explica
                if (x["gm"], x["gv"]) == (j["gm"], j["gv"]):
                    ok += 1
                else:
                    r["difs"].append(f"{j['data']} {j['mandante']} {j['gm']}-{j['gv']} {j['visitante']} (RSSSF {x['gm']}-{x['gv']})")
        r["conf"]["RSSSF"] = (ok, len([d for d in r["difs"] if "(RSSSF" in d]))
    # autores (RSSSF)
    for j in liga + desempate:
        if j["fonte"] == "RSSSF" and j["autores"]:
            j["gols"], txt = autores(j)
            if txt and not j["gols"]:
                j["gols_texto"] = txt
    jogos = liga + desempate
    # conferência da tabela (fase de liga de uma tabela só)
    tab_liga = [x for x in (tabs[0] if tabs else []) if x.get("v") is not None]
    jogos_tab = [j for j in liga if j["fase"] in ("Liga", "Primeira fase" if fim != 2004 else "")]
    if tab_liga and jogos_tab and pv and fim not in (2004,) and len(jogos_tab) >= (esperados or 0):
        calc = tabela(jogos_tab, pv)
        for x in tab_liga:
            c = calc.get(x["clube"])
            pub = {"jogos": x["jogos"], "vitorias": x["v"], "empates": x["e"], "derrotas": x["d"], "gols_pro": x["gp"],
                   "gols_contra": x["gc"], "pontos": pv * x["v"] + x["e"]}
            if not c or any(c[k] != v for k, v in pub.items()):
                r["difs"].append(f"tabela, {x['clube']}: RSSSF {pub}, jogos { {k: (c or {}).get(k) for k in pub} }")
    # classificação
    r["clf"], r["pub"] = classificacao(fim, of, tabs, liga, pv, r)
    # fases
    fs = list(dict.fromkeys(j["fase"] for j in sorted(jogos, key=lambda j: ORDEM_FASE[j["fase"]])))
    if not fs and base:
        fs = ["Liga"]
    for f in fs:
        if f in ("Liga", "Segunda fase", "Grupo final") or (f == "Primeira fase" and fim != 2004):
            r["fases"].append((f, "liga", "pontos_corridos", ""))
        elif f == "Primeira fase":
            r["fases"].append((f, "grupos", "pontos_corridos", 2))
        else:
            serie = "ida_volta" if sum(1 for j in jogos if j["fase"] == f) >= 2 else "jogo_unico"
            r["fases"].append((f, "mata_mata", serie, ""))
    for j in desempate:
        j["obs"].append("desempate do título (os dois terminaram a liga com os mesmos pontos); não conta na tabela")
    r["jogos"] = jogos
    r["formato"] = formato(fim, n, r)
    return r


def autores(j: dict) -> tuple[list[dict], str]:
    a = F.ler_rsssf.autores(j["autores"], j["gm"], j["gv"])
    if not a:
        return [], j["autores"].strip("[] ")
    lados = (j["mandante"], j["visitante"])
    gols = [{"clube": lados[i], "jogador": re.sub(r"\s+", " ", nome).strip(" .,'"), "minuto": mi, "acrescimo": None,
             "tipo": tipo, "fonte": "RSSSF"} for i, lado in enumerate(a) for nome, mi, tipo in lado]
    if len(gols) != j["gm"] + j["gv"] or sum(1 for g in gols if g["clube"] == j["mandante"]) != j["gm"]:
        return [], j["autores"].strip("[] ")
    for g in gols:
        if g["minuto"] is not None and g["minuto"] > 90:
            g["minuto"], g["acrescimo"] = 90, g["minuto"] - 90
    return gols, ""


def classificacao(fim: int, of: dict, tabs: list, liga: list, pv: int | None, r: dict) -> tuple[list, list]:
    camp, vice = of["campeao"], of["vice"]
    if not tabs:   # só o campeão e o vice
        if not camp:
            return [], []
        return [{"posicao": i, "clube": c, "jogos": "", "vitorias": "", "empates": "", "derrotas": "", "gols_pro": "",
                 "gols_contra": "", "pontos": "", "ajuste_pontos": "", "situacao": "campeao" if i == 1 else "",
                 "fonte": "lista oficial de campeões (Wikipédia, RSSSF)", "observacao": "vice" if i == 2 else ""}
                for i, c in enumerate((camp, vice), 1) if c], []
    if fim == 1998:   # 2ª fase (8) e depois os 2 últimos da 1ª
        segunda = tabs[1]
        ordem = segunda + [x for x in tabs[0] if x["clube"] not in {y["clube"] for y in segunda}]
    elif fim == 2004:   # grupo final (4) e os playoffs de classificação
        ordem = list(tabs[2])
        por_clube = {x["clube"]: x for t in tabs[:2] for x in t}
        for f in ("Disputa do 5º lugar", "Disputa do 7º lugar", "Disputa do 9º lugar", "Disputa do 11º lugar"):
            js = [j for j in liga if j["fase"] == f]
            if not js:
                continue
            tot = Counter()
            for j in js:
                tot[j["mandante"]] += j["gm"]
                tot[j["visitante"]] += j["gv"]
            a, b = js[0]["mandante"], js[0]["visitante"]
            venc = a if tot[a] > tot[b] else b
            ordem += [por_clube[venc], por_clube[b if venc == a else a]]
    else:
        ordem = tabs[0]
    if camp:
        ordem = sorted(ordem, key=lambda x: (x["clube"] != camp, x["clube"] != vice))
    clf, pub = [], []
    for i, x in enumerate(ordem, 1):
        ajuste = ""
        if pv and x.get("v") is not None and x["pontos"] != pv * x["v"] + x["e"]:
            ajuste = x["pontos"] - (pv * x["v"] + x["e"])
            r["obs"].append(f"{x['clube']}: {ajuste:+d} ponto(s) na tabela da RSSSF ({'bônus da 1ª fase' if fim == 1998 else 'punição ou bônus'})")
        sit = "campeao" if camp and x["clube"] == camp else "rebaixado" if re.search(r"(?i)relegat", x.get("obs") or "") else ""
        clf.append({"posicao": i, "clube": x["clube"], "jogos": x["jogos"], "vitorias": x["v"], "empates": x["e"], "derrotas": x["d"],
                    "gols_pro": x["gp"], "gols_contra": x["gc"], "pontos": x["pontos"], "ajuste_pontos": ajuste,
                    "situacao": sit, "fonte": "RSSSF" + (" (com o campeão e o vice oficiais em cima)" if camp else ""),
                    "observacao": x.get("obs_cor", "")})
    for t in tabs:
        for x in t:
            x = x.get("publicada", x)
            pub.append({"fase": "Liga", "grupo": "", "posicao": x["pos"], "nome_fonte": x["nome"], "clube": x["clube"],
                        "jogos": x["jogos"], "vitorias": x["v"], "empates": x["e"], "derrotas": x["d"], "gols_pro": x["gp"],
                        "gols_contra": x["gc"], "pontos": x["pontos"], "fonte": f"RSSSF (uae{fim}: {x['secao'][:40]})"})
    return clf, pub


def formato(fim: int, n: int, r: dict) -> str:
    if fim == 1998:
        return "duas fases de pontos corridos (10 clubes e depois 8, com bônus)"
    if fim == 2004:
        return "dois grupos de 6, grupo final de 4 e playoffs de classificação"
    if fim == 1983:
        return "pontos corridos (sem jogos; a RSSSF só dá os 2 primeiros da tabela)"
    s = f"pontos corridos, {n} clubes" if n else "só campeão e vice"
    if not r["jogos"] and n:
        s += " (sem jogos: só a tabela final)"
    elif r["esperados"] and r["jogos"] and len([j for j in r["jogos"] if j["fase"] == "Liga"]) < r["esperados"]:
        s += " (jogos incompletos)"
    if fim in DESEMPATE:
        s += "; desempate do título"
    return s


def escrever(nome: str, campos: list[str], linhas: list[dict]) -> None:
    with (PACOTE / f"{nome}.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=campos, extrasaction="ignore", lineterminator="\n")
        w.writeheader()
        for l in linhas:
            w.writerow({k: ("" if l.get(k) is None else l.get(k)) for k in campos})


def main() -> None:
    sys.stdout.reconfigure(encoding="utf-8")
    PACOTE.mkdir(parents=True, exist_ok=True)
    so = {int(a) for a in sys.argv[1:]}
    res = [edicao(o) for o in lista() if not so or o["fim"] in so]
    ed_l, fa_l, pa_l, go_l, cf_l, pu_l, ar_l, co_l = [], [], [], [], [], [], [], []
    usados, nomes_fonte = set(), defaultdict(lambda: defaultdict(set))
    for r in res:
        of, fim, tp = r["of"], r["fim"], r["of"]["temporada"]
        ed_l.append({"temporada": tp, "ano_inicio": fim - 1, "ano_fim": fim,
                     "nome_oficial": f"{'UAE Pro League' if fim >= 2009 else 'UAE Football League'} {tp}",
                     "num_clubes": len(r["clf"]) if r["pub"] and fim != 1983 else "", "pontos_vitoria": r["pv"] or "", "formato": r["formato"],
                     "campeao": of["campeao"] or "", "vice": of["vice"] or "",
                     "fontes": "lista de campeões (Wikipédia e RSSSF)" + (f"; jogos: {r['fonte_jogos']}" if r["jogos"] else "") +
                               ("; tabela: RSSSF" if r["pub"] else ""),
                     "observacao": "; ".join([f"temporada {of['situacao']} (sem campeão)"] if of["situacao"] else []
                                             + ([] if fim == 1974 else []) + r["obs"] +
                                             (["1973/74: título \"experimental\", declarado oficial pela federação em 2001"]
                                              if fim == 1974 else []))})
        for o, (f, tipo, serie, ng) in enumerate(r["fases"], 1):
            fa_l.append({"temporada": tp, "ordem": o, "fase": f, "tipo": tipo, "num_grupos": ng, "formato_serie": serie,
                         "criterio": "pontos, saldo de gols, gols pró" if tipo != "mata_mata" else
                                     "gols no agregado, pênaltis" if serie == "ida_volta" else "prorrogação e pênaltis"})
        gols_ed = autores_ed = 0
        jogos = sorted(r["jogos"], key=lambda j: (ORDEM_FASE[j["fase"]], j["data"] or "", j.get("rodada") or 0))
        for k, j in enumerate(jogos, 1):
            pid = f"{fim}-{k:04d}"
            obs = list(j["obs"])
            if j.get("perna"):
                obs.append("jogo de ida" if j["perna"] == 1 else "jogo de volta")
            if j["pm"] is not None:
                obs.append(f"{j['mandante'] if j['pm'] > j['pv'] else j['visitante']} venceu nos pênaltis por "
                           f"{max(j['pm'], j['pv'])}-{min(j['pm'], j['pv'])}")
            if j.get("awd"):
                obs.append("decidido fora de campo: placar dado" + (f"; {j['campo'][0]}-{j['campo'][1]} em campo" if j.get("campo") else ""))
            pa_l.append({"id": pid, "temporada": tp, "fase": j["fase"], "grupo": j["grupo"], "rodada": j["rodada"], "data": j["data"],
                         "hora": None, "mandante": j["mandante"], "visitante": j["visitante"], "gols_mandante": j["gm"],
                         "gols_visitante": j["gv"], "penaltis_mandante": j["pm"], "penaltis_visitante": j["pv"],
                         "resultado_especial": "awd" if j.get("awd") else "", "estadio": None, "cidade": "", "publico": None,
                         "fonte": j["fonte"], "fonte_id": j["fonte_id"], "gols_texto": j.get("gols_texto", ""),
                         "observacao": "; ".join(obs)})
            usados |= {j["mandante"], j["visitante"]}
            gols_ed += j["gm"] + j["gv"]
            for g in j["gols"]:
                go_l.append(dict(g, partida_id=pid))
                autores_ed += 1
        for c in r["clf"]:
            cf_l.append(dict(c, temporada=tp))
            usados.add(c["clube"])
        for p in r["pub"]:
            pu_l.append(dict(p, temporada=tp))
            nomes_fonte[p["clube"]]["rsssf"].add((p["nome_fonte"], fim))
        if gols_ed and autores_ed >= 0.95 * gols_ed:
            por = defaultdict(Counter)
            for j in jogos:
                if j["fase"] not in ("Desempate do título",) and not j["fase"].startswith("Disputa"):
                    for g in j["gols"]:
                        if g["tipo"] != "contra":
                            por[g["jogador"]][g["clube"]] += 1
            if por:
                topo = max(sum(c.values()) for c in por.values())
                for p_, c in por.items():
                    if sum(c.values()) == topo:
                        ar_l.append({"temporada": tp, "jogador": p_, "clube": c.most_common(1)[0][0], "gols": topo,
                                     "fonte": f"soma dos gols com autor ({autores_ed} de {gols_ed})"})
        co_l.append({"temporada": tp, "jogos": len(jogos), "jogos_esperados": (r["esperados"] or "") if r["jogos"] else "",
                     "tabelas_conferidas": 1 if any(True for _ in r["pub"]) and r["jogos"] and fim not in (2004,) else 0,
                     "tabelas_divergentes": 1 if any(d.startswith("tabela") for d in r["difs"]) else 0, "gols": gols_ed,
                     "gols_com_autor": autores_ed, "observacao": "; ".join(r["difs"][:3])})
    for arq in sorted((DADOS / "ogol").glob("*.json")):
        for o in json.loads(arq.read_text(encoding="utf-8")):
            for nm in (o["mandante"], o["visitante"]):
                if clube(nm):
                    nomes_fonte[clube(nm)]["ogol"].add((nm, int(arq.stem)))
    cl_l = []
    for c in sorted(usados):
        cidade, emirado = CLUBES[c]
        partes = []
        for fonte, s in sorted(nomes_fonte[c].items()):
            por = defaultdict(set)
            for nm, a in s:
                por[nm].add(a)
            for nm, anos in sorted(por.items(), key=lambda x: min(x[1])):
                partes.append(f"{fonte}:{nm}:{min(anos) if min(anos) == max(anos) else f'{min(anos)}-{max(anos)}'}")
        cl_l.append({"clube": c, "regiao": emirado, "cidade": cidade, "pais": "UAE", "nomes_fonte": "|".join(partes)})
    (PACOTE / "competicao.json").write_text(json.dumps({
        "slug": "uae-1", "nome": "Campeonato dos Emirados Árabes Unidos", "nome_curto": "Emiradense", "tipo": "liga", "nivel": 1,
        "pais": "UAE", "pais_nome": "Emirados Árabes Unidos", "regiao": None, "confederacao": "AFC", "rotulo_painel": "Emiradense",
        "menu_painel": "Emirados Árabes Unidos · 1ª divisão", "do_painel": "do Campeonato Emiradense",
        "o_painel": "o Campeonato Emiradense",
        "observacao": "UAE Football League (1973/74-2007/08) e UAE Pro League (2008/09 em diante); 1973/74 declarado oficial em 2001"},
        ensure_ascii=False, indent=1), encoding="utf-8")
    escrever("paises", ["codigo", "nome", "confederacao"], [{"codigo": "UAE", "nome": "Emirados Árabes Unidos", "confederacao": "AFC"}])
    escrever("clubes", ["clube", "regiao", "cidade", "pais", "nomes_fonte"], cl_l)
    escrever("edicoes", ["temporada", "ano_inicio", "ano_fim", "nome_oficial", "num_clubes", "pontos_vitoria", "formato", "campeao",
                         "vice", "fontes", "observacao"], ed_l)
    escrever("fases", ["temporada", "ordem", "fase", "tipo", "num_grupos", "formato_serie", "criterio"], fa_l)
    escrever("partidas", ["id", "temporada", "fase", "grupo", "rodada", "data", "hora", "mandante", "visitante", "gols_mandante",
                          "gols_visitante", "penaltis_mandante", "penaltis_visitante", "resultado_especial", "estadio", "cidade",
                          "publico", "fonte", "fonte_id", "gols_texto", "observacao"], pa_l)
    escrever("gols", ["partida_id", "clube", "jogador", "minuto", "acrescimo", "tipo", "fonte"], go_l)
    escrever("cartoes", ["partida_id", "clube", "jogador", "minuto", "acrescimo", "cor", "fonte"], [])
    escrever("classificacao_final", ["temporada", "posicao", "clube", "jogos", "vitorias", "empates", "derrotas", "gols_pro",
                                     "gols_contra", "pontos", "ajuste_pontos", "situacao", "fonte", "observacao"], cf_l)
    escrever("classificacao_rodada", ["temporada", "rodada", "clube", "posicao", "pontos", "jogos", "vitorias", "empates",
                                      "derrotas", "gols_pro", "gols_contra", "zona"], [])
    escrever("tabelas_publicadas", ["temporada", "fase", "grupo", "posicao", "nome_fonte", "clube", "jogos", "vitorias", "empates",
                                    "derrotas", "gols_pro", "gols_contra", "pontos", "fonte"], pu_l)
    escrever("artilheiros", ["temporada", "jogador", "clube", "gols", "fonte"], ar_l)
    escrever("conferencia", ["temporada", "jogos", "jogos_esperados", "tabelas_conferidas", "tabelas_divergentes", "gols",
                             "gols_com_autor", "observacao"], co_l)
    print(f"{len(ed_l)} edições, {len(pa_l)} jogos, {len(go_l)} gols com autor, {len(cl_l)} clubes")
    for r in res:
        print(r["of"]["temporada"], "|", r["fonte_jogos"], "| jogos", len(r["jogos"]), "esp", r["esperados"], "| pv", r["pv"],
              "| conf", r["conf"], "| difs", len(r["difs"]), r["difs"][:2], "|", "; ".join(r["obs"])[:90])
    json.dump([{"temporada": r["of"]["temporada"], "difs": r["difs"], "obs": r["obs"], "conf": r["conf"],
                "fonte_jogos": r["fonte_jogos"], "formato": r["formato"]} for r in res],
              open(DADOS / "conferencia_detalhe.json", "w", encoding="utf-8"), ensure_ascii=False, indent=0)


if __name__ == "__main__":
    main()
