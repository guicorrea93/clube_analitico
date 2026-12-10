# RC5/EU2: nome da ESPN fora de ordem ("Da Silva Muniz Liedson") ao lado do nome usual ("Liédson") no mesmo clube
import sys; sys.stdout.reconfigure(encoding="utf-8")
import csv, collections, unicodedata, re, io, subprocess
def k(n):
    return re.sub(r"[^a-z]", "", unicodedata.normalize("NFKD", n).encode("ascii", "ignore").decode().lower())
for slug in sys.argv[1:]:
    for rot, txt in (("03/12", subprocess.run(["git", "show", f"fd10782e:data/coleta/{slug}/pacote/gols.csv"], capture_output=True).stdout.decode("utf-8")),
                     ("agora", open(f"data/coleta/{slug}/pacote/gols.csv", encoding="utf-8").read())):
        c = collections.Counter()
        for r in csv.DictReader(io.StringIO(txt)):
            if r["jogador"]:
                c[(r["clube"], r["jogador"])] += 1
        por = collections.defaultdict(dict)
        for (cl, j), n in c.items():
            por[cl][j] = n
        achados = []
        for cl, js in por.items():
            curtos = {k(j): j for j in js if len(j.split()) == 1}
            for j, n in js.items():
                t = j.split()
                if len(t) >= 2 and k(t[-1]) in curtos and curtos[k(t[-1])] != j:
                    achados.append((cl, j, n, curtos[k(t[-1])], js[curtos[k(t[-1])]]))
        print(f"### {slug} ({rot}): {len(achados)}")
        if rot == "agora":
            for a in sorted(achados):
                print("   ", a)
