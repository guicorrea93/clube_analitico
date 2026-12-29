# RC6 / OC11: o re.sub novo dos ler.py (a vírgula do "[Nov 18,19]") x o velho, linha a linha nas páginas da RSSSF em cache
# de cada liga: onde a troca muda a linha (para conferir se o pacote de asa-1, van-1 e van-2 devia mudar). Só leitura.
import glob, re, sys
from pathlib import Path
sys.path.insert(0, str(Path("coleta/comum-oceania").resolve()))
import rsssf_oce
VELHO = r"\[((?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)[a-z]* \d{1,2})(?:,[^\]]*)?\]"
_m = "(?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)[a-z]*"
NOVO = r"\[(" + _m + r" \d{1,2}(?:\s*[,/&-]\s*(?:" + _m + r" )?\d{1,2}\b)*)(?:,[^\]]*)?\]"
PAG = {"asa-1": "asa-1", "van-1": "van-1", "van-2": "van-1", "cok-1": "cok-1", "tga-1": "tga-1", "sam-1": "sam-1", "sol-1": "sol-1", "png-1": "png-1"}
for slug, pasta in PAG.items():
    n = 0
    for f in sorted(glob.glob(f"data/coleta/{pasta}/rsssf/*.html")):
        for i, l in enumerate(rsssf_oce.texto(Path(f))):
            a, b = re.sub(VELHO, r"[\1]", l), re.sub(NOVO, r"[\1]", l)
            if a != b:
                n += 1
                print(f"{slug} {Path(f).stem} l.{i}: {l.strip()[:70]!r} | velho {a.strip()[:40]!r} | novo {b.strip()[:40]!r}")
    print(f"== {slug}: {n} linhas mudam")
