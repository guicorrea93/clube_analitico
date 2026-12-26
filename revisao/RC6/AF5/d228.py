"""D-228: confere o "data entre" de cada jogo com o cabeçalho da página da RSSSF (texto da página baixada pela coleta)."""
import sys, re, html, os, collections, random
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pac import ler, RAIZ
slug = sys.argv[1]
MES = {m: i+1 for i, m in enumerate("Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split())}
cache = {}
sys.path.insert(0, os.path.join(RAIZ, "coleta", "comum-africa")); sys.path.insert(0, os.path.join(RAIZ, "coleta", slug))
import importlib; _lr = importlib.import_module("ler_rsssf")
def linhas(pag):
    if pag not in cache:
        cache[pag] = _lr.linhas(pag); return cache[pag]
        t = open(os.path.join(RAIZ, "data", "coleta", slug, "rsssf", pag + ".html"), encoding="latin-1").read()
        t = re.sub(r"<[^>]+>", "", t); t = html.unescape(t)
        cache[pag] = t.split("\n")
    return cache[pag]
P = ler(slug, "partidas")
res = collections.Counter(); ruins = []
for p in P:
    m = re.search(r"data entre (\d\d)/(\d\d)/(\d{4}) e (\d\d)/(\d\d)/(\d{4})", p["observacao"])
    if not m: continue
    fid = re.search(r"rsssf:(\w+):(\d+)", p["fonte_id"])
    if not fid: res["sem fonte_id"] += 1; continue
    pag, n = fid.group(1), int(fid.group(2))
    ls = linhas(pag)
    # procura, da linha do jogo para cima, um colchete com mês e um intervalo
    achou = None
    for k in range(n, max(-1, n - 60), -1):
        if k >= len(ls): continue
        s = ls[k]
        if re.search(r"\d+-\d+|w-l|l-w|tie|ppd|n/p", re.sub(r"\[[^\]]*\]", "", s)) or k == n: continue
        for mm in re.finditer(r"\[([^\]]*)\]", s):
            txt = mm.group(1)
            if re.search(r"(Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)\w*\.? ?\d", txt):
                achou = (k, txt); break
        if achou: break
    d1 = (int(m.group(2)), int(m.group(1))); d2 = (int(m.group(5)), int(m.group(4)))
    if not achou:
        res["sem cabeçalho achado"] += 1; ruins.append((p, "?", "")); continue
    txt = achou[1]
    # o primeiro intervalo do texto
    iv = re.search(r"(Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)\w*\.? (\d+)\s*(?:-|or|,|/)\s*(?:(Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)\w*\.? )?(\d+)", txt)
    if iv:
        a = (MES[iv.group(1)], int(iv.group(2))); b = (MES[iv.group(3) or iv.group(1)], int(iv.group(4)))
        ok = (a == d1 and b == d2)
        res["bate" if ok else "difere"] += 1
        if not ok: ruins.append((p, txt, f"{a}->{b}"))
    else:
        res["cabeçalho sem intervalo"] += 1; ruins.append((p, txt, ""))
print(slug, dict(res))
for p, txt, x in ruins[:40]:
    print("  ", p["temporada"], p["fonte_id"].split()[0], p["mandante"], "x", p["visitante"], "|", re.search(r"data entre [^(]*", p["observacao"]).group(0), "| cab:", txt, x)
# 2ª passada: jogo COM data cujo cabeçalho é um intervalo (a D-228 deixaria sem data)
falta = []
for p in P:
    if not p["data"] or "data entre" in p["observacao"]: continue
    fid = re.search(r"rsssf:(\w+):(\d+)", p["fonte_id"])
    if not fid or not fid.group(1).startswith(("ivo", "lib")): continue
    pag, n = fid.group(1), int(fid.group(2)); ls = linhas(pag)
    if n < len(ls) and re.search(r"\[[^\]]*(Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)", ls[n]): continue   # data do próprio jogo
    for k in range(n - 1, max(-1, n - 60), -1):
        s = ls[k]
        if re.search(r"\d+-\d+|\bw-l\b|\bl-w\b|\btie\b|\bdrw\b", re.sub(r"\[[^\]]*\]", "", s)): continue
        mm = re.search(r"\[([^\]]*(Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)[^\]]*)\]", s)
        if mm:
            if re.search(r"(Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)\w*\.? \d+\s*(-|or|,)\s*\d", mm.group(1)):
                falta.append((p["temporada"], p["data"], p["mandante"], p["visitante"], p["fonte_id"].split()[0], mm.group(1), p["observacao"][:60]))
            break
print("jogos com data sob cabeçalho de intervalo:", len(falta))
for f in falta[:25]: print("   ", f)
