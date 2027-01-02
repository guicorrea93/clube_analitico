"""Temporadas da liga de Dhaka em fases (1997/98 a 2002), pela página da RSSSF e pelo artigo da Wikipédia.

O formato dessas temporadas: a primeira fase em turno único (1999, 2000, 2002; 9 rodadas, 10 clubes) ou em turno e
returno (1997/98, 18 rodadas) e depois os primeiros num grupo do título e os outros num grupo do rebaixamento, sempre com
os pontos e os números da primeira fase (as tabelas da RSSSF somam as fases). Em 2000 há ainda uma fase final em cada
ponta (os 3 primeiros do grupo do título e os 3 últimos do grupo do rebaixamento, de novo com os pontos acumulados). Em
2000, 2001 e 2002 o empate é decidido nos pênaltis: 3 pontos pela vitória, 2 pela vitória nos pênaltis e 1 pela derrota
nos pênaltis (a RSSSF dá "7  1/ 1  0": vitórias, vitórias e derrotas nos pênaltis, derrotas).

- FASES: cada fase com o trecho da página (do título "ini" até o título "fim"), lido com ler_rsssf.pagina(tp, trecho);
  a tabela da fase é a última do trecho. 1997/98: os jogos da primeira fase vêm da matriz de resultados da Wikipédia (a
  RSSSF só tem os "Known results", com o dia e o mês: as datas vêm dela, casadas pelo par e pelo placar).
- 2001: a liga de Dhaka no fim da página "Bangladesh 2001/02" da RSSSF (bang01), com os jogos (TABELAS_WIKI, as
  tabelas do artigo da Wikipédia sem os jogos, ficou vazio).
- Classificação: cada clube com a linha da última fase em que jogou, na ordem da posição que a RSSSF dá (as tabelas dos
  grupos seguem a numeração: o grupo do rebaixamento começa no 5º ou no 6º).
- Conferência: a tabela de cada fase contra os jogos do clube em todas as fases até ela (os números são acumulados).

Uso: chamado pelo importar.py (edicao(of, I), com I o módulo do importar).
"""
from __future__ import annotations

import re
import sys
from collections import defaultdict
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
import fontes as F  # noqa: E402
import ler_rsssf as L  # noqa: E402
import wiki  # noqa: E402
from explicacoes import MATRIZ_CORRIGE, POSICAO_FINAL, rebaixamento  # noqa: E402

_T = "Grupo do título"
_R = "Grupo do rebaixamento"
FASES: dict[str, list[dict]] = {
    "1997/98": [
        {"fase": "Primeira fase", "grupo": "", "ini": "Premier Division Football League.", "fim": "Second Stage (Super League)",
         "matriz_wiki": True},
        {"fase": "Segunda fase", "grupo": _T, "ini": "Championship Playoff", "fim": "Relegation League"},
        {"fase": "Segunda fase", "grupo": _R, "ini": "Relegation League", "fim": "Leading Scorer"},
    ],
    "1999": [
        {"fase": "Primeira fase", "grupo": "", "ini": "Premier Division 1999", "fim": "Championship Playoff"},
        {"fase": "Segunda fase", "grupo": _T, "ini": "Championship Playoff", "fim": "Relegation Playoff"},
        {"fase": "Segunda fase", "grupo": _R, "ini": "Relegation Playoff", "fim": "Pedrello 15th Federation Cup"},
    ],
    "2000": [
        {"fase": "Primeira fase", "grupo": "", "ini": "National Bank Metropolis Senior Division", "fim": "Championship Section"},
        {"fase": "Segunda fase", "grupo": _T, "ini": "Championship Section", "fim": "Championship Playoff"},
        {"fase": "Fase final", "grupo": _T, "ini": "Championship Playoff", "fim": "Relegation Section"},
        {"fase": "Segunda fase", "grupo": _R, "ini": "Relegation Section", "fim": "Relegation Playoff"},
        {"fase": "Fase final", "grupo": _R, "ini": "Relegation Playoff", "fim": "Chittagong"},
    ],
    "2002": [
        {"fase": "Primeira fase", "grupo": "", "ini": "National Bank Metropolis Senior Division", "fim": "Championship Playoff"},
        {"fase": "Segunda fase", "grupo": _T, "ini": "Championship Playoff", "fim": "Relegation Playoff"},
        {"fase": "Segunda fase", "grupo": _R, "ini": "Relegation Playoff", "fim": "Top scorers"},
    ],
    # 2001: a liga de Dhaka vem no fim da página "Bangladesh 2001/02" (bang01), depois do Campeonato Nacional; até a
    # pendência de 30/12/2026 ela ficava só com as tabelas do artigo da Wikipédia (que são as mesmas da RSSSF)
    "2001": [
        {"fase": "Primeira fase", "grupo": "", "ini": "National Bank Metropolis Senior Division", "fim": "Championship Playoff"},
        {"fase": "Segunda fase", "grupo": _T, "ini": "Championship Playoff", "fim": "Relegation Playoff"},
        {"fase": "Segunda fase", "grupo": _R, "ini": "Relegation Playoff", "fim": "Relegation Playoff 2"},
        {"fase": "Fase final", "grupo": _R, "ini": "Relegation Playoff 2", "fim": "Topscorers"},
    ],
}
TABELAS_WIKI: set = set()
PENALTIS = {"2000", "2001", "2002"}   # o empate decidido nos pênaltis (3, 2 e 1 pontos)
ORDEM = {"Primeira fase": 0, "Segunda fase": 1, "Fase final": 2}
# "  9  7  1/ 1  0  17- 2  24": vitórias, vitórias nos pênaltis / derrotas nos pênaltis, derrotas
LINHA_PEN = re.compile(r"^(\s*\d+\.\s*\S.*?\s+)(\d+)\s+(\d+)\s+(\d+)\s*/\s*(\d+)\s+(\d+)(\s+\d+\s*-\s*\d+\s+\d+.*)$")
# 1997/98: "12-10-97 Mohammedan SC   bt  Rahmatganj SC", "13-10    Abahani KC      0-0 Victoria SC", "         Farashganj
# SC   1-1 Victoria SC" (a data de cima)
CONHECIDO = re.compile(r"^(?:\s*(\d{1,2})-\s*(\d{1,2})(?:-(\d{2}))?)?\s+(\S.*?)\s{2,}(\d+-\d+|bt|vs)\s+(\S.*?)\s*(\[.*)?$")
# "Farashganj      drw     Arambagh        [Farashganj on pen]": o empate sem placar (o "bt", a vitória sem placar,
# "[*14] w/o goals rd 14", o ler_rsssf já lê)
# 1997/98, grupo do rebaixamento: "Fakirerpool     draw  Agrani Bank" (o mesmo empate sem placar; acrescentado em
# 02/01/2027, regra comum (a): o id fica depois dos outros da temporada)
SEM_PLACAR = re.compile(r"^\s*(\S.*?)\s{2,}(drw|draw)\s+(\S.*?)(?:\s{2,}(\[.*))?\s*$")
# "Muktijoddha     n/p     Dhanmondi               [awarded forfeit loss to both teams]" (2001): a derrota dada aos dois
DUPLA = re.compile(r"^\s*(\S.*?)\s{2,}n/p\s+(\S.*?)\s{2,}(\[[^\]]*\bboth\b[^\]]*\])\s*$", re.I)
CAB_DATA = re.compile(r"^\[\s*([A-Za-z]{3})[a-z]*\.?\s+(\d{1,2})\s*\]")
MESES = {m: k for k, m in enumerate(["jan", "feb", "mar", "apr", "may", "jun", "jul", "aug", "sep", "oct", "nov", "dec"], 1)}


def _trechos(tp: str) -> list[tuple[dict, list[str]]]:
    linhas = L.texto(tp).split("\n")
    saida, de = [], 0
    for f in FASES[tp]:
        ok = lambda k, t: linhas[k].strip().startswith(t)
        i = next(k for k in range(de, len(linhas)) if ok(k, f["ini"]))
        j = next(k for k in range(i + 1, len(linhas)) if ok(k, f["fim"]))
        saida.append((f, linhas[i:j]))
        de = i + 1
    return saida


def _pen(trecho: list[str]) -> tuple[list[str], dict[str, tuple[int, int]]]:
    """As linhas da tabela com "W PW/PL L" viram "W E L" (E = PW + PL); o PW e o PL ficam à parte, pelo nome."""
    saida, pens = [], {}
    for linha in trecho:
        m = LINHA_PEN.match(linha)
        if m:
            nome = re.sub(r"^\s*\d+\.\s*", "", m.group(1)).strip()
            pens[nome] = (int(m.group(4)), int(m.group(5)))
            linha = f"{m.group(1)}{m.group(2)}  {m.group(3)}  {int(m.group(4)) + int(m.group(5))}  {m.group(6)}{m.group(7)}"
        saida.append(linha)
    return saida, pens


def _tabela(tp: str, trecho: list[str], p: dict) -> list[dict]:
    """A última tabela do trecho (as linhas seguidas, com as linhas de separação no meio)."""
    blocos: list[list[dict]] = []
    for x in p["tabelas"]:
        ant = blocos[-1] if blocos else None
        entre = trecho[ant[-1]["_linha"]:x["_linha"] - 1] if ant else []
        if ant and all(re.fullmatch(r"[\s-]*", l) for l in entre) and len(entre) <= 2 and x["pos"] != ant[0]["pos"]:
            ant.append(x)
        else:
            blocos.append([x])
    return F._com_clube(blocos[-1], tp) if blocos else []


def _conhecidos(tp: str, trecho: list[str]) -> list[dict]:
    """1997/98: os "Known results" da primeira fase, com a data (dia e mês; outubro a dezembro em 1997)."""
    saida, data = [], None
    for linha in trecho:
        m = CONHECIDO.match(linha)
        if not m or not re.match(r"^(\s*\d{1,2}-|\s{6,})", linha):
            continue
        if m.group(1):
            mes, dia = int(m.group(2)), int(m.group(1))
            data = f"{1997 if mes >= 8 else 1998}-{mes:02d}-{dia:02d}"
        m_, v_ = F.clube(m.group(4).strip(), tp), F.clube(m.group(6).strip(), tp)
        if not m_ or not v_:
            continue
        r = re.match(r"(\d+)-(\d+)", m.group(5))
        saida.append({"mandante": m_, "visitante": v_, "data": data, "res": m.group(5),
                      "gm": int(r.group(1)) if r else None, "gv": int(r.group(2)) if r else None,
                      "nota": (m.group(7) or "").strip()})
    return saida


def _jogos(tp: str, f: dict, trecho: list[str], p: dict, fid: str) -> list[dict]:
    js = F.rsssf_jogos(tp, p, todos=True)
    for j in js:
        # o rsssf_jogos lê o "Championship Playoff" como desempate do título e marca a prorrogação em todo jogo com
        # pênaltis; nas fases da liga de Dhaka o empate vai direto aos pênaltis: prorrogação só com "aet"
        j.update(fase=f["fase"], grupo=f["grupo"], prorrogacao=bool(re.search(r"(?i)\baet\b", j["obs_fonte"])))
        pen = re.search(r"(\d+)-(\d+)\s*pen", j["obs_fonte"])
        nome_pen = re.search(r"\[(\w[\w ]*?) on pen\]", j["obs_fonte"])
        if j["gm"] == j["gv"] and pen:
            j["pm"], j["pv"] = int(pen.group(1)), int(pen.group(2))
        elif j["gm"] == j["gv"] and nome_pen:
            j["vence_pen"] = F._c(nome_pen.group(1), tp)
            j["obs"].append(f"empate decidido nos pênaltis a favor do {j['vence_pen']} (a RSSSF não dá o placar dos "
                            "pênaltis)")
        if re.search(r"(?i)\[inferred\]", j["obs_fonte"]):
            j["obs"].append("placar deduzido pela RSSSF (\"inferred\")")
        if re.search(r"\(\?\)", j["linha"] if "linha" in j else j["obs_fonte"]):
            j["obs"].append("placar com dúvida na RSSSF (\"(?)\")")
        rep = re.search(r"(?i)\[reported (\d+-\d+)\]", j["obs_fonte"])
        if rep:
            j["obs"].append(f"a imprensa deu {rep.group(1)} (RSSSF: \"reported {rep.group(1)}\")")
    # o empate sem placar ("drw", com o vencedor nos pênaltis)
    for linha in trecho:
        m = SEM_PLACAR.match(linha)
        if not m:
            continue
        a, b = F.clube(m.group(1).strip(), tp), F.clube(m.group(3).strip(), tp)
        if not a or not b:
            continue
        vp = re.search(r"\[(\w[\w ]*?) on pen\]", m.group(4) or "")
        novo = m.group(2) == "draw"
        js.append(F._novo(a, b, None, None, None, "RSSSF", fid, fase=f["fase"], grupo=f["grupo"], empate=True,
                          vence_pen=F._c(vp.group(1), tp) if vp else None, acrescentado=novo,
                          obs=[f"empate sem o placar (RSSSF: \"{m.group(2)}\"" + (f", {vp.group(1)} nos pênaltis" if vp else "")
                               + ("; a página diz só que foi empate)" if novo else
                                  "; a tabela não conta os gols: \"w/o goals\")")]))
    # a derrota dada aos dois ("n/p", "[awarded forfeit loss to both teams]"): sem placar, com a data do cabeçalho
    data, rodada = None, None
    for linha in trecho:
        c, rd = CAB_DATA.match(linha.strip()), re.match(r"^Round (\d+)", linha.strip())
        if rd:
            rodada = int(rd.group(1))
        if c and c.group(1).lower() in MESES:
            data = f"{L.anos(tp)[0]}-{MESES[c.group(1).lower()]:02d}-{int(c.group(2)):02d}"
        m = DUPLA.match(linha)
        if not m:
            continue
        a, b = F.clube(m.group(1).strip(), tp), F.clube(m.group(2).strip(), tp)
        if a and b:
            js.append(F._novo(a, b, None, None, data, "RSSSF", fid, fase=f["fase"], grupo=f["grupo"], rodada=rodada,
                              awd=True, derrota_dupla=True, obs_fonte=m.group(3).strip("[] ")))
    return js


def _matriz(tp: str, f: dict, trecho: list[str]) -> list[dict]:
    """1997/98: a primeira fase pela matriz de resultados da Wikipédia, com a data dos "Known results" da RSSSF casada
    pelo par e pelo placar."""
    conhec = _conhecidos(tp, trecho)
    saida = []
    for (m, v), (gm, gv) in wiki.resultados(tp).items():
        obs = ["da matriz de resultados da Wikipédia"]
        if (tp, m, v) in MATRIZ_CORRIGE:
            gm, gv, motivo = MATRIZ_CORRIGE[(tp, m, v)]
            obs.append("corrigido: " + motivo)
        c = next((x for x in conhec if (x["mandante"], x["visitante"]) == (m, v) and (x["gm"], x["gv"]) == (gm, gv)), None)
        if c is None:   # a lista da RSSSF às vezes inverte o mando
            c = next((x for x in conhec if (x["mandante"], x["visitante"]) == (v, m) and (x["gm"], x["gv"]) == (gv, gm)), None)
        if c:
            obs.append("data da RSSSF (\"Known results\")")
            conhec.remove(c)
        saida.append(F._novo(m, v, gm, gv, c["data"] if c else None, "Wikipédia", "wikipedia:" + tp, fase=f["fase"],
                             grupo=f["grupo"], obs=obs))
    return saida


def _calc(jogos: list[dict], pen: bool) -> dict[str, dict]:
    t = defaultdict(lambda: {"jogos": 0, "vitorias": 0, "empates": 0, "derrotas": 0, "gols_pro": 0, "gols_contra": 0})
    for j in jogos:
        if j["gm"] is None and j.get("vencedor"):
            for c in (j["mandante"], j["visitante"]):
                t[c]["jogos"] += 1
                t[c]["vitorias" if c == j["vencedor"] else "derrotas"] += 1
            continue
        if j["gm"] is None and j.get("derrota_dupla"):   # a derrota dada aos dois (2001)
            for c in (j["mandante"], j["visitante"]):
                t[c]["jogos"] += 1
                t[c]["derrotas"] += 1
            continue
        if j["gm"] is None and j.get("empate"):
            for c in (j["mandante"], j["visitante"]):
                t[c]["jogos"] += 1
                t[c]["empates"] += 1
            continue
        if j["gm"] is None:
            continue
        for c, gp, gc in ((j["mandante"], j["gm"], j["gv"]), (j["visitante"], j["gv"], j["gm"])):
            x = t[c]
            x["jogos"] += 1
            x["gols_pro"] += gp
            x["gols_contra"] += gc
            x["vitorias" if gp > gc else "derrotas" if gp < gc else "empates"] += 1
    return t


def _base(of: dict, I) -> dict:
    tp = of["temporada"]
    r = {"of": of, "tp": tp, "jogos": [], "clf": [], "pub": [], "fases": [], "difs": [], "obs": [], "conf": {},
         "fonte_jogos": "RSSSF", "fonte_tabela": "RSSSF", "pv": 3, "esperados": None, "esperados_total": None,
         "formato": "", "n": 0, "ordem_fase": ORDEM}
    if tp in I.TEXTO_TEMPORADA:
        r["obs"].append(I.TEXTO_TEMPORADA[tp])
    r["obs"] += [v for k, v in I.TABELA_RSSSF.items() if k == tp or k.startswith(tp + "/")]
    return r


def edicao(of: dict, I) -> dict:
    tp = of["temporada"]
    r = _base(of, I)
    finais: list[tuple[dict, list[dict], dict]] = []
    if tp in TABELAS_WIKI:
        por_secao = dict(wiki.tabelas(tp))
        for f in FASES[tp]:
            tab = [dict(x, pos=x["pos"] + f["base"] - 1, obs="") for x in por_secao[f["secao"]]]
            finais.append((f, tab, {x["nome"]: (x["pkw"], x["pkl"]) for x in tab}))
        r["fonte_jogos"], r["fonte_tabela"] = "nenhuma", "Wikipédia"
    else:
        fid = L.ARQUIVO[tp][:-5]
        for f, trecho in _trechos(tp):
            trecho, pens = _pen(trecho) if tp in PENALTIS else (trecho, {})
            p = L.pagina(tp, trecho)
            tab = _tabela(tp, trecho, p)
            finais.append((f, tab, pens))
            r["jogos"] += _matriz(tp, f, trecho) if f.get("matriz_wiki") else _jogos(tp, f, trecho, p, fid)
        if any(f.get("matriz_wiki") for f in FASES[tp]):
            r["fonte_jogos"] = "RSSSF e Wikipédia"
            r["obs"].append("a primeira fase pela matriz de resultados da Wikipédia (a RSSSF só tem parte dos jogos, os "
                            "\"Known results\", que dão as datas); as fases finais pela RSSSF")
    # conferência: a tabela de cada fase contra os jogos dos clubes dela em todas as fases até ela
    esperados = n_conf = 0
    jogos_antes: dict[str, int] = defaultdict(int)
    for k, (f, tab, pens) in enumerate(finais):
        o = ORDEM[f["fase"]]
        js_fase = [j for j in r["jogos"] if j["fase"] == f["fase"] and j["grupo"] == f["grupo"]]
        esp = sum(x["jogos"] - jogos_antes[x["clube"]] for x in tab) // 2
        esperados += esp
        n_conf += min(len(js_fase), esp)
        if r["jogos"] and len(js_fase) != esp:
            r["difs"].append(f"{f['fase']}{' ' + f['grupo'] if f['grupo'] else ''}: {len(js_fase)} jogos para {esp} esperados")
        if r["jogos"]:
            clubes = {x["clube"] for x in tab}
            calc = _calc([j for j in r["jogos"] if ORDEM[j["fase"]] <= o and {j["mandante"], j["visitante"]} & clubes
                          and (j["fase"] == "Primeira fase" or j["grupo"] == f["grupo"])], tp in PENALTIS)
            for x in tab:
                cc = calc.get(x["clube"], {})
                pub = {"jogos": x["jogos"], "vitorias": x["v"], "empates": x["e"], "derrotas": x["d"],
                       "gols_pro": x["gp"], "gols_contra": x["gc"]}
                if any(cc.get(q) != v for q, v in pub.items()):
                    r["difs"].append(f"tabela, {f['fase']} {f['grupo']}".rstrip() + f", {x['clube']}: RSSSF {pub}, jogos "
                                     f"{ {q: cc.get(q) for q in pub} }")
        for x in tab:
            jogos_antes[x["clube"]] = x["jogos"]
            r["pub"].append({"fase": f["fase"], "grupo": f["grupo"], "posicao": x["pos"], "nome_fonte": x["nome"],
                             "clube": x["clube"], "jogos": x["jogos"], "vitorias": x["v"], "empates": x["e"],
                             "derrotas": x["d"], "gols_pro": x["gp"], "gols_contra": x["gc"], "pontos": x["pontos"]
                             if "pontos" in x else None,
                             "fonte": (f"RSSSF ({L.ARQUIVO[tp][:-5]}: " if tp not in TABELAS_WIKI else "Wikipédia (")
                             + f"{f['fase']}{', ' + f['grupo'] if f['grupo'] else ''})"})
    r["esperados"], r["n_conf"], r["esperados_total"] = (esperados, n_conf, esperados) if r["jogos"] else (None, 0, None)
    # pontos das tabelas da Wikipédia (2001: 3, 2 e 1)
    for f, tab, pens in finais:
        for x in tab:
            if x.get("pontos") is None:
                pw, pl = pens.get(x["nome"], (0, 0))
                x["pontos"] = 3 * x["v"] + 2 * pw + pl
    for u in r["pub"]:
        if u["pontos"] is None:
            u["pontos"] = next(x["pontos"] for f, tab, _ in finais for x in tab if x["clube"] == u["clube"]
                               and f["fase"] == u["fase"] and f["grupo"] == u["grupo"])
    # autores (a RSSSF dá poucos: 2002, "[Turabikov 57]")
    for j in r["jogos"]:
        if j["autores"] and j["gm"] is not None:
            j["gols"], txt = I.autores(j)
            if txt and not j["gols"]:
                j["gols_texto"] = txt
    # classificação: a linha da última fase de cada clube, na ordem da posição da RSSSF
    ultima: dict[str, tuple[dict, dict, dict]] = {}
    for f, tab, pens in finais:
        for x in tab:
            ultima[x["clube"]] = (f, x, pens)
    camp = of["campeao"]
    # (a posição final dada pela fonte quando a tabela da página é de antes do fim: explicacoes.POSICAO_FINAL, BAN1-002)
    ordem = sorted(ultima.values(), key=lambda t: (t[1]["clube"] != camp,
                                                   POSICAO_FINAL.get((tp, t[1]["clube"]), (t[1]["pos"] or 99,))[0]))
    for i, (f, x, pens) in enumerate(ordem, 1):
        pw, pl = pens.get(x["nome"], (None, None))
        # o ponto a mais de cada vitória nos pênaltis (2 em vez de 1 pelo empate) fica no ajuste, como no sgp-1 de 2003
        ajuste = x["pontos"] - (3 * x["v"] + x["e"])
        resto = ajuste - (pw or 0) if tp in PENALTIS else ajuste
        if resto:
            r["obs"].append(f"{x['clube']}: {resto:+d} ponto(s) na tabela ({r['fonte_tabela']}; punição, bônus ou erro "
                            "da fonte)")
        caiu = bool(re.search(r"(?i)relegated", x.get("obs_bruta") or x.get("obs") or "")) or bool(x.get("rebaixado"))
        caiu, nota_reb = rebaixamento(tp, x["clube"], caiu)
        nota = f"{f['fase'].lower()}" + (f", {f['grupo'].lower()}" if f["grupo"] else "")
        nota += "".join(f"; {n}" for n in nota_reb)
        if (tp, x["clube"]) in POSICAO_FINAL:
            nota += f"; {POSICAO_FINAL[(tp, x['clube'])][1]}"
        if pw is not None and tp in PENALTIS:
            nota += f"; {pw} vitória(s) e {pl} derrota(s) nos pênaltis (o ajuste: +1 ponto por vitória nos pênaltis)"
        r["clf"].append({"posicao": i, "clube": x["clube"], "jogos": x["jogos"], "vitorias": x["v"], "empates": x["e"],
                         "derrotas": x["d"], "gols_pro": x["gp"], "gols_contra": x["gc"], "pontos": x["pontos"],
                         "ajuste_pontos": ajuste or "", "situacao": "campeao" if x["clube"] == camp else
                         "rebaixado" if caiu else "", "fonte": f"{r['fonte_tabela']} (a tabela da última fase do clube, "
                         "com os números acumulados)", "observacao": nota})
    if camp and r["clf"] and ordem[0][1]["pos"] != 1:
        r["difs"].append(f"o campeão da lista ({camp}) não é o 1º da tabela")
    if tp in PENALTIS:
        r["obs"].append("empate decidido nos pênaltis: 3 pontos pela vitória, 2 pela vitória nos pênaltis e 1 pela "
                        "derrota nos pênaltis (\"empates\" na tabela = as vitórias e as derrotas nos pênaltis)")
    r["n"] = len(r["clf"])
    tem_final = any(f["fase"] == "Fase final" for f, _, _ in finais)
    r["fases"] = [("Primeira fase", "liga", "pontos_corridos", ""), ("Segunda fase", "grupos", "pontos_corridos", 2)] + \
        ([("Fase final", "grupos", "pontos_corridos", len({f["grupo"] for f, _, _ in finais if f["fase"] == "Fase final"}))]
         if tem_final else [])
    n1 = len(finais[0][1])
    turno = "turno e returno" if finais[0][1] and finais[0][1][0]["jogos"] >= 2 * (n1 - 1) else "turno único"
    r["formato"] = (f"primeira fase em {turno} ({n1} clubes), segunda fase em dois grupos (título e rebaixamento) com os "
                    "pontos da primeira" + (", e fase final nas duas pontas, de novo com os pontos acumulados" if tem_final
                                            else "") + (" (sem jogos: só as tabelas)" if not r["jogos"] else ""))
    return r
