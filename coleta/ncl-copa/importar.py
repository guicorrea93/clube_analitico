"""Coupe de Calédonie (ncl-copa): a copa nacional da Nova Caledônia, desde 1954, aberta a todos os clubes; o campeão vai à
7ª fase da Copa da França. Grava o pacote em data/coleta/ncl-copa/pacote/ e o relatório em docs/coleta/ncl-copa.md.

Escopo aprovado pelo Guilherme em 16/12/2026, depois de pesquisa a fundo: 1954 a 2026 (não houve em 1955 nem em 2024;
2021 parou nas quartas, pela covid: entra sem campeão, com as oitavas, D-31); só a fase nacional (a partir de onde entram
os clubes da 1ª divisão): as eliminatórias das províncias ficam de fora; finais repetidas (1961, 1967, 1968, 1976) com
os dois jogos; 1964 pela lista da RSSSF, com a versão duvidosa na observação; edições de 2003 a 2009 com a temporada
cruzada ("2002/03" a "2008/09", como a Wikipédia e a ncl-1). Fora: o Trophée des Champions, a Coupe T.O.M. e as copas de
futsal, femininas e de base. Clubes: os da ncl-1 e os que só jogam a copa (clubes_copa.py).

Fontes: RSSSF (newcalcuphist: as finais de todos os anos; as páginas de temporada de 1999 a 2026: a fase nacional) e
Wikipédia (listas de finais em inglês e francês; os artigos de 2018 e 2019). Classificação calculada (fase alcançada;
depois pontos, 3 por vitória, saldo e gols pró), como nas outras copas.

Uso: python coleta/ncl-copa/importar.py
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
RAIZ = AQUI.parent.parent
sys.path.insert(0, str(AQUI))
import clubes_copa as C  # noqa: E402
import ler as L  # noqa: E402

SLUG = "ncl-copa"
PACOTE = RAIZ / "data" / "coleta" / SLUG / "pacote"
WIKI = RAIZ / "data" / "coleta" / SLUG / "wikipedia"
RELATORIO = RAIZ / "docs" / "coleta" / f"{SLUG}.md"
FI = L.FI
CRUZADAS = range(2003, 2010)   # temporada "2002/03" ... "2008/09"
SEM_CAMPEAO = {2021: "a copa parou depois das oitavas: as quartas não foram jogadas pelo confinamento da covid (a RSSSF diz "
                     "\"abandoned on Oct 7 due to Covid-19\"); edição sem campeão (D-31)"}

# (ano, mandante, resultado, visitante) como a RSSSF escreve -> mudanças no jogo
CORRIGE: dict[tuple, dict] = {
    (1999, "USP Cuaden", "awd", "AS Magenta Nouméa"): {"vencedor": "v", "obs": "W.O.: o US Pénélo-Cuaden não compareceu "
                                                                                "(\"forfeited\"); vitória dada ao Magenta"},
    # vitória sem placar conhecido ("vit_m"), não "awd": a página não sabe se foi jogo (3-2) ou decisão (revisão de 24/12/2026,
    # NCLC-004, o 18º jogo)
    (2004, "US Gélima", "2-3", "AS Poum"): {"especial": "vit_m", "gm": None, "gv": None, "vencedor": "m",
                                           "obs": "a RSSSF dá 2-3 com a nota \"3-2 or awarded to US Gélima?\"; quem jogou "
                                                  "as oitavas foi o US Gélima: vitória do US Gélima, placar desconhecido"},
    (2009, "JS Baco", "abd", "Thio Sports"): {"especial": "abd", "obs": "abandonado aos 5 minutos com 0-0, pela chuva; "
                                                                        "jogado de novo em 07/03"},
    (2009, "JS Baco", "2-4", "Thio Sports"): {"obs": "jogo repetido (o de 14/02 foi abandonado pela chuva)"},
    (2026, "Trio Sport", "abd", "ASC Boulouparis"): {"especial": "abd", "obs": "abandonado no intervalo com 0-1; jogado de "
                                                                               "novo em 22/07"},
    (2026, "Trio Sport", "1-2", "ASC Boulouparis"): {"obs": "jogo repetido (o de 18/07 foi abandonado no intervalo)"},
    # NCLC-003: a final de 2010 no sábado 14/08 (Les Nouvelles Calédoniennes, 12 e 16/08/2010)
    ("newcal2010", 353): {"data": "2010-08-14", "obs": "data de Les Nouvelles Calédoniennes (12/08/2010: \"En s'imposant "
                                                      "samedi\"; 16/08: \"Samedi, Pierre Wajoka a remporté sa huitième Coupe\")"},
}
TRADUZ = {"also reported 0-4": "também publicado como 0-4", "also reported 9-2": "também publicado como 9-2",
          "forfeit Espadons": "W.O.: o Espadons de Bélep não compareceu"}
WIKI_NOMES = {   # grafias das listas da Wikipédia -> a da RSSSF (só para conferir o campeão)
    "Patronage laïc Georges-Clemenceau": "PLGC", "Olympique de Nouméa": "Olympique Nouméa",
    "JS Vallée du Tir Nouméa": "JS Vallée du Tir", "ASLN Nouméa": "AS Le Nickel", "AS Le Nickel Nouméa": "AS Le Nickel",
}
LISTA_EXTRA = {1985: ("1985-11-03", "Stade PLGC", "Nouméa"),   # newcal85: a final
               1988: ("1988-10-16", "", "")}   # newcal88 (baixada em 23/12/2026): "Final [Oct 16]"
OBS_1964 = ("a RSSSF marca esta final com dúvida: segundo Dick Saihu (Facebook), a final de 1964 foi USC Nouméa bt Pôms de "
            "Mou (Lifou)")
OBS = {
    1955: None,
    1956: "o vice é a seleção da ilha de Ouvéa (\"Ouvéa (island selection)\" na RSSSF; \"JS Ouvéa\" na Wikipédia em francês)",
    1964: OBS_1964,
    1991: "o vice aparece como \"AS Magenta Le Nickel\", fusão temporária do AS Magenta e do AS Le Nickel (contado como AS "
          "Magenta)",
    2004: "a RSSSF dá os resultados dos 16-avos como \"unofficial\" em parte (a zona norte)",
    2010: "a RSSSF só tem a final (\"1/8 Finals not known\", e também as quartas e as semifinais)",
    2011: "6 jogos das quartas e semifinais só com o vencedor (\"bt\"/\"lt\" na RSSSF)",
    2021: SEM_CAMPEAO[2021],
}


def temporada(ano: int) -> str:
    return f"{ano - 1}/{ano % 100:02d}" if ano in CRUZADAS else str(ano)


def resolver(j: L.Jogo) -> None:
    c = CORRIGE.get((j.pagina, j.linha)) or CORRIGE.get((j.ano, j.nome_m, j.res, j.nome_v), {})
    j.mandante, j.visitante = C.clube(j.nome_m, j.ano), C.clube(j.nome_v, j.ano)
    assert j.mandante and j.visitante, (j.ano, j.nome_m, j.nome_v)
    nota = j.nota
    if (md := re.search(r"\[(" + "|".join(L.MESES) + r") (\d{1,2})\]", nota)):   # "[aet] [Sep 6]": a data do jogo
        j.data = f"{j.ano:04d}-{L.MESES[md[1]]:02d}-{int(md[2]):02d}"
        nota = nota.replace(md[0], "")
    nota = nota.replace("[", " ").replace("]", " ").strip()
    j.aet = bool(re.search(r"\baet\b", nota))
    if (mp := re.search(r"(\d+)-(\d+)\s*(?:on\s+)?pen", nota)):
        j.pen_m, j.pen_v = int(mp[1]), int(mp[2])
    pen_de = re.search(r"\b([A-Za-zÀ-ÿ]+) on pen\b", nota)
    resto = re.sub(r"aet,?|\d+-\d+\s*(?:on\s+)?pen|[A-Za-zÀ-ÿ]+ on pen", "", nota).strip(" ,;")
    if (mr := re.match(r"^(\d+)-(\d+)$", j.res)):
        j.gm, j.gv = int(mr[1]), int(mr[2])
    elif j.res in ("bt", "lt", "w/o", "o/w"):
        # "bt"/"lt" = vitória sem placar conhecido (código próprio desde a revisão de 23/12, NCLC-004); "w/o" = W.O.
        j.especial = "wo" if j.res in ("w/o", "o/w") else "vit_m" if j.res == "bt" else "vit_v"
        j.vencedor = j.mandante if j.res in ("bt", "w/o") else j.visitante
        if j.res in ("bt", "lt"):
            j.obs.append(f"vitória do {j.vencedor} sem placar conhecido (a RSSSF diz só quem venceu)")
    elif j.res == "awd":
        j.especial = "awd"
        if (ma := re.search(r"awarded (\d+)-(\d+)", resto)):
            j.gm, j.gv = int(ma[1]), int(ma[2])
            quem = re.search(r"([A-Z][^,]*?) forfeited", resto)
            j.obs.append(f"W.O.: o {C.clube(quem[1], j.ano) if quem else '?'} não compareceu; placar dado {j.gm}-{j.gv}")
            resto = ""
    if c:
        resto = ""
        for k in ("especial", "gm", "gv", "data"):
            if k in c:
                setattr(j, k, c[k])
        if c.get("vencedor"):
            j.vencedor = j.mandante if c["vencedor"] == "m" else j.visitante
        if c.get("obs"):
            # a nota da data (adiado; o intervalo da D-228: revisão de 29/12/2026, RC5-387) fica
            j.obs = [o for o in j.obs if o.startswith(("adiado", "data entre"))] + [c["obs"]]
    elif resto:
        assert resto in TRADUZ, (j.ano, j.nome_m, j.nome_v, resto)
        j.obs.append(TRADUZ[resto])
    if pen_de:
        quem = C.clube(pen_de[1], j.ano)
        j.vencedor = quem if quem in (j.mandante, j.visitante) else None
        assert j.vencedor, (j.ano, pen_de[1])
        j.obs.append(f"o {j.vencedor} venceu nos pênaltis (placar dos pênaltis desconhecido)")
    if j.vencedor is None and j.gm is not None and j.especial != "abd":
        if j.gm != j.gv:
            j.vencedor = j.mandante if j.gm > j.gv else j.visitante
        elif j.pen_m is not None and j.pen_m != j.pen_v:
            j.vencedor = j.mandante if j.pen_m > j.pen_v else j.visitante
    if j.data_aprox:
        j.obs.append(rsssf_oce.nota_incerta(j.data))   # D-246
    if j.aet:
        j.obs.insert(0, "depois da prorrogação")


def finais_da_lista(ano: int, f: list[dict]) -> list[L.Jogo]:
    out = []
    for k, x in enumerate(f):
        j = L.Jogo(ano, "newcalcuphist", 0, FI, None, x["m"], x["v"], f"{x['gm']}-{x['gv']}", f"[{x['nota']}]" if x["nota"] else "")
        if ano in LISTA_EXTRA and k == 0:
            j.data, j.estadio, j.cidade = LISTA_EXTRA[ano]
            j.obs.append(f"data: RSSSF newcal{ano % 100:02d}")   # a data não é da lista de finais (NCLC-006)
        j.nota = j.nota.replace("[?]", "")
        resolver(j)
        if len(f) > 1:
            j.obs.append("empate; a final foi repetida" if k == 0 else "final repetida (a primeira terminou empatada)")
        if ano == 1964:
            j.obs.append(OBS_1964)
        out.append(j)
    return out


def wiki_finais() -> dict[str, dict[int, str]]:
    """Campeão de cada ano nas listas da Wikipédia: {"en": {ano: nome}, "fr": {...}}."""
    out: dict[str, dict[int, str]] = {"en": {}, "fr": {}}
    for lng in out:
        for l in (WIKI / f"{lng}.wiki").read_text(encoding="utf-8").splitlines():
            m = re.match(r"^\*\s*(?:\[\[[^|\]]*\|)?(\d{4})(?:[–-]\d{2})?(?:\]\])?\s*:\s*'''(.+?)'''", l)
            if m:
                ano = int(m[1]) + (1 if re.match(r"^\*\s*\d{4}[–-]\d{2}", l) else 0)
                nome = re.sub(r"\[\[(?:[^|\]]*\|)?([^\]]*)\]\]", r"\1", m[2]).strip()
                out[lng][ano] = nome
    return out


def wiki_jogos(ano: int) -> list[tuple[str, str, str]]:
    """{{OneLegResult|A||placar|B|}} do artigo do ano: [(A, placar, B)]."""
    arq = WIKI / f"{ano}.wiki"
    out = []
    for m in re.finditer(r"\{\{OneLegResult\|(.*?)\|\|(.*?)\|(.*?)\|\}\}", arq.read_text(encoding="utf-8")):
        lim = lambda s: re.sub(r"\[\[(?:[^|\]]*\|)?([^\]]*)\]\]", r"\1", s).strip()
        out.append((lim(m[1]), lim(m[2]), lim(m[3])))
    return out


def estatisticas(jogos: list[L.Jogo]) -> dict[str, dict]:
    s: dict[str, dict] = defaultdict(lambda: {"j": 0, "v": 0, "e": 0, "d": 0, "gp": 0, "gc": 0, "fase": 0})
    for j in jogos:
        if j.especial == "abd":
            continue
        for c, a, b in ((j.mandante, j.gm, j.gv), (j.visitante, j.gv, j.gm)):
            x = s[c]
            x["fase"] = max(x["fase"], L.FASES.index(j.fase))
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


def _csv(arq: str, cab: list[str], linhas: list[list]) -> None:
    with open(PACOTE / arq, "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(cab)
        w.writerows(linhas)


def main() -> None:
    sys.stdout.reconfigure(encoding="utf-8")
    PACOTE.mkdir(parents=True, exist_ok=True)
    lista, wiki = L.lista_finais(), wiki_finais()
    anos = sorted(set(lista) | set(L.TRECHOS))
    ed_l, fa_l, pa_l, cl_l, co_l, resumo, sem_res_todos, difs = [], [], [], [], [], [], [], []
    nomes: dict[str, dict[str, list[int]]] = defaultdict(lambda: defaultdict(list))
    for ano in anos:
        if ano in L.TRECHOS:
            jogos, sem_res = L.ler(ano)
            for j in jogos:
                resolver(j)
            fonte = "RSSSF"
        else:
            jogos, sem_res, fonte = finais_da_lista(ano, lista[ano]), [], "RSSSF (lista de finais)"
        sem_res_todos += sem_res
        temp = temporada(ano)
        fin = [j for j in jogos if j.fase == FI and j.especial != "abd"]
        camp = vice = ""
        if ano not in SEM_CAMPEAO:
            camp = fin[-1].vencedor
            vice = fin[-1].visitante if camp == fin[-1].mandante else fin[-1].mandante
            # a final contra a lista da RSSSF e as Wikipédias
            f = lista[ano][-1]
            if {C.clube(f["m"], ano), C.clube(f["v"], ano)} != {fin[-1].mandante, fin[-1].visitante} or \
                    C.clube(f["m"], ano) != camp:
                difs.append(f"{ano}: final da página {fin[-1].mandante} x {fin[-1].visitante} (campeão {camp}); lista "
                            f"{f['m']} {f['gm']}-{f['gv']} {f['v']}")
            elif {(f["gm"], f["gv"]), (f["gv"], f["gm"])} & {(fin[-1].gm, fin[-1].gv)} == set():
                difs.append(f"{ano}: placar da final {fin[-1].gm}-{fin[-1].gv} na página; {f['gm']}-{f['gv']} na lista")
            for lng, ws in wiki.items():
                if ano in ws and C.clube(WIKI_NOMES.get(ws[ano], ws[ano]), ano) != camp:
                    difs.append(f"{ano}: campeão {camp}; Wikipédia ({lng}) {ws[ano]}")
        if ano in (2018, 2019):
            nossos = {(j.mandante, j.visitante): j for j in jogos}
            for a, p, b in wiki_jogos(ano):
                ca, cb = C.clube(a, ano), C.clube(b, ano)
                j = nossos.get((ca, cb))
                pw = re.match(r"(\d+)\D(\d+)", p)
                if j is None:
                    difs.append(f"{ano}: jogo da Wikipédia fora da RSSSF: {a} {p} {b}")
                elif pw and (int(pw[1]), int(pw[2])) != (j.gm, j.gv):
                    difs.append(f"{ano}: {ca} x {cb}: RSSSF {j.gm}-{j.gv}, Wikipédia {p}")
        gols = 0
        for n, j in enumerate(sorted(jogos, key=lambda x: (L.FASES.index(x.fase), x.data or "", x.linha)), 1):
            nomes[j.mandante][f"rsssf:{C.limpa(j.nome_m)}"].append(ano)
            nomes[j.visitante][f"rsssf:{C.limpa(j.nome_v)}"].append(ano)
            gols += (j.gm or 0) + (j.gv or 0)
            pa_l.append([f"{ano}-{n:04d}", temp, j.fase, "", "", j.data or "", "", j.mandante, j.visitante,
                         "" if j.gm is None else j.gm, "" if j.gv is None else j.gv, "" if j.pen_m is None else j.pen_m,
                         "" if j.pen_v is None else j.pen_v, j.especial, j.estadio, j.cidade, j.publico or "", fonte,
                         f"rsssf:{j.pagina}:{j.linha}", j.gols_texto, "; ".join(o for o in j.obs if o)])
        fases = [f for f in L.FASES if any(j.fase == f for j in jogos)]
        for k, fz in enumerate(fases, 1):
            fa_l.append([temp, k, fz, "mata_mata", "", "jogo_unico", "jogo único; empate: prorrogação e pênaltis" +
                         ("; a final empatada era jogada de novo" if ano <= 1976 and fz == FI else "")])
        s = estatisticas(jogos)
        if camp:
            semis = [c for c in s if s[c]["fase"] == L.FASES.index(L.SF)]
            ordem = sorted(s, key=lambda c: (c != camp, c != vice, -s[c]["fase"], -(3 * s[c]["v"] + s[c]["e"]),
                                             -(s[c]["gp"] - s[c]["gc"]), -s[c]["gp"], c))
            if ano in L.TRECHOS:
                for k, c in enumerate(ordem, 1):
                    x = s[c]
                    cl_l.append([temp, k, c, x["j"], x["v"], x["e"], x["d"], x["gp"], x["gc"], 3 * x["v"] + x["e"], "",
                                 "campeao" if c == camp else "vice" if c == vice else "",
                                 "calculada (fase alcançada, pontos, saldo, gols pró)",
                                 f"alcançou: {L.FASES[x['fase']].lower()}"])
        n_fase0 = sum(1 for j in jogos if j.fase == fases[0] and j.especial != "abd")
        if ano not in L.TRECHOS:
            formato = "só a final (da lista de finais da RSSSF)"
        elif ano == 2010:
            formato = "mata-mata; só a final (jogos incompletos)"
        else:
            formato = f"mata-mata, fase nacional a partir das {fases[0].lower()}"
            if ano == 2011:
                formato += " (6 jogos só com o vencedor)"
        obs = [o for o in (OBS.get(ano),) if o]
        if ano in CRUZADAS:
            obs.append(f"edição {temp} (assim na RSSSF e na Wikipédia em inglês); a fase nacional e a final foram em {ano}")
        if ano in L.TRECHOS and ano != 2010:
            obs.append("só a fase nacional; as eliminatórias das províncias ficam de fora")
        n_clubes = len(s) if ano in L.TRECHOS and ano != 2010 else ""
        ed_l.append([temp, ano - 1 if ano in CRUZADAS else ano, ano, f"Coupe de Calédonie {temp}", n_clubes, "", rsssf_oce.formato_incompleto(formato),
                     camp, vice, "", "RSSSF + Wikipédia (en, fr)", "; ".join(obs), ""])
        fin_txt = "; ".join(f"{j.mandante} {j.gm if j.gm is not None else '?'}-{j.gv if j.gv is not None else '?'} {j.visitante}"
                            for j in fin) if fin else "sem final"
        co_l.append([temp, len(jogos), "", 0, 0, gols, 0, f"final: {fin_txt}" + (f"; sem resultado: {len(sem_res)}" if sem_res else "")])
        resumo.append((temp, len(jogos), gols, camp or "-", vice or "-", formato, n_fase0))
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
        cidade, regiao = C.CLUBES.get(c, ("", ""))
        nf = "|".join(f"{k}:{min(a)}" + (f"-{max(a)}" if max(a) != min(a) else "") for k, a in sorted(nomes[c].items()))
        clubes_l.append([c, regiao, cidade, "NCL", nf])
    _csv("clubes.csv", ["clube", "regiao", "cidade", "pais", "nomes_fonte"], clubes_l)
    # edições só com o campeão ou só com a final: a regra única das copas (revisão de 23/12)
    print("classificação mínima:", rsssf_oce.classificacao_minima(PACOTE), "linhas acrescentadas")
    comp = {"slug": SLUG, "nome": "Coupe de Calédonie", "nome_curto": "Coupe de Calédonie", "tipo": "copa", "nivel": None,
            "pais": "NCL", "pais_nome": "Nova Caledônia", "regiao": None, "confederacao": "OFC",
            "rotulo_painel": "Coupe de Calédonie", "menu_painel": "Nova Caledônia · Coupe de Calédonie",
            "do_painel": "da Coupe de Calédonie", "o_painel": "a Coupe de Calédonie",
            "observacao": "A copa nacional da Nova Caledônia, desde 1954, aberta a todos os clubes (o campeão vai à 7ª fase da "
                          "Copa da França). Não houve em 1955 nem em 2024; 2021 parou nas quartas (covid). De 1954 a 1998, só "
                          "as finais; de 1999 em diante, a fase nacional (as eliminatórias das províncias ficam de fora)."}
    (PACOTE / "competicao.json").write_text(json.dumps(comp, ensure_ascii=False, indent=1), encoding="utf-8")
    relatorio(resumo, sem_res_todos, difs, len(clubes_l), sum(1 for c in clubes_l if c[0] in C.EXTRA))
    for r in resumo:
        print(f"{r[0]}: {r[1]} jogos, {r[2]} gols, campeão {r[3]}, vice {r[4]}; {r[5]}")
    print("sem resultado:", sem_res_todos, "| diferenças:", difs or "nenhuma")


def relatorio(resumo: list, sem_res: list[str], difs: list[str], n_clubes: int, n_novos: int) -> None:
    jogos, gols = sum(r[1] for r in resumo), sum(r[2] for r in resumo)
    out = ["# Coleta: Coupe de Calédonie (`ncl-copa`)", "",
           "Gerado por `python coleta/ncl-copa/importar.py`. Pacote em `data/coleta/ncl-copa/pacote/`.", "", "## Resumo", "",
           f"- {len(resumo)} edições (1954 a 2026; não houve em 1955 nem em 2024), {jogos} jogos, {gols} gols, {n_clubes} "
           f"clubes ({n_novos} que só jogam a copa).",
           "- Escopo aprovado pelo Guilherme em 16/12/2026 (docstring de `coleta/ncl-copa/importar.py`): de 1954 a 1998 só as "
           "finais (as finais repetidas com os dois jogos); de 1999 a 2026 a fase nacional, a partir de onde entram os clubes "
           "da 1ª divisão (16-avos ou oitavas); as eliminatórias das províncias ficam de fora.",
           "- 2021: a copa parou depois das oitavas (covid); edição sem campeão (D-31), sem classificação.", "",
           "## Fontes", "",
           "- **RSSSF** (`data/coleta/ncl-copa/rsssf/`, `baixar_rsssf.py`): newcalcuphist (as finais de 1954 a 2026) e as "
           "páginas de temporada de 1999 a 2026 (o trecho da fase nacional de cada uma está em `ler.TRECHOS`).",
           "- **Wikipédia** (`baixar_wikipedia.py`): as listas de finais em inglês (\"Coupe de Calédonie\", sem 2021 nem 2026) e "
           "em francês (\"Coupe de Nouvelle-Calédonie de football\", completa), para conferir o campeão; os artigos de 2018 e "
           "2019 (oitavas em diante), para conferir os jogos.", "",
           "## Edição a edição", "", "| Temporada | Jogos | Gols | Campeão | Vice | Formato |", "|---|---|---|---|---|---|"]
    out += [f"| {t} | {n} | {g} | {c} | {v} | {fm} |" for t, n, g, c, v, fm, _ in resumo]
    out += ["", "## Decisões", "", *[f"- {a}: {t}." for a, t in OBS.items() if t],
            "- Jogos em que a RSSSF diz só quem venceu (\"bt\", \"lt\") entram como vitória sem placar (`vit_m`/`vit_v`); \"w/o\" como W.O. sem gols, com a observação; "
            "\"awarded 3-0\" entra como \"awd\" com o placar dado; jogo abandonado e repetido: os dois, o primeiro como \"abd\".",
            "- Clubes: os da ncl-1 com os mesmos nomes; os outros em `coleta/ncl-copa/clubes_copa.py` (EXTRA), com as "
            "separações explicadas na docstring (AC Thio x Thio Sport, CS Traput x JS Traput, AS Wet x AS Wetr, US Yaté x UAC "
            "Yaté, US Gélima x USL Gélima, FC Auteuil-Dumbéa).",
            "- Croix Bleue: a lista de finais da RSSSF diz \"Croix Bleue (Ponérihouen)\" (1972, 1983); a ncl-1 tem o clube em "
            "Nouméa. É o mesmo clube; a cidade fica como na ncl-1 (para a revisão conferir).", "",
            "## Jogos sem resultado na RSSSF (ficam de fora)", "", *([f"- {x}" for x in sem_res] or ["- nenhum"]), "",
            "## Conferência das finais e dos jogos de 2018 e 2019", "",
            *([f"- {x}" for x in difs] or ["- Todas as finais batem com a lista da RSSSF e com as duas Wikipédias; os jogos de "
                                           "2018 e 2019 batem com a Wikipédia."]), "",
            "## O que não deu para coletar", "",
            "- De 1954 a 1998, tudo menos as finais; 2010 só com a final; as eliminatórias das províncias (fora do escopo).",
            "- Autores dos gols só em algumas finais e semifinais (no `gols_texto`); cartões; estádio e público na maioria dos "
            "jogos.", ""]
    RELATORIO.write_text("\n".join(out), encoding="utf-8")


if __name__ == "__main__":
    main()
