# RC6/OC14: os 34 jogos da nzl-2 que ganharam data/rodada em e3b124fb2, contra a linha da RSSSF (e a rodada/data acima). Só leitura.
import csv, io, subprocess, re, sys
from collections import defaultdict
sys.path.insert(0, "coleta/comum-oceania")
import rsssf_oce
def ler(rev):
    r = subprocess.run(["git","show",f"{rev}:data/coleta/nzl-2/pacote/partidas.csv"], capture_output=True)
    return list(csv.DictReader(io.StringIO(r.stdout.decode("utf-8-sig"))))
A = {p["id"]: p for p in ler("e3b124fb2~1")}; B = ler("e3b124fb2")
txt = {}
out = []
for b in B:
    a = A[b["id"]]
    if a["rodada"] == b["rodada"] and a["data"] == b["data"]: continue
    fid = [x for x in b["fonte_id"].split("|") if x.startswith("rsssf:")][0]
    _, pag, ln = fid.split(":"); ln = int(ln)
    if pag not in txt:
        txt[pag] = rsssf_oce.texto(__import__("pathlib").Path(f"data/coleta/nzl-1/rsssf/{pag}.html"))
    ls = txt[pag]
    hdr = next((ls[k] for k in range(ln, max(ln-60,0), -1) if re.match(r"\s*Round\s+\d+", ls[k])), "?")
    out.append(f"{b['id']} r{b['rodada']} {b['data'] or '-'} {b['mandante']} {b['gols_mandante']}-{b['gols_visitante']} {b['visitante']} || L{ln}: {ls[ln-1].strip()} || {hdr.strip()} || {b['observacao']}")
# clube com 2 jogos no mesmo dia (temporada toda)
dia = defaultdict(list)
for b in B:
    if b["data"]:
        for c in (b["mandante"], b["visitante"]): dia[(c, b["data"])].append(b["id"])
dup = {k: v for k, v in dia.items() if len(v) > 1}
out.append(f"clube com 2+ jogos no mesmo dia (nzl-2 inteira): {len(dup)}")
for k, v in sorted(dup.items()): out.append(f"  {k}: {v}")
# mesma rodada, mesmo clube, 2 jogos (no mesmo grupo)
rod = defaultdict(list)
for b in B:
    if b["rodada"]:
        for c in (b["mandante"], b["visitante"]): rod[(b["temporada"], b["grupo"], b["rodada"], c)].append(b["id"]+"@"+(b["data"] or "-"))
out.append("mesmo clube 2x na rodada, envolvendo os 34:")
ids34 = {b["id"] for b in B if (A[b["id"]]["rodada"], A[b["id"]]["data"]) != (b["rodada"], b["data"])}
for k, v in sorted(rod.items()):
    if len(v) > 1 and any(x.split("@")[0] in ids34 for x in v): out.append(f"  {k}: {v}")
open("revisao/RC6/OC14/oc14_nzl2_34_saida.txt","w",encoding="utf-8").write("\n".join(out))
