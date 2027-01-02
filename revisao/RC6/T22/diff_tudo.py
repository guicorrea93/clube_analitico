"""RC6/T22 (02/01/2027; de RC6/T21, sem mudança de regra; A d312a28a5, B 19c20a345; saída revisao/RC6/T22/diff_tudo_<B>.txt). Antes: RC6/T21 (02/01/2027; de RC6/T20, sem mudança de regra; saídas em revisao/RC6/T22/). Antes: RC6/T20 (02/01/2027; de RC6/T19, sem mudança de regra). Antes: RC6/T19 (30/12/2026; de RC6/T16, sem mudança de regra; saídas em revisao/RC6/T20/). Antes: RC6/T16 (30/12/2026; de RC6/T15, sem mudança de regra; saídas em revisao/RC6/T16/). Antes: RC6/T15 (30/12/2026; de RC6/T14, sem mudança de regra; saídas em revisao/RC6/T16/). Antes: RC6/T14 (30/12/2026; de RC6/T13, sem mudança de regra; saída revisao/RC6/T22/diff_tudo_<B>.txt). Antes: RC6/T13 (29/12/2026; de RC6/T12, sem mudança de regra; saída revisao/RC6/T20/diff_tudo_<B>.txt). Antes: RC6/T12 (de RC6/T11/diff_tudo.py; saída revisao/RC6/T13/diff_tudo_<B>.txt): o que mudou em painel/dados/*.js de 5a862453 para 6691e064, por competição e por
caminho JSON (ED/*/terceiro, EDS/*/nota, EDS/*/sp, ESC, CUR/jogos/fora, TX...). Detalhe de cada valor que mudou fora do
ESC em SAIDA/diff_det.txt. Só leitura. Uso: python -I -X utf8 revisao/RC6/T11/diff_tudo.py SAIDA [A B] (padrão 5a862453 6691e064)"""
import json, subprocess, sys, collections, os
S = sys.argv[1]; A_, B_ = (sys.argv[2], sys.argv[3]) if len(sys.argv) > 3 else ("5a862453", "6691e064")
def P(rev, slug):
    r = subprocess.run(["git", "show", f"{rev}:painel/dados/{slug}.js"], capture_output=True)
    if r.returncode: return None
    s = r.stdout.decode("utf-8"); return json.loads(s[s.index("=") + 1:].strip().rstrip(";"))
def dif(a, b, path, out, det):
    if a == b: return
    if isinstance(a, dict) and isinstance(b, dict) and not (len(path) == 1 and path[0] in ("ESC",)):
        for k in sorted(set(a) | set(b)): dif(a.get(k), b.get(k), path + [str(k)], out, det)
    elif isinstance(a, list) and isinstance(b, list) and len(a) == len(b):
        for i, (x, y) in enumerate(zip(a, b)): dif(x, y, path + [str(i)], out, det)
    else:
        g = "/".join("*" if p.isdigit() else p for p in path)
        if path[0] in ("PART", "CJV", "ARTC", "ARTCOB", "COR", "VIT"): g = path[0] + "/" + "/".join("*" for _ in path[1:])
        out[g] += 1; det.append(("/".join(path), a, b))
slugs = sorted({f.split("/")[-1][:-3] for rev in (A_, B_) for f in subprocess.run(["git", "ls-tree", "--name-only", rev, "painel/dados/"], capture_output=True, text=True).stdout.split()})
res = open(f"revisao/RC6/T22/diff_tudo_{B_[:8]}.txt", "w", encoding="utf-8"); dd = open(os.path.join(S, "diff_det.txt"), "w", encoding="utf-8")
tot = collections.Counter(); esc = {}
for s in slugs:
    A, B = P(A_, s), P(B_, s)
    if A is None or B is None: res.write(f"{s}\tsó em {'B' if A is None else 'A'}\n"); continue
    if A == B: continue
    ea, eb = A.get("ESC", {}), B.get("ESC", {})
    novo = sorted(set(eb) - set(ea)); saiu = sorted(set(ea) - set(eb)); troc = sorted(k for k in set(ea) & set(eb) if ea[k] != eb[k])
    esc[s] = (novo, saiu, troc)
    o = collections.Counter(); det = []; dif({k: v for k, v in A.items() if k != "ESC"}, {k: v for k, v in B.items() if k != "ESC"}, [], o, det)
    for k in o: tot[k] += 1
    res.write(f"{s}\tESC +{len(novo)} -{len(saiu)} ~{len(troc)} (antes {len(ea)}, depois {len(eb)}; clubes {len(B.get('PART', {}))})\tresto:{dict(o) if o else '-'}\n")
    for p, a, b in det: dd.write(f"{s}\t{p}\t{json.dumps(a, ensure_ascii=False)[:600]}\t->\t{json.dumps(b, ensure_ascii=False)[:600]}\n")
    for k in novo: dd.write(f"{s}\tESC+\t{k}\t{eb[k]}\n")
    for k in saiu: dd.write(f"{s}\tESC-\t{k}\t{ea[k]}\n")
    for k in troc: dd.write(f"{s}\tESC~\t{k}\t{ea[k]} -> {eb[k]}\n")
res.write(f"\ncaminhos (nº de competições): {dict(tot)}\n")
res.write(f"ESC: +{sum(len(v[0]) for v in esc.values())} -{sum(len(v[1]) for v in esc.values())} ~{sum(len(v[2]) for v in esc.values())} em {sum(1 for v in esc.values() if any(v))} competições\n")
print(dict(tot)); print(sum(len(v[0]) for v in esc.values()), sum(len(v[1]) for v in esc.values()), sum(len(v[2]) for v in esc.values()))
