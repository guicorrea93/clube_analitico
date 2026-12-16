"""AUS1: ordem da classificação final pela D-02 A (campeão, vice, depois a fase alcançada na fase final e, dentro da
mesma fase, os pontos da campanha toda; números = soma de todos os jogos) x a ordem do pacote.

Lê só o pacote (data/coleta/aus-1/pacote/). Saída: revisao/AUS1/d02.txt
Uso: python -I revisao/AUS1/d02.py (na raiz do projeto)
"""
import csv
from collections import defaultdict
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]
PAC = RAIZ / "data" / "coleta" / "aus-1" / "pacote"
# ordem da fase alcançada (maior = mais longe); a "Semifinal maior" e a "menor" do sistema de Page: quem perde a maior vai
# à Preliminar; quem perde a menor sai ali
RANK = {"Semifinal de classificação": 1, "Eliminatória": 1, "Semifinal maior": 2, "Semifinal menor": 2, "Semifinais": 3,
        "Preliminar da Grand Final": 3, "Decisão da conferência": 3, "Final": 5}


def ler(n):
    return list(csv.DictReader(open(PAC / n, encoding="utf-8")))


def main():
    E = {r["temporada"]: r for r in ler("edicoes.csv")}
    clf = defaultdict(list)
    for r in ler("classificacao_final.csv"):
        clf[r["temporada"]].append(r)
    jog = defaultdict(list)
    for p in ler("partidas.csv"):
        jog[p["temporada"]].append(p)
    out = []
    total_dif = 0
    for tp, e in E.items():
        finais = [p for p in jog[tp] if p["fase"] != "Liga" and p["fase"] != "Grupo do título"]
        if not finais:
            out.append(f"{tp}: sem jogos da fase final no pacote ({len(clf[tp])} clubes)")
            continue
        pv = int(e["pontos_vitoria"] or 3)
        alc = defaultdict(int)
        extra = defaultdict(lambda: [0, 0, 0, 0, 0, 0])   # j v e d gp gc dos jogos da fase final
        for p in finais:
            for c in (p["mandante"], p["visitante"]):
                alc[c] = max(alc[c], RANK.get(p["fase"], 1))
            if p["gols_mandante"] == "":
                continue
            gm, gv = int(p["gols_mandante"]), int(p["gols_visitante"])
            for c, a, b in ((p["mandante"], gm, gv), (p["visitante"], gv, gm)):
                x = extra[c]
                x[0] += 1
                x[1 + (0 if a > b else 1 if a == b else 2)] += 1
                x[4] += a
                x[5] += b
        linhas = []
        for r in clf[tp]:
            c = r["clube"]
            pts = int(r["pontos"] or 0) + pv * extra[c][1] + extra[c][2]
            linhas.append((c, int(r["posicao"]), alc.get(c, 0), pts, r))
        camp, vice = e["campeao"], e["vice"]
        ordem = sorted(linhas, key=lambda x: (x[0] != camp, x[0] != vice, -x[2], -x[3], x[1]))
        difs = [(i, x[0], x[1], x[2]) for i, x in enumerate(ordem, 1) if i != x[1]]
        total_dif += len(difs)
        so_num = [x[0] for x in linhas if extra[x[0]][0]]
        out.append(f"{tp}: {len(difs)} posições mudam pela D-02; clubes da fase final com números só da fase regular: "
                   f"{len(so_num)}")
        for i, c, pos, a in difs:
            out.append(f"    {c}: pacote {pos}º -> D-02 {i}º (fase alcançada {a})")
    out.append(f"TOTAL de posições que mudam: {total_dif}")
    (Path(__file__).with_name("d02.txt")).write_text("\n".join(out) + "\n", encoding="utf-8")
    print("\n".join(out))


if __name__ == "__main__":
    main()
