"""SA9: D-228 nas ligas ven-1/ven-2/ven-3 do commit: para cada jogo da RSSSF, o colchete de data mais próximo acima da linha
(ou na própria linha); conta os jogos com data cujo colchete é um intervalo ("[Aug 15-16]"). Uso: python -I ... <dir_SA9>"""
import csv, sys, re, collections
from pathlib import Path
sys.path.insert(0, "coleta/comum-sulamerica")
sys.stdout.reconfigure(encoding="utf-8")
import rsssf_sul
D = sys.argv[1]
PAG = {}
def pag(nome):
    if nome not in PAG:
        p = next((q for q in Path("data/coleta").glob(f"*/rsssf/{nome}.html")), None)
        PAG[nome] = rsssf_sul.texto(p) if p else None
    return PAG[nome]
COL = re.compile(r"\[[^\]]*\]")
for slug in ("ven-1", "ven-2", "ven-3"):
    n = c = 0; ex = collections.Counter(); amostra = []
    for r in csv.DictReader(open(f"{D}/novo/{slug}/partidas.csv", encoding="utf-8")):
        if not r["fonte_id"].startswith("rsssf:"): continue
        _, nome, ln = r["fonte_id"].split(":")[:3]
        L = pag(nome)
        if not L: continue
        i = int(re.match(r"[0-9]+", ln).group())
        achou = None
        for k in range(i, max(i - 40, -1), -1):
            l = L[k] if k < len(L) else ""
            for b in COL.findall(l):
                ok, _ = rsssf_sul.intervalo(b)
                if ok or rsssf_sul.achar_data(b):
                    achou = (k, b, ok); break
            if achou: break
        if not achou: continue
        n += 1
        if achou[2] and r["data"]:
            c += 1; ex[r["temporada"]] += 1
            if len(amostra) < 6: amostra.append((r["temporada"], r["mandante"], r["visitante"], r["data"], achou[1], nome, achou[0]))
    print(slug, "jogos RSSSF com colchete achado:", n, "| com data sob intervalo:", c, dict(ex))
    for a in amostra: print("   ", a)
