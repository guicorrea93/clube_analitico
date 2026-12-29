"""RC6/T11 (de RC6/T10/terceiro_dividido.py): RC5-336. Nas 178 do 6691e064 (e 5a862453 para comparar), toda edição com
título dividido (ED.co ou EDS.co) ou nota que fala de título dividido: campeões, vice (ED.vice, EDS.cov), 3º (ED.terceiro),
o topo da tabela com a posição, e o Pódio como o index.html monta (mesma regra do JS: cos=1, resto[0]=1, cov=2, co3=3 só
com 1 co e sem cov). Só leitura. Uso: python -I -X utf8 revisao/RC6/T11/terceiro_dividido.py"""
import json, subprocess, re
def P(rev, s):
    t = subprocess.run(["git", "show", f"{rev}:painel/dados/{s}.js"], capture_output=True).stdout.decode("utf-8")
    return json.loads(t[t.index("=") + 1:].strip().rstrip(";"))
slugs = [f.split("/")[-1][:-3] for f in subprocess.run(["git", "ls-tree", "--name-only", "6691e064", "painel/dados/"], capture_output=True, text=True).stdout.split()]
DIV = re.compile(r"t[íi]tulo dividido|dividid[oa]s? (o|entre)|co-?campe|campe[õo]es? (juntos|empatados)|declarad[oa]s? campe[õo]es", re.I)
n = 0
for s in slugs:
    D = P("6691e064", s); A = P("5a862453", s)
    for i, (e, x) in enumerate(zip(D["EDS"], D["ED"])):
        cos = x.get("co") or e.get("co") or []
        if not cos and not DIV.search((x.get("nota") or "") + (e.get("nota") or "")): continue
        n += 1
        tp = [r for r in e["tab"] if r[1] is not None]
        cr = [r for r in (tp.find if False else tp) if r[0] in cos]
        resto = [r for r in tp if r[0] not in cos]
        pod = []
        if cos and not (e.get("sc") or e.get("of") or e.get("sv") or e.get("vo")):
            if e.get("cov"): pod.append((e["cov"], 2))
            if resto: pod.append((resto[0][0], 1))
            pod += [(r[0], 1) for r in cr]
            if len(cr) == 1 and not e.get("cov"):
                c3 = next((r for r in resto[1:] if r[0] != e.get("cov")), None)
                if c3: pod.append((c3[0], 3))
        pos = {r[0]: r[1] for r in tp}
        a = A["ED"][i]
        print(f"{s}\t{e.get('t') or e['ano']}\tcampeão {x.get('campeao')} ({pos.get(x.get('campeao'))}º)\tco {[(c, pos.get(c)) for c in cos]}\tvice {x.get('vice')} ({pos.get(x.get('vice'))}º) cov {e.get('cov')}\t3º {x.get('terceiro')} ({pos.get(x.get('terceiro'))}º; antes {a.get('terceiro')})\tPÓDIO {pod}\ttopo {[(r[0], r[1]) for r in tp[:6]]}\tflags {[k for k in ('sc','of','sv','vo') if e.get(k)]}\tnota: {(x.get('nota') or '')[:300]}")
print("edições:", n)
