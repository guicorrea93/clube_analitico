"""RC6 AF4 (cópia do RC5/AF2, 16/12): RSA1-009 — para cada linha de revisao/AFB/datas_rejeitadas_saida.txt, a data do jogo no pacote atual x a data
do cabeçalho. Uso: python -I revisao/RC6/AF4/rsa1_009.py -> revisao/RC6/AF4/rsa1_009.txt"""
import csv, re, sys
from pathlib import Path
RAIZ = Path(__file__).resolve().parents[3]
MESES = {m: i for i, m in enumerate("jan feb mar apr may jun jul aug sep oct nov dec".split(), 1)}
sys.stdout.reconfigure(encoding="utf-8")
pac = {}
out, ok, nok = [], 0, 0
for l in open(RAIZ / "revisao/AFB/datas_rejeitadas_saida.txt", encoding="utf-8"):
    c = l.rstrip("\n").split("\t")
    if len(c) < 6:
        continue
    slug, temp, pl, cab, jogo = c[:5]
    if slug not in pac:
        pac[slug] = {}
        for p in csv.DictReader(open(RAIZ / "data/coleta" / slug / "pacote/partidas.csv", encoding="utf-8-sig")):
            for f in p["fonte_id"].split():
                pac[slug][f] = p
    p = pac[slug].get("rsssf:" + pl)
    m = re.search(r"(jan|feb|mar|apr|may|jun|jul|aug|sep|oct|nov|dec)[a-z.]*\s+(\d+)", cab, re.I)
    esperado = f"{MESES[m.group(1).lower()]:02d}-{int(m.group(2)):02d}" if m else "?"
    atual = p["data"] if p else "(jogo não achado)"
    bate = p is not None and atual[5:] == esperado
    ok += bate
    nok += not bate
    out.append(f"{'OK ' if bate else 'XX '} {slug} {temp} {pl} cab={cab.strip()[:40]!r} esperado=--{esperado} pacote={atual} {jogo}")
out.insert(0, f"bate: {ok}; não bate: {nok}")
(Path(__file__).parent / "rsa1_009.txt").write_text("\n".join(out), encoding="utf-8")
print("\n".join(out))
