"""Pacote (edicoes x classificacao_final) x banco x painel (local e site): campeão, vice, edições, jogos.
Uso: python -I revisao/BRB/consistencia.py [--site]"""
import json, sys, urllib.request
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import comum

site = "--site" in sys.argv
con = comum.db()
out = []
for slug in comum.SLUGS:
    ed = comum.pacote(slug, "edicoes")
    cf = comum.pacote(slug, "classificacao_final")
    pj = comum.pacote(slug, "partidas")
    pl = comum.painel(slug)
    if site:
        arq = comum.RAIZ / "data" / "cache" / "revisao" / "BRB" / ("site_" + slug + ".js")
        if not arq.exists():
            req = urllib.request.Request("https://clubeanalitico.pages.dev/dados/%s.js" % slug,
                                         headers={"User-Agent": "clube-analitico-revisao/1.0 (uso pessoal)"})
            arq.write_bytes(urllib.request.urlopen(req, timeout=60).read())
        s = arq.read_text(encoding="utf-8")
        ps = json.loads(s[s.index("=") + 1:].strip().rstrip(";"))
        out.append("%s: site == local? %s" % (slug, ps == pl))
    ped = {e["ano"]: e for e in pl["ED"]}
    cid = con.execute("select competicao_id from competicao where slug=?", (slug,)).fetchone()[0]
    nbd = con.execute("select count(*) from edicao where competicao_id=?", (cid,)).fetchone()[0]
    jbd = con.execute("select count(*) from partida join edicao using(edicao_id) where competicao_id=?", (cid,)).fetchone()[0]
    out.append("== %s: pacote %d edições, %d jogos; banco %d edições, %d jogos; painel ED %d, EDS %d" % (
        slug, len(ed), len(pj), nbd, jbd, len(pl["ED"]), len(pl["EDS"])))
    por = {}
    for r in cf:
        por.setdefault(r["temporada"], []).append(r)
    for e in ed:
        t = e["temporada"]
        tab = sorted(por.get(t, []), key=lambda r: int(r["posicao"]))
        sit_c = [r["clube"] for r in tab if r["situacao"] == "campeao"]
        sit_v = [r["clube"] for r in tab if r["situacao"] == "vice"]
        p = ped.get(int(t[:4]), {})
        prob = []
        if tab:
            if tab[0]["clube"] != e["campeao"] and e["campeao"]:
                prob.append("1º da tabela %s != campeão %s" % (tab[0]["clube"], e["campeao"]))
            if e["vice"] and sit_v != [e["vice"]]:
                prob.append("situacao vice %s != vice %s" % (sit_v, e["vice"]))
            if e["campeao"] and e["campeao"] not in sit_c:
                prob.append("situacao campeao %s" % sit_c)
        if p:
            if p.get("campeao") != (e["campeao"] or None):
                prob.append("painel campeão %s" % p.get("campeao"))
            if (p.get("vice") or "") != e["vice"]:
                prob.append("painel vice %s" % p.get("vice"))
        else:
            prob.append("edição fora do painel ED")
        if prob:
            out.append("  %s: %s" % (t, "; ".join(prob)))
Path(__file__).with_name("saida_consistencia.txt").write_text("\n".join(out) + "\n", encoding="utf-8")
print("\n".join(out))
