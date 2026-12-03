"""Campeão e vice de cada edição: pacote x banco x painel x Futebol Nacional. Uso: python -I revisao/BRB/campeoes.py"""
import json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import comum

fn = json.loads((Path(__file__).with_name("fn_resumo.json")).read_text(encoding="utf-8"))
con = comum.db()
out = []
for slug, uf in comum.SLUGS.items():
    ed = comum.pacote(slug, "edicoes")
    pain = {(e["ano"], e.get("t")): e for e in comum.painel(slug)["ED"]}
    fnl = {}
    for r in fn[uf]["linhas"]:
        fnl.setdefault(r["temporada"][:4], []).append(r)
    # banco
    cid = con.execute("select competicao_id from competicao where slug=?", (slug,)).fetchone()[0]
    bdc = {}
    for t, nome in con.execute("""select e.temporada, c.nome from classificacao_final cf join edicao e using(edicao_id)
            join clube c using(clube_id) where e.competicao_id=? and cf.situacao='campeao'""", (cid,)):
        bdc.setdefault(t, []).append(nome)
    bco = {}
    for t, nome in con.execute("""select e.temporada, c.nome from edicao_co_campeao x join edicao e using(edicao_id)
            join clube c using(clube_id) where e.competicao_id=?""", (cid,)):
        bco.setdefault(t, []).append(nome)
    out.append("== %s (%d edições no pacote; FN %d linhas)" % (slug, len(ed), len(fn[uf]["linhas"])))
    anos_pac = set()
    for e in ed:
        t = e["temporada"]; anos_pac.add(t[:4])
        f = fnl.get(t[:4], [])
        fc = " / ".join(x["campeao"] for x in f); fv = " / ".join(x["vice"] for x in f)
        p = pain.get((int(t[:4]), None)) or {}
        flag = []
        if f and comum.chave(e["campeao"]) not in [comum.chave(x["campeao"]) for x in f]:
            flag.append("CAMP")
        if f and e["vice"] and comum.chave(e["vice"]) not in [comum.chave(x["vice"]) for x in f]:
            flag.append("VICE")
        if p.get("campeao") != e["campeao"]:
            flag.append("PAINEL-C")
        if (p.get("vice") or "") != (e["vice"] or ""):
            flag.append("PAINEL-V")
        bd = sorted(bdc.get(t, [])); 
        out.append("%s %-4s | pac: %s / %s%s | bd: %s co %s | FN: %s / %s [%s] %s" % (
            t, e.get("oficial") or "", e["campeao"], e["vice"], (" co:" + e["co_campeao"]) if e["co_campeao"] else "",
            bd, bco.get(t, []), fc, fv, " ".join(x["status"][:12] for x in f), " ".join(flag)))
    for a, f in sorted(fnl.items()):
        if a not in anos_pac:
            out.append("FN tem e o pacote não: %s %s" % (a, [(x["temporada"], x["campeao"], x["vice"], x["status"]) for x in f]))
Path(__file__).with_name("saida_campeoes.txt").write_text("\n".join(out) + "\n", encoding="utf-8")
print("ok")
