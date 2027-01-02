"""BR36 (RC5-635): os jogos com nota de anulado/cancelado no 518a58421 e no dfaa0825b (pr, rj, pi, sp, mg, rn), casados por
data + clubes: estão ainda no pacote? com que nota? Saída: anulados.txt."""
import csv, io, subprocess, sys, re
sys.stdout.reconfigure(encoding="utf-8")
def show(rev, c):
    r = subprocess.run(["git", "show", f"{rev}:{c}"], capture_output=True)
    return list(csv.DictReader(io.StringIO(r.stdout.decode("utf-8")))) if r.returncode == 0 else []
RX = re.compile(r"(?i)annul|anul|cancel|stood|replay|jogado de novo|novo jogo")
out = open("revisao/RC6/BR36/anulados.txt", "w", encoding="utf-8")
for uf in "pr rj pi sp mg rn".split():
    s = f"bra-{uf}-1"
    a = show("518a58421", f"data/coleta/{s}/pacote/partidas.csv"); b = show("dfaa0825b", f"data/coleta/{s}/pacote/partidas.csv")
    k = lambda p: (p["temporada"], p["data"], p["mandante"], p["visitante"])
    kb = {k(p): p for p in b}; ka = {k(p): p for p in a}
    for p in a:
        if RX.search(p["observacao"] + " " + p["gols_texto"]):
            q = kb.get(k(p))
            out.write(f"{s} {p['id']} {p['data']} {p['mandante']} {p['gols_mandante']}-{p['gols_visitante']} {p['visitante']} [{p['resultado_especial']}] | 518 obs: {p['observacao'][:90]}\n")
            out.write(f"      dfaa: {'SAIU' if not q else q['id'] + ' ' + q['gols_mandante'] + '-' + q['gols_visitante'] + ' [' + q['resultado_especial'] + '] obs: ' + q['observacao'][:120]}\n")
    for p in b:
        if RX.search(p["observacao"]) and k(p) in ka and not RX.search(ka[k(p)]["observacao"] + ka[k(p)]["gols_texto"]):
            out.write(f"{s} NOVA NOTA {p['id']} {p['data']} {p['mandante']} {p['gols_mandante']}-{p['gols_visitante']} {p['visitante']} obs: {p['observacao'][:120]}\n")
    # edição: observação com anulado
    for e in show("dfaa0825b", f"data/coleta/{s}/pacote/edicoes.csv"):
        if RX.search(e["observacao"]):
            for m in re.finditer(r"[^.;]*(?:annul|anul|cancel)[^.;]*", e["observacao"], re.I):
                out.write(f"{s} EDIÇÃO {e['temporada']}: ...{m.group(0)[:200]}\n")
out.close()
