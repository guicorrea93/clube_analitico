"""Revisão VAN2/SAM2/ASA2/TGA2 (23/12/2026): baixa calendários de edições do ogol com o leitor da coleta
(coleta/comum-oceania/ogol.py, só importado), trocando o download pelo da revisão (User-Agent da revisão, 1 pedido a cada
2,5 s, cache em data/cache/revisao/<P>/). Grava <P>/ogol_<id>.csv. Uso (raiz): python -I revisao/VAN2/ogol_calendarios.py VAN2 <id> [<id>...]"""
import csv, sys, time, urllib.request, urllib.error
from pathlib import Path
sys.stdout.reconfigure(encoding='utf-8')
sys.path.insert(0, str(Path('coleta/comum-oceania').resolve()))
import ogol
UA = {'User-Agent': 'clube-analitico-revisao/1.0 (uso pessoal)'}
_u = [0.0]
def pegar(url, destino=None, espera=2.5, **kw):
    if destino is not None and destino.exists():
        return destino.read_bytes()
    for t in range(4):
        falta = 2.5 - (time.time() - _u[0])
        if falta > 0: time.sleep(falta)
        _u[0] = time.time()
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=45) as r:
                b = r.read()
            if destino is not None: destino.write_bytes(b)
            return b
        except urllib.error.HTTPError as e:
            if e.code == 404: return None
            time.sleep(45 if e.code == 429 else 5)
        except Exception:
            time.sleep(5)
    return None
ogol.pegar = pegar
P = sys.argv[1]
cache = Path(f'data/cache/revisao/{P}'); cache.mkdir(parents=True, exist_ok=True)
for ed in sys.argv[2:]:
    js = ogol.calendario(int(ed), cache, 'ogol')
    with open(f'revisao/{P}/ogol_{ed}.csv', 'w', encoding='utf-8', newline='') as f:
        w = csv.DictWriter(f, fieldnames=['id', 'data', 'hora', 'mandante', 'visitante', 'mandante_id', 'visitante_id', 'gols_mandante', 'gols_visitante', 'resultado', 'fase', 'rodada', 'url'])
        w.writeheader(); w.writerows(js)
    print(ed, len(js), 'jogos', flush=True)
