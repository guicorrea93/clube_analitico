# RC5 / CC3: as listas do CCC (datas_ano_errado.csv e datas_mata_mata_herdadas.csv) x pacote atual. Só leitura.
# Casa cada linha da lista com o jogo do pacote pela competição + temporada + mandante + visitante + fonte_id (quando houver)
# ou pela linha da página (fonte_id rsssf:<pagina>:<linha>).
import csv
from collections import Counter, defaultdict

LIGAS = {"pan-1", "jam-1", "tri-1", "sur-1", "hai-1"}
SAIDA = "revisao/RC5/CC3/datas_ccc_saida.txt"
REN = {"Nautico": "Nautico de Paramaribo"}

pac = {}
idx_fonte = {}
idx_par = defaultdict(list)
for s in LIGAS:
    for p in csv.DictReader(open(f"data/coleta/{s}/pacote/partidas.csv", encoding="utf-8-sig")):
        idx_fonte[(s, p["fonte_id"])] = p
        idx_par[(s, p["temporada"], p["mandante"], p["visitante"])].append(p)

out = []
cont = Counter()
for r in csv.DictReader(open("revisao/CCC/datas_ano_errado.csv", encoding="utf-8-sig")):
    s = r["competicao"]
    if s not in LIGAS:
        continue
    m, v = REN.get(r["mandante"], r["mandante"]), REN.get(r["visitante"], r["visitante"])
    p = idx_fonte.get((s, f"rsssf:{r['pagina']}:{r['linha']}"))
    if not p or p["mandante"] != m:
        cands = idx_par.get((s, r["temporada"], m, v), [])
        p = None
        for c in cands:
            if c["data"][5:] == r["data_proposta"][5:]:
                p = c
                break
        if not p and len(cands) == 1:
            p = cands[0]
    if not p:
        k = "não achado"
    elif p["data"] == r["data_proposta"]:
        k = "= proposta"
    elif p["data"] == r["data_no_banco"]:
        k = "= banco antigo"
    elif not p["data"]:
        k = "sem data"
    else:
        k = "outra data"
    cont[(s, k)] += 1
    if k not in ("= proposta",):
        out.append(f"ano_errado {s} {r['temporada']} {m} x {v}: antigo {r['data_no_banco']} proposta {r['data_proposta']} pacote {p['data'] if p else '-'} [{k}]")

for r in csv.DictReader(open("revisao/CCC/datas_mata_mata_herdadas.csv", encoding="utf-8-sig")):
    s = r["competicao"]
    if s not in LIGAS:
        continue
    m, v = REN.get(r["mandante"], r["mandante"]), REN.get(r["visitante"], r["visitante"])
    p = idx_fonte.get((s, r["fonte_id"]))
    if not p or p["mandante"] != m:
        cands = [c for c in idx_par.get((s, r["temporada"], m, v), []) if c["fase"] == r["fase"]] or idx_par.get((s, r["temporada"], m, v), [])
        p = cands[-1] if cands else None
    if not p:
        k = "mata: não achado"
    elif p["data"] == r["data_no_banco"]:
        k = "mata: data herdada igual"
    elif not p["data"]:
        k = "mata: sem data"
    else:
        k = "mata: data nova"
    cont[(s, k)] += 1
    out.append(f"mata {s} {r['temporada']} {r['fase']} {m} x {v}: herdada {r['data_no_banco']} pacote {p['data'] if p else '-'} rodada {p['rodada'] if p else '-'} [{k}]")

txt = "\n".join(f"{k}: {n}" for k, n in sorted(cont.items())) + "\n\n" + "\n".join(out)
open(SAIDA, "w", encoding="utf-8").write(txt)
print("\n".join(f"{k}: {n}" for k, n in sorted(cont.items())))
