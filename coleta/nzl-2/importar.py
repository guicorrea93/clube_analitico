"""Ligas regionais da Nova Zelândia, o 2º nível (nzl-2): não houve 2ª divisão nacional; abaixo da liga nacional jogavam
em paralelo as ligas das três regiões (Northern, Central e Southern League). Grava o pacote em data/coleta/nzl-2/pacote/
e o relatório em docs/coleta/nzl-2.md.

Escopo aprovado pelo Guilherme em 22/12/2026, depois de pesquisa a fundo: uma edição por temporada, com as ligas
regionais como grupos da 1ª fase; campeão só onde houve decisão nacional (o playoff de acesso de 1970 a 1975), e nos
outros anos a edição fica sem campeão (D-31), com o campeão de cada liga no 1º lugar do grupo e na observação. Em
partes, um commit cada: parte 1 = 1970-1992 (as 3 ligas, enquanto houve a National Soccer League); depois 1993-2003,
2004/05-2020/21 e 2021-2026, a decidir.

Parte 1 (1970-1992):
- a divisão de cima de cada liga regional: Northern League (Premier League em 1970, Div One de 1971 a 1983 e Premier de
  1984 em diante), Central League (Div One até 1991, Premier em 1992) e Southern League (Div One; zonas Norte e Sul em
  1974 e de 1980 a 1986, com final de ida e volta ou playoff de 4 entre elas);
- Northern League 1983: classificatória de 14 em turno único, depois os 6 primeiros em turno e returno (grupo A, que dá
  o título) e os outros 8 em turno único, com os jogos da classificatória entre eles somados (grupo B): a matriz do B
  repete o jogo da classificatória, e é por ela que se sabe o mando desses jogos;
- o playoff de acesso à National Soccer League (1970-1975): os campeões regionais e, de 1971 em diante, o último da NSL,
  pela RSSSF (nz70 a nz75); o vencedor é o campeão da edição. De 1976 em diante os campeões subiam direto ou por playoff
  sem os jogos na fonte (1983-1985, 1991): a edição fica sem campeão, com o que se sabe na observação;
- fontes: Ultimate NZ Soccer (ultimatenzsoccer.com, de Jeremy Ruane: matriz de resultados e tabela de cada liga e ano,
  as notas de rodapé, as finais da Southern League e o quadro de honra de cada liga) e RSSSF (os playoffs nacionais);
- clubes: os nomes da nzl-copa e da nzl-1 (coleta/nzl-copa/clubes_copa.py); o "Courier Rangers" da Northern League é o
  clube de Auckland (Otahuhu), não o Christchurch Rangers (que jogava a Southern League no mesmo ano); quando a matriz e
  a tabela dão nomes diferentes ao mesmo time, vale o da tabela ("Whangarei" x "Whangarei City", 1972-1973).

Uso: python coleta/nzl-2/importar.py
"""
from __future__ import annotations

import csv
import json
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parent.parent
sys.path.insert(0, str(AQUI))
sys.path.insert(0, str(AQUI.parent / "comum-oceania"))
import clubes_nzl2 as cn  # noqa: E402
import rsssf_oce  # noqa: E402
import unzs  # noqa: E402

cc = cn   # chave()
clube, NOMES, RESERVAS = cn.clube, cn.NOMES, cn.RESERVAS

SLUG = "nzl-2"
PASTA = RAIZ / "data" / "coleta" / SLUG
PACOTE = PASTA / "pacote"
RSSSF_NZL1 = RAIZ / "data" / "coleta" / "nzl-1" / "rsssf"
RELATORIO = RAIZ / "docs" / "coleta" / f"{SLUG}.md"
ANOS = range(1970, 1993)
REGIOES = ("Northern", "Central", "Southern")
F1, F_N83, F_SUL, F_NAC = "Ligas regionais", "Northern League: 2ª fase", "Southern League: decisão", "Playoff de acesso"
# playoff de acesso à NSL na RSSSF: ano -> (linha inicial, linha final) em rsssf_oce.texto(nzAA.html)
PLAYOFF = {1970: (34, 44), 1971: (43, 60), 1972: (47, 53), 1973: (44, 61), 1974: (44, 61), 1975: (44, 61)}
# tabelas com os nomes trocados: (ano, grupo) -> {nome na tabela: nome certo}
TROCA_TABELA = {(1989, "Central League"): {"Wellington Olympic": "Wellington United", "Wellington United": "Wellington Olympic"}}
# (a RSSSF, nz89: "7.Wellington United B 22 9 4 9 39-43 31", "8.Wellington Olympic 22 7 8 7 42-36 29", como na matriz)
OBS = {
    1970: "o playoff de acesso foi entre os três campeões regionais; o da Southern League foi o Caversham, 2º, no lugar do "
          "campeão; a RSSSF chama o Mount Albert de \"Mt Albert-Ponsonby\" (a fusão com o Ponsonby, feita para a NSL de "
          "1971)",
    1971: "o último da NSL (Western Suburbs) jogou o playoff de acesso com os três campeões regionais e caiu",
    1972: "a RSSSF tem só o playoff entre o Hamilton (Northern) e o Wellington Diamond United (Central), com o jogo-desempate "
          "em Wanganui; o campeão da Southern League (Invercargill City) não aparece nele",
    1973: "o último da NSL (Caversham) jogou o playoff de acesso com os três campeões regionais e caiu",
    1974: "o campeão da Southern League saiu de um playoff entre os dois primeiros de cada zona; o último da NSL (Wellington "
          "Diamond United) jogou o playoff de acesso e caiu",
    1975: "o último da NSL (Wellington City) jogou o playoff de acesso e caiu",
    1976: "sem playoff: os três campeões regionais (Hamilton, Nelson United e Dunedin City) subiram direto para a NSL de "
          "1977, que passou a 12 clubes (RSSSF)",
    1983: "houve playoff de acesso, sem os jogos na fonte: a Auckland University subiu; Stop Out e Christchurch Rangers não "
          "(RSSSF)",
    1984: "houve playoff de acesso, sem os jogos na fonte: Stop Out e Christchurch Rangers não subiram (RSSSF)",
    1985: "houve playoff de acesso, sem os jogos na fonte, ganho pela University, último da NSL, que ficou nela; Takapuna "
          "e Christchurch Rangers não subiram (RSSSF)",
    1986: "o Mount Maunganui (Northern) e o Napier City Rovers (Central) subiram para a NSL de 1987, que passou a 14 clubes, "
          "com o Hutt Valley United, time de vários clubes (RSSSF)",
    1991: "o Papatoetoe (Northern) subiu depois de um playoff, sem o placar na fonte, contra o Wellington Olympic "
          "(Central); o Dunedin City (Southern) não jogou, pelo custo das viagens (RSSSF)",
    1992: "a NSL acabou: as ligas regionais de 1993 viraram a 1ª fase da Superclub Competition (nzl-1)",
}


def nome_regiao(r: str) -> str:
    return f"{r} League"


# ---------------------------------------------------------------- blocos do 2º nível
def grupos_do_ano(reg: str, ano: int) -> list[tuple[str, str, unzs.Bloco]]:
    """[(fase, grupo, bloco)] do 2º nível, juntando a matriz e a tabela que a página separa (Southern 1985)."""
    bs = unzs.blocos(reg, ano)
    junt: list[unzs.Bloco] = []
    for b in bs:
        if junt and b.nome == junt[-1].nome and not b.linhas_matriz and not junt[-1].tabela:
            junt[-1].tabela = b.tabela
        else:
            junt.append(b)
    out = []
    for b in junt:
        n = b.nome
        if reg == "Northern":
            ok = {1970: ("Premier League",), 1983: ("Div One Grading", "Div One A", "Div One B")}.get(
                ano, ("Div One",) if ano <= 1982 else ("Premier",))
            if n not in ok:
                continue
            if n in ("Div One A", "Div One B"):
                out.append((F_N83, f"Northern League {n[-1]}", b))
            else:
                out.append((F1, "Northern League", b))
        elif reg == "Central":
            if n == ("Div One" if ano <= 1991 else "Premier"):
                out.append((F1, "Central League", b))
        else:
            if n == "Div One":
                out.append((F1, "Southern League", b))
            elif n in ("Div One North", "Div One South"):
                out.append((F1, "Southern League " + ("Norte" if n.endswith("North") else "Sul"), b))
            elif n.lower() == "promotion play-offs" and ano in (1974, 1984):
                out.append((F_SUL, "Southern League (playoff)", b))
    return out


def honra() -> dict[tuple[str, int], str]:
    """Campeão da divisão de cima de cada liga pelo quadro de honra ("Woolston WMC (N) Caversham (S)")."""
    out = {}
    for reg in REGIOES:
        ls = unzs.linhas(f"{reg}_honra.htm")
        for c in ls:
            if not c or not re.fullmatch(r"\d{4}", c[0]) or int(c[0]) not in ANOS:
                continue
            a = int(c[0])
            if reg == "Northern":
                v = c[1] if a == 1970 or a >= 1984 else c[2]
            elif reg == "Central":
                v = c[2] if a <= 1991 else c[1]
            else:
                v = c[3]
            if v and (reg, a) not in out:   # a 1ª tabela da página (as de baixo são outras listas)
                out[(reg, a)] = v
    return out


# ---------------------------------------------------------------- notas
def nota_pt(letra: str, texto: str) -> str:
    return f"nota do Ultimate NZ Soccer ({letra}): \"{texto}\""


def vencedor_wo(texto: str, m: str, v: str) -> str | None:
    """Quem venceu sem placar: "X won by default (over Y)", "X defaulted ... who were awarded the points"."""
    t = cc.chave(texto)
    for lado, outro in ((m, v), (v, m)):
        if t.startswith(cc.chave(lado)) and "won by default" in t:
            return lado
        if t.startswith(cc.chave(lado)) and "defaulted" in t:
            return outro
    return None


# ---------------------------------------------------------------- RSSSF: playoff nacional
def playoff_nacional(ano: int) -> tuple[list[dict], list[dict]]:
    ls = rsssf_oce.texto(RSSSF_NZL1 / f"nz{ano % 100}.html")
    ini, fim = PLAYOFF[ano]
    jogos, tab = [], []
    neutro = ""
    for k in range(ini, fim + 1):
        l = ls[k - 1]
        if (m := re.match(r"^\[at (.+)\]\s*$", l.strip())):
            neutro = m[1]
            continue
        if (m := re.match(r"^(\S.*?)\s+(\d+)-(\d+)\s+(\S.*?)\s*$", l)) and not re.search(r"\d\s+\d", m[1]):
            jogos.append({"m": m[1], "v": m[4], "gm": int(m[2]), "gv": int(m[3]), "esp": "", "linha": k, "neutro": neutro})
            continue
        if (m := re.match(r"^(\S.*?)\s+n/p\s+(\S.*?)\s*$", l)):
            jogos.append({"m": m[1], "v": m[2], "gm": None, "gv": None, "esp": "n/p", "linha": k, "neutro": ""})
            continue
        if (m := re.match(r"^(\S.*?)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)-\s*(\d+)\s+(\d+)p?\s*$", l)):
            tab.append({"nome": m[1], "j": int(m[2]), "v": int(m[3]), "e": int(m[4]), "d": int(m[5]), "gp": int(m[6]),
                        "gc": int(m[7]), "pts": int(m[8]), "linha": k})
    return jogos, tab


# ---------------------------------------------------------------- conferência
def tabela_dos_jogos(jogos: list[dict], pv: int) -> dict[str, list[int]]:
    t: dict[str, list[int]] = defaultdict(lambda: [0] * 7)   # j v e d gp gc pts
    for j in jogos:
        if j["esp"] == "n/p":
            continue
        for c, gp, gc, venc in ((j["m"], j["gm"], j["gv"], j.get("venc")), (j["v"], j["gv"], j["gm"], j.get("venc"))):
            r = t[c]
            r[0] += 1
            if gp is None:   # W.O. sem placar
                if venc == c:
                    r[1] += 1
                    r[6] += pv
                else:
                    r[3] += 1
                continue
            r[4] += gp
            r[5] += gc
            if gp > gc:
                r[1] += 1
                r[6] += pv
            elif gp == gc:
                r[2] += 1
                r[6] += 1
            else:
                r[3] += 1
    return t


def pontos_por_vitoria(tab: list[dict]) -> int | None:
    c = Counter()
    for r in tab:
        if r["pts"] == 2 * r["v"] + r["e"]:
            c[2] += 1
        if r["pts"] == 3 * r["v"] + r["e"]:
            c[3] += 1
    return c.most_common(1)[0][0] if c else None


def _csv(arq: str, cab: list[str], linhas: list[list]) -> None:
    with open(PACOTE / arq, "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(cab)
        w.writerows(linhas)


# ---------------------------------------------------------------- principal
def main() -> None:
    sys.stdout.reconfigure(encoding="utf-8")
    PACOTE.mkdir(parents=True, exist_ok=True)
    hon = honra()
    ed_l, fa_l, pa_l, cl_l, tp_l, co_l, resumo, avisos, alinhados = [], [], [], [], [], [], [], [], []
    for ano in ANOS:
        jogos: list[dict] = []          # todos os jogos da edição, na ordem
        grupos: dict[tuple[str, str], dict] = {}   # (fase, grupo) -> {"tab": [...], "jogos": [...], "pv": n, "fonte": ...}
        campeoes_reg: dict[str, str] = {}
        for reg in REGIOES:
            notas = unzs.notas(reg, ano)
            gs = grupos_do_ano(reg, ano)
            if not gs:
                raise AssertionError(("sem 2º nível", reg, ano))
            grading = {}   # Northern 1983: par -> jogo da classificatória
            for fase, grupo, b in gs:
                troca = TROCA_TABELA.get((ano, grupo), {})
                for r in b.tabela:
                    if r["nome"] in troca:
                        r["nome_fonte"], r["nome"] = r["nome"], troca[r["nome"]]
                # nomes: matriz e tabela; vale o da tabela quando os dois dão nomes diferentes ao mesmo time
                tab_cl = [clube(r["nome"], ano) for r in b.tabela]
                mat_cl = {t: clube(t, ano) for t in b.times}
                if b.times and b.tabela:
                    sobra_m = [t for t, c in mat_cl.items() if c not in tab_cl]
                    sobra_t = [c for c in tab_cl if c not in mat_cl.values()]
                    if len(sobra_m) != len(sobra_t) or len(sobra_m) > 1:
                        raise AssertionError((reg, ano, grupo, sobra_m, sobra_t))
                    for t, c in zip(sobra_m, sobra_t):
                        alinhados.append(f"{ano}, {grupo}: \"{t}\" (matriz) = \"{c}\" (tabela)")
                        NOMES[mat_cl[t]][f"unzs:{t}"].remove(ano)
                        NOMES[c][f"unzs:{t}"].append(ano)
                        mat_cl[t] = c
                g = grupos.setdefault((fase, grupo), {"tab": [], "jogos": [], "fonte": f"Ultimate NZ Soccer ({reg}_{ano})",
                                                      "linha": b.linha})
                for r, c in zip(b.tabela, tab_cl):
                    g["tab"].append({**r, "clube": c})
                bjs = b.jogos()
                if grupo == "Northern League B":
                    novos = []
                    pares = defaultdict(list)
                    for j in bjs:
                        pares[frozenset((j.mandante, j.visitante))].append(j)
                    for par, js in pares.items():
                        gj = grading.get(par)
                        if gj is None or len(js) != 2:
                            raise AssertionError(("1983 B", par, js))
                        def igual(j):
                            a = (gj["gm"], gj["gv"]) if mat_cl[j.mandante] == gj["m"] else (gj["gv"], gj["gm"])
                            return (j.gm, j.gv) == a
                        repete = next((j for j in js if igual(j)), None)
                        if repete is None:
                            raise AssertionError(("1983 B sem o jogo da classificatória", par))
                        # o jogo da classificatória ganha o mando da matriz do B
                        gj["m"], gj["v"] = mat_cl[repete.mandante], mat_cl[repete.visitante]
                        gj["gm"], gj["gv"] = repete.gm, repete.gv
                        gj["obs"] = [o for o in gj["obs"] if not o.startswith("mando")] + \
                            ["o mando vem da matriz do grupo B da 2ª fase, que repete este jogo"]
                        g["jogos"].append(gj)   # conta também na tabela do B
                        novos += [j for j in js if j is not repete]
                    bjs = novos
                for j in bjs:
                    m, v = mat_cl[j.mandante], mat_cl[j.visitante]
                    d = {"fase": fase, "grupo": grupo, "m": m, "v": v, "gm": j.gm, "gv": j.gv, "esp": "", "obs": [],
                         "fonte_id": f"unzs:{reg}_{ano}:{j.linha}", "fonte": "Ultimate NZ Soccer", "cidade": ""}
                    if j.turno_unico:
                        d["obs"].append("mando não informado (turno único, matriz em triângulo): o 1º time é o da linha")
                    if j.texto.upper() == "DNP" or j.texto.lower() == "np":
                        d["esp"] = "n/p"
                        d["obs"].append("não jogado (\"DNP\" na matriz)")
                    elif j.letra:
                        txt = notas.get(j.letra)
                        if txt is None:
                            raise AssertionError(("nota sem texto", reg, ano, j))
                        if j.gm is None:
                            venc = vencedor_wo(txt, j.mandante, j.visitante)
                            if venc is None:
                                raise AssertionError(("W.O. sem vencedor", reg, ano, j, txt))
                            d["esp"] = "wo"
                            d["venc"] = mat_cl[venc]
                            d["obs"].append(f"vitória do {mat_cl[venc]} por W.O., sem placar")
                        d["obs"].append(nota_pt(j.letra, txt))
                    elif j.gm is None:
                        raise AssertionError(("célula", reg, ano, j))
                    g["jogos"].append(d)
                    jogos.append(d)
                    if grupo == "Northern League" and ano == 1983:
                        grading[frozenset((j.mandante, j.visitante))] = d
            # campeão regional
            if reg == "Southern" and any(gr != "Southern League" for _, gr, _ in gs):
                pass   # decidido na decisão da Southern League (abaixo)
            else:
                gr = "Northern League A" if (reg, ano) == ("Northern", 1983) else nome_regiao(reg)
                fs = F_N83 if gr.endswith(" A") else F1
                campeoes_reg[reg] = grupos[(fs, gr)]["tab"][0]["clube"]
        # Southern League: final de ida e volta (1980-1986) ou playoff de 4 (1974, 1984)
        dividida = any(gr.startswith("Southern League ") for _, gr in grupos)
        fin = [f for f in unzs.finais("Southern", ano) if not re.fullmatch(r"\d+-\d+", f[3]) and re.search(r"[a-z]", f[3])
               and "won" in f[4]] if dividida else []
        if (F_SUL, "Southern League (playoff)") in grupos:
            campeoes_reg["Southern"] = grupos[(F_SUL, "Southern League (playoff)")]["tab"][0]["clube"]
        elif fin:
            (a, p1, p2, b, nota, lin), = fin
            ca, cb = clube(a, ano), clube(b, ano)
            g = grupos.setdefault((F_SUL, ""), {"tab": [], "jogos": [], "fonte": "", "linha": lin})
            g1 = [int(x) for x in p1.split("-")]
            g2 = [int(x) for x in p2.split("-")]
            for k, (m, v, gm, gv) in enumerate(((ca, cb, g1[0], g1[1]), (cb, ca, g2[1], g2[0])), 1):
                d = {"fase": F_SUL, "grupo": "", "m": m, "v": v, "gm": gm, "gv": gv, "esp": "",
                     "obs": [f"{k}º jogo da final entre os campeões das zonas Norte e Sul"] +
                            ([f"nota do Ultimate NZ Soccer: \"{nota}\""] if k == 2 and nota else []),
                     "fonte_id": f"unzs:Southern_{ano}:{lin}", "fonte": "Ultimate NZ Soccer", "cidade": ""}
                g["jogos"].append(d)
                jogos.append(d)
            ag_a, ag_b = g1[0] + g2[0], g1[1] + g2[1]
            if ag_a == ag_b:
                raise AssertionError(("final empatada", ano))
            campeoes_reg["Southern"] = ca if ag_a > ag_b else cb
            if not nota or campeoes_reg["Southern"] != (ca if cc.chave(nota).startswith(cc.chave(a)) else cb):
                avisos.append(f"{ano}: final da Southern League: nota \"{nota}\" x agregado")
        elif any(gr.startswith("Southern League ") for _, gr in grupos):
            raise AssertionError(("Southern sem decisão", ano))
        # conferência com o quadro de honra
        for reg in REGIOES:
            h = hon.get((reg, ano), "")
            if not h:
                avisos.append(f"{ano}: {reg} sem quadro de honra")
                continue
            partes = re.split(r"\s*\((?:N|S)\)\s*", h)
            hc = {clube(p, ano, "honra") for p in partes if p.strip()}
            if reg == "Southern" and dividida:   # o quadro de honra dá o 1º de cada zona
                quem = {g["tab"][0]["clube"] for (f, gr), g in grupos.items() if f == F1 and gr.startswith("Southern League ")}
            else:
                quem = {campeoes_reg[reg]}
            if not all(any(cc.chave(h2).startswith(cc.chave(q)) or cc.chave(q).startswith(cc.chave(h2)) for h2 in hc)
                       for q in quem):
                avisos.append(f"{ano}: {reg}: 1º da fonte {', '.join(sorted(quem))} x quadro de honra \"{h}\"")
        # playoff nacional
        camp = vice = ""
        cl_ed = []
        if ano in PLAYOFF:
            pj, pt = playoff_nacional(ano)
            g = grupos.setdefault((F_NAC, ""), {"tab": [], "jogos": [], "fonte": f"RSSSF (nz{ano % 100})", "linha": 0})
            for k, x in enumerate(pj):
                d = {"fase": F_NAC, "grupo": "", "m": clube(x["m"], ano, "rsssf"), "v": clube(x["v"], ano, "rsssf"),
                     "gm": x["gm"], "gv": x["gv"], "esp": x["esp"], "obs": [], "fonte": "RSSSF",
                     "fonte_id": f"rsssf:nz{ano % 100}:{x['linha']}", "cidade": ""}
                if x["esp"] == "n/p":
                    d["obs"].append("não jogado (\"n/p\" na RSSSF)")
                if x["neutro"]:
                    d["obs"].append(f"jogo-desempate em campo neutro ({x['neutro']})")
                    d["cidade"] = "Wanganui"
                elif ano == 1972:
                    d["obs"].append(f"{k + 1}º jogo do playoff (ida e volta)")
                g["jogos"].append(d)
                jogos.append(d)
            for r in pt:
                g["tab"].append({**r, "clube": clube(r["nome"], ano, "rsssf"), "pos": len(g["tab"]) + 1})
            if pt:
                camp, vice = g["tab"][0]["clube"], g["tab"][1]["clube"]
                cl_ed = g["tab"]
            else:   # 1972: Wellington Diamond United x Hamilton, decidido no jogo-desempate
                dj = g["jogos"][-1]
                camp, vice = (dj["m"], dj["v"]) if dj["gm"] > dj["gv"] else (dj["v"], dj["m"])
                cl_ed = [{"clube": camp, "pos": 1}, {"clube": vice, "pos": 2}]
        # ---- grava a edição
        pvs = Counter()
        for (fase, grupo), g in grupos.items():
            g["pv"] = pontos_por_vitoria(g["tab"]) if g["tab"] else None
            if g["pv"]:
                pvs[g["pv"]] += len(g["tab"])
        pv = pvs.most_common(1)[0][0]
        outros_pv = sorted({gr for (f, gr), g in grupos.items() if g["pv"] and g["pv"] != pv and gr})
        conf, diverg, detalhes = 0, 0, []
        for (fase, grupo), g in grupos.items():
            if not g["tab"] or not g["jogos"]:
                continue
            conf += 1
            calc = tabela_dos_jogos(g["jogos"], g["pv"] or pv)
            difs = []
            for r in g["tab"]:
                c = calc.get(r["clube"], [0] * 7)
                pub = [r["j"], r["v"], r["e"], r["d"], r["gp"], r["gc"], r["pts"]]
                if c[:6] != pub[:6] or c[6] != pub[6]:
                    difs.append(f"{r['clube']} {'/'.join(map(str, pub))} x jogos {'/'.join(map(str, c))}")
            if difs:
                diverg += 1
                detalhes.append(f"{ano}, {grupo or fase}: " + "; ".join(difs))
        n = 0
        for d in jogos:
            n += 1
            pa_l.append([f"{ano}-{n:04d}", ano, d["fase"], d["grupo"], "", "", "", d["m"], d["v"],
                         "" if d["gm"] is None else d["gm"], "" if d["gv"] is None else d["gv"], "", "", d["esp"],
                         "", d["cidade"], "", d["fonte"], d["fonte_id"], "", "; ".join(d["obs"])])
        for (fase, grupo), g in grupos.items():
            for r in g["tab"]:
                tp_l.append([ano, fase, grupo, r["pos"], r.get("nome_fonte", r["nome"]), r["clube"], r["j"], r["v"], r["e"], r["d"], r["gp"],
                             r["gc"], r["pts"], g["fonte"] if g["fonte"] else "Ultimate NZ Soccer"])
        for r in cl_ed:
            cl_l.append([ano, r["pos"], r["clube"], r.get("j", ""), r.get("v", ""), r.get("e", ""), r.get("d", ""),
                         r.get("gp", ""), r.get("gc", ""), r.get("pts", ""), "",
                         "campeao" if r["pos"] == 1 else ("vice" if r["pos"] == 2 else ""),
                         f"RSSSF (nz{ano % 100})", "campanha no playoff de acesso"])
        fases_ed = []
        for (fase, grupo) in grupos:
            if fase not in [f for f, *_ in fases_ed]:
                fases_ed.append((fase,))
        ordem = 0
        for (fase,) in fases_ed:
            ordem += 1
            ngr = sum(1 for f, gr in grupos if f == fase and gr)
            if fase == F1:
                fa_l.append([ano, ordem, fase, "grupos", ngr, "pontos_corridos",
                             "as ligas regionais em paralelo, abaixo da National Soccer League; o 1º de cada uma é o "
                             "campeão regional" + (" (a Southern League em duas zonas, com decisão entre elas)"
                                                   if any(gr.startswith("Southern League ") for f, gr in grupos) else "")])
            elif fase == F_N83:
                fa_l.append([ano, ordem, fase, "grupos", 2, "pontos_corridos",
                             "os 6 primeiros da classificatória em turno e returno (grupo A, que decide o título); os "
                             "outros 8 em turno único, com os jogos da classificatória entre eles somados (grupo B)"])
            elif fase == F_SUL:
                if (F_SUL, "Southern League (playoff)") in grupos:
                    fa_l.append([ano, ordem, fase, "grupos", 1, "pontos_corridos",
                                 "os dois primeiros de cada zona em turno e returno; o 1º é o campeão da Southern League"])
                else:
                    fa_l.append([ano, ordem, fase, "mata_mata", "", "ida_volta",
                                 "os campeões das zonas Norte e Sul; o vencedor no agregado é o campeão da Southern League"])
            else:
                if ano == 1972:
                    fa_l.append([ano, ordem, fase, "mata_mata", "", "ida_volta",
                                 "os campeões regionais da Northern e da Central League; empatado o agregado, jogo-desempate"
                                 " em campo neutro; o vencedor sobe para a NSL e é o campeão da edição"])
                else:
                    fa_l.append([ano, ordem, fase, "liga", "", "pontos_corridos",
                                 "os três campeões regionais" + (" e o último da NSL" if ano >= 1971 else "") +
                                 " em turno e returno; o 1º joga a NSL no ano seguinte e, se vem das ligas regionais, é "
                                 "o campeão da edição"])
        clubes_ed = {d["m"] for d in jogos} | {d["v"] for d in jogos} | \
            {r["clube"] for g in grupos.values() for r in g["tab"]}
        tam = {gr: len(g["tab"]) for (f, gr), g in grupos.items() if f == F1}
        formato = "ligas regionais (" + ", ".join(f"{gr.replace(' League', '')} {k}" for gr, k in tam.items()) + " clubes)"
        if (F_N83, "Northern League A") in grupos:
            formato += " + 2ª fase da Northern League (grupos A e B)"
        if any(f == F_SUL for f, _ in grupos):
            formato += " + " + ("playoff da Southern League (4 clubes)" if (F_SUL, "Southern League (playoff)") in grupos
                                else "final da Southern League (ida e volta)")
        if ano in PLAYOFF:
            formato += " + playoff de acesso à NSL" + (" (ida e volta e desempate)" if ano == 1972 else
                                                       f" ({len(cl_ed)} clubes)")
        if not campeoes_reg.get("Southern"):
            raise AssertionError(("sem campeão da Southern", ano))
        obs = "campeões regionais: " + ", ".join(f"{nome_regiao(r)} {campeoes_reg[r]}" for r in REGIOES)
        if OBS.get(ano):
            obs += "; " + OBS[ano]
        if outros_pv:
            obs += f"; {pv} pontos por vitória, salvo {', '.join(outros_pv)} ({5 - pv})"
        if not camp:
            obs += "; sem campeão: não houve decisão nacional entre os campeões regionais (D-31)"
        ed_l.append([ano, ano, ano, f"Ligas regionais {ano}", len(clubes_ed), pv, 1, 0, formato, camp, vice, "",
                     "Ultimate NZ Soccer + RSSSF" if ano in PLAYOFF else "Ultimate NZ Soccer", obs, ""])
        gols = sum((d["gm"] or 0) + (d["gv"] or 0) for d in jogos)
        esperados = 0
        for (f, gr), g in grupos.items():
            k = len(g["tab"])
            if f == F1 and gr == "Northern League" and ano == 1983:
                esperados += k * (k - 1) // 2
            elif gr == "Northern League B":
                esperados += k * (k - 1) // 2   # os novos (os da classificatória já contam na 1ª fase)
            elif g["jogos"] and k:
                esperados += k * (k - 1)
            elif not k:
                esperados += len(g["jogos"])
        jogos_com_matriz = len(jogos)
        sem_matriz = [gr for (f, gr), g in grupos.items() if g["tab"] and not g["jogos"]]
        co_l.append([ano, jogos_com_matriz, "", conf, diverg, gols, 0,
                     ("tabela sem os jogos: " + ", ".join(sem_matriz) if sem_matriz else "") +
                     (f"; esperados {esperados} nos grupos com jogos" if esperados else "")])
        resumo.append((ano, len(jogos), gols, camp or "-", vice or "-", formato, campeoes_reg, sem_matriz))
        avisos += detalhes
    # ---- arquivos
    _csv("edicoes.csv", ["temporada", "ano_inicio", "ano_fim", "nome_oficial", "num_clubes", "pontos_vitoria", "pontos_empate",
                         "pontos_derrota", "formato", "campeao", "vice", "co_campeao", "fontes", "observacao", "oficial"], ed_l)
    _csv("fases.csv", ["temporada", "ordem", "fase", "tipo", "num_grupos", "formato_serie", "criterio"], fa_l)
    _csv("partidas.csv", ["id", "temporada", "fase", "grupo", "rodada", "data", "hora", "mandante", "visitante", "gols_mandante",
                          "gols_visitante", "penaltis_mandante", "penaltis_visitante", "resultado_especial", "estadio", "cidade",
                          "publico", "fonte", "fonte_id", "gols_texto", "observacao"], pa_l)
    _csv("gols.csv", ["partida_id", "clube", "jogador", "minuto", "acrescimo", "tipo", "fonte"], [])
    _csv("cartoes.csv", ["partida_id", "clube", "jogador", "minuto", "acrescimo", "cor", "fonte"], [])
    _csv("classificacao_final.csv", ["temporada", "posicao", "clube", "jogos", "vitorias", "empates", "derrotas", "gols_pro",
                                     "gols_contra", "pontos", "ajuste_pontos", "situacao", "fonte", "observacao"], cl_l)
    _csv("tabelas_publicadas.csv", ["temporada", "fase", "grupo", "posicao", "nome_fonte", "clube", "jogos", "vitorias",
                                    "empates", "derrotas", "gols_pro", "gols_contra", "pontos", "fonte"], tp_l)
    _csv("artilheiros.csv", ["temporada", "jogador", "clube", "gols", "fonte"], [])
    _csv("conferencia.csv", ["temporada", "jogos", "jogos_esperados", "tabelas_conferidas", "tabelas_divergentes", "gols",
                             "gols_com_autor", "observacao"], co_l)
    clubes_l = []
    for c in sorted(NOMES):
        anos = {k: a for k, a in NOMES[c].items() if a}
        if not anos:
            continue
        cid, reg = cn.cidade_regiao(c)
        nf = "|".join(f"{k}:{min(a)}" + (f"-{max(a)}" if max(a) != min(a) else "") for k, a in sorted(anos.items()))
        clubes_l.append([c, reg, cid, "NZL", nf])
    _csv("clubes.csv", ["clube", "regiao", "cidade", "pais", "nomes_fonte"], clubes_l)
    comp = {"slug": SLUG, "nome": "Ligas Regionais da Nova Zelândia", "nome_curto": "Neozelandês 2ª div.", "tipo": "liga",
            "nivel": 2, "pais": "NZL", "pais_nome": "Nova Zelândia", "regiao": None, "confederacao": "OFC",
            "rotulo_painel": "Neozelandês 2ª divisão", "menu_painel": "Nova Zelândia · 2ª divisão",
            "do_painel": "das ligas regionais da Nova Zelândia", "o_painel": "as ligas regionais da Nova Zelândia",
            "observacao": "2º nível da Nova Zelândia, que nunca teve 2ª divisão nacional: abaixo da National Soccer League "
                          "(1970-1992) jogavam em paralelo as ligas das três regiões, a Northern, a Central e a Southern "
                          "League, que aqui são os grupos de uma edição por temporada. O campeão da edição é o vencedor do "
                          "playoff de acesso entre os campeões regionais (1970-1975); nos outros anos não houve decisão "
                          "nacional e a edição fica sem campeão, com o campeão de cada liga no 1º lugar do grupo. Jogos e "
                          "tabelas do Ultimate NZ Soccer; os playoffs, da RSSSF. Por enquanto, 1970-1992."}
    (PACOTE / "competicao.json").write_text(json.dumps(comp, ensure_ascii=False, indent=1), encoding="utf-8")
    # ---- relatório
    out = ["# Coleta: Ligas Regionais da Nova Zelândia, o 2º nível (`nzl-2`)", "",
           "Gerado por `python coleta/nzl-2/importar.py`. Pacote em `data/coleta/nzl-2/pacote/`.", "", "## Resumo", "",
           f"- {len(resumo)} edições (1970-1992), {sum(r[1] for r in resumo)} jogos, {sum(r[2] for r in resumo)} gols, "
           f"{len(clubes_l)} clubes.",
           "- Escopo aprovado pelo Guilherme em 22/12/2026 (docstring de `coleta/nzl-2/importar.py`): parte 1 de 4.", "",
           "## Fontes", "",
           "- **Ultimate NZ Soccer** (`data/coleta/nzl-2/unzs/`, de Jeremy Ruane): página de cada ano de cada liga regional "
           "(matriz de resultados, tabela e notas), as finais da Southern League e o quadro de honra.",
           "- **RSSSF** (`data/coleta/nzl-1/rsssf/nz70` a `nz92`): o playoff de acesso de 1970 a 1975 e as notas sobre o "
           "acesso.", "",
           "## Edição a edição", "",
           "| Ano | Jogos | Gols | Campeão | Vice | Campeões regionais (N / C / S) | Formato |", "|---|---|---|---|---|---|---|"]
    out += [f"| {a} | {n} | {g} | {c} | {v} | {cr['Northern']} / {cr['Central']} / {cr['Southern']} | {fm} |"
            for a, n, g, c, v, fm, cr, _ in resumo]
    out += ["", "## Decisões", "", *[f"- {a}: {t}." for a, t in OBS.items()],
            "- Jogos com nota de rodapé (jogador irregular: os pontos foram para o adversário, o placar ficou): o placar "
            "da matriz, com a nota na observação; a tabela publicada tem os pontos da decisão.",
            "- Times com nomes diferentes na matriz e na tabela (vale o da tabela):", *[f"  - {x}" for x in alinhados or ["nenhum"]],
            "- \"Courier Rangers\" (Northern League, Auckland) fica separado do Christchurch Rangers (Southern League). A "
            "nzl-1 e a nzl-copa juntam os dois: a corrigir lá, quando o Guilherme mandar.", "",
            "## Tabelas sem os jogos (só a tabela publicada)", "",
            *[f"- {a}: {', '.join(sm)}" for a, *_, sm in resumo if sm], "",
            "## Conferência (tabela publicada x tabela dos jogos; quadro de honra)", "",
            *([f"- {x}" for x in avisos] or ["- tudo confere"]), "",
            "## O que não deu para coletar", "",
            "- Datas, rodadas, autores dos gols e público (a matriz só tem o placar); os jogos das tabelas sem matriz; o "
            "playoff de acesso de 1983-1985 e 1991 (sem os jogos na fonte); o playoff da Southern League de 1972 (que é "
            "da Div Two).", ""]
    RELATORIO.write_text("\n".join(out), encoding="utf-8")
    for r in resumo:
        print(r[:5], r[6])
    print("avisos:", len(avisos))
    for x in avisos:
        print(" ", x)
    print("alinhados:", alinhados)


if __name__ == "__main__":
    main()
