"""BR35: bases do site de hoje (518a58421 para as 28 recarregadas no 19c20a34; bra-serie-c e bra-pi-1 em f0a64d701; bra-se-1 em
6121ddd97) e leitura dos pacotes por commit. ATUAL = dfaa0825b; PREV = 518a58421 (o que a revisão viu)."""
import csv, io, subprocess
ATUAL = "dfaa0825b"
PREV = "518a58421"
SITE = {}
for s in "ac al am ap ba ce df es go ma mg ms mt pa pb pe pr rj rn ro rr rs sc sp to".split(): SITE[f"bra-{s}-1"] = PREV
for s in ["bra-sp-2", "bra-serie-d", "bra-copa-do-brasil"]: SITE[s] = PREV
SITE["bra-serie-c"] = "f0a64d701"; SITE["bra-pi-1"] = "f0a64d701"; SITE["bra-se-1"] = "6121ddd97"
LIGAS = sorted(SITE)
_cache = {}
def show(c, slug, arq):
    k = (c, slug, arq)
    if k not in _cache:
        r = subprocess.run(["git", "show", f"{c}:data/coleta/{slug}/pacote/{arq}"], capture_output=True)
        _cache[k] = list(csv.DictReader(io.StringIO(r.stdout.decode("utf-8")))) if r.returncode == 0 else []
    return _cache[k]
