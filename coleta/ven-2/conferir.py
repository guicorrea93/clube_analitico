"""Conferência de cada edição da ven-2: nomes reconhecidos e soma dos jogos x tabelas publicadas pela RSSSF.

Uso: python coleta/ven-2/conferir.py [temporada ...]   (sem temporada: todas; mostra só as edições com problema)
     python coleta/ven-2/conferir.py -v 2005             (detalha a edição)
"""
from __future__ import annotations

import sys
from collections import Counter, defaultdict
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum-sulamerica"))
sys.path.insert(0, str(AQUI))
from clubes_ven2 import clube  # noqa: E402
from edicoes import EDICOES, Edicao  # noqa: E402
from edicoes import PASTA_DADOS  # noqa: E402
from explicacoes import CORRIGE, CORRIGE_TABELA, FASE_TABELA, SOCCERWAY_COMPLETA, SOCCERWAY_DATAS, TABELAS_FORA  # noqa: E402
from ler_rsssf import ler  # noqa: E402
from ler_rsssf import linhas as linhas_pag  # noqa: E402
import re  # noqa: E402
import rsssf_sul  # noqa: E402

CONTA = ("j", "v", "e", "d", "gp", "gc")


def eh_mata(f: str) -> bool:
    """Fase de mata-mata ou desempate (fora das somas de liga). "Finalización" começa com "Final" e é torneio (CO-011); a fase
    dentro de um torneio do ano vem com o prefixo dele ("Apertura: Final", "Torneo I: Quadrangulares semifinais")."""
    f = f.split(": ", 1)[-1]
    if f.startswith("Finaliza"):
        return False
    return f.startswith(("Final", "Semifinal", "Desempate", "Oitavas", "Quartas", "Repechaje", "Quadrangula", "Hexagonal",
                         "Octogonal", "Pentagona", "Triangula"))


def soma(jogos: list, clubes: set[str]) -> dict[str, list[int]]:
    """Campanha de cada clube (J V E D GP GC) nos jogos entre clubes do conjunto."""
    t: dict[str, list[int]] = defaultdict(lambda: [0] * 6)
    for j in jogos:
        if j["m"] not in clubes or j["v"] not in clubes or j["esp"] in ("anulado", "n/p", "abd"):
            continue
        gm, gv = j["gm"], j["gv"]
        if j["esp"] in ("wo_m", "wo_v"):   # W.O. ou pontos dados pelo tribunal: a tabela conta os gols do campo (sem placar, nenhum)
            res = 1 if j["esp"] == "wo_m" else -1
            if gm is None:
                gm = gv = 0
        elif gm is None:
            if getattr(j.get("j"), "ambos_perdem", False):   # "both awarded 0-3": derrota para os dois, sem gols (parecer de 23/12/2026)
                for a in (j["m"], j["v"]):
                    t[a][0] += 1
                    t[a][3] += 1
            continue
        else:
            res = (gm > gv) - (gm < gv)
        for a, b, ga, gb, r in ((j["m"], j["v"], gm, gv, res), (j["v"], j["m"], gv, gm, -res)):
            x = t[a]
            x[0] += 1
            x[1 + (0 if r > 0 else 1 if r == 0 else 2)] += 1
            x[4] += ga
            x[5] += gb
    return t


def _hist() -> list:
    """A RSSSF não tem uma página com todas as tabelas finais da Colômbia: as tabelas vêm das páginas de cada temporada
    (trechos e "tabelas" da edição)."""
    return []


_HIST: list | None = None


def preparar(e: Edicao) -> dict:
    global _HIST
    js, ts = ler(e)
    sem_nome: set[str] = set()
    jogos = []
    nome = lambda n, cid=None: e.nomes.get(n) or clube(n, e.ano_inicio, cid)
    for j in js:
        m, v = nome(j.mandante), nome(j.visitante)
        if not m:
            sem_nome.add(j.mandante)
        if not v:
            sem_nome.add(j.visitante)
        of = j.gm_of is not None
        jogos.append({"m": m, "v": v, "gm": j.gm_of if of else j.gm, "gv": j.gv_of if of else j.gv, "fase": j.fase, "grupo": j.grupo,
                      "esp": j.especial, "j": j})
    # correções escritas à mão (explicacoes.CORRIGE, com o motivo); data, pênaltis e mando trocado vão para o jogo lido
    log = []
    for jg in jogos:
        c = CORRIGE.get((e.temporada, jg["j"].texto))
        if c:
            x = jg["j"]
            if c.get("inverte"):
                jg["m"], jg["v"], jg["gm"], jg["gv"] = jg["v"], jg["m"], jg["gv"], jg["gm"]
                x.mandante, x.visitante, x.gm, x.gv = x.visitante, x.mandante, x.gv, x.gm
            for k_ in ("data", "pen_m", "pen_v"):
                if k_ in c:
                    setattr(x, k_, c[k_])
            jg.update({k: v for k, v in c.items() if k in ("gm", "gv", "esp", "descartar")})
            log.append(f"corrigido — {jg['m']} x {jg['v']} ({jg['j'].data}): {c['motivo']}")
    jogos = [jg for jg in jogos if not jg.get("descartar")]
    log += soccerway_completa(e, jogos)
    # linha de nota que repete um jogo já listado ("Vélez Sarsfield 1-0 Boca Juniors." no resumo das decisões): sai
    pares = Counter((jg["m"], jg["v"]) for jg in jogos)
    for jg in [jg for jg in jogos if pares[(jg["m"], jg["v"])] > 1 and
               not jg["j"].texto.startswith(("wiki", "ogol", "espn", "ligafutve", "soccerway"))]:
        texto = linhas_pag(jg["j"].texto.split(":")[0])[int(jg["j"].texto.split(":")[1])].rstrip()
        # (abreviação com ponto no fim, "Rampla Jrs.", "Huracan B.", é jogo de verdade)
        if texto.endswith(".") and not re.search(r"\]\s*\.$", texto) and re.search(r"[A-Za-zÀ-ÿ]{5}\.$", texto):
            jogos.remove(jg)
            pares[(jg["m"], jg["v"])] -= 1
            log.append(f"linha de nota que repete o jogo {jg['m']} x {jg['v']} ({jg['j'].texto}): fica de fora")
    tabelas = []
    pag0 = (e.trechos or e.tabelas or [("", 0, 0)])[0][0]   # página das tabelas lidas
    for t in ts:
        pag = getattr(t, "fonte", None) or pag0   # tabela da Wikipédia (wiki_tabelas): "wiki-es_<chave>"
        if (motivo := TABELAS_FORA.get((e.temporada, f"{pag}:{t.linha}"))):
            log.append(f"tabela {pag}:{t.linha} fora da conferência: {motivo}")
            continue
        if (nova := FASE_TABELA.get((e.temporada, f"{pag}:{t.linha}"))) is not None:   # VEN2-001
            log.append(f"tabela {pag}:{t.linha} (\"{t.fase}\") é a da fase regular inteira (28 jogos): VEN2-001")
            t.fase = nova
        linhas = []
        for r in t.linhas:
            c = nome(r["nome"], r.get("cidade"))
            if not c:
                sem_nome.add(r["nome"])
            if (ct := CORRIGE_TABELA.get((e.temporada, f"{pag}:{t.linha}", r["nome"]))):   # VEN2-017 (parte 3b)
                r = {**r, **ct[0]}
                log.append(f"tabela {pag}:{t.linha}, {r['nome']}: {ct[1]}")
            linhas.append({**r, "clube": c})
        # tabela de critério de desempate (só os jogos entre os empatados e os primeiros): não é classificação
        rsssf_pag = pag if pag.startswith("venez") else ""
        acima = " ".join(linhas_pag(rsssf_pag)[max(0, t.linha - 7):t.linha]) if rsssf_pag else ""
        desempate = bool(re.search(r"won more points|points won|Article \d|against the team|top (three|five|two)|first (three|five) teams|"
                                   r"teams with (they )?tied|goal average in the accum", acima, re.I))
        # tabela da metade do campeonato ("Halfway Table"): parcial, fora da conferência
        parcial = bool(re.search(r"Halfway|Half-way|Table after|First half", " ".join(linhas_pag(rsssf_pag)[max(0, t.linha - 3):t.linha]) if rsssf_pag else "", re.I))
        tabelas.append({"t": t, "linhas": linhas, "fonte": pag, "desempate": desempate, "parcial": parcial})
    # zonas sem marca nos jogos (a página lista as rodadas juntas): o grupo sai da tabela de cada zona
    zonas: dict[str, set] = {}
    for tb in tabelas:
        # col-2: só as tabelas da fase regular (as dos quadrangulares davam grupo aos jogos da fase regular entre os clubes
        # do mesmo quadrangular)
        if tb["t"].grupo and tb["t"].grupo != "Interzonal" and len(tb["linhas"]) >= 3 and tb["t"].fase == "":
            zonas.setdefault(tb["t"].grupo, set()).update(r["clube"] for r in tb["linhas"] if r["clube"])
    if len(zonas) >= 2 and not any(set(a) & set(b) for k1, a in zonas.items() for k2, b in zonas.items() if k1 < k2):
        for jg in jogos:
            if jg["grupo"] == "" and jg["fase"] == "":
                gm_ = next((g for g, cs in zonas.items() if jg["m"] in cs), None)
                gv_ = next((g for g, cs in zonas.items() if jg["v"] in cs), None)
                if gm_ and gv_:
                    jg["grupo"] = gm_ if gm_ == gv_ else "Interzonal"
    # tabelas finais do índice por década que pertencem a esta edição (os clubes e os jogos batem)
    if _HIST is None:
        _HIST = _hist()
    clubes_ed = {x for j in jogos for x in (j["m"], j["v"]) if x}
    principal = None
    for pag, t, titulo in _HIST:
        if f"ANO {e.ano_inicio} " not in titulo or len(t.linhas) < 2 or (e.hist and f"{e.hist}:" not in titulo):
            continue
        if re.search(r"Promotion|Promoci|Liguilla|Playoff|Play-off|Relegation Round|Second|Descenso|Ascenso|Copa", titulo, re.I):
            continue   # tabelas com clubes da 2ª divisão ou de outra competição
        linhas = [{**r, "clube": e.nomes.get(r["nome"]) or clube(r["nome"], e.ano_inicio, r.get("cidade"))} for r in t.linhas]
        for r in linhas:
            if not r["clube"]:
                sem_nome.add(r["nome"])
        if e.sem_jogos:   # sem jogos: a primeira tabela do ano é a classificação; as outras só se forem dos mesmos clubes
            principal = principal or {r["clube"] for r in linhas}
            if {r["clube"] for r in linhas} <= principal:
                tabelas.append({"t": t, "linhas": linhas, "fonte": pag, "titulo": titulo, "sem_conferencia": True})
            continue
        if not all(r["clube"] in clubes_ed for r in linhas):
            continue
        tb = {"t": t, "linhas": linhas, "fonte": pag, "titulo": titulo}
        dif, _ = _melhor(tb, jogos)
        if len(dif) <= len(linhas) // 2 or {r["clube"] for r in linhas} == clubes_ed:   # a tabela do ano entra mesmo divergente
            tabelas.append(tb)
    p = {"jogos": jogos, "tabelas": tabelas, "sem_nome": sem_nome, "log": log}
    if e.soma_de:   # edição sem jogos próprios (tabela anual): confere com os jogos das fases de grupos das edições somadas
        from edicoes import EDICOES
        p["jogos_conf"] = [j for x in EDICOES if x.temporada in e.soma_de for j in preparar(x)["jogos"] if j["fase"] == ""]
        p["jogos"] = []
    return p


def soccerway_completa(e: Edicao, jogos: list[dict]) -> list[str]:
    """Parte 3b do parecer de 23/12/2026: o Soccerway (soccerway.py) nos jogos da edição.
    - SOCCERWAY_COMPLETA (VEN2-002): o jogo da fase regular ("Round N") que falta entra pelo Soccerway. Falta = nenhum jogo
      com o mesmo mandante e visitante até 3 dias de diferença; com o par invertido nesses dias, não entra (mando
      diferente entre as fontes: vai para o log). Jogo dado ("Awarded", W.O.) entra com o placar dado, como a tabela oficial
      conta.
    - SOCCERWAY_DATAS (VEN2-003, VEN2-019): o jogo de mata-mata sem data ganha a do Soccerway (mesmo mandante e visitante, um
      só candidato). O placar só é conferido fora dos pênaltis (o Soccerway soma 1 gol ao vencedor nos pênaltis)."""
    if e.temporada not in SOCCERWAY_COMPLETA | SOCCERWAY_DATAS:
        return []
    import datetime as dt
    import soccerway
    log: list[str] = []
    dia = lambda s: dt.date.fromisoformat(s) if s else None
    sws = []
    for k, s in enumerate(soccerway.jogos(e.ano_inicio)):
        m, v = clube(s["m"], e.ano_inicio), clube(s["v"], e.ano_inicio)
        if not m or not v:
            log.append(f"Soccerway: clube não reconhecido em {s['m']} x {s['v']} ({s['data']}): fica de fora")
            continue
        sws.append({**s, "cm": m, "cv": v, "k": k})
    if e.temporada in SOCCERWAY_COMPLETA:
        novos = 0
        for s in sws:
            if not s["rodada"].startswith("Round") or s["gm"] is None:
                continue
            perto = lambda jg: jg["j"].data and abs((dia(jg["j"].data) - dia(s["data"])).days) <= 3
            if any(jg["m"] == s["cm"] and jg["v"] == s["cv"] and perto(jg) for jg in jogos):
                continue
            if (inv := [jg for jg in jogos if jg["m"] == s["cv"] and jg["v"] == s["cm"] and perto(jg)]):
                x = inv[0]["j"]
                log.append(f"mando diferente — Soccerway {s['cm']} {s['gm']}-{s['gv']} {s['cv']} ({s['data']}); "
                           f"{x.texto}: {inv[0]['m']} {inv[0]['gm']}-{inv[0]['gv']} {inv[0]['v']} ({x.data}): fica o da página")
                continue
            x = rsssf_sul.Jogo(linha=100000 + s["k"], mandante=s["m"], visitante=s["v"], gm=s["gm"], gv=s["gv"],
                               rodada=int(re.sub(r"\D", "", s["rodada"]) or 0) or None, data=s["data"], fase="",
                               texto=f"soccerway_{e.ano_inicio}:{s['id']}")
            jg = {"m": s["cm"], "v": s["cv"], "gm": s["gm"], "gv": s["gv"], "fase": "", "grupo": "", "esp": "", "j": x}
            if s["situacao"] == "dado":
                x.gm_of, x.gv_of, x.gm, x.gv, x.especial = s["gm"], s["gv"], None, None, "awd"
                x.nota = f"jogo dado (W.O.; \"Awarded\" no Soccerway), {s['gm']}-{s['gv']} como na tabela oficial da Liga FUTVE"
                jg["esp"] = "awd"
            jogos.append(jg)
            novos += 1
        log.append(f"VEN2-002: {novos} jogos da fase regular que faltam na Wikipédia entram pelo Soccerway "
                   f"(data/coleta/ven-2/soccerway/sw_{e.ano_inicio}.txt)")
    if e.temporada in SOCCERWAY_DATAS:
        usados: set[int] = set()
        for jg in jogos:
            x = jg["j"]
            if jg["fase"] == "" or not eh_mata(jg["fase"]) and jg["fase"] not in ("Fase preliminar", "Final"):
                continue
            cand = [s for s in sws if s["cm"] == jg["m"] and s["cv"] == jg["v"] and not s["rodada"].startswith("Round")
                    and s["k"] not in usados]
            if x.data:   # com data: só o jogo do Soccerway até 3 dias dela (o mesmo par joga outras fases no ano)
                cand = [s for s in cand if s["data"] and abs((dia(s["data"]) - dia(x.data)).days) <= 3]
            if len(cand) != 1:
                continue
            s = cand[0]
            usados.add(s["k"])
            x.sw_id = f"soccerway:{e.ano_inicio}:{s['id']}"
            if x.data is None and s["data"]:
                x.data = s["data"]
                x.nota = (x.nota + "; " if x.nota else "") + "data pelo Soccerway"
            if s["situacao"] != "pênaltis" and jg["gm"] is not None and (s["gm"], s["gv"]) != (jg["gm"], jg["gv"]):
                log.append(f"placar diferente no Soccerway — {jg['m']} x {jg['v']} ({x.data}): {x.texto} {jg['gm']}-{jg['gv']}, "
                           f"Soccerway {s['gm']}-{s['gv']}; fica o da fonte do jogo")
    return log


def _melhor(tb: dict, jogos: list) -> tuple[list, str]:
    """Diferenças da tabela contra a variante de soma que mais se aproxima dela:
    jogos da fase da tabela entre os clubes dela; só os jogos do grupo; grupo + interzonais; todos os jogos entre eles."""
    t = tb["t"]
    clubes = {r["clube"] for r in tb["linhas"] if r["clube"]}
    fases = {j["fase"] for j in jogos}
    variantes = []
    for f in ([t.fase] if t.fase in fases else []) + sorted(fases - {t.fase}):
        variantes.append((f"fase {f or 'principal'}", [j for j in jogos if j["fase"] == f], True))
        # campanha inteira na fase, com os jogos contra quem não está na tabela (excluído, outro grupo)
        variantes.append((f"campanha na fase {f or 'principal'}", [j for j in jogos if j["fase"] == f], False))
    if t.grupo:
        variantes.append(("grupo", [j for j in jogos if j["fase"] == t.fase and j["grupo"] == t.grupo], False))
        variantes.append(("grupo + interzonais", [j for j in jogos if j["fase"] == t.fase and j["grupo"] in (t.grupo, "Interzonal")], False))
    variantes.append(("jogos de liga (sem finais e desempates)", [j for j in jogos if not eh_mata(j["fase"])], True))
    variantes.append(("campanha nos jogos de liga", [j for j in jogos if not eh_mata(j["fase"])], False))
    variantes.append(("todos os jogos", jogos, True))
    variantes.append(("campanha completa", jogos, False))
    melhor = None
    for nome, js, restringe in variantes:
        calc = soma(js, clubes if restringe else {x for j in js for x in (j["m"], j["v"])})
        dif = []
        for r in tb["linhas"]:
            pub = [r[k] for k in CONTA]
            c = calc.get(r["clube"], [0] * 6)
            if pub != c:
                dif.append((r["clube"] or r["nome"], pub, c))
        if melhor is None or len(dif) < len(melhor[0]):
            melhor = (dif, nome)
    return melhor


def conferir_tabelas(p: dict) -> list[tuple]:
    """[(fonte:linha, clube, publicado, calculado)] das linhas que não batem; tabela repetida conta uma vez."""
    difs, vistas = [], set()
    # jogos por clube na edição: tabela com mais jogos que isso é acumulada (Apertura + Clausura, promédio) e fica de fora
    por_clube: dict[str, int] = defaultdict(int)
    for j in p.get("jogos_conf") or p["jogos"]:
        if j["esp"] not in ("anulado", "n/p"):
            for x in (j["m"], j["v"]):
                por_clube[x] += 1
    teto = max(por_clube.values(), default=0)
    for tb in p["tabelas"]:
        if tb.get("sem_conferencia") or tb.get("so_fase"):   # ven-2: tabela de fase sem jogos (importar.montar)
            continue
        if sum(1 for r in tb["linhas"] if r["j"] > teto) > len(tb["linhas"]) // 2:
            tb["acumulada"] = True
            continue
        if tb.get("desempate") or tb.get("parcial"):
            continue
        # liga de turno único: tabela com no máximo 60% dos jogos é parcial (meio do campeonato, minitabela de desempate)
        so_liga = all(f == "" or eh_mata(f) for f in {j["fase"] for j in p["jogos"]})
        if so_liga and teto >= 10 and all(r["j"] <= 0.6 * teto for r in tb["linhas"]) and                 not any(j["fase"] for j in p["jogos"] if {j["m"], j["v"]} <= {r["clube"] for r in tb["linhas"]}):
            tb["parcial"] = True
            continue
        chave_t = tuple((r["clube"], r["j"], r["pts"]) for r in tb["linhas"])
        if chave_t in vistas:
            continue
        vistas.add(chave_t)
        dif, variante = _melhor(tb, p.get("jogos_conf") or p["jogos"])
        tb["ok"] = not dif
        tb["variante"] = variante
        difs += [(f"{tb['fonte']}:{tb['t'].linha}", *d) for d in dif]
    return difs


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    args = [a for a in sys.argv[1:] if a != "-v"]
    detalhe = "-v" in sys.argv
    tot_ok = 0
    for e in EDICOES:
        if args and e.temporada not in args:
            continue
        p = preparar(e)
        difs = conferir_tabelas(p)
        n_tab = len({tuple((r["clube"], r["j"]) for r in tb["linhas"]) for tb in p["tabelas"]})
        if not difs and not p["sem_nome"] and (n_tab or e.sem_jogos):
            tot_ok += 1
            if not detalhe:
                continue
        print(f"{e.temporada:20s} jogos {len(p['jogos']):4d}  tabelas {n_tab}  linhas divergentes {len(difs)}  sem nome {len(p['sem_nome'])}")
        if p["sem_nome"]:
            print("    sem nome:", sorted(p["sem_nome"])[:12])
        for d in difs[: (40 if detalhe else 4)]:
            print("    ", d)
    print("edições sem problema:", tot_ok)
