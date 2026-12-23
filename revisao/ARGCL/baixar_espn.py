"""Baixa da ESPN (placar por intervalo de datas) a copa da liga (arg.copa_lpf) e a Supercopa (arg.supercopa) para
data/cache/revisao/ARGCL/espn/<liga>_<ini>_<fim>.json (cache; 1 pedido a cada 2 s).
Uso: python revisao/ARGCL/baixar_espn.py <liga> <AAAAMMDD-ini> <AAAAMMDD-fim>"""
import json, sys, time, urllib.request
from pathlib import Path
RAIZ = Path(__file__).resolve().parents[2]
UA = {"User-Agent": "clube-analitico-revisao/1.0 (uso pessoal)"}
liga, ini, fim = sys.argv[1:4]
arq = RAIZ / "data/cache/revisao/ARGCL/espn" / f"{liga}_{ini}_{fim}.json"
arq.parent.mkdir(parents=True, exist_ok=True)
if not arq.exists():
    url = f"https://site.api.espn.com/apis/site/v2/sports/soccer/{liga}/scoreboard?dates={ini}-{fim}&limit=1000"
    for t in range(3):
        try:
            b = urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=60).read(); break
        except urllib.error.HTTPError as e:
            if e.code == 429: time.sleep(45); continue
            raise
    arq.write_bytes(b); time.sleep(2)
j = json.loads(arq.read_bytes())
print(liga, ini, fim, len(j.get("events", [])))
