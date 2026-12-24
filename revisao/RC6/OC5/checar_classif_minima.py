# RC6/OC5: a "classificação mínima" das copas é a mesma regra em todas? (edição só com o campeão = 1 linha;
# só com a final = campeão e vice com os números da final; final sem placar = gols em branco; sem campeão = nenhuma linha)
import csv, sys
from collections import defaultdict, Counter
sys.stdout.reconfigure(encoding="utf-8")
SLUGS = ["cok-copa", "tah-copa", "ncl-copa", "tga-copa", "sam-copa", "asa-copa", "tuv-copa", "fij-copa", "sol-copa"]


def ler(slug, a):
    with open(f"data/coleta/{slug}/pacote/{a}.csv", encoding="utf-8") as f:
        return list(csv.DictReader(f))


for slug in SLUGS:
    ed = ler(slug, "edicoes")
    pa = defaultdict(list)
    for p in ler(slug, "partidas"):
        pa[p["temporada"]].append(p)
    cl = defaultdict(list)
    for c in ler(slug, "classificacao_final"):
        cl[c["temporada"]].append(c)
    tipos = Counter()
    for e in ed:
        t = e["temporada"]
        jogos = pa.get(t, [])
        linhas = cl.get(t, [])
        so_final = len(jogos) >= 1 and all(j["fase"].lower().startswith("final") for j in jogos)
        if not e["campeao"]:
            tipo = "sem campeão"
            ok = len(linhas) == 0
        elif not jogos:
            tipo = "só campeão"
            ok = len(linhas) == 1 and linhas[0]["clube"] == e["campeao"] and linhas[0]["situacao"] == "campeao"
        elif so_final:
            tipo = "só a final"
            ok = len(linhas) == 2
            f = [j for j in jogos if j["resultado_especial"] not in ("abd",)]
            sem_placar = all(j["gols_mandante"] == "" for j in f)
            if ok:
                gp = [l["gols_pro"] for l in linhas]
                if sem_placar and any(g != "" for g in gp):
                    print(f"  [{slug}] {t}: só a final, sem placar, mas gols {gp} (fonte '{linhas[0]['fonte']}')")
                if not sem_placar and any(g == "" for g in gp):
                    print(f"  [{slug}] {t}: só a final, com placar, mas gols vazios")
            tipos[(tipo, linhas[0]["fonte"] if linhas else "-")] += 1
        else:
            tipo = "com jogos"
            ok = len(linhas) >= 2 or e.get("co_campeao")
        if tipo != "só a final":
            tipos[(tipo, linhas[0]["fonte"] if linhas else "-")] += 1
        if not ok:
            print(f"  [{slug}] {t}: {tipo}, {len(linhas)} linhas: {[(l['posicao'], l['clube'], l['situacao']) for l in linhas]} (campeão {e['campeao']}, vice {e['vice']}, co {e.get('co_campeao','')})")
        if e["vice"] and linhas and not any(l["clube"] == e["vice"] and l["situacao"] == "vice" for l in linhas):
            print(f"  [{slug}] {t}: vice {e['vice']} não está como vice na classificação")
        if e["vice"] and not e["campeao"]:
            print(f"  [{slug}] {t}: vice sem campeão (D-31)")
    print(f"[{slug}] " + "; ".join(f"{k[0]} [{k[1]}]: {v}" for k, v in sorted(tipos.items())))
