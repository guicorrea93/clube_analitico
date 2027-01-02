"""Temporadas da liga do Kuwait em fases, pela página da RSSSF (cópia adaptada do coleta/vie-1/parte2.py, o mesmo
mecanismo): grupos, segunda fase e mata-mata (1991/92, 1993/94, 1995/96, 1996/97, 1998/99, 1999/2000, 2003/04, 2004/05,
2020/21; FASES) e a fase regular com o grupo do título e o do rebaixamento de pontos acumulados (2022/23 a 2025/26;
ACUMULADAS).

Cada temporada tem em FASES as suas fases, na ordem: o nome, o tipo ("grupos", "liga" ou "mata_mata") e o trecho da
página (do título "ini" até o título "fim", sem contar as linhas de índice com "|"). O trecho é lido com
ler_rsssf.pagina(tp, trecho). Com "grupo", o trecho inteiro é um grupo da fase (a segunda fase de 1999/2000, 2004/05 e
2020/21 vem em trechos separados, um por grupo, com os títulos da RSSSF). Classificação: o mata-mata (final, 3º lugar,
semifinais, disputas do 5º e do 7º lugar, quartas), depois cada fase, da última para a primeira (D-02, D-263): entre os
eliminados na mesma fase, pela campanha toda (D-295, 30/12/2026: todos os jogos da edição, sem os pontos de bônus da
primeira fase, com os mata-matas que todos jogaram), por jogo só quando vêm de grupos de tamanhos diferentes (D-247),
depois o saldo e os gols pró (a ordem da tabela só desempata; com isento, a última fase de liga que todos jogaram, D-268);
a tabela da última fase, num grupo só, vale como está (D-74); os grupos em sequência (o do título acima do do
rebaixamento ou do 5º ao 8º) contam como fases. A posição no grupo antes dos pontos (a opção C da
D-247) foi recusada. Os números somam as tabelas das fases de grupos.

Casos:
- 1995/96: da segunda fase (o hexagonal, com os pontos de bônus da primeira) a RSSSF só tem as rodadas 7 a 10, sem data e
  noutro formato ("Kazma 2 (B Hajji, C Branco) Kheetan 0", os autores abreviados entre parênteses): _jogos_1996;
- 2003/04 e 1996/97: semifinais de ida e volta; empate no agregado decidido pelos gols fora de casa (2003/04: o Salmiya
  passou pelo Al-Arabi, 2-1 fora e 0-1 em casa);
- 2020/21: a "First League" (os 5 últimos da fase de classificação, numerados de 1 a 5 e "Promoted") é a 2ª divisão
  da temporada seguinte e fica de fora; os 11º a 15º saem da fase de classificação;
- 2025/26: a RSSSF só tem as tabelas; os jogos vêm do ogol (a fase regular nas rodadas R1 a R18, a segunda fase sem
  rodada), o grupo de cada jogo pelos dois clubes.

Uso: chamado pelo importar.py (edicao(of, I) e edicao_acumulada(of, I), com I o módulo do importar).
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

SF, TL, FI, QF = "Semifinais", "Disputa do 3º lugar", "Final", "Quartas de final"
SF2, RP = "Segunda fase", "Repescagem do rebaixamento"
SF58, Q5, Q7 = "Semifinais do 5º ao 8º lugar", "Disputa do 5º lugar", "Disputa do 7º lugar"
GT, GR = "Grupo do título", "Grupo do rebaixamento"
FASES: dict[str, list[dict]] = {
    "1991/92": [
        {"fase": "Primeira fase", "tipo": "grupos", "ini": "Group Stage", "fim": "Championship Playoff"},
        {"fase": SF, "tipo": "mata_mata", "ini": "Semifinals", "fim": "Third Place Match"},
        {"fase": TL, "tipo": "mata_mata", "ini": "Third Place Match", "fim": "Final ["},
        {"fase": FI, "tipo": "mata_mata", "ini": "Final [", "fim": "Relegation Playoffs"},
        {"fase": RP, "tipo": "mata_mata", "ini": "Relegation Playoffs", "fim": "Relegated:"},
    ],
    "1993/94": [
        {"fase": "Primeira fase", "tipo": "grupos", "ini": "Final Tables:", "fim": "Third Place Match"},
        {"fase": TL, "tipo": "mata_mata", "ini": "Third Place Match", "fim": "Final ["},
        {"fase": FI, "tipo": "mata_mata", "ini": "Final [", "fim": "Cup 1994"},
    ],
    "1995/96": [
        {"fase": "Primeira fase", "tipo": "liga", "ini": "Merge League Final Table", "fim": "Championship Playoff"},
        {"fase": SF2, "tipo": "liga", "ini": "Championship Playoff", "fim": "Cup 1996", "jogos_1996": True},
    ],
    "1996/97": [
        {"fase": "Primeira fase", "tipo": "liga", "ini": "First Stage", "fim": "Semifinals"},
        {"fase": SF, "tipo": "mata_mata", "ini": "Semifinals", "fim": "Third Place Match"},
        {"fase": TL, "tipo": "mata_mata", "ini": "Third Place Match", "fim": "Final ["},
        {"fase": FI, "tipo": "mata_mata", "ini": "Final [", "fim": "Cup 1997"},
    ],
    "1998/99": [
        {"fase": "Primeira fase", "tipo": "liga", "ini": "First Stage", "fim": "Second Stage:"},
        {"fase": SF2, "tipo": "grupos", "ini": "Second Stage:", "fim": "Championship Playoffs"},
        {"fase": QF, "tipo": "mata_mata", "ini": "Quarterfinals", "fim": "Semifinals"},
        {"fase": SF, "tipo": "mata_mata", "ini": "Semifinals", "fim": "Third Place Match"},
        {"fase": TL, "tipo": "mata_mata", "ini": "Third Place Match", "fim": "Championship Final"},
        {"fase": FI, "tipo": "mata_mata", "ini": "Championship Final", "fim": "Kuwait Emir Cup"},
    ],
    "1999/00": [
        {"fase": "Primeira fase", "tipo": "liga", "ini": "Table:", "fim": "Premier League (Championship Playoff)"},
        {"fase": SF2, "tipo": "grupos", "grupo": GT, "ini": "Premier League (Championship Playoff)",
         "fim": "First Division (Relegation Playoff)"},
        {"fase": SF2, "tipo": "grupos", "grupo": GR, "ini": "First Division (Relegation Playoff)", "fim": "Emir Cup 2000"},
    ],
    "2003/04": [
        {"fase": "Primeira fase", "tipo": "liga", "ini": "Final Table:", "fim": "Silver 4 (Places 5-8)"},
        {"fase": SF58, "tipo": "mata_mata", "ini": "Silver 4 (Places 5-8)", "fim": "Seventh Place Match"},
        {"fase": Q7, "tipo": "mata_mata", "ini": "Seventh Place Match", "fim": "Fifth Place Match"},
        {"fase": Q5, "tipo": "mata_mata", "ini": "Fifth Place Match", "fim": "Championship Playoff (Golden 4)"},
        {"fase": SF, "tipo": "mata_mata", "ini": "Championship Playoff (Golden 4)", "fim": "Third Place Match"},
        {"fase": TL, "tipo": "mata_mata", "ini": "Third Place Match", "fim": "Final ["},
        {"fase": FI, "tipo": "mata_mata", "ini": "Final [", "fim": "Emir Cup 2004"},
    ],
    "2004/05": [
        {"fase": "Primeira fase", "tipo": "liga", "ini": "Table:", "fim": "Championship Playoff ('Golden 4')"},
        {"fase": SF2, "tipo": "grupos", "grupo": GT, "ini": "Championship Playoff ('Golden 4')",
         "fim": "Fifth-Eight Place Playoff ('Silver 4')"},
        {"fase": SF2, "tipo": "grupos", "grupo": "Grupo do 5º ao 8º lugar", "ini": "Fifth-Eight Place Playoff ('Silver 4')",
         "fim": "Cups 2004/05"},
    ],
    "2020/21": [
        {"fase": "Primeira fase", "tipo": "liga", "ini": "Qualifying Stage", "fim": "Premier League"},
        {"fase": SF2, "tipo": "liga", "ini": "Premier League", "fim": "First League"},
    ],
}
# rebaixados que a tabela não marca (1991/92: "Relegated: Al Solaybeekhat, Al Nasr, Al Tadamon, Khitan, Al Sahel, Al
# Shabab (these teams will constitute a newly formed 2nd division 1992/93)")
REBAIXADOS: dict = {"1991/92": {"Al-Sulaibikhat", "Al-Nasr de Jleeb Al-Shuyoukh", "Al-Tadamon de Farwaniya", "Khaitan",
                                "Al-Sahel de Abu Halifa", "Al-Shabab de Ahmadi"}}
# com a nota da prova (KUW1-001 e KUW1-003, revisão de 30/12/2026): temporada -> {clube: nota}
_N1999 = ("rebaixado: não ficou entre os 2 primeiros do grupo do rebaixamento (RSSSF kuw00: a linha tracejada depois do 8º "
          "e \"Promoted: Al-Arabi and Al-Nasr\"; não joga 2000/01)")
_N2020 = ("rebaixado: caiu para a First League (2ª divisão) na fase de classificação (RSSSF kuw2021, 11º a 15º \"First "
          "League\"; Wikipédia ar 2020-21: \"والهابطة إلى دوري الدرجة الأولى\"); não subiu na First League e não joga "
          "2021/22")
REBAIXADOS_NOTA: dict = {
    "1999/00": {c: _N1999 for c in ("Al-Shabab de Ahmadi", "Al-Sahel de Abu Halifa", "Khaitan", "Al-Yarmouk de Mishref",
                                    "Al-Fahaheel", "Al-Sulaibikhat")},
    "2020/21": {c: _N2020 for c in ("Burgan", "Al-Jahra", "Al-Sulaibikhat")},
}
for _tp, _cs in REBAIXADOS_NOTA.items():
    REBAIXADOS.setdefault(_tp, set()).update(_cs)
# nota de quem caiu e voltou na mesma temporada (KUW1-003): temporada -> {clube: nota}. D-319 (02/01/2027): quem caiu
# em campo fica com a marca de rebaixado (só fica sem ela o salvo por ampliação da liga ou por rebaixamento revogado);
# o Al-Tadamon e o Al-Yarmouk caíram para a First League e voltaram por ela, pelo acesso: ficam rebaixados, com a nota
NOTA_LINHA: dict = {
    "2020/21": {c: "rebaixado (D-319): caiu para a First League (2ª divisão) na fase de classificação e voltou à 1ª "
                   f"divisão pelo acesso na First League (RSSSF kuw2021: \"{n}.{x} ... Promoted\"); joga 2021/22"
                for c, n, x in (("Al-Tadamon de Farwaniya", 1, "Al-Tadamon"), ("Al-Yarmouk de Mishref", 2, "Al-Yarmouk"))},
}
for _tp, _cs in NOTA_LINHA.items():
    REBAIXADOS.setdefault(_tp, set()).update(_cs)
# o salvo por ampliação da liga, abaixo da linha do rebaixamento (D-319: sem a marca, com a nota): temporada -> {clube: nota}
NAO_REBAIXADO_NOTA: dict = {
    "2025/26": {c: f"{n}º, abaixo da linha do rebaixamento na tabela do grupo (RSSSF kuw2026), sem a marca de rebaixado: "
                   "salvo pela ampliação da liga a 12 clubes (\"eventually no clubs were relegated as the top level is "
                   "extended to 12 clubs\"; D-319)" for c, n in (("Al-Shabab de Ahmadi", 9), ("Al-Jahra", 10))},
}
# a fase regular e a segunda fase em dois grupos com os pontos acumulados (2022/23 a 2025/26: a fase regular de 10 clubes
# em turno e returno, 18 rodadas; depois os 6 primeiros no grupo do título e os 4 últimos no do rebaixamento, em turno e
# returno em 2022/23 e 2023/24 e em turno único em 2024/25 e 2025/26, com os pontos da fase regular; a tabela final de
# cada grupo da RSSSF soma as duas fases): edicao_acumulada
ACUMULADAS: dict[str, list[dict]] = {
    tp: [{"fase": "Primeira fase", "grupo": "", "ini": "Regular Stage", "fim": "Championship Group"},
         {"fase": SF2, "grupo": GT, "ini": "Championship Group", "fim": "Relegation Group"},
         {"fase": SF2, "grupo": GR, "ini": "Relegation Group", "fim": ("Cup Tournaments", "About this document", "NB:")}]
    for tp in ("2022/23", "2023/24", "2024/25", "2025/26")
}
# a temporada sem os jogos na RSSSF (só as tabelas): os jogos do ogol
SEM_JOGOS_RSSSF = {"2025/26"}
GRUPO = re.compile(r"^(?:Group\s+(\w+))\b")
PEN = re.compile(r"(\d+)-(\d+)\s*pen", re.I)
# 1995/96: "Al-Salmiya 6 (A Marwi 2, B Abdullah, A Hamada, J Huweidi 2) Kheetan 1 (M Al-Mulla)"
JOGO_1996 = re.compile(r"^([A-Z][\w-]*(?: [A-Z][\w-]*)*) (\d+)(?: \(([^)]*)\))? ([A-Z][\w-]*(?: [A-Z][\w-]*)*) (\d+)"
                       r"(?: \(([^)]*)\))?\s*$")


def _grupo(linha: str) -> str | None:
    if linha[:1].isspace() or "|" in linha:
        return None
    m = GRUPO.match(linha)
    return f"Grupo {m.group(1)}" if m else None


def _trechos(tp: str, fases_: list[dict] | None = None) -> list[tuple[dict, list[str]]]:
    linhas = L.texto(tp).split("\n")
    saida, de = [], 0
    for f in fases_ or FASES[tp]:
        ok = lambda k, t: linhas[k].strip().startswith(t) and "|" not in linhas[k]
        i = next(k for k in range(de, len(linhas)) if ok(k, f["ini"]))
        j = next(k for k in range(i + 1, len(linhas)) if ok(k, f["fim"]))
        saida.append((f, linhas[i:j]))
        de = i + 1
    return saida


def _tabelas(tp: str, trecho: list[str], p: dict, tipo: str) -> dict[str, list[dict]]:
    """grupo -> a última tabela do grupo no trecho (a final)."""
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
        # a mesma tabela: só linhas de separação ("- - -", "-----") entre as duas linhas, e a posição sem voltar a 1
        entre = trecho[ant[1][-1]["_linha"]:x["_linha"] - 1] if ant else []
        cont = ant and ant[0] == g and all(re.fullmatch(r"[\s-]*", l) for l in entre) and len(entre) <= 2 and \
            (x["pos"] != 1 or x.get("empatado"))
        if cont:
            ant[1].append(x)
        else:
            blocos.append((g, [x]))
    final = {}
    for g, t in blocos:
        final[g] = F._com_clube(t, tp)
    return final


def _jogos_1996(tp: str, trecho: list[str], fid: str, fase: str) -> list[dict]:
    """1995/96, segunda fase: as rodadas 7 a 10 ("Round 7", depois "Kazma 1 (A Al-Hindi) Al-Nasr 0"), sem data; os
    autores abreviados como a RSSSF dá ("A Al-Hindi"; "A Hamada 2" são 2 gols), sem o minuto."""
    saida, rodada = [], None
    for l in trecho:
        r = re.match(r"^Round (\d+)\s*$", l.strip())
        if r:
            rodada = int(r.group(1))
            continue
        m = JOGO_1996.match(l.strip())
        if not m or rodada is None:
            continue
        mand, vis = F._c(m.group(1), tp), F._c(m.group(4), tp)
        gm, gv = int(m.group(2)), int(m.group(5))
        gols = []
        for clube_, txt, n in ((mand, m.group(3), gm), (vis, m.group(6), gv)):
            lado = []
            for parte in (txt or "").split(","):
                parte = parte.strip()
                if not parte:
                    continue
                q = re.match(r"^(.*?)(?:\s+(\d+))?$", parte)
                lado += [{"clube": clube_, "jogador": q.group(1).strip(), "minuto": None, "acrescimo": None,
                          "tipo": "normal", "fonte": "RSSSF"}] * int(q.group(2) or 1)
            if len(lado) == n:
                gols += lado
            elif lado:
                gols = None
                break
        j = F._novo(mand, vis, gm, gv, None, "RSSSF", fid, fase=fase, rodada=rodada, obs_fonte=l.strip(),
                    secao=f"Round {rodada}")
        if gols is not None and len(gols) == gm + gv:
            j["gols_prontos"] = [dict(g) for g in gols]
        saida.append(j)
    return saida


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
                    prorrogacao=bool(re.search(r"(?i)\baet\b|\basdet\b|extra time", txt)) or bool(pen))
        if pen:
            j["pm"], j["pv"] = int(pen.group(1)), int(pen.group(2))
        if re.search(r"(?i)\basdet\b", txt):
            j["obs"].append("decidido na prorrogação com gol de ouro (RSSSF: \"asdet\")")
        d = F.AWD_SEM_PLACAR.get((tp, m, v))
        if d and j["awd"]:   # o jogo dado sem placar (D-59; KUW1-013)
            j.update(gm=None, gv=None, vencedor=d[0], campo=d[1], obs_fonte=d[2])
            j["obs"].append(d[3])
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
    esperados = n_conf = 0
    for f, trecho in _trechos(tp):
        p = L.pagina(tp, trecho)
        r["ordem_fase"].setdefault(f["fase"], len(r["ordem_fase"]))
        if f["tipo"] == "mata_mata":
            r["jogos"] += _mata_mata(tp, f, p, fid)
            continue
        tabs = _tabelas(tp, trecho, p, f["tipo"])
        if f.get("grupo"):   # o trecho inteiro é um grupo
            tabs = {f["grupo"]: list(tabs.values())[-1]}
        jogos = _jogos_1996(tp, trecho, fid, f["fase"]) if f.get("jogos_1996") else F.rsssf_jogos(tp, p, todos=True)
        grupo_de = {x["clube"]: g for g, t in tabs.items() for x in t}
        novos = []
        for j in jogos:
            gs = {grupo_de.get(j["mandante"]), grupo_de.get(j["visitante"])}
            if len(gs) != 1 or None in gs:
                r["difs"].append(f"{f['fase']}: jogo sem grupo {j['mandante']} x {j['visitante']} ({j['data']})")
                continue
            j.update(fase=f["fase"], grupo=gs.pop())
            novos.append(j)
        # a rodada que repete outra (explicacoes.RODADA_REPETIDA): fica como na RSSSF (a tabela dela fecha com ela), com
        # a nota em cada jogo
        rep = I.RODADA_REPETIDA.get(tp, {}).get(f.get("grupo") or f["fase"])
        if rep:
            for j in novos:
                if j.get("rodada") == rep[0]:
                    j["obs"].append(rep[1])
            r["obs"].append(rep[1])
        r["jogos"] += novos
        # conferência de cada grupo: a tabela calculada dos jogos x a da RSSSF
        for g, t in tabs.items():
            pv = I.pontos_vitoria(t)
            esp = sum(x["jogos"] or 0 for x in t) // 2
            js = [j for j in r["jogos"] if j["fase"] == f["fase"] and j["grupo"] == g]
            esperados += esp
            n_conf += min(len(js), esp)
            if len(js) > esp:
                r["difs"].append(f"{f['fase']} {g}: {len(js)} jogos para {esp} esperados")
            if pv and js and len(js) >= esp:
                calc = I.tabela([dict(j, fase="Liga") for j in js], pv)
                for x in t:
                    cc = calc.get(x["clube"], {})
                    pub = {"jogos": x["jogos"], "vitorias": x["v"], "empates": x["e"], "derrotas": x["d"],
                           "gols_pro": x["gp"], "gols_contra": x["gc"]}
                    if any(cc.get(k) != v for k, v in pub.items()):
                        r["difs"].append(f"tabela, {f['fase']} {g}, {x['clube']}: RSSSF {pub}, jogos { {k: cc.get(k) for k in pub} }")
            elif js and len(js) < esp:
                r["obs"].append(f"{f['fase']}{' ' + g if g else ''}: {len(js)} dos {esp} jogos na RSSSF")
            elif not js:
                r["obs"].append(f"{f['fase']}{' ' + g if g else ''}: só a tabela (a RSSSF não tem os {esp} jogos)")
        if grupos_fase and grupos_fase[-1][0]["fase"] == f["fase"]:
            grupos_fase[-1][1].update(tabs)
        else:
            grupos_fase.append((f, tabs))
    r["esperados"], r["n_conf"] = esperados, n_conf
    og = _ogol_lista(tp)   # o ogol tem os jogos de 2004/05 e 2020/21
    I.mando_repetido(r["jogos"], og + F.soccerway(tp), F.wiki_resultados(tp), r)
    _conf_ogol(r, og, I)
    r["esperados_total"] = esperados + sum(1 for j in r["jogos"] if j["fase"] not in {f["fase"] for f, _ in grupos_fase})
    for j in r["jogos"]:
        if j.get("gols_prontos"):
            j["gols"] = j.pop("gols_prontos")
        elif j["autores"] and j["gm"] is not None:
            j["gols"], txt = I.autores(j)
            if txt and not j["gols"]:
                j["gols_texto"] = txt
    r["clf"], r["pub"] = classificacao(tp, of, grupos_fase, r, I)
    r["n"] = len(r["clf"])
    r["pv"] = next((I.pontos_vitoria(t) for _, tabs in reversed(grupos_fase) for t in tabs.values() if I.pontos_vitoria(t)), None)
    r["fases"] = fases(tp, grupos_fase, r["jogos"])
    r["formato"] = formato(tp, r, grupos_fase)
    return r


def _vencedor_serie(js: list[dict], I) -> tuple[str, str] | None:
    """(vencedor, perdedor) do confronto: no jogo único, pelo placar ou pelos pênaltis; na ida e volta, pelo agregado,
    pelos gols fora de casa e pelos pênaltis da volta."""
    if not js:
        return None
    a, b = js[0]["mandante"], js[0]["visitante"]
    dado = next((j["vencedor"] for j in js if j["gm"] is None and j.get("vencedor")), None)
    if dado:   # o jogo dado sem placar (D-59; 2003/04, KUW1-013): o confronto vai a quem recebeu o jogo
        return dado, b if dado == a else a
    if len(js) == 1:
        v = I.vencedor(js[0])
        return (v, b if v == a else a) if v else None
    ga = sum(j["gm"] if j["mandante"] == a else j["gv"] for j in js)
    gb = sum(j["gv"] if j["mandante"] == a else j["gm"] for j in js)
    if ga != gb:
        return (a, b) if ga > gb else (b, a)
    fa = sum(j["gv"] for j in js if j["visitante"] == a)
    fb = sum(j["gv"] for j in js if j["visitante"] == b)
    if fa != fb:
        return (a, b) if fa > fb else (b, a)
    ult = js[-1]
    if ult["pm"] is not None:
        v = ult["mandante"] if ult["pm"] > ult["pv"] else ult["visitante"]
        return v, b if v == a else a
    return None


def _campanha(cs: list[str], grupos_fase: list, jogos: list[dict], pv: int, I) -> tuple[dict | None, bool, bool, dict]:
    """A campanha dos clubes comparados (D-02 A, D-295, 30/12/2026): todos os jogos da edição, as fases de grupos pelas
    tabelas (as vitórias e os empates; os pontos de bônus da primeira fase que a RSSSF põe na tabela da segunda, entre
    colchetes, ficam de fora, porque repetem a primeira fase; a punição fica) e os jogos das fases de mata-mata que todos
    eles jogaram (a repescagem do rebaixamento, que só alguns jogam, fica de fora). Com isento (um deles sem uma fase de
    grupos que outro jogou, D-268): None (vale a última fase comum, _ordem_ultima_fase). Pontos por jogo (e o saldo e os
    gols pró por jogo) só quando vêm de grupos de tamanhos diferentes (D-247, D-263). Devolve {clube: (jogos, pontos,
    saldo, gols pró)}, por_jogo, isento e {clube: nota} (quando a campanha não é a soma das tabelas da linha: o bônus
    tirado, o mata-mata somado)."""
    linha_de = defaultdict(list)
    for f, tabs in grupos_fase:
        for t in tabs.values():
            for x in t:
                linha_de[x["clube"]].append((f["fase"], t, x))
    fases_de = {c: {f for f, _, _ in linha_de.get(c, [])} for c in cs}
    if not cs or any(not v for v in fases_de.values()):
        return None, False, False, {}
    if len({frozenset(v) for v in fases_de.values()}) > 1:
        return None, False, True, {}
    fg = {f["fase"] for f, _ in grupos_fase}
    mm = set()
    for fase in {j["fase"] for j in jogos} - fg:
        lados = {c for j in jogos if j["fase"] == fase for c in (j["mandante"], j["visitante"])}
        if all(c in lados for c in cs):
            mm.add(fase)
    camp, sig, notas = {}, set(), {}
    for c in cs:
        jg = pt = gp = gc = bonus = 0
        for _, t, x in linha_de[c]:
            if any(x[k] is None for k in ("jogos", "v", "e", "pontos", "gp", "gc")):
                return None, False, False, {}
            pvt = I.pontos_vitoria(t) or pv
            jogo = pvt * x["v"] + x["e"]
            jg, gp, gc, pt = jg + x["jogos"], gp + x["gp"], gc + x["gc"], pt + jogo + min(0, x["pontos"] - jogo)
            bonus += max(0, x["pontos"] - jogo)
        com_mm = sorted({j["fase"].lower() for j in jogos if j["fase"] in mm and c in (j["mandante"], j["visitante"])})
        for j in jogos:
            if j["fase"] in mm and c in (j["mandante"], j["visitante"]) and j["gm"] is not None:
                a, b = (j["gm"], j["gv"]) if j["mandante"] == c else (j["gv"], j["gm"])
                jg, gp, gc, pt = jg + 1, gp + a, gc + b, pt + (pv if a > b else 1 if a == b else 0)
        camp[c] = (jg, pt, gp - gc, gp)
        sig.add(tuple(sorted((f, len(t)) for f, t, _ in linha_de[c])))
        if bonus or com_mm:
            notas[c] = (f"na ordem, a campanha: {pt} pontos em {jg} jogos, saldo {gp - gc:+d}" +
                        (f", sem {bonus} ponto(s) de bônus da primeira fase (RSSSF, entre colchetes)" if bonus else "") +
                        (f", com o mata-mata ({', '.join(com_mm)})" if com_mm else ""))
    return camp, len(sig) > 1, False, notas


def _chave(v: tuple, por_jogo: bool) -> tuple:
    j, p, s, g = v
    if not por_jogo:
        return p, s, g
    return (p / j, s / j, g / j) if j else (-1.0, -99.0, -99.0)


def _ordem_eliminados(tp: str, clubes: list[str], grupos_fase: list, contexto: tuple | None = None,
                      final: bool = False) -> tuple[list[str], dict]:
    """Os eliminados na mesma fase (D-02, D-263, D-295): sem isento, pela campanha toda (_campanha: pontos, saldo, gols
    pró; por jogo só entre grupos de tamanhos diferentes), a ordem de _ordem_ultima_fase só desempata; com isento, pela
    última fase de liga que todos jogaram (D-268, _ordem_ultima_fase). Os grupos em sequência (o do título, depois o do
    rebaixamento ou o do 5º ao 8º) contam como fases; a tabela da última fase da edição, num grupo só, vale como está
    (final=True; D-74). contexto: (todas as fases de grupos da edição, os jogos, os pontos por vitória, I). Devolve a
    ordem e as notas da campanha (_campanha)."""
    base = _ordem_ultima_fase(tp, clubes, grupos_fase)
    if contexto is None or len(base) < 2:
        return base, {}
    seq = {f["grupo"]: k for k, f in enumerate(FASES.get(tp, [])) if f.get("grupo")}
    for _, tabs in reversed(grupos_fase):
        grupo_de = {x["clube"]: g for g, t in tabs.items() for x in t}
        if all(c in grupo_de for c in base):
            break
    else:
        return base, {}
    saida, notas = [], {}
    for nv in sorted({seq.get(grupo_de[c], -1) for c in base}):
        cs = [c for c in base if seq.get(grupo_de[c], -1) == nv]
        camp, por_jogo, _, nt = _campanha(cs, *contexto)
        if (final and len({grupo_de[c] for c in cs}) == 1) or camp is None:
            saida += cs
        else:
            saida += sorted(cs, key=lambda c: tuple(-v for v in _chave(camp[c], por_jogo)))
            notas.update(nt)
    return saida, notas


def _ordem_ultima_fase(tp: str, clubes: list[str], grupos_fase: list) -> list[str]:
    """Os eliminados na mesma fase (D-02, D-263), pela última fase de liga que todos eles jogaram (D-268): os grupos em
    sequência (FASES com "grupo": o do título, depois o do rebaixamento ou o do 5º ao 8º) contam como fases; num grupo só,
    a ordem da tabela; entre grupos em paralelo, os pontos (por jogo, com o saldo e os gols pró por jogo, só quando os
    grupos têm tamanhos diferentes, D-247), depois o saldo e os gols pró (no mesmo grupo e com os mesmos pontos, a ordem
    da tabela). A posição no grupo antes dos pontos (opção C da D-247) foi recusada."""
    seq = {f["grupo"]: k for k, f in enumerate(FASES.get(tp, [])) if f.get("grupo")}
    for _, tabs in reversed(grupos_fase):
        linha = {x["clube"]: (g, x, len(t)) for g, t in tabs.items() for x in t}
        if clubes and all(c in linha for c in clubes):
            break
    else:
        return list(clubes)
    nivel = lambda c: seq.get(linha[c][0], -1)
    saida = []
    for nv in sorted({nivel(c) for c in clubes}):
        cs = [c for c in clubes if nivel(c) == nv]
        grupos = {linha[c][0] for c in cs}
        por_jogo = len({linha[c][2] for c in cs}) > 1

        def val(c, k):
            x = linha[c][1]
            v = (x["pontos"] or 0) if k == "p" else ((x["gp"] or 0) - (x["gc"] or 0)) if k == "s" else (x["gp"] or 0)
            return v / (x["jogos"] or 1) if por_jogo else v

        def cmp(a, b):
            if len(grupos) > 1 and val(a, "p") != val(b, "p"):
                return -1 if val(a, "p") > val(b, "p") else 1
            if len(grupos) > 1 and linha[a][0] != linha[b][0]:
                for k in ("s", "g"):
                    if val(a, k) != val(b, k):
                        return -1 if val(a, k) > val(b, k) else 1
            return (linha[a][1]["pos"] or 99) - (linha[b][1]["pos"] or 99)

        saida += sorted(cs, key=cmp_to_key(cmp))
    return saida


def classificacao(tp: str, of: dict, grupos_fase: list, r: dict, I) -> tuple[list, list]:
    camp = of["campeao"]
    jogos = r["jogos"]
    topo, notas = [], {}

    def series(fase: str) -> list[list[dict]]:
        por = defaultdict(list)
        for j in jogos:
            if j["fase"] == fase:
                por[frozenset((j["mandante"], j["visitante"]))].append(j)
        return list(por.values())

    for fase, nomes in ((FI, ("campeão", "vice")), (TL, ("3º lugar", "4º lugar"))):
        for s in series(fase):
            res = _vencedor_serie(s, I)
            if res:
                for c, nome in zip(res, nomes):
                    if c not in topo:
                        topo.append(c)
                        notas[c] = nome
    # a campanha (D-295): os pontos por vitória da temporada (a tabela de grupo com os bônus da primeira fase não deixa
    # ver os dela)
    pv_ed = next((I.pontos_vitoria(t) for _, tabs in grupos_fase for t in tabs.values() if I.pontos_vitoria(t)), None)
    contexto = (grupos_fase, jogos, pv_ed or 2, I)
    for fase, nome in ((SF, "semifinalista"),):   # sem a disputa do 3º lugar: pela campanha toda (D-295)
        fora_ = [res[1] for s in series(fase) if (res := _vencedor_serie(s, I)) and res[1] not in topo]
        ordem_, nc = _ordem_eliminados(tp, fora_, grupos_fase, contexto)
        for c in ordem_:
            topo.append(c)
            notas[c] = nome + (f" ({nc[c]})" if c in nc else "")
    for fase, nomes in ((Q5, ("5º lugar", "6º lugar")), (Q7, ("7º lugar", "8º lugar"))):
        for s in series(fase):
            res = _vencedor_serie(s, I)
            if res:
                for c, nome in zip(res, nomes):
                    if c not in topo:
                        topo.append(c)
                        notas[c] = nome
    # os eliminados nas quartas, pela campanha toda, as quartas incluídas (D-295; com isento, a última fase comum, D-268)
    for fase, nome in ((QF, "quartas de final"),):
        fora_ = [res[1] for s in series(fase) if (res := _vencedor_serie(s, I)) and res[1] not in topo]
        ordem_, nc = _ordem_eliminados(tp, fora_, grupos_fase, contexto)
        for c in ordem_:
            topo.append(c)
            notas[c] = nome + (f" ({nc[c]})" if c in nc else "")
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
    ordem = list(topo)
    for f, tabs in reversed(grupos_fase):
        resto = [x for t in tabs.values() for x in t if x["clube"] not in ordem]
        lin = {x["clube"]: x for x in resto}
        ordem_, nc = _ordem_eliminados(tp, list(lin), [(f, tabs)], contexto, final=f["fase"] == FASES[tp][-1]["fase"])
        for x in [lin[c] for c in ordem_]:
            ordem.append(x["clube"])
            g = next((g for g, t in tabs.items() if x in t), "")
            notas.setdefault(x["clube"], f"{f['fase'].lower()}" + (f", {g.lower()}" if g and g.startswith("Grupo d") else "")
                             + (f", {x['pos']}º no grupo" if x["pos"] and f["tipo"] == "grupos" and not g.startswith("Grupo d")
                                else f", {x['pos']}º" if x["pos"] else ""))
            if x["clube"] in nc:
                notas[x["clube"]] += f" ({nc[x['clube']]})"
    clf = []
    for i, c in enumerate(ordem, 1):
        ls = linha_de.get(c, [])
        soma = lambda k: sum(x[k] for _, _, x in ls) if ls and all(x[k] is not None for _, _, x in ls) else None
        ajuste = 0
        for _, t, x in ls:
            pv = I.pontos_vitoria(t) or pv_ed
            if pv and x["v"] is not None and x["pontos"] is not None:
                ajuste += x["pontos"] - (pv * x["v"] + x["e"])
        if ajuste:
            r["obs"].append(f"{c}: {ajuste:+d} ponto(s) nas tabelas da RSSSF (pontos de bônus da primeira fase ou punição)")
        caiu = c in REBAIXADOS.get(tp, ()) or any(re.search(r"(?i)^relegated|demot", x.get("obs") or "") for _, _, x in ls)
        clf.append({"posicao": i, "clube": c, "jogos": soma("jogos"), "vitorias": soma("v"), "empates": soma("e"),
                    "derrotas": soma("d"), "gols_pro": soma("gp"), "gols_contra": soma("gc"), "pontos": soma("pontos"),
                    "ajuste_pontos": ajuste or "", "situacao": "campeao" if camp and c == camp else "rebaixado" if caiu else "",
                    "fonte": "RSSSF (fases de grupos somadas; a ordem pelo mata-mata e pela fase alcançada)",
                    "observacao": "; ".join(x for x in (notas.get(c, ""), REBAIXADOS_NOTA.get(tp, {}).get(c, ""),
                                                        NOTA_LINHA.get(tp, {}).get(c, "")) if x)})
    fases_mm = {j["fase"] for j in jogos}
    if FI in fases_mm:
        txt = "campeão e vice pela final, " + ("3º e 4º pela disputa do 3º lugar, " if TL in fases_mm else "") + \
              ("os semifinalistas, " if SF in fases_mm and TL not in fases_mm else "") + \
              ("5º a 8º pelas disputas do 5º e do 7º lugar, " if Q5 in fases_mm else "") + \
              ("os eliminados nas quartas, " if QF in fases_mm else "") + "depois cada fase"
    else:
        txt = "cada fase"
    r["obs"].append(f"classificação: {txt}, da última para a primeira; entre os eliminados na mesma fase, pela campanha "
                    "toda (todos os jogos da edição, sem os pontos de bônus da primeira fase e com os mata-matas que todos "
                    "jogaram; por jogo só entre grupos de tamanhos diferentes), depois o saldo e os gols pró (a ordem da "
                    "tabela só desempata; a tabela da última fase, num grupo só, vale como está)" +
                    ("; os números somam as tabelas das fases de grupos (sem o mata-mata)" if len(grupos_fase) > 1 or FI in fases_mm
                     else ""))
    return clf, pub


def fases(tp: str, grupos_fase: list, jogos: list) -> list[tuple]:
    saida, vistas = [], set()
    tabs_de = {f["fase"]: (f, tabs) for f, tabs in grupos_fase}
    for f in FASES[tp]:
        if f["fase"] in vistas:
            continue
        vistas.add(f["fase"])
        if f["fase"] in tabs_de:
            ff, tabs = tabs_de[f["fase"]]
            unico = ff["tipo"] == "liga" and len(tabs) == 1
            saida.append((f["fase"], "liga" if unico else "grupos", "pontos_corridos", "" if unico else len(tabs)))
        else:
            js = [j for j in jogos if j["fase"] == f["fase"]]
            if js:
                saida.append((f["fase"], "mata_mata", "ida_volta" if any(j["perna"] for j in js) else "jogo_unico", ""))
    return saida


def formato(tp: str, r: dict, grupos_fase: list) -> str:
    partes, vistas = [], set()
    for f in FASES[tp]:
        if f["fase"] in vistas:
            continue
        vistas.add(f["fase"])
        g = next((t for ff, t in grupos_fase if ff["fase"] == f["fase"]), None)
        if g is not None:
            n = sum(len(t) for t in g.values())
            partes.append(f"{f['fase'].lower()}" + (f" ({n} clubes)" if len(g) == 1 else f" ({len(g)} grupos: " +
                          ", ".join(f"{k.lower()}, {len(t)}" for k, t in g.items()) + ")"))
        elif any(j["fase"] == f["fase"] for j in r["jogos"]):
            partes.append(f["fase"].lower())
    return ", ".join(partes) + (" (abandonada)" if r["of"].get("sem_campeao") else "")


def _ogol_fases(tp: str, finais: list[tuple[dict, list[dict]]]) -> list[dict]:
    """2025/26: os jogos do ogol; a fase regular nas rodadas R1 a R18, a segunda fase sem rodada (o grupo pelos dois
    clubes, nas tabelas finais dos grupos da RSSSF)."""
    grupo_de = {x["clube"]: f["grupo"] for f, tab in finais[1:] for x in tab}
    saida = []
    for o in F._ogol_bruto(tp):
        if o.get("gols_mandante") is None:
            continue
        m, v = F._c(o["mandante"], tp), F._c(o["visitante"], tp)
        if o.get("rodada"):
            fase, grupo = "Primeira fase", ""
        else:
            gs = {grupo_de.get(m), grupo_de.get(v)}
            fase, grupo = SF2, (gs.pop() if len(gs) == 1 and None not in gs else "?")
        saida.append(F._novo(m, v, o["gols_mandante"], o["gols_visitante"], o["data"], "ogol", f"ogol:{o['id']}",
                             hora=F._hora(o["data"], o.get("hora")), rodada=o.get("rodada"), fase=fase,
                             grupo=grupo))
    return saida


def _ogol_lista(tp: str) -> list[dict]:
    """Os jogos com placar do calendário do ogol da temporada (todas as fases), para conferir."""
    return [F._novo(F._c(o["mandante"], tp), F._c(o["visitante"], tp), o["gols_mandante"], o["gols_visitante"], o["data"],
                    "ogol", f"ogol:{o['id']}") for o in F._ogol_bruto(tp) if o.get("gols_mandante") is not None]


def _conf_ogol(r: dict, og: list[dict], I) -> None:
    """Placares RSSSF x ogol (o jogo casado pelo par de clubes e pela data mais perto)."""
    if not og:
        return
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


def edicao_acumulada(of: dict, I) -> dict:
    """2022/23 a 2025/26 (ACUMULADAS): a fase regular e a segunda fase em dois grupos com os pontos acumulados.
    Classificação: a tabela final do grupo do título (1º ao 6º) e a do grupo do rebaixamento (7º ao 10º), com os números
    das duas fases (os da RSSSF). Conferência: a tabela de cada grupo contra os jogos das duas fases dos clubes dele."""
    tp = of["temporada"]
    r = {"of": of, "tp": tp, "jogos": [], "clf": [], "pub": [], "fases": [], "difs": [], "obs": [], "conf": {},
         "fonte_jogos": "RSSSF", "fonte_tabela": "RSSSF", "pv": None, "esperados": None, "esperados_total": None,
         "formato": "", "n": 0, "ordem_fase": {"Primeira fase": 0, SF2: 1}}
    if tp in I.TEXTO_TEMPORADA:
        r["obs"].append(I.TEXTO_TEMPORADA[tp])
    r["obs"] += [v for k, v in I.TABELA_RSSSF.items() if k == tp or k.startswith(tp + "/")]
    fid = L.ARQUIVO[tp][:-5]
    finais: list[tuple[dict, list[dict]]] = []
    for f, trecho in _trechos(tp, ACUMULADAS[tp]):
        p = L.pagina(tp, trecho)
        tab = list(_tabelas(tp, trecho, p, "liga").values())[-1]   # a última do trecho: a final
        finais.append((f, tab))
        if tp not in SEM_JOGOS_RSSSF:
            for j in F.rsssf_jogos(tp, p, todos=True):
                j.update(fase=f["fase"], grupo=f["grupo"])
                r["jogos"].append(j)
    if tp in SEM_JOGOS_RSSSF:
        r["jogos"] = _ogol_fases(tp, finais)
        r["fonte_jogos"] = "ogol"
        r["obs"].append("jogos do ogol (a RSSSF só tem as tabelas finais)")
    pv = I.pontos_vitoria(finais[0][1])
    r["pv"] = pv
    esperados = n_conf = 0
    regular = {x["clube"]: x["jogos"] for x in finais[0][1]}
    for f, tab in finais:
        js = [j for j in r["jogos"] if j["fase"] == "Primeira fase" or j["grupo"] == f["grupo"]] if f["grupo"] else \
            [j for j in r["jogos"] if j["fase"] == "Primeira fase"]
        esp = sum(x["jogos"] - (regular.get(x["clube"], 0) if f["grupo"] else 0) for x in tab) // 2
        nf = sum(1 for j in r["jogos"] if j["fase"] == f["fase"] and j["grupo"] == f["grupo"])
        esperados += esp
        n_conf += min(nf, esp)
        if nf != esp:
            r["difs"].append(f"{f['fase']}{' ' + f['grupo'] if f['grupo'] else ''}: {nf} jogos para {esp} esperados")
        calc = I.tabela([dict(j, fase="Liga") for j in js], pv)
        for x in tab:
            cc = calc.get(x["clube"], {})
            pub = {"jogos": x["jogos"], "vitorias": x["v"], "empates": x["e"], "derrotas": x["d"], "gols_pro": x["gp"],
                   "gols_contra": x["gc"]}
            if any(cc.get(k) != v for k, v in pub.items()):
                r["difs"].append(f"tabela, {f['fase']} {f['grupo']}, {x['clube']}: RSSSF {pub}, jogos { {k: cc.get(k) for k in pub} }")
        for x in tab:
            r["pub"].append({"fase": f["fase"], "grupo": f["grupo"], "posicao": x["pos"], "nome_fonte": x["nome"],
                             "clube": x["clube"], "jogos": x["jogos"], "vitorias": x["v"], "empates": x["e"],
                             "derrotas": x["d"], "gols_pro": x["gp"], "gols_contra": x["gc"], "pontos": x["pontos"],
                             "fonte": f"RSSSF ({fid}: {f['fase']}{', ' + f['grupo'] if f['grupo'] else ''})"})
    r["esperados"], r["n_conf"], r["esperados_total"] = esperados, n_conf, esperados
    # o mando repetido na lista (o par com os dois jogos com o mesmo mando): pelo ogol ou pela matriz da Wikipédia
    og = _ogol_lista(tp) if tp not in SEM_JOGOS_RSSSF else []
    wr = F.wiki_resultados(tp)
    I.mando_repetido(r["jogos"], og + F.soccerway(tp), wr, r)
    # placares RSSSF x ogol (todas as fases do calendário do ogol); com os jogos do ogol, a matriz da Wikipédia confere
    _conf_ogol(r, og, I)
    if wr:
        ok = dif = 0
        for j in r["jogos"]:
            if j["fase"] != "Primeira fase" or j.get("awd"):
                continue
            w = wr.get((j["mandante"], j["visitante"]))
            if w is None:
                continue
            if w == (j["gm"], j["gv"]):
                ok += 1
            else:
                dif += 1
                r["difs"].append(f"{j['data']} {j['mandante']} {j['gm']}-{j['gv']} {j['visitante']} (Wikipédia {w[0]}-{w[1]})")
        r["conf"]["Wikipédia"] = (ok, dif)
    for j in r["jogos"]:
        if j["autores"] and j["gm"] is not None:
            j["gols"], txt = I.autores(j)
            if txt and not j["gols"]:
                j["gols_texto"] = txt
    camp = of["campeao"]
    for i, (f, x) in enumerate([(f, x) for f, tab in finais[1:] for x in sorted(tab, key=lambda y: y["pos"] or 99)], 1):
        ajuste = x["pontos"] - (pv * x["v"] + x["e"]) if pv else 0
        if ajuste:
            r["obs"].append(f"{x['clube']}: {ajuste:+d} ponto(s) na tabela da RSSSF (punição ou bônus)")
        caiu = re.search(r"(?i)relegat", x.get("obs_bruta") or "")
        r["clf"].append({"posicao": i, "clube": x["clube"], "jogos": x["jogos"], "vitorias": x["v"], "empates": x["e"],
                         "derrotas": x["d"], "gols_pro": x["gp"], "gols_contra": x["gc"], "pontos": x["pontos"],
                         "ajuste_pontos": ajuste or "", "situacao": "campeao" if x["clube"] == camp else "rebaixado" if caiu else "",
                         "fonte": "RSSSF (a tabela final do grupo, com os pontos das duas fases)",
                         "observacao": "; ".join(o for o in (f["grupo"].lower(),
                                                             NAO_REBAIXADO_NOTA.get(tp, {}).get(x["clube"], "")) if o)})
    if camp and r["clf"] and r["clf"][0]["clube"] != camp:
        r["difs"].append(f"o campeão da lista ({camp}) não é o 1º do grupo do título ({r['clf'][0]['clube']})")
    n1, n2 = len(finais[1][1]), len(finais[2][1])
    r["obs"].append(f"classificação: o grupo do título (1º ao {n1}º) e o do rebaixamento ({n1 + 1}º ao {n1 + n2}º), pelas "
                    "tabelas finais da RSSSF, que somam os jogos da fase regular e os do grupo")
    r["n"] = len(r["clf"])
    r["fases"] = [("Primeira fase", "liga", "pontos_corridos", ""), (SF2, "grupos", "pontos_corridos", 2)]
    turno = "turno e returno" if (finais[1][1][0]["jogos"] - finais[0][1][0]["jogos"]) == 2 * (n1 - 1) else "turno único"
    r["formato"] = (f"primeira fase em turno e returno ({len(finais[0][1])} clubes), segunda fase em dois grupos (título, "
                    f"{n1} clubes; rebaixamento, {n2}) em {turno}, com os pontos da primeira")
    return r
