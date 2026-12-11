"""RC5/T3: mesma conferência do altos_comparar.py, mas nos dados do painel (painel/dados/<slug>.js = site, HEAD c208f36f)
e em TODAS as edições citadas por id (sem o limite de 8 telas): campeão/vice/3º (ED) e tabela (EDS.tab) x pacote.
Uso: python -I revisao/RC5/T3/altos_dados.py > revisao/RC5/T3/altos_dados.txt"""
import csv, json, re, sys, unicodedata
from collections import defaultdict
sys.stdout.reconfigure(encoding="utf-8")
alvos = json.load(open("revisao/RC5/T3/altos_alvos.json", encoding="utf-8"))
def norm(s):
    s = unicodedata.normalize("NFD", s or "").encode("ascii", "ignore").decode().lower()
    return re.sub(r"[^a-z0-9]+", " ", s).strip()
def dados(slug):
    t = open(f"painel/dados/{slug}.js", encoding="utf-8").read()
    return json.loads(t[t.index("=") + 1:].strip().rstrip(";"))
for aid, v in alvos.items():
    slug = v["slug"]; d = dados(slug); b = f"data/coleta/{slug}/pacote/"
    ed = {r["temporada"]: r for r in csv.DictReader(open(b + "edicoes.csv", encoding="utf-8"))}
    cf = defaultdict(list)
    for r in csv.DictReader(open(b + "classificacao_final.csv", encoding="utf-8")): cf[r["temporada"]].append(r)
    eds = {e["id"]: e for e in d["EDS"]}
    tot = 0; dif = []
    for e in v["eds"]:
        x = eds[e]; pe = ed.get(e, {}); linhas = sorted(cf.get(e, []), key=lambda r: int(r["posicao"]))
        # ED: lista do pódio da História (mesma ordem de EDS)
        i = list(eds).index(e); h = d["ED"][i] if i < len(d["ED"]) else {}
        p3 = next((r["clube"] for r in linhas if r["posicao"] == "3"), "")
        for rot, a, bb in (("campeão", h.get("campeao"), pe.get("campeao")), ("vice", h.get("vice"), pe.get("vice")), ("3º", h.get("terceiro"), p3)):
            if norm(a) != norm(bb): dif.append(f"{e} {rot}: painel={a} pacote={bb}")
        tab = x.get("tab") or []
        for k in range(max(len(tab), len(linhas))):
            ta = tab[k] if k < len(tab) else None; pk = linhas[k] if k < len(linhas) else None
            if not ta or not pk: dif.append(f"{e} linha {k+1}: painel={ta[:2] if ta else '-'} pacote={(pk['posicao'], pk['clube']) if pk else '-'}"); continue
            if norm(ta[0]) != norm(pk["clube"]) or (pk["jogos"] and str(ta[2]) != pk["jogos"]):
                dif.append(f"{e} {k+1}º painel={ta[0]} {ta[2]}j pacote={pk['posicao']}º {pk['clube']} {pk['jogos']}j")
        tot += 1
    print(f"{aid}\t{slug}\t{tot} edições\t{len(dif)} diferenças" + ("\t" + " | ".join(dif[:8]) if dif else ""))
