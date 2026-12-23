"""RC6/SA6: nomes_fonte do clubes.csv das copas (8c2778dd x atual): o que entrou e saiu, por clube, e se a troca é só o
prefixo da fonte (rsssf: -> wikipedia:) com o mesmo nome e os mesmos anos. Confere também, para cada "wikipedia:<nome>:<anos>",
se há jogo da Wikipédia do clube nesses anos. Uso: PYTHONIOENCODING=utf-8 python -I revisao/RC6/SA6/nomes_fonte.py slug ..."""
import csv, io, subprocess, sys, re
from collections import Counter, defaultdict
def anos(s):
    out = set()
    for p in s.split(","):
        if "-" in p:
            a, b = p.split("-"); out |= set(range(int(a), int(b) + 1))
        elif p:
            out.add(int(p))
    return out
for slug in sys.argv[1:]:
    r = subprocess.run(["git", "show", f"8c2778dd:data/coleta/{slug}/pacote/clubes.csv"], capture_output=True)
    ant = {c["clube"]: set(c["nomes_fonte"].split("|")) - {""} for c in csv.DictReader(io.StringIO(r.stdout.decode("utf-8")))}
    atu = {c["clube"]: set(c["nomes_fonte"].split("|")) - {""} for c in csv.DictReader(open(f"data/coleta/{slug}/pacote/clubes.csv", encoding="utf-8"))}
    ps = list(csv.DictReader(open(f"data/coleta/{slug}/pacote/partidas.csv", encoding="utf-8")))
    wjog = defaultdict(set)
    for p in ps:
        if p["fonte"].startswith("Wiki"):
            a = int(p["temporada"][:4])
            wjog[p["mandante"]].add(a); wjog[p["visitante"]].add(a)
    so_prefixo = outros = 0
    linhas = []
    for c in sorted(set(ant) | set(atu)):
        x, y = ant.get(c, set()), atu.get(c, set())
        if x == y:
            continue
        sai, ent = x - y, y - x
        norm = lambda s: {re.sub(r"^(rsssf|wikipedia):", "", t) for t in s}
        if c in ant and c in atu and norm(x) == norm(y):
            so_prefixo += 1
        else:
            outros += 1
            linhas.append(f"  {c}: saiu {sorted(sai)} | entrou {sorted(ent)}")
    ruins = []
    for c, ns in atu.items():
        for t in ns:
            if t.startswith("wikipedia:"):
                _, nome, an = t.split(":", 2)
                falta = anos(an) - wjog[c]
                if falta:
                    ruins.append(f"  {c}: {t} sem jogo da Wikipédia em {sorted(falta)}")
    print(f"== {slug}: clubes com nomes_fonte mudados: só o prefixo {so_prefixo}, outras mudanças {outros}; "
          f"'wikipedia:' sem jogo da Wikipédia no ano: {len(ruins)}")
    print("\n".join(linhas[:30]))
    print("\n".join(ruins[:15]))


# 2ª conferência: cada clube-ano com jogo de uma fonte tem um nome dessa fonte cujo intervalo cobre o ano
def cobre(slug):
    atu = {c["clube"]: [t.split(":", 2) for t in c["nomes_fonte"].split("|") if t.count(":") >= 2]
           for c in csv.DictReader(open(f"data/coleta/{slug}/pacote/clubes.csv", encoding="utf-8"))}
    falta = Counter()
    ex = []
    for p in csv.DictReader(open(f"data/coleta/{slug}/pacote/partidas.csv", encoding="utf-8")):
        f = "wikipedia" if p["fonte"].startswith("Wiki") else "rsssf" if p["fonte"].startswith("RSSSF") else None
        if not f:
            continue
        a = int(p["temporada"][:4])
        for c in (p["mandante"], p["visitante"]):
            if not any(t[0] == f and a in anos(t[2]) for t in atu.get(c, [])):
                falta[f] += 1
                if len(ex) < 8:
                    ex.append(f"{c} {a} ({f})")
    print(f"   cobertura {slug}: clube-jogo sem nome da fonte no ano: {dict(falta)} {ex}")
for slug in sys.argv[1:]:
    cobre(slug)
