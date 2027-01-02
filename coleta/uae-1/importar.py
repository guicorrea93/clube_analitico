"""Monta o pacote do Campeonato dos Emirados Árabes Unidos (uae-1) em data/coleta/uae-1/pacote/ e o relatório
docs/coleta/uae-1.md.

- Edições: as 53 temporadas de 1973/74 a 2025/26 (escopo aprovado pelo Guilherme em 25/11/2026), campeão e vice da lista
  da Wikipédia conferidos com a da RSSSF (campeoes_wiki.py); 1990/91 e 2019/20 sem campeão.
- Jogos: da RSSSF até 2005/06 (fase de liga completa em 1997/98-2005/06; 1993/94 pela tabela de confrontos; 2004/05
  incompleta) e do ogol de 2006/07 em diante (a RSSSF completa o jogo que falta no ogol e confere os placares).
- Fases especiais (FASES): 1997/98 (duas fases, a segunda com pontos de bônus), 2003/04 (grupos, grupo final e playoffs de
  classificação), desempate do título em 1989/90, 1993/94 e 2005/06 (fase "Desempate do título", fora da tabela).
- Classificação: a tabela da RSSSF, com o campeão e o vice da lista oficial em cima (1996/97 e 1997/98: a 2ª fase e depois
  a 1ª; 1996/97 pelo bloco de regras comuns de 30/12/2026;
  2003/04: o grupo final e os playoffs de classificação). Os números são os da tabela da RSSSF.
- Conferência: a tabela calculada dos jogos contra a da RSSSF; RSSSF x ogol nos placares.
- Correções com a prova (revisão de 03/12/2026) em explicacoes.py: placar do ogol, jogo decidido fora de campo que a
  RSSSF não marca e a linha da tabela que muda com ele.
- Site oficial da liga (uaeproleague.ae, 2008/09 em diante; pendências de fonte de 25/12/2026; baixar_uaepl.py): estádio
  dos jogos de 2020/21 em diante (antes o site repete o estádio de hoje de cada clube), gols com autor e cartões de 2018/19 em diante e conferência de placares e datas (site()); o mando trocado do
  ogol em 2008/09 e 2009/10 é corrigido com ele e a RSSSF (explicacoes.OGOL_MANDO); a data do ogol dá lugar à do site
  quando a RSSSF dá a mesma (2008/09).
- Transfermarkt, rodadas (baixar_tm_gols.py; 2010/11 a 2017/18): autores dos gols nos jogos ainda sem autor, quando somam
  o placar lado a lado (autores_tm()).
- Rebaixado (RC5-601, 02/01/2027): a linha da tabela da RSSSF com "Relegated" (a "Relegation Playoff" não conta), mais
  explicacoes.REBAIXADO (perdeu a repescagem, a 2ª fase da 2ª divisão de 1996/97); sem a marca quem ganhou a repescagem
  (explicacoes.NAO_REBAIXADO), sempre com a prova na observação.
- 2003/04: o vice é o Shabab Al-Ahli (D-309, explicacoes.VICE).
- 1996/97 (RC5-605, 02/01/2027): os 120 jogos da uae97 (90 da 1ª fase e 30 da 2ª), que o leitor marcava fora da liga pela
  nota "Bottom-4 enter second phase second division"; fecham as duas tabelas.
- Conferência (RC5-663): nas edições de duas fases (DUAS_FASES: 1996/97 e 1997/98) os jogos esperados e as tabelas
  conferidas são os das duas fases; tabelas_conferidas conta as tabelas da RSSSF de fato conferidas com os jogos.
- Artilheiro (D-324, 02/01/2027; artilheiro_d324): a soma dos gols com autor conferida só fica com uma 2ª fonte que dê o
  mesmo jogador e número (o site oficial, explicacoes.GOLDEN_BOOT, ou a Wikipédia en); o mesmo jogador com outro número
  fica com o da lista oficial ou o da soma (D-253); uma fonte só sai, com a nota na edição.
- Autores (RC5-344, RC5-609, D-313): as grafias do mesmo jogador que só diferem por apóstrofo, aspas, acento, hífen, espaço ou
  maiúscula ficam juntas no mesmo clube e temporada e em temporadas seguidas no mesmo clube.
- 1998/99: a tabela da RSSSF dá 58 gols contra ao Sharjah e não soma (657 pró, 655 contra); os jogos dão 60
  (explicacoes.TABELA_RSSSF).

Uso: python coleta/uae-1/importar.py [fim ...]   (fim = ano em que a temporada termina)
"""
from __future__ import annotations

import csv
import json
import re
import sys
import unicodedata
from collections import Counter, defaultdict
from datetime import date
from difflib import SequenceMatcher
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
DUAS_FASES = {1997, 1998}
DESEMPATE_FASES = {"Desempate do título"}   # jogo extra, fora dos jogos esperados   # duas fases de pontos corridos, cada uma com a sua tabela na RSSSF
TEXTO_TEMPORADA = {
    1996: "a \"Super League\" dos 6 primeiros, disputada depois da liga e ganha pelo Al-Nasr, é outro torneio: o campeão "
          "oficial de 1995/96 é o Sharjah, 1º da liga (lista oficial)",
    1997: "duas fases: a 1ª com 10 clubes; os 6 primeiros foram à 2ª (o Al-Wahda com 3 pontos de bônus, no ajuste_pontos); "
          "os 4 últimos foram à 2ª fase da 2ª divisão (fora da edição). Ordem (D-02/D-74, bloco de 30/12/2026): a tabela da "
          "2ª fase e depois os 4 últimos da 1ª",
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
    if fim == 1997:
        return "Segunda fase" if "second phase" in j["bloco"].lower() and "bottom-4" not in j["bloco"].lower() else "Primeira fase"
    if fim == 2004:
        for n in ("fifth", "seventh", "ninth", "eleventh"):
            if n in b:
                return {"fifth": "Disputa do 5º lugar", "seventh": "Disputa do 7º lugar", "ninth": "Disputa do 9º lugar",
                        "eleventh": "Disputa do 11º lugar"}[n]
        return "Grupo final" if "championship" in b else "Primeira fase"
    return "Liga"


def segunda_fase_1997() -> list[dict]:
    """1996/97: a tabela da 2ª fase (6 clubes, 10 jogos; "Second Phase" em uae97). O leitor a marca fora da liga por causa da
    nota "Bottom-4 enter second phase second division" logo antes; a tabela da 2ª fase da 2ª divisão (18 jogos) fica de fora."""
    tab = [x for x in F.ler_rsssf.pagina(1997)["tabelas"] if x["fora"] and x["jogos"] == 10][:6]
    if [x["pos"] for x in tab] != list(range(1, 7)):
        raise SystemExit("uae97: a tabela da 2ª fase mudou")
    return [dict(x, clube=F._c(x["nome"]), fora=False, secao="Second Phase") for x in tab]


def jogos_1997() -> list[dict]:
    """1996/97 (RC5-605): os 90 jogos da 1ª fase (18 rodadas, sem data; só a 15ª com o dia) e os 30 da 2ª (10 rodadas) da
    uae97. O leitor põe os dois blocos fora da liga: o da 1ª fase leva o nome da nota "Bottom-4 enter second phase second
    division" e o da 2ª vem depois dela. Os jogos da 2ª divisão da página (outro formato, "Kalba Union v Khaleej 2-1") não
    entram no leitor. A nota da página ("[inferred]", "[3-1?]") vai para a observação."""
    saida = []
    for j in F.ler_rsssf.pagina(1997)["jogos"]:
        if not (j["bloco"].startswith("Bottom-4 enter second phase") or j["bloco"] == "Second Phase"):
            continue
        x = F.rsssf_jogos_de([dict(j, fora=False)], 1997)
        if not x:
            raise SystemExit(f"uae97: jogo sem clube: {j['linha']}")
        x = x[0]
        o = j["obs"].strip()
        if o == "[inferred]":
            x["obs"].append("placar inferido pela RSSSF (\"[inferred]\": a página o calcula pela tabela)")
        elif re.fullmatch(r"\[(\d+-\d+)\?\]", o):
            x["obs"].append(f"a página dá também {o[1:-2]}, com dúvida (\"{o}\"); fica o placar principal, com o qual a "
                            "tabela fecha")
        elif o == "[played at Al-Wasl]":
            x["obs"].append("jogado no campo do Al-Wasl (RSSSF)")
        elif o and not re.fullmatch(r"\[[A-Z][a-z]{2} \d+\]", o):
            raise SystemExit(f"uae97: nota nova: {o}")
        if not x["data"] and not x.get("data_ordem"):
            x["obs"].append("a página não dá o dia do jogo (só a rodada)")
        saida.append(x)
    if len(saida) != 120:
        raise SystemExit(f"uae97: {len(saida)} jogos (esperava 120)")
    return saida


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
    if fim == 1997:
        tabs.append(segunda_fase_1997())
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
    if fim == 1997:
        rj = jogos_1997()
    for j in rj:
        j["fase"] = fase_do_jogo(fim, j)
    liga_r = [j for j in rj if j["fase"] != "Desempate do título"]
    desempate = [j for j in rj if j["fase"] == "Desempate do título"]
    og = F.ogol(fim)
    for j in og:   # mando trocado no ogol (OGOL_MANDO, com a prova do site oficial e da RSSSF)
        cor = E.OGOL_MANDO.get((fim, int(j["fonte_id"].split(":")[1])))
        if cor:
            antes = f"{j['mandante']} {j['gm']}-{j['gv']} {j['visitante']}" + (f" em {j['data']}" if cor.get("data") else "")
            j.update(mandante=cor["mandante"], visitante=cor["visitante"], gm=cor["gm"], gv=cor["gv"], data=cor.get("data", j["data"]))
            j["obs"].append(f"mando corrigido (o ogol dá {antes}): {cor['motivo']}")
            r["obs"].append(f"{j['mandante']} x {j['visitante']}: mando corrigido (o ogol dá {antes})")
    n = len({x["clube"] for x in tabs[0]}) if tabs else 0
    esperados = {1974: 3, 1999: 198, 2004: 80}.get(fim, n * (n - 1) if n else None)   # 1973/74: triangular
    if fim in DUAS_FASES and len(tabs) >= 2:   # RC5-663: os jogos das duas fases (1996/97: 90 + 30; 1997/98: 90 + 56)
        esperados = sum(len(t) * (len(t) - 1) for t in tabs[:2])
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
    # site oficial da liga (uaeproleague.ae, 2008/09 em diante; pendências de fonte de 25/12/2026): estádio de cada jogo,
    # gols e cartões da linha do tempo (2018/19 em diante) e conferência de placares e datas
    if r["fonte_jogos"] == "ogol":
        site(fim, liga, liga_r, r)
        autores_tm(fim, liga, r)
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
    r["tabs_conf"] = 0   # RC5-663: quantas tabelas da RSSSF foram conferidas com os jogos (conferencia.tabelas_conferidas)
    esperados_tab = n * (n - 1) if fim in DUAS_FASES else (esperados or 0)
    if tab_liga and jogos_tab and pv and fim not in (2004,) and (len(jogos_tab) >= esperados_tab or
                                                                 sum(x["jogos"] for x in tab_liga) == 2 * len(jogos_tab)):
        r["tabs_conf"] += 1
        calc = tabela(jogos_tab, pv)
        for x in tab_liga:
            c = calc.get(x["clube"])
            pub = {"jogos": x["jogos"], "vitorias": x["v"], "empates": x["e"], "derrotas": x["d"], "gols_pro": x["gp"],
                   "gols_contra": x["gc"], "pontos": pv * x["v"] + x["e"]}
            if not c or any(c[k] != v for k, v in pub.items()):
                r["difs"].append(f"tabela, {x['clube']}: RSSSF {pub}, jogos { {k: (c or {}).get(k) for k in pub} }")
    if fim in DUAS_FASES and pv and len(tabs) >= 2 and any(j["fase"] == "Segunda fase" for j in liga):
        # a 2ª fase (1996/97: 30 jogos; 1997/98: 56) contra a tabela da 2ª fase (sem o bônus)
        r["tabs_conf"] += 1
        calc = tabela([j for j in liga if j["fase"] == "Segunda fase"], pv)
        for x in tabs[1]:
            c = calc.get(x["clube"])
            pub = {"jogos": x["jogos"], "vitorias": x["v"], "empates": x["e"], "derrotas": x["d"], "gols_pro": x["gp"],
                   "gols_contra": x["gc"], "pontos": pv * x["v"] + x["e"]}
            if not c or any(c[k] != v for k, v in pub.items()):
                r["difs"].append(f"tabela (2ª fase), {x['clube']}: RSSSF {pub}, jogos { {k: (c or {}).get(k) for k in pub} }")
    # classificação
    r["clf"], r["pub"] = classificacao(fim, of, tabs, liga, pv, r)
    # fases
    fs = list(dict.fromkeys(j["fase"] for j in sorted(jogos, key=lambda j: ORDEM_FASE[j["fase"]])))
    if not fs and base:
        fs = ["Primeira fase", "Segunda fase"] if fim == 1997 else ["Liga"]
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


def _dias(a: str, b: str) -> int:
    return abs((date.fromisoformat(a) - date.fromisoformat(b)).days)


def _minuto(m: int | None) -> tuple[int | None, int | None]:
    return (90, m - 90) if m is not None and m > 90 else (m, None)


# O site dá o estádio de cada jogo só de 2020/21 em diante: até 2019/20 cada clube tem um estádio só em todos os jogos da
# temporada, o de hoje (o Al-Ain no Hazza bin Zayed já em 2008/09; o estádio foi inaugurado em 2014). Antes, sem estádio.
ESTADIO_DESDE = 2021


def site(fim: int, liga: list[dict], liga_r: list[dict], r: dict) -> None:
    """Site oficial da liga (fontes.uaepl): estádio dos jogos que ele tem (mesmo mando, data a até 3 dias; de 2020/21 em
    diante, ESTADIO_DESDE); gols com autor
    quando a linha do tempo soma o placar do pacote e o do site; cartões quando todos têm o clube (pela lista de jogadores
    da página); conferência de placares e datas. O placar não muda por ele (a diferença vai para o relatório); a data do
    ogol muda só quando o site e a RSSSF dão a mesma outra data (duas fontes contra o ogol)."""
    sj = F.uaepl(fim)
    if not sj:
        return
    por_rsssf = {(x["mandante"], x["visitante"]): x for x in liga_r if x["data"]}
    por_par = defaultdict(list)
    for s in sj:
        por_par[(s["mandante"], s["visitante"])].append(s)
    usados, ok, dif, datas = set(), 0, 0, Counter()
    n_est = n_tl = n_gols = n_cart = 0
    for j in liga:
        if not j["data"]:
            continue
        cands = [s for s in por_par.get((j["mandante"], j["visitante"]), []) if id(s) not in usados]
        s = min(cands, key=lambda s: (_dias(s["data"], j["data"]), s["rodada"] != j["rodada"],
                                      (s["gm"], s["gv"]) != (j["gm"], j["gv"]))) if cands else None
        if s is not None and _dias(s["data"], j["data"]) > 3 and (s["rodada"], s["gm"], s["gv"]) != (j["rodada"], j["gm"], j["gv"]):
            s = None   # longe da data: só vale com a mesma rodada e o mesmo placar (data errada no site)
        motivo = E.SITE_DIFERENTE.get((fim, j["mandante"], j["visitante"]))
        txt = f"{j['data']} {j['mandante']} {j['gm']}-{j['gv']} {j['visitante']}"
        if s is None:
            inv = [x for x in por_par.get((j["visitante"], j["mandante"]), []) if _dias(x["data"], j["data"]) <= 3]
            dif += 1
            r["difs"].append(f"{txt} (site oficial: {'mando trocado' if inv else 'sem o jogo nessa data'}"
                             + (f"; {motivo}" if motivo else "") + ")")
            continue
        usados.add(id(s))
        if s["estadio"] and fim >= ESTADIO_DESDE:
            j["estadio"] = s["estadio"]
            n_est += 1
        campo = tuple(j["campo"]) if j.get("awd") and j.get("campo") else None
        if (s["gm"], s["gv"]) in ((j["gm"], j["gv"]), campo):
            ok += 1
        else:
            dif += 1
            r["difs"].append(f"{txt} (site oficial {s['gm']}-{s['gv']}" + (f"; {motivo}" if motivo else "") + ")")
        d = _dias(s["data"], j["data"])
        x_r = por_rsssf.get((j["mandante"], j["visitante"]))
        if (d and j["fonte"] == "ogol" and x_r and x_r["data"] == s["data"]
                and not any(o.startswith("data do transfermarkt") for o in j["obs"])):
            # o site e a RSSSF dão a mesma data e o ogol outra (o dia seguinte nos jogos da noite, 2008/09 e 2009/10,
            # anos sem o transfermarkt; ou a rodada inteira 2 ou 3 dias depois, 2008/09)
            j["obs"].append(f"data do site oficial e da RSSSF (o ogol dá {j['data']})")
            j["data"] = s["data"]
            datas["trocadas"] += 1
            d = 0
        datas["iguais" if d == 0 else "a 1 dia" if d == 1 else "a 2 ou 3 dias"] += 1
        if d > 1:
            r["difs"].append(f"{txt}: data do site oficial {s['data']}" + (f" ({motivo})" if motivo else ""))
        if s["gols"] is None:   # página sem linha do tempo
            continue
        n_tl += 1
        sem_gol = [x for x in s["sem_lado"] if "tipo" in x or "Goal" in x.get("texto", "")]
        lados = (sum(1 for g in s["gols"] if g["clube"] == j["mandante"]), sum(1 for g in s["gols"] if g["clube"] == j["visitante"]))
        if not sem_gol and lados == (j["gm"], j["gv"]) == (s["gm"], s["gv"]):
            j["gols"] = [{"clube": g["clube"], "jogador": g["jogador"], "minuto": _minuto(g["minuto"])[0],
                          "acrescimo": _minuto(g["minuto"])[1], "tipo": g["tipo"], "fonte": "site oficial"} for g in s["gols"]]
            n_gols += 1
        if not [x for x in s["sem_lado"] if "cor" in x]:
            j["cartoes"] = [{"clube": c["clube"], "jogador": c["jogador"], "minuto": _minuto(c["minuto"])[0],
                             "acrescimo": _minuto(c["minuto"])[1], "cor": c["cor"], "fonte": "site oficial"} for c in s["cartoes"]]
            n_cart += 1
    r["conf"]["site oficial"] = (ok, dif)
    r["obs"].append(f"site oficial (uaeproleague.ae): estádio em {n_est} jogos"
                    + ("" if fim >= ESTADIO_DESDE else " (antes de 2020/21 o site repete o estádio de cada clube em todos os "
                       "jogos dele: fica sem)") + "; datas iguais às do pacote em "
                    f"{datas['iguais'] - datas['trocadas']}, a 1 dia em {datas['a 1 dia']} e a 2 ou 3 dias em "
                    f"{datas['a 2 ou 3 dias']} (o pacote fica com as suas)"
                    + (f"; {datas['trocadas']} data(s) do ogol trocadas pela do site, igual à da RSSSF" if datas["trocadas"] else ""))
    if n_tl:
        r["obs"].append(f"site oficial: linha do tempo em {n_tl} jogos; gols com autor em {n_gols} (onde a soma fecha com o "
                        f"placar) e cartões em {n_cart} (onde todos têm o clube)")


TIPO_TM = {"Goal": "normal", "Penalty goal": "penalti", "Own goal": "contra", "Own-goal": "contra"}


def autores_tm(fim: int, liga: list[dict], r: dict) -> None:
    """Autores dos gols das rodadas do transfermarkt (baixar_tm_gols.py; 2010/11 a 2017/18) nos jogos ainda sem autor.
    Os nomes do transfermarkt são ligados aos do pacote por votos (mesmo placar, data a até 1 dia); o jogo é o mesmo par
    mandante x visitante (uma vez só na página) com o mesmo placar. O lado de cada gol vem do placar depois do gol (vale
    também para o gol contra), e só entra o jogo em que os gols somam o placar, lado a lado."""
    arq = DADOS / "transfermarkt" / f"gols_{fim - 1}.json"
    if not arq.exists():
        return
    tm = [t for t in json.loads(arq.read_text(encoding="utf-8")) if t["data"]]
    votos = defaultdict(Counter)
    for t in tm:
        for j in liga:
            if j["data"] and (t["gm"], t["gv"]) == (j["gm"], j["gv"]) and _dias(t["data"], j["data"]) <= 1:
                votos[t["m"]][j["mandante"]] += 1
                votos[t["v"]][j["visitante"]] += 1
    mapa = {k: v.most_common(1)[0][0] for k, v in votos.items() if v.most_common(1)[0][1] >= 3}
    por_par = defaultdict(list)
    for t in tm:
        por_par[(mapa.get(t["m"]), mapa.get(t["v"]))].append(t)
    n = sem_par = nao_soma = 0
    for j in liga:
        if j["gols"] or j.get("awd"):
            continue
        ts = por_par.get((j["mandante"], j["visitante"]), [])
        if len(ts) != 1 or (ts[0]["gm"], ts[0]["gv"]) != (j["gm"], j["gv"]):
            sem_par += 1
            continue
        gols, antes = [], (0, 0)
        for l in ts[0]["lances"]:
            if not l["placar"]:
                continue
            depois = tuple(l["placar"])
            lado = 0 if depois == (antes[0] + 1, antes[1]) else 1 if depois == (antes[0], antes[1] + 1) else None
            antes = depois
            if lado is None or l["tipo"] not in TIPO_TM or not l["jogador"]:
                gols = None
                break
            mi, ac = l["minuto"], l["acrescimo"]
            if mi == 0:   # "0'": minuto desconhecido no transfermarkt
                mi, ac = None, None
            if mi is not None and mi > 90 and ac is None:
                mi, ac = 90, mi - 90
            gols.append({"clube": (j["mandante"], j["visitante"])[lado], "jogador": l["jogador"], "minuto": mi, "acrescimo": ac,
                         "tipo": TIPO_TM[l["tipo"]], "fonte": "transfermarkt"})
        if gols is None or antes != (j["gm"], j["gv"]) or len(gols) != j["gm"] + j["gv"]:
            nao_soma += 1
            continue
        j["gols"] = gols
        n += 1
    r["obs"].append(f"transfermarkt (rodadas): autores dos gols em {n} jogos" +
                    (f"; {sem_par} sem o jogo ou com outro placar" if sem_par else "") +
                    (f"; {nao_soma} em que os gols não somam o placar" if nao_soma else ""))


def _mesmo_jogador(a: str, b: str) -> bool:
    """O mesmo nome com grafias do transfermarkt, do site e da Wikipédia ("Sebastián Tagliabué" = "S. Tagliabúe";
    "Kodjo Laba" = "Laba Kodjo"): os sobrenomes sem acento."""
    def palavras(x: str) -> set[str]:
        x = unicodedata.normalize("NFKD", x).encode("ascii", "ignore").decode().lower()
        return {w for w in re.findall(r"[a-z]{3,}", x)}
    pa, pb = palavras(a), palavras(b)
    comuns = {"ali", "mohammed", "mohamed", "mohammad", "ahmed", "omar", "khalid", "abdullah", "saeed", "salem"}
    return bool((pa & pb) - comuns) and (pa <= pb or pb <= pa or max(len(pa), len(pb)) <= 2)


# ----------------------------------------------------------------------------------------------------- artilheiro
def mesmo_jogador(a: str, b: str) -> bool:
    """_mesmo_jogador, ou o último sobrenome quase igual ("Mohammed Al-Anazi"/"Mohammed Al Enazi")."""
    if _mesmo_jogador(a, b):
        return True
    ua, ub = (re.findall(r"[a-z]{4,}", unicodedata.normalize("NFKD", x).encode("ascii", "ignore").decode().lower())
              for x in (a, b))
    return bool(ua and ub) and SequenceMatcher(None, ua[-1], ub[-1]).ratio() >= 0.8


def en_lista_artilheiros() -> dict[int, tuple[list[str], int]]:
    """A tabela "Top scorers by season" da página da liga na Wikipédia en (wikipedia/en_uae_pro_league.txt; as células com
    rowspan valem para as linhas de baixo): fim -> ([jogadores], gols)."""
    t = (DADOS / "wikipedia" / "en_uae_pro_league.txt").read_text(encoding="utf-8")
    t = t[t.index("===Top scorers by season==="):]
    t = t[:t.index("\n|}")]
    t = re.sub(r"(?s)<ref[^>]*?/>|<ref[^>]*>.*?</ref>", "", t)
    pend, saida = {}, {}
    for bloco in t.split("\n|-")[1:]:
        cels = []
        for ln in bloco.strip("\n").split("\n"):
            if ln.startswith("|"):
                cels.append(ln[1:])
            elif cels:
                cels[-1] += "\n" + ln
        linha, it = [], iter(cels)
        for col in range(4):
            if pend.get(col, (0, ""))[0] > 0:
                pend[col] = (pend[col][0] - 1, pend[col][1])
                linha.append(pend[col][1])
                continue
            c = next(it, "")
            m = re.match(r'(?s)\s*rowspan="(\d+)"\s*\|(.*)', c)
            if m:
                c = m.group(2)
                pend[col] = (int(m.group(1)) - 1, c)
            linha.append(c)
        m = re.search(r"(\d{4})[–-](\d{2,4})", linha[0])
        g = re.findall(r"\d+", linha[3].split("|")[-1])
        if not m or not g:
            continue
        nomes = []
        for ln in linha[1].split("\n"):
            ln = re.sub(r"\{\{[^}]*\}\}", "", ln).strip()
            lk = re.findall(r"\[\[(?:[^|\]]*\|)?([^\]]+)\]\]", ln)
            if lk or ln:
                nomes.append(lk[0] if lk else ln)
        saida[int(m.group(1)) + 1] = (nomes, int(g[-1]))
    return saida


EN_LISTA = en_lista_artilheiros()


def artilheiro_d324(fim: int, tp: str, por: dict, soma: str, completa: bool) -> tuple[list[dict], str]:
    """D-324 (02/01/2027, a D-253 para todas as ligas). Fontes: a soma dos gols com autor (conferida: 95%+ dos gols com
    autor, que o chamador já exige, e a temporada com todos os jogos), o site oficial da liga (explicacoes.GOLDEN_BOOT, a
    lista oficial) e a Wikipédia en (a ficha da temporada, explicacoes.ARTILHEIRO_WIKI, e a tabela da página da liga,
    EN_LISTA: uma fonte só, a en, que vale quando uma das duas páginas bate). Fica o jogador que duas fontes dão com o
    mesmo número; o mesmo jogador com números diferentes fica com o número da lista oficial ou, sem ela, o da soma
    conferida (D-253); uma fonte só sai, com a nota na edição."""
    tot = {p_: sum(c.values()) for p_, c in por.items()}
    topo = max(tot.values())
    meus = [p_ for p_ in por if tot[p_] == topo]
    fontes = []   # (rótulo, [(jogador, gols)])
    if fim in E.GOLDEN_BOOT:
        fontes.append(("o site oficial da liga (Golden Boot)", [E.GOLDEN_BOOT[fim]]))
    en = []
    if fim in E.ARTILHEIRO_WIKI:
        en.append(("a Wikipédia en (ficha da temporada)", [E.ARTILHEIRO_WIKI[fim]]))
    if fim in EN_LISTA:
        en.append(("a Wikipédia en (Top scorers by season)", [(n_, EN_LISTA[fim][1]) for n_ in EN_LISTA[fim][0]]))
    linhas, notas = [], []
    for p_ in meus:
        bate = [rot for rot, lst in fontes + en if any(mesmo_jogador(n_, p_) and g == topo for n_, g in lst)]
        if any(r_.startswith("a Wikipédia en") for r_ in bate):   # as duas páginas da en contam como uma fonte
            bate = [r_ for r_ in bate if not r_.startswith("a Wikipédia en")] + \
                   [next(r_ for r_ in bate if r_.startswith("a Wikipédia en"))]
        outro = [f"{rot} dá {g}" for rot, lst in fontes + en for n_, g in lst if mesmo_jogador(n_, p_) and g != topo]
        if bate and completa:
            linhas.append({"temporada": tp, "jogador": p_, "clube": por[p_].most_common(1)[0][0], "gols": topo,
                           "fonte": f"{soma}; confere com " + " e ".join(bate) + "".join(f"; {o}" for o in outro)})
        elif outro and completa:   # D-253: o mesmo jogador; o número da lista oficial ou, sem ela, o da soma
            of_g = next((g for n_, g in fontes[0][1] if mesmo_jogador(n_, p_)), None) if fontes else None
            linhas.append({"temporada": tp, "jogador": p_, "clube": por[p_].most_common(1)[0][0],
                           "gols": topo if of_g is None else of_g,
                           "fonte": (f"{soma}; o mesmo jogador com outro número: " + "; ".join(outro) if of_g is None else
                                     f"{fontes[0][0][2:]}; {soma} dá {topo}" +
                                     "".join(f"; {o}" for o in outro if not o.startswith(fontes[0][0]))) + " (D-253)"})
    if linhas:
        return linhas, ""
    dao = "; ".join(f"{rot} dá " + " e ".join(f"{n_} {g}" for n_, g in lst) for rot, lst in fontes + en)
    return [], (f"artilheiro fora do pacote (D-324: sem duas fontes que confirmem o jogador e o número): a soma dos gols "
                f"com autor dá {topo} a {' e '.join(meus)}" + ("" if completa else " (a temporada não tem todos os jogos)")
                + (f"; {dao}" if dao else "; nenhuma outra fonte"))

def autores(j: dict) -> tuple[list[dict], str]:
    a = F.ler_rsssf.autores(j["autores"], j["gm"], j["gv"])
    if not a:
        return [], j["autores"].strip("[] ")
    lados = (j["mandante"], j["visitante"])
    # RC5-344: o "al-" minúsculo vira "Al-" (a RSSSF de 1998/99 escreve "Saeed al-Kas", as outras temporadas "Saeed Al-Kas")
    gols = [{"clube": lados[i], "jogador": re.sub(r"(?<![A-Za-z])al-", "Al-", re.sub(r"\s+", " ", nome).strip(" .,'")),
             "minuto": mi, "acrescimo": None,
             "tipo": tipo, "fonte": "RSSSF"} for i, lado in enumerate(a) for nome, mi, tipo in lado]
    if len(gols) != j["gm"] + j["gv"] or sum(1 for g in gols if g["clube"] == j["mandante"]) != j["gm"]:
        return [], j["autores"].strip("[] ")
    for g in gols:
        if g["minuto"] is not None and g["minuto"] > 90:
            g["minuto"], g["acrescimo"] = 90, g["minuto"] - 90
    return gols, ""


def _chave_nome(s: str) -> str:
    """Sem apóstrofo, aspas, parênteses, acento, hífen, espaço e maiúscula (RC5-344, RC5-609, D-313): "Joël Tiéhi" =
    "Joel Tiehi", "Bin-Mahmoud" = "Bin Mahmoud", "Abdel Aziz" = "Abdelaziz". "Juma'a" e "Jumaa" também ficam com a mesma
    chave, mas o Abdulsalam Juma'a e o Abdulsalam Jumaa estão em clubes diferentes (ficam separados, D-313)."""
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode()
    return re.sub(r"[\s'\"()\-]", "", s).lower()


def unificar_nomes(jogos: list[dict], geral: Counter) -> None:
    """RC5-344 e RC5-609: no mesmo clube e na mesma temporada, os nomes do autor (gols e cartões, cada um à parte) que só
    diferem por apóstrofo, aspas, parênteses, acento, hífen, espaço ou maiúscula ("Maatouq Saeed" 4 x "Ma'atouq Saeed" 2;
    "Joel Tiéhi" x "Joël Tiéhi"; "Renato Junior" x "Renato Júnior") viram a grafia mais usada no clube na temporada (no
    empate, a mais usada no clube em todas as temporadas; depois, a que aparece primeiro)."""
    for campo in ("gols", "cartoes"):
        por = defaultdict(Counter)
        for j in jogos:
            for g in j[campo]:
                por[(g["clube"], _chave_nome(g["jogador"]))][g["jogador"]] += 1
        troca = {}
        for (cl, _), c in por.items():
            if len(c) > 1:
                fica = max(c, key=lambda n_: (c[n_], geral[(cl, n_)]))   # max fica com o 1º no empate
                troca |= {(cl, n_): fica for n_ in c}
        for j in jogos:
            for g in j[campo]:
                g["jogador"] = troca.get((g["clube"], g["jogador"]), g["jogador"])


def unificar_entre_temporadas(res: list[dict]) -> list[tuple]:
    """D-313: a mesma chave de nome (_chave_nome) no mesmo clube em temporadas seguidas é o mesmo jogador; a sequência de
    temporadas seguidas fica com a grafia mais usada nela (no empate, a que aparece primeiro). Outro clube, ou temporada no
    meio sem ele: ficam separados. Gols e cartões, cada um à parte. Devolve as trocas (clube, grafias, temporadas)."""
    log = []
    for campo in ("gols", "cartoes"):
        por = defaultdict(lambda: defaultdict(Counter))   # (clube, chave) -> fim -> grafia -> vezes
        for r in res:
            for j in r["jogos"]:
                for g in j[campo]:
                    por[(g["clube"], _chave_nome(g["jogador"]))][r["fim"]][g["jogador"]] += 1
        troca = {}
        for (cl, _), anos in por.items():
            if len({n_ for c in anos.values() for n_ in c}) < 2:
                continue
            corridas = []
            for a in sorted(anos):
                if corridas and a == corridas[-1][-1] + 1:
                    corridas[-1].append(a)
                else:
                    corridas.append([a])
            for cor in corridas:
                tot = Counter()
                for a in cor:
                    tot.update(anos[a])
                if len(tot) < 2:
                    continue
                fica = max(tot, key=lambda n_: tot[n_])
                for a in cor:
                    for n_ in anos[a]:
                        if n_ != fica:
                            troca[(a, cl, n_)] = fica
                log.append((campo, cl, dict(tot), cor))
        for r in res:
            for j in r["jogos"]:
                for g in j[campo]:
                    g["jogador"] = troca.get((r["fim"], g["clube"], g["jogador"]), g["jogador"])
    return log


def classificacao(fim: int, of: dict, tabs: list, liga: list, pv: int | None, r: dict) -> tuple[list, list]:
    camp, vice = of["campeao"], of["vice"]
    if not tabs:   # só o campeão e o vice
        if not camp:
            return [], []
        return [{"posicao": i, "clube": c, "jogos": "", "vitorias": "", "empates": "", "derrotas": "", "gols_pro": "",
                 "gols_contra": "", "pontos": "", "ajuste_pontos": "", "situacao": "campeao" if i == 1 else "",
                 "fonte": "lista oficial de campeões (Wikipédia, RSSSF)", "observacao": "vice" if i == 2 else ""}
                for i, c in enumerate((camp, vice), 1) if c], []
    if fim in (1997, 1998):   # 2ª fase (6 em 1996/97, 8 em 1997/98) e depois os últimos da 1ª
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
            r["obs"].append(f"{x['clube']}: {ajuste:+d} ponto(s) na tabela da RSSSF ({'bônus da 1ª fase' if fim in (1997, 1998) else 'punição ou bônus'})")
        # RC5-601: "Relegated" na linha (não a "Relegation Playoff"), explicacoes.REBAIXADO e NAO_REBAIXADO
        reb = (bool(re.search(r"(?i)\brelegated\b", x.get("obs") or "")) or x["clube"] in E.REBAIXADO.get(fim, {})) \
            and x["clube"] not in E.NAO_REBAIXADO.get(fim, {})
        sit = "campeao" if camp and x["clube"] == camp else "rebaixado" if reb else ""
        nota = [x.get("obs_cor", ""),
                "rebaixado: " + E.REBAIXADO[fim][x["clube"]] if x["clube"] in E.REBAIXADO.get(fim, {}) else "",
                "não rebaixado: " + E.NAO_REBAIXADO[fim][x["clube"]] if x["clube"] in E.NAO_REBAIXADO.get(fim, {}) else "",
                E.NOTA_LINHA.get(fim, {}).get(x["clube"], ""),
                E.VICE[fim][1] if fim in E.VICE and x["clube"] == vice else ""]
        clf.append({"posicao": i, "clube": x["clube"], "jogos": x["jogos"], "vitorias": x["v"], "empates": x["e"], "derrotas": x["d"],
                    "gols_pro": x["gp"], "gols_contra": x["gc"], "pontos": x["pontos"], "ajuste_pontos": ajuste,
                    "situacao": sit, "fonte": "RSSSF" + (" (com o campeão e o vice oficiais em cima)" if camp else ""),
                    "observacao": "; ".join(o for o in nota if o)})
    for t in tabs:
        for x in t:
            x = x.get("publicada", x)
            pub.append({"fase": "Liga", "grupo": "", "posicao": x["pos"], "nome_fonte": x["nome"], "clube": x["clube"],
                        "jogos": x["jogos"], "vitorias": x["v"], "empates": x["e"], "derrotas": x["d"], "gols_pro": x["gp"],
                        "gols_contra": x["gc"], "pontos": x["pontos"], "fonte": f"RSSSF (uae{fim}: {x['secao'][:40]})"})
    return clf, pub


def formato(fim: int, n: int, r: dict) -> str:
    if fim == 1997:
        return "duas fases de pontos corridos (10 clubes e depois 6, com bônus)"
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
    oficiais = [o for o in lista() if not so or o["fim"] in so]
    for o in oficiais:   # D-309: o vice que muda por decisão (explicacoes.VICE)
        if o["fim"] in E.VICE:
            o["vice"] = E.VICE[o["fim"]][0]
    res = [edicao(o) for o in oficiais]
    for r in res:
        if r["fim"] in E.VICE:
            r["obs"].append(E.VICE[r["fim"]][1])
    geral = Counter((g["clube"], g["jogador"]) for r in res for j in r["jogos"] for g in j["gols"])   # unificar_nomes
    for r in res:
        unificar_nomes(r["jogos"], geral)   # RC5-344, RC5-609
    for campo, cl, tot, anos in unificar_entre_temporadas(res):   # D-313
        print("grafias entre temporadas:", campo, cl, tot, anos)
    ed_l, fa_l, pa_l, go_l, cf_l, pu_l, ar_l, co_l, ca_l = [], [], [], [], [], [], [], [], []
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
        jogos = sorted(r["jogos"], key=lambda j: (ORDEM_FASE[j["fase"]], j["data"] or j.get("data_ordem") or "",
                                                  j.get("rodada") or 0) if fim != 1997 else
                       (ORDEM_FASE[j["fase"]], j["rodada"], j["data"] or j.get("data_ordem") or ""))   # 1996/97: quase sem datas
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
                         "resultado_especial": "awd" if j.get("awd") else "", "estadio": j.get("estadio"), "cidade": "",
                         "publico": None,
                         "fonte": j["fonte"], "fonte_id": j["fonte_id"], "gols_texto": j.get("gols_texto", ""),
                         "observacao": "; ".join(obs)})
            usados |= {j["mandante"], j["visitante"]}
            gols_ed += j["gm"] + j["gv"]
            for g in j["gols"]:
                go_l.append(dict(g, partida_id=pid))
                autores_ed += 1
            for c in j["cartoes"]:
                ca_l.append(dict(c, partida_id=pid))
        if any(g.get("fonte") == "site oficial" for j in jogos for g in j["gols"]):   # RC5-330
            msg = ("gols com autor do site oficial: o site não marca o gol de pênalti (só gol e gol contra), então nenhum "
                   "pênalti fica marcado e o pênalti conta como gol normal (não há outra fonte por jogo baixada para marcar)")
            ed_l[-1]["observacao"] = "; ".join(o for o in (ed_l[-1]["observacao"], msg) if o)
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
                wk = E.ARTILHEIRO_WIKI.get(fim)
                meus = [p_ for p_, c in por.items() if sum(c.values()) == topo]
                of = E.ARTILHEIRO_OFICIAL.get(fim)   # RC5-329 (D-75): site oficial + Wikipédia en que se conferem
                x = next((p_ for p_ in por if _mesmo_jogador(of[0], p_)), None) if of else None
                if of and x and wk and wk[1] == of[1] and _mesmo_jogador(wk[0], of[0]):
                    ar_l.append({"temporada": tp, "jogador": x, "clube": por[x].most_common(1)[0][0], "gols": of[1],
                                 "fonte": "site oficial da liga (Golden Boot) e Wikipédia en"})
                    msg = (f"artilheiro: {x}, {of[1]} gols, pelo site oficial da liga (uaeproleague.ae, \"Golden Boot "
                           f"Legends\") e pela Wikipédia en; a soma dos gols com autor ({autores_ed} de {gols_ed}) dá "
                           f"{topo} a {' e '.join(meus)}" + (f" ({sum(por[x].values())} a ele)" if x not in meus else "")
                           + f"; {of[2]}")
                    r["obs"].append(msg)
                    ed_l[-1]["observacao"] = "; ".join(o for o in (ed_l[-1]["observacao"], msg) if o)
                    wk = None   # já conferido acima
                else:   # D-324: a soma só fica com uma 2ª fonte
                    completa = bool(r["esperados"]) and sum(1 for j in jogos if j["fase"] not in DESEMPATE_FASES) >=                         r["esperados"] or (r.get("tabs_conf", 0) > 0 and not any(d.startswith("tabela") for d in r["difs"]))
                    art, msg = artilheiro_d324(fim, tp, por, f"soma dos gols com autor ({autores_ed} de {gols_ed})", completa)
                    ar_l += art
                    if msg:
                        r["obs"].append(msg)
                        ed_l[-1]["observacao"] = "; ".join(o for o in (ed_l[-1]["observacao"], msg) if o)
        co_l.append({"temporada": tp, "jogos": len(jogos), "jogos_esperados": (r["esperados"] or "") if r["jogos"] else "",
                     "tabelas_conferidas": r.get("tabs_conf", 0),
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
    escrever("cartoes", ["partida_id", "clube", "jogador", "minuto", "acrescimo", "cor", "fonte"], ca_l)
    escrever("classificacao_final", ["temporada", "posicao", "clube", "jogos", "vitorias", "empates", "derrotas", "gols_pro",
                                     "gols_contra", "pontos", "ajuste_pontos", "situacao", "fonte", "observacao"], cf_l)
    escrever("classificacao_rodada", ["temporada", "rodada", "clube", "posicao", "pontos", "jogos", "vitorias", "empates",
                                      "derrotas", "gols_pro", "gols_contra", "zona"], [])
    escrever("tabelas_publicadas", ["temporada", "fase", "grupo", "posicao", "nome_fonte", "clube", "jogos", "vitorias", "empates",
                                    "derrotas", "gols_pro", "gols_contra", "pontos", "fonte"], pu_l)
    escrever("artilheiros", ["temporada", "jogador", "clube", "gols", "fonte"], ar_l)
    escrever("conferencia", ["temporada", "jogos", "jogos_esperados", "tabelas_conferidas", "tabelas_divergentes", "gols",
                             "gols_com_autor", "observacao"], co_l)
    print(f"{len(ed_l)} edições, {len(pa_l)} jogos, {len(go_l)} gols com autor, {len(ca_l)} cartões, {len(cl_l)} clubes")
    for r in res:
        print(r["of"]["temporada"], "|", r["fonte_jogos"], "| jogos", len(r["jogos"]), "esp", r["esperados"], "| pv", r["pv"],
              "| conf", r["conf"], "| difs", len(r["difs"]), r["difs"][:2], "|", "; ".join(r["obs"])[:90])
    json.dump([{"temporada": r["of"]["temporada"], "difs": r["difs"], "obs": r["obs"], "conf": r["conf"],
                "fonte_jogos": r["fonte_jogos"], "formato": r["formato"]} for r in res],
              open(DADOS / "conferencia_detalhe.json", "w", encoding="utf-8"), ensure_ascii=False, indent=0)


if __name__ == "__main__":
    main()
