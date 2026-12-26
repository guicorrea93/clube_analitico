"""RC6/AS7: autores e cartões do commit (aus-1 ad8f8620b, uzb-1 75e72a94e): soma x placar, clube do autor, nomes suspeitos, tipos, minutos.
Uso: python revisao/RC6/AS7/autores.py (da raiz). Só leitura."""
import csv, io, re, subprocess, sys
from collections import Counter, defaultdict
sys.stdout.reconfigure(encoding="utf-8")
COM = {"aus-1": "ad8f8620b", "uzb-1": "75e72a94e"}
def ler(c, s, a):
    return list(csv.DictReader(io.StringIO(subprocess.run(["git", "show", f"{c}:data/coleta/{s}/pacote/{a}"], capture_output=True, check=True).stdout.decode("utf-8"))))
out = []
for s, c in COM.items():
    P = {p["id"]: p for p in ler(c, s, "partidas.csv")}; G = ler(c, s, "gols.csv"); K = ler(c, s, "cartoes.csv")
    out.append(f"===== {s} ({c}) gols {len(G)} cartões {len(K)}")
    out.append(f"fontes dos gols: {Counter(g['fonte'] for g in G).most_common()}")
    out.append(f"tipos: {Counter(g['tipo'] for g in G).most_common()}")
    out.append(f"fontes dos cartões: {Counter(k['fonte'] for k in K).most_common()}; cores {Counter(k['cor'] for k in K).most_common()}")
    sem = [g for g in G if g["partida_id"] not in P]
    out.append(f"gols com partida inexistente: {len(sem)}; cartões com partida inexistente: {sum(1 for k in K if k['partida_id'] not in P)}")
    fora = [g for g in G if g["partida_id"] in P and g["clube"] not in (P[g["partida_id"]]["mandante"], P[g["partida_id"]]["visitante"])]
    out.append(f"gols com clube fora do jogo: {len(fora)} {[(g['partida_id'], g['clube'], g['jogador']) for g in fora[:8]]}")
    kfora = [k for k in K if k["partida_id"] in P and k["clube"] not in (P[k["partida_id"]]["mandante"], P[k["partida_id"]]["visitante"])]
    out.append(f"cartões com clube fora do jogo: {len(kfora)} {[(k['partida_id'], k['clube'], k['jogador']) for k in kfora[:8]]}")
    gp = defaultdict(Counter)
    for g in G: gp[g["partida_id"]][g["clube"]] += 1
    bate = 0; difs = []; parc = 0
    for i, s_ in gp.items():
        p = P.get(i)
        if not p: continue
        gm, gv = int(p["gols_mandante"] or 0), int(p["gols_visitante"] or 0)
        if s_[p["mandante"]] == gm and s_[p["visitante"]] == gv: bate += 1
        else: difs.append((i, p["mandante"], gm, gv, p["visitante"], dict(s_), p["resultado_especial"]))
    out.append(f"jogos com autores: {len(gp)}; soma bate {bate}; difere {len(difs)}")
    por = Counter(i[:4] for i, *_ in difs)
    out.append(f"  difere por temporada (prefixo do id): {sorted(por.items())}")
    for d in difs[:25]: out.append(f"  {d}")
    # autores em jogo dado (awd/W.O.)
    awd = [i for i in gp if P.get(i) and P[i]["resultado_especial"]]
    out.append(f"autores em jogos com resultado_especial: {len(awd)} {awd[:8]}")
    # nomes suspeitos
    sus = Counter()
    for g in G:
        n = g["jogador"]
        if (not n.strip()) or re.search(r"[0-9\(\)\[\]<>{}=;/\#@*_]|&\w+;|\s{2,}|^\W|\W$|\b(og|pen|pk|o\.g\.|own goal)\b", n, re.I) or len(n) > 40 or len(n) < 3:
            sus[n] += 1
    out.append(f"nomes de autor suspeitos: {len(sus)} {sus.most_common(30)}")
    ksus = Counter(k["jogador"] for k in K if re.search(r"[0-9\(\)\[\]<>{}=;/\#@*_]|&\w+;|^\W|\W$", k["jogador"]) or len(k["jogador"]) < 3)
    out.append(f"nomes de cartão suspeitos: {len(ksus)} {ksus.most_common(20)}")
    # minutos
    mins = [g for g in G if g["minuto"] and (not g["minuto"].isdigit() or int(g["minuto"]) > 130 or int(g["minuto"]) < 1)]
    out.append(f"gols com minuto estranho: {len(mins)} {[(g['partida_id'], g['minuto']) for g in mins[:10]]}; sem minuto {sum(1 for g in G if not g['minuto'])}")
    kmins = [k for k in K if k["minuto"] and (not k["minuto"].isdigit() or int(k["minuto"]) > 130)]
    out.append(f"cartões com minuto estranho: {len(kmins)} {[(k['partida_id'], k['minuto']) for k in kmins[:10]]}; sem minuto {sum(1 for k in K if not k['minuto'])}")
    # gol repetido (mesmo jogo, jogador, minuto)
    rep = Counter((g["partida_id"], g["jogador"], g["minuto"], g["acrescimo"]) for g in G)
    out.append(f"gol repetido (jogo, jogador, minuto): {sum(1 for v in rep.values() if v > 1)} {[k for k, v in rep.items() if v > 1][:10]}")
    krep = Counter((k["partida_id"], k["jogador"], k["minuto"], k["cor"]) for k in K)
    out.append(f"cartão repetido: {sum(1 for v in krep.values() if v > 1)} {[k for k, v in krep.items() if v > 1][:10]}")
    # 2 amarelos + vermelho; jogador com cartões nos 2 clubes no mesmo jogo
    dois = defaultdict(set)
    for k in K: dois[(k["partida_id"], k["jogador"])].add(k["clube"])
    out.append(f"jogador de cartão nos 2 clubes no mesmo jogo: {[k for k, v in dois.items() if len(v) > 1][:10]}")
    dg = defaultdict(set)
    for g in G:
        if g["tipo"] != "contra": dg[(g["partida_id"], g["jogador"])].add(g["clube"])
    out.append(f"autor (não contra) nos 2 clubes no mesmo jogo: {[k for k, v in dg.items() if len(v) > 1][:10]}")
    # jogador com gols por mais de 2 clubes na mesma temporada (pista de clube trocado)
    tc = defaultdict(set)
    for g in G:
        if g["tipo"] != "contra" and g["partida_id"] in P: tc[(P[g["partida_id"]]["temporada"], g["jogador"])].add(g["clube"])
    tres = [(k, sorted(v)) for k, v in tc.items() if len(v) > 2]
    out.append(f"autor com gols por 3+ clubes na mesma temporada: {len(tres)} {tres[:10]}")
    dois_c = [(k, sorted(v)) for k, v in tc.items() if len(v) == 2]
    out.append(f"autor com gols por 2 clubes na mesma temporada: {len(dois_c)} (ex.: {dois_c[:8]})")
    out.append("")
open("revisao/RC6/AS7/autores.txt", "w", encoding="utf-8").write("\n".join(out)); print("\n".join(out))
