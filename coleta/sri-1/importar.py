"""Monta o pacote do Campeonato Cingalês (sri-1) em data/coleta/sri-1/pacote/.

- Edições: o escopo aprovado pelo Guilherme em 23/12/2026 (opção A, 35 edições): a lista de campeões inteira da RSSSF
  (srilankachamp.html), de 1985 a 2021/22 (campeoes.py). A Colombo Football League (1985 a 1988) conta como 1ª divisão.
  Fora: os anos não disputados (2019/20, 2020/21, 2022/23 a 2024/25), a I-League de 2025 (torneio de convite), a
  Champions League desde 2021/22 (2ª divisão), o Segment B (2ª divisão em 2005/06 e 2006/07), o Champions of Champions,
  as copas, as ligas regionais (a Colombo City League antes de 1985) e a Super League de 2026 (em andamento).
  - só o campeão (9): 1986, 1987, 1990, 1992 a 1995, 1997 e 1999/00 (sem página, ou a página só com o campeão);
  - o campeão e o vice: 1991;
  - só a tabela: 1985 (sem os gols) e 2011/12 (os jogos vêm do ogol);
  - tabela parcial e jogos parciais: 1996, 2000/01, 2001/02, 2002 e 2003 (explicacoes.MANUAL para as tabelas que a
    RSSSF só dá em parte);
  - tabela e todos os jogos: 2004/05, 2005/06 e 2006/07 (o Segment A), 2010/11, 2014/15, 2017/18, 2018/19 e 2021;
  - em fases (parte2.py): 1988, 1989, 1997/98, 1998/99, 2007, 2008, 2009, 2013, 2015 e 2016/17.
- Rótulos (decisão do Guilherme): o ano civil em 2002 (a "2002/03"), 2007, 2008, 2009 e 2021; nas outras, o da lista.
- Jogos: da RSSSF (com a data quando ela é certa); 2011/12 do ogol. O ogol confere 2010/11, 2017/18, 2018/19 e 2021; a
  Wikipédia (tabelas, matrizes e caixas de jogo) confere 2010/11, 2011/12, 2013, 2016/17 e 2021.
- Classificação: a tabela final da RSSSF, com o campeão em cima; nas edições em fases, parte2.py.
- Recado da revisão de 02/01/2027 (código comum): os resultados sem placar da RSSSF ("bt"/"lt" = vitória sem placar,
  "drw" = empate sem placar) entram como jogo sem gols, com resultado_especial vit_m/vit_v/emp, no fim da temporada (os
  ids não mudam; 2002, 2003 e 2005/06); o jogo dado sem o placar dado fica com o vencedor (wo_m/wo_v, SRI1-004); 2003
  Matara City rebaixado com a nota (D-319, SRI1-001); 1997 com o vice Renown (D-316, SRI1-002); os rebaixados fora da
  classificação entram sem posição (explicacoes.REBAIXADO_FORA: 1997 e 2001/02); os eliminados na mesma fase pela
  campanha toda (D-295, SRI1-003: parte2._ordem_eliminados); o artilheiro de 2016/17 sai (D-75: uma fonte só).

Uso: python coleta/sri-1/importar.py [temporada ...]   (ex.: 2003 2021)
"""
from __future__ import annotations

import csv
import json
import re
import sys
from collections import defaultdict
from datetime import date
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
import fontes as F  # noqa: E402
import ler_rsssf  # noqa: E402
import parte2  # noqa: E402
from campeoes import lista, wiki_lista  # noqa: E402
from clubes_sri import CLUBES, clube  # noqa: E402
from explicacoes import (ARTILHEIRO, ARTILHEIRO_FORA, CONSERTA_TEXTO, JOGO_CORRIGE, JOGO_FORA, MANUAL,  # noqa: E402
                         REBAIXADO, REBAIXADO_FORA, REPETIDOS, TABELA_RSSSF)
from explicacoes import NOME_CAIXA  # noqa: E402
from ler_rsssf import ARQUIVO, anos  # noqa: E402

RAIZ = AQUI.parent.parent
DADOS = RAIZ / "data" / "coleta" / "sri-1"
PACOTE = DADOS / "pacote"
ORDEM_FASE = {"Liga": 0}
# as temporadas sem página da RSSSF ou com a página só com o campeão (1999/00: "Champions: Ratnams; Second: unknown;
# Third: Jupiter")
SO_CAMPEAO = {"1986", "1987", "1990", "1992", "1993", "1994", "1995", "1997", "1999/00"}
# a matriz de resultados da Wikipédia sem o mando (2021: cada par uma vez, na linha do clube que vem antes na ordem
# alfabética; todos os jogos no Sugathadasa ou no Racecourse, em Colombo): a conferência é só pelo par e pelo placar
MATRIZ_SEM_MANDO = {"2021"}
# os jogos esperados quando a tabela não tem os jogos de todos (2002: 14 clubes em turno e returno; 2003: 15)
ESPERADOS = {"2002": 182, "2003": 210}
# pontos por vitória: 2 em 1985 (a tabela: 13 vitórias e 2 empates, 28 pontos); 3 nas outras
PV = {"1985": 2}
TEXTO_TEMPORADA = {
    "1985": "a Colombo Football League (a 1ª divisão de fato, como na RSSSF e na Wikipédia), 17 clubes em turno único; a "
            "RSSSF só dá a tabela final, sem os gols (2 pontos por vitória); o York SC vice é o de Colombo (clubes_sri.py)",
    "1986": "só o campeão (lista de campeões da RSSSF: \"Colombo League\"; a Wikipédia também)",
    "1987": "só o campeão (lista de campeões da RSSSF: \"Colombo League\"; a Wikipédia também)",
    "1990": "só o campeão (lista de campeões da RSSSF: \"Super League\"; a página de 1990/91 diz \"Renown SC (defending "
            "champions)\")",
    "1991": "a RSSSF (página \"1990/91\", \"Bristol League 1991\") só dá o campeão, o vice (Ratnams) e o 6º lugar do "
            "Renown (\"defending champions\")",
    "1992": "só o campeão (lista de campeões da RSSSF; a Wikipédia também)",
    "1993": "só o campeão (lista de campeões da RSSSF; a Wikipédia também)",
    "1994": "só o campeão (lista de campeões da RSSSF; a Wikipédia também)",
    "1995": "só o campeão (lista de campeões da RSSSF; a Wikipédia também)",
    "1996": "a Bristol League, Division 1: a RSSSF só tem o topo da tabela pouco antes do fim (\"Top of Table (just before "
            "end of season)\": o Police com 16 jogos, 12-2-2 e 38 pontos, \"qualified for semifinals\"; Saunders e Jupiter "
            "sem os números), 18 jogos de agosto (\"Known results [Aug 1996]\") e a nota \"[Saunders won the title]\"; as "
            "semifinais e a final não são conhecidas; na classificação, só o campeão",
    "1997": "o campeão pela lista de campeões da RSSSF (a Wikipédia também); a lista tem também a 1997/98 (Ratnams); a "
            "página da RSSSF de 1997 (srilanka97, que a lista não liga) dá o topo da tabela (Saunders 46, Ratnams 45, Renown "
            "42 e Police 42, com um jogo a fazer), as semifinais (Saunders 2-1 Police, Renown 1-0 Ratnams), a final de "
            "01/03 (\"Saunders SC bt Renown SC\") e os rebaixados (\"Relegated: Super Beach SC, Sunny Mount SC, Colpetty "
            "United SC, Pelicans SC\"); vice o Renown, o perdedor da final (decisão do Guilherme de 02/01/2027, D-316); "
            "os rebaixados entram sem posição; os jogos e o 3º e 4º (Police e Ratnams, sem a tabela final) não entram",
    "1999/00": "a RSSSF (página \"1999/2000\", \"Premier League\") só dá o campeão e o 3º (\"Champions: Ratnams; Second: "
               "unknown; Third: Jupiter\")",
    "2000/01": "22 clubes em turno único; a RSSSF dá a tabela final (\"Source for final table: AFC Media Guide\") e uns 50 "
               "jogos, a maioria sem a data certa; a liga de 2001/02 ficou com 16 clubes (os 14 primeiros e os dois "
               "promovidos, Victory e Premil): os 8 últimos estão na 2ª divisão de 2001/02 da RSSSF e ficam rebaixados",
    "2001/02": "a liga ficou com 14 clubes em turno único depois da exclusão do Wanathamulla Youth e da desistência do "
               "Premil; a RSSSF dá só parte da tabela final (os números completos só do Saunders) e uns 40 jogos; o "
               "Cooray e o Ratnam foram ao playoff do rebaixamento (o Ratnam ficou)",
    "2002": "a \"Premier League\" de 2002 (a página e a lista de campeões da RSSSF dizem \"2002/03\"; rótulo \"2002\", o ano "
            "civil, decisão do Guilherme de 23/12/2026), 14 clubes em turno e returno, de julho de 2002 a março de 2003; "
            "a RSSSF só dá o topo da tabela final (Negombo Youth 26 18 3 5 57; Police 51 pontos, \"(41?)\") e os números "
            "do Pettah United (26 2 12 12, 18 pontos), além de tabelas do meio do campeonato; o primeiro título de um "
            "clube de fora de Colombo; na classificação, só os dois primeiros",
    "2003": "o \"Dialog Premier League\" 2003 (a página da RSSSF se chama \"2003/04\"; a lista, \"2003\"), 15 clubes em turno "
            "e returno (o Pettah United desistiu antes do início, por falta de dinheiro), de junho a dezembro de 2003; a "
            "RSSSF lista as 28 rodadas, mas 69 jogos sem o placar (\"-\") e 2 só com o empate (\"drw\", que entram sem gols); alguns placares são "
            "deduzidos por ela (\"[inferred]\"), e entram com a nota; a tabela "
            "final só com a linha do campeão completa; do 10º ao 13º lugar a RSSSF não dá a ordem (Java Lane, Old Bens, "
            "Renown e Victory, nessa ordem na classificação); a RSSSF dá Matara e Hyline \"Relegated\": os dois ficam "
            "rebaixados; o Matara jogou a 1ª divisão de 2004/05 (a liga foi a 16 e o Pettah United desistiu), com a nota "
            "(D-319)",
    "2004/05": "o \"Kit Premier League\" 2004/05, 16 clubes em turno e returno (240 jogos); os 6 últimos foram para o "
               "Segment B de 2005/06",
    "2005/06": "só o Segment A (os 10 primeiros de 2004/05, turno e returno); o Segment B era a 2ª divisão; os 3 primeiros "
               "foram ao Champions of Champions (fora do escopo); os jogos só com o vencedor ou o empate, sem o "
               "placar (\"bt\", \"drw\", quase todos \"[inferred]\"), entram sem gols, no fim da temporada",
    "2006/07": "só o Segment A (9 clubes em turno e returno; o Navy desistiu e foi para o Segment B de 2007); os rebaixamentos "
               "não valeram (\"Relegations not effective due to extension first and second level\")",
    "2010/11": "12 clubes em turno e returno; a RSSSF dá a tabela final duas vezes, com os gols do New Young's e do Blue "
               "Star diferentes: fica a segunda, a do fim da página, que fecha com os jogos",
    "2011/12": "12 clubes em turno e returno; a RSSSF só dá a tabela final, e os 132 jogos vêm do ogol (edição \"2012\"; "
               "o Champions of Champions de março de 2012, na mesma edição do ogol, fica de fora); os 4 primeiros foram "
               "ao Champions of Champions",
    "2014/15": "21 clubes em turno único (o Ratnam desistiu antes do início, \"withdrew for financial reasons\"); alguns "
               "jogos não foram jogados (\"-\"); ninguém caiu (\"eventually no clubs were relegated\")",
    "2017/18": "18 clubes em turno único; artilheiro fora: só a lista do artigo da liga na Wikipédia dá o Job Michael "
               "(Renown), 19 gols, sem uma segunda fonte (D-75; procurado no Sunday Times, no Daily FT e no ThePapare)",
    "2018/19": "17 clubes em turno único (o Super Sun foi excluído e os jogos dele anulados); a Army e a Navy com os nomes "
               "novos (Defenders FC e Navy Sea Hawks); a reforma da liga deixou na 1ª divisão só os 8 primeiros, o Air "
               "Force (como Blue Eagles) e o New Young's: os outros cinco (Matara City, Solid, Java Lane, Pelicans e Saunders) "
               "ficam rebaixados, além do Crystal Palace e do Negombo Youth, que caíram na tabela",
    "2021": "a Super League de 2021 (a lista de campeões da RSSSF diz \"2021/22\"; rótulo \"2021\", o ano civil, decisão do "
            "Guilherme de 23/12/2026), a primeira edição da liga profissional: 10 clubes em turno único (pela covid), de "
            "abril de 2021 a janeiro de 2022 (as rodadas 8 e 9)",
}


def tabela(jogos: list[dict], pv: int) -> dict[str, dict]:
    t = defaultdict(lambda: {"jogos": 0, "vitorias": 0, "empates": 0, "derrotas": 0, "gols_pro": 0, "gols_contra": 0, "pontos": 0})
    for j in jogos:
        if j["fase"] != "Liga":
            continue
        if j["gm"] is None and j.get("esp") in ("vit_m", "vit_v", "emp"):   # resultado sem placar: conta sem gols
            lado = {"vit_m": 1, "vit_v": -1, "emp": 0}[j["esp"]]
            for c, res in ((j["mandante"], lado), (j["visitante"], -lado)):
                x = t[c]
                x["jogos"] += 1
                x["vitorias" if res > 0 else "derrotas" if res < 0 else "empates"] += 1
                x["pontos"] += pv if res > 0 else 1 if res == 0 else 0
            continue
        if j["gm"] is None:
            continue
        for c, gp, gc in ((j["mandante"], j["gm"], j["gv"]), (j["visitante"], j["gv"], j["gm"])):
            x = t[c]
            x["jogos"] += 1
            x["gols_pro"] += gp
            x["gols_contra"] += gc
            x["vitorias" if gp > gc else "derrotas" if gp < gc else "empates"] += 1
            x["pontos"] += pv if gp > gc else 1 if gp == gc else 0
    return t


def pub_numeros(x: dict) -> dict:
    return {"jogos": x["jogos"], "vitorias": x["v"], "empates": x["e"], "derrotas": x["d"], "gols_pro": x["gp"],
            "gols_contra": x["gc"]}


def casar(a: list[dict], b: list[dict], virado: bool = False, unico: bool = False) -> dict[int, dict]:
    """id(jogo de a) -> o jogo de b do mesmo par (com virado, o par invertido) com a data mais perto (até 40 dias; com
    unico, o par basta: turno único); cada jogo de b casa uma vez só."""
    por_par = defaultdict(list)
    for x in b:
        por_par[(x["visitante"], x["mandante"]) if virado else (x["mandante"], x["visitante"])].append(x)
    dist = lambda j, x: abs((date.fromisoformat(j["data"]) - date.fromisoformat(x["data"])).days) if j["data"] and x["data"] else 999
    pares = sorted(((dist(j, x), k, i, j, x) for k, j in enumerate(a) for i, x in enumerate(por_par.get((j["mandante"], j["visitante"]), []))),
                   key=lambda t: t[:3])
    saida, usados = {}, set()
    for d, _, _, j, x in pares:
        if id(j) not in saida and id(x) not in usados and (d <= 40 or d == 999 or unico):
            saida[id(j)] = x
            usados.add(id(x))
    return saida


def conferir_ogol(r: dict, liga: list[dict], og: list[dict]) -> None:
    """Placar e data RSSSF x ogol; o jogo que o ogol dá com o mando trocado conta à parte. O ogol dá a hora."""
    unico = r["tp"] in ("2014/15", "2017/18", "2018/19", "2021")
    idx = casar(liga, og, unico=unico)
    resto = [x for x in og if id(x) not in {id(y) for y in idx.values()}]
    sem = [j for j in liga if id(j) not in idx]
    vir = casar(sem, resto, virado=True, unico=unico)
    ok = dif = datas = trocado = 0
    for j in liga:
        x = idx.get(id(j))
        if x is None and id(j) in vir:
            x = vir[id(j)]
            trocado += 1
            if (x["gv"], x["gm"]) != (j["gm"], j["gv"]) and not j["awd"]:
                r["difs"].append(f"{j['data']} {j['mandante']} {j['gm']}-{j['gv']} {j['visitante']} (ogol, com o mando "
                                 f"trocado: {x['mandante']} {x['gm']}-{x['gv']} {x['visitante']})")
            j["obs"].append(f"o ogol dá o mando trocado ({x['mandante']} {x['gm']}-{x['gv']} {x['visitante']}, {x['data']})")
            j["hora"] = j.get("hora") or x.get("hora")
            continue
        if x is None or j["awd"]:
            continue
        if (x["gm"], x["gv"]) == (j["gm"], j["gv"]):
            ok += 1
        else:
            dif += 1
            r["difs"].append(f"{j['data']} {j['mandante']} {j['gm']}-{j['gv']} {j['visitante']} (ogol {x['gm']}-{x['gv']})")
            j["obs"].append(f"o ogol dá {x['gm']}-{x['gv']}")
        if x["data"] != j["data"]:
            datas += 1   # a diferença vai explicada em TABELA_RSSSF (o ogol grava a data da rodada programada)
        j["hora"] = j.get("hora") or x.get("hora")
    r["conf"]["ogol"] = {"iguais": ok, "diferentes": dif, "mando_trocado": trocado, "datas_diferentes": datas,
                         "sem_par": len(liga) - len(idx) - len(vir), "jogos_ogol": len(og)}


def conferir_wiki_jogos(r: dict, liga: list[dict]) -> None:
    """Placares x a matriz de resultados e x as caixas de jogo da Wikipédia (o mandante na linha da matriz)."""
    sem_mando = r["tp"] in MATRIZ_SEM_MANDO
    for nome, wj in (("matriz da Wikipédia", [{"mandante": a, "visitante": b, "gm": x, "gv": y, "data": None}
                                              for a, b, x, y in F.wiki.resultados(r["tp"])]),
                     ("caixas da Wikipédia", F.wiki.caixas(r["tp"]))):
        if not wj:
            continue
        livres = defaultdict(list)
        for j in liga:
            livres[(j["mandante"], j["visitante"])].append(j)
        ok = dif = virado = sem = datas = 0
        for w in wj:
            js = livres.get((w["mandante"], w["visitante"]), [])
            par = next((j for j in js if (j["gm"], j["gv"]) == (w["gm"], w["gv"])), None)
            if par is not None:
                ok += 1
                js.remove(par)
                if w["data"] and par["data"] and w["data"] != par["data"]:
                    datas += 1
                    r["difs"].append(f"{nome}: {w['mandante']} x {w['visitante']} em {w['data']} (RSSSF {par['data']})")
                continue
            inv = livres.get((w["visitante"], w["mandante"]), [])
            par = next((j for j in inv if (j["gm"], j["gv"]) == (w["gv"], w["gm"])), None)
            if par is not None and sem_mando and nome.startswith("matriz"):
                ok += 1
                inv.remove(par)
                continue
            if par is not None:
                virado += 1
                inv.remove(par)
                r["difs"].append(f"{nome}: {w['mandante']} {w['gm']}-{w['gv']} {w['visitante']} com o mando trocado (RSSSF "
                                 f"{par['mandante']} {par['gm']}-{par['gv']} {par['visitante']})")
                continue
            if js:
                dif += 1
                r["difs"].append(f"{nome}: {w['mandante']} {w['gm']}-{w['gv']} {w['visitante']}; RSSSF "
                                 + ", ".join(f"{j['gm']}-{j['gv']}" for j in js))
            else:
                sem += 1
                r["difs"].append(f"{nome}: {w['mandante']} {w['gm']}-{w['gv']} {w['visitante']} sem o jogo na RSSSF")
        r["conf"][nome] = {"iguais": ok, "diferentes": dif, "mando_trocado": virado, "sem_par": sem, "datas_diferentes": datas}


def conferir_wiki_tabela(r: dict, tab: list[dict], fase: str = "") -> None:
    wt = {x["clube"]: x for x in F.wiki.tabela(r["tp"], {x["clube"] for x in tab})} if tab else {}
    if not wt:
        return
    ok = 0
    for x in tab:
        w = wt.get(x["clube"])
        if not w or w["v"] is None or x["v"] is None:
            continue
        a = (x["jogos"], x["v"], x["e"], x["d"], x["gp"], x["gc"])
        b = (w["jogos"], w["v"], w["e"], w["d"], w["gp"], w["gc"])
        if a != b:
            r["difs"].append(f"tabela RSSSF x Wikipédia{', ' + fase if fase else ''}, {x['clube']}: {a} x {b}")
        else:
            ok += 1
    r["conf"]["Wikipédia"] = r["conf"].get("Wikipédia", 0) + ok


def conferir_wiki_fases(r: dict, tabelas: dict) -> None:
    for fase, grupos in tabelas.items():
        for g, t in grupos.items():
            if all(x["v"] is not None for x in t):
                conferir_wiki_tabela(r, t, f"{fase} {g}".strip())


_M = r"(jan|feb|mar|apr|may|jun|jul|aug|sep|oct|nov|dec)[a-z]*\.?"
_DIA_INCERTO = re.compile(rf"^{_M}\s+(\d{{1,2}})\s*\?$", re.I)
_INTERVALO = re.compile(rf"^{_M}\s+(\d{{1,2}})\s*(?:,|-)\s*(?:{_M}\s+)?(\d{{1,2}})\s*(\?)?$", re.I)
_ABD = re.compile(r'^jogo fora dos jogos \(abandonado\): (.+?) "abd" (.+?) \((\d{4}-\d\d-\d\d)\)')


def _iso(tp: str, mes: str, dia: int) -> str | None:
    m = ler_rsssf.MESES[mes.lower()[:3]]
    try:
        return date(ler_rsssf._ano(tp, m), m, dia).isoformat()
    except ValueError:
        return None


def regras_comuns(tp: str, jogos: list[dict], r: dict) -> None:
    """As regras comuns de 30/12/2026, nos jogos já em ordem (os ids não mudam: a data nova não reordena).
    - D-246: o dia marcado com "?" na página ("[Jul 14?]", "[Jan 7?; inferred]") fica, com "data incerta (a página:
      14/07?)"; sem data se o clube jogaria duas vezes no mesmo dia. A data do ogol não serve de outra fonte: o ogol grava
      a data da rodada programada (conferir_ogol).
    - D-228: o jogo da rodada de vários dias ("[Aug 16,17]", "[Aug 8-11]", "[Nov 29-Dec 27]") fica sem data, com "data
      entre 16 e 17/08 (a página dá só o intervalo)" (no lugar do "sem a data: a RSSSF dá ..."). Nenhuma fonte
      independente dá o dia desses jogos (o ogol começa em 2010/11).
    - D-259: o jogo abandonado e completado depois do minuto em que parou ("[remaining 55']", "[remaining time]") é um jogo
      só, com o placar final, a data do início (a do "abd") e "suspenso em ... e completado em ..."; o "abd" sai das notas
      da edição. O abandonado e jogado de novo ("[replay]") fica como está."""
    def tira(j, txt):
        j["obs"] = [o for o in j["obs"] if o != f"sem a data: a RSSSF dá \"{txt}\""]

    n246 = n228 = 0
    for j in jogos:
        txt = j.get("data_txt") or ""
        if j["data"] or not txt or j["fonte"] != "RSSSF":
            continue
        d0 = txt.split(";")[0].strip()
        if (m := _DIA_INCERTO.match(d0)) and (iso := _iso(tp, m.group(1), int(m.group(2)))):
            j["incerto"] = iso
        elif (m := _INTERVALO.match(d0)) and (a := _iso(tp, m.group(1), int(m.group(2)))) and                 (b := _iso(tp, m.group(3) or m.group(1), int(m.group(4)))):
            assert b > a, (tp, txt)
            dias = (f"{int(a[8:])} e {int(b[8:])}/{b[5:7]}" if a[5:7] == b[5:7] else f"{a[8:]}/{a[5:7]} e {b[8:]}/{b[5:7]}")
            tira(j, txt)
            j["obs"].append(f"data entre {dias} (a página dá só o intervalo)")
            if txt != d0 or m.group(5):
                j["obs"].append(f"a página: \"{txt}\"")
            n228 += 1
    dia = defaultdict(int)
    for j in jogos:
        if j["data"]:
            for c in (j["mandante"], j["visitante"]):
                dia[(c, j["data"])] += 1
    for j in jogos:
        if j.get("incerto"):
            for c in (j["mandante"], j["visitante"]):
                dia[(c, j["incerto"])] += 1
    for j in jogos:
        d = j.pop("incerto", None)
        if not d:
            continue
        txt = j["data_txt"]
        d0 = txt.split(";")[0].strip()
        tira(j, txt)
        if any(dia[(c, d)] > 1 for c in (j["mandante"], j["visitante"])):
            j["obs"].append(f"sem data: o dia incerto da página ({d[8:]}/{d[5:7]}?) daria dois jogos no mesmo dia")
        else:
            j["data"] = d
            j["obs"].append(f"data incerta (a página: {d[8:]}/{d[5:7]}?)")
        if txt != d0:
            j["obs"].append(f"a página: \"{txt}\"")
        n246 += 1
    n259 = 0
    abd = {}
    for k, o in enumerate(r["obs"]):
        if (m := _ABD.match(o)):
            abd.setdefault((m.group(1), m.group(2)), []).append((m.group(3), k))
    tirar = set()
    for j in jogos:
        if j["fonte"] != "RSSSF" or not any(re.match(r'^RSSSF: "remaining\b', o) for o in j["obs"]):
            continue
        cand = [x for x in abd.get((j["mandante"], j["visitante"]), []) if j["data"] and x[0] < j["data"] and x[1] not in tirar]
        if not cand:
            continue
        ini, k = max(cand)
        tirar.add(k)
        fim = j["data"]
        j["data"] = ini
        j["obs"].append(f"suspenso em {ini[8:]}/{ini[5:7]}/{ini[:4]} e completado em {fim[8:]}/{fim[5:7]}/{fim[:4]}")
        n259 += 1
    if tirar:
        r["obs"] = [o for k, o in enumerate(r["obs"]) if k not in tirar]
    if n246:
        r["obs"].append(f"{n246} jogo(s) com o dia marcado como incerto na RSSSF (\"?\"): fica o dia, com a nota (D-246)")
    if n228:
        r["obs"].append(f"{n228} jogo(s) da rodada de vários dias da RSSSF ficam sem data, com o intervalo na observação "
                        "(a página não dá o dia do jogo; D-228)")
    if n259:
        r["obs"].append(f"{n259} jogo(s) suspensos e completados depois do minuto em que pararam: um jogo só, com a data do "
                        "início (D-259)")


def notas(r: dict, p: dict | None = None) -> None:
    tp = r["tp"]
    if tp in TABELA_RSSSF and TABELA_RSSSF[tp] not in r["obs"]:
        r["obs"].append(TABELA_RSSSF[tp])
    contagem = defaultdict(int)
    for x in F.rsssf_sem_placar(tp, p):
        if F.anulado(tp, x["mandante"], x["visitante"]):
            continue
        if x["tipo"] in SEM_PLACAR_JOGO and tp not in parte2.FASES:   # entram como jogo (sem_placar_jogos)
            continue
        if x["tipo"] in ("-", "ppd") and not x["obs"]:   # os sem placar e os adiados: só a conta
            contagem[x["tipo"]] += 1
            continue
        tipo = {"-": "sem placar", "bt": "vitória do mandante sem o placar", "lt": "vitória do visitante sem o placar",
                "drw": "empate sem o placar", "ppd": "adiado", "abd": "abandonado", "n/p": "não jogado",
                "w/o": "W.O.", "awd": "dado"}.get(x["tipo"], x["tipo"])
        r["obs"].append(f"jogo fora dos jogos ({tipo}): {x['mandante']} \"{x['tipo']}\" {x['visitante']}"
                        + (f" ({x['data']})" if x["data"] else f" ({x['data_txt']})" if x["data_txt"] else "")
                        + (f" [{x['obs'].strip('[] ')}]" if x["obs"] else ""))
    if contagem["-"]:
        r["obs"].append(f"{contagem['-']} jogo(s) da lista da RSSSF sem o placar (\"-\": não jogados ou com o resultado não "
                        "conhecido) ficam fora dos jogos")
    if contagem["ppd"]:
        r["obs"].append(f"{contagem['ppd']} jogo(s) adiados (\"ppd\") na lista da RSSSF; os que foram jogados depois "
                        "aparecem mais adiante")
    for (t, m, v, pl), motivo in JOGO_FORA.items():
        if t == tp and not motivo.startswith("ver "):
            r["obs"].append(f"{m} {pl} {v}, fora dos jogos: {motivo}")
    for (t, c), motivo in F.ANULADOS.items():
        if t == tp and motivo not in r["obs"]:
            r["obs"].append(motivo)
    rep = REPETIDOS.get(tp)
    if rep and rep[1] not in r["obs"]:
        r["obs"].append(rep[1])


SEM_PLACAR_JOGO = {"bt": "vit_m", "lt": "vit_v", "drw": "emp"}


def sem_placar_jogos(tp: str, p: dict) -> list[dict]:
    """Código comum (a), 02/01/2027 (RC5-084): "A bt B"/"A lt B" (a página diz só quem venceu) e "A drw B" (só que foi
    empate) entram como jogo sem gols, com resultado_especial vit_m/vit_v/emp; contam na tabela. Ficam no fim da
    temporada ("novo"), para os ids dos outros não mudarem."""
    saida = []
    for x in F.rsssf_sem_placar(tp, p):
        if x["tipo"] not in SEM_PLACAR_JOGO or F.anulado(tp, x["mandante"], x["visitante"]):
            continue
        j = F._novo(x["mandante"], x["visitante"], None, None, x["data"], "RSSSF", ARQUIVO[tp][:-5],
                    rodada=x.get("rodada"), grupo=x.get("grupo") or "", data_txt=x.get("data_txt") or "",
                    esp=SEM_PLACAR_JOGO[x["tipo"]], novo=True)
        venc = x["mandante"] if x["tipo"] == "bt" else x["visitante"]
        j["obs"].append(f"vitória do {venc} sem placar conhecido (RSSSF: \"{x['linha'].strip()}\")" if x["tipo"] != "drw"
                        else f"empate sem placar conhecido (RSSSF: \"{x['linha'].strip()}\")")
        if x.get("obs"):
            j["obs"].append(f"RSSSF: \"{x['obs'].strip('[] ')}\"")
        if j["data_txt"] and not j["data"]:
            j["obs"].append(f"sem a data: a RSSSF dá \"{j['data_txt']}\"")
        saida.append(j)
    return saida


def corrigir(r: dict, liga: list[dict]) -> None:
    """As correções com prova (explicacoes.JOGO_CORRIGE): chave (temporada, mandante, visitante, "gm-gv")."""
    for j in liga:
        c = JOGO_CORRIGE.get((r["tp"], j["mandante"], j["visitante"], f"{j['gm']}-{j['gv']}"))
        if c:
            muda = {k: v for k, v in c.items() if k in ("gm", "gv", "data", "mandante", "visitante", "pm", "pv", "awd",
                                                        "campo")}
            j.update(muda)
            j["obs"].append(("corrigido: " if muda else "") + c["motivo"])
            r["obs"].append(f"{j['mandante']} x {j['visitante']}: " + ("corrigido: " if muda else "") + c["motivo"])


def autores(j: dict) -> tuple[list[dict], str]:
    """Os autores da linha de baixo do jogo; sem fechar com o placar (ou com autor desconhecido), ficam em gols_texto."""
    if j["gm"] is None:
        return [], re.sub(r"\s+", " ", j["autores"].strip("[] "))
    a = ler_rsssf.autores(j["autores"], j["gm"], j["gv"])
    if not a:
        return [], re.sub(r"\s+", " ", j["autores"].strip("[] "))
    lados = (j["mandante"], j["visitante"])
    return [{"clube": lados[i], "jogador": nome, "minuto": mi, "acrescimo": None, "tipo": tipo, "fonte": "RSSSF"}
            for i, lado in enumerate(a) for nome, mi, tipo in lado], ""


def autores_caixas(r: dict, liga: list[dict]) -> None:
    """Os autores das caixas de jogo da Wikipédia (2021): só quando o par e o placar são os mesmos (com o mando trocado,
    os lados trocados) e a caixa tem o autor de todos os gols."""
    n = 0
    for w in F.wiki.caixas(r["tp"]):
        for j in liga:
            if j["gols"] or j["gm"] is None:
                continue
            direto = (j["mandante"], j["visitante"], j["gm"], j["gv"]) == (w["mandante"], w["visitante"], w["gm"], w["gv"])
            virado = (j["mandante"], j["visitante"], j["gm"], j["gv"]) == (w["visitante"], w["mandante"], w["gv"], w["gm"])
            if not (direto or virado):
                continue
            a, b = w["gols"] if direto else w["gols"][::-1]
            if a is None or b is None or (len(a), len(b)) != (j["gm"], j["gv"]):
                break
            j["gols"] = [{"clube": c, "jogador": NOME_CAIXA.get((r["tp"], c, nome), nome), "minuto": mi, "acrescimo": ac,
                          "tipo": tipo, "fonte": "Wikipédia (caixa de jogo)"} for c, lado in ((j["mandante"], a), (j["visitante"], b))
                         for nome, mi, ac, tipo in lado]
            j["gols_texto"] = ""
            n += 1
            break
    if n:
        r["conf"]["autores das caixas da Wikipédia"] = n


def _manual(tp: str) -> list[dict]:
    return [dict(x, clube=F._c(x["nome"], tp)) for x in MANUAL[tp]]


def edicao(of: dict) -> dict:
    tp = of["temporada"]
    r = {"of": of, "tp": tp, "jogos": [], "clf": [], "pub": [], "fases": [("Liga", "liga", "pontos_corridos", "")],
         "difs": [], "obs": [], "conf": {}, "fonte_jogos": "nenhuma", "fonte_tabela": "RSSSF", "pv": PV.get(tp, 3),
         "esperados": None, "formato": "", "n": 0, "art": []}
    if of["rotulo_lista"] != tp:
        r["obs"].append(f"rótulo da lista de campeões da RSSSF: \"{of['rotulo_lista']}\"")
    if tp in TEXTO_TEMPORADA:
        r["obs"].append(TEXTO_TEMPORADA[tp])
    if tp in SO_CAMPEAO or tp == "1991":
        r["formato"] = "pontos corridos (sem a tabela: só o campeão" + (" e o vice)" if tp == "1991" else ")")
        r["fonte_tabela"] = ""
        r["pv"] = None
        r["fases"] = []
        if tp == "1997":   # D-316: o vice pela final; a classificação só com os dois finalistas (e os rebaixados, no main)
            r["formato"] = "pontos corridos e playoff (sem a tabela: só o campeão, o vice e os rebaixados)"
            fonte = "RSSSF (srilanka97: \"Final [Mar 1] Saunders SC bt Renown SC\")"
            r["clf"] = [{"posicao": 1, "clube": of["campeao"], "situacao": "campeao", "fonte": fonte,
                         "observacao": "ganhou a final do playoff"},
                        {"posicao": 2, "clube": of["vice"], "situacao": "", "fonte": fonte,
                         "observacao": "perdeu a final do playoff (vice pela decisão do Guilherme de 02/01/2027, D-316)"}]
        return r
    fid = ARQUIVO[tp][:-5]
    p = ler_rsssf.pagina(tp)
    notas(r, p)
    if tp in MANUAL:
        tab = _manual(tp)
    else:
        tab = F.rsssf_tabela(tp, p)
    r["n"] = len(tab) if tp not in ("1996", "2002") else 0
    if tp == "2011/12":
        liga = [x for x in F.ogol(tp, {x["clube"] for x in tab}, None) if x["data"] < "2012-03-01"]
        for j in liga:
            j["obs"].append("jogo do ogol (a RSSSF só tem a tabela)")
        r["fonte_jogos"] = "ogol"
    else:
        liga = F.rsssf_jogos(tp, p)
        if liga:
            r["fonte_jogos"] = "RSSSF"
    corrigir(r, liga)
    completa = bool(tab) and all(x["jogos"] is not None and x["v"] is not None for x in tab) and tp not in MANUAL
    if bool(tab) and all(x.get("jogos") is not None for x in tab) and tp not in ("1996", "2002"):
        r["esperados"] = sum(x["jogos"] for x in tab) // 2
    r["esperados"] = ESPERADOS.get(tp, r["esperados"])
    # ogol
    datas = sorted(j["data"] for j in liga if j["data"])
    if tp != "2011/12":
        og = F.ogol(tp, {j["mandante"] for j in liga} | {j["visitante"] for j in liga}, (datas[0], datas[-1]) if datas else None)
        if og and liga:
            conferir_ogol(r, liga, og)
    novos = sem_placar_jogos(tp, p) if tp != "2011/12" else []
    liga += novos
    # tabela calculada x RSSSF (só com todos os jogos)
    com_placar = [j for j in liga if j["gm"] is not None or j.get("esp")]
    if completa and liga and len(com_placar) == r["esperados"]:
        calc = tabela(liga, r["pv"])
        sem_gols = {c for j in novos for c in (j["mandante"], j["visitante"])}   # os gols desses não fecham
        if novos:
            r["obs"].append(f"com os {len(novos)} jogos sem placar (\"bt\"/\"drw\") a tabela da RSSSF fecha em jogos, "
                            "vitórias, empates e derrotas; os gols dos clubes desses jogos não (o placar não é conhecido)")
        for x in tab:
            pub = pub_numeros(x)
            cc = calc.get(x["clube"], {})
            if any(cc.get(k) != v for k, v in pub.items() if v is not None and
                   not (x["clube"] in sem_gols and k in ("gols_pro", "gols_contra"))):
                r["difs"].append(f"tabela, {x['clube']}: RSSSF {pub}, jogos { {k: cc.get(k) for k in pub} }")
    elif r["esperados"] and len(liga) < r["esperados"]:
        r["difs"].append(f"{len(liga)} jogos para {r['esperados']} esperados")
    if tp not in MANUAL:
        conferir_wiki_tabela(r, tab)
    conferir_wiki_jogos(r, [j for j in liga if not j.get("novo")])
    for j in liga:
        if j["autores"]:
            j["gols"], j["gols_texto"] = autores(j)
    autores_caixas(r, liga)
    r["jogos"] = liga
    r["clf"], r["pub"] = classificacao(tp, of, tab, r, fid)
    r["formato"] = formato(tp, r)
    return r


def classificacao(tp: str, of: dict, tab: list, r: dict, fid: str) -> tuple[list, list]:
    camp = of["campeao"]
    pub = [{"fase": "Liga", "grupo": "", "posicao": x["pos"], "nome_fonte": x["nome"], "clube": x["clube"],
            "jogos": x["jogos"], "vitorias": x["v"], "empates": x["e"], "derrotas": x["d"], "gols_pro": x["gp"],
            "gols_contra": x["gc"], "pontos": x["pontos"],
            "fonte": f"RSSSF ({fid}: {x.get('titulo') or 'tabela'}" + (", só parte dos números" if tp in MANUAL else "") + ")"}
           for x in tab]
    if tp == "1996":
        return [{"posicao": 1, "clube": camp, "situacao": "campeao", "fonte": "RSSSF (srilanka96: \"[Saunders won the title]\")",
                 "observacao": "a RSSSF não dá a classificação final"}], pub
    linhas = [x for x in tab if not x.get("so_pub")]
    ordem = sorted(linhas, key=lambda x: (x["pos"] is None, x["clube"] != camp))
    clf = []
    for i, x in enumerate(ordem, 1):
        ajuste = ""
        if x.get("v") is not None and x["pontos"] is not None and x["pontos"] != r["pv"] * x["v"] + x["e"]:
            ajuste = x["pontos"] - (r["pv"] * x["v"] + x["e"])
            r["obs"].append(f"{x['clube']}: {ajuste:+d} ponto(s) na tabela da RSSSF")
        caiu = (re.search(r"(?i)relegat|segment b", x.get("obs") or "")
                and not re.search(r"(?i)playoff", x.get("obs") or "")) \
            or x.get("nota") == "rebaixado" or "caiu" in x.get("nota", "")
        reb = REBAIXADO.get((tp, x["clube"]))   # a marca com a prova (explicacoes.REBAIXADO)
        if reb:
            caiu = reb[0]
        sit = "campeao" if x["clube"] == camp else "rebaixado" if caiu else ""
        clf.append({"posicao": i, "clube": x["clube"], "jogos": x["jogos"], "vitorias": x["v"], "empates": x["e"],
                    "derrotas": x["d"], "gols_pro": x["gp"], "gols_contra": x["gc"], "pontos": x["pontos"],
                    "ajuste_pontos": ajuste, "situacao": sit,
                    "fonte": "RSSSF" + (" (só parte dos números)" if tp in MANUAL else ""),
                    "observacao": reb[1] if reb else "" if x.get("nota") == "rebaixado" else x.get("nota", "")})
    assert clf[0]["clube"] == camp, (tp, clf[0]["clube"], camp)
    return clf, pub


def formato(tp: str, r: dict) -> str:
    if tp == "1996":
        return "pontos corridos e semifinais (só o topo da tabela e 18 jogos)"
    if tp == "2002":
        return "pontos corridos, 14 clubes, turno e returno (só o topo da tabela e parte dos jogos)"
    jg = r["clf"][0]["jogos"] if r["clf"] else None
    turnos = "turno único" if jg == r["n"] - 1 else "turno e returno" if jg == 2 * (r["n"] - 1) else ""
    s = f"pontos corridos, {r['n']} clubes" + (f", {turnos}" if turnos else "")
    if not r["jogos"]:
        return s + " (só a tabela)"
    if r["esperados"] and len(r["jogos"]) < r["esperados"]:
        s += " (jogos incompletos)"
    if tp in MANUAL:
        s += " (tabela final parcial)"
    return s


def escrever(nome: str, campos: list[str], linhas: list[dict]) -> None:
    with (PACOTE / f"{nome}.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=campos, extrasaction="ignore", lineterminator="\n")
        w.writeheader()
        for l in linhas:
            w.writerow({k: ("" if l.get(k) is None else l.get(k)) for k in campos})


def nome_oficial(tp: str) -> str:
    ini = anos(tp)[0]
    if ini <= 1988:
        return f"Colombo Football League {tp}"
    if ini <= 1998:
        return f"Bristol League {tp}"
    if ini <= 2008:
        return f"Premier League {tp}"
    if ini <= 2018:
        return f"Champions League {tp}"
    return f"Super League {tp}"


WIKI = wiki_lista()


def main() -> None:
    sys.stdout.reconfigure(encoding="utf-8")
    PACOTE.mkdir(parents=True, exist_ok=True)
    so = set(sys.argv[1:])
    oficiais = lista()
    res = [edicao(o) if o["temporada"] not in parte2.FASES else parte2.edicao(o, sys.modules[__name__])
           for o in oficiais if not so or o["temporada"] in so]
    for r in res:
        r["obs"] += [f"correção na página da RSSSF: {motivo}" for (t, _), (_, _, motivo) in CONSERTA_TEXTO.items()
                     if t == r["tp"]]
        if r["tp"] in ARTILHEIRO_FORA:   # D-75: uma fonte só (as fontes na observação da edição)
            r["obs"].append(ARTILHEIRO_FORA[r["tp"]])
        w = WIKI.get(r["tp"])
        if w and clube(w[0], r["tp"]) != r["of"]["campeao"]:
            r["difs"].append(f"campeão RSSSF x Wikipédia: {r['of']['campeao']} x {w[0]}")
        vice = r["clf"][1]["clube"] if len(r["clf"]) >= 2 else r["of"]["vice"]
        if w and w[1] and vice and clube(w[1], r["tp"]) != vice:
            r["difs"].append(f"vice RSSSF x Wikipédia: {vice} x {w[1]}")
    ed_l, fa_l, pa_l, go_l, cf_l, pu_l, ar_l, co_l = [], [], [], [], [], [], [], []
    usados = set()
    for r in res:
        of, tp = r["of"], r["tp"]
        ini, fim = anos(tp)
        usados.add(of["campeao"])
        vice = r["clf"][1]["clube"] if len(r["clf"]) >= 2 else (of["vice"] or "")
        if vice:
            usados.add(vice)
        ordem_fase = r.get("ordem_fase") or ORDEM_FASE
        # pela fase, pela rodada e pela data (as páginas listam rodadas fora de ordem: 2006/07 começa pela 7ª)
        jogos = sorted(r["jogos"], key=lambda j: (bool(j.get("novo")), ordem_fase[j["fase"]], j.get("rodada") or 0,
                                                  j["data"] or "9999"))   # os novos (sem placar) no fim: ids iguais
        regras_comuns(tp, jogos, r)   # depois da ordem: os ids não mudam
        fontes_ed = "lista de campeões (RSSSF)"
        if r["pub"]:
            fontes_ed += "; tabela: RSSSF"
        if r["jogos"]:
            fontes_ed += f"; jogos: {r['fonte_jogos']}"
        ed_l.append({"temporada": tp, "ano_inicio": ini, "ano_fim": fim, "nome_oficial": nome_oficial(tp),
                     "num_clubes": r["n"] or "", "pontos_vitoria": r["pv"] if (r["jogos"] or r["n"]) else "",
                     "formato": r["formato"], "campeao": of["campeao"], "vice": vice, "co_campeao": "",
                     "fontes": fontes_ed, "observacao": "; ".join(r["obs"])})
        for o, (f, tipo, serie, ng) in enumerate(r["fases"], 1):
            fa_l.append({"temporada": tp, "ordem": o, "fase": f, "tipo": tipo, "num_grupos": ng, "formato_serie": serie,
                         "criterio": "pontos, saldo de gols, gols pró" if tipo != "mata_mata" else
                         "placar; empate: prorrogação e pênaltis"})
        gols_ed = autores_ed = 0
        for k, j in enumerate(jogos, 1):
            pid = f"{tp.replace('/', '')}-{k:04d}"
            obs = list(j["obs"])
            esp = j.get("esp") or ""
            if j.get("awd") and j["gm"] is None and j.get("vencedor_clube"):   # dado sem o placar dado (SRI1-004)
                esp = "wo_m" if j["vencedor_clube"] == j["mandante"] else "wo_v"
            elif j.get("awd"):
                esp = "awd"
                if j.get("campo") and j["gm"] is not None:
                    obs.append(f"decidido fora de campo: placar dado; {j['campo'][0]}-{j['campo'][1]} em campo")
            pa_l.append({"id": pid, "temporada": tp, "fase": j["fase"], "grupo": j["grupo"], "rodada": j["rodada"], "data": j["data"],
                         "hora": j.get("hora"), "mandante": j["mandante"], "visitante": j["visitante"], "gols_mandante": j["gm"],
                         "gols_visitante": j["gv"], "penaltis_mandante": j["pm"], "penaltis_visitante": j["pv"],
                         "resultado_especial": esp, "estadio": None, "cidade": "", "publico": j.get("publico"),
                         "fonte": j["fonte"], "fonte_id": j["fonte_id"], "gols_texto": j.get("gols_texto", ""),
                         "observacao": "; ".join(obs)})
            usados |= {j["mandante"], j["visitante"]}
            gols_ed += (j["gm"] or 0) + (j["gv"] or 0)
            for g in j["gols"]:
                go_l.append(dict(g, partida_id=pid))
                autores_ed += 1
        for c, nota in REBAIXADO_FORA.get(tp, []):   # código comum (e): sem posição e sem números, com a marca
            assert c not in {x["clube"] for x in r["clf"]}, (tp, c)
            r["clf"].append({"posicao": None, "clube": c, "situacao": "rebaixado",
                             "fonte": "RSSSF (rebaixado fora da classificação parcial)", "observacao": nota})
        for c in r["clf"]:
            cf_l.append(dict(c, temporada=tp))
            usados.add(c["clube"])
        for p in r["pub"]:
            pu_l.append(dict(p, temporada=tp))
            usados.add(p["clube"])
        for a in ARTILHEIRO.get(tp, []):
            ar_l.append(dict(a, temporada=tp))
            if a.get("clube"):
                usados.add(a["clube"])
        conferida = bool(r["pub"]) and bool(r["esperados"]) and \
            len([j for j in jogos if j["gm"] is not None or j.get("esp")]) >= (r["esperados"] or 0)
        co_l.append({"temporada": tp, "jogos": len(jogos), "jogos_esperados": r["esperados"] or "",
                     "tabelas_conferidas": 1 if conferida else 0,
                     "tabelas_divergentes": 1 if any(d.startswith("tabela,") for d in r["difs"]) else 0, "gols": gols_ed,
                     "gols_com_autor": autores_ed, "observacao": "; ".join(r["difs"][:3])})
    # os nomes de cada fonte (RSSSF: os das tabelas e dos jogos e o da lista de campeões; ogol e Wikipédia)
    nomes_fonte = defaultdict(lambda: defaultdict(set))
    for o in oficiais:
        nomes_fonte[o["campeao"]]["rsssf"].add((o["nome_lista"], anos(o["temporada"])[0]))
    for r in res:
        tp = r["tp"]
        if tp not in ARQUIVO or tp in SO_CAMPEAO or tp == "1991":
            continue
        ini = anos(tp)[0]
        ps = [ler_rsssf.pagina(tp)] if tp in ler_rsssf.TRECHO else [
            ler_rsssf.ler(tp, ls) if not (tp == "1989" and f["fase"] == parte2.PF) else
            {"tabelas": list(parte2.cruzada(tp, ls)[0].values()), "jogos": [], "sem_placar": []}
            for f, ls in parte2.trechos(tp)]
        for p in ps:
            for x in [y for t in p["tabelas"] for y in t] + p["jogos"] + p["sem_placar"]:
                for nm in ([x["nome"]] if "nome" in x else [x["mandante"], x["visitante"]]):
                    c = clube(nm, tp)
                    if c in usados:
                        nomes_fonte[c]["rsssf"].add((nm, ini))
        for nm in MANUAL.get(tp, []):
            c = clube(nm["nome"], tp)
            if c in usados:
                nomes_fonte[c]["rsssf"].add((nm["nome"], ini))
        ed = F.OGOL_EDICAO.get(tp)
        if ed and (DADOS / "ogol" / f"{ed}.json").exists():
            for o in json.loads((DADOS / "ogol" / f"{ed}.json").read_text(encoding="utf-8")):
                for nm in (o["mandante"], o["visitante"]):
                    c = clube(nm, tp)
                    if c in usados:
                        nomes_fonte[c]["ogol"].add((nm, ini))
        for t in F.wiki.tabelas(tp):
            for x in t:
                if x["clube"] in usados:
                    nomes_fonte[x["clube"]]["wikipedia"].add((x["nome"], ini))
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
        "slug": "sri-1", "nome": "Campeonato Cingalês", "nome_curto": "Cingalês", "tipo": "liga", "nivel": 1,
        "pais": "SRI", "pais_nome": "Sri Lanka", "regiao": None, "confederacao": "AFC", "rotulo_painel": "Cingalês",
        "menu_painel": "Sri Lanka · 1ª divisão", "do_painel": "do Campeonato Cingalês", "o_painel": "o Campeonato Cingalês",
        "observacao": "a 1ª divisão do Sri Lanka de 1985 a 2021/22: as 35 edições da lista de campeões da RSSSF (Colombo "
                      "Football League 1985-1988, Bristol League 1989-1998/99, Premier League 1999/00-2008/09, Champions "
                      "League 2009/10-2018/19, Super League 2021); os anos antigos só com o campeão ou com parte da "
                      "tabela; a Super League de 2026 entra quando acabar"},
        ensure_ascii=False, indent=1), encoding="utf-8")
    escrever("paises", ["codigo", "nome", "confederacao"], [{"codigo": "SRI", "nome": "Sri Lanka", "confederacao": "AFC"}])
    escrever("clubes", ["clube", "regiao", "cidade", "pais", "nomes_fonte"], cl_l)
    escrever("edicoes", ["temporada", "ano_inicio", "ano_fim", "nome_oficial", "num_clubes", "pontos_vitoria", "formato", "campeao",
                         "vice", "co_campeao", "fontes", "observacao"], ed_l)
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
        if r["jogos"] or r["difs"] or r["pub"]:
            print(r["tp"], "|", r["fonte_jogos"], "| jogos", len(r["jogos"]), "esp", r["esperados"], "| conf", r["conf"],
                  "| difs", len(r["difs"]), r["difs"][:4])
    json.dump([{"temporada": r["tp"], "difs": r["difs"], "obs": r["obs"], "conf": r["conf"],
                "fonte_jogos": r["fonte_jogos"], "formato": r["formato"]} for r in res],
              open(DADOS / "conferencia_detalhe.json", "w", encoding="utf-8"), ensure_ascii=False, indent=0)


if __name__ == "__main__":
    main()
