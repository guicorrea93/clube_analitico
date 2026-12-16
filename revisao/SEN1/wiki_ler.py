"""Revisão SEN1: mostra as frases de história (fundação, fusão, nome, renomeado) dos artigos de clubes baixados
(data/cache/revisao/SEN1/<lang>_*.json). Só leitura. Uso (raiz): python -I revisao/SEN1/wiki_ler.py <padrão do arquivo>"""
import glob, json, re, sys
sys.stdout.reconfigure(encoding='utf-8')
PAL = re.compile(r'fond|fusion|cré|nom|renomm|ancien|devien|appel|merg|found|renam|formerly|absorb|succ|hérit|historique|1969|disso', re.I)
for f in sorted(glob.glob('data/cache/revisao/SEN1/' + sys.argv[1])):
    j = json.load(open(f, encoding='utf-8'))
    t = j['parse']['wikitext']['*']
    print('=====', j['parse']['title'])
    for k in ('fondation', 'date de fondation', 'nom complet', 'surnom', 'ancien nom', 'anciens noms', 'founded', 'ville', 'stade'):
        m = re.search(r'\|\s*' + k + r'\s*=\s*([^\n]*)', t, re.I)
        if m:
            print('  infobox', k, '=', m.group(1)[:200])
    corpo = re.sub(r'<ref[^>]*/>|<ref[^>]*>.*?</ref>', '', t, flags=re.S)
    frases = re.split(r'(?<=[.!?])\s+', corpo)
    n = 0
    for fr in frases:
        if PAL.search(fr) and not fr.strip().startswith(('|', '{', '!')) and len(fr) < 600:
            print('  -', re.sub(r'\s+', ' ', fr)[:500])
            n += 1
            if n > 14:
                break
