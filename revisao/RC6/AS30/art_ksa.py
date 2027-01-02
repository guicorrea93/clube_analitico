"""ksa-1: artilheiros do pacote (commit) x 'Top scorers by season' da Wikipédia en (Saudi_Pro_League, pasta da coleta)."""
import csv, io, re, subprocess, sys, unicodedata
RAIZ = r"C:\Users\guilhermecorrea\Downloads\Gui\GitHub\clube_analitico"
sys.stdout.reconfigure(encoding="utf-8")
c = sys.argv[1]
t = open(RAIZ + r"\data\coleta\ksa-1\wikipedia\en_spl.txt", encoding="utf-8").read()
i = t.find("===Top scorers by season==="); j = t.find("\n==", i + 30)
bloco = t[i:j]
linhas = bloco.split("\n|-")
def limpa(s):
    s = re.sub(r"\[\[(?:[^|\]]*\|)?([^\]]*)\]\]", r"\1", s); s = re.sub(r"\{\{[^}]*\}\}", "", s); s = re.sub(r"<[^>]+>", "", s)
    return re.sub(r"'''?", "", s).strip()
def norm(s):
    s = unicodedata.normalize("NFKD", s); return "".join(ch for ch in s if not unicodedata.combining(ch)).lower()
wiki = []
for l in linhas:
    cel = [limpa(x) for x in re.split(r"\n\||\|\|", l) if x.strip()]
    if cel and re.match(r"\d{4}", cel[0]):
        wiki.append(cel)
A = list(csv.DictReader(io.StringIO(subprocess.run(["git", "show", f"{c}:data/coleta/ksa-1/pacote/artilheiros.csv"], cwd=RAIZ, capture_output=True).stdout.decode("utf-8"))))
for a in A:
    ini = a["temporada"][:4]
    w = [x for x in wiki if x[0].startswith(ini) or x[0].replace("–", "-").startswith(ini)]
    txt = " | ".join(" ; ".join(x) for x in w)
    sob = a["jogador"].split()[-1]
    ok = norm(sob) in norm(txt) and a["gols"] in txt
    print(("OK  " if ok else "DIF ") + f"{a['temporada']} {a['jogador']} {a['gols']} [{a['fonte'][:40]}] || wiki: {txt[:160]}")
