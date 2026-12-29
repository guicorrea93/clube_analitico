import sys
from pathlib import Path
sys.path.insert(0, str(Path("coleta/comum-oceania").resolve()))
import rsssf_oce, glob
stem, a, b = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
f = glob.glob(f"data/coleta/*/rsssf/{stem}.html")[0]
ls = rsssf_oce.texto(Path(f))
for i in range(a, min(b, len(ls))): print(i, ls[i])
