"""RC6 AF4: para cada jogo que tinha data no pacote de 773deb0b e está sem data no atual, mostra o cabeçalho/rótulo
mais próximo acima dele na página da RSSSF (para conferir que o cabeçalho não tem dia). Só leitura.
Uso: python -I revisao/RC6/AF4/datas_sumidas.py [slug ...] -> revisao/RC6/AF4/datas_sumidas.txt
"""
import collections
import csv
import io
import re
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from ver import texto  # noqa: E402

RAIZ = Path(__file__).resolve().parents[3]
SLUGS = ["rsa-1", "nga-1", "tan-1", "mli-1", "cmr-1", "cod-1"]
JOGO = re.compile(r"^\s*\S.*?\s(\d+-\d+|bt|lt|drw|awd|ppd|-|---|n/p|w/o|abd|abd\.)\s+\S", re.I)
MES = re.compile(r"\b(jan|feb|mar|apr|may|jun|jul|aug|sep|oct|nov|dec)[a-z]*\.?\s*\d", re.I)


def ler(slug, rev=None):
    if rev:
        r = subprocess.run(["git", "show", f"{rev}:data/coleta/{slug}/pacote/partidas.csv"], cwd=RAIZ, capture_output=True)
        return list(csv.DictReader(io.StringIO(r.stdout.decode("utf-8-sig"))))
    return list(csv.DictReader(open(RAIZ / f"data/coleta/{slug}/pacote/partidas.csv", encoding="utf-8-sig")))


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    out = []
    for slug in sys.argv[1:] or SLUGS:
        a = {(p["temporada"], p["fonte_id"]): p for p in ler(slug, "773deb0b")}
        b = {(p["temporada"], p["fonte_id"]): p for p in ler(slug)}
        cache = {}
        cab = collections.Counter()
        linhas = []
        for k, y in b.items():
            x = a.get(k)
            if not x or not x["data"] or y["data"]:
                continue
            m = re.match(r"rsssf:([\w-]+):(\d+)", k[1])
            if not m:
                continue
            pag, n = m.group(1), int(m.group(2))
            if pag not in cache:
                h = RAIZ / "data/coleta" / slug / "rsssf" / f"{pag}.html"
                cache[pag] = texto(h) if h.exists() else []
            ls = cache[pag]
            rot = "?"
            for j in range(n - 1, max(-1, n - 80), -1):
                l = ls[j].strip()
                if not l or JOGO.match(ls[j]) or l.lower().startswith("group"):
                    continue
                rot = l[:70]
                break
            tem_mes = bool(MES.search(rot))
            cab[(y["temporada"], rot, tem_mes)] += 1
            linhas.append(f"    {y['temporada']} {x['data']} -> '' {y['mandante']} x {y['visitante']} {k[1]} | cabeçalho: {rot!r}"
                          f"{'  <<< TEM DIA' if tem_mes else ''}")
        out.append(f"== {slug}: {len(linhas)} jogos perderam a data; cabeçalhos:")
        for (t, r, tm), c in sorted(cab.items()):
            out.append(f"  {t}: {c} sob {r!r}{'  <<< TEM DIA (conferir)' if tm else ''}")
        out.extend(sorted(linhas))
    txt = "\n".join(out)
    (Path(__file__).parent / "datas_sumidas.txt").write_text(txt, encoding="utf-8")
    print("\n".join(l for l in out if not l.startswith("    ")))


if __name__ == "__main__":
    main()
