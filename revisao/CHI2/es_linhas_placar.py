"""Linhas de placar das páginas es da chi-2 (formato "|[[Local]] / |placar / |[[Visita]]", placar dentro de link ou de
{{Enlace roto}}) que não viraram jogo no pacote. Uso: python -I revisao/CHI2/es_linhas_placar.py <chave_es> <temporada>"""
import csv, re, sys
sys.path.insert(0, "coleta/chi-2"); sys.path.insert(0, "coleta/comum-sulamerica")
sys.stdout.reconfigure(encoding="utf-8")
from clubes_chi2 import clube
ch, temp = sys.argv[1], sys.argv[2]
ano = int(temp[:4])
L = open(f"data/coleta/chi-2/wikipedia/es_{ch}.txt", encoding="utf-8").read().split("\n")
pac = [j for j in csv.DictReader(open("data/coleta/chi-2/pacote/partidas.csv", encoding="utf-8")) if j["temporada"] == temp]
pares = {}
for j in pac: pares.setdefault((j["mandante"], j["visitante"]), []).append(j)
def time(l):
    m = re.findall(r"\[\[(?:[^\]|]*\|)?([^\]]+)\]\]", re.sub(r"\[\[Archivo:[^\]]*\]\]", "", l))
    return m[-1] if m else None
falta = []; ok = 0
for i, l in enumerate(L):
    m = re.match(r"^\|\s*(?:\{\{Enlace roto\|1=)?\[https?://\S+ (\d{1,2}) ?- ?(\d{1,2})\]", l)
    if not m: continue
    a = next((time(L[k]) for k in range(i - 1, i - 4, -1) if time(L[k])), None)
    b = next((time(L[k]) for k in range(i + 1, i + 4) if time(L[k])), None)
    if not a or not b: continue
    ma, mb = clube(a, ano) or a, clube(b, ano) or b
    cand = pares.get((ma, mb), [])
    if any((x["gols_mandante"], x["gols_visitante"]) == m.groups() for x in cand): ok += 1
    else: falta.append(f"linha {i+1}: {ma} {m.group(1)}-{m.group(2)} {mb}  (pacote: {[(x['data'], x['gols_mandante'] + '-' + x['gols_visitante']) for x in cand]})" + ("  ENLACE ROTO" if "Enlace roto" in l else ""))
print(f"{temp}: {ok} linhas de placar da es no pacote; {len(falta)} não")
for f in falta: print("  ", f)
