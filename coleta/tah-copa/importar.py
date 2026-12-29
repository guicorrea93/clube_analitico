"""Copa da FTF (tah-copa): a copa nacional do Taiti e da Polinésia Francesa ("Coupe de Tahiti" nos anos 1960 e 1970,
"Coupe de Polynésie", "Coupe Tahiti Nui" de 2010 a 2019, "Coupe de Polynésie" de novo desde 2019/20); o campeão vai à 7ª
fase da Copa da França. Grava o pacote em data/coleta/tah-copa/pacote/ e o relatório em docs/coleta/tah-copa.md.

Escopo aprovado pelo Guilherme em 16/12/2026, depois de pesquisa a fundo: 1938 a 2026 pela lista principal da RSSSF (81
edições com campeão; não houve em 1993; 2020 parou depois das quartas, pela covid: entra sem campeão, com os jogos, D-31).
Anos só com o campeão entram assim; finais só com o vencedor ("bt") como vitória sem placar ("vit_m"/"vit_v"). Todo o mata-mata que as páginas
de temporada têm (1969/70, 1970, 1999-2026), com ida e volta como dois jogos; as copas das ilhas que davam vaga ficam de
fora. A "Coupe de Tahiti" paralela de 2001 a 2006 (outubro a dezembro) fica para a fase 4. Conflitos: vale a lista da
RSSSF (2001 e 2004 diferem na Wikipédia em francês, que em 2004 põe a final da outra copa). Temporada cruzada quando a
edição cruza o ano. Fora: o Trophée des Champions, as copas das ilhas e as das divisões inferiores. Clubes: os da tah-1 e
os que só jogam a copa (clubes_copa.py).

Fontes: RSSSF (tahiticuphist; páginas de temporada), Wikipédia (lista em francês e em inglês; artigos de 2015/16 a
2020/21) e FTF (calendário de 2016/17 a 2024/25: confere o placar e completa data e estádio). Classificação calculada
(fase alcançada; depois pontos, 3 por vitória, saldo e gols pró).

Uso: python coleta/tah-copa/importar.py
"""
from __future__ import annotations

import csv
import json
import re
import sys
from collections import defaultdict
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.append(str(AQUI.parent / "comum-oceania"))   # rsssf_oce.formato_incompleto
import rsssf_oce  # noqa: E402
import ftf_jogos  # noqa: E402
RAIZ = AQUI.parent.parent
sys.path.insert(0, str(AQUI))
import clubes_copa as C  # noqa: E402
import ler as L  # noqa: E402

SLUG = "tah-copa"
PACOTE = RAIZ / "data" / "coleta" / SLUG / "pacote"
WIKI = RAIZ / "data" / "coleta" / SLUG / "wikipedia"
RELATORIO = RAIZ / "docs" / "coleta" / f"{SLUG}.md"
SEM_CAMPEAO = {2020: "a copa parou depois das quartas, pela covid (a FTF encerrou todas as competições em 27/05/2020); "
                     "edição sem campeão (D-31); o AS Tiare Tahiti foi à Copa da França pela posição na liga"}
# (ano, mandante, resultado, visitante) como a RSSSF escreve -> mudanças no jogo
CORRIGE: dict[tuple, dict] = {
    (1969, "Pirae", "abd", "Papeari"): {"especial": "abd", "obs": "abandonado com 2-1; jogado de novo em 28/12"},
    (1969, "Pirae", "5-0", "Papeari"): {"obs": "jogo repetido (o de 21/12 foi abandonado)"},
    (2001, "Vénus", "2-1", "Manu-Ura"): {"obs": "a RSSSF escreve \"asdet\" (talvez depois da prorrogação)"},
    (2008, "Temanava", "awd", "Central"): {"especial": "awd", "gm": 0, "gv": 3, "vencedor": "v",
                                           "obs": "placar dado 0-3: em campo 2-0, mas o Temanava escalou um jogador "
                                                  "irregular (Steevy Chung Hue)"},
    (2010, "T. Faa'a", "awd", "Roniu"): {"especial": "awd", "gm": 0, "gv": 3, "vencedor": "v",
                                         "obs": "placar dado 0-3: em campo 4-1, mas o Tamarii Faa'a escalou um jogador "
                                                "irregular"},
    (2013, "Vénus", "awd", "Pirae"): {"especial": "awd", "vencedor": "m",
                                      "obs": "vitória dada ao Vénus: em campo 1-2, mas o Pirae escalou um jogador suspenso"},
    (2013, "Manu Ura", "1-1", "Temanava"): {"especial": "n/p", "gm": None, "gv": None, "pen_m": None, "pen_v": None,
                                            "obs": "resultado anulado (1-1, 5-3 nos pênaltis) por regulamento confuso; "
                                                   "jogado de novo em 27/02"},
    (2013, "Manu Ura", "4-3", "Temanava"): {"obs": "jogo repetido (o de 19/02 foi anulado)"},
}
# a fase de 8 confrontos logo antes das quartas é sempre "Oitavas de final" (a FTF: "1/8 FINALE"; antes "2ª fase" ou "1ª
# fase" em alguns anos; revisão de 23/12/2026, TAHC-006)
OITAVAS_DE = ("1ª fase", "2ª fase")
TRADUZ = {"no extra time": "sem prorrogação", "replay": ""}
WIKI_NOMES = {"AS Venus": "AS Vénus", "AS Temanava": "Temanava", "CAICT": "C.A.I.C.T.", "Tiare": "Tiare Tahiti",
              "Tiare H.": "Tiare Hinano", "Tiare H": "Tiare Hinano", "Teva": "Teva FC"}
OBS = {
    1956: "a primeira final foi abandonada com 2-2; a repetição (4-1) foi em 1957",
    1966: "a final foi em dezembro de 1965 (RSSSF)",
    1968: "a final também aparece como 4-1 (RSSSF)",
    1969: "a edição 1969/70 (final em 08/02/1970); jogos de desempate repetidos depois de empate",
    2000: "a RSSSF tem só parte dos jogos e dois \"Tiaré\" diferentes nos 16-avos (um do Taiti, outro de Mooréa): os dois "
          "jogos com \"Tiaré\" ficam de fora; a RSSSF põe o AS Pirae perdendo nas oitavas (\"Central Sport (Div 1) 2-1 AS "
          "Pirae\") e jogando a semifinal e a final, que ganhou (contradição da página; TAHC-002)",
    2001: "a RSSSF põe o Pirae perdendo nas oitavas (2-1 para o Juventus) e jogando a semifinal (\"apparently Pirae "
          "progressed after all?!\"); a Wikipédia em francês dá a final 2-1 (a RSSSF, 2-2 e 6-5 nos pênaltis); a RSSSF "
          "chama esta copa de \"Coupe de Tahiti 2001\" na página do ano e de Coupe de Polynésie na lista",
    2004: "a Wikipédia em francês põe como final de 2004 a da outra copa (Tefana 1-1 Pirae, 5-4 nos pênaltis); vale a lista "
          "da RSSSF (Dragon 1-0 Manu Ura)",
    2010: "a RSSSF põe as oitavas em 9 e 10 de outubro, antes da 2ª fase (novembro): ficam sem data",
    2011: "a RSSSF só tem a final (as quartas sem resultado)",
    2012: "a RSSSF tem só parte dos jogos (a 2ª fase e as semifinais \"not known\")",
    2014: "a fase preliminar foi só dos clubes menores (com o time B do Tefana); os dois finalistas foram às quartas com os "
          "seis da fase final do campeonato",
    2015: "a RSSSF só tem as quartas em diante",
    2020: SEM_CAMPEAO[2020],
}


def resolver(j: L.Jogo) -> None:
    c = CORRIGE.get((j.ano, j.nome_m, j.res, j.nome_v), {})
    j.mandante, j.visitante = C.clube(j.nome_m, j.ano), C.clube(j.nome_v, j.ano)
    assert j.mandante and j.visitante, (j.ano, j.nome_m, j.nome_v)
    nota = j.nota.replace("[", " ").replace("]", " ").strip()
    j.aet = bool(re.search(r"\baet\b", nota))
    if (mp := re.search(r"(\d+)-(\d+)\s*(?:on\s+)?pen", nota)):
        j.pen_m, j.pen_v = int(mp[1]), int(mp[2])
    resto = re.sub(r"aet,?|\d+-\d+\s*(?:on\s+)?pen", "", nota).strip(" ,;")
    if (mr := re.match(r"^(\d+)-(\d+)$", j.res)):
        j.gm, j.gv = int(mr[1]), int(mr[2])
    elif j.res in ("bt", "lt", "w/o", "o/w"):
        # "bt"/"lt" = vitória sem placar conhecido (jogo disputado; código próprio desde a revisão de 23/12, TAHC-004);
        # "w/o"/"o/w" = W.O.
        j.vencedor = j.mandante if j.res in ("bt", "w/o") else j.visitante
        if j.res in ("bt", "lt"):
            j.especial = "vit_m" if j.res == "bt" else "vit_v"
            j.obs.append(f"vitória do {j.vencedor} sem placar conhecido (a RSSSF diz só quem venceu)")
        else:
            j.especial = "wo"
            j.obs.append(f"W.O. a favor do {j.vencedor}")
    elif j.res == "awd":
        j.especial = "awd"
    if c:
        resto = ""
        for k in ("especial", "gm", "gv", "pen_m", "pen_v"):
            if k in c:
                setattr(j, k, c[k])
        if c.get("vencedor"):
            j.vencedor = j.mandante if c["vencedor"] == "m" else j.visitante
        if c.get("obs"):
            j.obs = [c["obs"]]
    elif resto:
        assert resto in TRADUZ, (j.ano, j.nome_m, j.nome_v, resto)
        if TRADUZ[resto]:
            j.obs.append(TRADUZ[resto])
    if j.vencedor is None and j.gm is not None and j.especial not in ("abd", "n/p"):
        if j.gm != j.gv:
            j.vencedor = j.mandante if j.gm > j.gv else j.visitante
        elif j.pen_m is not None and j.pen_m != j.pen_v:
            j.vencedor = j.mandante if j.pen_m > j.pen_v else j.visitante
    if j.aet:
        j.obs.insert(0, "depois da prorrogação")


def repetidos(jogos: list[L.Jogo], ida_volta: set[str]) -> None:
    """Empate sem pênaltis seguido do mesmo confronto na mesma fase (fora das fases de ida e volta): jogo repetido."""
    for i, j in enumerate(jogos):
        if j.fase in ida_volta or j.gm is None or j.gm != j.gv or j.pen_m is not None or j.especial:
            continue
        for k in jogos[i + 1:]:
            if k.fase == j.fase and {k.mandante, k.visitante} == {j.mandante, j.visitante}:
                j.obs.append("empate; o jogo foi repetido")
                if not any("repetido" in o for o in k.obs):
                    k.obs.append("jogo repetido (o primeiro terminou empatado)")
                break


def finais_da_lista(ano: int, d: dict) -> list[L.Jogo]:
    if not d["vice"]:
        return []
    res = d["res"]
    jogos = []
    if res.startswith("abd"):   # 1956: a primeira abandonada com 2-2, a repetição com o placar
        jogos.append(L.Jogo(ano, "tahiticuphist", 0, L.FI, None, None, d["campeao"], d["vice"], "abd"))
        res = res.split()[1]
    jogos.append(L.Jogo(ano, "tahiticuphist", 0, L.FI, None, None, d["campeao"], d["vice"], res,
                        f"[{d['nota']}]" if re.search(r"aet|pen", d["nota"]) else ""))
    for j in jogos:
        resolver(j)
    if len(jogos) == 2:
        jogos[0].especial, jogos[0].obs = "abd", ["abandonado com 2-2; jogado de novo em 1957"]
        jogos[1].obs.append("final repetida, em 1957 (a primeira foi abandonada)")
    return jogos


def wiki_fr() -> dict[int, str]:
    out = {}
    for l in (WIKI / "fr.wiki").read_text(encoding="utf-8").splitlines():
        m = re.match(r'^\|align="center"\|(\d{4})\s*\|\|\s*(.*?)\s*\|\|', l)
        if m and "non disput" not in l:
            out[int(m[1])] = re.sub(r"\[\[(?:[^|\]]*\|)?([^\]]*)\]\]", r"\1", m[2]).strip()
    return out


def wiki_jogos(ano: int) -> list[tuple[str, str, str]]:
    arq = WIKI / f"{ano}.wiki"
    if not arq.exists():
        return []
    lim = lambda s: re.sub(r"\[\[(?:[^|\]]*\|)?([^\]]*)\]\]", r"\1", s).strip()
    out = []
    for b in re.findall(r"(?s)\{\{Footballbox collapsible(.*?)\n\}\}", arq.read_text(encoding="utf-8")):
        g = {k: lim(v) for k, v in re.findall(r"\|\s*(team1|team2|score)\s*=\s*([^\n]*)", b)}
        if {"team1", "team2", "score"} <= set(g):
            out.append((g["team1"], g["score"], g["team2"]))
    return out


def estatisticas(jogos: list[L.Jogo], ordem_fases: list[str]) -> dict[str, dict]:
    s: dict[str, dict] = defaultdict(lambda: {"j": 0, "v": 0, "e": 0, "d": 0, "gp": 0, "gc": 0, "fase": 0})
    for j in jogos:
        if j.especial in ("abd", "n/p"):
            continue
        for c, a, b in ((j.mandante, j.gm, j.gv), (j.visitante, j.gv, j.gm)):
            x = s[c]
            x["fase"] = max(x["fase"], ordem_fases.index(j.fase))
            x["j"] += 1
            if a is not None and a == b:
                x["e"] += 1
            elif (a is not None and a > b) or (a is None and j.vencedor == c):
                x["v"] += 1
            else:
                x["d"] += 1
            x["gp"] += a or 0
            x["gc"] += b or 0
    return s


def conferir_ftf(ano: int, jogos: list[L.Jogo], difs: list[str]) -> int:
    """Calendário da FTF da temporada: confere o placar; completa data e estádio. Devolve quantos jogos casaram."""
    cal = L.ftf(f"{ano - 1}-{ano}")
    usados, casou = set(), 0
    cruza = any(j.data and j.data[:4] == str(ano - 1) for j in jogos)
    for j in jogos:
        par = {j.mandante, j.visitante}
        for i, x in enumerate(cal):
            if i in usados or {C.clube(x["m"], ano), C.clube(x["v"], ano)} != par:
                continue
            usados.add(i)
            casou += 1
            mesmo = C.clube(x["m"], ano) == j.mandante
            gm, gv = (x["gm"], x["gv"]) if mesmo else (x["gv"], x["gm"])
            if gm is not None and j.gm is not None and (gm, gv) != (j.gm, j.gv):
                difs.append(f"{ano}, {j.fase}: {j.mandante} x {j.visitante}: RSSSF {j.gm}-{j.gv}, FTF {gm}-{gv}")
            a = ano - 1 if cruza and x["mes"] >= 8 else ano
            d = f"{a:04d}-{x['mes']:02d}-{x['dia']:02d}"
            if not j.data:
                j.data = d
                j.obs.append("data da FTF")
            elif j.data != d:   # vale a data da FTF, a organizadora (revisão de 23/12/2026, TAHC-005)
                j.obs.append(f"data da FTF; a RSSSF dá {j.data[8:10]}/{j.data[5:7]}")
                j.data = d
            if not j.estadio and x["estadio"]:   # "Pater" -> "Stade Pater", como a RSSSF escreve
                e = re.sub(r"\b(De|Du|La)\b", lambda m: m[0].lower(), x["estadio"])
                j.estadio = e if re.match(r"(Stade|Parc|Ctf)\b", e) else f"Stade {e}"
            break
    for i, x in enumerate(cal):
        if i not in usados:
            difs.append(f"{ano}: jogo da FTF fora da RSSSF: {x['m']} {x['gm']}-{x['gv']} {x['v']} ({x['rodada']})")
    return casou


def _csv(arq: str, cab: list[str], linhas: list[list]) -> None:
    with open(PACOTE / arq, "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(cab)
        w.writerows(linhas)


def main() -> None:
    sys.stdout.reconfigure(encoding="utf-8")
    PACOTE.mkdir(parents=True, exist_ok=True)
    lista, fr = L.lista_campeoes(), wiki_fr()
    anos = sorted(set(lista) | set(L.TRECHOS))
    ed_l, fa_l, pa_l, cl_l, co_l, resumo, sem_res_todos, difs, ftf_n = [], [], [], [], [], [], [], [], {}
    # os autores dos gols das páginas de jogo da FTF (ftf_jogos.py; revisão de 25/12/2026)
    ftf_gols, ftf_usados, go_l = ftf_jogos.carregar(L.DADOS / "ftf"), set(), []
    nomes: dict[str, dict[str, list[int]]] = defaultdict(lambda: defaultdict(list))
    for ano in anos:
        if ano in L.TRECHOS:
            jogos, sem_res = L.ler(ano)
            for j in jogos:
                resolver(j)
            fonte = "RSSSF"
        else:
            jogos, sem_res, fonte = finais_da_lista(ano, lista[ano]), [], "RSSSF (lista de campeões)"
        sem_res_todos += sem_res
        for j in jogos:   # a nota do cabeçalho com intervalo de datas (TAHC-001)
            if getattr(j, "nota_data", ""):
                j.obs.append(j.nota_data)
        ordem_fases = list(dict.fromkeys(j.fase for j in jogos))
        for f, prox in zip(ordem_fases, ordem_fases[1:]):
            if f in OITAVAS_DE and prox == "Quartas de final" and len({frozenset((j.mandante, j.visitante)) for j in jogos
                                                                         if j.fase == f}) == 8:
                for j in jogos:
                    if j.fase == f:
                        j.fase = "Oitavas de final"
        ordem_fases = list(dict.fromkeys(j.fase for j in jogos))
        ida_volta = set()
        for f in ordem_fases:
            pares = [frozenset((j.mandante, j.visitante)) for j in jogos if j.fase == f and j.especial not in ("abd", "n/p")]
            if ano >= 2005 and len(pares) != len(set(pares)):
                ida_volta.add(f)
        repetidos(jogos, ida_volta)
        if 2017 <= ano <= 2025:
            ftf_n[ano] = conferir_ftf(ano, jogos, difs)
        datas = sorted(j.data for j in jogos if j.data)
        cruza = bool(datas) and datas[0][:4] != datas[-1][:4]
        a_fim = int(datas[-1][:4]) if datas else ano
        temp = f"{a_fim - 1}/{a_fim % 100:02d}" if cruza else str(ano)
        camp = vice = ""
        if ano not in SEM_CAMPEAO:
            camp, vice = C.clube(lista[ano]["campeao"], ano), C.clube(lista[ano]["vice"], ano) if lista[ano]["vice"] else ""
            fin = [j for j in jogos if j.fase == L.FI and j.especial != "abd"]
            if fin and {fin[-1].mandante, fin[-1].visitante} != {camp, vice}:
                difs.append(f"{ano}: final da página {fin[-1].mandante} x {fin[-1].visitante}; lista {camp} x {vice}")
            if not vice and fin:
                vice = fin[-1].visitante if fin[-1].mandante == camp else fin[-1].mandante
            if ano in fr and C.clube(WIKI_NOMES.get(fr[ano], fr[ano]), ano) != camp and ano != 2004:
                difs.append(f"{ano}: campeão {camp}; Wikipédia (fr) {fr[ano]}")
        if 2016 <= ano <= 2021:
            nossos = {(j.mandante, j.visitante): j for j in jogos}
            for a, p, b in wiki_jogos(ano):
                a, b = (x.replace("'''", "").strip() for x in (a, b))
                ca, cb = C.clube(WIKI_NOMES.get(a, a), ano), C.clube(WIKI_NOMES.get(b, b), ano)
                j = nossos.get((ca, cb))
                pw = re.match(r"(\d+)\D+(\d+)", p)
                if j is None:
                    difs.append(f"{ano}: jogo da Wikipédia fora da RSSSF: {a} {p} {b}")
                elif pw and j.gm is not None and (int(pw[1]), int(pw[2])) != (j.gm, j.gv):
                    difs.append(f"{ano}: {ca} x {cb}: RSSSF {j.gm}-{j.gv}, Wikipédia {p}")
        gols = 0
        jogos_ord = sorted(jogos, key=lambda x: (ordem_fases.index(x.fase), x.data or "9", x.linha))
        for n, j in enumerate(jogos_ord, 1):
            ref = f"rsssf:{j.pagina}:{j.linha}"
            if j.especial in ("", "emp") and (r := ftf_jogos.casar(ftf_gols, C.clube, ano, j.mandante, j.visitante, j.gm, j.gv,
                                                                    j.data, ftf_usados, f"{ano - 1}-{ano}")):
                ref += f"|ftf:{r[0]}"
                for lado, c in ((r[1], j.mandante), (r[2], j.visitante)):
                    go_l += [[f"{ano}-{n:04d}", c, jog, mi, "" if ac is None else ac, tipo, "FTF"] for jog, mi, ac, tipo in lado]
                ftf_jogos.seguir_ftf(j, r[3], j.obs)   # mando e data da FTF (revisão de 26/12/2026, RC5-251)
            nomes[j.mandante][f"rsssf:{C.limpa(j.nome_m)}"].append(ano)
            nomes[j.visitante][f"rsssf:{C.limpa(j.nome_v)}"].append(ano)
            gols += (j.gm or 0) + (j.gv or 0)
            tr = getattr(j, "troca_mando", False)
            pa_l.append([f"{ano}-{n:04d}", temp, j.fase, "", "", j.data or "", "",
                         *((j.visitante, j.mandante) if tr else (j.mandante, j.visitante)),
                         *(("" if x is None else x) for x in ((j.gv, j.gm) if tr else (j.gm, j.gv))),
                         "" if j.pen_m is None else j.pen_m,
                         "" if j.pen_v is None else j.pen_v, j.especial, j.estadio, j.cidade, "", fonte,
                         ref, j.gols_texto, "; ".join(o for o in j.obs if o)])
        for k, fz in enumerate(ordem_fases, 1):
            fa_l.append([temp, k, fz, "mata_mata", "", "ida_volta" if fz in ida_volta else "jogo_unico",
                         "ida e volta; empate no agregado: pênaltis" if fz in ida_volta else "jogo único"])
        s = estatisticas(jogos, ordem_fases)
        if camp and ano in L.TRECHOS:
            ordem = sorted(s, key=lambda c: (c != camp, c != vice, -s[c]["fase"], -(3 * s[c]["v"] + s[c]["e"]),
                                             -(s[c]["gp"] - s[c]["gc"]), -s[c]["gp"], c))
            for k, c in enumerate(ordem, 1):
                x = s[c]
                cl_l.append([temp, k, c, x["j"], x["v"], x["e"], x["d"], x["gp"], x["gc"], 3 * x["v"] + x["e"], "",
                             "campeao" if c == camp else "vice" if c == vice else "",
                             "calculada (fase alcançada, pontos, saldo, gols pró)", f"alcançou: {ordem_fases[x['fase']].lower()}"])
        if ano not in L.TRECHOS:
            formato = "só o campeão (lista da RSSSF)" if not jogos else "só a final (lista da RSSSF)"
        else:
            formato = f"mata-mata, a partir de: {ordem_fases[0].lower()}"
            if ida_volta:
                formato += "; ida e volta em: " + ", ".join(f.lower() for f in ordem_fases if f in ida_volta)
            if sem_res or ano in (2000, 2001, 2002, 2011, 2012, 2015):
                formato += " (jogos incompletos)"
        obs = [o for o in (OBS.get(ano),) if o]
        if ano in (2002, 2003, 2004, 2005, 2006):
            obs.append("de 2001 a 2006 houve também uma \"Coupe de Tahiti\" de outubro a dezembro (fica de fora)")
        ed_l.append([temp, a_fim - 1 if cruza else ano, a_fim, f"Coupe de Polynésie {temp}", len(s) if ano in L.TRECHOS else "",
                     "", rsssf_oce.formato_incompleto(formato), camp, vice, "", "RSSSF + Wikipédia" + (" + FTF" if ano in ftf_n else ""), "; ".join(obs), ""])
        n_autor = sum(1 for g in go_l if g[0].startswith(f"{ano}-"))   # gols com autor (FTF)
        co_l.append([temp, len(jogos), "", 0, 0, gols, n_autor, (f"FTF: {ftf_n[ano]} jogos casados; " if ano in ftf_n else "") +
                     (f"sem resultado: {len(sem_res)}" if sem_res else "")])
        resumo.append((temp, len(jogos), gols, camp or "-", vice or "-", formato))
    _csv("edicoes.csv", ["temporada", "ano_inicio", "ano_fim", "nome_oficial", "num_clubes", "pontos_vitoria", "formato",
                         "campeao", "vice", "co_campeao", "fontes", "observacao", "oficial"], ed_l)
    _csv("fases.csv", ["temporada", "ordem", "fase", "tipo", "num_grupos", "formato_serie", "criterio"], fa_l)
    _csv("partidas.csv", ["id", "temporada", "fase", "grupo", "rodada", "data", "hora", "mandante", "visitante", "gols_mandante",
                          "gols_visitante", "penaltis_mandante", "penaltis_visitante", "resultado_especial", "estadio", "cidade",
                          "publico", "fonte", "fonte_id", "gols_texto", "observacao"], pa_l)
    # uma grafia só por jogador nas três ligas do Taiti: a da RSSSF, sem olhar acento, hífen e espaço (RC5-249, RC5-384)
    print("nomes com a grafia da RSSSF:", ftf_jogos.unificar(go_l, 2, 6, SLUG))
    _csv("gols.csv", ["partida_id", "clube", "jogador", "minuto", "acrescimo", "tipo", "fonte"], go_l)
    _csv("cartoes.csv", ["partida_id", "clube", "jogador", "minuto", "acrescimo", "cor", "fonte"], [])
    _csv("classificacao_final.csv", ["temporada", "posicao", "clube", "jogos", "vitorias", "empates", "derrotas", "gols_pro",
                                     "gols_contra", "pontos", "ajuste_pontos", "situacao", "fonte", "observacao"], cl_l)
    _csv("tabelas_publicadas.csv", ["temporada", "fase", "grupo", "posicao", "nome_fonte", "clube", "jogos", "vitorias",
                                    "empates", "derrotas", "gols_pro", "gols_contra", "pontos", "fonte"], [])
    _csv("artilheiros.csv", ["temporada", "jogador", "clube", "gols", "fonte"], [])
    _csv("conferencia.csv", ["temporada", "jogos", "jogos_esperados", "tabelas_conferidas", "tabelas_divergentes", "gols",
                             "gols_com_autor", "observacao"], co_l)
    for d in lista.values():   # clubes que só aparecem como campeões (sem jogo)
        for k in ("campeao", "vice"):
            if d[k]:
                c = C.clube(d[k], 2000)
                nomes[c].setdefault(f"rsssf:{C.limpa(d[k])}", [])
    clubes_l = []
    for c in sorted(nomes):
        cidade, regiao = C.CLUBES.get(c, ("", ""))
        nf = "|".join(f"{k}:{min(a)}" + (f"-{max(a)}" if max(a) != min(a) else "") if a else k for k, a in sorted(nomes[c].items()))
        clubes_l.append([c, regiao, cidade, "TAH", nf])
    _csv("clubes.csv", ["clube", "regiao", "cidade", "pais", "nomes_fonte"], clubes_l)
    # edições só com o campeão ou só com a final: a regra única das copas (revisão de 23/12)
    print("classificação mínima:", rsssf_oce.classificacao_minima(PACOTE), "linhas acrescentadas")
    comp = {"slug": SLUG, "nome": "Coupe de Polynésie", "nome_curto": "Coupe de Polynésie", "tipo": "copa", "nivel": None,
            "pais": "TAH", "pais_nome": "Taiti", "regiao": None, "confederacao": "OFC",
            "rotulo_painel": "Coupe de Polynésie (Copa do Taiti)", "menu_painel": "Taiti · Coupe de Polynésie",
            "do_painel": "da Coupe de Polynésie", "o_painel": "a Coupe de Polynésie",
            "observacao": "A copa nacional do Taiti e da Polinésia Francesa, da federação (FTF), desde 1938: \"Coupe de Tahiti\" "
                          "nos anos 1960 e 1970, \"Coupe de Polynésie\", \"Coupe Tahiti Nui\" de 2010 a 2019 e \"Coupe de "
                          "Polynésie\" de novo desde 2019/20. O campeão vai à Copa da França. Não houve em 1993; 2020 parou "
                          "nas quartas (covid). Até 1998 quase só o campeão e a final."}
    (PACOTE / "competicao.json").write_text(json.dumps(comp, ensure_ascii=False, indent=1), encoding="utf-8")
    relatorio(resumo, sem_res_todos, difs, len(clubes_l), sum(1 for c in clubes_l if c[0] in C.EXTRA))
    for r in resumo:
        print(f"{r[0]}: {r[1]} jogos, {r[2]} gols, campeão {r[3]}, vice {r[4]}; {r[5]}")
    print("sem resultado:", len(sem_res_todos))
    print("diferenças:", len(difs))
    for d in difs:
        print("  ", d)


def relatorio(resumo: list, sem_res: list[str], difs: list[str], n_clubes: int, n_novos: int) -> None:
    jogos, gols = sum(r[1] for r in resumo), sum(r[2] for r in resumo)
    out = ["# Coleta: Coupe de Polynésie, a copa do Taiti (`tah-copa`)", "",
           "Gerado por `python coleta/tah-copa/importar.py`. Pacote em `data/coleta/tah-copa/pacote/`.", "", "## Resumo", "",
           f"- {len(resumo)} edições (1938 a 2026; não houve em 1993; 2020 sem campeão), {jogos} jogos, {gols} gols, "
           f"{n_clubes} clubes ({n_novos} que só jogam a copa).",
           "- Escopo aprovado pelo Guilherme em 16/12/2026 (docstring de `coleta/tah-copa/importar.py`): a copa da FTF pela "
           "lista principal da RSSSF; até 1998 quase só o campeão e a final; 1969/70, 1970 e 1999-2026 com o mata-mata das "
           "páginas de temporada; a \"Coupe de Tahiti\" paralela de 2001 a 2006 fica de fora.", "",
           "## Fontes", "",
           "- **RSSSF** (`data/coleta/tah-copa/rsssf/`, `baixar_rsssf.py`): tahiticuphist e as páginas de temporada (os trechos "
           "em `ler.TRECHOS`).",
           "- **Wikipédia** (`baixar_wikipedia.py`): a lista em francês (campeão, vice e placar), para conferir o campeão; os "
           "artigos em inglês de 2015/16 a 2020/21, para conferir os placares.",
           "- **FTF** (`baixar_ftf.py`, tps.ftf.pf): o calendário de 2016/17 a 2024/25; confere o placar e completa a data e o "
           "estádio (como a FTF escreve: \"Pater\", \"Afareaitu\").", "",
           "## Edição a edição", "", "| Temporada | Jogos | Gols | Campeão | Vice | Formato |", "|---|---|---|---|---|---|"]
    out += [f"| {t} | {n} | {g} | {c} | {v} | {fm} |" for t, n, g, c, v, fm in resumo]
    out += ["", "## Decisões", "", *[f"- {a}: {t}." for a, t in OBS.items()],
            "- Jogos em que a RSSSF diz só quem venceu (\"bt\", \"lt\") entram como vitória sem placar (`vit_m`/`vit_v`), com a observação; empate "
            "seguido do mesmo confronto na mesma fase (antes de 2005): jogo repetido.",
            "- Clubes: os da tah-1 com os mesmos nomes; os outros em `coleta/tah-copa/clubes_copa.py` (EXTRA), com as decisões "
            "na docstring.", "",
            "## Jogos sem resultado na RSSSF (ficam de fora)", "", *([f"- {x}" for x in sem_res] or ["- nenhum"]), "",
            "## Conferência (lista da RSSSF, Wikipédia e FTF)", "",
            *([f"- {x}" for x in difs] or ["- Tudo bate."]), "",
            "## O que não deu para coletar", "",
            "- Até 1998, tudo menos o campeão e a final (e nem sempre a final); 1969/70 e 1970 completos.",
            "- 2000, 2001, 2002, 2011, 2012 e 2015 com parte dos jogos; a final de 2018/19 sem conferência na FTF.",
            "- Autores dos gols até 2015/16 (só em algumas finais, no `gols_texto`); de 2016/17 a 2024/25 vêm da página de cada "
            "jogo da FTF (`coleta/comum-oceania/ftf_jogos.py`; resumo em `data/coleta/tah-copa/ftf/gols_*.json`), só onde a "
            "cronologia fecha com o placar e com o resumo dos autores da página; no jogo casado, o mando e a data seguem a FTF, "
            "com os da RSSSF na observação (RC5-251), e uma grafia só por jogador nas três ligas do Taiti (RC5-384); cartões e "
            "público.", ""]
    RELATORIO.write_text("\n".join(out), encoding="utf-8")


if __name__ == "__main__":
    main()
