"""BR33: linhas de jogo das páginas da RSSSF (518a58421) com 'anulad' / 'annulled' / 'void' na linha, e se o jogo (data) está
no pacote 518a58421 (partidas.csv). Saída: anulados.txt."""
import csv, io, re, html, subprocess, sys
sys.stdout.reconfigure(encoding="utf-8")
REV = "518a58421"
UFS = "ac al am ap ba ce df es go ma mg ms mt pa pb pe pi pr rj rn ro rr rs sc se sp to".split()
MES = {m: i + 1 for i, m in enumerate("jan fev mar abr mai jun jul ago set out nov dez".split())}
MES.update({m: i + 1 for i, m in enumerate("jan feb mar apr may jun jul aug sep oct nov dec".split())})
def git(c, b=False):
    r = subprocess.run(["git", "show", f"{REV}:{c}"], capture_output=True)
    return r.stdout if b else r.stdout.decode("utf-8", "replace")
out = open("revisao/RC6/BR33/anulados.txt", "w", encoding="utf-8")
for uf in UFS:
    nomes = subprocess.run(["git", "ls-tree", "--name-only", f"{REV}:data/coleta/bra-{uf}-1/rsssfbrasil/"], capture_output=True, text=True).stdout.split()
    ps = list(csv.DictReader(io.StringIO(git(f"data/coleta/bra-{uf}-1/pacote/partidas.csv"))))
    for n in nomes:
        m = re.match(rf"{uf}(\d{{4}})", n)
        if not m: continue
        ano = m.group(1)
        b = git(f"data/coleta/bra-{uf}-1/rsssfbrasil/{n}", True)
        try: t = b.decode("utf-8")
        except UnicodeDecodeError: t = b.decode("latin-1")
        t = html.unescape(re.sub(r"<[^>]+>", "", t))
        for l in t.splitlines():
            if not re.search(r"(?i)anulad|annull|\bvoid\b", l): continue
            if not re.search(r"\d+\s*-\s*\d+", l): continue
            d = re.search(r"(\d{1,2})[/.\- ]([A-Za-z]{3}|\d{1,2})", l)
            data = ""
            if d:
                mm = MES.get(d.group(2).lower()[:3]) if not d.group(2).isdigit() else int(d.group(2))
                if mm: data = f"{ano}-{mm:02d}-{int(d.group(1)):02d}"
            noped = [p for p in ps if p["temporada"].startswith(ano) and p["data"] == data] if data else []
            sc = re.search(r"(\d+)\s*-\s*(\d+)", l)
            hit = [p for p in noped if (p["gols_mandante"], p["gols_visitante"]) == sc.groups()]
            out.write(f"bra-{uf}-1 {n} | {l.strip()[:110]} | data {data or '?'} | no pacote com o placar: "
                      + ("; ".join(f"{p['id']} {p['mandante']} {p['gols_mandante']}-{p['gols_visitante']} {p['visitante']} [{p['fase']}] obs={p['observacao'][:40]!r}" for p in hit) or "não") + "\n")
out.close()
