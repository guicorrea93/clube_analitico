"""BR21: mostra o texto de uma página em cache (sem tags). uso: pagina.py arquivo [inicio] [fim] [padrão]"""
import re, html, sys
sys.stdout.reconfigure(encoding="utf-8")
b = open(sys.argv[1], "rb").read()
try: s = b.decode("utf-8")
except UnicodeDecodeError: s = b.decode("latin-1")
s = html.unescape(re.sub(r"<[^>]+>", "", s))
if len(sys.argv) > 4:
    for m in re.finditer(sys.argv[4], s): print("@", m.start(), s[max(0, m.start()-int(sys.argv[2])):m.start()+int(sys.argv[3])].replace("\r", ""), "\n----")
else:
    print(s[int(sys.argv[2]) if len(sys.argv) > 2 else 0:int(sys.argv[3]) if len(sys.argv) > 3 else 8000].replace("\r", ""))
