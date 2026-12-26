"""RC6 AF8: edições em que a ordem dos eliminados da mesma fase (D-02, ccb16f58) mistura grupos com número de jogos
diferente (os pontos crus põem o grupo menor embaixo). Só leitura.
Uso: python -I revisao/RC6/AF8/grupos_desiguais.py [slug ...]"""
import collections
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from regressao8 import SLUGS, ler, gi  # noqa: E402

sys.stdout.reconfigure(encoding="utf-8")
for slug in sys.argv[1:] or SLUGS:
    cla = collections.defaultdict(list)
    for c in ler(slug, "classificacao_final"):
        cla[c["temporada"]].append(c)
    ant = collections.defaultdict(dict)
    for c in ler(slug, "classificacao_final", "ccb16f587^"):
        ant[c["temporada"]][c["clube"]] = c["posicao"]
    tabs = collections.defaultdict(list)
    for t in ler(slug, "tabelas_publicadas"):
        tabs[(t["temporada"], t["fase"])].append(t)
    for (temp, fase), ts in sorted(tabs.items()):
        grupos = collections.defaultdict(list)
        for t in ts:
            grupos[t["grupo"]].append(t)
        if len(grupos) < 2:
            continue
        maxj = {g: max(gi(t["jogos"]) or 0 for t in v) for g, v in grupos.items()}
        if len(set(maxj.values())) < 2:
            continue
        # clubes desta fase que na classificação final estão abaixo dos que passaram (só a 1ª fase)
        pos = {c["clube"]: gi(c["posicao"]) for c in cla[temp]}
        grupo_de = {t["clube"]: (g, gi(t["posicao"])) for g, v in grupos.items() for t in v}
        mudou = sum(1 for c in cla[temp] if ant[temp].get(c["clube"]) not in (None, c["posicao"]))
        if not mudou:
            continue
        # pior caso: o melhor colocado do grupo menor que caiu abaixo do último de um grupo maior
        piores = []
        for g, v in grupos.items():
            for t in v:
                p = pos.get(t["clube"])
                if p is None:
                    continue
                abaixo = [o for o, (go, po) in grupo_de.items() if go != g and maxj[go] > maxj[g] and pos.get(o)
                          and pos[o] > p and False]
                piores.append((g, gi(t["posicao"]), t["clube"], p, ant[temp].get(t["clube"])))
        print(f"{slug} {temp} {fase}: jogos por grupo {dict(maxj)}; {mudou} posições mudaram no ccb16f58")
        for g in grupos:
            sub = sorted((x for x in piores if x[0] == g), key=lambda x: x[1] or 99)
            print("   grupo", g or "-", ", ".join(f"{x[1]}º {x[2]} -> {x[3]}º (era {x[4]})" for x in sub[:6]))
