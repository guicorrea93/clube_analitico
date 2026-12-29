"""RC6/T11: item 7. Dicas de jogo sem placar (EDS.sp[4]) com parêntese aberto nas 178 do 6691e064, por competição, e as
mesmas observações em partidas.csv do pacote: no commit carregado (dfd9b513 para o Brasil) e no main (origin/main), para
saber se o texto vem assim do pacote ou se o painel corta. Só leitura. Uso: python -I -X utf8 revisao/RC6/T11/parenteses_sp.py"""
import json, subprocess, csv, io, collections
def P(s):
    t = subprocess.run(["git", "show", f"6691e064:painel/dados/{s}.js"], capture_output=True).stdout.decode("utf-8")
    return json.loads(t[t.index("=") + 1:].strip().rstrip(";"))
def pac(rev, s):
    r = subprocess.run(["git", "show", f"{rev}:data/coleta/{s}/pacote/partidas.csv"], capture_output=True)
    return list(csv.DictReader(io.StringIO(r.stdout.decode("utf-8")))) if r.returncode == 0 else []
sl = [f.split("/")[-1][:-3] for f in subprocess.run(["git", "ls-tree", "--name-only", "6691e064", "painel/dados/"], capture_output=True, text=True).stdout.split()]
desb = lambda x: bool(x) and x.count("(") != x.count(")")
tot = collections.Counter(); igual = collections.Counter(); main = collections.Counter(); pac_d = collections.Counter()
for s in sl:
    D = P(s); n = sum(desb(r[4]) for e in D["EDS"] for r in (e.get("sp") or []) if len(r) > 4)
    if not n: continue
    tot[s] = n
    obs_c = {x["observacao"] for x in pac("dfd9b513", s)}
    obs_m = [x["observacao"] for x in pac("origin/main", s)]
    pac_d[s] = sum(desb(o) for o in obs_c)
    main[s] = sum(desb(o) for o in obs_m)
    igual[s] = sum(r[4] in obs_c for e in D["EDS"] for r in (e.get("sp") or []) if len(r) > 4 and desb(r[4]))
    print(f"{s}\tno painel {n}\tiguais ao pacote dfd9b513 {igual[s]}\tdesbalanceadas no pacote dfd9b513 {pac_d[s]}\tno pacote do main {main[s]}")
print(f"total painel {sum(tot.values())}; iguais ao pacote {sum(igual.values())}; pacote dfd9b513 {sum(pac_d.values())}; pacote main {sum(main.values())}")
