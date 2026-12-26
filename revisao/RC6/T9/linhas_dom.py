"""RC6/T9 (cópia do T8): do DOM salvo (--dump-dom), os títulos dos quadros de Participantes e as linhas da tabela dos clubes pedidos
(Chegou e No ano seguinte, texto longo). Só leitura. Uso: python -I linhas_dom.py arquivo [clube1|clube2...]"""
import re, sys, html
sys.stdout.reconfigure(encoding="utf-8")
s = open(sys.argv[1], encoding="utf-8", errors="replace").read()
i = s.find('id="cpp-cartoes"'); j = s.find('id="cpp-tabela"')
if i < 0: print("(sem cpp-cartoes)"); sys.exit()
txt = lambda t: re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", re.sub(r'<span class="curto">.*?</span>', '', t)))).strip()
cart = s[i:j]
print("QUADROS:", " / ".join(txt(m) for m in re.findall(r'<div class="cu-cartao[^"]*">(.*?)<div class="cu-escudos', cart, re.S)) or txt(cart)[:600])
tab = s[j:j + 400000]
quer = sys.argv[2].split("|") if len(sys.argv) > 2 else None
for tr in re.findall(r"<tr[^>]*>(.*?)</tr>", tab, re.S)[1:]:
    tds = [txt(x) for x in re.findall(r"<td[^>]*>(.*?)</td>", tr, re.S)]
    if len(tds) >= 5 and (quer is None or any(q == tds[1] for q in quer)):
        ti = re.findall(r'title="([^"]*)"', tr)
        print("  ", " | ".join(tds), ("  [" + "; ".join(t for t in ti if 'jogou' in t or 'não jogou' in t) + "]") if ti else "")
