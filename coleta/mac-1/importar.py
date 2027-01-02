"""Monta o pacote do Campeonato Macaense (mac-1) em data/coleta/mac-1/pacote/.

- Edições: o escopo aprovado pelo Guilherme em 23/12/2026 (opção A: de 1984/85 a 2026, as 41 edições com título da
  lista de campeões da RSSSF, macaochamp.html, mais 2020, não oficial; 42 edições). Campeão: a lista (campeoes.py).
  Fora: os 9 campeões soltos de antes de 1984, a copa (Taça da Associação de Futebol de Macau), o Torneio de Abertura,
  a 2ª, a 3ª e a 4ª divisão, o futsal e a 2027 (ainda não jogada).
  - 1984/85 a 1998/99 (15 edições): só o campeão (a RSSSF não tem a página do ano);
  - 1999/00 a 2003/04: a tabela e os jogos que houver (PARCIAIS): 1999/00 com a tabela final (V/E/D só do 1º) e o
    último jogo; 2000/01 com a tabela e os 54 jogos (todos os jogados); 2001/02 com a tabela final e 34 dos 56 jogos,
    muitos só com o vencedor ("lt", "bt", "drw", tirados da tabela, "[inferred]"); 2002/03 com a tabela depois da 11ª
    rodada, o topo da final (os 2 primeiros) e 13 jogos; 2003/04 com a tabela de 14/03 (depois da 10ª rodada, de 14) e 21
    jogos, sem a classificação final (o campeão e o vice na edição);
  - 2005 a 2026: todos os jogos, com a data; 2024 e 2025 com a fase regular e a fase final em dois grupos (o do título e
    o do rebaixamento) na mesma edição, com os pontos levados (edicoes.FASES);
  - 2020: a "Macau Cup - 1a Divisão", em turno único, não oficial (oficial = "não").
- Jogos: da RSSSF (as rodadas, com a data). Autores: da RSSSF (2005, 2007/08, 2009, parte de 2011 e alguns outros) e das
  caixas de jogo da Wikipédia (2014 a 2016 e 2018), com os cartões das caixas.
- Classificação: a tabela final da RSSSF; em 2024 e 2025, o grupo do título e depois o do rebaixamento (a tabela da
  RSSSF de cada grupo soma as duas fases).
- Regras comuns (30/12/2026): D-228 (o jogo com só o intervalo de datas na RSSSF, "[Dec 2,3]", "[Feb 15-18]", fica sem
  data, com "data entre ... (a página dá só o intervalo)"; 2000/01 a 2003/04 e 2006; nenhuma outra fonte tem esses anos);
  D-246 (o dia com "?", "[Apr 20?]", fica, com "data incerta (a página: 20/04?)"; 2002/03 e 2006); D-259 (o jogo
  completado depois do minuto em que parou fica com a data do início e "suspenso em ... e completado em ..."; 2014 e
  2023). A ordem dos ids não muda (data_ordem). A ordem da classificação de 2024 e 2025 (o grupo do título acima do
  rebaixamento, cada grupo pela tabela que soma as duas fases) já é a da D-263.
- Conferência: a tabela calculada dos jogos contra a da RSSSF (de cada fase e grupo); a tabela da RSSSF contra a da
  Wikipédia; RSSSF x ogol nos placares (de 2007/08 em diante); os placares contra a matriz de resultados (por mando) e
  as caixas de jogo da Wikipédia.

Uso: python coleta/mac-1/importar.py [temporada ...]   (ex.: 2005 2024)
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
import fontes as F  # noqa: E402
from campeoes import DIVERGENCIA, lista, wiki_en, wiki_pt  # noqa: E402
from clubes_mac import CLUBES, PAISES  # noqa: E402
from edicoes import FASES  # noqa: E402
from explicacoes import (ARTILHEIROS, CONSERTA_TEXTO, DATA_CAIXA, JOGO_CORRIGE, NOME_JOGADOR, OGOL_CORRIGE,  # noqa: E402
                         PONTOS_CORRIGE, PUNICAO, REBAIXADO, REBAIXADO_FORA, SEM_ARTILHEIRO, TABELA_RSSSF, VICE,
                         VIT_SEM_GOLS)
from ler_rsssf import anos  # noqa: E402

RAIZ = AQUI.parent.parent
DADOS = RAIZ / "data" / "coleta" / "mac-1"
PACOTE = DADOS / "pacote"
# edições com os jogos conhecidos só em parte: a tabela não se confere com eles
PARCIAIS = {"1999/00", "2001/02", "2002/03", "2003/04"}
# edição sem a classificação final (só a tabela do meio do campeonato): o campeão e o vice ficam na edição
SEM_CLASSIFICACAO = {"2003/04"}
TEXTO_TEMPORADA = {
    "1999/00": "dados incompletos: a RSSSF só tem a tabela final (com as vitórias, os empates e as derrotas só do campeão) e "
               "o último jogo conhecido (\"Known (last) result\"); a primeira página da RSSSF depois dos campeões soltos",
    "2000/01": "os grupos A e B do começo da página da RSSSF, de setembro de 2000, são de uma copa (\"apparently concerning "
               "some cup competition?\") e ficam de fora; dois jogos não foram jogados ou não têm o resultado (Heng Tai x "
               "Autoridade Monetária e Heng Tai x Tim Iec, \"-\"): o Heng Tai fica com 12 jogos e o Autoridade Monetária e o "
               "Tim Iec com 13 na tabela; a RSSSF diz que os saldos dados são outros (\"actual goal differences given: PMF "
               "25-9, PSP 32-22 (cause confusion not clear)\"); quatro jogos das rodadas 8 e 9 são \"[inferred]\" (tirados da "
               "tabela)",
    "2001/02": "dados incompletos: a RSSSF tem a tabela final e 34 dos 56 jogos, 16 deles só com o vencedor ou o empate "
               "(\"bt\", \"lt\", \"drw\"; quase todos \"[inferred]\", tirados da tabela), sem o placar; a tabela dá saldo +8 no "
               "total (\"possible Heng Tai have 16-38\")",
    "2002/03": "dados incompletos: a RSSSF tem a tabela depois da 11ª rodada (só os pontos, e os números do 2º e do 3º), o "
               "topo da tabela final (os 2 primeiros) e 13 jogos; os rebaixados: Hoi Fan e Kuan Tai",
    "2003/04": "dados incompletos: a RSSSF tem a tabela de 14/03/2004 (depois da 10ª de 14 rodadas, sem os gols) e 21 jogos; "
               "\"Monte Carlo won championship\"; a liga parou quase todo o mês de janeiro; sem a tabela final, a "
               "classificação fica só com o campeão e o vice",
    "2005": "o Kuan Tai, 7º, escapou da queda com o aumento da 1ª divisão para 10 clubes (com a seleção sub-18 de Macau)",
    "2006": "a seleção sub-18 de Macau (MFA Development) entrou na 1ª divisão, sem poder cair, até os Jogos da Ásia Oriental "
            "de 2009",
    "2007": "o Keong Sai foi excluído depois de 8 jogos (2 deles sem jogadores suficientes) e os jogos que faltavam foram "
            "dados 0-3 contra ele (\"remaining matches awarded 0-3 against them\")",
    "2007/08": "a seleção sub-21 de Macau (MFA Development) não caiu: o Monte Carlo e o Vá Luen foram excluídos da liga de "
               "2009",
    "2009": "o Monte Carlo (campeão de 2007/08) e o Vá Luen ficaram fora: excluídos pela federação por recusarem o campeonato "
            "de futebol de 7 (voltaram em 2010)",
    "2010": "em turno único (10 clubes)",
    "2014": "o Lam Pak, o Lam Ieng e o Kuan Tai saíram antes da temporada (\"withdrew for financial reasons\"): 9 clubes",
    "2020": "edição não oficial (a \"Macau Cup - 1a Divisão\", em turno único, de setembro a dezembro de 2020, por causa da "
            "covid-19), sem acesso nem queda; não conta como título",
    "2022": "a Polícia de Segurança Pública desistiu sem jogar (os 3 primeiros jogos adiados; \"withdrew or excluded\"): 9 "
            "clubes",
    "2023": "o CFB Macau desistiu ou foi excluído antes de jogar (\"withdrew or excluded\"): 9 clubes",
    "2024": "a fase regular em turno único (10 clubes) e a fase final em dois grupos de 5 (o do título e o do rebaixamento), "
            "em turno e returno, com os pontos e os números da fase regular; o Monte Carlo desistiu da temporada de 2025 e o "
            "Sporting de Macau ficou na 1ª divisão",
    "2025": "a fase regular em turno único (10 clubes) e a fase final em dois grupos de 5 (o do título e o do rebaixamento), "
            "em turno e returno, com os pontos e os números da fase regular; o Chao Pak Kei passou a se chamar Must IPO",
}


def tabela(jogos: list[dict], pv: int = 3) -> dict[str, dict]:
    """A tabela dos jogos; o jogo só com o vencedor ou o empate conta o resultado sem os gols."""
    t = defaultdict(lambda: {"jogos": 0, "vitorias": 0, "empates": 0, "derrotas": 0, "gols_pro": 0, "gols_contra": 0,
                             "pontos": 0})
    for j in jogos:
        if j["gm"] is None:
            if not j.get("sem_placar"):
                continue
            for c in (j["mandante"], j["visitante"]):
                x = t[c]
                x["jogos"] += 1
                if j["sem_placar"] == "drw":
                    x["empates"] += 1
                    x["pontos"] += 1
                elif c == j["vencedor"]:
                    x["vitorias"] += 1
                    x["pontos"] += pv
                else:
                    x["derrotas"] += 1
            continue
        for c, gp, gc in ((j["mandante"], j["gm"], j["gv"]), (j["visitante"], j["gv"], j["gm"])):
            x = t[c]
            x["jogos"] += 1
            x["gols_pro"] += gp
            x["gols_contra"] += gc
            x["vitorias" if gp > gc else "derrotas" if gp < gc else "empates"] += 1
            x["pontos"] += pv if gp > gc else 1 if gp == gc else 0
    return t


def casar(a: list[dict], b: list[dict]) -> dict[int, dict]:
    """id(jogo de a) -> o jogo de b do mesmo par de clubes com a data mais perto; cada jogo de b casa uma vez só."""
    por_par = defaultdict(list)
    for x in b:
        por_par[(x["mandante"], x["visitante"])].append(x)
    dist = lambda j, x: abs((date.fromisoformat(j["data"]) - date.fromisoformat(x["data"])).days) if j["data"] and x["data"] else 999
    pares = sorted(((dist(j, x), k, i, j, x) for k, j in enumerate(a) for i, x in enumerate(por_par.get((j["mandante"], j["visitante"]), []))),
                   key=lambda t: t[:3])
    saida, usados = {}, set()
    for _, _, _, j, x in pares:
        if id(j) not in saida and id(x) not in usados:
            saida[id(j)] = x
            usados.add(id(x))
    return saida


def _pub(x: dict) -> dict:
    return {"jogos": x["jogos"], "vitorias": x["v"], "empates": x["e"], "derrotas": x["d"], "gols_pro": x["gp"],
            "gols_contra": x["gc"]}


def _confere(r: dict, rotulo: str, tab: list[dict], js: list[dict], pv: int) -> None:
    calc = tabela(js, pv)
    ok, dif = r["conf"].get("tabela da RSSSF (calculada dos jogos)", (0, 0))
    for x in tab:
        cc = calc.get(x["clube"], {})
        pub = {k: v for k, v in _pub(x).items() if v is not None}
        if any(cc.get(k) != v for k, v in pub.items()):
            dif += 1
            r["difs"].append(f"tabela, {rotulo}, {x['clube']}: RSSSF {pub}, jogos { {k: cc.get(k) for k in pub} }")
        else:
            ok += 1
    r["conf"]["tabela da RSSSF (calculada dos jogos)"] = (ok, dif)


def _por_par(js: list[dict]) -> float:
    """Jogos por par de clubes (1 = turno único, 2 = turno e returno)."""
    n = len({c for j in js for c in (j["mandante"], j["visitante"])})
    return len(js) / (n * (n - 1) / 2) if n > 1 else 0


def _turnos(x: float) -> str:
    return {1: "turno único", 2: "turno e returno", 3: "três turnos"}.get(round(x), f"{x:.1f} jogos por par")


def _rotulo(f: dict) -> str:
    return f["fase"] + (f", {f['grupo']}" if f.get("grupo") else "")


def _obs_jogo(j: dict, tp: str) -> None:
    """As notas de cada jogo da RSSSF: a data vaga, o resultado tirado da tabela, o placar posto em dúvida, o W.O."""
    e = F.intervalo(j["data_nota"], tp) if j["data_nota"] else None
    if e:   # D-228: só o intervalo ("[Dec 2,3]", "[Feb 15-18]"): sem data, com a nota
        j["entre"] = e
        j["obs"].append(F.entre(*e))
    elif j["data_nota"] and F.INCERTO.match(j["data_nota"].strip()):   # D-246: a nota e o dia saem de datas_bloco
        j["incerto"] = F.dia(j["data_nota"], tp)
    elif j["data_nota"]:
        j["obs"].append(f"sem a data exata na RSSSF (\"{j['data_nota']}\")")
    if re.search(r"(?i)partially inferred", j.get("secao", "")):
        j["obs"].append("a rodada tem resultados tirados da tabela pela RSSSF (\"partially inferred\")")
    elif re.search(r"(?i)inferred", j["obs_fonte"] + " " + j.get("secao", "")):
        j["obs"].append("resultado tirado da tabela pela RSSSF (\"[inferred]\")")
    duvida = re.search(r"\[(\d+-\d+)\?\]", j["obs_fonte"])
    if duvida:
        j["obs"].append(f"a RSSSF põe em dúvida o placar (\"[{duvida.group(1)}?]\"); fica o da lista")
    chave = (tp, j["mandante"], j["visitante"])
    if chave in VIT_SEM_GOLS:   # MAC1-002: vitória sem placar (vit_m/vit_v), não W.O.
        j["obs"].append(f"vitória do {j['vencedor']} sem placar conhecido: {VIT_SEM_GOLS[chave]}")
    elif j["sem_placar"]:
        res = "empate" if j["sem_placar"] == "drw" else f"vitória do {j['vencedor']}"
        j["obs"].append(f"placar não conhecido: {res} (RSSSF: \"{j['linha']}\"); a tabela conta o resultado sem os gols")
    ini = F.inicio_suspenso(tp, j) if re.search(r"(?i)remaining", j["obs_fonte"]) else None
    if ini:   # D-259: um jogo só, com a data do início (posta em datas_bloco, depois das conferências pela data)
        fim = j["data"]
        j["suspenso_ini"] = ini
        j["obs"].append(f"suspenso em {ini[8:]}/{ini[5:7]}/{ini[:4]} e completado em {fim[8:]}/{fim[5:7]}/{fim[:4]} "
                        f"(RSSSF: \"{j['obs_fonte'].strip()}\"); o placar é o final")
    elif re.search(r"(?i)remaining", j["obs_fonte"]):
        j["obs"].append(f"jogo interrompido e completado depois (RSSSF: \"{j['obs_fonte'].strip()}\"); o placar final")
    if j["gm"] is not None and re.match(r"^\d+-\d+", j["obs_fonte"]) and not j["awd"]:
        j["obs"].append(f"o placar vem depois do resultado na RSSSF (\"{j['linha']}\")")
    c = JOGO_CORRIGE.get((tp, j["data"], j["mandante"], j["visitante"]))
    if c:
        j["obs"].append("corrigido: " + c["motivo"])
        j.update({k: v for k, v in c.items() if k in ("mandante", "visitante", "gm", "gv", "data", "awd")})


def datas_bloco(r: dict) -> None:
    """D-259 e D-246 (regras comuns, 30/12/2026), depois das conferências com o ogol e as caixas da Wikipédia (que casam
    os jogos pela data lida da página). D-246: o dia marcado com "?" na página ("[Apr 20?]", "[Feb 8?]") fica, com a nota "data
    incerta (a página: 20/04?)"; sem data se um dos clubes ficaria com 2 jogos no mesmo dia. Nenhuma outra fonte tem esses
    anos (o ogol começa em 2007). O dia fica fora da ordem dos ids (data_ordem "9999", a posição de antes). Põe na edição
    a contagem da D-228 e da D-246."""
    for j in r["jogos"]:   # D-259: a data do início; o dia em que foi completado fica só por dentro (data_ordem)
        if j.get("suspenso_ini"):
            j["data_ordem"], j["data"] = j["data"], j["suspenso_ini"]
    dia = Counter((c, j["data"]) for j in r["jogos"] if j["data"] for c in (j["mandante"], j["visitante"]))
    n228 = sum(1 for j in r["jogos"] if j.get("entre"))
    n246 = 0
    for j in r["jogos"]:
        d = j.get("incerto")
        if not d:
            continue
        n246 += 1
        if any(dia[(c, d)] for c in (j["mandante"], j["visitante"])):
            j["obs"].append(f"sem data: o dia incerto da página ({d[8:]}/{d[5:7]}?) daria dois jogos no mesmo dia")
            continue
        j["obs"].append(f"data incerta (a página: {d[8:]}/{d[5:7]}?)")
        j["data"], j["data_ordem"] = d, "9999"
        for c in (j["mandante"], j["visitante"]):
            dia[(c, d)] += 1
    if n228:
        r["obs"].append(f"{n228} jogo(s) com só o intervalo de datas na RSSSF (\"[Dec 2,3]\"): sem data, com a nota "
                        "\"data entre ...\" (D-228)")
    if n246:
        r["obs"].append(f"{n246} jogo(s) com o dia marcado como incerto na RSSSF (\"[Apr 20?]\"): fica o dia, com a nota (D-246)")


def edicao(of: dict) -> dict:
    tp = of["temporada"]
    r = {"of": of, "tp": tp, "jogos": [], "clf": [], "pub": [], "fases": [], "difs": [], "obs": [], "conf": {},
         "fonte_jogos": "RSSSF", "pv": 3, "esperados": 0, "n_conf": 0, "formato": "", "n": 0}
    if of.get("obs"):
        r["obs"].append(of["obs"])
    if tp in TEXTO_TEMPORADA:
        r["obs"].append(TEXTO_TEMPORADA[tp])
    if tp in DIVERGENCIA:
        r["obs"].append(DIVERGENCIA[tp])
    r["obs"] += [v for k, v in TABELA_RSSSF.items() if k == tp or k.startswith(tp + "/")]
    if tp in ("2010", "2011", "2015", "2016", "2019", "2024", "2026"):
        r["obs"].append(TABELA_RSSSF["ogol"])
    r["obs"] += [f"correção na página da RSSSF: {motivo}" for (t, _), (_, _, motivo) in CONSERTA_TEXTO.items() if t == tp]
    if tp in SEM_ARTILHEIRO:   # D-75: sem duas fontes que se conferem
        r["obs"].append(f"sem artilheiro (não há duas fontes que se conferem, D-75): {SEM_ARTILHEIRO[tp]}")
    if tp not in FASES:
        return edicao_so_campeao(of, r)
    fid = F.ler_rsssf.ARQUIVO[tp][:-5]
    lidas = [(f, F.rsssf_fase(tp, f, tr)) for f, tr in F.trechos(tp)]
    finais = [(f, x["tabelas"][-1]) for f, x in lidas]
    pv = r["pv"]
    for f, x in lidas:
        for j in x["jogos"]:
            _obs_jogo(j, tp)
        r["jogos"] += x["jogos"]
    r["obs"] += sorted({"jogo corrigido: " + c["motivo"] for k, c in JOGO_CORRIGE.items() if k[0] == tp})
    # o ogol confere os placares (de 2007/08 em diante)
    og = F.ogol(tp)
    if og:
        outro = casar([j for j in r["jogos"] if j["gm"] is not None], og)
        ok = dif = 0
        for j in r["jogos"]:
            x = outro.get(id(j))
            if x and not j["awd"]:
                if (x["gm"], x["gv"]) == (j["gm"], j["gv"]):
                    ok += 1
                else:
                    dif += 1
                    r["difs"].append(f"{j['data']} {j['mandante']} {j['gm']}-{j['gv']} {j['visitante']} (ogol {x['gm']}-{x['gv']})")
            elif x and j["awd"]:
                if (x["gm"], x["gv"]) != (j["gm"], j["gv"]):
                    j["obs"].append(f"o ogol dá {x['gm']}-{x['gv']}")
        r["conf"]["ogol"] = (ok, dif)
        usados = {id(x) for x in outro.values()}
        sobra = [x for x in og if id(x) not in usados]
        for j in r["jogos"]:   # o jogo sem par: o mesmo par com o mando trocado no ogol
            if j["gm"] is None or id(j) in outro:
                continue
            x = next((x for x in sobra if (x["mandante"], x["visitante"]) == (j["visitante"], j["mandante"]) and
                      x["data"] == j["data"]), None)
            if x is not None:
                sobra.remove(x)
                r["difs"].append(f"{j['data']} {j['mandante']} {j['gm']}-{j['gv']} {j['visitante']}: o ogol dá o mando "
                                 f"trocado ({x['mandante']} {x['gm']}-{x['gv']} {x['visitante']})")
        if sobra:
            r["difs"].append(f"ogol: {len(sobra)} jogo(s) sem par na RSSSF (" + ", ".join(
                f"{x['data']} {x['mandante']} {x['gm']}-{x['gv']} {x['visitante']}" for x in sobra) + ")")
        if any(k[0] == tp for k in OGOL_CORRIGE):
            r["obs"].append("ogol: " + next(v["motivo"] for k, v in OGOL_CORRIGE.items() if k[0] == tp))
    # conferência de cada fase: a tabela calculada dos jogos contra a da RSSSF
    primeira = finais[0][1]
    jogos_1 = {x["clube"]: x["jogos"] for x in primeira}
    for f, tab in finais:
        js_fase = [j for j in r["jogos"] if j["fase"] == f["fase"] and j["grupo"] == f.get("grupo", "")]
        if f["tipo"] == "acumulada":   # os jogos da fase regular dos clubes do grupo, mais os do grupo
            esp = sum(x["jogos"] - jogos_1.get(x["clube"], 0) for x in tab) // 2
            clubes_t = {x["clube"] for x in tab}
            calc_js = [j for j in r["jogos"] if j["fase"] == finais[0][0]["fase"]
                       and {j["mandante"], j["visitante"]} & clubes_t] + js_fase
        else:
            esp = sum(x["jogos"] for x in tab) // 2
            calc_js = js_fase
        if tp not in PARCIAIS:
            r["esperados"] += esp
            r["n_conf"] += min(len(js_fase), esp)
            if len(js_fase) != esp:
                r["difs"].append(f"{_rotulo(f)}: {len(js_fase)} jogos para {esp} esperados")
            _confere(r, _rotulo(f), tab, calc_js, pv)
    # as tabelas publicadas: a final de cada fase e, nas parciais, as outras tabelas diferentes do trecho
    for f, x in lidas:
        blocos = x["tabelas"] if tp in PARCIAIS else x["tabelas"][-1:]
        vistos = []
        for bloco in blocos:
            assin = [(y["clube"], y["jogos"], y["pontos"]) for y in bloco]
            if assin in vistos:
                continue
            vistos.append(assin)
            sec = bloco[0]["secao"]
            rot = _rotulo(f) if bloco is x["tabelas"][-1] and tp not in SEM_CLASSIFICACAO else \
                f"{_rotulo(f)} ({TABELA_MEIO.get(tp, 'tabela parcial')})"
            for y in bloco:
                r["pub"].append({"fase": f["fase"], "grupo": f.get("grupo", ""), "posicao": y["pos"], "nome_fonte": y["nome"],
                                 "clube": y["clube"], "jogos": y["jogos"], "vitorias": y["v"], "empates": y["e"],
                                 "derrotas": y["d"], "gols_pro": y["gp"], "gols_contra": y["gc"], "pontos": y["pontos"],
                                 "fonte": f"RSSSF ({fid}: {rot}{'; ' + sec.rstrip(':') if re.search(r'(?i)table', sec) and tp in PARCIAIS else ''})"})
    conferir_wiki(tp, finais, r)
    conferir_matriz(tp, r)
    # o mesmo mandante nos dois jogos do par (todos os jogos de Macau em poucos campos: o mandante é a designação da lista)
    for f, _ in finais:
        if f["tipo"] != "liga":
            continue
        vezes = Counter((j["mandante"], j["visitante"]) for j in r["jogos"] if j["fase"] == f["fase"])
        rep = [f"{m} x {v}" for (m, v), n in vezes.items() if n > 1]
        if rep:
            r["obs"].append("a RSSSF dá o mesmo mandante nos dois jogos do par (" + "; ".join(rep) + "); o mandante "
                            "fica o da lista" + (", e a matriz da Wikipédia dá o mesmo" if "matriz da Wikipédia" in r["conf"]
                                                 else " (sem outra fonte para o mando)"))
    # autores (RSSSF) e as caixas de jogo da Wikipédia
    for j in r["jogos"]:
        if j["autores"].startswith("[NB"):   # a nota embaixo do jogo não é a lista dos autores (2007)
            j["obs"].append("nota da RSSSF: " + j["autores"].strip("[] ").removeprefix("NB:").strip())
            j["autores"] = ""
        if j["autores"] and j["gm"] is not None:
            j["gols"], txt = autores(j)
            if txt and not j["gols"]:
                j["gols_texto"] = txt
    caixas_wiki(tp, r["jogos"], r)
    if tp in SEM_CLASSIFICACAO:   # MAC1-004: o campeão e o vice, sem números
        r["clf"] = [{"posicao": 1, "clube": of["campeao"], "jogos": None, "vitorias": None, "empates": None, "derrotas": None,
                     "gols_pro": None, "gols_contra": None, "pontos": None, "ajuste_pontos": "", "situacao": "campeao",
                     "fonte": f"RSSSF ({fid}: \"Monte Carlo won championship\")", "observacao": "campeão; sem a tabela final"}]
        if tp in VICE:
            r["clf"].append({"posicao": 2, "clube": VICE[tp][0], "jogos": None, "vitorias": None, "empates": None,
                             "derrotas": None, "gols_pro": None, "gols_contra": None, "pontos": None, "ajuste_pontos": "",
                             "situacao": "", "fonte": "Wikipédia em português (a confirmar)",
                             "observacao": f"vice, a confirmar: {VICE[tp][1]}"})
    else:
        r["clf"] = classificacao(tp, of, finais, pv, r)
    for c, nota in REBAIXADO_FORA.get(tp, []):   # código comum (e): sem posição e sem números, com a marca
        assert c not in {x["clube"] for x in r["clf"]}, (tp, c)
        r["clf"].append({"posicao": None, "clube": c, "jogos": None, "vitorias": None, "empates": None, "derrotas": None,
                         "gols_pro": None, "gols_contra": None, "pontos": None, "ajuste_pontos": "",
                         "situacao": "rebaixado", "fonte": "RSSSF (rebaixado fora da classificação parcial)",
                         "observacao": nota})
    r["n"] = max(len(b) for b in lidas[0][1]["tabelas"])   # a maior tabela da primeira fase (nas parciais, a do meio)
    r["fases"] = fases(tp)
    r["formato"] = formato(tp, finais, r)
    if tp in PARCIAIS:   # turno e returno: n * (n - 1) jogos
        r["esperados"] = None
        r["difs"].append(f"{len(r['jogos'])} jogos conhecidos de {r['n'] * (r['n'] - 1)} (turno e returno de {r['n']} clubes)")
    return r


# o rótulo das tabelas do meio do campeonato das edições parciais
TABELA_MEIO = {"2002/03": "tabela depois da 11ª rodada", "2003/04": "tabela de 14/03/2004, depois da 10ª rodada"}


def fases(tp: str) -> list[tuple]:
    if tp in ("2024", "2025"):
        return [("Fase regular", "liga", "pontos_corridos", ""), ("Fase final", "grupos", "pontos_corridos", 2)]
    return [("Liga", "liga", "pontos_corridos", "")]


def edicao_so_campeao(of: dict, r: dict) -> dict:
    """As edições só com o campeão (1984/85 a 1998/99: a RSSSF não tem a página do ano)."""
    r["clf"] = [{"posicao": 1, "clube": of["campeao"], "jogos": None, "vitorias": None, "empates": None, "derrotas": None,
                 "gols_pro": None, "gols_contra": None, "pontos": None, "ajuste_pontos": "", "situacao": "campeao",
                 "fonte": "RSSSF (lista de campeões)", "observacao": ""}]
    r["fonte_jogos"] = "—"
    r["pv"] = None
    r["esperados"] = None
    r["formato"] = "só o campeão (a RSSSF não tem a página do ano)"
    r["n"] = 0
    return r


def conferir_wiki(tp: str, finais: list[tuple[dict, list[dict]]], r: dict) -> None:
    """Tabelas da RSSSF x tabelas da Wikipédia (a tabela do artigo com os mesmos clubes e o mesmo número de jogos de
    cada um; em 2024, a classificação que junta os dois grupos da fase final)."""
    wts = [[x for x in w if x["jogos"]] for w in F.wiki_tabelas(tp)]   # sem o clube que desistiu sem jogar (2022)
    if not wts:
        return
    cands = [(_rotulo(f), tab) for f, tab in finais]
    if len(finais) == 3:
        cands.append(("classificação", finais[1][1] + finais[2][1]))
    iguais = difs_w = 0
    for rot, tab in cands:
        jogos_t = {x["clube"]: x["jogos"] for x in tab}
        wt = next((w for w in wts if {x["clube"]: x["jogos"] for x in w} == jogos_t), None)
        if not wt:
            continue
        wd = {x["clube"]: x for x in wt}
        for x in tab:
            w = wd[x["clube"]]
            if (w["v"], w["e"], w["d"], w["gp"], w["gc"]) != (x["v"], x["e"], x["d"], x["gp"], x["gc"]):
                difs_w += 1
                r["difs"].append(f"tabela RSSSF x Wikipédia, {rot}, {x['clube']}: {x['jogos']} {x['v']}-{x['e']}-{x['d']} "
                                 f"{x['gp']}-{x['gc']} x {w['jogos']} {w['v']}-{w['e']}-{w['d']} {w['gp']}-{w['gc']}")
            else:
                iguais += 1
    if iguais or difs_w:
        r["conf"]["tabela da Wikipédia"] = (iguais, difs_w)
    elif wts:
        r["difs"].append("tabela da Wikipédia sem par (outros clubes ou outro número de jogos)")


def conferir_matriz(tp: str, r: dict) -> None:
    """Os placares x a matriz de resultados da Wikipédia (por mando: o mandante na linha). Cada casa casa com um jogo do
    mesmo mandante e do mesmo visitante com o mesmo placar; a que não casa, com outro placar, é diferença."""
    wr = F.wiki_resultados(tp)
    if not wr:
        return
    livres = defaultdict(list)
    for j in r["jogos"]:
        if j["gm"] is not None:
            livres[(j["mandante"], j["visitante"])].append(j)
    ok = dif = sem = 0
    for a, b, gm, gv in wr:
        js = livres.get((a, b), [])
        par = next((j for j in js if (j["gm"], j["gv"]) == (gm, gv)), None)
        if par is not None:
            ok += 1
            js.remove(par)
        elif js:
            dif += 1
            r["difs"].append(f"{a} x {b}: matriz da Wikipédia {gm}-{gv}, RSSSF "
                             + ", ".join(f"{j['gm']}-{j['gv']}" for j in js))
        else:
            sem += 1
    r["conf"]["matriz da Wikipédia"] = (ok, dif)
    if sem:
        r["difs"].append(f"matriz da Wikipédia: {sem} casa(s) sem jogo do mesmo mando na RSSSF")


def caixas_wiki(tp: str, jogos: list[dict], r: dict) -> None:
    """Os autores dos gols, os cartões e o público das caixas de jogo da Wikipédia nos jogos que ficam: o jogo casado
    pelo par de clubes e pela data mais perto (até 3 dias; o jogo sem data, pelo par), com o mesmo placar. Os gols só
    entram quando a caixa tem o autor de todos os gols do jogo e a RSSSF não tem os autores."""
    cx = F.wiki_caixas(tp)
    if not cx:
        return
    alvo = [j for j in jogos if j["gm"] is not None and not j["awd"]]
    if tp in DATA_CAIXA:   # as rodadas com a data da RSSSF errada: a data da caixa do mesmo jogo, com o mesmo placar
        de, ate, motivo, *manter = DATA_CAIXA[tp]
        for j in alvo:
            if j["rodada"] is None or not de <= j["rodada"] <= ate:
                continue
            cands = [x for x in cx if x["data"] and (x["mandante"], x["visitante"], x["gm"], x["gv"]) ==
                     (j["mandante"], j["visitante"], j["gm"], j["gv"])]
            if len(cands) == 1 and cands[0]["data"] != j["data"]:
                j["obs"].append(f"data da caixa de jogo da Wikipédia (a RSSSF dá {j['data']}; {motivo})")
                if manter:   # a ordem dos ids fica pela data da página (MAC1-009)
                    j["data_ordem"] = j["data"]
                j["data"] = cands[0]["data"]
        r["obs"].append(f"rodada {de}: a data das caixas de jogo da Wikipédia ({motivo})" if de == ate else
                        f"rodadas {de} a {ate}: a data das caixas de jogo da Wikipédia ({motivo})")
    trocar = lambda x: dict(x, mandante=x["visitante"], visitante=x["mandante"], gm=x["gv"], gv=x["gm"], gols1=x["gols2"],
                            gols2=x["gols1"], cartoes1=x["cartoes2"], cartoes2=x["cartoes1"], trocada=True)
    pares = {(j["mandante"], j["visitante"]) for j in alvo}
    cx = [x if (x["mandante"], x["visitante"]) in pares or (x["visitante"], x["mandante"]) not in pares else trocar(x)
          for x in cx]
    n_trocadas = sum(1 for x in cx if x.get("trocada"))
    idx = casar(alvo, cx)
    n_gols = n_jogos = n_cart = dif = iguais = 0
    for j in alvo:
        x = idx.get(id(j))
        if not x:
            continue
        if j["data"] and (not x["data"] or abs((date.fromisoformat(j["data"]) - date.fromisoformat(x["data"])).days) > 3):
            continue
        if (x["gm"], x["gv"]) != (j["gm"], j["gv"]):
            dif += 1
            r["difs"].append(f"{j['data']} {j['mandante']} {j['gm']}-{j['gv']} {j['visitante']} (caixa da Wikipédia "
                             f"{x['gm']}-{x['gv']})")
            continue
        iguais += 1
        j["publico"] = j.get("publico") or x["publico"]
        if not j["data"] and x["data"]:
            j["data"] = x["data"]
            j["obs"].append("data da caixa de jogo da Wikipédia")
        sem_nome = any(not g[0].strip(" ?") for g in (x["gols1"] or []) + (x["gols2"] or []))   # "?" (2014)
        if not j["gols"] and x["gols1"] is not None and x["gols2"] is not None and not sem_nome and \
                (len(x["gols1"]), len(x["gols2"])) == (j["gm"], j["gv"]) and (j["gm"] or j["gv"]):
            j["gols"] = [{"clube": c, "jogador": nome, "minuto": mi, "acrescimo": ac, "tipo": tipo, "fonte": "Wikipédia"}
                         for c, lado in ((j["mandante"], x["gols1"]), (j["visitante"], x["gols2"]))
                         for nome, mi, ac, tipo in lado]
            for g in j["gols"]:   # "93" vira 90 + 3
                if g["acrescimo"] is None and g["minuto"] is not None and g["minuto"] > 90:
                    g["minuto"], g["acrescimo"] = 90, g["minuto"] - 90
            j.pop("gols_texto", None)
            n_gols += len(j["gols"])
            n_jogos += 1
        if x["cartoes1"] or x["cartoes2"]:
            j["cartoes"] = [{"clube": c, "jogador": nome, "minuto": mi, "acrescimo": ac, "cor": cor, "fonte": "Wikipédia"}
                            for c, lado in ((j["mandante"], x["cartoes1"]), (j["visitante"], x["cartoes2"]))
                            for nome, mi, ac, cor in lado]
            n_cart += len(j["cartoes"])
    r["conf"]["caixas da Wikipédia"] = (iguais, dif)
    if n_trocadas:
        r["difs"].append(f"caixas da Wikipédia: {n_trocadas} com o mando trocado em relação à RSSSF (casadas com os lados "
                         "trocados)")
    if n_gols:
        r["obs"].append(f"autores dos gols de {n_jogos} jogo(s) pelas caixas de jogo da Wikipédia ({n_gols} gols)")
    if n_cart:
        r["obs"].append(f"{n_cart} cartões pelas caixas de jogo da Wikipédia")


def autores(j: dict) -> tuple[list[dict], str]:
    if not j["gm"] and not j["gv"]:   # 0-0: o colchete só tem outra nota
        return [], ""
    a = F.ler_rsssf.autores(j["autores"], j["gm"], j["gv"])
    if not a:
        return [], j["autores"].strip("[] ")
    lados = (j["mandante"], j["visitante"])
    gols = [{"clube": lados[i], "jogador": re.sub(r"\s+", " ", nome).strip(" .,'"), "minuto": mi, "acrescimo": None,
             "tipo": tipo, "fonte": "RSSSF"} for i, lado in enumerate(a) for nome, mi, tipo in lado]
    if len(gols) != j["gm"] + j["gv"] or sum(1 for g in gols if g["clube"] == j["mandante"]) != j["gm"]:
        return [], j["autores"].strip("[] ")
    for g in gols:
        if g["minuto"] is not None and g["minuto"] > 90 and not j["prorrogacao"]:
            g["minuto"], g["acrescimo"] = 90, g["minuto"] - 90
    return gols, ""


def classificacao(tp: str, of: dict, finais: list[tuple[dict, list[dict]]], pv: int | None, r: dict) -> list[dict]:
    """A tabela final da RSSSF; em 2024 e 2025, o grupo do título e depois o do rebaixamento."""
    camp = of["campeao"]
    if len(finais) == 3:
        linhas = [(finais[1][0], x) for x in finais[1][1]] + [(finais[2][0], x) for x in finais[2][1]]
    else:
        linhas = [(finais[0][0], x) for x in finais[0][1]]
    clf = []
    for i, (f, x) in enumerate(linhas, 1):
        ajuste = ""
        obs = []
        if (tp, x["clube"]) in PONTOS_CORRIGE:   # MAC1-003: os pontos de outra fonte
            pts, motivo = PONTOS_CORRIGE[(tp, x["clube"])]
            x = dict(x, pontos=pts)
            obs.append(motivo)
            r["obs"].append(f"{x['clube']}: {motivo}")
        if pv and x["v"] is not None and x["pontos"] != pv * x["v"] + x["e"]:
            ajuste = x["pontos"] - (pv * x["v"] + x["e"])
            motivo = PUNICAO.get((tp, x["clube"]), "punição ou bônus")
            r["obs"].append(f"{x['clube']}: {ajuste:+d} ponto(s) na tabela da RSSSF ({motivo})")
            obs.append(f"{ajuste:+d} ponto(s): {motivo}")
        if x["pos"] is None:
            obs.append("sem posição na tabela da RSSSF (excluído)")
        if len(finais) == 3:
            obs.append(f.get("grupo", "").lower())
        nota = x.get("obs_bruta") or ""
        caiu = re.search(r"(?i)\brelegated\b", nota)
        if (tp, x["clube"]) in REBAIXADO:   # conferido com a página e a temporada seguinte (explicacoes.REBAIXADO)
            caiu, nota_r = REBAIXADO[(tp, x["clube"])]
            obs.append(nota_r)
        if re.search(r"(?i)withdrew", nota):
            obs.append("desistiu da temporada seguinte (RSSSF: \"Withdrew\")")
        clf.append({"posicao": i, "clube": x["clube"], "jogos": x["jogos"], "vitorias": x["v"], "empates": x["e"],
                    "derrotas": x["d"], "gols_pro": x["gp"], "gols_contra": x["gc"], "pontos": x["pontos"],
                    "ajuste_pontos": ajuste, "situacao": "campeao" if x["clube"] == camp else "rebaixado" if caiu else "",
                    "fonte": "RSSSF" + (f" ({_rotulo(f)}; a tabela do grupo soma as duas fases)" if len(finais) == 3 else
                                        f" ({TABELA_FINAL_PARCIAL[tp]})" if tp in TABELA_FINAL_PARCIAL else ""),
                    "observacao": "; ".join(o for o in obs if o)})
    if camp and clf and clf[0]["clube"] != camp:
        r["difs"].append(f"o campeão da lista ({camp}) não é o 1º da tabela ({clf[0]['clube']})")
    return clf


# a tabela final das edições parciais
TABELA_FINAL_PARCIAL = {"1999/00": "tabela final; as vitórias, os empates e as derrotas só do campeão",
                        "2002/03": "o topo da tabela final, os 2 primeiros"}


def formato(tp: str, finais: list[tuple[dict, list[dict]]], r: dict) -> str:
    f1, t1 = finais[0]
    js1 = [j for j in r["jogos"] if j["fase"] == f1["fase"]]
    if tp in PARCIAIS:
        n = len(r["jogos"])
        return f"pontos corridos, {r['n']} clubes, turno e returno (só {n} jogo{'s' if n > 1 else ''} conhecido{'s' if n > 1 else ''})"
    if len(finais) == 1:
        return f"pontos corridos, {len(t1)} clubes, {_turnos(_por_par(js1))}"
    js2 = [j for j in r["jogos"] if j["fase"] == finais[1][0]["fase"] and j["grupo"] == finais[1][0]["grupo"]]
    return (f"fase regular em {_turnos(_por_par(js1))} ({len(t1)} clubes) e fase final em dois grupos de "
            f"{len(finais[1][1])} (o do título e o do rebaixamento), em {_turnos(_por_par(js2))}, com os pontos e os "
            "números da fase regular")


def escrever(nome: str, campos: list[str], linhas: list[dict]) -> None:
    with (PACOTE / f"{nome}.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=campos, extrasaction="ignore", lineterminator="\n")
        w.writeheader()
        for l in linhas:
            w.writerow({k: ("" if l.get(k) is None else l.get(k)) for k in campos})


def nome_oficial(tp: str) -> str:
    # "Campeonato da 1ª Divisão do Futebol" (até 2016; a RSSSF de 2011 a 2019 já usa "Liga de Elite") e "Liga de
    # Elite" (2017 em diante, o nome da federação); 2020, a "Macau Cup - 1a Divisão"
    if tp == "2020":
        return "Macau Cup - 1ª Divisão 2020"
    return f"{'Liga de Elite' if tp >= '2017' and '/' not in tp else 'Campeonato da 1ª Divisão do Futebol'} {tp}"


def main() -> None:
    sys.stdout.reconfigure(encoding="utf-8")
    PACOTE.mkdir(parents=True, exist_ok=True)
    so = set(sys.argv[1:])
    oficiais = lista()
    en, pt = wiki_en(), wiki_pt()
    res = [edicao(o) for o in oficiais if not so or o["temporada"] in so]
    for r in res:   # a lista de campeões x a Wikipédia (en e pt)
        tp, camp = r["tp"], r["of"]["campeao"]
        for nome, w in (("em inglês", en), ("em português", pt)):
            if tp in w and w[tp][0] != camp and tp not in DIVERGENCIA:
                r["difs"].append(f"campeão da Wikipédia {nome}: {w[tp][0]}")
    ed_l, fa_l, pa_l, go_l, ca_l, cf_l, pu_l, ar_l, co_l = [], [], [], [], [], [], [], [], []
    usados, nomes_fonte = set(), defaultdict(lambda: defaultdict(set))
    for r in res:
        of, tp = r["of"], r["tp"]
        datas_bloco(r)   # D-246 e a contagem da D-228 (antes da edição: a contagem vai na observação)
        ini, fim = anos(tp)
        vice = VICE.get(tp, (None,))[0] or (r["clf"][1]["clube"] if len(r["clf"]) > 1 else "")
        if tp in VICE:
            r["obs"].append(f"vice: {VICE[tp][1]}")
        fontes_ = ["lista de campeões (RSSSF)"]
        if r["jogos"]:
            fontes_.append(f"jogos: {r['fonte_jogos']}")
        if r["pub"]:
            fontes_.append("tabela: RSSSF")
        if any(g["fonte"] == "Wikipédia" for j in r["jogos"] for g in j["gols"]):
            fontes_.append("autores: " + ("RSSSF e " if any(g["fonte"] == "RSSSF" for j in r["jogos"] for g in j["gols"]) else "")
                           + "caixas de jogo da Wikipédia")
        elif any(j["gols"] for j in r["jogos"]):
            fontes_.append("autores: RSSSF")
        ed_l.append({"temporada": tp, "ano_inicio": ini, "ano_fim": fim, "nome_oficial": nome_oficial(tp),
                     "num_clubes": r["n"] or "", "pontos_vitoria": r["pv"] or "", "formato": r["formato"],
                     "campeao": of["campeao"], "vice": vice, "co_campeao": "", "oficial": of.get("oficial", ""),
                     "fontes": "; ".join(fontes_), "observacao": "; ".join(r["obs"])})
        usados |= {c for c in (of["campeao"], vice) if c}
        for o, (f, tipo, serie, ng) in enumerate(r["fases"], 1):
            fa_l.append({"temporada": tp, "ordem": o, "fase": f, "tipo": tipo, "num_grupos": ng, "formato_serie": serie,
                         "criterio": "pontos, saldo de gols, gols pró" + (" (com os pontos da fase regular)" if o > 1 else "")})
        ordem_fase = {f: k for k, (f, *_) in enumerate(r["fases"])}
        gols_ed = autores_ed = 0
        juntados: set = set()
        # a ordem dos ids pela data lida da página (o dia da D-246 e o dia em que o jogo suspenso foi completado, D-259,
        # ficam só por dentro, em data_ordem)
        jogos = sorted(r["jogos"], key=lambda j: (ordem_fase[j["fase"]], j["grupo"], j.get("rodada") or 0,
                                                   j.get("data_ordem") or j["data"] or "9999"))
        for k, j in enumerate(jogos, 1):
            pid = f"{tp.replace('/', '')}-{k:04d}"
            obs = list(j["obs"])
            if j["prorrogacao"]:
                obs.append("com prorrogação")
            esp = ""
            if j["awd"]:
                esp = "awd"
                if j["gm"] is not None:
                    obs.append("decidido fora de campo: placar dado" + (f" (RSSSF: {j['obs_fonte']})" if j.get("obs_fonte") else ""))
            elif j["gm"] is None and j.get("sem_placar") in ("bt", "lt", "drw"):   # MAC1-001/002: sem placar, com o resultado
                esp = "emp" if j["sem_placar"] == "drw" else "vit_m" if j["vencedor"] == j["mandante"] else "vit_v"
            pa_l.append({"id": pid, "temporada": tp, "fase": j["fase"], "grupo": j["grupo"], "rodada": j["rodada"],
                         "data": j["data"], "hora": j.get("hora"), "mandante": j["mandante"], "visitante": j["visitante"],
                         "gols_mandante": j["gm"], "gols_visitante": j["gv"], "penaltis_mandante": j["pm"],
                         "penaltis_visitante": j["pv"], "resultado_especial": esp, "estadio": None, "cidade": "",
                         "publico": j.get("publico"), "fonte": j["fonte"], "fonte_id": j["fonte_id"],
                         "gols_texto": j.get("gols_texto", ""), "observacao": "; ".join(obs)})
            usados |= {j["mandante"], j["visitante"]}
            gols_ed += (j["gm"] or 0) + (j["gv"] or 0) if not j["awd"] else 0
            for g in j["gols"]:
                nome = NOME_JOGADOR.get((tp, g["clube"], g["jogador"]))   # código comum (d): a grafia única
                if nome:
                    juntados.add(f"{g['jogador']} = {nome} ({g['clube']})")
                go_l.append(dict(g, partida_id=pid, jogador=nome or g["jogador"]))
                autores_ed += 1
            for c in j["cartoes"]:
                ca_l.append(dict(c, partida_id=pid))
        if juntados:
            ed_l[-1]["observacao"] += ("; " if ed_l[-1]["observacao"] else "") +                 "grafias do mesmo autor juntadas (mesmo clube e temporada): " + "; ".join(sorted(juntados))
        for c in r["clf"]:
            cf_l.append(dict(c, temporada=tp))
            usados.add(c["clube"])
        for p in r["pub"]:
            pu_l.append(dict(p, temporada=tp))
            usados.add(p["clube"])
            nomes_fonte[p["clube"]]["rsssf"].add((p["nome_fonte"], ini))
        # D-75: só o artilheiro de duas fontes que se conferem (a soma dos gols com autor não basta)
        for jogador, clube_, n in ARTILHEIROS.get(tp, []):
            ar_l.append({"temporada": tp, "jogador": jogador, "clube": clube_, "gols": n,
                         "fonte": "RSSSF (a página do ano) e Wikipédia en (Liga de Elite, \"Top Goalscorers\")"})
        esp_tot = r["esperados"]
        conferida = bool(r["pub"]) and bool(esp_tot) and r["n_conf"] >= esp_tot
        co_l.append({"temporada": tp, "jogos": len(jogos), "jogos_esperados": esp_tot or "",
                     "tabelas_conferidas": 1 if conferida else 0,
                     "tabelas_divergentes": 1 if any(d.startswith("tabela,") for d in r["difs"]) else 0, "gols": gols_ed,
                     "gols_com_autor": autores_ed, "observacao": "; ".join(r["difs"][:3])})
    temporadas = {r["tp"] for r in res}
    for e in F.edicoes_ogol():
        if e["temporada"] not in temporadas or not e["jogos"]:
            continue
        tp = e["temporada"]
        for o in json.loads((DADOS / "ogol" / f"{e['id']}.json").read_text(encoding="utf-8")):
            for nm in (o["mandante"], o["visitante"]):
                if (tp, nm) in OGOL_CORRIGE:   # o nome trocado do ogol (2022) não vira nome do clube
                    continue
                c = F.clube(nm, tp)
                if c:
                    nomes_fonte[c]["ogol"].add((nm, int(tp[:4])))
    for r in res:   # os nomes da lista de campeões
        of = r["of"]
        if of["nome_lista"]:
            nomes_fonte[of["campeao"]]["rsssf"].add((re.sub(r"\s+", " ", of["nome_lista"]), int(r["tp"][:4])))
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
        "slug": "mac-1", "nome": "Campeonato Macaense", "nome_curto": "Macaense", "tipo": "liga", "nivel": 1,
        "pais": "MAC", "pais_nome": "Macau", "regiao": None, "confederacao": "AFC", "rotulo_painel": "Macaense",
        "menu_painel": "Macau · 1ª divisão", "do_painel": "do Campeonato Macaense", "o_painel": "o Campeonato Macaense",
        "observacao": "a 1ª divisão de Macau desde 1984/85, como a contagem de títulos da RSSSF (Campeonato da 1ª Divisão "
                      "do Futebol; Liga de Elite desde 2017); de 1984/85 a 1998/99 só o campeão; 2020 não oficial (a Macau "
                      "Cup, na covid-19); os campeões soltos de antes de 1984 não entram"},
        ensure_ascii=False, indent=1), encoding="utf-8")
    paises_usados = sorted({CLUBES[c][2] for c in usados})
    escrever("paises", ["codigo", "nome", "confederacao"],
             [{"codigo": p, "nome": PAISES[p][0], "confederacao": PAISES[p][1]} for p in paises_usados])
    escrever("clubes", ["clube", "regiao", "cidade", "pais", "nomes_fonte"], cl_l)
    escrever("edicoes", ["temporada", "ano_inicio", "ano_fim", "nome_oficial", "num_clubes", "pontos_vitoria", "formato", "campeao",
                         "vice", "co_campeao", "oficial", "fontes", "observacao"], ed_l)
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
        print(r["tp"], "|", r["fonte_jogos"], "| jogos", len(r["jogos"]), "esp", r["esperados"],
              "| conf", r["conf"], "| difs", len(r["difs"]), r["difs"][:4])
    json.dump([{"temporada": r["tp"], "difs": r["difs"], "obs": r["obs"], "conf": r["conf"],
                "fonte_jogos": r["fonte_jogos"], "formato": r["formato"]} for r in res],
              open(DADOS / "conferencia_detalhe.json", "w", encoding="utf-8"), ensure_ascii=False, indent=0)


if __name__ == "__main__":
    main()
