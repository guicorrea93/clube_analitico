"""Revisão PAR2: baixa páginas para o cache data/cache/revisao/PAR2/ (1 pedido a cada 2 s, sem baixar de novo, 429 = espera).
Uso: python -I revisao/PAR2/baixar.py <nome_arquivo> <url>"""
import sys, time, pathlib, urllib.request, urllib.error
CACHE = pathlib.Path("data/cache/revisao/PAR2")
CACHE.mkdir(parents=True, exist_ok=True)
UA = "clube-analitico-revisao/1.0 (uso pessoal)"
STAMP = CACHE / ".ultimo"


def baixar(nome: str, url: str, ua: str = UA) -> pathlib.Path:
    dest = CACHE / nome
    if dest.exists() and dest.stat().st_size > 0:
        return dest
    for tentativa in range(4):
        if STAMP.exists():
            espera = 2.2 - (time.time() - STAMP.stat().st_mtime)
            if espera > 0:
                time.sleep(espera)
        STAMP.touch()
        req = urllib.request.Request(url, headers={"User-Agent": ua, "Accept-Language": "es,en;q=0.8"})
        try:
            with urllib.request.urlopen(req, timeout=40) as r:
                dest.write_bytes(r.read())
                return dest
        except urllib.error.HTTPError as e:
            if e.code == 429:
                time.sleep(45)
                continue
            print("HTTP", e.code, url, file=sys.stderr)
            return dest
        except Exception as e:  # noqa: BLE001
            print("erro", e, url, file=sys.stderr)
            time.sleep(5)
    return dest


if __name__ == "__main__":
    args = sys.argv[1:]
    for k in range(0, len(args), 2):
        p = baixar(args[k], args[k + 1])
        print(p, p.stat().st_size if p.exists() else "-")
