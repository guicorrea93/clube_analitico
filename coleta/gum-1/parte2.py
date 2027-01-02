"""As edições da liga de Guam em fases, pela página da RSSSF (o mesmo mecanismo do coleta/mng-1/parte2.py, adaptado):

- de 2000 a 2006, a Spring League e a Fall League na mesma edição (decisão do Guilherme (3): um título por ano, como a
  lista da RSSSF), cada uma com a fase regular e o mata-mata, e a final geral de 2000 como fase à parte; de 2001 a 2006
  o mesmo clube ganhou as duas (o campeão do ano). Os dados são falhos: entram os jogos com placar e os W.O. com placar
  dado; o "quem ganhou, sem placar" ("bt", "lt", "drw", "w/o") entra como jogo sem gols, com o código vit_m/vit_v/emp
  ou wo_m/wo_v (código comum (a), 02/01/2027; antes ia para a observação), no fim da temporada; as tabelas da RSSSF (às vezes
  parciais, "presumidas" ou só com a ordem) vão para tabelas_publicadas (decisão (2)). A Spring de 2000 só tem o campeão
  (Coors Light) e a de 2002 só os jogos do mata-mata (a fase regular sem nenhum placar);
- 2017/18: fase regular com 17 clubes e o playoff dos 8 primeiros (quartas, semifinais e final): o NAPA Rovers campeão
  pelo playoff, a Isla de Ladrones 1ª da fase regular (decisão (4));
- 2024 (G-League, 15 clubes): três fases de grupos (três grupos de 5 em cada, redistribuídos, com os números levados:
  "Overall Table"), o playoff do título entre os 4 primeiros e o do 5º ao 8º lugar entre os outros 11;
- 2025 (Håya Division): fase de grupo com 8 clubes em turno e returno (a U16 National Academy desistiu depois da rodada
  10 e os jogos dela foram anulados: ficam fora, na observação) e o playoff dos 4 primeiros.

Classificação: o mata-mata (final, 3º lugar, semifinais, 5º e 7º lugares, quartas e rodadas de baixo) e depois a tabela
da fase regular, do último torneio do ano para o primeiro (a final geral, a Fall League, depois os clubes que só jogaram
a Spring League); de 2000 a 2006 sem os números (as tabelas da RSSSF são parciais; ficam em tabelas_publicadas); em
2017/18, 2024 e 2025 com os números da fase regular (em 2024, a tabela geral das três fases de grupos).

Uso: chamado pelo importar.py (edicao(of, I), com I o módulo do importar).
"""
from __future__ import annotations

import re
import sys
from collections import defaultdict
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
import fontes as F  # noqa: E402
import ler_rsssf as L  # noqa: E402

TEXTO = {
    "2000": "a Spring League foi dos Coors Light Silver Bullets (o Guam Shipyard; a RSSSF só dá o campeão: \"winners: Coors "
            "Light\"); a Fall League, com 10 clubes, foi do Navy, que perdeu a final geral (\"Overall Championship 2000\") "
            "para os Coors Light por 4-2 em 21/01/2001; da Fall a RSSSF só tem 5 jogos da fase regular, o topo da tabela "
            "(sem os números), as semifinais e a final; os Coors Light: \"played 23, won 20, drawn 2, lost 1\" no ano",
    "2001": "a Spring League foi dos Coors Light Silver Bullets (\"Final Ranking\" dos 6 do playoff, com três jogos de "
            "decisão das colocações em 29/04) e a Fall League do Staywell Zoom (os Coors Light com outro nome; \"won both "
            "spring and fall season\"); da fase regular das duas a RSSSF só tem um jogo e o topo da tabela",
    "2002": "o Guam Shipyard (os Coors Light com outro nome; \"possibly reorganised\") ganhou a Spring e a Fall; a fase "
            "regular da Spring não tem nenhum placar na RSSSF (só a \"Presumable Final Ranking\" e o mata-mata); a "
            "Fall foi interrompida pela destruição do estádio pelo tufão Pongsona (dezembro de 2002), e a final foi em "
            "26/01/2003; a tabela da Fall é \"based on known/inferred results\" (sem os gols da 1ª rodada)",
    "2003": "o Guam Shipyard ganhou a Spring (com 12 clubes, mata-mata dos 8 primeiros) e a Fall (\"Premier Division "
            "2003/04\", de novembro de 2003 a janeiro de 2004, a primeira vez com duas divisões; \"apparently no "
            "playoffs\"); a página da RSSSF se chama \"Guam 2003/04\"; vale o rótulo da lista, 2003",
    "2004": "a seleção sub-18 (Guam U-18) ganhou a Spring (final 5-0 contra o IT&E Pumas) e a Fall (final 4-0 contra o "
            "Guam Shipyard, em 30/01/2005), como a RSSSF e a Wikipédia contam (decisão do Guilherme (1)); Crushers, "
            "Carpet Masters e GKTV não entraram na Fall (\"presumably relegated\": presumido, sem prova, por isso sem a "
            "marca de rebaixado; os Crushers voltaram na Spring de 2005); Blue Dragons e Big Blue subiram",
    "2005": "o Guam Shipyard ganhou a Spring (final 6-0 contra o Quality Distributors) e a Fall (4-3 na prorrogação "
            "contra os Crushers); na Spring a RSSSF tem só parte dos jogos (\"FSM Recycling played only 3 matches, all "
            "others were forfeits\"); na Fall a seleção sub-19 e a sub-16 jogaram \"hors concours\": os jogos com "
            "placar entram, fora da tabela (decisão do Guilherme (1))",
    "2006": "o Guam Shipyard ganhou a Spring (5 clubes, semifinais e final) e a Fall (12 clubes em turno único, sem "
            "playoff; a 2ª divisão foi extinta); na Fall a seleção sub-17 e a sub-15 jogaram como clubes",
    "2017/18": "17 clubes em turno único na fase regular e o playoff dos 8 primeiros (quartas, semifinais e final, em "
               "27/05/2018, no centro de treinamento da GFA, em Dededo); o NAPA Rovers é o campeão pelo playoff (lista da "
               "RSSSF e Wikipédia; decisão do Guilherme (4)); a Isla de Ladrones ganhou a fase regular (16 jogos, 16 "
               "vitórias) e caiu nas quartas (5-6 para o LOA Heat); o Guam Shipyard jogou como \"Shipyard Haya\" "
               "(\"Guam Shipyard and Haya United apparently merged\")",
    "2024": "a G-League, com 15 clubes (os da Men's Premier League e os da Amateur Soccer League de 2022/23): três fases "
            "de grupos (três grupos de 5 em cada, redistribuídos, \"carry over first phase records\"), depois o playoff "
            "do título entre os 4 primeiros (semifinais, 3º lugar e final, em 08/09/2024, em Dededo) e o do 5º ao 8º "
            "lugar entre os outros 11; os 8 primeiros formaram a Håya Division de 2025",
    "2025": "a Håya Division (o nome da 1ª divisão desde 2025; a 2ª é a Lagu Division, fora), com 9 clubes em turno e "
            "returno e o playoff dos 4 primeiros; a U16 National Academy (a seleção sub-16) desistiu depois da rodada 10 "
            "e todos os jogos dela foram anulados (\"withdrew after round 10; all results annulled\"): ficam fora, na "
            "observação, como em Hong Kong e Mianmar; o Rovers FC representou Guam no Marianas Club Championship de 2025",
}

VENCE = {"bt": 0, "w/o": 0, "lt": 1, "o/w": 1}


def _tipo_ko(fase: str) -> str:
    s = fase.lower()
    if s == "final geral":
        return "final_geral"
    if "semifinais do 5º" in s or ("5º ao 8º" in s and "semifinais" in s):
        return "sf58"
    if "finais (1º" in s:
        return "colocacao"
    if re.search(r"(^|: )final$", s):
        return "final"
    if "3º lugar" in s:
        return "3"
    if "5º lugar" in s:
        return "5"
    if "7º lugar" in s:
        return "7"
    if "semifinais" in s:
        return "sf"
    if "quartas" in s or "2ª rodada" in s:
        return "qf"
    return "baixo"   # repescagem, rodada preliminar, 1ª rodada do 5º ao 8º


def _resultado(j: dict, sem: bool = False) -> tuple[str, str] | None:
    """(vencedor, perdedor) do jogo com placar (os pênaltis desempatam) ou do sem placar com "bt", "lt", "w/o", "o/w"."""
    a, b = j["mandante"], j["visitante"]
    if sem:
        k = VENCE.get(j["tipo"])
        return None if k is None else ((a, b) if k == 0 else (b, a))
    if j["gm"] is None:
        return None
    if j["gm"] != j["gv"]:
        return (a, b) if j["gm"] > j["gv"] else (b, a)
    if j["pm"] is not None and j["pm"] != j["pv"]:
        return (a, b) if j["pm"] > j["pv"] else (b, a)
    return None


def _final_tab(d: dict) -> list[dict]:
    """A tabela final do trecho: a última "Final Table"; sem ela, a última das maiores (com números, se houver)."""
    finais = [t for t in d["tabelas"] if t[0]["titulo"].lower().startswith(("final table", "final standings",
                                                                            "table at abandonment"))]
    if finais:
        return finais[-1]
    com = [t for t in d["tabelas"] if any(x["v"] is not None for x in t)] or d["tabelas"]
    if not com:
        return []
    n = max(len(t) for t in com)
    return [t for t in com if len(t) == n][-1]


def _pub_linhas(tp: str, fase: str, grupo: str, t: list[dict], fid: str) -> list[dict]:
    return [{"fase": fase, "grupo": grupo, "posicao": x["pos"], "nome_fonte": x["nome"], "clube": x["clube"],
             "jogos": x["jogos"], "vitorias": x["v"], "empates": x["e"], "derrotas": x["d"], "gols_pro": x["gp"],
             "gols_contra": x["gc"], "pontos": x["pontos"],
             "fonte": f"RSSSF ({fid}: {x['titulo'] or 'tabela'}" + (f", {grupo}" if grupo else "") + ")"}
            for x in t]


def _numeros(x: dict) -> dict:
    return {"jogos": x["jogos"], "vitorias": x["v"], "empates": x["e"], "derrotas": x["d"], "gols_pro": x["gp"],
            "gols_contra": x["gc"]}


def _conferir(r: dict, nome: str, tab: list[dict], js: list[dict], I, fora: set) -> bool:
    """A tabela da RSSSF contra a calculada dos jogos; True quando dá para conferir (a tabela completa e os jogos todos)."""
    tab = [x for x in tab if not x["fora"]]
    if not tab or any(x["v"] is None or x["gp"] is None for x in tab):
        return False
    esp = sum(x["jogos"] for x in tab) // 2
    js = [j for j in js if j["mandante"] not in fora and j["visitante"] not in fora]
    if len(js) != esp:
        r["obs"].append(f"{nome}: {len(js)} dos {esp} jogos da tabela na RSSSF")
        return False
    calc = I.tabela(js, 3, fase=None)
    for x in tab:
        cc = calc.get(x["clube"], {})
        if any(cc.get(k) != v for k, v in _numeros(x).items()):
            r["difs"].append(f"tabela, {nome}, {x['clube']}: RSSSF {_numeros(x)}, jogos { {k: cc.get(k) for k in _numeros(x)} }")
    return True


def edicao(of: dict, I) -> dict:
    tp = of["temporada"]
    r = {"of": of, "tp": tp, "jogos": [], "clf": [], "pub": [], "fases": [], "difs": [], "obs": [], "conf": {},
         "fonte_jogos": "RSSSF", "fonte_tabela": "RSSSF", "pv": 3, "esperados": None, "formato": "", "n": 0,
         "ordem_fase": {}, "nomes": [], "nomes_ogol": []}
    if tp in TEXTO:
        r["obs"].append(TEXTO[tp])
    if tp in I.TABELA_RSSSF:
        r["obs"].append(I.TABELA_RSSSF[tp])
    fid = L.ARQUIVO[tp][:-5]
    fases_d = []
    for f, linhas in L.trechos(tp):
        d = F.rsssf_fase(tp, f, linhas)
        r["nomes"] += I.nomes(d) + [(x["nome_m"], x["mandante"]) for x in []]
        fases_d.append((f, d))
    esperados, conferidas, completa = 0, 0, True
    fora_hc: set = set()
    for k, (f, d) in enumerate(fases_d):
        r["ordem_fase"][f["fase"]] = k
        I.corrigir(r, d["jogos"])
        I.notas_sem_placar(r, [x for x in d["sem_placar"] if _codigo_sem_placar(x) is None], f["fase"])
        for x in d["anulados"]:
            r["obs"].append(f"{f['fase']}: anulado, fora dos jogos: {x['mandante']} {x['gm']}-{x['gv']} {x['visitante']}"
                            + (f" ({x['data']})" if x["data"] else "") + f" [RSSSF: \"{x['obs_fonte'].strip('[] ')}\"]")
        hc = {x["clube"] for t in d["tabelas"] for x in t if x["fora"] and "hors concours" in x["obs"]}
        fora_hc |= hc
        if f["tipo"] == "grupos":
            grupos = defaultdict(list)
            for t in d["tabelas"]:
                if t[0]["grupo"]:
                    grupos[t[0]["grupo"]] = t
            geral = [t for t in d["tabelas"] if not t[0]["grupo"]]
            d["grupos"], d["geral"] = dict(grupos), (geral[-1] if geral else [])
            grupo_de = {x["clube"]: g for g, t in grupos.items() for x in t}
            for j in d["jogos"]:
                gs = {grupo_de.get(j["mandante"]), grupo_de.get(j["visitante"])}
                if len(gs) != 1 or None in gs:
                    r["difs"].append(f"{f['fase']}: jogo sem grupo {j['mandante']} x {j['visitante']} ({j['data']})")
                j["grupo"] = gs.pop() if len(gs) == 1 else ""
            for g, t in grupos.items():
                r["pub"] += _pub_linhas(tp, f["fase"], g, t, fid)
                esperados += sum(x["jogos"] for x in t) // 2
                js = [j for j in d["jogos"] if j["grupo"] == g]
                conferidas += _conferir(r, f"{f['fase']}, {g}", t, js, I, set())
            if d["geral"]:
                r["pub"] += _pub_linhas(tp, f["fase"], "Tabela geral", d["geral"], fid)
        elif f["tipo"] == "liga":
            t = _final_tab(d)
            d["final"] = t
            r["pub"] += _pub_linhas(tp, f["fase"], "", t, fid)
            if t and all(x["jogos"] is not None for x in t if not x["fora"]):
                esperados += sum(x["jogos"] for x in t if not x["fora"]) // 2
            else:
                completa = False
            ok = _conferir(r, f["fase"], t, d["jogos"], I, hc)
            conferidas += ok
            if not ok and t and any(x["v"] is not None for x in t) and tp <= "2006":
                completa = False
            for j in d["jogos"]:
                if j["mandante"] in hc or j["visitante"] in hc:
                    j["obs"].append("jogo contra seleção de base \"hors concours\": fora da tabela (RSSSF)")
        else:
            esperados += len(d["jogos"])
            for t in d["tabelas"]:   # 2001: "Final Ranking" da Spring
                r["pub"] += _pub_linhas(tp, f["fase"], "", t, fid)
        for j in d["jogos"]:
            j["fase"] = f["fase"]
            if j["autores"]:
                j["gols"], j["gols_texto"] = I.autores(j)
                if j["gols_texto"] and not j["gols"] and not re.search(r"\d", j["autores"]):
                    pass
                if j["gols_texto"] and not j["gols"] and re.search(r"(?i)record|scored", j["autores"]):
                    j["obs"].append(f"RSSSF: \"{j['gols_texto']}\"")
                    j["gols_texto"] = ""
        r["jogos"] += d["jogos"]
    # 2024: a tabela geral depois da 3ª fase contra os jogos das três fases de grupos
    if tp == "2024":
        geral = fases_d[2][1]["geral"]
        js = [j for f, d in fases_d if f["tipo"] == "grupos" for j in d["jogos"]]
        conferidas += _conferir(r, "tabela geral das três fases de grupos", geral, js, I, set())
    r["esperados"] = esperados if completa else None
    r["tabelas_conferidas"] = conferidas
    # Wikipédia: a tabela de cada fase de liga com a do artigo, pelos clubes
    wts = F.wiki.tabelas(tp)
    ok_w = 0
    for f, d in fases_d:
        t = [x for x in d.get("final", []) if not x["fora"]]
        if not t:
            continue
        w = next((w for w in wts if {x["clube"] for x in w} == {x["clube"] for x in t}), None)
        if not w:
            continue
        wd = {x["clube"]: x for x in w}
        for x in t:
            a = (x["jogos"], x["v"], x["e"], x["d"], x["gp"], x["gc"])
            b = (wd[x["clube"]]["jogos"], wd[x["clube"]]["v"], wd[x["clube"]]["e"], wd[x["clube"]]["d"],
                 wd[x["clube"]]["gp"], wd[x["clube"]]["gc"])
            if a == b:
                ok_w += 1
            else:
                r["difs"].append(f"tabela RSSSF x Wikipédia, {f['fase']}, {x['clube']}: {a} x {b}")
    if ok_w:
        r["conf"]["Wikipédia"] = ok_w
    # ogol (2017/18, 2024, 2025)
    datas = sorted(j["data"] for j in r["jogos"] if j["data"])
    clubes = {c for j in r["jogos"] for c in (j["mandante"], j["visitante"])}
    og = F.ogol(tp, clubes, (datas[0], datas[-1]) if datas and tp >= "2017" else None)
    if og:
        I.conferir_ogol(r, r["jogos"], og)
        r["nomes_ogol"] = [(x[k], x[c]) for x in og for k, c in (("nome_m", "mandante"), ("nome_v", "visitante"))]
    r["clf"] = classificacao(tp, of, fases_d, r, fora_hc, I)
    r["n"] = len(r["clf"])
    if tp in ("2000", "2017/18", "2024", "2025"):
        r["vice"] = r["clf"][1]["clube"]
    else:
        r["vice"] = ""
        r["obs"].append("sem o vice do ano: o mesmo clube ganhou a Spring e a Fall (não houve a final geral)")
    # a ordem das fases no pacote é a das datas (2024: a página dá o playoff do 5º ao 8º lugar inteiro antes do playoff
    # do título, que foi jogado no meio dele); a fase sem data fica depois da anterior
    chave_fase, ult = {}, ""
    for f, d in fases_d:
        ds = [j["data"] for j in d["jogos"] if j["data"]]
        ult = min(ds) if ds else ult
        chave_fase[f["fase"]] = ult
    fases_d = sorted(fases_d, key=lambda fd: chave_fase[fd[0]["fase"]])
    r["ordem_fase"] = {f["fase"]: k for k, (f, _) in enumerate(fases_d)}
    novas = jogos_sem_placar(tp, fases_d, r, fora_hc)
    vistas = []
    for f, d in fases_d:
        if not d["jogos"] and f["fase"] not in novas:
            continue
        if f["tipo"] == "grupos":
            vistas.append((f["fase"], "grupos", "pontos_corridos", len(d["grupos"])))
        elif f["tipo"] == "liga":
            vistas.append((f["fase"], "liga", "pontos_corridos", ""))
        else:
            vistas.append((f["fase"], "mata_mata", "jogo_unico", ""))
    r["fases"] = vistas
    sem_jogos = [f["fase"] for f, d in fases_d if not d["jogos"] and f["fase"] not in novas]
    if sem_jogos:
        r["obs"].append("fases sem nenhum jogo com placar na RSSSF (fora de fases.csv; os resultados sem placar na "
                        "observação): " + ", ".join(sem_jogos))
    so_sem = [f["fase"] for f, d in fases_d if not d["jogos"] and f["fase"] in novas]
    if so_sem:
        r["obs"].append("fases só com jogos sem placar (\"bt\", \"lt\", \"drw\", W.O.): " + ", ".join(so_sem))
    r["formato"] = formato(tp, fases_d)
    return r


# código comum (a), 02/01/2027: o resultado sem placar da RSSSF entra como jogo, com os gols vazios e o código: "bt"/"lt"
# (só o vencedor) -> vit_m/vit_v; "drw" -> emp; o W.O. de verdade (quem não compareceu: "w/o"/"o/w", o "bt"/"lt" com
# "[by forfeit]", "[by default]", "[forfeit X]", o "awd" com "[X dns]" ou "[forfeit X]") -> wo_m/wo_v. Ficam fora (na
# observação, como antes): "-", "n/p", "ppd", "abd" e os duvidosos "lt (or drw)"/"drw (or lt)". Os jogos novos vão no fim
# da temporada (_fim): os ids de antes não mudam.
_FORFEIT = re.compile(r"(?i)\b(forfeit|by default|dns|could field only|could not field)\b")


def _codigo_sem_placar(x: dict) -> tuple[str, str] | None:
    """(resultado_especial, a nota) do jogo sem placar, ou None quando ele fica fora."""
    tipo, o = x["tipo"], (x.get("obs") or "").strip("[] ")
    m, v = x["mandante"], x["visitante"]
    if tipo in ("bt", "lt", "w/o", "o/w"):
        ganha_m = tipo in ("bt", "w/o")
        venc = m if ganha_m else v
        if tipo in ("w/o", "o/w") or _FORFEIT.search(o):
            return ("wo_m" if ganha_m else "wo_v"), f"W.O.: vitória do {venc} (RSSSF: \"{tipo}\"" + (f", \"{o}\")" if o else ")")
        return ("vit_m" if ganha_m else "vit_v"), (f"vitória do {venc} sem placar conhecido (a RSSSF diz só \"{tipo}\")"
                                                  + (f"; RSSSF: \"{o}\"" if o else ""))
    if tipo == "drw":
        return "emp", "empate sem placar conhecido (a RSSSF diz só \"drw\")" + (f"; RSSSF: \"{o}\"" if o else "")
    if tipo == "awd":
        d = re.search(r"(?i)(?:forfeit\s+(.+)|(.+?)\s+dns)$", o)
        perdeu = (d.group(1) or d.group(2)).strip() if d else ""
        if perdeu and (perdeu.lower() in m.lower() or perdeu.lower() in v.lower()):
            ganha_m = perdeu.lower() in v.lower()
            return ("wo_m" if ganha_m else "wo_v"), f"W.O.: vitória do {m if ganha_m else v} (RSSSF: \"awd\", \"{o}\")"
    return None


def jogos_sem_placar(tp: str, fases_d: list, r: dict, fora_hc: set) -> set:
    """Os jogos novos do código comum (a), no fim da temporada; devolve as fases que ganharam jogo."""
    fid = L.ARQUIVO[tp][:-5]
    fases = set()
    for f, d in fases_d:
        for x in d["sem_placar"]:
            c = _codigo_sem_placar(x)
            if not c:
                continue
            esp, nota = c
            j = F._novo(x["mandante"], x["visitante"], None, None, x["data"], "RSSSF", fid, fase=f["fase"],
                        rodada=x.get("rodada") if f["tipo"] != "mata_mata" else None, esp=esp, _fim=1,
                        grupo=x.get("grupo") or "" if f["tipo"] == "grupos" else "")
            j["obs"].append(nota)
            pen = F.PEN.search(x.get("obs") or "")
            if pen and esp == "emp":
                j["pm"], j["pv"] = int(pen.group(1)), int(pen.group(2))
                j["prorrogacao"] = bool(re.search(r"(?i)\baet\b", x.get("obs") or ""))
            if x["data"] is None and f["tipo"] != "mata_mata":
                j["obs"].append("sem a data (a RSSSF não dá a data do jogo)")
            if j["mandante"] in fora_hc or j["visitante"] in fora_hc:
                j["obs"].append("jogo contra seleção de base \"hors concours\": fora da tabela (RSSSF)")
            x["_entrou"] = True
            r["jogos"].append(j)
            fases.add(f["fase"])
    return fases


def formato(tp: str, fases_d: list) -> str:
    partes = defaultdict(list)
    ordem = []
    for f, d in fases_d:
        tor = f.get("torneio") or ""
        if tor not in ordem:
            ordem.append(tor)
        nome = f["fase"].split(": ", 1)[-1] if tor and tor != "Final geral" else f["fase"]
        if f["tipo"] == "liga":
            t = [x for x in d.get("final", []) if not x["fora"]]
            n = len({x["clube"] for x in t} | {c for j in d["jogos"] for c in (j["mandante"], j["visitante"])})
            nome += f" ({n} clubes)" if n else ""
        if f["tipo"] == "grupos":
            nome += f" ({len(d['grupos'])} grupos)"
        partes[tor].append(nome.lower() if tor else nome[0].lower() + nome[1:])
    s = []
    for tor in ordem:
        if tor and tor != "Final geral":
            s.append(f"{tor}: " + ", ".join(partes[tor]))
        elif tor == "Final geral":
            s.append("final geral")
        else:
            s.append(", ".join(partes[tor]))
    return "; ".join(s)


def classificacao(tp: str, of: dict, fases_d: list, r: dict, fora_hc: set, I) -> list[dict]:
    camp = of["campeao"]
    torneios = []
    for f, _ in fases_d:
        t = f.get("torneio") or ""
        if t not in torneios:
            torneios.append(t)
    ordem: list[str] = []
    nota: dict[str, str] = {}
    na_fall_todos = {c for f, d in fases_d if f.get("torneio") == "Fall League" for t in d["tabelas"] for x in t
                     for c in [x["clube"]]} | {c for f, d in fases_d if f.get("torneio") == "Fall League"
                                                for j in d["jogos"] for c in (j["mandante"], j["visitante"])}
    linha: dict[str, dict] = {}

    def por(f_tor: str) -> list[tuple[dict, dict]]:
        return [(f, d) for f, d in fases_d if (f.get("torneio") or "") == f_tor]

    def pos_tabela(tor: str) -> dict[str, int]:
        """A posição de cada clube na tabela da fase regular do torneio (a tabela geral em 2024)."""
        p = {}
        for f, d in reversed(por(tor)):   # a tabela da última fase vale (2024: a geral depois da 3ª fase de grupos)
            t = d.get("final") or d.get("geral") or []
            for i, x in enumerate(t, 1):
                p.setdefault(x["clube"], x["pos"] or i)
        return p

    def pre(tor: str) -> str:
        return f"{tor}: " if tor and tor != "Final geral" else ""

    def add(c: str, txt: str) -> None:
        if c not in ordem and c is not None:
            ordem.append(c)
            # "só a Spring League" vale para quem não jogou a Fall (a sub-16 de 2005 jogou a Fall "hors concours")
            nota[c] = txt.replace("só a Spring League; ", "") if c in na_fall_todos else txt

    for tor in reversed(torneios):
        fs = por(tor)
        if tor == "Final geral":
            for f, d in fs:
                for j in d["jogos"]:
                    res = _resultado(j)
                    if res:
                        add(res[0], "campeão do ano (final geral)")
                        add(res[1], "vice do ano (perdeu a final geral)")
            continue
        pt = pos_tabela(tor)
        so_spring = bool(ordem) and tor == "Spring League"
        p0 = pre(tor)
        # a "Final Ranking" da RSSSF (2001, Spring): a ordem dela
        for f, d in fs:
            if _tipo_ko(f["fase"]) == "colocacao" and d["tabelas"]:
                for x in d["tabelas"][-1]:
                    add(x["clube"], ("só a Spring League; " if so_spring else "") + f"{p0}{x['pos']}º (\"Final Ranking\")")
        res_de = defaultdict(list)
        for f, d in fs:
            if f["tipo"] != "mata_mata":
                continue
            tk = _tipo_ko(f["fase"])
            for j in d["jogos"]:
                res = _resultado(j)
                if res:
                    res_de[tk].append(res)
            for x in d["sem_placar"]:
                res = _resultado(x, sem=True)
                if res:
                    res_de[tk].append(res)
        nomes = {"final": ("campeão", "vice"), "3": ("3º lugar", "4º lugar"), "5": ("5º lugar", "6º lugar"),
                 "7": ("7º lugar", "8º lugar")}
        sp = "só a Spring League; " if so_spring else ""
        for tk in ("final", "3", "sf", "5", "7", "sf58", "qf", "baixo"):
            if tk in nomes:
                for w, l in res_de[tk]:
                    add(w, f"{sp}{p0}{nomes[tk][0]}")
                    add(l, f"{sp}{p0}{nomes[tk][1]}")
            else:
                txt = {"sf": "semifinalista", "sf58": "semifinal do 5º ao 8º lugar", "qf": "quartas de final",
                       "baixo": "eliminado no playoff"}[tk]
                if tk == "qf" and tp == "2024":
                    txt = "2ª rodada do playoff do 5º ao 8º lugar"
                if tk == "baixo" and tp == "2024":
                    txt = "1ª rodada do playoff do 5º ao 8º lugar"
                for l in sorted((l for _, l in res_de[tk]), key=lambda c: pt.get(c, 99)):
                    add(l, f"{sp}{p0}{txt}")
        for f, d in reversed(fs):
            if f["tipo"] == "mata_mata":
                continue
            t = d.get("final") or d.get("geral") or []
            for i, x in enumerate(t, 1):
                if x["fora"]:
                    continue
                txt = f"{f['fase']}, {x['pos']}º" if x["pos"] else f"{f['fase']} (sem a posição na tabela da RSSSF)"
                add(x["clube"], sp + txt[0].lower() + txt[1:] if not tor else sp + txt)
            for j in d["jogos"]:
                for c in (j["mandante"], j["visitante"]):
                    if c in fora_hc:
                        continue
                    add(c, f"{sp}{f['fase']} (fora da tabela final da RSSSF)")
        for f, d in fs:
            for j in d["jogos"]:
                for c in (j["mandante"], j["visitante"]):
                    if c not in fora_hc:
                        add(c, f"{sp}{f['fase']}")
    for c in sorted(fora_hc):
        add(c, "Fall League: \"hors concours\", fora da tabela (RSSSF)")
    if camp and ordem[0] != camp:
        r["difs"].append(f"o campeão da lista ({camp}) não é o 1º da classificação ({ordem[0]})")
    # os números: os da tabela da fase regular (2017/18, 2025) ou da tabela geral (2024); de 2000 a 2006, nenhum
    num = {}
    if tp >= "2017":
        for f, d in fases_d:
            t = d.get("geral") or d.get("final") or []
            for x in t:
                if not x["fora"] and x["v"] is not None:
                    num[x["clube"]] = x
    clf = []
    for i, c in enumerate(ordem, 1):
        x = num.get(c)
        ajuste = ""
        if x and x["pontos"] != 3 * x["v"] + x["e"]:
            ajuste = x["pontos"] - (3 * x["v"] + x["e"])
            r["obs"].append(f"{c}: {ajuste:+d} ponto(s) na tabela da RSSSF")
        clf.append({"posicao": i, "clube": c, "jogos": x["jogos"] if x else None, "vitorias": x["v"] if x else None,
                    "empates": x["e"] if x else None, "derrotas": x["d"] if x else None, "gols_pro": x["gp"] if x else None,
                    "gols_contra": x["gc"] if x else None, "pontos": x["pontos"] if x else None, "ajuste_pontos": ajuste,
                    "situacao": "campeao" if c == camp else "rebaixado" if c in I.REBAIXADOS.get(tp, {}) else "",
                    "fonte": "RSSSF (o mata-mata e depois a tabela" + (" da fase regular, com os números dela)" if x else
                                                                        "; sem os números)"),
                    "observacao": "; ".join(x for x in (nota[c], I.REBAIXADOS.get(tp, {}).get(c, "")) if x)})
    txt = ("o vencedor e o vice da final geral, depois " if "Final geral" in torneios else "") + \
        ("a Fall League (o mata-mata, depois a tabela), depois os clubes que só jogaram a Spring League"
         if "Spring League" in torneios or "Fall League" in torneios else
         "o mata-mata (final, 3º lugar, semifinais, quartas) e depois a tabela da fase regular")
    r["obs"].append(f"classificação: {txt}" + ("; sem os números (as tabelas da RSSSF, parciais, estão em "
                                                "tabelas_publicadas)" if tp <= "2006" else
                                                "; os números são os da fase regular" if tp != "2024" else
                                                "; os números são os da tabela geral das três fases de grupos"))
    return clf
