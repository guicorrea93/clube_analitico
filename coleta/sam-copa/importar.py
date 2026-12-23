"""Copa de Samoa (sam-copa): as copas de clubes em mata-mata da federação de Samoa, que nunca teve uma copa contínua: a Cup
de 1997 a 1999, a FA Cup de 2002, a National Cup de 2005 e a Samoa Cup de 2009/10, 2010/11, 2012/13 e 2014. Grava o pacote
em data/coleta/sam-copa/pacote/ e o relatório em docs/coleta/sam-copa.md.

Escopo aprovado pelo Guilherme em 22/12/2026, depois de pesquisa a fundo: essas 9 edições (pela lista de copas da RSSSF,
samoacuphist, e pelas páginas de temporada); 2005 sem campeão conhecido (D-31: sem campeão, com os jogos); 1998, 2002 e
2014 só com o campeão. Ficam para a fase 4 o Champ of Champs (2000-2008: grupos e mata-mata, clubes de todos os níveis;
a RSSSF o lista como copa de 2000 a 2003). Fora: a "Samoa Cup" de 2018 e a de junho de 2011 (seleções de zonas), as Samoa
Cups de 2002 e 2004 (convites com a Samoa Americana), os escudos (Challenge Shield, GM Bakery, President's Cup) e, em
2009/10, a Plate e a Bowl (consolação). Clubes: os da sam-1 (coleta/sam-1/clubes_sam.py).

Fontes: RSSSF (samoacuphist; samoa97, samoa99, samoa05, samoa2010, samoa2011, samoa2013) e a federação (footballsamoa.ws:
as finais de 2010 e 2013). Classificação calculada (fase alcançada; depois pontos, 3 por vitória, saldo e gols pró).

Uso: python coleta/sam-copa/importar.py
"""
from __future__ import annotations

import csv
import importlib.util
import json
import re
import shutil
import sys
from collections import defaultdict
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.append(str(AQUI.parent / "comum-oceania"))   # rsssf_oce.formato_incompleto
import rsssf_oce  # noqa: E402
RAIZ = AQUI.parent.parent
_spec = importlib.util.spec_from_file_location("clubes_sam", AQUI.parent / "sam-1" / "clubes_sam.py")
clubes_sam = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(clubes_sam)

SLUG = "sam-copa"
PASTA = RAIZ / "data" / "coleta" / SLUG
PACOTE = PASTA / "pacote"
RSSSF = PASTA / "rsssf"
LIGA = RAIZ / "data" / "coleta" / "sam-1" / "rsssf"
RELATORIO = RAIZ / "docs" / "coleta" / f"{SLUG}.md"
MESES = {m: k for k, m in enumerate("Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split(), 1)}
GR, R1, R2, RI, QF, SF, FI = ("Fase de grupos", "1ª fase", "2ª fase", "Fase intermediária", "Quartas de final", "Semifinal",
                              "Final")
TITULOS = [(r"^Pool ([AB])", GR), (r"^Round 1\b", R1), (r"^Round 2\b", R2), (r"^Intermediate Round", RI),
           (r"^Quarterfinals", QF), (r"^Semifinals", SF), (r"^(Cup |Grand )?Final\b", FI)]
# ano -> (temporada, nome, página, [(linha inicial, linha final)])
EDICOES: dict[int, tuple] = {
    1997: ("1997", "Cup 1997", "samoa97", [(18, 20)]),
    1998: ("1998", "Cup 1998", None, []),
    1999: ("1999", "Cup 1999", "samoa99", [(86, 101)]),
    2002: ("2002", "FA Cup 2002", None, []),
    2005: ("2005", "National Cup 2005", "samoa05", [(104, 127)]),
    2010: ("2009/10", "Samoa Cup 2009/10", "samoa2010", [(212, 276), (279, 293), (299, 300)]),
    2011: ("2010/11", "Samoa Cup 2010/11", "samoa2011", [(234, 235)]),
    2013: ("2012/13", "Samoa Cup 2012/13", "samoa2013", [(43, 44)]),
    2014: ("2014", "Samoa Cup 2014", None, []),
}
CAMPEAO_SO = {1998: "Togafuafua", 2002: "Lepea", 2014: "Kiwi"}   # lista da RSSSF, sem jogos
ANO_FIM = {2010: 2010, 2011: 2011, 2013: 2013}
TROCA = {("samoa05", 108): "Cruz Azul      2-2 Gold Star Sogi   [Cruz Azul on pen]", ("samoa2010", 276): "Apia Youth          awd Vaivase-Tai", ("samoa2010", 277): "", ("samoa2010", 278): ""}
# (ano, mandante, resultado, visitante) -> mudanças
CORRIGE: dict[tuple, dict] = {
    (1997, "Kiwi", "abd", "Vaivase-Tai"): {"especial": "awd", "vencedor": "m",
                                           "obs": "abandonado com 3-2, quando um jogador do Vaivase-Tai expulso se recusou "
                                                  "a sair de campo; taça dada ao Kiwi"},
    (1999, "Moaula", "abd", "Vaivase-tai"): {"especial": "awd", "vencedor": "m",
                                            "obs": "abandonado com 2-0 para o Moaula, que foi à final (\"abad at 2-0, Mouala "
                                                   "qualified\")"},
    (2005, "Lupe ole Soaga", "w/o", "Vaivase-tai (?!)"): {"obs": "W.O. a favor do Lupe ole Soaga; mas o Vaivase-Tai jogou a 2ª "
                                                            "fase (a RSSSF marca \"?!\")"},
    (2005, "Konica", "2-2", "Cruz Azul"): {"obs": "sem pênaltis, pela escuridão; jogado de novo em 16/07"},
    (2005, "Konica", "1-0", "Cruz Azul"): {"obs": "jogo repetido (o de 24/06 terminou empatado, sem pênaltis pela escuridão)"},
    (2010, "Apia Youth", "awd", "Vaivase-Tai"): {"gm": 0, "gv": 3, "vencedor": "v",
                                                "obs": "placar dado 0-3: abandonado aos 87 minutos com 5-0 para o Apia Youth, "
                                                       "depois de os jogadores do Apia Youth agredirem o bandeirinha"},
}
EXTRA = {"Mynas Aele": ("Aele", "Upolu"), "EFKS Sinamoga": ("Sinamoga", "Upolu")}
OBS = {
    1997: "a RSSSF tem só a final (abandonada; taça dada ao Kiwi)",
    1998: "só o campeão (lista da RSSSF)",
    1999: "a RSSSF tem um jogo da 1ª fase (\"other results unknown\"), as quartas e a final só com o vencedor",
    2002: "a FA Cup de 2002, só o campeão (\"FA Cup Winners 2002: Strickland Brothers Lepea\")",
    2005: "sem campeão conhecido (D-31): a RSSSF lista os semifinalistas (Konica, Lupe ole Soaga, Fa'atoia, AST Central "
          "United) e a \"Grand Final\" de 24/09 sem resultado",
    2010: "dois grupos de 6 (os 12 da liga), semifinais e final; a Plate e a Bowl (consolação) ficam de fora; no grupo B o "
          "Central United e o USP foram excluídos depois da 3ª rodada (os resultados valem para os adversários)",
    2011: "a RSSSF tem só a final",
    2013: "a RSSSF tem só a final (a federação confirma: footballsamoa.ws, archives-383)",
    2014: "só o campeão (lista da RSSSF)",
}


def texto(arq: Path) -> list[str]:
    t = re.sub(r"<[^>]+>", "", arq.read_bytes().decode("latin-1"))
    for a, b in (("&amp;", "&"), ("&nbsp;", " "), ("&quot;", '"')):
        t = t.replace(a, b)
    return [l.expandtabs(8).rstrip() for l in t.replace("\r", "").split("\n")]


def clube(nome: str, ano: int) -> str:
    n = re.sub(r"\s*\[[^\]]*\]|\s*\(\?!\)", "", nome).strip()
    if n in EXTRA:
        return n
    n = {"Toafuafua": "Togafuafua", "Mouala": "Moaula", "AST Central Utd": "Central United", "AST Central U.": "Central United",
         "OSM Sinamoga": "Sinamoga", "Togafuafua Saints": "Togafuafua"}.get(n, n)
    c = clubes_sam.clube(n, ano)
    assert c, (ano, nome)
    return c


_JOGO = re.compile(r"^(?P<a>[A-Z][^\[\]]*?\S)\s+(?P<r>\d{1,2}\s*-\s*\d{1,2}|bt|lt|abd|awd|w/o|n/p|-)"
                   r"\s+(?P<b>[A-Z][^\[\]]*?)(?:\s*(?P<n>\[.*))?\s*$")
_DATA = re.compile(r"\[(" + "|".join(MESES) + r") (\d{1,2})(?=\])")


def ler(ano: int) -> tuple[list[dict], list[str]]:
    temp, _, pagina, trechos = EDICOES[ano]
    ls = texto(RSSSF / f"{pagina}.html")
    jogos, sem = [], []
    fase, grupo, data, rodada = "", "", None, None
    for ini, fim in trechos:
        for n in range(ini, fim + 1):
            s = TROCA.get((pagina, n), ls[n - 1]).strip()
            if not s:
                continue
            nt = next(((f, m) for rx, f in TITULOS if (m := re.match(rx, s))), None)
            if nt and fase == GR and nt[0] in (R1, R2) or re.match(r"^Round [345]\b", s) and fase == GR:
                rodada = int(re.match(r"^Round (\d)", s)[1])   # rodada dentro do grupo (2009/10)
                nt = ("rodada", None)
            elif nt:
                fase, rodada = nt[0], None
                grupo = nt[1][1] if fase == GR else ""
            if (md := _DATA.search(s)):
                mes = MESES[md[1]]
                a = (ANO_FIM.get(ano, ano) - 1) if ano in ANO_FIM and mes >= 8 else ano
                data = f"{a:04d}-{mes:02d}-{int(md[2]):02d}"
                continue
            if nt or re.match(r"^\[", s):
                if re.match(r"^\[[A-Z]", s) and not _DATA.search(s) and jogos and not re.search(r"results unknown", s):
                    jogos[-1]["gols_texto"] = (jogos[-1]["gols_texto"] + " " + s.strip("[] ")).strip()
                if re.match(r"^Round [345]", s) or re.match(r"^Replay", s):
                    data = None
                continue
            if re.match(r"^Round [345]|^Replay", s):
                data = None
                continue
            mj = _JOGO.match(s)
            if not mj or not fase:
                continue
            r = re.sub(r"\s", "", mj["r"])
            b = re.split(r"\s{2,}", mj["b"].strip())[0]
            if r in ("-", "n/p"):
                sem.append(f"{temp}: {mj['a'].strip()} x {b} ({fase.lower()}{', grupo ' + grupo if grupo else ''})")
                continue
            jogos.append({"ano": ano, "pagina": pagina, "linha": n, "fase": fase, "grupo": grupo, "data": data,
                          "rodada": rodada, "nome_m": mj["a"].strip(), "nome_v": b, "res": r, "nota": (mj["n"] or "").strip(), "gols_texto": ""})
    return jogos, sem


def resolver(j: dict) -> None:
    c = CORRIGE.get((j["ano"], j["nome_m"], j["res"], j["nome_v"]), {})
    j["m"], j["v"] = clube(j["nome_m"], j["ano"]), clube(j["nome_v"], j["ano"])
    j.update({"gm": None, "gv": None, "pm": None, "pv": None, "esp": "", "venc": None, "obs": []})
    nota = j["nota"].replace("[", " ").replace("]", " ")
    if (mp := re.search(r"(\d+)-(\d+)\s*pen", nota)):
        j["pm"], j["pv"] = int(mp[1]), int(mp[2])
    if (mr := re.match(r"^(\d+)-(\d+)$", j["res"])):
        j["gm"], j["gv"] = int(mr[1]), int(mr[2])
    elif j["res"] in ("bt", "lt", "w/o"):
        # "bt"/"lt" = vitória sem placar conhecido (código próprio desde a revisão de 23/12); "w/o" = W.O.
        j["esp"] = "wo" if j["res"] == "w/o" else "vit_m" if j["res"] == "bt" else "vit_v"
        j["venc"] = j["m"] if j["res"] in ("bt", "w/o") else j["v"]
        j["obs"].append(f"vitória do {j['venc']} sem placar conhecido (a RSSSF diz só quem venceu)" if j["res"] != "w/o"
                        else f"W.O. a favor do {j['venc']}")
    elif j["res"] == "awd":
        j["esp"] = "awd"
        if (ma := re.search(r"awarded (\d+)-(\d+), (\S.*?) defaulted", nota)):
            j["gm"], j["gv"] = int(ma[1]), int(ma[2])
            j["venc"] = j["m"] if j["gm"] > j["gv"] else j["v"]
            j["obs"].append(f"W.O.: o {clube(ma[3], j['ano'])} não compareceu; placar dado {j['gm']}-{j['gv']}")
    if (mo := re.search(r"([A-Z][a-z]+(?: [A-Z][a-z]+)?) on pen", nota)):
        j["venc"] = clube(mo[1], j["ano"])
        j["obs"].append(f"o {j['venc']} venceu nos pênaltis (placar dos pênaltis desconhecido)")
    if re.search(r"\baet\b", nota):
        j["obs"].insert(0, "depois da prorrogação")
    if c:
        for k, kk in (("especial", "esp"), ("gm", "gm"), ("gv", "gv")):
            if k in c:
                j[kk] = c[k]
        if c.get("vencedor"):
            j["venc"] = j["m"] if c["vencedor"] == "m" else j["v"]
        j["obs"] = [o for o in j["obs"] if o.startswith("depois")] + [c["obs"]]
    if j["venc"] is None and j["gm"] is not None:
        if j["gm"] != j["gv"]:
            j["venc"] = j["m"] if j["gm"] > j["gv"] else j["v"]
        elif j["pm"] is not None:
            j["venc"] = j["m"] if j["pm"] > j["pv"] else j["v"]


def _csv(arq: str, cab: list[str], linhas: list[list]) -> None:
    with open(PACOTE / arq, "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(cab)
        w.writerows(linhas)


def main() -> None:
    sys.stdout.reconfigure(encoding="utf-8")
    PACOTE.mkdir(parents=True, exist_ok=True)
    for p in {e[2] for e in EDICOES.values() if e[2]}:   # páginas da liga (sam-1) para a pasta da copa
        if not (RSSSF / f"{p}.html").exists():
            shutil.copy2(LIGA / f"{p}.html", RSSSF / f"{p}.html")
    ed_l, fa_l, pa_l, cl_l, co_l, resumo, sem_todos = [], [], [], [], [], [], []
    nomes: dict[str, dict[str, list[int]]] = defaultdict(lambda: defaultdict(list))
    for ano, (temp, nome, pagina, _) in EDICOES.items():
        jogos, sem = ler(ano) if pagina else ([], [])
        sem_todos += sem
        for j in jogos:
            resolver(j)
        camp = vice = ""
        if ano in CAMPEAO_SO:
            camp = clube(CAMPEAO_SO[ano], ano)
        elif ano != 2005:
            fin = [j for j in jogos if j["fase"] == FI][-1]
            camp = fin["venc"]
            vice = fin["v"] if camp == fin["m"] else fin["m"]
        ordem = list(dict.fromkeys(j["fase"] for j in jogos))
        gols = 0
        for n, j in enumerate(sorted(jogos, key=lambda x: (ordem.index(x["fase"]), x["data"] or "9", x["linha"])), 1):
            nomes[j["m"]][f"rsssf:{j['nome_m']}"].append(ano)
            nomes[j["v"]][f"rsssf:{j['nome_v']}"].append(ano)
            gols += (j["gm"] or 0) + (j["gv"] or 0)
            pa_l.append([f"{ano}-{n:04d}", temp, j["fase"], j["grupo"], j["rodada"] or "", j["data"] or "", "", j["m"], j["v"],
                         "" if j["gm"] is None else j["gm"], "" if j["gv"] is None else j["gv"], "" if j["pm"] is None else j["pm"],
                         "" if j["pv"] is None else j["pv"], j["esp"], "", "", "", "RSSSF", f"rsssf:{j['pagina']}:{j['linha']}",
                         j["gols_texto"], "; ".join(j["obs"])])
        for k, fz in enumerate(ordem, 1):
            fa_l.append([temp, k, fz, "grupos" if fz == GR else "mata_mata", 2 if fz == GR else "",
                         "pontos_corridos" if fz == GR else "jogo_unico", "turno único; 3 pontos por vitória" if fz == GR else
                         "jogo único"])
        s: dict[str, dict] = defaultdict(lambda: {"j": 0, "v": 0, "e": 0, "d": 0, "gp": 0, "gc": 0, "fase": 0})
        for j in jogos:
            for c, a, b in ((j["m"], j["gm"], j["gv"]), (j["v"], j["gv"], j["gm"])):
                x = s[c]
                x["fase"] = max(x["fase"], ordem.index(j["fase"]))
                x["j"] += 1
                if a is not None and a == b and j["venc"] is None:
                    x["e"] += 1
                elif (a is not None and a > b) or (a is None and j["venc"] == c) or (a is not None and a == b and j["venc"] == c):
                    x["v"] += 1 if not (a is not None and a == b) else 0
                    x["e"] += 1 if (a is not None and a == b) else 0
                else:
                    x["d"] += 1 if not (a is not None and a == b) else 0
                    x["e"] += 1 if (a is not None and a == b) else 0
                x["gp"] += a or 0
                x["gc"] += b or 0
        if camp and len(ordem) > 1:
            for k, c in enumerate(sorted(s, key=lambda c: (c != camp, c != vice, -s[c]["fase"], -(3 * s[c]["v"] + s[c]["e"]),
                                                           -(s[c]["gp"] - s[c]["gc"]), -s[c]["gp"], c)), 1):
                x = s[c]
                cl_l.append([temp, k, c, x["j"], x["v"], x["e"], x["d"], x["gp"], x["gc"], 3 * x["v"] + x["e"], "",
                             "campeao" if c == camp else "vice" if c == vice else "",
                             "calculada (fase alcançada, pontos, saldo, gols pró)", f"alcançou: {ordem[x['fase']].lower()}"])
        formato = "só o campeão (lista da RSSSF)" if not jogos else "só a final" if ordem == [FI] else \
            f"{'grupos e mata-mata' if GR in ordem else 'mata-mata'}, a partir de: {ordem[0].lower()} (jogos incompletos)" \
            if ano in (1999, 2005) else f"{'grupos e mata-mata' if GR in ordem else 'mata-mata'}, a partir de: {ordem[0].lower()}"
        a0 = 2009 if ano == 2010 else 2010 if ano == 2011 else 2012 if ano == 2013 else ano
        ed_l.append([temp, a0, ano, nome, len(s) if len(ordem) > 1 else "", 3 if GR in ordem else "", rsssf_oce.formato_incompleto(formato), camp, vice, "",
                     "RSSSF", OBS.get(ano, ""), ""])
        co_l.append([temp, len(jogos), "", 0, 0, gols, 0, f"sem resultado: {len(sem)}" if sem else ""])
        resumo.append((temp, nome, len(jogos), gols, camp or "-", vice or "-", formato))
        if camp and not jogos:
            nomes[camp][f"rsssf:{CAMPEAO_SO[ano]}"].append(ano)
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
        cidade, regiao = {**clubes_sam.CLUBES, **EXTRA}.get(c, ("", ""))
        nf = "|".join(f"{k}:{min(a)}" + (f"-{max(a)}" if max(a) != min(a) else "") for k, a in sorted(nomes[c].items()))
        clubes_l.append([c, regiao, cidade, "SAM", nf])
    _csv("clubes.csv", ["clube", "regiao", "cidade", "pais", "nomes_fonte"], clubes_l)
    # edições só com o campeão ou só com a final: a regra única das copas (revisão de 23/12)
    print("classificação mínima:", rsssf_oce.classificacao_minima(PACOTE), "linhas acrescentadas")
    comp = {"slug": SLUG, "nome": "Copa de Samoa", "nome_curto": "Copa de Samoa", "tipo": "copa", "nivel": None, "pais": "SAM",
            "pais_nome": "Samoa", "regiao": None, "confederacao": "OFC", "rotulo_painel": "Copa de Samoa",
            "menu_painel": "Samoa · Copa (Samoa Cup)", "do_painel": "da Copa de Samoa", "o_painel": "a Copa de Samoa",
            "observacao": "As copas de clubes em mata-mata da federação de Samoa, que nunca teve uma copa contínua: a Cup de "
                          "1997 a 1999, a FA Cup de 2002, a National Cup de 2005 (campeão desconhecido) e a Samoa Cup de "
                          "2009/10 a 2014. Quase só finais, salvo 2005 e 2009/10."}
    (PACOTE / "competicao.json").write_text(json.dumps(comp, ensure_ascii=False, indent=1), encoding="utf-8")
    out = ["# Coleta: Copa de Samoa (`sam-copa`)", "",
           "Gerado por `python coleta/sam-copa/importar.py`. Pacote em `data/coleta/sam-copa/pacote/`.", "", "## Resumo", "",
           f"- {len(resumo)} edições, {sum(r[2] for r in resumo)} jogos, {sum(r[3] for r in resumo)} gols, {len(clubes_l)} clubes.",
           "- Escopo aprovado pelo Guilherme em 22/12/2026 (docstring de `coleta/sam-copa/importar.py`).", "",
           "## Fontes", "", "- **RSSSF** (`data/coleta/sam-copa/rsssf/`): samoacuphist (baixada) e as páginas de temporada (da "
           "sam-1).", "- **Federação** (footballsamoa.ws): as finais de 2010 (archives-189, archives-561) e 2013 (archives-383).", "",
           "## Edição a edição", "", "| Temporada | Torneio | Jogos | Gols | Campeão | Vice | Formato |",
           "|---|---|---|---|---|---|---|"]
    out += [f"| {t} | {nm} | {n} | {g} | {c} | {v} | {fm} |" for t, nm, n, g, c, v, fm in resumo]
    out += ["", "## Decisões", "", *[f"- {a}: {t}." for a, t in OBS.items()],
            "- Clubes novos (não estão na sam-1): \"Mynas Aele\" e \"EFKS Sinamoga\" (2005; o EFKS Sinamoga e o OSM Sinamoga "
            "jogaram a mesma 1ª fase, são clubes diferentes).", "",
            "## Jogos sem resultado na RSSSF (ficam de fora)", "", *([f"- {x}" for x in sem_todos] or ["- nenhum"]), "",
            "## O que não deu para coletar", "", "- A final de 2005; o placar das finais de 1998, 2002 e 2014; a 1ª fase de "
            "1999; autores dos gols (só alguns de 2009/10), cartões, estádio e público.", ""]
    RELATORIO.write_text("\n".join(out), encoding="utf-8")
    for r in resumo:
        print(r)
    print("sem resultado:", sem_todos)


if __name__ == "__main__":
    main()
