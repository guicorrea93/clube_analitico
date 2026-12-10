# RC5 / OC: mostra as linhas da página RSSSF (mesmo texto() da coleta) ao redor de um fonte_id. Uso: slug pagina:linha ...
import sys
sys.path.insert(0, "coleta/comum-oceania")
from pathlib import Path
from rsssf_oce import texto
slug = sys.argv[1]
for a in sys.argv[2:]:
    pg, ln = a.split(":"); ln = int(ln)
    L = texto(Path(f"data/coleta/{slug}/rsssf/{pg}.html"))
    print(f"--- {pg}:{ln}")
    for j in range(max(0, ln - 6), min(len(L), ln + 2)):
        print(f"{j:4d}{'>' if j==ln else ' '} {L[j]}")
