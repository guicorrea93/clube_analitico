"""RC6 AF4 (16/12, cópia do RC5/AF2): jogos do pacote cuja data veio de um cabeçalho de data que fica ACIMA de um rótulo sem data (ex.: "Postponed
Matches", "Moved Matches [inferred, ...]", "[dates unknown]", "Inferred Results [...; Apr/May]", "Semifinals",
"Second Replay [May ?]"): a data herdada provavelmente não é a do jogo. Pacote atual das 7 ligas do grupo AF2.
Uso: python -I revisao/RC6/AF4/rotulo_herda.py  -> revisao/RC6/AF4/rotulo_herda.txt
"""
import collections
import csv
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from ver import texto  # noqa: E402

RAIZ = Path(__file__).resolve().parents[3]
SLUGS = ["rsa-1", "nga-1", "tan-1", "mli-1", "cmr-1", "cod-1", "gha-1", "mar-1"]
MES = r"(jan|feb|mar|apr|may|jun|jul|aug|sep|oct|nov|dec)[a-z]*\.?\s*\d"
ROT = re.compile(r"postponed|moved|re-?scheduled|unknown|inferred results|replay|semi-?finals?\b|^\s*finals?\b|"
                 r"play-?offs?\b|later|other (matches|results)|unplayed|\[date\?\]|\?\s*\]", re.I)
JOGO = re.compile(r"\s(\d+-\d+|bt|lt|drw|awd|ppd|-|---|n/p|w/o|abd)\s", re.I)


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    out = []
    for slug in SLUGS:
        pa = list(csv.DictReader(open(RAIZ / "data/coleta" / slug / "pacote/partidas.csv", encoding="utf-8-sig")))
        cache = {}
        achados = []
        for p in pa:
            if not p["data"]:
                continue
            m = re.match(r"rsssf:([\w-]+):(\d+)", p["fonte_id"])
            if not m:
                continue
            pag, n = m.group(1), int(m.group(2))
            if pag not in cache:
                h = RAIZ / "data/coleta" / slug / "rsssf" / f"{pag}.html"
                cache[pag] = texto(h) if h.exists() else []
            ls = cache[pag]
            # sobe até a linha que tem data; guarda os rótulos sem data no caminho
            rot = None
            for k in range(n - 1, max(-1, n - 60), -1):
                l = ls[k].strip()
                if not l or l.startswith("[") and re.search(r"\]$", l) and re.search(MES, l, re.I) is None and \
                        not ROT.search(l):
                    continue
                tem_data = re.search(MES, l, re.I)
                if tem_data and not re.search(r"\?\s*\]", l):
                    break
                if JOGO.search(" " + l + " ") and not ROT.search(l):
                    continue   # outro jogo
                if ROT.search(l) and not JOGO.search(" " + l + " "):
                    rot = l
                    break
            if rot:
                achados.append((p["temporada"], p["data"], p["mandante"], p["visitante"], f"{pag}:{n}", rot[:60]))
        out.append(f"== {slug}: {len(achados)} jogos com data herdada por cima de rótulo sem data")
        por = collections.Counter((a[0], a[5]) for a in achados)
        for (t, r), c in sorted(por.items()):
            ex = next(a for a in achados if a[0] == t and a[5] == r)
            out.append(f"    {t}: {c} jogos sob '{r}' (ex.: {ex[2]} x {ex[3]} em {ex[1]}, {ex[4]})")
    # resumo: só os rótulos SEM mês (os "[Feb 28?]" são a data provável da página e ficam fora; linhas de autores também)
    res = ["", "== RESUMO: rótulos sem mês ('[later]', '[date unknown]', '[date?]', 'Moved Matches', 'Postponed Matches', "
           "'Semifinals'...)"]
    cur = None
    soma = collections.Counter()
    for l in out:
        if l.startswith("== "):
            cur = l.split()[1].rstrip(":")
        m = re.match(r"\s+(\S+): (\d+) jogos sob '(.*)' \(ex\.", l)
        if m and not re.search(r"(jan|feb|mar|apr|may|jun|jul|aug|sep|oct|nov|dec)", m.group(3), re.I) and not re.search(r"\d+,|\(\d\)|, \?", m.group(3)):
            soma[cur] += int(m.group(2))
            res.append(f"    {cur} {l.strip()}")
    res.append(f"    total por liga: {dict(soma)}")
    out += res
    txt = "\n".join(out)
    (Path(__file__).parent / "rotulo_herda.txt").write_text(txt, encoding="utf-8")
    print(txt)


if __name__ == "__main__":
    main()
