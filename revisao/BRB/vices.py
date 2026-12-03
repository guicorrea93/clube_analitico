"""Campeão e vice: pacote x Wikipédia en x Futebol Nacional (resumo). Marca onde as duas fontes independentes
discordam do pacote. Uso: python -I revisao/BRB/vices.py"""
import json, re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import comum
AQUI = Path(__file__).resolve().parent
en = json.loads((AQUI / "wiki_en.json").read_text(encoding="utf-8"))
fn = json.loads((AQUI / "fn_resumo.json").read_text(encoding="utf-8"))
ALIAS = {  # chave -> chave canônica (mesmo clube)
    "guarany f": "guarany fortaleza", "guarany": "guarany fortaleza", "maguary": "maguari", "sc maguary": "maguari",
    "stella": "stela", "orion": "orion", "atletico goianiense": "atletico", "vila nova": "vila nova",
    "atletico cearense": "uniclinic", "guarani j": "guarani juazeiro", "juazeiro": "guarani juazeiro",
    "brasil": "blumenau", "palmeiras": "blumenau", "comerciario": "criciuma", "peri ferroviario": "pery ferroviario",
    "fluminense s": "fluminense salvador", "internacional": "internacional cricket", "athletico s": "santos dumont",
    "associacao": "aa bahia", "aab": "aa bahia", "bahiano tenis": "bahiano tenis", "fluminense feira": "fluminense",
    "atletico alagoinhas": "atletico", "flamengo recife": "flamengo", "sc flamengo": "flamengo",
    "juventus rs": "juventus rio sul", "juventus": "juventus rio sul", "iris": "iris",
    "ferroviario": "ferroviario", "usina ceara": "usina ceara", "conquista": "conquista",
}


def k(n):
    c = comum.chave(n)
    c = re.sub(r"\s*\d+$", "", c)
    return ALIAS.get(c, c)


out = []
for slug, uf in comum.SLUGS.items():
    out.append("== " + slug)
    fnl = {}
    for r in fn[uf]["linhas"]:
        fnl.setdefault(r["temporada"][:4], []).append(r)
    for e in comum.pacote(slug, "edicoes"):
        a = e["temporada"][:4]
        ec = [re.sub(r"\s*\(\d+\)$", "", x[1]) for x in en[slug].get(a, [])[:1]]
        ev = [x[2] for x in en[slug].get(a, [])[:1] if len(x) > 2]
        f = fnl.get(a, [])
        fc = f[0]["campeao"] if len(f) == 1 else None
        fv = f[0]["vice"] if len(f) == 1 else None
        msg = []
        for rot, pac, en_, fn_ in (("campeão", e["campeao"], ec[0] if ec else None, fc), ("vice", e["vice"], ev[0] if ev else None, fv)):
            if not pac:
                continue
            ruim_en = en_ is not None and k(en_) != k(pac) and "tie" not in en_.lower()
            ruim_fn = fn_ is not None and fn_ != "-" and "Dividido" not in fn_ and k(fn_) != k(pac)
            if ruim_en or ruim_fn:
                msg.append("%s pac=%s en=%s fn=%s %s" % (rot, pac, en_, fn_, "**AMBAS**" if ruim_en and ruim_fn else ""))
        if msg:
            out.append("  %s: %s" % (e["temporada"], " | ".join(msg)))
(AQUI / "saida_vices.txt").write_text("\n".join(out) + "\n", encoding="utf-8")
print("\n".join(out))
