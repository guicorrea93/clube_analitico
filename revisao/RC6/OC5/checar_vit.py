# RC6/OC5: confere os jogos "vit_m"/"vit_v" (vitória sem placar), os "wo" que sobraram e as finais contra o campeão.
import csv, sys
sys.stdout.reconfigure(encoding="utf-8")
SLUGS = ["cok-copa", "tah-copa", "ncl-copa", "tga-copa", "sam-copa", "asa-copa", "tuv-copa", "fij-copa", "sol-copa"]


def ler(slug, a):
    with open(f"data/coleta/{slug}/pacote/{a}.csv", encoding="utf-8") as f:
        return list(csv.DictReader(f))


for slug in SLUGS:
    ed = {e["temporada"]: e for e in ler(slug, "edicoes")}
    pa = ler(slug, "partidas")
    cl = ler(slug, "classificacao_final")
    prob = []
    n = 0
    for p in pa:
        esp = p["resultado_especial"]
        if esp in ("vit_m", "vit_v", "wo", "wo_m", "wo_v"):
            n += 1
            venc = p["mandante"] if esp.endswith("_m") else p["visitante"] if esp.endswith("_v") else "?"
            if esp.startswith("vit") and (p["gols_mandante"] or p["gols_visitante"]):
                prob.append(f"vit com placar: {p['temporada']} {p['mandante']} x {p['visitante']}")
            if esp.startswith("vit") and "vit" not in p["observacao"].lower() and "venceu" not in p["observacao"].lower():
                prob.append(f"vit sem nota: {p['temporada']} {p['mandante']} x {p['visitante']}: {p['observacao']!r}")
            if esp == "wo" or esp.startswith("wo"):
                print(f"  [{slug}] W.O.: {p['temporada']} {p['data']} {p['fase']} {p['mandante']} x {p['visitante']} {p['gols_mandante']}-{p['gols_visitante']} {esp} | {p['observacao'][:150]}")
            if p["fase"].lower().startswith("final") and p["temporada"] in ed:
                c = ed[p["temporada"]]["campeao"]
                if venc != c:
                    prob.append(f"final: vencedor {venc} != campeão {c} ({p['temporada']})")
                else:
                    print(f"  [{slug}] final {p['temporada']} {esp}: vencedor {venc} = campeão; placar '{p['gols_mandante']}-{p['gols_visitante']}'")
                for c2 in cl:
                    if c2["temporada"] == p["temporada"] and c2["posicao"] in ("1", "2"):
                        print(f"       cls {c2['posicao']} {c2['clube']} J{c2['jogos']} V{c2['vitorias']} E{c2['empates']} D{c2['derrotas']} GP{c2['gols_pro']!r} GC{c2['gols_contra']!r} {c2['situacao']}")
    print(f"[{slug}] {n} jogos vit/wo; problemas: {len(prob)}")
    for x in prob:
        print("   ", x)
