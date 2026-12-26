"""BR9: W.O./vitória sem placar ('awd') cujo vencedor (na observação) mudou de cbd8bd23 para hoje, nos 14 estaduais antigos."""
import csv, io, re, subprocess
out = []
for uf in ["sp", "rj", "mg", "rs", "pr", "sc", "ba", "pe", "ce", "go", "pa", "am", "al", "mt"]:
    slug = f"bra-{uf}-1"
    base = subprocess.run(["git", "show", f"cbd8bd23:data/coleta/{slug}/pacote/partidas.csv"], capture_output=True).stdout.decode()
    def venc(p):
        m = re.search(r"vitória d[oa] (.+?)(?:[;(]|$)", p["observacao"])
        return m.group(1).strip() if m else ""
    k = lambda p: (p["temporada"], p["data"], frozenset((p["mandante"], p["visitante"])))
    b = {k(p): venc(p) for p in csv.DictReader(io.StringIO(base)) if p["resultado_especial"] == "awd"}
    for p in csv.DictReader(open(f"data/coleta/{slug}/pacote/partidas.csv", encoding="utf-8")):
        if p["resultado_especial"] == "awd" and k(p) in b and b[k(p)] != venc(p):
            out.append(f"{slug} {p['temporada']} {p['data']} {p['mandante']} x {p['visitante']}: vencedor {b[k(p)]!r} -> {venc(p)!r}")
open("revisao/RC6/BR9/wo_vencedor_saida.txt", "w", encoding="utf-8").write("\n".join(out) + "\n")
print("\n".join(out))
