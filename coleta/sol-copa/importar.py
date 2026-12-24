"""Knockout Championship das Ilhas Salomão (sol-copa): a copa nacional de clubes, em 2011 e 2012, entre os 8 clubes da
S-League (quartas de final em ida e volta, semifinais, 3º lugar e final, todos no Lawson Tama, Honiara). Grava o pacote em
data/coleta/sol-copa/pacote/ e o relatório em docs/coleta/sol-copa.md.

Escopo aprovado pelo Guilherme em 16/12/2026, depois de pesquisa a fundo: é a única copa nacional de clubes que houve nas
Ilhas Salomão (a liga, sol-1, deixa o Knockout de fora); ficam de fora a Solomon Cup (seleções das províncias, não clubes),
a President's Cup (a de campo, 2022, cancelada pela covid; as de 2023 em diante são de futsal), os playoffs de 2015/16 e
de 2018 (decidiram o título da liga e estão na sol-1) e os torneios só de Honiara ou de Malaita. Clubes com os nomes da
sol-1 (coleta/sol-1/clubes_sol.py).

Fontes: RSSSF (solom2011.html, solom2012.html; os jogos, com data) e OFC (2012: "final of the championship series").
Classificação calculada (fase alcançada; depois pontos, 3 por vitória, saldo e gols pró), como nas outras copas.

Uso: python coleta/sol-copa/importar.py
"""
from __future__ import annotations

import csv
import json
import sys
from collections import defaultdict
from pathlib import Path

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parent.parent
sys.path.insert(0, str(AQUI.parent / "comum-oceania"))
sys.path.insert(0, str(AQUI.parent / "sol-1"))
import rsssf_oce  # noqa: E402
from clubes_sol import CLUBES, clube  # noqa: E402

SLUG = "sol-copa"
PASTA = RAIZ / "data" / "coleta" / SLUG
PACOTE = PASTA / "pacote"
RELATORIO = RAIZ / "docs" / "coleta" / f"{SLUG}.md"
QF, SF, T3, FI = "Quartas de final", "Semifinal", "Disputa do 3º lugar", "Final"
FASES = [QF, SF, T3, FI]
# temporada -> (página, [(linha inicial, linha final, fase)]) em linhas do texto da RSSSF (rsssf_oce.texto)
EDICOES = {
    2011: ("solom2011", [(184, 202, QF), (202, 208, SF), (208, 211, T3), (211, 214, FI)]),
    2012: ("solom2012", [(42, 60, QF), (60, 64, SF), (64, 67, T3), (67, 70, FI)]),
}
NOTAS = {   # (temporada, mandante, visitante) da volta -> nota do confronto
    (2011, "Western United", "Malaita Kingz"): "2-2 e 0-0: o Western United passou pelos gols fora",
    (2012, "Real Kakamora", "Malaita Kingz"): "4-0 e 1-4: o Real Kakamora passou no agregado (5-4)",
    (2012, "KOSSA", "Koloale"): "1-4 e 0-3 (4-4): o KOSSA passou pelos gols fora (SOLC-001)",
}
OBS = {
    2011: "o Solomon Warriors ganhou a vaga no playoff da Liga dos Campeões da OFC 2011 contra o Koloale, campeão da liga",
    2012: "o Solomon Warriors ganhou a liga e o Knockout e foi à Liga dos Campeões da OFC 2012/13; a OFC chama a final de "
          "\"final of the championship series\"",
}


def ler(ano: int) -> list[dict]:
    pagina, trechos = EDICOES[ano]
    ls = rsssf_oce.texto(PASTA / "rsssf" / f"{pagina}.html")
    out = []
    for ini, fim, fase in trechos:
        jogos, _ = rsssf_oce.ler(list(ls[ini:fim]), ano, ano)
        for j in jogos:
            m, v = clube(j.mandante, ano), clube(j.visitante, ano)
            assert m and v, (ano, j.mandante, j.visitante)
            out.append({"fase": fase, "data": j.data, "mandante": m, "visitante": v, "gm": j.gm, "gv": j.gv,
                        "aet": j.prorrogacao, "pen_m": j.pen_m, "pen_v": j.pen_v, "ref": f"rsssf:{pagina}:{ini + j.linha}",
                        "nome_m": j.mandante, "nome_v": j.visitante, "nota": NOTAS.get((ano, m, v), "")})
    return out


def vencedor(j: dict) -> str | None:
    if j["gm"] != j["gv"]:
        return j["mandante"] if j["gm"] > j["gv"] else j["visitante"]
    if j["pen_m"] is not None and j["pen_m"] != j["pen_v"]:
        return j["mandante"] if j["pen_m"] > j["pen_v"] else j["visitante"]
    return None


def classificacao(jogos: list[dict], camp: str, vice: str, terc: str) -> list[dict]:
    nivel = {f: k for k, f in enumerate(FASES)}
    s: dict[str, dict] = defaultdict(lambda: {"j": 0, "v": 0, "e": 0, "d": 0, "gp": 0, "gc": 0, "fase": -1})
    for j in jogos:
        for c, a, b in ((j["mandante"], j["gm"], j["gv"]), (j["visitante"], j["gv"], j["gm"])):
            r = s[c]
            r["fase"] = max(r["fase"], nivel[j["fase"]] if j["fase"] != T3 else nivel[SF])
            r["j"] += 1
            r["v" if a > b else "e" if a == b else "d"] += 1
            r["gp"] += a
            r["gc"] += b
    ordem = sorted(s, key=lambda c: (c != camp, c != vice, c != terc, -s[c]["fase"], -(3 * s[c]["v"] + s[c]["e"]),
                                     -(s[c]["gp"] - s[c]["gc"]), -s[c]["gp"], c))
    return [{"pos": k, "clube": c, **{x: s[c][x] for x in ("j", "v", "e", "d", "gp", "gc")}, "pts": 3 * s[c]["v"] + s[c]["e"],
             "situacao": "campeao" if c == camp else "vice" if c == vice else "",
             "obs": f"alcançou: {FASES[s[c]['fase']].lower()}"} for k, c in enumerate(ordem, 1)]


def _csv(arq: str, cab: list[str], linhas: list[list]) -> None:
    with open(PACOTE / arq, "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(cab)
        w.writerows(linhas)


def main() -> None:
    sys.stdout.reconfigure(encoding="utf-8")
    PACOTE.mkdir(parents=True, exist_ok=True)
    ed_l, fa_l, pa_l, cl_l, co_l, resumo = [], [], [], [], [], []
    nomes: dict[str, dict[str, list[int]]] = defaultdict(lambda: defaultdict(list))
    for ano in EDICOES:
        jogos = ler(ano)
        fin = [j for j in jogos if j["fase"] == FI][-1]
        camp = vencedor(fin)
        vice = fin["visitante"] if camp == fin["mandante"] else fin["mandante"]
        terc = vencedor([j for j in jogos if j["fase"] == T3][-1])
        gols = 0
        for n, j in enumerate(jogos, 1):
            nomes[j["mandante"]][f"rsssf:{j['nome_m']}"].append(ano)
            nomes[j["visitante"]][f"rsssf:{j['nome_v']}"].append(ano)
            gols += j["gm"] + j["gv"]
            obs = [x for x in ("depois da prorrogação" if j["aet"] else "", j["nota"]) if x]
            pa_l.append([f"{ano}-{n:04d}", ano, j["fase"], "", "", j["data"] or "", "", j["mandante"], j["visitante"], j["gm"], j["gv"],
                         "" if j["pen_m"] is None else j["pen_m"], "" if j["pen_v"] is None else j["pen_v"], "",
                         "Lawson Tama Stadium", "Honiara", "", "RSSSF", j["ref"], "", "; ".join(obs)])
        for k, f in enumerate(FASES, 1):
            fa_l.append([ano, k, f, "mata_mata", "", "ida_volta" if f == QF else "jogo_unico",
                         "ida e volta; empate no agregado: gols fora" if f == QF else "jogo único; empate: prorrogação e pênaltis"])
        cls = classificacao(jogos, camp, vice, terc)
        for r in cls:
            cl_l.append([ano, r["pos"], r["clube"], r["j"], r["v"], r["e"], r["d"], r["gp"], r["gc"], r["pts"], "", r["situacao"],
                         "calculada (fase alcançada, pontos, saldo, gols pró)", r["obs"]])
        ed_l.append([ano, ano, ano, f"Knockout Championship {ano}", len(cls), "", "mata-mata", camp, vice, "", "RSSSF", OBS[ano], ""])
        co_l.append([ano, len(jogos), len(jogos), 0, 0, gols, 0, f"campeão {camp} (RSSSF; a OFC e a Wikipédia confirmam)"])
        resumo.append((ano, len(jogos), gols, camp, vice, terc))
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
        cidade, regiao = CLUBES.get(c, ("", ""))
        nf = "|".join(f"{k}:{min(a)}" + (f"-{max(a)}" if max(a) != min(a) else "") for k, a in sorted(nomes[c].items()))
        clubes_l.append([c, regiao, cidade, "SOL", nf])
    _csv("clubes.csv", ["clube", "regiao", "cidade", "pais", "nomes_fonte"], clubes_l)
    comp = {"slug": SLUG, "nome": "Knockout Championship (Ilhas Salomão)", "nome_curto": "Knockout Championship", "tipo": "copa",
            "nivel": None, "pais": "SOL", "pais_nome": "Ilhas Salomão", "regiao": None, "confederacao": "OFC",
            "rotulo_painel": "Knockout Championship", "menu_painel": "Ilhas Salomão · Knockout Championship",
            "do_painel": "do Knockout Championship", "o_painel": "o Knockout Championship",
            "observacao": "A copa nacional de clubes das Ilhas Salomão, em 2011 e 2012, entre os 8 clubes da S-League (quartas em "
                          "ida e volta, semifinais, 3º lugar e final, no Lawson Tama, Honiara). Os dois títulos são do Solomon "
                          "Warriors."}
    (PACOTE / "competicao.json").write_text(json.dumps(comp, ensure_ascii=False, indent=1), encoding="utf-8")
    out = ["# Coleta: Knockout Championship das Ilhas Salomão (`sol-copa`)", "",
           "Gerado por `python coleta/sol-copa/importar.py`. Pacote em `data/coleta/sol-copa/pacote/`.", "", "## Resumo", "",
           f"- {len(resumo)} edições (2011 e 2012), {sum(r[1] for r in resumo)} jogos, {sum(r[2] for r in resumo)} gols.",
           "- Escopo aprovado pelo Guilherme em 16/12/2026 (docstring de `coleta/sol-copa/importar.py`): a única copa nacional "
           "de clubes das Ilhas Salomão; fora a Solomon Cup (seleções das províncias), a President's Cup (cancelada; depois, "
           "futsal), os playoffs de 2015/16 e 2018 (estão na sol-1) e os torneios regionais.", "",
           "## Fontes", "", "- **RSSSF** (`data/coleta/sol-copa/rsssf/`, `baixar_rsssf.py`): solom2011 e solom2012, todos os "
           "jogos com data.", "- **OFC** (oceaniafootball.com, archives-15187) e **Wikipédia** (\"Telekom S-League\", \"2011 in "
           "Solomon Islands football\"): o campeão.", "", "## Edição a edição", "",
           "| Ano | Jogos | Gols | Campeão | Vice | 3º |", "|---|---|---|---|---|---|"]
    out += [f"| {a} | {n} | {g} | {c} | {v} | {t} |" for a, n, g, c, v, t in resumo]
    out += ["", "## Decisões", "", *[f"- {a}, {m} x {v}: {t}." for (a, m, v), t in NOTAS.items()],
            "- 2011, final: Solomon Warriors 1-1 Koloale, depois da prorrogação, 4-2 nos pênaltis.", "",
            "## O que não deu para coletar", "", "- Autores dos gols (a OFC cita Kakate e Feni na final de 2012, sem os minutos), "
            "cartões e público.", ""]
    RELATORIO.write_text("\n".join(out), encoding="utf-8")
    for r in resumo:
        print(f"{r[0]}: {r[1]} jogos, {r[2]} gols, campeão {r[3]}, vice {r[4]}, 3º {r[5]}")


if __name__ == "__main__":
    main()
