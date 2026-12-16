"""RC6 AF4: mostra o título de seção mais próximo acima de uma linha (linha sem espaço inicial, sem placar) e a linha.
Uso: python -I revisao/RC6/AF4/secao.py <slug> <pagina>:<linha> [...]"""
import re
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from ver import texto  # noqa: E402
RAIZ = Path(__file__).resolve().parents[3]
sys.stdout.reconfigure(encoding="utf-8")
slug = sys.argv[1]
for alvo in sys.argv[2:]:
    pag, n = alvo.split(":")
    n = int(n)
    ls = texto(RAIZ / "data/coleta" / slug / "rsssf" / f"{pag}.html")
    tit = [l.strip() for l in ls[:n] if re.match(r"^[A-Z][A-Za-z0-9 '\-/()]+$", l.strip() or "x") and
           not re.search(r"\s\d+-\d+\s|\sdrw\s|\sbt\s|\slt\s", l) and len(l.strip()) > 3]
    print(f"{alvo}: {' > '.join(tit[-4:])} || {ls[n].strip()[:80]}")
