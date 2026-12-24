"""RC6 / CC6: sur-1, 'Top Final Table' das páginas x posições do pacote (achado novo de 1971).
Uso (da raiz): python -I revisao/RC6/CC6/sur_top_final.py   Saída: revisao/RC6/CC6/sur_top_final_saida.txt"""
import csv, os, re, sys
from collections import Counter, defaultdict
from pathlib import Path
RAIZ = os.getcwd()
sys.path.insert(0, os.path.join(RAIZ, "coleta", "comum-concacaf"))
import rsssf_concacaf as R  # noqa: E402
P = Path(RAIZ, "data", "coleta", "sur-1")
temp = defaultdict(Counter)
for p in csv.DictReader(open(P / "pacote" / "partidas.csv", encoding="utf-8")):
    m = re.match(r"rsssf:([^:]+):", p["fonte_id"])
    if m:
        temp[m.group(1)][p["temporada"]] += 1
cls = defaultdict(dict)
for c in csv.DictReader(open(P / "pacote" / "classificacao_final.csv", encoding="utf-8")):
    cls[c["temporada"]][c["posicao"]] = c["clube"]
out = []
for f in sorted((P / "rsssf").glob("suri*.html")):
    ls = R.texto(f)
    for i, l in enumerate(ls):
        if not re.match(r"^\s*Top Final Table", l):
            continue
        ent = []
        for t in ls[i + 1:i + 16]:
            m = re.match(r"^\s*(\d{1,2})\.\s*([A-Za-z][^\d]*?)\s*(?:\d.*)?$", t)
            if m:
                ent.append((m.group(1), m.group(2).strip(), bool(re.search(r"\d+\s*-\s*\d+", t))))
            elif ent and not t.strip():
                break
        t = temp[f.stem].most_common(1)[0][0] if temp[f.stem] else "?"
        for pos, nome, nums in ent:
            pac = cls.get(t, {}).get(pos, "")
            ok = R.chave(nome).split()[0][:4] in R.chave(pac).replace(".", "") or R.chave(nome)[:4] in R.chave(pac).replace(".", "")
            out.append(f"{f.stem} -> {t}: {pos}.{nome}{' (com números)' if nums else ''} | pacote {pos}º {pac!r} {'ok' if ok else '<== DIFERENTE'}")
open(os.path.join(RAIZ, "revisao", "RC6", "CC6", "sur_top_final_saida.txt"), "w", encoding="utf-8").write("\n".join(out) + "\n")
print("\n".join(x for x in out if "DIFERENTE" in x))
