"""OC9: baixa algumas páginas de jogo da FTF (1 a cada 2,5 s) para data/cache/revisao/RC6/OC9/."""
import sys, time, urllib.request, urllib.error
from pathlib import Path
DEST = Path(__file__).resolve().parents[3] / "data" / "cache" / "revisao" / "RC6" / "OC9"
DEST.mkdir(parents=True, exist_ok=True)
for gid in sys.argv[1:]:
    req = urllib.request.Request(f"https://tps.ftf.pf/games/{gid}/", headers={"User-Agent": "clube-analitico-revisao/1.0 (uso pessoal)"})
    try:
        with urllib.request.urlopen(req, timeout=40) as r:
            b = r.read(); (DEST / f"{gid}.html").write_bytes(b); print(gid, r.status, len(b))
    except urllib.error.HTTPError as e:
        print(gid, "HTTP", e.code)
    except Exception as e:
        print(gid, "erro", e)
    time.sleep(2.5)
