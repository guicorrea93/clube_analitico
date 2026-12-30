# RC6/OC13 (cópia do OC12 sobre 7eba611be): jogos das ligas regionais da nzl-2 (2000-2005) sem data no pacote 7d95b2cfd cujo confronto (mesmo mando e placar)
# aparece na página da temporada (fora da seção da Chatham Cup) com data, por um casamento frouxo de nomes (cada palavra
# do nome curto é prefixo da palavra do nome longo). Só leitura. python -I revisao/RC6/OC12/oc12_nzl2_sobra.py
import csv, io, re, subprocess, sys
from pathlib import Path
sys.path.insert(0, str(Path("coleta/comum-oceania").resolve()))
import rsssf_oce
from collections import Counter
txt = subprocess.run(["git","show","7eba611be:data/coleta/nzl-2/pacote/partidas.csv"],capture_output=True).stdout.decode("utf-8-sig")
ps = [p for p in csv.DictReader(io.StringIO(txt)) if p["fase"] == "Ligas regionais" and p["temporada"].isdigit() and 2000 <= int(p["temporada"]) <= 2005]
AB = {"utd": "united", "rov": "rovers", "chch": "christchurch", "nthn": "northern", "uni": "university", "tech": "technical", "w": "wanderers", "u": "united", "sub": "suburbs"}
def toks(n): return rsssf_oce.chave(n).split()
def casa(curto, longo):
    a, b = toks(curto), toks(longo)
    if not a or len(a) > len(b): return False
    return all(b[i].startswith(x) or AB.get(x, "#") == b[i] for i, x in enumerate(a))
out = []; cnt = Counter(); semd = Counter()
for ano in range(2000, 2006):
    pag = Path(f"data/coleta/nzl-1/rsssf/nz{ano%100:02d}.html")
    ls = rsssf_oce.texto(pag)
    sc = rsssf_oce.secao_chatham(ls)
    if sc: ls[sc[0]:sc[1]] = [""] * (sc[1]-sc[0])
    js, _ = rsssf_oce.ler(ls, ano)
    js = [j for j in js if j.gm is not None and j.data]
    for p in ps:
        if p["temporada"] != str(ano) or p["data"]: continue
        semd[ano] += 1
        hit = [j for j in js if (j.gm, j.gv) == (int(p["gols_mandante"] or -1), int(p["gols_visitante"] or -1))
               and (casa(j.mandante, p["mandante"]) or casa(p["mandante"], j.mandante))
               and (casa(j.visitante, p["visitante"]) or casa(p["visitante"], j.visitante))]
        if hit:
            cnt[ano] += 1
            out.append(f"{p['id']} {p['grupo']}: {p['mandante']} {p['gols_mandante']}-{p['gols_visitante']} {p['visitante']}  <- " +
                       "; ".join(f"l.{j.linha+1} r{j.rodada} {j.data} '{j.mandante} {j.gm}-{j.gv} {j.visitante}'" for j in hit))
res = [f"sem data no pacote por ano: {dict(semd)}", f"com jogo datado na página (casamento frouxo): {dict(cnt)} total {sum(cnt.values())}"] + out
Path("revisao/RC6/OC13/oc13_nzl2_sobra_saida.txt").write_text("\n".join(res), encoding="utf-8")
print("\n".join(res[:2])); print("\n".join(l for l in out if re.match(r"(2000-0056|2000-0448|2001-0016|2000-0005|2000-0497) ", l)))
