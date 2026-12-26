"""RC6/CC17: confere TODOS os jogos vit_m/vit_v do pacote atual (e0e2d069) das 20 ligas antigas na linha da página da RSSSF
(fonte_id "rsssf:<pag>:<n>" = linha n, a partir de 0, do texto puro de rsssf_concacaf.texto, só leitura).
Para cada jogo: a linha da página tem "bt"/"lt" (ou "beat"/"lost to") entre os clubes, sem placar; o vencedor da página bate com
o vit_m/vit_v (pelo nome do clube, com o mando do pacote) e com a observação "vitória do X"; gols vazios; e não é W.O. de
verdade (w/o, awarded, dns, wp-lp na linha).
Uso: python -I revisao/RC6/CC17/conferir_vit.py > revisao/RC6/CC17/conferir_vit_saida.txt"""
import csv, re, sys, io, subprocess
from pathlib import Path
from collections import Counter
sys.path.insert(0, "coleta/comum-concacaf")
import rsssf_concacaf as R   # só a função texto() e chave()
sys.stdout.reconfigure(encoding="utf-8")

S = ["mex-1", "crc-1", "hon-1", "gua-1", "slv-1", "pan-1", "jam-1", "tri-1", "hai-1", "sur-1", "cuw-1", "dom-1", "cub-1",
     "guy-1", "pur-1", "lca-1", "atg-1", "vin-1", "usa-1", "can-1"]
cache = {}


def pagina(slug, pag):
    if (slug, pag) not in cache:
        fs = sorted(Path(f"data/coleta/{slug}/rsssf").glob(f"{pag}.htm*"))
        cache[(slug, pag)] = R.texto(fs[0]) if fs else None
    return cache[(slug, pag)]


def parecido(nome_pag, nome_pac):
    a, b = set(R.chave(nome_pag).split()), set(R.chave(nome_pac).split())
    return bool(a & b) or R.chave(nome_pag)[:4] == R.chave(nome_pac)[:4]


TOK = re.compile(r"\s(bt|lt|beat|lost to|w|l)\s", re.I)
tot = Counter()
prob = []
for s in S:
    n = list(csv.DictReader(open(f"data/coleta/{s}/pacote/partidas.csv", encoding="utf-8")))
    ant = {j["id"]: j for j in csv.DictReader(io.StringIO(subprocess.run(
        ["git", "show", f"a66277554:data/coleta/{s}/pacote/partidas.csv"], capture_output=True).stdout.decode("utf-8")))}
    for j in n:
        if j["resultado_especial"] not in ("vit_m", "vit_v"):
            continue
        tot[(s, "total")] += 1
        a = ant.get(j["id"])
        if not a or a["resultado_especial"] != "wo" or (a["mandante"], a["visitante"]) != (j["mandante"], j["visitante"]):
            prob.append((s, j, "não era 'wo' com os mesmos clubes no pacote de a66277554")); continue
        if j["gols_mandante"] or j["gols_visitante"]:
            prob.append((s, j, "tem gols")); continue
        m = re.match(r"rsssf:([^:]+):(\d+)", j["fonte_id"])
        L = pagina(s, m.group(1)) if m else None
        if not L:
            prob.append((s, j, "página não achada")); continue
        k = int(m.group(2))
        lin = L[k] if k < len(L) else ""
        viz = " | ".join(L[max(0, k - 1):k + 3])
        if re.search(r"\b\d{1,2}\s*-\s*\d{1,2}\b", lin.split("[")[0]):
            prob.append((s, j, f"a linha tem placar: {lin!r}")); continue
        if re.search(r"w/o|walk|award|\bawd\b|\bdns\b|wp\s*-\s*lp|lp\s*-\s*wp|forfeit|did not (show|turn)", lin, re.I):
            prob.append((s, j, f"a linha parece W.O. de verdade: {lin!r}")); continue
        t = TOK.search(" " + lin.split("[")[0] + " ")
        if not t:
            prob.append((s, j, f"sem bt/lt na linha: {lin!r} (viz: {viz!r})")); continue
        esq, dir_ = (" " + lin.split("[")[0] + " ")[:t.start()].strip(), (" " + lin.split("[")[0] + " ")[t.end():].strip()
        dir_ = re.split(r"\s{2,}", dir_)[0]
        esq = re.split(r"\s{2,}", esq)[-1]
        venc_pag = esq if t.group(1).lower() in ("bt", "beat", "w") else dir_
        perd_pag = dir_ if venc_pag is esq else esq
        venc_pac = j["mandante"] if j["resultado_especial"] == "vit_m" else j["visitante"]
        perd_pac = j["visitante"] if j["resultado_especial"] == "vit_m" else j["mandante"]
        ok_nome = parecido(venc_pag, venc_pac) and parecido(perd_pag, perd_pac)
        trocado = parecido(venc_pag, perd_pac) and parecido(perd_pag, venc_pac) and not ok_nome
        mo = re.search(r"vitória do (.+?) sem placar", j["observacao"])
        ok_obs = bool(mo) and mo.group(1) == venc_pac
        tot[(s, "mando trocado pelo pacote")] += (R.chave(esq) and parecido(esq, j["visitante"]) and not parecido(esq, j["mandante"]))
        if trocado:
            prob.append((s, j, f"VENCEDOR TROCADO: página {lin!r}")); continue
        if not ok_obs:
            prob.append((s, j, f"obs não diz o vencedor do resultado: {j['observacao']!r}")); continue
        if not ok_nome:
            tot[(s, "nome a conferir à mão")] += 1
            print(f"  [à mão] {s} {j['temporada']} {j['data'] or '-'} {j['mandante']} x {j['visitante']} {j['resultado_especial']} | "
                  f"página: {lin.strip()!r}")
            continue
        tot[(s, "ok")] += 1
print()
for s in S:
    if tot[(s, "total")]:
        print(f"{s}: {tot[(s, 'total')]} vit_m/vit_v; ok automático {tot[(s, 'ok')]}; à mão {tot[(s, 'nome a conferir à mão')]}; "
              f"mando do pacote diferente da ordem da página {tot[(s, 'mando trocado pelo pacote')]}")
print(f"TOTAL {sum(v for (s, k), v in tot.items() if k == 'total')}; ok {sum(v for (s, k), v in tot.items() if k == 'ok')}; "
      f"problemas {len(prob)}")
for s, j, p in prob:
    print(f"  PROBLEMA {s} {j['temporada']} {j['data'] or '-'} {j['mandante']} x {j['visitante']} {j['resultado_especial']} "
          f"{j['fonte_id']}: {p}")
