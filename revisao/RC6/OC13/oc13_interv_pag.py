# RC6/OC13: pela página. Todo intervalo com "?" nas páginas RSSSF da Oceania ("[Mar 2,3?]", "[Apr 19-21?]",
# "between Jan 24 and Feb 21?"): os jogos do pacote (mesma página no fonte_id) com a nota "data entre <d1> e <d2>/<mm>"
# têm "data incerta"? Só leitura. python -I revisao/RC6/OC13/oc13_interv_pag.py
import csv, io, re, subprocess, sys
from collections import defaultdict
from pathlib import Path
sys.path.insert(0, str(Path("coleta/comum-oceania").resolve()))
import rsssf_oce
SL = "asa-1 asa-2 asa-copa cok-1 cok-copa fij-1 fij-2 fij-copa kir-1 ncl-1 ncl-2 ncl-copa nzl-1 nzl-2 nzl-copa png-1 sam-1 sam-2 sam-copa sol-1 sol-copa tah-1 tah-2 tah-copa tga-1 tga-2 tga-copa tuv-1 tuv-copa van-1 van-2".split()
MES = {m: i + 1 for i, m in enumerate("Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split())}
rows = defaultdict(list)   # página -> linhas do pacote
for s in SL:
    t = subprocess.run(["git","show",f"origin/main:data/coleta/{s}/pacote/partidas.csv"],capture_output=True).stdout.decode("utf-8-sig")
    for p in csv.DictReader(io.StringIO(t)):
        for m in re.finditer(r"rsssf:([A-Za-z0-9_-]+):\d+", p["fonte_id"]): rows[m[1]].append((s, p))
rx = re.compile(r"(?:between\s+)?\b(Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)[a-z]*\.?\s+(\d{1,2})\s*(?:[-,/&]|\band\b|\bor\b|\bto\b)\s*(?:(Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)[a-z]*\.?\s+)?(\d{1,2})\s*\?")
out = []
vistos = set()
for f in sorted(Path("data/coleta").glob("*/rsssf/*.htm*")):
    if f.parent.parent.name not in SL or f.stem in vistos: continue
    vistos.add(f.stem)
    ls = rsssf_oce.texto(f)
    for i, l in enumerate(ls):
        for m in rx.finditer(l):
            if "[" not in l: continue
            m1 = MES[m[1]]; m2 = MES[m[3]] if m[3] else m1
            alvo = f"data entre {int(m[2])}" + (f"/{m1:02d}" if m2 != m1 else "") + f" e {int(m[4])}/{m2:02d}"
            js = [(s, p) for s, p in rows.get(f.stem, []) if alvo in p["observacao"]]
            com = sum("data incerta" in p["observacao"] for _, p in js)
            out.append(f"{'OK ' if com == len(js) else 'FALTA'} {f.stem} l.{i+1} {l.strip()[:70]!r} -> {alvo}: {len(js)} jogos, {com} com 'data incerta'"
                       + ("" if com == len(js) else " | sem: " + ", ".join(f"{s} {p['id']}" for s, p in js if "data incerta" not in p["observacao"])))
Path("revisao/RC6/OC13/oc13_interv_pag_saida.txt").write_text("\n".join(out), encoding="utf-8")
print("\n".join(out))
