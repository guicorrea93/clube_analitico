"""Cook Islands Cup (cok-copa): o Knock-Out Tournament da federação das Ilhas Cook (CIFA), entre os clubes da 1ª divisão de
Rarotonga (as outras ilhas têm copas próprias). Grava o pacote em data/coleta/cok-copa/pacote/ e o relatório em
docs/coleta/cok-copa.md.

Escopo aprovado pelo Guilherme em 16/12/2026, depois de pesquisa a fundo: as 45 edições com campeão conhecido na lista da
RSSSF (1950, 1978-1985, 1991-2026; 1951-1977 e 1986-1990 sem campeão conhecido ficam de fora); anos só com o campeão
entram assim; finais "bt" como vitória sem placar ("vit_m"/"vit_v"); todo o mata-mata das páginas de temporada (a final de 2016 com os dois
jogos, o primeiro abandonado); temporada pelo ano da lista ("1998/99" como a RSSSF e a cok-1; a de 1999 teve a final em
29/01/2000, "officially 1999 edition"). Fora: a Air New Zealand Cup (pré-temporada), o Charity Shield, a copa da 2ª
divisão, as copas das outras ilhas, o National Football Championship e os Cook Islands Games. Clubes: os da cok-1
(coleta/cok-1/clubes_cok.py); o "Arorangi B" de 1998/99 é o "Puaikura B" da cok-1.

Fontes: RSSSF (cookcuphist e as páginas de temporada) e Wikipédia ("Cook Islands Cup": os campeões; "2025 Cook Islands
Cup": os jogos de 2025). Classificação calculada (fase alcançada; depois pontos, 3 por vitória, saldo e gols pró).

Uso: python coleta/cok-copa/importar.py
"""
from __future__ import annotations

import csv
import importlib.util
import json
import re
import sys
from collections import defaultdict
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.append(str(AQUI.parent / "comum-oceania"))   # rsssf_oce.classificacao_minima
import rsssf_oce  # noqa: E402
RAIZ = AQUI.parent.parent
sys.path.insert(0, str(AQUI))
import ler as L  # noqa: E402

_spec = importlib.util.spec_from_file_location("clubes_cok", AQUI.parent / "cok-1" / "clubes_cok.py")
clubes_cok = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(clubes_cok)

SLUG = "cok-copa"
PACOTE = RAIZ / "data" / "coleta" / SLUG / "pacote"
WIKI = RAIZ / "data" / "coleta" / SLUG / "wikipedia"
RELATORIO = RAIZ / "docs" / "coleta" / f"{SLUG}.md"
TEMPORADA = {1998: "1998/99"}
CORRIGE: dict[tuple, dict] = {
    (2016, "Puaikura", "abd", "Avatiu"): {"especial": "abd", "obs": "abandonado no 1º tempo com 1-0, pelo mau tempo; jogado "
                                                                     "de novo em 21/12"},
    (2016, "Puaikura", "6-2", "Avatiu"): {"obs": "final repetida (a de 17/12 foi abandonada pelo mau tempo)"},
    # revisão de 23/12/2026, pelo Cook Islands News (chave: página e linha da RSSSF)
    ("cook2011", 155): {"gm": 4, "gv": 0, "especial": "", "gols_texto": "Teariki Mateariki, Jonathan Rowe, John Bartilard 2",
                        "obs": "placar do Cook Islands News (12/12/2011: \"Nikao Sokattak 4 vs Titikaveka 0\", no Victoria Park); a RSSSF "
                               "só dá o vencedor (COKC-001)"},
    ("cook2011", 156): {"gm": 1, "gv": 5, "especial": "", "gols_texto": "Ronnie Sakai; Campbell Best 2, Twin Tiro, Temaeva Smith, "
                                                                        "Steven Hiro",
                        "obs": "placar do Cook Islands News (12/12/2011: \"Tupapa 5 vs Takuvaine 1\", na Matavera School); a RSSSF só "
                               "dá o vencedor (COKC-001)"},
    ("cook2011", 159): {"gols_texto": "Jonathon Rowe",
                        "obs": "o autor do gol pelo Cook Islands News (19/12/2011: \"an unmarked Jonathon Rowe to nod the ball\"); a RSSSF "
                               "dá Romeo Keu, o capitão (COKC-006)"},
    ("cook2013", 169): {"data": "2013-12-06", "obs": "data do Cook Islands News (09/12/2013: \"on Friday\") (COKC-005)"},
    ("cook2013", 170): {"data": "2013-12-07", "obs": "data do Cook Islands News (09/12/2013: \"on Saturday\") (COKC-005)"},
    ("cook2013", 173): {"data": "2013-12-14", "obs": "data do Cook Islands News (09/12/2013: \"on Saturday December 14\") (COKC-005)"},
    ("cook2016", 175): {"especial": "abd", "data": "2016-12-17",
                        "obs": "abandonado aos 30 minutos com 1-0, pelo mau tempo, e jogado de novo em 21/12; data do Cook Islands News "
                               "(19 e 20/12/2016: \"on Saturday\"); a RSSSF dá 16/12 (COKC-004)"},
    ("cook2017", 173): {"data": "2017-12-16", "obs": "data do Cook Islands News (18/12/2017: \"on Saturday\") (COKC-005)"},
    ("cook2024", 156): {"obs": "o Cook Islands News (20/12/2024) diz que a final foi numa quarta-feira (18/12); fica a data da RSSSF "
                               "(COKC-007)"},
}
TRADUZ = {"also reported 3-0": "também publicado como 3-0", "(no extra time)": "sem prorrogação"}
OBS = {
    1984: "só o campeão: a RSSSF dá a final da copa (Titikaveka 6-1 Arorangi) igual à final da Round Cup (cok-1), sem "
          "data; parece o mesmo jogo, que fica só na cok-1 (D-169, 23/12/2026)",
    1985: "o campeão aparece como Arorangi FC, hoje Puaikura (a RSSSF soma os títulos)",
    1998: "a RSSSF chama a edição de \"Cup 1998/99\"; o Arorangi B (time reserva) jogou a semifinal",
    1999: "\"officially 1999 edition\" (RSSSF); a final foi em 29/01/2000",
    2006: "a RSSSF não tem as semifinais",
    2011: "3 jogos só com o vencedor (\"bt\"/\"lt\" na RSSSF)",
    2016: "a final de 17/12 (16/12 na RSSSF) foi abandonada no 1º tempo (1-0) pelo mau tempo e repetida em 21/12",
    2018: "o Titikaveka passou às semifinais como melhor perdedor das quartas",
    2025: "a Wikipédia em inglês (\"2025 Cook Islands Cup\") dá outra 1ª fase (Puaikura 1-0 Titikaveka, Avatiu 1-2 "
          "Matavera) e o Puaikura na semifinal; vale a RSSSF",
}


def clube(nome: str, ano: int) -> str:
    n = re.sub(r"\s*\[[^\]]*\]", "", nome).strip()
    if re.match(r"^Arorangi B$", n):
        return "Puaikura B"
    c = clubes_cok.clube(n, ano)
    assert c, (ano, nome)
    return c


def resolver(j: L.Jogo) -> None:
    c = CORRIGE.get((j.pagina, j.linha)) or CORRIGE.get((j.ano, j.nome_m, j.res, j.nome_v), {})
    j.mandante, j.visitante = clube(j.nome_m, j.ano), clube(j.nome_v, j.ano)
    nota = j.nota.replace("[", " ").replace("]", " ").strip()
    aet = bool(re.search(r"\baet\b", nota))
    if (mp := re.search(r"(\d+)-(\d+)\s*(?:on\s+)?pen", nota)):
        j.pen_m, j.pen_v = int(mp[1]), int(mp[2])
    pen_de = re.search(r"\b([A-Z][a-z]+) on pen\b", nota)
    resto = re.sub(r"aet,?|\d+-\d+\s*(?:on\s+)?pen|[A-Z][a-z]+ on pen", "", nota).strip(" ,;")
    if (mr := re.match(r"^(\d+)-(\d+)$", j.res)):
        j.gm, j.gv = int(mr[1]), int(mr[2])
    elif j.res in ("bt", "lt"):
        # vitória sem placar conhecido: jogo disputado, não W.O. (revisão de 23/12: código próprio, com o vencedor)
        j.especial = "vit_m" if j.res == "bt" else "vit_v"
        j.vencedor = j.mandante if j.res == "bt" else j.visitante
        j.obs.append(f"vitória do {j.vencedor} sem placar conhecido (a RSSSF diz só quem venceu)")
    elif j.res == "drw":
        j.especial = "emp"
        j.obs.append("empate sem placar conhecido (a RSSSF diz só que foi empate)")
    if c:
        resto = ""
        for k in ("especial", "gm", "gv", "data", "gols_texto"):
            if k in c:
                setattr(j, k, c[k])
        if "gm" in c:   # o placar da outra fonte no lugar do "bt"/"lt"
            j.vencedor = None
        j.obs = [c["obs"]]
    elif resto:
        assert resto in TRADUZ, (j.ano, j.nome_m, j.nome_v, resto)
        j.obs.append(TRADUZ[resto])
    if pen_de:
        j.vencedor = clube(pen_de[1], j.ano)
        assert j.vencedor in (j.mandante, j.visitante), (j.ano, pen_de[1])
        j.obs.append(f"o {j.vencedor} venceu nos pênaltis (placar dos pênaltis desconhecido)")
    if j.vencedor is None and j.especial not in ("abd",):
        if j.gm is not None and j.gm != j.gv:
            j.vencedor = j.mandante if j.gm > j.gv else j.visitante
        elif j.pen_m is not None and j.pen_m != j.pen_v:
            j.vencedor = j.mandante if j.pen_m > j.pen_v else j.visitante
    if aet:
        j.obs.insert(0, "depois da prorrogação")


def finais_da_lista(ano: int, d: dict) -> list[L.Jogo]:
    if not d["vice"]:
        return []
    res = d["res"]
    out = []
    if res.startswith("abd"):
        out.append(L.Jogo(ano, "cookcuphist", 0, L.FI, None, d["campeao"], d["vice"], "abd"))
        res = res.split()[1]
    out.append(L.Jogo(ano, "cookcuphist", 0, L.FI, None, d["campeao"], d["vice"], res, f"[{d['nota']}]" if d["nota"] else ""))
    for j in out:
        resolver(j)
    return out


def wiki_campeoes() -> dict[int, str]:
    out = {}
    for l in (WIKI / "en.wiki").read_text(encoding="utf-8").splitlines():
        l = re.sub(r"<ref[^>]*>.*?</ref>|<ref[^>]*/>", "", l)
        m = re.match(r"^\*\s*(\d{4}):\s*(.+)$", l)
        if m and "Unknown" not in m[2]:
            out[int(m[1])] = re.sub(r"\[\[(?:[^|\]]*\|)?([^\]]*)\]\]", r"\1", m[2]).strip(" '")
    return out


def wiki_jogos(ano: int) -> list[tuple[str, str, str]]:
    arq = WIKI / f"{ano}.wiki"
    if not arq.exists():
        return []
    lim = lambda s: re.sub(r"\[\[(?:[^|\]]*\|)?([^\]]*)\]\]", r"\1", s).strip()
    out = []
    for b in re.findall(r"(?si)\{\{football ?box(.*?)\n\}\}", arq.read_text(encoding="utf-8")):
        g = {k: lim(v) for k, v in re.findall(r"\|\s*(team1|team2|score)\s*=\s*([^\n]*)", b)}
        if {"team1", "team2", "score"} <= set(g):
            out.append((g["team1"], g["score"], g["team2"]))
    return out


def _csv(arq: str, cab: list[str], linhas: list[list]) -> None:
    with open(PACOTE / arq, "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(cab)
        w.writerows(linhas)


def main() -> None:
    sys.stdout.reconfigure(encoding="utf-8")
    PACOTE.mkdir(parents=True, exist_ok=True)
    lista, wiki = L.lista_campeoes(), wiki_campeoes()
    ed_l, fa_l, pa_l, cl_l, co_l, resumo, difs = [], [], [], [], [], [], []
    nomes: dict[str, dict[str, list[int]]] = defaultdict(lambda: defaultdict(list))
    for ano in sorted(lista):
        d = lista[ano]
        if ano in L.TRECHOS:
            jogos, fonte = L.ler(ano), "RSSSF"
            for j in jogos:
                resolver(j)
        else:
            jogos, fonte = finais_da_lista(ano, d), "RSSSF (lista de campeões)"
        temp = TEMPORADA.get(ano, str(ano))
        camp = clube(d["campeao"], ano)
        vice = clube(d["vice"], ano) if d["vice"] else ""
        fin = [j for j in jogos if j.fase == L.FI and j.especial != "abd"]
        if fin and not vice:   # 1984: a lista só tem o campeão; o vice vem da final da página
            vice = fin[-1].visitante if fin[-1].mandante == camp else fin[-1].mandante
        if fin and {fin[-1].mandante, fin[-1].visitante} != {camp, vice}:
            difs.append(f"{ano}: final da página {fin[-1].mandante} x {fin[-1].visitante}; lista {camp} x {vice}")
        if fin and fin[-1].vencedor != camp:
            difs.append(f"{ano}: vencedor da final da página {fin[-1].vencedor}; lista {camp}")
        if ano in wiki and clube(wiki[ano], ano) != camp:
            difs.append(f"{ano}: campeão {camp}; Wikipédia {wiki[ano]}")
        nossos = {(j.mandante, j.visitante): j for j in jogos}
        for a, p, b in wiki_jogos(ano):
            ca, cb = clube(a, ano), clube(b, ano)
            j = nossos.get((ca, cb))
            pw = re.match(r"(\d+)\D+(\d+)", p)
            if j is None:
                difs.append(f"{ano}: jogo da Wikipédia fora da RSSSF: {a} {p} {b}")
            elif pw and (int(pw[1]), int(pw[2])) != (j.gm, j.gv):
                difs.append(f"{ano}: {ca} x {cb}: RSSSF {j.gm}-{j.gv}, Wikipédia {p}")
        ordem = list(dict.fromkeys(j.fase for j in jogos))
        gols = 0
        for n, j in enumerate(sorted(jogos, key=lambda x: (ordem.index(x.fase), x.data or "9", x.linha)), 1):
            nomes[j.mandante][f"rsssf:{j.nome_m}"].append(ano)
            nomes[j.visitante][f"rsssf:{j.nome_v}"].append(ano)
            gols += (j.gm or 0) + (j.gv or 0)
            pa_l.append([f"{ano}-{n:04d}", temp, j.fase, "", "", j.data or "", "", j.mandante, j.visitante,
                         "" if j.gm is None else j.gm, "" if j.gv is None else j.gv, "" if j.pen_m is None else j.pen_m,
                         "" if j.pen_v is None else j.pen_v, j.especial, j.estadio, j.cidade, "", fonte,
                         f"rsssf:{j.pagina}:{j.linha}", j.gols_texto, "; ".join(o for o in j.obs if o)])
        for k, fz in enumerate(ordem, 1):
            fa_l.append([temp, k, fz, "mata_mata", "", "jogo_unico", "jogo único; empate: pênaltis"])
        s: dict[str, dict] = defaultdict(lambda: {"j": 0, "v": 0, "e": 0, "d": 0, "gp": 0, "gc": 0, "fase": 0})
        for j in jogos:
            if j.especial == "abd":
                continue
            for c, a, b in ((j.mandante, j.gm, j.gv), (j.visitante, j.gv, j.gm)):
                x = s[c]
                x["fase"] = max(x["fase"], ordem.index(j.fase))
                x["j"] += 1
                if j.especial == "emp" or (a is not None and a == b):
                    x["e"] += 1
                elif (a is not None and a > b) or (a is None and j.vencedor == c):
                    x["v"] += 1
                else:
                    x["d"] += 1
                x["gp"] += a or 0
                x["gc"] += b or 0
        # a edição só com a final vai para a regra comum (rsssf_oce.classificacao_minima), que deixa os gols em branco na
        # final sem placar (revisão de 24/12/2026, RC5-162: 2007 gravava 0 e 0)
        if ano in L.TRECHOS and ordem != [L.FI]:
            for k, c in enumerate(sorted(s, key=lambda c: (c != camp, c != vice, -s[c]["fase"], -(3 * s[c]["v"] + s[c]["e"]),
                                                           -(s[c]["gp"] - s[c]["gc"]), -s[c]["gp"], c)), 1):
                x = s[c]
                cl_l.append([temp, k, c, x["j"], x["v"], x["e"], x["d"], x["gp"], x["gc"], 3 * x["v"] + x["e"], "",
                             "campeao" if c == camp else "vice" if c == vice else "",
                             "calculada (fase alcançada, pontos, saldo, gols pró)", f"alcançou: {ordem[x['fase']].lower()}"])
        if not jogos:
            formato = "só o campeão (lista da RSSSF)"
        elif ordem == [L.FI]:
            formato = "só a final"
        else:
            formato = f"mata-mata, a partir de: {ordem[0].lower()}"
        ed_l.append([temp, ano, 2000 if ano == 1999 else (1999 if ano == 1998 else ano), f"Cook Islands Cup {temp}",
                     len(s) if len(ordem) > 1 else "", "", formato, camp, vice, "", "RSSSF + Wikipédia", OBS.get(ano, ""), ""])
        co_l.append([temp, len(jogos), "", 0, 0, gols, 0, ""])
        resumo.append((temp, len(jogos), gols, camp, vice or "-", formato))
    for d in lista.values():   # clubes só com título (sem jogo)
        nomes[clube(d["campeao"], 2000)].setdefault(f"rsssf:{d['campeao']}", [])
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
                                    "empates", "derrotas", "gols_pro", "gols_contra", "pontos", "fonte"], [])
    _csv("artilheiros.csv", ["temporada", "jogador", "clube", "gols", "fonte"], [])
    _csv("conferencia.csv", ["temporada", "jogos", "jogos_esperados", "tabelas_conferidas", "tabelas_divergentes", "gols",
                             "gols_com_autor", "observacao"], co_l)
    clubes_l = []
    for c in sorted(nomes):
        cidade, regiao = clubes_cok.CLUBES.get(c, ("", ""))
        nf = "|".join(f"{k}:{min(a)}" + (f"-{max(a)}" if max(a) != min(a) else "") if a else k for k, a in sorted(nomes[c].items()))
        clubes_l.append([c, regiao, cidade, "COK", nf])
    _csv("clubes.csv", ["clube", "regiao", "cidade", "pais", "nomes_fonte"], clubes_l)
    # edições só com o campeão ou só com a final: a regra única das copas (revisão de 23/12)
    print("classificação mínima:", rsssf_oce.classificacao_minima(PACOTE), "linhas acrescentadas")
    comp = {"slug": SLUG, "nome": "Cook Islands Cup", "nome_curto": "Cook Islands Cup", "tipo": "copa", "nivel": None,
            "pais": "COK", "pais_nome": "Ilhas Cook", "regiao": None, "confederacao": "OFC",
            "rotulo_painel": "Cook Islands Cup", "menu_painel": "Ilhas Cook · Cook Islands Cup",
            "do_painel": "da Cook Islands Cup", "o_painel": "a Cook Islands Cup",
            "observacao": "A copa das Ilhas Cook (o Knock-Out Tournament da federação), entre os clubes da 1ª divisão de "
                          "Rarotonga. 45 edições com campeão conhecido (1950, 1978-1985, 1991-2026); até 1997 só o campeão."}
    (PACOTE / "competicao.json").write_text(json.dumps(comp, ensure_ascii=False, indent=1), encoding="utf-8")
    jt, gt = sum(r[1] for r in resumo), sum(r[2] for r in resumo)
    out = ["# Coleta: Cook Islands Cup (`cok-copa`)", "",
           "Gerado por `python coleta/cok-copa/importar.py`. Pacote em `data/coleta/cok-copa/pacote/`.", "", "## Resumo", "",
           f"- {len(resumo)} edições (as com campeão conhecido: 1950, 1978-1985, 1991-2026), {jt} jogos, {gt} gols, "
           f"{len(clubes_l)} clubes (os da cok-1).",
           "- Escopo aprovado pelo Guilherme em 16/12/2026 (docstring de `coleta/cok-copa/importar.py`).", "",
           "## Fontes", "",
           "- **RSSSF** (`data/coleta/cok-copa/rsssf/`, `baixar_rsssf.py`): cookcuphist e as páginas de temporada (trechos em "
           "`ler.TRECHOS`).",
           "- **Wikipédia** (`baixar_wikipedia.py`): \"Cook Islands Cup\" (campeões) e \"2025 Cook Islands Cup\" (jogos).", "",
           "## Edição a edição", "", "| Temporada | Jogos | Gols | Campeão | Vice | Formato |", "|---|---|---|---|---|---|"]
    out += [f"| {t} | {n} | {g} | {c} | {v} | {fm} |" for t, n, g, c, v, fm in resumo]
    out += ["", "## Decisões", "", *[f"- {a}: {t}." for a, t in OBS.items()], "",
            "## Conferência (lista da RSSSF e Wikipédia)", "", *([f"- {x}" for x in difs] or ["- Tudo bate."]), "",
            "## O que não deu para coletar", "",
            "- Os campeões de 1951-1977 e 1986-1990; até 1997 só o campeão; de 1998 a 2009 quase só a final (2000, 2001, "
            "2004 pela lista; 2005 e 2008 só o campeão).",
            "- Autores dos gols só em algumas finais (no `gols_texto`); cartões, estádio e público quase nunca.", ""]
    RELATORIO.write_text("\n".join(out), encoding="utf-8")
    for r in resumo:
        print(f"{r[0]}: {r[1]} jogos, {r[2]} gols, campeão {r[3]}, vice {r[4]}; {r[5]}")
    print("diferenças:", len(difs))
    for x in difs:
        print("  ", x)


if __name__ == "__main__":
    main()
