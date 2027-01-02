"""BR36 (RC5-638): classificação por rodada da bra-se-1 no dfaa0825b: a última rodada de cada fase contra as tabelas da
página (tabelas_publicadas) e contra a conta dos jogos da fase; rodadas em ordem, jogos crescentes. Saída: rodada.txt."""
import csv, io, subprocess, sys
from collections import defaultdict
sys.stdout.reconfigure(encoding="utf-8")
def show(c, rev="dfaa0825b"):
    r = subprocess.run(["git", "show", f"{rev}:{c}"], capture_output=True)
    return list(csv.DictReader(io.StringIO(r.stdout.decode("utf-8")))) if r.returncode == 0 else []
s = "bra-se-1"
cr = show(f"data/coleta/{s}/pacote/classificacao_rodada.csv")
tp = show(f"data/coleta/{s}/pacote/tabelas_publicadas.csv")
ps = show(f"data/coleta/{s}/pacote/partidas.csv")
anos = sys.argv[1:] or ["1943", "1947", "1980", "2006", "2008", "2014", "2022"]
out = open("revisao/RC6/BR36/rodada.txt", "w", encoding="utf-8")
for t in anos:
    fases = defaultdict(lambda: defaultdict(list))
    for l in cr:
        if l["temporada"] == t: fases[l["fase"]][int(l["rodada"])].append(l)
    for f, rs in fases.items():
        ult = max(rs); linhas = sorted(rs[ult], key=lambda l: int(l["posicao"]))
        out.write(f"== {t} {f}: {len(rs)} rodadas, {len(linhas)} clubes na última\n")
        # jogos crescentes
        prev = {}
        ruim = []
        for r in sorted(rs):
            for l in rs[r]:
                if int(l["jogos"]) < prev.get(l["clube"], 0): ruim.append((r, l["clube"]))
                prev[l["clube"]] = int(l["jogos"])
        if ruim: out.write(f"   jogos que diminuem: {ruim[:5]}\n")
        tab = [x for x in tp if x["temporada"] == t and x["fase"] == f]
        pag = {x["clube"]: x for x in tab}
        for l in linhas:
            x = pag.get(l["clube"])
            a = f"{l['posicao']}.{l['clube']} {l['jogos']}J {l['pontos']}p {l['vitorias']}-{l['empates']}-{l['derrotas']} {l['gols_pro']}-{l['gols_contra']}"
            b = "" if not x else f" | página {x['grupo']} {x['posicao']}. {x['jogos']}J {x['pontos']}p {x['vitorias']}-{x['empates']}-{x['derrotas']} {x['gols_pro']}-{x['gols_contra']}"
            dif = "" if not x or (x["pontos"], x["jogos"]) == (l["pontos"], l["jogos"]) else "  <<"
            out.write(f"   {a}{b}{dif}\n")
        # jogos da fase
        jf = [p for p in ps if p["temporada"] == t and p["fase"] == f]
        semp = [p for p in jf if p["gols_mandante"] == "" and not p["resultado_especial"]]
        esp = [p for p in jf if p["resultado_especial"]]
        out.write(f"   jogos da fase: {len(jf)}; sem placar e sem resultado: {len(semp)}; especiais: " +
                  ", ".join(f"{p['mandante']} x {p['visitante']} [{p['resultado_especial']}]" for p in esp)[:400] + "\n")
out.close()
