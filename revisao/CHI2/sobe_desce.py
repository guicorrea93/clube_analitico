"""Acesso e queda da chi-2 pelo vizinho: chi-1 (banco), chi-2 e chi-3 (pacotes). Para cada temporada S da chi-2 e a seguinte S':
- sobe = clubes da classificação de S que estão na chi-1 de S' (o campeão deve estar);
- some = clubes de S que não estão nem na chi-2 nem na chi-1 de S' (candidatos a rebaixado), com a marca 'rebaixado' do
  pacote e se estão na chi-3 de S';
- junto = clubes na classificação da chi-2 e na chi-1 da MESMA temporada (clube da 1ª na tabela da 2ª).
Uso (na raiz): python -I revisao/CHI2/sobe_desce.py > revisao/CHI2/sobe_desce_saida.txt"""
import csv, re, sqlite3, sys
from collections import defaultdict
sys.stdout.reconfigure(encoding="utf-8")
def chave(temp, ano):
    if "Transici" in temp: return (ano, 0, f"{ano}T")
    m = re.match(r"(\d{4}/\d{2})", temp)
    if m: return (ano, 1, m.group(1))
    return (ano, 1, str(ano))
db = sqlite3.connect("file:db/futebol.db?mode=ro", uri=True)
chi1 = defaultdict(set)
for temp, ano, nome in db.execute("""select e.temporada, e.ano_inicio, c.nome from classificacao_final f join edicao e using(edicao_id)
        join clube c using(clube_id) where e.competicao_id=31"""):
    chi1[chave(temp, ano)].add(nome)
def pac(slug):
    ed = {r["temporada"]: r for r in csv.DictReader(open(f"data/coleta/{slug}/pacote/edicoes.csv", encoding="utf-8"))}
    cl, sit = defaultdict(set), defaultdict(dict)
    for r in csv.DictReader(open(f"data/coleta/{slug}/pacote/classificacao_final.csv", encoding="utf-8")):
        k = chave(r["temporada"], int(ed[r["temporada"]]["ano_inicio"]))
        cl[k].add(r["clube"]); sit[k][r["clube"]] = r["situacao"]
    camp = defaultdict(set)
    for t, e in ed.items():
        if e["campeao"]: camp[chave(t, int(e["ano_inicio"]))].add(e["campeao"])
    return cl, sit, camp
chi2, sit2, camp2 = pac("chi-2")
chi3, _, _ = pac("chi-3")
ks = sorted(chi2)
for a, b in zip(ks, ks[1:]):
    if b[0] - a[0] > 1 or (a[0] < 1990 and b[0] - a[0] != 1 and b[1] == a[1]):
        pass
    S, S2 = a[2], b[2]
    nxt1 = min((k for k in chi1 if k > a), default=None)
    sobe = chi2[a] & chi1.get(nxt1, set())
    some = chi2[a] - chi2[b] - chi1.get(nxt1, set())
    reb = {c for c, s in sit2[a].items() if s == "rebaixado"}
    junto = chi2[a] & chi1.get(a, set())
    ok_camp = camp2[a] <= sobe
    print(f"== {S} (seguinte chi-2 {S2}, chi-1 {nxt1[2] if nxt1 else '-'}): {len(chi2[a])} clubes")
    print(f"   sobe ({len(sobe)}): {sorted(sobe)}" + ("" if ok_camp else f"   <== campeão {sorted(camp2[a])} não está na chi-1 seguinte"))
    nxt3 = min((k for k in chi3 if k > a), default=None)
    print(f"   some ({len(some)}): " + ", ".join(f"{c}{' [reb]' if c in reb else ''}{' (chi-3 seg.)' if nxt3 and c in chi3[nxt3] else ''}" for c in sorted(some)))
    extra = reb - some
    if extra: print(f"   marcado rebaixado e está na chi-2/chi-1 seguinte: {sorted(extra)}")
    falta = some - reb
    if falta: print(f"   SOME SEM MARCA: {sorted(falta)}")
    if junto: print(f"   NA CHI-1 DA MESMA TEMPORADA: {sorted(junto)}")
