"""RC6/T22 (02/01/2027; de RC6/T21, sem mudança de regra; A d312a28a5, B 19c20a345). Antes: RC6/T21 (02/01/2027; novo): RC5-616. As notas ED/*/nota e EDS/*/nota que mudaram de A para B em painel/dados/*.js: a de
antes, a de depois, o trecho que saiu (difflib por palavra) e se o que saiu ainda está dito na nota nova (palavra por
palavra, sem acento e sem pontuação). Também: notas "Sem campeão" de B que ainda têm "sem campeão" no meio. Só leitura.
Uso: python -I -X utf8 revisao/RC6/T22/notas_sem_campeao.py SAIDA [A B]"""
import json, subprocess, sys, os, re, difflib, unicodedata, collections
S = sys.argv[1]; A_, B_ = (sys.argv[2], sys.argv[3]) if len(sys.argv) > 3 else ("6164b6fbf", "5e06f2ecc")
def P(rev, slug):
    r = subprocess.run(["git", "show", f"{rev}:painel/dados/{slug}.js"], capture_output=True)
    if r.returncode: return None
    s = r.stdout.decode("utf-8"); return json.loads(s[s.index("=") + 1:].strip().rstrip(";"))
ch = lambda s: unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode().lower()
pal = lambda s: re.findall(r"[a-z0-9]+", ch(s))
slugs = sorted(f.split("/")[-1][:-3] for f in subprocess.run(["git", "ls-tree", "--name-only", B_, "painel/dados/"], capture_output=True, text=True).stdout.split())
o = open(os.path.join(S, "notas.tsv"), "w", encoding="utf-8"); n = collections.Counter(); resto = []
for s in slugs:
    A, B = P(A_, s), P(B_, s)
    if A is None: continue
    for cam in ("ED", "EDS"):
        ka = "ano" if cam == "ED" else "id"
        for ea, eb in zip(A[cam], B[cam]):
            assert ea[ka] == eb[ka]
            if ea.get("nota") != eb.get("nota"):
                a, b = ea["nota"], eb["nota"]; wa, wb = a.split(), b.split()
                saiu = [" ".join(wa[i1:i2]) for t, i1, i2, j1, j2 in difflib.SequenceMatcher(None, wa, wb).get_opcodes() if t in ("delete", "replace")]
                entrou = [" ".join(wb[j1:j2]) for t, i1, i2, j1, j2 in difflib.SequenceMatcher(None, wa, wb).get_opcodes() if t in ("insert", "replace")]
                perdidas = sorted(set(pal(" ".join(saiu))) - set(pal(b)))
                n[(s, cam)] += 1
                o.write(f"{s}\t{cam}\t{ea[ka]}\tANTES\t{a}\n{s}\t{cam}\t{ea[ka]}\tDEPOIS\t{b}\n{s}\t{cam}\t{ea[ka]}\tSAIU\t{saiu}\tENTROU\t{entrou}\tPALAVRAS-QUE-SUMIRAM\t{perdidas}\n")
    for e in B["ED"]:
        t = e.get("nota") or ""
        if t.startswith("Sem campeão") and re.search(r"(?i)sem campe[ãa]o", t[12:]): resto.append((s, e["ano"], t[:300]))
o.close(); print(dict(n), sum(n.values()))
print("Sem campeão com 'sem campeão' no meio (B, ED):", len(resto)); [print(*x, sep="\t") for x in resto]
