"""FFAS President's Cup (asa-copa): a copa em mata-mata da federação da Samoa Americana, criada em 2010 ("American Samoa's
premier knockout tournament", Wikipédia); houve em 2010, 2012, 2013 e 2014 (não em 2011; nenhuma depois de 2014). Grava o
pacote em data/coleta/asa-copa/pacote/ e o relatório em docs/coleta/asa-copa.md.

Escopo aprovado pelo Guilherme em 22/12/2026, depois de pesquisa a fundo: as 4 edições; 2010 completa (RSSSF); 2012 e 2013
só a final (RSSSF); 2014 só a final, pelo site da federação (ffas.as, archives-557: Utulei Youth 2-1 Lion Heart no Pago
Park; o dia fica vazio, porque a FFAS diz "sábado, 28/11" e o sábado foi 29/11). Fora: o "Shield" / "National Cup" (troféu
de desafio dentro da liga, na asa-1), as Samoa Cups de 2002 e 2004 (convites com clubes das duas Samoas) e a President's
Cup feminina (7 contra 7). Clubes: os da asa-1 (coleta/asa-1/clubes_asa.py; "Lion Heart A" = Lion Heart).

Fontes: RSSSF (amsamoacuphist; amsamoa2010, 2012, 2013), FFAS (2014) e Wikipédia ("FFAS President's Cup": as finais batem).
Classificação calculada só em 2010 (fase alcançada; depois pontos, 3 por vitória, saldo e gols pró).

Uso: python coleta/asa-copa/importar.py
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
sys.path.append(str(AQUI.parent / "comum-oceania"))   # rsssf_oce.classificacao_minima
import rsssf_oce  # noqa: E402
RAIZ = AQUI.parent.parent
_spec = importlib.util.spec_from_file_location("clubes_asa", AQUI.parent / "asa-1" / "clubes_asa.py")
clubes_asa = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(clubes_asa)

SLUG = "asa-copa"
PASTA = RAIZ / "data" / "coleta" / SLUG
PACOTE = PASTA / "pacote"
RSSSF = PASTA / "rsssf"
LIGA = RAIZ / "data" / "coleta" / "asa-1" / "rsssf"
RELATORIO = RAIZ / "docs" / "coleta" / f"{SLUG}.md"
MESES = {m: k for k, m in enumerate("Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split(), 1)}
R1, QF, SF, FI = "1ª fase", "Quartas de final", "Semifinal", "Final"
TITULOS = [(r"^Round 1\b", R1), (r"^Quarterfinals", QF), (r"^Semifinals", SF), (r"^Final\b", FI)]
# ano -> (página, (linha inicial, linha final))
EDICOES = {2010: ("amsamoa2010", (199, 220)), 2012: ("amsamoa2012", (133, 135)), 2013: ("amsamoa2013", (103, 104)),
           2014: (None, None)}
FINAL_2014 = {"m": "Utulei Youth", "v": "Lion Heart", "gm": 2, "gv": 1, "estadio": "Pago Park", "cidade": "Pago Pago",
              "gols_texto": "Utulei Youth: Samuelu e um gol contra; Lion Heart: Kome",
              "data": "2014-11-29",
              "obs": "final pelo site da federação (ffas.as, archives-557); a FFAS escreve \"sábado, 28/11\", mas as legendas das "
                     "fotos (Samoa News, 05/12/2014) e o calendário dão sábado, 29/11 (ASAC-001); o Lion Heart foi direto à "
                     "final pelo sorteio (o melhor dos 3 grupos)"}
# ASAC-002: a final de 2013 pelo Samoa News (17/12/2013, FFAS Media): placar e data iguais aos da RSSSF
FINAL_2013 = {"estadio": "Pago Park", "cidade": "Pago Pago", "gols_texto": "Gun Kang 3 (pên.)",
              "obs": "estádio e autores pelo Samoa News (17/12/2013): o Gun Kang fez os 3 gols do SKBC, de pênalti"}
OBS = {
    2010: "mata-mata com 15 clubes (1ª fase, quartas, semifinais e final, no Kananafou)",
    2012: "a RSSSF tem só a final; houve uma fase de grupos antes (Samoa News), sem os resultados",
    2013: "a RSSSF tem só a final",
    2014: "3 grupos de 4 (1ª e 2ª divisões juntas, com a seleção sub-17 como convidada, sem valer), sorteio e final; só a "
          "final, pelo site da federação",
}


def texto(arq: Path) -> list[str]:
    t = re.sub(r"<[^>]+>", "", arq.read_bytes().decode("latin-1"))
    for a, b in (("&amp;", "&"), ("&nbsp;", " "), ("&quot;", '"')):
        t = t.replace(a, b)
    return [l.expandtabs(8).rstrip() for l in t.replace("\r", "").split("\n")]


def clube(nome: str, ano: int) -> str:
    n = "Lion Heart" if nome.strip() == "Lion Heart A" else nome.strip()
    c = clubes_asa.clube(n, ano)
    assert c, (ano, nome)
    return c


_JOGO = re.compile(r"^(?P<a>[A-Z][^\[\]]*?\S)\s+(?P<r>\d{1,2}\s*-\s*\d{1,2}|awd|bye)(?:\s+(?P<b>[A-Z][^\[\]]*?))?"
                   r"(?:\s*(?P<n>\[.*))?\s*$")
_DATA = re.compile(r"\[(" + "|".join(MESES) + r") (\d{1,2})(?=[\],])(?:,\s*([^\]]*))?\]")


def ler(ano: int) -> list[dict]:
    pagina, (ini, fim) = EDICOES[ano]
    ls = texto(RSSSF / f"{pagina}.html")
    jogos, fase, data, est = [], "", None, ""
    for n in range(ini, fim + 1):
        s = ls[n - 1].strip()
        if not s:
            continue
        nt = next((f for rx, f in TITULOS if re.match(rx, s)), None)
        if nt:
            fase = nt
        if (md := _DATA.search(s)):
            data, est = f"{ano:04d}-{MESES[md[1]]:02d}-{int(md[2]):02d}", (md[3] or "").strip()
        if nt:
            continue
        if s.startswith("[") and jogos:
            jogos[-1]["gols_texto"] = s.strip("[] ")
            continue
        mj = _JOGO.match(s)
        if not mj or mj["r"] == "bye" or not mj["b"]:
            continue
        g = re.match(r"(\d+)\s*-\s*(\d+)", mj["r"])
        nota = mj["n"] or ""
        j = {"fase": fase, "data": data, "estadio": est, "cidade": "", "nome_m": mj["a"].strip(), "nome_v": mj["b"].strip(),
             "m": clube(mj["a"], ano), "v": clube(mj["b"], ano), "gm": int(g[1]) if g else None, "gv": int(g[2]) if g else None,
             "pm": None, "pv": None, "esp": "", "gols_texto": "", "obs": [], "linha": n, "pagina": pagina}
        if (mp := re.search(r"(\d+)-(\d+) pen", nota)):
            j["pm"], j["pv"] = int(mp[1]), int(mp[2])
        if "aet" in nota:
            j["obs"].append("depois da prorrogação")
        if mj["r"] == "awd" and (ma := re.search(r"awarded (\d+)-(\d+), forfeit (.*?)\]", nota)):
            j["esp"], j["gm"], j["gv"] = "awd", int(ma[1]), int(ma[2])
            j["obs"].append(f"W.O.: o {j['m'] if ma[3].startswith('Pago') else ma[3]} não compareceu; placar dado {ma[1]}-{ma[2]}")
        jogos.append(j)
    return jogos


def venc(j: dict) -> str:
    if j["gm"] != j["gv"]:
        return j["m"] if j["gm"] > j["gv"] else j["v"]
    return j["m"] if j["pm"] > j["pv"] else j["v"]


def _csv(arq: str, cab: list[str], linhas: list[list]) -> None:
    with open(PACOTE / arq, "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(cab)
        w.writerows(linhas)


def main() -> None:
    sys.stdout.reconfigure(encoding="utf-8")
    PACOTE.mkdir(parents=True, exist_ok=True)
    RSSSF.mkdir(parents=True, exist_ok=True)
    for p in ["amsamoacuphist"] + [e[0] for e in EDICOES.values() if e[0]]:
        if not (RSSSF / f"{p}.html").exists():
            shutil.copy2(LIGA / f"{p}.html", RSSSF / f"{p}.html")
    ed_l, fa_l, pa_l, cl_l, co_l, resumo = [], [], [], [], [], []
    nomes: dict[str, dict[str, list[int]]] = defaultdict(lambda: defaultdict(list))
    for ano, (pagina, _) in EDICOES.items():
        if pagina:
            jogos, fonte = ler(ano), "RSSSF"
        else:
            f = FINAL_2014
            jogos = [{"fase": FI, "data": f.get("data"), "estadio": f["estadio"], "cidade": f["cidade"], "nome_m": f["m"],
                      "nome_v": f["v"], "m": clube(f["m"], ano), "v": clube(f["v"], ano), "gm": f["gm"], "gv": f["gv"],
                      "pm": None, "pv": None, "esp": "", "gols_texto": f["gols_texto"], "obs": [f["obs"]], "linha": 0,
                      "pagina": "ffas-archives-557"}]
            fonte = "FFAS (ffas.as)"
        if ano == 2013:
            jogos[-1].update({k: v for k, v in FINAL_2013.items() if k != "obs"})
            jogos[-1]["obs"].append(FINAL_2013["obs"])
        fin = jogos[-1]
        camp = venc(fin)
        vice = fin["v"] if camp == fin["m"] else fin["m"]
        ordem = list(dict.fromkeys(j["fase"] for j in jogos))
        gols = 0
        for n, j in enumerate(jogos, 1):
            nomes[j["m"]][f"{'rsssf' if pagina else 'ffas'}:{j['nome_m']}"].append(ano)
            nomes[j["v"]][f"{'rsssf' if pagina else 'ffas'}:{j['nome_v']}"].append(ano)
            gols += j["gm"] + j["gv"]
            ref = f"rsssf:{j['pagina']}:{j['linha']}" if pagina else "ffas.as/archives-557"
            pa_l.append([f"{ano}-{n:04d}", ano, j["fase"], "", "", j["data"] or "", "", j["m"], j["v"], j["gm"], j["gv"],
                         "" if j["pm"] is None else j["pm"], "" if j["pv"] is None else j["pv"], j["esp"], j["estadio"],
                         j["cidade"], "", fonte, ref, j["gols_texto"], "; ".join(j["obs"])])
        for k, fz in enumerate(ordem, 1):
            fa_l.append([ano, k, fz, "mata_mata", "", "jogo_unico", "jogo único; empate: prorrogação e pênaltis"])
        s: dict[str, dict] = defaultdict(lambda: {"j": 0, "v": 0, "e": 0, "d": 0, "gp": 0, "gc": 0, "fase": 0})
        for j in jogos:
            w = venc(j)
            for c, a, b in ((j["m"], j["gm"], j["gv"]), (j["v"], j["gv"], j["gm"])):
                x = s[c]
                x["fase"] = max(x["fase"], ordem.index(j["fase"]))
                x["j"] += 1
                x["e" if a == b else "v" if c == w else "d"] += 1
                x["gp"] += a
                x["gc"] += b
        if len(ordem) > 1:
            for k, c in enumerate(sorted(s, key=lambda c: (c != camp, c != vice, -s[c]["fase"], -(3 * s[c]["v"] + s[c]["e"]),
                                                           -(s[c]["gp"] - s[c]["gc"]), -s[c]["gp"], c)), 1):
                x = s[c]
                cl_l.append([ano, k, c, x["j"], x["v"], x["e"], x["d"], x["gp"], x["gc"], 3 * x["v"] + x["e"], "",
                             "campeao" if c == camp else "vice" if c == vice else "",
                             "calculada (fase alcançada, pontos, saldo, gols pró)", f"alcançou: {ordem[x['fase']].lower()}"])
        formato = "só a final" if ordem == [FI] else f"mata-mata, a partir de: {ordem[0].lower()}"
        ed_l.append([ano, ano, ano, f"FFAS President's Cup {ano}", len(s) if len(ordem) > 1 else "", "", formato, camp, vice,
                     "", "RSSSF + Wikipédia" if pagina else "FFAS + Wikipédia", OBS[ano], ""])
        co_l.append([ano, len(jogos), "", 0, 0, gols, 0, ""])
        resumo.append((ano, len(jogos), gols, camp, vice, formato))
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
        cidade, regiao = clubes_asa.CLUBES.get(c, ("", ""))
        nf = "|".join(f"{k}:{min(a)}" + (f"-{max(a)}" if max(a) != min(a) else "") for k, a in sorted(nomes[c].items()))
        clubes_l.append([c, regiao, cidade, "ASA", nf])
    _csv("clubes.csv", ["clube", "regiao", "cidade", "pais", "nomes_fonte"], clubes_l)
    # edições só com o campeão ou só com a final: a regra única das copas (revisão de 23/12)
    print("classificação mínima:", rsssf_oce.classificacao_minima(PACOTE), "linhas acrescentadas")
    comp = {"slug": SLUG, "nome": "FFAS President's Cup", "nome_curto": "President's Cup", "tipo": "copa", "nivel": None,
            "pais": "ASA", "pais_nome": "Samoa Americana", "regiao": None, "confederacao": "OFC",
            "rotulo_painel": "President's Cup (Samoa Americana)", "menu_painel": "Samoa Americana · President's Cup",
            "do_painel": "da President's Cup", "o_painel": "a President's Cup",
            "observacao": "A copa em mata-mata da federação da Samoa Americana (FFAS): 2010, 2012, 2013 e 2014. A de 2010 "
                          "completa; das outras, só a final."}
    (PACOTE / "competicao.json").write_text(json.dumps(comp, ensure_ascii=False, indent=1), encoding="utf-8")
    out = ["# Coleta: FFAS President's Cup (`asa-copa`)", "",
           "Gerado por `python coleta/asa-copa/importar.py`. Pacote em `data/coleta/asa-copa/pacote/`.", "", "## Resumo", "",
           f"- {len(resumo)} edições (2010, 2012, 2013, 2014), {sum(r[1] for r in resumo)} jogos, {sum(r[2] for r in resumo)} "
           f"gols, {len(clubes_l)} clubes (os da asa-1).",
           "- Escopo aprovado pelo Guilherme em 22/12/2026 (docstring de `coleta/asa-copa/importar.py`).", "",
           "## Fontes", "", "- **RSSSF** (`data/coleta/asa-copa/rsssf/`, copiadas da asa-1): amsamoacuphist, amsamoa2010, 2012, "
           "2013.", "- **FFAS** (ffas.as): a final de 2014 (archives-557), o formato de 2014 (archives-707, archives-469).",
           "- **Wikipédia** (\"FFAS President's Cup\"): as quatro finais batem com a RSSSF.", "",
           "## Edição a edição", "", "| Ano | Jogos | Gols | Campeão | Vice | Formato |", "|---|---|---|---|---|---|"]
    out += [f"| {a} | {n} | {g} | {c} | {v} | {fm} |" for a, n, g, c, v, fm in resumo]
    out += ["", "## Decisões", "", *[f"- {a}: {t}." for a, t in OBS.items()],
            "- 2014: a RSSSF lista a final na lista de campeões, mas a página do ano não tem a copa (o \"Utulei Youth 2-1 Lion "
            "Heart\" da página é um \"Cup Match\" da liga, o troféu de desafio); o jogo vem da FFAS.", "",
            "## O que não deu para coletar", "", "- Os grupos e as semifinais de 2012, 2013 e 2014; a data da final de 2014; "
            "autores dos gols (só 2012 e 2014), cartões e público.", ""]
    RELATORIO.write_text("\n".join(out), encoding="utf-8")
    for r in resumo:
        print(r)


if __name__ == "__main__":
    main()
