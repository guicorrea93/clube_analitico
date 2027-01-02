"""BR33: páginas da RSSSF (518a58421) que falam de isentos ("bye", "byes", "exempt", "isento", "dispensad", "enter(ed) in the
second"); para cada uma, diz se a detecção do isento (isentos_518a584.txt) vê algum isento na edição. Saída: byes.txt."""
import re, html, subprocess, sys
sys.stdout.reconfigure(encoding="utf-8")
REV = "518a58421"
UFS = "ac al am ap ba ce df es go ma mg ms mt pa pb pe pi pr rj rn ro rr rs sc se sp to".split()
det = {}
for l in open("revisao/RC6/BR33/isentos_518a584.txt", encoding="utf-8"):
    s, t = l.split()[0], l.split(" alcance")[0].split(" ", 1)[1]
    det.setdefault((s, t), []).append(l.strip())
out = open("revisao/RC6/BR33/byes.txt", "w", encoding="utf-8")
for uf in UFS:
    nomes = subprocess.run(["git", "ls-tree", "--name-only", f"{REV}:data/coleta/bra-{uf}-1/rsssfbrasil/"], capture_output=True, text=True).stdout.split()
    for n in nomes:
        m = re.match(rf"{uf}(\d{{4}})", n)
        if not m: continue
        b = subprocess.run(["git", "show", f"{REV}:data/coleta/bra-{uf}-1/rsssfbrasil/{n}"], capture_output=True).stdout
        try: t = b.decode("utf-8")
        except UnicodeDecodeError: t = b.decode("latin-1")
        t = html.unescape(re.sub(r"<[^>]+>", "", t))
        hits = [l.strip() for l in t.splitlines() if re.search(r"(?i)\bbyes?\b|exempt|isent[oa]s?\b|dispensad|entra(m)? (só )?na segunda|enter(ed)? (in|at) the second", l)]
        if hits:
            k = (f"bra-{uf}-1", m.group(1))
            out.write(f"{k[0]} {k[1]} ({n}): {'ISENTO VISTO' if k in det else 'NENHUM ISENTO VISTO'} | " + " // ".join(h[:100] for h in hits[:3]) + "\n")
out.close()
