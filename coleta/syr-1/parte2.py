"""Temporadas da liga da Síria em fases, pela página da RSSSF. Cópia do coleta/bhr-1/parte2.py (o mesmo mecanismo, que
veio do coleta/vie-1/parte2.py e do coleta/jor-1/parte2.py).

- 1979/80: o Al-Jaish não entrou; dois grupos (A, 7 clubes; B, 8), só com as tabelas (os resultados do Al-Shorta, sem o
  mando, ficam de fora), e o quadrangular final dos dois primeiros de cada grupo (com a tabela de confrontos).
- 1995/96: fase regular de 14 clubes e o quadrangular final dos 4 primeiros (rodadas 27 a 38) com os pontos acumulados: a
  "Playoff Table" confere os jogos do quadrangular, e a "Final Table" (38 jogos) dá a ordem e os números dos 4.
- 2011/12: primeira fase em dois grupos (só as tabelas), o jogo pelo 4º lugar de cada grupo, a fase do título (6 clubes,
  só a tabela; o Al-Karama e o Al-Wathba desistiram) e a fase do rebaixamento (7 clubes, a RSSSF numera de 9 a 15).
- 2013, 2014, 2014/15 e 2015/16: primeira fase em dois grupos, em Damasco em 2013 e 2014, e a fase final dos 2 (2013) ou
  3 primeiros de cada grupo em turno único, com pontos de bônus pela posição no grupo de 2014 em diante ("[2]"); em
  2014, Al-Jaish e Al-Wahda empataram no topo da fase final e houve um desempate do título (Al-Wahda 1-0).
- 2024/25: a liga parou mais de cinco meses e ficou em turno único (11 rodadas), com o quadrangular final dos 4
  primeiros com bônus pela posição ("[ 3]") e sem rebaixamento.

Cada temporada tem em FASES as suas fases, na ordem: o nome, o tipo ("grupos", "liga" ou "mata_mata") e o trecho da
página (do título "ini" até o título "fim", sem contar as linhas de índice com "|"). O trecho é lido com
ler_rsssf.pagina(tp, trecho). Opções: "tabela" (a tabela do trecho que confere os jogos, pelo começo do título; o padrão
é a última), "clf": "acumulada" (a última tabela do trecho soma as fases: dá a ordem e os números dos clubes dela),
"pv" (pontos por vitória quando o bônus esconde), "secoes_mm" (título da seção -> fase de mata-mata dentro do trecho).
Classificação: campeão e vice pela final ou pelo desempate do título, depois cada fase, da última para a primeira (a fase
alcançada, D-02); entre os eliminados na mesma fase, de um grupo só, a ordem da tabela da fase; de grupos diferentes,
pelos pontos da fase, saldo e gols pró, por jogo quando os grupos têm tamanhos diferentes (D-263, D-247, D-268; recado
da revisão de 30/12/2026: a posição no grupo antes dos pontos, a opção C, foi recusada). ORDEM_FINAL dá a ordem inteira
quando ela não segue as fases (2011/12, a numeração da página); os números somam as tabelas das fases de grupos (sem o
mata-mata).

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

SF, TL, FI = "Semifinais", "Disputa do 3º lugar", "Final"
SF2, RP = "Segunda fase", "Grupo do rebaixamento"
DT = "Desempate do título"
P1, FF = "Primeira fase", "Fase final"
FASES: dict[str, list[dict]] = {
    "1979/80": [
        {"fase": P1, "tipo": "grupos", "ini": "Group Stage", "fim": "Championship Playoff"},
        {"fase": "Quadrangular final", "tipo": "liga", "ini": "Championship Playoff", "fim": "1978/79"},
    ],
    "1995/96": [
        {"fase": "Fase regular", "tipo": "liga", "ini": "Regular Stage", "fim": "Championship Playoff", "pv": 3},
        {"fase": "Quadrangular final", "tipo": "liga", "ini": "Championship Playoff", "fim": "Cup 1995/96",
         "tabela": "Playoff Table", "clf": "acumulada", "pv": 3},
    ],
    "2011/12": [
        {"fase": P1, "tipo": "grupos", "ini": "First Stage", "fim": "Second Stage",
         "secoes_mm": {r"(?i)^fourth place match": "Jogo pelo 4º lugar do grupo"}},
        {"fase": "Fase do título", "tipo": "liga", "ini": "Championship Playoff", "fim": "Relegation Playoff"},
        {"fase": "Fase do rebaixamento", "tipo": "liga", "ini": "Relegation Playoff", "fim": "NB: Hottin, Nwa'ir"},
    ],
    "2013": [
        {"fase": P1, "tipo": "grupos", "ini": "First Stage", "fim": "Final Stage"},
        {"fase": FF, "tipo": "liga", "ini": "Final Stage", "fim": "Cup 2013"},
    ],
    "2014": [
        {"fase": P1, "tipo": "grupos", "ini": "First Stage", "fim": "Final Stage"},
        {"fase": FF, "tipo": "liga", "ini": "Final Stage", "fim": "Championship Playoff", "pv": 3},
        {"fase": DT, "tipo": "mata_mata", "ini": "Championship Playoff", "fim": "Promoted:"},
    ],
    "2014/15": [
        {"fase": P1, "tipo": "grupos", "ini": "First Stage", "fim": "Final Stage"},
        {"fase": FF, "tipo": "liga", "ini": "Final Stage", "fim": "Cup 2015", "pv": 3},
    ],
    "2015/16": [
        {"fase": P1, "tipo": "grupos", "ini": "First Stage", "fim": "Final Stage"},
        {"fase": FF, "tipo": "liga", "ini": "Final Stage", "fim": "Cup 2016", "pv": 3},
    ],
    "2024/25": [
        {"fase": "Fase regular", "tipo": "liga", "ini": "Regular Stage", "fim": "Championship Playof"},
        {"fase": "Quadrangular final", "tipo": "liga", "ini": "Championship Playof", "fim": "2023/24", "pv": 3},
    ],
}
# a ordem final inteira, quando ela não segue as fases: temporada -> [(clube, observação)]
ORDEM_FINAL: dict = {
    # 2011/12: a fase do título (1º ao 6º); o Al-Karama e o Al-Wathba, que desistiram dela (pelos pontos da primeira
    # fase, 14 e 13); a fase do rebaixamento, que a RSSSF numera de 9 a 15
    "2011/12": [("Al-Shorta de Damasco", "fase do título, 1º"), ("Al-Jaish de Damasco", "fase do título, 2º"),
                ("Al-Taliya", "fase do título, 3º"), ("Al-Wahda de Damasco", "fase do título, 4º"),
                ("Al-Ahli de Damasco", "fase do título, 5º"), ("Musfat Baniyas", "fase do título, 6º"),
                ("Al-Karama", "desistiu da fase do título (RSSSF: \"withdrew\")"),
                ("Homs Al-Fidaa", "desistiu da fase do título (RSSSF: \"withdrew\")"),
                ("Al-Horriya", "fase do rebaixamento, 9º"), ("Al-Foutoua", "fase do rebaixamento, 10º"),
                ("Al-Ittihad de Alepo", "fase do rebaixamento, 11º"), ("Al-Jazira de Hasaka", "fase do rebaixamento, 12º"),
                ("Hottin", "fase do rebaixamento, 13º"), ("Al-Nawair", "fase do rebaixamento, 14º"),
                ("Teshrin", "fase do rebaixamento, 15º")],
}
# rebaixados que a tabela não marca
REBAIXADOS: dict = {"2014": {"Al-Horriya", "Umayya"}}   # "NB: Horriya and Umayya relegated" (o Al-Horriya sem a marca)
# temporadas com a segunda fase de pontos acumulados pelo mecanismo do Kuwait (nenhuma: 1995/96 usa "clf")
ACUMULADAS: dict[str, list[dict]] = {}
# o título do grupo, na coluna 0 ("Group 1 (North)", "Group 3a (Central; ...)", "Northern Group")
GRUPO = re.compile(r"^(?:(?:Group|Bang|Nhom)\s+(\w+)(?:\s*\(([^);]*))?|(Northern|Southern|Central|Baghdad|Western|Euphrates)\s+Group)\b")
PT = {"North": "Norte", "South": "Sul", "Central": "Centro", "Northern": "Norte", "Southern": "Sul", "Baghdad": "Bagdá",
      "Western": "Oeste", "Euphrates": "Eufrates"}
# 1988/89, grupo de Bagdá: vitórias e empates divididos ("8/6 3/0": 8 vitórias por 2 gols ou mais, que valiam 3
# pontos, e 6 que valiam 2; 3 empates ganhos nos pênaltis, que valiam 1, e 0 perdidos)
DIVIDIDA = re.compile(r"^(\s*\d+\.\S.*?\s+\d+)\s+(\d+)/(\d+)\s+(\d+)/(\d+)\s+(\d+)(\s+\d+-\s*\d+\s+\d+.*)$")
PEN = re.compile(r"(\d+)-(\d+)\s*pen", re.I)


def _grupo(linha: str) -> str | None:
    if linha[:1].isspace() or "|" in linha:
        return None
    m = GRUPO.match(linha)
    if not m:
        return None
    if m.group(3):
        return f"Grupo {PT[m.group(3)]}"
    reg = (m.group(2) or "").strip()
    reg = " ".join(PT.get(w, w) for w in reg.split())
    return f"Grupo {m.group(1)}" + (f" ({reg})" if reg else "")


def _trechos(tp: str, fases_: list[dict] | None = None) -> list[tuple[dict, list[str]]]:
    linhas = L.texto(tp).split("\n")
    saida, de = [], 0
    for f in fases_ or FASES[tp]:
        ok = lambda k, t: linhas[k].strip().startswith(t) and "|" not in linhas[k]
        i = next(k for k in range(0 if f.get("do_inicio") else de, len(linhas)) if ok(k, f["ini"]))
        j = next(k for k in range(i + 1, len(linhas)) if ok(k, f["fim"]))
        trecho = [DIVIDIDA.sub(lambda m: f"{m.group(1)} {int(m.group(2)) + int(m.group(3))} "
                                         f"{int(m.group(4)) + int(m.group(5))} {m.group(6)}{m.group(7)}", l) for l in linhas[i:j]]
        saida.append((f, trecho))
        de = i
    return saida


def _tabelas(tp: str, trecho: list[str], p: dict, tipo: str, escolha: str = "") -> dict[str, list[dict]]:
    """grupo -> a última tabela do grupo no trecho (a final); com escolha, a última cujo título começa com ela."""
    cab = {}
    g = ""
    for k, l in enumerate(trecho, 1):
        x = _grupo(l)
        if x:
            g = x
        cab[k] = g
    blocos: list[tuple[str, list[dict]]] = []
    for x in p["tabelas"]:
        g = cab[x["_linha"]] if tipo == "grupos" else ""
        ant = blocos[-1] if blocos else None
        # a mesma tabela: só linhas de separação ("- - -", "-----") entre as duas linhas, e a posição sem voltar a 1 (a
        # ordem às vezes vem trocada: "5., 7., 6., 9., 8.", 2015/16)
        entre = trecho[ant[1][-1]["_linha"]:x["_linha"] - 1] if ant else []
        cont = ant and ant[0] == g and all(re.fullmatch(r"[\s-]*", l) for l in entre) and len(entre) <= 2 and \
            (x["pos"] != 1 or x.get("empatado"))
        if cont:
            ant[1].append(x)
        else:
            blocos.append((g, [x]))
    final = {}
    for g, t in blocos:
        if escolha and not t[0]["secao"].startswith(escolha):
            continue
        final[g] = F._com_clube(t, tp)
    return final


def _participantes(tp: str, trecho: list[str]) -> dict[str, list[str]]:
    """1988/89: os grupos regionais sem resultados (só a lista "Qualified:" / "Other Participants:")."""
    saida, g, lendo = defaultdict(list), "", False
    for l in trecho:
        x = _grupo(l)
        if x:
            g, lendo = x, False
            continue
        s = l.strip()
        if s in ("Qualified:", "Other Participants:"):
            lendo = True
            continue
        if lendo and l.startswith("  ") and s:
            saida[g].append(F._c(s, tp))
        elif not s:
            continue
        else:
            lendo = False
    return dict(saida)




def _mata_mata(tp: str, f: dict, p: dict, fid: str) -> list[dict]:
    saida = []
    for x in p["jogos"]:
        txt = f"{x['obs']} {x.get('autores', '')}"
        m, v = F._c(x["mandante"], tp), F._c(x["visitante"], tp)
        perna = 1 if re.match(r"(?i)^first legs?", x["secao"]) else 2 if re.match(r"(?i)^second legs?", x["secao"]) else None
        pen = PEN.search(txt)
        publico, autores = F._publico(x.get("autores", ""))
        j = F._novo(m, v, x["gm"], x["gv"], x["data"], "RSSSF", fid, fase=f["fase"], perna=perna, publico=publico,
                    autores=autores, obs_fonte=x["obs"], secao=x["secao"], awd=x.get("awd", False), campo=x.get("campo"),
                    prorrogacao=bool(re.search(r"(?i)\baet\b|extra time", txt)) or bool(pen))
        if pen:
            j["pm"], j["pv"] = int(pen.group(1)), int(pen.group(2))
        saida.append(j)
    return saida


def edicao(of: dict, I) -> dict:
    tp = of["temporada"]
    r = {"of": of, "tp": tp, "jogos": [], "clf": [], "pub": [], "fases": [], "difs": [], "obs": [], "conf": {},
         "fonte_jogos": "RSSSF", "fonte_tabela": "RSSSF", "pv": None, "esperados": None, "esperados_total": None,
         "formato": "", "n": 0, "ordem_fase": {}}
    if tp in I.TEXTO_TEMPORADA:
        r["obs"].append(I.TEXTO_TEMPORADA[tp])
    r["obs"] += [v for k, v in I.TABELA_RSSSF.items() if k == tp or k.startswith(tp + "/")]
    fid = L.ARQUIVO[tp][:-5]
    grupos_fase: list[tuple[dict, dict[str, list[dict]]]] = []
    sem_numeros: dict[str, list[str]] = {}
    esperados = n_conf = 0
    agregada: list[dict] = []
    acumulada: dict[str, list[dict]] = {}
    mm_extra: dict = {}
    for o, (f, trecho) in enumerate(_trechos(tp)):
        # o ano das datas sem ano: a fase de julho depois da de janeiro a junho fica no ano final (2014/15, 2015/16)
        virou_antes = any(j["data"] and 1 <= int(j["data"][5:7]) <= 6 for j in r["jogos"])
        p = L.pagina(tp, trecho, virou_antes)
        if f["tipo"] == "agregada":   # a tabela de todas as fases: a classificação final (classificacao_agregada)
            agregada = list(_tabelas(tp, trecho, p, "liga").values())[-1]
            continue
        r["ordem_fase"][f["fase"]] = o
        if f["tipo"] == "mata_mata":
            r["jogos"] += _mata_mata(tp, f, p, fid)
            continue
        tabs = _tabelas(tp, trecho, p, f["tipo"], f.get("tabela", ""))
        if f.get("clf") == "acumulada":
            acumulada[f["fase"]] = list(_tabelas(tp, trecho, p, f["tipo"]).values())[-1]
        p["jogos"] = [x for x in p["jogos"] if not (f.get("sem_secao") and re.match(f["sem_secao"], x["secao"]))]
        jogos = F.rsssf_jogos(tp, p, todos=True)
        for rx, nome_mm in f.get("secoes_mm", {}).items():   # o jogo de mata-mata dentro do trecho do grupo
            for j in jogos:
                if re.match(rx, j["secao"]) or re.match(rx, j["bloco"]):
                    j["fase_mm"] = nome_mm
        _penaltis_grupo(tp, jogos)
        for j in jogos:   # "Rounds 1 and 6": a ida e a volta na mesma linha
            m = re.match(r"(?i)rounds?\s+(\d+)\s+and\s+(\d+)", j["secao"])
            if m and j.get("perna"):
                j["rodada"] = int(m.group(j["perna"]))
        for c in p["cruzadas"]:   # turno único: a tabela de confrontos só tem a metade de cima e não diz o mando
            pares = {(x["mandante"], x["visitante"]) for x in c}
            if not any((v, m) in pares for m, v in pares):
                for j in jogos:
                    if j.get("cruzada") and j["secao"] == c[0]["titulo"]:
                        j["obs"].append("turno único: o mando não é conhecido (a tabela de confrontos da RSSSF só tem a "
                                        "metade de cima; fica a ordem dela)")
        grupo_de = {x["clube"]: g for g, t in tabs.items() for x in t}
        for j in jogos:
            gs = {grupo_de.get(j["mandante"]), grupo_de.get(j["visitante"])}
            if len(gs) != 1 or None in gs:
                r["difs"].append(f"{f['fase']}: jogo sem grupo {j['mandante']} x {j['visitante']} ({j['data']})")
                continue
            if j.get("fase_mm"):
                j.update(fase=j["fase_mm"], grupo=gs.pop())
                r["ordem_fase"].setdefault(j["fase_mm"], o + 0.5)
                mm_extra.setdefault(j["fase_mm"], (f, o))
            else:
                j.update(fase=f["fase"], grupo=gs.pop())
            r["jogos"].append(j)
        # conferência de cada grupo: a tabela calculada dos jogos x a da RSSSF
        for g, t in tabs.items():
            pv = I.pontos_vitoria(t) or f.get("pv")
            esp = sum(x["jogos"] or 0 for x in t) // 2   # os jogos da tabela (vale com quem desistiu ou entrou no meio)
            js = [j for j in r["jogos"] if j["fase"] == f["fase"] and j["grupo"] == g]
            esperados += esp
            n_conf += min(len(js), esp)
            if len(js) > esp:
                r["difs"].append(f"{f['fase']} {g}: {len(js)} jogos para {esp} esperados")
            if pv and js and len(js) >= esp:
                calc = _tabela_pen(js, pv, f["pen"]) if f.get("pen") else I.tabela([dict(j, fase="Liga") for j in js], pv)
                for x in t:
                    cc = calc.get(x["clube"], {})
                    pub = {"jogos": x["jogos"], "vitorias": x["v"], "empates": x["e"], "derrotas": x["d"],
                           "gols_pro": x["gp"], "gols_contra": x["gc"]}
                    if any(cc.get(k) != v for k, v in pub.items()):
                        r["difs"].append(f"tabela, {f['fase']} {g}, {x['clube']}: RSSSF {pub}, jogos { {k: cc.get(k) for k in pub} }")
            elif js and len(js) < esp:
                r["obs"].append(f"{f['fase']}{' ' + g if g else ''}: {len(js)} dos {esp} jogos na RSSSF")
        grupos_fase.append((f, tabs))
    r["esperados"], r["n_conf"] = esperados, n_conf
    r["esperados_total"] = esperados + sum(1 for j in r["jogos"] if j["fase"] in (SF, TL, FI) or "Desempate" in j["fase"]
                                           or j["fase"] in mm_extra)
    r["mm_extra"] = list(mm_extra)
    _conferir_outras(tp, r, I)
    # autores
    for j in r["jogos"]:
        if j["autores"] and j["gm"] is not None:
            j["gols"], txt = I.autores(j)
            if txt and not j["gols"]:
                j["gols_texto"] = txt
    r["clf"], r["pub"] = classificacao(tp, of, grupos_fase, sem_numeros, r, I, acumulada)
    if agregada:
        r["clf"] = classificacao_agregada(tp, of, agregada, grupos_fase, r, I)
    r["n"] = len(r["clf"])
    r["pv"] = next((I.pontos_vitoria(t) for _, tabs in grupos_fase for t in tabs.values() if I.pontos_vitoria(t)), None)
    r["fases"] = fases(tp, grupos_fase, r["jogos"])
    r["formato"] = formato(tp, r, grupos_fase)
    return r


def _conferir_outras(tp: str, r: dict, I) -> None:
    """Placares RSSSF x ogol (todas as fases do calendário do ogol) e x matriz de resultados da Wikipédia."""
    og = [j for j in F.ogol(tp)]
    if og and r["jogos"]:
        outro = I.casar(r["jogos"], og)
        ok = dif = 0
        for j in r["jogos"]:
            x = outro.get(id(j))
            if x and not j.get("awd"):
                if (x["gm"], x["gv"]) == (j["gm"], j["gv"]):
                    ok += 1
                else:
                    dif += 1
                    r["difs"].append(f"{j['data']} {j['mandante']} {j['gm']}-{j['gv']} {j['visitante']} (ogol {x['gm']}-{x['gv']})")
        r["conf"]["ogol"] = (ok, dif)
    wr = F.wiki_resultados(tp)
    if wr and r["jogos"]:
        ok = dif = 0
        for j in r["jogos"]:
            w = wr.get((j["mandante"], j["visitante"]))
            if w is None or j.get("awd") or j["fase"] not in (P1, "Fase regular"):
                continue
            if w == (j["gm"], j["gv"]):
                ok += 1
            else:
                dif += 1
                r["difs"].append(f"{j['data']} {j['mandante']} {j['gm']}-{j['gv']} {j['visitante']} (Wikipédia {w[0]}-{w[1]})")
        r["conf"]["Wikipédia"] = (ok, dif)


def _penaltis_grupo(tp: str, jogos: list[dict]) -> None:
    """Os empates decididos nos pênaltis nos grupos ("[5-4 pen]", "[7-7 pen, CNXD Ha Noi won]", "[So CN TP.HCM won on
    pen]"): pm/pv quando a RSSSF dá o placar; o vencedor em "pen_vencedor"."""
    for j in jogos:
        txt = j.get("obs_fonte") or ""
        if j["gm"] != j["gv"] or not re.search(r"(?i)\bpen\b", txt):
            continue
        m = PEN.search(txt)
        if m:
            j["pm"], j["pv"] = int(m.group(1)), int(m.group(2))
        w = re.search(r"(?i)([^\[,]+?)\s+won\b", txt)
        if w:
            j["pen_vencedor"] = F._c(w.group(1).strip(), tp)
        elif m and j["pm"] != j["pv"]:
            j["pen_vencedor"] = j["mandante"] if j["pm"] > j["pv"] else j["visitante"]


def _tabela_pen(js: list[dict], pv: int, modo: str) -> dict[str, dict]:
    """A tabela dos jogos com o empate decidido nos pênaltis contando como vitória e derrota (os pontos da vitória); com
    modo "com_gol", um gol a mais para o vencedor e um a menos (contra) para o perdedor (1985)."""
    t = defaultdict(lambda: {"jogos": 0, "vitorias": 0, "empates": 0, "derrotas": 0, "gols_pro": 0, "gols_contra": 0, "pontos": 0})
    for j in js:
        venc = j.get("pen_vencedor")
        for c, gp, gc in ((j["mandante"], j["gm"], j["gv"]), (j["visitante"], j["gv"], j["gm"])):
            x = t[c]
            x["jogos"] += 1
            if venc and modo == "com_gol":
                gp, gc = (gp + 1, gc) if c == venc else (gp, gc + 1)
            x["gols_pro"] += gp
            x["gols_contra"] += gc
            ganhou = gp > gc if not venc else c == venc
            perdeu = gp < gc if not venc else c != venc
            x["vitorias" if ganhou else "derrotas" if perdeu else "empates"] += 1
            x["pontos"] += pv if ganhou else 0 if perdeu else 1
    return t


def classificacao_agregada(tp: str, of: dict, agregada: list[dict], grupos_fase: list, r: dict, I) -> list[dict]:
    """A classificação final pela tabela agregada da RSSSF (todas as fases, o empate nos pênaltis como empate), conferida
    com os jogos de todas as fases."""
    camp = of["campeao"]
    pv = I.pontos_vitoria(agregada) or 2
    calc = I.tabela([dict(j, fase="Liga") for j in r["jogos"]], pv)
    for x in agregada:
        cc = calc.get(x["clube"], {})
        pub = {"jogos": x["jogos"], "vitorias": x["v"], "empates": x["e"], "derrotas": x["d"], "gols_pro": x["gp"],
               "gols_contra": x["gc"]}
        if any(cc.get(k) != v for k, v in pub.items()):
            r["difs"].append(f"tabela agregada, {x['clube']}: RSSSF {pub}, jogos { {k: cc.get(k) for k in pub} }")
    ultima = {}
    for f, tabs in grupos_fase:
        for g, t in tabs.items():
            for x in t:
                ultima[x["clube"]] = f"{f['fase'].lower()}{', ' + g if g else ''}" + (f", {x['pos']}º" if x["pos"] else "")
    for j in r["jogos"]:
        if j["fase"] in (SF, TL, FI):
            for c in (j["mandante"], j["visitante"]):
                ultima[c] = j["fase"].lower()
    clf = []
    for i, x in enumerate(agregada, 1):
        caiu = re.search(r"(?i)relegat", x.get("obs_bruta") or "")
        ajuste = x["pontos"] - (pv * x["v"] + x["e"])
        clf.append({"posicao": i, "clube": x["clube"], "jogos": x["jogos"], "vitorias": x["v"], "empates": x["e"],
                    "derrotas": x["d"], "gols_pro": x["gp"], "gols_contra": x["gc"], "pontos": x["pontos"],
                    "ajuste_pontos": ajuste or "",
                    "situacao": "campeao" if x["clube"] == camp else "rebaixado" if caiu else "",
                    "fonte": "RSSSF (a tabela agregada de todas as fases, \"Aggregate Table\")",
                    "observacao": ultima.get(x["clube"], "")})
    if camp and clf[0]["clube"] != camp:
        r["difs"].append(f"o campeão da lista ({camp}) não é o 1º da tabela agregada ({clf[0]['clube']})")
    r["obs"] = [o for o in r["obs"] if not o.startswith("classificação:")]
    r["obs"].append("classificação: a tabela agregada da RSSSF (todas as fases; o empate decidido nos pênaltis conta como "
                    "empate, a ordem pela fase alcançada)" + ("; os pontos dos grupos com pênaltis seguem as notas da RSSSF"
                                                              if any(f.get("pen") for f in FASES[tp]) else ""))
    return clf


def _vencedor_serie(js: list[dict], I) -> tuple[str, str] | None:
    """(vencedor, perdedor) do confronto: no jogo único, pelo placar ou pelos pênaltis; na ida e volta, pelo agregado e
    pelos pênaltis da volta."""
    if not js:
        return None
    a, b = js[0]["mandante"], js[0]["visitante"]
    if len(js) == 1:
        v = I.vencedor(js[0])
        return (v, b if v == a else a) if v else None
    ga = sum(j["gm"] if j["mandante"] == a else j["gv"] for j in js)
    gb = sum(j["gv"] if j["mandante"] == a else j["gm"] for j in js)
    if ga != gb:
        return (a, b) if ga > gb else (b, a)
    ult = js[-1]
    if ult["pm"] is not None:
        v = ult["mandante"] if ult["pm"] > ult["pv"] else ult["visitante"]
        return v, b if v == a else a
    return None


def _chave_eliminados(tabs: dict[str, list[dict]], resto: list[dict], linha_de: dict | None = None,
                      jogos: list[dict] | None = None, fase: str = "", fases_grupo: set | None = None, pv: int = 3):
    """A ordem dos eliminados numa mesma fase (D-263, D-247, D-268, D-295; recado da revisão de 02/01/2027, RC5-597): de
    um grupo só, a ordem da tabela da fase (os pontos e o desempate oficial; D-74); de grupos diferentes, sem isento, pela
    campanha toda (as tabelas de todas as fases de grupos e de liga que jogaram e os jogos dos mata-matas que todos
    jogaram), com isento (um deles sem uma fase que outro jogou), pela fase em que saíram (D-268); depois o saldo e os
    gols pró, por jogo quando os grupos têm tamanhos diferentes (D-247; com o mesmo tamanho, os números crus). A posição
    no grupo só desempata."""
    de = {id(x): g for g, t in tabs.items() for x in t}
    grupos = {de[id(x)] for x in resto}
    if len(grupos) <= 1:
        return lambda x: (x["pos"] or 99,)
    por_jogo = len({len(tabs[g]) for g in grupos}) > 1
    camp = {}
    if linha_de is not None and jogos is not None:
        cs = [x["clube"] for x in resto]
        fases_de = {c: tuple(f["fase"] for f, _, _ in linha_de.get(c, [])) for c in cs}
        isento = len(set(fases_de.values())) > 1
        mm = set()
        if not isento:
            for fm in {j["fase"] for j in jogos} - (fases_grupo or set()):
                lados = {c for j in jogos if j["fase"] == fm for c in (j["mandante"], j["visitante"])}
                if all(c in lados for c in cs):
                    mm.add(fm)
        for c in cs:
            ls = [x for f, _, x in linha_de.get(c, []) if not isento or f["fase"] == fase]
            if not ls or any(x[k] is None for x in ls for k in ("jogos", "pontos", "gp", "gc")):
                camp = {}
                break
            jg, pt, gp, gc = (sum(x[k] for x in ls) for k in ("jogos", "pontos", "gp", "gc"))
            for j in jogos:
                if j["fase"] in mm and c in (j["mandante"], j["visitante"]) and j["gm"] is not None:
                    g1, g2 = (j["gm"], j["gv"]) if j["mandante"] == c else (j["gv"], j["gm"])
                    jg, gp, gc, pt = jg + 1, gp + g1, gc + g2, pt + (pv if g1 > g2 else 1 if g1 == g2 else 0)
            camp[c] = (jg, pt, gp, gc)

    def chave(x: dict) -> tuple:
        jg, pt, gp, gc = camp.get(x["clube"]) or (x["jogos"], x["pontos"], x["gp"], x["gc"])
        n = (jg or 1) if por_jogo else 1
        return (-(pt or 0) / n, -((gp or 0) - (gc or 0)) / n, -(gp or 0) / n, x["pos"] or 99)
    return chave


def classificacao(tp: str, of: dict, grupos_fase: list, sem_numeros: dict, r: dict, I,
                  acumulada: dict | None = None) -> tuple[list, list]:
    camp = of["campeao"]
    jogos = r["jogos"]
    topo, notas = [], {}

    def series(fase: str) -> list[list[dict]]:
        por = defaultdict(list)
        for j in jogos:
            if j["fase"] == fase:
                por[frozenset((j["mandante"], j["visitante"]))].append(j)
        return list(por.values())

    for fase, nomes in ((FI, ("campeão", "vice")), (DT, ("campeão (desempate do título)", "vice (desempate do título)")),
                        (TL, ("3º lugar", "4º lugar"))):
        for s in series(fase):
            res = _vencedor_serie(s, I)
            if res:
                for c, nome in zip(res, nomes):
                    if c not in topo:
                        topo.append(c)
                        notas[c] = nome
    for fase, nome in ((SF, "semifinalista"), ("Quartas de final", "quartas de final")):   # as quartas: wiki_fases
        for s in series(fase):
            res = _vencedor_serie(s, I)
            if res and res[1] not in topo:
                topo.append(res[1])
                notas[res[1]] = nome
    if camp and topo and topo[0] != camp:
        r["difs"].append(f"o campeão da lista ({camp}) não é o vencedor da final ({topo[0]})")
    pub, linha_de = [], defaultdict(list)
    for f, tabs in grupos_fase:
        for g, t in tabs.items():
            for x in t:
                pub.append({"fase": f["fase"], "grupo": g, "posicao": x["pos"], "nome_fonte": x["nome"], "clube": x["clube"],
                            "jogos": x["jogos"], "vitorias": x["v"], "empates": x["e"], "derrotas": x["d"],
                            "gols_pro": x["gp"], "gols_contra": x["gc"], "pontos": x["pontos"],
                            "fonte": f"RSSSF ({L.ARQUIVO[tp][:-5]}: {f['fase']}{', ' + g if g else ''})"})
                linha_de[x["clube"]].append((f, t, x))
    acum_de = {}
    for fase_ac, t_ac in (acumulada or {}).items():   # 1995/96: a ordem e os números da tabela acumulada
        for x in sorted(t_ac, key=lambda y: y["pos"] or 99):
            if x["clube"] not in topo:
                topo.append(x["clube"])
            acum_de[x["clube"]] = (t_ac, x)
            notas.setdefault(x["clube"], f"{fase_ac.lower()} (a tabela final da RSSSF, com os pontos das duas fases)")
    ordem = list(topo)
    ordem_fases = list(enumerate(reversed(grupos_fase)))   # "ordem_clf": a posição entre as fases (o padrão é a da página, da última para a primeira)
    for f, tabs in [ft for _, ft in sorted(ordem_fases, key=lambda kft: kft[1][0].get("ordem_clf", kft[0]))]:
        resto = [x for t in tabs.values() for x in t if x["clube"] not in ordem]
        resto.sort(key=_chave_eliminados(tabs, resto, linha_de, jogos, f["fase"], {f_["fase"] for f_, _ in grupos_fase},
                                         next((I.pontos_vitoria(t) for t in tabs.values() if I.pontos_vitoria(t)), None) or 3))
        for x in resto:
            ordem.append(x["clube"])
            notas.setdefault(x["clube"], f"{f['fase'].lower()}" + (f", {x['pos']}º no grupo" if x["pos"] and f["tipo"] == "grupos" else ""))
    for g, nomes in sem_numeros.items():
        for c in nomes:
            if c not in ordem:
                ordem.append(c)
                notas[c] = f"fase regional ({g}; a RSSSF não tem os resultados)"
    if tp in ORDEM_FINAL:
        assert sorted(c for c, _ in ORDEM_FINAL[tp]) == sorted(ordem), (tp, sorted(ordem))
        ordem = [c for c, _ in ORDEM_FINAL[tp]]
        notas.update(dict(ORDEM_FINAL[tp]))
    clf = []
    for i, c in enumerate(ordem, 1):
        ls = linha_de.get(c, [])
        if c in acum_de:   # os números da tabela acumulada (as duas fases), sem somar de novo
            ls = [(None, acum_de[c][0], acum_de[c][1])]
        soma = lambda k: sum(x[k] for _, _, x in ls) if ls and all(x[k] is not None for _, _, x in ls) else None
        ajuste = 0
        for _, t, x in ls:
            if "ajuste" in x:   # o ajuste dado pela fonte (wiki_fases: "adjust_points")
                ajuste += x["ajuste"]
                continue
            pv = I.pontos_vitoria(t) or next((f_["pv"] for f_, tabs_ in grupos_fase for t_ in tabs_.values()
                                                if t_ is t and f_.get("pv")), None)
            if pv and x["v"] is not None and x["pontos"] is not None:
                ajuste += x["pontos"] - (pv * x["v"] + I.PE(pv) * x["e"])
        if ajuste:
            r["obs"].append(f"{c}: {ajuste:+d} ponto(s) nas tabelas da RSSSF (punição ou bônus)")
        caiu = c in REBAIXADOS.get(tp, ()) or any(re.search(r"(?i)\brelegated\b|demot", x.get("obs_bruta") or x.get("obs") or "")
                                                  for _, _, x in ls)
        clf.append({"posicao": i, "clube": c, "jogos": soma("jogos"), "vitorias": soma("v"), "empates": soma("e"),
                    "derrotas": soma("d"), "gols_pro": soma("gp"), "gols_contra": soma("gc"), "pontos": soma("pontos"),
                    "ajuste_pontos": ajuste or "", "situacao": "campeao" if camp and c == camp else "rebaixado" if caiu else "",
                    "fonte": "RSSSF (a tabela acumulada das duas fases)" if c in acum_de else
                    "RSSSF (fases somadas; a ordem pela final e pela fase alcançada)" if tp not in ORDEM_FINAL else
                    "RSSSF (fases somadas; a ordem pelas fases, ORDEM_FINAL)",
                    "observacao": notas.get(c, "")})
    fases_mm = {j["fase"] for j in jogos}
    if FI in fases_mm:
        txt = "campeão e vice pela final, " + ("3º e 4º pela disputa do 3º lugar, " if TL in fases_mm else "") + \
              ("os semifinalistas, " if SF in fases_mm and TL not in fases_mm else "") + "depois cada fase"
    elif DT in fases_mm:
        txt = "campeão e vice pelo desempate do título, depois cada fase"
    elif acum_de:
        txt = "os 4 primeiros pela tabela acumulada do quadrangular final, depois a fase regular"
    else:
        txt = "cada fase"
    if tp in ORDEM_FINAL:
        txt = "a fase do título, os dois que desistiram dela e a fase do rebaixamento (ORDEM_FINAL)"
    regra = "" if tp in ORDEM_FINAL else (", da última para a primeira (a fase alcançada); entre os eliminados na mesma "
                                          "fase, pelos pontos dela (por jogo quando vêm de grupos de tamanhos diferentes), "
                                          "saldo e gols pró")
    r["obs"].append(f"classificação: {txt}{regra}" +
                    ("; os números somam as tabelas das fases de grupos (sem o mata-mata)" if len(grupos_fase) > 1 or FI in fases_mm
                     else ""))
    return clf, pub


def fases(tp: str, grupos_fase: list, jogos: list) -> list[tuple]:
    saida = []
    tabs_de = {f["fase"]: (f, tabs) for f, tabs in grupos_fase}
    for f in FASES[tp]:
        if f["fase"] in tabs_de:
            _, tabs = tabs_de[f["fase"]]
            ng = len(tabs) + (len(_SEM.get(tp, ())) if f["fase"] == "Fase regional" else 0)
            saida.append((f["fase"], "liga" if f["tipo"] == "liga" else "grupos", "pontos_corridos", "" if f["tipo"] == "liga" else ng))
            for fm in sorted({j["fase"] for j in jogos if j.get("fase_mm") and j["fase"] == j["fase_mm"]}):
                if any(j["fase"] == fm and j.get("fase_mm") for j in jogos) and f.get("secoes_mm") and fm in f["secoes_mm"].values():
                    saida.append((fm, "mata_mata", "jogo_unico", ""))
        else:
            js = [j for j in jogos if j["fase"] == f["fase"]]
            if js:
                saida.append((f["fase"], "mata_mata", "ida_volta" if any(j["perna"] for j in js) else "jogo_unico", ""))
    return saida


_SEM: dict = {}


FORMATO = {
    "1979/80": "dois grupos (7 e 8 clubes; só as tabelas) e o quadrangular final dos 2 primeiros de cada grupo",
    "1995/96": "fase regular de 14 clubes e o quadrangular final dos 4 primeiros (turno e returno duplo), com os pontos "
               "acumulados",
    "2011/12": "primeira fase em dois grupos (7 e 8 clubes; só as tabelas), o jogo pelo 4º lugar de cada grupo, a fase do "
               "título (6 clubes; 2 desistiram) e a fase do rebaixamento (7 clubes), só com as tabelas",
    "2013": "primeira fase em dois grupos de 8 em Damasco e a fase final dos 2 primeiros de cada grupo, em turno único",
    "2014": "primeira fase em dois grupos de 9 em Damasco, a fase final dos 3 primeiros de cada grupo em turno único (com "
            "bônus pela posição no grupo) e o desempate do título",
    "2014/15": "primeira fase em dois grupos de 9 e a fase final dos 3 primeiros de cada grupo em turno único (com bônus "
               "pela posição no grupo)",
    "2015/16": "primeira fase em dois grupos (9 e 10 clubes; o Umayya desistiu do grupo 1) e a fase final dos 3 primeiros "
               "de cada grupo em turno único, em Latáquia (com bônus pela posição no grupo)",
    "2024/25": "fase regular de 12 clubes em turno único e o quadrangular final dos 4 primeiros em turno único (com bônus "
               "pela posição na fase regular), sem rebaixamento",
}


def formato(tp: str, r: dict, grupos_fase: list) -> str:
    return FORMATO[tp]
