"""RC6 AF8: mostra a linha da página da RSSSF de um fonte_id ("rsssf:<pagina>:<linha>") com o contexto e o último
cabeçalho com colchetes acima. Uso: python -I revisao/RC6/AF8/ver_linha.py <slug> <pagina> <linha> [antes] [depois]"""
import sys
from pathlib import Path
RAIZ = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(RAIZ / "coleta" / "comum-africa"))
import rsssf_africa as r  # noqa: E402
sys.stdout.reconfigure(encoding="utf-8")
slug, pag, lin = sys.argv[1], sys.argv[2], int(sys.argv[3])
a = int(sys.argv[4]) if len(sys.argv) > 4 else 6
d = int(sys.argv[5]) if len(sys.argv) > 5 else 2
cands = list((RAIZ / "data" / "coleta" / slug / "rsssf").glob(pag + ".*"))
t = r.texto(cands[0])
for i in range(max(0, lin - a), min(len(t), lin + d + 1)):
    print(("=>" if i == lin else "  ") + f"{i:5} {t[i]}")
