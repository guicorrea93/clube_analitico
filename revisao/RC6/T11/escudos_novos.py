"""RC6/T11: RC5-335. Escudos que entraram de 5a862453 para 6691e064 (ESC de cada painel/dados/<slug>.js): clube, competição,
arquivo, o hash do arquivo (sha256 do webp de painel/escudos em 6691e064) e o nome/id do ogol do clubes.csv do pacote (quando
houver). Também: o mesmo arquivo (ou o mesmo conteúdo) usado por 2+ clubes diferentes em todas as 178, e se os 3 tirados
(Sportivo Acassuso, Amical Club, AS Taravao AC) têm escudo em alguma. Só leitura.
Uso: python -I -X utf8 revisao/RC6/T11/escudos_novos.py SAIDA -> SAIDA/escudos_novos.tsv e revisao/RC6/T11/escudos_novos.txt"""
import json, subprocess, sys, os, hashlib, collections, csv, io
S = sys.argv[1]
def P(rev, s):
    r = subprocess.run(["git", "show", f"{rev}:painel/dados/{s}.js"], capture_output=True)
    if r.returncode: return None
    t = r.stdout.decode("utf-8"); return json.loads(t[t.index("=") + 1:].strip().rstrip(";"))
def blob(rev, p): return subprocess.run(["git", "show", f"{rev}:{p}"], capture_output=True).stdout
sl = [f.split("/")[-1][:-3] for f in subprocess.run(["git", "ls-tree", "--name-only", "6691e064", "painel/dados/"], capture_output=True, text=True).stdout.split()]
os.makedirs(os.path.join(S, "esc"), exist_ok=True)
linhas = []; usos = collections.defaultdict(set); hashes = {}
for s in sl:
    B = P("6691e064", s); A = P("5a862453", s) or {}
    ea = A.get("ESC", {}); eb = B.get("ESC", {})
    r = subprocess.run(["git", "show", f"6691e064:data/coleta/{s}/pacote/clubes.csv"], capture_output=True)
    cl = {x.get("nome") or x.get("clube"): x for x in csv.DictReader(io.StringIO(r.stdout.decode("utf-8")))} if r.returncode == 0 else {}
    for c, f in eb.items():
        arq = f.split("?")[0]
        if arq not in hashes:
            b = blob("6691e064", "painel/" + arq); hashes[arq] = hashlib.sha256(b).hexdigest()[:12]
            if c not in ea: open(os.path.join(S, "esc", arq.split("/")[-1]), "wb").write(b)
        usos[arq].add(c); usos["H:" + hashes[arq]].add(c)
        if c not in ea:
            x = cl.get(c, {})
            linhas.append((s, c, arq, hashes[arq], x.get("cidade", ""), x.get("nomes_fonte", "") or x.get("fonte", "")))
with open(os.path.join(S, "escudos_novos.tsv"), "w", encoding="utf-8") as o:
    for l in linhas: o.write("\t".join(l) + "\n")
out = open("revisao/RC6/T11/escudos_novos.txt", "w", encoding="utf-8")
out.write(f"escudos novos: {len(linhas)} em {len({l[0] for l in linhas})} competições; clubes distintos {len({l[1] for l in linhas})}\n")
out.write(f"por competição: {dict(collections.Counter(l[0] for l in linhas))}\n")
dup = {k: v for k, v in usos.items() if len(v) > 1}
out.write(f"arquivo ou conteúdo usado por 2+ nomes de clube (todas as 178): {len(dup)}\n")
for k, v in sorted(dup.items()): out.write(f"  {k}\t{sorted(v)}\n")
for c in ("Sportivo Acassuso", "Amical Club", "AS Taravao AC"):
    out.write(f"tirado {c}: {[s for s in sl if c in (P('6691e064', s).get('ESC') or {})]}\n")
out.close(); print(open("revisao/RC6/T11/escudos_novos.txt", encoding="utf-8").read()[:6000])
