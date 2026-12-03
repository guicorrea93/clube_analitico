"""Revisão SAB: download educado com cache (data/cache/revisao/SAB/). Uso: python -I revisao/SAB/baixar.py <url> [<url>...]
Imprime o caminho do arquivo guardado. 1 pedido a cada 2,5 s; 429 -> espera 45 s e tenta de novo (3 vezes)."""
import hashlib, os, re, sys, time, urllib.request, urllib.error

PASTA = "data/cache/revisao/SAB"
UA = "clube-analitico-revisao/1.0 (uso pessoal)"


def caminho(url: str) -> str:
    base = re.sub(r"[^A-Za-z0-9._-]+", "_", url.split("://", 1)[-1])[:120]
    return os.path.join(PASTA, base + "_" + hashlib.md5(url.encode()).hexdigest()[:8])


def baixar(url: str) -> str:
    os.makedirs(PASTA, exist_ok=True)
    p = caminho(url)
    if os.path.exists(p):
        return p
    for tent in range(4):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": UA})
            with urllib.request.urlopen(req, timeout=60) as r:
                dados = r.read()
            open(p, "wb").write(dados)
            time.sleep(2.5)
            return p
        except urllib.error.HTTPError as e:
            if e.code == 429 and tent < 3:
                time.sleep(45)
                continue
            print(f"ERRO {e.code} {url}", file=sys.stderr)
            time.sleep(2.5)
            return ""
        except Exception as e:  # noqa
            print(f"ERRO {e} {url}", file=sys.stderr)
            time.sleep(2.5)
            return ""
    return ""


if __name__ == "__main__":
    for u in sys.argv[1:]:
        print(baixar(u))
