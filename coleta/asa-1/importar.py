"""Junta as fontes da 1ª divisão da Samoa Americana (a liga da FFAS) e grava o pacote em data/coleta/asa-1/pacote/ e o
relatório em docs/coleta/asa-1.md.

Fontes:
- RSSSF (ler.py): lista de campeões (amsamoachamp.html) e as páginas por temporada (jogos, datas, autores dos gols;
  tabelas para a conferência e a classificação);
- Wikipédia em inglês (data/coleta/asa-1/wikipedia/liga.wiki, "FFAS Senior League"): segunda fonte do campeão;
- ogol (data/coleta/asa-1/ogol/): a grafia dos times para os escudos (e a data dos jogos da RSSSF sem data).

Uso: python coleta/asa-1/importar.py
"""
from __future__ import annotations

import copy
import csv
import json
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum-oceania"))
sys.path.insert(0, str(AQUI))
import rsssf_oce  # noqa: E402
import autores  # noqa: E402
import conferir as conf  # noqa: E402
from clubes_asa import CLUBES, clube  # noqa: E402
from edicoes import (BAIXO, EDICOES, FINAL, GRUPOS, LIGA, PACOTE, PASTA_DADOS, PRELIM, QUARTAS, RELATORIO, SEMI, SLUG,  # noqa: E402
                     TERCEIRO, TITULO, UNICA, Edicao)
from explicacoes import EXPLICACOES  # noqa: E402
from ler import CO_CAMPEOES, DIVIDIDOS, campeoes  # noqa: E402

FASES_LIGA = (UNICA, LIGA, GRUPOS, TITULO, BAIXO)
NIVEL = {PRELIM: 1, QUARTAS: 2, SEMI: 3, TERCEIRO: 3.5, FINAL: 4}   # ordem da classificação (do mais alto ao mais baixo)
CRITERIO = {
    UNICA: "todos contra todos (turno único ou turno e returno); o 1º é o campeão",
    LIGA: "todos contra todos; os primeiros vão à fase seguinte",
    GRUPOS: "dois grupos, todos contra todos; os primeiros de cada ao mata-mata",
    TITULO: "os 5 primeiros da fase regular, todos contra todos; o 1º é o campeão (em 2019 e 2023 somando os pontos da fase "
            "regular)",
    BAIXO: "os clubes de baixo da fase regular, pelas posições seguintes (em 2019 e 2023 somando os pontos da fase regular)",
}


def tid(t: str) -> str:
    return t.replace("/", "-")


def wiki_campeoes() -> dict[str, str]:
    """Campeões pela Wikipédia em inglês (página "FFAS Senior League", tabela "Winners": temporada, campeão). Em 2000 os
    dois ("PanSa and Wild Wild West (Shared)"): fica "dividido"; "Unknown" e "Not held" ficam de fora."""
    arq = PASTA_DADOS / "wikipedia" / "liga.wiki"
    if not arq.exists():
        return {}
    txt = arq.read_text(encoding="utf-8")
    txt = txt[txt.index("==Winners=="):txt.index("==Performances==")]
    out = {}
    for b in txt.split("\n|-")[1:]:
        ls = [l for l in b.split("\n") if l.strip() and not l.startswith("|}")]
        if len(ls) < 2:
            continue
        m = re.search(r"\b(\d{4})(?:\]\])?\}\}\s*$", ls[0])
        n = re.search(r"\[\[(?:[^|\]]*\|)?([^\]]*)\]\]", ls[1])
        if m and n:
            out[m.group(1)] = "dividido" if re.search(r"shared", ls[1], re.I) else clube(n.group(1), int(m.group(1)))
    return out


def ogol_jogos(e: Edicao) -> dict[tuple[str, str], list[dict]]:
    arq = PASTA_DADOS / "ogol" / f"{tid(e.temporada)}.json"
    out: dict[tuple[str, str], list[dict]] = defaultdict(list)
    if arq.exists():
        for x in json.loads(arq.read_text(encoding="utf-8")):
            a, b = clube(x["mandante"], e.ano_inicio), clube(x["visitante"], e.ano_inicio)
            if a and b:
                out[(a, b)].append(x)
    return out





def montar(e: Edicao, cps: dict, wcp: dict) -> dict:
    from edicoes import LISTA
    ano_lista = LISTA.get(e.temporada, e.temporada)   # "1996/97" é a 1997 da lista de campeões (ASA1-001)
    c, v, tr = cps[ano_lista]
    d = {"e": e, "jogos": [], "usadas": [], "tabelas": [], "difs": [], "fases": [], "campeao": clube(c, e.ano_inicio) if c else None,
         "vice": clube(v, e.ano_inicio) if v else None, "terceiro": clube(tr, e.ano_inicio) if tr else None,
         "rsssf_campeao": c, "wiki_campeao": wcp.get(ano_lista),
         "co_campeao": clube(CO_CAMPEOES[e.temporada], e.ano_inicio) if e.temporada in CO_CAMPEOES else None,
         "divididos": DIVIDIDOS.get(ano_lista, [])}
    jogos, usadas, difs, falta = conf.conferir(e)
    assert not falta, f"{e.temporada}: nomes sem clube {falta}"
    d.update(jogos=jogos, usadas=usadas, difs=difs, tabelas=conf.TODAS.get(e.temporada, []),
             fases=list(dict.fromkeys([f for _, _, _, f, _ in e.trechos] + [j.fase for j in jogos])))
    d["fases"] = [f for f in d["fases"] if any(j.fase == f for j in jogos) or any(t.fase == f for t in d["tabelas"])]
    og = ogol_jogos(e)
    for j in jogos:   # data do ogol para jogo sem data (mesmo mando e placar)
        cand = [x for x in og.get((j.mandante, j.visitante), []) if (x["gols_mandante"], x["gols_visitante"]) == (j.gm, j.gv)]
        if len(cand) == 1:
            j.ogol_id = cand[0]["id"]
            rsssf_oce.data_ogol(j, cand[0]["data"])   # com o intervalo da RSSSF: só dentro dele (D-228; RC5-210)
    if not d["campeao"]:   # edição sem campeão (2000, título dividido): sem vice nem pódio (D-31 A)
        return d
    fin = [j for j in jogos if j.fase == FINAL]
    if not d["vice"] and fin:
        d["vice"] = fin[-1].visitante if fin[-1].mandante == d["campeao"] else fin[-1].mandante
    if not d["vice"]:
        for f in (TITULO, UNICA):
            tabs = [t for t in _junta([x for x in d["tabelas"] if x.linhas]) if t.fase == f and len(t.linhas) > 1]
            if tabs:
                d["vice"] = next(r["clube"] for r in tabs[-1].linhas if r["clube"] != d["campeao"])
                break
    if d.get("co_campeao"):   # título dividido: sem vice (D-07, D-167)
        d["vice"] = None
    from explicacoes import TERCEIROS
    if e.temporada in TERCEIROS:
        d["terceiro"] = TERCEIROS[e.temporada][0]
    ter = [j for j in jogos if j.fase == TERCEIRO]
    if not d["terceiro"] and ter and (ter[-1].gm is not None or ter[-1].especial in ("wo_m", "wo_v")):
        d["terceiro"] = vencedor(ter[-1])
    return d


def vencedor(j) -> str:
    """Vencedor do jogo do mata-mata (W.O., placar, pênaltis)."""
    if j.especial in ("wo_m", "wo_v"):
        return j.mandante if j.especial == "wo_m" else j.visitante
    return j.mandante if (j.gm or 0, j.pen_m or 0) > (j.gv or 0, j.pen_v or 0) else j.visitante


def _junta(tabs: list) -> list:
    """Tabela cortada em duas pela linha de rebaixamento: as partes seguidas da mesma fase viram uma."""
    out = []
    for t in tabs:
        if out and out[-1].fase == t.fase and out[-1].pagina == t.pagina and t.linhas and t.linhas[0]["pos"] and \
                out[-1].linhas[-1]["pos"] and t.linhas[0]["pos"] == out[-1].linhas[-1]["pos"] + 1:
            out[-1] = copy.copy(out[-1])   # cópia: a tabela original (tabelas_publicadas) fica como a página publica
            out[-1].linhas = out[-1].linhas + t.linhas
        else:
            out.append(t)
    return out


def classificacao(d: dict) -> list[dict]:
    """Campeão, vice e 3º; depois o playoff do título (ordem oficial), os eliminados do mata-mata (da fase mais alta para a
    mais baixa) e as tabelas da fase única, de grupos ou da Grande Terre (com o grupo do rebaixamento à frente da fase
    regular para quem jogou os dois). Edição só com o campeão: campeão (e vice e 3º, quando a lista dá)."""
    e = d["e"]
    from explicacoes import ORDEM_FINAL
    linhas_c: list[dict] = []
    vistos: set[str] = set()

    def add(c, r=None, fonte="", obs=""):
        if not c or c in vistos:
            return
        vistos.add(c)
        linhas_c.append({"clube": c, "j": r["j"] if r else None, "v": r["v"] if r else None, "e": r["e"] if r else None,
                         "d": r["d"] if r else None, "gp": r["gp"] if r else None, "gc": r["gc"] if r else None,
                         "pts": r["pts"] if r else None, "obs": obs, "fonte": fonte or "lista de campeões da RSSSF",
                         "obs_tabela": (r.get("obs") or "") if r else ""})

    tabs = _junta([t for t in d["tabelas"] if t.linhas])
    linha_de = {}
    for f in (GRUPOS, LIGA, BAIXO, UNICA, TITULO):   # a última tabela que traz o clube dá a campanha
        for t in [t for t in tabs if t.fase == f]:
            for r in t.linhas:
                obs = f"campanha {'no' if f.startswith('Grupo') else 'na'} {f.lower()}" if f != UNICA else ""
                if "[excluído]" in (r.get("obs") or "") or re.search(r"\b(excluded|disqualified)\b", r.get("obs") or "", re.I):
                    obs = "; ".join(x for x in ("excluído no meio da liga (os jogos valeram)", obs) if x)
                linha_de[r["clube"]] = (r, f"RSSSF ({t.pagina}, linha {t.linha})", obs)
    for c in (d["campeao"], d.get("co_campeao"), d["vice"], d["terceiro"]):
        add(c, *linha_de.get(c, (None, "", "")))
    for t in [t for t in tabs if t.fase == TITULO][-1:]:
        for r in t.linhas:
            add(r["clube"], *linha_de[r["clube"]])
    if e.temporada in ORDEM_FINAL:   # ordem final sem a tabela (2016: o grupo inferior não terminou)
        ordem, motivo = ORDEM_FINAL[e.temporada]
        for c in ordem:
            r, fonte, obs = linha_de[c]
            add(c, r, fonte, "; ".join(x for x in (obs, motivo) if x))
    mata = sorted({j.fase for j in d["jogos"] if j.fase in NIVEL}, key=lambda f: -NIVEL[f])
    for f in mata:   # quem caiu em cada fase: o vencedor do jogo antes; entre os eliminados, a melhor campanha antes
        js = [j for j in d["jogos"] if j.fase == f]
        ordem = [c for j in js for c in sorted((j.mandante, j.visitante), key=lambda c, v=vencedor(j): c != v)]
        ganhou = {vencedor(j) for j in js}
        pos = lambda c: (c not in ganhou, linha_de[c][0]["pos"] or 99 if c in linha_de else 99)
        for c in sorted(dict.fromkeys(ordem), key=pos):
            add(c, *linha_de.get(c, (None, "RSSSF (mata-mata)", f"eliminado: {f.lower()}")))
    for f in (UNICA, BAIXO, LIGA, GRUPOS):
        ts = [t for t in tabs if t.fase == f]
        varias = f == GRUPOS   # grupos: os 1ºs de cada um, depois os 2ºs...
        ts = ts if varias else ts[-1:]   # duas tabelas da mesma fase: vale a última
        restantes = [(k, r) for t in ts for k, r in enumerate(t.linhas, 1)]
        for k, r in sorted(restantes, key=lambda x: (x[0] if varias else 0)):
            add(r["clube"], *linha_de[r["clube"]])
    pts = e.pontos
    for k, r in enumerate(linhas_c, 1):
        r["pos"] = k
        r["obs"] = re.sub(r"\s+", " ", re.sub(r"\[[\d\s\-:]+\]", "", r["obs"] or "")).strip(" ;")
        r["ajuste"] = (r["pts"] - (pts[0] * r["v"] + pts[1] * r["e"] + pts[2] * r["d"])) if pts and None not in (
            r["pts"], r["v"], r["e"], r["d"]) else None
    return linhas_c


def situacao(r: dict, d: dict) -> str:
    from explicacoes import SITUACOES
    if r["clube"] in (d["campeao"], d.get("co_campeao")):
        return "campeao"
    if r["clube"] == d["vice"]:
        return "vice"
    if (d["e"].temporada, r["clube"]) in SITUACOES:
        return SITUACOES[(d["e"].temporada, r["clube"])][0]
    if re.search(r"\brelegated\b|rebaixad", r.get("obs", "") + " " + (r.get("obs_tabela") or ""), re.I):
        return "rebaixado"
    return ""


def placar_oficial(j) -> tuple:
    obs = []
    gm, gv, esp = j.gm, j.gv, ""
    if j.especial in ("wo_m", "wo_v"):
        venc = j.mandante if j.especial == "wo_m" else j.visitante
        obs.append(f"pontos para o {venc} (decisão fora de campo)" + (f"; placar em campo {j.gm}-{j.gv}" if j.gm is not None else ""))
        gm = gv = None
        esp = "awd" if j.gm is not None else "wo"
    elif j.especial == "derrota_ambos":
        obs.append("derrota para os dois clubes (decisão fora de campo)" + (f"; placar em campo {j.gm}-{j.gv}" if j.gm is not None else ""))
        gm = gv = None
        esp = "awd"
    elif j.especial == "anulado":
        obs.append(f"jogo anulado ({j.gm}-{j.gv}) e jogado de novo" if j.gm is not None else "jogo anulado e jogado de novo")
        gm = gv = None
        esp = "n/p"
    elif j.gm_of is not None and (j.gm_of, j.gv_of) != (j.gm, j.gv):
        # o placar de campo pode estar na nota: "[awarded 0-3; originally 3-1, ...]" (revisão de 23/12, RC5-139)
        campo = (j.gm, j.gv) if j.gm is not None else             next(((int(x[1]), int(x[2])) for x in [re.search(r"(?:originally|abandoned at)\s+(\d{1,2})-(\d{1,2})", j.nota or "")] if x), None)
        obs.append(f"placar em campo {campo[0]}-{campo[1]}" if campo else "jogo não disputado: placar dado pela federação")
        gm, gv, esp = j.gm_of, j.gv_of, "awd"
    elif j.especial == "abd":
        obs.append(f"abandonado{f' com {j.gm}-{j.gv}' if j.gm is not None else ''}; não vale na tabela")
        gm = gv = None
        esp = "abd"
    elif j.especial == "awd":
        esp = "awd"
    return gm, gv, esp, obs


def _csv(arquivo: str, cab: list[str], linhas_: list[list]) -> None:
    with open(PACOTE / arquivo, "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(cab)
        w.writerows(linhas_)


def esperados(d: dict) -> int:
    n, com = 0, set()
    for t in d["usadas"]:
        if (t.fase, t.grupo) in com:
            continue
        com.add((t.fase, t.grupo))
        if not (d["e"].acumula and t.fase in (TITULO, BAIXO)):
            n += sum(r["j"] for r in t.linhas) // 2
        else:   # tabela que soma a fase regular (2019, 2023): só os jogos da fase
            n += sum(1 for j in d["jogos"] if j.fase == t.fase)
    n += sum(1 for j in d["jogos"] if (j.fase, j.grupo) not in com)
    n += sum(1 for j in d["jogos"] if j.especial in ("anulado", "abd") and (j.fase, j.grupo) in com)
    return n if d["usadas"] else len(d["jogos"])


def formato(d: dict) -> str:
    e = d["e"]
    if not d["jogos"] and not d["tabelas"]:
        return "só o campeão e o vice (sem jogos nem tabela)" if d["vice"] else "só o campeão (sem jogos nem tabela)"
    if not d["jogos"]:
        return "só a tabela final (sem jogos)" + (f"; {e.pontos[0]} pontos por vitória" if e.pontos else "")
    if not e.trechos:
        return "só o campeão (sem jogos nem tabela)"
    desc = {UNICA: "pontos corridos", LIGA: "fase regular", TITULO: "grupo do título", BAIXO: "grupo inferior",
            GRUPOS: "fase de grupos", PRELIM: "fase preliminar", QUARTAS: "quartas de final", SEMI: "semifinais",
            TERCEIRO: "3º lugar", FINAL: "final"}
    partes = []
    for f in d["fases"]:
        n = len({r["clube"] for t in d["tabelas"] if t.fase == f for r in t.linhas})
        partes.append(desc[f] + (f" ({n} clubes)" if n and f in FASES_LIGA else ""))
    txt = " + ".join(partes)
    if e.pontos:
        txt += f"; {e.pontos[0]} pontos por vitória, {e.pontos[1]} por empate e {e.pontos[2]} por derrota"
    return f"jogos incompletos: {txt}" if e.incompleta else txt


def gravar(eds: list[dict]) -> None:
    PACOTE.mkdir(parents=True, exist_ok=True)
    nomes_fonte: dict[str, dict[str, list[int]]] = defaultdict(lambda: defaultdict(list))
    ed_l, fa_l, pa_l, go_l, cl_l, tp_l, co_l = [], [], [], [], [], [], []
    for d in eds:
        e = d["e"]
        jogos = d["jogos"]
        if d["campeao"]:
            nomes_fonte[d["campeao"]][f"rsssf:{d['rsssf_campeao']}"].append(e.ano_inicio)
        for j in jogos:
            nomes_fonte[j.mandante][f"rsssf:{j.nome_m}"].append(e.ano_inicio)
            nomes_fonte[j.visitante][f"rsssf:{j.nome_v}"].append(e.ano_inicio)
        for t in d["tabelas"]:
            for r in t.linhas:
                nomes_fonte[r["clube"]][f"rsssf:{r['nome']}"].append(e.ano_inicio)
        for (a, b), xs in ogol_jogos(e).items():
            for x in xs:
                nomes_fonte[a][f"ogol:{x['mandante']}"].append(e.ano_inicio)
                nomes_fonte[b][f"ogol:{x['visitante']}"].append(e.ano_inicio)
        n_gols = n_autor = 0
        for n, j in enumerate(jogos, 1):
            pid = f"{tid(e.temporada)}-{n:04d}"
            gm, gv, esp, obs = placar_oficial(j)
            if j.nota and not re.fullmatch(r"\s*(at |aet|\d)", j.nota) and (not esp or esp == "awd"):
                obs.append(j.nota)   # no "awd", a nota da página diz o motivo (revisão de 23/12, RC5-139)
            elif esp and (mi := re.search(rsssf_oce.NOTA_INCERTA, j.nota)):   # D-246
                obs.append(mi.group(0))
            # o intervalo de datas (sem data, D-228) fica na observação também quando a nota da página não entra
            for x in re.findall(r"data entre [^()]*\(a página dá só o intervalo\)(?:; data incerta \(a página: \"[^\"]*\"\))?", j.nota or ""):
                if not any(x in o for o in obs):
                    obs.append(x)
            if j.correcao:
                obs.append(f"corrigido: {j.correcao}")
            sep = autores.gols(j.gols_texto, j.gm, j.gv, j.pagina) if j.gols_texto and not esp else None
            if gm is not None:
                n_gols += gm + gv
            if sep:
                for lado, clube_gol in ((sep[0], j.mandante), (sep[1], j.visitante)):
                    for jog, mi, ac, tipo in lado:
                        go_l.append([pid, clube_gol, jog, mi if mi is not None else "", ac or "", tipo, "RSSSF"])
                n_autor += gm + gv
            fid = f"rsssf:{j.pagina}:{j.linha}" + (f"|ogol:{j.ogol_id}" if getattr(j, "ogol_id", None) else "")
            fonte_j = "RSSSF"
            if j.origem == "plataforma":   # a plataforma de resultados da federação (revisão de 23/12/2026)
                fid, fonte_j = f"comet:{j.linha}", "FFAS (plataforma Comet)"
            pa_l.append([pid, e.temporada, j.fase, j.grupo, j.rodada or "", j.data or "", "", j.mandante, j.visitante,
                         "" if gm is None else gm, "" if gv is None else gv, "" if j.pen_m is None else j.pen_m,
                         "" if j.pen_v is None else j.pen_v, esp, j.local or "", "", "", fonte_j, fid,
                         j.gols_texto if j.gols_texto and not sep else "", "; ".join(obs)])
        d["n_gols"], d["n_autor"] = n_gols, n_autor
        for k, f in enumerate(d["fases"], 1):
            js = [j for j in jogos if j.fase == f]
            pares = Counter(frozenset((j.mandante, j.visitante)) for j in js)
            tipo = "liga" if f in FASES_LIGA else "mata_mata"
            serie = "pontos_corridos" if tipo == "liga" else ("ida_volta" if pares and max(pares.values()) > 1 else "jogo_unico")
            fa_l.append([e.temporada, k, f, tipo, "", serie, CRITERIO.get(f, "")])
        cls = classificacao(d) if d["campeao"] else []   # edição sem campeão: sem classificação (D-31 A)
        d["cls"] = cls
        for r in cls:
            cl_l.append([e.temporada, r["pos"], r["clube"], "" if r["j"] is None else r["j"], "" if r["v"] is None else r["v"],
                         "" if r["e"] is None else r["e"], "" if r["d"] is None else r["d"], "" if r["gp"] is None else r["gp"],
                         "" if r["gc"] is None else r["gc"], "" if r["pts"] is None else r["pts"], r["ajuste"] or "",
                         situacao(r, d), r["fonte"], r["obs"]])
        for t in d["tabelas"]:
            for k, r in enumerate(t.linhas, 1):
                tp_l.append([e.temporada, t.fase, t.grupo, r["pos"] or k, r["nome"], r["clube"], r["j"], r["v"], r["e"], r["d"], r["gp"],
                             r["gc"], r["pts"], f"RSSSF ({t.pagina}, linha {t.linha})"])
        clubes_ed = {j.mandante for j in jogos} | {j.visitante for j in jogos} | {r["clube"] for r in cls}
        obs = [x for x in (e.obs, e.incompleta) if x]
        ed_l.append([e.temporada, e.ano_inicio, e.ano_fim, e.nome_oficial, len(clubes_ed), e.pontos[0] if e.pontos else "",
                     *((e.pontos[1], e.pontos[2]) if e.pontos and e.pontos[1:] != (1, 0) else ("", "")), formato(d),
                     d["campeao"] or "", d["vice"] or "", d.get("co_campeao") or "", "RSSSF" + (" + ogol" if any(getattr(j, "ogol_id", None) for j in jogos) else "") +
                     (" + FFAS (plataforma Comet)" if any(j.origem == "plataforma" for j in jogos) else ""),   # como a tga-1 (RC5-169)
                     "; ".join(obs), "" if getattr(e, "oficial", True) else "não"])
        ndif = len({id(t) for t, *_ in d["difs"]})
        wc = d["wiki_campeao"]
        if d["campeao"]:
            ob = [f"campeão {d['campeao']} (RSSSF: {d['rsssf_campeao']}; Wikipédia: {wc or 'sem a informação'})"]
        else:
            ob = [f"sem campeão: título dividido entre {' e '.join(d['divididos'])} (RSSSF; Wikipédia: "
                  f"{'dividido' if wc == 'dividido' else wc or 'sem a informação'})"]
        if wc and wc != (d["campeao"] or "dividido") and not (wc == "dividido" and d.get("co_campeao")):
            ob.append(f"a Wikipédia dá {wc}; vale a RSSSF")
        if ndif:
            ob.append(EXPLICACOES.get(e.temporada, "divergência sem explicação"))
        if e.incompleta:
            ob.append(e.incompleta)
        co_l.append([e.temporada, len(jogos), esperados(d), len(d["usadas"]), ndif, n_gols, n_autor, "; ".join(ob)])
    _csv("edicoes.csv", ["temporada", "ano_inicio", "ano_fim", "nome_oficial", "num_clubes", "pontos_vitoria", "pontos_empate",
                         "pontos_derrota", "formato", "campeao", "vice", "co_campeao",
                         "fontes", "observacao", "oficial"], ed_l)
    _csv("fases.csv", ["temporada", "ordem", "fase", "tipo", "num_grupos", "formato_serie", "criterio"], fa_l)
    _csv("partidas.csv", ["id", "temporada", "fase", "grupo", "rodada", "data", "hora", "mandante", "visitante", "gols_mandante",
                          "gols_visitante", "penaltis_mandante", "penaltis_visitante", "resultado_especial", "estadio", "cidade", "publico",
                          "fonte", "fonte_id", "gols_texto", "observacao"], pa_l)
    _csv("gols.csv", ["partida_id", "clube", "jogador", "minuto", "acrescimo", "tipo", "fonte"], go_l)
    _csv("cartoes.csv", ["partida_id", "clube", "jogador", "minuto", "acrescimo", "cor", "fonte"], [])
    _csv("classificacao_final.csv", ["temporada", "posicao", "clube", "jogos", "vitorias", "empates", "derrotas", "gols_pro", "gols_contra",
                                     "pontos", "ajuste_pontos", "situacao", "fonte", "observacao"], cl_l)
    _csv("tabelas_publicadas.csv", ["temporada", "fase", "grupo", "posicao", "nome_fonte", "clube", "jogos", "vitorias", "empates",
                                    "derrotas", "gols_pro", "gols_contra", "pontos", "fonte"], tp_l)
    _csv("artilheiros.csv", ["temporada", "jogador", "clube", "gols", "fonte"], [])
    _csv("conferencia.csv", ["temporada", "jogos", "jogos_esperados", "tabelas_conferidas", "tabelas_divergentes", "gols", "gols_com_autor",
                             "observacao"], co_l)
    usados = set(nomes_fonte) | {r[2] for r in cl_l}
    clubes_l = []
    for c in sorted(usados):
        cidade, provincia = CLUBES[c]
        nf = []
        for k, anos in sorted(nomes_fonte[c].items()):
            a = sorted(set(anos))
            nf.append(f"{k}:{a[0]}" + (f"-{a[-1]}" if a[-1] != a[0] else ""))
        clubes_l.append([c, provincia, cidade, "ASA", "|".join(nf)])
    _csv("clubes.csv", ["clube", "regiao", "cidade", "pais", "nomes_fonte"], clubes_l)
    comp = {"slug": SLUG, "nome": "Campeonato Samoano-Americano", "nome_curto": "Samoano-Americano", "tipo": "liga",
            "nivel": 1, "pais": "ASA", "pais_nome": "Samoa Americana", "regiao": None, "confederacao": "OFC",
            "rotulo_painel": "Samoano-Americano", "menu_painel": "Samoa Americana · 1ª divisão",
            "do_painel": "do Campeonato Samoano-Americano", "o_painel": "o Campeonato Samoano-Americano",
            "observacao": "1ª divisão da Samoa Americana: a liga da federação (ASFA Soccer League; FFAS Senior League desde "
                          "2008, com a Divisão 1 de 2012 a 2015; FFAS National League desde 2016), de 1976 a 2025, uma edição "
                          "por título, como na lista de campeões da RSSSF (os anos sem campeão conhecido não entram; 2000 tem "
                          "o título dividido e fica sem campeão). Até 2005 quase só o campeão; jogos completos em 2007, 2009, "
                          "2010, de 2012 a 2014 e de 2018 a 2024 (2025 só a tabela)."}
    (PACOTE / "competicao.json").write_text(json.dumps(comp, ensure_ascii=False, indent=1), encoding="utf-8")


def relatorio(eds: list[dict]) -> None:
    import explicacoes as ex
    tot_j = sum(len(d["jogos"]) for d in eds)
    out = [f"# Coleta: Campeonato Samoano-Americano (`{SLUG}`)", "",
           "Gerado por `python coleta/asa-1/importar.py`. Pacote em `data/coleta/asa-1/pacote/`.", "", "## Resumo", "",
           f"- {len(eds)} edições (1976 a 2025), {sum(1 for d in eds if d['jogos'])} com jogos; {tot_j} jogos, "
           f"{sum(d['n_gols'] for d in eds)} gols, {sum(d['n_autor'] for d in eds)} com autor.",
           "- Escopo aprovado pelo Guilherme em 15/12/2026, depois de pesquisa a fundo (docstrings de `coleta/asa-1/edicoes.py` e "
           "`coleta/asa-1/clubes_asa.py`):",
           "  - a liga da FFAS (ASFA Soccer League, FFAS Senior League, FFAS National League), de 1976 a 2025, uma edição por "
           "título da lista da RSSSF; fora os anos sem campeão conhecido (1977-80, 1984-91, 1993-96, 1998, 2004, 2006), 2020 "
           "(não houve) e 2026 (sem resultado);",
           "  - de 2012 a 2015 só a Divisão 1; fora a President's Cup, o torneio de 7 contra 7 de 2006, a liga dissidente de "
           "2002 e as ligas escolares e de base;",
           "  - 2000 (título dividido entre PanSa e Wild Wild West): sem campeão, como a D-31; 1976 (Tafuna Jets) e 2003 "
           "(Manumea) ficam, com a observação da dúvida;",
           "  - times B são clubes separados; o Konica de 2007 é \"Konica (Samoa Americana)\" (há um Konica em Samoa).",
           "- Pontuação: 3 por vitória em todas as edições com tabela.", "",
           "## Fontes", "",
           "- **RSSSF** (`data/coleta/asa-1/rsssf/`, `baixar_rsssf.py`): lista de campeões e páginas por temporada.",
           "- **Wikipédia em inglês** (`data/coleta/asa-1/wikipedia/`, `baixar_wikipedia.py`): segunda fonte do campeão.",
           "- **ogol** (`data/coleta/asa-1/ogol/`, cache em `data/cache/ogol-asa-1/`, `baixar_ogol.py`): a grafia dos times para "
           "os escudos (2009, 2013, 2014, 2018, 2021-2023).", "",
           "## Correções e decisões", ""]
    for k, (a, b, m) in ex.CONSERTA_TEXTO.items():
        out.append(f"- `{k[0]}`, linha {k[1]}: \"{a}\" -> \"{b}\": {m}.")
    for k, v in ex.CORRIGE.items():
        out.append(f"- `{' / '.join(str(x) for x in k)}`: " + (f"{v[1]}." if v else "descartado."))
    for k, v in ex.TERCEIROS.items():
        out.append(f"- {k}: 3º lugar {v[0]}: {v[1]}.")
    for k, v in ex.VICES.items():
        out.append(f"- {k}: vice {v[0]}: {v[1]}.")
    for k, v in ex.ORDEM_FINAL.items():
        out.append(f"- {k}: ordem final {', '.join(v[0])}: {v[1]}.")
    for k, v in ex.SITUACOES.items():
        out.append(f"- {k[0]}, {k[1]}: {v[0]}: {v[1]}.")
    for k, v in ex.TABELAS_FORA.items():
        out.append(f"- tabela `{k[0]}`, linha {k[1]}, fora da conferência: {v}.")
    out += ["", "## Divergências que ficam", ""]
    for t, v in ex.EXPLICACOES.items():
        out.append(f"- **{t}:** {v}.")
    if not ex.EXPLICACOES:
        out.append("- Nenhuma: todas as tabelas conferidas fecham com os jogos (as edições com parte dos jogos ficam sem "
                   "conferência).")
    out += ["", "## Segunda fonte dos jogos (ogol)", "",
            "Os jogos da RSSSF comparados com os do ogol (mesmo par de clubes, a data mais próxima); valem sempre os da RSSSF.", ""]
    for t, v in ex.OGOL.items():
        out.append(f"- **{t}:** {v}.")
    out += ["", "## Segunda fonte das tabelas sem jogos", ""]
    for t, v in ex.OUTRAS_FONTES.items():
        out.append(f"- **{t}:** {v}.")
    out += ["", "## Edição a edição", "",
            "| Temporada | Formato | Jogos | Esperados | Gols | Com autor | Campeão | Vice | Observação |",
            "|---|---|---|---|---|---|---|---|---|"]
    for d in eds:
        e = d["e"]
        obs = [x for x in (e.obs, e.incompleta) if x]
        if d["wiki_campeao"] and d["wiki_campeao"] != d["campeao"]:
            obs.append(f"Wikipédia: {d['wiki_campeao']}")
        camp = (d["campeao"] + (f" e {d['co_campeao']}" if d.get("co_campeao") else "")) if d["campeao"] else \
            f"(dividido: {' e '.join(d['divididos'])})"
        out.append(f"| {e.temporada} | {formato(d)} | {len(d['jogos'])} | {esperados(d) if d['jogos'] else 0} | {d['n_gols']} | "
                   f"{d['n_autor']} | {camp} | {d['vice'] or ''} | {'; '.join(obs)} |")
    out += ["", "## O que não deu para coletar", "",
            "- 1976, 1981-1983, 1992, 1999, 2001-2003: só o campeão (2002 com o vice); 1997, 2000 e 2005: um ou dois jogos; "
            "2008, 2015 e 2017: parte dos jogos; 2011: só as tabelas dos grupos e o mata-mata; 2016: o grupo inferior sem o fim; "
            "2025: só a tabela.",
            "- O playoff de rebaixamento/acesso (2012, 2013) e a Divisão 2.",
            "- Autores dos gols (só no mata-mata de 2018), artilheiros, cartões, estádio e público.", ""]
    RELATORIO.write_text("\n".join(out), encoding="utf-8")


def main() -> None:
    sys.stdout.reconfigure(encoding="utf-8")
    cps, wcp = campeoes(), wiki_campeoes()
    eds = [montar(e, cps, wcp) for e in EDICOES]
    gravar(eds)
    relatorio(eds)
    for d in eds:
        aviso = f" ATENÇÃO Wikipédia: {d['wiki_campeao']}" if d["wiki_campeao"] and d["wiki_campeao"] != d["campeao"] else ""
        if d["wiki_campeao"] == "dividido" and not d["campeao"]:
            aviso = ""
        print(f"{d['e'].temporada}: {len(d['jogos'])} jogos ({esperados(d)} esperados), {d['n_autor']}/{d['n_gols']} com autor, "
              f"campeão {d['campeao']}, vice {d['vice']}, 1º {d['cls'][0]['clube'] if d['cls'] else '-'}{aviso}")


if __name__ == "__main__":
    main()
