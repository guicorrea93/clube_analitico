"""BR26: bases do site de hoje (30/12, depois do ca38f178) e leitura dos pacotes por commit."""
import csv, io, subprocess
ATUAL = "596e7d9d7"
PREV = "8e11eb4a8"
F0 = "f0a64d701"
SITE = {}
for s in "ac al ap ce df es go ms mt pb pe pi pr rj ro rr sp to".split(): SITE[f"bra-{s}-1"] = F0
for s in ["bra-sp-2", "bra-serie-c", "bra-serie-d", "bra-copa-do-brasil"]: SITE[s] = F0
for s in "am ba ma mg pa rs sc se".split(): SITE[f"bra-{s}-1"] = "6121ddd97"
SITE["bra-rn-1"] = "dfd9b513"
LIGAS = sorted(SITE)
_cache = {}
def show(c, slug, arq):
    k = (c, slug, arq)
    if k not in _cache:
        r = subprocess.run(["git", "show", f"{c}:data/coleta/{slug}/pacote/{arq}"], capture_output=True)
        _cache[k] = list(csv.DictReader(io.StringIO(r.stdout.decode("utf-8")))) if r.returncode == 0 else []
    return _cache[k]
