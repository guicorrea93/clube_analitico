"""RC6 BR15: ano_fim das edições x ano do último jogo com data (a87cfb670). Só leitura."""
import csv, io, subprocess, sys
sys.stdout.reconfigure(encoding="utf-8")
def ler(rev, slug, arq):
    s = subprocess.run(["git", "show", f"{rev}:data/coleta/{slug}/pacote/{arq}"], capture_output=True).stdout.decode("utf-8")
    return list(csv.DictReader(io.StringIO(s)))
for slug in ["bra-ac-1", "bra-es-1", "bra-to-1", "bra-ap-1"]:
    ed = ler("a87cfb670", slug, "edicoes.csv"); ed0 = {e["temporada"]: e for e in ler("dfd9b513", slug, "edicoes.csv")}
    ps = ler("a87cfb670", slug, "partidas.csv")
    mx = {}; mn = {}
    for p in ps:
        if p["data"]:
            mx[p["temporada"]] = max(mx.get(p["temporada"], ""), p["data"]); mn[p["temporada"]] = min(mn.get(p["temporada"], "9"), p["data"])
    for e in ed:
        t = e["temporada"]; ult = mx.get(t, "")
        mudou = ed0.get(t, {}).get("ano_fim") != e["ano_fim"]
        erro = ult and ult[:4] != e["ano_fim"]
        if mudou or erro:
            print(slug, t, "ano_fim", ed0.get(t, {}).get("ano_fim"), "->", e["ano_fim"], "| 1º jogo", mn.get(t), "último", ult, "| ERRO" if erro else "")
