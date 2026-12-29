"""RC6/T11: RC5-094 nas 178 do 6691e064: todo texto (qualquer string do JSON, notas, dicas, TX) com 'D-nn', id de achado
(XXX-nnn, XXX1-nnn), 'decisão do Guilherme', 'revisão' ou 'achado'; e textos novos com parêntese/aspas desbalanceados ou
espaço novo antes de '(' (comparando com 5a862453). Só leitura. Uso: python -I -X utf8 revisao/RC6/T11/ids_textos.py"""
import json, subprocess, re, collections
REF, ANT = "6691e064", "5a862453"
def P(rev, s):
    r = subprocess.run(["git", "show", f"{rev}:painel/dados/{s}.js"], capture_output=True)
    if r.returncode: return None
    t = r.stdout.decode("utf-8"); return json.loads(t[t.index("=") + 1:].strip().rstrip(";"))
slugs = [f.split("/")[-1][:-3] for f in subprocess.run(["git", "ls-tree", "--name-only", REF, "painel/dados/"], capture_output=True, text=True).stdout.split()]
PAD = re.compile(r"\bD-\d+\b|\b[A-Z][A-Z]+[0-9]*-\d{3}\b|(?i:decis[ãa]o do guilherme)|(?i:\brevis[ãa]o\b)|(?i:\bachado\b)")
def strings(o, p=""):
    if isinstance(o, str): yield p, o
    elif isinstance(o, dict):
        for k, v in o.items(): yield from strings(v, p + "/" + str(k))
    elif isinstance(o, list):
        for i, v in enumerate(o): yield from strings(v, p + "/" + str(i))
achou = collections.Counter(); ex = []
desb = []
for s in slugs:
    B = P(REF, s); A = P(ANT, s)
    sa = dict(strings(A)) if A else {}
    for p, t in strings(B):
        if p.startswith(("/ESC", "/COR")): continue
        for m in PAD.finditer(t):
            achou[s] += 1; ex.append((s, p, m.group(0), t[max(0, m.start() - 80): m.end() + 60]))
        if sa.get(p) != t and ("nota" in p or "/sp/" in p):
            if t.count("(") != t.count(")") or t.count('"') % 2: desb.append((s, p, "desbalanceado", t))
            if sa.get(p) and re.search(r"\w \(s\)", t) and not re.search(r"\w \(s\)", sa[p]): desb.append((s, p, "espaço antes de (s)", t))
print("textos com id:", sum(achou.values()), dict(achou))
for x in ex[:80]: print("ID", *x, sep="\t")
print("textos novos desbalanceados/espaço:", len(desb))
for x in desb: print("DESB", *x, sep="\t")
