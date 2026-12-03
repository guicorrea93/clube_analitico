"""Lê painel/dados/<slug>.js (JSON depois de 'window.DADOS_COMP = ')."""
import json, re
from pathlib import Path
RAIZ = Path(__file__).resolve().parents[2]
def carregar(slug):
    t = (RAIZ / "painel" / "dados" / f"{slug}.js").read_text(encoding="utf-8")
    i = t.index("=") + 1
    t = t[i:].strip()
    if t.endswith(";"): t = t[:-1]
    return json.loads(t)
def comps():
    h = (RAIZ / "painel" / "index.html").read_text(encoding="utf-8")
    return json.loads(re.search(r'const COMPS = (\[.*?\]);\n', h).group(1))
