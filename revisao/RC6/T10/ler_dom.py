"""RC6/T10 (cópia do T9): texto de um trecho (pelo id) do DOM salvo com --dump-dom. Só leitura. Uso: python -I ler_dom.py arquivo id [max]"""
import re, sys, html
sys.stdout.reconfigure(encoding="utf-8")
s = open(sys.argv[1], encoding="utf-8", errors="replace").read()
i = s.find(f'id="{sys.argv[2]}"')
if i < 0: print("(sem o id)"); sys.exit()
t = s[i:i + int(sys.argv[3]) if len(sys.argv) > 3 else i + 60000]
t = re.sub(r'<span class="curto">.*?</span>', '', t)
t = re.sub(r"<(td|th|div|p|tr|br|h\d)[^>]*>", " | ", t); t = re.sub(r"<[^>]+>", "", t)
print(re.sub(r"(\s*\|\s*)+", " | ", html.unescape(t))[:6000])
