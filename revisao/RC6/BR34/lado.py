"""BR34: para conferir à mão contra a página: a ordem do pacote 518a58421 e as tabelas "finais" da página (título com
Final standings / Overall / Final table / Classificação final ou geral), as duas ÚLTIMAS. Uso: lado.py uf ano [uf ano...]"""
import csv, html, io, re, subprocess, sys
sys.stdout.reconfigure(encoding="utf-8")
PASTA = {"tablesae": "abcde", "tablesfq": "fghijklmnopq", "tablesr": "r", "tablessz": "stuvwxyz"}
RX = re.compile(r"(?i)final stand|overall|final table|final classif|classifica[cç][aã]o (final|geral)|final division|tabble|final standing")


def show(rev, c):
    r = subprocess.run(["git", "show", f"{rev}:{c}"], capture_output=True)
    return list(csv.DictReader(io.StringIO(r.stdout.decode("utf-8")))) if r.returncode == 0 else []


a = sys.argv[1:]
for uf, t in zip(a[::2], a[1::2]):
    ls = sorted([l for l in show("518a58421", f"data/coleta/bra-{uf}-1/pacote/classificacao_final.csv") if l["temporada"] == t],
                key=lambda l: int(l["posicao"]))
    print(f"==== {uf.upper()} {t} pacote ({ls[0]['fonte'][:45]}): " + " | ".join(f"{l['posicao']} {l['clube']} {l['jogos']}J {l['pontos']}p" for l in ls))
    try:
        b = open(f"data/coleta/bra-{uf}-1/rsssfbrasil/{uf}{t}.htm", "rb").read()
    except FileNotFoundError:
        print("   (sem página)"); continue
    try:
        x = b.decode("utf-8")
    except UnicodeDecodeError:
        x = b.decode("latin-1")
    x = re.sub(r"(?i)<br\b[^>]*>", "\n", x)
    L = html.unescape(re.sub(r"<[^>]+>", "", x)).replace("\r", "").expandtabs(8).splitlines()
    ks = [k for k, l in enumerate(L) if RX.search(l)]
    for k in ks[-2:]:
        bloco = []
        for l in L[k:k + 40]:
            if not l.strip() and sum(bool(re.search(r'\d', y)) for y in bloco) > 3:
                break
            if l.strip():
                bloco.append(l.rstrip())
        print(f"   --- linha {k} de {len(L)}\n   " + "\n   ".join(bloco))
