"""Temporadas da liga do Iêmen em fases, pela página da RSSSF. Cópia do coleta/syr-1/parte2.py (o mesmo mecanismo, que
veio do coleta/bhr-1/parte2.py, do coleta/vie-1/parte2.py e do coleta/jor-1/parte2.py).

- 1990/91: a primeira liga do Iêmen unificado, em 4 grupos de 8 (só as tabelas), os campeões dos grupos nas
  semifinais, a disputa do 3º lugar e a final, em ida e volta.
- 1999/2000: dois grupos de 8 (com os jogos), as semifinais, a disputa do 3º lugar e a final em ida e volta; a
  repescagem dos dois últimos de cada grupo ("Relegation Playoffs") fica de fora.
- 2019/20 (YFA Tournament, decisão do Guilherme de 23/12/2026: oficial, em duas fases): a fase classificatória regional
  (8 grupos por cidade, de julho a outubro de 2019, só as tabelas, e os desempates do 1º lugar de três grupos, sem a
  data) e a fase final em Seiyun (dois grupos de 4, só as tabelas; as semifinais e a final, com a data).
- 2021: dois grupos (em Seiyun e em Ataq; os três clubes de Áden foram excluídos depois de faltar aos dois primeiros
  jogos, e os jogos deles anulados), as semifinais, a disputa do 3º lugar e a final; a repescagem entre os últimos dos
  grupos ("Relegation Playoff") fica de fora.
- 2023/24: dois grupos (o Al-Saqr e o Al-Taliya de Taiz excluídos, os jogos anulados) e o "Golden Square" dos 2
  primeiros de cada grupo: as semifinais em ida e volta, a disputa do 3º lugar e a final.

Cada temporada tem em FASES as suas fases, na ordem: o nome, o tipo ("grupos", "liga" ou "mata_mata") e o trecho da
página (do título "ini" até o título "fim", sem contar as linhas de índice com "|"). O trecho é lido com
ler_rsssf.pagina(tp, trecho). Opções: "tabela" (a tabela do trecho que confere os jogos, pelo começo do título; o padrão
é a última), "pv" (pontos por vitória quando o bônus esconde), "secoes_mm" (título da seção -> fase de mata-mata dentro
do trecho: os desempates de grupo de 2019/20).
Classificação: campeão e vice pela final, o 3º e o 4º pela disputa do 3º lugar, os semifinalistas, depois cada fase,
da última para a primeira (D-02, D-263): entre os eliminados na mesma fase, pelos pontos da última fase de liga que todos
jogaram (D-268), por jogo só quando vêm de grupos de tamanhos diferentes (D-247), depois o saldo e os gols pró; num grupo
só, a ordem da tabela. A posição no grupo antes dos pontos (a opção C da D-247) foi recusada. Os números somam as tabelas
das fases de grupos (sem o mata-mata).

Uso: chamado pelo importar.py (edicao(of, I), com I o módulo do importar).
"""
from __future__ import annotations

import re
import sys
from collections import defaultdict
from functools import cmp_to_key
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
    "1990/91": [
        {"fase": P1, "tipo": "grupos", "ini": "First Stage", "fim": "Semifinals"},
        {"fase": SF, "tipo": "mata_mata", "ini": "Semifinals", "fim": "Third Place Playoff"},
        {"fase": TL, "tipo": "mata_mata", "ini": "Third Place Playoff", "fim": "Final"},
        {"fase": FI, "tipo": "mata_mata", "ini": "Final", "fim": "1989/90 (North"},
    ],
    "1999/00": [
        {"fase": P1, "tipo": "grupos", "ini": "Group Stage", "fim": "Championship Playoff"},
        {"fase": SF, "tipo": "mata_mata", "ini": "Semifinals", "fim": "Third Place Playoff"},
        {"fase": TL, "tipo": "mata_mata", "ini": "Third Place Playoff", "fim": "Championship Final"},
        {"fase": FI, "tipo": "mata_mata", "ini": "Championship Final", "fim": "Al-Ahli Sana champions"},
    ],
    "2019/20": [
        {"fase": "Fase classificatória", "tipo": "grupos", "ini": "Qualifying Stage", "fim": "Final Tournament",
         "secoes_mm": {r"(?i)^playoff$": "Desempate do 1º lugar do grupo"}},
        {"fase": FF, "tipo": "grupos", "ini": "Final Tournament", "fim": "Semifinals"},
        {"fase": SF, "tipo": "mata_mata", "ini": "Semifinals", "fim": "Final [Jan 26"},
        {"fase": FI, "tipo": "mata_mata", "ini": "Final [Jan 26", "fim": "NB: Sha'ab Hadramaut"},
    ],
    "2021": [
        {"fase": P1, "tipo": "grupos", "ini": "Group Stage", "fim": "Relegation Playoff"},
        {"fase": SF, "tipo": "mata_mata", "ini": "Semifinals", "fim": "Third Place Match"},
        {"fase": TL, "tipo": "mata_mata", "ini": "Third Place Match", "fim": "Final [Nov 17"},
        {"fase": FI, "tipo": "mata_mata", "ini": "Final [Nov 17", "fim": "Aden Premier League 2021/22"},
    ],
    "2023/24": [
        {"fase": P1, "tipo": "grupos", "ini": "Group Stage", "fim": "Championship Playoff (Al-Murabae"},
        {"fase": SF, "tipo": "mata_mata", "ini": "Semifinals", "fim": "Third Place Match"},
        {"fase": TL, "tipo": "mata_mata", "ini": "Third Place Match", "fim": "Final [Feb 11"},
        {"fase": FI, "tipo": "mata_mata", "ini": "Final [Feb 11", "fim": "Sanaa League 2023"},
    ],
}
# a ordem final inteira, quando ela não segue as fases (nenhuma)
ORDEM_FINAL: dict = {}
# rebaixados que a tabela não marca
# temporada -> {clube: a prova}
_U4 = ("entre os 4 últimos do grupo, jogou a 2ª divisão de 1991/92 (RSSSF yemen91: \"top-4 of each group played first "
       "level 1991/92; bottom-4 of each group played 2nd level 1991/92\"; rebaixado como na D-113)")
REBAIXADOS: dict = {
    "1990/91": {c: _U4 for c in ("Al-Taliya de Taiz", "Al-Khanfar", "Al-Ahli de Ghayl Ba Wazir", "Al-Najma de Dhamar",
                                 "Al-Ahli de Taiz", "Al-Mukalla", "Al-Saqr", "Al-Taliya de Lahij",
                                 "Al-Ahli de Hodeida", "Shabab Al-Jeel", "Al-Jeel Al-Saeid", "Al-Shabab de Hodeida",
                                 "Al-Ittihad de Ibb", "Al-Majd de Sanaa", "Al-Sharara", "Al-Siham")},
    "1999/00": {"Al-Sharara": "perdeu a repescagem (\"Sharara 0-3 Sha'ab S\"; \"Al-Sharara and Shamsan relegated\", "
                              "RSSSF yemen00)",
                "Shamsan": "perdeu a repescagem (\"Hassan 2-1 Shamsan\"; \"Al-Sharara and Shamsan relegated\", RSSSF "
                           "yemen00)"},
    "2021": {"Shabab Al-Jeel": "perdeu a repescagem nos pênaltis (\"Shabab al-Jeel 2-2 Sha'ab Ibb [3-4 pen]\"; "
                               "\"NB: Shabab al-Jeel relegated\", RSSSF yemen2022)"},
}
# temporadas com a segunda fase de pontos acumulados pelo mecanismo do Kuwait (nenhuma: 1995/96 usa "clf")
ACUMULADAS: dict[str, list[dict]] = {}
# o título do grupo, na coluna 0 ("Group 1 (North)", "Group 3a (Central; ...)", "Northern Group")
# o título do grupo, na coluna 0 ("Group A", "Group 1 [all matches at ...]", "Group Aden 1", "Group Hudaydah")
GRUPO = re.compile(r"^Group\s+([A-Za-z0-9]+(?: [0-9])?)\s*(?:\[.*)?$")
PT = {"North": "Norte", "South": "Sul", "Central": "Centro", "Northern": "Norte", "Southern": "Sul", "Baghdad": "Bagdá",
      "Western": "Oeste", "Euphrates": "Eufrates"}
# 1988/89, grupo de Bagdá: vitórias e empates divididos ("8/6 3/0": 8 vitórias por 2 gols ou mais, que valiam 3
# pontos, e 6 que valiam 2; 3 empates ganhos nos pênaltis, que valiam 1, e 0 perdidos)
DIVIDIDA = re.compile(r"^(\s*\d+\.\S.*?\s+\d+)\s+(\d+)/(\d+)\s+(\d+)/(\d+)\s+(\d+)(\s+\d+-\s*\d+\s+\d+.*)$")
PEN = re.compile(r"(\d+)-(\d+)\s*pen", re.I)


def _grupo(linha: str) -> str | None:
    if linha[:1].isspace() or "|" in linha:
        return None
    m = GRUPO.match(linha.rstrip())
    return f"Grupo {m.group(1)}" if m else None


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
    r["obs"] += [v for k, v in I.TABELA_RSSSF.items() if k == tp or k.startswith(tp + "#")]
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
        for nome_, ob_ in F.excluidos(tp, p):   # "-.Al-Tilal (Aden)   excluded after two no-shows" (2021, 2023/24)
            txt_ = f"{f['fase']}: {nome_} fora da tabela (RSSSF: \"{ob_}\"; os jogos dele foram anulados)"
            if txt_ not in r["obs"]:
                r["obs"].append(txt_)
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
    for f in FASES[tp]:
        if f["tipo"] == "grupos":
            I.mesmo_mando(r["jogos"], r, f["fase"])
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


def _ordem_eliminados(clubes: list[str], grupos_fase: list) -> list[str]:
    """Os eliminados na mesma fase (D-02, D-263), pela última fase de liga que todos eles jogaram (D-268): num grupo só,
    a ordem da tabela; entre grupos, os pontos (por jogo, com o saldo e os gols pró por jogo, só quando os grupos têm
    tamanhos diferentes, D-247), depois o saldo e os gols pró (também no mesmo grupo, D-295, RC5-674: a ordem da tabela
    só quando empatam em tudo). A posição no grupo antes dos pontos (opção C da D-247) foi recusada. Cópia do coleta/kuw-1/parte2.py."""
    for _, tabs in reversed(grupos_fase):
        linha = {x["clube"]: (g, x, len(t)) for g, t in tabs.items() for x in t}
        if clubes and all(c in linha for c in clubes):
            break
    else:
        return list(clubes)
    grupos = {linha[c][0] for c in clubes}
    por_jogo = len({linha[c][2] for c in clubes}) > 1

    def val(c, k):
        x = linha[c][1]
        v = (x["pontos"] or 0) if k == "p" else ((x["gp"] or 0) - (x["gc"] or 0)) if k == "s" else (x["gp"] or 0)
        return v / (x["jogos"] or 1) if por_jogo else v

    def cmp(a, b):
        if len(grupos) > 1 and val(a, "p") != val(b, "p"):
            return -1 if val(a, "p") > val(b, "p") else 1
        if len(grupos) > 1:   # D-295 (RC5-674): o saldo e os gols pró antes da ordem do grupo, também no mesmo grupo
            for k in ("s", "g"):
                if val(a, k) != val(b, k):
                    return -1 if val(a, k) > val(b, k) else 1
        return (linha[a][1]["pos"] or 99) - (linha[b][1]["pos"] or 99)

    return sorted(clubes, key=cmp_to_key(cmp))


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
        # os perdedores (sem a disputa do 3º lugar), pela última fase de liga que todos jogaram (D-268)
        fora_ = [res[1] for s in series(fase) if (res := _vencedor_serie(s, I)) and res[1] not in topo]
        for c in _ordem_eliminados(fora_, grupos_fase):
            topo.append(c)
            notas[c] = nome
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
        lin = {x["clube"]: x for x in resto}
        for x in [lin[c] for c in _ordem_eliminados(list(lin), [(f, tabs)])]:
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
                    "observacao": "; ".join(x for x in (notas.get(c, ""), "rebaixado: " + REBAIXADOS[tp][c]
                                                         if c in REBAIXADOS.get(tp, {}) else "") if x)})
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
    r["obs"].append(f"classificação: {txt}, da última para a primeira; entre os eliminados na mesma fase, pelos pontos da "
                    "última fase de liga que todos jogaram (por jogo só entre grupos de tamanhos diferentes), depois o saldo e "
                    "os gols pró, também no mesmo grupo (num grupo só, a ordem da tabela)" +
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
    "1990/91": "4 grupos de 8 em turno e returno (só as tabelas), as semifinais, a disputa do 3º lugar e a final dos "
               "campeões dos grupos, em ida e volta",
    "1999/00": "dois grupos de 8 em turno e returno e o playoff do título dos 2 primeiros de cada grupo (semifinais, "
               "disputa do 3º lugar e final, em ida e volta)",
    "2019/20": "fase classificatória regional em 8 grupos por cidade (só as tabelas; desempates do 1º lugar em três "
               "grupos) e a fase final em Seiyun: dois grupos de 4 (só as tabelas), as semifinais e a final",
    "2021": "dois grupos (7 clubes em Seiyun, 7 em Ataq; os três de Áden excluídos) em turno e returno, as semifinais, a "
            "disputa do 3º lugar e a final, em Seiyun",
    "2023/24": "dois grupos de 7 (um excluído em cada) em turno e returno e o \"Golden Square\" dos 2 primeiros de cada "
               "grupo: as semifinais em ida e volta, a disputa do 3º lugar e a final",
}


def formato(tp: str, r: dict, grupos_fase: list) -> str:
    return FORMATO[tp]
