"""RC6/T21 (02/01/2027; novo): para as notas em que o painel (REF) difere da observação do pacote passada por nota_da_edicao/
nota_sem_campeao (as 'painel_nota' do pacote_banco_painel.py), aplica também sem_ids() do gerador de REF e diz se aí bate;
e mostra, inteiro, cada pedaço da observação que saiu por citar id ou "decisão do Guilherme" (para ver se leva junto um
fato). Só leitura. Uso: python -I -X utf8 revisao/RC6/T21/notas_ids.py SCRATCH REF (pacotes em SCRATCH/pacotes, gerador em SCRATCH/ger)"""
import sys, os, csv, json, subprocess, re, glob
S, REF = sys.argv[1], sys.argv[2]
sys.path.insert(0, os.path.join(S, "ger"))
import gerar_dashboard_v2 as G
casos = []
for f in glob.glob(os.path.join(S, "detalhe", "*.txt")):
    s = os.path.basename(f)[:-4]
    for l in open(f, encoding="utf-8"):
        p = l.split("\t")
        if len(p) > 1 and p[1] == "painel_nota": casos.append((s, p[0]))
def P(s):
    t = subprocess.run(["git", "show", f"{REF}:painel/dados/{s}.js"], capture_output=True).stdout.decode("utf-8"); return json.loads(t[t.index("=") + 1:].strip().rstrip(";"))
cache = {}
for s, t in sorted(casos):
    if s not in cache:
        cache[s] = (P(s), {r["temporada"]: r for r in csv.DictReader(open(os.path.join(S, "pacotes", "data", "coleta", s, "pacote", "edicoes.csv"), encoding="utf-8"))})
    d, eds = cache[s]; e = next(x for x in d["EDS"] if x["id"] == t); r = eds[t]; obs = r.get("observacao") or ""
    tira = [x.strip() for x in G._partes(obs) if G.ID_DA_REVISAO.search(x)]
    bate = "?"
    for f in (G.nota_da_edicao, G.nota_sem_campeao, lambda o: o.strip()[0].upper() + o.strip()[1:].rstrip(".") + "."):
        try:
            if G.sem_ids(f(obs)) == e["nota"] or f(G.sem_ids(obs) or "") == e["nota"]: bate = "bate com sem_ids"; break
        except Exception: pass
    print(f"{s}\t{t}\t{bate}\tPEDAÇOS COM ID: {tira}\n   PAINEL: {e['nota']}\n")
