"""RC6/T21 (02/01/2027; novo): ESC/COR de cada painel/dados/<slug>.js antes (A) e depois (B). Para cada nome que saiu do
ESC ou do COR, todos os caminhos JSON (fora ESC/COR) onde ele aparece em A e em B, como valor ou como chave, e se algum
caminho é "lugar de clube" numa regra independente e larga (PART, ARTC, ARTCOB, CJV, VIT, ED campeao/vice/terceiro/co/cov,
EDS tab/rb/ac/xj/sp/art/artof/gol/pd/po/pun/inc/..., CUR m/v/clube...). Também: nomes que estão em lugar de clube em B,
tinham escudo em A e não têm em B (perda). Só leitura. Uso: python -I -X utf8 revisao/RC6/T21/esc_clubes.py SAIDA [A B]"""
import json, subprocess, sys, collections, os, re
S = sys.argv[1]; A_, B_ = (sys.argv[2], sys.argv[3]) if len(sys.argv) > 3 else ("6164b6fbf", "5e06f2ecc")
def P(rev, slug):
    r = subprocess.run(["git", "show", f"{rev}:painel/dados/{slug}.js"], capture_output=True)
    if r.returncode: return None
    s = r.stdout.decode("utf-8"); return json.loads(s[s.index("=") + 1:].strip().rstrip(";"))
def walk(x, path, out):
    if isinstance(x, dict):
        for k, v in x.items():
            out[k].add("/".join(path + ["{chave}"])); walk(v, path + [k if not k.isdigit() else "*"], out)
    elif isinstance(x, list):
        for i, v in enumerate(x): walk(v, path + [str(i) if path and path[-1] == "*" else "*"], out)
    elif isinstance(x, str): out[x].add("/".join(path))
# caminho "genérico" -> lugar de clube?  (TX é HTML/texto; CONF, EDP, nota, nome, grupos, disputa: não são clube)
NAO = re.compile(r"^(TX|CONF|EDP)(/|$)|/(nota|nome|t|id|grupos|disputa|comp|nof)$|^EDS/\*/(grupos|disputa)/|/obl|^EDS/\*/(jogos)/|^EDS/\*/(art|artof)/\*/0$|^ARTC/[^/]+/\*/0$|^CUR/campeoes/uf/\*/0$|^CUR/edicoes/formatos/\*/0$")
def clube(p): return not NAO.search(p)
slugs = sorted({f.split("/")[-1][:-3] for rev in (A_, B_) for f in subprocess.run(["git", "ls-tree", "--name-only", rev, "painel/dados/"], capture_output=True, text=True).stdout.split()})
o = open(os.path.join(S, "esc_saidas.tsv"), "w", encoding="utf-8"); tot = collections.Counter(); perdas = []; pats = collections.Counter()
for s in slugs:
    A, B = P(A_, s), P(B_, s)
    if A is None or B is None: continue
    for cam in ("ESC", "COR"):
        ea, eb = A.get(cam, {}), B.get(cam, {})
        saiu = sorted(set(ea) - set(eb)); troc = [k for k in set(ea) & set(eb) if ea[k] != eb[k]]; novo = sorted(set(eb) - set(ea))
        if troc or novo: o.write(f"{s}\t{cam}\tTROCOU/NOVO\t{troc}\t{novo}\n"); tot[cam + "~+"] += len(troc) + len(novo)
        if not saiu: continue
        wa = collections.defaultdict(set); walk({k: v for k, v in A.items() if k not in ("ESC", "COR")}, [], wa)
        for n in saiu:
            ps = sorted(wa.get(n, ()))
            cl = [p for p in ps if clube(p)]
            for p in ps: pats[re.sub(r"/\d+", "/#", p)] += 1
            tot[cam + "-"] += 1; tot[cam + ("-CLUBE" if cl else "-ok")] += 1
            o.write(f"{s}\t{cam}-\t{n}\t{'CLUBE ' + ' '.join(cl) if cl else 'ok'}\t{' '.join(ps)[:400]}\n")
    # perda: nome em lugar de clube em B, com escudo em A e sem em B
    wb = collections.defaultdict(set); walk({k: v for k, v in B.items() if k not in ("ESC", "COR")}, [], wb)
    for n, ps in wb.items():
        if any(clube(p) for p in ps):
            for cam in ("ESC", "COR"):
                if n in A.get(cam, {}) and n not in B.get(cam, {}): perdas.append((s, cam, n, sorted(p for p in ps if clube(p))[:6]))
o.close()
print(dict(tot)); print("perdas:", len(perdas)); [print(*x, sep="\t") for x in perdas[:60]]
print("caminhos dos nomes que saíram:", pats.most_common(40))
# ao contrário: nome que ficou no ESC de B sem nenhum caminho de clube em B (escudo de nome que não é clube)
sobra = []
for s in slugs:
    B = P(B_, s)
    if B is None: continue
    wb = collections.defaultdict(set); walk({k: v for k, v in B.items() if k not in ("ESC", "COR")}, [], wb)
    for n in set(B.get("ESC", {})) | set(B.get("COR", {})):
        if not any(clube(p) for p in wb.get(n, ())): sobra.append((s, n, sorted(wb.get(n, ()))[:5]))
print("ESC/COR em B sem lugar de clube:", len(sobra)); [print(*x, sep="\t") for x in sobra[:40]]
