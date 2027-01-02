"""RC6 / CC21, item 1: ordem da classificação final pela D-263 e D-295 (D-268 só com isento).
Para cada edição com mata-mata depois da fase de liga, junta os clubes eliminados na MESMA fase de mata-mata (a fase mais
alta que cada um jogou, pela ordem do fases.csv; fases de rebaixamento, repescagem e de lugares não contam) e compara a
ordem do pacote com a ordem esperada:
- isento (os clubes do grupo não jogaram as mesmas fases): D-268/D-295, pontos da última fase de liga que todos jogaram;
- sem isento e com grupos de tamanhos diferentes na fase de liga (nº de jogos da fase de liga diferente): D-247/D-263,
  pontos por jogo da campanha toda;
- sem isento e mesmos jogos na fase de liga: D-02 A/D-295, pontos crus da campanha toda (a linha do pacote), saldo, gols pró.
Mostra as edições em que a ordem do pacote difere da esperada, e se muda o 3º lugar.
Uso: python revisao/RC6/CC21/ordem.py > revisao/RC6/CC21/ordem_saida.txt"""
import sys, collections
from fractions import Fraction
sys.path.insert(0, "revisao/RC6/CC21")
from comum import SLUGS, ler

NEUTRAS = ("rebaix", "Repescagem", "Desempate", "Disputa", "Grupo do 5", "repeti")
KO = {"Quartas de final", "Semifinal", "Primeira fase dos playoffs", "Semifinal de conferência", "Final de conferência"}


def n(x):
    try:
        return int(x)
    except (TypeError, ValueError):
        return None


def pontos_fase(jogos, pv):
    t = collections.defaultdict(lambda: [0, 0, 0, 0])   # pts, saldo, gp, j
    for j in jogos:
        gm, gv, esp = n(j["gols_mandante"]), n(j["gols_visitante"]), j["resultado_especial"]
        if esp in ("abd", "n/p"):
            continue
        m, v = j["mandante"], j["visitante"]
        if gm is None or gv is None:
            if esp in ("vit_m", "wo_m"):
                r = 1
            elif esp in ("vit_v", "wo_v"):
                r = -1
            elif esp == "emp":
                r = 0
            else:
                continue
            gm = gv = 0
        else:
            r = (gm > gv) - (gm < gv)
        for c, a, b, rr in ((m, gm, gv, r), (v, gv, gm, -r)):
            x = t[c]
            x[0] += pv if rr > 0 else 1 if rr == 0 else 0
            x[1] += a - b
            x[2] += a
            x[3] += 1
    return t


def main():
    total = collections.Counter()
    muda3 = []
    for s in SLUGS:
        eds = {e["temporada"]: e for e in ler(s, "edicoes")}
        fases = collections.defaultdict(dict)
        for f in ler(s, "fases"):
            fases[f["temporada"]][f["fase"]] = (int(f["ordem"]), f["tipo"])
        jogos = collections.defaultdict(list)
        for j in ler(s, "partidas"):
            jogos[j["temporada"]].append(j)
        cl = collections.defaultdict(list)
        for r in ler(s, "classificacao_final"):
            cl[r["temporada"]].append(r)
        out = []
        for t, rs in cl.items():
            fs = fases.get(t, {})
            if not any(f in KO for f in fs):
                continue
            pv = n(eds.get(t, {}).get("pontos_vitoria")) or 3
            fase_de = collections.defaultdict(set)
            for j in jogos[t]:
                for c in (j["mandante"], j["visitante"]):
                    fase_de[c].add(j["fase"])
            nivel = {}
            for r in rs:
                fz = [f for f in fase_de[r["clube"]] if f in fs and not any(x in f for x in NEUTRAS)]
                nivel[r["clube"]] = max((fs[f][0] for f in fz), default=-1)
            camp = next((r["clube"] for r in rs if r["situacao"] == "campeao"), None)
            vice = next((r["clube"] for r in rs if r["situacao"] == "vice"), None)
            terc = set()
            for j in jogos[t]:
                if j["fase"].startswith("Disputa do 3"):
                    terc |= {j["mandante"], j["visitante"]}
            ligas = [f for f, (o, tp) in fs.items() if tp != "mata_mata" and not any(x in f for x in NEUTRAS)]
            por_nivel = collections.defaultdict(list)
            for r in rs:
                if r["clube"] in (camp, vice) or r["clube"] in terc or not r["posicao"]:
                    continue
                f_top = [f for f, (o, tp) in fs.items() if o == nivel[r["clube"]]]
                if f_top and f_top[0] in KO:
                    por_nivel[f_top[0]].append(r)
            for fase, g in por_nivel.items():
                if len(g) < 2:
                    continue
                g = sorted(g, key=lambda r: int(r["posicao"]))
                # isento: quem não jogou uma fase que outro do grupo jogou (a repescagem e a fase preliminar contam;
                # desempates e disputas de lugar, não)
                SO_LUGAR = ("rebaix", "Desempate", "Disputa", "Grupo do 5", "repeti")
                conj = {frozenset(f for f in fase_de[r["clube"]] if not any(x in f for x in SO_LUGAR)) for r in g}
                isento = len(conj) > 1
                jl = {r["clube"]: sum(1 for j in jogos[t] if j["fase"] in ligas and r["clube"] in (j["mandante"], j["visitante"]))
                      for r in g}
                if isento:
                    comuns = set.intersection(*[set(fase_de[r["clube"]]) for r in g]) & set(ligas)
                    ult = max(comuns, key=lambda f: fs[f][0]) if comuns else None
                    if not ult:
                        continue
                    tb = pontos_fase([j for j in jogos[t] if j["fase"] == ult], pv)
                    chave = lambda r: (-tb[r["clube"]][0], -tb[r["clube"]][1], -tb[r["clube"]][2])
                    regra = f"D-268 (isento; pontos da fase '{ult}')"
                # tamanho do grupo de cada clube na fase de liga (nº de clubes do mesmo grupo)
                tam = {}
                for r in g:
                    gs = {(j["fase"], j["grupo"]) for j in jogos[t] if j["fase"] in ligas and r["clube"] in (j["mandante"], j["visitante"])}
                    tam[r["clube"]] = tuple(sorted(len({c for j in jogos[t] if (j["fase"], j["grupo"]) == fg for c in (j["mandante"], j["visitante"])}) for fg in gs))
                if isento:
                    pass
                elif len(set(tam.values())) > 1:
                    chave = lambda r: (-Fraction(n(r["pontos"]) or 0, n(r["jogos"]) or 1), -Fraction((n(r["gols_pro"]) or 0) - (n(r["gols_contra"]) or 0), n(r["jogos"]) or 1))
                    regra = "D-247 (grupos de tamanhos diferentes; pontos por jogo)"
                else:
                    chave = lambda r: (-(n(r["pontos"]) or 0), -((n(r["gols_pro"]) or 0) - (n(r["gols_contra"]) or 0)), -(n(r["gols_pro"]) or 0))
                    regra = "D-295 (sem isento; pontos crus da campanha toda)"
                esp = sorted(g, key=chave)
                if [r["clube"] for r in esp] != [r["clube"] for r in g]:
                    # empate completo na chave: não conta como diferença
                    if [chave(r) for r in esp] == [chave(r) for r in g]:
                        continue
                    pos = [r["posicao"] for r in g]
                    tem3 = "3" in pos
                    total[s] += 1
                    linha = (f"  {t} | {fase} | {regra} | pacote: " + "; ".join(f"{r['posicao']} {r['clube']} ({r['jogos']}j {r['pontos']}p)" for r in g)
                             + " | esperado: " + "; ".join(f"{p} {r['clube']}" for p, r in zip(pos, esp)) + (" | MUDA O 3º" if tem3 and esp[pos.index('3')]['clube'] != g[pos.index('3')]['clube'] else ""))
                    out.append(linha)
                    if "MUDA O 3º" in linha:
                        muda3.append(f"{s} {linha.strip()}")
        if out:
            print(f"== {s}: {len(out)}")
            print("\n".join(sorted(out)))
    print("TOTAL", sum(total.values()), dict(total))
    print("MUDA O 3º:", len(muda3))
    for l in muda3:
        print("  ", l)


main()
