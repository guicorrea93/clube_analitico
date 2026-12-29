"""RC6 BR15: gols e observações por JOGO (temporada+clubes+placar, não partida_id), dfd9b513 x a87cfb670. Só leitura.
Uso: python revisao/RC6/BR15/gols_por_jogo.py > revisao/RC6/BR15/gols_por_jogo.txt"""
import csv, io, subprocess, sys, collections
sys.stdout.reconfigure(encoding="utf-8")
def ler(rev, slug, arq):
    s = subprocess.run(["git", "show", f"{rev}:data/coleta/{slug}/pacote/{arq}"], capture_output=True).stdout.decode("utf-8")
    return list(csv.DictReader(io.StringIO(s)))
for slug in ["bra-ac-1", "bra-es-1", "bra-to-1", "bra-ap-1"]:
    print("##", slug)
    res = {}
    for rev in ("dfd9b513", "a87cfb670"):
        ps = ler(rev, slug, "partidas.csv"); gs = ler(rev, slug, "gols.csv")
        g = collections.defaultdict(list)
        for x in gs: g[x["partida_id"]].append((x["clube"], x["jogador"], x["minuto"], x["tipo"]))
        d = collections.defaultdict(list)
        for p in ps:
            k = (p["temporada"], p["mandante"], p["visitante"], p["gols_mandante"], p["gols_visitante"], p["resultado_especial"])
            d[k].append((sorted(g.get(p["id"], [])), p["observacao"], p["fase"]))
        res[rev] = d
    a, b = res["dfd9b513"], res["a87cfb670"]
    for k in sorted(set(a) | set(b)):
        x = sorted(a.get(k, []), key=str); y = sorted(b.get(k, []), key=str)
        if [i[0] for i in x] != [i[0] for i in y]:
            gx = set(sum([i[0] for i in x], [])); gy = set(sum([i[0] for i in y], []))
            print("GOLS", k[:5], "saíram", sorted(gx - gy)[:8], "entraram", sorted(gy - gx)[:8])
        if sorted(i[1] for i in x) != sorted(i[1] for i in y):
            print("OBS", k[:5], [i[1][:100] for i in x], "->", [i[1][:140] for i in y])
