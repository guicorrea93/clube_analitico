"""Revisão VIN1 (16/12/2026): texto da matéria de uma página do Searchlight guardada no cache da revisão
(data/cache/revisao/VIN1/<arq>). Só leitura. Uso (raiz): python -I revisao/VIN1/searchlight.py <arq> [...]"""
import html, re, sys
sys.stdout.reconfigure(encoding='utf-8')
for f in sys.argv[1:]:
    t = open('data/cache/revisao/VIN1/' + f, 'rb').read().decode('utf-8', 'replace')
    tit = re.search(r'<title>(.*?)</title>', t, re.S)
    m = re.search(r'<div class="entry-content[^"]*"[^>]*>(.*?)</div>', t, re.S) or re.search(r'(<p>.*</p>)', t, re.S)
    corpo = html.unescape(re.sub(r'<[^>]+>', ' ', m.group(1) if m else ''))
    corpo = re.sub(r'\s+', ' ', corpo)
    print('==', f, '|', tit.group(1).strip() if tit else '')
    print(corpo[:3000]); print()
