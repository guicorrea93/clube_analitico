"""RC6 AF4 (cópia do RC5/AF2, 16/12; com cod-1): linhas de jogo "A  drw  B" (empate sem placar) das páginas da RSSSF guardadas, e se o pacote tem o jogo
(fonte_id página:linha). Uso: python -I revisao/RC6/AF4/drw.py"""
import csv, re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from ver import texto
RAIZ = Path(__file__).resolve().parents[3]
sys.stdout.reconfigure(encoding="utf-8")
RX = re.compile(r"^\S.*?\S\s{2,}drw\s+[A-Za-z].*$")
for slug in ["rsa-1", "nga-1", "tan-1", "mli-1", "cmr-1", "cod-1", "gha-1", "mar-1"]:
    ids = set()
    for p in csv.DictReader(open(RAIZ / "data/coleta" / slug / "pacote/partidas.csv", encoding="utf-8-sig")):
        for f in p["fonte_id"].split():
            ids.add(f)
    falta = []
    tot = 0
    for h in sorted((RAIZ / "data/coleta" / slug / "rsssf").glob("*.html")):
        for i, l in enumerate(texto(h)):
            if RX.match(l) and len(re.findall(r"\b(drw|bt|lt|xxx|\d+-\d+)\b", l)) == 1:
                tot += 1
                if f"rsssf:{h.stem}:{i}" not in ids:
                    falta.append(f"{h.stem}:{i} {l.strip()}")
    print(f"== {slug}: {tot} linhas 'drw'; fora do pacote: {len(falta)}")
    for x in falta[:40]:
        print("   ", x)
