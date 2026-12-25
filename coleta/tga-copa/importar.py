"""Copa de Tonga (tga-copa): a série de copas de clubes da federação de Tonga, pela lista de copas da RSSSF (tongacuphist,
a "Tonga Cup" da Wikipédia): Tonga Chronicle Cup nos anos 1980, Coca-Cola Trophy (1994), Knock-Out Competition (2002),
TFA Cup (2003, 2009) e Challenge Cup (2011, 2020, 2024/25); só clubes de Tongatapu, como a liga. Grava o pacote em
data/coleta/tga-copa/pacote/ e o relatório em docs/coleta/tga-copa.md.

Escopo aprovado pelo Guilherme em 22/12/2026, depois de pesquisa a fundo: as 15 edições com campeão na lista; 1989
(Navutoka) e 1999 (Lotoha'apai 3-1 Navutoka) pelas páginas do ano, que a lista dá como "not known"; 2009 sem campeão
(D-31), com a 1ª fase; 1998: a final que a lista escolhe (Veitongo 5-2 Halapili; a "Inter-club Knockout Championship" do
Lotoha'apai fica na observação); 2025: a final pela federação (tongafootball.to) e pela Sofascore. Fase 4: a Friendly
Islands Biscuit Cup (1971-1972). Fora: torneios entre distritos (BP Cup, Independence Trophy) e entre colégios, femininos,
de pré-temporada e de um dia (King's Birthday Trophy, Patron's Cup). Clubes: os da tga-1 (coleta/tga-1/clubes_tga.py).

Fontes: RSSSF (tongacuphist; tonga85, 88, 89, 94, 98, 99, 02, 09, 2011, 2020), federação (2025) e Wikipédia ("Tonga Cup",
cópia da lista da RSSSF). Classificação calculada nas edições com mais de uma fase.

Uso: python coleta/tga-copa/importar.py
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
_spec = importlib.util.spec_from_file_location("clubes_tga", AQUI.parent / "tga-1" / "clubes_tga.py")
clubes_tga = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(clubes_tga)

SLUG = "tga-copa"
PASTA = RAIZ / "data" / "coleta" / SLUG
PACOTE = PASTA / "pacote"
RSSSF = PASTA / "rsssf"
LIGA = RAIZ / "data" / "coleta" / "tga-1" / "rsssf"
RELATORIO = RAIZ / "docs" / "coleta" / f"{SLUG}.md"
MESES = {m: k for k, m in enumerate("Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split(), 1)}
GR, R1, R16, QF, SF, FI = "Fase de grupos", "1ª fase", "Oitavas de final", "Quartas de final", "Semifinal", "Final"
TITULOS = [(r"^Pool ([A-D])$", GR), (r"^1/8 Finals", R16), (r"^Quarterfinals", QF), (r"^Semifinals", SF),
           (r"^(Cup )?Final\b", FI), (r"^Round 1\b", R1), (r"^(Lower Semifinals|Seventh|Fifth|Third Place)", "fora"),
           (r"^(Reported Final Tables|Knockout Stage)", "")]
# ano -> (nome, página, [(linha inicial, linha final)])
EDICOES: dict[int, tuple] = {
    1981: ("Tonga Chronicle Cup 1981", None, []), 1982: ("Tonga Chronicle Cup 1982", None, []),
    1983: ("Tonga Chronicle Cup 1983", None, []), 1984: ("Tonga Chronicle Cup 1984", None, []),
    1985: ("Tonga Chronicle Cup 1985", "tonga85", [(34, 36)]), 1986: ("Tonga Chronicle Cup 1986", None, []),
    1987: ("Tonga Chronicle Cup 1987", None, []), 1988: ("Tonga Chronicle Cup 1988", "tonga88", [(19, 20)]),
    1989: ("Tonga Chronicle Cup 1989", None, []), 1994: ("Coca-Cola Trophy 1994", "tonga94", [(13, 16)]),
    1998: ("Cup 1998", "tonga98", [(31, 32)]), 1999: ("Cup 1999", "tonga99", [(23, 24)]),
    2002: ("Knock-Out Competition 2002", "tonga02", [(23, 24)]), 2003: ("TFA Cup 2003", None, []),
    2009: ("TFA Cup 2009", "tonga09", [(46, 53)]), 2011: ("Challenge Cup 2011", "tonga2011", [(89, 110)]),
    2020: ("Challenge Cup 2020", "tonga2020", [(49, 63), (221, 235), (270, 306)]), 2025: ("Challenge Cup 2024/25", None, []),
}
CAMPEAO = {1981: "Ngele'ia", 1982: "Ngele'ia", 1983: "Ngele'ia", 1984: "Veitongo", 1986: "Ngele'ia", 1987: "Ngele'ia",
           1989: "Navutoka", 2003: "Ngele'ia"}   # só o campeão
FASE_DE = {("tonga88", 19): FI, ("tonga94", 13): FI, ("tonga85", 34): FI, ("tonga98", 31): FI, ("tonga99", 23): FI}
TROCA = {("tonga88", 20): "Ngele'ia 3-3 Navutoka"}
FINAL_2025 = {"m": "Nukuhetulu", "v": "Lavengatonga", "gm": 1, "gv": 1, "pm": 4, "pv": 2, "data": "2025-04-26",
              "gols_texto": "Kulisitofa Kite 26; Salesi Fakahau 57",
              "obs": "final pelo site da federação (tongafootball.to: \"Nukuhetulu creates history with first ever Challenge "
                     "Cup victory\") e pela Sofascore (a data, 26/04/2025); o gol do Nukuhetulu aparece também aos 25'"}
CORRIGE: dict[tuple, dict] = {
    (1988, "Ngele'ia", "3-3", "Navutoka"): {"especial": "awd", "gm": None, "gv": None, "vencedor": "m",
                                            "obs": "3-3 em campo; a taça foi dada ao Ngele'ia porque o Navutoka se recusou a "
                                                   "jogar a prorrogação"},
    # TGAC-002: a notícia da federação (tongafootball.to/archives-285, 18/07/2011; cópia do Wayback de 19/07/2019 em
    # data/coleta/tga-copa/tfa/): 2-1 no intervalo, empate do Lafaele Moala, "the dead lock could not be broken even after
    # extra time", "an additional 2 goals to Marist from the penalty shoot out... Final score 4-3" = 2-2 e 2-1 nos pênaltis
    ("tonga2011", 110): {"gm": 2, "gv": 2, "pm": 2, "pv": 1, "vencedor": "m",
                         "obs": "2-2 depois da prorrogação e 2-1 nos pênaltis para o Marist (federação, archives-285: \"Final score "
                                "4-3\", a soma; a RSSSF dá 4-3)"},
    (2020, "Ha'ateiho", "awd", "Fasi & Afi"): {"especial": "awd", "gm": None, "gv": None, "vencedor": None,
                                               "obs": "derrota dada aos dois (\"awarded 0-3 loss against both\")"},
    # revisão de 23/12/2026 (chave: página e linha da RSSSF)
    # D-170: o Nukuhetulu passou nas oitavas de 2020 (joga as quartas, a semifinal de 5º-8º e o jogo do 5º lugar)
    ("tonga2020", 276): {"pm": 4, "pv": 5, "vencedor": "v",
                         "obs": "o Nukuhetulu passou nos pênaltis: a RSSSF escreve 5-4 para o "
                                "Lotoha'apai, mas o Nukuhetulu jogou as quartas e a disputa de 5º a 8º (D-170)"},
    # TGAC-003: a data está na própria linha da RSSSF ("6- 8-1988 Ngele'ia 3-3 Navutoka")
    ("tonga88", 20): {"especial": "awd", "gm": None, "gv": None, "vencedor": "m", "data": "1988-08-06",
                      "obs": "3-3 em campo; a taça foi dada ao Ngele'ia porque o Navutoka se recusou a jogar a prorrogação"},
}
OBS = {
    1981: "só o campeão (lista da RSSSF)", 1982: "só o campeão (lista da RSSSF)", 1983: "só o campeão (lista da RSSSF)",
    1984: "só o campeão (lista da RSSSF; a página do ano a chama de \"main (or only) knockout cup for clubs\")",
    1985: "a RSSSF tem só a final, sem placar", 1986: "só o campeão (lista da RSSSF)", 1987: "só o campeão (lista da RSSSF)",
    1988: "final 3-3; taça dada ao Ngele'ia (o Navutoka não quis jogar a prorrogação)",
    1989: "a página do ano da RSSSF dá o Navutoka como campeão; a lista de copas diz \"not known\"",
    1994: "a Coca-Cola Trophy (\"Tonga's most prestigious competition\")",
    1998: "houve duas copas: vale a da lista (Veitongo 5-2 Halapili, que eliminou o Houmakelikao Barbarians e o Ha'atafu XI); "
          "a \"Inter-club Knockout Championship\" foi do Lotoha'apai (2-1 depois da prorrogação com o Kolofo'ou, ou 1-1 e "
          "pênaltis)",
    1999: "a lista de copas da RSSSF diz \"not known\"; a página do ano tem a final",
    2002: "a RSSSF tem só a final, sem placar", 2003: "só o campeão (lista da RSSSF)",
    2009: "sem campeão conhecido (D-31): a RSSSF tem só a 1ª fase",
    2011: "torneio de preparação para a liga 2011/12: 4 grupos, quartas (sem os resultados), semifinais e final",
    2020: "dois grupos de 11 (a RSSSF tem só a 1ª e a 11ª rodadas com placar; as tabelas dão só o saldo), oitavas, quartas, "
          "semifinais e final; as disputas de 5º a 8º e de 3º lugar ficam de fora; a RSSSF põe o Nukuhetulu perdendo nas "
          "oitavas (para o Lotoha'apai, nos pênaltis) e jogando as quartas (0-1 com o Navutoka)",
    2025: "só a final, pela federação; a RSSSF conta o Nukuhetulu como campeão da copa e da liga de 2025",
}
EXTRA = {n: ("", "Tongatapu") for n in ("Halapili", "Ha'amoko United B", "Lapaha", "Niu'aunofo", "Palangi United",
                                         "Toa ko Va'epopua", "Va'epopoa", "'Isileli Kapeta", "Fua'amotu", "Halatahi",
                                         "Longolongo", "Toloa")}   # clubes que só jogam a copa (2011 e 2020)


def texto(arq: Path) -> list[str]:
    t = re.sub(r"<[^>]+>", "", arq.read_bytes().decode("latin-1"))
    for a, b in (("&amp;", "&"), ("&nbsp;", " "), ("&quot;", '"')):
        t = t.replace(a, b)
    return [l.expandtabs(8).rstrip() for l in t.replace("\r", "").split("\n")]


def clube(nome: str, ano: int) -> str:
    nome = nome.replace("\x92", "'").replace("’", "'")
    n = re.sub(r"\s+\d$", "", nome.strip())   # "Ha'amoko United 2" = o 2º time: clube à parte, com B (como na tga-1)
    if nome.strip().endswith(" 2"):
        n = n + " B"
    n = {"Veitango": "Veitongo", "Haamoko United": "Ha'amoko United", "Haamoko United B": "Ha'amoko United B",
         "Lotohaapai": "Lotoha'apai", "Kolofoou": "Kolofo'ou", "Lapaha FC": "Lapaha", "Nui'aunofo": "Niu'aunofo"}.get(n, n)
    if n in EXTRA:
        return n
    c = clubes_tga.clube(n, ano)
    assert c, (ano, nome)
    return c


_JOGO = re.compile(r"^(?P<a>[A-Z'][^\[\]]*?\S)\s+(?P<r>\d{1,2}\s*-\s*\d{1,2}|bt|lt|drw|awd|w/o|bye|-)"
                   r"(?:\s+(?P<b>[A-Z'][^\[\]]*?))?(?:\s*(?P<n>\[.*))?\s*$")
_DATA = re.compile(r"\[(" + "|".join(MESES) + r") (\d{1,2})(?=[\],])")


def ler(ano: int) -> tuple[list[dict], list[str]]:
    _, pagina, trechos = EDICOES[ano]
    ls = texto(RSSSF / f"{pagina}.html")
    jogos, sem = [], []
    fase, grupo, data, rodada = "", "", None, None
    for ini, fim in trechos:
        for n in range(ini, fim + 1):
            s = TROCA.get((pagina, n), ls[n - 1]).strip()
            if not s:
                continue
            if (pagina, n) in FASE_DE:
                fase = FASE_DE[(pagina, n)]
            nt = next(((f, m) for rx, f in TITULOS if (m := re.match(rx, s))), None)
            if nt:
                if nt[0] == GR:
                    fase, grupo = GR, nt[1][1]
                elif nt[0] == R1 and ano in (2011, 2020):
                    fase, rodada = GR, 1
                elif nt[0] == "":
                    pass
                else:
                    fase, grupo, rodada, data = nt[0], "", None, None   # a data do título vale; senão, fica vazia
            if re.match(r"^Round 11\b", s):
                fase, rodada = GR, 11
            if (md := _DATA.search(s)):
                data = f"{ano:04d}-{MESES[md[1]]:02d}-{int(md[2]):02d}"
            if (md := re.search(r"(\d{1,2})-\s*(\d{1,2})-(\d{4})", s)) and not re.match(r"^\S.*\s\d-\d\s", s):
                data = f"{md[3]}-{int(md[2]):02d}-{int(md[1]):02d}"
                s = s.replace(md[0], "").strip()
            if nt or s.startswith("[") or re.match(r"^\d+'", s) or fase == "fora":
                if re.match(r"^\d+' ", s) and jogos:
                    jogos[-1]["gols_texto"] = re.sub(r"^(\d+)' (.*)$", r"\2 \1", s)
                continue
            mj = _JOGO.match(s)
            if not mj or not fase:
                continue
            r = re.sub(r"\s", "", mj["r"])
            b = re.split(r"\s{2,}", (mj["b"] or "").strip())[0]
            if r == "bye" or not b:
                continue
            if r == "-":
                sem.append(f"{ano}: {mj['a'].strip()} x {b} ({fase.lower()})")
                continue
            jogos.append({"ano": ano, "pagina": pagina, "linha": n, "fase": fase, "grupo": grupo,
                          "rodada": rodada if fase == GR else None, "data": data, "nome_m": mj["a"].strip(), "nome_v": b,
                          "res": r, "nota": (mj["n"] or "").strip(), "gols_texto": ""})
    return jogos, sem


def resolver(j: dict) -> None:
    c = CORRIGE.get((j["pagina"], j["linha"])) or CORRIGE.get((j["ano"], j["nome_m"], j["res"], j["nome_v"]), {})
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
    elif j["res"] == "drw":
        j["esp"] = "emp"
        j["obs"].append("empate sem placar conhecido (a RSSSF diz só que foi empate)")
    elif j["res"] == "awd" and (ma := re.search(r"awarded (\d+)-(\d+), (\S.*?) defaulted", nota)):
        j["esp"], j["gm"], j["gv"] = "awd", int(ma[1]), int(ma[2])
        j["obs"].append(f"W.O.: o {clube(ma[3], j['ano'])} não compareceu; placar dado {j['gm']}-{j['gv']}")
    if c:
        for k, kk in (("especial", "esp"), ("gm", "gm"), ("gv", "gv"), ("pm", "pm"), ("pv", "pv"), ("data", "data")):
            if k in c:
                j[kk] = c[k]
        if "vencedor" in c:
            j["venc"] = None if c["vencedor"] is None else j["m"] if c["vencedor"] == "m" else j["v"]
        j["obs"] = [c["obs"]] if j["esp"] in ("awd",) else j["obs"] + [c["obs"]]
    if j["venc"] is None and not (c and "vencedor" in c):
        if j["gm"] is not None and j["gm"] != j["gv"]:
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
    for p in {e[1] for e in EDICOES.values() if e[1]}:
        if not (RSSSF / f"{p}.html").exists():
            shutil.copy2(LIGA / f"{p}.html", RSSSF / f"{p}.html")
    ed_l, fa_l, pa_l, cl_l, co_l, resumo, sem_todos = [], [], [], [], [], [], []
    nomes: dict[str, dict[str, list[int]]] = defaultdict(lambda: defaultdict(list))
    for ano, (nome, pagina, _) in EDICOES.items():
        temp = "2024/25" if ano == 2025 else str(ano)
        if pagina:
            jogos, sem = ler(ano)
            for j in jogos:
                resolver(j)
            fonte = "RSSSF"
        elif ano == 2025:
            f = FINAL_2025
            jogos = [{"ano": ano, "pagina": "tongafootball", "linha": 0, "fase": FI, "grupo": "", "rodada": None,
                      "data": f["data"], "nome_m": f["m"], "nome_v": f["v"], "m": clube(f["m"], ano), "v": clube(f["v"], ano),
                      "gm": f["gm"], "gv": f["gv"], "pm": f["pm"], "pv": f["pv"], "esp": "", "venc": clube(f["m"], ano),
                      "gols_texto": f["gols_texto"], "obs": [f["obs"]]}]
            sem, fonte = [], "federação (tongafootball.to) + Sofascore"
        else:
            jogos, sem, fonte = [], [], ""
        sem_todos += sem
        camp = vice = ""
        if ano in CAMPEAO:
            camp = clube(CAMPEAO[ano], ano)
        elif ano != 2009:
            fin = [j for j in jogos if j["fase"] == FI][-1]
            camp = fin["venc"]
            vice = fin["v"] if camp == fin["m"] else fin["m"]
        ordem = list(dict.fromkeys(j["fase"] for j in jogos))
        gols = 0
        for n, j in enumerate(sorted(jogos, key=lambda x: (ordem.index(x["fase"]), x["rodada"] or 0, x["data"] or "9",
                                                          x["linha"])), 1):
            pre = "ffas" if False else ("tfa" if j["pagina"] == "tongafootball" else "rsssf")
            nomes[j["m"]][f"{pre}:{j['nome_m']}"].append(ano)
            nomes[j["v"]][f"{pre}:{j['nome_v']}"].append(ano)
            gols += (j["gm"] or 0) + (j["gv"] or 0)
            pa_l.append([f"{ano}-{n:04d}", temp, j["fase"], j["grupo"], j["rodada"] or "", j["data"] or "", "", j["m"], j["v"],
                         "" if j["gm"] is None else j["gm"], "" if j["gv"] is None else j["gv"], "" if j["pm"] is None else j["pm"],
                         "" if j["pv"] is None else j["pv"], j["esp"], "", "", "", fonte,
                         f"rsssf:{j['pagina']}:{j['linha']}" if pre == "rsssf" else "tongafootball.to", j["gols_texto"],
                         "; ".join(j["obs"])])
        for k, fz in enumerate(ordem, 1):
            ng = len({j["grupo"] for j in jogos if j["fase"] == GR})
            fa_l.append([temp, k, fz, "grupos" if fz == GR else "mata_mata", ng if fz == GR else "",
                         "pontos_corridos" if fz == GR else "jogo_unico",
                         "turno único; 3 pontos por vitória" if fz == GR else "jogo único; empate: pênaltis"])
        s: dict[str, dict] = defaultdict(lambda: {"j": 0, "v": 0, "e": 0, "d": 0, "gp": 0, "gc": 0, "fase": 0})
        for j in jogos:
            for c, a, b in ((j["m"], j["gm"], j["gv"]), (j["v"], j["gv"], j["gm"])):
                x = s[c]
                x["fase"] = max(x["fase"], ordem.index(j["fase"]))
                x["j"] += 1
                if j["esp"] == "emp" or (a is not None and a == b):
                    x["e"] += 1
                elif (a is not None and a > b) or (a is None and j["venc"] == c):
                    x["v"] += 1
                else:
                    x["d"] += 1
                x["gp"] += a or 0
                x["gc"] += b or 0
        if camp and len(ordem) > 1:
            for k, c in enumerate(sorted(s, key=lambda c: (c != camp, c != vice, -s[c]["fase"], -(3 * s[c]["v"] + s[c]["e"]),
                                                           -(s[c]["gp"] - s[c]["gc"]), -s[c]["gp"], c)), 1):
                x = s[c]
                cl_l.append([temp, k, c, x["j"], x["v"], x["e"], x["d"], x["gp"], x["gc"], 3 * x["v"] + x["e"], "",
                             "campeao" if c == camp else "vice" if c == vice else "",
                             "calculada (fase alcançada, pontos, saldo, gols pró)", f"alcançou: {ordem[x['fase']].lower()}"])
        formato = "só o campeão" if not jogos else "só a final" if ordem == [FI] else \
            f"{'grupos e mata-mata' if GR in ordem else 'mata-mata'}, a partir de: {ordem[0].lower()} (jogos incompletos)"
        ed_l.append([temp, 2024 if ano == 2025 else ano, ano, nome, len(s) if len(ordem) > 1 else "", 3 if GR in ordem else "",
                     rsssf_oce.formato_incompleto(formato), camp, vice, "", "RSSSF" if ano not in (2011, 2025) else "RSSSF + federação" if ano == 2011 else "federação + Sofascore", OBS.get(ano, ""), ""])
        co_l.append([temp, len(jogos), "", 0, 0, gols, 0, f"sem resultado: {len(sem)}" if sem else ""])
        resumo.append((temp, nome, len(jogos), gols, camp or "-", vice or "-", formato))
        if camp and not jogos:
            nomes[camp][f"rsssf:{CAMPEAO[ano]}"].append(ano)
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
        cidade, regiao = {**clubes_tga.CLUBES, **EXTRA}.get(c, ("", ""))
        nf = "|".join(f"{k}:{min(a)}" + (f"-{max(a)}" if max(a) != min(a) else "") for k, a in sorted(nomes[c].items()))
        clubes_l.append([c, regiao, cidade, "TGA", nf])
    _csv("clubes.csv", ["clube", "regiao", "cidade", "pais", "nomes_fonte"], clubes_l)
    # edições só com o campeão ou só com a final: a regra única das copas (revisão de 23/12)
    print("classificação mínima:", rsssf_oce.classificacao_minima(PACOTE), "linhas acrescentadas")
    comp = {"slug": SLUG, "nome": "Copa de Tonga", "nome_curto": "Copa de Tonga", "tipo": "copa", "nivel": None, "pais": "TGA",
            "pais_nome": "Tonga", "regiao": None, "confederacao": "OFC", "rotulo_painel": "Copa de Tonga",
            "menu_painel": "Tonga · Copa (Tonga Cup)", "do_painel": "da Copa de Tonga", "o_painel": "a Copa de Tonga",
            "observacao": "As copas de clubes da federação de Tonga (clubes de Tongatapu), pela lista de copas da RSSSF: Tonga "
                          "Chronicle Cup (anos 1980), Coca-Cola Trophy (1994), Knock-Out Competition (2002), TFA Cup (2003, "
                          "2009) e Challenge Cup (2011, 2020, 2024/25). Quase só campeões e finais."}
    (PACOTE / "competicao.json").write_text(json.dumps(comp, ensure_ascii=False, indent=1), encoding="utf-8")
    out = ["# Coleta: Copa de Tonga (`tga-copa`)", "",
           "Gerado por `python coleta/tga-copa/importar.py`. Pacote em `data/coleta/tga-copa/pacote/`.", "", "## Resumo", "",
           f"- {len(resumo)} edições, {sum(r[2] for r in resumo)} jogos, {sum(r[3] for r in resumo)} gols, {len(clubes_l)} clubes.",
           "- Escopo aprovado pelo Guilherme em 22/12/2026 (docstring de `coleta/tga-copa/importar.py`).", "",
           "## Fontes", "", "- **RSSSF** (`data/coleta/tga-copa/rsssf/`): tongacuphist (baixada) e as páginas de temporada (da "
           "tga-1).", "- **Federação** (tongafootball.to) e **Sofascore**: a final de 2024/25.",
           "- **Federação** (tongafootball.to, archives-285 e archives-395, julho de 2011; o site está fora do ar, as cópias do "
           "Wayback de 19/07/2019 estão em `data/coleta/tga-copa/tfa/`): a final de 2011, 2-2 e 2-1 nos pênaltis para o Marist "
           "(revisão de 24/12/2026, TGAC-002), e as semifinais.",
           "- **Wikipédia** (\"Tonga Cup\"): copia a lista da RSSSF (diz \"not held\" onde a RSSSF diz \"not known\").", "",
           "## Edição a edição", "", "| Temporada | Torneio | Jogos | Gols | Campeão | Vice | Formato |",
           "|---|---|---|---|---|---|---|"]
    out += [f"| {t} | {nm} | {n} | {g} | {c} | {v} | {fm} |" for t, nm, n, g, c, v, fm in resumo]
    out += ["", "## Decisões", "", *[f"- {a}: {t}." for a, t in OBS.items()], "",
            "## Jogos sem resultado na RSSSF (ficam de fora)", "", *[f"- {x}" for x in sem_todos],
            "- 2020: as rodadas 2 a 10 dos grupos (a RSSSF dá só o calendário, sem placar) não foram lidas.", "",
            "## O que não deu para coletar", "", "- Os campeões de 1989-1993 (salvo 1989), 1995-1997, 2000-2001 e 2010-2019; os "
            "placares das finais de 1985 e 2002; quase todos os jogos de grupo de 2020; as quartas de 2011; cartões, estádio e "
            "público.", ""]
    RELATORIO.write_text("\n".join(out), encoding="utf-8")
    for r in resumo:
        print(r)
    print("sem resultado:", len(sem_todos))


if __name__ == "__main__":
    main()
