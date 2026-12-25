"""Independence Cup de Tuvalu (tuv-copa): a copa de 1º de outubro (dia da independência), jogada em Funafuti desde 1988
pelos clubes que representam as ilhas. Grava o pacote em data/coleta/tuv-copa/pacote/ e o relatório em
docs/coleta/tuv-copa.md.

Escopo aprovado pelo Guilherme em 23/12/2026 (fase 2 que ficou para trás; pontas soltas de 23/12, item 14):
- 28 edições, as da lista de copas da RSSSF (tablest/tuvalucuphist.html): 1988, 1990, 1998-2013 e 2015-2024; só a
  Divisão A (primeiros times);
- a) mapa próprio ilha = clube em todos os anos (Funafuti = Nauti, Vaitupu = Tofaga, Nanumea = Lakena United,
  Nukulaelae = Manu Laeva, Nanumaga/Nanumanga = Ha'apai United, Nukufetau = Tamanuku, Nui = Vaoloa, Niutao = Niutao;
  "Manu Leava" = Manu Laeva), com os clubes e nomes da tuv-1; a contagem de títulos da lista (que separa "Vaitupu",
  "Nanumea", "Nukulaelae") vai na observação;
- b) o "Vaitupu" de 2015 = Tofaga, com a dúvida na observação (a NBT Cup de 2015 é de um "All White (Vaitupu)");
- c) 2018 só o lado "A" de Funafuti (os 4 jogos da 1ª rodada), campeão Manu Laeva; a "Overall Final" e as Outer Islands
  só na observação;
- d) 2023 só os grupos "Taulaga" (Funafuti); o "Outer Island" fora;
- e) "bt" (finais de 2020 e 2023) como resultado sem placar, igual à tuv-1; fora o 3º lugar de 2012 (sem placar), o
  "n/p" de 2021 e os grupos de 2022 (sem placar);
- f) datas só onde a página dá (nada de supor o 1º de outubro);
- g) final de 2022 2-0, com o "also reported 1-0" na observação;
- h) fora as copas dos B-Teams, das Outer Islands, a Overall e a Tutokotasi Cup (jogada na Nova Zelândia).

Fontes: RSSSF, a lista de copas (tuvalucuphist), a página de 2002 (tuvalucup02) e as páginas de temporada da tuv-1
(tuvalu2012, 2013, 2018, 2020-2023), copiadas para data/coleta/tuv-copa/rsssf/. Finais sem página: pela lista (o
vencedor à esquerda, sem data). Classificação calculada nas edições com grupos (fase alcançada; depois pontos, 3 por
vitória, saldo e gols pró); edições só com o campeão: uma linha.

Uso: python coleta/tuv-copa/importar.py
"""
from __future__ import annotations

import csv
import json
import re
import shutil
import sys
from collections import defaultdict
from pathlib import Path

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parent.parent
sys.path.insert(0, str(AQUI.parent / "comum-oceania"))
import baixar  # noqa: E402
import rsssf_oce  # noqa: E402

SLUG = "tuv-copa"
PASTA = RAIZ / "data" / "coleta" / SLUG
PACOTE = PASTA / "pacote"
RSSSF = PASTA / "rsssf"
LIGA = RAIZ / "data" / "coleta" / "tuv-1" / "rsssf"
RELATORIO = RAIZ / "docs" / "coleta" / f"{SLUG}.md"
URL = "https://www.rsssf.org/tablest/{}.html"
LISTA = "tuvalucuphist"
GR, SF, TL, FI = "Fase de grupos", "Semifinal", "Disputa do 3º lugar", "Final"
FASES = [(r"^Group\b", GR), (r"^Semifinals?\b", SF), (r"^Third Place", TL), (r"^Final\s*(\[|$)", FI)]
# ano -> (página, linha inicial, linha final) do trecho da Divisão A (linhas de rsssf_oce.texto, contadas de 1)
TRECHOS = {2002: ("tuvalucup02", 15, 19), 2012: ("tuvalu2012", 275, 310), 2013: ("tuvalu2013", 175, 215),
           2018: ("tuvalu2018", 14, 37), 2020: ("tuvalu2020", 205, 274), 2021: ("tuvalu2021", 166, 219),
           2022: ("tuvalu2022", 131, 165), 2023: ("tuvalu2023", 151, 200)}
NOMES_EDICAO = {1988: "Independence Cup 1988 (TATI tournament)", 2002: "Independence Soccer Cup 2002",
                2012: "Mackenzie Trading Independence Cup 2012", 2018: "MTL/Government Independence Cup 2018",
                **{a: f"Independence Cup {a} (Tutokotasi Tournament)" for a in (2020, 2021, 2022)}}
# 2018: a RSSSF marca os grupos com "?" ("Pool A?", "Pool B?"), pela tabela depois da 1ª rodada
GRUPOS_2018 = {"Manu Laeva": "A", "Nauti": "A", "Niutao": "A", "Lakena United": "A",
               "Tofaga": "B", "Ha'apai United": "B", "Vaoloa": "B", "Tamanuku": "B"}
FORMATO = {2018: "grupos e mata-mata, a partir de: fase de grupos (jogos incompletos: só a 1ª rodada dos grupos)",
           2022: "mata-mata, a partir de: semifinal (jogos incompletos: os grupos, sem placar, ficam de fora)",
           2012: "grupos e mata-mata, a partir de: fase de grupos (jogos incompletos: a disputa do 3º lugar sem placar)"}
NUM_CLUBES = {2022: 7}   # 2022: os 7 dos grupos (4 + 3), que estão sem placar
REGIAO = {"Nauti": "Funafuti", "Tofaga": "Vaitupu", "Lakena United": "Nanumea", "Tamanuku": "Nukufetau",
          "Manu Laeva": "Nukulaelae", "Niutao": "Niutao", "Ha'apai United": "Nanumaga", "Vaoloa": "Nui"}   # como na tuv-1
ILHA = {"funafuti": "Nauti", "vaitupu": "Tofaga", "nanumea": "Lakena United", "nukulaelae": "Manu Laeva",
        "nanumaga": "Ha'apai United", "nanumanga": "Ha'apai United", "nukufetau": "Tamanuku", "nui": "Vaoloa",
        "niutao": "Niutao"}
CLUBE = {"nauti": "Nauti", "tofaga": "Tofaga", "lakena": "Lakena United", "lakena united": "Lakena United",
         "manu laeva": "Manu Laeva", "manu leava": "Manu Laeva", "haapai": "Ha'apai United",
         "haapai united": "Ha'apai United", "tamanuku": "Tamanuku", "vaoloa": "Vaoloa", "niutao": "Niutao"}
TITULOS_LISTA = "Nauti 7, Lakena United 6, Tofaga 5, Manu Laeva 4, Vaitupu 2, Haapai 1, Nanumea 1, Nukulaelae 1, Tamanuku 1"
OBS = {
    1988: "a 1ª edição, no 10º aniversário da independência (\"TATI tournament\"); só a final, pela lista de copas da "
          "RSSSF (\"Manu Leava\" = Manu Laeva)",
    1990: "a 2ª edição; só a final, pela lista de copas da RSSSF; de 1991 a 1997 não houve futebol em Funafuti (obra no "
          "aeroporto)",
    2002: "só a final (página tuvalucup02: \"Lakena United A 2-0 Nanumanga A\", em 1º de outubro)",
    2012: "dois grupos de 4, semifinais e final; a disputa do 3º lugar (Lakena United x Manu Laeva, 29/09) está sem "
          "placar e fica de fora",
    2013: "dois grupos de 3, semifinais e final",
    2015: "só a final, pela lista de copas da RSSSF, que dá o campeão como \"Vaitupu\" (a ilha do Tofaga): contado como "
          "Tofaga; dúvida: a NBT Cup de 2015 foi de um \"All White (Vaitupu)\", que pode ser outro time da ilha",
    2016: "só o campeão (lista de copas da RSSSF)",
    2017: "só o campeão (lista de copas da RSSSF)",
    2018: "a RSSSF tem só a 1ª rodada dos grupos do lado \"A\" de Funafuti (times de quem mora na capital); as rodadas 2 e "
          "3, as semifinais (22/09) e a final (29/09) estão sem resultado; os grupos são os da tabela da RSSSF, que marca "
          "\"Pool A?\" e \"Pool B?\"; o Manu Laeva ganhou o lado de Funafuti e a \"Overall Final\" de 1º de outubro contra "
          "o campeão das ilhas de fora (Tamanuku, pela lista de copas); as Outer Islands e a final geral ficam de fora",
    2019: "só o campeão (lista de copas da RSSSF)",
    2020: "dois grupos de 4, semifinais e final; os times com o nome da ilha (Funafuti = Nauti, Vaitupu = Tofaga...); a "
          "final (10/10) só com o vencedor (\"Vaitupu bt Nukulaelae\"); a Divisão B fica de fora",
    2021: "dois grupos (de 4 e de 3), semifinais e final; Nanumea x Funafuti (3ª rodada do grupo B) não foi jogado (\"n/p\") "
          "e fica de fora; a final pela página (\"Funafuti 2-2 Nanumea, 3-4 pen\"; a lista escreve ao contrário)",
    2022: "os jogos dos grupos estão sem placar na RSSSF e ficam de fora; semifinais e final; a final 2-0, que a RSSSF "
          "diz ter sido noticiada também como 1-0",
    2023: "só os grupos \"Taulaga\" (os times de Funafuti), semifinais e final (30/09, só o vencedor: \"Haapai bt "
          "Tofaga\"); o torneio \"Outer Island\" fica de fora",
    2024: "só o campeão (lista de copas da RSSSF)",
}
SO_LISTA = "só a final, pela lista de copas da RSSSF (sem data)"


def clube(nome: str) -> str:
    k = rsssf_oce.chave(re.sub(r"\s*\[[^\]]*\]", "", nome))
    k = re.sub(r" a$", "", k)   # 2002: "Lakena United A", "Nanumanga A"
    c = ILHA.get(k) or CLUBE.get(k)
    assert c, nome
    return c


def nome_fonte(nome: str) -> str:
    return re.sub(r"\s+", " ", nome.replace("’", "'").replace("\x92", "'")).strip()


def lista() -> dict[int, dict]:
    """Seção "Independence Cup" da lista de copas: ano -> {campeao, vice, res, linha}."""
    out = {}
    ls = rsssf_oce.texto(RSSSF / f"{LISTA}.html")
    ini = ls.index("Independence Cup")
    for n in range(ini + 1, len(ls)):
        l = ls[n]
        if l.startswith("Number of Wins"):
            break
        if not (m := re.match(r"^(\d{4})\s+(\S.*?)\s*$", l)) or "not held" in m[2]:
            continue
        mj = re.match(r"^(.+?)\s{2,}(\d+-\d+|bt)\s+(.+?)(?:\s+\[(\d+)-(\d+) pen\])?$", m[2])
        out[int(m[1])] = {"campeao": (mj[1] if mj else m[2]).strip(), "vice": mj[3].strip() if mj else "",
                          "res": mj[2] if mj else "", "pen": (mj[4], mj[5]) if mj and mj[4] else None, "linha": n + 1}
    return out


def ler_pagina(ano: int) -> tuple[list[dict], list, list[str]]:
    pag, ini, fim = TRECHOS[ano]
    ls = rsssf_oce.texto(RSSSF / f"{pag}.html")[ini - 1:fim]
    sem = []
    trecho = []
    for l in ls:
        if (ms := re.match(r"^(\S.*?\S)\s+(-|n/p)\s+(\S.*?)\s*$", l)) and not l.startswith(" "):
            motivo = 'não jogado, "n/p"' if ms[2] == "n/p" else "sem placar"
            sem.append(f"{ano}: {nome_fonte(ms[1])} x {nome_fonte(ms[3])} ({motivo})")
        l = re.sub(r"^(?:Taulaga )?Pool ([AB])\s*$", r"Group \1", l)
        # "A bt B" / "A lt B" (só o vencedor): o leitor comum não lê; como na tuv-1
        l = re.sub(r"^(\S.*?)\s+(bt|lt)\s+(\S.*?)\s*$", lambda m: f"{m[1]}  {'w-l' if m[2] == 'bt' else 'l-w'}  {m[3]}", l)
        trecho.append(l)
    jogos, tabelas = rsssf_oce.ler(trecho, ano, fases=FASES)
    out = []
    for j in jogos:
        if j.especial == "n/p":
            continue   # 2021: Nanumea x Funafuti (já na lista "sem")
        m, v = clube(j.mandante), clube(j.visitante)
        d = {"ano": ano, "pagina": pag, "linha": ini + j.linha, "fase": j.fase or GR, "grupo": j.grupo, "rodada": j.rodada,
             "data": j.data, "m": m, "v": v, "nome_m": nome_fonte(j.mandante), "nome_v": nome_fonte(j.visitante), "gm": j.gm,
             "gv": j.gv, "pm": j.pen_m, "pv": j.pen_v, "esp": "", "venc": None, "obs": [], "gols_texto": j.gols_texto,
             "fonte": "RSSSF"}
        if d["fase"] != GR:
            d["rodada"] = None
        if ano == 2018:
            d["grupo"] = GRUPOS_2018[m]
            assert GRUPOS_2018[v] == d["grupo"], (m, v)
        if j.prorrogacao:
            d["obs"].append("depois da prorrogação")
        if j.especial in rsssf_oce.COM_VENCEDOR:
            d["esp"] = j.especial if j.especial in rsssf_oce.VITORIA else "wo"
            d["venc"] = m if j.especial[-1] == "m" else v
            d["obs"].append(f"vitória do {d['venc']} sem placar conhecido (a RSSSF diz só quem venceu)" if d["esp"] != "wo"
                            else f"W.O. a favor do {d['venc']}")
        elif j.especial == "awd":
            ma = re.search(r"awarded (\d+)-(\d+), (\S.*?) defaulted", j.nota)
            d["gm"], d["gv"], d["esp"] = int(ma[1]), int(ma[2]), "awd"
            d["obs"].append(f"W.O.: o {clube(ma[3])} não compareceu; placar dado {ma[1]}-{ma[2]}")
        elif j.especial:
            raise AssertionError((ano, j.texto))
        if "also reported" in j.nota:
            d["obs"].append("a RSSSF diz que o placar também foi noticiado como 1-0 (\"also reported 1-0\")")
        if d["pm"] is not None:
            d["obs"].append(f"pênaltis {d['pm']}-{d['pv']}")
        if d["venc"] is None and d["gm"] is not None:
            if d["gm"] != d["gv"]:
                d["venc"] = m if d["gm"] > d["gv"] else v
            elif d["pm"] is not None:
                d["venc"] = m if d["pm"] > d["pv"] else v
        out.append(d)
    return out, tabelas, sem


def final_da_lista(ano: int, x: dict) -> dict:
    m, v = clube(x["campeao"]), clube(x["vice"])
    gm, gv = (int(a) for a in x["res"].split("-"))
    assert gm > gv, (ano, x)
    return {"ano": ano, "pagina": LISTA, "linha": x["linha"], "fase": FI, "grupo": "", "rodada": None, "data": None, "m": m,
            "v": v, "nome_m": nome_fonte(x["campeao"]), "nome_v": nome_fonte(x["vice"]), "gm": gm, "gv": gv, "pm": None,
            "pv": None, "esp": "", "venc": m, "obs": ["final pela lista de copas da RSSSF, que põe o vencedor à esquerda "
                                                        "(mando desconhecido)"], "gols_texto": "",
            "fonte": "RSSSF (lista de copas)"}


def soma(jogos: list[dict]) -> dict[str, dict]:
    s: dict[str, dict] = defaultdict(lambda: {"j": 0, "v": 0, "e": 0, "d": 0, "gp": 0, "gc": 0})
    for j in jogos:
        for c, a, b in ((j["m"], j["gm"], j["gv"]), (j["v"], j["gv"], j["gm"])):
            x = s[c]
            x["j"] += 1
            if a is None:
                x["v" if j["venc"] == c else "d"] += 1
            else:
                x["v" if a > b else "e" if a == b else "d"] += 1
                x["gp"] += a
                x["gc"] += b
    return s


def _csv(arq: str, cab: list[str], linhas: list[list]) -> None:
    with open(PACOTE / arq, "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(cab)
        w.writerows(linhas)


def main() -> None:
    sys.stdout.reconfigure(encoding="utf-8")
    PACOTE.mkdir(parents=True, exist_ok=True)
    RSSSF.mkdir(parents=True, exist_ok=True)
    for p in (LISTA, "tuvalucup02"):
        assert baixar.pegar(URL.format(p), RSSSF / f"{p}.html"), p
    for p in {t[0] for t in TRECHOS.values()} - {"tuvalucup02"}:   # páginas da tuv-1 para a pasta da copa
        if not (RSSSF / f"{p}.html").exists():
            shutil.copy2(LIGA / f"{p}.html", RSSSF / f"{p}.html")
    lst = lista()
    assert len(lst) == 28, sorted(lst)
    ed_l, fa_l, pa_l, cl_l, tp_l, co_l, ar_l, resumo, sem_todos, difs = [], [], [], [], [], [], [], [], [], []
    nomes: dict[str, dict[str, list[int]]] = defaultdict(lambda: defaultdict(list))
    titulos: dict[str, int] = defaultdict(int)
    for ano in sorted(lst):
        x = lst[ano]
        camp_lista = clube(x["campeao"])
        nomes[camp_lista][f"rsssf:{nome_fonte(x['campeao'])}"].append(ano)
        if x["vice"]:
            nomes[clube(x["vice"])][f"rsssf:{nome_fonte(x['vice'])}"].append(ano)
        tabelas, sem = [], []
        if ano in TRECHOS:
            jogos, tabelas, sem = ler_pagina(ano)
        elif x["res"]:
            jogos = [final_da_lista(ano, x)]
        else:
            jogos = []
        sem_todos += sem
        fin = [j for j in jogos if j["fase"] == FI]
        camp = fin[-1]["venc"] if fin else camp_lista
        vice = (fin[-1]["v"] if camp == fin[-1]["m"] else fin[-1]["m"]) if fin else ""
        assert camp == camp_lista, (ano, camp, camp_lista)
        if fin and x["vice"] and clube(x["vice"]) != vice:
            difs.append(f"{ano}: vice da página {vice}, da lista {x['vice']}")
        if fin and ano in TRECHOS and x["res"] not in ("", "bt"):
            gl = tuple(int(a) for a in x["res"].split("-"))
            f = fin[-1]
            gp = (f["gm"], f["gv"]) if f["m"] == camp else (f["gv"], f["gm"])
            if gl != gp:
                difs.append(f"{ano}: final da página {f['m']} {f['gm']}-{f['gv']} {f['v']}, lista {x['campeao']} {x['res']} {x['vice']}")
        titulos[camp] += 1
        ordem = [fz for fz in (GR, SF, TL, FI) if any(j["fase"] == fz for j in jogos)]
        jogos.sort(key=lambda j: (ordem.index(j["fase"]), j["grupo"], j["data"] or "9", j["linha"]))
        gols = 0
        for n, j in enumerate(jogos, 1):
            nomes[j["m"]][f"rsssf:{j['nome_m']}"].append(ano)
            nomes[j["v"]][f"rsssf:{j['nome_v']}"].append(ano)
            gols += (j["gm"] or 0) + (j["gv"] or 0)
            pa_l.append([f"{ano}-{n:04d}", ano, j["fase"], j["grupo"], j["rodada"] or "", j["data"] or "", "", j["m"], j["v"],
                         "" if j["gm"] is None else j["gm"], "" if j["gv"] is None else j["gv"],
                         "" if j["pm"] is None else j["pm"], "" if j["pv"] is None else j["pv"], j["esp"],
                         "Funafuti Sports Ground" if ano >= 2011 else "", "Funafuti", "", j["fonte"],
                         f"rsssf:{j['pagina']}:{j['linha']}", j["gols_texto"], "; ".join(j["obs"])])
        grupos = sorted({j["grupo"] for j in jogos if j["fase"] == GR})
        for k, fz in enumerate(ordem, 1):
            fa_l.append([ano, k, fz, "grupos" if fz == GR else "mata_mata", len(grupos) if fz == GR else "",
                         "pontos_corridos" if fz == GR else "jogo_unico",
                         "turno único; 3 pontos por vitória; os 2 primeiros de cada grupo às semifinais" if fz == GR else
                         "jogo único; empate: pênaltis"])
        # tabelas publicadas dos grupos, conferidas com os jogos
        conf = div = 0
        for t in tabelas:
            if t.fase != GR or ano == 2018:
                continue
            s = soma([j for j in jogos if j["fase"] == GR and j["grupo"] == t.grupo])
            conf += 1
            erro = []
            for r in t.linhas:
                c = clube(r["nome"])
                nomes[c][f"rsssf:{nome_fonte(r['nome'])}"].append(ano)
                tp_l.append([ano, GR, t.grupo, r["pos"], nome_fonte(r["nome"]), c, r["j"], r["v"], r["e"], r["d"], r["gp"],
                             r["gc"], r["pts"], f"RSSSF ({TRECHOS[ano][0]})"])
                y = s.get(c, {})
                if [y.get(k, 0) for k in ("j", "v", "e", "d", "gp", "gc")] != [r[k] for k in ("j", "v", "e", "d", "gp", "gc")] \
                        or 3 * y.get("v", 0) + y.get("e", 0) != r["pts"]:
                    erro.append(c)
            if erro:
                div += 1
                difs.append(f"{ano}, grupo {t.grupo}: a tabela da RSSSF não fecha com os jogos ({', '.join(erro)})")
        s_all = soma(jogos)
        alc = {c: max(ordem.index(j["fase"]) for j in jogos if c in (j["m"], j["v"])) for c in s_all}
        if len(ordem) > 1 and ano != 2018:
            for k, c in enumerate(sorted(s_all, key=lambda c: (c != camp, c != vice, -alc[c], -(3 * s_all[c]["v"] + s_all[c]["e"]),
                                                               -(s_all[c]["gp"] - s_all[c]["gc"]), -s_all[c]["gp"], c)), 1):
                y = s_all[c]
                cl_l.append([ano, k, c, y["j"], y["v"], y["e"], y["d"], y["gp"], y["gc"], 3 * y["v"] + y["e"], "",
                             "campeao" if c == camp else "vice" if c == vice else "",
                             "calculada (fase alcançada, pontos, saldo, gols pró)", f"alcançou: {ordem[alc[c]].lower()}"])
        elif not jogos or ano == 2018:
            cl_l.append([ano, 1, camp, "", "", "", "", "", "", "", "", "campeao", "lista de copas da RSSSF", ""])
        if not jogos:
            formato = "só o campeão (lista de copas da RSSSF)"
        elif ordem == [FI]:
            formato = "só a final"
        else:
            formato = FORMATO.get(ano, "grupos e mata-mata, a partir de: fase de grupos")
        obs = OBS.get(ano, SO_LISTA if ordem == [FI] else "")
        ed_l.append([ano, ano, ano, NOMES_EDICAO.get(ano, f"Independence Cup {ano}"), NUM_CLUBES.get(ano, len(s_all) if GR in ordem else ""),
                     3 if GR in ordem else "", rsssf_oce.formato_incompleto(formato), camp, vice, "", "RSSSF", obs, ""])
        co_l.append([ano, len(jogos), "", conf, div, gols, 0, f"sem resultado na RSSSF: {len(sem)} jogos" if sem else ""])
        resumo.append((ano, len(jogos), gols, camp, vice or "-", formato))
    # 2020: a linha "Topscorers: 5 Kelesoma (Nanumaga) and Nathan (Funafuti)" é fonte única e não bate com os autores dos
    # jogos da mesma página (Kelesoma 6): fica fora (D-75; revisão de 23/12/2026, TUVC-001); os autores ficam no gols_texto
    _csv("edicoes.csv", ["temporada", "ano_inicio", "ano_fim", "nome_oficial", "num_clubes", "pontos_vitoria", "formato",
                         "campeao", "vice", "co_campeao", "fontes", "observacao", "oficial"], ed_l)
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
    _csv("artilheiros.csv", ["temporada", "jogador", "clube", "gols", "fonte"], ar_l)
    _csv("conferencia.csv", ["temporada", "jogos", "jogos_esperados", "tabelas_conferidas", "tabelas_divergentes", "gols",
                             "gols_com_autor", "observacao"], co_l)
    clubes_l = []
    for c in sorted(nomes):
        nf = "|".join(f"{k}:{min(a)}" + (f"-{max(a)}" if max(a) != min(a) else "") for k, a in sorted(nomes[c].items()))
        clubes_l.append([c, REGIAO[c], "Funafuti", "TUV", nf])
    _csv("clubes.csv", ["clube", "regiao", "cidade", "pais", "nomes_fonte"], clubes_l)
    # edições só com o campeão ou só com a final: a regra única das copas (revisão de 23/12)
    print("classificação mínima:", rsssf_oce.classificacao_minima(PACOTE), "linhas acrescentadas")
    nossos = ", ".join(f"{c} {n}" for c, n in sorted(titulos.items(), key=lambda t: (-t[1], t[0])))
    comp = {"slug": SLUG, "nome": "Independence Cup de Tuvalu", "nome_curto": "Independence Cup", "tipo": "copa", "nivel": None,
            "pais": "TUV", "pais_nome": "Tuvalu", "regiao": None, "confederacao": "OFC", "rotulo_painel": "Independence Cup",
            "menu_painel": "Tuvalu · Copa", "do_painel": "da Independence Cup de Tuvalu",
            "o_painel": "a Independence Cup de Tuvalu",
            "observacao": "A copa do dia da independência de Tuvalu (1º de outubro), jogada em Funafuti desde 1988 pelos "
                          "clubes que representam as ilhas; só a Divisão A (primeiros times). Desde 2020 os times jogam com o "
                          "nome da ilha (Funafuti = Nauti, Vaitupu = Tofaga, Nanumea = Lakena United, Nukulaelae = Manu "
                          "Laeva...): aqui contam para o clube. Títulos pela lista da RSSSF, que separa as ilhas: "
                          f"{TITULOS_LISTA}; somados por clube: {nossos}. Quase só finais; grupos e mata-mata em 2012, "
                          "2013 e 2020-2023."}
    (PACOTE / "competicao.json").write_text(json.dumps(comp, ensure_ascii=False, indent=1), encoding="utf-8")
    out = ["# Coleta: Independence Cup de Tuvalu (`tuv-copa`)", "",
           "Gerado por `python coleta/tuv-copa/importar.py`. Pacote em `data/coleta/tuv-copa/pacote/`.", "", "## Resumo", "",
           f"- {len(resumo)} edições, {sum(r[1] for r in resumo)} jogos, {sum(r[2] for r in resumo)} gols, {len(clubes_l)} clubes.",
           "- Escopo aprovado pelo Guilherme em 23/12/2026 (docstring de `coleta/tuv-copa/importar.py`).",
           f"- Títulos pela lista da RSSSF (separa as ilhas): {TITULOS_LISTA}.",
           f"- Títulos por clube (ilha = clube): {nossos}.", "",
           "## Fontes", "", "- **RSSSF** (`data/coleta/tuv-copa/rsssf/`): tuvalucuphist (lista de copas, baixada), tuvalucup02 "
           "(2002, baixada) e as páginas de temporada da tuv-1 (tuvalu2012, 2013, 2018, 2020, 2021, 2022, 2023).", "",
           "## Edição a edição", "", "| Ano | Jogos | Gols | Campeão | Vice | Formato |", "|---|---|---|---|---|---|"]
    out += [f"| {a} | {n} | {g} | {c} | {v} | {fm} |" for a, n, g, c, v, fm in resumo]
    out += ["", "## Decisões", "",
            "- Ilha = clube em todos os anos (Funafuti = Nauti, Vaitupu = Tofaga, Nanumea = Lakena United, Nukulaelae = Manu "
            "Laeva, Nanumaga/Nanumanga = Ha'apai United, Nukufetau = Tamanuku, Nui = Vaoloa, Niutao = Niutao; \"Manu Leava\" "
            "= Manu Laeva); clubes e nomes da tuv-1.",
            "- Finais sem página (1988, 1990, 1998-2001, 2003-2011, 2015): pela lista de copas, o vencedor como mandante, sem "
            "data.",
            "- \"bt\" (finais de 2020 e 2023): vitória sem placar conhecido (`vit_m`/`vit_v`, como na tuv-1).",
            "- Autores dos gols (2020) só no `gols_texto`, como na tuv-1; sem artilheiros de 2020: a linha \"Topscorers\" da "
            "RSSSF (5 gols) é fonte única e não bate com os autores dos jogos (o Kelesoma tem 6), D-75.",
            "- Estádio \"Funafuti Sports Ground\" de 2011 em diante e cidade Funafuti em todos os jogos, como na tuv-1.",
            *[f"- {a}: {t}." for a, t in OBS.items()], "",
            "## Conferência (página x lista de copas; tabelas dos grupos)", "", *([f"- {d}" for d in difs] or ["- Tudo bate."]),
            "", "## Jogos sem resultado na RSSSF (ficam de fora)", "", *([f"- {x}" for x in sem_todos] or ["- nenhum"]), "",
            "## O que não deu para coletar", "",
            "- Os jogos antes da final em 1988-2011 e 2015 (só a final da lista, sem data, salvo 2002); 2016, 2017, 2019 e "
            "2024 só com o campeão; 2018 só com a 1ª rodada dos grupos; os grupos de 2022 sem placar; o placar das finais "
            "de 2020 e 2023; a disputa do 3º lugar de 2012; autores dos gols (salvo 2020), cartões e público.", ""]
    RELATORIO.write_text("\n".join(out), encoding="utf-8")
    for r in resumo:
        print(r)
    print("diferenças:", difs)
    print("sem resultado:", sem_todos)


if __name__ == "__main__":
    main()
