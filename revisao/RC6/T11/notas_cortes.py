"""RC6/T11: RC5-094. Para cada nota (ED/EDS nota) e dica de jogo sem placar (EDS sp[4]) que mudou de 5a862453 para 6691e064,
o trecho que saiu (difflib por palavra). 'SO-ID' quando o que saiu é só id/decisão da revisão (D-nn, XXX-nnn, revisão,
decisão do Guilherme, datas, pontuação); 'PERDEU-TEXTO?' quando saiu mais que isso (olhar à mão). Só leitura.
Uso: python -I -X utf8 revisao/RC6/T11/notas_cortes.py > SAIDA/notas_cortes.txt"""
import sys, json, re, difflib, collections, subprocess
def P(rev, s):
    t = subprocess.run(["git", "show", f"{rev}:painel/dados/{s}.js"], capture_output=True).stdout.decode("utf-8")
    return json.loads(t[t.index("=") + 1:].strip().rstrip(";"))
mud = [l.split()[2][len("painel/dados/"):-3] for l in subprocess.run(["git", "show", "--format=", "--name-status", "6691e064", "--", "painel/dados"], capture_output=True, text=True).stdout.splitlines() if l.startswith("M")] if False else \
      [l.split("\t")[1][len("painel/dados/"):-3] for l in subprocess.run(["git", "show", "--format=", "--name-status", "6691e064", "--", "painel/dados"], capture_output=True, text=True).stdout.splitlines()]
ID = re.compile(r"\bD-\d+\s*[a-zA-Z]?\b|\b[A-Z][A-Z0-9]+-\d{3}\b|[Aa]chado|revis[ãa]o|decis[ãa]o|Guilherme|\d\d/\d\d(/\d{4})?")
LIX = re.compile(r"\b(c|a|b|A|B|C|da|de|do|dos|e|em|o|nº|item|caso|ver|pela|pelo|na|no|ponto|parte|letra)\b")
n = collections.Counter()
for s in mud:
    A, B = P("5a862453", s), P("6691e064", s)
    pares = []
    for k in ("ED", "EDS"):
        for i, (x, y) in enumerate(zip(A[k], B[k])):
            if x.get("nota") != y.get("nota"): pares.append((f"{k}/{i}/{x.get('t') or x['ano']}/nota", x.get("nota") or "", y.get("nota") or ""))
    for i, (x, y) in enumerate(zip(A["EDS"], B["EDS"])):
        for j, (r, q) in enumerate(zip(x.get("sp") or [], y.get("sp") or [])):
            if r != q: pares.append((f"EDS/{i}/{x.get('t') or x['ano']}/sp{j}", r[4] if len(r) > 4 else "", q[4] if len(q) > 4 else ""))
    for p, a, b in pares:
        wa, wb = a.split(), b.split(); saiu = []; entrou = []
        for op, i1, i2, j1, j2 in difflib.SequenceMatcher(None, wa, wb, autojunk=False).get_opcodes():
            if op in ("delete", "replace"): saiu.append(" ".join(wa[i1:i2]))
            if op in ("insert", "replace"): entrou.append(" ".join(wb[j1:j2]))
        import collections as C
        tw = lambda t: C.Counter(w.lower() for w in re.findall(r"\w+", ID.sub(" ", t)))
        perdeu = tw(a) - tw(b); perdeu = {w: k for w, k in perdeu.items() if not re.fullmatch(r"\d{1,4}|[a-z]|da|de|do|e|o|a", w)}
        resto = " ".join(sorted(perdeu))
        ent = re.sub(r"[\W_]", "", " ".join(entrou))
        tipo = "SO-ID" if len(resto) <= 3 else "PERDEU-TEXTO?"
        n[tipo] += 1
        print(f"{tipo}\t{s}\t{p}\tSAIU: {' | '.join(saiu)}\tENTROU: {' | '.join(entrou)}\n\tANTES: {a}\n\tDEPOIS: {b}")
print(dict(n), file=sys.stderr)
