"""Confere as tabelas dos grupos do artigo da edição na Wikipédia em espanhol (data/coleta/chi-copa-liga/wikipedia/
es_2026.txt, módulo {{#invoke:Football table}}: vitórias, empates, derrotas, gols pró e contra de cada clube, a matriz
"partido_COQ_COL=1–0" com o placar de cada jogo e a ordem final "orden_equipo") com os jogos do pacote
(data/coleta/chi-copa-liga/pacote/partidas.csv, que vêm dos anexos). O importador comum das copas não confere tabelas da
Wikipédia (só as da RSSSF): este é o passo à parte, como na arg-copa-liga.

Uso: python coleta/chi-copa-liga/conferir_tabelas.py   (o importar.py chama anexar() e põe o resultado no relatório)
"""
from __future__ import annotations

import csv
import re
import sys
from collections import defaultdict
from pathlib import Path

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parent.parent
sys.path.insert(0, str(AQUI.parent / "comum-sulamerica"))
sys.path.insert(1, str(AQUI.parent / "chi-1"))
from clubes_chi import clube  # noqa: E402
from wiki_copas import limpa  # noqa: E402

ARTIGO = RAIZ / "data" / "coleta" / "chi-copa-liga" / "wikipedia" / "es_2026.txt"
PARTIDAS = RAIZ / "data" / "coleta" / "chi-copa-liga" / "pacote" / "partidas.csv"


def tabelas() -> dict[str, dict]:
    """Grupo -> {"nomes": {sigla: clube}, "linhas": {clube: (v, e, d, gp, gc)}, "jogos": {(m, v): (gm, gv)},
    "ordem": [clube...]}."""
    t = ARTIGO.read_text(encoding="utf-8")
    saida = {}
    for m in re.finditer(r"^=== Grupo ([A-D]) ===\s*$(.*?)^\}\}", t, re.M | re.S):
        g = m.group(1)
        bloco = re.sub(r"\[\[[^\]|]*\|([^\]]*)\]\]", r"[[\1]]", m.group(2))   # "[[Club ...|Colo-Colo]]" -> "[[Colo-Colo]]"
        campo = dict(re.findall(r"\|\s*(\w+)\s*=\s*([^|\n]*?)\s*(?=\||<!--|$)", bloco, re.M))
        nomes = {k[7:]: clube(limpa(v), 2026) for k, v in campo.items() if k.startswith("nombre_")}
        linhas = {c: tuple(int(campo[f"{x}_{s}"]) for x in ("ganados", "empates", "perdidos", "gf", "gc"))
                  for s, c in nomes.items()}
        jogos = {}
        for k, v in campo.items():
            if (mk := re.fullmatch(r"partido_(\w{3})_(\w{3})", k)) and (mp := re.match(r"(\d+)\s*[–-]\s*(\d+)", v)):
                jogos[(nomes[mk.group(1)], nomes[mk.group(2)])] = (int(mp.group(1)), int(mp.group(2)))
        ordem = [nomes[s.strip()] for s in campo["orden_equipo"].split(",")]
        saida[g] = {"nomes": nomes, "linhas": linhas, "jogos": jogos, "ordem": ordem}
    return saida


def conferir() -> list[str]:
    """Linhas do resultado: o que bate e o que diverge."""
    tabs = tabelas()
    jogos = [r for r in csv.DictReader(open(PARTIDAS, encoding="utf-8")) if r["fase"] == "Fase de grupos"]
    out, erros = [], []
    calc: dict[str, dict[str, list[int]]] = defaultdict(lambda: defaultdict(lambda: [0] * 5))
    for r in jogos:
        g, m, v, gm, gv = r["grupo"], r["mandante"], r["visitante"], int(r["gols_mandante"]), int(r["gols_visitante"])
        tab = tabs[g]
        if tab["jogos"].get((m, v)) != (gm, gv):
            erros.append(f"Grupo {g}: {m} {gm}-{gv} {v} no pacote; na matriz da tabela {tab['jogos'].get((m, v))}")
        for c, a, b in ((m, gm, gv), (v, gv, gm)):
            x = calc[g][c]
            x[0 if a > b else 1 if a == b else 2] += 1
            x[3] += a
            x[4] += b
    n_lin = n_jog = 0
    for g, tab in sorted(tabs.items()):
        n_jog += len(tab["jogos"])
        if set(tab["nomes"].values()) != set(calc[g]):
            erros.append(f"Grupo {g}: clubes da tabela {sorted(tab['nomes'].values())} x do pacote {sorted(calc[g])}")
        for c, lin in tab["linhas"].items():
            n_lin += 1
            if tuple(calc[g][c]) != lin:
                erros.append(f"Grupo {g}: {c} na tabela V-E-D {lin[:3]} gols {lin[3]}-{lin[4]}; nos jogos "
                             f"{tuple(calc[g][c][:3])} gols {calc[g][c][3]}-{calc[g][c][4]}")
        # ordem: pontos, saldo, vitórias, gols pró (os 4 primeiros critérios do regulamento)
        chave = lambda c: (-(3 * calc[g][c][0] + calc[g][c][1]), -(calc[g][c][3] - calc[g][c][4]), -calc[g][c][0],
                           -calc[g][c][3])
        ordem = sorted(calc[g], key=chave)
        if ordem != tab["ordem"]:
            erros.append(f"Grupo {g}: ordem da tabela {tab['ordem']} x pelos jogos {ordem}")
    out.append(f"{len(tabs)} tabelas de grupo (artigo da edição, módulo Football table): {n_lin} linhas de clube "
               f"(V, E, D, gols pró e contra), {n_jog} placares da matriz e a ordem final conferidos com os {len(jogos)} "
               f"jogos da fase de grupos do pacote (os anexos): "
               + ("tudo bate" if not erros else f"{len(erros)} divergências"))
    out += erros
    out.append("1ºs de cada grupo (os semifinalistas): " + ", ".join(f"{g} {t['ordem'][0]}" for g, t in sorted(tabs.items())))
    return out


def goleadores() -> list[str]:
    """A tabela "Goleadores" do artigo da edição (3 gols ou mais) x a contagem dos gols com autor do pacote (os anexos)."""
    t = ARTIGO.read_text(encoding="utf-8")
    t = t[t.index("=== Goleadores ==="):t.index("== Véase")]
    wiki = {m.group(1): int(m.group(2)) for m in
            re.finditer(r"\[\[([^\]|]+)(?:\|[^\]]*)?\]\]'*\s*\n\|[^\n]*\n\|'*\|?(\d+)\|\|", t)}
    gols = csv.DictReader(open(PARTIDAS.parent / "gols.csv", encoding="utf-8"))
    cont: dict[str, int] = defaultdict(int)
    for r in gols:
        if r["tipo"] != "contra":
            cont[r["jogador"]] += 1
    dif = [f"{n}: {g} na tabela, {cont.get(n, 0)} nos jogos" for n, g in wiki.items() if cont.get(n) != g]
    fora = [f"{n} ({k})" for n, k in sorted(cont.items()) if k >= 3 and n not in wiki]
    return [f"tabela de goleadores do artigo da edição ({len(wiki)} jogadores com 3 gols ou mais) x gols com autor dos "
            f"anexos: {len(wiki) - len(dif)} batem"
            + (f"; diferem: {'; '.join(dif)}" if dif else "")
            + (f"; com 3 gols ou mais nos jogos e fora da tabela: {', '.join(fora)}" if fora else "")
            + " (a tabela cita o BeSoccer e não diz a data; os jogos dos anexos fecham com o placar de cada partida)"]


def anexar(relatorio: Path) -> None:
    linhas = conferir() + goleadores()
    with open(relatorio, "a", encoding="utf-8") as f:
        f.write("\n**Tabelas dos grupos (Wikipédia) x jogos do pacote:**\n\n" + "".join(f"- {l}\n" for l in linhas))
    print("  tabelas:", linhas[0])
    for l in linhas[1:]:
        print("   ", l)


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    for l in conferir():
        print(l)
