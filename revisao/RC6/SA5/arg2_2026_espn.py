"""RC6/SA5 (ARG2-013): os 670 jogos da arg-2 2026 do pacote x a ESPN (data/coleta/arg-2/espn/arg.2_2026.json).
Casamento por data local (UTC-3, e +-1 dia) + mandante + visitante (nomes da ESPN pelo nomes_fonte do clubes.csv);
não usa o fonte_id. Só leitura."""
import csv, json
from datetime import datetime, timedelta
from collections import Counter
P = "data/coleta/arg-2/pacote/"
mapa = {}
for c in csv.DictReader(open(P + "clubes.csv", encoding="utf-8")):
    for nf in c["nomes_fonte"].split("|"):
        if nf.startswith("espn:"):
            mapa[nf.split(":")[1]] = c["clube"]
esp = json.load(open("data/coleta/arg-2/espn/arg.2_2026.json", encoding="utf-8"))
pac = [p for p in csv.DictReader(open(P + "partidas.csv", encoding="utf-8")) if p["temporada"] == "2026"]
idx = {}
for p in pac:
    idx.setdefault((p["mandante"], p["visitante"]), []).append(p)
sem_nome = Counter()
iguais = dif_placar = dif_data = nao_casou = 0
L = []
usados = set()
for e in esp:
    m, v = mapa.get(e["mandante"]), mapa.get(e["visitante"])
    if not m or not v:
        sem_nome[(e["mandante"], e["visitante"])] += 1
        continue
    dl = (datetime.strptime(e["data_hora"], "%Y-%m-%dT%H:%MZ") - timedelta(hours=3)).date()
    cand = [p for p in idx.get((m, v), []) if abs((datetime.strptime(p["data"], "%Y-%m-%d").date() - dl).days) <= 3]
    if not cand:
        nao_casou += 1
        L.append(f"ESPN sem par no pacote: {dl} {m} {e['gols_mandante']}-{e['gols_visitante']} {v} ({e['situacao']})")
        continue
    p = min(cand, key=lambda p: abs((datetime.strptime(p["data"], "%Y-%m-%d").date() - dl).days))
    usados.add(id(p))
    ok_d = p["data"] == str(dl)
    ok_p = (p["gols_mandante"], p["gols_visitante"]) == (str(e["gols_mandante"]), str(e["gols_visitante"]))
    if ok_d and ok_p:
        iguais += 1
    if not ok_p:
        dif_placar += 1
        L.append(f"PLACAR: {p['data']} {m} pacote {p['gols_mandante']}-{p['gols_visitante']}{(' ' + p['resultado_especial']) if p['resultado_especial'] else ''} x ESPN {e['gols_mandante']}-{e['gols_visitante']} ({e['situacao']}) {v} | fase {p['fase']} | obs {p['observacao'][:120]}")
    if not ok_d:
        dif_data += 1
        L.append(f"DATA: {m} x {v}: pacote {p['data']} x ESPN {dl} ({e['data_hora']})")
sobra = [p for p in pac if id(p) not in usados]
print(f"ESPN {len(esp)} jogos; pacote 2026 {len(pac)}; casados {len(esp) - nao_casou - sum(sem_nome.values())}; "
      f"iguais em data e placar {iguais}; placar diferente {dif_placar}; data diferente {dif_data}; ESPN sem par {nao_casou}; "
      f"nome ESPN sem mapa {dict(sem_nome)}")
print(f"pacote sem par na ESPN: {len(sobra)}")
for p in sobra:
    print(f"  {p['data']} {p['fase']} {p['mandante']} {p['gols_mandante']}-{p['gols_visitante']} {p['visitante']} | {p['fonte_id']} | {p['observacao'][:100]}")
print("\n".join(L))
